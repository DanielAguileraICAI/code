"""New exam-style case qz-n02, Nordvía Bikes: a Basque e-bike maker that must go abroad. The statement follows the format of the
course case (Termoibérica) and the eight questions follow last year's final exam (Veritas). Company, people and figures are fictitious."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

NORDVIA = dict(
    id="qz-n02", kind="new", order=2,
    title="Nordvía Bikes: from Vitoria to Europe",
    toc="Nordvía Bikes",
    top=[9, 3, 4, 8, 10],
    meta="International strategy, the whole course, 10 points, about 3 hours",
    card=dict(sector="E-bikes", type="International strategy",
              brief="A Basque e-bike maker with its own batteries sees its home market stall and its margin fall, after a pilot in France "
                    "went wrong. The board wants 35% of revenue from abroad by 2030.",
              ask="Which markets, in what order and with which entry mode, and how should Nordvía execute the plan?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Nordvía Bikes case, fictitious teaching case",
             title="Nordvía Bikes: from Vitoria to Europe", sub="Case on international strategy and growth"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Nordvía Bikes: from Vitoria to Europe</h4>",
        "<p>Nordvía Bikes S.L. designs and assembles electric bicycles in Vitoria-Gasteiz (Álava). It was founded in 2013 by Josu Arana, an "
        "electronics engineer who had spent twelve years designing battery systems for a Basque car-parts supplier. His bet was simple: the weak "
        "point of an electric bicycle was not the frame or the motor but the battery, which lost range after two or three winters and which most "
        "brands bought ready-made in Asia. In 2026 Nordvía sold 64,000 bikes for €96 million "
        "with 280 employees and held around 19% of the Spanish e-bike market. Since 2022 it has been run by Ane Garmendia, an industrial engineer "
        "who spent nine years as a strategy consultant, two of them in Lyon, before joining as chief executive.</p>",
        "<p>Nordvía's advantage has three parts. The first is the battery: the company designs its own battery packs and battery-management "
        "software, buys the cells from two Korean manufacturers and assembles the packs in Vitoria. Its packs keep 80% of their capacity after "
        "1,000 charges, against 600 to 700 for the market average, and since 2020 Nordvía has offered a <b>five-year battery warranty</b> when "
        "two years is the industry norm. The second is the dealer network: 420 independent bike shops in Spain and Portugal sell 85% of its bikes, "
        "earn a margin of about 40% on a retail price of around €2,500, and are trained twice a year in Vitoria to diagnose and repair the "
        "battery. A repair under warranty takes four working days on average. The third is Nordvía Connect, an app launched in 2021 that reads the "
        "battery and shows range, battery health and the position of the bike if it is stolen. Frames come from two Taiwanese makers and motors "
        "from a German supplier; the Vitoria plant, with capacity for 90,000 bikes a year, assembles everything.</p>",
        "<p>The range has three families (Exhibit 1). Urban bikes, the original product, are almost two thirds of the units; trekking bikes for "
        "long rides were added in 2018 and cargo bikes for families and couriers in 2022. Battery service and spare parts, sold through the "
        "dealers to the 240,000 Nordvía bikes on the road, add another €2 million a year.</p>",
        "<p>The Arana family holds 60% of the shares. Ekialde Capital, a regional investment fund, bought the other 40% in 2021 to finance the "
        "battery line, and its investment period ends in 2031. The board has five members: Josu Arana as chairman, his sister Miren, Ane "
        "Garmendia and two directors appointed by the fund, among them Íñigo Lasa.</p>",
        "<h4>2. A home market that stopped growing</h4>",
        "<p>The pandemic doubled the Spanish e-bike market between 2019 and 2022. Then it stalled. In 2023 and 2024 dealers were left with too "
        "much stock and discounted heavily to clear it; Asian brands began to sell online, direct to the consumer, at prices about 30% below "
        "Nordvía's; and the regional purchase subsidies were cut back or ended. "
        "The Spanish market settled at about 300,000 bikes a year, and the industry association expects it to grow at only 2% a year until 2030. "
        "Urban bikes, Nordvía's core, are shrinking slightly; the only segment still growing fast is cargo, at 12% a year, led by Dutch and "
        "German brands.</p>",
        "<p>The industry also became harder to make money in. The three largest brands, Nordvía among them, hold 38% of the Spanish market; the "
        "rest is shared by more than sixty brands. A typical dealer "
        "carries six to eight brands and pushes whichever offers the best margin that season. On the supply side, two German manufacturers make "
        "most of the mid-mounted motors sold in Europe, and in 2023 both raised their prices by 12%. Cells are bought on global markets and their "
        "price follows the car industry. Buyers compare prices online, and many consider a conventional bike, an electric scooter or the "
        "city's public bikes before they spend €2,500.</p>",
        "<p>Nordvía held its share, but paid for it. Its average revenue per bike stayed at €1,500 while costs rose, its operating margin fell "
        "from 9.0% in 2024 to 5.2% in 2026, and the 2026 plan of 78,000 bikes was missed by 18% (Exhibit 1). The plant ran at 71% of capacity. "
        "“We are not losing customers to anyone in particular,” Ane Garmendia told the board in October 2026. “We are losing margin to "
        "everyone.”</p>",
        "<p><b>Regulation.</b> From February 2027 the EU battery regulation requires every e-bike battery sold in the Union to carry a digital "
        "battery passport with its origin, composition and state of health, and makes producers responsible for collecting and recycling the "
        "batteries they put on the market. About 18,000 Nordvía packs will reach the end of their life each year from 2028, and the company has "
        "no recycling partner yet. The head of engineering, Gorka Etxebarria, has proposed refurbishing used packs with new cells in Vitoria and "
        "selling them at €350, against €650 for a new pack; Nordvía Connect already knows the health of every connected battery.</p>",
        "<p><b>Nordvía Care.</b> In February 2026 Nordvía launched a pilot in the Basque Country: for €12 a month, a subscriber gets battery "
        "monitoring, theft insurance, an annual service at the dealer and a replacement battery at half price once the warranty ends. After nine "
        "months 1,800 riders had signed up, out of about 9,000 active Connect users in the region (Exhibit 2). Across Spain and Portugal, 52,000 "
        "riders use the app regularly. The dealers are divided: some like the extra visits to their workshops, others suspect that Nordvía wants "
        "to sell directly to their customers.</p>",
        "<p>In June 2026 the board approved a new target: <b>35% of revenue from outside Spain and Portugal by 2030</b>, against 3% in 2026. "
        "Josu Arana summed it up in one sentence: “Either we grow abroad, or in ten years we will be somebody else's battery supplier.”</p>",
        "<h4>3. A pilot that went wrong, and three markets on the table</h4>",
        "<p>Nordvía had already tried. In March 2025, without a formal plan, the sales director, Koldo Urrutia, began selling in south-west "
        "France: two Spanish sales representatives travelling from Vitoria signed up 38 dealers between Bayonne and Bordeaux. In 2026 France bought 1,900 bikes, about €2.9 million, the whole of the 3% that Nordvía earns "
        "abroad. When the CEO reviewed the pilot in November 2026, she found that the problems had little to do with the product.</p>",
        "<p><b>Structure.</b> Nobody owned the pilot. Koldo Urrutia ran it in the time left over from Spain and Portugal, and the two "
        "representatives reported to him. Decisions on prices, stock and service were taken in Vitoria at the weekly Spanish sales meeting, where "
        "France was the last item on the agenda.</p>",
        "<p><b>Systems.</b> The representatives were paid on units sold, like their Spanish colleagues, and gave discounts of up to 15% to sign "
        "dealers. There was no French stock of batteries: every warranty battery travelled to Vitoria by courier and back, and a repair took 19 "
        "working days in France against four in Spain. The app and the manuals were in Spanish and English only. The monthly report showed units "
        "and revenue; nobody measured repair times or dealer satisfaction outside Spain.</p>",
        "<p><b>Staff and skills.</b> The French dealers were invited to the training sessions in Vitoria, held in Spanish; four came. Nobody in "
        "the management team apart from the CEO has worked abroad, only she and one engineer speak French, and nobody speaks German. By the end "
        "of 2026, 11 of the 38 French dealers had stopped ordering.</p>",
        "<p><b>Style and shared values.</b> Nordvía is a company of engineers who trust what they can measure and decide in Vitoria. With Spanish "
        "dealers it works because the relationship is personal and the plant is a few hours away by van. “For us Nordvía was a name on a "
        "delivery note,” a dealer from Pau told the CEO.</p>",
        "<p>The strategy team, led by the chief financial officer, Leire Zubiaurre, shortlisted three countries for a proper plan.</p>",
        "<p><b>France.</b> The closest large market: 750,000 e-bikes a year, growing at 8%, with cities investing heavily in cycle lanes and "
        "French dealers working much like Spanish ones. Two ways in are on the table. Cyclodis, an exclusive national distributor based in Lyon "
        "that already carries eleven brands, would take over the pilot dealers and asks for a 25% margin plus a demonstration fleet paid by "
        "Nordvía. Alternatively, Nordvía could open its own sales subsidiary in Lyon with a service centre and a stock of batteries, and sign up "
        "dealers one by one (Exhibit 2).</p>",
        "<p><b>Germany.</b> The largest e-bike market in Europe, 2 million units a year, and the most demanding: buyers ride long distances, "
        "trekking and cargo bikes dominate, dealers are professional and loyal to a few strong German brands, and service standards are high. "
        "Klaus Hainbach, the 67-year-old owner of Hainbach Rad, a family brand of trekking and cargo e-bikes from Kassel, has offered to sell 100% "
        "of the company for €14 million because he has no successor. Hainbach sells 7,300 bikes a year through 160 dealers, with €22 million of "
        "sales, an EBITDA of €1.4 million, 60 employees and an assembly plant for 12,000 bikes. It buys its batteries from a German supplier.</p>",
        "<p><b>Mexico.</b> The founder's favourite: the same language, a growing middle class in Monterrey and Guadalajara, and a market growing "
        "at 15% a year from a small base. But e-bikes sell at about half the European price, cycle lanes are scarce, theft is a major worry, "
        "finished e-bikes imported from the EU pay a 20% duty (5% on parts) and the product needs its own certification. Grupo Ferraz, a "
        "Monterrey assembler of motorbikes, proposes a licence: it would assemble and sell Nordvía bikes, pay a 6% royalty on its sales and get "
        "access to the battery software. Ferraz expects to sell 8,000 bikes in its third year at €1,100 each to its dealers.</p>",
        T([
            ["E-bike market (thousand units a year)", "300", "750", "2,000", "120"],
            ["Expected market growth 2026–2030 (% a year)", "2%", "8%", "3%", "15%"],
            ["Average retail price of an e-bike (€)", "2,400", "2,600", "3,000", "1,300"],
            ["GDP per head (€ thousand)", "32", "41", "50", "12"],
            ["Share of the three largest brands", "38%", "35%", "45%", "30%"],
            ["Main type of e-bike sold", "Urban", "Urban", "Trekking and cargo", "Urban, entry price"],
            ["Language", "Spanish", "French", "German", "Spanish"],
            ["Distance from Vitoria", "–", "900 km, 2 days by truck", "1,700 km, 3 days by truck", "9,300 km, 5 weeks by sea"],
            ["Duty on finished e-bikes from Spain", "–", "0% (EU)", "0% (EU)", "20% (parts 5%)"],
            ["Product rules", "EU standard", "EU standard", "EU standard, demanding service norms", "Own certification, 4 to 6 months"],
            ["Nordvía brand awareness", "41%", "4%", "1%", "2%"],
        ], ["", "Spain (home)", "France", "Germany", "Mexico"], num=(1, 2, 3, 4)),
        "<p>Nordvía has €9 million in cash, and its bank, which has financed the company since 2013, would lend up to €15 million more against "
        "the Vitoria plant.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board meets in Vitoria on 20 January 2027. Josu Arana wants to start with Mexico: “They speak our language and the market grows "
        "at 15%. Europe is full of brands.” Íñigo Lasa, for the fund, prefers to buy Hainbach and “get Germany in one move”, with the fund's exit "
        "in 2031 in mind. Leire Zubiaurre warns that the company has €9 million in cash and a 5% margin. Koldo Urrutia says that Nordvía “knows "
        "dealers, but only Spanish ones”, and Gorka Etxebarria refuses to hand the battery software to a motorbike assembler. Ane Garmendia has to "
        "bring a proposal in four parts:</p>",
        "<ol><li>A diagnosis: how attractive the Iberian market still is, what Nordvía's advantage really rests on, and what part of it can "
        "travel.</li>"
        "<li>A choice of markets, an order of entry and an entry mode for each, with the numbers that support them.</li>"
        "<li>A plan to execute it: who leads the international business, with what organisation and people, and what role Nordvía Connect, "
        "Nordvía Care and the battery regulation play.</li>"
        "<li>The target for 2030 and the indicators with which the board will follow the plan quarter by quarter.</li></ol>",
        "<p>The 35% target was set before anyone had done the arithmetic. Ane wants to come with a number the board can believe, and she knows "
        "that the French pilot will be the first thing the fund's directors bring up.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Nordvía in figures, 2024 to 2026, and its range in 2026",
             html=T([
                 ["Bikes sold (thousand)", "70", "66", "78", "64"],
                 ["Revenue (€m)", "101.5", "97.0", "117.0", "96.0"],
                 ["Average revenue per bike (€)", "1,450", "1,470", "1,500", "1,500"],
                 ["Operating margin (EBIT)", "9.0%", "6.5%", "10.0%", "5.2%"],
                 ["Plant capacity used (of 90,000 bikes)", "78%", "73%", "87%", "71%"],
                 ["Revenue from outside Spain and Portugal", "2%", "3%", "4%", "3%"],
             ], ["", "2024", "2025", "2026 plan", "2026 actual"], num=(1, 2, 3, 4)) +
             "<p><b>The range in 2026 (Spain and Portugal)</b></p>" +
             T([
                 ["Urban", "42,000", "56.7", "−2%", "25%", "15%"],
                 ["Trekking", "15,000", "24.0", "2%", "15%", "22%"],
                 ["Cargo", "7,000", "13.3", "12%", "10%", "20%"],
                 ["Battery service and parts", "–", "2.0", "12%", "–", "–"],
                 ["Total", "64,000", "96.0", "2% (whole market)", "19%", ""],
             ], ["Family", "Bikes", "Revenue (€m)", "Segment growth 2026–2030 (% a year)", "Nordvía share of the segment",
                 "Share of the largest rival"], num=(1, 2, 3, 4, 5))),
        dict(title="Exhibit 2. The options in numbers",
             html="<p><b>France: cash flows to Nordvía (€m) and bikes sold, by year (year 0 is the start of 2027, year 1 is 2027)</b></p>" +
             T([
                 ["Exclusive distributor: cash flow", "−0.2", "0.4", "0.6", "0.7", "0.8", "0.8"],
                 ["Exclusive distributor: bikes sold", "–", "3,000", "4,000", "5,000", "5,500", "6,000"],
                 ["Own sales subsidiary: cash flow", "−2.0", "−0.4", "0.6", "1.4", "2.0", "2.4"],
                 ["Own sales subsidiary: bikes sold", "–", "2,500", "4,500", "6,500", "9,000", "11,000"],
                 ["Discount factor at 10%", "1.000", "0.909", "0.826", "0.751", "0.683", "0.621"],
             ], ["Year", "0", "1", "2", "3", "4", "5"], num=(1, 2, 3, 4, 5, 6)) +
             "<p><b>Germany and Mexico</b></p>" +
             T([
                 ["Hainbach Rad: price asked for 100%", "€14m"],
                 ["Hainbach Rad: sales, EBITDA, bikes", "€22m, €1.4m, 7,300 bikes"],
                 ["Hainbach Rad: dealers, staff, plant capacity", "160 dealers, 60 employees, 12,000 bikes"],
                 ["Recent deals in the European bicycle industry", "6 to 8 times EBITDA"],
                 ["Grupo Ferraz licence: royalty", "6% of Ferraz's sales of Nordvía bikes"],
                 ["Grupo Ferraz: expected sales in year 3", "8,000 bikes at €1,100 to its dealers"],
             ], ["Item", "Figure"]) +
             "<p><b>Nordvía Care pilot, Basque Country, February to October 2026</b></p>" +
             T([
                 ["Subscribers after nine months", "1,800"],
                 ["Active Connect users in the region", "9,000"],
                 ["Monthly fee per subscriber", "€12"],
                 ["Monthly cost to serve per subscriber (insurance, service, platform)", "€7"],
                 ["Cost of acquiring one subscriber (marketing and dealer incentive)", "€40"],
                 ["Subscribers who cancel each month", "2.5%"],
             ], ["Item", "Figure"])),
        dict(title="Exhibit 3. Voices of the organisation (interviews by the CEO, December 2026)",
             html=T([
                 ["Íñigo Lasa, director appointed by Ekialde Capital", "Hainbach gives us 160 German dealers tomorrow. Building that ourselves "
                  "takes ten years, and we do not have ten years."],
                 ["Gorka Etxebarria, head of engineering", "Our battery software is the crown jewel. I do not want it in a motorbike workshop in "
                  "Monterrey. And the regulation is coming whether we like it or not."],
                 ["Koldo Urrutia, sales director", "We know how to win a Spanish dealer. I do not know how to win a German one, and they do not "
                  "forgive a bike that spends three weeks in the workshop."],
                 ["Klaus Hainbach, owner of Hainbach Rad", "My dealers are loyal to me and to Hainbach. They have never heard of Nordvía. I "
                  "would stay two years to hand over, not more."],
             ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Nordvía operates in Spain and Portugal, in 2027: <b>1.1</b> To "
                  "evaluate the competitive situation of the Iberian e-bike industry, identify the most suitable model learned in the course, "
                  "explain it and apply it, concluding on the attractiveness of the industry for a company like Nordvía (35%). <b>1.2</b> "
                  "Identify the competitive strategy that Nordvía has followed since 2013 and support it with evidence and figures from the case "
                  "(30%). <b>1.3</b> Define which entry barriers protect Nordvía's position at home and which of them it can take abroad (35%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 35/30/35: Porter's five forces with a verdict; the generic strategy with "
                    "evidence and the price gap it must defend; the barriers, split into those that stay in Iberia and those that travel.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profitability an industry allows: "
                    "rivalry, threat of entry, substitutes, and the bargaining power of buyers and of suppliers. The stronger they are, the less "
                    "profit is left. Industry: <b>e-bikes sold in Spain and Portugal</b>, about 300,000 units a year growing at 2%.</p>" + WORK(
                        STEP("Profit lost", "Operating profit is the margin times revenue (Exhibit 1).",
                             f="operating profit = operating margin × revenue",
                             calc=["2024: 0.090 × 101.5 = 9.1 €m",
                                   "2026: 0.052 × 96 = 5.0 €m",
                                   "change: 5.0 / 9.1 − 1 = −45%"],
                             r="Nearly half the operating profit disappeared in two years with the same share."),
                        STEP("The online price", "Asian brands sell online about 30% below Nordvía's retail price of €2,500.",
                             calc=["online price: 2,500 × 0.70 = 1,750 €",
                                   "Nordvía premium: 2,500 / 1,750 − 1 = 43%"])) +
                    "<ul><li><b>Rivalry: high.</b> Over sixty brands, the top three only 38%, a market growing 2% a year, stock clearances "
                    "and discounts since 2023.</li>"
                    "<li><b>Threat of entry: high.</b> Asian brands enter online, direct to the consumer, with no dealer network, 30% cheaper.</li>"
                    "<li><b>Substitutes: medium.</b> Conventional bikes, electric scooters and public bike-sharing schemes, which buyers now "
                    "compare before spending €2,500.</li>"
                    "<li><b>Buyer power: high.</b> Dealers carry six to eight brands and push the best margin; consumers compare prices online.</li>"
                    "<li><b>Supplier power: high for motors</b> (two German makers, +12% in 2023), medium for cells (global prices), low for "
                    "frames (several Taiwanese makers).</li></ul>"
                    "<p class=\"reco\">Verdict: a <b>mature, unattractive</b> industry. Every force is medium or high, and the result is visible "
                    "in Nordvía's own accounts: profit down 45% with the share intact. Growth has to come from elsewhere.</p>"
                    "<h4>1.2 Strategy: differentiation</h4><p>Nordvía follows a <b>broad differentiation</b> strategy (Bowman's route 4): a "
                    "better product at a premium price, sold across urban, trekking and cargo.</p><ul>"
                    "<li><b>Unique product</b>: own packs that keep 80% capacity after 1,000 charges against 600 to 700.</li>"
                    "<li><b>Unique promise</b>: a five-year battery warranty against the usual two, backed by 420 trained dealers and repairs "
                    "in four days.</li>"
                    "<li><b>Premium price</b>: €2,500 at retail against €1,750 online, a premium of 43%.</li>"
                    "<li><b>Service layer</b>: the Connect app with battery health and theft tracking.</li></ul>"
                    "<p>The risk: revenue per bike is stuck at €1,500 while costs rise, so the premium is no longer paid in full. If Nordvía "
                    "discounts, it drifts to the middle of Bowman's clock, where nobody pays for the difference.</p>"
                    "<h4>1.3 Entry barriers</h4>" + T([
                        ["420 trained dealers, repairs in four days", "High at home", "No: must be rebuilt (France pilot: 19 days)"],
                        ["Battery design and software", "High", "Yes: same product everywhere"],
                        ["Five-year warranty", "High, if service exists", "Only with local service and stock"],
                        ["Brand awareness 41% in Spain", "Medium", "No: 4% France, 1% Germany, 2% Mexico"],
                        ["Installed base of 240,000 bikes and Connect data", "Medium, growing", "Partly: the app travels, the base does not"],
                    ], ["Barrier", "Strength in Iberia", "Does it travel?"]) +
                    "<p class=\"reco\">The technology travels; the dealer network, the brand and the service do not. Abroad Nordvía will be a "
                    "newcomer facing the same barriers it enjoys at home, so its entry mode must buy or build service and dealers quickly.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="VRIO and value chain: what Nordvía can take abroad",
             stem="Taking into account Nordvía's resources and the way it creates value: <b>2.1</b> Describe Nordvía's value chain and identify "
                  "the activities in which it creates most value (30%). <b>2.2</b> Apply the VRIO model to its main resources and capabilities and "
                  "conclude which of them give it a sustainable competitive advantage (40%). <b>2.3</b> Explain which of those advantages can "
                  "travel to France, Germany and Mexico and which must be rebuilt in each country, using the French pilot as evidence (30%).",
             answer="<h4>Structure</h4><p>The value chain activity by activity, then a VRIO grid with a verdict per resource, then what travels, "
                    "with the pilot's figures.</p>"
                    "<h4>2.1 Value chain</h4><p>Porter's value chain splits the firm into primary activities (inbound logistics, operations, "
                    "outbound logistics, marketing and sales, service) and support activities (infrastructure, people, technology, purchasing). "
                    "Margin comes from the activities done better or cheaper than rivals.</p><ul>"
                    "<li><b>Technology development</b>: battery packs and battery-management software designed in house. <b>Most value.</b></li>"
                    "<li><b>Purchasing</b>: Korean cells, Taiwanese frames, German motors; no advantage, and weak against the motor makers.</li>"
                    "<li><b>Operations</b>: pack and bike assembly in Vitoria, capacity 90,000, 71% used.</li>"
                    "<li><b>Marketing and sales</b>: 420 dealers (85% of bikes) and the website (15%).</li>"
                    "<li><b>Service</b>: five-year warranty, dealer training twice a year, repairs in four days, Connect. <b>Most value</b>, "
                    "together with the battery: it is what lets Nordvía charge 43% more than online brands.</li></ul>"
                    "<h4>2.2 VRIO</h4><p>A resource gives a sustainable advantage only if it is Valuable, Rare, hard to Imitate and the firm is "
                    "Organised to exploit it.</p>" + T([
                        ["Battery design and software", "Yes", "Yes", "Yes: twelve years of know-how", "Yes", "Sustainable advantage"],
                        ["Five-year warranty", "Yes", "Yes", "The promise can be copied, the cost of backing it cannot", "Yes in Iberia", "Sustainable while the battery is better"],
                        ["Trained dealer network", "Yes", "Yes", "Hard: years of relationships", "Yes in Iberia, no abroad", "Sustainable at home"],
                        ["Vitoria plant", "Yes", "No", "No", "Yes", "Competitive parity"],
                        ["Connect data on 52,000 riders", "Yes", "Yes", "Hard", "No: barely used", "Unused advantage"],
                    ], ["Resource", "V", "R", "I", "O", "Result"]) +
                    "<p class=\"reco\">The sustainable advantage is the <b>combination</b> of a better battery and a service network that "
                    "backs the warranty. Either alone can be matched: a rival can promise five years, but cannot honour it without both.</p>"
                    "<h4>2.3 What travels</h4>" + WORK(
                        STEP("The pilot in figures", "Dealers lost and repair time in France against Spain.",
                             calc=["dealers lost: 11 / 38 = 29%",
                                   "repair time: 19 / 4 = 4.75 times longer"],
                             r="Almost a third of the dealers left and repairs took almost five times as long.")) +
                    "<ul><li><b>Travels</b>: the battery, the software and the product range (same EU standard in France and Germany).</li>"
                    "<li><b>Must be rebuilt</b>: the dealer network, the training, a local battery stock and repair capacity, the language of the "
                    "app and manuals. In France the warranty became a weakness: a five-year promise with 19-day repairs.</li>"
                    "<li><b>Mexico</b>: even the product does not travel well (half the price, own certification, theft).</li></ul>"
                    "<p class=\"reco\">Nordvía should enter only where it can rebuild the service half of its advantage, and choose entry modes "
                    "that give it control over service: the pilot proves that exporting the battery alone destroys the promise.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="BCG matrix, industry life cycle and Ansoff",
             stem="A good tool to understand Nordvía's range is the BCG growth-share matrix, which can be related to the industry life cycle. "
                  "Using Exhibit 1: <b>3.1</b> Place Nordvía's three bike families in the BCG matrix, calculating their relative market share, "
                  "and explain what each one should do with its cash (40%). <b>3.2</b> Identify the stage of the life cycle of the Iberian e-bike "
                  "industry and what it implies for Nordvía (25%). <b>3.3</b> Use the Ansoff matrix to classify Nordvía's growth options "
                  "(France, Germany, Mexico, cargo, Nordvía Care, refurbished batteries) and say which ones it should prioritise (35%).",
             answer="<h4>Structure</h4><p>Relative shares first, then the matrix with a role for each family; the life-cycle stage with "
                    "evidence; an Ansoff grid and a priority order.</p>"
                    "<h4>3.1 The BCG matrix</h4><p>The BCG matrix places each business by market growth (vertical; the usual cut-off is "
                    "10% a year) and relative market share (horizontal; own share divided by the largest rival's, cut-off 1). Stars (high, high) "
                    "need cash to keep up; cash cows (low growth, high share) generate it; question marks (high growth, low share) need it to "
                    "become stars or should be dropped; dogs (low, low) are held or exited.</p>" + WORK(
                        STEP("Relative market share", "Nordvía's share of each segment over the share of its largest rival (Exhibit 1).",
                             f="relative share = own share ÷ largest rival's share",
                             calc=["urban: 25 / 15 = 1.67",
                                   "trekking: 15 / 22 = 0.68",
                                   "cargo: 10 / 20 = 0.50"]),
                        STEP("Weight in revenue", "Revenue of each family over the €96m total.",
                             calc=["urban: 56.7 / 96 = 59%",
                                   "trekking: 24.0 / 96 = 25%",
                                   "cargo: 13.3 / 96 = 14%"])) +
                    T([
                        ["Urban", "−2%", "1.67", "Cash cow", "Milk: defend share and margin, no big investment; fund the rest"],
                        ["Trekking", "2%", "0.68", "Dog", "Hold for its cash; it becomes strategic only with Germany (Hainbach)"],
                        ["Cargo", "12%", "0.50", "Question mark", "Invest selectively to double share, or partner; the growth is here"],
                    ], ["Family", "Growth", "Relative share", "Quadrant", "Role of its cash"]) +
                    "<p class=\"reco\">A balanced but ageing portfolio: 59% of revenue sits in a cash cow whose market shrinks. Urban's cash "
                    "must fund cargo and the move abroad. Battery service (12% growth) is not a separate market in the matrix, but it grows with "
                    "the installed base and deserves attention.</p>"
                    "<h4>3.2 Life cycle: maturity</h4><ul>"
                    "<li><b>Evidence</b>: growth of 2% a year after the boom; overcapacity and stock clearances; competition on price; buyers "
                    "who know the product; consolidation (Hainbach has no successor and is for sale).</li>"
                    "<li><b>Implications</b>: efficiency and cost control, defend the installed base with services (Care, refurbished packs), "
                    "look for growth in markets at an earlier stage (France, cargo) and consider acquisitions.</li></ul>"
                    "<h4>3.3 Ansoff</h4>" + T([
                        ["Market penetration", "Urban and trekking in Spain", "Low risk, low growth (2%)"],
                        ["Product development", "Cargo, Nordvía Care, refurbished packs, for Iberia", "Medium risk; builds on the battery"],
                        ["Market development", "France, Germany, Mexico with the current range", "Medium to high; France lowest"],
                        ["Diversification", "Hainbach (new market and a trekking and cargo range); battery service for other brands", "Highest risk"],
                    ], ["Direction", "Options", "Risk"]) +
                    "<p class=\"reco\">Priority: (1) market development in France, (2) product development in cargo and Care, which also support "
                    "the move abroad, (3) Germany through Hainbach, staged, (4) Mexico later. All four are related to the battery, the one "
                    "resource that travels.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="ADDING value scorecard and CAGE distance",
             stem="Considering the board's target of 35% of revenue from outside Spain and Portugal by 2030: <b>4.1</b> Using the most suitable "
                  "model of the course, explain why Nordvía should go abroad and calculate how much it needs to sell outside Iberia to reach the "
                  "target (35%). <b>4.2</b> Apply the CAGE distance framework to France, Germany and Mexico and rank the three countries (40%). "
                  "<b>4.3</b> Evaluate, with the numbers of the case, the founder's argument for starting with Mexico (25%).",
             answer="<h4>Structure</h4><p>The ADDING scorecard with the arithmetic of the target; a CAGE grid with a ranking; the Mexico "
                    "argument tested with numbers.</p>"
                    "<h4>4.1 Why go abroad: ADDING</h4><p>Ghemawat's ADDING scorecard asks how going abroad adds value: Adding volume, "
                    "Decreasing costs, Differentiating, Improving industry attractiveness, Normalising risk, Generating knowledge.</p>" + WORK(
                        STEP("Idle capacity", "The plant can assemble 90,000 bikes; 64,000 were sold in 2026.",
                             calc=["idle: 90,000 − 64,000 = 26,000 bikes",
                                   "share: 26,000 / 90,000 = 29%"]),
                        STEP("Revenue abroad for 35%", "Keep Iberia flat at 97% of 2026 revenue; abroad must be 35% of the total.",
                             f="total = Iberian revenue ÷ (1 − 0.35)",
                             calc=["Iberia: 0.97 × 96 = 93.1 €m",
                                   "total: 93.1 / 0.65 = 143.2 €m",
                                   "abroad: 143.2 − 93.1 = 50.1 €m",
                                   "bikes: 50,100,000 / 1,500 = 33,400"],
                             r="About €50m and 33,400 bikes abroad by 2030, against €2.9m and 1,900 today.")) +
                    T([
                        ["Adding volume", "Strong", "Iberia grows 2%; 26,000 bikes of idle capacity (29%)"],
                        ["Decreasing costs", "Medium", "Volume spreads plant costs and improves terms with motor and cell suppliers"],
                        ["Differentiating", "Strong in Europe", "The warranty is worth more where prices are higher: €2,600 France, €3,000 Germany"],
                        ["Improving attractiveness", "Weak", "A small newcomer cannot change the structure of any market"],
                        ["Normalising risk", "Strong", "97% of revenue from one market hit by subsidy cuts; euro and EU rules in France and Germany"],
                        ["Generating knowledge", "Strong in Germany", "The most demanding market for trekking, cargo and service"],
                    ], ["Component", "For Nordvía", "Evidence"]) +
                    "<h4>4.2 CAGE distance</h4>" + T([
                        ["Cultural", "Medium: other language, similar use and dealers", "Medium-high: language, long-distance use, loyal dealers", "Low on language, high on use and theft"],
                        ["Administrative", "Low: EU, no duty, euro", "Low: EU, euro; service norms", "High: 20% duty, certification, peso"],
                        ["Geographic", "Low: 900 km, 2 days", "Low-medium: 1,700 km, 3 days", "High: 9,300 km, 5 weeks by sea"],
                        ["Economic", "Low: GDP €41k, price €2,600", "Low-medium: richer, but trekking and cargo", "High: GDP €12k, price €1,300"],
                    ], ["Distance", "France", "Germany", "Mexico"]) +
                    "<p class=\"reco\">Ranking: France first (low on three dimensions), Germany second (close, but different use and dealers), "
                    "Mexico last (far on three dimensions).</p>"
                    "<h4>4.3 The Mexico argument</h4>" + WORK(
                        STEP("Extra bikes a year", "A growth rate means little without the size of the market.",
                             f="extra bikes = market × growth",
                             calc=["Mexico: 120,000 × 0.15 = 18,000",
                                   "France: 750,000 × 0.08 = 60,000",
                                   "Germany: 2,000,000 × 0.03 = 60,000"]),
                        STEP("Duty and price", "A bike at €1,500 pays 20% duty before freight and the dealer's margin.",
                             calc=["landed: 1,500 × 1.20 = 1,800 €",
                                   "Mexican price: 1,300 / 2,500 = 52%",
                                   "GDP per head: 12 / 32 = 38%"])) +
                    "<p class=\"reco\">The founder looks at one dimension (language) and one rate (15%). Mexico adds 18,000 bikes a year against "
                    "60,000 in France or Germany, and the duty alone takes the bike above the average Mexican retail price. Mexico stays out of "
                    "the 2030 plan.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Entry modes, NPV and the internationalisation matrix",
             stem="Taking into account the three options on the table: <b>5.1</b> Place Nordvía in the internationalisation matrix and state "
                  "which strategy it should adopt in Europe, what it should standardise and what it should adapt (25%). <b>5.2</b> Calculate the "
                  "net present value at 10% and the payback of the two ways into France (Exhibit 2), recommend one and state what the numbers "
                  "leave out (45%). <b>5.3</b> Evaluate the acquisition of Hainbach Rad and the licence to Grupo Ferraz in terms of control, "
                  "commitment, speed and risk, using the price and the multiples of the case, and propose an entry mode for Germany and Mexico "
                  "(30%).",
             answer="<h4>Structure</h4><p>The matrix and the strategy; the NPV and payback table; the two other modes with their numbers and "
                    "a recommendation per country.</p>"
                    "<h4>5.1 Internationalisation matrix</h4><p>Cost pressure is medium-high (online brands 30% cheaper, margin 5.2%, global "
                    "components); local-adaptation pressure is low-medium in Europe (one EU standard; differences in use and service) and high "
                    "in Mexico. Nordvía should start <b>international</b> (exploit the battery and warranty built at home) and move to "
                    "<b>transnational</b> as Germany comes in: one platform and battery made at scale, local ranges and local service.</p><ul>"
                    "<li><b>Standardise</b>: battery pack and software, warranty, brand, platform, purchasing, training method.</li>"
                    "<li><b>Adapt</b>: range (urban in France, trekking and cargo in Germany), dealer terms, language, a battery stock and "
                    "repair centre in each country.</li></ul>"
                    "<h4>5.2 France in numbers</h4>" + WORK(
                        STEP("NPV, distributor", "Each cash flow times its discount factor (Exhibit 2).",
                             f="NPV = sum of cash flow × discount factor",
                             calc=["−0.2 + 0.4 × 0.909 + 0.6 × 0.826 = 0.660",
                                   "0.7 × 0.751 + 0.8 × 0.683 + 0.8 × 0.621 = 1.569",
                                   "NPV: 0.660 + 1.569 = 2.23 €m"]),
                        STEP("NPV, subsidiary", "Same method.",
                             calc=["−2.0 − 0.4 × 0.909 + 0.6 × 0.826 = −1.868",
                                   "1.4 × 0.751 + 2.0 × 0.683 + 2.4 × 0.621 = 3.907",
                                   "NPV: −1.868 + 3.907 = 2.04 €m"]),
                        STEP("Payback", "Cumulative cash flow, undiscounted, and the fraction of the year in which it turns positive.",
                             calc=["distributor: 0.2 / 0.4 = 0.5 years",
                                   "subsidiary: −2.0 − 0.4 + 0.6 + 1.4 = −0.4",
                                   "subsidiary: 3 + 0.4 / 2.0 = 3.2 years"]),
                        STEP("Beyond year 5", "Repeat the year 5 cash flow in years 6 and 7 (factors 0.564 and 0.513, which add to 1.077).",
                             calc=["distributor: 2.23 + 0.8 × 1.077 = 3.09 €m",
                                   "subsidiary: 2.04 + 2.4 × 1.077 = 4.62 €m"])) +
                    T([
                        ["NPV over five years", "€2.23m", "€2.04m"],
                        ["Payback", "0.5 years", "3.2 years"],
                        ["NPV over seven years", "€3.09m", "€4.62m"],
                        ["Bikes in year 5", "6,000", "11,000"],
                    ], ["Measure", "Distributor", "Subsidiary"]) +
                    "<p>What the numbers leave out: control of service (the cause of the pilot's failure), a distributor with eleven brands "
                    "that pushes whoever pays most, the brand built in France, and a base to reach Belgium and Switzerland.</p>"
                    "<p class=\"reco\">Choose the <b>own subsidiary</b>: the five-year gap is only €0.19m, it reverses over seven years, and it "
                    "gives control over the service that backs the warranty.</p>"
                    "<h4>5.3 Hainbach and Ferraz</h4>" + WORK(
                        STEP("Hainbach's price", "Price over EBITDA, against deals at six to eight times, and against the €24m Nordvía can raise.",
                             calc=["multiple: 14 / 1.4 = 10 times EBITDA",
                                   "at 8 times: 8 × 1.4 = 11.2 €m",
                                   "weight: 14 / (9 + 15) = 58%"]),
                        STEP("Ferraz's royalty", "6% of 8,000 bikes at €1,100 in year 3.",
                             calc=["royalty: 8,000 × 1,100 × 0.06 = 528,000 €"])) +
                    T([
                        ["Acquisition of Hainbach", "Full", "High: €14m, 58% of funds", "Fastest: 160 dealers", "High: owner leaves, price 10 times"],
                        ["Licence to Ferraz", "Low", "Almost none", "Medium", "Loss of the software, warranty in a partner's hands"],
                    ], ["Mode", "Control", "Commitment", "Speed", "Risk"]) +
                    "<p class=\"reco\">Germany: a <b>staged acquisition</b> at no more than 8 times EBITDA (€11.2m): 30% now, the rest in "
                    "2029 if the dealers stay, with the owner staying two years. Mexico: no licence; €0.5m a year does not pay for handing over "
                    "the battery software.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="MIT CISR digital business models, ESG and lean startup",
             stem="Based on the digital and sustainability models seen in the course and on Nordvía Connect, Nordvía Care and the EU battery "
                  "regulation: <b>6.1</b> Place Nordvía today in the MIT CISR digital business model framework and propose where it should move, "
                  "justifying it (40%). <b>6.2</b> Is the battery regulation a threat or an opportunity for Nordvía? Answer with the ESG and "
                  "circular economy concepts of the course (30%). <b>6.3</b> Evaluate the Nordvía Care pilot as a lean startup experiment: what "
                  "it has validated, with its unit economics, and what the next test should be (30%).",
             answer="<h4>Structure</h4><p>The framework and Nordvía's position, then the move; the regulation through ESG and circularity; "
                    "the pilot's numbers and the next experiment.</p>"
                    "<h4>6.1 MIT CISR</h4><p>The framework crosses two questions: how much the company knows about its end customer (partial "
                    "or complete) and how its business is designed (a value chain it controls, or an ecosystem of partners). Four models: "
                    "<b>Supplier</b> (value chain, partial knowledge: sells through others), <b>Omnichannel</b> (value chain, complete "
                    "knowledge: owns the customer relationship across channels), <b>Modular producer</b> (ecosystem, partial: plug-and-play "
                    "products for other platforms) and <b>Ecosystem driver</b> (ecosystem, complete: the destination that organises others).</p>"
                    "<ul><li><b>Today: Supplier</b>, starting to move. 85% of bikes go through dealers who own the customer; Connect reaches "
                    "52,000 riders out of 240,000 bikes, and its data is barely used.</li>"
                    "<li><b>Move to Omnichannel</b>: one customer identity across dealer, website, app and Care; battery data used for "
                    "service, replacement and offers; dealers paid for every service they deliver, so they gain rather than lose.</li>"
                    "<li><b>Not yet an ecosystem driver</b>: a €96m company cannot organise insurers, cities and other brands; it could be a "
                    "modular producer of battery service for other brands later.</li></ul>"
                    "<h4>6.2 The regulation: an opportunity</h4><p>ESG asks firms to manage the environmental, social and governance issues "
                    "that are material to them; for a battery maker, battery end of life is the most material issue. The circular economy "
                    "replaces take, make, dispose with loops: repair, refurbish, recycle.</p><ul>"
                    "<li><b>Threat</b> for brands that buy ready-made packs: they must trace and collect batteries they do not understand.</li>"
                    "<li><b>Opportunity</b> for Nordvía: it designs the pack and Connect already knows its health, so the passport is a data "
                    "export. Refurbished packs at €350 against €650 new create a loop that keeps customers, and 18,000 end-of-life packs a "
                    "year are a supply of material.</li>"
                    "<li><b>Abroad</b>: the passport is EU-wide, so compliance becomes an argument with French and German dealers, and "
                    "a reason why Hainbach's bikes should carry Nordvía packs.</li></ul>"
                    "<p class=\"reco\">An opportunity, if Nordvía signs a recycling partner in 2027 and launches refurbished packs.</p>"
                    "<h4>6.3 Nordvía Care as an experiment</h4><p>Lean startup tests the riskiest assumption with a minimum viable product, "
                    "measures and learns, then perseveres or pivots.</p>" + WORK(
                        STEP("Unit economics", "Monthly contribution, lifetime value and the ratio to acquisition cost (Exhibit 2).",
                             f="LTV = monthly contribution ÷ monthly churn",
                             calc=["contribution: 12 − 7 = 5 € a month",
                                   "LTV: 5 / 0.025 = 200 €",
                                   "LTV to CAC: 200 / 40 = 5"]),
                        STEP("Adoption and scale", "Take-up among active app users, applied to the 52,000 in Iberia.",
                             calc=["take-up: 1,800 / 9,000 = 20%",
                                   "subscribers: 52,000 × 0.20 = 10,400",
                                   "revenue: 10,400 × 12 × 12 = 1,497,600 €"])) +
                    "<ul><li><b>Validated</b>: willingness to pay (20% take-up) and healthy economics (LTV five times CAC).</li>"
                    "<li><b>Not validated</b>: the dealers' reaction, take-up outside the Basque Country, and the claims cost of theft "
                    "insurance over a full year.</li></ul>"
                    "<p class=\"reco\">Persevere. Next test: Care in two other regions with the dealer paid per service visit, and in the "
                    "French subsidiary from day one as part of the warranty offer.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="7S, leadership and talent: lessons of the French pilot",
             stem="Based on the French pilot of 2025 and 2026 and the plan to go abroad: <b>7.1</b> Apply the McKinsey 7S model to the French "
                  "pilot, identify what failed in each S and which S was the weakest link (40%). <b>7.2</b> Propose the organisation and the "
                  "leadership the international business needs: who leads it, whom they report to, and what Vitoria decides and what each "
                  "country decides (30%). <b>7.3</b> Which people and skills does Nordvía need to hire or develop, and how would you attract and "
                  "keep them (30%)?",
             answer="<h4>Structure</h4><p>One line per S with evidence, then the weakest link; the organisation in words with a split of "
                    "decisions; a talent plan.</p>"
                    "<h4>7.1 The 7S of the pilot</h4><p>The 7S model says a strategy works only if seven elements fit: the hard S "
                    "(strategy, structure, systems) and the soft S (shared values, style, staff, skills).</p><ul>"
                    "<li><b>Strategy</b>: none; France was entered “without a formal plan”, by exporting the Spanish model.</li>"
                    "<li><b>Structure</b>: nobody owned it; the Spanish sales director ran it part time; France was the last item of the "
                    "Spanish meeting.</li>"
                    "<li><b>Systems</b>: pay on units, so discounts of up to 15%; no battery stock in France; reports of units and revenue "
                    "only, no repair times or dealer satisfaction.</li>"
                    "<li><b>Shared values</b>: “we measure and decide in Vitoria” works with dealers a van ride away, not 900 km away.</li>"
                    "<li><b>Style</b>: central, engineering-led, built on personal relationships that did not exist in France.</li>"
                    "<li><b>Staff</b>: two Spanish representatives; nobody in management with experience abroad apart from the CEO; two "
                    "French speakers.</li>"
                    "<li><b>Skills</b>: dealer training in Spanish (four of 38 dealers came), no service capability in France.</li></ul>" + WORK(
                        STEP("The cost of the gaps", "Repair time, dealers lost and training reach (case, section 3).",
                             calc=["repair: 19 − 4 = 15 days longer",
                                   "dealers lost: 11 / 38 = 29%",
                                   "trained: 4 / 38 = 11%"])) +
                    "<p class=\"reco\">Weakest link: <b>systems</b>. With no local battery stock and pay on units, the warranty, the core of "
                    "the advantage, became a weakness. Behind it, structure: nobody was responsible for fixing it.</p>"
                    "<h4>7.2 Organisation and leadership</h4><ul>"
                    "<li><b>An international director</b>, full time, reporting to the CEO and on the management committee, with the country "
                    "managers of France and, later, Germany reporting to this director.</li>"
                    "<li><b>Vitoria decides</b>: battery and platform, brand, warranty terms, quality standards, capital.</li>"
                    "<li><b>Each country decides</b>: range mix within the platform, dealer terms, prices within a band, local hiring, "
                    "service organisation.</li>"
                    "<li><b>Leadership</b>: the CEO must sponsor the project visibly (she has lived in Lyon) with a participative, "
                    "transformational style; the founder keeps the chair but not the operating decisions.</li></ul>"
                    "<h4>7.3 People and skills</h4>" + T([
                        ["Country manager for France", "Hire: French, from the bicycle trade, knows dealers", "Bonus on the subsidiary's margin and dealers retained"],
                        ["Battery technicians abroad", "Hire locally, train four weeks in Vitoria", "Career path to service manager"],
                        ["Integration lead for Hainbach", "Hire: German speaker with M&amp;A experience", "Bonus tied to dealer retention"],
                        ["Languages in Vitoria", "Develop: French and German for engineering and service", "Paid courses, time in Lyon"],
                    ], ["Role", "Hire or develop", "How to attract and keep"]) +
                    "<p class=\"reco\">Change the bonus everywhere: no more than 40% on units, the rest on margin, repair time and dealers "
                    "retained. People with experience abroad first, before the money goes in.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What "
                  "is your final strategic recommendation to Ane Garmendia? Make a qualitative and quantitative proposal for the strategic plan "
                  "for 2027–2030, stating whether the target of 35% of revenue from abroad is reachable and, if not, which target you would "
                  "propose (80%). <b>8.2</b> Identify the three main risks of your plan and the indicators, with their targets, that the board "
                  "should follow every quarter (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence, then the plan on four axes, the 2030 arithmetic with its "
                    "assumptions, financing, and a scorecard with the risks.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Take the battery and the service that backs it to Europe: France now through "
                    "an own subsidiary, Germany through a staged purchase of Hainbach, Mexico not before 2030, and protect the home margin "
                    "with Care and refurbished packs.</p>"
                    "<p><b>Diagnosis</b>: a mature, unattractive home market (five forces), an advantage that is the battery plus service "
                    "(VRIO), a cash cow funding a question mark (BCG), France closest and Mexico farthest (CAGE), and a pilot that failed on "
                    "systems and structure (7S).</p><ol>"
                    "<li><b>France</b>: subsidiary in Lyon in 2027 with a battery stock and repair centre; 9,000 bikes in 2030.</li>"
                    "<li><b>Germany</b>: 30% of Hainbach at 8 times EBITDA in 2027, the rest in 2029 if 90% of dealers stay; Nordvía packs "
                    "in Hainbach bikes and 3,000 Nordvía bikes a year through its dealers by 2030.</li>"
                    "<li><b>Home</b>: Care in all Iberia, refurbished packs and a recycling partner; urban milked, cargo grown.</li>"
                    "<li><b>Organisation</b>: an international director, a new bonus, local hires (Q7).</li></ol>" + WORK(
                        STEP("Revenue abroad in 2030", "France at year 4, Hainbach consolidated from 2029 at about €24m, Nordvía bikes "
                             "through Hainbach dealers; Iberia flat at €93.1m.",
                             calc=["France: 9,000 × 1,500 = 13,500,000 €",
                                   "Germany, Nordvía: 3,000 × 1,500 = 4,500,000 €",
                                   "abroad: 13.5 + 24.0 + 4.5 = 42.0 €m",
                                   "total: 93.1 + 42.0 = 135.1 €m",
                                   "share abroad: 42.0 / 135.1 = 31%"],
                             r="31% in 2030: the 35% target is not reachable with an entry that respects service."),
                        STEP("Capacity in Vitoria", "Iberia, France and the Nordvía bikes sold in Germany; Hainbach keeps its plant.",
                             calc=["bikes: 62,000 + 9,000 + 3,000 = 74,000",
                                   "use: 74,000 / 90,000 = 82%"]),
                        STEP("Financing", "France needs €2.4m in years 0 and 1; Hainbach at 8 times EBITDA in two stages.",
                             calc=["Hainbach 2027: 0.30 × 11.2 = 3.36 €m",
                                   "2027 total: 2.4 + 3.36 = 5.76 €m",
                                   "Hainbach 2029: 0.70 × 11.2 = 7.84 €m"],
                             r="€5.8m in 2027 out of €24m available, and €7.8m in 2029 from cash flow and debt.")) +
                    "<p><b>Target</b>: propose <b>30% in 2030 and 35% in 2032</b>, adding Belgium and Switzerland from Lyon and German sales "
                    "of Nordvía-battery models. Operating margin back to 7% by 2030: 0.07 × 135.1, about €9.5m.</p>"
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>Service fails again abroad</b>: mitigate with local stock and technicians before selling.</li>"
                    "<li><b>Hainbach's dealers leave with the owner</b>: staged deal, owner stays two years, payment tied to retention.</li>"
                    "<li><b>Home margin keeps falling</b> and starves the plan: Care, refurbished packs, cost control in urban.</li></ul>" + T([
                        ["Bikes sold in France", "4,500 in 2028, 9,000 in 2030"],
                        ["Warranty repair time abroad", "≤ 5 working days"],
                        ["Hainbach dealers retained", "≥ 90% of 160"],
                        ["Revenue from outside Iberia", "7% in 2028, 31% in 2030"],
                        ["Group operating margin", "≥ 6% in 2028, 7% in 2030"],
                        ["Care subscribers", "10,000 by 2029"],
                    ], ["Indicator", "Target"])),
    ],
)


CASES = [NORDVIA]
