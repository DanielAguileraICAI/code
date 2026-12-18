"""New exam-style case qz-n13 (kind="new"): Vireo, a sneaker maker from Elche, written as the last full mock before the final.
It touches the questions that came up most in the course and last year's final: five forces, Bowman and VRIO; PESTEL and SWOT;
BCG with numbers; vertical integration and make or buy; international strategy, CAGE, entry modes and an acquisition; ESG,
greenwashing and the circular economy; MIT CISR; the integrating plan with a scorecard. Statement in the format of the
Termoibérica class case, eight questions in the format of last year's final exam (Veritas). The model answers are written as plain
lines, the way they are typed in the exam's text box. All companies, people and figures are fictitious; every number in a model
answer follows from the statement and its exhibits.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

L = lambda *xs: "<ul>" + "".join("<li>%s</li>" % x for x in xs) + "</ul>"   # one typed line per element


N13 = dict(
    id="qz-n13", kind="new", order=13,
    title="Vireo: sneakers from Elche at a crossroads",
    toc="Vireo (last mock)",
    top=[3, 4, 6, 7, 8, 9, 10],
    meta="The whole course in one case, 10 points, about 3 hours",
    card=dict(sector="Footwear", type="Whole course: strategy, growth, international, sustainability, digital",
              brief="An Elche factory turned sustainable sneaker brand sells more every year but earns less; its “carbon neutral” "
                    "claim has just become illegal and three ways into the United States await a decision.",
              ask="What should Vireo be in 2030, and which of the proposals on the board's table should it accept?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Vireo case, fictitious teaching case",
             title="Vireo: sneakers from Elche at a crossroads", sub="Case on competitive strategy, growth, sustainability and digital business models"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Vireo: from a workshop for others to a brand of its own</h4>",
        "<p>Vicente Pastor opened Calzados Pastor in Elche, the capital of Spanish footwear, in 1979. For thirty years the company made "
        "women's leather shoes for others: first for department stores and, from the 1990s, for the large fashion groups, which sold them "
        "under their own brands. By 2008 it made 1.6 million pairs a year with 600 workers. It had no brand, did not know who wore its shoes "
        "and earned a net margin of 3%. In 2009 two of its three customers moved their orders to Asia and sales fell 35% in a single year.</p>",
        "<p>That year Laura Pastor, Vicente's daughter, came back to Elche. She was an industrial engineer and had spent six years in product "
        "development at a sportswear multinational in Germany. Her proposal was to stop being only a factory for others and launch a brand: "
        "comfortable urban sneakers, made in Elche, with materials that did less harm. Vireo was launched in 2011 with three models at €95, "
        "sold in 40 multibrand shoe shops in Spain. Laura became chief executive in 2016; Vicente chairs the board, and the family still owns "
        "100% of the company.</p>",
        "<p>Growth came step by step. In 2015 Vireo bought Curtidos Molina, an Elche tannery founded fifty years earlier whose owners had no "
        "successor, for €9 million. Molina was one of the first tanneries in Spain to tan without chrome, a process that uses less toxic "
        "chemicals and produces a softer leather; today it supplies 60% of Vireo's leather and sells the rest to other shoemakers. The online "
        "shop opened in 2017, the first own stores in 2019, the children's line Vireo Mini in 2021 and Segunda Pisada, a repair and resale "
        "service for used Vireo shoes, in 2023. In 2026 Vireo had revenue of €186 million and 1,150 employees, sold 1.25 million pairs of its "
        "own brand in 22 countries, 41% of them outside Spain, and still made 0.9 million pairs a year of private label shoes for three "
        "fashion groups. Its slogan, “Walk lighter”, is printed inside every shoe.</p>",
        "<h4>2. The market: now everyone sells “sustainable” sneakers</h4>",
        "<p>The European sneaker market was worth €28 billion in 2026 and grew 4% a year. Inside it, the segment of sustainable sneakers, "
        "defined by the industry as shoes with at least 50% recycled or bio-based materials and a traceable supply chain, was worth €1.4 "
        "billion and grew 9% a year. Vireo led it with an 8.4% share. Sauvel, a Paris brand founded in 2014 that makes its shoes in Brazil, "
        "held 7.0% and was strong in France and Germany; Nordik Run, from Copenhagen, held 5.5%. The global sportswear giants had launched "
        "eco lines that together held about 30% of the segment, at prices of €100 to €140 and with marketing budgets no specialist could "
        "match. In 2024 the fast-fashion chains launched “conscious” sneakers at €39, with labels such as “eco” and “responsible” and 15% "
        "recycled content. Between 2022 and 2025 some 40 new sustainable brands were launched in Europe, almost all of them making in Asia "
        "and selling only online; by 2026 half had closed. The cost of winning a customer online had risen in Spain from €22 in 2022 to €34 "
        "in 2026.</p>",
        "<p>The channels were changing too. Independent shoe shops, Vireo's first customers, were closing at about 6% a year, and the survivors "
        "bought less and later. Online, the marketplace Modara handled 60% of the multibrand fashion sales of Southern Europe; it charged "
        "brands a 28% commission and asked them to fund part of its discount campaigns. A 2025 survey of Spanish consumers found that 33% "
        "would pay 20% more for sneakers whose sustainability was verified by an independent third party, that 61% could not tell a real "
        "environmental claim from a vague one, and that 44% of people under 30 had bought second-hand clothes or shoes in the previous year. "
        "Leather had become 18% dearer between 2024 and 2026, pushed by cattle prices and by the European rules against deforestation, which "
        "cover leather and apply to large operators from the end of 2026.</p>" + T([
            ["Retail price of the core model", "€119", "€135", "€125", "€100 to €140", "€39"],
            ["Where it is made", "Elche, Spain", "Brazil", "Portugal", "Asia", "Asia"],
            ["Share of the sustainable segment", "8.4%", "7.0%", "5.5%", "about 30% together", "Outside the segment"],
            ["Recycled or bio-based materials", "62%", "55%", "58%", "50%", "15%"],
            ["Share of sales made direct", "48%", "60%", "35%", "Not disclosed", "100% (own stores)"],
        ], ["", "Vireo", "Sauvel", "Nordik Run", "Giants' eco lines", "Fast-fashion “conscious” lines"]),
        "<h4>3. Inside Vireo: more sales, less margin</h4>",
        "<p>The Elche factory can make 2.4 million pairs a year; in 2026 it made 2.15 million, 1.25 million for Vireo and 0.9 million of "
        "private label. A pair of Vireo costs €25 in materials and direct labour, and the factory's fixed costs are €14 million a year; "
        "the finance department reports a full cost of €31.5 per pair. The fashion groups pay €40 a pair of private label, which costs €33 "
        "in materials and labour; they pay at 120 days and negotiate the price down by about 3% every year. “Private label is a dog in the "
        "matrix,” says the chief financial officer, Andrés Mira. “We should close it and put everything into Vireo.”</p>",
        "<p>Revenue has grown every year since 2022, but the EBITDA margin has fallen from 13.0% to 9.7% (Exhibit 1). The management team "
        "gives four reasons: dearer leather; Modara's commission and discount campaigns; seven of the 21 own stores, opened in shopping "
        "centres in 2021 and 2022, lose money; and the way the shops are sold to. The 14 sales representatives who serve the multibrand "
        "shops earn a bonus of up to 40% of their salary based on the pairs they place in the shops each quarter. In the last quarter of 2025 "
        "they offered discounts of up to 25% to close orders; in January the shops sold Vireo at 30% off while Vireo's own website sold at "
        "full price. Complaints on social media multiplied, and the share of pairs that shops sold at full price fell from 71% to 58%. The "
        "sales director, Jordi Vidal, defends the system: “If we stop pushing, the shops will give the space to the giants.”</p>",
        "<p>Vireo has 410,000 registered online customers, and 27% of them buy again within twelve months. But the stores run on a different "
        "system: a customer who buys in the Barcelona store is a stranger to the website, and nobody in the company is responsible for "
        "customer data; the six people in marketing spend most of their time buying online advertising. The information Segunda Pisada "
        "collects about which models wear out first, and where, is kept in a spreadsheet in the repair workshop.</p>",
        "<p>The operations director, Tomás Ferri, proposes moving 0.5 million pairs, the whole of Vireo Mini (0.2 million) and 0.3 million "
        "pairs of the simplest adult models, to a partner in São João da Madeira, in Portugal's footwear cluster, which offers €26 a pair "
        "including transport. “We pay €31.5 in Elche and €26 in Portugal: €5.50 a pair, €2.75 million a year.” The works council warns that "
        "120 jobs are at risk, and Laura wonders what “made in Spain” means if part of the range is not.</p>",
        "<h4>4. Sustainability: a claim that no longer holds</h4>",
        "<p>Vireo measures the footprint of its shoes: 7.9 kg of CO2 equivalent per pair, against an industry average of 13.6, with 62% "
        "recycled or bio-based materials and chrome-free leather. Since 2022 its boxes and website say “Carbon neutral sneakers”: Vireo buys "
        "forest carbon credits for €0.9 million a year to offset the emissions it does not avoid. The sustainability manager, Nuria Gil, has "
        "warned the management team that the European directive on empowering consumers for the green transition has applied since 27 "
        "September 2026 and bans claims that a product is climate neutral because its emissions are offset, as well as generic environmental "
        "claims that cannot be proved. 180,000 boxes in the warehouses and the whole website still carry the claim, and a consumer association "
        "has already reported two fast-fashion chains to the authorities.</p>",
        "<p>The tannery is the other weak spot. It uses 48 litres of water per square metre of leather, against 30 in the best European "
        "tanneries, in a province where droughts are increasingly frequent; in 2025 an inspection found one wastewater discharge above the "
        "legal limits and fined it €120,000. An upgrade costing €4 million would bring consumption down to 28 litres. Vireo is not obliged to "
        "publish a sustainability report, but its two largest retail customers will require an audited one from 2027.</p>",
        "<p>Segunda Pisada buys back used Vireo shoes for a €20 voucher. In 2026 it took back 70,000 pairs: 52,000 were refurbished and resold "
        "at an average of €62, and 18,000 were ground into granules for new soles. It also repaired 26,000 pairs for customers at €30 each. "
        "Its revenue was €4 million, with a loss. European rules adopted in 2025 require every member state to set up extended producer "
        "responsibility for textiles and footwear by 2028: brands will pay a fee for every pair they put on the market, lower for products "
        "that last longer and can be repaired.</p>",
        "<h4>5. Three proposals and a board meeting</h4>",
        "<p>The United States market for sustainable sneakers is about three times the European segment. Vireo already sells €1.2 million "
        "there through its website, shipped from Spain, with returns of 28% (14% in Europe), import duties of 15% on European footwear since "
        "2025 and a cost of winning a customer online of €61. The international director, Marc Dubois, has studied three ways in (Exhibit 4): "
        "an exclusive ten-year contract with Brookfield Footwear, a distributor that serves 900 shops; an own subsidiary with an online shop, "
        "a warehouse in New Jersey and two stores in New York; or buying Trailmark, a Portland brand founded in 2016 that sells online and "
        "makes its shoes in Vietnam, whose founders ask €70 million. To finance the United States, a private equity fund has offered €40 "
        "million for 30% of Vireo.</p>",
        "<p>The digital director, Irene Sanz, wants to go further. Her project, Vireo Circular, would open the Segunda Pisada website to other "
        "sustainable brands, which would sell their own second-hand shoes and repair services there while Vireo kept a 15% commission on each "
        "sale. The platform would cost €6 million and, according to her plan, would reach €30 million of sales by 2030 with 40 brands. Twelve "
        "small brands have shown interest; Sauvel has refused: “We will not sell through a competitor.”</p>",
        "<p>On 16 March 2027 Laura Pastor will present the 2027-2030 plan to the board. On the table are the three options for the United "
        "States and the fund's offer, Vireo Circular, the closure of private label and the move to Portugal, the sales bonus and the claim on "
        "180,000 boxes. Her father has given her his view: “We were a factory for others for thirty years. I don't want us to become a brand "
        "made by others.” Laura has her own: “Our sustainability is our difference. If it isn't true, we have nothing.”</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Vireo's main figures, 2022 to 2026 (€ million unless stated)", html=T([
            ["Revenue", "132", "148", "163", "177", "186"],
            ["EBITDA", "17.2", "19.0", "19.6", "18.9", "18.0"],
            ["EBITDA margin", "13.0%", "12.8%", "12.0%", "10.7%", "9.7%"],
            ["Net profit", "8.9", "9.6", "9.1", "7.8", "6.6"],
            ["Net debt", "12", "9", "15", "24", "31"],
            ["Own-brand pairs sold (million)", "0.82", "0.94", "1.06", "1.16", "1.25"],
            ["Employees", "880", "960", "1,040", "1,110", "1,150"],
        ], ["", "2022", "2023", "2024", "2025", "2026"], num=(1, 2, 3, 4, 5))),
        dict(title="Exhibit 2. Business units in 2026", html=T([
            ["Vireo Urban (adult sneakers)", "118", "+12%", "Sustainable sneakers, Europe, €1.4bn", "+9%", "8.4%", "7.0% (Sauvel)", "15%"],
            ["Vireo Mini (children)", "17", "+21%", "Sustainable children's footwear, Europe, €1.4bn", "+11%", "1.2%", "9.6%", "2%"],
            ["Private label for fashion groups", "36", "−6%", "Contract manufacturing of shoes, Spain, €1.2bn", "−2%", "3.0%", "12%", "1.2%"],
            ["Tannery, sales to other shoemakers", "11", "+1%", "Chrome-free leather, Spain, €61m", "+1%", "18%", "12%", "14%"],
            ["Segunda Pisada (repair and resale)", "4", "+60%", "Second-hand and repair of footwear, Spain, €160m", "+25%", "2.5%", "20%", "−10%"],
        ], ["Unit", "Revenue €m", "Unit growth", "Its market", "Market growth", "Vireo's share", "Largest rival's share", "EBITDA margin"]) +
            "<p>The European footwear market as a whole grows 4% a year. Unit margins include each unit's share of the factory's fixed costs; "
            "central costs not allocated to any unit were €1.6 million in 2026.</p>"),
        dict(title="Exhibit 3. Vireo brand sales by channel, 2026 (Urban and Mini, €135 million)", html=T([
            ["Multibrand shoe shops", "38%", "42%", "−4%", "14 sales representatives; bonus on pairs placed in shops"],
            ["Marketplaces (mostly Modara)", "14%", "38%", "+18%", "28% commission; discount campaigns co-funded"],
            ["Own online shop", "30%", "64%", "+24%", "410,000 registered customers; 27% buy again within a year"],
            ["Own stores (21)", "18%", "66%", "+6%", "Margin before store costs; 7 stores lose money"],
        ], ["Channel", "Share of brand sales", "Gross margin", "Growth 2026", "Notes"])),
        dict(title="Exhibit 4. Three ways into the United States, as presented by the international director", html=T([
            ["Investment by Vireo", "None", "€22m over 3 years", "€70m asked for 100%"],
            ["Revenue for Vireo in year 3", "€16.2m (45% of €36m retail sales)", "€25m", "€44m today (Trailmark)"],
            ["EBITDA margin in year 3", "12%", "8% (14% from year 5, on €40m)", "8% today (€3.5m)"],
            ["Control of brand, price and customer data", "Low: the distributor sets the shops and the price", "Full", "Full, but of another brand"],
            ["Time to reach the market", "6 months", "18 months", "Immediate"],
            ["Other conditions", "10-year exclusivity for the whole country", "Learning curve; break-even in year 4", "Made in Vietnam; synergies €3m a year before tax"],
        ], ["", "A. Distributor (Brookfield)", "B. Own subsidiary", "C. Buy Trailmark"]) +
            "<p>Listed footwear companies trade at about 11 times EBITDA. Vireo values money at a 10% cost of capital; the tax rate is 25%. "
            "The private equity fund offers €40 million for 30% of Vireo's shares.</p>"),
        dict(title="Exhibit 5. Sustainability and Segunda Pisada, 2026", html=T([
            ["Carbon footprint per pair", "7.9 kg CO2e", "Industry average 13.6 kg"],
            ["Recycled or bio-based materials", "62%", "Segment minimum 50%"],
            ["Carbon credits bought", "€0.9m a year", "Basis of the “Carbon neutral” claim on boxes and website"],
            ["Tannery water per m² of leather", "48 litres", "Best European tanneries 30; after a €4m upgrade, 28"],
            ["Pairs taken back for a €20 voucher", "70,000", "52,000 refurbished and resold at €62; 18,000 ground for soles"],
            ["Pairs repaired for customers", "26,000", "At €30 each"],
            ["Own-brand pairs sold", "1.25 million", ""],
        ], ["Indicator", "Vireo 2026", "Reference"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy, Bowman and VRIO",
             stem="Taking into account the competitive environment in which Vireo operates in 2027: <b>1.1</b> To evaluate the competitive "
                  "situation of the sustainable sneaker segment in Europe, identify the most suitable model learned in the course, explain it and "
                  "apply it, concluding on its attractiveness for Vireo (40%). <b>1.2</b> Identify the competitive strategy Vireo has followed "
                  "since 2011, place it on Bowman's strategy clock and explain which decisions of 2025 to 2027 put it at risk (30%). <b>1.3</b> "
                  "Apply the VRIO model to two of Vireo's resources, the tannery and its customer data: which one gives a sustained competitive "
                  "advantage, which one does not, and why? (30%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>Three parts: one line per force and a verdict; the strategy named in the first line "
                    "with three pieces of evidence and the risks; one VRIO line per resource with the outcome.</p>"
                    "<h4>1.1 Five forces</h4><p><b>Porter's five forces explain how much of the value an industry creates its firms can keep. "
                    "The sustainable sneaker segment is moderately attractive: it grows 9% a year, but rivalry and the power of the channels are "
                    "high; it is attractive only for a brand whose difference can be proved.</b></p>" + L(
                        "<b>Rivalry: high.</b> Vireo 8.4%, Sauvel 7.0%, Nordik Run 5.5% and the giants' eco lines about 30% with huge marketing; "
                        "growth of 9% softens it a little.",
                        "<b>Threat of entry: medium.</b> 40 new brands in 2022 to 2025 (production outsourced to Asia, online sales), but half "
                        "closed: the cost of a customer rose from €22 to €34 and a verified supply chain is hard to build.",
                        "<b>Substitutes: medium.</b> Second-hand shoes (44% of under-30s buy second-hand) and the €39 “conscious” lines for "
                        "buyers who cannot tell the difference (61%).",
                        "<b>Buyer power: high.</b> Consumers switch at no cost; Modara holds 60% of online multibrand sales and takes 28% plus "
                        "discounts; the shops that survive buy less and later.",
                        "<b>Supplier power: medium.</b> Leather 18% dearer and the deforestation rules, but Vireo's own tannery covers 60% of "
                        "its leather.") +
                    "<p class=\"reco\">Conclusion: an attractive segment for a differentiated leader that controls its supply and its customer; "
                    "unattractive for a brand that depends on intermediaries and cannot prove its claims. Vireo needs to move towards the first.</p>"
                    "<h4>1.2 Competitive strategy</h4><p><b>Vireo follows a focused differentiation strategy: a niche (urban buyers who want "
                    "comfortable and sustainable shoes) served with something the rest cannot easily offer. On Bowman's clock it is "
                    "differentiation (route 4), with a price close to the giants' and above the mass market.</b></p>" + L(
                        "<b>Evidence 1:</b> 62% recycled or bio-based materials and chrome-free leather from its own tannery.",
                        "<b>Evidence 2:</b> made in Elche, 7.9 kg CO2e per pair against an average of 13.6.",
                        "<b>Evidence 3:</b> €119 against €39 for fast fashion and €100 to €140 for the giants; leader of the segment with 8.4%.",
                        "<b>Risk 1, price:</b> the sell-in bonus led to 25% discounts and 30%-off sales; full-price sell-through fell from 71% to 58%.",
                        "<b>Risk 2, the difference itself:</b> the “carbon neutral” claim is now illegal, and moving pairs to Portugal weakens "
                        "“made in Elche”.") +
                    "<p class=\"reco\">Conclusion: the strategy is right, but these decisions push Vireo towards the middle of the clock, with "
                    "discounts that erode the premium and a difference that can no longer be proved: the risk of being stuck in the middle.</p>"
                    "<h4>1.3 VRIO</h4><p><b>The tannery gives a sustained competitive advantage; the customer data is an advantage Vireo owns but "
                    "does not exploit, because the company is not organised to use it.</b></p>" + L(
                        "<b>Tannery: valuable yes</b> (softer, less toxic leather, 60% of supply in a market with leather 18% dearer); <b>rare yes</b> "
                        "(18% of Spanish chrome-free leather, the leader); <b>hard to imitate yes</b> (fifty years of know-how, permits, path "
                        "dependence); <b>organised yes</b> (integrated with design and the factory) → <b>sustained advantage</b>, as long as it "
                        "fixes its water (48 litres against 30).",
                        "<b>Customer data: valuable yes</b> (410,000 customers, 27% repeat, 70,000 pairs a year of wear data); <b>rare yes</b> "
                        "against shops and marketplaces; <b>hard to imitate, medium</b>; <b>organised no</b>: stores and web on different systems, "
                        "nobody responsible for the data, Segunda Pisada's data in a spreadsheet → <b>unused advantage</b>.") +
                    "<p class=\"reco\">Conclusion: Vireo should protect the tannery and organise the data: one customer identity across stores "
                    "and web, an owner of the customer data and indicators that use it.</p>"
                    "<h4>Where marks are lost</h4>" + L("Listing the forces without the verdict on attractiveness.",
                                                        "Calling the strategy “cost leadership” because the price is lower than Sauvel's: €119 is far above the mass market.",
                                                        "Answering the O of VRIO about the resource (“the data is good”) instead of the company (“nobody owns it, two systems”).")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL, SWOT and cross SWOT",
             stem="Taking into account the environment in which Vireo operates: <b>2.1</b> Apply the PESTEL model to Vireo's environment in "
                  "2027, rating each factor as an opportunity or a threat, and identify the two that matter most (40%). <b>2.2</b> Elaborate a "
                  "SWOT diagnosis of Vireo at the current moment (40%). <b>2.3</b> From the SWOT, derive one offensive strategy (strengths with "
                  "opportunities) and one defensive strategy (weaknesses against threats) (20%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>Six PESTEL lines with a rating, then the two that matter; a SWOT with three or "
                    "four points per quadrant and a figure in each; two cross strategies of one line each.</p>"
                    "<h4>2.1 PESTEL</h4><p><b>PESTEL analyses the six macro-environmental forces a company cannot control but must adapt to. For "
                    "Vireo the environment rewards proven sustainability and punishes vague claims: the legal and social factors matter most.</b></p>" + L(
                        "<b>Political (opportunity):</b> extended producer responsibility for footwear by 2028, with lower fees for shoes that "
                        "last and can be repaired; United States duties of 15% are a threat for the American plan.",
                        "<b>Economic (threat):</b> leather 18% dearer, the cost of a customer up from €22 to €34, and households that still "
                        "compare prices with €39 sneakers.",
                        "<b>Social (opportunity):</b> 33% would pay 20% more for verified sustainability, 44% of under-30s buy second-hand; but "
                        "61% cannot tell real claims from vague ones.",
                        "<b>Technological (opportunity):</b> traceability and product data, recycling of soles, online sales and resale platforms.",
                        "<b>Ecological (threat and opportunity):</b> droughts in Alicante against a tannery that uses 48 litres per m²; climate "
                        "concern that favours low-footprint products (7.9 kg against 13.6).",
                        "<b>Legal (threat now, opportunity later):</b> the EU consumer directive bans offset-based “climate neutral” claims since "
                        "September 2026; the deforestation rules cover leather from the end of 2026.") +
                    "<p class=\"reco\">The two that matter most: legal (Vireo's own claim is now illegal, but the same rules punish the fast-fashion "
                    "chains' vague claims) and social (a third of buyers pay more for verified sustainability). Together they turn proof into the "
                    "source of the premium.</p>"
                    "<h4>2.2 SWOT</h4>" + L(
                        "<b>Strengths:</b> leader of the segment (8.4%); own chrome-free tannery (60% of leather); footprint 7.9 kg against 13.6; "
                        "made in Elche; 410,000 online customers; Segunda Pisada as an early circular service.",
                        "<b>Weaknesses:</b> EBITDA margin down from 13.0% to 9.7%; net debt up from €12m to €31m; discounts driven by the sales "
                        "bonus (full-price sell-through 58%); 7 of 21 stores lose money; customer data not organised; an illegal claim on 180,000 boxes.",
                        "<b>Opportunities:</b> segment growing 9%; a premium of 20% for verified sustainability; producer responsibility rewarding "
                        "repair; second-hand among the young; a United States market three times the European segment.",
                        "<b>Threats:</b> the giants' eco lines (30%) and €39 “conscious” sneakers; Modara's power (28% plus discounts); dearer leather "
                        "and deforestation rules; droughts against the tannery; 15% duties in the United States.") +
                    "<h4>2.3 Cross SWOT</h4>" + L(
                        "<b>Offensive (strengths with opportunities):</b> turn the verified footprint and the tannery into a third-party verified "
                        "claim and a product passport, to capture the 33% who pay more and leave the vague claims behind.",
                        "<b>Defensive (weaknesses against threats):</b> stop the discounts (bonus on full-price sales, not on pairs placed) and "
                        "shift sales to its own channels, to defend the margin against Modara and the giants.") +
                    "<h4>Where marks are lost</h4>" + L("Putting internal facts (the tannery, the bonus) in the PESTEL: it is the macro environment only.",
                                                        "A SWOT with no figures, or opportunities that are not linked to the PESTEL just written.",
                                                        "Writing recommendations inside the SWOT: they go in 2.3 and in question 8.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="BCG matrix, life cycle and the contribution of private label",
             stem="Regarding Vireo's portfolio of businesses: <b>3.1</b> Place Vireo's five business units in the BCG matrix, showing how each "
                  "axis is calculated, relate them to the industry life cycle and say what the matrix recommends for each (50%). <b>3.2</b> The "
                  "chief financial officer proposes closing private label manufacturing because “it is a dog”. Calculate what private label "
                  "contributes today and what would happen to the factory's cost per pair without it. Do you agree with him? (50%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>The two axes calculated, one line per unit with its quadrant, life cycle stage and "
                    "recommendation; then the contribution of private label and a clear yes or no.</p>"
                    "<h4>3.1 BCG matrix</h4><p><b>The BCG matrix places each business by the growth of its market (vertical axis, split at the "
                    "4% of the European footwear market) and its relative market share, its share over the largest rival's (horizontal axis, split "
                    "at 1). Vireo has one star, one cash cow, two question marks and one dog.</b></p>" + WORK(
                        STEP("Relative market share", "Vireo's share over the largest rival's (Exhibit 2).",
                             calc=["Urban: 8.4 / 7.0 = 1.2", "Mini: 1.2 / 9.6 = 0.125", "Private label: 3.0 / 12 = 0.25",
                                   "Tannery: 18 / 12 = 1.5", "Segunda Pisada: 2.5 / 20 = 0.125"]),
                        STEP("Who earns the money", "Revenue × EBITDA margin, then the central costs.",
                             calc=["Urban: 118 × 0.15 = 17.7 €m", "Mini: 17 × 0.02 = 0.34 €m", "Private label: 36 × 0.012 = 0.43 €m",
                                   "Tannery: 11 × 0.14 = 1.54 €m", "Segunda Pisada loss: 4 × 0.10 = 0.4 €m",
                                   "Units: 17.7 + 0.34 + 0.43 + 1.54 − 0.4 = 19.61 €m", "Group: 19.61 − 1.6 = 18.01 €m"],
                             r="Urban earns 90% of the units' EBITDA (17.7 of 19.6).")) + L(
                        "<b>Urban: star</b> (growth 9%, relative share 1.2). Growth stage. Invest to keep the leadership.",
                        "<b>Tannery: cash cow</b> (growth 1%, relative share 1.5). Maturity. Keep it efficient and use its cash, but fund the water "
                        "upgrade: it is also the source of Urban's difference.",
                        "<b>Mini: question mark</b> (growth 11%, relative share 0.125). Growth stage. Invest selectively or leave: it earns 2%.",
                        "<b>Segunda Pisada: question mark</b> (growth 25%, relative share 0.125). Introduction. Invest only if it supports the brand "
                        "and producer responsibility, not as a business on its own yet.",
                        "<b>Private label: dog</b> (market −2%, relative share 0.25). Decline. The matrix says harvest or divest.") +
                    "<h4>3.2 Should private label close?</h4>" + WORK(
                        STEP("Contribution of private label", "Price minus variable cost, times the pairs made.",
                             calc=["Per pair: 40 − 33 = 7 €", "Total: 7 × 0.9 = 6.3 €m a year", "Share of EBITDA: 6.3 / 18.0 = 35%"]),
                        STEP("Fixed cost per pair in Elche", "The factory's €14m, spread over all pairs, with and without private label.",
                             calc=["Today: 14 / 2.15 = 6.51 € a pair", "Without private label: 14 / 1.25 = 11.2 € a pair",
                                   "Full cost of a Vireo pair today: 25 + 6.51 = 31.51 €",
                                   "Without private label: 25 + 11.2 = 36.2 €"]),
                        STEP("When Vireo needs the capacity", "Own brand growing about 10% a year; private label fills what is left.",
                             calc=["Own pairs in 2028: 1.25 × 1.1 × 1.1 = 1.5125 million",
                                   "Free capacity then: 2.4 − 1.5125 = 0.8875 million"],
                             r="From 2028 private label no longer fits whole: it must shrink as the brand grows.")) +
                    "<p class=\"reco\">No, I disagree with closing it now. Private label is a dog in the matrix, but it contributes €6.3 million "
                    "to the factory's fixed costs, 35% of the group's EBITDA, and without it every Vireo pair would cost €4.69 more. It should "
                    "be harvested, not closed: keep it as a filler of capacity, refuse the yearly price cuts, and reduce it as Vireo's own pairs "
                    "fill the factory from 2028.</p>"
                    "<h4>Where marks are lost</h4>" + L("Placing units without calculating relative share (share over the largest rival, not over the market).",
                                                        "Following the matrix blindly: a dog that covers fixed costs is not closed while the capacity is idle.",
                                                        "Mixing up EBITDA after allocated costs (0.43) with the contribution that disappears (6.3).")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Vertical integration and the make or buy decision",
             stem="Taking into account Vireo's operations: <b>4.1</b> Explain the vertical integration model and analyse Vireo's current degree "
                  "of integration, backward and forward (40%). <b>4.2</b> Evaluate Tomás Ferri's proposal to move 0.5 million pairs to Portugal: "
                  "check his figure of €2.75 million of savings, identify the arguments for and against and make a recommendation (60%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>The model in two lines and Vireo on both sides of the chain; then the director's "
                    "calculation, the right one, the arguments and a recommendation with a condition.</p>"
                    "<h4>4.1 Vertical integration</h4><p><b>Vertical integration means a company doing itself the stages before it (backward: "
                    "inputs) or after it (forward: distribution and sale) instead of buying them on the market. Vireo is highly integrated on both "
                    "sides, and both integrations support its differentiation.</b></p>" + L(
                        "<b>Backward:</b> own tannery since 2015 (60% of its leather, chrome-free) and its own factory in Elche; it buys rubber "
                        "and recycled materials on the market.",
                        "<b>Forward:</b> 48% of brand sales direct (online 30%, own stores 18%), the rest through shops (38%) and marketplaces (14%).",
                        "<b>Why it fits:</b> the tannery secures the scarce input and the difference; direct sales give the best margins (64% and "
                        "66% against 42% and 38%) and the customer data.",
                        "<b>What it costs:</b> €14m of fixed factory costs, stores that lose money (7 of 21), less flexibility when demand changes.") +
                    "<h4>4.2 The move to Portugal</h4>" + WORK(
                        STEP("The director's figure", "Full cost in Elche against the Portuguese price.",
                             calc=["Per pair: 31.5 − 26 = 5.5 €", "On 0.5 million pairs: 5.5 × 0.5 = 2.75 €m"]),
                        STEP("The right comparison", "The €14m of fixed costs stay in Elche; only the variable cost of €25 disappears.",
                             calc=["Per pair: 26 − 25 = 1 € more in Portugal", "On 0.5 million pairs: 1 × 0.5 = 0.5 €m more a year"]),
                        STEP("What happens to the pairs left in Elche", "The same fixed costs over fewer pairs.",
                             calc=["Pairs left: 2.15 − 0.5 = 1.65 million", "Fixed cost per pair: 14 / 1.65 = 8.48 €"],
                             r="Instead of saving €2.75m, Vireo would lose €0.5m a year, unless it cut more than €0.5m of fixed costs.")) + L(
                        "<b>For:</b> flexibility for when the factory is full (from about 2028); a cluster with skilled suppliers close to Spain; "
                        "only worth it if Elche closes a line and saves fixed costs.",
                        "<b>Against:</b> it costs more today; “made in Elche” is part of the difference; 120 jobs and the trust of the works council; "
                        "less control of quality and materials; more transport emissions.") +
                    "<p class=\"reco\">Recommendation: reject the move now; it rests on a full cost that includes fixed costs that do not disappear. "
                    "Use Elche's free capacity first, reduce private label as the brand grows, and revisit a Portuguese partner only for extra "
                    "volume once the factory is full, keeping core models made in Elche.</p>"
                    "<h4>Where marks are lost</h4>" + L("Accepting the €2.75m without asking which costs really disappear.",
                                                        "Giving arguments for and against without a recommendation and its condition.",
                                                        "Forgetting that integration is a means for the strategy: check it against the differentiation.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Internationalisation matrix, CAGE and entry modes into the United States",
             stem="Regarding Vireo's international growth: <b>5.1</b> Using the internationalisation matrix, identify the international "
                  "strategy Vireo follows today and the one it should follow if it enters the United States (30%). <b>5.2</b> Compare the "
                  "distance between Spain and France and between Spain and the United States using the CAGE model (25%). <b>5.3</b> Compare the "
                  "three options for entering the United States in terms of control, resources, speed and risk, value the Trailmark acquisition "
                  "and make a recommendation (45%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>Two pressures and the strategy named; four CAGE lines for each pair of countries; "
                    "one line per option, the acquisition valued, a recommendation.</p>"
                    "<h4>5.1 Internationalisation matrix</h4><p><b>The matrix crosses the pressure to reduce costs with the pressure to adapt "
                    "locally. Vireo follows an international strategy: the same products, made in Elche and sold abroad with little adaptation. "
                    "In the United States it should keep that core and adapt fit, range and channel locally.</b></p>" + L(
                        "<b>Cost pressure: medium.</b> Buyers pay a premium for verified sustainability; Vireo does not compete on €39 prices.",
                        "<b>Adaptation pressure in Europe: low.</b> The same models sell in 22 countries.",
                        "<b>Adaptation pressure in the United States: higher.</b> Returns of 28% against 14% (fit and sizes), different channels, "
                        "15% duties.",
                        "<b>Strategy:</b> international today; for the United States, keep brand, materials and factory standard and adapt "
                        "fit, range and channel, moving towards a transnational logic if a local hub is ever built.") +
                    "<h4>5.2 CAGE</h4>" + L(
                        "<b>Cultural:</b> France close (similar tastes, a market Vireo already serves); United States far (fit, sport "
                        "styles, “made in Spain” means little).",
                        "<b>Administrative:</b> France none (single market, euro); United States 15% duties, different labelling and claim rules.",
                        "<b>Geographic:</b> France one or two days by truck; United States an ocean away, costly returns (28%).",
                        "<b>Economic:</b> France similar income and market; United States three times the segment but a customer costs €61 against €34.") +
                    "<p class=\"reco\">The United States is far on all four dimensions: the size of the market is real, but so is the distance; "
                    "an entry with learning and control beats a fast one.</p>"
                    "<h4>5.3 The three options</h4>" + WORK(
                        STEP("Distributor", "Vireo sells to Brookfield at 45% of retail price.",
                             calc=["Revenue year 3: 36 × 0.45 = 16.2 €m", "EBITDA year 3: 16.2 × 0.12 = 1.94 €m"]),
                        STEP("Own subsidiary", "€22m invested over three years.",
                             calc=["EBITDA year 3: 25 × 0.08 = 2.0 €m", "EBITDA year 5: 40 × 0.14 = 5.6 €m"]),
                        STEP("Trailmark: price and premium", "Asked €70m; comparable companies trade at 11 times EBITDA.",
                             calc=["Price over EBITDA: 70 / 3.5 = 20 times", "Value alone: 3.5 × 11 = 38.5 €m",
                                   "Premium: 70 − 38.5 = 31.5 €m", "Premium in %: 31.5 / 38.5 = 82%"]),
                        STEP("Trailmark: do the synergies pay for it?", "€3m a year before tax, as a perpetuity at 10%.",
                             calc=["After tax: 3 × 0.75 = 2.25 €m a year", "Present value: 2.25 / 0.10 = 22.5 €m",
                                   "Value to Vireo: 38.5 + 22.5 = 61 €m", "Value destroyed: 70 − 61 = 9 €m"]),
                        STEP("Trailmark: the debt", "Net debt over EBITDA, today and after paying €70m with debt.",
                             calc=["Today: 31 / 18 = 1.72 times", "After: (31 + 70) / (18 + 3.5) = 4.7 times"])) + L(
                        "<b>A. Distributor:</b> low control (price, shops, data), no resources, fast (6 months), low financial risk but a "
                        "ten-year lock on the whole country.",
                        "<b>B. Subsidiary:</b> full control and the customer data, €22m, slow (18 months, break-even in year 4), market risk.",
                        "<b>C. Trailmark:</b> immediate, but it destroys €9m of value, takes debt to 4.7 times EBITDA and buys a brand made in "
                        "Vietnam that contradicts “made in Elche”.") +
                    "<p class=\"reco\">Recommendation: option B, phased: start with the online shop and the New Jersey warehouse to fix fit and "
                    "returns, add the New York stores only when returns fall, and sell to selected shops without exclusivity. Reject Trailmark, "
                    "and refuse the ten-year exclusive deal.</p>"
                    "<h4>Where marks are lost</h4>" + L("Choosing the acquisition because it is the fastest, without valuing the premium against the synergies.",
                                                        "Comparing the options without the four criteria of the course: control, resources, speed, risk.",
                                                        "A CAGE with only the cultural line.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Double materiality, greenwashing and the circular economy",
             stem="Regarding Vireo's sustainability: <b>6.1</b> Apply the principle of double materiality to Vireo: identify two material "
                  "topics from the impact perspective and two from the financial perspective (30%). <b>6.2</b> Is Vireo's “carbon neutral” claim "
                  "greenwashing? What is the difference between Vireo and the fast-fashion “conscious” lines, and what should Vireo do with its "
                  "claim? (40%). <b>6.3</b> Place Segunda Pisada on the circular economy R-ladder and propose how to move it up, with a target "
                  "for 2030 (30%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>Two lines per perspective; a yes or no on greenwashing in the first line, the "
                    "difference and the fix; each Segunda Pisada activity on its rung, then the target.</p>"
                    "<h4>6.1 Double materiality</h4><p><b>Double materiality asks two questions: how the company affects people and the planet "
                    "(impact, inside out) and how sustainability affects the company's results (financial, outside in). For Vireo the tannery's "
                    "water and the product's footprint are material from both sides.</b></p>" + L(
                        "<b>Impact 1: water and chemicals of the tannery</b>, 48 litres per m² against 30, in a province with droughts, and a "
                        "fine for a discharge above the limits.",
                        "<b>Impact 2: carbon and end of life of 1.25 million pairs a year</b>, 7.9 kg CO2e per pair, and the shoes that end in landfill.",
                        "<b>Financial 1: the claim and the rules</b>, a ban on offset-based claims, 180,000 boxes to relabel and a reputational risk.",
                        "<b>Financial 2: leather and producer responsibility</b>, leather 18% dearer, deforestation rules and a fee per pair from 2028.") +
                    "<h4>6.2 Greenwashing</h4><p><b>Yes, today the claim is greenwashing: “carbon neutral” rests on €0.9m of offsets, not on the "
                    "product, and the EU has banned that kind of claim since September 2026. But Vireo's substance is real, which is exactly what "
                    "separates it from the fast-fashion lines.</b></p>" + WORK(
                        STEP("What Vireo can prove", "Its footprint against the industry average.",
                             calc=["Reduction: 1 − 7.9 / 13.6 = 0.42, 42% lower"]),
                        STEP("Where the offset money would do more", "The tannery upgrade against four years of credits.",
                             calc=["Credits for four years: 0.9 × 4 = 3.6 €m", "Water saved: (48 − 28) / 48 = 0.42, 42% less"])) + L(
                        "<b>Competing with purpose:</b> the change is in the product and the operations (62% recycled, chrome-free, 7.9 kg), "
                        "measured and verifiable.",
                        "<b>Competing through appearance:</b> “eco” and “responsible” labels on 15% recycled content at €39; vague words that cannot be proved.",
                        "<b>Fix:</b> withdraw the claim now (website first, relabel boxes), replace it with a specific, verified one (“7.9 kg "
                        "CO2e per pair, 42% below the industry average, verified by an independent body”), move the offset budget to the tannery, "
                        "and publish the audited report the retailers will require.") +
                    "<p class=\"reco\">Conclusion: greenwashing is a real threat, but the best defence is the same as the best strategy: prove the "
                    "difference instead of announcing it.</p>"
                    "<h4>6.3 R-ladder</h4>" + WORK(
                        STEP("How far Segunda Pisada reaches", "Pairs taken back over own-brand pairs sold.",
                             calc=["Take-back rate: 70,000 / 1,250,000 = 5.6%", "Reused: 52,000 / 70,000 = 74%",
                                   "Revenue: 52,000 × 62 + 26,000 × 30 = 4,004,000 €"])) + L(
                        "<b>R3 Reuse and R5 Refurbish:</b> 52,000 pairs refurbished and resold.",
                        "<b>R4 Repair:</b> 26,000 pairs repaired for customers.",
                        "<b>R8 Recycle:</b> 18,000 pairs ground into granules for soles, the lowest useful rung.",
                        "<b>Move up:</b> R1 Rethink and R2 Reduce, designing shoes to be repaired (soles that can be replaced), which also lowers "
                        "the producer responsibility fee; the repair data, today in a spreadsheet, tells design which models fail.") +
                    "<p class=\"reco\">Target for 2030: take back 15% of the pairs sold (from 5.6%), with at least 80% of them reused or repaired, "
                    "and every new model designed for repair.</p>"
                    "<h4>Where marks are lost</h4>" + L("Saying “it is not greenwashing because Vireo is really sustainable”: the claim, not the company, is judged.",
                                                        "Double materiality with only the impact side.",
                                                        "An R-ladder answer without the rungs named or without a target.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="MIT CISR digital business models and Vireo Circular",
             stem="Based on the digitalisation models seen in the course and Vireo's situation as of 2027: <b>7.1</b> Explain the MIT CISR "
                  "framework of digital business models (20%). <b>7.2</b> Diagnose Vireo's current position using the dimensions of the model, "
                  "justifying it with data from the case (40%). <b>7.3</b> Evaluate Irene Sanz's Vireo Circular proposal: what move in the model "
                  "does it represent, is Vireo ready for it, and what do you recommend? (40%).",
             answer="<h4>Structure (about 18 minutes)</h4><p>The framework in three lines; Vireo on each axis with figures; the proposal as a "
                    "move on the grid, the readiness test and a sequenced recommendation.</p>"
                    "<h4>7.1 The framework</h4><p><b>MIT CISR classifies a company by two questions: how much it knows about its end customer "
                    "(partial or complete) and whether it controls its own value chain or orchestrates an ecosystem where third parties, even "
                    "rivals, sell through it for a fee.</b></p>" + L(
                        "<b>Supplier:</b> value chain, partial knowledge; sells through others; advantage in the product.",
                        "<b>Omnichannel:</b> value chain, complete knowledge; owns the customer across channels; advantage in the experience.",
                        "<b>Modular producer:</b> ecosystem, partial knowledge; a piece that plugs into others' platforms.",
                        "<b>Ecosystem driver:</b> ecosystem, complete knowledge; the destination where others sell; content, experience and "
                        "platform together, the highest growth and margins.") +
                    "<h4>7.2 Vireo today</h4><p><b>Vireo is halfway between supplier and omnichannel: it controls its value chain and sells half "
                    "of its shoes direct, but it does not yet have a complete view of its customer.</b></p>" + WORK(
                        STEP("How much Vireo sells direct", "Own online shop plus own stores (Exhibit 3).",
                             calc=["Direct, % of sales: 30 + 18 = 48", "Through intermediaries, % of sales: 38 + 14 = 52",
                                   "Gross margin gap: 64 − 42 = 22 points"])) + L(
                        "<b>Customer knowledge: partial.</b> 410,000 online customers and 27% repeat, but stores on another system, no single "
                        "identity and nobody owning the data; 52% of sales go through shops and Modara, which keep the customer.",
                        "<b>Business design: value chain.</b> Its own tannery, factory, brand and channels; no third party sells through Vireo.",
                        "<b>Digital advantage:</b> the product (content), with the experience still to be built.") +
                    "<h4>7.3 Vireo Circular</h4><p><b>Vireo Circular is a move towards ecosystem driver: other brands would sell through Vireo and "
                    "Vireo would take a fee. The direction is right, but Vireo is not ready: the model needs complete customer knowledge first.</b></p>" + WORK(
                        STEP("The prize", "15% commission on the sales planned for 2030.",
                             calc=["Commission: 30 × 0.15 = 4.5 €m a year", "Investment over yearly commission: 6 / 4.5 = 1.33 years"]),
                        STEP("How far from the plan", "Brands interested against brands needed.",
                             calc=["Coverage: 12 / 40 = 30%"])) + L(
                        "<b>For:</b> it fits the purpose, the producer responsibility rules and the young buyers of second-hand; data from many "
                        "brands; a fee without stock.",
                        "<b>Against:</b> only 12 of 40 brands, the largest rival refuses, the €4.5m depends on reaching €30m of sales, and Vireo "
                        "cannot yet see its own customers across channels.") +
                    "<p class=\"reco\">Recommendation: first complete omnichannel in 2027-2028 (one customer identity across stores, web and "
                    "Segunda Pisada; an owner of the data; loyalty and repair history), then open Vireo Circular in 2029 with a pilot of the 12 "
                    "brands and a go or no-go at €10m of sales.</p>"
                    "<h4>Where marks are lost</h4>" + L("Calling Vireo an ecosystem driver because it sells online: only its own products pass through it.",
                                                        "Recommending the platform without the number (4.5) and the condition (complete customer view first).",
                                                        "Explaining the four models without placing the company on both axes with evidence.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030, control system and scorecard",
             stem="Integrating question. Based on the business situation described in the case and all the knowledge acquired throughout the "
                  "course: <b>8.1</b> What is your final strategic recommendation to Laura Pastor for 2027 to 2030? Make a qualitative and "
                  "quantitative proposal covering the strategy, the growth path, the portfolio and the decisions on the board's table, with a "
                  "revenue and margin target for 2030 (80%). <b>8.2</b> Explain how Vireo's sales incentive pushes against its strategy, and "
                  "propose the five indicators the board should follow, with their 2030 target (20%).",
             answer="<h4>Structure (about 25 minutes)</h4><p>One line with the recommendation; the strategy; the growth path with Ansoff; one "
                    "line per decision on the table; the numbers of 2030; then the incentive and five indicators with targets.</p>"
                    "<h4>8.1 The plan</h4><p><b>Recommendation: Vireo should remain a focused differentiator and make its difference provable, "
                    "recover its margin through its own channels and enter the United States step by step, without buying growth: €270 million "
                    "of revenue and a 12% EBITDA margin in 2030.</b></p>" + L(
                        "<b>Strategy:</b> focused differentiation built on proof: verified footprint, chrome-free leather, made in Elche, repair.",
                        "<b>Market penetration (Ansoff):</b> grow Urban about 10% a year, shift sales to its own channels (48% to 60% direct), "
                        "close or move the 7 loss-making stores.",
                        "<b>Product development:</b> Mini only if it reaches a 5% margin by 2028; Segunda Pisada as a service of the brand.",
                        "<b>Market development:</b> United States through an own subsidiary, online first (2028), stores later; no Trailmark, no "
                        "ten-year exclusivity.",
                        "<b>Diversification:</b> none; Vireo Circular opens in 2029 only after the customer view is complete.",
                        "<b>Portfolio:</b> invest in Urban (star), keep the tannery (cash cow) and fund its water upgrade, harvest private label "
                        "as the factory fills, decide on Mini in 2028.",
                        "<b>Operations:</b> no move to Portugal while Elche has free capacity.",
                        "<b>Claim:</b> withdraw “carbon neutral” now and replace it with a verified figure; the €0.9m of credits go to the tannery.",
                        "<b>Funding:</b> operating cash flow and debt below 2.5 times EBITDA; the fund's €40m for 30% is not needed for a "
                        "phased entry and would dilute the family.") + WORK(
                        STEP("Revenue in 2030", "Each unit's path (€m).",
                             calc=["Urban, +10% a year: 118 × 1.1 × 1.1 × 1.1 × 1.1 = 172.8",
                                   "Mini, +15% a year: 17 × 1.15 × 1.15 × 1.15 × 1.15 = 29.7",
                                   "Private label, 0.5 million pairs: 0.5 × 40 = 20",
                                   "Total: 172.8 + 29.7 + 20 + 12 + 10 + 25 = 269.5"],
                             r="Tannery €12m, Segunda Pisada €10m and the United States €25m complete the €270m."),
                        STEP("Margin in 2030", "Back to 12% through direct sales, full prices and fewer loss-making stores.",
                             calc=["EBITDA: 270 × 0.12 = 32.4 €m", "Against 2026: 32.4 / 18.0 = 1.8 times"])) +
                    "<h4>8.2 The incentive and the scorecard</h4><p><b>The bonus pays the sales representatives for pairs placed in the shops, so "
                    "it rewards discounts: a control system that measures volume pushes a differentiation strategy towards price.</b></p>" + L(
                        "<b>Effect:</b> 25% discounts to close orders, shops selling at 30% off, full-price sell-through from 71% to 58%, channel "
                        "conflict with Vireo's own website.",
                        "<b>Fix:</b> pay on pairs sold to consumers at full price and on the margin of each shop, not on pairs placed.") + L(
                        "<b>Financial:</b> EBITDA margin from 9.7% to 12%.",
                        "<b>Customer:</b> full-price sell-through in shops from 58% to 75%.",
                        "<b>Customer:</b> repeat purchase within a year from 27% to 35%.",
                        "<b>Internal processes:</b> verified footprint per pair from 7.9 kg to 6.5 kg CO2e.",
                        "<b>Learning and growth:</b> customers with one identity across channels from none to 80%.") +
                    "<p class=\"reco\">Main risks: the United States learning curve (returns, cost of a customer), the shops' reaction to the new "
                    "bonus and a reputational hit while the claim is withdrawn; each has its indicator above.</p>"
                    "<h4>Where marks are lost</h4>" + L("A qualitative plan without numbers for 2030: the question asks for both.",
                                                        "Leaving decisions on the table unanswered (Trailmark, Portugal, private label, the claim).",
                                                        "Indicators without a starting figure and a target.")),
    ],
)

CASES = [N13]
