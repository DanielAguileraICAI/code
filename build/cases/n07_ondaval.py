"""New exam-style case qz-n07 (kind="new"): Ondaval Packaging, a plastic packaging maker under ESG pressure.

The statement follows the format of the course case (Termoibérica); the eight questions follow last year's final exam (Veritas).
All companies, people and figures are fictional. Every number in a model answer follows from the case and its exhibits.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


def reco(t):
    return '<p class="reco">%s</p>' % t


N07 = dict(
    id="qz-n07",
    kind="new",
    order=7,
    title="Ondaval Packaging: plastic under ESG pressure",
    toc="Ondaval Packaging",
    top=[8, 3, 4, 7, 10],
    meta="Sustainability, ESG and corporate strategy, the whole course, 10 points, about 3 hours",
    card=dict(sector="Plastic packaging", type="Sustainability, ESG and corporate strategy",
              brief="A family maker of plastic food packaging from Aragón faces a plastic tax, customers demanding recycled content, scarce recycled resin and a sustainability plan that fell short.",
              ask="Buy recycled resin, build a recycling plant or switch to fibre trays, and how to make the new plan happen?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Ondaval Packaging case, fictitious teaching case",
             title="Ondaval Packaging: plastic under ESG pressure", sub="Case on sustainability, ESG and corporate strategy"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Ondaval Packaging: thin walls, close to the customer</h4>",
        "<p>Ondaval Packaging S.L. makes rigid plastic packaging for food and personal care from five plants in Spain, Portugal and France. It "
        "was founded in 1971 in La Almunia de Doña Godina, in the Jalón valley near Zaragoza, by Mariano Barrachina, a mechanic who began by "
        "injecting plastic crates for the fruit growers of the valley. Fifty-five years later it is a third-generation family company: in 2026 "
        "it had revenue of €240m, 1,150 employees and an EBITDA margin of 12.6%, and it processed 96,000 tonnes of plastic. Since 2021 it has "
        "been run by Elena Barrachina, the founder's granddaughter, a chemical engineer who spent nine years at a multinational consumer goods "
        "company before coming back to the family business.</p>",
        "<p>The company has three business lines (Exhibit 1). PET trays for meat, poultry and fish are the largest, with €100m of revenue; "
        "polypropylene (PP) pots for yoghurts, desserts and fresh cheese bring in €80m; and high-density polyethylene (HDPE) bottles for "
        "shampoos, gels and detergents, €60m. Its customers are large food and personal-care brands and the makers of supermarkets' own-label "
        "products. The top five account for 58% of sales, contracts last one to three years and prices are revised every quarter in line with "
        "the price of resin, which makes up about 60% of the cost of sales.</p>",
        "<p>Ondaval's advantage has always rested on three things. The first is <b>thin walls</b>: its moulds are designed in its own tooling "
        "workshop in Épila, and its packs use about 12% less plastic than the average competitor's for the same strength. The second is "
        "<b>proximity</b>: every plant is less than 150 km from its main customers' factories, samples are ready in 48 hours and deliveries "
        "arrive just in time. The third is <b>relationships</b>: account managers who have dealt with the same buyers for years. Ondaval does "
        "not sell to consumers and its name appears on no shelf. Between 2010 and 2022 this model gave margins above the sector average, around "
        "11%, and paid for two acquisitions: the Leiria plant in Portugal in 2014 and the Montauban plant in France in 2019.</p>",
        "<p>The board has five members, all from the family: Elena; her father, Tomás Barrachina, the chairman; an uncle and two cousins. There "
        "are no independent directors, and 40% of net profit is paid out as dividends every year. “Here we decide around the kitchen table,” "
        "Tomás likes to say.</p>",
        "<h4>2. Plastic under pressure</h4>",
        "<p>Until 2020 the debate about plastic happened in other industries. In five years it reached Ondaval from every side at once.</p>",
        "<p><b>Regulation.</b> Since January 2023 Spain taxes non-reusable plastic packaging at €0.45 per kilo of non-recycled plastic. Ondaval "
        "invoices the tax to its Spanish customers, who take 40,000 of its 96,000 tonnes, and in 2026 the bill came to €15.5m; buyers now "
        "negotiate the tax as hard as the price. The new European packaging regulation requires all packaging to be recyclable by 2030 and sets "
        "minimum recycled content for plastic packaging from that year. Food adds a further hurdle: only recycled plastic from decontamination "
        "processes authorised by the food safety authorities may touch food. In practice that means recycled PET (rPET); there is almost no "
        "food-grade recycled PP or HDPE.</p>",
        "<p><b>Customers.</b> The three largest customers have committed publicly to 30% recycled content in their packaging by 2028 and to "
        "halving their packaging footprint by 2030. They ask each supplier for the carbon footprint of every product and send an annual "
        "sustainability questionnaire scored by a rating agency: Ondaval scored 41 out of 100 in 2026, below two of its rivals. In 2025 a meat "
        "processor moved 9% of its tray volume to a maker of cardboard trays. “It is not the price, it is the story on the shelf,” its buyer told "
        "Ondaval's sales director.</p>",
        "<p><b>Suppliers.</b> Food-grade rPET is scarce. Bottle makers, obliged to use recycled content in drinks bottles, have taken most of the "
        "long-term contracts, and used trays are hard to collect and sort. rPET costs about €1,700 a tonne against €1,300 for virgin PET, a "
        "premium of €400. Ondaval buys it on the spot market from four recyclers; in 2025 two of them failed to deliver for months.</p>",
        "<p><b>Banks and the fund.</b> Ondaval's €80m syndicated loan is renewed in July 2027. The banks offer to turn it into a "
        "sustainability-linked loan: the margin falls by 0.15 percentage points if, by 2029, recycled content reaches 25% and Scope 1 and 2 "
        "emissions fall to 30,000 tonnes of CO2e, and rises by 0.10 points if they do not. At the same time the family is negotiating with "
        "Brezo Impact Partners, a fund specialised in sustainable industry, a €50m capital increase for 30% of the company. Its conditions are "
        "an ESG committee on the board with an independent chair, a double materiality assessment, executive pay linked to ESG targets and a "
        "report verified by a third party. Tomás sees “a stranger at the kitchen table”; Elena sees the money Ondaval needs to invest.</p>",
        "<p><b>Neighbours.</b> In October 2026 a local environmental group, Ríos Vivos, published photos of plastic pellets in a ditch that "
        "drains into the Ebro next to the Tudela plant. The plant manager blamed a spill while a lorry was unloading, but the local press ran "
        "the story for a week, the regional government opened an inspection and a customer asked for an audit of the plant.</p>",
        "<h4>3. Ondaval Circular 2030: four years later</h4>",
        "<p>In 2022 the board approved “Ondaval Circular 2030”, a plan drafted in three months by an external consultancy, with targets for "
        "2026 and 2030 (Exhibit 2). Elena presented it at a customer event and it was well received. Four years on, most indicators are "
        "behind: recycled content reached 14% against 20% planned, renewable electricity 31% against 50%, and pellet incidents rose from three "
        "to five. In November 2026 Elena asked for an internal review. Its findings were blunt.</p>",
        "<p><b>Structure.</b> The plan has a single owner, the sustainability manager Raúl Sancho, who reports to the quality director, has no "
        "budget of his own and cannot ask the plants for anything. Each plant decides its own investments, and the board discussed the plan "
        "once a year.</p>",
        "<p><b>Systems and incentives.</b> Plant managers' bonuses depend entirely on output, scrap and cost per tonne, and purchasing is "
        "measured on the price of resin. Every tonne of rPET raises the cost per tonne, so buying it penalises both. The ERP does not record "
        "the recycled content of each product; the data are gathered by hand in spreadsheets each quarter.</p>",
        "<p><b>Decisions.</b> A twelve-year power purchase agreement (PPA) for renewable electricity waited a year on the board's table. “Twelve "
        "years is longer than any contract we have ever signed,” said Tomás. In the end it was signed for two plants out of five.</p>",
        "<p><b>Skills.</b> Nobody in the company knew how to carry out a life cycle assessment or how food-contact rules apply to recycled "
        "material. The customers' sustainability questionnaires were answered by the sales team.</p>",
        "<p><b>Gaps in the plan.</b> The plan had no target for Scope 3 emissions, which come mostly from producing the virgin resin Ondaval "
        "buys, none for the food safety of recycled material and no capital budget behind any target.</p>",
        "<p>In 2026, for the first time, Ondaval ran a materiality assessment with 140 customers, employees, suppliers, banks, NGOs and "
        "neighbours (Exhibit 2). The company's rule is that an issue is material if it scores 3.5 or more on both axes. One result surprised "
        "the management team: pellet loss scored 3.8 with stakeholders but only 2.4 for its impact on the business.</p>",
        "<h4>4. The decision</h4>",
        "<p>Management has prepared three options to meet customers' and regulators' demands for recycled content. The first is to keep buying "
        "rPET on the market and pay the premium. The second is a recycling plant in a joint venture with Recialsa, a waste-management group "
        "that runs sorting plants in Aragón and Navarra: Ondaval would hold 60%, and from 2029 the plant would turn used trays collected in the "
        "region into 25,000 tonnes a year of food-grade rPET flakes, at a cost €300 a tonne below the market price of rPET, once the "
        "authorities approve its process. The third is a line of moulded-fibre trays, made from wood pulp and sugar-cane fibre, to replace "
        "8,000 tonnes of PET meat trays from 2028. Two meat customers are interested, the equipment supplier offers a €4m pilot line for 1,000 "
        "tonnes before the full investment, and nobody knows the margin yet.</p>",
        T([
            ["Investment (capex)", "None", "€42m (Ondaval's 60%: €25.2m)", "€30m (pilot line: €4m)"],
            ["Available from", "2027", "2029", "2028"],
            ["Recycled content reachable", "22% by 2028, at most", "40% from 2029 (25,000 t from the plant plus today's purchases)", "Not applicable: replaces 8,000 t of PET trays"],
            ["Cost of the material", "€400/t above virgin PET", "€300/t below market rPET", "Fibre; margin unknown"],
            ["What customers get", "Recycled content, slowly", "Recycled content and a closed loop in their region", "A plastic-free tray for part of the range"],
            ["Main risk", "Supply and price of rPET", "Technology, collection of used trays, approval, JV governance", "Unproven margin; fibre does not suit every food"],
        ], ["", "1. Buy rPET on the market", "2. Recycling plant (JV 60/40)", "3. Moulded-fibre trays"]),
        "<p>The board meets on 25 January 2027. The chief financial officer, Javier Lahoz, distrusts the plant and prefers the first option, "
        "which keeps the dividend intact in the year the loan is renegotiated. The sales director, Pilar Ezquerra, wants the fibre line before "
        "more customers move to cardboard. Tomás Barrachina and his brother ask whether all this is necessary, or whether Ondaval could simply "
        "comply with the law and pass the cost on to customers, as it did with the tax. Brezo Impact Partners wants an answer before 31 March. "
        "Elena Barrachina has to present a proposal in three parts:</p>",
        "<ol><li>A diagnosis of Ondaval's competitive position: how these pressures change its industry and whether its advantage still "
        "holds.</li>"
        "<li>A sustainability strategy and an investment decision: which issues are material, which options to take, with the numbers behind "
        "them, and how sustainability becomes a reason for customers to choose Ondaval rather than a cost of staying in business.</li>"
        "<li>An implementation plan: governance, structure, incentives and the indicators with which the board, the banks and the fund will "
        "follow progress.</li></ol>",
        "<p>Elena knows that in 2022 the targets were right and the execution was not. “A second plan that fails,” she wrote in her notes, "
        "“will cost us the customers, the loan and the fund at the same time.”</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Ondaval in figures, 2026: business lines and reference data", html=T([
            ["Revenue (€m)", "100", "80", "60", "240"],
            ["Tonnes processed (thousand)", "38", "30", "28", "96"],
            ["EBITDA margin", "11.5%", "14.0%", "12.5%", "12.6%"],
            ["Market growth in Iberia, volume (yearly, 2022–2026)", "1%", "2%", "4%", "–"],
            ["Ondaval's market share in Iberia", "24%", "14%", "8%", "–"],
            ["Market share of the largest competitor", "16%", "21%", "20%", "–"],
            ["Recycled content", "30%", "2%", "5%", "14%"],
        ], ["", "PET trays (meat and fish)", "PP pots (dairy and desserts)", "HDPE bottles (personal care)", "Total"], num=(1, 2, 3, 4)) +
            "<p>Moulded-fibre food trays in Iberia: a market growing 18% a year, whose leader holds 35%; Ondaval does not take part. Average "
            "price: €2,500 per tonne of packaging. Virgin PET €1,300 per tonne; food-grade rPET €1,700. Emissions: 2.2 t CO2e per tonne of "
            "virgin resin produced, 0.6 t per tonne of recycled resin. Scope 1 emissions (gas, vehicles): 12,000 t CO2e; Scope 2 (purchased "
            "electricity): 25,000 t; a PPA for all five plants would remove 18,000 t of Scope 2 from 2028 with no investment. Spanish plastic "
            "tax: €450 per tonne of non-recycled plastic on the 40,000 t sold in Spain. Syndicated loan: €80m. Net profit 2026: €11m.</p>"),
        dict(title="Exhibit 2. “Ondaval Circular 2030”: plan, results and materiality assessment", html=T([
            ["Revenue (€m)", "221", "250", "240", "–"],
            ["EBITDA margin", "13.8%", "14.0%", "12.6%", "–"],
            ["Recycled content (% of tonnes)", "9%", "20%", "14%", "35%"],
            ["Products designed for recycling (% of references)", "71%", "85%", "78%", "100%"],
            ["Scope 1 and 2 emissions (thousand t CO2e)", "41", "34", "37", "20"],
            ["Renewable electricity", "22%", "50%", "31%", "100%"],
            ["Scope 3 emissions (thousand t CO2e)", "270", "no target", "262", "no target"],
            ["Plastic tax invoiced in Spain (€m)", "16.0", "–", "15.5", "–"],
            ["Pellet-loss incidents reported", "3", "0", "5", "0"],
            ["Accident frequency (per million hours worked)", "14.2", "10.0", "12.8", "5.0"],
            ["Women in management", "18%", "25%", "21%", "35%"],
            ["Customer sustainability rating (0 to 100)", "35", "55", "41", "70"],
        ], ["Indicator", "2023", "Plan 2026", "Actual 2026", "Target 2030"], num=(1, 2, 3, 4)) +
            "<p>Materiality assessment 2026: 140 stakeholders, average scores from 1 to 5.</p>" + T([
            ["A. Recycled content of the packaging", "4.7", "4.6"],
            ["B. Design for recycling", "4.5", "4.2"],
            ["C. Food safety of recycled material", "4.4", "4.5"],
            ["D. Scope 3 emissions (resin production)", "4.2", "3.6"],
            ["E. Energy and Scope 1 and 2 emissions", "3.6", "3.9"],
            ["F. Plastic pellet loss (microplastics)", "3.8", "2.4"],
            ["G. Health and safety in the plants", "3.9", "3.2"],
            ["H. ESG governance (board, executive pay)", "3.0", "3.4"],
            ["I. Diversity in management", "2.8", "2.1"],
            ["J. Relations with neighbouring communities", "2.2", "1.9"],
            ["K. Water use", "1.8", "1.6"],
        ], ["Issue", "Importance to stakeholders (impact on people and planet)", "Impact on Ondaval's business (financial)"], num=(1, 2))),
        dict(title="Exhibit 3. Voices of the organisation (interviews by the CEO, December 2026)", html=T([
            ["Javier Lahoz, chief financial officer", "We make packaging, not waste. A recycling plant ties up €25m for five or six years in a "
             "business we do not know, in the very year we renegotiate the loan."],
            ["Pilar Ezquerra, sales director", "My largest customer has already moved 9% of its trays to cardboard. If we offer a fibre tray, it "
             "stays with us; if we do not, the next 9% goes too."],
            ["Raúl Sancho, sustainability manager", "I send the questionnaires and collect the data in spreadsheets, but nobody owns the targets. "
             "I am the only person whose job this is, and I report to quality."],
            ["Manager of the Tudela plant", "My bonus depends on tonnes, scrap and cost per tonne. Every tonne of rPET makes my cost worse, and "
             "containing pellets costs money that is not in my budget."],
            ["Tomás Barrachina, chairman", "We have complied with every law for fifty-five years. Why should we do more than the law asks, and "
             "let a fund sit at our table to watch us do it?"],
            ["Partner, Brezo Impact Partners", "We do not invest in companies that comply. We invest in those that will win the transition, and "
             "we need to see targets with owners and money behind them."],
            ["Chief executive of Recialsa", "We collect the trays but have no customer for them; Ondaval has the customer but not the material. "
             "Together we close the loop."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and VRIO",
             stem="Taking into account the competitive environment in which Ondaval operates, in 2027: <b>1.1</b> To evaluate the competitive "
                  "situation of the rigid plastic packaging industry in Iberia, identify the most suitable model learned in the course, explain it "
                  "and apply it, concluding on how the pressures described in the case change the attractiveness of the industry (40%). <b>1.2</b> "
                  "Identify the competitive strategy that Ondaval has followed and support it with evidence from the case (25%). <b>1.3</b> Assess "
                  "with the VRIO model whether the sources of Ondaval's advantage still give it a sustainable competitive advantage (35%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 40/25/35: Porter's five forces with a verdict on attractiveness; the generic "
                    "strategy with evidence; a VRIO table of the resources behind the advantage and the conclusion.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profitability an industry allows: "
                    "rivalry, threat of entry, threat of substitutes, and the bargaining power of buyers and of suppliers. The industry here is "
                    "<b>rigid plastic packaging for food and personal care in Iberia</b>.</p>" + WORK(
                        STEP("Weight of the largest customers", "Share of revenue in the top five (section 1).",
                             calc=["Top five: 240 × 58% = 139.2 €m"]),
                        STEP("Revenue up, profit flat", "EBITDA from revenue and margin (Exhibit 2).",
                             calc=["Revenue growth: 240 / 221 − 1 = 8.6%",
                                   "EBITDA 2023: 221 × 13.8% = 30.5 €m",
                                   "EBITDA 2026: 240 × 12.6% = 30.2 €m"],
                             r="Revenue grew 8.6% but EBITDA fell slightly: the industry is squeezing Ondaval.")) +
                    "<ul><li><b>Buyers: high and rising.</b> Five customers buy €139m; prices are revised quarterly; customers negotiate the "
                    "plastic tax, demand 30% recycled content by 2028 and score suppliers (Ondaval 41 out of 100).</li>"
                    "<li><b>Suppliers: rising.</b> Virgin resin comes from a few petrochemical groups; food-grade rPET is scarce, costs €400 a "
                    "tonne more and its contracts are held by bottle makers; two recyclers failed to deliver in 2025.</li>"
                    "<li><b>Substitutes: rising fast.</b> Cardboard and moulded-fibre trays, a market growing 18% a year; one customer has "
                    "already moved 9% of its trays.</li>"
                    "<li><b>Rivalry: medium to high.</b> Mature markets growing 1% to 4%; competition on price per tonne, now also on recycled "
                    "content and ratings, where two rivals score above Ondaval.</li>"
                    "<li><b>Threat of entry: low to medium.</b> Moulds, food certification and proximity protect incumbents; the real entrants "
                    "come from fibre and cardboard.</li></ul>"
                    + reco("Verdict: a mature industry becoming <b>less attractive</b>, squeezed by powerful buyers, scarcer inputs and "
                           "substitutes. It stays attractive only for those who secure recycled material and offer a lower footprint.") +
                    "<h4>1.2 Competitive strategy: cost leadership with service</h4><p>In Porter's terms Ondaval follows <b>cost leadership</b> "
                    "with a broad scope, softened by service; on Bowman's clock it sits on the <b>hybrid</b> route (low price with an added "
                    "benefit). Evidence:</p><ul>"
                    "<li><b>Cost</b>: thin walls use 12% less plastic, and resin is 60% of the cost of sales.</li>"
                    "<li><b>Price-based selling</b>: quarterly prices indexed to resin; no consumer brand.</li>"
                    "<li><b>Service as the added benefit</b>: plants within 150 km, samples in 48 hours, just-in-time deliveries.</li></ul>"
                    + reco("The new reason to choose a supplier, recycled content and a low footprint, is exactly where Ondaval lags.") +
                    "<h4>1.3 VRIO: is the advantage still sustainable?</h4>" + T([
                        ["Thin-wall moulds from its own workshop", "Yes", "Yes", "Partly (years of know-how)", "Yes", "Sustained, if repositioned as less plastic"],
                        ["Plants close to customers", "Yes", "Partly", "No (rivals can build)", "Yes", "Temporary"],
                        ["Long relationships with the top five", "Yes", "Partly", "Partly", "Partly", "Temporary: one customer is already leaving"],
                        ["Secure food-grade recycled material", "Yes", "Yes", "Not held", "No", "Disadvantage"],
                        ["ESG data, LCA and governance", "Yes", "No", "Not held", "No", "Disadvantage"],
                    ], ["Resource", "V", "R", "I", "O", "Result"]) +
                    reco("The advantage was sustainable on cost; value has moved to recycled content and footprint, where Ondaval has no "
                         "resource. Thin walls still matter, since reducing plastic is the first step of the waste hierarchy, but the advantage "
                         "will only last if Ondaval builds the missing resources.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL and SWOT",
             stem="Taking into account the environment in which Ondaval operates: <b>2.1</b> Apply the PESTEL model to analyse Ondaval's "
                  "environment in 2027, stating for each factor whether it is an opportunity or a threat for the company (50%). <b>2.2</b> "
                  "Elaborate a SWOT diagnosis of Ondaval at the current moment and draw the main strategic implication (50%).",
             answer="<h4>Structure</h4><p>A PESTEL table with evidence and the sign of each factor, one calculation on the plastic tax, then a "
                    "SWOT whose opportunities and threats come from the PESTEL and whose strengths and weaknesses are internal.</p>"
                    "<h4>2.1 PESTEL in 2027</h4>" + WORK(
                        STEP("Cost of the Spanish plastic tax", "Tonnes sold in Spain, non-recycled share and tax per tonne (Exhibit 1).",
                             f="tax = Spanish tonnes × (1 − recycled share) × €450",
                             calc=["Tax 2026: 40,000 × 86% × 450 = 15,480,000 €",
                                   "Per point of recycled content: 40,000 × 1% × 450 = 180,000 €"],
                             r="€15.5m a year; each point of recycled content saves customers €180,000.")) + T([
                        ["Political", "EU drive against plastic waste; packaging regulation with recyclability and recycled content from 2030", "Threat for laggards, opportunity for the first mover"],
                        ["Economic", "Plastic tax of €15.5m; rPET €400/t dearer; banks and funds price ESG (loan margin, €50m from Brezo)", "Threat, with access to capital as an opportunity"],
                        ["Social", "Consumers reject plastic; the three largest customers promise 30% recycled content; 9% of one customer's trays to cardboard", "Threat"],
                        ["Technological", "Food-grade tray recycling and moulded fibre are maturing; thin-wall design cuts material", "Opportunity"],
                        ["Ecological", "Footprint dominated by resin (Scope 3); microplastics and pellet loss in rivers", "Threat"],
                        ["Legal", "Tax law, food-contact rules for recycled plastic, ESG reporting and double materiality required by the fund", "Threat, with compliance costs"],
                    ], ["Factor", "Evidence in the case", "For Ondaval"]) +
                    reco("Most factors are threats today, but the legal and social ones also create a market for whoever can offer "
                         "recycled, recyclable and low-carbon packaging first.") +
                    "<h4>2.2 SWOT today</h4>" + T([
                        ["<b>Strengths</b>: leader in PET trays (24%); thin walls, 12% less plastic; own tooling workshop; plants within 150 km "
                         "of customers; long relationships; EBITDA of €30m.",
                         "<b>Weaknesses</b>: recycled content 14% against 20% planned; no secure rPET; rating 41 out of 100; one sustainability "
                         "manager without power; bonuses on output only; family board with no independents; five pellet incidents."],
                        ["<b>Opportunities</b>: customers' 30% commitments; a tax saving of €180,000 per point; tray recycling in a JV with "
                         "Recialsa; fibre trays (+18% a year); a sustainability-linked loan; €50m from an impact fund.",
                         "<b>Threats</b>: substitution by cardboard and fibre; scarce and dear rPET; 2030 rules; concentrated customers (58%); "
                         "rivals with better ratings; NGO scrutiny and inspection in Tudela."],
                    ], ["Helpful", "Harmful"]) +
                    reco("Implication: use the strengths (cost know-how, customer access) to seize the recycled-content opportunity before "
                         "the weaknesses in supply and governance turn the substitution threat into lost volume.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="BCG matrix, industry life cycle and Ansoff",
             stem="Considering Ondaval's business lines (Exhibit 1): <b>3.1</b> Explain the BCG growth/share matrix and place Ondaval's three "
                  "business lines and the proposed moulded-fibre tray line in it, with the calculations that support each position (40%). "
                  "<b>3.2</b> Identify the stage of the industry life cycle of rigid plastic packaging and of moulded-fibre trays, and what it "
                  "implies for each (25%). <b>3.3</b> Using Ansoff's matrix, classify the growth options open to Ondaval and recommend which to "
                  "prioritise (35%).",
             answer="<h4>Structure</h4><p>The matrix in brief, the numbers for each line and a placement table; the life cycle stages; then "
                    "Ansoff's four options applied to Ondaval with a recommendation.</p>"
                    "<h4>3.1 The BCG matrix</h4><p>A portfolio tool to decide where a company puts its money. Vertical axis: <b>market growth</b>, "
                    "with a cut-off around 10%. Horizontal axis: <b>relative market share</b>, own share divided by that of the largest "
                    "competitor, with the cut-off at 1. Stars (high, high) need cash to keep up; cash cows (low growth, high share) generate it; "
                    "question marks (high growth, low share) need cash and a decision; dogs (low, low) are held or divested.</p>" + WORK(
                        STEP("Relative market share", "Ondaval's share divided by the largest competitor's (Exhibit 1).",
                             calc=["PET trays: 24 / 16 = 1.5", "PP pots: 14 / 21 = 0.67", "HDPE bottles: 8 / 20 = 0.4",
                                   "Fibre trays: 0 / 35 = 0"]),
                        STEP("EBITDA by line", "Revenue times margin, to see where the cash comes from.",
                             calc=["PET trays: 100 × 11.5% = 11.5 €m", "PP pots: 80 × 14% = 11.2 €m", "HDPE bottles: 60 × 12.5% = 7.5 €m",
                                   "Total: 11.5 + 11.2 + 7.5 = 30.2 €m",
                                   "Trays and pots: (11.5 + 11.2) / 30.2 = 75%"],
                             r="Trays and pots generate three quarters of the cash.")) + T([
                        ["PET trays", "1%", "1.5", "Cash cow", "Harvest cash; defend against fibre; raise recycled content"],
                        ["PP pots", "2%", "0.67", "Dog on paper, but a 14% margin", "Hold and harvest; design for recycling"],
                        ["HDPE bottles", "4%", "0.4", "Dog", "Review; less exposed to food rules, keep while profitable"],
                        ["Moulded-fibre trays", "18%", "0", "Question mark", "Invest selectively, first with a pilot"],
                    ], ["Line", "Market growth", "Relative share", "Quadrant", "Role"], num=(1, 2)) +
                    reco("The cash cow funds the transition. The classic reading of PP pots as a dog shows the limit of the matrix: it ignores "
                         "profitability.") +
                    "<h4>3.2 Industry life cycle</h4><ul>"
                    "<li><b>Rigid plastic packaging: maturity</b>, with some formats moving towards decline: growth of 1% to 4%, competition on "
                    "price, consolidation (Ondaval bought two plants), regulation pushing out some single-use formats. Implication: efficiency, "
                    "cash generation and repositioning on recycled content.</li>"
                    "<li><b>Moulded-fibre trays: growth</b>: 18% a year, a leader with 35%, technology still improving. Implication: enter early "
                    "or not at all, accepting investment before profit.</li></ul>"
                    "<h4>3.3 Ansoff's growth options</h4>" + T([
                        ["Market penetration (current products, current markets)", "Win more volume from current customers with high recycled content trays and pots"],
                        ["Product development (new products, current markets)", "Fibre trays and mono-material recyclable PP pots for the same food customers"],
                        ["Market development (current products, new markets)", "More customers in France and Portugal from the Leiria and Montauban plants"],
                        ["Diversification (new products, new markets)", "None obvious; the recycling JV is backward vertical integration, not diversification"],
                    ], ["Option", "For Ondaval"]) +
                    reco("Prioritise <b>penetration with recycled content</b> (it defends the 58% of sales in the top five) and <b>product "
                         "development</b> in fibre through a pilot; market development can wait until the material problem is solved.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Stakeholders, double materiality and ESG",
             stem="Based on the current reality of companies and their stakeholders: <b>4.1</b> Identify Ondaval's main stakeholders, place "
                  "them on a power and interest map and explain what each demands (30%). <b>4.2</b> Build the materiality matrix with Exhibit 2, "
                  "explain double materiality and conclude which issues should be material for Ondaval (40%). <b>4.3</b> Is ESG a compliance cost "
                  "or a source of competitive advantage for Ondaval? Answer the chairman's question with arguments and figures from the case (30%).",
             answer="<h4>Structure</h4><p>A stakeholder table with power, interest and demands; the matrix with its quadrants and the case for "
                    "double materiality; then a direct answer to “why not just comply?” with numbers.</p>"
                    "<h4>4.1 Stakeholder map</h4>" + T([
                        ["Large customers (58% of sales)", "High", "High", "30% recycled content by 2028, product footprints, a good rating: manage closely"],
                        ["Banks (€80m loan)", "High", "Medium", "Recycled content of 25% and Scope 1 and 2 of 30,000 t by 2029: manage closely"],
                        ["Brezo Impact Partners", "High", "High", "ESG committee, double materiality, ESG pay, verified report: manage closely"],
                        ["Family shareholders", "High", "Medium", "Control and dividend: keep satisfied and convinced"],
                        ["Regulators and the regional government", "High", "Medium", "Compliance, pellet inspection: keep satisfied"],
                        ["Employees and plant managers", "Medium", "High", "Safety (12.8 accidents) and fair bonuses: keep informed and involved"],
                        ["NGOs and neighbours (Ríos Vivos)", "Low, rising with the press", "High", "Zero pellet loss, transparency: keep informed"],
                        ["rPET suppliers and Recialsa", "Medium", "Medium", "Long-term volumes and partnership"],
                    ], ["Stakeholder", "Power", "Interest", "What they demand and how to manage them"]) +
                    "<h4>4.2 Materiality matrix and double materiality</h4>" + WORK(
                        STEP("Weight of Scope 3 in the footprint", "Scope 1, 2 and 3 emissions in thousand t CO2e (Exhibits 1 and 2).",
                             calc=["Footprint: 12 + 25 + 262 = 299", "Scope 3 share: 262 / 299 = 87.6%"],
                             r="Scope 3 is 87.6% of the footprint, yet the plan had no target for it.")) +
                    "<ul><li><b>Material on both axes (3.5 or more)</b>: A recycled content (4.7, 4.6), C food safety (4.4, 4.5), B design for "
                    "recycling (4.5, 4.2), D Scope 3 (4.2, 3.6), E energy and Scope 1 and 2 (3.6, 3.9).</li>"
                    "<li><b>High for stakeholders only</b>: F pellet loss (3.8, 2.4) and G health and safety (3.9, 3.2).</li>"
                    "<li><b>Below both thresholds</b>: H governance (3.0, 3.4), I diversity, J communities, K water.</li></ul>"
                    "<p><b>Double materiality</b>: an issue is material if it matters for the company's impact on people and the planet "
                    "(inside out) <b>or</b> for its financial value (outside in). Ondaval's rule of “both axes” is too narrow: pellet loss "
                    "falls out with 2.4 on the business axis, yet incidents rose from 3 to 5, an NGO, the press and an inspector are on it, and "
                    "such issues tend to become rules, fines and customer audits.</p>"
                    + reco("Material list: A, B, C, D and E, plus F and G under double materiality. Three of them had no target in 2022: "
                           "Scope 3, food safety of recycled material and pellet loss.") +
                    "<h4>4.3 Compliance cost or advantage?</h4>" + WORK(
                        STEP("What is at stake in money", "Figures from the case.",
                             calc=["Tax saved per point: 40,000 × 1% × 450 = 180,000 €",
                                   "Loan margin: 0.15% × 80,000,000 = 120,000 €",
                                   "Sales in the top five: 240 × 58% = 139.2 €m"])) +
                    "<ul><li><b>Compliance alone is not enough</b>: customers want 30% by 2028, before the law; rPET is scarce, so latecomers "
                    "will pay more or not get it; a customer has already moved 9% of its trays.</li>"
                    "<li><b>ESG can be an advantage</b> if it changes what customers buy: each point of recycled content saves them €180,000 of "
                    "tax; a closed loop in their region is a story for their shelf; better ratings keep Ondaval on the shortlist.</li>"
                    "<li><b>The finance follows</b>: the loan margin is small (€120,000), but the fund's €50m is not.</li></ul>"
                    + reco("Answer to the chairman: mere compliance does not protect €139m of sales; ESG becomes an advantage when it "
                           "is built into the product, the cost and the supply, not reported on the side.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Emission scopes, circular economy and decarbonisation",
             stem="Considering the sustainability commitments that Ondaval's customers and banks are asking for: <b>5.1</b> Explain the three "
                  "emission scopes and compute the weight of each in Ondaval's carbon footprint in 2026 (25%). <b>5.2</b> Calculate how much Scope "
                  "3 emissions and the Spanish plastic tax would fall if recycled content rose from 14% to the 2030 target of 35%, and whether the "
                  "tax saving pays for buying that rPET on the market (40%). <b>5.3</b> Propose a circular economy and decarbonisation plan for "
                  "Ondaval with at least five levers, ordered by the waste hierarchy and by emission scope (35%).",
             answer="<h4>Structure</h4><p>Definitions and the footprint split; the three calculations and the conclusion; then a table of "
                    "levers.</p>"
                    "<h4>5.1 The three scopes</h4><ul>"
                    "<li><b>Scope 1</b>: direct emissions from sources the company owns (gas burners, vehicles).</li>"
                    "<li><b>Scope 2</b>: emissions from the electricity and heat it buys.</li>"
                    "<li><b>Scope 3</b>: all other emissions in its value chain, upstream (resin, transport) and downstream (use and end of "
                    "life).</li></ul>" + WORK(
                        STEP("Footprint by scope", "Thousand t CO2e, 2026 (Exhibits 1 and 2).",
                             calc=["Footprint: 12 + 25 + 262 = 299",
                                   "Scope 1: 12 / 299 = 4.0%",
                                   "Scope 2: 25 / 299 = 8.4%",
                                   "Scope 3: 262 / 299 = 87.6%"],
                             r="The climate problem is the resin, not the plants.")) +
                    "<h4>5.2 Effect of 35% recycled content</h4>" + WORK(
                        STEP("Extra recycled tonnes", "Volume times the change in the recycled share.",
                             calc=["Extra tonnes: 96,000 × (35% − 14%) = 20,160 t"]),
                        STEP("Scope 3 avoided", "Each tonne switched saves the difference between virgin and recycled resin.",
                             calc=["Saving per tonne: 2.2 − 0.6 = 1.6 t",
                                   "Scope 3 avoided: 20,160 × 1.6 = 32,256 t",
                                   "Share of Scope 3: 32,256 / 262,000 = 12.3%"]),
                        STEP("Plastic tax saved by Spanish customers", "Tax on the non-recycled part of 40,000 t.",
                             calc=["Tax at 35%: 40,000 × 65% × 450 = 11,700,000 €",
                                   "Tax at 14%: 40,000 × 86% × 450 = 15,480,000 €",
                                   "Saving: 15.48 − 11.7 = 3.78 €m a year"]),
                        STEP("Premium paid for the rPET", "Extra recycled tonnes at €400 above virgin.",
                             calc=["Premium: 20,160 × 400 = 8,064,000 €",
                                   "Covered by the tax: 3.78 / 8.064 = 47%"],
                             r="The tax saving covers less than half of the premium.")) +
                    reco("35% recycled content removes about 32,000 t of Scope 3, almost as much as all of Scope 1 and 2 (37,000 t), but "
                         "bought on the market it costs €8.1m against €3.8m of tax saved, because the tax only applies to the 40,000 t sold "
                         "in Spain. Recycled content needs cheaper material, which is the case for option 2.") +
                    "<h4>5.3 Circular economy and decarbonisation levers</h4>" + T([
                        ["Reduce: extend thin walls to every line", "Waste hierarchy 1; Scope 3", "Less resin per pack, less tax"],
                        ["Reuse: returnable crates for transport to B2B customers", "Waste hierarchy 2", "Less secondary packaging"],
                        ["Design for recycling: mono-material packs, 78% to 100%", "Waste hierarchy 3", "Meets the 2030 rule; packs can come back"],
                        ["Recycle in a closed loop: trays collected in the region into food-grade flakes (JV)", "Waste hierarchy 3; Scope 3", "40% recycled content from 2029"],
                        ["PPA for all five plants", "Scope 2", "−18,000 t from 2028 at no investment"],
                        ["Electrify heating, replace old extruders", "Scope 1", "Part of the 12,000 t"],
                        ["Zero pellet loss: containment at every plant, audited", "Pollution", "From 5 incidents to 0"],
                        ["Life cycle assessment of each product", "All scopes", "The footprint customers ask for"],
                    ], ["Lever", "Where it acts", "Effect"]) +
                    reco("Recycled content is the largest lever for both circularity and carbon; the PPA is the quickest win for the banks' "
                         "Scope 1 and 2 target.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Vertical integration: buy, integrate or substitute",
             stem="Taking into account the three options management has put to the board: <b>6.1</b> Explain the vertical integration model "
                  "and the transaction cost logic behind it, and analyse whether option 2 fits it (30%). <b>6.2</b> Compare the three options "
                  "with numbers (yearly cost or saving, investment, payback, recycled content reached, emissions avoided) and their risks, and "
                  "recommend (45%). <b>6.3</b> Explain how the lean startup approach could be used to decide on the moulded-fibre tray line (25%).",
             answer="<h4>Structure</h4><p>The model and its logic applied to rPET; one block of numbers per option and a recommendation; then "
                    "build, measure, learn for the fibre line.</p>"
                    "<h4>6.1 Vertical integration and option 2</h4><p>Vertical integration means taking over successive stages of the value "
                    "system: <b>backward</b> towards inputs or <b>forward</b> towards the customer, fully, partially (make some, buy the rest) or "
                    "through <b>quasi-integration</b> (long contracts, alliances, joint ventures). Transaction cost logic: integrate when using the "
                    "market costs more than running the activity inside, which happens when the input is <b>specific</b>, supply is "
                    "<b>uncertain</b> and purchases are <b>frequent</b>.</p><ul>"
                    "<li><b>Specific</b>: food-grade rPET needs an approved decontamination process.</li>"
                    "<li><b>Uncertain</b>: contracts held by bottle makers; two recyclers failed in 2025.</li>"
                    "<li><b>Frequent and critical</b>: resin is 60% of cost, bought every week.</li></ul>"
                    + reco("Option 2 is <b>partial backward integration</b> through a joint venture: Ondaval shares capex and risk and gains "
                           "Recialsa's collection know-how, which it lacks.") +
                    "<h4>6.2 The options in numbers</h4>" + WORK(
                        STEP("Option 1: buy on the market", "From 14% to 22% recycled content at a €400 premium; the Spanish tax falls.",
                             calc=["Extra tonnes: 96,000 × (22% − 14%) = 7,680 t",
                                   "Extra cost: 7,680 × 400 = 3,072,000 €",
                                   "Tax saved: 40,000 × 8% × 450 = 1,440,000 €",
                                   "Net cost: 3.07 − 1.44 = 1.63 €m a year",
                                   "Scope 3 avoided: 7,680 × 1.6 = 12,288 t"]),
                        STEP("Option 2: recycling plant", "25,000 t at €300 below market; Ondaval holds 60% and invests €25.2m.",
                             calc=["JV saving: 25,000 × 300 = 7,500,000 €",
                                   "Ondaval's share: 7.5 × 60% = 4.5 €m a year",
                                   "Payback: 25.2 / 4.5 = 5.6 years",
                                   "Recycled content: (13,440 + 25,000) / 96,000 = 40%",
                                   "Scope 3 avoided: 25,000 × 1.6 = 40,000 t"]),
                        STEP("Option 3: fibre trays", "Weight in the business and money at risk in a pilot.",
                             calc=["Share of volume: 8,000 / 96,000 = 8.3%",
                                   "Share of PET trays: 8,000 / 38,000 = 21%",
                                   "Pilot against full line: 4 / 30 = 13%"])) + T([
                        ["Yearly effect", "€1.6m net cost", "€4.5m saving for Ondaval", "Unknown margin"],
                        ["Investment", "None", "€25.2m, payback 5.6 years", "€30m (€4m pilot)"],
                        ["Recycled content", "22% by 2028", "40% from 2029", "Removes 8.3% of volume from plastic"],
                        ["Scope 3 avoided", "12,288 t", "40,000 t", "Not measured yet"],
                        ["Main risk", "Supply and price", "Technology, collection, approval, JV governance", "Margin; fibre does not suit every food"],
                    ], ["", "1. Buy", "2. JV plant", "3. Fibre"]) +
                    reco("Option 1 now as a bridge to 22% in 2028, option 2 for 40% from 2029 (it meets the bank's 25% and the 2030 target "
                         "of 35%), and option 3 only as a €4m pilot with a customer. They are complements, not rivals.") +
                    "<h4>6.3 Lean startup for the fibre line</h4><ol>"
                    "<li><b>Hypotheses</b>: meat customers will pay a premium for a plastic-free tray; fibre holds meat with liquids for the "
                    "shelf life required; the margin reaches the group's 12.6%.</li>"
                    "<li><b>Minimum viable product</b>: the €4m pilot line for 1,000 t, made with the two interested customers.</li>"
                    "<li><b>Measure</b>: price obtained, scrap rate, returns and complaints, cost per tonne, repeat orders.</li>"
                    "<li><b>Learn and decide</b> by the end of 2027: persevere with the €30m line, pivot (another food, another customer) or "
                    "stop, having risked 13% of the money.</li></ol>"
                    + reco("Lean startup turns a €30m bet with an unknown margin into a €4m experiment with a deadline.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="7S and control systems: why the plan fell short",
             stem="“Ondaval Circular 2030” set the right targets but did not reach them: <b>7.1</b> Measure how far the plan fell short, "
                  "computing the share of the planned progress achieved on at least five indicators of Exhibit 2 (25%). <b>7.2</b> Identify the "
                  "most suitable model from the course to diagnose why the strategy was not implemented, explain it and apply it to Ondaval (45%). "
                  "<b>7.3</b> Propose the governance and control system the new plan needs: who owns it, how managers are paid and which balanced "
                  "scorecard the board should follow (30%).",
             answer="<h4>Structure</h4><p>The progress calculation; the 7S in a table, case evidence and the change for each S; then "
                    "governance, pay and a scorecard.</p>"
                    "<h4>7.1 How far the plan fell short</h4>" + WORK(
                        STEP("Share of planned progress", "The part of the planned distance from 2023 to the 2026 plan actually covered.",
                             f="progress = (actual 2026 − 2023) ÷ (plan 2026 − 2023)",
                             calc=["Recycled content: (14 − 9) / (20 − 9) = 45%",
                                   "Renewable power: (31 − 22) / (50 − 22) = 32%",
                                   "Scope 1 and 2: (41 − 37) / (41 − 34) = 57%",
                                   "Design for recycling: (78 − 71) / (85 − 71) = 50%",
                                   "Accidents: (14.2 − 12.8) / (14.2 − 10.0) = 33%",
                                   "Women in management: (21 − 18) / (25 − 18) = 43%",
                                   "Customer rating: (41 − 35) / (55 − 35) = 30%"],
                             r="Between 30% and 57% of the planned progress; pellet incidents went backwards (3 to 5).")) +
                    "<h4>7.2 McKinsey's 7S</h4><p>A strategy is implemented when seven elements fit: three hard (strategy, structure, "
                    "systems) and four soft (shared values, style, staff, skills). Ondaval changed only the strategy.</p>" + T([
                        ["Strategy", "Right targets, no capex, no Scope 3 target, no rPET supply", "Targets with money and a supply decision behind them"],
                        ["Structure", "One manager under the quality director; plants decide alone", "A sustainability director reporting to the CEO, with a team and a budget"],
                        ["Systems", "Bonuses on output, scrap and cost per tonne; ERP blind to recycled content", "ESG in bonuses and in the ERP; quarterly reporting"],
                        ["Shared values", "“We comply with the law”", "“We win by using less and better plastic”"],
                        ["Style", "Kitchen-table decisions; PPA delayed a year", "A board with independents and an ESG committee"],
                        ["Staff", "Nobody whose job it is, except Raúl Sancho", "ESG champions in each plant"],
                        ["Skills", "No LCA, no food-contact know-how; sales answer questionnaires", "Hire and train: LCA, food safety of recycled material, ESG data"],
                    ], ["S", "Ondaval 2022–2026", "Change needed"]) +
                    reco("The plan failed in the soft and the system elements: what was measured and paid did not change, so the "
                         "organisation kept doing what it was paid for.") +
                    "<h4>7.3 Governance and control</h4><ul>"
                    "<li><b>Owner</b>: Elena as sponsor; a sustainability director on the management committee.</li>"
                    "<li><b>Board</b>: an ESG committee with an independent chair, as Brezo asks; the plan on the agenda every quarter.</li>"
                    "<li><b>Pay</b>: 20% to 30% of executive and plant-manager variable pay tied to ESG indicators; purchasing measured on total "
                    "cost including tax, not resin price.</li></ul>" + T([
                        ["Financial", "EBITDA margin back to 14%; JV saving €4.5m a year from 2029"],
                        ["Customers", "Recycled content 22% in 2028 and 40% in 2029; rating from 41 to 70"],
                        ["Internal processes", "Designed for recycling 100%; zero pellet incidents; Scope 1 and 2 at 19,000 t"],
                        ["Learning and growth", "LCA for every product; accidents from 12.8 to 6; women in management 30%"],
                    ], ["Perspective", "Indicator and target"]) +
                    reco("Fewer indicators, each with a target, an owner and a weight in someone's bonus.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What "
                  "is your final strategic recommendation to Elena Barrachina for the board meeting of 25 January 2027? Make a qualitative and "
                  "quantitative proposal on the strategic plan that Ondaval should follow in 2027–2030 (80%). <b>8.2</b> Identify the three main "
                  "risks of your plan and the five indicators, with targets, that the board, the banks and Brezo Impact Partners should track (20%).",
             answer="<h4>Structure</h4><p>Recommendation first, in one sentence; then the diagnosis, the plan on four axes, the numbers with their "
                    "assumptions and a timeline. Then the risks and the indicators.</p>"
                    "<h4>8.1 Recommendation</h4>"
                    + reco("Become the <b>closed-loop food packaging supplier of Iberia</b>: less plastic, more recycled content and a "
                           "regional loop, so that sustainability is the reason customers choose Ondaval, with options 1 and 2, a fibre pilot, "
                           "the PPA and the fund's capital under new governance.") +
                    "<p><b>Diagnosis</b>: a mature industry turning less attractive; an advantage built on cost that customers now take for "
                    "granted; a cash cow in trays; a plan that failed in its execution.</p>"
                    "<p><b>The plan, on four axes</b>:</p><ol>"
                    "<li><b>Material</b>: buy rPET to 22% by 2028 as a bridge; the JV with Recialsa for 40% from 2029.</li>"
                    "<li><b>Product</b>: thin walls and mono-material design on every line; a fibre pilot with two meat customers.</li>"
                    "<li><b>Carbon</b>: a PPA for all five plants in 2027; electrify heating; zero pellet loss.</li>"
                    "<li><b>Governance</b>: accept Brezo's €50m with an ESG committee, an independent chair, ESG pay and a sustainability "
                    "director.</li></ol>"
                    "<h4>The numbers</h4><p>Assumptions: volume grows 1% a year; price stays at €2,500 a tonne; €6m for electrification and "
                    "pellet containment.</p>" + WORK(
                        STEP("Investment and funding", "Ondaval's share of the JV, the pilot and the plants, against the fund's capital.",
                             calc=["Capex: 25.2 + 4 + 6 = 35.2 €m",
                                   "Left from the fund: 50 − 35.2 = 14.8 €m"],
                             r="The fund pays for the plan and leaves €14.8m for the full fibre line if the pilot works."),
                        STEP("Revenue in 2030", "Four years at 1% is a factor of about 1.04.",
                             calc=["Tonnes 2030: 96,000 × 1.04 = 99,840 t",
                                   "Revenue 2030: 99,840 × 2,500 = 249,600,000 €"]),
                        STEP("EBITDA in 2030", "Today's margin plus Ondaval's share of the JV saving.",
                             calc=["Base EBITDA: 249.6 × 12.6% = 31.4 €m",
                                   "With the JV: 31.4 + 4.5 = 35.9 €m",
                                   "Margin: 35.9 / 249.6 = 14.4%"]),
                        STEP("Recycled content and emissions in 2030", "JV flakes added to today's purchases.",
                             calc=["Recycled: (13,440 + 25,000) / 99,840 = 38.5%",
                                   "Scope 3: 262 − 40 = 222 thousand t",
                                   "Scope 1 and 2: 37 − 18 = 19 thousand t"],
                             r="Above the 35% target for 2030, and Scope 1 and 2 below both the bank's 30,000 t and the 2030 target of "
                               "20,000 t.")) +
                    T([
                        ["2027", "Loan signed as sustainability-linked; fund enters; PPA; JV set up; fibre pilot ordered"],
                        ["2028", "22% recycled content; fibre decision (persevere or stop); PPA removes 18,000 t"],
                        ["2029", "JV plant running; 40% recycled content; loan targets met"],
                        ["2030", "EBITDA margin 14.4%; all packs recyclable; zero pellet loss"],
                    ], ["Year", "Milestones"]) +
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>JV plant late or not approved</b>: keep buying rPET; stage the capex; contract clauses with Recialsa.</li>"
                    "<li><b>Not enough used trays collected</b>: agreements with municipalities and customers to take back trays.</li>"
                    "<li><b>Family and fund in conflict</b>: a shareholders' agreement with clear reserved matters before signing.</li></ul>"
                    + T([
                        ["Recycled content", "14%", "22% (2028), 40% (2029)"],
                        ["Scope 1 and 2 emissions", "37,000 t", "19,000 t (2029)"],
                        ["Scope 3 intensity (t CO2e per t)", "2.73", "2.2 (2030)"],
                        ["Pellet incidents", "5", "0"],
                        ["EBITDA margin", "12.6%", "14.4% (2030)"],
                    ], ["Indicator", "2026", "Target"]) +
                    "<p>Scope 3 intensity today is 262 thousand t over 96 thousand t of product, 2.73; with 222 over 99.8 it falls to 2.2.</p>"),
    ],
)


CASES = [N07]
