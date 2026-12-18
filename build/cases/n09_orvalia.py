"""New exam-style case qz-n09 (kind="new"): Orvalia Hotels, a beach-resort chain weighing the purchase of an urban hotel chain.

Written for this page in the format of the course case (Termoibérica); the questions follow last year's final exam (Veritas).
All companies, people and figures are fictitious. Every number in a model answer follows from the case and its exhibits.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N09 = dict(
    id="qz-n09", kind="new", order=9,
    title="Orvalia Hotels: from the beach to the city",
    toc="Orvalia Hotels",
    top=[7, 3, 4, 6, 8, 10],
    meta="The whole course from an acquisition, 10 points, 3 hours",
    card=dict(sector="Hotels", type="Acquisition and corporate growth",
              brief="A family chain of beach resorts in Alicante, half empty every winter, weighs buying a 19-hotel urban chain that a fund is selling for €530m.",
              ask="Should Orvalia buy Plazuela, at what price and how should it integrate it, or should it enter the city another way?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Orvalia Hotels case, fictitious teaching case",
             title="Orvalia Hotels: from the beach to the city", sub="Case on corporate growth, acquisitions and integration"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Orvalia Hotels: from a guesthouse to 28 resorts</h4>",
        "<p>Orvalia Hotels S.A. runs beach resorts for families and couples from its head office in Alicante. It was founded in 1979 by Tomás "
        "Orts, a waiter who turned his parents' twelve-room guesthouse in Benidorm into a hotel and then, with the contracts of the large "
        "European tour operators of the 1980s, into a chain. In 2026 Orvalia ran 28 four- and five-star resorts with 9,800 rooms: 19 on the "
        "mainland, on the Costa Blanca and the Costa del Sol (6,700 rooms), and 9 in the Canary Islands (3,100 rooms). It had revenue of €410m, "
        "EBITDA of €98m and net debt of €180m. Since 2015 the executive chairman has been the founder's son, Jaume Orts, an economist who "
        "spent six years at an international hotel group in Palma. The CFO, Nuria Sempere, joined from an audit firm in 2019. The family owns "
        "the whole company through a holding; the board has three members of the Orts family and two independent directors.</p>",
        "<p>Orvalia's advantage has always rested on three things. First, its locations: 24 of the 28 hotels are owned, most of them on the "
        "beachfront, bought when coastal land was still cheap. Second, an all-inclusive formula that runs like clockwork for families, with "
        "kids' clubs, entertainment teams and buffets, delivered by staff who stay: the average employee has been with the company eleven years. "
        "Third, its loyalty club, Orvalia Club, with 1.2 million members; 38% of guests have stayed before and 40% of members live in Madrid, "
        "Barcelona or Valencia. Prices sit in the middle of the market, with an average daily rate of €132, and guest reviews average 8.7 out "
        "of 10.</p>",
        "<p>The Canary hotels, bought between 2004 and 2012, are the group's quiet success. They are 84% full all year, with British, German "
        "and Nordic guests in winter and Spanish families in summer, and their margin is the highest in the group. But Orvalia is a small "
        "player in the islands, far behind the local chains that own the best sites, and every new hotel there means a long fight for a "
        "licence.</p>",
        "<p>Rooms are sold through three channels. Tour operators buy 35% of room nights a year in advance, in blocks of rooms at fixed "
        "seasonal prices, with a discount of about 25% on the published rate. Online travel agencies sell 40%, for a commission of 18% on "
        "each booking. The remaining 25% is sold directly through the website, the call centre and the Club, at a cost of about 7% of room "
        "revenue in marketing, payment fees and loyalty points. Prices are set once a year, in October, for each season. The property "
        "management system was installed in 2009 and runs on servers in Alicante; the app, launched in 2021, has 210,000 downloads.</p>",
        "<h4>2. A business tied to the calendar</h4>",
        "<p>Orvalia's problem is the calendar. On the mainland its hotels are 92% full in July and August but only 48% between November and "
        "February, and nine of them close for three months every winter. About 1,200 employees on seasonal permanent contracts go home every "
        "November; in 2026, 22% of them did not come back in spring, and finding cooks and waiters for Easter is harder every year. Only the "
        "Canary hotels work all year, thanks to winter guests from northern Europe. In 2025 Jaume Orts set a target for 2030: half of the "
        "group's EBITDA should be earned outside July and August. In 2026 the figure was 31%.</p>",
        "<p><b>The coast is full.</b> Few beachfront plots are left, and two regional governments have frozen new tourist beds on the coast. "
        "Several municipalities have raised tourist taxes, and residents of Málaga and the Canary Islands have marched against mass tourism "
        "and its effect on housing. The 2024 drought brought water restrictions on the Costa del Sol: an Orvalia resort uses 420 litres per "
        "guest night, against about 280 in a city hotel. Summers are hotter, and a growing share of families now book June and September "
        "instead of August.</p>",
        "<p><b>The intermediaries.</b> Two tour operators account for 70% of the tour-operator business and negotiate harder every year. "
        "The two large online travel agencies have raised their visibility fees and own the relationship with the guest who books through "
        "them. Orvalia knows the name of only one in four of its guests before arrival.</p>",
        "<p><b>An attempt that failed.</b> In 2019 Orvalia leased a 90-room boutique hotel in the centre of Valencia. It was run from Alicante "
        "like a resort: prices fixed per season, no corporate sales team, the same buffet. It lost money for three years and closed in 2022. "
        "The lesson, in the words of a director, was that a city hotel is not a small resort.</p>",
        "<p><b>The money.</b> Orvalia generates about €70m of cash a year after tax. Around €25m goes to maintenance, to keep the resorts at "
        "four and five stars, and about €20m to dividends for the family holding, which several family members live on. Net debt of 1.8 times "
        "EBITDA is the lowest in a decade, and the banks have said they would lend for a large acquisition, within their covenant.</p>",
        "<h4>3. Plazuela for sale: three ways into the city</h4>",
        "<p>In September 2026 Altamar Capital, a private equity fund, put Plazuela Urban Hotels up for sale, seven years after buying it. "
        "Plazuela has 19 four-star hotels with 3,100 rooms in Madrid, Barcelona, Valencia, Seville, Málaga, Bilbao, Lisbon and Porto: 5 owned, "
        "11 leased and 3 run under management contracts for their owners. In 2026 it had revenue of €165m and EBITDA of €38m. Business "
        "travellers are 45% of its room nights, city-break tourists 40% and meetings, incentives, conferences and events 15%. Occupancy is "
        "81% across the year, with peaks in spring and autumn and a trough in August, exactly when Orvalia is full. Its CEO, Andrés Villalba, "
        "is a former revenue manager; a team of twelve analysts changes prices hundreds of times a day with an algorithm fed by the cloud "
        "property management system installed in 2022. Its lifestyle brand works with guests under 40, who are 52% of its customers, and it "
        "sells 40% of its rooms directly, mostly through its app. The fund asks €530m for the company, free of debt. A Mallorca resort chain, "
        "Grupo Lunamar, is also bidding.</p>",
        "<p>Plazuela was born in Madrid in 2008, when a property family turned three of its buildings into hotels. Altamar bought it in 2019 "
        "with 12 hotels, renegotiated the leases during the pandemic, opened or took over seven more, installed the cloud system and hired "
        "Villalba. The fund's term ends in 2027, so it must sell this year, and it has made clear that it will take the highest price.</p>",
        "<p><b>Two ways of selling a room.</b> A resort sells months ahead, a third of it to tour operators, at prices fixed in October. A "
        "city hotel sells at the last minute, on a phone, at a price that changes during the day; Plazuela sells only 5% through tour "
        "operators.</p>",
        "<p><b>Two organisations.</b> Orvalia is run from Alicante: a family committee approves prices, menus and every investment above "
        "€200,000, and hotel directors are long-serving managers paid a fixed salary. Plazuela has a head office of 60 people in Madrid and "
        "gives its general managers wide autonomy, with 30% of their pay tied to each hotel's gross operating profit. Plazuela's staff "
        "turnover is 24% a year against Orvalia's 9%, and the average age of its employees is 31 against 42. Retention bonuses will be paid "
        "to Villalba and to 14 general managers if they stay 18 months after the sale.</p>",
        "<p><b>The leases.</b> Six of Plazuela's eleven leases contain a change-of-control clause: the landlord must consent to a new owner. "
        "The rents of those six hotels are below today's market levels.</p>",
        "<p>Before the auction, Orvalia's director of strategy, Clara Beneyto, costed two alternatives to the purchase. The first is a "
        "commercial alliance with Hoteles Ciudadela, an urban chain of 25 hotels: Club members would earn and spend points in each other's "
        "hotels and both would sell events and incentive trips together; Ciudadela, based in Barcelona, has no loyalty programme of its own "
        "and is ready to sign. The second is organic growth with a new brand, Orvalia City: six "
        "leased hotels in Madrid, Barcelona, Valencia, Seville, Málaga and Lisbon, opened one or two at a time between 2028 and 2031.</p>",
        T([
            ["Capital needed (€m)", "530 price + 20 integration", "about 0", "60 (fit-out of 6 leased hotels)"],
            ["EBITDA added at full run rate (€m)", "38 + 16 synergies", "3.0, minus 0.5 a year of running cost", "12.0 (6 hotels × 2.0)"],
            ["Time to full effect", "2 years", "1 year", "2032"],
            ["Lease commitments", "11 existing leases, €31m of rent a year", "none", "6 new leases, €14m a year for 15 years"],
            ["Control", "Full", "Low (a contract)", "Full"],
            ["Reversibility", "Low", "High", "Medium"],
            ["Main risk", "Overpaying, integration, debt", "Dependence on the partner, small gains", "No urban know-how, slow, rents"],
        ], ["", "Acquire Plazuela", "Alliance with Ciudadela", "Organic: Orvalia City"]),
        "<h4>4. The decision</h4>",
        "<p>Binding offers are due on 31 January 2027, and the board meets on 20 January. The positions are clear. Jaume Orts wants the deal: "
        "cities fill in winter, when his resorts are empty, and a chain like Plazuela will not be sold again this decade. Nuria Sempere "
        "supports the logic but not the price, and warns that the bank loans carry a covenant: net debt must stay at or below four times "
        "EBITDA. Remedios Orts, the founder's daughter, speaks for two family members who fear the debt and prefer to open Orvalia City step "
        "by step. One independent director asks what Orvalia knows about running city hotels that the fund does not, and recalls Valencia. "
        "Andrés Villalba has let it be known that he will stay only if Plazuela keeps its brand, its systems and its team. Clara Beneyto "
        "adds a last warning: whoever wins, the other bidder will still be a competitor, and a lost auction must not leave Orvalia without "
        "a plan for winter.</p>",
        "<p>The board has asked Nuria Sempere to present a proposal in four parts:</p>",
        "<ol><li>A diagnosis: does Orvalia need to grow beyond the coast, and is the city the right place, compared with its other "
        "businesses?</li>"
        "<li>The route and the price: acquisition, alliance or organic growth; if Orvalia bids, the maximum price and how to finance it within "
        "the covenant.</li>"
        "<li>An integration plan: what to integrate and what to preserve, who leads, and how to keep the people who make Plazuela "
        "valuable.</li>"
        "<li>A strategic plan for 2027–2030 with figures, and the indicators the board should follow every quarter.</li></ol>",
        "<p>Nuria knows that the Valencia hotel cost Orvalia €6m. A failed acquisition would cost nearly a hundred times more, and losing "
        "Plazuela to Grupo Lunamar would leave the family with the same winter problem and a stronger rival.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Orvalia and Plazuela in 2026", html=T([
            ["Hotels", "28", "19"],
            ["Rooms", "9,800", "3,100"],
            ["Room nights sold (thousands)", "2,540", "917"],
            ["Revenue (€m)", "410", "165"],
            ["of which room revenue (€m)", "335", "136"],
            ["EBITDA (€m)", "98", "38"],
            ["Maintenance capex (€m a year)", "25", "6"],
            ["Occupancy over the year", "71%", "81%"],
            ["Occupancy November to February (Orvalia: mainland)", "48%", "79%"],
            ["Occupancy July and August", "92%", "66%"],
            ["Average daily rate (€)", "132", "148"],
            ["Room nights by channel: tour operators, online agencies, direct", "35%, 40%, 25%", "5%, 55%, 40%"],
            ["Guests under 40", "24%", "52%"],
            ["Hotels owned, leased, managed", "24, 4, 0", "5, 11, 3"],
            ["Employees (Orvalia: summer peak)", "4,600", "1,750"],
            ["Staff turnover a year", "9%", "24%"],
            ["Net debt (€m)", "180", "sold free of debt"],
        ], ["", "Orvalia Hotels", "Plazuela Urban Hotels"], num=(1, 2)) +
            "<p>Orvalia's businesses and their markets (forecast market growth a year, 2027–2030; the hotel market in Spain and Portugal "
            "is expected to grow 4% a year).</p>" + T([
                ["Revenue 2026 (€m)", "280", "130", "165"],
                ["EBITDA 2026 (€m)", "62", "36", "38"],
                ["Maintenance capex (€m a year)", "15", "10", "6"],
                ["Market growth a year", "2%", "6%", "7%"],
                ["Market share of the business", "11%", "4%", "5%"],
                ["Market share of the largest rival", "8%", "10%", "9%"],
            ], ["", "Mainland resorts", "Canary resorts", "Plazuela (urban)"], num=(1, 2, 3))),
        dict(title="Exhibit 2. The deal: price, synergies and financing (advisers' estimates, December 2026)", html=T([
            ["Asking price, enterprise value free of debt (€m)", "530"],
            ["Standalone value of Plazuela, discounted cash flow (€m)", "430"],
            ["Recent urban hotel deals in Spain and Portugal, EV/EBITDA", "11.0x to 12.5x"],
            ["Cost synergies at run rate, EBITDA (€m): purchasing 4.0, central services 3.5, online agency commissions saved 2.5", "10.0"],
            ["Revenue synergies at run rate, EBITDA (€m): Club city stays 2.5, winter events in resorts 2.0, incentive trips 1.5", "6.0"],
            ["Tax rate on synergies", "25%"],
            ["Phasing", "Year 1: 50% of cost synergies, no revenue synergies; 100% of both from year 2"],
            ["One-off integration costs after tax, paid from Orvalia's cash at closing (€m)", "20"],
            ["Discount rate", "10%"],
            ["Proposed financing (€m)", "350 new bank debt + 180 equity from the family holding"],
            ["Bank covenant", "net debt ≤ 4.0 × EBITDA"],
        ], ["Item", "Value"]) +
            "<p>The advisers value synergies as a perpetuity without growth: annual amount after tax divided by the discount rate.</p>"),
        dict(title="Exhibit 3. Voices of the organisation (December 2026)", html=T([
            ["Jaume Orts, executive chairman", "Every winter we close nine hotels and send 1,200 people home. Cities fill in winter. If Lunamar "
             "buys Plazuela, we will spend ten years regretting it."],
            ["Nuria Sempere, CFO", "At 530 we pay the fund today for synergies we have not delivered yet. And at four times EBITDA, one bad "
             "summer breaks the covenant."],
            ["Andrés Villalba, CEO of Plazuela", "Our guests book on Tuesday for Thursday. A resort sells a year ahead to a tour operator. If "
             "Alicante sets our prices, I am gone, and so is my team."],
            ["Head of Orvalia Club", "Forty per cent of our members live in the cities where Plazuela operates, and we offer them nothing "
             "between October and May."],
            ["Revenue manager, Plazuela", "We change prices hundreds of times a day. If they move us onto the resorts' 2009 system, half my "
             "team will leave within a month."],
            ["Landlord of six Plazuela hotels", "A change of owner needs my signature. My rents are below market. We will talk."],
            ["Director of an Orvalia resort in Benidorm", "My people want to work in winter. If there are events in our hotels in January, "
             "I can keep them all year."],
            ["Independent director", "What do we know about running city hotels that the fund does not? We already tried once, in Valencia."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="PESTEL and five forces of the hotel industry",
             stem="Taking into account the environment in which Orvalia Hotels operates, in 2027: <b>1.1</b> Identify the most suitable "
                  "model from the course to analyse the macro-environment of Orvalia's resort business, explain it and apply it (35%). "
                  "<b>1.2</b> Analyse the competitive situation of the urban hotel industry in Spain and Portugal with the most suitable "
                  "model, concluding on its attractiveness for a company like Orvalia (40%). <b>1.3</b> Comparing both analyses, does the "
                  "environment justify that Orvalia looks for growth beyond the coast? (25%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 35/40/25: a PESTEL table of the resort business with the effect of each "
                    "factor; Porter's five forces for urban hotels with a verdict; a short comparison that answers the question.</p>"
                    "<h4>1.1 PESTEL of the resort business</h4><p>PESTEL scans the six groups of macro-environmental factors (political, "
                    "economic, social, technological, ecological, legal) that the firm cannot control but must adapt to. The key is to keep "
                    "only the factors that change Orvalia's profits and to say in which direction.</p>" + T([
                        ["Political", "Two regions freeze new tourist beds; municipalities raise tourist taxes; protests against mass tourism.",
                         "Threat: no room to grow on the coast, higher cost per guest"],
                        ["Economic", "Strong tourist demand, but tour operators and online agencies squeeze margins (25% discount, 18% commission).",
                         "Threat to margin"],
                        ["Social", "Families shift from August to June and September; younger travellers book on their phone at the last minute.",
                         "Opportunity (shoulder seasons) and threat (only 24% of guests under 40)"],
                        ["Technological", "Mobile booking, dynamic pricing, cloud systems; Orvalia runs a 2009 system and knows one guest in four.",
                         "Threat unless it invests"],
                        ["Ecological", "Drought and water restrictions (420 litres per guest night), hotter summers.",
                         "Threat to the summer model, cost of adaptation"],
                        ["Legal", "Seasonal permanent contracts; tourist-bed moratoria; rules on tourist housing.",
                         "Neutral to threat: staff go home every winter"],
                    ], ["Factor", "Evidence in 2027", "Effect on Orvalia"]) +
                    "<p class=\"reco\">The macro-environment is turning against growth on the coast: regulation blocks new beds, the climate "
                    "and water add cost, and demand moves to the edges of the summer. It favours a business that earns outside July and August.</p>"
                    "<h4>1.2 Five forces of urban hotels in Spain and Portugal</h4><p>The five forces explain the long-run profitability an "
                    "industry allows; the stronger they are, the less profit is left.</p><ul>"
                    "<li><b>Rivalry: medium to high.</b> Many chains and independents in each city; but demand grows 7% a year (Exhibit 1) "
                    "and occupancy is high (81% at Plazuela), which softens price wars.</li>"
                    "<li><b>Threat of entry: medium.</b> Central sites are scarce and expensive, and running a city hotel takes revenue "
                    "management and corporate sales skills (Orvalia's Valencia failure). Leases lower the capital barrier.</li>"
                    "<li><b>Substitutes: medium.</b> Tourist apartments for city breaks, increasingly restricted by city rules; video calls for "
                    "some business trips.</li>"
                    "<li><b>Buyer power: medium.</b> Companies negotiate corporate rates and events; individual guests compare prices on their "
                    "phone but book late and pay the daily rate.</li>"
                    "<li><b>Supplier power: high in two places.</b> Online agencies sell 55% of Plazuela's room nights at 18%, and landlords "
                    "hold the leases (six with change-of-control clauses).</li></ul>"
                    "<p class=\"reco\">Verdict: an <b>attractive</b> industry for a player with the right skills: it grows faster than resorts, "
                    "fills all year and is less exposed to the freeze on new beds. Part of its profit is captured by online agencies and "
                    "landlords, so the winner needs a direct channel and good leases.</p>"
                    "<h4>1.3 Does the environment justify leaving the coast?</h4><ul>"
                    "<li><b>Push</b>: frozen beds, water, heat and tourist taxes limit growth in the core; market growth of 2% on the mainland.</li>"
                    "<li><b>Pull</b>: urban hotels grow 7% a year and peak when resorts are empty (79% occupancy in winter against 48%).</li>"
                    "<li><b>Caution</b>: an attractive industry does not make Orvalia a good owner; the forces reward skills it lacks.</li></ul>"
                    "<p class=\"reco\">Yes: the environment justifies looking beyond the coast and the city is the logical place. It does not "
                    "justify any price or any route: Orvalia must enter in a way that brings the urban skills with it.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="Generic competitive strategy and VRIO of the two chains",
             stem="Taking into account how each chain competes in its market: <b>2.1</b> Identify the generic competitive strategy of "
                  "Orvalia and that of Plazuela and support each with evidence from the case (30%). <b>2.2</b> Using the most suitable model "
                  "from the course, analyse which resources and capabilities each chain would bring to the group and which of them give a "
                  "sustainable competitive advantage (45%). <b>2.3</b> Are the two advantages compatible inside one group, or is there a risk "
                  "of getting stuck in the middle? (25%).",
             answer="<h4>Structure</h4><p>The generic strategy of each chain with evidence; a VRIO table for the resources of both, with two "
                    "figures that measure their performance; a conclusion on whether they fit together.</p>"
                    "<h4>2.1 Generic strategies</h4><p>Porter's generic strategies combine the source of advantage (low cost or "
                    "differentiation) with the scope (broad or a segment).</p><ul>"
                    "<li><b>Orvalia: differentiation focused on leisure families and couples</b>, at a middle price (€132): beachfront "
                    "locations, a reliable all-inclusive formula, kids' clubs, reviews of 8.7 and a club with 1.2 million members. On Bowman's "
                    "clock, close to the hybrid route: good value for money, with the cost discipline of a chain that fills in summer.</li>"
                    "<li><b>Plazuela: differentiation focused on urban travellers</b>, business and city breaks: a lifestyle brand for under-40s "
                    "(52% of guests), central locations, a direct app and dynamic prices (€148). Bowman's differentiation route.</li></ul>"
                    "<p class=\"reco\">Both differentiate in a segment, but in different segments and with different weapons: Orvalia on place "
                    "and service, Plazuela on brand, data and price management.</p>"
                    "<h4>2.2 VRIO of the resources each chain brings</h4><p>VRIO asks of each resource whether it is valuable, rare, hard "
                    "to imitate and exploited by the organisation; only a yes to all four gives a sustained advantage.</p>" + WORK(
                        STEP("Revenue per available room (RevPAR)", "Average daily rate times occupancy over the year (Exhibit 1): what each "
                             "room earns on an average day, sold or not.",
                             f="RevPAR = average daily rate × occupancy",
                             calc=["Orvalia: 132 × 71% = 93.7 €", "Plazuela: 148 × 81% = 119.9 €"],
                             r="Each Plazuela room earns 28% more a day than an Orvalia room."),
                        STEP("EBITDA per room", "EBITDA over the number of rooms, in thousands of euros.",
                             calc=["Orvalia: 98,000 / 9,800 = 10.0 k€", "Plazuela: 38,000 / 3,100 = 12.3 k€"],
                             r="Plazuela turns its rooms into more profit, despite renting most of its hotels.")) + T([
                        ["Owned beachfront hotels (Orvalia)", "Yes", "Yes", "Yes (no plots left)", "Yes", "Sustained"],
                        ["All-inclusive operation, loyal staff (Orvalia)", "Yes", "Partly", "Partly", "Yes", "Temporary"],
                        ["Orvalia Club, 1.2 million members", "Yes", "Yes", "Partly", "No (no offer in winter)", "Unused"],
                        ["Revenue management and cloud systems (Plazuela)", "Yes", "Yes", "Yes (team and data)", "Yes", "Sustained while the team stays"],
                        ["Lifestyle brand and app, 40% direct (Plazuela)", "Yes", "Yes", "Partly", "Yes", "Temporary"],
                        ["Central city leases below market (Plazuela)", "Yes", "Yes", "Yes", "Yes, if landlords consent", "Sustained, at risk"],
                    ], ["Resource", "V", "R", "I", "O", "Advantage"]) +
                    "<p class=\"reco\">Orvalia's lasting advantage is its land; Plazuela's is its people and data. The second leaves the company "
                    "if the team leaves, which makes retention part of the price.</p>"
                    "<h4>2.3 Compatible or stuck in the middle?</h4><ul>"
                    "<li><b>Compatible</b> if each business keeps its own strategy and the group shares only what does not dilute it: Club, "
                    "purchasing, central services, event sales.</li>"
                    "<li><b>Stuck in the middle</b> if Orvalia imposes one model: resort pricing on city hotels (the Valencia mistake) or a "
                    "lifestyle brand on family resorts. The group would be neither the best family resort nor the best city hotel.</li></ul>"
                    "<p class=\"reco\">The advantages are compatible as a portfolio of two focused businesses, not as one merged chain. That "
                    "shapes the integration: preserve Plazuela, connect the customers.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="BCG matrix and industry life cycle",
             stem="Orvalia's board wants to see the group as a portfolio of businesses before deciding. With the data of Exhibit 1: "
                  "<b>3.1</b> Explain the purpose of the BCG growth-share matrix, what its axes measure and its four quadrants (25%). "
                  "<b>3.2</b> Place the mainland resorts, the Canary resorts and Plazuela in the matrix, and explain what each position "
                  "implies for the cash of the group (45%). <b>3.3</b> In which stage of the industry life cycle are beach resorts and urban "
                  "hotels, and how does it relate to your answer to 3.2? (30%).",
             answer="<h4>Structure</h4><p>The theory of the matrix, then the three businesses placed with their relative share and market "
                    "growth, the cash each one generates, and finally the life cycle as a check on the placement.</p>"
                    "<h4>3.1 The BCG matrix</h4><ul>"
                    "<li><b>Purpose</b>: decide where a group puts its money across its businesses, balancing those that generate cash with "
                    "those that need it.</li>"
                    "<li><b>Axes</b>: vertical, market growth a year; horizontal, relative market share (own share over the largest rival's), "
                    "with the cut at 1. The classic growth cut is 10%; in a mature sector it is set at the sector average, here the 4% "
                    "expected for hotels in Spain and Portugal.</li>"
                    "<li><b>Quadrants</b>: <b>stars</b> (high growth, high share: invest), <b>cash cows</b> (low growth, high share: harvest "
                    "cash), <b>question marks</b> (high growth, low share: invest selectively or exit), <b>dogs</b> (low growth, low share: "
                    "hold or divest).</li></ul>"
                    "<h4>3.2 The three businesses</h4>" + WORK(
                        STEP("Relative market share", "Own share over the share of the largest rival (Exhibit 1).",
                             f="relative share = own share ÷ largest rival's share",
                             calc=["Mainland resorts: 11 / 8 = 1.38", "Canary resorts: 4 / 10 = 0.40", "Plazuela: 5 / 9 = 0.56"]),
                        STEP("Cash after maintenance", "EBITDA minus the maintenance capex each business needs (€m a year).",
                             calc=["Mainland resorts: 62 − 15 = 47 €m", "Canary resorts: 36 − 10 = 26 €m", "Plazuela: 38 − 6 = 32 €m"],
                             r="The mainland resorts generate most of the cash, and would have to carry the acquisition.")) + T([
                        ["Mainland resorts", "1.38", "2%", "Cash cow", "Harvest: fund the group, keep quality, fill winter"],
                        ["Canary resorts", "0.40", "6%", "Question mark", "Invest selectively to gain share, or keep as is"],
                        ["Plazuela (urban)", "0.56", "7%", "Question mark", "Needs investment to lead; bought, not built"],
                    ], ["Business", "Relative share", "Growth", "Quadrant", "Implication"], num=(1, 2)) +
                    "<ul><li>Buying Plazuela adds a second question mark funded by the only cash cow. The €47m a year from the mainland must "
                    "pay for maintenance elsewhere, the Canary islands' growth and the interest on €350m of new debt.</li>"
                    "<li>The Canary resorts are already the group's all-year business; a board that wants winter profit should ask whether "
                    "growing there is cheaper than buying in the city.</li></ul>"
                    "<p class=\"reco\">The matrix supports a move into a growing market, but warns about cash: two question marks and one cow "
                    "is a thin portfolio. The deal only works at a price that does not starve the cow.</p>"
                    "<h4>3.3 The industry life cycle</h4><ul>"
                    "<li><b>Introduction or emerging</b>: low sales, high prices, few players. <b>Growth</b>: demand rises fast, rivals enter. "
                    "<b>Maturity</b>: growth slows, the product standardises, price competition and concentration. <b>Decline</b>: sales fall.</li>"
                    "<li><b>Beach resorts: maturity.</b> 2% growth, a standard all-inclusive product, intermediaries setting prices, "
                    "consolidation among chains (Lunamar bidding), no new supply allowed.</li>"
                    "<li><b>Urban hotels: late growth.</b> 7% growth, new lifestyle concepts, digital direct sales and dynamic prices still "
                    "separating winners from losers.</li></ul>"
                    "<p class=\"reco\">Consistent with 3.2: the cash cow sits in a mature industry and the question mark in a growing one. "
                    "Moving cash from maturity to growth is what the BCG recommends, provided Orvalia can turn Plazuela into a leader.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Ansoff and growth modes: acquisition, alliance or organic growth",
             stem="Taking into account Orvalia's growth options described in the case: <b>4.1</b> Using Ansoff's matrix and the course's "
                  "types of diversification, classify the move into urban hotels and explain its strategic logic (35%). <b>4.2</b> Compare "
                  "the three ways of entering the city (acquisition, alliance, organic growth) on control, speed, capital, risk and "
                  "reversibility, and calculate what each adds in EBITDA per euro of capital (40%). <b>4.3</b> Under which conditions would "
                  "each route be the right one for Orvalia? (25%).",
             answer="<h4>Structure</h4><p>Classify the move; compare the three routes in a table and with two figures; then the condition "
                    "that makes each route the best one.</p>"
                    "<h4>4.1 Ansoff and type of diversification</h4><p>Ansoff crosses products (existing or new) with markets (existing or "
                    "new): penetration, market development, product development, diversification.</p><ul>"
                    "<li><b>Market development with a new product</b>: new customers (business travellers, events, city breaks), new places "
                    "(eight cities, Portugal) and a different product, the urban hotel. It sits at the border of <b>related diversification</b>: "
                    "same industry, shared resources (Club, purchasing, brand, central services).</li>"
                    "<li><b>Horizontal growth</b> through external development, if Orvalia buys.</li>"
                    "<li><b>The logic</b>: counter-seasonality (79% winter occupancy against 48%), a Club with 40% of members in Plazuela's "
                    "cities, and urban skills Orvalia lacks.</li></ul>" + WORK(
                        STEP("Weight of Plazuela in the group", "Revenue of both chains (Exhibit 1).",
                             calc=["Group revenue: 410 + 165 = 575 €m", "Plazuela share: 165 / 575 = 28.7%"]),
                        STEP("EBITDA added per euro of capital", "EBITDA at full run rate over the capital each route needs (table in "
                             "section 3).",
                             f="return on capital = EBITDA added ÷ capital",
                             calc=["Acquisition: (38 + 16) / (530 + 20) = 9.8%", "Organic: 12 / 60 = 20.0%",
                                   "Alliance: 3.0 − 0.5 = 2.5 €m a year, no capital"]),
                        STEP("What organic growth really commits", "The fit-out is small, but the leases bind the company.",
                             calc=["Rent committed: 14 × 15 = 210 €m", "Capital plus rent: 60 + 210 = 270 €m"],
                             r="Organic growth looks twice as profitable per euro, but only from 2032 and with €210m of rent behind it.")) +
                    "<h4>4.2 Comparing the routes</h4>" + T([
                        ["Control", "Full", "Low", "Full"],
                        ["Speed", "2 years", "1 year", "5 to 6 years"],
                        ["Capital", "€550m", "None", "€60m plus €210m of rent"],
                        ["EBITDA at run rate", "€54m", "€2.5m", "€12m"],
                        ["Risk", "High: price, debt, integration", "Low", "Medium: no know-how, as in Valencia"],
                        ["Reversibility", "Low", "High", "Medium"],
                        ["Skills gained", "A whole urban team", "Little", "Must be hired"],
                    ], ["", "Acquisition", "Alliance", "Organic"]) +
                    "<p class=\"reco\">The acquisition is the only route that changes the group's size and calendar quickly, and the only one "
                    "that brings urban skills; it is also the most expensive per euro and the hardest to undo.</p>"
                    "<h4>4.3 When each route is right</h4><ul>"
                    "<li><b>Acquisition</b>: if the price is below standalone value plus the synergies Orvalia can deliver, if the landlords "
                    "consent and if the revenue team stays.</li>"
                    "<li><b>Alliance</b>: if the price runs away or Lunamar wins; it fills the Club's winter offer at almost no cost and lets "
                    "Orvalia learn.</li>"
                    "<li><b>Organic</b>: as the long-term route if the family will not take debt, starting with one or two pilot hotels run "
                    "by a hired urban team, never from Alicante.</li></ul>"
                    "<p class=\"reco\">Bid with discipline; if the price goes above the walk-away level, combine the alliance now with a slow "
                    "Orvalia City.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Synergies, acquisition premium and valuation multiple",
             stem="Taking into account the terms of the sale in Exhibit 2: <b>5.1</b> Explain where the value of an acquisition comes from "
                  "and classify the synergies the advisers expect (25%). <b>5.2</b> Calculate the acquisition premium, the present value of "
                  "the synergies net of integration costs and the EV/EBITDA multiple of the asking price, and conclude whether €530m is "
                  "justified (45%). <b>5.3</b> What is the most Orvalia should bid, and can it finance that price within its covenant? (30%).",
             answer="<h4>Structure</h4><p>The value rule of an acquisition; the synergies classified; the premium against the present value "
                    "of the synergies and the multiple against recent deals; the walk-away price and the covenant test.</p>"
                    "<h4>5.1 Where the value comes from</h4><p>A buyer creates value only if the present value of the synergies, net of "
                    "integration costs, exceeds the premium paid over the standalone value. Otherwise the gain goes to the seller.</p><ul>"
                    "<li><b>Cost synergies</b> (economies of scale and channel): purchasing 4.0, central services 3.5, online agency "
                    "commissions 2.5, total €10m. The most reliable: Orvalia controls them.</li>"
                    "<li><b>Revenue synergies</b> (cross-selling): Club city stays 2.5, winter events in resorts 2.0, incentive trips 1.5, "
                    "total €6m. Less reliable: they depend on customers.</li>"
                    "<li><b>Not in the numbers</b>: steadier cash across the year, revenue management skills, a younger brand.</li></ul>"
                    "<h4>5.2 Premium, synergies and multiple</h4>" + WORK(
                        STEP("Premium", "Asking price over standalone value.",
                             calc=["Premium: 530 − 430 = 100 €m", "Premium in %: 100 / 430 = 23.3%"]),
                        STEP("Value of synergies at full run rate", "After tax, as a perpetuity at 10%.",
                             calc=["After tax: 16 × (1 − 25%) = 12 €m a year", "Perpetuity: 12 / 10% = 120 €m"]),
                        STEP("Shortfall in the first year", "Half the cost synergies and no revenue synergies in year 1: 5 + 6 = 11 €m "
                             "missing, discounted one year.",
                             calc=["After tax: 11 × 0.75 = 8.25 €m", "Discounted: 8.25 / 1.1 = 7.5 €m"]),
                        STEP("Net present value of synergies", "Perpetuity minus the shortfall and the integration costs.",
                             calc=["NPV: 120 − 7.5 − 20 = 92.5 €m", "NPV minus premium: 92.5 − 100 = −7.5 €m"],
                             r="Even if every synergy arrives, the buyer pays €7.5m more than it gains."),
                        STEP("Multiples", "Enterprise value over EBITDA.",
                             calc=["Asking price: 530 / 38 = 13.9x", "Standalone value: 430 / 38 = 11.3x",
                                   "With all synergies: 530 / (38 + 16) = 9.8x"])) +
                    "<p class=\"reco\">€530m is not justified: 13.9x is above every recent deal (11.0x to 12.5x), and only a buyer that "
                    "counts all its synergies, and hands them to the seller, could pay it.</p>"
                    "<h4>5.3 Maximum bid and financing</h4>" + WORK(
                        STEP("Prudent synergies", "Revenue synergies cut by half, since they depend on customers.",
                             calc=["Run rate after tax: 13 × 0.75 = 9.75 €m", "Perpetuity: 9.75 / 10% = 97.5 €m",
                                   "First year shortfall: 8 × 0.75 / 1.1 = 5.45 €m", "NPV: 97.5 − 5.45 − 20 = 72.05 €m"]),
                        STEP("Walk-away price", "Standalone value plus prudent synergies.",
                             calc=["Maximum: 430 + 72 = 502 €m"]),
                        STEP("Covenant at the asking price", "Net debt after the deal over combined EBITDA; integration paid from cash.",
                             calc=["Net debt: 180 + 350 + 20 = 550 €m", "EBITDA: 98 + 38 = 136 €m", "Leverage: 550 / 136 = 4.04x"]),
                        STEP("Covenant at a bid of 480", "Same equity of 180, so new debt of 300.",
                             calc=["Net debt: 180 + 300 + 20 = 500 €m", "Leverage: 500 / 136 = 3.68x"],
                             r="At €530m the covenant breaks on day one; at €480m there is a margin, still thin.")) +
                    "<p class=\"reco\">Open at about €480m, walk away above €500m, and do not raise debt beyond €300m: any higher price "
                    "needs more family equity, not more bank debt.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="MIT CISR digital business models",
             stem="Taking into account how hotel rooms are sold in 2027: <b>6.1</b> Explain the MIT CISR framework of digital business "
                  "models and its four models (25%). <b>6.2</b> Place Orvalia and Plazuela in the framework with evidence from the case, and "
                  "calculate what each chain pays every year to online travel agencies (40%). <b>6.3</b> Propose how the combined group "
                  "should evolve in the framework and check whether the synergy on commissions in Exhibit 2 is realistic (35%).",
             answer="<h4>Structure</h4><p>The framework; each chain placed on both axes; the cost of the online agencies; a path for the "
                    "group with a figure that tests the synergy.</p>"
                    "<h4>6.1 The MIT CISR framework</h4><p>Two dimensions. <b>Knowledge of the end customer</b>: partial (someone else owns "
                    "the relationship) or complete. <b>Business design</b>: value chain (the firm controls its own chain) or ecosystem (it "
                    "orchestrates a network of partners). Four models:</p><ul>"
                    "<li><b>Supplier</b>: value chain, partial knowledge; sells through another firm's channel and competes on price.</li>"
                    "<li><b>Omnichannel</b>: value chain, complete knowledge; owns the customer relationship across every channel.</li>"
                    "<li><b>Modular producer</b>: ecosystem, partial knowledge; plug-and-play products inside others' platforms.</li>"
                    "<li><b>Ecosystem driver</b>: ecosystem, complete knowledge; owns the platform customers come to, such as the online "
                    "travel agencies.</li></ul>"
                    "<h4>6.2 Orvalia and Plazuela today</h4>" + WORK(
                        STEP("Commissions paid to online agencies", "Room revenue × share sold by online agencies × 18% commission "
                             "(Exhibit 1 and section 1).",
                             calc=["Orvalia: 335 × 40% × 18% = 24.1 €m", "Plazuela: 136 × 55% × 18% = 13.5 €m",
                                   "Together: 24.1 + 13.5 = 37.6 €m a year"],
                             r="A quarter of Orvalia's EBITDA goes to online agencies every year.")) +
                    "<ul><li><b>Orvalia: a Supplier</b>, moving slowly towards Omnichannel. 75% of room nights go through tour operators and "
                    "online agencies, which own the guest; it knows one guest in four before arrival; prices are fixed once a year; a 2009 "
                    "system. The Club (1.2 million members) is the asset that could make it Omnichannel.</li>"
                    "<li><b>Plazuela: between Supplier and Omnichannel.</b> 40% direct through its app, a cloud system and dynamic pricing "
                    "based on its own data; but 55% still sold through the agencies.</li></ul>"
                    "<p class=\"reco\">Neither chain is an ecosystem driver, and neither should try: that place belongs to the agencies. The "
                    "realistic goal is Omnichannel.</p>"
                    "<h4>6.3 The path for the group</h4>" + WORK(
                        STEP("Saving per point moved to direct", "Each point of combined room revenue moved from agencies (18%) to direct "
                             "(7%) saves 11 points of cost.",
                             calc=["Room revenue: 335 + 136 = 471 €m", "One point: 471 × 1% × 11% = 0.52 €m"]),
                        STEP("Shift the synergy needs", "Synergy of Exhibit 2 over the saving per point.",
                             calc=["Points needed: 2.5 / 0.52 = 4.8"],
                             r="About 5 points of room revenue must move from agencies to direct: realistic, since Plazuela already sells "
                               "40% direct.")) +
                    "<ol><li><b>One customer identity</b>: one Club for both chains, with points earned in a resort spent in a city.</li>"
                    "<li><b>Plazuela's platform for the group</b>: its cloud system and pricing algorithm move to the resorts, not the reverse.</li>"
                    "<li><b>Data on every guest</b>: target to know 60% of guests before arrival by 2030.</li>"
                    "<li><b>Agencies as a channel, not the owner</b>: keep them for new customers and fill winter through the Club.</li></ol>"
                    "<p class=\"reco\">Move the group from Supplier to Omnichannel using Plazuela's technology and Orvalia's Club; the "
                    "commission synergy is credible, and the shift to direct sales could be worth more than €2.5m.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="McKinsey 7S and leadership of the integration",
             stem="If Orvalia wins the auction, the value of the deal will depend on the integration: <b>7.1</b> Identify the most suitable "
                  "model from the course to compare the two organisations, explain it and apply it to Orvalia and Plazuela (45%). <b>7.2</b> "
                  "Which elements would you integrate and which would you preserve, and who should lead the integration? (35%). <b>7.3</b> "
                  "Identify the stakeholders whose support the deal needs and how you would manage each (20%).",
             answer="<h4>Structure</h4><p>The 7S model with the two organisations side by side; what to integrate and what to preserve, and "
                    "the leadership; a short stakeholder map.</p>"
                    "<h4>7.1 McKinsey's 7S</h4><p>Seven elements that must fit for a strategy to work: three hard (strategy, structure, "
                    "systems) and four soft (shared values, style, staff, skills), with shared values at the centre. In an acquisition it "
                    "shows where two organisations clash.</p>" + T([
                        ["Strategy", "Leisure, seasonal, sold a year ahead", "Urban, all year, sold at the last minute", "High"],
                        ["Structure", "Centralised in Alicante; family committee approves above €200,000", "Lean head office; autonomous general managers", "High"],
                        ["Systems", "2009 system, prices fixed in October", "Cloud system, prices changed hundreds of times a day", "Very high"],
                        ["Shared values", "Family, hospitality, loyalty", "Performance, data, youth", "Medium"],
                        ["Style", "Paternalist, founder's family present", "Results-driven, 30% variable pay", "High"],
                        ["Staff", "4,600, average age 42, turnover 9%", "1,750, average age 31, turnover 24%", "Medium"],
                        ["Skills", "All-inclusive operations, tour operators", "Revenue management, corporate and event sales", "Complementary"],
                    ], ["S", "Orvalia", "Plazuela", "Clash"]) +
                    "<p class=\"reco\">The two organisations differ in six of seven elements. The weakest link is systems and style: if "
                    "Alicante imposes its system and its approvals, the skills that justify the price leave.</p>"
                    "<h4>7.2 Integrate, preserve and lead</h4><ul>"
                    "<li><b>Integrate</b> (where the synergies are): purchasing, central services (finance, legal, insurance), the Club and "
                    "customer data, corporate and event sales across both chains.</li>"
                    "<li><b>Preserve</b> (where the value is): Plazuela's brand, pricing team, cloud system, general managers' autonomy and "
                    "variable pay. Better still, adopt its system and pricing for the resorts.</li>"
                    "<li><b>Leadership</b>: an integration office led by Nuria Sempere, who owns the synergy targets, with Andrés Villalba "
                    "running Plazuela and joining the group's management committee. The chairman's role is to protect Plazuela from Alicante's "
                    "habits, with a change-management plan that tells both workforces what will not change.</li>"
                    "<li><b>Retention</b>: extend the 18-month bonuses to the twelve revenue analysts, tied to staying and to results.</li></ul>"
                    "<h4>7.3 Stakeholders</h4>" + T([
                        ["Landlords of six hotels", "High power, high interest", "Negotiate consent before signing; accept a moderate rent rise"],
                        ["Plazuela's team", "High power over value", "Retention plan, autonomy in writing"],
                        ["Orvalia's staff", "High interest", "Winter work in reopened resorts; no layoffs from the deal"],
                        ["Family shareholders", "High power", "A debt limit they approve; a dated plan"],
                        ["Banks", "Covenant holders", "Leverage below 4.0x from day one"],
                        ["Municipalities and residents", "Licences, reputation", "Water and local-employment commitments"],
                    ], ["Stakeholder", "Power and interest", "How to manage"]) +
                    "<p class=\"reco\">Manage closely those who can stop the deal (landlords, family, banks) and keep those who create its "
                    "value (Plazuela's team).</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030",
             stem="Based on the situation described in the case and everything learned in the course: <b>8.1</b> What is your final "
                  "recommendation to Nuria Sempere for the board meeting of 20 January 2027? Make a qualitative and quantitative proposal "
                  "for Orvalia's strategic plan for 2027–2030 (80%). <b>8.2</b> Identify the main risks of your plan and the indicators the "
                  "board should follow every quarter (20%).",
             answer="<h4>Structure</h4><p>The recommendation in one sentence; the diagnosis behind it; the plan on four axes; the numbers "
                    "with their assumptions; targets as a scorecard. Then the risks with their indicators.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Bid for Plazuela with discipline: open at €480m, walk away above €500m, "
                    "finance it with no more than €300m of new debt, and integrate only customers, purchasing and central services. If the "
                    "price goes higher, sign the alliance with Ciudadela and open Orvalia City slowly.</p>"
                    "<p><b>Diagnosis</b>: a cash cow on a mature, regulated coast; winter is the problem (48% occupancy, 31% of EBITDA outside "
                    "summer); the city grows 7% a year and fills in winter; Plazuela brings the skills Orvalia lacks, but at €530m the seller "
                    "keeps all the synergies and the covenant breaks.</p>"
                    "<p><b>The plan, on four axes</b>:</p><ol>"
                    "<li><b>Portfolio</b>: two focused businesses, resorts and city, under one group and one Club.</li>"
                    "<li><b>Calendar</b>: reopen three mainland resorts in winter for events and incentive trips sold by Plazuela's sales "
                    "team; winter work for seasonal staff.</li>"
                    "<li><b>Digital</b>: Plazuela's system and pricing in every hotel; direct sales from 25% to 35% at Orvalia.</li>"
                    "<li><b>Sustainability</b>: water use per guest night from 420 to 340 litres, to protect licences and costs.</li></ol>"
                    "<h4>The numbers</h4>" + WORK(
                        STEP("EBITDA in 2030", "Orvalia grows about 3% a year (×1.09 in three years), Plazuela about 5% (×1.16), plus "
                             "cost synergies and half the revenue synergies.",
                             calc=["Orvalia: 98 × 1.09 = 106.8 €m", "Plazuela: 38 × 1.16 = 44.1 €m",
                                   "Synergies: 10 + 3 = 13 €m", "Group: 106.8 + 44.1 + 13 = 163.9 €m"]),
                        STEP("Revenue in 2030", "Same growth for revenue, before revenue synergies.",
                             calc=["Group: 410 × 1.09 + 165 × 1.16 = 638.3 €m"]),
                        STEP("Debt", "Bid of 480: new debt 300, integration 20 from cash; about €35m a year left after maintenance, interest "
                             "and dividends goes to repay debt for four years.",
                             calc=["Closing: 180 + 300 + 20 = 500 €m", "Leverage at closing: 500 / 136 = 3.68x",
                                   "Net debt 2030: 500 − 35 × 4 = 360 €m", "Leverage 2030: 360 / 163.9 = 2.2x"],
                             r="Leverage falls from 3.7x to 2.2x, back inside a comfortable range by 2030.")) +
                    T([
                        ["Financial", "Grow and deleverage", "EBITDA €136m to €164m; leverage 3.7x to 2.2x"],
                        ["Customers", "Fill the year", "EBITDA outside July and August 31% to 45%; Club members 1.2m to 1.6m"],
                        ["Processes", "Sell directly", "Direct share at Orvalia 25% to 35%; mainland winter occupancy 48% to 58%"],
                        ["Learning", "Keep and spread urban skills", "Plazuela key staff retained 90%; seasonal staff returning 78% to 90%"],
                    ], ["Perspective", "Objective", "Indicator and target 2030"]) +
                    "<h4>8.2 Risks and indicators</h4>" + T([
                        ["Overpaying in the auction", "Price above €500m", "Walk away; switch to the alliance"],
                        ["Covenant breach", "Leverage each quarter", "Above 3.8x: stop dividends and capex beyond maintenance"],
                        ["Loss of the urban team", "Departures of revenue analysts and managers", "Retention 90% at 18 months"],
                        ["Landlords refuse consent", "Consents signed before closing", "Six of six, or a lower price"],
                        ["Synergies late", "Synergies delivered against plan", "€5m in 2027, €13m in 2028"],
                        ["Winter plan fails", "Winter occupancy of reopened resorts", "At least 55% by winter 2028"],
                    ], ["Risk", "Indicator", "Target or trigger"]) +
                    "<p class=\"reco\">Five indicators every quarter: leverage, synergies delivered, retention of Plazuela's key staff, winter "
                    "occupancy and direct share. If two of them miss for two quarters, the board reviews the plan.</p>"),
    ],
)

CASES = [N09]
