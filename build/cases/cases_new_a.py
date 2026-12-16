"""New exam-style cases (batch A), written for this page in the style of the Termoibérica class case.
All companies, people and figures are fictional.

    qz-n01 Bruma Café        competitive strategy: five forces, generic strategies, Bowman, blue ocean   (units 6, 3)
    qz-n02 Nordvía Bikes     going abroad: ADDING, CAGE, internationalisation matrix, entry modes, NPV   (units 9, 5)
    qz-n03 Grupo Cendal      portfolio: BCG, McKinsey/GE, ADL, value chain, VRIO, restructuring         (units 4, 7)
    qz-n04 Olla Viva         startup: Lean Startup, unit economics, Business Model Canvas, stakeholders  (units 2, 5)
    qz-n05 Brío Fitness      profit tree, break-even, operating leverage, cost leadership, life cycle    (units 5, 6)
"""
import math

from svg import Svg, text_width, C
from working import WORK, STEP


# ------------------------------------------------------------------ html helpers
def T(rows, head, num=()):
    return ('<div class="tbl"><table><thead><tr>' +
            "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
            "</tr></thead><tbody>" +
            "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>"
                    for r in rows) +
            "</tbody></table></div>")


def P(s):
    return "<p>%s</p>" % s


def UL(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def H(s):
    return "<h4>%s</h4>" % s


def RECO(s):
    return '<p class="reco">%s</p>' % s


def FIG(svg, cap):
    return "<figure>%s<figcaption>%s</figcaption></figure>" % (svg, cap)


def VOICES(rows):
    return T(rows, ["Who", "What they said"])


SRC = "New case written for this page in the style of the Termoibérica class case. Fictional company, people and data."


# ------------------------------------------------------------------ figures
def fig_canvas():
    """Case 1: strategy canvas with four value curves and the ERRC tag under each factor."""
    s = Svg(640, 330, "Strategy canvas of the coffee-shop market: value curves of bakery-café chains, specialty roasters, Bruma today and "
                      "the Bruma Desk proposal across eight factors, with the ERRC move under each factor.")
    factors = ["Price\nlevel", "Coffee\nquality", "Food\nrange", "Speed of\nservice", "Table\nservice", "Comfort\nto stay",
               "Space\nto work", "Booths and\nbooking"]
    X = lambda i: 105 + i * 69
    Y = lambda v: 262 - (v - 1) * 46
    for v in range(1, 6):
        s.line(82, Y(v), 615, Y(v), color="light")
        s.text(74, Y(v) + 4, str(v), size=10.5, color="muted", anchor="end")
    s.vtext(34, Y(3), "Offering level (1 low, 5 high)", size=10.5, color="muted", bold=False)
    for i, f in enumerate(factors):
        s.text(X(i), 282, f, size=10, color="muted")
    tags = [("", "fg"), ("", "fg"), ("reduce", "orange"), ("", "fg"), ("eliminate", "red"), ("raise", "green"), ("raise", "green"),
            ("create", "blue")]
    for i, (t, c) in enumerate(tags):
        if t:
            s.text(X(i), 320, t, size=10.5, color=c, bold=True)
    s.text(X(0) + 34, 320, "ERRC for Bruma Desk:", size=10.5, color="muted", anchor="middle", italic=True)
    curves = [("Bakery-café chains", [1, 2, 4, 5, 1, 1, 1, 1], "#8a94a6", "5 3", 1.6),
              ("Specialty roasters", [4, 5, 2, 2, 2, 2, 1, 1], C["blue"], False, 1.8),
              ("Bruma today", [3, 3, 4, 3, 3, 3, 2, 1], C["orange"], False, 2.2),
              ("Bruma Desk", [3, 3, 2, 3, 1, 5, 5, 5], C["green"], False, 3.0)]
    lx = 86
    for k, (name, vals, color, dash, sw) in enumerate(curves):
        dx = (k - 1.5) * 3
        pts = [(X(i) + dx, Y(v) + (k - 1.5) * 1.5) for i, v in enumerate(vals)]
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color=color, sw=sw, dash=dash)
        for (px, py) in pts:
            s.raw('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s" stroke="#ffffff" stroke-width="1"/>' % (px, py, color))
        s.line(lx, 26, lx + 20, 26, color=color, sw=sw + 0.4, dash=dash)
        s.text(lx + 25, 30, name, size=10.5, color="fg", anchor="start", bold=(name == "Bruma Desk"))
        lx += 25 + text_width(name, 10.5, name == "Bruma Desk") + 22
    return s.render()


def fig_bcg():
    """Case 3: BCG bubble matrix of Grupo Cendal."""
    s = Svg(640, 330, "BCG matrix of Grupo Cendal: Mujer is a large cash cow, Brezo a star, Cendal Re a small question mark, "
                      "Lino Casa and Cendal Kids are dogs; cash flows from Mujer to Brezo and Cendal Re.")
    X0, X1, Y0, Y1 = 92, 612, 22, 262
    LMAX, LMIN = math.log10(4), math.log10(0.2)
    X = lambda r: X0 + (LMAX - math.log10(r)) / (LMAX - LMIN) * (X1 - X0)
    Y = lambda g: Y1 - (g + 5) / 35.0 * (Y1 - Y0)
    xm, ym = X(1), Y(10)
    # quadrant tints are background areas (drawn as paths), not boxes: the cash arrows cross them on purpose
    for qx, qy, qw, qh, qc in [(X0, Y0, xm - X0, ym - Y0, "blue_s"), (xm, Y0, X1 - xm, ym - Y0, "orange_s"),
                               (X0, ym, xm - X0, Y1 - ym, "green_s"), (xm, ym, X1 - xm, Y1 - ym, "grey")]:
        s.path("M%.1f,%.1f h%.1f v%.1f h%.1f z" % (qx, qy, qw, qh, -qw), color="none", fill=qc, sw=0)
    s.line(xm, Y0, xm, Y1, color="muted", dash=True)
    s.line(X0, ym, X1, ym, color="muted", dash=True)
    s.rect(X0, Y0, X1 - X0, Y1 - Y0, fill="none", stroke="line", rx=0)
    s.text(X0 + 8, Y0 + 16, "Stars", size=11, color="blue", anchor="start", bold=True)
    s.text(xm + 8, Y0 + 16, "Question marks", size=11, color="orange", anchor="start", bold=True)
    s.text(X0 + 8, Y1 - 8, "Cash cows", size=11, color="green", anchor="start", bold=True)
    s.text(X1 - 8, ym + 16, "Dogs", size=11, color="muted", anchor="end", bold=True)
    for r in (4, 2, 1, 0.5, 0.25):
        s.text(X(r), Y1 + 16, ("%g" % r), size=10.5, color="muted")
    s.text((X0 + X1) / 2, Y1 + 36, "Relative market share (own share / largest rival's), log scale, leader on the left", size=10.5, color="fg", bold=True)
    for g in (0, 10, 20, 30):
        s.text(X0 - 8, Y(g) + 4, "%d%%" % g, size=10.5, color="muted", anchor="end")
    s.vtext(38, (Y0 + Y1) / 2, "Market growth (% a year)", size=10.5, color="fg")
    units = [("Mujer", 1.4, 1, 320, "green"), ("Brezo", 1.2, 14, 85, "blue"), ("Cendal Re", 0.278, 25, 12, "orange"),
             ("Lino Casa", 0.4, 3, 45, "grey"), ("Kids", 0.25, -2, 60, "red")]
    pos = {}
    for name, rms, g, sales, tone in units:
        cx, cy, r = X(rms), Y(g), 6 * math.sqrt(sales / 10.0)
        pos[name] = (cx, cy, r)
        s.circle(cx, cy, r, tone=tone, sw=1.6)
    cx, cy, r = pos["Mujer"]
    s.text(cx, cy, "Mujer\n€320m", size=10.5, bold=True, valign="middle")
    cx, cy, r = pos["Brezo"]
    s.text(cx, cy - r - 6, "Brezo €85m", size=10.5, bold=True)
    cx, cy, r = pos["Cendal Re"]
    s.text(cx, cy - r - 7, "Cendal Re €12m", size=10.5, bold=True)
    cx, cy, r = pos["Lino Casa"]
    s.text(cx, cy - r - 6, "Lino Casa €45m", size=10.5, bold=True)
    cx, cy, r = pos["Kids"]
    s.text(cx - r - 5, cy + 4, "Kids €60m", size=10.5, bold=True, anchor="end")
    mx, my, mr = pos["Mujer"]
    bx, by, br = pos["Brezo"]
    def towards(cx0, cy0, rad, px, py):
        """Point at distance rad from (cx0, cy0) in the direction of (px, py)."""
        d = math.hypot(px - cx0, py - cy0)
        return cx0 + (px - cx0) / d * rad, cy0 + (py - cy0) / d * rad
    sx, sy = towards(mx, my, mr + 1, bx, by)
    ex, ey = towards(bx, by, br + 1.5, sx, sy)
    s.arrow(sx, sy, ex, ey, color="green", sw=1.6)
    rx_, ry_, rr = pos["Cendal Re"]
    sx2, sy2 = mx + mr * 0.71, my - mr * 0.71
    ex2, ey2 = towards(rx_, ry_, rr + 1.5, sx2, sy2)
    s.arrow(sx2, sy2, ex2, ey2, color="green", sw=1.4, dash="5 3")
    s.text(430, 112, "cash, in stages", size=10.5, bold=True, color="green", anchor="end")
    return s.render()


def fig_tree():
    """Case 5: profit tree of Brío Fitness, 2024 to 2026."""
    s = Svg(640, 316, "Profit tree of Brío Fitness from 2024 to 2026: group EBIT splits into gym EBIT, number of gyms and central costs; "
                      "gym EBIT into revenue, variable and fixed costs, down to members, fee and each fixed cost.")

    def link(x1, y1, x2, y2):
        mx = (x1 + x2) / 2
        s.path("M%.1f,%.1f H%.1f V%.1f H%.1f" % (x1, y1, mx, y2, x2), color="line", sw=1.4)

    leaves = [("Members per gym", "3,400 → 3,200", "red"), ("Fee + other revenue", "€23.50 → €23.00 a month", "red"),
              ("Variable cost per member", "€2.00 → €2.50 a month", "red"), ("Rent", "€180k → €205k", "red"),
              ("Staff", "€160k → €170k", "red"), ("Energy", "€90k → €115k", "red"), ("Maintenance and other", "€70k → €75k", "red"),
              ("Depreciation", "€120k → €120k", "grey")]
    LX, LW, LH = 470, 164, 32
    lc = []
    for i, (t, v, tone) in enumerate(leaves):
        y = 6 + i * 38
        s.box(LX, y, LW, LH, v, title=t, tone=tone, size=10, title_size=10, pad=6)
        lc.append(y + LH / 2)
    mids = [("Revenue per gym", "€959k → €883k", "red", (lc[0] + lc[1]) / 2, [0, 1]),
            ("Variable costs per gym", "€82k → €96k", "red", lc[2], [2]),
            ("Fixed costs per gym", "€620k → €685k", "red", (lc[3] + lc[7]) / 2, [3, 4, 5, 6, 7])]
    MX, MW, MH = 304, 136, 46
    mc = []
    for t, v, tone, cy, kids in mids:
        s.box(MX, cy - MH / 2, MW, MH, v, title=t, tone=tone, size=10.5, title_size=10.5)
        for k in kids:
            link(MX + MW, cy, LX, lc[k])
        mc.append(cy)
    GX, GW = 150, 128
    gy = (mc[0] + mc[2]) / 2 - 12
    s.box(GX, gy - 25, GW, 50, "€257k → €102k", title="EBIT per gym", tone="red", size=10.5, title_size=10.5)
    for cy in mc:
        link(GX + GW, gy, MX, cy)
    s.box(GX, 196, GW, 40, "48 → 64", title="Gyms", tone="green", size=10.5, title_size=10.5)
    s.box(GX, 256, GW, 40, "€4.0m → €5.5m", title="Central costs", tone="red", size=10.5, title_size=10.5)
    ry = 200
    s.box(6, ry - 44, 120, 88, "€8.3m → €1.0m\n= gyms × EBIT per gym − central costs", title="Group EBIT", tone="solid_red", size=10, title_size=11)
    for cy in (gy, 216, 276):
        link(126, ry, GX, cy)
    return s.render()


# ================================================================== CASE 1: Bruma Café
BRUMA = dict(
    id="qz-n01", kind="new", order=1,
    title="Bruma Café: squeezed in the middle",
    toc="Bruma Café",
    top=[6, 3],
    meta="Competitive strategy, 10 points, about 3 hours",
    card=dict(sector="Coffee shops", type="Competitive strategy",
              brief="A Spanish chain of 104 coffee shops is caught between cheap bakery chains and specialty roasters, with costs rising and EBITDA far below plan.",
              ask="Cheaper, more premium or a place to work: which strategy gives a lasting advantage?"),
    source=SRC,
    context=[
        P("<b>1. From one café to 120.</b> Bruma Café opened its first café in 2011 on a corner of Zaragoza's university district. Its founder, "
          "Ramón Ibars, a former barista who had worked in London, had a simple idea: good coffee, food baked every morning and a warm place to sit, "
          "at a price between the neighbourhood bar and the international chains. The formula travelled well. By 2024 Bruma had 104 cafés in eleven "
          "Spanish cities, a loyal clientele of students and office workers, and a café-level EBITDA margin above 23%. In 2023 a private-equity fund "
          "bought 40% of the company, and Lucía Arnedo, a former operations director of a hotel group, became CEO."),
        P("All the cafés are owned and run by the company, in high streets and office districts. Bruma buys roasted coffee from two Spanish roasters, "
          "bakes in two central kitchens and serves at the table outside peak hours. The 2024 plan was ambitious: 125 cafés in 2026, a higher average "
          "ticket thanks to a new brunch menu, and group EBITDA of more than €16m."),
        P("<b>2. A crowded street corner.</b> In five years the Spanish coffee-shop market changed shape. Bakery-café chains opened more than 600 "
          "outlets, with a coffee and a croissant for under €2.50, self-service counters and fast queues. At the other end, specialty roasters (small, "
          "independent, with single-origin coffees and trained baristas) charged €3.60 for a latte and became the reference for quality among younger "
          "customers. The international chains kept their prices near €3.90 and their sites in shopping centres and stations. Capsule machines at home "
          "and in offices served a cup for less than €0.50, and supermarkets launched iced coffee in cans. Opening a café takes around €150,000 and a "
          "few months, but good corners in city centres are scarce: three operators often bid for the same premises."),
        P("Costs moved against everyone. The price of green arabica almost doubled between 2023 and 2025, and both roasters passed it on in two rounds; "
          "landlords in prime streets raised rents at every renewal; the minimum wage went up and good baristas became hard to find. Customers, "
          "meanwhile, compare prices in delivery apps and switch café without a second thought."),
        P("<b>3. 2026: the year the numbers broke.</b> Bruma raised its prices twice to protect its margin (a latte went from €2.60 to €2.80), took "
          "one person off most shifts to hold staff costs and slowed openings, ending the year with 120 cafés. Tickets per café fell from 400 to 350 a "
          "day, the wait at peak hours went from four to seven minutes and the Net Promoter Score dropped from +38 to +21 (Exhibit 1). In customer "
          "interviews one sentence kept coming back: “Bruma is fine, but it is not the cheapest and it is not the best.” Group EBITDA ended the year at "
          "less than a quarter of the plan, and the fund's representative on the board asked for “a strategy, not another price list”."),
        P("<b>4. Three proposals.</b> The management team has brought three options to the board:"),
        UL([
            "<b>A. Bruma Express</b> (proposed by the CFO): cut the average ticket by 20% to fight the bakery chains on price, with self-service "
            "counters and a shorter menu, and recover the margin through volume.",
            "<b>B. Bruma Origen</b> (proposed by the head of product): move upmarket with single-origin coffee, trained baristas, a refit of every "
            "café and prices 15% higher, to compete with the specialty roasters.",
            "<b>C. Bruma Desk</b> (proposed by the operations director): turn the cafés in office districts into a place to work away from the "
            "office. Members pay €39 a month for unlimited filter coffee, a guaranteed seat with a socket, reliable wifi and bookable phone booths, "
            "all managed through an app; table service and the brunch menu disappear in those cafés. Six cafés have tested it since September (Exhibit 3).",
        ]),
        P("<b>5. The decision.</b> The board meets on 17 December 2026. The founder defends option B (“we were born to serve good coffee, not to be a "
          "library”); the CFO says that only volume pays the rent; the fund wants to know which option gives Bruma an advantage that lasts, and what "
          "it costs. Lucía Arnedo has to present a competitive strategy for 2027–2029 with the numbers behind it."),
    ],
    exhibits=[
        dict(title="Exhibit 1. The average Bruma café and the group: 2024 actual, 2026 plan and 2026 actual",
             html=T([
                 ["Cafés (average open in the year)", "104", "125", "120"],
                 ["Tickets per café per day", "400", "400", "350"],
                 ["Average ticket (€)", "4.50", "5.00", "4.80"],
                 ["Opening days per year", "350", "350", "350"],
                 ["Revenue per café (€k)", "630", "700", "588"],
                 ["Cost of goods sold (% of revenue)", "27%", "28%", "31%"],
                 ["Staff per café (€k)", "185", "195", "190"],
                 ["Rent per café (€k)", "80", "84", "88"],
                 ["Other café costs: energy, maintenance, local marketing (€k)", "46", "47", "48"],
                 ["Central costs of the group (€m)", "5.5", "6.0", "6.0"],
                 ["Price of a latte (€)", "2.60", "2.90", "2.80"],
                 ["Average wait at peak hours (minutes)", "4", "4", "7"],
                 ["Net Promoter Score", "+38", "+40", "+21"],
             ], ["", "2024 actual", "2026 plan", "2026 actual"], num=(1, 2, 3)) +
             P("<i>Café EBITDA = revenue − cost of goods − staff − rent − other café costs. Group EBITDA = cafés × café EBITDA − central costs. "
               "With today's layout and crews, a café can serve at most about 440 tickets a day.</i>")),
        dict(title="Exhibit 2. How customers see the offers (survey of 1,200 coffee-shop customers; 1 = very low, 5 = very high)",
             html=T([
                 ["Price level (5 = most expensive)", "1", "3", "4", "5", "3"],
                 ["Coffee quality", "2", "3", "5", "3", "3"],
                 ["Food range", "4", "4", "2", "4", "2"],
                 ["Speed of service", "5", "3", "2", "3", "3"],
                 ["Table service", "1", "3", "2", "1", "1"],
                 ["Comfort to stay", "1", "3", "2", "3", "5"],
                 ["Space to work: sockets, wifi, quiet", "1", "2", "1", "2", "5"],
                 ["Phone booths and seat booking", "1", "1", "1", "1", "5"],
                 ["Price of a latte (€)", "1.60", "2.80", "3.60", "3.90", "€39 a month, unlimited filter coffee"],
             ], ["Factor", "Bakery-café chains", "Bruma today", "Specialty roasters", "International chains", "Bruma Desk (pilot cafés)"],
                 num=(1, 2, 3, 4))),
        dict(title="Exhibit 3. Bruma Desk pilot (six cafés in office districts, September–November 2026, per café, annualised) and voices",
             html=T([
                 ["Paying members per café", "160"],
                 ["Membership fee (€ a month)", "39"],
                 ["Visits per member per month", "14"],
                 ["Cost of the unlimited filter coffee per visit (€)", "0.40"],
                 ["Extra food and drinks bought per visit (€; cost of goods 31%)", "2.50"],
                 ["Walk-in tickets lost because members take the seats", "−5%"],
                 ["Refit per café: booths, sockets, acoustic panels (€)", "60,000"],
                 ["Bruma cafés located in office districts", "40 of 120"],
             ], ["Pilot figure", "Value"], num=(1,)) +
             VOICES([
                 ["Founder", "“We were born to serve good coffee. If we turn into a library, we lose our soul.”"],
                 ["CFO", "“The rent does not care about our soul. Only volume pays for a prime corner.”"],
                 ["Head of product", "“A specialty roaster opens next to each of our best cafés. They make better coffee than we do, and customers know it.”"],
                 ["Manager of a pilot café", "“Mornings are full of laptops and the takeaway queue at eight is shorter. A few regulars complain that they cannot find a table.”"],
                 ["Bruma Desk member, consultant", "“I pay €39 instead of €180 for a coworking desk. I come three or four days a week and I have lunch here.”"],
                 ["Fund's representative on the board", "“Show me something nobody else can copy in a year.”"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Five forces",
             stem="Apply Porter's five forces to the coffee-shop industry in Spanish cities. For each force give its intensity "
                  "(high, medium or low) and the evidence from the case, and conclude on the attractiveness of the industry for a mid-priced chain like Bruma.",
             answer=H("Structure") + P("One line per force: intensity, the driver behind it and the case evidence. Then a conclusion on attractiveness and "
                                       "what it means for Bruma.") +
             H("Analysis") + UL([
                 "<b>Rivalry among competitors: high.</b> Many rivals with similar offers (bakery-café chains with 600+ new outlets, specialty roasters, "
                 "international chains, bars), zero switching costs and visible prices. Bruma raised prices twice and still lost 50 tickets per café per "
                 "day (400 → 350, −12.5%).",
                 "<b>Threat of new entrants: medium.</b> Money is not the barrier (about €150,000 and a few months per café) and the know-how can be "
                 "hired; the real barrier is location, because prime corners are scarce and three operators bid for each. Specialty roasters keep "
                 "opening next to Bruma's best cafés.",
                 "<b>Threat of substitutes: high for the coffee, low for the place.</b> Capsules at home and in the office cost under €0.50 a cup "
                 "against €2.80 for a latte at Bruma, and supermarkets sell canned iced coffee. None of them replaces a comfortable place to sit or work.",
                 "<b>Bargaining power of buyers: medium-high.</b> Each customer buys little, but switches at no cost and compares prices in apps. "
                 "Customers punished worse service at once: NPS +38 → +21 when the peak wait went from 4 to 7 minutes.",
                 "<b>Bargaining power of suppliers: high.</b> Landlords of prime premises (rent per café 80 → 88k, +10%), coffee (green arabica "
                 "almost doubled; cost of goods 27% → 31% of revenue, with only two roasters) and labour (higher minimum wage, scarce baristas).",
             ]) +
             H("Conclusion") +
             RECO("Low to medium attractiveness for a mid-priced chain: rivalry, substitutes and suppliers squeeze the margin from three sides, which is "
                  "why the average café's EBITDA margin fell from 23.6% in 2024 to 13.6% in 2026 (Q3). Bruma cannot change the forces; it has to choose a "
                  "position where they press less: either a cost position it can hardly reach with prime rents, or a value that bakery chains and "
                  "capsules do not offer, such as a place to stay and work.")),
        dict(pts=1.0, topic="Generic strategies and Bowman's clock",
             stem="Using Porter's generic strategies and Bowman's strategic clock, "
                  "diagnose Bruma's competitive position in 2024 and in 2026. Where is it on the clock, and where would options A and B take it?",
             answer=H("Structure") + P("The verdict first, then the evidence on the two axes of the clock (price and perceived value) in 2024 and 2026, "
                                       "then where options A and B would move Bruma.") +
             H("Analysis") + UL([
                 "<b>Generic strategy: stuck in the middle.</b> Bruma is not the cost leader (a bakery-chain latte costs €1.60 against €2.80, and they "
                 "are faster: speed 5 against 3 in Exhibit 2) and it is not differentiated (coffee quality 3 against 5 for the specialty roasters). Its "
                 "value curve sits at 3 or 4 on almost every factor: there is nothing it does best. The customers say it: “not the cheapest and not the best”.",
                 "<b>2024: close to the hybrid position (3)</b>: a middle price with good perceived value (NPS +38, a 4-minute wait, table service). "
                 "It paid: café EBITDA margin of 23.6%.",
                 "<b>2026: sliding towards a failure position.</b> Price went up (latte +7.7%: 2.60 → 2.80; average ticket +6.7%: 4.50 → 4.80) while "
                 "perceived value went down (wait 4 → 7 minutes, NPS +38 → +21, one person fewer per shift). A higher price for the same or lower value "
                 "is position 6 or 7 on the clock, and customers leave: tickets −12.5%.",
                 "<b>Option A</b> moves Bruma to positions 1–2 (low price) against chains that already have lower costs and prices: even after a 20% "
                 "cut its latte would cost €2.24, still 40% above their €1.60.",
                 "<b>Option B</b> moves it to positions 4–5 (differentiation) where the specialty roasters already score 5 on coffee quality: Bruma "
                 "would arrive late, as an imitator with a higher rent base.",
             ]) +
             H("Calculations, step by step") + WORK(
                 STEP("Latte after a 20% cut", "Option A's price cut applied to Bruma's latte, compared with the bakery chains' €1.60.",
                      calc=["latte after the cut  = 2.80 × (1 − 20%) = 2.24 €",
                            "gap to the chains    = 2.24 / 1.60 − 1 = 40%"],
                      r="Even after the cut Bruma's latte costs 40% more than the bakery chains'."),
             ) +
             H("Conclusion") +
             RECO("Bruma's problem is not its price level but the lack of a position: in 2026 it charges more for less. Neither A nor B gives it "
                  "something it can be the best at; Q5 tests a third route.")),
        dict(pts=1.5, topic="Café economics and break-even",
             stem="Using Exhibit 1, calculate the average café's EBITDA in 2024, in the 2026 plan and in 2026, and the group EBITDA. Explain the fall "
                  "from 2024 to 2026 by its causes (revenue, cost of goods, fixed costs). Then calculate how many tickets a day a café needs to break "
                  "even in 2026 and its margin of safety.",
             answer=H("Structure") + P("A small P&amp;L per café for the three columns, the group figure, a bridge from 2024 to 2026 and the "
                                       "break-even.") +
             H("Calculations, step by step") + WORK(
                 STEP("Café EBITDA", "Exhibit 1 gives the revenue, the cost of goods as a share of revenue and the fixed costs of one café: "
                      "EBITDA is what is left.",
                      f="café EBITDA = revenue − cost of goods − fixed costs",
                      calc=["2024:       630.0 − 630.0 × 27% − 311.0 = 148.9 €k",
                            "2026 plan:  700.0 − 700.0 × 28% − 326.0 = 178.0 €k",
                            "2026:       588.0 − 588.0 × 31% − 326.0 = 79.7 €k",
                            "",
                            "margin 2024:       148.9 / 630 = 23.6%",
                            "margin 2026 plan:  178.0 / 700 = 25.4%",
                            "margin 2026:       79.7 / 588 = 13.6%"],
                      extra=T([
                          ["Revenue", "630.0", "700.0", "588.0"],
                          ["Cost of goods", "−170.1 (27%)", "−196.0 (28%)", "−182.3 (31%)"],
                          ["Staff + rent + other (fixed)", "−311.0", "−326.0", "−326.0"],
                          ["<b>Café EBITDA</b>", "<b>148.9</b>", "<b>178.0</b>", "<b>79.7</b>"],
                          ["Café EBITDA margin", "23.6%", "25.4%", "13.6%"],
                      ], ["€k per café", "2024", "2026 plan", "2026"], num=(1, 2, 3))),
                 STEP("Group EBITDA", "Multiply by the number of cafés and take off the central costs; do the same with revenue to get the "
                      "group margin.",
                      f="group EBITDA = cafés × café EBITDA − central costs",
                      calc=["EBITDA 2024:       104 × 148.9 − 5,500 = 9,986 €k   (€10.0m)",
                            "EBITDA 2026 plan:  125 × 178.0 − 6,000 = 16,250 €k  (€16.25m)",
                            "EBITDA 2026:       120 × 79.7 − 6,000 = 3,564 €k    (€3.6m)",
                            "",
                            "revenue 2024:      104 × 630 = 65,520 €k",
                            "revenue 2026 plan: 125 × 700 = 87,500 €k",
                            "revenue 2026:      120 × 588 = 70,560 €k",
                            "growth 2024-26:    70,560 / 65,520 − 1 = 7.7%",
                            "",
                            "margin 2024:       9,986 / 65,520 = 15.2%",
                            "margin 2026 plan:  16,250 / 87,500 = 18.6%",
                            "margin 2026:       3,564 / 70,560 = 5.1%",
                            "against the plan:  3,564 / 16,250 = 22%"],
                      r="Group revenue grew 7.7%, but group EBITDA fell by almost two-thirds (10.0 → 3.6) and reached only 22% of the plan."),
                 STEP("Bridge per café, 2024 → 2026", "Value each cause on its own and check that the three add up to the fall. Lost revenue "
                      "costs only its contribution margin (73% in 2024), because the cost of goods goes with it. Fixed costs rose by rent +8, "
                      "staff +5 and other +2.",
                      calc=["fall:               148.9 − 79.7 = 69.2 €k",
                            "(1) lower revenue:  (588 − 630) × 73% = −30.7 €k   44% of the fall",
                            "(2) cost of goods:  −4% × 588 = −23.5 €k           34%",
                            "(3) fixed costs:    311 − 326 = −15.0 €k           22%",
                            "check:              148.9 − 30.7 − 23.5 − 15.0 = 79.7 €k"],
                      r="Volume is the largest cause (44%): tickets fell 12.5% while the average ticket rose 6.7%, so the price rises did not "
                        "make up for the lost customers."),
                 STEP("Break-even 2026", "How many tickets a year pay the café's fixed costs, then per day over 350 opening days.",
                      f=["contribution per ticket = average ticket × (1 − cost of goods %)",
                         "break-even = fixed costs ÷ contribution per ticket"],
                      calc=["contribution      = 4.80 × (1 − 0.31) = 3.312 €",
                            "break-even        = 326,000 / 3.312 = 98,430 tickets a year",
                            "per day           = 98,430 / 350 = 281 tickets",
                            "margin of safety  = (350 − 281) / 350 = 20%"],
                      r="Break-even at 281 tickets a day; at 350 the margin of safety is 20%."),
                 STEP("The same in 2024", "Same method with the 2024 ticket, cost of goods and fixed costs, to see how far it has moved.",
                      calc=["contribution      = 4.50 × (1 − 0.27) = 3.285 €",
                            "break-even        = 311,000 / 3.285 = 94,673 tickets a year",
                            "per day           = 94,673 / 350 = 270 tickets",
                            "margin of safety  = (400 − 270) / 400 = 32%"]),
                 STEP("Adding the central costs", "Each café also has to carry its share of head office, so the group break-even is higher.",
                      calc=["share per café    = 6,000 / 120 = 50 €k",
                            "break-even        = (326,000 + 50,000) / 3.312 = 113,527 tickets a year",
                            "per day           = 113,527 / 350 = 324 tickets",
                            "margin of safety  = (350 − 324) / 350 = 7%"],
                      r="Counting head office, the group is only 7% above break-even."),
             ) +
             H("Conclusion") +
             RECO("The fall is a squeeze on three fronts at once, and the largest is volume (44%). Any strategy must win customers back first: cutting "
                  "more staff or raising prices again would push the cafés below a break-even that, at group level, is only 7% away.")),
        dict(pts=1.5, topic="Options A and B in numbers",
             stem="Evaluate options A (Bruma Express) and B (Bruma Origen) with numbers. <ul><li>For A: how many tickets a day would a café need to keep "
                  "its 2026 EBITDA after a 20% cut in the average ticket (cost of goods per ticket and fixed costs unchanged)? Is it feasible?</li>"
                  "<li>For B, management expects an average ticket 15% higher, cost of goods of 33% of revenue, staff costs €25k higher per café and "
                  "10% fewer tickets. What would café EBITDA be, and how far could tickets fall before B is worse than today?</li></ul>"
                  "Which risks of each generic strategy apply here?",
             answer=H("Structure") + P("Calculate each option against today's café EBITDA of €79.7k, check feasibility, then name the risks of the "
                                       "generic strategy behind each.") +
             H("Option A: Bruma Express (low price)") + WORK(
                 STEP("Contribution per ticket after the cut", "The ticket falls by 20%, but the coffee, milk and food in it cost the same as today.",
                      f=["new ticket = average ticket × (1 − cut)",
                         "contribution = new ticket − cost of goods per ticket"],
                      calc=["new ticket          = 4.80 × 0.8 = 3.84 €",
                            "cost of goods       = 0.31 × 4.80 = 1.488 €",
                            "contribution        = 3.84 − 1.488 = 2.352 €",
                            "change vs today     = 2.352 / 3.312 − 1 = −29%"]),
                 STEP("Tickets needed", "Fixed costs plus the EBITDA of today (€79.7k) must be paid by the smaller contribution; first to keep "
                      "today's EBITDA, then only to break even.",
                      f="tickets needed = (fixed costs + target EBITDA) ÷ contribution per ticket",
                      calc=["keep EBITDA       = (326,000 + 79,700) / 2.352 = 172,483 a year",
                            "per day           = 172,483 / 350 = 493 tickets",
                            "against today     = 493 / 350 − 1 = 41%",
                            "",
                            "break-even        = 326,000 / 2.352 = 138,605 a year",
                            "per day           = 138,605 / 350 = 396 tickets",
                            "against today     = 396 / 350 − 1 = 13%",
                            "",
                            "latte after cut   = 2.80 × 0.8 = 2.24 €",
                            "against bakeries  = 2.24 / 1.60 − 1 = 40%"],
                      r="A needs 493 tickets a day (+41%) to keep today's EBITDA, and even to break even 396 (+13%).")) +
             UL([
                 "Not feasible: a café can serve about 440 tickets a day with today's layout and crews. More volume needs more staff and space, which "
                 "raises the fixed costs that the calculation keeps constant.",
                 "Risks of cost leadership: Bruma is not the lowest-cost operator (prime rents, table service), rivals with a lower cost base can follow "
                 "any cut, and price is the easiest move to imitate. The bakery chains would still be cheaper (€1.60 against €2.24 a latte, 40% less).",
             ]) +
             H("Option B: Bruma Origen (differentiation)") + WORK(
                 STEP("Café EBITDA under B", "Rebuild the café's year with the ticket, volume, cost of goods and staff cost that management expects.",
                      f=["revenue = tickets a day × new ticket × opening days",
                         "EBITDA = revenue × (1 − cost of goods %) − fixed costs"],
                      calc=["new ticket         = 4.80 × 1.15 = 5.52 €",
                            "tickets a day      = 350 × 0.9 = 315",
                            "revenue            = 315 × 5.52 × 350 = 608,580 €",
                            "contribution       = 608.6 × (1 − 0.33) = 407.7 €k",
                            "fixed costs        = 326 + 25 = 351 €k",
                            "café EBITDA        = 407.7 − 351 = 56.7 €k",
                            "margin             = 56.7 / 608.6 = 9.3%",
                            "against today      = 79.7 − 56.7 = 23.0 €k less"],
                      r="B gives a café EBITDA of €56.7k (9.3%), €23k worse than today, before paying for the refit."),
                 STEP("Indifference point", "How many tickets B needs to leave the same EBITDA as today.",
                      f="tickets needed = (fixed costs + today's EBITDA) ÷ contribution per ticket",
                      calc=["contribution       = 5.52 × 0.67 = 3.698 €",
                            "tickets needed     = (351,000 + 79,700) / 3.698 = 116,468 a year",
                            "per day            = 116,468 / 350 = 333 tickets",
                            "fall allowed       = (350 − 333) / 350 = 4.9%"],
                      r="B only beats today if tickets fall by less than 5% after a 15% price rise.")) +
             UL([
                 "Risks of differentiation: a uniqueness the customer will not pay for, a premium that is too high, and imitation. Here the specialty "
                 "roasters already own the position (coffee quality 5 against 3) and open next to Bruma's best cafés.",
             ]) +
             H("Recommendation") +
             RECO("Reject A: it needs 493 tickets a day in cafés that can serve 440. Do not adopt B as a repositioning of the whole chain: it lowers "
                  "EBITDA unless volume holds almost completely. Keep from B only what is cheap and visible (one better house blend) and look for a "
                  "position where Bruma can be the best (Q5).")),
        dict(pts=2.0, topic="Blue ocean: strategy canvas and ERRC",
             stem="Draw the strategy canvas with the value curves of Exhibit 2 and build the ERRC grid (eliminate, reduce, raise, "
                  "create) for Bruma Desk. Is it a blue ocean or just another segment? Use the "
                  "pilot data in Exhibit 3 to estimate the extra annual contribution per café and the payback of the refit.",
             answer=H("Structure") + P("Draw the canvas (factors on the horizontal axis, offering level on the vertical axis), read the curves, build "
                                       "the ERRC grid, test the features of a good blue-ocean strategy and finish with the pilot economics.") +
             FIG(fig_canvas(), "Strategy canvas from Exhibit 2 (international chains, not drawn, follow a curve close to Bruma's with a higher price). "
                               "Bruma today has no factor where it stands out; Bruma Desk diverges on the three factors on the right.") +
             H("ERRC grid for Bruma Desk") +
             T([["Table service (3 → 1); the brunch menu", "Food range (4 → 2); the focus on quick takeaway turnover",
                 "Comfort to stay (3 → 5); space to work: sockets, wifi, quiet (2 → 5)",
                 "Phone booths and seat booking in an app (1 → 5); a monthly membership instead of paying per cup"]],
               ["Eliminate", "Reduce", "Raise", "Create"]) +
             H("Is it a blue ocean?") + UL([
                 "<b>Focus</b>: it invests in three factors and cuts others, while Bruma today spreads itself at 3 on everything.",
                 "<b>Divergence</b>: its curve scores 5 where every rival scores 1–3 (comfort, space to work, booths and booking): it does not look "
                 "like any of the four rivals.",
                 "<b>A compelling tagline</b>: “your office around the corner for €39 a month”.",
                 "<b>New demand</b>: it targets non-customers of coffee shops (remote and hybrid workers who work at home or pay €180 for a coworking "
                 "desk) and makes the price comparison with bakery chains and capsules irrelevant: a capsule is no substitute for a seat with a socket.",
                 "<b>Limits</b>: it is a blue ocean in a segment (40 of 120 cafés are in office districts), and coworking spaces or hotel lobbies "
                 "could move in. What is hard to copy within a year is a network of 40 central locations under one membership.",
             ]) +
             H("Pilot economics per café (annualised, Exhibit 3)") + WORK(
                 STEP("Membership revenue and filter coffee", "Members pay a fixed fee, and every visit costs the unlimited filter coffee.",
                      calc=["membership revenue   = 160 × 39 × 12 = 74,880 €",
                            "visits a year        = 160 × 14 × 12 = 26,880",
                            "filter coffee cost   = 26,880 × 0.40 = 10,752 €"]),
                 STEP("Extra food and drinks", "Members buy €2.50 more on each visit; only the margin counts, after the 31% cost of goods.",
                      calc=["extra sales          = 26,880 × 2.50 = 67,200 €",
                            "contribution         = 26,880 × 2.50 × (1 − 0.31) = 46,368 €"]),
                 STEP("Walk-in tickets lost", "Members take seats, so 5% of the walk-in tickets disappear, each worth the 2026 contribution of "
                      "€3.312.",
                      calc=["tickets lost a year  = 350 × 5% × 350 = 6,125",
                            "contribution lost    = 6,125 × 3.312 = 20,286 €",
                            "revenue lost         = 6,125 × 4.80 = 29,400 €"]),
                 STEP("Net extra contribution and payback", "Add what the members bring and take off what they cost, then divide the refit by it.",
                      f=["net extra contribution = membership − filter coffee + extra food and drinks − walk-in loss",
                         "payback = refit ÷ net extra contribution a year"],
                      calc=["net extra            = 74,880 − 10,752 + 46,368 − 20,286 = 90,210 €",
                            "payback              = 60,000 / 90,210 = 0.67 years",
                            "in months            = 0.67 × 12 = 8 months",
                            "",
                            "café EBITDA          = 79.7 + 90.2 = 169.9 €k",
                            "revenue              = 588 + 74.9 + 67.2 − 29.4 = 700.7 €k",
                            "margin               = 169.9 / 700.7 = 24%"],
                      r="Net extra contribution of €90,210 a year per café; the €60,000 refit pays back in about 8 months.")) +
             RECO("Bruma Desk is the only option with a distinctive value curve and positive numbers. Roll it out in the office-district cafés, but "
                  "read the pilot with care: three months in six chosen cafés may overstate the number of members (novelty effect). Even with half the "
                  "members the payback stays under two years (Q7).")),
        dict(pts=0.5, topic="Theory: Bowman's clock",
             stem="In Bowman's strategic clock, a company that offers high perceived added value at a low price, and can only sustain it with a cost "
                  "base lower than its rivals', follows:",
             opts=[("A no-frills strategy (position 1)", False), ("A hybrid strategy (position 3)", True),
                   ("A focused differentiation strategy (position 5)", False), ("A monopoly-pricing strategy (position 6)", False)],
             why="<b>Hybrid (3)</b> combines a low price with high perceived value; it needs a cost advantage to pay for the value, and it is a common "
                 "way to win share. Position 1 is low price with low value; 5 is a high price for high value in a segment; 6 to 8 are failure "
                 "positions, where the price is above the value delivered (Bruma in 2026 was sliding towards them)."),
        dict(pts=2.0, topic="Integrating question: proposal to the board",
             stem="You are the CEO. Write the one-page proposal for the 17 December board: the competitive strategy you choose for 2027–2029 and why "
                  "(using the tools above), what happens to the 80 cafés outside office districts, three actions for the first six months, the "
                  "financial impact you expect and four indicators with targets.",
             answer=H("Structure") + P("A board memo: the decision in one sentence, why (tools and numbers), the plan for each type of café, the first "
                                       "six months, the money and the indicators.") +
             H("Calculations, step by step") + WORK(
                 STEP("Bruma Desk in 40 cafés", "The pilot result of Q5 (€90.2k a year per café) in the 40 office cafés; six of them "
                      "already have the €60k refit.",
                      calc=["extra EBITDA  = 40 × 90.2 = 3,608 €k a year   (€3.6m)",
                            "refits        = 34 × 60 = 2,040 €k             (€2.0m)"]),
                 STEP("Prudent case: half the members", "The pilot economics of Q5 again with 80 members instead of 160; the walk-in "
                      "tickets lost stay the same.",
                      calc=["memberships      = 80 × 39 × 12 = 37,440 €",
                            "filter coffee    = 80 × 14 × 12 × 0.40 = 5,376 €",
                            "food and drinks  = 80 × 14 × 12 × 2.50 × (1 − 0.31) = 23,184 €",
                            "walk-ins lost    = 20,286 €",
                            "net per café     = 37,440 − 5,376 + 23,184 − 20,286 = 34,962 €",
                            "payback          = 60,000 / 34,962 = 1.7 years"],
                      r="With half the members a café still earns €35.0k more a year and repays its refit in 1.7 years."),
                 STEP("Tickets won back in the other 80 cafés", "Each ticket brings its contribution of €3.31, over 350 opening days.",
                      calc=["per café   = 20 × 350 × 3.31 = 23,170 €   (€23.2k)",
                            "80 cafés   = 80 × 23,170 = 1,853,600 €    (€1.9m)"]),
                 STEP("Group EBITDA in 2028", "Today's EBITDA plus the two effects above.",
                      calc=["3.6 today + 3.6 Desk + 1.9 tickets = 9.1 €m"],
                      r="About €9m of group EBITDA in 2028, close to the €10.0m of 2024."),
             ) +
             H("Proposal") + UL([
                 "<b>Decision.</b> Bruma stops trying to be a bit of everything. Its position becomes “the best place to stay”: Bruma Desk (a blue-ocean "
                 "move) in the 40 cafés in office districts, and in the other 80 cafés a return to the hybrid position of 2024 (fair price, good "
                 "service, comfort). No price war (A) and no premium repositioning of the whole chain (B).",
                 "<b>Why.</b> Five forces: rivalry, substitutes and suppliers squeeze a mid-priced café. Bowman: in 2026 Bruma charges more for less, "
                 "the failure zone. A needs 493 tickets a day in cafés that can serve 440; B lowers café EBITDA from €79.7k to €56.7k; Desk adds €90k "
                 "a year per café with an 8-month payback.",
                 "<b>Bruma Desk in 40 cafés.</b> At pilot rates: €3.6m more EBITDA a year, for €2.0m of refits (six cafés are already done). "
                 "Prudent case with half the members (80): €35.0k per café, payback 1.7 years: still worth doing.",
                 "<b>The other 80 cafés.</b> Bring back one person at peak hours where the wait is over five minutes, simplify the menu, no price rise "
                 "in 2027 and one better house blend. Each 20 tickets a day won back is worth €23.2k per café, €1.9m across 80 cafés.",
                 "<b>First six months.</b> (1) Desk in 15 more office cafés by June 2027, plus a corporate membership sold to companies with hybrid work; "
                 "(2) peak staffing and a shorter menu in the other cafés; (3) a 12-month fixed-price contract with the two roasters, and no new "
                 "openings outside office districts.",
                 "<b>Financial impact.</b> Group EBITDA of about €9m in 2028 (€9.1m), close to the €10.0m of 2024.",
             ]) +
             T([
                 ["Desk members per café (40 cafés)", "160 in the pilot", "≥ 120 on average"],
                 ["Monthly churn of Desk members", "not measured", "≤ 5%"],
                 ["Tickets per café per day, other 80 cafés", "350", "≥ 370"],
                 ["Wait at peak hours", "7 minutes", "≤ 4 minutes"],
                 ["Net Promoter Score", "+21", "≥ +35"],
                 ["Group EBITDA", "€3.6m", "≥ €7m in 2027, about €9m in 2028"],
             ], ["Indicator", "2026", "Target end of 2027"]) +
             RECO("Ask the board for the €2.0m of Desk refits in two tranches: 15 cafés now and the other 19 in the second half of 2027 if members per "
                  "café exceed 120 by June. The answer to the fund: one café can be copied in a year; a network of 40 office cafés under one "
                  "membership cannot.")),
    ],
)


# ================================================================== CASE 2: Nordvía Bikes
NORDVIA = dict(
    id="qz-n02", kind="new", order=2,
    title="Nordvía Bikes: going abroad",
    toc="Nordvía Bikes",
    top=[9, 5],
    meta="International strategy, 10 points, about 3 hours",
    card=dict(sector="E-bikes", type="International strategy",
              brief="A Basque e-bike maker with its own batteries sees the Iberian market stall. Its board wants 35% of revenue from abroad by 2030.",
              ask="Which countries to enter, in what order and with which entry mode?"),
    source=SRC,
    context=[
        P("<b>1. Basque e-bikes since 2013.</b> Nordvía Bikes was founded in Vitoria-Gasteiz in 2013 by Josu Arana, an electronics engineer who had "
          "designed battery systems for the car industry. His bet was that the weak point of electric bicycles was the battery, not the frame. Nordvía "
          "designs its own battery packs and battery-management software, buys frames from two Taiwanese makers and motors from a German supplier, and "
          "assembles everything in Vitoria. Its packs last longer than the market average, and since 2020 it has offered a <b>five-year battery "
          "warranty</b>, against the two years that are standard in the industry. Ane Garmendia, a former strategy consultant, has been CEO since 2022."),
        P("Nordvía sells urban and trekking e-bikes at a retail price of around €2,500 through 420 independent bike shops in Spain and Portugal, which "
          "earn a margin of about 40%, and through its own website (15% of units). In 2026 it sold 64,000 bikes for €96m with 280 employees. Its "
          "plant can assemble 90,000 bikes a year. Its own technicians run the after-sales service that backs the battery warranty and train Spanish "
          "dealers in Vitoria twice a year."),
        P("<b>2. A home market that stopped growing.</b> After the pandemic boom, the Spanish e-bike market stalled. Dealers were left with too much "
          "stock in 2024 and discounted heavily, Asian brands arrived online at prices 30% lower, and the regional purchase subsidies that had pulled "
          "demand were cut back. Nordvía kept a share of around 19% of the Spanish market, but its operating margin fell from 9.0% in 2024 to 5.2% "
          "in 2026, and the 2026 plan of 78,000 bikes was missed by 18% (Exhibit 2). In June 2026 the board, where the founder's family holds 60% and "
          "a regional investment fund 40%, set a new target: <b>35% of revenue from outside Spain and Portugal by 2030</b>."),
        P("<b>3. Three candidate markets.</b> The strategy team shortlisted three countries (Exhibit 1)."),
        UL([
            "<b>France</b> is the closest large market: 750,000 e-bikes a year, growing at 8%, with cities investing heavily in cycle lanes. Nordvía "
            "has no brand there, but French dealers work much like Spanish ones. Two ways in are on the table: an exclusive national distributor in "
            "Lyon that already carries eleven brands and asks for a 25% margin plus a demonstration fleet, or an own sales subsidiary that would sign "
            "up dealers one by one (Exhibit 2).",
            "<b>Germany</b> is the largest e-bike market in Europe (2 million units a year) and the most demanding: buyers ride long distances, "
            "trekking and cargo bikes dominate, dealers are professional and loyal to a few strong German brands, and service standards are high. "
            "The founder of Hainbach Rad, a family brand of trekking and cargo e-bikes from Hesse with 160 dealers, €22m of sales and an EBITDA of "
            "€1.4m, has offered to sell 100% of the company for €14m because he has no successor.",
            "<b>Mexico</b> is the market the founder likes most: the same language, a growing middle class in Monterrey and Guadalajara, and a "
            "market growing at 15% a year from a small base. But e-bikes sell at about half the European price, cycle lanes are scarce, theft is a "
            "major worry, and finished e-bikes imported from the EU pay a 20% duty (5% for parts). Grupo Ferraz, a Monterrey assembler of "
            "motorbikes, proposes a licence: it would assemble and sell Nordvía bikes and pay a 6% royalty on sales, with access to Nordvía's "
            "battery software.",
        ]),
        P("<b>4. Money and people.</b> Nordvía has €9m in cash, and its bank would lend up to €15m more. Apart from the CEO, nobody in the management "
          "team has worked abroad, and nobody speaks German."),
        P("<b>5. The decision.</b> The board meets on 20 January 2027. The founder wants to start with Mexico; the fund's director prefers to buy "
          "Hainbach and “get Germany in one move”; the sales director warns that Nordvía “knows dealers, but only Spanish ones”. The CEO must propose "
          "which markets to enter, in which order and with which entry mode, and show how the plan reaches the 35% target."),
    ],
    exhibits=[
        dict(title="Exhibit 1. The three candidate markets compared with Spain, 2026",
             html=T([
                 ["E-bike market (thousand units a year)", "300", "750", "2,000", "120"],
                 ["Expected market growth 2026–2030 (% a year)", "2%", "8%", "3%", "15%"],
                 ["Average retail price of an e-bike (€)", "2,400", "2,600", "3,000", "1,300"],
                 ["GDP per head (€k)", "32", "41", "50", "12"],
                 ["Share of the three largest brands", "38%", "35%", "45%", "30%"],
                 ["Main type of e-bike sold", "Urban", "Urban", "Trekking and cargo", "Urban, entry price"],
                 ["Language", "Spanish", "French", "German", "Spanish"],
                 ["Distance from Vitoria and delivery time", "–", "900 km, 2 days by truck", "1,700 km, 3 days by truck", "9,300 km, 5 weeks by sea"],
                 ["Duty on finished e-bikes from Spain", "–", "0% (EU)", "0% (EU)", "20% (parts 5%)"],
                 ["Product rules", "EU standard", "Same EU standard", "Same EU standard; demanding service norms", "Own certification, 4–6 months"],
                 ["Nordvía brand awareness", "41%", "4%", "1%", "2%"],
             ], ["", "Spain (home)", "France", "Germany", "Mexico"], num=(1, 2, 3, 4))),
        dict(title="Exhibit 2. Nordvía in figures, and the two ways into France",
             html=T([
                 ["Bikes sold (thousand)", "70", "66", "78", "64"],
                 ["Revenue (€m)", "101.5", "97.0", "117.0", "96.0"],
                 ["Average price to the dealer (€)", "1,450", "1,470", "1,500", "1,500"],
                 ["Operating margin (EBIT)", "9.0%", "6.5%", "10.0%", "5.2%"],
                 ["Plant capacity used (of 90,000 bikes)", "78%", "73%", "87%", "71%"],
                 ["Revenue from outside Spain and Portugal", "2%", "3%", "4%", "3%"],
             ], ["", "2024", "2025", "2026 plan", "2026 actual"], num=(1, 2, 3, 4)) +
             P("<b>France: cash flows to Nordvía (€m) and bikes sold, by year after entry</b>") +
             T([
                 ["Exclusive distributor: cash flow", "−0.2", "0.4", "0.6", "0.7", "0.8", "0.8"],
                 ["Exclusive distributor: bikes sold", "–", "2,000", "3,500", "4,500", "5,500", "6,000"],
                 ["Own sales subsidiary: cash flow", "−2.0", "−0.4", "0.6", "1.4", "2.0", "2.4"],
                 ["Own sales subsidiary: bikes sold", "–", "1,000", "3,500", "6,500", "9,000", "11,000"],
                 ["Discount factor at 10%", "1.000", "0.909", "0.826", "0.751", "0.683", "0.621"],
             ], ["Year", "0", "1", "2", "3", "4", "5"], num=(1, 2, 3, 4, 5, 6)) +
             P("<i>Discount rate 10%. The subsidiary would train French dealers in Nordvía's battery service; the distributor would sell Nordvía "
               "alongside eleven other brands.</i>")),
        dict(title="Exhibit 3. Voices (interviews by the CEO, December 2026)",
             html=VOICES([
                 ["Founder", "“In Mexico they speak our language and the market grows at 15%. Europe is full of brands.”"],
                 ["Fund director on the board", "“Hainbach gives us 160 German dealers tomorrow. Building that ourselves takes ten years.”"],
                 ["CFO", "“We have €9m in cash and a 5% margin. If Hainbach goes wrong, we will be the ones up for sale.”"],
                 ["Head of engineering", "“Our battery software is the crown jewel. I do not want it in a motorbike workshop in Monterrey.”"],
                 ["Sales director", "“We know how to win a Spanish dealer. I don't know how to win a German one, and they don't forgive a bike that spends three weeks in the workshop.”"],
                 ["Owner of Hainbach Rad", "“My dealers are loyal to me and to Hainbach. They have never heard of Nordvía.”"],
                 ["French distributor", "“We carry eleven brands. We will push yours if the margin is 25% and you pay for the demo fleet.”"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Why go abroad: ADDING",
             stem="Why should Nordvía go abroad? Use the ADDING value scorecard (Adding volume, Decreasing costs, Differentiating, Improving industry "
                  "attractiveness, Normalising risk, Generating knowledge) and say, with evidence and numbers from the case, which components are strong "
                  "and which are weak for Nordvía.",
             answer=H("Structure") + P("One line per component with its strength for Nordvía and the evidence; then what the profile says about "
                                       "where to go.") +
             H("Analysis") + T([
                 ["Adding volume (growth)", "Strong", "Spain grows 2% a year; the plant has 26,000 bikes of idle capacity (29%). "
                  "If Iberia stays flat at €93.1m, 35% abroad means about €50m of sales abroad, some 33,400 bikes at €1,500."],
                 ["Decreasing costs", "Medium", "More volume spreads the plant's fixed costs and buys cells, frames and motors at better prices; "
                  "but distance eats the gain far away (Mexico: 5 weeks by sea and a 20% duty)."],
                 ["Differentiating (willingness to pay)", "Strong in Europe, weak in Mexico", "The five-year battery warranty (industry: two) is "
                  "worth more where bikes are ridden far and cost more: Germany €3,000 and France €2,600 on average. Mexicans pay €1,300 and buy on price."],
                 ["Improving industry attractiveness", "Weak", "Nordvía would be a small newcomer everywhere (the top three brands hold 30–45%); "
                  "it cannot change the structure of any of these markets."],
                 ["Normalising risk", "Medium to strong", "Today 97% of revenue depends on one market, one dealer channel and regional subsidies "
                  "that were cut. France and Germany share the euro and EU rules, so there is no currency risk; Mexico adds peso risk."],
                 ["Generating knowledge", "Strong in Germany", "The largest and most demanding market (trekking, cargo, professional dealers) "
                  "works as a lead market: what Nordvía learns there improves its range everywhere."],
             ], ["Component", "For Nordvía", "Evidence"]) +
             H("Calculations, step by step") + WORK(
                 STEP("Idle capacity", "Exhibit 2 says the plant can assemble 90,000 bikes a year and 64,000 were sold in 2026; the rest is idle.",
                      f="idle capacity = plant capacity − bikes sold",
                      calc=["idle capacity      = 90,000 − 64,000 = 26,000 bikes",
                            "share of the plant = 26,000 / 90,000 = 29%"],
                      r="Almost a third of the plant is idle: volume abroad would be filled at low extra cost."),
                 STEP("Revenue abroad needed for 35%", "Keep Iberia flat at 97% of the €96m of 2026; abroad must then be 35% of a larger total, "
                      "which is how many bikes the 2030 target asks for.",
                      f=["total revenue = Iberian revenue ÷ (1 − target share abroad)",
                         "revenue abroad = total revenue − Iberian revenue"],
                      calc=["Iberia             = 0.97 × 96 = 93.1 €m",
                            "total revenue      = 93.1 / 0.65 = 143.2 €m",
                            "abroad             = 143.2 − 93.1 = 50.1 €m",
                            "bikes abroad       = 50,100,000 / 1,500 = 33,400 bikes"],
                      r="About €50m and 33,400 bikes abroad (price to the dealer €1,500).")) +
             H("Conclusion") +
             RECO("The case for going abroad is strong on volume, differentiation, risk and knowledge, and all four point to Europe (France and "
                  "Germany), not to Mexico, where only the growth rate is attractive.")),
        dict(pts=2.0, topic="CAGE distance",
             stem="Apply the CAGE distance framework (cultural, administrative, geographic and economic distance) to compare France, Germany and Mexico "
                  "from Nordvía's point of view. Rate each distance (low, medium or high) with evidence from Exhibit 1, rank the three countries, and "
                  "explain the trap in the founder's argument for Mexico.",
             answer=H("Structure") + P("A country-by-distance grid with evidence in each cell, a ranking, and a short paragraph on the Mexico trap "
                                       "with numbers.") +
             H("Analysis") + T([
                 ["Cultural", "<b>Medium</b>: another language, but similar urban cycling and a dealer model like Spain's",
                  "<b>Medium-high</b>: another language, different use (long distance, trekking, cargo), demanding and loyal dealers",
                  "<b>Low on language, high on use</b>: thin cycling culture and few cycle lanes; theft worries"],
                 ["Administrative", "<b>Low</b>: EU single market, same product standard, no duty, euro",
                  "<b>Low</b>: EU, same standard, euro (demanding service norms)",
                  "<b>High</b>: 20% duty on finished bikes, own certification (4–6 months), peso"],
                 ["Geographic", "<b>Low</b>: 900 km, 2 days by truck; service can be supported from Vitoria",
                  "<b>Low-medium</b>: 1,700 km, 3 days by truck", "<b>High</b>: 9,300 km, 5 weeks by sea; spare parts and warranty service from Spain are not viable"],
                 ["Economic", "<b>Low</b>: GDP per head €41k against €32k; retail price €2,600, close to Nordvía's €2,500",
                  "<b>Low-medium</b>: richer (€50k) and higher prices (€3,000), but the demand is for trekking and cargo, not Nordvía's urban range",
                  "<b>High</b>: GDP per head €12k (38% of Spain's); average price €1,300, about half of Nordvía's €2,500"],
                 ["Overall", "<b>Closest</b>", "<b>Medium</b>", "<b>Farthest</b>"],
             ], ["Distance", "France", "Germany", "Mexico"]) +
             UL([
                 "<b>Ranking</b>: France (low on three dimensions), then Germany (low administrative and geographic distance, but cultural distance in "
                 "how bikes are used and sold), and Mexico last (high on administrative, geographic and economic distance).",
                 "<b>The trap</b>: the founder looks at one dimension (a shared language) and at a growth rate. Sharing a language removes only part of "
                 "the cultural distance, and Mexico is far on the other three. Its 15% growth is on a small base: 18,000 extra bikes "
                 "a year, against 60,000 in France and 60,000 in Germany. And with the 20% duty, a bike sold to the "
                 "dealer at €1,500 lands at €1,800 before freight and the dealer's margin, while Mexicans pay €1,300 on average at retail.",
             ]) +
             H("Calculations, step by step") + WORK(
                 STEP("Extra bikes a year from market growth", "A growth rate means little without the size of the market it applies to: Exhibit 1 "
                      "gives the market in thousand units and its yearly growth.",
                      f="extra bikes a year = market size × growth rate",
                      calc=["Mexico    = 0.15 × 120,000 = 18,000 bikes",
                            "France    = 0.08 × 750,000 = 60,000 bikes",
                            "Germany   = 0.03 × 2,000,000 = 60,000 bikes"],
                      r="Mexico adds 18,000 bikes a year against 60,000 in France or in Germany, despite the highest growth rate."),
                 STEP("The 20% duty and the Mexican price", "A bike sold to the dealer at €1,500 pays the duty on finished e-bikes; Mexican "
                      "buyers pay about €1,300 at retail, against Nordvía's €2,500.",
                      calc=["landed price       = 1,500 × 1.20 = 1,800 €",
                            "Mexican price      = 1,300 / 2,500 = 52% of Nordvía's"],
                      r="The duty alone puts the bike above the average Mexican retail price, before freight and the dealer's margin."),
                 STEP("Economic distance of Mexico", "GDP per head from Exhibit 1, Mexico against Spain.",
                      calc=["GDP per head       = 12 / 32 = 38%"])) +
             RECO("Enter France first, prepare Germany second and leave Mexico out of the 2030 plan.")),
        dict(pts=1.5, topic="Internationalisation matrix",
             stem="Place the e-bike industry and Nordvía in the internationalisation matrix (pressure for cost reduction against pressure for local "
                  "adaptation). Which of the four strategies (international, multidomestic, global, transnational) should Nordvía adopt in Europe? "
                  "State what you would standardise and what you would adapt.",
             answer=H("Structure") + P("Assess each pressure with evidence, place Nordvía, choose the strategy and justify why not the other three, "
                                       "then a standardise/adapt list.") +
             H("Analysis") + UL([
                 "<b>Pressure for cost reduction: medium-high.</b> Asian brands sell online 30% cheaper, dealers discounted heavily, Nordvía's margin "
                 "fell from 9.0% to 5.2%, and the main components (cells, frames, motors) are global commodities bought at scale.",
                 "<b>Pressure for local adaptation: low-medium in Europe, high in Mexico.</b> The EU has one product standard and no duties; what "
                 "differs is use (urban in France and Spain, trekking and cargo in Germany) and dealers' service expectations. Mexico needs a cheaper "
                 "bike, its own certification and anti-theft features.",
                 "<b>Strategy: international now, moving to transnational.</b> At entry, exploit the competences built at home (battery pack, software, "
                 "five-year warranty, dealer service model) from Vitoria: an international strategy. As Germany comes in, evolve to a transnational "
                 "one: one platform and battery made at scale in Vitoria, with local ranges and local service.",
                 "Not multidomestic: adapting everything country by country would destroy the scale of a €96m company. Not purely global: Nordvía's "
                 "advantage is not the lowest cost but the battery and the warranty, which need a service network close to the customer.",
             ]) +
             T([
                 ["Battery pack and software, five-year warranty, brand", "Standardise (the core of the advantage)"],
                 ["Platform, frames, assembly in Vitoria, purchasing", "Standardise (scale)"],
                 ["Dealer training method and service standards", "Standardise the method; local trainers and technicians"],
                 ["Range", "Adapt: urban for France, trekking and cargo for Germany"],
                 ["Dealer margins, terms, marketing, language of app and manuals", "Adapt by country"],
                 ["Spare-parts stock and repair turnaround", "Adapt: a local stock in each country"],
             ], ["Element", "Standardise or adapt"]) +
             RECO("Adopt an international strategy for the entry into France and build towards a regional transnational model for Europe; keep the "
                  "battery, the warranty and the brand identical everywhere.")),
        dict(pts=1.5, topic="Entry modes",
             stem="For each country, compare the entry modes on the table (exclusive distributor or own subsidiary in France, acquisition of Hainbach in "
                  "Germany, licence to Grupo Ferraz in Mexico) in terms of control, resource commitment, speed and risk. Which would you choose for each "
                  "country? Use the acquisition price and Hainbach's figures.",
             answer=H("Structure") + P("A comparison grid, then a decision per country with the numbers that support it.") +
             T([
                 ["Exclusive distributor (France)", "Low: eleven brands, no say over service", "Very low (€0.2m)", "Fast", "Low money at risk, high risk to the warranty promise"],
                 ["Own sales subsidiary (France)", "Full", "Medium (peak cash −€2.4m)", "Slow: dealers signed one by one", "Medium: all the risk is Nordvía's"],
                 ["Acquisition of Hainbach (Germany)", "Full", "High (€14m)", "Fastest: 160 dealers on day one", "High: key person leaving, integration, price"],
                 ["Licence to Grupo Ferraz (Mexico)", "Low over quality and technology", "Almost none", "Medium", "Loss of the battery software, warranty damage"],
             ], ["Mode", "Control", "Commitment", "Speed", "Risk"]) +
             H("Analysis") + UL([
                 "<b>Hainbach's price</b>: €14m is 10 times EBITDA and 0.64 times sales. It is more than Nordvía's cash (€9m), "
                 "58% of all the money it can raise and 2.8 years of its own operating profit (€5.0m). The dealers are loyal "
                 "to an owner who is leaving, and Nordvía has no German-speaking manager to run it.",
                 "<b>France</b>: the warranty and the service are the advantage, and a distributor with eleven brands will not build them; the "
                 "subsidiary keeps control at a moderate cost (Q5).",
                 "<b>Mexico</b>: a licence is cheap and avoids the 20% duty by assembling locally, but it hands the battery software (the resource that is "
                 "hard to imitate) to a motorbike assembler and puts the five-year warranty in the hands of a partner with no bicycle service network.",
             ]) +
             H("Calculations, step by step") + WORK(
                 STEP("Price of Hainbach", "Compare the €14m with Hainbach's EBITDA (€1.4m) and sales (€22m), and with what Nordvía has: €9m of cash, "
                      "up to €15m of bank debt and an operating margin of 5.2% on €96m.",
                      f=["multiple = price ÷ EBITDA or ÷ sales",
                         "weight of the price = price ÷ (cash + debt available)"],
                      calc=["EBITDA multiple    = 14 / 1.4 = 10",
                            "sales multiple     = 14 / 22 = 0.64",
                            "money available    = 9 + 15 = 24 €m",
                            "weight of price    = 14 / 24 = 58%",
                            "operating profit   = 0.052 × 96 = 5.0 €m",
                            "years of profit    = 14 / 5.0 = 2.8 years"],
                      r="The price is 10 times EBITDA, 58% of everything Nordvía can raise and 2.8 years of its operating profit."),
                 STEP("Staged deal", "Buy 30% of Hainbach now at the same valuation.",
                      calc=["30% stake          = 0.30 × 14 = 4.2 €m"],
                      r="A stake of €4.2m instead of €14m.")) +
             H("Recommendation") +
             RECO("France: own sales subsidiary. Germany: not a full purchase now but a staged deal: 30% of Hainbach for €4.2m, with the "
                  "owner staying for two years, Nordvía batteries in Hainbach bikes and an option to buy the remaining 70% in 2029. Mexico: no licence; "
                  "revisit after Europe, and never with access to the battery software.")),
        dict(pts=1.5, topic="NPV and payback: France",
             stem="Calculate the net present value at 10% and the payback period of both ways into France (Exhibit 2). "
                  "Which is better on each measure, and what do the numbers leave out? What would happen if the year-5 cash flows were repeated in years "
                  "6 and 7 (discount factors 0.564 and 0.513)?",
             answer=H("Structure") + P("Discount each cash flow, add up, compute payback from the cumulative cash flow, then the sensitivity and "
                                       "what the numbers miss.") +
             T([
                 ["Distributor: discounted cash flow", "−0.200", "0.364", "0.496", "0.526", "0.546", "0.497", "<b>2.23</b>"],
                 ["Distributor: cumulative cash", "−0.2", "0.2", "0.8", "1.5", "2.3", "3.1", ""],
                 ["Subsidiary: discounted cash flow", "−2.000", "−0.364", "0.496", "1.051", "1.366", "1.490", "<b>2.04</b>"],
                 ["Subsidiary: cumulative cash", "−2.0", "−2.4", "−1.8", "−0.4", "1.6", "4.0", ""],
             ], ["€m", "Y0", "Y1", "Y2", "Y3", "Y4", "Y5", "NPV"], num=(1, 2, 3, 4, 5, 6, 7)) +
             H("Calculations, step by step") + WORK(
                 STEP("Discounted cash flows, distributor", "Each cash flow of Exhibit 2 is multiplied by the discount factor of its year (10%).",
                      f="discounted cash flow = cash flow × discount factor",
                      calc=["year 0   = −0.2 × 1.000 = −0.200",
                            "year 1   = 0.4 × 0.909 = 0.364",
                            "year 2   = 0.6 × 0.826 = 0.496",
                            "year 3   = 0.7 × 0.751 = 0.526",
                            "year 4   = 0.8 × 0.683 = 0.546",
                            "year 5   = 0.8 × 0.621 = 0.497"]),
                 STEP("Discounted cash flows, subsidiary", "Same method for the own sales subsidiary.",
                      calc=["year 0   = −2.0 × 1.000 = −2.000",
                            "year 1   = −0.4 × 0.909 = −0.364",
                            "year 2   = 0.6 × 0.826 = 0.496",
                            "year 3   = 1.4 × 0.751 = 1.051",
                            "year 4   = 2.0 × 0.683 = 1.366",
                            "year 5   = 2.4 × 0.621 = 1.490"]),
                 STEP("NPV over five years", "The NPV is the sum of the discounted cash flows of the six years.",
                      f="NPV = sum of cash flow × discount factor",
                      calc=["distributor   = −0.200 + 0.364 + 0.496 + 0.526 + 0.546 + 0.497 = 2.229",
                            "subsidiary    = −2.000 − 0.364 + 0.496 + 1.051 + 1.366 + 1.490 = 2.039",
                            "difference    = 2.23 − 2.04 = 0.19"],
                      r="NPV: distributor €2.23m, subsidiary €2.04m; the distributor wins by only €0.19m."),
                 STEP("Payback", "Add the cash flows without discounting until the total turns positive, then take the fraction of the year in "
                      "which it happens.",
                      f="payback = last year with a negative total + the negative total ÷ cash flow of the next year",
                      calc=["cumulative distributor   = −0.2, 0.2, 0.8, 1.5, 2.3, 3.1",
                            "cumulative subsidiary    = −2.0, −2.4, −1.8, −0.4, 1.6, 4.0",
                            "distributor              = 0 + 0.2 / 0.4 = 0.5 years",
                            "subsidiary               = 3 + 0.4 / 2.0 = 3.2 years"],
                      r="Payback: distributor 0.5 years, subsidiary 3.2 years."),
                 STEP("Years 6 and 7 at year-5 levels", "Repeat the year-5 cash flow and discount it with the two extra factors.",
                      calc=["sum of factors   = 0.564 + 0.513 = 1.077",
                            "distributor      = 0.8 × 1.077 = 0.86 €m",
                            "NPV distributor  = 2.23 + 0.86 = 3.09 €m",
                            "subsidiary       = 2.4 × 1.077 = 2.58 €m",
                            "NPV subsidiary   = 2.04 + 2.58 = 4.62 €m",
                            "cash in year 5   = 2.4 / 0.8 = 3 times"],
                      r="Over seven years the subsidiary is worth €4.62m against €3.09m: it generates three times the cash by year 5."),
                 STEP("Volume in year 5", "Bikes sold in year 5 compared with the 33,400 bikes abroad that the 2030 target needs (Q1).",
                      calc=["subsidiary   = 11,000 / 33,400 = 33%",
                            "distributor  = 6,000 / 33,400 = 18%"])) +
             H("Analysis") + UL([
                 "<b>NPV over five years</b>: the distributor wins by only €0.19m.",
                 "<b>Payback</b>: the distributor is faster (0.5 years against <b>3.2 years</b>) and less risky.",
                 "<b>Years 6 and 7</b> at year-5 levels: as soon as the horizon goes beyond five years, the subsidiary is worth more (<b>€4.62m</b> "
                 "against <b>€3.09m</b>), because by year 5 it generates three times the cash.",
                 "<b>Volume</b>: in year 5 the subsidiary sells 11,000 bikes against 6,000, 33% of the bikes the 2030 target needs against 18%.",
                 "<b>What the numbers leave out</b>: control of dealers and of the service that backs the warranty, the brand built in France, the "
                 "option to reach Belgium and Switzerland from Lyon, and the distributor's incentive (eleven brands, it pushes whichever pays more).",
             ]) +
             RECO("Choose the subsidiary: the NPV gap over five years is small, it reverses with a longer horizon, and the subsidiary gives the control "
                  "and the volume that the strategy needs. Limit the risk by starting in two regions and tying the second wave of hiring to the year-2 "
                  "target of 3,500 bikes.")),
        dict(pts=0.5, topic="Theory: entry modes",
             stem="A company that wants maximum control over its technology and the ability to coordinate its strategy across countries, and accepts "
                  "the highest cost and risk, should enter a foreign market through:",
             opts=[("Exporting through an independent distributor", False), ("A licence or a franchise", False),
                   ("A 50/50 joint venture with a local partner", False), ("A wholly owned subsidiary", True)],
             why="A <b>wholly owned subsidiary</b> protects technology, allows global coordination and captures location and "
                 "experience economies, at the highest cost and risk. Exporting is cheap but suffers transport costs, trade barriers and dependence on "
                 "local agents; licences and franchises cost little but give little control over technology and quality; a joint venture shares cost, "
                 "risk and local knowledge, and also control."),
        dict(pts=1.5, topic="Integrating question: proposal to the board",
             stem="You are Nordvía's CEO. Write the one-page proposal for the 20 January board: which markets, in which order and with which entry "
                  "mode; whether the plan reaches the 35% target for 2030 (bikes needed abroad, plant capacity) or the target should change; how you will "
                  "finance it; and four indicators the board should follow.",
             answer=H("Structure") + P("Decision, sequence and modes; the 2030 arithmetic; financing; indicators.") +
             H("Proposal") + UL([
                 "<b>Sequence and modes.</b> 2027: France through an own sales subsidiary. 2027–2029: Germany through a staged deal with Hainbach (30% "
                 "now, option on the rest in 2029, owner stays, Nordvía batteries in its trekking and cargo bikes). Mexico: not before 2030, and never "
                 "with a licence to the battery software. Why: ADDING points to Europe, CAGE ranks France first and Mexico last, and the NPV of the "
                 "French subsidiary beats the distributor beyond year 5.",
                 "<b>The 2030 arithmetic.</b> 35% needs about €50m abroad (33,400 bikes). The plan gives about €38.4m abroad in 2030, "
                 "<b>29%</b> of revenue: France year 4, Hainbach consolidated from 2029 and other EU online sales. Propose 30% for 2030 and 35% for "
                 "2032, when Hainbach sells Nordvía-battery models.",
                 "<b>Capacity.</b> Vitoria would build 73,000 bikes (81% of 90,000) for Iberia, France and online; Hainbach "
                 "keeps assembling in Germany. Building all 33,400 bikes abroad in Vitoria would need 95,400, beyond capacity: another reason to keep "
                 "Hainbach's plant.",
                 "<b>Financing.</b> France needs up to €2.4m (years 0–1) and 30% of Hainbach €4.2m: €6.6m in 2027 out of €24m available (€9m cash + "
                 "€15m of bank debt). The remaining 70% (about €9.8m at the same valuation) is paid in 2029 from cash flow and debt, only if the "
                 "German dealers stay.",
             ]) +
             H("Calculations, step by step") + WORK(
                 STEP("Revenue abroad in 2030", "Add what each part of the plan sells abroad in 2030 (year 4 in France) and compare it with the "
                      "total, with Iberia flat at €93.1m (Q1).",
                      f="share abroad = revenue abroad ÷ (Iberian revenue + revenue abroad)",
                      calc=["France          = 9,000 × 1,500 / 1,000,000 = 13.5 €m",
                            "Hainbach        = 22 €m",
                            "online EU       = 0.03 × 96 = 2.9 €m",
                            "abroad          = 13.5 + 22 + 2.9 = 38.4 €m",
                            "total           = 93.1 + 38.4 = 131.5 €m",
                            "share abroad    = 38.4 / 131.5 = 29%"],
                      r="The plan reaches 29% abroad in 2030, short of the 35% target."),
                 STEP("Share abroad in 2028 and 2029", "The same sum for the first years, with France at 3,500 bikes in 2028 and 6,500 in 2029, "
                      "and Hainbach consolidated from 2029.",
                      calc=["2028 abroad      = 3,500 × 1,500 / 1,000,000 + 2.9 = 8.15 €m",
                            "2028 share       = 8.15 / (93.1 + 8.15) = 8%",
                            "2029 abroad      = 6,500 × 1,500 / 1,000,000 + 22 + 2.9 = 34.65 €m",
                            "2029 share       = 34.65 / (93.1 + 34.65) = 27%"]),
                 STEP("Capacity of the Vitoria plant", "Bikes built in Vitoria in 2030 for Iberia, France and online sales, against the 90,000 "
                      "of capacity; then the case where all the bikes abroad are built there.",
                      calc=["Vitoria          = 62,000 + 9,000 + 2,000 = 73,000 bikes",
                            "plant used       = 73,000 / 90,000 = 81%",
                            "all abroad       = 62,000 + 33,400 = 95,400 bikes"],
                      r="73,000 bikes use 81% of the plant; building all the bikes abroad in Vitoria (95,400) would exceed it."),
                 STEP("Financing in 2027", "France needs its cash in the first two years and Hainbach 30% of its price; the funds are the cash "
                      "and the bank line.",
                      calc=["France           = 2.0 + 0.4 = 2.4 €m",
                            "30% of Hainbach  = 0.30 × 14 = 4.2 €m",
                            "needed 2027      = 2.4 + 4.2 = 6.6 €m",
                            "available        = 9 + 15 = 24 €m",
                            "remaining 70%    = 0.70 × 14 = 9.8 €m"],
                      r="€6.6m in 2027 out of €24m available; €9.8m more in 2029 if the German dealers stay.")) +
             T([
                 ["Bikes sold in France", "1,000 in 2027, 3,500 in 2028 (subsidiary plan)"],
                 ["French dealers signed and trained in battery service", "≥ 60 by end of 2027"],
                 ["Warranty repair turnaround abroad", "≤ 5 working days"],
                 ["Hainbach dealers retained", "≥ 90% of 160"],
                 ["Revenue from outside Iberia", "8% in 2028, 27% in 2029, 29% in 2030"],
                 ["Group EBIT margin", "back to ≥ 7% in 2028"],
             ], ["Indicator", "Target"]) +
             RECO("Ask the board to approve France now and the 30% stake in Hainbach, to replace “35% in 2030” with “30% in 2030, 35% in 2032”, and "
                  "to review the German option in 2029 against the dealer-retention and service indicators.")),
    ],
)


# ================================================================== CASE 3: Grupo Cendal
CENDAL = dict(
    id="qz-n03", kind="new", order=3,
    title="Grupo Cendal: what to keep, what to sell",
    toc="Grupo Cendal",
    top=[4, 7],
    meta="Internal analysis and portfolio, 10 points, about 3 hours",
    card=dict(sector="Fashion retail", type="Internal analysis and portfolio",
              brief="The five businesses of a family fashion group from Sabadell ask for €93m of investment, but a bond due in 2028 leaves little cash to share.",
              ask="Which businesses to invest in, which to hold for cash and which to sell or restructure?"),
    source=SRC,
    context=[
        P("<b>1. A Sabadell textile family.</b> Grupo Cendal began in 1968 as a weaving mill in Sabadell, the textile town north of Barcelona. In the "
          "1990s the second generation closed the mill and turned the company into a fashion retailer: Cendal Mujer, mid-priced women's fashion "
          "designed in Sabadell and made in nearby workshops. Today the group has five businesses, €522m of sales, 4,100 employees and 360 stores. The "
          "Roura family owns 70% and Lluerna Capital, a private-equity fund, 30% since 2021. Clara Roura, the founder's granddaughter, became CEO in 2024."),
        P("<b>2. Five businesses.</b> <b>Cendal Mujer</b> (190 stores, €320m) is the heart of the group and the leader of its segment in Spain. Its "
          "advantage is speed: a network of 35 partner workshops in Portugal and Morocco, most of them working with Cendal for more than fifteen years, "
          "lets the design team in Sabadell put a new garment in the stores in five weeks, against about twenty for rivals that buy in Asia. Cendal "
          "pays the workshops on time and gives them work all year. Every store is restocked twice a week from the group's logistics hub in Sabadell, "
          "and the Cendal Club loyalty programme has 3.1 million members whose purchases reach the design team every Monday."),
        P("<b>Brezo</b> was created in 2019 for outdoor and athleisure clothing (hiking, running, yoga). It sells 60% online and through 40 stores, "
          "uses the same workshops and the same club, and has grown from €58m to €85m in two years. <b>Cendal Re</b>, launched in 2024, is a resale "
          "platform: customers bring used Cendal garments to any Mujer store in exchange for credit, and the platform cleans, grades and resells them "
          "online. It lost €2.2m in 2026 on €12m of sales, but it has tripled in two years, and new Spanish and EU rules on textile waste are pushing "
          "brands to take responsibility for used garments."),
        P("<b>Lino Casa</b> (home textiles: bedding, towels and curtains; 60 stores) was bought in 2015 to diversify. It buys finished products in "
          "Pakistan and India on six-month cycles, has its own loyalty card and shares only the logistics hub with the rest of the group. "
          "<b>Cendal Kids</b> (children's wear, 70 stores) is the oldest brand after Mujer and the family's favourite, but the children's market "
          "shrinks every year with falling birth rates, online pure players sell basics cheaper, and Kids has lost money for two years."),
        P("<b>3. The cash problem.</b> In 2028 a €60m bond matures, and the banks will refinance only €40m of it. Free cash flow before growth "
          "investment is about €25m a year. For 2027–2029 the five businesses have asked for €93m of investment (Exhibit 1): Brezo wants €40m to "
          "open 30 stores and enter France, Cendal Re €20m for a sorting plant and its platform, Mujer €15m to refit stores, Kids €10m and Lino Casa "
          "€8m. A furniture retailer has offered €30m for 100% of Lino Casa."),
        P("The Kids team has its own plan: close the 40 weakest of its 70 stores, which sell €22m and lose €3.0m a year at store level, at a one-off "
          "cost of €6m, and sell the range in corners inside 120 Mujer stores and online, with an investment of €4m instead of €10m."),
        P("<b>4. The decision.</b> The board meets on 28 January 2027. Lluerna Capital wants “a focused group” and proposes selling Lino Casa and "
          "closing Kids. The founder's son, who chairs the board, says that Kids “is where the family started” and that Cendal Re “burns cash to "
          "please the regulators”. The head of Brezo says the brand will lose its window if it waits a year. Clara Roura must propose which "
          "businesses to invest in, which to keep for cash and which to sell or restructure, and how to fund it."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Grupo Cendal: business units in 2026",
             html=T([
                 ["Cendal Mujer", "330", "320", "11%", "1%", "14%", "10%", "15"],
                 ["Brezo", "58", "85", "9%", "14%", "12%", "10%", "40"],
                 ["Cendal Re", "4", "12", "−18%", "25%", "5%", "18%", "20"],
                 ["Lino Casa", "47", "45", "4%", "3%", "6%", "15%", "8"],
                 ["Cendal Kids", "68", "60", "−3%", "−2%", "4%", "16%", "10"],
                 ["<b>Group</b>", "<b>507</b>", "<b>522</b>", "<b>7.8%</b>", "", "", "", "<b>93</b>"],
             ], ["Business", "Sales 2024 (€m)", "Sales 2026 (€m)", "EBIT margin 2026", "Market growth 2027–29 (% a year)",
                 "Cendal's market share", "Largest rival's share", "Investment requested 2027–29 (€m)"], num=(1, 2, 3, 4, 5, 6, 7)) +
             P("<i>Market shares in each business's segment in Spain. Free cash flow before growth investment: about €25m a year. Bond of €60m due "
               "in 2028, of which €40m will be refinanced.</i>")),
        dict(title="Exhibit 2. Scores from the management workshop (1 = weak, 5 = strong) and shared resources",
             html=T([
                 ["<b>Industry attractiveness</b>", "", "", "", "", "", ""],
                 ["Market size and growth", "40%", "2", "5", "5", "2", "1"],
                 ["Industry margins", "30%", "3", "4", "2", "2", "2"],
                 ["Competitive intensity (5 = mild)", "30%", "3", "3", "2", "2", "2"],
                 ["<b>Competitive strength</b>", "", "", "", "", "", ""],
                 ["Relative market share", "30%", "5", "4", "1", "2", "1"],
                 ["Brand and customer loyalty", "40%", "4", "3", "3", "2", "3"],
                 ["Cost and supply-chain position", "30%", "4", "3", "2", "2", "2"],
                 ["<b>For the ADL matrix</b>", "", "", "", "", "", ""],
                 ["Stage of the industry life cycle", "", "Mature", "Growth", "Embryonic", "Mature", "Declining"],
                 ["Competitive position", "", "Strong", "Favourable", "Weak", "Weak", "Weak"],
             ], ["Factor", "Weight", "Mujer", "Brezo", "Cendal Re", "Lino Casa", "Kids"], num=(1, 2, 3, 4, 5, 6)) +
             P("<i>Weighted scores: 1.0–2.3 low, 2.4–3.6 medium, 3.7–5.0 high.</i>") +
             T([
                 ["35 partner workshops in Portugal and Morocco (5-week cycle)", "Yes", "Yes", "No", "No (Asia, 26 weeks)", "Yes"],
                 ["Design studio in Sabadell", "Yes", "Yes", "No", "No", "Yes"],
                 ["Logistics hub in Sabadell", "Yes", "Yes", "Yes", "Yes", "Yes"],
                 ["Cendal Club (3.1m members)", "Yes", "Yes", "Yes (credit for returns)", "No (own card)", "Yes"],
                 ["Stores", "190", "40", "Take-back in Mujer stores", "60", "70"],
             ], ["Shared resource", "Mujer", "Brezo", "Cendal Re", "Lino Casa", "Kids"])),
        dict(title="Exhibit 3. Voices (board and management, January 2027)",
             html=VOICES([
                 ["Chair, founder's son", "“Kids is where the family started. You don't sell your grandmother's shop because of a bad year.”"],
                 ["Partner at Lluerna Capital", "“Five businesses, and one of them earns more than 85% of the profit. A focused group would be worth more.”"],
                 ["Head of Brezo", "“Two outdoor brands have already opened in France. If we wait one year, the window closes.”"],
                 ["Head of Cendal Re", "“Every garment we take back brings a customer into a Mujer store: 38% of the people who return a garment buy something new the same day.”"],
                 ["Head of sourcing", "“Our workshops are our real asset. It took us twenty years to build them, and they work for us because we pay on time and give them work all year.”"],
                 ["Lino Casa store manager", "“We don't feel part of Cendal. Our suppliers, our card and our customers are different.”"],
                 ["CFO", "“We cannot fund €93m. With the bond, we have about €55m.”"],
             ])),
    ],
    questions=[
        dict(pts=2.0, topic="BCG matrix",
             stem="Build the BCG growth–share matrix for the five businesses: calculate each one's relative market share, place it in the "
                  "matrix with its weight in group sales, and say what the matrix recommends for each and how cash should flow between them.",
             answer=H("Structure") + P("Relative market share = own share / largest rival's share (cut at 1); market growth on the vertical axis (cut "
                                       "at 10%); bubble size = sales. Then the logic of each quadrant and the cash flows.") +
             H("Calculations, step by step") + WORK(
                 STEP("Relative market share", "Exhibit 1 gives Cendal's share and the largest rival's share in each business's segment. The "
                      "ratio says whether Cendal leads (above 1) or follows (below 1).",
                      f="relative market share = Cendal's market share ÷ largest rival's share",
                      calc=["Cendal Mujer  = 14 / 10 = 1.40",
                            "Brezo         = 12 / 10 = 1.20",
                            "Cendal Re     = 5 / 18 = 0.28",
                            "Lino Casa     = 6 / 15 = 0.40",
                            "Cendal Kids   = 4 / 16 = 0.25"],
                      r="Only Mujer and Brezo lead their segments (relative share above 1)."),
                 STEP("Weight in group sales", "Each business's 2026 sales divided by the group's €522m give the size of its bubble.",
                      f="share of sales = business sales ÷ group sales",
                      calc=["Cendal Mujer  = 320 / 522 = 61%",
                            "Brezo         = 85 / 522 = 16%",
                            "Cendal Re     = 12 / 522 = 2%",
                            "Lino Casa     = 45 / 522 = 9%",
                            "Cendal Kids   = 60 / 522 = 11%"]),
                 STEP("EBIT by business", "Sales 2026 times the EBIT margin of Exhibit 1 gives each business's profit, and the sum is the "
                      "group's.",
                      f="EBIT = sales 2026 × EBIT margin",
                      calc=["Cendal Mujer  = 320 × 11% = 35.2 €m",
                            "Brezo         = 85 × 9% = 7.65 €m",
                            "Cendal Re     = 12 × −18% = −2.16 €m",
                            "Lino Casa     = 45 × 4% = 1.8 €m",
                            "Cendal Kids   = 60 × −3% = −1.8 €m",
                            "",
                            "group EBIT    = 35.2 + 7.7 − 2.2 + 1.8 − 1.8 = 40.7 €m",
                            "group margin  = 40.7 / 522 = 7.8%"],
                      r="The group earns €40.7m of EBIT, a margin of 7.8%."),
                 STEP("Dependence on the cash cow", "How much of the profit Mujer produces, how fast Brezo grows, and how the sales split "
                      "between the future and the dogs.",
                      calc=["Mujer in group EBIT    = 35.2 / 40.7 = 87%",
                            "Brezo in two years     = 85 / 58 = 1.47, so +47%",
                            "Brezo per year         = 1.21 × 1.21 = 1.46, so about 21% a year",
                            "star + question mark   = (85 + 12) / 522 = 19% of sales",
                            "two dogs               = (45 + 60) / 522 = 20% of sales"],
                      r="87% of the profit and 61% of the sales depend on one business in a market growing 1%; the future is only 19% of "
                        "sales.")) +
             T([
                 ["Cendal Mujer", "1.40", "1%", "Cash cow", "61%", "35.2"],
                 ["Brezo", "1.20", "14%", "Star", "16%", "7.7"],
                 ["Cendal Re", "0.28", "25%", "Question mark", "2%", "−2.2"],
                 ["Lino Casa", "0.40", "3%", "Dog", "9%", "1.8"],
                 ["Cendal Kids", "0.25", "−2%", "Dog", "11%", "−1.8"],
                 ["<b>Group</b>", "", "", "", "100% (€522m)", "<b>40.7 (7.8%)</b>"],
             ], ["Business", "Relative share", "Market growth", "Quadrant", "Share of sales", "EBIT 2026 (€m)"], num=(1, 2, 4, 5)) +
             FIG(fig_bcg(), "Grupo Cendal in the BCG matrix (bubble area proportional to sales). Cash should flow from the cow to the star and, in "
                            "stages, to the question mark.") +
             H("Analysis") + UL([
                 "<b>Mujer, cash cow</b>: leader in a market growing 1%; it earns 87% of group EBIT. BCG says: hold the position with "
                 "maintenance investment and use its cash to fund the star and the chosen question marks.",
                 "<b>Brezo, star</b>: leader in a market growing 14%, and growing faster than its market (58 → 85, +47% in two years, about 21% a "
                 "year). Invest to keep the leadership; when the market slows it will be the next cash cow.",
                 "<b>Cendal Re, question mark</b>: a market growing 25% where Cendal has about a quarter of the leader's share (0.28). It absorbs cash, "
                 "and BCG asks for a choice: invest heavily to become a leader, or leave.",
                 "<b>Lino Casa and Kids, dogs</b>: low relative share in markets growing 3% and −2%. BCG suggests harvesting or divesting; Kids also "
                 "loses money.",
                 "<b>Balance</b>: 61% of sales depend on one cow in a flat market; the future (star plus question mark) is only 19% "
                 "of sales, and 20% sits in the two dogs.",
             ]) +
             RECO("Cash should flow from Mujer to Brezo first and, selectively, to Cendal Re; the two dogs should get no growth investment. The €8m "
                  "and €10m requested by Lino Casa and Kids are the first candidates to cut.")),
        dict(pts=1.5, topic="McKinsey/GE matrix",
             stem="Calculate the weighted industry-attractiveness and competitive-strength scores from Exhibit 2, place the five businesses in the "
                  "nine-cell McKinsey/GE matrix and compare the result with the BCG. Where do the two matrices disagree, and why?",
             answer=H("Structure") + P("Weighted scores, the cell and the zone for each business, then the comparison with the BCG.") +
             H("Calculations, step by step") + WORK(
                 STEP("Industry attractiveness", "Each factor's score in Exhibit 2 is multiplied by its weight (market size and growth 40%, "
                      "industry margins 30%, competitive intensity 30%) and the products are added.",
                      f="attractiveness = Σ (weight × score) over the three industry factors",
                      calc=["Cendal Mujer  = 0.4 × 2 + 0.3 × 3 + 0.3 × 3 = 2.6",
                            "Brezo         = 0.4 × 5 + 0.3 × 4 + 0.3 × 3 = 4.1",
                            "Cendal Re     = 0.4 × 5 + 0.3 × 2 + 0.3 × 2 = 3.2",
                            "Lino Casa     = 0.4 × 2 + 0.3 × 2 + 0.3 × 2 = 2.0",
                            "Cendal Kids   = 0.4 × 1 + 0.3 × 2 + 0.3 × 2 = 1.6"],
                      r="Brezo is the only business in a highly attractive industry (4.1); Mujer and Cendal Re are medium; Lino Casa and Kids "
                        "are low."),
                 STEP("Competitive strength", "Same method with the strength factors (relative share 30%, brand and loyalty 40%, cost and "
                      "supply-chain position 30%).",
                      f="strength = Σ (weight × score) over the three strength factors",
                      calc=["Cendal Mujer  = 0.3 × 5 + 0.4 × 4 + 0.3 × 4 = 4.3",
                            "Brezo         = 0.3 × 4 + 0.4 × 3 + 0.3 × 3 = 3.3",
                            "Cendal Re     = 0.3 × 1 + 0.4 × 3 + 0.3 × 2 = 2.1",
                            "Lino Casa     = 0.3 × 2 + 0.4 × 2 + 0.3 × 2 = 2.0",
                            "Cendal Kids   = 0.3 × 1 + 0.4 × 3 + 0.3 × 2 = 2.1"],
                      r="Only Mujer is highly strong (4.3); Brezo is medium (3.3); the other three are low (2.0 to 2.1).")) +
             T([
                 ["Cendal Mujer", "<b>2.6</b> (medium)", "<b>4.3</b> (high)", "Green: invest to hold and grow selectively"],
                 ["Brezo", "<b>4.1</b> (high)", "<b>3.3</b> (medium)", "Green: invest and grow"],
                 ["Cendal Re", "<b>3.2</b> (medium)", "<b>2.1</b> (low)", "Red: harvest or divest"],
                 ["Lino Casa", "<b>2.0</b> (low)", "<b>2.0</b> (low)", "Red: divest"],
                 ["Cendal Kids", "<b>1.6</b> (low)", "<b>2.1</b> (low)", "Red: harvest or divest"],
             ], ["Business", "Industry attractiveness", "Competitive strength", "Cell and zone"]) +
             P("Zones: green (invest) = high-high, high attractiveness with medium strength, medium attractiveness with high strength; yellow "
               "(selective) = the diagonal; red (harvest or divest) = the three cells at the bottom right.") +
             H("Comparison with the BCG") + UL([
                 "<b>They agree</b> on Brezo (invest) and on Lino Casa and Kids (no growth investment).",
                 "<b>Mujer</b>: BCG says “milk it”; GE says that a strong position in a market of medium attractiveness still deserves investment to "
                 "defend it. The €15m refit is justified: it protects 87% of the group's profit.",
                 "<b>Cendal Re</b>: BCG leaves the choice open (question mark); GE puts it in the red zone, because as a standalone business its market "
                 "has thin margins and intense competition, and Cendal is weak in it.",
                 "<b>Why they differ</b>: BCG uses two single measures (growth and relative share); GE weighs several factors, including margins, "
                 "intensity and brand. Neither sees the links between businesses: Cendal Re brings customers into Mujer stores (38% buy something new "
                 "the same day) and prepares the group for the textile-waste rules.",
             ]) +
             RECO("Follow both matrices where they agree. For Cendal Re the matrices disagree because its value is not standalone: fund it in stages, "
                  "tied to milestones that measure that link (break-even and the share of returners who buy new).")),
        dict(pts=1.0, topic="ADL matrix",
             stem="Place the businesses in the Arthur D. Little matrix using the life-cycle stage and the competitive position in "
                  "Exhibit 2. What strategy does it suggest for each, and what does it add to the BCG and GE views?",
             answer=H("Structure") + P("Stage × position for each business, the natural strategy of its zone, and what the ADL adds: the two "
                                       "kinds of risk.") +
             T([
                 ["Cendal Mujer", "Mature", "Strong", "Natural development: hold the position, grow with the market, reinvest moderately", "Low sector, low competitive"],
                 ["Brezo", "Growth", "Favourable", "Selective development: invest to move up to a strong position", "Medium sector, medium competitive"],
                 ["Cendal Re", "Embryonic", "Weak", "Prove viability: small, staged bets; withdraw if it does not find a niche", "High sector, high competitive"],
                 ["Lino Casa", "Mature", "Weak", "Prove viability or phased withdrawal", "Low sector, high competitive"],
                 ["Cendal Kids", "Declining", "Weak", "Withdraw, or keep only a defensible niche", "Shrinking demand, high competitive"],
             ], ["Business", "Stage", "Position", "Suggested strategy", "Risk"]) +
             UL([
                 "<b>What it adds</b>: the life cycle and an explicit reading of risk. Sector risk falls as the industry matures; competitive risk falls "
                 "as the position improves. Cendal Re carries both risks at once, which supports staged funding rather than the €20m requested.",
                 "<b>Kids</b>: a declining industry and a weak position mean the problem is structural, not “a bad year” as the chair says. With no "
                 "strength to lead the industry, the options in decline are a niche or a harvest, not growth investment.",
             ]) +
             RECO("ADL confirms the roles: Mujer and Brezo develop, Cendal Re proves viability in stages, Lino Casa and Kids move towards withdrawal or "
                  "a small niche.")),
        dict(pts=1.5, topic="Value chain and VRIO",
             stem="Use the value chain and the VRIO test to identify Cendal's sources of "
                  "sustainable advantage. Assess at least three resources or capabilities from the case and show which businesses use them. What does "
                  "this imply for the portfolio?",
             answer=H("Structure") + P("Locate value creation along the chain, run the four VRIO questions on the key resources, then match "
                                       "resources to businesses.") +
             H("Value chain") + UL([
                 "<b>Inbound logistics and operations</b>: design studio in Sabadell plus 35 near-shore workshops, giving a 5-week cycle against 20 for rivals.",
                 "<b>Outbound logistics</b>: one hub restocking every store twice a week.",
                 "<b>Marketing and sales</b>: stores and the Cendal Club (3.1m members, data to design every Monday).",
                 "<b>Service</b>: take-back of used garments in Mujer stores (Cendal Re).",
                 "<b>Support</b>: procurement built on long relationships (paying on time, work all year), technology (club data, resale platform).",
             ]) +
             T([
                 ["Workshop network and the 5-week cycle", "Yes: fresher collections, fewer markdowns", "Yes: rivals need 20 weeks",
                  "Yes: 15+ years of relationships (path dependence, social complexity)", "Yes: studio, hub and club data work together", "<b>Sustained advantage</b>"],
                 ["Cendal Club and its weekly data", "Yes", "Partly: other chains have clubs", "Partly", "Yes in Mujer, Brezo, Kids and Re; not in Lino Casa",
                  "Temporary advantage"],
                 ["Take-back in stores and resale", "Yes: traffic and readiness for the rules", "Yes, today", "No: easy to copy in a few years",
                  "Partly: still loses money", "Temporary advantage"],
                 ["Logistics hub, store network", "Yes", "No", "No", "Yes", "Competitive parity"],
             ], ["Resource", "Valuable", "Rare", "Hard to imitate", "Organised", "Result"]) +
             UL([
                 "Mujer, Brezo and Kids use the sustained advantage (workshops and studio) and the club; Cendal Re uses the club and the Mujer stores.",
                 "Lino Casa uses none of them except the hub: it buys in Asia on 26-week cycles and has its own card. The group adds nothing to it "
                 "(no parenting advantage), and its store manager says so.",
             ]) +
             RECO("Cendal's corporate advantage is near-shore speed plus the club. The businesses that use them belong in the portfolio; Lino Casa does "
                  "not, and is worth more to a parent with furniture stores and its own Asian sourcing.")),
        dict(pts=0.5, topic="Theory: BCG matrix",
             stem="In the BCG matrix, a business with a relative market share of 0.4 in a market growing at 18% a year is:",
             opts=[("A star", False), ("A cash cow", False), ("A question mark", True), ("A dog", False)],
             why="Relative share = own share / largest rival's share; 0.4 is below 1 (it is not the leader), and 18% is above the 10% growth line. High "
                 "growth with low relative share is a <b>question mark</b>: it absorbs cash, and the company must choose "
                 "between investing to become a leader or leaving."),
        dict(pts=1.5, topic="Restructuring: Lino Casa and Cendal Kids",
             stem="Evaluate the €30m offer for Lino Casa (what multiple of its profit is it, and who is the better parent?) and the Kids restructuring "
                  "plan (effect on Kids' EBIT and payback of the closure cost). Which restructuring option (sell, harvest, close, restructure) do you "
                  "recommend for each, and how does it address the views on the board?",
             answer=H("Structure") + P("Numbers for each business, the option chosen, then the stakeholders on the board.") +
             H("Lino Casa") + WORK(
                 STEP("Price of the offer", "Compare the €30m offered with what Lino Casa earns and sells today (Exhibit 1).",
                      f=["EBIT = sales 2026 × EBIT margin",
                         "multiple of EBIT = offer ÷ EBIT",
                         "multiple of sales = offer ÷ sales"],
                      calc=["EBIT              = 45 × 4% = 1.8 €m",
                            "multiple of EBIT  = 30 / 1.8 = 16.7 times",
                            "multiple of sales = 30 / 45 = 0.67 times",
                            "sales change      = 45 / 47 − 1 = −4%"],
                      r="The offer is 16.7 times EBIT, for a business whose sales fall 4%.")) + UL([
                 "The offer of €30m is <b>16.7 times EBIT</b> and 0.67 times sales, for a business whose "
                 "sales are falling (47 → 45, −4%). Keeping it, Cendal would need almost 17 years of today's profit to earn what the buyer pays now.",
                 "Selling also saves the €8m investment request.",
                 "<b>Better parent</b>: a furniture retailer sells bedding and curtains next to beds and sofas and shares the Asian sourcing; Cendal "
                 "shares only a hub with it.",
                 "<b>Option: sell</b> (asset restructuring).",
             ]) +
             H("Cendal Kids") + WORK(
                 STEP("Effect on Kids' EBIT", "Closing the 40 weakest stores removes their sales and their store-level loss (€22m and €3.0m a "
                      "year). Kids' EBIT in 2026 is 60 × −3% = −1.8 (Exhibit 1).",
                      calc=["EBIT after closure  = −1.8 + 3.0 = 1.2 €m",
                            "sales after closure = 60 − 22 = 38 €m",
                            "EBIT margin         = 1.2 / 38 = 3.2%"],
                      r="Kids' EBIT goes from −€1.8m to +€1.2m (a margin of 3.2%), before any sales won back in the corners."),
                 STEP("Payback and cash needed", "The one-off closure cost is recovered with the loss that stops; the plan also needs the "
                      "smaller investment.",
                      f="payback = one-off cost ÷ yearly loss avoided",
                      calc=["payback      = 6 / 3.0 = 2 years",
                            "cash needed  = 6 + 4 = 10 €m"],
                      r="Payback in 2 years; cash needed equals the original €10m request.")) + UL([
                 "Closing the 40 weakest stores turns Kids' EBIT from −1.8 into <b>+€1.2m</b> on €38m of sales (3.2%), before any sales won "
                 "back in the corners.",
                 "One-off cost €6m: payback <b>2 years</b>. Investment falls from €10m to €4m, so the cash needed (€10m) equals the "
                 "original request, but it turns a loss into a profit.",
                 "<b>Option: restructure</b> (retrench into a smaller, profitable brand). Selling is not realistic (no buyer for a loss-making brand in "
                 "a declining market), and Kids uses the workshops, the studio and the club; corners in 120 Mujer stores use the family traffic that is "
                 "already there.",
             ]) +
             H("The board") + UL([
                 "<b>Chair</b>: Kids stays, smaller and profitable; the family brand survives.",
                 "<b>Lluerna Capital</b>: focus, €30m of cash at a high multiple, and the Kids loss stopped.",
                 "<b>Employees</b>: staff of the 40 closed stores can move to the corners and to the 30 new Brezo stores; Lino Casa's team goes with "
                 "the business to the buyer.",
             ]) +
             RECO("Sell Lino Casa for €30m; restructure Kids into corners inside the Mujer network and online, closing 40 stores.")),
        dict(pts=2.0, topic="Integrating question: the portfolio plan",
             stem="You are the CEO. Write the one-page portfolio plan for the 28 January board: the role of each business (invest, keep for cash, "
                  "restructure, sell), how you allocate the €55m plus any disposal proceeds among the investment requests, what you say to the chair "
                  "and to Lluerna Capital, and four indicators with targets for 2029.",
             answer=H("Structure") + P("Roles, money, profit effect, messages to the board, indicators.") +
             H("Calculations, step by step") + WORK(
                 STEP("Money available and committed", "Three years of free cash flow, less the part of the €60m bond the banks will not "
                      "refinance, plus the sale of Lino Casa; then what the plan commits.",
                      f="available = years × free cash flow − (bond − refinanced) + disposal proceeds",
                      calc=["from operations  = 3 × 25 − (60 − 40) = 55 €m",
                            "with the sale    = 55 + 30 = 85 €m",
                            "committed        = 15 + 40 + 10 + 4 + 6 = 75 €m",
                            "reserved         = 85 − 75 = 10 €m"],
                      r="€85m available, €75m committed and €10m reserved for the second tranche of Cendal Re."),
                 STEP("Pro forma EBIT and margin", "Start from the 2026 group EBIT, take out Lino Casa (sold) and add back the store-level loss "
                      "of the Kids stores that close; sales lose Lino Casa and the €22m of the closed stores.",
                      calc=["EBIT   = 40.7 − 1.8 + 3.0 = 41.9 €m",
                            "sales  = 522 − 45 − 22 = 455 €m",
                            "margin = 41.9 / 455 = 9.2%"],
                      r="The group margin goes from 7.8% to 9.2%."),
                 STEP("Brezo target 2029", "Brezo's sales of €85m growing 15% a year for three years (2027, 2028 and 2029).",
                      calc=["sales 2029 = 85 × 1.15 × 1.15 × 1.15 = 129.3 €m"],
                      r="About €130m of sales in 2029.")) +
             T([
                 ["Cendal Mujer", "Cash cow: defend the position and fund the group", "15", "15"],
                 ["Brezo", "Star: invest to grow (30 stores, then France)", "40", "40"],
                 ["Cendal Re", "Question mark: staged bet", "20", "10 now + 10 if milestones are met"],
                 ["Lino Casa", "Sell for €30m", "8", "0"],
                 ["Cendal Kids", "Restructure: 30 stores, corners, online", "10", "4 + 6 closure cost"],
                 ["<b>Total</b>", "", "<b>93</b>", "<b>75 committed + 10 reserved</b>"],
             ], ["Business", "Role", "Requested (€m)", "Proposed (€m)"], num=(2,)) +
             H("Analysis") + UL([
                 "<b>Money</b>: available €55m, plus €30m from Lino Casa = €85m. Committed: €75m. The "
                 "remaining €10m is reserved for Cendal Re's second tranche.",
                 "<b>Profit</b>: pro forma 2026 EBIT of €41.9m (Lino Casa sold, Kids stores closed) on €455m of "
                 "sales: a margin of <b>9.2%</b> against 7.8%.",
                 "<b>To the chair</b>: Kids is kept, but ADL shows a structural decline, not a bad year; the brand survives because it shrinks.",
                 "<b>To Lluerna Capital</b>: the group is focused on the businesses that share the workshops and the club; Lino Casa is sold at 16.7 "
                 "times EBIT; Cendal Re only gets money against milestones.",
             ]) +
             T([
                 ["Brezo sales and EBIT margin", "≥ €130m (15% a year from €85m) and ≥ 10%"],
                 ["Cendal Re", "EBIT ≥ 0 by 2028; ≥ 35% of returners buy new the same day (38% today)"],
                 ["Cendal Mujer", "EBIT margin ≥ 11%; design-to-store ≤ 5 weeks"],
                 ["Cendal Kids", "EBIT margin ≥ 3%"],
                 ["Group EBIT margin", "≥ 9%"],
             ], ["Indicator", "Target 2029"]) +
             RECO("Approve the sale of Lino Casa, the Kids restructuring, the full €40m for Brezo and €10m for Cendal Re, with the second €10m "
                  "released only if Cendal Re breaks even in 2028.")),
    ],
)


# ================================================================== CASE 4: Olla Viva
OLLA = dict(
    id="qz-n04", kind="new", order=4,
    title="Olla Viva: pivot or persevere",
    toc="Olla Viva",
    top=[2, 5],
    meta="Lean Startup and unit economics, 10 points, about 3 hours",
    card=dict(sector="Meal delivery", type="Lean Startup and unit economics",
              brief="A Madrid start-up selling home-cooked meals in jars stopped growing at home delivery, while a pilot with office fridges takes off and cash runs low.",
              ask="Persevere with home subscriptions, pivot to offices, or try both?"),
    source=SRC,
    context=[
        P("<b>1. Two engineers and a borrowed kitchen.</b> Irene Salvat and Pablo Mena, two industrial engineers who had shared a flat in Madrid, "
          "wanted to fix a problem they both had: no time to cook and no wish to live on takeaways. In November 2024 they posted a simple form in "
          "a few WhatsApp groups: a weekly menu of five healthy, home-style meals for €49, delivered on Sunday in returnable glass jars. They cooked "
          "on Saturdays in the kitchen of a relative's restaurant and delivered in Pablo's car. In the first week 38 people paid. In January 2025 they "
          "founded Olla Viva, with the mission “home-style, healthy food for people with no time to cook”."),
        P("<b>2. Growing on Instagram.</b> During 2025 they rented a central kitchen in Getafe, hired a head chef and six cooks, signed a two-year "
          "contract with a farmers' cooperative from the Tajo valley that supplies 60% of their vegetables with minimum volumes, and outsourced "
          "home delivery to a riders' cooperative of nine riders. They raised €300k from family and friends and €900k from business angels. Growth "
          "came from Instagram and food influencers: followers went from 3,000 to 48,000, the press wrote about the glass jars, and the founders "
          "celebrated each milestone of meals served."),
        P("Behind the celebrations, the subscription stopped growing. From the end of 2025 active subscribers stayed at around 1,000, even though "
          "paid marketing kept rising every quarter. Each new subscriber cost more, and more of them cancelled every month (Exhibit 1). The team "
          "kept improving the product (new recipes, a new app, nicer jars), but each change took weeks and nobody measured whether it changed "
          "anything. Reviews repeated the same complaint: the menu repeats, and people pause or cancel."),
        P("<b>3. An accident in an office.</b> In March 2026 the HR director of a software company with 140 employees and no canteen asked whether "
          "Olla Viva could feed her staff. The founders rented a smart fridge, filled it every morning and let employees pay with the app: €6.50 a "
          "meal, half paid by the company as an employee benefit. By the end of September, 14 companies had signed up through word of mouth and "
          "one salesperson, and only one had cancelled. Each site eats about 400 meals a month, and about 8% of meals go unsold (Exhibit 2)."),
        P("<b>4. Running out of cash.</b> At the end of November 2026 Olla Viva has €380k in the bank and burns €95k a month, €28k of it in paid "
          "marketing for the home subscription. Cierzo Ventures, a venture-capital fund, has offered to lead a €1.5m round if the company focuses on "
          "offices and has 40 sites running by June 2027; the offer expires on 31 January. The kitchen can produce 30,000 meals a month and uses "
          "two-thirds of it."),
        P("<b>5. The decision.</b> The founders meet their investors on 15 December 2026. The business angels invested in a consumer brand; the "
          "riders and the farmers have contracts; the head chef did not join to fill fridges; and a municipal health inspection in October announced "
          "new rules for unattended fridges (Exhibit 3). Irene and Pablo must decide whether to persevere with the home subscription, pivot to "
          "offices or try to do both, and present a plan their investors and partners can support."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Home subscription (B2C): quarterly figures",
             html=T([
                 ["Instagram followers (thousand)", "3", "8", "15", "24", "33", "41", "48"],
                 ["Meals served, cumulative (thousand)", "7", "30", "65", "109", "155", "201", "245"],
                 ["Paid marketing (€k)", "13.0", "31.2", "45.6", "57.6", "66.0", "77.0", "84.0"],
                 ["New subscribers", "260", "520", "570", "640", "660", "700", "700"],
                 ["Active subscribers at quarter end", "240", "620", "870", "1,010", "1,030", "1,020", "970"],
                 ["Monthly churn (share of subscribers who cancel each month)", "9%", "12%", "15%", "18%", "21%", "23%", "25%"],
             ], ["", "Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"], num=(1, 2, 3, 4, 5, 6, 7))),
        dict(title="Exhibit 2. Unit economics: home subscription against the office pilot (April–September 2026)",
             html=T([
                 ["Price", "€49 per box of 5 meals", "€6.50 per meal (the company pays half)"],
                 ["Volume", "3.0 boxes per subscriber per month", "400 meals per site per month"],
                 ["Revenue per customer per month", "€147", "€2,600 per site"],
                 ["Food, packaging, waste, delivery and payment costs", "€35.60 per box", "€1,600 per site per month"],
                 ["Contribution per customer per month", "€40.20", "€1,000 per site"],
                 ["Acquisition cost (CAC)", "Paid marketing / new subscribers (Exhibit 1)", "€3,000 per site (sales time and a free first month)"],
                 ["Equipment", "None", "Smart fridge, €4,500 per site, owned by Olla Viva"],
                 ["Cancellations", "Monthly churn in Exhibit 1", "1 cancellation in 50 site-months observed"],
                 ["Customers at 30 September 2026", "970 subscribers", "13 active sites"],
             ], ["", "Home subscription (B2C)", "Olla Viva Office (B2B pilot)"]) +
             P("<i>Lifetime value (LTV) = monthly contribution / monthly churn. Cash at the end of November 2026: €380k; monthly burn €95k, of which "
               "€28k is paid B2C marketing.</i>")),
        dict(title="Exhibit 3. Voices of the stakeholders (November 2026)",
             html=VOICES([
                 ["Lead business angel (€400k in the seed round)", "“I invested in a consumer brand with 48,000 followers, not in a vending-machine company.”"],
                 ["Partner at Cierzo Ventures", "“We will lead €1.5m if you focus on offices: 40 sites by June 2027. Our offer expires on 31 January.”"],
                 ["Riders' cooperative (nine riders)", "“One van to the offices every morning means 70% fewer hours for us. We have a contract until June 2027.”"],
                 ["Tajo farmers' cooperative", "“Our contract has minimum volumes until December 2027. We planted for you.”"],
                 ["Head chef", "“I came here to cook for families, not to fill fridges.”"],
                 ["HR director of a pilot client", "“Employees love it, and it costs us less than meal vouchers. Our CFO wants the figures every quarter.”"],
                 ["B2C subscriber (online review)", "“Great food, but the menu repeats every two weeks. I've paused three times.”"],
                 ["Municipal health inspector", "“From January, unattended fridges with ready meals need continuous temperature records and full labelling.”"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Lean Startup: MVP and metrics",
             stem="Assess how Olla Viva has applied the Lean Startup method (build–measure–learn). Was the November 2024 "
                  "test a good minimum viable product? Which hypotheses (value and growth) has the company validated and which "
                  "not? Which of its metrics are vanity metrics and which are actionable?",
             answer=H("Structure") + P("Judge the MVP, then each hypothesis with evidence, then the metrics, and finish with what the company should "
                                       "have done differently.") +
             H("Calculations, step by step") + WORK(
                 STEP("Growth hypothesis in numbers", "Compare the first and last quarters of Exhibit 1: CAC (paid marketing divided by new "
                      "subscribers), quarterly marketing from Q4 2025, and the followers.",
                      calc=["CAC Q1 25         = 13,000 / 260 = 50 €",
                            "CAC Q3 26         = 84,000 / 700 = 120 €",
                            "CAC growth        = 120 / 50 = 2.4 times",
                            "marketing growth  = 84.0 / 57.6 − 1 = 46%",
                            "follower growth   = 48 / 3 = 16 times"],
                      r="CAC rose 2.4 times and marketing 46% while subscribers stayed flat; followers grew 16 times.")) +
             H("Analysis") + UL([
                 "<b>The MVP was good</b>: cheap (a form in WhatsApp groups, a borrowed kitchen, a private car), fast (one week) and it asked for real "
                 "money: 38 people paid. It validated the <b>value hypothesis</b> for early adopters: some people will pay €49 for five healthy meals.",
                 "<b>The growth hypothesis failed</b>: paid acquisition does not scale profitably. CAC rose from €50 to €120 (×2.4), churn from 9% to "
                 "25% a month, and active subscribers have been flat at about 1,000 since Q4 2025 although quarterly marketing rose 46% (57.6 → 84.0).",
                 "<b>After the MVP the loop broke</b>: the team went into build mode (recipes, app, jars) with no hypothesis and no measurement, each "
                 "change taking weeks. Build–measure–learn needs a hypothesis, an experiment and a metric that decides.",
                 "<b>Vanity metrics</b>: Instagram followers (3k → 48k, ×16), cumulative meals served (245k) and press coverage: they only go up and do "
                 "not tell the team what to do. <b>Actionable metrics</b>: CAC, monthly churn, contribution per box, LTV/CAC and retention by cohort.",
                 "<b>The office pilot is the method done right</b>: a customer asked for it, a rented fridge was the MVP, and the team measured churn "
                 "and contribution per site.",
             ]) +
             RECO("Validated: value for early adopters (B2C) and value for companies (B2B pilot). Not validated: profitable growth of the home "
                  "subscription. Each future change should start with a written hypothesis and a pass/fail threshold on an actionable metric.")),
        dict(pts=2.0, topic="Unit economics: CAC, LTV and churn",
             stem="For the home subscription, calculate the CAC in each quarter, and the lifetime value (LTV), the LTV/CAC ratio and the months needed "
                  "to recover the CAC in Q1 2025 and in Q3 2026. Do the same for Olla Viva Office (count the fridge as part of the acquisition cost). "
                  "What would the office LTV/CAC be if the real churn were 5% a month? Conclude.",
             answer=H("Structure") + P("CAC by quarter, then LTV = monthly contribution / monthly churn for each model, the ratio against the usual "
                                       "benchmark of 3, the payback in months and a sensitivity on the office churn.") +
             H("Calculations, step by step") + WORK(
                 STEP("CAC by quarter", "Paid marketing of each quarter (Exhibit 1) divided by the new subscribers it brought.",
                      f="CAC = paid marketing ÷ new subscribers",
                      calc=["Q1 25  = 13,000 / 260 = 50 €",
                            "Q2 25  = 31,200 / 520 = 60 €",
                            "Q3 25  = 45,600 / 570 = 80 €",
                            "Q4 25  = 57,600 / 640 = 90 €",
                            "Q1 26  = 66,000 / 660 = 100 €",
                            "Q2 26  = 77,000 / 700 = 110 €",
                            "Q3 26  = 84,000 / 700 = 120 €"],
                      r="The cost of a subscriber rose every quarter, from €50 to €120."),
                 STEP("Lifetime and LTV", "A customer stays on average 1 divided by the monthly churn months, and over that time contributes "
                      "the monthly contribution of Exhibit 2 (€40.20 per subscriber, €1,000 per site). The office churn is 1 cancellation in 50 "
                      "site-months.",
                      f=["expected lifetime = 1 ÷ monthly churn",
                         "LTV = monthly contribution ÷ monthly churn"],
                      calc=["office churn           = 1 / 50 = 2%",
                            "",
                            "lifetime B2C Q1 25    = 1 / 0.09 = 11.1 months",
                            "lifetime B2C Q3 26    = 1 / 0.25 = 4 months",
                            "lifetime office       = 1 / 0.02 = 50 months",
                            "lifetime office 5%    = 1 / 0.05 = 20 months",
                            "",
                            "LTV B2C Q1 25         = 40.2 / 0.09 = 447 €",
                            "LTV B2C Q3 26         = 40.2 / 0.25 = 161 €",
                            "LTV office            = 1,000 / 0.02 = 50,000 €",
                            "LTV office, churn 5%  = 1,000 / 0.05 = 20,000 €"]),
                 STEP("LTV / CAC and payback", "The usual benchmark is a ratio of at least 3. For the office the acquisition cost counts the "
                      "€3,000 of sales and free month plus the €4,500 fridge. Payback is the months of contribution needed to recover it.",
                      f=["LTV / CAC = LTV ÷ acquisition cost",
                         "months to recover = acquisition cost ÷ monthly contribution"],
                      calc=["office acquisition cost = 3,000 + 4,500 = 7,500 €",
                            "",
                            "ratio B2C Q1 25        = 447 / 50 = 8.9",
                            "ratio B2C Q3 26        = 161 / 120 = 1.3",
                            "ratio office           = 50,000 / 7,500 = 6.7",
                            "ratio office, churn 5% = 20,000 / 7,500 = 2.7",
                            "",
                            "payback B2C Q1 25      = 50 / 40.2 = 1.2 months",
                            "payback B2C Q3 26      = 120 / 40.2 = 3.0 months",
                            "payback office         = 7,500 / 1,000 = 7.5 months"],
                      r="B2C falls from 8.9 to 1.3; the office model has 6.7, and still 2.7 if churn were 5%."),
                 STEP("Reading the office against B2C", "How many subscribers one site is worth, and the value a site still adds at 5% "
                      "churn.",
                      calc=["subscribers per site = 1,000 / 40.2 = 25",
                            "B2C margin left Q3 26 = 161 − 120 = 41 €",
                            "value at 5% churn   = 20,000 − 7,500 = 12,500 €"])) +
             T([
                 ["Monthly contribution", "€40.20", "€40.20", "€1,000", "€1,000"],
                 ["Monthly churn", "9%", "25%", "2%", "5% (stress test)"],
                 ["Expected lifetime (1 / churn)", "11.1 months", "4 months", "50 months", "20 months"],
                 ["LTV", "€447", "€161", "€50,000", "€20,000"],
                 ["Acquisition cost", "€50", "€120", "€7,500", "€7,500"],
                 ["<b>LTV / CAC</b>", "<b>8.9</b>", "<b>1.3</b>", "<b>6.7</b>", "<b>2.7</b>"],
                 ["Months to recover the CAC", "1.2", "3.0", "7.5", "7.5"],
             ], ["", "B2C Q1 2025", "B2C Q3 2026", "Office (pilot)", "Office if churn 5%"]) +
             H("Analysis") + UL([
                 "<b>B2C</b>: the early adopters were very profitable (ratio 8.9); the mainstream customers bought with Instagram ads are not. In Q3 2026 "
                 "a subscriber leaves €161 of contribution for a €120 CAC: €41 left to pay for the kitchen, the staff and the founders. A ratio of 1.3 "
                 "is far below 3: every euro of extra marketing barely pays for itself.",
                 "<b>Office</b>: one site contributes as much as 25 subscribers, and recovers its acquisition cost and fridge in 7.5 months.",
                 "<b>Small sample</b>: the 2% churn comes from one cancellation in 50 site-months, so it is fragile. Even at 5% a month the ratio is 2.7 "
                 "and the site still adds €12,500 of value.",
             ]) +
             RECO("Stop paid acquisition for the home subscription: it no longer creates value. The office model has strong unit economics even under "
                  "a pessimistic churn; the priority is to measure its real churn on more sites.")),
        dict(pts=1.5, topic="Business Model Canvas",
             stem="Describe the Business Model Canvas of Olla Viva Office and show which of the nine blocks change "
                  "compared with the home subscription. Which block holds the riskiest assumption?",
             answer=H("Structure") + P("The nine blocks side by side, marking what changes; then the riskiest assumption and how to test it.") +
             T([
                 ["Customer segments", "Busy families and young professionals in Madrid", "Companies of 50–300 staff without a canteen (the payer is HR) and their employees (the users)", "Changes: two customers, payer ≠ user"],
                 ["Value proposition", "Healthy home-style meals for the week, delivered", "A healthy hot lunch at the office for €3.25; for the company, a benefit cheaper than meal vouchers", "Changes"],
                 ["Channels", "Instagram, influencers, website", "Direct B2B sales, word of mouth among HR directors, the fridge itself", "Changes"],
                 ["Customer relationships", "Self-service subscription in the app", "Account management and quarterly reports to the client's CFO", "Changes"],
                 ["Revenue streams", "€49 per box, weekly subscription", "€6.50 per meal, split between company and employee", "Changes"],
                 ["Key resources", "Kitchen, recipes, head chef", "The same plus smart fridges, temperature telemetry, the app", "Partly"],
                 ["Key activities", "Cooking; home delivery", "Cooking; a daily restocking route; stock planning per fridge; waste control (8%)", "Partly"],
                 ["Key partners", "Farmers' cooperative; riders' cooperative", "Farmers' cooperative; van logistics; fridge supplier", "Changes"],
                 ["Cost structure", "CAC of €120 and delivery per box", "CAC €3,000 and a €4,500 fridge per site; cheap delivery per meal; waste", "Changes"],
             ], ["Block", "Home subscription", "Olla Viva Office", "Change"]) +
             H("Riskiest assumption") + UL([
                 "In the <b>customer relationships and revenue streams</b> blocks: that companies keep paying half of each meal and keep the fridge "
                 "(2% churn from a single cancellation). If an HR budget is cut, the site disappears.",
                 "Test: track cohorts of sites by month signed, and ask new clients for 12-month contracts to see whether they accept them.",
             ]) +
             RECO("Most blocks change, but the kitchen, the recipes and the farmers stay: it is the same company serving a different customer, which "
                  "is what makes it a pivot rather than a new business.")),
        dict(pts=0.5, topic="Theory: pivot",
             stem="In the Lean Startup method, a pivot is:",
             opts=[("Abandoning the company's vision and starting a different business", False),
                   ("A structured change in one element of the business model (customer segment, channel, revenue model…) to test a new "
                    "hypothesis, while keeping the vision", True),
                   ("Increasing marketing spend until the product reaches product–market fit", False),
                   ("Launching the complete product once the business plan has been approved", False)],
             why="A <b>pivot</b> changes course within the same broad vision; it is not a jump from one strategy to an unrelated one. Olla Viva's move "
                 "from families to offices is a customer-segment pivot: same mission (“home-style, healthy food for people with no time to cook”), "
                 "same kitchen and recipes, a new customer and revenue model."),
        dict(pts=1.5, topic="Stakeholders: power, legitimacy, urgency",
             stem="Identify Olla Viva's main stakeholders in the pivot decision and classify them with Mitchell's model (power, "
                  "legitimacy, urgency). Who are the definitive stakeholders, and how should the founders manage each key group?",
             answer=H("Structure") + P("A table with the three attributes, the type (latent: one attribute; expectant: two; definitive: three), and an "
                                       "action for each.") +
             H("Calculations, step by step") + WORK(
                 STEP("Volume for the farmers", "The cooperative has minimum volumes, so compare the meals a month that 40 offices would need "
                      "with what the home subscription needs today (970 subscribers at Q3 2026, 3 boxes of 5 meals a month each).",
                      calc=["meals per subscriber = 3 × 5 = 15 a month",
                            "B2C volume today     = 970 × 15 = 14,550 meals a month",
                            "volume of 40 sites   = 40 × 400 = 16,000 meals a month"],
                      r="40 sites need 16,000 meals a month, more than today's B2C volume of 14,550.")) +
             T([
                 ["Cierzo Ventures", "Yes: €1.5m and a runway of 4 months", "Yes: future shareholder", "Yes: offer expires 31 January", "<b>Definitive</b>", "Negotiate milestones you can meet (40 sites, churn, waste); accept the focus"],
                 ["Business angels", "Yes: shareholders, must approve the round", "Yes", "Low", "Dominant", "Show them the unit economics (LTV/CAC 1.3 against 6.7) before the meeting"],
                 ["Health inspector (city council)", "Yes: can close the fridges", "Yes: the law", "Yes: from January", "<b>Definitive</b>", "Comply first: telemetry and labels on every fridge, as a fixed cost per site"],
                 ["Head chef and cooks", "Yes: recipes and quality", "Yes", "Medium: may leave", "Dominant, close to definitive", "Involve the chef in an office menu that rotates every 8 weeks"],
                 ["Riders' cooperative", "Low: replaceable, can disrupt B2C", "Yes: contract to June 2027", "Yes: 70% fewer hours", "Dependent", "Honour the contract; offer the van route to two riders"],
                 ["Farmers' cooperative", "Low", "Yes: contract with minimum volumes", "Medium", "Dependent", "Show that 40 sites need 16,000 meals a month, more than today's B2C volume of 14,550"],
                 ["Pilot clients (HR directors)", "Yes: they pay the new model", "Yes", "Low", "Dominant", "Quarterly report with cost per employee against meal vouchers"],
                 ["B2C subscribers", "Low", "Yes", "Low", "Discretionary (latent)", "Keep serving them without paid acquisition; fix the menu repetition"],
             ], ["Stakeholder", "Power", "Legitimacy", "Urgency", "Type", "How to manage"]) +
             RECO("The two definitive stakeholders (the fund and the inspector) set the timetable; the dominant ones (angels, chef, clients) must be "
                  "convinced with data; the dependent ones (riders, farmers) must be protected, because the pivot changes their work most.")),
        dict(pts=1.0, topic="Pivot or persevere: runway",
             stem="How many months of runway does Olla Viva have today, and if it stops paid B2C marketing? How much would it cost to reach the 40 sites "
                  "the fund asks for? Decide: persevere, pivot or both, and justify it with the numbers.",
             answer=H("Structure") + P("Runway, the cost of the milestone, then the decision.") +
             H("Calculations, step by step") + WORK(
                 STEP("Runway today", "Cash in the bank at the end of November 2026 divided by the monthly burn.",
                      f="runway (months) = cash ÷ monthly burn",
                      calc=["runway = 380 / 95 = 4.0 months"],
                      r="4.0 months: the cash runs out in March 2027."),
                 STEP("Runway without paid B2C marketing", "Take the €28k of B2C ads out of the burn and divide again.",
                      calc=["burn    = 95 − 28 = 67 €k",
                            "runway  = 380 / 67 = 5.7 months"],
                      r="5.7 months."),
                 STEP("Cost of 40 sites", "Sites still to open (the fund asks for 40; 13 are active), each with its acquisition cost "
                      "(3,000 sales and free month) and a 4,500 fridge. Then what the 40 sites contribute.",
                      calc=["sites to open        = 40 − 13 = 27",
                            "cost per site        = 3,000 + 4,500 = 7,500 €",
                            "cost of 27 sites     = 27 × 7,500 = 202,500 €",
                            "share of today cash  = 202.5 / 380 = 53%",
                            "contribution of 40   = 40 × 1,000 = 40,000 € a month"],
                      r="€202.5k, more than half of today's cash."),
                 STEP("Runway with the round", "Cash plus the €1.5m of the fund, at the burn without B2C marketing.",
                      calc=["runway = (380 + 1,500) / 67 = 28 months"],
                      r="About 28 months, enough to prove the office model.")) +
             H("Analysis") + UL([
                 "<b>Runway today</b>: <b>4.0 months</b>: the cash runs out in March 2027, two months after the fund's offer expires.",
                 "<b>Without paid B2C marketing</b>: the burn falls to €67k and the runway is <b>5.7 months</b> (somewhat less in practice, because the "
                 "home subscribers keep leaving at 25% a month and their contribution shrinks).",
                 "<b>Cost of 40 sites</b>: 27 more sites cost <b>€202.5k</b>, more than half of today's cash. Once running, 40 sites "
                 "contribute €40k a month.",
                 "<b>With the round</b>: about 28 months of runway, enough to prove the office model.",
                 "<b>Decision: pivot</b> (customer-segment pivot) to offices. Do not persevere with paid B2C acquisition (LTV/CAC 1.3), and do not do "
                 "both with equal effort: there is cash and management time for one bet. Keep the home subscription as a small business with no paid "
                 "marketing while the kitchen fills with office volume.",
             ]) +
             RECO("Pivot to Olla Viva Office, accept the fund's focus, and stop the €28k a month of B2C ads from December.")),
        dict(pts=2.0, topic="Integrating question: plan for the investors",
             stem="You are Irene Salvat, co-founder and CEO. Write the one-page plan you will present to your investors on 15 December: the decision, "
                  "the mission and value proposition, the business model in one sentence, a six-month plan with three experiments and their success "
                  "thresholds, how you will handle the four most important stakeholders, and five metrics (with targets) you will report every month.",
             answer=H("Structure") + P("Decision and why; mission and model; experiments; stakeholders; dashboard.") +
             H("Plan") + UL([
                 "<b>Decision.</b> Pivot to offices; the home subscription continues without paid acquisition. Why: LTV/CAC 1.3 at home against 6.7 "
                 "in offices (2.7 even with 5% churn), and 4 months of runway.",
                 "<b>Mission (unchanged).</b> “Home-style, healthy food for people with no time to cook”, now at work. <b>Value proposition</b>: a "
                 "healthy hot lunch at the office for €3.25 for the employee, cheaper than meal vouchers for the company.",
                 "<b>Business model in one sentence.</b> Companies host a smart fridge that Olla Viva fills every morning from its central kitchen; "
                 "employees and the company share the price of each meal.",
                 "<b>Experiment 1, acquisition channel</b>: own salesperson against a partnership with an employee-benefits provider. Pass if CAC per "
                 "site ≤ €2,500.",
                 "<b>Experiment 2, smaller sites</b>: fridges in offices of 40–80 staff. Pass if ≥ 250 meals a month and ≥ €600 of monthly contribution.",
                 "<b>Experiment 3, retention</b>: an 8-week rotating menu for offices and for the remaining home subscribers. Pass if home churn falls "
                 "below 15% and office waste below 6%.",
                 "<b>Stakeholders.</b> Fund: accept 40 sites by June 2027 with monthly reporting. Angels: present the unit-economics table and the "
                 "runway. Inspector: telemetry and labels on every fridge before January. Riders and farmers: honour both contracts; two riders move "
                 "to the van route; office volume (16,000 meals a month at 40 sites) keeps the farmers' minimum volumes.",
             ]) +
             T([
                 ["Active office sites", "13", "40 by June 2027"],
                 ["Monthly churn of sites", "2% (1 in 50 site-months)", "≤ 3%"],
                 ["Contribution per site per month", "€1,000", "≥ €1,000"],
                 ["Acquisition cost per site (sales + fridge)", "€7,500", "≤ €7,000"],
                 ["Monthly burn and runway", "€95k; 4 months", "≤ €70k; ≥ 18 months after the round"],
             ], ["Metric", "Today", "Target"]) +
             RECO("Ask the angels to approve the round on the fund's terms; the pivot keeps the mission, the kitchen and the partners, and replaces a "
                  "customer that costs more than it pays with one that pays for itself in 7.5 months.")),
    ],
)


# ================================================================== CASE 5: Brío Fitness
BRIO = dict(
    id="qz-n05", kind="new", order=5,
    title="Brío Fitness: the price war",
    toc="Brío Fitness",
    top=[5, 6],
    meta="Profitability and cost strategy, 10 points, about 3 hours",
    card=dict(sector="Gyms", type="Profitability and cost strategy",
              brief="A budget gym chain is hit by the market leader's price cut and by rising energy and rents, with a bank covenant at stake.",
              ask="Match the price cut, trade up with Brío Plus or cut costs with Brío Lean?"),
    source=SRC,
    context=[
        P("<b>1. Gyms without frills.</b> Brío Fitness opened its first gym in Valencia in 2016. Its founders, Andrés Vidal and Sonia Llorca, two "
          "former managers of a hotel chain, copied the low-cost model that was spreading across Europe: gyms of about 1,700 m² with machines and "
          "free weights, no pool and no spa, open from 6:00 to midnight every day, membership managed in an app, access with a QR code, two or three "
          "staff per shift and no long-term contract. By 2024 Brío had 48 gyms; in 2026 it had 64 in fourteen cities, most of them in city-centre "
          "ground floors and old cinemas close to where members live and work. (All fees in this case are net of VAT.)"),
        P("In 2023 a private-equity fund bought 55% of the company. The plan approved in 2024 aimed at 70 gyms in 2026 and 100 in 2028, financed with "
          "bank debt; the loan carries a covenant: net debt must stay below <b>4.0 times EBITDA</b>."),
        P("<b>2. A market that has filled up.</b> For a decade low-cost gyms were the engine of Spanish fitness (Exhibit 2). In 2025 and 2026 the "
          "engine slowed: new low-cost gyms opened faster than new members arrived, and members per gym fell. Ritmo24, the largest chain, with 310 "
          "gyms of 2,500 m² in retail parks with free parking, cut its headline fee from €20.50 to €16.50 a month in September 2026; Nexo Gym "
          "followed in two cities. At the other end, boutique studios (cycling, HIIT, yoga) took the customers willing to pay €65–100 a month for "
          "classes and a community, while municipal sports centres and fitness apps took others."),
        P("Costs rose at the same time. Brío's energy bill per gym went from €90k to €115k a year, because its city-centre buildings are old and the "
          "gyms are open eighteen hours a day; city-centre rents rose at each renewal, and the 2026 openings came with higher rents than the older gyms."),
        P("<b>3. The numbers in 2026.</b> Brío opened 16 gyms in two years but missed its plan (64 against 70). Promotions to fill the new gyms pushed "
          "the average fee down, members per gym fell to 3,200 and monthly churn rose to 4.5%. Revenue grew by almost a quarter, while operating "
          "profit almost disappeared (Exhibit 1). Net debt is €33m."),
        P("<b>4. Three options.</b> The management team has prepared three options for the board:"),
        UL([
            "<b>A. Respond on price</b>: lower the headline fee from €23.00 to €19.50 and reduce promotions, which cuts the average fee by €2.00 (from "
            "€21.50 to €19.50). If Brío does not respond, marketing estimates that the 40 gyms within two kilometres of a Ritmo24 will lose 6% of "
            "their members.",
            "<b>B. Brío Plus</b>: keep the basic fee and add a second tier at €10 more a month with group classes, a recovery zone and a guest pass. "
            "In a pilot in four gyms since June, 18% of members upgraded and the gyms gained 120 members each compared with similar gyms. Each gym "
            "needs €60k a year of instructors and an €80k refit.",
            "<b>C. Brío Lean</b>: an energy retrofit (solar panels, heat pumps and LED lighting: €150k per gym, saving €45k a year), self-service "
            "reception kiosks (€20k per gym, saving €30k of staff a year), and only 6 new gyms in 2027 instead of 20, all in retail parks with lower "
            "rents. Each new gym costs €1.2m.",
        ]),
        P("<b>5. The decision.</b> The board meets on 14 January 2027. The fund wants to keep opening gyms (“scale is the only defence in low cost”); "
          "the CFO warns about the covenant; Sonia Llorca, now operations director, says “we will never be cheaper than Ritmo24, so let's stop "
          "pretending”. Andrés Vidal must propose how Brío competes from now on, and show the numbers."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Brío Fitness: the average gym and the group",
             html=T([
                 ["Gyms (average open in the year)", "48", "70", "64"],
                 ["Members per gym (average)", "3,400", "3,500", "3,200"],
                 ["Average membership fee per member per month, after promotions (€)", "22.00", "22.50", "21.50"],
                 ["Other revenue per member per month: personal training, drinks (€)", "1.50", "1.80", "1.50"],
                 ["Variable cost per member per month: payment fees, insurance, app (€)", "2.00", "2.00", "2.50"],
                 ["Rent per gym (€k a year)", "180", "190", "205"],
                 ["Staff per gym (€k a year)", "160", "165", "170"],
                 ["Energy per gym (€k a year)", "90", "85", "115"],
                 ["Maintenance and other per gym (€k a year)", "70", "70", "75"],
                 ["Depreciation of equipment and refit per gym (€k a year)", "120", "120", "120"],
                 ["Central costs (€m a year)", "4.0", "5.0", "5.5"],
                 ["Monthly churn of members", "3.5%", "3.5%", "4.5%"],
                 ["Net debt at year end (€m)", "18", "30", "33"],
             ], ["", "2024 actual", "2026 plan", "2026 actual"], num=(1, 2, 3)) +
             P("<i>EBIT per gym = members × (fee + other revenue − variable cost) × 12 − fixed costs (rent, staff, energy, maintenance, depreciation). "
               "Group EBIT = gyms × EBIT per gym − central costs; EBITDA = EBIT + depreciation. Covenant: net debt ≤ 4.0 × EBITDA. A gym holds at most "
               "about 4,000 members before the peak hours become too crowded.</i>")),
        dict(title="Exhibit 2. The Spanish market and the competitors",
             html=T([
                 ["Gym members in Spain (million)", "5.4", "5.6", "6.2", "6.4"],
                 ["Share of members in low-cost gyms", "22%", "30%", "36%", "38%"],
                 ["Low-cost gyms in Spain", "420", "640", "820", "960"],
                 ["Average headline fee of low-cost gyms (€ a month)", "19.00", "19.80", "20.60", "18.90"],
             ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) +
             T([
                 ["Gyms in Spain", "64", "310", "95", "about 600"],
                 ["Headline fee (€ a month)", "23.00", "16.50 (20.50 until August 2026)", "21.00 (16.50 in two cities)", "65–100"],
                 ["Typical location", "City-centre ground floors", "Retail parks", "Mixed", "City centre"],
                 ["Size (m²)", "1,700", "2,500", "1,800", "250"],
                 ["Members per gym", "3,200", "4,100", "2,900", "350"],
                 ["Fixed costs per gym, depreciation included (€k a year)", "685", "690", "640", "n/a"],
                 ["Variable cost per member per month (€)", "2.50", "2.10", "2.40", "n/a"],
                 ["Classes included", "No", "No", "Some", "The core of the offer"],
             ], ["2026", "Brío", "Ritmo24", "Nexo Gym", "Boutique studios"], num=(1,))),
        dict(title="Exhibit 3. Voices (board and management, January 2027)",
             html=VOICES([
                 ["Fund partner on the board", "“In low cost, scale is the only defence. If we stop opening, Ritmo24 takes the cities.”"],
                 ["CFO", "“We are at 3.8 times EBITDA. One bad quarter and the bank sets the rules, not us.”"],
                 ["Operations director (co-founder)", "“We will never be cheaper than Ritmo24, so let's stop pretending. Our members come because we are next to their home or office.”"],
                 ["Manager of a pilot gym", "“Brío Plus brought back people who had left for a cycling studio. The classes are full at seven in the evening.”"],
                 ["Member survey (2,000 answers)", "Top reasons to join Brío: location (62%), price (48%), opening hours (35%). Top reason to leave: “it's always full at peak time” (31%)."],
             ])),
    ],
    questions=[
        dict(pts=2.0, topic="Profit tree",
             stem="Build Brío's profit tree and use it to explain, with numbers, why group EBIT fell between 2024 and 2026 "
                  "and why it is so far from the plan. Which branches explain most of the fall?",
             answer=H("Structure") + P("Profit = revenue − costs, opened down to the drivers in Exhibit 1: gyms, members per gym, fee and other "
                                       "revenue per member, variable cost per member, each fixed cost, central costs. Then quantify each branch.") +
             FIG(fig_tree(), "Brío's profit tree, 2024 → 2026. Every driver except the number of gyms moved against the company.") +
             H("Calculations, step by step") + WORK(
                 STEP("EBIT per gym", "Exhibit 1 gives members, fee, other revenue, variable cost and the fixed costs of the average gym; EBIT is "
                      "what is left of the revenue. Revenue and variable costs are in €, the rest in €k.",
                      f=["revenue per gym = members × (fee + other revenue per member) × 12",
                         "EBIT per gym = revenue − variable costs − fixed costs"],
                      calc=["revenue 2024       = 3,400 × (22.00 + 1.50) × 12 = 958,800 €",
                            "revenue 2026 plan  = 3,500 × (22.50 + 1.80) × 12 = 1,020,600 €",
                            "revenue 2026       = 3,200 × (21.50 + 1.50) × 12 = 883,200 €",
                            "",
                            "variable 2024      = 3,400 × 2.00 × 12 = 81,600 €",
                            "variable 2026 plan = 3,500 × 2.00 × 12 = 84,000 €",
                            "variable 2026      = 3,200 × 2.50 × 12 = 96,000 €",
                            "",
                            "fixed 2024         = 180 + 160 + 90 + 70 + 120 = 620 €k",
                            "fixed 2026 plan    = 190 + 165 + 85 + 70 + 120 = 630 €k",
                            "fixed 2026         = 205 + 170 + 115 + 75 + 120 = 685 €k",
                            "",
                            "EBIT 2024          = 958.8 − 81.6 − 620 = 257.2 €k",
                            "EBIT 2026 plan     = 1,020.6 − 84.0 − 630 = 306.6 €k",
                            "EBIT 2026          = 883.2 − 96.0 − 685 = 102.2 €k",
                            "",
                            "margin 2024        = 257.2 / 958.8 = 26.8%",
                            "margin 2026 plan   = 306.6 / 1,020.6 = 30.0%",
                            "margin 2026        = 102.2 / 883.2 = 11.6%"],
                      r="EBIT per gym fell from €257.2k to €102.2k, and the plan expected €306.6k."),
                 STEP("Group revenue and EBIT", "Multiply by the number of gyms and take off the central costs.",
                      f="group EBIT = gyms × EBIT per gym − central costs",
                      calc=["revenue 2024       = 48 × 958.8 = 46,022 €k",
                            "revenue 2026 plan  = 70 × 1,020.6 = 71,442 €k",
                            "revenue 2026       = 64 × 883.2 = 56,525 €k",
                            "",
                            "EBIT 2024          = 48 × 257.2 − 4,000 = 8,346 €k",
                            "EBIT 2026 plan     = 70 × 306.6 − 5,000 = 16,462 €k",
                            "EBIT 2026          = 64 × 102.2 − 5,500 = 1,041 €k",
                            "",
                            "margin 2024        = 8,346 / 46,022 = 18.1%",
                            "margin 2026 plan   = 16,462 / 71,442 = 23.0%",
                            "margin 2026        = 1,041 / 56,525 = 1.8%"],
                      r="Group EBIT fell from €8.3m to €1.0m, against €16.5m in the plan.",
                      extra=T([
                          ["Revenue per gym", "958.8", "1,020.6", "883.2"],
                          ["Variable costs per gym", "81.6", "84.0", "96.0"],
                          ["Fixed costs per gym", "620", "630", "685"],
                          ["<b>EBIT per gym</b>", "<b>257.2 (26.8%)</b>", "<b>306.6 (30.0%)</b>", "<b>102.2 (11.6%)</b>"],
                          ["Group revenue (€m)", "46.0", "71.4", "56.5"],
                          ["<b>Group EBIT (€m)</b>", "<b>8.3 (18.1%)</b>", "<b>16.5 (23.0%)</b>", "<b>1.0 (1.8%)</b>"],
                      ], ["€k", "2024", "2026 plan", "2026 actual"], num=(1, 2, 3))),
                 STEP("Bridge per gym, 2024 → 2026", "Value each driver on its own and check that they add up to the fall. Members lost cost "
                      "their contribution (fee + other revenue − variable cost, at 2024 values); the fixed-cost rises are rent +25, energy +25, "
                      "staff +10 and maintenance +5 (€k).",
                      calc=["fall in EBIT      = 257.2 − 102.2 = 155.0 €k",
                            "",
                            "members           = −200 × (23.50 − 2.00) × 12 = −51,600 €",
                            "fee               = −0.50 × 3,200 × 12 = −19,200 €",
                            "variable cost     = −0.50 × 3,200 × 12 = −19,200 €",
                            "fixed costs       = −(25,000 + 25,000 + 10,000 + 5,000) = −65,000 €",
                            "total             = −51,600 − 19,200 − 19,200 − 65,000 = −155,000 €",
                            "check             = 257.2 − 155.0 = 102.2 €k",
                            "",
                            "share of members  = 51,600 / 155,000 = 33%",
                            "share of fee      = 19,200 / 155,000 = 12%",
                            "share of variable = 19,200 / 155,000 = 12%",
                            "share of fixed    = 65,000 / 155,000 = 42%",
                            "rent and energy   = (25,000 + 25,000) / 155,000 = 32%",
                            "members + fixed   = (51,600 + 65,000) / 155,000 = 75%"],
                      r="Fixed costs (42%, rent and energy alone 32%) and lost members (33%) explain three-quarters of the fall."),
                 STEP("Group EBIT, 2024 → 2026", "Start from the 2024 EBIT, take off what the old gyms lost, add what the 16 new gyms earn "
                      "and take off the rise in central costs.",
                      calc=["old gyms lose     = −48 × 155.0 = −7,440 €k",
                            "16 new gyms       = 16 × 102.2 = 1,635 €k",
                            "central costs     = −(5,500 − 4,000) = −1,500 €k",
                            "EBIT 2026         = 8,346 − 7,440 + 1,635 − 1,500 = 1,041 €k",
                            "",
                            "revenue growth    = 56,525 / 46,022 − 1 = 22.8%"],
                      r="Revenue grew 23%, but the 16 extra gyms added almost no profit."),
                 STEP("Gap against the plan", "Start from the planned EBIT, take off the six gyms not opened, the lower EBIT of every gym "
                      "and the extra central costs.",
                      calc=["six gyms missing  = −6 × 306.6 = −1,840 €k",
                            "gap per gym       = −64 × (306.6 − 102.2) = −13,082 €k",
                            "central costs     = −(5,500 − 5,000) = −500 €k",
                            "EBIT 2026         = 16,462 − 1,840 − 13,082 − 500 = 1,040 €k"],
                      r="The problem is not the number of gyms but the economics of each gym."),
             ) +
             H("Analysis") + UL([
                 "<b>Per gym, 2024 → 2026: −€155.0k.</b> Members −51.6k (33%), fee −19.2k (12%), variable cost −19.2k (12%) and fixed costs "
                 "−65.0k (42%).",
                 "<b>Group, 2024 → 2026</b>: from €8.3m to €1.0m. The old gyms lose €7.4m, the 16 new gyms add €1.6m and central costs take €1.5m. "
                 "Revenue grew 23% (46.0 → 56.5), but the extra gyms added almost no profit.",
                 "<b>Against plan</b>: the six gyms not opened explain €1.8m and the lower EBIT per gym €13.1m. The problem is not the number "
                 "of gyms but the economics of each gym.",
             ]) +
             RECO("Fixed costs (42%, with rent and energy alone 32%) and lost members (33%) explain three-quarters of the fall. Opening more gyms "
                  "does not fix it: the plan must work on the cost branches and on keeping members.")),
        dict(pts=1.5, topic="Break-even and operating leverage",
             stem="Calculate the break-even number of members per gym and the margin of safety in 2024 and 2026, and the degree of "
                  "operating leverage. What happens to the gym's EBIT, and to the group, if members fall by a further 5%?",
             answer=H("Structure") + P("Contribution per member, break-even, margin of safety, DOL = contribution / EBIT = 1 / margin of safety, "
                                       "then the 5% test.") +
             H("Calculations, step by step") + WORK(
                 STEP("Contribution per member", "What each member leaves in a year after the variable cost (Exhibit 1: fee, other revenue and "
                      "variable cost per month).",
                      f="contribution per member = (fee + other revenue − variable cost) × 12",
                      calc=["2024  = (22.00 + 1.50 − 2.00) × 12 = 258 €",
                            "2026  = (21.50 + 1.50 − 2.50) × 12 = 246 €"]),
                 STEP("Break-even and margin of safety", "Members a gym needs to cover its fixed costs, and how far today's members are above "
                      "that number.",
                      f=["break-even members = fixed costs per gym ÷ contribution per member",
                         "margin of safety = (members − break-even) ÷ members"],
                      calc=["break-even 2024   = 620,000 / 258 = 2,404 members",
                            "break-even 2026   = 685,000 / 246 = 2,785 members",
                            "increase          = 2,785 − 2,404 = 381 members",
                            "",
                            "margin 2024       = (3,400 − 2,404) / 3,400 = 29.3%",
                            "margin 2026       = (3,200 − 2,785) / 3,200 = 13.0%"],
                      r="Break-even rose by almost 400 members and the cushion shrank from 29% to 13%."),
                 STEP("Degree of operating leverage", "How many percent EBIT moves for each 1% of volume; it is also 1 divided by the margin "
                      "of safety.",
                      f="DOL = contribution ÷ EBIT",
                      calc=["contribution 2024 = 3,400 × 258 = 877,200 €",
                            "contribution 2026 = 3,200 × 246 = 787,200 €",
                            "",
                            "DOL 2024         = 877.2 / 257.2 = 3.4",
                            "DOL 2026         = 787.2 / 102.2 = 7.7",
                            "check 2024       = 1 / 29.3% = 3.4",
                            "check 2026       = 1 / 13.0% = 7.7"],
                      extra=T([
                          ["Contribution per member per year", "€258", "€246"],
                          ["Break-even members per gym", "2,404", "2,785"],
                          ["Margin of safety", "29.3%", "13.0%"],
                          ["DOL = contribution / EBIT", "3.4", "7.7"],
                      ], ["Per gym", "2024", "2026"])),
                 STEP("A further 5% fall in members, per gym", "Lost members cost their full contribution, because fixed costs do not move.",
                      calc=["members lost      = 5% × 3,200 = 160",
                            "EBIT lost         = 160 × 246 = 39,360 €",
                            "as % of EBIT      = 39.36 / 102.2 = 38.5%",
                            "with the DOL      = 5% × 7.7 = 38.5%",
                            "EBIT per gym      = 102.2 − 39.4 = 62.8 €k",
                            "",
                            "same fall in 2024 = 5% × 3.4 = 17%"],
                      r="EBIT per gym falls 38.5%, to €62.8k; in 2024 the same fall would have cost only 17%."),
                 STEP("A further 5% fall in members, group", "Apply the lower EBIT per gym to 64 gyms, then test the covenant "
                      "(net debt ≤ 4.0 × EBITDA, EBITDA = EBIT + depreciation of 120 per gym).",
                      calc=["EBIT              = 64 × 62.8 − 5,500 = −1,481 €k",
                            "depreciation      = 64 × 120 = 7,680 €k",
                            "EBITDA            = −1,481 + 7,680 = 6,199 €k",
                            "net debt / EBITDA = 33,000 / 6,199 = 5.3 times"],
                      r="The group makes a loss of €1.5m and 5.3 times is above the covenant (4.0): it is broken."),
                 STEP("Leverage of the group", "Contribution of all gyms against the group EBIT; then the break-even per gym when each gym "
                      "also carries its share of central costs.",
                      calc=["group contribution = 64 × 787.2 = 50,381 €k",
                            "group DOL          = 50,381 / 1,041 = 48.4",
                            "",
                            "central per gym    = 5,500 / 64 = 86 €k",
                            "break-even         = (685 + 86) / 0.246 = 3,134 members",
                            "margin of safety   = (3,200 − 3,134) / 3,200 = 2%"],
                      r="At group level the leverage is extreme: DOL of about 48, and break-even only 2% below today's 3,200 members."),
             ) +
             H("Analysis") + UL([
                 "Break-even rose by almost 400 members (2,404 → 2,785) because fixed costs rose and the contribution per member fell; meanwhile "
                 "members fell. The cushion shrank from 29% to 13%.",
                 "<b>−5% members</b> (−160): EBIT per gym falls by €39.4k, <b>−38.5%</b>, to €62.8k (in 2024 the same fall would have cost only 17%).",
                 "<b>Group</b>: EBIT of <b>−€1.5m</b>, a loss, and EBITDA of €6.2m: net debt / EBITDA is 5.3 times and the covenant (4.0) is broken.",
                 "At group level leverage is extreme: a DOL of about 48 (contribution €50.4m against EBIT of €1.0m).",
             ]) +
             RECO("Brío is on a knife's edge: high fixed costs mean that every 1% of members lost now cuts EBIT by 7.7%, against 3.4% in 2024. The "
                  "priority is to lower the fixed-cost base (break-even) and to protect the member count, not to take risks on price.")),
        dict(pts=1.0, topic="Industry life cycle",
             stem="In which stage of the industry life cycle is the Spanish low-cost gym segment? Justify it with "
                  "Exhibit 2 and say what strategies the course suggests for that stage and which fit Brío.",
             answer=H("Structure") + P("Calculate growth by period, read the signals (capacity, price, concentration), name the stage and the strategies.") +
             H("Calculations, step by step") + WORK(
                 STEP("Members in low-cost gyms", "Exhibit 2 gives all gym members in Spain and the share that go to low-cost gyms.",
                      f="low-cost members = members in Spain × share in low-cost gyms",
                      calc=["2019  = 5.4 × 22% = 1.188 million",
                            "2022  = 5.6 × 30% = 1.680 million",
                            "2024  = 6.2 × 36% = 2.232 million",
                            "2026  = 6.4 × 38% = 2.432 million"]),
                 STEP("Growth by period", "Total growth in each period, then the yearly rate that produces it.",
                      calc=["2019 to 2022  = 1.680 / 1.188 − 1 = 41% in 3 years",
                            "2022 to 2024  = 2.232 / 1.680 − 1 = 33% in 2 years",
                            "2024 to 2026  = 2.432 / 2.232 − 1 = 9% in 2 years",
                            "",
                            "yearly rate: cube root of 1.41 is 1.12, that is 12% a year",
                            "yearly rate: square root of 1.33 is 1.15, that is 15% a year",
                            "yearly rate: square root of 1.09 is 1.04, that is 4% a year"],
                      r="Growth fell from 12–15% a year to 4%."),
                 STEP("Capacity and concentration", "Members per low-cost gym show whether supply grew faster than demand; the leader's share "
                      "of the gyms shows consolidation.",
                      calc=["members per gym 2019 = 1,188,000 / 420 = 2,829",
                            "members per gym 2022 = 1,680,000 / 640 = 2,625",
                            "members per gym 2024 = 2,232,000 / 820 = 2,722",
                            "members per gym 2026 = 2,432,000 / 960 = 2,533",
                            "",
                            "gyms 2024 to 2026    = 960 / 820 − 1 = 17%",
                            "members 2024 to 2026 = 2.432 / 2.232 − 1 = 9%",
                            "Ritmo24's share      = 310 / 960 = 32%",
                            "fee 2024 to 2026     = 18.90 / 20.60 − 1 = −8.3%"],
                      r="In 2024–26 gyms grew twice as fast as members, so members per gym fell; the average fee fell 8%.",
                      extra=T([
                          ["Low-cost members (million)", "1.19", "1.68", "2.23", "2.43"],
                          ["Growth per year in the period", "", "12% (2019–22)", "15% (2022–24)", "4% (2024–26)"],
                          ["Members per low-cost gym", "2,829", "2,625", "2,722", "2,533"],
                      ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4))),
             ) +
             H("Analysis") + UL([
                 "<b>Growth is slowing sharply</b>: from 12–15% a year to 4%.",
                 "<b>Excess capacity</b>: in 2024–26 gyms grew 17% (820 → 960) and members only 9% (2.23 → 2.43), so members per gym fell to 2,533.",
                 "<b>Price competition</b>: the average headline fee fell from €20.60 to €18.90, and the leader cut to €16.50.",
                 "<b>Consolidation</b>: one chain has 310 of the 960 gyms (32%) and uses its cost position to push prices down.",
                 "Stage: the end of growth and the entry into <b>maturity</b> (the shake-out). The course's strategies for maturity: efficient operations "
                 "and lower costs, differentiation through quality and service, segmentation (the most profitable segments), and reorienting the "
                 "business (acquisitions, internationalisation).",
                 "For Brío: efficiency (option C) is a must, segmentation and service fit its city-centre locations (option B), and the race to open gyms "
                 "is a growth-stage strategy that no longer fits.",
             ]) +
             RECO("Treat the segment as mature: stop competing for growth with new openings and compete for profit per gym with efficiency and a "
                  "segment where Brío can be preferred.")),
        dict(pts=1.5, topic="Cost leadership",
             stem="Is Brío the cost leader in Spanish low-cost fitness? Compare its cost per member per month with Ritmo24's and Nexo Gym's, explain "
                  "where the difference comes from in the value chain, and say which risks of a cost-leadership strategy Brío faces if it fights on price.",
             answer=H("Structure") + P("Cost per member per month = fixed costs / (members × 12) + variable cost; compare; explain the sources; then "
                                       "the risks.") +
             H("Calculations, step by step") + WORK(
                 STEP("Fixed cost per member", "Fixed costs per gym (Exhibit 2, depreciation included) spread over the members of the gym and over "
                      "twelve months.",
                      f="fixed cost per member per month = fixed costs per gym ÷ (members per gym × 12)",
                      calc=["members a year, Brío     = 3,200 × 12 = 38,400",
                            "members a year, Ritmo24  = 4,100 × 12 = 49,200",
                            "members a year, Nexo Gym = 2,900 × 12 = 34,800",
                            "",
                            "Brío     = 685,000 / 38,400 = 17.84 €",
                            "Ritmo24  = 690,000 / 49,200 = 14.02 €",
                            "Nexo Gym = 640,000 / 34,800 = 18.39 €"]),
                 STEP("Cost per member per month", "Add the variable cost per member and compare it with the headline fee.",
                      f="cost per member per month = fixed cost per member + variable cost per member",
                      calc=["Brío     = 17.84 + 2.50 = 20.34 €",
                            "Ritmo24  = 14.02 + 2.10 = 16.12 €",
                            "Nexo Gym = 18.39 + 2.40 = 20.79 €",
                            "",
                            "gap      = 20.34 − 16.12 = 4.22 €",
                            "         = 4.22 / 20.34 = 21% lower for Ritmo24"],
                      r="Ritmo24 is the cost leader: its cost per member is 21% below Brío's.",
                      extra=T([
                          ["Fixed cost per member per month", "€17.84", "€14.02", "€18.39"],
                          ["+ variable cost", "€2.50", "€2.10", "€2.40"],
                          ["<b>Cost per member per month</b>", "<b>€20.34</b>", "<b>€16.12</b>", "<b>€20.79</b>"],
                          ["Headline fee", "€23.00", "€16.50", "€21.00"],
                      ], ["", "Brío", "Ritmo24", "Nexo Gym"], num=(1, 2, 3))),
                 STEP("Where the gap comes from", "Fixed costs per gym are almost the same, so the difference is the number of members that share them.",
                      calc=["members, Ritmo24 against Brío = 4,100 / 3,200 − 1 = 28% more"]),
                 STEP("Brío at a fee of €16.50", "Break-even members per gym if Brío matched Ritmo24's new fee (other revenue 1.50 and variable "
                      "cost 2.50 per member per month).",
                      f="break-even members = fixed costs per gym ÷ contribution per member",
                      calc=["contribution = (16.50 + 1.50 − 2.50) × 12 = 186 €",
                            "break-even   = 685,000 / 186 = 3,683 members"],
                      r="Break-even of 3,683 members is above the 3,200 Brío has: at €16.50 each gym would lose money."),
             ) +
             H("Analysis") + UL([
                 "<b>No: Ritmo24 is the cost leader</b>, with a cost per member 21% lower than Brío's (€4.22 less).",
                 "<b>Where it comes from</b>: fixed costs per gym are almost the same (690 against 685), but Ritmo24 spreads them over 28% more members "
                 "(4,100 against 3,200) thanks to bigger gyms (2,500 m²) in retail parks: scale per site and cheaper space per member. Brío pays for "
                 "city-centre locations, old buildings that use more energy, and higher payment and app costs (€2.50 against €2.10).",
                 "<b>Ritmo24's new fee of €16.50 is below Brío's cost of €20.34.</b> At €16.50 Brío's break-even would be 3,683 members, above "
                 "the 3,200 it has.",
                 "<b>Risks of fighting on price</b>: the leader's cost advantage makes any price war unwinnable; prices are easy to imitate; and "
                 "chasing volume would worsen the crowding at peak hours, already the top reason to leave (31%).",
             ]) +
             RECO("Brío should not try to be the cost leader: there is only one, and it is Ritmo24. It should be lean (option C) and compete on what "
                  "members value and Ritmo24 cannot copy easily: location close to home and work, plus a better experience (option B).")),
        dict(pts=0.5, topic="Theory: operating leverage",
             stem="A business has a contribution margin of €600k and an operating profit (EBIT) of €150k. Which statement is correct?",
             opts=[("Its degree of operating leverage is 4: a 10% fall in volume cuts EBIT by about 40%", True),
                   ("Its degree of operating leverage is 0.25: EBIT barely reacts to volume", False),
                   ("A higher share of fixed costs would lower its operating leverage", False),
                   ("Operating leverage is the same at every level of activity", False)],
             why=WORK(
                 STEP("Degree of operating leverage", "The DOL says how many percent EBIT moves for each 1% change in volume. It is also 1 "
                      "divided by the margin of safety.",
                      f="DOL = contribution ÷ EBIT",
                      calc=["DOL                = 600 / 150 = 4",
                            "10% fall in volume = 10% × 4 = 40% fall in EBIT",
                            "margin of safety  = 150 / 600 = 25%",
                            "check             = 1 / 25% = 4"],
                      r="The DOL is 4: a 10% change in volume moves EBIT by about 40%.")) +
             P("More fixed costs raise the DOL, and the DOL falls as volume moves further above break-even.")),
        dict(pts=1.5, topic="Options A, B and C in numbers",
             stem="Evaluate the three options per gym and for the group: for A, the effect of the €2.00 cut against the cost of not responding; for B, "
                  "the extra EBIT and payback per gym; for C, the savings, the payback and the new break-even. Check each against the covenant.",
             answer=H("Structure") + P("Each option per gym, then at group level with the covenant test (net debt / EBITDA, with EBITDA = EBIT + €7.68m "
                                       "of depreciation for 64 gyms).") +
             H("A: respond on price") + WORK(
                 STEP("Effect of the cut on a gym", "The €2.00 cut in the average fee takes €24 a year off the contribution of every member "
                      "(the contribution per member of 2026 is €246).",
                      calc=["contribution = 246 − 2.00 × 12 = 222 €",
                            "EBIT per gym = 3,200 × 222 − 685,000 = 25,400 €"],
                      r="EBIT per gym falls from €102.2k to €25.4k."),
                 STEP("Covenant under A", "Group EBIT with 64 gyms, then EBITDA (adding the depreciation of 120 per gym) and net debt over EBITDA.",
                      calc=["group EBIT        = 64 × 25.4 − 5,500 = −3,874 €k",
                            "depreciation      = 64 × 120 = 7,680 €k",
                            "EBITDA            = −3,874 + 7,680 = 3,806 €k",
                            "net debt / EBITDA = 33,000 / 3,806 = 8.7 times"],
                      r="Group EBIT of −€3.9m and 8.7 times: the covenant (4.0) is broken."),
                 STEP("Cost of A against cost of not responding", "A cuts the fee for all members of all gyms; not responding only loses members in "
                      "the 40 gyms within two kilometres of a Ritmo24.",
                      calc=["cost of A         = 64 × 3,200 × 2.00 × 12 = 4,915,200 €",
                            "members lost      = 6% × 3,200 = 192",
                            "loss per gym      = 192 × 246 = 47,232 €",
                            "cost of not responding = 40 × 47,232 = 1,889,280 €"],
                      r="A costs €4.9m a year; not responding costs €1.9m a year. Not responding costs much less."),
                 STEP("Members needed to compensate the cut", "Contribution that keeps today's EBIT per gym (102.2 + 685 = 787.2 €k), divided by the "
                      "new contribution per member.",
                      calc=["members needed = 787,200 / 222 = 3,546",
                            "increase        = 3,546 / 3,200 − 1 = 11%"],
                      r="Brío would need 11% more members in a market that is not growing."),
             ) +
             H("B: Brío Plus (per gym)") + WORK(
                 STEP("Extra EBIT per gym", "Revenue from the members who upgrade and from the 120 extra members, minus the instructors "
                      "(pilot figures).",
                      f="extra EBIT = upgrade revenue + contribution of extra members − instructors",
                      calc=["upgrading members = 3,200 × 18% = 576",
                            "upgrade revenue   = 576 × 10 × 12 = 69,120 €",
                            "extra members     = 120 × 246 = 29,520 €",
                            "extra EBIT        = 69,120 + 29,520 − 60,000 = 38,640 €"],
                      r="Extra EBIT of €38.6k a year per gym."),
                 STEP("Payback of the refit", "Years of extra EBIT needed to recover the €80k refit of each gym.",
                      f="payback = investment ÷ yearly extra EBIT",
                      calc=["payback = 80,000 / 38,640 = 2.1 years"],
                      r="Payback of 2.1 years."),
             ) + UL([
                 "It answers the main reason to leave (the gym feels crowded and basic) and wins back people lost to boutique studios.",
             ]) +
             H("C: Brío Lean (per gym)") + WORK(
                 STEP("Savings and payback", "Energy retrofit and kiosks, each with its investment and its yearly saving per gym.",
                      f="payback = investment ÷ yearly saving",
                      calc=["energy payback  = 150 / 45 = 3.3 years",
                            "kiosks payback  = 20 / 30 × 12 = 8 months",
                            "savings         = 45 + 30 = 75 €k a year",
                            "investment      = 150 + 20 = 170 €k"],
                      r="Savings of €75k a year for €170k."),
                 STEP("New break-even", "The savings lower the fixed costs of the gym, so fewer members cover them.",
                      calc=["fixed costs     = 685 − 75 = 610 €k",
                            "break-even      = 610,000 / 246 = 2,480 members",
                            "margin of safety = (3,200 − 2,480) / 3,200 = 22.5%",
                            "EBIT per gym    = 102.2 + 75 = 177.2 €k",
                            "DOL             = 787.2 / 177.2 = 4.4"],
                      r="Break-even falls from 2,785 to 2,480 members and the DOL from 7.7 to 4.4."),
                 STEP("Group effect", "Savings and investment in the 64 gyms, and the cost of the openings that are postponed.",
                      calc=["savings           = 64 × 75 = 4,800 €k a year",
                            "investment        = 64 × 170 = 10,880 €k",
                            "6 new gyms        = 6 × 1.2 = 7.2 €m",
                            "20 new gyms       = 20 × 1.2 = 24.0 €m"],
                      r="€4.8m a year of savings for €10.9m; six new gyms cost €7.2m instead of €24m for twenty."),
             ) +
             H("Covenant test, full-year run rate") + WORK(
                 STEP("Do nothing on price", "Today's EBIT minus the contribution lost in the 40 gyms near a Ritmo24.",
                      calc=["group EBIT        = 1,041 − 1,889 = −848 €k",
                            "EBITDA            = −848 + 7,680 = 6,832 €k",
                            "net debt / EBITDA = 33,000 / 6,832 = 4.8 times"],
                      r="4.8 times: covenant broken."),
                 STEP("No price response + C + B in 20 gyms", "Add the savings of C and the extra EBIT of B in 20 gyms; net debt grows by the "
                      "investments of C (64 gyms) and the refits of B (20 gyms at €80k).",
                      calc=["B in 20 gyms      = 20 × 38.64 = 773 €k",
                            "group EBIT        = 1,041 − 1,889 + 4,800 + 773 = 4,725 €k",
                            "EBITDA            = 4,725 + 7,680 = 12,405 €k",
                            "refits of B       = 20 × 80 = 1,600 €k",
                            "net debt          = 33,000 + 10,880 + 1,600 = 45,480 €k",
                            "net debt / EBITDA = 45,480 / 12,405 = 3.7 times"],
                      r="3.7 times: covenant met."),
             ) +
             T([
                 ["Do nothing on price", "−0.8", "6.8", "33", "4.8×: broken"],
                 ["A: respond on price", "−3.9", "3.8", "33", "8.7×: broken"],
                 ["No price response + C + B in 20 gyms", "4.7", "12.4", "45.5", "3.7×: met"],
             ], ["Scenario", "Group EBIT (€m)", "EBITDA (€m)", "Net debt (€m)", "Net debt / EBITDA"], num=(1, 2, 3)) +
             RECO("Reject A: it costs €4.9m a year to avoid a €1.9m loss and breaks the covenant. C is necessary in every scenario, and B pays back in "
                  "about two years where it is rolled out. Only the combination keeps Brío within the covenant.")),
        dict(pts=2.0, topic="Integrating question: proposal to the board",
             stem="You are the CEO. Write the one-page proposal for the 14 January board: how Brío will compete from 2027 (and why not on price), "
                  "what happens to the expansion plan, three actions for the first six months, the effect on EBIT and on the covenant, and four "
                  "indicators with targets.",
             answer=H("Structure") + P("Position, why, the plan, the money and the indicators.") +
             H("Calculations, step by step") + WORK(
                 STEP("Group EBIT with the plan", "Start from the EBIT of 2026, take off the members lost to Ritmo24, add the savings of C and "
                      "the extra EBIT of B in 20 gyms (€38.64k each).",
                      calc=["B in 20 gyms = 20 × 38.64 = 773 €k",
                            "group EBIT   = 1,041 − 1,889 + 4,800 + 773 = 4,725 €k",
                            "EBITDA       = 4,725 + 7,680 = 12,405 €k"],
                      r="Group EBIT of €4.7m and EBITDA of €12.4m."),
                 STEP("Covenant", "Net debt grows by the investments of C (64 gyms) and the refits of B (20 gyms).",
                      calc=["net debt          = 33,000 + 10,880 + 1,600 = 45,480 €k",
                            "net debt / EBITDA = 45,480 / 12,405 = 3.7 times"],
                      r="3.7 times, within the covenant (4.0)."),
             ) +
             H("Proposal") + UL([
                 "<b>Position.</b> Brío stops playing the cost leader. It becomes “the gym next to you, done better”: a hybrid position (Bowman 3) "
                 "built on city-centre locations (62% of members join for location) with a lean cost base and an optional Plus tier. Why not on price: "
                 "Ritmo24's cost per member is €16.12 against Brío's €20.34, and responding costs €4.9m a year and breaks the covenant.",
                 "<b>Why now.</b> The low-cost segment is entering maturity (growth 4% a year, members per gym falling, price cuts, one chain with 32% "
                 "of the gyms): profit per gym matters more than the number of gyms. The profit tree shows that fixed costs and lost members explain "
                 "three-quarters of the fall.",
                 "<b>Expansion.</b> No new gyms in the first half of 2027; up to 6 in retail parks in the second half, only if net debt / EBITDA is "
                 "below 3.5 times. The plan of 100 gyms in 2028 is withdrawn.",
                 "<b>First six months.</b> (1) Kiosks in all 64 gyms (8-month payback) and the energy retrofit in the 30 gyms with the highest bills "
                 "first; (2) Brío Plus in the 20 gyms most exposed to Ritmo24 and to boutique studios, extended if at least 15% of members upgrade; "
                 "(3) no price cut, but a loyalty offer for members with more than a year of seniority, and the covenant terms agreed with the bank on "
                 "the basis of this plan.",
                 "<b>Numbers (full-year run rate).</b> Group EBIT €4.7m (€1.0m today, €1.9m of members lost to Ritmo24, €4.8m saved by C and "
                 "€0.8m from B); EBITDA €12.4m; net debt €45.5m; ratio 3.7 times, within the covenant. Break-even per gym falls from 2,785 to 2,480 members.",
             ]) +
             T([
                 ["Members per gym", "3,200", "≥ 3,200 (no loss despite Ritmo24)"],
                 ["Monthly churn", "4.5%", "≤ 3.5%"],
                 ["Fixed costs per gym", "€685k", "≤ €620k"],
                 ["Plus upgrade rate in the 20 gyms", "18% in the pilot", "≥ 15%"],
                 ["Net debt / EBITDA", "3.8×", "≤ 3.5× before any new opening"],
             ], ["Indicator", "2026", "Target end of 2027"]) +
             RECO("Ask the board to approve C in full, B in 20 gyms and the freeze on openings, and to tell the bank before it asks. The answer to the "
                  "fund: in a mature market, scale per gym (members and cost) beats the number of gyms, and Ritmo24 already owns the scale game.")),
    ],
)


CASES = [BRUMA, NORDVIA, CENDAL, OLLA, BRIO]
