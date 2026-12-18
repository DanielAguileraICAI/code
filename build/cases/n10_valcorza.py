"""New exam-style case qz-n10 (kind="new"): Aceites Valcorza, written in the format of the Termoibérica class case, with eight questions
in the format of last year's final exam (Veritas). The company, the people and every figure are fictitious; every number in a model
answer follows from the case and its exhibits."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

VALCORZA = dict(
    id="qz-n10", kind="new", order=10,
    title="Aceites Valcorza: integrate, grow or diversify?",
    toc="Aceites Valcorza",
    top=[7, 3, 4, 6, 8, 10],
    meta="Corporate strategy, the whole course, 10 points, about 3 hours",
    card=dict(sector="Olive oil", type="Corporate strategy: integration, portfolio and growth",
              brief="A family olive-oil bottler from Jaén, with over half its volume in private label and no olive groves, nearly lost its "
                    "profit when two years of drought tripled the price of bulk oil.",
              ask="Should Valcorza own olive groves or sign contracts, which businesses should it grow, and how should it run the plan?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Aceites Valcorza case, fictitious teaching case",
             title="Aceites Valcorza: integrate, grow or diversify?", sub="Case on corporate strategy: vertical integration, portfolio and growth"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Aceites Valcorza: from bulk trader to bottler</h4>",
        "<p>Aceites Valcorza S.L. buys, blends and bottles olive oil in its plant in Mengíbar (Jaén), in the middle of the largest olive-growing "
        "area in the world. Antonio Valcorza founded the company in 1962 as a trader of bulk oil: he bought from the mills of the province and "
        "sold tankers to refiners in Catalonia and Italy. In 1984 his son Manuel, then 19, convinced him to bottle under the family name, and the "
        "Valcorza bottle became a familiar sight in the supermarkets of Andalusia and "
        "Madrid. In 2026 the company sold 62,000 tonnes of oil, with revenue of €310 million, EBITDA of €17.0 million (5.5% of revenue) and 410 "
        "employees. Manuel Valcorza, now 61, has been chief executive since 1998.</p>",
        "<p>Valcorza has never owned an olive tree. Its strength has always been buying and blending. It buys from about 40 cooperative mills in "
        "Jaén and Córdoba with which it has dealt for decades; a panel of six certified tasters, led by the master blender Lucía Ortega, grades "
        "every tank; and the plant, with a refinery and three bottling lines, can handle 80,000 tonnes a year. Valcorza buys 85% of its oil on "
        "the spot market, tank by tank, when price and quality suit it. “We buy the oil that others cannot sell well and we turn it into a blend "
        "that tastes the same every year,” Manuel likes to say. That model made Valcorza one of the cheapest and most reliable bottlers in Spain, "
        "and in 2008 it won the private-label contracts of two of the largest Spanish supermarket chains, which today take 55% of its volume.</p>",
        "<p>In 2020 Manuel's daughter, Inés Valcorza, an agronomist who had spent five years with a fine-food importer in California, came home "
        "to build an export department. She launched Valcorza extra virgin olive oil (EVOO) in the United States, Mexico and China, and by 2026 "
        "exports reached €56 million. Inés is 34, and the family takes for granted that she will succeed her father. The chief financial officer, "
        "Rafael Moya, joined in 2021 from a food multinational and introduced monthly results by business.</p>",
        "<p>Manuel and his brother Joaquín each own half of the shares. Joaquín does not work in the company: he runs Valcorza Patrimonial, the "
        "family's land company, which owns 600 hectares of dry farmland near Bailén. The board has five members: the two brothers, Inés, the "
        "chief financial officer and, since 2022, one independent director, Carmen Lozano, a former general manager of a large dairy "
        "cooperative. Until 2023 board meetings lasted an hour and approved what Manuel proposed.</p>",
        "<h4>2. After the drought: four businesses, four markets</h4>",
        "<p>In 2023 and 2024 drought halved the Spanish olive harvest. The price of bulk EVOO at origin, €2.4 per kilo in 2019, reached €7.9 in "
        "2024 (Exhibit 1). Valcorza paid the new prices at once, because it buys on the spot market, but its private-label contracts revised "
        "prices only every quarter and the two chains resisted every increase. For a whole quarter of 2024 Valcorza absorbed most of the rise. "
        "Several cooperatives sold their whole harvest in advance to the large integrated groups that own groves and mills, and for six weeks in "
        "the spring of 2024 one bottling line stopped for lack of oil. EBITDA fell from €15.2 million in 2022 to €4.0 million in 2024. That "
        "year Valcorza also lost the tender for one chain's five-litre range to a cooperative group from Córdoba that owns its own groves. "
        "Spanish households switched to sunflower oil: consumption fell from 400,000 tonnes in 2019 to 300,000 in 2024.</p>",
        "<p>By 2026 the price had come back to €4.1 per kilo, consumption had partly recovered and EBITDA was again €17.0 million. But the family "
        "had learned that the price and the supply of oil are the core of its business, not a detail of purchasing. Exports taught a second "
        "lesson. In 2025 a Chicago importer dropped Valcorza's premium line because the company could not certify the grove and harvest of "
        "each batch: buying from 40 cooperatives, the oil in a tank comes from thousands of farmers. Inés put a QR code on 200,000 export "
        "bottles as a pilot, but the ERP records tanks, not groves. Each of the four businesses now faces a different market.</p>",
        "<p><b>The Valcorza brand in Spain.</b> 16,000 tonnes and €96 million of revenue, with an 18% gross margin. Valcorza is the leading "
        "brand in Andalusia and Madrid and, by a small margin, the largest olive-oil brand in the country by volume, just ahead of the brand of a "
        "multinational (14,000 tonnes). But its volume falls 4% a year: households buy less oil and the chains give more shelf space to their own "
        "labels. The brand's €3 million marketing budget goes mostly on promotions agreed with the chains. Its buyers are over fifty; young "
        "households hardly know it.</p>",
        "<p><b>Private label.</b> 34,000 tonnes and €150 million of revenue, with a 6% gross margin. Valcorza bottles for two chains under "
        "three-year contracts with prices revised every quarter. The chains set the specification, the price and the delivery windows, and "
        "they can switch to several other bottlers, the largest of them a cooperative group that bottles 52,000 tonnes. From 2028 both will "
        "ask their suppliers for the carbon footprint of every product. Private label keeps the plant busy: without it the lines would run at "
        "about a third of their capacity.</p>",
        "<p><b>Exports.</b> 8,000 tonnes and €56 million, with a 26% gross margin: 60% in the United States, 25% in Mexico and 15% in China. "
        "Valcorza sells through importers, which own the relationship with retailers and restaurants and decide the shelf price. Its rivals "
        "are Italian brands and the large Spanish exporters; the largest Spanish exporter of bottled EVOO sells 60,000 tonnes. American buyers "
        "pay for origin, harvest date, awards and a story. A small online shop, opened in 2025, sold €1.2 million.</p>",
        "<p><b>Bulk and by-products.</b> 4,000 tonnes and €8 million, with a 9% gross margin: surplus oil, and the pomace and leaves of the "
        "refinery, sold to an extractor at low prices. Meanwhile, extracts of olive leaves and mill residues rich in polyphenols are sold as "
        "cosmetics and food supplements through pharmacies, a Spanish market that grew from €40 million in 2019 to €110 million in 2026. In "
        "2026 a biotechnology start-up from Granada offered to develop a range with Valcorza from its own residues.</p>",
        T([
            ["Who buys", "Households, through supermarkets", "Two supermarket chains", "Importers, then retailers and restaurants", "Extractors and refiners"],
            ["What the buyer values", "Taste, trust, price promotions", "Price, specification, delivery", "Origin, traceability, awards, story", "Price"],
            ["Volume growth 2024–2026, per year", "−4%", "+1%", "+14%", "0%"],
            ["Power of the buyer", "Medium (the chain controls the shelf)", "Very high", "Medium (importer owns the client)", "High"],
            ["Main threat in 2027", "Private labels and falling consumption", "Price squeeze, loss of a tender", "Lack of traceable oil", "None; low value"],
        ], ["", "Valcorza brand, Spain", "Private label", "Exports", "Bulk and by-products"]),
        "<h4>3. Seven proposals and one debt limit</h4>",
        "<p>Since the summer of 2026 the board has received seven proposals: two on how to secure oil and five on where to grow (Exhibit 2). "
        "Every member of the family has a favourite.</p>",
        "<p><b>Own olive trees.</b> Manuel wants to buy, for €52 million, a 2,400-hectare irrigated hedgerow estate with its own mill near "
        "Úbeda. At maturity, in 2029, it would produce 14,000 tonnes of oil a year at an all-in "
        "cost of €3.9 per kilo, with full traceability from tree to bottle. “A Valcorza should own olive trees. In 2024 those who had them "
        "made money and we lost it,” he told the board. The estate comes with a team of 25, but Valcorza has never farmed, and the water rights "
        "of the area were cut by half in 2023.</p>",
        "<p><b>Contracts with cooperatives.</b> Inés proposes five-year contracts with four second-degree cooperatives for 25,000 tonnes a year "
        "from 2027, at the market price at origin but within a floor of €3.2 and a cap of €5.6 per kilo, plus a premium of €0.10 per kilo for "
        "oil traceable to the grove. Six Valcorza agronomists would work with the growers on irrigation and harvest dates; with the "
        "traceability software they would cost €1.2 million a year. The cooperatives like the floor; Rafael Moya fears that in a year like "
        "2024 some would break the contract and sell above the cap, despite the penalties.</p>",
        "<p><b>Growth in oil.</b> The commercial director, Álvaro Rus, wants to bid for the private label of a third chain: €55 million of "
        "revenue at a 5% gross margin, with no investment, which would fill the plant. Inés wants a premium single-estate EVOO brand for the "
        "United States, with Valcorza's own import office in New Jersey and a national distributor (€9 million over 2027–2029). The marketing "
        "team proposes new formats in Spain: spray, flavoured, organic and single-dose for hotels (€3 million).</p>",
        "<p><b>Beyond oil.</b> The start-up from Granada would develop with Valcorza a range of cosmetics and supplements from leaves and "
        "residues, sold in pharmacies (€6 million). It needs new regulatory approvals, research and a sales force that does not exist. "
        "Joaquín, for his part, proposes a 40 MW solar farm on the family's land in Bailén (€28 million), which would bring €2.4 million of "
        "cash a year: “Income that does not depend on the rain.”</p>",
        "<p><b>Organisation.</b> Valcorza has a functional structure and every decision goes through Manuel. Purchasing depends on Paco "
        "Jiménez, 64, buyer for 38 years, whose relationships with the cooperatives are written down nowhere and who has no successor. The "
        "export team, seven people, works in a corner of the commercial department. Sales bonuses are paid on tonnes sold, so private label, "
        "with large orders, earns the biggest bonuses. Nobody in the company has launched a product outside oil.</p>",
        "<p><b>Finance.</b> Net debt is €40 million. The banks will not lend beyond 3.5 times EBITDA, and they look at last year's EBITDA, not "
        "at the plan. Maintaining the plant takes €5 million a year and the family takes €3 million in dividends. “We cannot do everything, and "
        "we cannot do the estate and anything else,” the chief financial officer warned.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board meets in Mengíbar on 18 February 2027. Manuel wants the estate and thinks the rest can wait. Joaquín will vote only for "
        "a plan that includes the solar farm. Álvaro Rus says that turning down a €55 million tender is a luxury for a company that earned "
        "€4 million two years ago. Carmen Lozano, the independent director, has asked for something else: “This family has never decided what "
        "business it is in. Before choosing projects, tell me what role each business plays and what we stop doing.” Manuel has asked Inés to "
        "present a plan in three parts:</p>",
        "<ol><li>A supply strategy: whether Valcorza should own groves, sign long-term contracts or keep buying on the spot market, with the "
        "numbers of each option.</li>"
        "<li>A portfolio and growth plan: what role each of the four businesses should play, what to do with private label, and which growth "
        "options to fund within the banks' limit.</li>"
        "<li>A way to run it: the organisation, the people and capabilities Valcorza must build, and the indicators the board will follow "
        "every quarter.</li></ol>",
        "<p>It is the first time Manuel has asked his daughter to bring to the board a plan that may contradict his own. Both know that the "
        "board will also read it as a test of the succession.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. The market and Valcorza's businesses",
             html=T([
                 ["Spanish household olive-oil consumption (thousand t)", "400", "390", "300", "345"],
                 ["Private-label share of olive oil sold in Spanish supermarkets", "52%", "58%", "63%", "61%"],
                 ["US olive-oil imports, index (2019 = 100)", "100", "118", "112", "131"],
                 ["World exports of bottled EVOO, index (2019 = 100)", "100", "121", "118", "140"],
                 ["Olive cosmetics and supplements sold in Spain (€m)", "40", "62", "85", "110"],
                 ["Valcorza EBITDA (€m)", "14.1", "15.2", "4.0", "17.0"],
             ], ["Market data", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) +
             T([
                 ["Yearly average", "2.4", "2.6", "3.1", "3.6", "6.2", "7.9", "5.3", "4.1", "4.4"],
             ], ["Bulk EVOO price at origin (€/kg)", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "Average"],
                 num=(1, 2, 3, 4, 5, 6, 7, 8, 9)) +
             T([
                 ["Valcorza brand, Spain", "16", "96", "18%", "17.3", "−4%", "14"],
                 ["Private label, Spain", "34", "150", "6%", "9.0", "+1%", "52"],
                 ["EVOO exports (US, Mexico, China)", "8", "56", "26%", "14.6", "+14%", "60"],
                 ["Bulk and by-products", "4", "8", "9%", "0.7", "0%", "n.a."],
                 ["<b>Total</b>", "<b>62</b>", "<b>310</b>", "<b>13.4%</b>", "<b>41.6</b>", "", ""],
             ], ["Valcorza by business, 2026", "Volume (thousand t)", "Revenue (€m)", "Gross margin", "Gross profit (€m)",
                 "Volume growth 2024–2026, per year", "Largest rival's volume (thousand t)"], num=(1, 2, 3, 4, 5, 6)) +
             "<p>Overheads (sales, marketing, structure): €24.6m. EBITDA 2026: €17.0m. Net debt: €40m; the banks' limit is 3.5 times EBITDA. "
             "Maintenance capex: €5m a year; dividends: €3m a year. Plant capacity: 80,000 t a year.</p>"),
        dict(title="Exhibit 2. Supply and growth options",
             html=T([
                 ["Investment (€m)", "52", "None; €1.2m a year for six agronomists and traceability software"],
                 ["Volume covered", "14,000 t a year at maturity (2029)", "25,000 t a year from 2027"],
                 ["Cost or price of the oil", "All-in production cost €3.9/kg", "Market price at origin with a floor of €3.2/kg and a cap of "
                  "€5.6/kg, plus a premium of €0.10/kg for traceable oil"],
                 ["Traceability", "Full, tree to bottle", "High (agronomists in the groves)"],
                 ["Flexibility", "Low: trees last 50 years; water rights cut by half in 2023", "Medium: renegotiated every five years"],
             ], ["Supply option", "A. Buy an irrigated estate with a mill", "B. Five-year contracts with four cooperatives"]) +
             T([
                 ["G0. Private label for a third supermarket chain", "0", "55", "5%", "Three-year contract, price revised every quarter"],
                 ["G1. Premium single-estate EVOO brand in the United States", "9", "40", "26%", "€3m a year in 2027–2029; own import office"],
                 ["G2. New formats in Spain", "3", "12", "22%", "Existing supermarket and hotel channels"],
                 ["G3. Olive cosmetics and supplements with the Granada start-up", "6", "10", "45%", "Pharmacy channel; approvals and research"],
                 ["G4. 40 MW solar farm on the family's land", "28", "n.a.", "n.a.", "€2.4m of cash a year; no link with oil"],
             ], ["Growth option", "Investment (€m)", "Extra revenue by 2029 (€m)", "Gross margin", "Notes"], num=(1, 2, 3))),
        dict(title="Exhibit 3. Voices of the organisation (interviews, January 2027)", html=T([
            ["Manuel Valcorza, chief executive", "My father bought oil, I bottled it. If my daughter wants to sell premium oil in New York, she "
             "will need olive trees of her own."],
            ["Inés Valcorza, export director", "Americans do not buy a blend, they buy a grove. I do not need to own the grove; I need to know "
             "it, and to be able to prove it."],
            ["Joaquín Valcorza, board member", "Oil has made this family rich and poor three times. The sun has never failed us."],
            ["Rafael Moya, chief financial officer", "In 2024 we lost three quarters of our EBITDA in twelve months. A plan that would not "
             "survive another 2024 is not a plan."],
            ["Carmen Lozano, independent director", "Private label is half our revenue and a fifth of our profit. Someone should ask whether we "
             "are a brand or a factory."],
            ["Paco Jiménez, head of purchasing", "I know which cooperative will have good oil in March before its president knows. None of that "
             "is in the computer."],
            ["Buyer of one of the two supermarket chains", "Valcorza is a good supplier. So are four others."],
            ["President of a second-degree cooperative", "Give us a floor and an agronomist and we will give you our best oil. In 2024 we sold to "
             "whoever paid most, because nobody had promised us anything in 2019."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Valcorza operates, in 2027: <b>1.1</b> To evaluate the competitive "
                  "situation of olive-oil bottling in Spain, identify the most suitable model learned in the course, explain it and apply it, "
                  "concluding on the attractiveness of the industry for a company like Valcorza (35%). <b>1.2</b> Identify the competitive "
                  "strategy that each of Valcorza's three main businesses follows and support it with evidence from the case, including revenue "
                  "and gross profit per kilo (35%). <b>1.3</b> Define which entry barriers protect each of those businesses and which one is "
                  "most exposed (30%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 35/35/30: Porter's five forces for olive-oil bottling with a verdict; the generic "
                    "strategy of each business, proved with euros per kilo; the barriers of each business and the weakest one.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profit an industry allows: rivalry, "
                    "threat of entry, substitutes, and the bargaining power of buyers and of suppliers. The stronger they are, the less profit is "
                    "left. The industry is <b>bottling and selling olive oil in Spain</b>, mostly through supermarkets.</p><ul>"
                    "<li><b>Buyers: very high.</b> Two chains take 55% of Valcorza's volume, set price and specification, and can switch to "
                    "“four others”; private label rose from 52% to 61% of supermarket olive oil.</li>"
                    "<li><b>Suppliers: medium, very high in a drought.</b> About 40 fragmented cooperatives in a normal year; in 2024 they sold "
                    "in advance to integrated groups and a line stopped for six weeks.</li>"
                    "<li><b>Rivalry: high.</b> Many bottlers with a commodity product, cooperative groups that own groves (the lost five-litre "
                    "tender), a multinational brand of 14,000 t.</li>"
                    "<li><b>Substitutes: medium to high.</b> Sunflower and seed oils: consumption fell from 400,000 to 300,000 t when the price "
                    "tripled.</li>"
                    "<li><b>Entry: medium.</b> Bottling needs little technology, but a brand, a listing in the chains and secure supply take "
                    "years.</li></ul>"
                    "<p class=\"reco\">Verdict: an <b>unattractive</b> industry in Spain. The chains capture the value downstream and the "
                    "harvest decides costs upstream; Valcorza's 5.5% EBITDA margin, and €4.0m in 2024, are the symptom.</p>"
                    "<h4>1.2 The strategy of each business</h4>" + WORK(
                        STEP("Revenue and gross profit per kilo", "Revenue and gross profit of each business over its volume (Exhibit 1); "
                             "€m over thousand tonnes gives € per kilo.",
                             f="€ per kilo = € million ÷ thousand tonnes",
                             calc=["Brand Spain revenue: 96 / 16 = 6.00 €/kg",
                                   "Private label revenue: 150 / 34 = 4.41 €/kg",
                                   "Exports revenue: 56 / 8 = 7.00 €/kg",
                                   "Brand Spain gross profit: 17.3 / 16 = 1.08 €/kg",
                                   "Private label gross profit: 9.0 / 34 = 0.26 €/kg",
                                   "Exports gross profit: 14.6 / 8 = 1.83 €/kg"],
                             r="A kilo exported leaves seven times the gross profit of a kilo of private label.")) +
                    "<ul><li><b>Private label: cost leadership.</b> The cheapest reliable bottler, spot buying, a full plant, 0.26 €/kg of "
                    "gross profit: volume is the only lever.</li>"
                    "<li><b>Valcorza brand in Spain: broad differentiation on trust,</b> weakened: 6.00 €/kg against 4.41 €/kg for the same oil "
                    "in a chain's bottle, but its marketing has become promotions. On Bowman's clock it drifts from differentiation to hybrid.</li>"
                    "<li><b>Exports: focused differentiation.</b> A narrow premium segment (origin, awards, story) that pays 7.00 €/kg.</li></ul>"
                    "<p class=\"reco\">The risk is to be <b>stuck in the middle</b>: one plant and one buying model serving a cost strategy and "
                    "two differentiation strategies; the blend that suits private label is exactly what American buyers reject.</p>"
                    "<h4>1.3 Entry barriers</h4><ul>"
                    "<li><b>Private label: low.</b> Any bottler with capacity can bid; the chains change supplier at each tender. Barriers are "
                    "only scale and reliability.</li>"
                    "<li><b>Brand in Spain: medium.</b> 60 years of brand, regional leadership and listings; but the chains control the shelf.</li>"
                    "<li><b>Exports: medium, rising.</b> Importers, awards and recognition; the real barrier is traceable single-estate oil, "
                    "which Valcorza itself lacks.</li></ul>"
                    "<p class=\"reco\">The most exposed business is <b>private label</b>: 48% of revenue with no barrier and a powerful buyer. "
                    "Valcorza should protect it with price indexation, not with more volume, and build its barriers where it earns: traceable "
                    "supply and brand abroad.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL and SWOT",
             stem="Considering the general environment of the olive-oil industry and Valcorza's position at the start of 2027: <b>2.1</b> "
                  "Identify the most suitable model learned in the course to analyse the general environment, explain it and apply it to "
                  "Valcorza, pointing out the three factors with the greatest impact (40%). <b>2.2</b> Build a SWOT analysis of Valcorza with "
                  "evidence from the case (35%). <b>2.3</b> Derive from the SWOT two strategic options that cross internal and external factors "
                  "and say which one you would prioritise (25%).",
             answer="<h4>Structure</h4><p>PESTEL as a table with one fact per factor and its effect, then the three factors that matter most; "
                    "a SWOT table; two crossed options with a choice.</p>"
                    "<h4>2.1 The model: PESTEL</h4><p>PESTEL scans the macro-environment in six groups of factors (political, economic, social, "
                    "technological, environmental, legal) to find the opportunities and threats the firm does not control. The value is not the "
                    "list but the ranking by impact.</p>" + WORK(
                        STEP("How violent the environment was", "Price swing and fall in consumption (Exhibit 1).",
                             calc=["Price 2024 over 2019: 7.9 / 2.4 = 3.3 times",
                                   "Consumption 2019 to 2024: 300 / 400 − 1 = −25%"],
                             r="The price tripled and Spaniards bought a quarter less oil in five years.")) + T([
                        ["Political", "EU farm policy; US and Chinese tariffs on European food", "Medium: export margins depend on trade policy"],
                        ["Economic", "Bulk price from €2.4 to €7.9/kg and back to €4.1; inflation; buyers switch to sunflower oil", "Very high"],
                        ["Social", "Mediterranean diet and health trend abroad; young Spanish households cook less", "High: growth abroad, decline at home"],
                        ["Technological", "Hedgerow groves cut farming cost; digital traceability, QR codes, online sales", "High: traceability is a buying criterion"],
                        ["Environmental", "Drought in 2023–2024, water rights cut by half, climate change", "Very high: decides supply and price"],
                        ["Legal", "Labelling and origin rules for EVOO; approvals for supplements; carbon data asked by chains from 2028", "Medium"],
                    ], ["Factor", "Evidence in the case", "Impact on Valcorza"]) +
                    "<p class=\"reco\">The three factors with most impact: <b>environmental</b> (drought and water), <b>economic</b> (price "
                    "volatility) and <b>social</b> (consumption falls at home and grows abroad). All three push Valcorza away from spot buying "
                    "and the Spanish shelf.</p>"
                    "<h4>2.2 SWOT</h4>" + T([
                        ["Strengths", "Buying and blending know-how; 40 cooperatives; tasting panel; the largest olive-oil brand in Spain by "
                         "volume; 26% export margin; plant of 80,000 t"],
                        ["Weaknesses", "85% spot buying; 55% of volume with two chains; no traceability; decisions in one person; purchasing "
                         "knowledge in Paco Jiménez; bonuses on tonnes"],
                        ["Opportunities", "US imports index 131 and bottled EVOO exports 140; olive cosmetics from €40m to €110m; cooperatives "
                         "want a floor; by-products with value"],
                        ["Threats", "New droughts; integrated rivals; chains' private labels (61%); substitutes; carbon data from 2028; "
                         "debt limit"],
                    ], ["", "Evidence"]) +
                    "<h4>2.3 Crossed options</h4><ul>"
                    "<li><b>Strengths with opportunities</b>: use the buying relationships and the tasting panel to secure traceable oil from "
                    "the cooperatives that want a floor, and sell it as premium single-estate EVOO in the United States.</li>"
                    "<li><b>Weaknesses against threats</b>: cut dependence on spot buying and on two chains: contracted supply and price "
                    "indexation in private label.</li></ul>"
                    "<p class=\"reco\">Prioritise <b>the defensive option first, then the offensive one</b>: the drought proved the weakness can "
                    "wipe out three quarters of EBITDA in a year; the same contracts that cover it give the traceable oil the export growth "
                    "needs, so one move serves both.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Value chain and VRIO",
             stem="Taking into account the resources and capabilities Valcorza has built since 1962: <b>3.1</b> Describe Valcorza's value "
                  "chain, identifying the activities where it creates most value and where it is weakest (35%). <b>3.2</b> Identify the most "
                  "suitable model learned in the course to assess whether a resource gives a sustainable advantage, explain it and apply it to "
                  "five of Valcorza's resources or capabilities (40%). <b>3.3</b> Identify the capability Valcorza lacks to grow in premium "
                  "exports and explain how it should build it (25%).",
             answer="<h4>Structure</h4><p>Porter's value chain, primary then support activities, each marked strong or weak; a VRIO table of "
                    "five resources; the missing capability and how to build it.</p>"
                    "<h4>3.1 The value chain</h4><p>The value chain splits the firm into primary activities (inbound logistics, operations, "
                    "outbound logistics, marketing and sales, service) and support activities (procurement, technology, human resources, "
                    "infrastructure) to see where value and cost arise.</p>" + WORK(
                        STEP("How full the plant is, and why private label matters", "Volume over capacity, with and without private label.",
                             calc=["Utilisation: 62 / 80 = 78%",
                                   "Without private label: (62 − 34) / 80 = 35%"],
                             r="Private label is what spreads the plant's fixed cost.")) +
                    "<ul><li><b>Procurement and inbound logistics: the core, and the risk.</b> 40 cooperatives, spot buying, a tasting panel: "
                    "strong in a normal year, exposed in a drought.</li>"
                    "<li><b>Operations: strong.</b> Blending to a stable taste, refinery and three lines at 78% of capacity.</li>"
                    "<li><b>Outbound logistics: adequate</b> for supermarket platforms.</li>"
                    "<li><b>Marketing and sales: weak in Spain, promising abroad.</b> €3m mostly in promotions; importers own the export "
                    "customer; online shop €1.2m.</li>"
                    "<li><b>Technology: weak.</b> The ERP records tanks, not groves; no traceability.</li>"
                    "<li><b>Human resources and infrastructure: weak.</b> Bonuses on tonnes, knowledge in one buyer, decisions in one chief "
                    "executive.</li></ul>"
                    "<p class=\"reco\">Value is created in buying and blending; the weak links are technology, people systems and the "
                    "customer side.</p>"
                    "<h4>3.2 VRIO</h4><p>A resource gives a sustainable advantage only if it is Valuable, Rare, costly to Imitate and the "
                    "Organisation is set up to exploit it.</p>" + T([
                        ["Relationships with 40 cooperatives", "Yes", "Yes", "Yes (decades, trust)", "No (in one person's head)", "Unused advantage"],
                        ["Blending and tasting panel", "Yes", "Partly", "Partly", "Yes", "Temporary advantage"],
                        ["Plant of 80,000 t", "Yes", "No", "No", "Yes", "Parity"],
                        ["Valcorza brand in Spain", "Yes", "Yes", "Yes (60 years)", "Partly (promotions)", "Advantage, eroding"],
                        ["Export know-how and Inés", "Yes", "Yes", "Partly", "No (team of seven, no own supply)", "Unused advantage"],
                    ], ["Resource", "V", "R", "I", "O", "Result"]) +
                    "<p class=\"reco\">The best resources are relational and intangible, and the gap is the O: the company is not organised to "
                    "exploit them.</p>"
                    "<h4>3.3 The missing capability: traceable supply</h4><p>Premium exports need oil traceable to the grove and the harvest; "
                    "Valcorza lost the Chicago importer for that reason.</p><ul>"
                    "<li><b>Build it with partners</b>: contracts with four cooperatives, six agronomists in the groves, a traceability premium "
                    "of €0.10/kg.</li>"
                    "<li><b>Systems</b>: traceability software linked to the ERP and the QR on every export bottle.</li>"
                    "<li><b>People</b>: write down and pass on Paco Jiménez's knowledge, and name a successor before he retires.</li></ul>"
                    "<p class=\"reco\">A capability that can be built through contracts, not by buying land: it turns the cooperative "
                    "relationships, Valcorza's unused advantage, into a source of sustainable advantage.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Stakeholders, ESG materiality and circular economy",
             stem="Bearing in mind the drought of 2023–2024 and what chains, importers and cooperatives now ask of Valcorza: <b>4.1</b> "
                  "Identify Valcorza's main stakeholders, place them by power and interest, and explain what each expects from the company in "
                  "sustainability (30%). <b>4.2</b> Carry out a materiality analysis and justify the three ESG issues that are most material "
                  "for Valcorza (35%). <b>4.3</b> Propose how Valcorza can turn the circular economy and its sustainability commitments into a "
                  "source of differentiation and not only a cost, with concrete initiatives and targets (35%).",
             answer="<h4>Structure</h4><p>A stakeholder map in four groups with expectations; a materiality analysis on two axes with three "
                    "issues; three initiatives with targets and how each creates value.</p>"
                    "<h4>4.1 Stakeholders</h4><p>The power and interest map places each stakeholder in one of four groups: manage closely (high "
                    "power, high interest), keep satisfied, keep informed, monitor.</p>" + T([
                        ["Supermarket chains", "Manage closely", "Carbon footprint from 2028, stable supply, price"],
                        ["Cooperatives and growers", "Manage closely", "A floor price, technical help, a buyer that keeps its word"],
                        ["Family shareholders", "Manage closely", "Survival, dividends, succession; Joaquín wants stable income"],
                        ["Banks", "Keep satisfied", "Debt under 3.5 times EBITDA"],
                        ["US importers and consumers", "Keep satisfied", "Origin, traceability, credible sustainability claims"],
                        ["Employees", "Keep informed", "Jobs in Mengíbar, fair bonuses"],
                        ["Local community and water authority", "Monitor", "Water use, rural employment"],
                    ], ["Stakeholder", "Group", "What they expect"]) +
                    "<h4>4.2 Materiality</h4><p>A materiality analysis crosses the importance of each issue for stakeholders with its impact on "
                    "the business (double materiality: the firm's impact on the world and the world's impact on the firm). The three most "
                    "material issues:</p><ol>"
                    "<li><b>Water and climate resilience of supply</b>: the drought cut EBITDA from €15.2m to €4.0m; water rights were halved.</li>"
                    "<li><b>Traceability and responsible sourcing</b>: the Chicago importer was lost for lack of it; growers' income decides "
                    "whether they keep their word.</li>"
                    "<li><b>Carbon and packaging</b>: the chains will ask for the footprint of each product from 2028; without data Valcorza "
                    "loses tenders.</li></ol>"
                    "<p>Less material: the solar farm (it lowers the family's emissions but has nothing to do with the oil business).</p>"
                    "<h4>4.3 Sustainability as differentiation</h4><ul>"
                    "<li><b>Circular economy: residues become a business.</b> Leaves and pomace now sold at low prices become polyphenol extracts "
                    "with the Granada start-up (45% margin). Target: 100% of leaves and pomace with a use of value by 2029.</li>"
                    "<li><b>Water-efficient, traceable groves.</b> The agronomists of option B help the four cooperatives cut water use and "
                    "certify origin; the oil is sold in the United States with a verified grove and water story. Target: 25,000 t traceable "
                    "from 2027, water per kilo of oil 20% lower by 2030.</li>"
                    "<li><b>Carbon data before the chains ask.</b> Footprint of every product measured in 2027, a year before the chains "
                    "require it: a reason to win, not lose, the next tender.</li></ul>"
                    "<p class=\"reco\">Sustainability pays when it is tied to the advantage: here it secures supply, earns a premium abroad and "
                    "protects private-label contracts. Report it with verified data, or it becomes greenwashing.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Vertical integration and transaction costs",
             stem="Taking into account the drought and the two supply proposals on the table: <b>5.1</b> Identify the model learned in the "
                  "course that explains when a company should integrate an activity vertically, explain it and the options between market "
                  "and hierarchy (30%). <b>5.2</b> Evaluate options A and B with the figures of Exhibit 2: for A, the annual saving at the "
                  "2019–2026 average price, the payback, the result in 2019 and in 2024, and the effect on the banks' limit; for B, its annual "
                  "cost and the effect of the cap in 2024 and of the floor in 2019 (45%). <b>5.3</b> Recommend a supply strategy and explain "
                  "what each option really buys Valcorza (25%).",
             answer="<h4>Structure</h4><p>Transaction cost theory and the range from market to integration; option A in numbers, option B in "
                    "numbers; a recommendation that says what is being bought.</p>"
                    "<h4>5.1 The model: transaction costs</h4><p>Every market transaction has costs: searching, negotiating, contracting, "
                    "monitoring and enforcing. A firm should integrate an activity when these costs exceed the internal costs of running it "
                    "itself, which happens when the assets are specific, uncertainty is high and transactions are frequent. Between the spot "
                    "market and full integration lie hybrids: long-term contracts, alliances, minority stakes and joint ventures. Owning the "
                    "olive grove would be <b>backward</b> integration.</p><p>For Valcorza uncertainty is extreme (the price multiplied by 3.3 "
                    "in five years), transactions are constant, and the specific asset is traceable single-estate oil. Both arguments call for "
                    "leaving the pure spot market; the question is how far.</p>"
                    "<h4>5.2 The two options in numbers</h4>" + WORK(
                        STEP("Option A: saving and payback", "Own oil at €3.9/kg against buying at the 2019–2026 average of €4.4/kg, on "
                             "14,000 t (14 million kilos).",
                             calc=["Saving per year: (4.4 − 3.9) × 14 = 7.0 €m",
                                   "Payback: 52 / 7.0 = 7.4 years"]),
                        STEP("Option A in a cheap and an expensive year", "The same comparison at the 2019 and 2024 prices.",
                             calc=["2019: (2.4 − 3.9) × 14 = −21.0 €m",
                                   "2024: (7.9 − 3.9) × 14 = 56.0 €m",
                                   "Share of needs covered: 14 / 62 = 23%"]),
                        STEP("Option A and the banks' limit", "Debt after paying €52m, over 2026 EBITDA.",
                             calc=["Debt allowed: 3.5 × 17.0 = 59.5 €m",
                                   "Net debt with A: 40 + 52 = 92 €m",
                                   "Ratio with A: 92 / 17.0 = 5.4 times"],
                             r="A breaks the banks' limit by far: €92m against €59.5m allowed."),
                        STEP("Option B: cost and effect", "Premium of €0.10/kg on 25,000 t plus €1.2m of agronomists and software; cap and "
                             "floor against the 2024 and 2019 prices.",
                             calc=["Cost per year: 0.10 × 25 + 1.2 = 3.7 €m",
                                   "Cap in 2024: (7.9 − 5.6) × 25 = 57.5 €m saved",
                                   "Floor in 2019: (3.2 − 2.4) × 25 = 20.0 €m paid",
                                   "Share of needs covered: 25 / 62 = 40%"],
                             r="B covers 40% of needs with no capital, and in a year like 2024 would have saved €57.5m, more than three "
                               "years of EBITDA.")) +
                    "<ul><li><b>A</b> saves €7.0m in an average year and pays back in 7.4 years, but loses €21.0m in a cheap year, covers "
                    "23% of needs, and a drought hits its own irrigated trees too. Farming is a new capability with high internal costs, and "
                    "trees that last 50 years are the least reversible asset possible.</li>"
                    "<li><b>B</b> costs €3.7m a year: insurance with a band of prices, almost twice A's volume and traceability. Its risk is "
                    "opportunism: cooperatives breaking the cap in a year like 2024, which the floor, the agronomists and the penalties "
                    "reduce.</li></ul>"
                    "<h4>5.3 Recommendation</h4><p class=\"reco\">Choose <b>B</b>, a hybrid, now. Both options buy <b>insurance against price "
                    "and supply risk</b>, not profit: A buys ownership and rigidity with debt Valcorza cannot carry (5.4 times against 3.5); B "
                    "buys a band of prices for 40% of needs, the traceable oil the export business needs and loyalty from the growers. Keep "
                    "the remaining 60% partly on the spot market to profit from cheap years. Revisit A only later, as a minority stake in a "
                    "cooperative mill, never above the debt limit.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="BCG matrix, industry life cycle and Ansoff",
             stem="Considering Valcorza's portfolio of businesses and the growth options on the table: <b>6.1</b> Place Valcorza's four "
                  "businesses in the BCG matrix, calculating market growth and relative market share with the data of Exhibit 1, and explain "
                  "the role each should play (35%). <b>6.2</b> Identify the stage of the industry life cycle of the Spanish olive-oil market, "
                  "the export market and olive cosmetics, with evidence (25%). <b>6.3</b> Classify the five growth options of Exhibit 2 in "
                  "Ansoff's matrix, distinguishing related from unrelated diversification, and rank them by gross profit added per euro "
                  "invested within the banks' limit (40%).",
             answer="<h4>Structure</h4><p>Market growth and relative share computed, then the four businesses on the matrix with a role each; "
                    "the life-cycle stage of three markets; Ansoff with a ranking in numbers and the debt limit.</p>"
                    "<h4>6.1 The BCG matrix</h4><p>The BCG matrix places each business by market growth (vertical axis) and relative market "
                    "share, its share over its largest rival's (horizontal axis, cut at 1): Stars, Cash cows, Question marks and Dogs. It shows "
                    "where cash is generated and where it should be invested.</p>" + WORK(
                        STEP("Size of the branded and private-label markets", "Household consumption times the share of each (Exhibit 1).",
                             calc=["Branded 2019: 400 × 48% = 192.0 thousand t",
                                   "Branded 2026: 345 × 39% = 134.6 thousand t",
                                   "Branded change: 134.6 / 192 − 1 = −30%",
                                   "Private label 2019: 400 × 52% = 208.0 thousand t",
                                   "Private label 2026: 345 × 61% = 210.5 thousand t"],
                             r="The branded market shrinks about 5% a year; private label is flat. Bottled EVOO exports grew 40% in seven "
                               "years, about 5% a year."),
                        STEP("Relative market share", "Valcorza's volume over its largest rival's (Exhibit 1).",
                             calc=["Brand Spain: 16 / 14 = 1.14",
                                   "Private label: 34 / 52 = 0.65",
                                   "Exports: 8 / 60 = 0.13"])) +
                    "<ul><li><b>Valcorza brand in Spain: Cash cow</b> (leader, 1.14; market falling about 5% a year). Role: maintain, cut "
                    "promotions, generate cash (€17.3m of gross profit).</li>"
                    "<li><b>Private label: Dog</b> (0.65; flat market). Role: keep it while it fills the plant, reprice it, do not grow it.</li>"
                    "<li><b>Exports: Question mark</b> (0.13; market growing about 5% a year, Valcorza +14%). Role: invest selectively to "
                    "become a Star in a niche.</li>"
                    "<li><b>Bulk and by-products: Dog</b>, unless the residues feed cosmetics.</li></ul>"
                    "<p class=\"reco\">A balanced portfolio would use the cash cow to fund the export question mark; today the dog takes most "
                    "of the plant and of the bonuses.</p>"
                    "<h4>6.2 Life cycle</h4><ul>"
                    "<li><b>Olive oil in Spain: maturity moving to decline</b>: consumption from 400 to 345 thousand t, private labels at 61%, "
                    "competition on price.</li>"
                    "<li><b>Premium EVOO exports: growth</b>: US imports index 131, world bottled exports 140, Valcorza +14% a year.</li>"
                    "<li><b>Olive cosmetics: introduction moving to growth</b>: €40m to €110m, still small, no dominant design.</li></ul>"
                    "<h4>6.3 Ansoff and the ranking</h4><ul>"
                    "<li><b>G0</b>, private label for a third chain: <b>market penetration</b>.</li>"
                    "<li><b>G1</b>, premium brand in the United States: <b>product development</b> in a market where Valcorza already sells, "
                    "with forward integration into importing.</li>"
                    "<li><b>G2</b>, new formats in Spain: <b>product development</b>.</li>"
                    "<li><b>G3</b>, cosmetics and supplements: <b>related diversification</b> (same raw material and residues, new product "
                    "and new channel).</li>"
                    "<li><b>G4</b>, solar farm: <b>unrelated diversification</b> (no shared resource but the land).</li></ul>" + WORK(
                        STEP("Gross profit added and return per euro", "Extra revenue by 2029 times gross margin, over the investment.",
                             calc=["G1: 40 × 26% = 10.4 €m; 10.4 / 9 = 1.16 per €",
                                   "G2: 12 × 22% = 2.64 €m; 2.64 / 3 = 0.88 per €",
                                   "G3: 10 × 45% = 4.5 €m; 4.5 / 6 = 0.75 per €",
                                   "G4: 2.4 / 28 = 0.09 per €",
                                   "G0: 55 × 5% = 2.75 €m, no investment"]),
                        STEP("The banks' limit", "Room left under 3.5 times EBITDA.",
                             calc=["Room: 3.5 × 17.0 − 40 = 19.5 €m",
                                   "G1 + G2 + G3: 9 + 3 + 6 = 18 €m"])) +
                    "<p class=\"reco\">Rank G1, G2, G3, then G0; leave out G4. G1 to G3 fit within the €19.5m of room; G4 alone (€28m) breaks "
                    "it. G0 adds €2.75m but deepens dependence on the chains: only if it comes with price indexation.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="MIT CISR digital business models",
             stem="Based on the digitalisation models seen in the course and Valcorza's situation in 2027: <b>7.1</b> Explain in detail the "
                  "MIT digitalisation framework and the options within it (25%). <b>7.2</b> Diagnose where each of Valcorza's businesses sits "
                  "today on the dimensions of the model and justify it (35%). <b>7.3</b> Propose a digital evolution for Valcorza consistent "
                  "with the competitive strategy you recommend, and the changes in structure, systems and skills it requires (40%).",
             answer="<h4>Structure</h4><p>The grid and its four models; each business placed with evidence; a path in two steps and what the "
                    "organisation must change, using the 7S as a checklist.</p>"
                    "<h4>7.1 The MIT CISR framework</h4><p>Two dimensions. <b>Knowledge of the end customer</b>: partial (someone else owns the "
                    "relationship) or complete. <b>Business design</b>: value chain (the firm controls its own chain) or ecosystem (it "
                    "coordinates partners that serve the customer). Four models:</p><ul>"
                    "<li><b>Supplier</b> (value chain, partial knowledge): sells through others; pressure to compete on cost.</li>"
                    "<li><b>Omnichannel</b> (value chain, complete knowledge): owns the relationship across physical and digital channels.</li>"
                    "<li><b>Modular producer</b> (ecosystem, partial knowledge): a plug-and-play product for many ecosystems.</li>"
                    "<li><b>Ecosystem driver</b> (ecosystem, complete knowledge): the destination for a customer need, curating third "
                    "parties.</li></ul><p>Models with complete knowledge of the customer tend to grow faster and earn higher margins.</p>"
                    "<h4>7.2 Diagnosis: a supplier almost everywhere</h4>" + WORK(
                        STEP("How much Valcorza sells to customers it knows", "Online shop sales over total revenue, 2026.",
                             calc=["Online share: 1.2 / 310 = 0.4%"],
                             r="99.6% of revenue goes through someone else who owns the customer.")) +
                    "<ul><li><b>Private label: pure Supplier.</b> The chain owns the brand, the shelf and the loyalty data.</li>"
                    "<li><b>Brand in Spain: Supplier with a brand.</b> The consumer knows Valcorza, but the chains hold the data and decide "
                    "promotions.</li>"
                    "<li><b>Exports: Supplier through importers</b>, with a first step to omnichannel: the online shop and the QR pilot on "
                    "200,000 bottles.</li>"
                    "<li><b>Business design: value chain</b>, with a weak link: the ERP records tanks, not groves.</li></ul>"
                    "<p class=\"reco\">Valcorza is a Supplier, the model that ends up competing on cost, exactly where it earns 0.26 €/kg.</p>"
                    "<h4>7.3 The evolution</h4><p>Competitive strategy: <b>focused differentiation on traceable origin</b> in exports and "
                    "premium formats, while keeping private label efficient.</p><ol>"
                    "<li><b>2027–2028, from Supplier to Omnichannel in the premium business</b>: traceability from grove to bottle, a QR on "
                    "every export bottle that shows the grove, the harvest and the grower; own import office in the United States; online shop "
                    "and subscriptions; a customer database. Indicators: share of revenue from known customers, repeat rate.</li>"
                    "<li><b>Private label stays a Supplier, but an efficient one</b>: carbon and origin data delivered digitally into the "
                    "chains' systems, so Valcorza is the easiest bottler to work with. No ecosystem driver ambition: it lacks the scale and "
                    "the customer.</li></ol>"
                    "<p><b>What the organisation must change (7S)</b>:</p><ul>"
                    "<li><b>Structure</b>: an export and premium business unit with its own results, not a corner of the commercial department.</li>"
                    "<li><b>Systems</b>: traceability software linked to the ERP; bonuses on gross profit, not tonnes.</li>"
                    "<li><b>Skills and staff</b>: digital marketing in New Jersey, data, agronomy; a successor to the head of purchasing.</li>"
                    "<li><b>Style</b>: Manuel delegates decisions to the heads of each business.</li></ul>"
                    "<p class=\"reco\">The technology is cheap; the change is organisational, and it is the real test of the plan.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> "
                  "What is your final strategic recommendation to Inés Valcorza for the board meeting of 18 February 2027? Make a qualitative "
                  "and quantitative proposal on the strategic plan that Valcorza should address during the 2027–2030 period, covering supply, "
                  "portfolio and growth, and organisation (80%). <b>8.2</b> Identify the three main risks of your plan and the indicators, "
                  "with targets, that the board should follow every quarter (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence; the diagnosis behind it; the plan on three axes, as the board asked; "
                    "the numbers with their assumptions; then risks and a scorecard.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Secure oil through <b>contracts, not land</b>; make Valcorza a <b>brand of "
                    "traceable origin</b> that grows abroad, funded by the Spanish brand; keep private label efficient but reprice it; say no to "
                    "the estate and the solar farm; and give the company the organisation of a firm that Inés will run.</p>"
                    "<p><b>Diagnosis</b>: an unattractive industry at home (powerful chains, harvest-driven costs), a portfolio where a dog "
                    "brings half the revenue and a question mark earns the best margin, valuable resources that the organisation does not "
                    "exploit, and a debt limit that rules out doing everything.</p><ol>"
                    "<li><b>Supply</b>: option B in 2027 (25,000 t, 40% of needs, floor and cap); the rest on the spot market; Paco Jiménez's "
                    "knowledge written down and a successor hired.</li>"
                    "<li><b>Portfolio and growth</b>: G1 premium brand in the United States, G2 new formats, G3 cosmetics as a staged test "
                    "(€2m first, the rest only if the pharmacy channel works). Private label: no third chain unless the contract indexes the "
                    "price to the bulk price. No estate, no solar farm (unrelated, and it breaks the limit).</li>"
                    "<li><b>Organisation</b>: three business units (brand Spain, private label, export and premium) with their own results; "
                    "bonuses on gross profit; a family protocol and a second independent director; Inés as managing director in 2028 with "
                    "Manuel as chairman.</li></ol>"
                    "<h4>The numbers</h4><p>Assumptions: the options reach the revenue of Exhibit 2 by 2029; the Spanish brand keeps losing 4% "
                    "a year; €4m a year of new overheads (import office, pharmacy sales force); €4m a year of free cash flow to pay down "
                    "debt.</p>" +
                    WORK(
                        STEP("Gross profit added and lost by 2029", "The three options at their margins; the brand loses 4% a year for three "
                             "years, about 12%.",
                             calc=["Options: 10.4 + 2.6 + 4.5 = 17.5 €m",
                                   "Brand Spain gross profit lost: 17.3 × 12% = 2.1 €m",
                                   "Brand Spain revenue lost: 96 × 12% = 11.5 €m"]),
                        STEP("EBITDA and revenue in 2029", "2026 EBITDA plus the options, minus the brand's loss, the cost of B and the "
                             "new overheads.",
                             calc=["EBITDA 2029: 17.0 + 17.5 − 2.1 − 3.7 − 4.0 = 24.7 €m",
                                   "Revenue 2029: 310 + 40 + 12 + 10 − 11.5 = 360.5 €m",
                                   "EBITDA margin: 24.7 / 360.5 = 6.9%",
                                   "Exports 2026: 56 / 310 = 18%",
                                   "Exports 2029: (56 + 40) / 360.5 = 27%"]),
                        STEP("Debt at the peak and in 2029", "Investments of €18m against the banks' limit.",
                             calc=["Peak ratio: (40 + 18) / 17.0 = 3.4 times",
                                   "Net debt 2029: 40 + 18 − 12 = 46 €m",
                                   "Ratio 2029: 46 / 24.7 = 1.9 times"],
                             r="The plan fits, but only just at the peak: investments must be phased (G2 first, G1 €3m a year, G3 in two "
                               "stages).")) +
                    ""
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>Another drought and cooperatives breaking the cap</b>: penalties, the floor in cheap years and the agronomists "
                    "build loyalty; keep 60% of needs flexible.</li>"
                    "<li><b>The US premium launch fails or tariffs rise</b>: release €3m a year and stop if sales miss the milestone.</li>"
                    "<li><b>Succession and key people</b>: Manuel's role and Paco Jiménez's knowledge; family protocol and a successor in "
                    "purchasing in 2027.</li></ul>" + T([
                        ["Financial", "EBITDA; net debt over EBITDA", "€24.7m in 2029; never above 3.2 times after 2027"],
                        ["Customers", "Export share of revenue", "From 18% to 27%"],
                        ["Processes", "Oil under contract and traceable", "40% of needs from 2027; 100% of export bottles with QR"],
                        ["Learning", "Bonuses on gross profit; successor in purchasing", "In place by the end of 2027"],
                    ], ["Perspective", "Indicator", "Target"]) +
                    "<p class=\"reco\">The board should read the indicators every quarter and stop G1 or G3 if they miss two milestones in a "
                    "row.</p>"),
    ],
)

CASES = [VALCORZA]
