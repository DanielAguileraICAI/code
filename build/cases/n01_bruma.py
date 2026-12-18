"""qz-n01 Bruma Café: a new case written for this page in the format of the course case (Termoibérica), with eight questions
in the format of last year's final exam (Veritas). All companies, people and figures are fictitious.

    competitive strategy and growth: five forces, generic strategies, Bowman, PESTEL, SWOT, break-even, blue ocean, VRIO,
    value chain, talent, MIT CISR, Lean Startup, vertical integration, Ansoff, strategic plan and KPIs   (units 6, 3, 5, 4, 7, 8)
"""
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


SRC = ("A new case written for this page in the format of the course case (fictitious company); the questions follow last year's "
       "final exam.")


# ------------------------------------------------------------------ figure
def fig_canvas():
    """Strategy canvas with four value curves (Exhibit 2) and the ERRC move under each factor."""
    s = Svg(640, 330, "Strategy canvas of the coffee-shop market: value curves of bakery-café chains, specialty roasters, Bruma today and "
                      "the Bruma Desk pilot across eight factors, with the ERRC move under each factor.")
    factors = ["Price\nlevel", "Coffee\nquality", "Food\nrange", "Speed of\nservice", "Table\nservice", "Comfort\nto stay",
               "Space to\nwork", "Booths and\nbooking"]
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
    s.text(X(0) + 34, 320, "ERRC for Bruma Desk:", size=10.5, color="muted", anchor="middle")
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


# ================================================================== the statement
CONTEXT = [
    H("1. Bruma Café: from a corner in Zaragoza to 120 cafés"),
    P("Bruma Café S.L. runs a chain of coffee shops in Spanish cities from its head office in Zaragoza. Ramón Ibars, a barista from Huesca who "
      "had spent six years working in cafés in London, opened the first Bruma in 2011 on a corner of the university district, with a bank loan "
      "of 90,000 euros and his savings. His idea was simple: good coffee, food baked every morning and a warm place to sit, at a price between the "
      "neighbourhood bar and the international chains. Customers soon called it “the café where you can stay”, and the formula travelled well. By 2024 Bruma had 104 cafés in eleven "
      "cities, revenue of 65.5 million euros and a café-level EBITDA margin of almost 24%."),
    P("The advantage stood on three legs. The first was location: every café is owned and run by the company, in high streets, university "
      "districts and office areas. The second was the product: Bruma buys roasted coffee "
      "from two Spanish roasters, Tostadores Moncayo in Zaragoza (60% of the volume) and a Valencian roaster (40%), with a house blend developed "
      "with Moncayo in 2012, and it bakes bread, pastries and sandwiches in two central kitchens, in Zaragoza and Getafe, that deliver to every "
      "café before seven in the morning. The third was the people: each café employs about twelve people, many of them students working part "
      "time, trained for two weeks in the “Bruma school” at head office, and serves at the table outside peak hours. It grew by word of mouth "
      "and, since 2022, through a loyalty app that 85,000 customers use every month."),
    P("In 2023 a private-equity fund, Cierzo Capital, bought 40% of the company for 21 million euros; Ramón kept 45% and a group of managers the "
      "rest. The fund brought in a new chief executive, Lucía Arnedo, 44, a former operations director of a Spanish hotel group, and Ramón became "
      "non-executive chairman and, as he likes to say, “guardian of the coffee”. In December 2023 the board approved an ambitious plan for "
      "2024–2026: 125 cafés by 2026, a higher average ticket thanks to a new brunch menu served at the table, and group EBITDA of more than 16 "
      "million euros in 2026."),
    H("2. A crowded street corner"),
    P("In five years the Spanish coffee-shop market changed shape. Spending on coffee away from home grew by about 3% a year in value but was "
      "flat in volume, while the number of places selling it kept growing. Four groups of competitors share the streets where Bruma operates."),
    P("<b>Bakery-café chains.</b> Born from industrial bakeries, they opened more than 600 outlets between 2021 and 2026, with self-service "
      "counters, a short menu, a coffee and a croissant for less than 2.50 euros and queues that move in two minutes. They buy at scale "
      "and many work as franchises, so their cost per cup is well below Bruma's. Their weak point is the place "
      "itself: hard chairs, bright light, and few customers stay more than twenty minutes."),
    P("<b>Specialty roasters.</b> Small independent cafés, often owned by baristas who roast their own beans, serving single-origin coffee at "
      "3.60 euros a latte. In Madrid, Valencia and Bilbao they have become the reference for quality among customers under 35, and since 2024 one "
      "of them has opened within 300 metres of six of Bruma's ten best cafés. They sell little food and their premises are small."),
    P("<b>International chains.</b> Present in shopping centres, stations and airports, with a strong brand and prices near 3.90 euros a "
      "latte. They have grown little in high streets, but in 2025 one of them began to charge for booking a seat in two flagship stores in "
      "Madrid."),
    P("<b>Coffee at home and at the office.</b> Capsule machines serve a cup for less than 0.50 euros, offices installed bean-to-cup machines "
      "and supermarkets sell canned iced coffee: none sells a place to sit, but they take the “coffee only” visits that used to fill the "
      "morning queue."),
    T([
        ["Outlets in Spain, 2026", "About 2,400", "120", "About 900, mostly single cafés", "About 350"],
        ["Price of a latte", "1.60 euros", "2.80 euros", "3.60 euros", "3.90 euros"],
        ["What the customer buys", "Speed and price", "A bit of everything: coffee, food, a table", "The quality of the coffee",
         "Brand, cold drinks, a seat in a busy place"],
        ["Cost position", "Lowest: scale, franchises, self-service", "Medium-high: prime rents, table service", "High per cup, low fixed costs",
         "High, offset by brand and volume"],
        ["Main weakness", "An uncomfortable place to stay", "No factor in which it is the best", "Small, little food, hard to scale",
         "Few sites in high streets"],
    ], ["", "Bakery-café chains", "Bruma", "Specialty roasters", "International chains"]),
    P("Costs moved against everyone at the same time. The price of green arabica almost doubled between 2023 and 2025 after two poor harvests in "
      "Brazil and Vietnam, and both of Bruma's roasters passed it on in two rounds: the average price Bruma pays for a kilo of roasted coffee went "
      "from 9.80 euros in 2024 to 13.50 euros in 2026. Landlords in prime streets raised rents at every renewal, because three operators often bid "
      "for the same premises; opening a café costs about 150,000 euros and takes a few months, but good corners are scarce. The minimum wage went "
      "up and good baristas became hard to find."),
    P("Other changes were less visible. The waste law approved in 2022 obliges cafés to accept customers' own cups and to charge for single-use "
      "ones. Delivery platforms, which charge a 30% commission, grew to 9% of Bruma's "
      "revenue. Above all, hybrid work became normal: in the office "
      "districts where 40 of Bruma's cafés stand, companies cut their office space by a third, and thousands of employees and freelancers work "
      "two or three days a week “from wherever”, often from a café table."),
    H("3. 2025 and 2026: the years the numbers broke"),
    P("The first year of the plan went well: Bruma opened twelve cafés and launched the brunch menu. In 2025 the cost shock arrived, and "
      "management reacted as most of the sector did."),
    P("<b>Prices.</b> To protect the margin, Bruma raised its prices twice, in March 2025 and January 2026: a latte went from 2.60 to 2.80 euros "
      "and the average ticket from 4.50 to 4.80 euros."),
    P("<b>Service.</b> To hold staff costs, in 2025 the company took one person off most shifts. The wait at peak hours went from four to seven "
      "minutes, and in the busiest cafés table service disappeared in practice. Tickets per café fell from "
      "400 to 350 a day and the Net Promoter Score dropped from +38 to +21 (Exhibit 1)."),
    P("<b>People.</b> Staff turnover rose from 28% to 46% in two years. Replacing and training a barista costs about 2,400 euros. The Bruma school dropped its two-week course and replaced "
      "it with three days of training in the café itself."),
    P("<b>Growth.</b> Openings slowed: Bruma ended 2026 with 120 cafés instead of 125, and the last eight opened in secondary locations, because "
      "the best premises had gone to rivals."),
    P("<b>Digital.</b> The app is used by 85,000 people a month but identifies only 22% of the tickets, against 30% in the plan, and nobody "
      "analyses its data."),
    P("In customer interviews held in October 2026 one sentence kept coming back: “Bruma is fine, but it is not the cheapest and it is not the "
      "best.” Group EBITDA ended 2026 at less than a quarter of the plan, and "
      "Cierzo Capital's representative on the board, Íñigo Salas, asked for “a strategy, not another price list”."),
    P("<b>The pilot.</b> Not all the news was bad. In September 2026 the operations director, Sergio Lanuza, persuaded Lucía to test an idea in "
      "six cafés in the office districts of Madrid and Zaragoza: Bruma Desk. Members pay 39 euros a month for unlimited filter coffee, a "
      "guaranteed seat with a socket, reliable wifi and bookable phone booths, all managed through a new section of the app. In those cafés table "
      "service and the brunch menu disappeared, and a refit of 60,000 euros per café added booths, sockets and acoustic panels. Sergio built the "
      "first version of the booking function in two weeks with an outside developer and changed the price twice before settling on 39 euros. "
      "After three months the six cafés had an average of 160 paying members each, and 70% of them had never bought at Bruma before (Exhibit 2)."),
    H("4. The decision"),
    P("<b>Option A, Bruma Express</b>, proposed by the finance director, Carmen Royo: cut the average ticket by 20% to fight the bakery chains on "
      "price, with self-service counters, a shorter menu and no table service, and recover the margin through volume."),
    P("<b>Option B, Bruma Origen</b>, proposed by the head of product, Álvaro Pueyo: move upmarket with single-origin coffee, a refit of 90,000 euros per café and prices 15% higher, to compete with the specialty roasters. He expects cost of goods of 33% of "
      "revenue, staff costs 25,000 euros higher per café and 10% fewer tickets."),
    P("<b>Option C, Bruma Desk</b>, proposed by Sergio Lanuza: extend the pilot to the 40 cafés in office districts and sell corporate "
      "memberships to companies with hybrid work. The other 80 cafés would stay as they are."),
    P("<b>The Moncayo offer.</b> Pilar Cebrián, 66, owner of Tostadores Moncayo, wants to retire and has offered Bruma 100% of the roaster for "
      "4.8 million euros. Moncayo roasts 528 tonnes a year (228 for Bruma and 300 for other cafés and hotels) in a plant with capacity for 700. "
      "Sergio's team estimates that if Bruma roasted all its coffee there, its full cost would be 11.20 euros a kilo against the 13.50 it pays "
      "today, and that Moncayo earns an EBITDA of 1.10 euros on each kilo sold to third parties; but 40% of those clients, rival cafés among them, "
      "would probably leave once Bruma owned the roaster. Meanwhile the Valencian roaster has offered a three-year contract for all of Bruma's "
      "coffee at a fixed price of 12.60 euros a kilo."),
    P("<b>Portugal and the supermarket.</b> Íñigo Salas suggests opening twelve cafés in Lisbon and Porto in 2027 and 2028, at about 200,000 "
      "euros each, where prime rents are 25% lower than in Madrid. Álvaro Pueyo would rather launch "
      "“Bruma en casa”, the house blend in beans and capsules for supermarkets. Bruma has 3 million euros of cash and its bank would lend 4 "
      "million more; the fund will not put in more capital."),
    P("The board meets in Zaragoza on 17 December 2026. Ramón Ibars defends option B: “we were born to serve good "
      "coffee, not to be a library”. Carmen Royo answers that only volume pays the rent. Íñigo Salas does not mind which option wins as long as it gives Bruma “something nobody can copy in a year” and the numbers "
      "to prove it, and he wants Portugal on the table. Sergio Lanuza believes the six Desk cafés are the best news in two years, but admits that "
      "three months is a short time. Lucía Arnedo has to present a proposal in three parts:"),
    "<ol><li>A competitive strategy for 2027–2029: which position Bruma will hold against the bakery chains, the specialty roasters and the "
    "international chains, what happens to Bruma Desk and to the cafés outside the office districts, and why that position will last.</li>"
    "<li>A growth and investment plan: which of the proposals on the table (Desk refits, buying Moncayo or signing the supply contract, Portugal, "
    "Bruma en casa) Bruma will fund with the 7 million euros available, and in what order.</li>"
    "<li>The numbers and the control: the EBITDA the group can reach by 2029, the assumptions behind it, and the indicators with which the board "
    "will know, quarter by quarter, whether the plan is working.</li></ol>",
    P("Lucía knows that the 16 million euros of the old plan are no longer credible and that the fund will judge her on the next two years. She "
      "also knows that a third price rise, or another cut in the shifts, would only push Bruma further into the middle."),
]

EXHIBITS = [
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
             ["Other café costs (€k)", "46", "47", "48"],
             ["Central costs of the group (€m)", "5.5", "6.0", "6.0"],
             ["Price of a latte (€)", "2.60", "2.90", "2.80"],
             ["Average wait at peak hours (minutes)", "4", "4", "7"],
             ["Net Promoter Score", "+38", "+40", "+21"],
             ["Staff turnover in the year", "28%", "25%", "46%"],
             ["Tickets identified with the Bruma app", "18%", "30%", "22%"],
             ["Delivery platforms (% of revenue)", "6%", "8%", "9%"],
             ["Roasted coffee bought (tonnes)", "360", "440", "380"],
             ["Average price of roasted coffee (€ a kilo)", "9.80", "10.50", "13.50"],
         ], ["", "2024 actual", "2026 plan", "2026 actual"], num=(1, 2, 3)) +
         P("Café EBITDA = revenue − cost of goods sold − staff − rent − other café costs. Group EBITDA = cafés × café EBITDA − central costs. "
           "With today's layout and crews a café can serve at most about 440 tickets a day.")),
    dict(title="Exhibit 2. How customers rate the offers, and the Bruma Desk pilot",
         html=P("<b>Survey of 1,200 coffee-shop customers, October 2026</b> (1 = very low, 5 = very high).") + T([
             ["Price level (5 = most expensive)", "1", "3", "4", "5", "3"],
             ["Coffee quality", "2", "3", "5", "3", "3"],
             ["Food range", "4", "4", "2", "4", "2"],
             ["Speed of service", "5", "3", "2", "3", "3"],
             ["Table service", "1", "3", "2", "1", "1"],
             ["Comfort to stay", "1", "3", "2", "3", "5"],
             ["Space to work: sockets, wifi, quiet", "1", "2", "1", "2", "5"],
             ["Phone booths and seat booking", "1", "1", "1", "1", "5"],
         ], ["Factor", "Bakery-café chains", "Bruma today", "Specialty roasters", "International chains", "Bruma Desk (pilot)"],
             num=(1, 2, 3, 4, 5)) +
         P("<b>Bruma Desk pilot</b>: six cafés in office districts, September to November 2026, figures per café, annualised.") + T([
             ["Paying members per café (average at the end of November)", "160"],
             ["Membership fee (€ a month)", "39"],
             ["Visits per member per month", "14"],
             ["Cost of the unlimited filter coffee per visit (€)", "0.40"],
             ["Extra food and drinks bought per visit (€; cost of goods 31%)", "2.50"],
             ["Walk-in tickets lost because members take the seats", "−5%"],
             ["Members who cancelled in November (monthly churn)", "6%"],
             ["Refit per café: booths, sockets, acoustic panels (€)", "60,000"],
         ], ["Pilot figure", "Value"], num=(1,))),
    dict(title="Exhibit 3. Voices of the organisation (interviews by the CEO, November 2026)",
         html=T([
             ["Álvaro Pueyo, head of product", "A specialty roaster opens next to each of our best cafés. They make better coffee than we do, and "
              "customers know it."],
             ["Shift leader, Valencia, four years at Bruma", "With one person less we stopped serving tables. The new ones leave before they learn "
              "the machine."],
             ["Manager of a Desk pilot café, Madrid", "Mornings are full of laptops and the takeaway queue at eight is shorter. A few regulars "
              "complain that they cannot find a table."],
             ["Bruma Desk member, consultant", "I pay 39 euros instead of 180 for a coworking desk. I come three or four days a week and I have "
              "lunch here."],
         ], ["Who", "What they said"])),
]


# ================================================================== the questions
Q1 = dict(
    pts=1.25, topic="Five forces, generic strategies and entry barriers",
    stem="Taking into account the competitive environment in which Bruma Café operates, in 2026: <b>1.1</b> To evaluate the competitive "
         "situation of the coffee-shop sector in Spanish cities, identify the most suitable model learned in the course, explain it and apply it, "
         "concluding on the attractiveness of the sector for a mid-priced chain like Bruma (35%). <b>1.2</b> Identify the competitive strategy "
         "Bruma followed when it was born and the one it follows in 2026, using Porter's generic strategies and Bowman's strategic clock, with "
         "evidence from the case (35%). <b>1.3</b> Define which entry barriers protect Bruma's business and how it could raise them (30%).",
    answer=H("Structure") +
    P("Three parts, weighted 35/35/30: Porter's five forces with a verdict on attractiveness; the generic strategy at birth and in 2026, placed "
      "on Bowman's clock; the barriers and how to raise them.") +
    H("1.1 The model: Porter's five forces") +
    P("The five forces explain the profit an industry allows in the long run: the stronger they are, the less is left for the firms in it. The "
      "industry is <b>coffee shops in Spanish city centres</b>.") +
    WORK(STEP("How the costs and the customers moved", "Exhibit 1, 2024 against 2026.",
              calc=["roasted coffee: 13.50 / 9.80 − 1 = 38%",
                    "rent per café: 88 / 80 − 1 = 10%",
                    "tickets per café: 350 / 400 − 1 = −12.5%"],
              r="Suppliers raised prices while customers walked away.")) +
    UL([
        "<b>Rivalry: high.</b> Four groups fight for the same streets, the bakery chains added 600 outlets, offers are similar and prices are "
        "visible in apps. Spending is flat in volume, so one café's growth is another's loss.",
        "<b>Threat of entry: medium.</b> Money is not the barrier (about €150,000 and a few months per café); the barrier is location, since "
        "three operators bid for each prime corner.",
        "<b>Substitutes: high for the coffee, low for the place.</b> Capsules under €0.50, office machines and canned coffee take the “coffee "
        "only” visits; none of them offers a seat.",
        "<b>Buyer power: medium-high.</b> Each customer buys little but switches at no cost: tickets fell 12.5% after two price rises and "
        "NPS dropped from +38 to +21.",
        "<b>Supplier power: high.</b> Two roasters passed on a 38% rise, landlords +10%, and baristas are scarce.",
    ]) +
    RECO("Low to medium attractiveness for a mid-priced chain: rivalry, substitutes and suppliers squeeze it from three sides, and the market is "
         "mature (flat volume). The forces press less on whoever offers what capsules and bakery chains cannot: a place to stay.") +
    H("1.2 Competitive strategy: from hybrid to stuck in the middle") +
    UL([
        "<b>At birth: differentiation at a middle price</b>, close to Bowman's hybrid position (3): good coffee, fresh food, table service and "
        "a warm place to sit, priced between the bar and the international chains. It paid: a café margin of almost 24% in 2024 and growth by "
        "word of mouth.",
        "<b>In 2026: stuck in the middle.</b> Not the cost leader (a latte 75% dearer than at the bakery chains, speed 3 against 5) and not "
        "differentiated (coffee quality 3 against 5 for the roasters). Its value curve sits at 3 on almost everything: “not the cheapest and "
        "not the best”.",
        "<b>On the clock it slid towards failure (positions 6 to 8)</b>: price up and perceived value down (wait 4 to 7 minutes, NPS +38 to +21).",
    ]) +
    WORK(STEP("Price against value", "The latte and the average ticket, 2026.",
              calc=["latte vs bakery chains: 2.80 / 1.60 − 1 = 75%",
                    "latte vs roasters: 2.80 / 3.60 − 1 = −22%",
                    "average ticket: 4.80 / 4.50 − 1 = 6.7%"])) +
    RECO("Bruma's problem is not its price level but the lack of a position: in 2026 it charges more for less.") +
    H("1.3 Entry barriers and how to raise them") +
    UL([
        "<b>Barriers it has</b>: 120 good locations, many signed before the rent boom; a brand with loyal customers (85,000 app users); two "
        "central kitchens that give scale in fresh food; a long relationship with Moncayo and its house blend.",
        "<b>Why they are weak</b>: a café costs €150,000, the know-how can be hired, and the brand has lost its meaning (NPS +21).",
        "<b>How to raise them</b>: a network effect from Bruma Desk (one membership for 40 central locations), customer data from the app, "
        "trained teams that rivals cannot hire overnight, and long leases on the best corners.",
    ]) +
    RECO("Location and a membership network are the barriers worth building; price and product can be copied within months."),
)

Q2 = dict(
    pts=1.25, topic="PESTEL and SWOT",
    stem="Taking into account the environment in which Bruma operates: <b>2.1</b> Apply the PESTEL model to the coffee-shop market in Spanish "
         "cities and identify which factors have changed most since the 2024–2026 plan was approved (50%). <b>2.2</b> Draw up a SWOT diagnosis "
         "of Bruma at the end of 2026 and derive from it two strategic options, one offensive and one defensive (50%).",
    answer=H("Structure") +
    P("A PESTEL table with the direction of each factor for Bruma; then a SWOT whose strengths and weaknesses are internal and whose "
      "opportunities and threats come from the PESTEL and the five forces; then the options that come from crossing them.") +
    H("2.1 PESTEL") +
    P("PESTEL scans the macro environment in six groups of factors. Only the factors with an effect on Bruma count, each with its direction.") +
    T([
        ["Political", "Government decisions on the minimum wage; few other political factors in the case", "Negative, small"],
        ["Economic", "Green arabica almost doubled (roasted coffee from 9.80 to 13.50 € a kilo); rents up 10%; higher minimum wage; customers "
         "more sensitive to price", "Strongly negative"],
        ["Social", "Hybrid work: thousands work “from wherever”; under-35s want specialty coffee; coffee spending flat in volume",
         "Mixed: threat and opportunity"],
        ["Technological", "Delivery platforms (9% of revenue, 30% commission); loyalty and booking apps", "Mixed"],
        ["Environmental", "Two poor harvests in Brazil and Vietnam; the pressure on single-use cups", "Negative, rising"],
        ["Legal", "2022 waste law: accept customers' cups, charge for single-use ones; labour rules on shifts", "Negative, small"],
    ], ["Factor", "Evidence in the case", "Effect on Bruma"]) +
    UL([
        "<b>What changed most since 2024</b>: the economic block (coffee, rents, wages), which the plan did not foresee, and the social block "
        "(hybrid work), which the plan ignored but which is behind the only good news of 2026, Bruma Desk.",
    ]) +
    RECO("The environment turned against a mid-priced café that sells coffee, and in favour of one that sells a place to work.") +
    H("2.2 SWOT") +
    T([
        ["Internal", "120 locations in central streets, 40 in office districts; two central kitchens; a known brand and 85,000 app users; a "
         "pilot that works (160 members per café)",
         "No position (“not the cheapest, not the best”); 46% staff turnover; slow service (7 minutes); 22% of tickets identified and the "
         "data unused; group EBITDA of €3.6m"],
        ["External", "Hybrid workers without an office; corporate memberships; customer data; a roaster for sale; Portugal with lower rents",
         "Bakery chains on price, roasters on quality; coffee prices; rents; capsules; rivals copying seat booking"],
    ], ["", "Positive: strengths and opportunities", "Negative: weaknesses and threats"]) +
    UL([
        "<b>Offensive option (strengths and opportunities)</b>: use the 40 office-district locations and the app to turn Bruma Desk into a "
        "membership network for hybrid workers, sold to individuals and to companies.",
        "<b>Defensive option (weaknesses and threats)</b>: fix service and staff in the other 80 cafés (peak staffing, a shorter menu, no "
        "price rise) and lock the coffee price with a long contract, so that the cost shock stops eating the margin.",
    ]) +
    RECO("The two options are compatible and form the core of the plan in Q8: attack where Bruma can be the best and defend the rest."),
)

Q3 = dict(
    pts=1.25, topic="Café economics, break-even and options A and B in numbers",
    stem="Using the figures in Exhibit 1 and the options described in the case: <b>3.1</b> Calculate the EBITDA of the average café and of "
         "the group in 2024, in the 2026 plan and in 2026, and explain the fall by its causes (40%). <b>3.2</b> Calculate how many tickets a "
         "day a café needs to break even in 2026, with and without its share of central costs, and its margin of safety (20%). <b>3.3</b> "
         "Evaluate options A and B in numbers: how many tickets a day option A needs to keep today's café EBITDA, and what café EBITDA option B "
         "would give. Are they feasible? (40%).",
    answer=H("Structure") +
    P("A small P&amp;L per café for the three columns, the group figure and a bridge of the fall; then the break-even; then each option "
      "against today's café EBITDA of €79.7k.") +
    H("3.1 Café and group EBITDA") +
    WORK(
        STEP("Café EBITDA", "Revenue less cost of goods less the fixed costs of one café (staff, rent, other).",
             f="café EBITDA = revenue − cost of goods − fixed costs",
             calc=["2024: 630.0 − 630.0 × 27% − 311.0 = 148.9 €k",
                   "plan: 700.0 − 700.0 × 28% − 326.0 = 178.0 €k",
                   "2026: 588.0 − 588.0 × 31% − 326.0 = 79.7 €k",
                   "margin 2026: 79.7 / 588 = 13.6%"]),
        STEP("Group EBITDA", "Cafés times café EBITDA, less central costs.",
             calc=["2024: 104 × 148.9 − 5,500 = 9,986 €k",
                   "plan: 125 × 178.0 − 6,000 = 16,250 €k",
                   "2026: 120 × 79.7 − 6,000 = 3,564 €k",
                   "against the plan: 3,564 / 16,250 = 22%"]),
        STEP("Bridge per café, 2024 to 2026", "Lost revenue costs only its contribution (73% in 2024).",
             calc=["fall: 148.9 − 79.7 = 69.2 €k",
                   "lower revenue: (588 − 630) × 73% = −30.7 €k",
                   "cost of goods: −4% × 588 = −23.5 €k",
                   "fixed costs: 311 − 326 = −15.0 €k",
                   "check: 148.9 − 30.7 − 23.5 − 15.0 = 79.7 €k"],
             r="Volume explains 44% of the fall, coffee and food costs 34%, fixed costs 22%."),
    ) +
    RECO("The price rises did not make up for the lost customers: volume is the main cause, and it is the one management can act on.") +
    H("3.2 Break-even and margin of safety") +
    WORK(
        STEP("Break-even of the café", "Fixed costs over the contribution per ticket, then per day.",
             f="break-even = fixed costs ÷ (ticket × (1 − cost of goods %))",
             calc=["contribution: 4.80 × (1 − 0.31) = 3.312 €",
                   "tickets a year: 326,000 / 3.312 = 98,430",
                   "per day: 98,430 / 350 = 281",
                   "margin of safety: (350 − 281) / 350 = 20%"]),
        STEP("With its share of central costs", "Each café carries 6,000 ÷ 120 = 50 €k of head office.",
             calc=["tickets a year: (326,000 + 50,000) / 3.312 = 113,527",
                   "per day: 113,527 / 350 = 324",
                   "margin of safety: (350 − 324) / 350 = 7%"]),
    ) +
    RECO("Counting head office, the group is only 7% above break-even.") +
    H("3.3 Options A and B") +
    WORK(
        STEP("Option A: tickets needed", "The ticket falls 20%, but the goods in it cost the same.",
             calc=["new ticket: 4.80 × 0.8 = 3.84 €",
                   "contribution: 3.84 − 0.31 × 4.80 = 2.352 €",
                   "keep EBITDA: (326,000 + 79,700) / 2.352 = 172,491",
                   "per day: 172,491 / 350 = 493",
                   "against today: 493 / 350 − 1 = 41%"],
             r="493 tickets a day, above the 440 a café can serve."),
        STEP("Option B: café EBITDA", "Ticket +15%, tickets −10%, cost of goods 33%, staff +25 €k.",
             calc=["ticket: 4.80 × 1.15 = 5.52 €",
                   "tickets a day: 350 × 0.9 = 315",
                   "revenue: 315 × 5.52 × 350 = 608,580 €",
                   "contribution: 608.58 × (1 − 0.33) = 407.7 €k",
                   "café EBITDA: 407.7 − (326 + 25) = 56.7 €k",
                   "per ticket: 5.52 × 0.67 = 3.698 €",
                   "to match today: (351,000 + 79,700) / 3.698 = 116,468",
                   "per day: 116,468 / 350 = 333"],
             r="B gives €56.7k, €23k less than today, before the €90k refit; it only wins if tickets fall less than 5%."),
    ) +
    UL([
        "<b>A is not feasible</b>: it needs 41% more tickets in cafés already near capacity, and the bakery chains would still be cheaper "
        "(a latte at 2.24 against 1.60). Bruma does not have the lowest cost base.",
        "<b>B is risky</b>: the roasters already own the quality position (5 against 3); Bruma would arrive late, as an imitator.",
    ]) +
    RECO("Reject A and do not reposition the whole chain with B. Bruma needs a position where it can be the best (Q4)."),
)

Q4 = dict(
    pts=1.25, topic="Blue ocean: strategy canvas, ERRC and the Bruma Desk payback",
    stem="Bruma Desk is presented to the board as a way out of the price war: <b>4.1</b> Explain the blue ocean strategy model and draw the "
         "strategy canvas of the market with the data in Exhibit 2 (30%). <b>4.2</b> Build the ERRC grid for Bruma Desk and assess whether it "
         "is a blue ocean or just a new segment (30%). <b>4.3</b> With the pilot data, calculate the net extra contribution per café, the "
         "payback of the refit, and both figures if only half of the members stay (40%).",
    answer=H("Structure") +
    P("The model in a few lines, the canvas drawn and read, the ERRC grid with the tests of a good blue ocean, and the pilot economics with a "
      "prudent case.") +
    H("4.1 The model and the strategy canvas") +
    P("A blue ocean strategy creates uncontested market space instead of fighting rivals on the factors the industry already competes on. It "
      "pursues differentiation and low cost at once (value innovation) by dropping what customers do not value and creating what nobody offers. "
      "The strategy canvas puts the factors of competition on the horizontal axis and the offering level on the vertical one: each player is a "
      "value curve.") +
    FIG(fig_canvas(), "Strategy canvas from Exhibit 2 (international chains, not drawn, follow a curve close to Bruma's at a higher price).") +
    UL([
        "Bakery chains win on price and speed, roasters on coffee quality; Bruma today sits at 3 on nearly everything and leads nowhere.",
        "Bruma Desk breaks away on the three factors on the right, where every rival scores 1 or 2.",
    ]) +
    H("4.2 ERRC grid and verdict") +
    T([["Table service; the brunch menu", "Food range (4 to 2); the focus on takeaway turnover",
        "Comfort to stay (3 to 5); space to work (2 to 5)", "Phone booths and seat booking in the app; a monthly membership instead of paying "
        "per cup"]], ["Eliminate", "Reduce", "Raise", "Create"]) +
    UL([
        "<b>Focus and divergence</b>: it invests in three factors and cuts two; its curve looks like no rival's.",
        "<b>New demand</b>: 70% of members had never bought at Bruma; it competes with a €180 coworking desk, not with a €1.60 latte.",
        "<b>A clear tagline</b>: “your office around the corner for 39 euros a month”.",
        "<b>Limits</b>: one international chain already charges for seats, and coworking spaces could react. The hard part to copy is 40 "
        "central locations under one membership.",
    ]) +
    RECO("A blue ocean within a segment (40 of 120 cafés), not for the whole chain.") +
    H("4.3 Pilot economics per café") +
    WORK(
        STEP("Members' revenue and costs", "A fixed fee; every visit costs the filter coffee and brings extra food.",
             calc=["memberships: 160 × 39 × 12 = 74,880 €",
                   "visits a year: 160 × 14 × 12 = 26,880",
                   "filter coffee: 26,880 × 0.40 = 10,752 €",
                   "food margin: 26,880 × 2.50 × (1 − 0.31) = 46,368 €"]),
        STEP("Walk-in tickets lost", "5% of walk-in tickets, each worth €3.312 of contribution.",
             calc=["tickets lost: 350 × 5% × 350 = 6,125",
                   "contribution lost: 6,125 × 3.312 = 20,286 €"]),
        STEP("Net contribution and payback", "What members bring less what they cost; the refit over it.",
             calc=["net: 74,880 − 10,752 + 46,368 − 20,286 = 90,210 €",
                   "payback: 60,000 / 90,210 = 0.67 years",
                   "in months: 0.67 × 12 = 8"]),
        STEP("Prudent case: 80 members", "The same method with half the members; the walk-in loss stays.",
             calc=["memberships: 80 × 39 × 12 = 37,440 €",
                   "filter coffee: 80 × 14 × 12 × 0.40 = 5,376 €",
                   "food margin: 80 × 14 × 12 × 2.50 × 0.69 = 23,184 €",
                   "net: 37,440 − 5,376 + 23,184 − 20,286 = 34,962 €",
                   "payback: 60,000 / 34,962 = 1.7 years"]),
    ) +
    RECO("€90k a year per café and an 8-month payback; even with half the members it pays back in 1.7 years. Roll it out in stages, because "
         "three months in six chosen cafés may overstate demand (6% monthly churn)."),
)

Q5 = dict(
    pts=1.25, topic="VRIO, value chain and talent",
    stem="Looking inside the company: <b>5.1</b> Describe Bruma's value chain and identify the activities where it creates value and those "
         "where it is losing it (35%). <b>5.2</b> Apply the VRIO model to Bruma's main resources and capabilities and conclude whether it has "
         "a sustainable competitive advantage (35%). <b>5.3</b> The staff cuts of 2025 raised staff turnover to 46%. Estimate the cost of that "
         "turnover, compare it with what the cut saved, and propose three people-management measures (30%).",
    answer=H("Structure") +
    P("Porter's value chain activity by activity, a VRIO table with a verdict per resource, then the numbers of turnover and three measures.") +
    H("5.1 Value chain") +
    P("The value chain splits the firm into primary activities (inbound logistics, operations, outbound logistics, marketing and sales, "
      "service) and support activities (infrastructure, people, technology, procurement), to see where value and cost are created.") +
    UL([
        "<b>Creates value</b>: inbound logistics and the two central kitchens (fresh food in every café before seven); site selection "
        "(central corners); the house blend with Moncayo.",
        "<b>Loses value</b>: operations in the café (one person less, a 7-minute wait, table service gone); service (NPS +21); people "
        "management (46% turnover, training cut to three days); technology (an app that identifies 22% of tickets and nobody analyses); "
        "procurement (two roasters that passed on a 38% rise, no long contract).",
        "<b>Marketing and sales</b>: word of mouth worked while the experience was good; delivery adds volume but costs a 30% commission.",
    ]) +
    RECO("Bruma's value was made in the café by its people; the 2025 cuts hit exactly the activities that made it different.") +
    H("5.2 VRIO") +
    T([
        ["120 central locations, 40 in office districts", "Yes", "Yes", "Partly: the best corners are taken", "Yes", "Temporary advantage"],
        ["Central kitchens", "Yes", "No: bakery chains have more", "No", "Yes", "Parity"],
        ["House blend with Moncayo", "Yes", "No", "No: roasters do better", "Partly", "Parity"],
        ["Trained teams and service culture", "Yes", "It was", "Yes, if kept", "No: 46% turnover", "Lost advantage"],
        ["App with 85,000 users and the Desk booking system", "Yes", "Yes", "Partly", "No: data unused", "Unused advantage"],
        ["A network of office cafés under one membership", "Yes", "Yes", "Yes, within a year", "Being built", "Potential lasting advantage"],
    ], ["Resource or capability", "Valuable", "Rare", "Hard to imitate", "Organised", "Result"]) +
    RECO("No sustainable advantage today: the locations give a temporary one, and the people and the data are badly organised. The Desk "
         "network, if Bruma organises around it, is the only candidate for a lasting advantage.") +
    H("5.3 The cost of turnover") +
    WORK(
        STEP("Leavers and their cost", "About 12 people per café; €2,400 to replace and train each.",
             calc=["staff: 120 × 12 = 1,440",
                   "leavers at 46%: 1,440 × 46% = 662",
                   "cost: 662 × 2,400 = 1,588,800 €",
                   "at 28%: 1,440 × 28% × 2,400 = 967,680 €",
                   "extra cost: 1,588,800 − 967,680 = 621,120 €"]),
        STEP("What the cut saved", "Staff cost per café against the plan.",
             calc=["saving: (195 − 190) × 120 = 600 €k"],
             r="The cut saved €600k and turnover alone cost €621k more, before the tickets lost to slow service."),
    ) +
    UL([
        "<b>Staff the peaks</b>: one person back at peak hours wherever the wait exceeds five minutes.",
        "<b>Restore the Bruma school</b>: the two-week course and a career path (barista, shift leader, manager) with pay steps.",
        "<b>Measure and reward retention</b>: turnover and NPS in managers' bonuses, exit interviews, more full-time contracts.",
    ]) +
    RECO("Treat the teams as the capability they are: cutting them saved nothing and cost the service."),
)

Q6 = dict(
    pts=1.25, topic="MIT CISR digital business models and lean startup",
    stem="Based on the digitalisation models seen in the course and Bruma's situation at the end of 2026: <b>6.1</b> Explain the MIT CISR "
         "framework of digital business models and its four models (20%). <b>6.2</b> Diagnose Bruma's current position on the two dimensions of "
         "the model, with evidence, and say where Bruma Desk could take it (40%). <b>6.3</b> Assess whether the Bruma Desk pilot was run as a "
         "Lean Startup experiment and design the next build-measure-learn cycle, with its metrics and decision rule (40%).",
    answer=H("Structure") +
    P("The grid and its four models; Bruma placed on each axis with numbers; then the pilot read through Lean Startup and the next cycle.") +
    H("6.1 The MIT CISR framework") +
    P("Two dimensions: <b>knowledge of the end customer</b> (partial or complete) and <b>business design</b> (a value chain the firm controls, "
      "or an ecosystem it coordinates). Four models:") +
    UL([
        "<b>Supplier</b> (value chain, partial knowledge): sells through others and competes on cost.",
        "<b>Omnichannel</b> (value chain, complete knowledge): owns the customer relationship across physical and digital channels.",
        "<b>Modular producer</b> (ecosystem, partial knowledge): a plug-and-play product that fits many ecosystems.",
        "<b>Ecosystem driver</b> (ecosystem, complete knowledge): the destination for a customer need, curating third parties.",
    ]) +
    H("6.2 Diagnosis: a value chain with partial knowledge") +
    WORK(
        STEP("How much Bruma knows", "Tickets identified with the app.",
             calc=["tickets a year: 120 × 350 × 350 = 14,700,000",
                   "identified: 14,700,000 × 22% = 3,234,000"]),
        STEP("What delivery costs", "Revenue sold through the platforms and the commission paid.",
             calc=["delivery revenue: 70,560 × 9% = 6,350 €k",
                   "commission: 6,350 × 30% = 1,905 €k"]),
    ) +
    UL([
        "<b>Business design: value chain.</b> Bruma controls its cafés, kitchens and supply; it coordinates no partners.",
        "<b>Customer knowledge: partial.</b> 78% of tickets are anonymous, the data is not analysed, and on delivery the platform owns the "
        "customer and keeps €1.9m a year.",
        "So Bruma sits between <b>supplier</b> (on delivery) and an unfinished <b>omnichannel</b> player.",
        "<b>Where Desk takes it</b>: every member is identified, books in the app and pays monthly: complete knowledge. Opened to partners "
        "(companies buying memberships, meeting rooms, lunch suppliers) it could become a small <b>ecosystem driver</b> for hybrid work.",
    ]) +
    RECO("First complete omnichannel (the app in every payment), then the Desk platform; delivery stays a channel, not the relationship.") +
    H("6.3 Lean Startup") +
    P("Lean Startup turns a business idea into hypotheses tested with a minimum viable product (MVP) in build-measure-learn loops, and decides "
      "with actionable metrics whether to persevere or pivot.") +
    UL([
        "<b>What was lean</b>: an MVP in six cafés, a booking function built in two weeks, the price changed twice (a pivot on price).",
        "<b>What was not</b>: no hypothesis written in advance, six cafés chosen by management, only three months, and churn measured late.",
    ]) +
    WORK(STEP("The metric that decides", "Monthly contribution per member and its lifetime at 6% churn.",
              calc=["coffee: 14 × 0.40 = 5.60 €",
                    "food margin: 14 × 2.50 × (1 − 0.31) = 24.15 €",
                    "per month: 39 − 5.60 + 24.15 = 57.55 €",
                    "lifetime: 1 / 6% = 16.7 months",
                    "value per member: 57.55 × 16.7 = 961 €"])) +
    UL([
        "<b>Next cycle (January to June 2027)</b>: 15 more cafés, chosen at random among the 34; a written hypothesis, “at least 120 members "
        "per café after six months with churn at or below 5%”; corporate memberships tested in five of them.",
        "<b>Decision rule</b>: persevere and extend to all 40 if both are met; pivot (price, corporate only, fewer seats) with 80 to 120 "
        "members; stop below 80.",
    ]) +
    RECO("A promising MVP run on intuition; the next cycle needs a hypothesis, a control group and a rule."),
)

Q7 = dict(
    pts=1.25, topic="Vertical integration and Ansoff growth options",
    stem="Taking into account the growth proposals on the board's table: <b>7.1</b> Explain the vertical integration model and its degrees, "
         "and place Bruma in the coffee value system today (30%). <b>7.2</b> Evaluate in numbers the purchase of Tostadores Moncayo against "
         "the fixed-price contract offered by the Valencian roaster, give arguments for and against, and recommend (40%). <b>7.3</b> Using the "
         "Ansoff matrix, classify the growth options on the table (Bruma Desk, corporate memberships, Portugal, Bruma en casa) and say which "
         "deserve priority with the 7 million euros available (30%).",
    answer=H("Structure") +
    P("The model and where Bruma stands; the numbers of the two supply options with a for and against table; then the Ansoff grid and the "
      "order of investment.") +
    H("7.1 Vertical integration") +
    P("Vertical integration means owning successive stages of the value system: backwards towards suppliers or forwards towards customers. "
      "Its degrees go from the market (buying spot), through long-term contracts and alliances (quasi-integration), to partial or full "
      "ownership.") +
    UL([
        "<b>Bruma today</b>: integrated in food (two central kitchens) and in retail (its own cafés, no franchises), but it buys roasted coffee "
        "in the market from two roasters, with no long contract. Green coffee is a world commodity that nobody in the chain controls.",
    ]) +
    H("7.2 Moncayo or the contract") +
    WORK(
        STEP("Buying Moncayo", "Bruma roasts its 380 tonnes there; 60% of the third-party clients stay.",
             calc=["saving per kilo: 13.50 − 11.20 = 2.30 €",
                   "saving a year: 2.30 × 380,000 = 874,000 €",
                   "third parties kept: 300 × (1 − 40%) = 180 t",
                   "their EBITDA: 180,000 × 1.10 = 198,000 €",
                   "benefit: 874,000 + 198,000 = 1,072,000 €",
                   "payback: 4,800,000 / 1,072,000 = 4.5 years"]),
        STEP("The contract", "All the coffee at a fixed 12.60 € a kilo for three years, with no investment.",
             calc=["saving a year: (13.50 − 12.60) × 380,000 = 342,000 €"]),
        STEP("What the extra money buys", "The difference between the two against the price of Moncayo.",
             calc=["extra benefit: 1,072,000 − 342,000 = 730,000 €",
                   "payback of the extra: 4,800,000 / 730,000 = 6.6 years"]),
    ) +
    T([
        ["Saves €874k a year on Bruma's coffee", "Takes €4.8m of the €7m available, when the Desk refits pay back in 8 months"],
        ["Secures supply and the house blend", "Does not protect against green coffee, the real cause of the price rise"],
        ["Control of quality and traceability", "Rivals stop buying (40% of third parties); a new business to manage"],
    ], ["For buying Moncayo", "Against"]) +
    RECO("Sign the fixed-price contract: €342k a year with no investment and three years of protection against green coffee. Keep a preferred "
         "supply and blend agreement with Moncayo instead of buying it (quasi-integration).") +
    H("7.3 Ansoff") +
    T([
        ["Existing products", "Market penetration: win back tickets in the 80 cafés", "Market development: Portugal (12 cafés, €2.4m)"],
        ["New products", "Product development: Bruma Desk for today's office customers", "Diversification: corporate memberships for companies; "
         "Bruma en casa in supermarkets"],
    ], ["", "Existing markets", "New markets"]) +
    WORK(STEP("The budget", "Cash plus the bank line, against all the proposals.",
              calc=["available: 3.0 + 4.0 = 7.0 €m",
                    "all proposals: 2.04 + 4.8 + 2.4 = 9.24 €m"])) +
    UL([
        "<b>First</b>: penetration in the 80 cafés and Bruma Desk (34 refits, €2.04m): they use what Bruma already has and pay back fastest.",
        "<b>Second</b>: corporate memberships, a related step that sells the same network to companies.",
        "<b>Later</b>: Portugal, once the model works again at home (a pilot of four cafés in 2028). Bruma en casa is a diversification into a "
        "channel ruled by large brands, with little link to Bruma's advantage.",
    ]) +
    RECO("Fix the core and grow where the risk is lowest; the diagonal of the Ansoff matrix can wait."),
)

Q8 = dict(
    pts=1.25, topic="Integrating question: strategic plan 2027-2029",
    stem="Based on the situation described in the case and everything learned in the course: <b>8.1</b> What is your final strategic "
         "recommendation to Lucía Arnedo for the future of Bruma? Make a qualitative and quantitative proposal for the strategic plan the "
         "company should follow in 2027–2029 (80%). <b>8.2</b> Identify the three main risks of your plan and the indicators, with targets, "
         "that the board should follow each quarter (20%).",
    answer=H("Structure") +
    P("The recommendation in one sentence; the diagnosis behind it; the plan on four axes; the numbers with their assumptions; then the risks "
      "and a scorecard.") +
    H("8.1 Recommendation") +
    RECO("Stop being a bit of everything: make Bruma “the best place to stay”, with Bruma Desk as a blue ocean in the 40 office cafés and a "
         "return to the hybrid position of 2024 in the other 80, funded within the €7m available.") +
    P("<b>Diagnosis</b>: an unattractive, mature industry for a mid-priced café (Q1, Q2); stuck in the middle and only 7% above break-even "
      "(Q3); A and B destroy value (Q3); Desk is the only option with its own value curve and an 8-month payback (Q4).") +
    UL([
        "<b>Position</b>: Desk in the 40 office cafés; in the other 80, peak staffing, a shorter menu and no price rise in 2027.",
        "<b>People</b>: the Bruma school back, a career path, retention in managers' bonuses (Q5).",
        "<b>Digital</b>: the app in every payment, then the Desk platform with corporate memberships (Q6).",
        "<b>Supply and growth</b>: the fixed-price coffee contract instead of buying Moncayo; Portugal as a four-café pilot in 2028 if the "
        "targets are met (Q7).",
    ]) +
    WORK(
        STEP("Desk in 40 cafés", "A prudent base: 120 members per café, not the pilot's 160.",
             calc=["memberships: 120 × 39 × 12 = 56,160 €",
                   "coffee: 120 × 14 × 12 × 0.40 = 8,064 €",
                   "food margin: 120 × 14 × 12 × 2.50 × 0.69 = 34,776 €",
                   "net: 56,160 − 8,064 + 34,776 − 20,286 = 62,586 €",
                   "40 cafés: 40 × 62.6 = 2,504 €k"]),
        STEP("The other 80 cafés", "20 tickets a day won back; one more person at peaks (+5 €k a café).",
             calc=["per café: 20 × 350 × 3.312 = 23,184 €",
                   "80 cafés: 80 × 23,184 = 1,854,720 €",
                   "extra staff: 80 × 5 = 400 €k"]),
        STEP("Group EBITDA 2029", "Today plus Desk, tickets, staff and the coffee contract.",
             calc=["EBITDA: 3,564 + 2,504 + 1,855 − 400 + 342 = 7,865 €k",
                   "investment: 2,040 + 4 × 200 = 2,840 €k"],
             r="About €7.9m of EBITDA in 2029, more than double 2026, with €2.8m of investment, well within the €7m."),
    ) +
    P("<b>Phasing</b>: 15 Desk cafés in the first half of 2027, and the other 19 only if members exceed 120 per café by June.") +
    H("8.2 Risks and indicators") +
    UL([
        "<b>Desk demand below the pilot</b> (novelty effect, 6% churn): with 80 members EBITDA would be about €6.8m; the staged rollout limits "
        "the loss.",
        "<b>Imitation</b> by international chains or coworking spaces: speed and the corporate network are the defence.",
        "<b>Execution in the 80 cafés</b>: if service and staff do not recover, tickets keep falling.",
    ]) +
    T([
        ["Financial", "Group EBITDA", "€3.6m", "≥ €5.5m in 2027, about €7.9m in 2029"],
        ["Customers", "Desk members per café; monthly churn", "160 in the pilot; 6%", "≥ 120; ≤ 5%"],
        ["Customers", "Tickets per café per day, other 80 cafés", "350", "≥ 370"],
        ["Processes", "Wait at peak hours", "7 minutes", "≤ 4 minutes"],
        ["Learning", "Staff turnover; tickets identified in the app", "46%; 22%", "≤ 30%; ≥ 50%"],
    ], ["Perspective", "Indicator", "2026", "Target"]) +
    RECO("The answer to the fund: one café can be copied in a year; a network of 40 office cafés under one membership, with teams that stay, "
         "cannot."),
)


# ================================================================== the case
BRUMA = dict(
    id="qz-n01", kind="new", order=1,
    title="Bruma Café: stuck in the middle",
    toc="Bruma Café",
    top=[6, 3, 5, 4, 7, 8],
    meta="Competitive strategy and growth, the whole course, 10 points, about 3 hours",
    card=dict(sector="Coffee shops", type="Competitive strategy and growth",
              brief="A Spanish chain of 120 coffee shops is squeezed between cheap bakery chains and specialty roasters, with EBITDA at a quarter "
                    "of plan and one promising pilot for hybrid workers.",
              ask="Which position, growth plan and numbers should the CEO take to the board?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Bruma Café case, fictitious teaching case",
             title="Bruma Café: stuck in the middle", sub="Case on competitive strategy and growth"),
    source=SRC,
    context=CONTEXT,
    exhibits=EXHIBITS,
    questions=[Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8],
)


CASES = [BRUMA]
