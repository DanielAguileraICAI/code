"""Unit 11: industries, what drives each sector (from the author's Industrias sheet plus the course-case industries)."""
from svg import Svg, text_width
import bilingual.u11 as B

N = 11
TITLE = "Industries: what drives each sector"
SHORT = "Industries"

INTRO = [
    'Unit 11 teaches how each industry makes money, so exhibits can be read with the right number: load factor in airlines, combined ratio in insurance, utilisation in plants, price against volume in industrial makers.',
    'Eleven sectors, from airlines to construction, each first as theory with no company, then applied to the course cases.',
    "In the exam: name the sector's profit formula first, then compute its KPI from the exhibits.",
]

KEYWORDS = [
    ("Cost structure", "how total cost splits into fixed and variable; it decides how sensitive profit is to volume."),
    ("Operating leverage", "with high fixed costs a small change in volume moves profit a lot (see 5.3.1)."),
    ("Break-even", "the volume, load factor or utilisation at which revenue just covers all costs."),
    ("Unit economics", "revenue and cost of one unit: one seat, one parcel, one order, one policy."),
    ("Key performance indicator, KPI", "the number that best tracks the industry's profit driver: load factor, combined ratio, take rate…"),
    ("Profit pool", "how an industry's total profit splits across the steps of its value chain or its product lines."),
    ("Value system", "the chain of firms from raw material to end customer; each chapter draws the one of its industry."),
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


def mini_automotive():
    s = Svg(200, 110, "Hourglass: many suppliers at the top, a few carmakers at the waist, many dealers and drivers at the bottom.")
    s.polygon([(14, 6), (186, 6), (112, 50), (112, 60), (186, 104), (14, 104), (88, 60), (88, 50)], fill="blue_s", stroke="blue")
    s.text(100, 18, "Tier 2 → Tier 1 suppliers", size=9.5, bold=True)
    s.box(78, 45, 44, 20, "OEM", tone="solid_blue", size=9.5, bold=True, rx=4, pad=2)
    s.text(100, 97, "dealers → drivers", size=9.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ 7 pharma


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


def mini_construction():
    s = Svg(200, 110, "Cascade: the developer pays a fixed price to the contractor, who pays subcontractors at the end; risk flows down.")
    s.box(4, 4, 84, 20, "developer", tone="solid_blue", size=9.5, bold=True, rx=5, pad=2)
    s.box(58, 44, 84, 20, "contractor", tone="orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(112, 84, 84, 20, "subcontractor", tone="grey", size=9.5, rx=5, pad=2)
    s.arrow(72, 26, 72, 42, color="fg", sw=1.2)
    s.text(66, 37, "fixed price", size=9, anchor="end")
    s.arrow(126, 66, 126, 82, color="fg", sw=1.2)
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
            kp="An airline sells seats on flights that leave whether they are full or not, and almost every cost is committed when the schedule is "
               "set. Profit therefore depends on how many seats it sells, the <b>load factor</b>, and at what average price, the <b>yield</b> (revenue "
               "per passenger-km), against the cost of flying each seat, the <b>CASK</b> (cost per seat-km). Their ratio, the <b>break-even load "
               "factor</b>, is the one number that says whether an airline earns money.",
            rule="In an airline, compare the load factor with the break-even load factor, never on its own.",
            fig=fig_airlines(),
            ft="Airline economics: yield, CASK and the break-even load factor",
            side=["Yield (left) and CASK (right) meet in one ratio: CASK / yield is the share of seats that must be sold before the flight earns anything."],
            cap="The profit equation of an illustrative short-haul airline with the industry's typical figures: of 100 seats, 82.5 pay the costs, 3.5 "
                "make the profit and 14 fly empty.",
            pts=[
                ("A perishable seat", "The product is the seat-kilometre, one seat flown one kilometre, and it cannot be stored: a seat that takes off "
                 "empty is revenue lost for ever, while the flight costs almost the same full or half-empty. This is why airlines manage revenue "
                 "rather than set a price. Revenue management sells the same seat cheap months ahead and dear in the last days, trying to fill the "
                 "aircraft at the highest average fare. Every business that sells perishable capacity, from hotels to trains and delivery networks "
                 "(11.2.1), runs on the same logic."),
                ("Revenue: yield and ancillaries", "Revenue is seats × load factor × yield × distance. The yield mixes fare classes, from the cheapest "
                 "seat to business, with ancillaries: bags, seat choice, priority boarding and food, plus cargo in the hold and miles sold to card "
                 "issuers. Unbundling the fare lets an airline show a low headline price on comparison sites, where buyers compare, and recover yield "
                 "on extras they buy later one by one. Revenue per seat-km (RASK) is yield × load factor, and it is the number to set against CASK."),
                ("Costs: 70% committed before take-off", "About 70% of the costs are fixed once the schedule is set: aircraft leases or "
                 "depreciation, crews, slots, IT, insurance and marketing. The variable 30% is fuel, airport and navigation charges, maintenance per "
                 "flight hour, catering, CO₂ allowances and commissions. Such a split means very high operating leverage (5.3.1): an extra passenger "
                 "on a scheduled flight is almost pure profit and a missing one almost pure loss. Fuel, the largest variable line, is bought at world "
                 "prices, so airlines hedge it months ahead to buy time when the oil price jumps (PESTEL, 3.2.1)."),
                ("The break-even load factor", "CASK divided by yield is the share of seats that must be sold to cover every cost, the airline form of "
                 "break-even (5.2.1). A typical short-haul airline with a CASK of 6.6 cents and a yield of 8.0 cents needs 82.5% of its seats and "
                 "sells 86%, a cushion of 3.5 points: that is why net margins are only 3–5% and a few points of load factor or fuel decide the year. "
                 "A high load factor proves nothing on its own, because a full plane sold at low yields can lose money; the actual load factor is "
                 "always read against the break-even one."),
                ("Why the industry earns little", "The five forces (3.3.1) explain the thin margins. Suppliers are strong: two aircraft makers, a few "
                 "engine makers, airports with scarce slots, fuel at world prices and unionised pilots. Rivalry is intense because seats are "
                 "identical, capacity comes in large steps and exit barriers are high, while leisure travellers compare fares and switch at no cost, "
                 "and high-speed rail substitutes on short routes. An airline earns above the average only with a structural cost gap, the low-cost "
                 "model of cost leadership (6.1.1), or with positions rivals cannot copy, such as slots at congested hubs."),
            ],
            how=["In an airline case, write the profit equation first: the load factor against the break-even load factor, then yield and CASK one "
                 "by one. Explain any change by the line it moves (a fuel shock raises CASK, a price war cuts the yield), quantify it with CASK / "
                 "yield as in worked example 1, and only then name the strategy: cost leadership (6.1.1) or a merger for slots and network (7.5.1)."],
            case=dict(name="Ryanair", ctx=[
                "Ryanair is Europe's largest airline by passengers, with about 200 million a year, and the clearest example of the low-cost model. "
                "Since the early 1990s it has flown a fleet built almost entirely on the Boeing 737, with one cabin class and as many seats as the "
                "aircraft allows. It turns its planes around in about 25 minutes, flies to secondary and regional airports that charge less, and sells "
                "almost every ticket on its own website and app. The fare is low and everything else is paid for separately: bags, priority boarding, "
                "reserved seats, food on board. In normal years its load factor is above 90%, well above the industry's, and it hedges most of its "
                "fuel a year or more ahead. The case turns on one question: how an airline makes margins several times the industry's 3–5%. The "
                "euros per seat and per passenger in the slides are rounded and illustrative, in the order of magnitude of its recent annual results."]),
            figs=[
                dict(case=True, t="Costs: Ryanair flies a seat for about 40% less than a network carrier", fig=B.air_cost("en"),
                     cap="The cost of one seat on a short-haul flight, a network carrier against Ryanair, and the four activities where the gap is "
                         "built (illustrative euros).",
                     side=["Fuel costs both about the same per seat; the whole gap sits in activities Ryanair runs for cost: cost leadership "
                           "built in the value chain."]),
                dict(case=True, t="Revenue: ancillaries add a third to what each Ryanair passenger pays", fig=B.air_yield("en"),
                     cap="Average revenue per Ryanair passenger split into fare and ancillaries (rounded, illustrative).",
                     side=["The low fare wins the comparison on search sites; the extras bought after it lift the yield without raising the price "
                           "buyers compare."]),
                dict(case=True, t="Break-even load factor: Ryanair's cushion absorbs fuel up to +30%", fig=B.air_be("en"),
                     cap="Break-even load factor as the fuel price rises, for the framework's typical airline and for Ryanair, against the load factor "
                         "each one sells (illustrative).",
                     side=["A low cost per seat buys a 12-point cushion: fuel would have to rise 30% before Ryanair stops earning, against 17% for "
                           "the typical airline."]),
            ],
            trap="Do not judge an airline by its load factor or its revenue growth alone: a full plane sold at low yields can lose money. Always "
                 "compare the load factor with the break-even load factor (CASK / yield).",
            sm=["Break-even load factor = CASK / yield (6.6 / 8.0 = 82.5%); 70% fixed costs leave the typical airline 3–5% margins.",
                "Only a structural cost gap pays more: Ryanair breaks even at about 81% and sells about 93%."],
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
            kp="Logistics sells capacity, trucks, planes, hubs, warehouses and delivery routes, that costs almost the same full or half-empty. "
               "Asset-heavy carriers own that capacity, with <b>about 70% fixed costs</b>, so their profit is <b>utilisation</b>; asset-light "
               "forwarders buy it and earn a spread for organising the flow. Along a parcel's journey the most expensive leg is the <b>last mile</b>, "
               "and the economics of the whole industry turn on how full and how dense its network runs.",
            rule="In logistics, ask first how full the assets are.",
            fig=fig_logistics(),
            ft="A parcel's journey: where the delivery cost sits",
            side=["The bars are each leg's share of the cost of one delivered parcel; below, the two ways to earn from them: owning the capacity or "
                  "organising it."],
            cap="The five legs of a parcel's journey with their typical share of the delivery cost (approximate), and the two business models that "
                "earn from them, drawn without a company.",
            pts=[
                ("Selling capacity", "A logistics firm sells the movement and storage of goods: transport by road, rail, air and sea, warehousing, "
                 "e-commerce fulfilment and returns, customs clearance and whole contracts run for a shipper (3PL). Revenue is a price per parcel, "
                 "pallet, container or contract times volume, but the cost is set by the capacity, which costs almost the same whether it is full or "
                 "not. Like an airline seat (11.1.1), an empty slot in a truck or a hub is lost for good, so the business is less about the price than "
                 "about filling what has already been paid for."),
                ("Own the assets or organise them", "Asset-heavy carriers, integrators, postal operators and shipping lines own fleets, hubs and IT, "
                 "and earn price × volume on a network that pays only when it is full. Asset-light forwarders and brokers own almost nothing: they buy "
                 "that capacity, add know-how in routing and customs, and earn the spread between what the shipper pays and what the capacity costs. "
                 "For a shipper the same choice is make or buy (7.2.1): run the logistics itself when the activity is specific to its promise, "
                 "critical and large enough to fill the assets, and buy it from a third party when it is a commodity."),
                ("Costs: utilisation is the profit", "About 70% of an asset-heavy carrier's costs are fixed: fleet, sorting hubs, warehouses, "
                 "tracking IT and most of the labour; the variable 30% is fuel or electricity, tolls and packaging. Cost per parcel is therefore fixed "
                 "cost / volume + variable cost: a truck half full costs 0.7 / 0.5 + 0.3 = 1.70 per parcel against 1.08 at 90%, about 1.6 times more. "
                 "That is operating leverage (5.3.1), and it is why the industry lives on route optimisation, load planning and hub density. Capacity "
                 "also comes in steps: volume that needs a new hub or more vans makes fixed costs jump, so a price cut to fill capacity is tested with "
                 "break-even (5.2.1) on both sides of the step."),
                ("The last mile", "Delivering to the door takes about 40–50% of the cost of a parcel, because each stop serves one address, drivers "
                 "lose time between doors and a failed first attempt means a second trip. Its cost per parcel falls with density, the parcels a route "
                 "delivers per hour: more volume per street, consolidated orders, and lockers and pick-up points that turn many doors into one stop. "
                 "The KPIs are drops per route-hour, the first-attempt delivery rate and the cost per drop; the trends are e-commerce volumes with free "
                 "returns, electric vans for low-emission zones and the rising cost of drivers."),
                ("Why margins are thin", "The five forces (3.3.1) keep logistics a low-margin industry. Rivalry is high in fragmented road haulage and "
                 "in services that shippers see as commodities and buy by tender; large shippers hold real power, because they can switch carriers or "
                 "bring the work in-house; suppliers matter through fuel and, more and more, scarce drivers. Entry is easy with one van and very hard "
                 "for an integrated network with hubs, aircraft, IT and customs licences, which is where scale protects the leaders. Shocks travel "
                 "fast: a fuel spike or a closed shipping route (PESTEL, 3.2.1) moves the cost of the whole network at once."),
            ],
            how=["In a logistics question, find first how full the assets are and which leg carries the cost, usually the last mile. Then decide make "
                 "or buy with transaction costs (7.2.1), test any volume-for-price trade with break-even and the step in fixed costs (5.2.1), and use "
                 "the operations template (12.6.1) when the question is where to put a warehouse."],
            case=dict(name="Amazon's delivery network", ctx=[
                "Amazon began as an online retailer that handed its parcels to carriers and the postal service. In the 2010s, after carriers struggled "
                "to cope with its peak volumes, it started building its own network: fulfilment centres that store, pick and pack, sort centres, "
                "delivery stations, its own trailers and cargo aircraft (Amazon Air) and, since 2018, a Delivery Service Partner programme in which "
                "small independent firms drive Amazon-branded vans on Amazon's routes. It added lockers and pick-up points, ordered 100,000 electric "
                "vans from Rivian in 2019, and in 2023 split its US network into regions so that more orders ship from nearby buildings, travel fewer "
                "kilometres and are handled fewer times. It also sells the network to the sellers on its marketplace, who pay it to store and deliver "
                "their goods (Fulfillment by Amazon). The case turns on two questions of this chapter: which legs of the journey to own, and how to make "
                "the last mile cheap. The euros in the slides are illustrative."]),
            figs=[
                dict(case=True, t="Own the assets: Amazon took its delivery legs in-house, 2014–2023", fig=B.lg_make("en"),
                     cap="Amazon's moves into its own delivery network, year by year, and the legs of a parcel's journey it runs after each one "
                         "(the cost shares are the framework's typical ones).",
                     side=["Amazon took in-house the legs that set its delivery promise and that its volume fills; it keeps drivers flexible through "
                           "partner firms and still buys the peaks."]),
                dict(case=True, t="The last mile: density cuts Amazon's cost per parcel from €2.80 to €1.30", fig=B.lg_density("en"),
                     cap="One delivery route that costs €300 a day plus €0.30 a parcel, delivering 120, 200 or 300 parcels (illustrative).",
                     side=["The route-day is fixed, so cost per parcel is a utilisation story: a regional network, more volume per street and lockers "
                           "all add parcels to the same route."]),
            ],
            trap="A lower price per parcel is not always a gain: if the extra volume needs a new hub or more vans, fixed costs jump in steps. Check "
                 "utilisation before and after the decision.",
            sm=["Asset-heavy logistics: about 70% fixed costs, so profit = utilisation (a half-full truck costs 1.6 times as much per parcel).",
                "The last mile is about 45% of the delivery cost and density decides it; Amazon owns the legs that set its promise and fills them."],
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
            title="Spread, costs and risk: how a bank earns its profit",
            kp="A bank borrows from depositors and lends to households and firms. Its main revenue is <b>net interest income</b> (NII), the spread "
               "between the rate it charges on loans and the rate it pays on deposits, plus fees for services and payments. Profit is what is left "
               "after operating costs, measured by the <b>cost-to-income</b> ratio, and after the loans that are never repaid, the <b>cost of "
               "risk</b>, and it is judged against the capital regulators require.",
            rule="A bank is a spread, a cost base and a risk book: quantify all three.",
            fig=B.bk_frame("en"),
            ft="Bank economics: the spread, €100 of revenue and card fees",
            side=["Read the waterfall left to right: revenue builds up to 100, then costs (cost-to-income 50%) and credit losses take it down to a "
                  "profit of 35."],
            cap="Top: the spread between deposit and loan rates becomes net interest income. Bottom left: €100 of revenue of a typical retail bank, "
                "down to profit. Bottom right: payments, a fee business that banks and card networks share.",
            pts=[
                ("The spread: net interest income", "Deposits are the bank's raw material and its cheapest funding. NII is loans × loan rate − "
                 "deposits × deposit rate, and its ratio to assets, the net interest margin (NIM), is the first KPI. In a typical retail bank NII is "
                 "about 70% of revenue, so profit follows the interest-rate cycle: when central banks raise rates, loan rates, many of them floating, "
                 "reprice faster than deposit rates and NII booms; when they cut, the spread narrows again. Lending more than the bank collects in "
                 "deposits forces it to borrow in wholesale markets at higher rates, which is why the loan-to-deposit ratio matters as much as loan "
                 "growth."),
                ("Fees and payments", "The rest of the revenue is fees: cards, accounts, transfers, asset management and insurance sold in the "
                 "branches. Fees do not depend on rates, so they cushion the cycle, and universal banks earn most of their revenue from them through "
                 "wealth management, trading and investment banking. Payments are a business of their own: card networks lend nothing and take a small "
                 "fee on each transaction, volume × take rate, the same formula as a platform (8.2.1), shared with the merchant's and the cardholder's "
                 "banks (in the EU, interchange on consumer cards is capped at 0.2% for debit and 0.3% for credit)."),
                ("Cost-to-income", "Operating costs over revenue, the cost-to-income ratio, measures efficiency: about 50% in a typical retail bank, "
                 "and lower is better. Between 45% and 60% of a bank's costs are fixed, branches, staff, IT, compliance and security, so the ratio "
                 "improves quickly with scale and with channels that cost less per customer, and worsens as soon as revenue falls. That operating "
                 "leverage (5.3.1) explains the industry's two cost levers: closing branches as customers move to the mobile app, and mergers, whose "
                 "main synergies are closing overlapping branches and joining IT systems (7.5.1)."),
                ("Cost of risk and capital", "Some loans are never repaid, and the provisions set aside for them, the cost of risk, are a cost like "
                 "any other, measured as a share of loans. A wider spread usually pays for riskier borrowers, so NII and credit losses must be read "
                 "together: a market with high margins and high defaults can earn less than one with thin margins and safe loans. Because a bank lends "
                 "many times its own funds, regulators require a minimum of capital (the CET1 ratio), and the result is judged by the return on equity "
                 "against the cost of that equity (5.6.1), not by profit alone."),
                ("The forces on a bank", "Rivalry is high in mortgages and deposits, products that customers compare on price and can switch from an "
                 "app; it is lower in wealth management and corporate banking. A full bank is protected from entry by the licence, the capital and "
                 "the trust it needs, but fintechs enter by unbundling one profitable piece, payments, foreign exchange or consumer credit, while "
                 "big-tech wallets and buy-now-pay-later take the payment relationship. The central bank sets the cost of money for everyone (PESTEL, "
                 "3.2.1), so a rate cut squeezes all banks at once and sends them to fees, costs or mergers."),
            ],
            how=["In a banking case, build the profit from its parts: NII from loans, deposits and their rates, plus fees, minus operating costs "
                 "(cost-to-income) and credit losses (cost of risk). Quantify any shock with that waterfall, as worked example 3 does for a rate cut, "
                 "and only then choose the lever: fees (growth template, 12.4.1), costs (profitability, 12.3.1) or a merger for cost synergies (7.5.1, "
                 "template 12.2.1)."],
            case=dict(name="BBVA", ctx=[
                "BBVA is Spain's second-largest bank by assets and one of the most international Spanish banks. BBVA México, the largest bank in "
                "Mexico, is its biggest source of profit, and it also owns Garanti BBVA in Turkey and banks in several South American countries. It was "
                "one of the first large European banks to bet on digital banking, and today most of its retail sales come through the mobile app and "
                "the web, which keeps its cost-to-income ratio around 40%, well below the typical retail bank's (approximate). In 2023 and 2024 it "
                "reported record profits, as the European Central Bank's rate rises widened the spread on Spanish loans, many of them linked to "
                "Euribor; the cuts that began in 2024 squeeze that spread back. The case turns on how the same bank earns so differently in Spain and "
                "in Mexico. The figures in the slides are rounded or illustrative: approximate shares of its recent results, worked example 3's book "
                "for the rate cut, and per-loan figures that only show the direction of the public data."]),
            figs=[
                dict(case=True, t="The spread: ECB rate cuts take a quarter off a Spanish book's profit", fig=B.bk_rates("en"),
                     cap="Worked example 3 as an illustrative Spanish loan book: loans reprice from 4.5% to 3.8% and deposits from 1.0% to 0.7%, with "
                         "the same costs and credit losses.",
                     side=["Loans reprice further than deposits, whose rates were already low: the spread that lifted Spanish profits in 2023–2024 "
                           "narrows as rates fall."]),
                dict(case=True, t="Cost-to-income: BBVA spends about €40 per €100 of revenue, not €50",
                     fig=B.bk_hundred("en"),
                     cap="BBVA's cost-to-income ratio against the typical retail bank's, and the three things that keep it low (approximate, rounded "
                         "from its recent results).",
                     side=["The ratio falls when costs fall or revenue rises: the app cuts the first, Mexico's wide spreads lift the second; ten "
                           "points less are €10 more profit per €100."]),
                dict(case=True, t="Cost of risk: Mexico's wider spread pays for ten times the bad loans",
                     fig=B.bk_mexico("en"),
                     cap="What €100 of loans earns in a year in Spain and in Mexico, and what the interest pays for (illustrative; the direction "
                         "follows BBVA's public data).",
                     side=["NII is 2.7 times higher in Mexico but profit only 1.5 times: a wide spread is largely the price of riskier borrowers."]),
            ],
            trap="Deposits are not a cost of goods: they are the bank's raw material and its cheapest funding. And a wide spread is not a better bank "
                 "on its own: read it together with the cost of risk it pays for.",
            sm=["Bank profit = NII (spread) + fees − operating costs (cost-to-income) − credit losses (cost of risk), judged against capital.",
                "Rates drive NII and digital channels cut costs: BBVA's cost-to-income is about 40% against a typical 50%, and its Mexican spread pays "
                "for its risk."],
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
            kp="Insurance pools many individual risks so that the losses of the group become predictable. Customers pay <b>premiums up front</b> and "
               "the insurer pays the claims months or decades later, investing the money in the meantime: the <b>float</b>. It earns twice: on "
               "underwriting, when the <b>combined ratio</b> (claims plus expenses over premiums) stays below 100%, and on the investment income of "
               "the float.",
            rule="Read an insurer through its combined ratio first, then its investment income.",
            fig=fig_insurance(),
            ft="Insurance economics: the float and the combined ratio",
            side=["Premiums come in first and claims go out later, within a year or over decades, while the float is invested. Of €100 of premium, 95 "
                  "pay claims and costs."],
            cap="Left: the inverted production cycle of insurance. Right: where €100 of premium goes in a typical non-life insurer, a combined ratio of "
                "95%, plus the investment income of the float.",
            pts=[
                ("Paid first, pays later", "An insurer sells a promise: it collects the premium today and pays a claim only if, and when, the insured "
                 "event happens. Pooling thousands of similar risks makes the total of claims predictable even when each one is not, the law of large "
                 "numbers on which the business rests. This inverts the production cycle of most industries, where costs come before revenue: here "
                 "the revenue arrives first and the cost is known only later, within a year or two in short-tail lines such as motor and home, over "
                 "decades in long-tail ones such as liability or life."),
                ("Pricing risk: the loss ratio", "The premium is set from the expected cost of claims, estimated with risk tables and past loss "
                 "ratios, plus costs and a margin. The loss ratio, claims over premiums, is the core of the business, and it goes wrong in predictable "
                 "ways: inflation in repair or medical costs that the old price did not foresee, catastrophes that climate change makes more frequent, "
                 "and adverse selection, when the worst risks are the keenest buyers. Reinsurance passes part of the large risks to other insurers, at "
                 "a price that rises after bad years."),
                ("Running costs and distribution", "Running costs over premiums form the expense ratio. Between 55% and 70% of them are fixed, staff, "
                 "claims adjusters, IT and call centres, so scale lowers the ratio; the variable part is mostly the commission paid to whoever sells "
                 "the policy. Distribution decides who holds the customer: tied agents and own offices, brokers, bank branches (bancassurance) or "
                 "direct online sales, each with a different cost and a different hold on renewals. Because rules, channels and claim costs differ by "
                 "country, insurance is a textbook multidomestic business (9.2.1), usually entered by buying a local insurer or partnering with a bank "
                 "(9.3.1)."),
                ("The combined ratio and the float", "The combined ratio adds the loss and expense ratios: below 100% the insurer earns on "
                 "underwriting, above it claims and costs exceed the premiums. On top, the float earns investment income until the claims are paid, "
                 "which is why long-tail insurers can live with a combined ratio slightly above 100% and why higher interest rates lift insurers' "
                 "profits. The two results must be kept apart, because underwriting is judged by the combined ratio alone. Regulators require capital "
                 "to cover future claims (Solvency II in the EU), and the return is judged against it."),
                ("Why price wars are dangerous", "Rivalry is high in motor and home, lines that renew every year and that customers compare on price "
                 "sites; it is lower in complex commercial risks. Because claims are known only later, an insurer that cuts its prices looks profitable "
                 "for a year and pays for it when the claims arrive. Power also sits with whoever controls distribution, agents, brokers and banks, and "
                 "with the repair shops and hospitals that set claim costs, while entry needs capital, licences and trust, so insurtechs usually enter "
                 "one niche backed by an established insurer. That is why the combined ratio is the first financial KPI of an insurer's Balanced "
                 "Scorecard (10.7.1)."),
            ],
            how=["In an insurance case, split the result into its two engines: underwriting, judged by the combined ratio (loss ratio + expense "
                 "ratio), and the investment income of the float. Quantify any shock on the combined ratio first, as worked example 2 does with a price "
                 "war; for an international question treat insurance as multidomestic (9.2.1) and choose the entry mode and the controls country by "
                 "country (9.3.1, 10.7.1)."],
            case=dict(name="Mapfre", ctx=[
                "Mapfre is Spain's largest insurer and a leader in motor and home insurance, and it is the course case for strategy in Latin America "
                "(module 10). In Spain it sells through its own network of offices and agents and through bank alliances (bancassurance), and online "
                "through Verti, its direct insurer; MAPFRE RE is its reinsurance arm. Latin America, with Brazil and Mexico among its largest markets, "
                "brings a large share of its premiums, and every country has its own regulator, capital rules, distribution channels and claim costs. "
                "In 2022–2023 repair-cost inflation pushed motor claims up across Spanish insurers, who raised their prices, while higher interest "
                "rates lifted their investment income. The case turns on how an insurer keeps the combined ratio under 100% in many different "
                "markets. The slides use worked example 2's figures as an illustrative Mapfre non-life book in one country."]),
            figs=[
                dict(case=True, t="Pricing risk: repair inflation takes the book to 100% until prices rise",
                     fig=B.ins_ratio("en"),
                     cap="Worked example 2's book as an illustrative Mapfre book, quarter by quarter: claim costs rise 8% in a year, premiums are "
                         "repriced only at renewal, then rise 6%.",
                     side=["Claims move first and prices follow at renewal: during the lag the loss ratio eats the 5-point margin, as in Spanish "
                           "motor insurance in 2022–2023."]),
                dict(case=True, t="The float: 4% of the book's revenue but 47% of its profit", fig=B.ins_float("en"),
                     cap="The same illustrative book's revenue and profit, split into underwriting and investment income on a €1,200m float earning 3%.",
                     side=["Keep the two engines apart: higher interest rates lifted the float's income after 2022, but they do not make an "
                           "underwriting loss acceptable."]),
                dict(case=True, t="Price war: premiums −5% push the combined ratio from 95% to 100%",
                     fig=B.ins_war("en"),
                     cap="Worked example 2 (c): a rival forces a 5% cut in premiums with the same claims and costs (illustrative).",
                     side=["Motor and home renew yearly and are compared on price; the answer is pricing by risk and a lower expense ratio, not "
                           "following the cut."]),
            ],
            trap="A combined ratio above 100% does not always mean a loss: long-tail insurers can live on investment income. But in the exam treat a "
                 "rising combined ratio as the first warning sign, and do not count investment income inside the underwriting result.",
            sm=["Combined ratio = loss ratio + expense ratio (67 + 28 = 95%): below 100% the insurer earns on underwriting, plus the float's income.",
                "Insurance is multidomestic: Mapfre adapts country by country and controls each one with its combined ratio."],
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
            kp="Oil and gas is not one business but three, each with its own profit formula. <b>Upstream</b> finds and extracts crude and earns the "
               "oil price minus its costs, <b>midstream</b> moves and stores it for a tariff, and <b>downstream</b> refines and sells it for a margin "
               "over the crude it buys; power has its own chain of generation, regulated grids and retail. The segment comes first in any analysis, "
               "because the same price shock helps one and hurts another.",
            rule="In energy, name the segment first: price, tariff or margin.",
            fig=B.nrg_frame("en"),
            ft="Oil and gas: three segments, three profit formulas",
            side=["Each column is one business with its own formula and its own reaction to a price cycle; below, a refinery's costs and the power chain."],
            cap="The three segments of oil and gas with their profit formula, how profit moves through a price cycle and their KPIs; below, the typical "
                "cost structure of a refinery and the power chain from generation to retail. The energy transition reshapes all of them.",
            pts=[
                ("Three businesses, three formulas", "Upstream earns (oil price − lifting cost) × barrels, minus the depreciation of the investment that "
                 "found and developed the field; midstream earns a tariff × the volume it moves or stores; downstream earns the refining margin, the "
                 "spread of products over crude, × the barrels it processes, plus the fuel margin of its service stations. The formulas explain why "
                 "one oil-price shock has opposite effects: it lifts upstream at once, barely touches a pipeline and can squeeze a refiner whose crude "
                 "rises faster than its products. An integrated group owns several segments that partly offset each other, which is one of the "
                 "reasons to integrate vertically (7.2.1)."),
                ("Upstream: a bet on the price", "Upstream is a price taker: crude and gas sell at world prices, so its only levers are cost and volume. "
                 "Most of its money is spent before the first barrel, on seismic surveys, dry wells, drilling and platforms, and that investment is "
                 "sunk. Two break-even prices follow. The cash break-even, the lifting cost, is the price below which it pays to shut the well; the "
                 "full-cycle break-even, lifting cost plus investment per barrel, is the price below which no new field should be approved. Between "
                 "the two the field keeps pumping but earns back nothing of its capital. New fields are judged by NPV under several price scenarios "
                 "(5.4.1), and the reserve replacement ratio says whether the company is living off its past."),
                ("Midstream and grids: paid for capacity", "Pipelines, storage terminals and electricity grids are infrastructure with very high fixed "
                 "costs, long lives and the economics of a natural monopoly, so they are paid by tariffs: a regulated return on the asset base, or "
                 "long take-or-pay contracts that pay whether the capacity is used or not. They earn on volume and on the rules, not on the commodity "
                 "price, which gives them stable cash flows and low risk. Their exposure is political and legal (PESTEL, 3.2.1): a regulator that "
                 "cuts the allowed return cuts their profit directly."),
                ("Downstream: the refining margin", "Crude is about 85% of a refiner's costs, so revenue and cost both move with the oil price and the "
                 "business lives on the spread between them. That refining margin is set by the supply and demand of products, diesel, gasoline and "
                 "jet fuel, not by the crude price itself: it collapses when demand falls and soars when products are short. Most other costs are "
                 "fixed, so each extra dollar of margin per barrel goes almost straight to profit across hundreds of thousands of barrels a day, "
                 "operating leverage (5.3.1) on the margin rather than on volume. Utilisation and complexity, the ability to turn cheaper crude into "
                 "more valuable products, decide which refiners earn most."),
                ("Forces and the transition", "Producers are price takers in a commodity market, so they compete on cost, not on price; the owners of "
                 "the resource, host governments and national oil companies, hold strong supplier power, and billions of capital with decades-long "
                 "paybacks keep entrants out. The long-term threat is substitutes (3.3.1): renewables, electric cars and heat pumps cut oil demand, "
                 "and EU carbon prices make every barrel dearer to burn. That is why energy cases are portfolio cases: refining and upstream as cash "
                 "cows that fund renewable question marks (BCG, 4.5.1), related diversification into power (7.3.1) and the ESG pressure on the whole "
                 "group (8.3.1)."),
            ],
            how=["In an energy case, name the segment and write its formula first: price, tariff or margin. Then move the variable the case gives "
                 "(an oil-price shock, a swing in the refining margin, a cut in the regulated return), quantify it with the segment's break-even or "
                 "with margin × throughput, and only then discuss the portfolio and the transition (BCG, 4.5.1; diversification, 7.3.1; ESG, 8.3.1)."],
            case=dict(name="Repsol", ctx=[
                "Repsol is Spain's largest oil and gas group and an integrated one. It produces oil and gas in several countries, runs five refineries "
                "in Spain (Cartagena, A Coruña, Bilbao through Petronor, Puertollano and Tarragona) with close to 0.9 million barrels a day of "
                "capacity, and sells fuel through one of the largest service-station networks in the country. In 2019 it became the first oil company "
                "to commit to net zero emissions by 2050, and since then it has grown its renewable power, its power and gas retail and its renewable "
                "fuels, which it began producing from waste at Cartagena. In 2022 it sold 25% of its upstream business to the US fund EIG, and that "
                "same year refining margins soared when the invasion of Ukraine left Europe short of diesel; Spain answered with a temporary windfall "
                "tax on energy companies. The case turns on how a group with three profit formulas pays for its transition. The dollars per barrel in "
                "the slides are illustrative, except the refining margins, which are approximate."]),
            figs=[
                dict(case=True, t="Three formulas: a barrel earns Repsol $30 upstream, $8 refining, $3 retail", fig=B.nrg_barrel("en"),
                     cap="One barrel through Repsol's chain with oil at $80: what each segment pays, spends and keeps (illustrative dollars per barrel).",
                     side=["Per barrel the upstream earns most, but only it is exposed to the crude price; refining earns a spread and the stations a "
                           "few cents a litre on volume."]),
                dict(case=True, t="Downstream: Repsol's refining margin jumped from $2 to $15 in 2022",
                     fig=B.nrg_margin("en"),
                     cap="Repsol's refining margin indicator in Spain (approximate) and what each dollar of margin is worth across its refineries "
                         "(illustrative arithmetic).",
                     side=["The crude price is passed through; product shortages set the margin, and at 0.9m barrels a day each dollar is worth about "
                           "$300m a year."]),
                dict(case=True, t="Upstream: a field pumps above $25 a barrel but invests only above $50", fig=B.nrg_field("en"),
                     cap="Profit per barrel of an illustrative field against the oil price: the cash break-even decides whether to pump, the full-cycle "
                         "break-even whether to invest.",
                     side=["Sunk investment decides only whether to invest again, not whether to keep pumping; selling 25% of the upstream to EIG "
                           "shared that capital risk."]),
            ],
            trap="Do not treat energy as one industry: an oil-price rise helps upstream, can squeeze refiners and leaves pipelines almost untouched. "
                 "Name the segment before the force or the trend.",
            sm=["Upstream = (price − lifting cost) × barrels; midstream = tariff × volume; downstream = refining margin × throughput.",
                "Repsol: 0.9m barrels a day, so $1 of refining margin ≈ $300m a year; a field pumps above its cash cost, invests above full cycle."],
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
            kp="A carmaker (OEM) designs, assembles and brands vehicles built mostly from systems bought from <b>Tier 1</b> suppliers, who buy parts "
               "and materials from <b>Tier 2</b>. Plants, R&amp;D and each new model are huge fixed investments, 50–60% of costs, so <b>volume and "
               "plant utilisation</b> decide whether the margin on each car becomes a profit, while spare parts, service and financing earn far more "
               "per euro than the car itself.",
            rule="In cars, follow the plant's utilisation and the profit after the sale.",
            fig=B.au_frame("en"),
            ft="The car hourglass and the profit pool per €100 of revenue",
            side=["Left, who sells to whom and what flows back; right, where the profit sits: new cars bring 75% of revenue but less than half of the "
                  "profit."],
            cap="The industry hourglass, an illustrative profit pool per €100 of revenue and the typical split between fixed and variable costs, drawn "
                "without a company.",
            pts=[
                ("An hourglass industry", "Many Tier 2 suppliers of steel, chemicals and chips sell to fewer Tier 1 suppliers of complete systems, "
                 "brakes, seats and electronics, who sell to a handful of carmakers; below them sit many dealers and millions of drivers and fleets. "
                 "The carmaker keeps design, final assembly and the brand and buys most of the value of the car, so its purchasing power and its "
                 "supplier relationships are a large part of its cost position. Power along the chain shifts: the chip shortage of 2021–2022 stopped "
                 "plants and showed how strong a concentrated supplier can be (five forces, 3.3.1), and the battery gives cell makers the same leverage."),
                ("Volume pays the plant and the platform", "Developing a model, tooling a plant and meeting safety and emission rules cost billions "
                 "before the first sale, so 50–60% of the costs are fixed and the cost per car falls steeply with volume, economies of scale (6.2.1) "
                 "in their purest form. Carmakers chase that scale by sharing platforms, common floors, axles, engines and electronics, across models "
                 "and brands, so that one development bill is spread over millions of cars; it is also why the industry consolidates and allies "
                 "(7.4.1, 7.5.1). The price of scale is rigidity: a platform or a plant built for one technology is hard to turn to the next."),
                ("Plant utilisation decides the margin", "A car plant typically breaks even at about 75–80% of its capacity. Below that, its fixed "
                 "costs are spread over too few cars and every car short of break-even costs its whole contribution: operating leverage (5.3.1) works "
                 "in both directions. Exit barriers are high, because plants employ thousands, unions and governments resist closures and the "
                 "machinery is dedicated, so capacity outlives demand and the industry carries chronic overcapacity. The answers are those of "
                 "break-even (5.2.1) and restructuring (7.6.1): add volume, share the plant with other models or partners, or cut capacity so that "
                 "the demand that is left fills it."),
                ("The profit after the sale", "Each car sold opens ten years or more of spare parts, repairs and maintenance, and often a loan or a "
                 "lease through the carmaker's own bank. These streams earn margins around 15% against a few per cent on the new car, so in the "
                 "illustrative pool new cars bring 75% of revenue but less than half of the profit. Dealers, franchised or paid a commission in the "
                 "newer agency model, own the relationship that feeds this pool. Electric cars need less maintenance, which shrinks it, while "
                 "connected software opens a new one of updates and subscriptions."),
                ("Forces and the electric shift", "Rivalry is high, with overcapacity, promotions and high exit barriers, and buyers compare and "
                 "negotiate at the dealer or buy in fleets. Electrification lowers the entry barrier, because an electric car has fewer parts and no "
                 "engine to master, and entrants with cheaper batteries press on price. The battery, a large share of an electric car's cost, becomes "
                 "a make-or-buy question (vertical integration, 7.2.1) often solved with joint ventures (7.4.1). Why a region wins in cars is a Diamond "
                 "question (3.4.1): supplier parks, skilled labour, demanding buyers and rivalry around the plants."),
            ],
            how=["In a car case, start from the plant and the platform: utilisation against break-even, and the volume over which development is "
                 "spread. Then look after the sale, at the profit pool of parts, service and finance, and only then at strategy: make or buy batteries "
                 "(7.2.1), alliances (7.4.1), restructuring an under-used plant (7.6.1) or the regional cluster (3.4.1)."],
            case=dict(name="Volkswagen Group", ctx=[
                "Volkswagen Group is Europe's largest carmaker, with brands that range from Skoda, SEAT and Cupra to Volkswagen, Audi and Porsche. From "
                "2012 it built most of its compact and mid-size cars on one shared platform, the MQB, so a Volkswagen Golf, an Audi A3, a SEAT León "
                "and a Skoda Octavia share their floor and much of what lies under it; SEAT's Martorell plant near Barcelona builds the León and the "
                "Cupra Formentor on it. Volkswagen Financial Services finances and leases a large part of the cars the group sells. The electric shift "
                "has tested its scale: in China, where it was long the market leader, it lost ground to cheaper local electric brands; it is building "
                "its own battery cells through PowerCo, with a plant in Sagunto (Valencia); and in December 2024 it agreed with its German unions to "
                "cut about 35,000 jobs by 2030 and reduce the capacity of its German plants. The case turns on how a carmaker whose profit rests on "
                "volume adjusts when the volume falls. The euros in the slides are illustrative."]),
            figs=[
                dict(case=True, t="Volume pays the platform: Volkswagen spreads one bill over four brands",
                     fig=B.au_platform("en"),
                     cap="Four Volkswagen Group compacts on the MQB platform, and an illustrative platform bill per car at three volumes.",
                     side=["Sharing the platform turns several brands' volumes into one: economies of scale that a single brand of that size "
                           "could not reach."]),
                dict(case=True, t="Plant utilisation: a plant at 60% loses money; Volkswagen cuts capacity",
                     fig=B.au_plant("en"),
                     cap="An illustrative plant before and after closing a line: the same 180,000 cars make a loss below break-even and a profit above it.",
                     side=["Cutting capacity lowers the fixed costs and the break-even, so the demand that is left fills the plant: restructuring "
                           "read through break-even."]),
            ],
            trap="Do not judge a carmaker by its margin on new cars alone: the cars already on the road feed parts, service and finance for ten years "
                 "or more. And an electric car needs less maintenance, which shrinks that pool.",
            sm=["Fixed 50–60% of costs: platforms spread development over volume; plants break even at about 75–80% utilisation.",
                "New cars ≈ 75% of revenue but under half of the profit. Volkswagen: one platform for scale, capacity cuts for utilisation."],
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
            kp="Pharma is a long, risky bet paid for by a few winners. A drug spends ten years or more in discovery, preclinical work and three phases "
               "of clinical trials before regulators approve it, and only then earns, under <b>patent</b>, until <b>generics</b> enter. With "
               "<b>70–80% fixed costs</b>, mostly R&amp;D, trials and the sales force, each approved drug must pay for the many that failed, and a "
               "company is worth its <b>pipeline</b> and the patent years it has left.",
            rule="Value a drug by its probability of success and the patent years it has left.",
            fig=B.ph_frame("en"),
            ft="A drug's life: timeline, attrition and annual cash flow",
            side=["Read it left to right: years of cash burn while molecules drop out, about ten years of sales under patent, then the cliff when "
                  "generics enter."],
            cap="A typical drug's timeline with the attrition at each stage, its illustrative annual cash flows and the industry's split between fixed "
                "and variable costs.",
            pts=[
                ("A long, risky pipeline", "Of about 10,000 molecules screened, a few hundred reach preclinical tests, about five enter clinical trials "
                 "and one is approved. Phase I tests safety, Phase II efficacy and Phase III the effect on thousands of patients, and each phase has "
                 "its own probability of success, lowest in Phase II. All of it is paid before any revenue, so a company needs a portfolio of projects "
                 "at different stages, and the ADL matrix (4.7.1) suits it well, because every drug has a clear life cycle."),
                ("Fixed costs and very high gross margins", "R&amp;D and trials, regulatory work, the sales force and certified plants make 70–80% of "
                 "the costs fixed, while the variable cost of a dose, the active ingredient, packaging and distribution, is small. Once a drug is "
                 "approved its gross margin is very high and every extra sale is almost pure contribution, the operating leverage of 5.3.1 at its most "
                 "extreme. The same structure explains why large drug makers spend 15–20% of their sales on R&amp;D and why a few blockbusters carry "
                 "the whole company."),
                ("Patent life and the cliff", "A patent runs about 20 years from filing, but filing happens early in development, so a drug usually "
                 "reaches the market with about ten years of protection left. When the patent expires, generic copies sold on price take most of the "
                 "sales within a year: the patent cliff. Branded and generic makers are therefore two strategic groups with opposite models, "
                 "innovation against cost. A company whose sales rest on a few drugs near expiry has a revenue gap that it must fill before the cliff, "
                 "with launches, licences or acquisitions."),
                ("Valuing the pipeline: risk-adjusted NPV", "A drug in development is not worth its sales if approved: it is worth those sales times "
                 "its probability of success, minus the cost still to be spent. A Phase II drug with a 15% chance, €300m still to spend and a value "
                 "of €2.5bn if approved is worth 0.15 × 2,500 − 300 = €75m (NPV, 5.4.1). The same logic decides the deals: licensing or co-developing "
                 "shares the risk and the profit with a partner (alliances, 7.4.1), and buying a biotech buys its probabilities at a price (M&amp;A, "
                 "7.5.1) that is only worth paying if the risk-adjusted sales justify it."),
                ("Who sets the price", "Under patent, rivalry is about innovation, not price, and entry is hard: scale in R&amp;D, approvals and sales "
                 "forces protect the incumbents, while biotech start-ups enter through science and then partner or sell. The strongest force is the "
                 "buyer: in Europe national health systems act as single buyers that set prices and reimbursement, and in the United States insurers "
                 "and benefit managers negotiate hard. Suppliers of active ingredients are concentrated in Asia, and the substitutes are other "
                 "therapies and, after expiry, generics. Patients, payers and regulators make stakeholder management (2.3.1) part of the strategy."),
            ],
            how=["In a pharma case, place each drug on its life: its phase and probability of success, or the patent years it has left. Value "
                 "pipeline decisions with a risk-adjusted NPV (5.4.1), check whether a patent cliff opens a revenue gap, and only then choose how to "
                 "fill it: develop, license or partner (7.4.1), or buy (7.5.1)."],
            case=dict(name="Pfizer", ctx=[
                "Pfizer is one of the world's largest pharmaceutical companies, and its recent history shows every stage of a drug's life. Lipitor, "
                "the cholesterol drug it launched in 1997, became the best-selling drug in the world, with sales of about $13bn a year at its peak; "
                "its US exclusivity ended at the end of 2011 and generics took most of its sales within a year. In 2020 Pfizer developed a COVID "
                "vaccine with the German biotech BioNTech in under a year, sharing costs and profits, and with the vaccine and its Paxlovid pill its "
                "revenue reached about $100bn in 2022 before falling to about $58bn in 2023 as demand faded. With several large drugs losing "
                "exclusivity before 2030, it bought the cancer biotech Seagen for about $43bn in 2023. The case turns on how a company that lives on "
                "patents keeps its revenue when they expire. The figures in the slides are approximate."]),
            figs=[
                dict(case=True, t="Patent cliff: Lipitor lost 60% of its sales in the first year of generics", fig=B.ph_lipitor("en"),
                     cap="Lipitor's worldwide sales before and after its US exclusivity ended in November 2011 (approximate).",
                     side=["Fourteen years of exclusivity built the best-selling drug in the world; one year of generics took most of it: the "
                           "framework's cliff, in real sales."]),
                dict(case=True, t="Share the risk: the BioNTech deal took Pfizer to $100bn, then faded", fig=B.ph_covid("en"),
                     cap="Pfizer's revenue by year, split into its COVID products and everything else (approximate).",
                     side=["Sharing risk and profit with BioNTech brought a drug to market in under a year; a pandemic product makes a peak, not a "
                           "lasting franchise."]),
                dict(case=True, t="The revenue gap: Pfizer bought Seagen to replace sales losing patents", fig=B.ph_gap("en"),
                     cap="Sales at stake by 2030 against the risk-adjusted sales Seagen was expected to bring (approximate).",
                     side=["Risk-adjusted sales are sales × probability of success: buying a pipeline buys those probabilities now instead of "
                           "in ten years."]),
            ],
            trap="Do not value a pipeline drug as if it were already approved: multiply by the probability of success of its phase. And a patent runs "
                 "about 20 years from filing, so only about ten years of protected sales are left at launch.",
            sm=["About 10,000 molecules for one approved drug; 70–80% fixed costs; about ten years of patent, then generics take ≈ 80% of sales.",
                "Pfizer: Lipitor's cliff (−60% in a year), a peak shared with BioNTech, Seagen bought to fill the exclusivity gap."],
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
            kp="Stores, supermarkets and restaurants sell through outlets whose sales follow one formula, <b>footfall × conversion × average "
               "ticket</b>, and whose costs are dominated by three lines: the product, the staff and the rent. What is left of each euro is thin, so "
               "profit comes from selling more per store and from turning the stock quickly. The business model, <b>own stores, franchise or "
               "marketplace</b>, then decides who keeps that margin and who carries the risk.",
            rule="In retail, split sales into footfall, conversion and ticket before proposing anything.",
            fig=B.rt_frame("en"),
            ft="Store economics: the sales tree and where €100 of sales go",
            side=["The tree says where a store's sales come from, the bars how little of each euro is left in each format, and the boxes below who "
                  "keeps that margin."],
            cap="The sales tree of one store; where €100 of sales typically go in a supermarket, a fashion store and a restaurant (approximate); and "
                "the three ways to organise the business.",
            pts=[
                ("The sales tree", "Sales per store are footfall × conversion × average ticket, and the chain's sales are that figure × the number of "
                 "stores, plus online. The split matters because each branch has its own drivers: footfall depends on location, brand and opening "
                 "hours, conversion on staff, stock on the shelf and queues, and the ticket on the basket, upselling and bundles. It is the revenue "
                 "side of the profit tree (5.1.1). Growth must also be read in two parts: like-for-like sales in the same stores, the sign of a "
                 "healthy concept, and sales from new stores, which can hide a concept in decline."),
                ("Where each euro goes", "The product is the largest cost, and its share defines the format. A supermarket sells goods that cost about "
                 "three quarters of the price; a fashion chain that designs its own collections keeps a gross margin above half; a restaurant spends "
                 "about 30% on food and another 30% on staff, the prime cost that must stay under 60–65% of sales. Staff and rent are largely fixed "
                 "for each store, so once a store is open its margin moves with its sales, the operating leverage of 5.3.1 at store level. A store "
                 "pays its way when its contribution covers its rent and staff (break-even, 5.2.1), the test for opening or closing one."),
                ("Margin × speed: the KPIs", "A thin margin is not a weak business if the stock turns fast. The profit earned on the stock a retailer "
                 "holds is its margin on each euro times the number of times that stock is sold in a year, so a supermarket that keeps a few cents per "
                 "euro can earn as much on its capital as a fashion chain that keeps twelve. The KPIs follow from this: like-for-like sales, sales per "
                 "square metre, gross margin and markdowns, stock turns, waste in fresh food, and rent as a share of sales. And because shoppers pay at "
                 "the till while suppliers are paid weeks later, a fast-turning retailer runs on negative working capital: its suppliers fund the "
                 "shelves."),
                ("Own stores, franchise or marketplace", "With own stores the chain keeps the whole store margin and carries the "
                 "rent, the staff and the stock. A franchise splits it: the franchisee invests in and runs the store, and the franchisor earns a royalty "
                 "on sales plus rent or fees, a smaller but steadier income on far less capital, which is also why franchising is an entry mode abroad "
                 "(9.3.1). A marketplace sells other sellers' goods for a commission and logistics fees and holds no stock, the platform model of "
                 "8.2.1. The choice decides who carries the risk, and hides the chapter's trap: a franchisor's revenue is not the network's sales."),
                ("Thin margins and the ways out", "The five forces (3.3.1) press on every format. Rivalry is intense in fragmented "
                 "markets with constant promotions, shoppers compare prices on every street and online at no switching cost, and substitutes keep "
                 "coming: online shops, cooking at home, second-hand clothes. Landlords of prime sites and delivery apps hold real supplier power. A "
                 "retailer earns above the average with a cost gap built across its value chain (4.2.1), with sourcing, logistics and stores run for "
                 "cost, or with a differentiation shoppers pay for (6.1.1), such as fast fashion or the experience of a place; either must rest on "
                 "resources rivals cannot copy quickly (VRIO, 4.3.1)."),
            ],
            how=["In a retail or restaurant case, start with the sales tree and say which branch moved (footfall, conversion or ticket) and whether "
                 "growth is like-for-like or from new stores. Then place the format's cost structure, check the store's break-even and its stock turns, "
                 "and say who keeps the margin, own stores, franchise or marketplace, before proposing a strategy."],
            case=dict(name="Mercadona", ctx=[
                "Mercadona is Spain's largest supermarket chain, with about 1,600 stores in Spain, a network in Portugal since 2019 and roughly a "
                "quarter of Spanish grocery sales. In 1993 it dropped promotions for a policy of everyday low prices, “Siempre Precios Bajos”, and it "
                "fills a large share of its shelves with its own brands, such as Hacendado, Deliplus and Bosque Verde, made by long-term suppliers it "
                "calls “totaler”. It carries a narrower assortment than its rivals, employs more than 100,000 people on permanent contracts and serves "
                "online orders from dedicated warehouses, the “colmenas”. With sales of close to €40bn a year, it keeps a net margin of only a few "
                "percent. The case turns on how a retailer that keeps a few cents of each euro builds such a large and steady profit. The figures per "
                "store, per €100 and per stock turn in the slides are rounded and illustrative."]),
            figs=[
                dict(case=True, t="Sales tree: almost every Mercadona visitor buys, so it grows on visits", fig=B.rt_tree("en"),
                     cap="An illustrative fashion store and Mercadona store, from visitors to buyers to sales a day, and what one more point of "
                         "conversion is worth in each.",
                     side=["In a supermarket conversion is close to 100%, so the levers are the weekly visit and the size of the basket; a fashion "
                           "store, converting about 20%, works on conversion."]),
                dict(case=True, t="Margin × speed: €3.50 per €100 turned 20 times beats €12 turned 4 times",
                     fig=B.rt_euro("en"),
                     cap="Profit a year on €100 of stock is margin × turns, the area of each rectangle: Mercadona against a typical fashion chain "
                         "(illustrative).",
                     side=["A thin margin earned twenty times a year on the same stock beats a fat one earned four times; shoppers pay before "
                           "suppliers are paid, so the stock funds itself."]),
                dict(case=True, t="A cost gap: low prices and own brands take cost out of Mercadona's chain", fig=B.rt_edlp("en"),
                     cap="Three choices Mercadona made and the costs each removes from its value chain (the mechanism, without figures).",
                     side=["Each choice removes a cost the shopper does not value; the savings fund low prices that bring the weekly shop back, which "
                           "feeds the sales tree of the first slide."]),
            ],
            trap="Do not mix a franchisor's revenue with the network's sales: the franchisor books only royalties, fees and rent. And do not read a "
                 "thin margin as a weak business before checking how fast the stock turns.",
            sm=["Sales per store = footfall × conversion × ticket; a restaurant keeps ≈ 10% of sales after prime cost (≈ 60%) and rent (≈ 9%).",
                "Profit on stock = margin × turns: Mercadona keeps ≈ €3.50 per €100 but turns its stock ≈ 20 times a year (illustrative)."],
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
            kp="Media businesses pay a large fixed cost to create content or build a platform and almost nothing to serve one more reader, viewer or "
               "order, so <b>scale</b> decides profit. What changes from one model to another is <b>who pays</b>: advertisers in the press, "
               "subscribers in streaming, and both sides of the market in a platform, which keeps a <b>take rate</b> on each transaction.",
            rule="In media, ask who pays and how the fixed cost is spread.",
            fig=fig_media(),
            ft="Media economics: who pays, and how the fixed cost is spread",
            side=["Each column is one model: the arrows show who pays whom, the bar how its costs split, and the last line the KPIs that decide it."],
            cap="Press, streaming and a delivery platform side by side: the money flows, a typical cost structure (approximate) and the main KPIs; "
                "the platform figures are per order and illustrative.",
            pts=[
                ("A fixed cost spread over the audience", "A newsroom, a film or a platform's software costs the same whether ten thousand or ten "
                 "million people use it, and serving one more costs almost nothing. Average cost therefore falls with every new reader, member or "
                 "order, and the largest player can spend more on content and still charge less per head: economies of scale that push these markets "
                 "towards a few leaders, which is why relative share matters (BCG, 4.5.1). The other side is operating leverage (5.3.1): when the "
                 "audience shrinks the fixed cost stays, and losses mount fast."),
                ("Who pays: three revenue models", "The press sells readers to advertisers: circulation sets the price of the space, the cover price "
                 "is often below the variable cost to buy volume, and the copy perishes overnight. Streaming charges subscribers a monthly fee, so "
                 "revenue is subscribers × ARPU, and a subscriber can leave with one click. A platform charges both sides, a commission to the seller "
                 "and a fee to the buyer, and keeps only its take rate of the gross value that passes through it (8.2.1). Many firms now mix the "
                 "models, adding advertising to subscriptions or subscriptions to news, because a second payer lowers the price the first one sees."),
                ("The KPIs that decide", "In subscription the equation is subscribers × ARPU, minus churn: the share that leaves each month is the leak "
                 "that new content and new subscribers must refill, and the cost of acquiring a subscriber must stay below its lifetime value (5.5.1). "
                 "Content spend over revenue shows how far the fixed cost has been diluted. In the press the numbers are paid circulation, digital "
                 "subscribers and advertising yield; in a platform, orders, gross merchandise value, take rate and contribution per order, the unit "
                 "economics that show whether growth earns or burns money (worked example 4)."),
                ("Forces and threats", "The five forces (3.3.1) explain why few media firms earn well. Rivals fight for the same hours of attention, "
                 "buyers cancel or switch apps at no cost, and suppliers with must-have content, studios and sports leagues, capture much of the value; "
                 "free substitutes, social media, video platforms and games, cap the price. Entry is cheap for a website and very expensive for a "
                 "global content library or a city-by-city delivery network protected by network effects. Technology keeps redrawing the industry, "
                 "which is why press cases are about strategy in decline (life cycle, 6.6.1) and streaming cases about digital business models (8.1.1)."),
            ],
            how=["In a media case, say first who pays and write the revenue formula: audience × advertising yield, subscribers × ARPU, or orders × "
                 "take rate. Then set the fixed cost against the scale it is spread over, and judge growth by its unit economics (5.5.1): churn against "
                 "acquisition cost in a subscription, contribution per order in a platform."],
            case=dict(name="Netflix", ctx=[
                "Netflix, the course case for digital business models (M6), was founded in 1997 to rent DVDs by post, started streaming in 2007 and "
                "launched its first major original series, House of Cards, in 2013. It now streams in almost every country and had more than 300 "
                "million paid memberships at the end of 2024. It spends about $17bn a year in cash on content, from global hits to local productions "
                "such as the Spanish Money Heist (La casa de papel), and has added an ad-supported plan (November 2022), a charge for accounts shared "
                "outside the household (from 2023) and live events. From 2025 it stopped reporting its number of members and asked to be judged on "
                "revenue and operating margin. The case turns on a fixed-cost model: what happens to profit when a content bill that stops growing is "
                "spread over more and more members. The figures in the slides are rounded from its annual reports and approximate."]),
            figs=[
                dict(case=True, t="A fixed cost: Netflix's content bill fell from 70% to 45% of revenue", fig=B.md_scale("en"),
                     cap="Netflix's revenue and content cash spend in 2019, 2021 and 2024, and what they mean per member (approximate, rounded from "
                         "its annual reports).",
                     side=["Content spend stopped growing while members kept coming, so the content cost per member fell by a third and the "
                           "operating margin doubled: scale at work."]),
                dict(case=True, t="Who pays: Netflix adds advertisers to members × ARPU", fig=B.md_rev("en"),
                     cap="Netflix's revenue as members × ARPU, with the levers it pulled on each branch and the leak it fights (approximate).",
                     side=["Paid sharing and the ad plan add members, price rises and advertising lift ARPU; churn is the leak that new shows and "
                           "live events must refill."]),
            ],
            trap="Do not read a platform's gross merchandise value as its revenue: it keeps only its take rate. And do not read subscriber growth as "
                 "profit: with a fixed content bill, what matters is the cost per member and the churn.",
            sm=["Who pays decides the model: advertisers (press), subscribers × ARPU − churn (streaming), take rate per order (platform).",
                "Content is a fixed cost: Netflix's fell from ≈ 70% to ≈ 45% of revenue as members grew, and its margin doubled."],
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
            title="Components, plant, channel and service: the economics of an industrial maker",
            kp="An industrial maker buys components, assembles them in a plant and sells through professionals: distributors stock the units and "
               "installers recommend, fit and service them, so the end customer rarely chooses the brand (a <b>B2B2C</b> chain). Purchased components "
               "are the largest cost and most of the cost is variable, so a price cut eats the margin fast. The lasting advantage comes from the "
               "<b>channel</b> and the <b>service</b> behind the product, not from the box itself.",
            rule="In B2B, analyse the channel as the customer and defend the margin with service, not price.",
            fig=B.ind_frame("en"),
            ft="Industrial B2B2C: the value system and where €100 of sales go",
            side=["The brand is chosen two links before the end customer, so the plant's real customers are the installers it trains and serves; "
                  "the bar shows why a price cut hurts."],
            cap="The value system of an industrial maker that sells through professionals and its typical cost structure per €100 of sales, drawn "
                "without a company: the case below fills it in.",
            pts=[
                ("Who buys: the channel chooses the brand", "In a B2B2C chain the end customer buys comfort, safety or a lower bill and relies on a "
                 "professional to choose the equipment. Distributors hold stock and give credit; installers recommend the brand, fit it and answer for "
                 "it when it fails, so their trust decides what gets sold. This changes how every tool of the course is applied: in the five forces "
                 "(3.3.1) buyer power is measured at the distributors and installers, in the customer perspective of the Balanced Scorecard (10.7.1) "
                 "their satisfaction is the indicator, and the marketing budget goes to training and loyalty programmes for professionals rather than "
                 "to consumer advertising."),
                ("Revenue: units, then the installed base", "Revenue starts with units sold to distributors and installers at a price that must leave "
                 "each of them a margin, so the maker's price is set backwards from the installed price the end customer accepts. Spare parts, warranty "
                 "and paid service, maintenance contracts and training follow for the life of each unit, and they earn higher margins than the unit "
                 "itself. Selling service on the installed base, often called servitisation, makes revenue steadier and ties the installer to the "
                 "brand, because the maker that supports him best is the one he keeps recommending."),
                ("Costs: a buyer of components", "Purchased components and materials take about 55% of sales, direct labour about 10% and "
                 "logistics and warranty about 5%, so roughly 70% of the cost moves with each unit; plant overheads, R&amp;D and the sales and installer "
                 "programme add about 20% of fixed cost and leave a margin near 10%. With so much variable cost, operating leverage (5.3.1) is moderate, "
                 "but price becomes a dangerous lever: each euro of discount comes straight out of a contribution of about 30%. A 20% price cut leaves a "
                 "third of the contribution per unit, so volume would have to triple just to stand still (break-even, 5.2.1; worked example 5). "
                 "Purchasing, plant utilisation and a lean range are the cost levers."),
                ("KPIs: lead time, quality, the network", "Because the advantage sits in the channel, the indicators that decide "
                 "are the ones installers feel: lead time and on-time delivery, warranty claims per 100 units, spare parts in stock, the number of "
                 "certified installers and their loyalty, together with plant OEE and the share of revenue from service. A trained, certified and loyal "
                 "installer network is valuable, rare, slow to imitate and organised around the firm, so it passes the VRIO test (4.3.1) where the "
                 "product alone would not. These indicators belong in the control system (10.6.1): measuring a subsidiary only on units sold rewards "
                 "discounts and neglects the network that creates the margin."),
                ("The forces that squeeze the margin", "Suppliers are strong, because compressors and other key components come from a few global makers "
                 "and make up most of the cost. Distributors are concentrated and negotiate, while installers are fragmented but decide the brand. Large "
                 "groups from lower-cost countries enter with scale and prices well below the local makers', and regulation moves demand both ways: "
                 "subsidies for efficient equipment pull it, new refrigerant and efficiency rules force redesigns. The course's answer is "
                 "differentiation (6.1.1) on what rivals cannot copy quickly, the network and the service, rather than matching their price; abroad the "
                 "same advantage has to be rebuilt market by market (9.2.1, 9.3.1), because a channel does not travel with the product."),
            ],
            how=["In an industrial case, draw the value system and name who chooses the brand. Then test any price move with the cost structure "
                 "(contribution per unit before and after, as in worked example 5), show with the channel KPIs where the advantage lies, and conclude "
                 "with the strategy that protects the margin (differentiation, 6.1.1) and the indicators that will control it (10.6.1, 10.7.1)."],
            case=dict(name="Termoibérica", ctx=[
                "Termoibérica is the teacher's class case, a fictional company built for the course. It makes air-source heat pumps and ventilation "
                "units in Paterna (Valencia) and in 2023 sold €184m with 920 staff and a 9.8% operating margin, above the European industry average. "
                "Its edge is a reliable product designed for the Mediterranean climate and a network of 1,400 installers in Spain and Portugal that it "
                "trains, certifies and keeps loyal with a points programme: 92% of its sales go through these installers and professional "
                "distributors, and end customers hardly know the brand. Compressors and heat exchangers are bought from Asian and European suppliers. "
                "With 23% of the Iberian market and Japanese and Chinese groups entering with prices about 20% lower, the board decided to grow in "
                "Mexico, Chile and Morocco, and two years later all three operations were losing money. The case turns on whether an advantage built "
                "in the channel can be carried to other countries. The unit price and costs of the second slide are the assumptions of worked "
                "example 5, not figures from the case."]),
            figs=[
                dict(case=True, t="Who buys: installers and distributors bring 92% of Termoibérica's sales", fig=B.ind_chain("en"),
                     cap="Who chooses the brand at Termoibérica: the share of sales that goes through professionals and what keeps its 1,400 "
                         "installers recommending it (the class case, 2023).",
                     side=["The 1,400 installers, not the homeowners, choose the brand; the training, points and service loop with them is what rivals "
                           "20% cheaper cannot copy quickly."]),
                dict(case=True, t="Costs: matching a 20% price cut would take three times the volume", fig=B.ind_price("en"),
                     cap="Contribution per heat pump today and at a 20% lower price, and the units needed to earn the same €48m (assumptions of worked "
                         "example 5).",
                     side=["With 70% variable cost a 20% discount cuts the contribution by two thirds; tripling volume in a market where it already "
                           "holds 23% is not credible."]),
                dict(case=True, t="KPIs: installers and lead time track Termoibérica's margin by market",
                     fig=B.ind_kpi("en"),
                     cap="Four indicators of the case's Exhibit 1 for 2026, by market: the network and service indicators move with the margin.",
                     side=["The product is the same everywhere; what did not travel is the channel: few certified installers, long lead times and more "
                           "warranty claims abroad."]),
            ],
            trap="Do not analyse the end consumer as the buyer in a B2B2C industry: in the five forces and in the customer perspective of the "
                 "Balanced Scorecard, the installers and distributors are the customers whose power and satisfaction you measure.",
            sm=["B2B2C: the installer chooses the brand; components ≈ 55% of sales, ≈ 70% variable cost, margin ≈ 10%.",
                "A 20% price cut needs 3× the volume: defend the margin with channel and service (Termoibérica: 92% of sales via installers)."],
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
            kp="Construction and real estate are a chain of contracts. The <b>developer</b> buys the land, funds the project and sells or leases the "
               "asset; the <b>general contractor</b> builds it for a fixed price and carries the execution risk; subcontractors, designers and suppliers "
               "serve them, and the town hall grants the permits. Whoever carries a risk should be paid for it, so every case asks where the risk sits "
               "and where the margin sits. Public-sector cases add a different goal: the best <b>outcome per euro</b> of a fixed budget.",
            rule="In construction, follow who carries the risk; in the public sector, follow the budget constraint.",
            fig=B.con_frame("en"),
            ft="The contract web, a new home's price and the public-sector frame",
            side=["Money flows down the contract web and risk flows with it: the contractor and the subcontractors, paid last, carry the execution "
                  "risk for the thinnest margins."],
            cap="Left: the contracts of a building project; right: where the price of a new home typically goes (approximate); bottom: the frame for "
                "public-sector cases. No company is drawn: the case below fills the frame in.",
            pts=[
                ("A chain of contracts", "A building project links firms that each take one slice of the work and one slice of the risk. The developer "
                 "carries the market risk, because it buys land years before it knows the sale price. The general contractor carries the execution "
                 "risk under a fixed price; subcontractors in each trade carry their own and are usually paid last; architects and engineers sell "
                 "hours and answer for the design; banks lend against pre-sales and the asset; the town hall sets the timing through permits. Reading "
                 "a case means placing each firm in this web and asking who absorbs a delay, a cost overrun or a fall in prices, because the margin "
                 "each one earns should match the risk it carries."),
                ("Where the money goes", "In a new home, land takes about 30% of the price, construction about 45%, soft costs such as design, permits "
                 "and insurance about 8%, finance and sales about 5%, and the developer keeps about 12%. The contractor's own margin is a thin 3–5% of "
                 "its price, architects charge 2–10% of the project cost, and cement and brick makers are often local monopolies because heavy "
                 "materials do not travel far. The developer earns more because it carries the land and market risk, and its result is judged on the "
                 "capital it ties up, with the IRR and the margin on cost (5.4.1), while buyers' down payments and pre-sales fund part of the works."),
                ("Fixed price: the contractor's margin", "The general contractor agrees a price before it knows its final cost, so every overrun in "
                 "materials, labour, delays or design errors comes out of a margin of a few percent. Its forces (3.3.1) are hard: public tenders "
                 "decided mostly on price, powerful clients that pay late, local cement suppliers and scarce skilled subcontractors. It lives on volume, "
                 "a large backlog and cash: clients' advances finance the works, which is why large contractors run high financial leverage and why a "
                 "slowdown in new orders soon becomes a cash problem. Contingencies in the bid, price-revision clauses and joint ventures for large "
                 "projects (7.4.1) are the ways to share the risk."),
                ("Concessions and the cycle", "Some builders move up the chain. In a concession, a form of public-private partnership, the firm finances "
                 "and builds an asset such as a toll road and then collects its revenue for decades. Its value is the NPV of those cash flows (5.4.1), "
                 "large and steady if traffic grows, which makes concessions far more profitable than building, but exposed to traffic, interest-rate "
                 "and regulatory risk. The whole sector moves with the macro cycle (PESTEL, 3.2.1): interest rates set the cost of every mortgage and "
                 "project loan, booms lift every player, recessions let developers with cash buy land cheaply, and a jump in material prices can wipe "
                 "out fixed-price contracts signed before it."),
                ("The public-sector frame", "When the client is a public administration, the goal is not profit but a policy outcome, such as waiting "
                 "days, coverage or emissions, per euro of a fixed budget. The course frame starts from the market (target citizens, providers, "
                 "benchmarks with other regions), the capabilities (infrastructure, its peak capacity and utilisation, and staff), the incentives and "
                 "actions, and the funding with its constraint (taxes, user fees, EU funds, debt). Delivery can be direct, through a tender with a fixed "
                 "budget or outcome-based payments, or through a public-private partnership. Objectives must be SMART (2.2.1), the stakeholder map "
                 "(2.3.1) shows who must agree, and worked example 6 applies the whole frame to a waiting list."),
            ],
            how=["In a construction case, draw the contract web and say who carries each risk before judging any margin: the developer on its land "
                 "and sales (IRR, 5.4.1), the contractor on its fixed price (margin, backlog, cash), the concessionaire on traffic. In a public case, "
                 "write objective → funding constraint → delivery → outcome per euro, and make every proposal say where the money comes from."],
            case=dict(name="Ferrovial", ctx=[
                "Ferrovial is a Spanish-born infrastructure group that builds and runs roads, airports and other infrastructure in Europe and North "
                "America. Its construction arm, which includes Budimex in Poland and Webber in Texas, brings most of the group's revenue at margins of "
                "a few percent. Most of its value lies in toll-road concessions it financed, built and now operates for decades: the 407 ETR, an "
                "electronic toll highway north of Toronto leased for 99 years from 1999, in which it holds a stake of over 40%, and managed lanes in "
                "Texas, Virginia and North Carolina whose tolls rise with congestion. It sold most of its stake in Heathrow airport in 2024, moved its "
                "corporate seat to the Netherlands in 2023 and listed in New York in 2024, close to where most of its toll roads are. The case turns "
                "on where profit sits in the construction chain: with the builder who carries the execution risk for a thin margin, or with the owner "
                "of the asset who collects its cash flows for decades. The shares, margins and cash flows in the slides are approximate or "
                "illustrative."]),
            figs=[
                dict(case=True, t="Where the money goes: toll roads earn Ferrovial over half its profit",
                     fig=B.con_pool("en"),
                     cap="Ferrovial per €100 of revenue: what each business sells and what it earns (an illustrative split with approximate margins, "
                         "in the order of its recent accounts).",
                     side=["Building carries the execution risk for about 3–4%; owning the road carries traffic risk and earns most of the profit, "
                           "which is why Ferrovial put its capital there."]),
                dict(case=True, t="Fixed price: a 4% cost overrun wipes out the construction margin", fig=B.con_fixed("en"),
                     cap="An illustrative €100m fixed-price contract at a construction margin like Ferrovial's: the margin as budgeted and with cost "
                         "overruns of 2% and 4%.",
                     side=["With a 3.5% margin the contractor has no room for error, so it prices contingencies, negotiates revision clauses and "
                           "shares large projects in joint ventures."]),
                dict(case=True, t="Concessions: like the 407 ETR, build once and collect tolls for decades", fig=B.con_toll("en"),
                     cap="Illustrative cash flows of a toll-road concession: four years of investment, then rising tolls, valued with IRR and NPV.",
                     side=["The value rests on decades of traffic: 20% less traffic turns an NPV of +€15m into −€5m, the risk the concessionaire is "
                           "paid to carry."]),
            ],
            trap="In a public-sector case do not maximise profit or revenue: the objective is a policy outcome (waiting days, coverage, emissions) per "
                 "euro of a fixed budget, and every proposal must say where the money comes from.",
            sm=["New home: land ≈ 30%, construction ≈ 45%, developer ≈ 12%; the contractor carries the execution risk for 3–5%.",
                "Ferrovial: profit sits in concessions, not in building. Public case: objective → funding → delivery → outcome per euro."],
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


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u11-airlines': 'Seats on a flight cost almost the same full or empty. Profit depends on the load factor and the yield (revenue per passenger-km) against the CASK (cost per seat-km); their ratio, the break-even load factor, says whether the airline earns money.',
    'u11-logistics': 'Logistics sells capacity that costs almost the same full or half-empty. Asset-heavy carriers have about 70% fixed costs, so profit is utilisation; asset-light forwarders earn a spread. The last mile is the costliest leg.',
    'u11-banking': 'A bank earns net interest income (loan rate minus deposit rate) plus fees. Profit is what remains after operating costs (cost-to-income ratio) and loans never repaid (cost of risk), judged against required capital.',
    'u11-insurance': "An insurer pools risks and invests premiums (the float) until claims are paid. It earns twice: on underwriting when the combined ratio (claims plus expenses over premiums) is below 100%, and on the float's investment income.",
    'u11-energy': 'Oil and gas is three businesses: upstream earns oil price minus costs, midstream a tariff, downstream a refining margin; power has generation, regulated grids and retail. Name the segment first, as one price shock helps one and hurts another.',
    'u11-automotive': 'A carmaker (OEM) assembles systems bought from Tier 1 suppliers, who buy from Tier 2. Plants, R&D and models are 50 to 60% of costs, so volume and utilisation decide profit, while parts, service and financing earn more per euro than the car.',
    'u11-pharma': 'A drug takes ten or more years of discovery and three clinical phases before approval, then earns under patent until generics enter. With 70 to 80% fixed costs, each winner pays for many failures, and a company is worth its pipeline and remaining patent years.',
    'u11-retail': 'Outlet sales = footfall × conversion × average ticket, and costs are mainly product, staff and rent, leaving thin margins. Profit comes from selling more per store and turning stock fast; the model (own, franchise, marketplace) decides who keeps the margin.',
    'u11-media': 'Media pay a large fixed cost to create content or a platform and almost nothing per extra user, so scale decides profit. The models differ in who pays: advertisers, subscribers, or both sides of a platform that keeps a take rate.',
    'u11-industrial': 'An industrial maker buys components, assembles them and sells through distributors and installers, so the end customer rarely chooses the brand (B2B2C). Components are the largest, mostly variable cost, so a price cut eats margin fast; the lasting edge is channel and service.',
    'u11-construction': 'Construction is a chain of contracts: the developer funds and sells, the contractor builds at a fixed price and carries execution risk, and others serve them. Whoever carries a risk should be paid for it. Public cases aim at the best outcome per euro of a fixed budget.',
}
