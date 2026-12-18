"""New exam-style case qz-n11 (kind="new"): Alcotán Seguros, a Valladolid mutual insurer whose Latin American plan rests on one
acquisition in Colombia that is not delivering. Statement in the format of the Termoibérica class case, eight questions in the
format of last year's final exam (Veritas). All companies, people and figures are fictitious; every number in a model answer
follows from the statement and its exhibits.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N11 = dict(
    id="qz-n11", kind="new", order=11,
    title="Alcotán Seguros: a mutual from Valladolid in Bogotá",
    toc="Alcotán Seguros",
    top=[7, 9, 10, 4, 8, 3],
    meta="Acquisition, international strategy and implementation, 10 points, about 3 hours",
    card=dict(sector="Insurance", type="Acquisition, international strategy and implementation",
              brief="A Spanish mutual insurer bought 70% of a Colombian broker insurer, ran it from Valladolid and three years later earns 2.6% on "
                    "the money it put in, with a buyer at the door.",
              ask="Sell, buy the rest or refocus, and how should Alcotán run Tequendal from now on?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Alcotán Seguros case, fictitious teaching case",
             title="Alcotán Seguros: a mutual from Valladolid in Bogotá", sub="Case on acquisitions, international strategy and implementation"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Alcotán Seguros: from the carters of Valladolid to Bogotá</h4>",
        "<p>Alcotán Seguros was founded in Valladolid in 1932 by eleven cooperatives of carters and lorry drivers from Castile who could not find "
        "an insurer willing to cover their vehicles at a fair price. Ninety years later it is still a mutual: it has no shareholders, it belongs "
        "to its 1.9 million policyholders, who elect 300 delegates to a general assembly, and the assembly elects nine of the twelve members of "
        "the board. A mutual cannot raise capital on the stock market. It grows with the profits it keeps, and when the year is good it returns "
        "part of them to its members as a rebate on their next premium. In 2025 that rebate was €30 million.</p>",
        "<p>In 2026 Alcotán wrote €2,080 million of gross premiums in Spain with 4,100 employees: motor 46%, home 28%, small businesses 16% and "
        "health 10%. Its advantage is a network of 2,600 exclusive agents, most of them self-employed people in villages, who sell only "
        "Alcotán policies, visit their customers at home and handle their claims as if they were their own. “The agent is the customer's "
        "adviser” is the first line of the internal manual. The network gives Alcotán one of the lowest cancellation rates in the Spanish "
        "market (9% of new policies in their first year) and a combined ratio, claims plus expenses over premiums, that stayed between 92% and "
        "95% for a decade. In 2022 its own funds reached €1,450 million and its solvency ratio 228%, one of the strongest in the sector.</p>",
        "<p>Ignacio Larrauri, chief executive since 2019 and the mutual's chief financial officer for twelve years before that, saw the limit of "
        "the model. Spanish motor insurance, almost half of Alcotán's business, had become a price war between banks, direct insurers and "
        "comparison websites; the number of vehicles was not growing, and young drivers bought their policies on the phone, not from an agent in "
        "the town square. In November 2022 the board approved the plan “Alcotán Américas”: by 2028, 20% of the group's premiums should come from "
        "Latin America. Larrauri told the delegates that the mutual would “take to America what we have done in Castile for ninety years”.</p>",
        "<h4>2. Tequendal and the plan “Alcotán Américas”</h4>",
        "<p>Colombia was chosen from five countries. It had 52 million inhabitants, a non-life insurance market that had "
        "grown faster than the economy for a decade, insurance premiums of 3% of GDP against 5.5% in Spain, a respected supervisor and an "
        "investment treaty with Spain. The language was the same, and several Colombian banks and insurers already had Spanish partners. In March "
        "2023 Alcotán bought 70% of Tequendal Seguros, a Bogotá insurer founded in 1961 by Hernán Echeverri, for €210 million. The Echeverri "
        "family kept 30%, two of the seven seats on Tequendal's board and the right to sell its stake to Alcotán from 2027 at a price set by an "
        "independent expert. Tequendal had 1,150 employees, €260 million of premiums, a net profit of €18 million and a book value of €150 "
        "million. Listed Colombian insurers traded at about twelve times their earnings, and Alcotán's board uses a 12% required return for "
        "investments in Colombia.</p>",
        "<p>The deal memo that the board approved promised €22 million a year of synergies by 2026: €9 million from buying reinsurance as a "
        "group, €8 million from moving Tequendal onto Alcotán's core IT system and closing its own, and €5 million from applying Alcotán's motor "
        "claims model and its network of approved repair shops. Integration costs were budgeted at €25 million. With those synergies and growth "
        "of 8% a year, Tequendal would reach €360 million of premiums and €36 million of net profit in 2026, a 12% return on the €210 million "
        "paid.</p>",
        "<p>Tequendal did not sell through its own agents. It was a broker insurer: 900 independent brokers, from one-person offices in Pereira "
        "to the large brokerage houses of Bogotá, placed 85% of its premiums. Its business had four lines that had little in common.</p>",
        "<p><b>Motor.</b> Car insurance for families and companies, sold by brokers who compare quotes from a dozen insurers. The three insurers "
        "owned by the largest banks hold 40% of the market and sell motor cover with every car loan. Buyers move for a few euros, and the "
        "market grows little.</p>",
        "<p><b>SOAT.</b> The compulsory accident insurance that every vehicle in Colombia must carry, half of whose premiums come from "
        "motorcycles. The government sets the tariff and the cover; insurers compete only on how quickly they issue the policy and pay the "
        "hospitals. Fraud, in the form of accidents invented or inflated with the help of some clinics, keeps the loss ratio of the whole market "
        "above 80%. Many insurers keep SOAT because it brings in customers to whom they can later sell other policies.</p>",
        "<p><b>Small businesses and property.</b> Tequendal's pride: packages for shops, workshops, small factories and warehouses, underwritten "
        "by a team of 22 underwriters who knew each region, its earthquake and flood risk and the brokers who worked it. It was the line Camila "
        "Restrepo, an actuary from Manizales, had built as head of the business between 2015 and 2024; in 2022 Tequendal led the segment.</p>",
        "<p><b>Rueda Segura.</b> The newest line, launched in 2024 with Motoya, a Medellín fintech founded in 2019 that finances motorcycles for "
        "delivery riders and moto-taxi drivers and collects weekly instalments through its app. Riders who finance with Motoya can add, for about "
        "€5 a week, cover for theft, accidents and the days they cannot work. By the end of 2026, 85,000 riders were insured, the average premium "
        "was €260 a year and Motoya kept 30% of each premium as its commission. The agreement gave Tequendal exclusivity until June 2027. Motoya "
        "plans to finance 300,000 riders by 2029.</p>",
        T([
            ["How it is sold", "Brokers, comparing a dozen insurers", "Brokers, petrol stations, online", "Brokers who know the region",
             "Inside the Motoya app, weekly payments"],
            ["What the customer buys on", "Price", "Speed of issue (the tariff is fixed)", "Advice and underwriting knowledge",
             "Convenience and cover for lost income"],
            ["Who sets the price", "The market, led by the bank insurers", "The government", "Tequendal's underwriters", "Tequendal, with one single tariff"],
            ["What Alcotán could bring", "Claims model, repair shops", "Little", "Group reinsurance", "Capital to grow"],
            ["Main problem in 2026", "Prices cut to reach volume", "Fraud and a regulated tariff", "Risks refused by Madrid, underwriters lost",
             "Losses and an exclusivity that ends"],
        ], ["", "Motor", "SOAT", "Small businesses and property", "Rueda Segura"]),
        "<h4>3. Three years of integration: what broke</h4>",
        "<p>By the end of 2026 the plan was far off (Exhibit 1). Tequendal wrote €282 million of premiums, €78 million below the deal memo; its "
        "combined ratio was 101.5%, and its net profit of €8.9 million was half what it earned before the purchase. Latin America was 11.9% of "
        "the group's premiums. The market had not changed much: what had changed was the way Tequendal was run.</p>",
        "<p><b>The Puente project.</b> Moving Tequendal onto Alcotán's core system was the largest synergy and the first decision. The "
        "project, called Puente, had a budget of €14 million. By October 2026 it had spent €31 million and migrated 60% of the policies. The "
        "Spanish system could not issue Colombian electronic invoices or send SOAT data to the supervisor in the required format, so both systems "
        "ran in parallel, with two teams and manual reconciliations every month. Larrauri suspended the project in October. Instead of saving €8 "
        "million a year, IT now costs €6 million more than in 2022.</p>",
        "<p><b>Underwriting from Madrid.</b> Alcotán applied its Spanish underwriting manual and sent every large risk to the reinsurance "
        "committee in Madrid, which meets once a month. The committee refused warehouses and factories in seismic zones that fell “outside the "
        "group's appetite”. Tequendal lost 140 industrial customers, and its small business premiums fell from €74 million in 2022 to €60 "
        "million, in a segment that grew 7% a year. Nine of the 22 underwriters left; five of them joined Seguros Cordillera, the competitor "
        "that Camila Restrepo herself had joined in 2024. Buying reinsurance as a group did work: it saved €7 million a year at a time when "
        "reinsurance prices in Colombia rose 25%.</p>",
        "<p><b>Brokers and agents.</b> Alcotán believed in exclusive agents, and in 2024 it opened 40 “Agencias Alcotán” offices in Bogotá, "
        "Medellín and Cali with 150 tied agents. To pay for them it cut the brokers' commission on renewals by two points. The brokers saw the "
        "agencies as competitors financed with their own money: active brokers fell from 900 to 610, and in 2025 one of the large Bogotá "
        "brokerage houses moved an €11 million motor portfolio to a rival. In 2026 the agencies wrote 9% of the premiums, and 60 of the 150 "
        "agents had already left.</p>",
        "<p><b>Targets and people.</b> To run Tequendal Larrauri chose Álvaro Mena, director of Alcotán's León territory, with 26 years in the "
        "mutual and no experience outside Spain or with brokers. 70% of his bonus depended on premiums; capital and the combined ratio were not "
        "among his targets. To get closer to the premium plan he cut motor prices by 9% in 2024, and the motor combined ratio rose from 94% to "
        "101%. The monthly report to Valladolid showed premiums, policies and agencies opened. A new product took nine months to launch, against "
        "three before the purchase, and any claim above €15,000 needed approval from Madrid. Staff turnover rose from 8% to 21%.</p>",
        "<p><b>Rueda Segura.</b> It was the only line that grew fast, but it lost money: a loss ratio of 70%, plus Motoya's 30% commission and "
        "4% of Tequendal's own costs. Motoya's app records how many kilometres, at what hours and in which areas each rider drives, data that "
        "could price each risk. Alcotán's IT could not take it in, so Tequendal priced every rider with a single tariff. In November 2026 "
        "Ampara, a Mexican insurtech, offered Motoya a 35% commission and prices based on its own data once the exclusivity ends.</p>",
        "<p><b>Capital and the mutual.</b> In 2025 the Colombian supervisor raised capital requirements, and Tequendal needed €40 million: "
        "Alcotán put in €28 million and the Echeverri family €12 million. In Spain the price war pushed Alcotán's combined ratio to 95%, its "
        "solvency ratio fell to 196% and the board halved the members' rebate to €15 million for 2026. At the June 2026 assembly Anselmo Gil, "
        "a board member elected by the members and former president of a transport cooperative in Medina del Campo, asked why “a lorry driver "
        "from Medina has to pay for motorbikes in Medellín”. The accounts were approved with 61% of the votes, the lowest figure in the "
        "mutual's history.</p>",
        "<p>In September 2026 Larrauri replaced Álvaro Mena with Camila Restrepo, who returned from Seguros Cordillera as chief executive of "
        "Tequendal and head of Alcotán Américas, reporting directly to him. In November two letters arrived. Grupo Sabana, a Colombian financial group, offered €150 million for Alcotán's 70%, an offer "
        "valid until 28 February 2027. The Echeverri family announced that it would exercise its right to sell its 30%, which the independent "
        "expert has valued at €75 million.</p>",
        "<h4>4. The decision</h4>",
        "<p>Alcotán's board meets in Valladolid on 26 January 2027, and the assembly of delegates must approve in March any new capital for "
        "Colombia. Rosa Villalba, the chief financial officer, wants to sell to Grupo Sabana, take the loss and use the money to restore the "
        "rebate and the solvency ratio. Anselmo Gil speaks for many delegates: Spain first. Lucía Echeverri, Hernán's daughter and a member of "
        "Tequendal's board, wants to know whether Alcotán will buy, sell or stay before the family decides anything else. Larrauri still "
        "believes in Latin America, but he knows that the assembly will not approve another target written in premiums.</p>",
        "<p>He has asked Camila Restrepo to present to the board a proposal in three parts:</p>",
        "<ol><li>A recommendation among the three options on the table, with its numbers: sell the 70% to Grupo Sabana; buy the family's 30% "
        "and integrate Tequendal completely; or keep the 70% and refocus the company.</li>"
        "<li>What Tequendal should be: which lines to grow, which to fix and which to leave, and what to do with Motoya before the exclusivity "
        "ends in June 2027.</li>"
        "<li>How Alcotán will run Colombia from now on: who decides what, with which people, and with which indicators and dates the board and "
        "the assembly will know whether to continue or to leave.</li></ol>",
        "<p>Camila knows that Tequendal still has what Alcotán paid for: a brand that brokers respect, a leading position in small businesses "
        "and a partner with 85,000 young customers. She also knows that the board has heard many promises since 2022, and that this time it "
        "will judge her plan by its numbers and by the dates on which they can be checked.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Tequendal before the purchase, in the deal memo and in reality (€ million unless stated)", html=T([
            ["Gross written premiums", "260", "360", "282"],
            ["Combined ratio", "97%", "92%", "101.5%"],
            ["Underwriting result", "7.8", "28.8", "−4.3"],
            ["Investment income", "20.0", "26.6", "18.0"],
            ["Net profit (tax 35%)", "18.0", "36.0", "8.9"],
            ["Synergies: group reinsurance", "–", "9", "7"],
            ["Synergies: one IT system", "–", "8", "−6"],
            ["Synergies: claims model and repair shops", "–", "5", "1"],
            ["Integration costs, 2023 to 2026", "–", "25", "48"],
            ["Solvency ratio (legal minimum 100%)", "165%", "150%", "128%"],
            ["Active brokers", "900", "1,000", "610"],
            ["Underwriters for small businesses and property", "22", "25", "13"],
            ["Staff turnover", "8%", "8%", "21%"],
            ["Months to launch a new product", "3", "3", "9"],
            ["Complaints to the supervisor per 10,000 policies", "2.1", "2.0", "4.4"],
        ], ["", "2022, before the purchase", "2026, deal memo", "2026, actual"], num=(1, 2, 3)) +
            "<p>Alcotán's money in Tequendal: €210 million for 70% in 2023 and €28 million of the 2025 capital increase. Offers on the table: "
            "Grupo Sabana, €150 million for Alcotán's 70%; the Echeverri family's 30%, valued by the expert at €75 million.</p>"),
        dict(title="Exhibit 2. Tequendal's four lines in 2026", html=T([
            ["Premiums 2022 (€m)", "120", "66", "74", "–", "260"],
            ["Premiums 2026 (€m)", "128", "72", "60", "22", "282"],
            ["Market growth in 2026", "3%", "8%", "7%", "45%", "6%"],
            ["Tequendal's market share", "6.0%", "11.0%", "9.0%", "3.0%", ""],
            ["Share of the largest competitor", "15.0%", "19.0%", "7.5%", "25.0%", ""],
            ["Loss ratio", "72%", "88%", "58%", "70%", ""],
            ["Expense ratio, commissions included", "29%", "25%", "30%", "34%", ""],
            ["Combined ratio", "101%", "113%", "88%", "104%", "101.5%"],
            ["Capital required (€m)", "45", "25", "35", "10", "115"],
        ], ["", "Motor", "SOAT", "Small businesses and property", "Rueda Segura", "Total"], num=(1, 2, 3, 4, 5)) +
            "<p>Market growth in euros; 6% is the average of Colombian non-life insurance. Rueda Segura's market is insurance for financed "
            "motorcycles and delivery riders, where the largest competitor is the insurer of the country's biggest bank.</p>"),
        dict(title="Exhibit 3. Voices of the organisation (interviews by Camila Restrepo, October to December 2026)", html=T([
            ["Álvaro Mena, chief executive of Tequendal until September 2026", "They gave me a premium target and a Spanish manual. I reached 78% "
             "of the target and nobody in Valladolid asked me about the combined ratio until the claims arrived."],
            ["Partner of a Bogotá brokerage house", "Alcotán opened an agency two streets from my office and paid for it with my commission. I "
             "still respect Tequendal's people, but I place my motor business where I am treated as a partner."],
            ["Former Tequendal underwriter, now at Seguros Cordillera", "A warehouse in Cali that we had insured for twelve years without a "
             "claim waited five weeks for an answer from Madrid. The answer was no. The broker brought it to us at Cordillera."],
            ["Julián Ospina, founder of Motoya", "We know how far, when and where each rider drives. Tequendal charges them all the same. In June "
             "we will sign with whoever uses the data to protect our riders at a fair price."],
            ["Rosa Villalba, chief financial officer of Alcotán", "Every euro we put in Bogotá is a euro we do not return to our members. Selling "
             "at a loss hurts, but staying out of pride would hurt more."],
            ["Lucía Echeverri, member of Tequendal's board", "My father sold to Alcotán because it was a mutual that understood insurance. Then "
             "they ran us from Valladolid as if we were the León territory."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces and competitive strategy in Colombian insurance",
             stem="Taking into account the competitive environment in which Tequendal operates, in 2027: <b>1.1</b> To evaluate the competitive "
                  "situation of non-life insurance in Colombia, identify the most suitable model learned in the course, explain it and apply it, "
                  "concluding on the attractiveness of the industry for Tequendal (40%). <b>1.2</b> Identify the competitive strategy that "
                  "Tequendal followed in small business insurance before 2023 and explain how the integration changed it (30%). <b>1.3</b> Which "
                  "entry barriers protect Tequendal's position today, and how strong are they? (30%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 40/30/30: Porter's five forces with a verdict line by line; Tequendal's generic "
                    "strategy before and after the purchase, with Bowman's clock; the barriers, each with how much of it is left.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the profit an industry allows in the long run: rivalry, "
                    "threat of entry, substitutes, power of buyers and power of suppliers. The stronger they are, the less profit is left. The "
                    "industry is <b>non-life insurance in Colombia</b>; because the four lines differ so much, the verdict is given by line.</p><ul>"
                    "<li><b>Rivalry: high in motor, medium in small businesses.</b> The three bank insurers hold 40% of motor and sell it with every "
                    "car loan; motor grows 3% and buyers move for a few euros. In small businesses the knowledge of each region still separates "
                    "insurers (Tequendal leads with 9% against 7.5%).</li>"
                    "<li><b>Threat of entry: medium and changing shape.</b> A licence and capital are real barriers, and the supervisor raised capital "
                    "requirements in 2025. But new players enter through other people's platforms: Ampara reaches riders through Motoya without "
                    "building a network.</li>"
                    "<li><b>Substitutes: low to medium.</b> Large firms retain their own risks; riders fall back on family savings or go uninsured; "
                    "SOAT has no substitute because it is compulsory.</li>"
                    "<li><b>Buyer power: high.</b> Brokers place 85% of Tequendal's premiums and compare a dozen insurers; one moved €11m in 2025. In "
                    "embedded insurance the platform is the buyer: Motoya can change insurer in June 2027 and already has an offer at 35%. In SOAT "
                    "the government fixes the price.</li>"
                    "<li><b>Supplier power: high.</b> Reinsurers raised prices 25% in Colombia; in SOAT some clinics inflate claims; skilled "
                    "underwriters and actuaries are scarce and are hired away (9 of 22 left).</li></ul>"
                    "<p class=\"reco\">Verdict: a <b>moderately unattractive</b> industry on average, but not uniformly so. SOAT and motor are "
                    "structurally poor (fixed tariff and fraud; a price war led by banks); small businesses and property reward specialist "
                    "knowledge; embedded insurance grows fast but hands the power to whoever owns the customer platform.</p>"
                    "<h4>1.2 Strategy: focused differentiation, then stuck in the middle</h4><p>Before 2023 Tequendal followed a <b>focused "
                    "differentiation</b> strategy in small businesses: a narrow target (shops, workshops, warehouses in the regions) served with "
                    "something rivals did not have. On Bowman's clock, differentiation at a fair price. Evidence:</p><ul>"
                    "<li>22 underwriters who knew each region, its earthquake and flood risks and its brokers.</li>"
                    "<li>Leadership of the segment in 2022 (9% share against 7.5% for the next).</li>"
                    "<li>A combined ratio of 88%: customers paid for the knowledge and the risks were well selected.</li></ul>"
                    "<p>The integration pushed it towards the middle of the clock: Madrid's manual removed the local judgement (140 industrial "
                    "customers lost, premiums from €74m to €60m), while in motor Mena cut prices 9% to reach volume (a low price without low costs, "
                    "combined ratio from 94% to 101%).</p>"
                    "<p class=\"reco\">Tequendal went from a clear focused differentiator to a company <b>stuck in the middle</b>: neither the "
                    "cheapest nor any longer the one that knows the risk best.</p>"
                    "<h4>1.3 Entry barriers and how much is left</h4>" + T([
                        ["Licence and capital", "High, and higher since 2025", "Protects against new insurers, not against platforms that use another insurer's licence"],
                        ["Underwriting know-how", "Was high; now medium", "Underwriters down from 22 to 13; the know-how walked to Seguros Cordillera"],
                        ["Broker relationships", "Was high; now medium", "Active brokers down from 900 to 610 after the agencies and the commission cut"],
                        ["Brand and reputation", "Medium", "Brokers still “respect Tequendal's people”; complaints doubled (2.1 to 4.4)"],
                        ["Access to riders through Motoya", "Low", "Exclusivity only until June 2027; Motoya owns the data and the customer"],
                    ], ["Barrier", "Strength in 2027", "Evidence"]) +
                    "<p class=\"reco\">The barriers that mattered were people and relationships, and the integration eroded them. Tequendal can only "
                    "protect its position by rebuilding them: bring underwriting decisions back to Colombia, win the brokers back and turn the Motoya "
                    "relationship into something more than a contract that expires.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="CAGE distance, internationalisation and mode of entry",
             stem="Considering the decision Alcotán took in 2022 to grow in Latin America: <b>2.1</b> Using the most suitable model from the "
                  "course, analyse the distance between Spain and Colombia for an insurer like Alcotán, and explain which distances the plan "
                  "underestimated (40%). <b>2.2</b> Using the internationalisation matrix, identify the strategy Alcotán applied in practice and "
                  "the one that fits Tequendal's business (30%). <b>2.3</b> Was a majority acquisition the right entry mode? Should Alcotán now "
                  "buy the remaining 30%? (30%).",
             answer="<h4>Structure</h4><p>A CAGE table with what looked close in 2022 and what proved far; then the matrix, with the strategy "
                    "applied and the one recommended activity by activity; finally a verdict on the entry mode and on the 30%.</p>"
                    "<h4>2.1 CAGE: close on paper, far in insurance</h4><p>Ghemawat's CAGE framework measures distance in four dimensions "
                    "(cultural, administrative, geographic, economic); the greater the distance, the less a company's advantage travels. Distance "
                    "must be read for the industry: what matters in insurance is regulation, distribution and the risks insured.</p>" + T([
                        ["Cultural", "Same language, Spanish partners already in Colombia",
                         "A broker culture, not an agent culture; decisions taken close to the broker; “the agent is the adviser” did not travel"],
                        ["Administrative", "Investment treaty, respected supervisor",
                         "Different supervisor and rules: electronic invoicing, SOAT reporting, capital requirements raised in 2025 (€40m)"],
                        ["Geographic", "Bogotá is a direct flight from Madrid",
                         "Six or seven hours of time difference; risks Spain does not have (earthquakes, floods); a monthly committee in Madrid"],
                        ["Economic", "Fast-growing market, insurance 3% of GDP against 5.5%",
                         "Lower incomes and many motorbikes: the growth is in SOAT and riders, not in the family car and the home Alcotán knows"],
                    ], ["Distance", "What looked close in 2022", "What proved far"]) +
                    "<p class=\"reco\">The plan read the distance through the language. The real distance was administrative and economic: a different "
                    "channel, different regulation and different risks. Alcotán's advantage (exclusive agents and a Spanish motor and home book) was "
                    "precisely what did not travel.</p>"
                    "<h4>2.2 The internationalisation matrix</h4><p>The matrix crosses the <b>pressure to reduce costs</b> with the <b>pressure to "
                    "adapt locally</b>: international strategy (both low: replicate the home model and decide at home), global standardisation "
                    "(costs high), multidomestic (adaptation high) and transnational (both high: centralise what gives scale, localise what the "
                    "customer sees).</p><ul>"
                    "<li><b>What Alcotán applied: an international strategy.</b> The Spanish manual, the Spanish IT system, the reinsurance committee "
                    "in Madrid, Spanish-style agencies and a Spanish chief executive: the home model copied and controlled from Valladolid.</li>"
                    "<li><b>What the business needs: transnational.</b> Adaptation pressure is high (regulation, brokers, local risks, SOAT, riders); "
                    "cost pressure is high in a few activities (reinsurance, capital, investment management). Evidence: the one centralised activity "
                    "that saved money was reinsurance (€7m); every attempt to standardise the customer side failed (IT −€6m, agencies, manual).</li></ul>"
                    "<p class=\"reco\">Centralise reinsurance buying, capital and investments in the group; leave product, underwriting, pricing, "
                    "claims and distribution in Bogotá.</p>"
                    "<h4>2.3 The entry mode</h4><p>Entry modes run from exporting and licensing to alliances, joint ventures, acquisitions and "
                    "greenfield subsidiaries, trading control against speed and risk. In insurance, an acquisition is often the best way in: it "
                    "buys the licence, the brokers and the local knowledge that would take a decade to build. A 70% stake gave control while "
                    "keeping the founding family involved. The mistake was not the mode but the integration: Alcotán bought local knowledge and "
                    "then replaced it with its own.</p>"
                    "<ul><li><b>For buying the 30% now</b>: full control, no minority conflicts, 100% of a recovery.</li>"
                    "<li><b>Against</b>: €75m more into a business that earns 2.6% on the money already in; the family is one of the few links "
                    "with the brokers; the assembly must approve new capital and the mood is against it.</li></ul>"
                    "<p class=\"reco\">The entry mode was reasonable; do not buy the 30% now. Negotiate with the family to postpone the sale by two "
                    "years against a price formula linked to results, and keep Lucía Echeverri on the board as a bridge to the brokers.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Acquisition premium, synergies and integration risk",
             stem="Regarding the acquisition of Tequendal in 2023: <b>3.1</b> Using the model learned in the course, calculate the value Alcotán "
                  "paid for Tequendal, the premium over its standalone value and whether the synergies in the deal memo justified it (40%). "
                  "<b>3.2</b> Using the actual 2026 figures, evaluate whether the acquisition has created or destroyed value, and what return "
                  "Alcotán is earning (30%). <b>3.3</b> Identify the integration risks that materialised and explain how the integration should "
                  "have been managed (30%).",
             answer="<h4>Structure</h4><p>The synergy bridge twice, with the deal memo and with reality, then the return on Alcotán's money, then "
                    "the risks from the course checklist that came true and the integration that would have avoided them.</p>"
                    "<h4>3.1 The synergy bridge in the deal memo</h4><p>An acquisition creates value only if the synergies, net of integration "
                    "costs, are worth more than the premium paid: value to the buyer = standalone value + present value of synergies − integration "
                    "costs. Synergies are valued as a perpetuity (S ÷ r) after tax. Figures for 100% of Tequendal, r = 12%.</p>" + WORK(
                        STEP("Price paid for 100%", "€210m bought 70%.", calc=["Implied value: 210 / 0.70 = 300 €m",
                                                                                 "Price to book: 300 / 150 = 2.0 times",
                                                                                 "Price to earnings: 300 / 18 = 16.7 times"]),
                        STEP("Standalone value and premium", "Listed Colombian insurers trade at about 12 times earnings.",
                             calc=["Standalone value: 18 × 12 = 216 €m", "Premium: 300 − 216 = 84 €m", "Premium in %: 84 / 216 = 39%"]),
                        STEP("Synergies promised", "€22m a year before tax, as a perpetuity at 12%.",
                             calc=["After tax: 22 × 0.65 = 14.3 €m a year", "Present value: 14.3 / 0.12 = 119 €m",
                                   "Bridge: 216 + 119 − 25 = 310 €m"],
                             r="€310m of value against a price of €300m: on paper the deal created only €10m.")) +
                    "<p class=\"reco\">The premium of 39% (above the usual 30%) was justified only if <b>every</b> synergy arrived on time and the "
                    "integration cost no more than budgeted. The margin of safety was 3% of the price: a fragile deal from day one.</p>"
                    "<h4>3.2 The bridge with the 2026 figures</h4>" + WORK(
                        STEP("Synergies delivered", "Reinsurance worked, IT went into reverse, claims barely moved (Exhibit 1).",
                             calc=["Synergies 2026: 7 − 6 + 1 = 2 €m", "After tax: 2 × 0.65 = 1.3 €m",
                                   "Present value: 1.3 / 0.12 = 10.8 €m"]),
                        STEP("Value to the buyer today", "Same standalone value, real synergies and real integration costs.",
                             calc=["Bridge: 216 + 10.8 − 48 = 178.8 €m", "Value destroyed: 300 − 178.8 = 121.2 €m"]),
                        STEP("Return on Alcotán's money", "Alcotán's share of 2026 profit over the €210m price plus the €28m injection.",
                             calc=["Money in: 210 + 28 = 238 €m", "Share of profit: 8.9 × 0.70 = 6.2 €m", "Return: 6.2 / 238 = 2.6%"],
                             r="2.6% against the 12% promised and required.")) +
                    "<p class=\"reco\">The acquisition has <b>destroyed value</b>: about €121m for 100%, about €85m for Alcotán's 70%. Grupo "
                    "Sabana's offer (€150m against €238m in) puts a price on that loss.</p>"
                    "<h4>3.3 Integration risks that came true</h4><ul>"
                    "<li><b>Financial</b>: a high premium resting on optimistic synergies, the largest of them IT (€8m) and the riskiest.</li>"
                    "<li><b>Technology</b>: the Puente project, €31m against €14m, two systems in parallel.</li>"
                    "<li><b>Culture</b>: an agent mutual absorbing a broker insurer; the agencies set Alcotán against the brokers (900 to 610).</li>"
                    "<li><b>People</b>: the buyer lost what it paid for: 9 of 22 underwriters, turnover from 8% to 21%.</li>"
                    "<li><b>Competitors</b>: Seguros Cordillera took the people and the customers.</li></ul>"
                    "<p>How it should have been managed: integrate <b>selectively</b>. Absorb only what gives scale (reinsurance, investments, "
                    "capital) and preserve what creates the value (underwriting, brokers, claims, and IT until a tested migration); keep the key "
                    "people with retention plans; put a local leader in charge and set targets in profit and capital, not in premiums.</p>"
                    "<p class=\"reco\">Alcotán bought a specialist and integrated it as a branch. The lesson for the decision ahead is the same: "
                    "whatever option it chooses, Tequendal must be run as a company with its own judgement, not as a territory.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="BCG matrix and life cycle of Tequendal's lines",
             stem="Considering Tequendal's four lines of business: <b>4.1</b> Identify the most suitable portfolio model from the course, explain "
                  "it and place each line in it using the data in Exhibit 2 (45%). <b>4.2</b> Recommend a strategy for each line, with special "
                  "attention to SOAT (35%). <b>4.3</b> In which stage of its life cycle is each market? (20%).",
             answer="<h4>Structure</h4><p>The BCG matrix with the calculations behind each position, the matrix itself as a table, a strategy "
                    "per line that respects the money each line makes or burns, and the life cycle as a check on the growth axis.</p>"
                    "<h4>4.1 The BCG matrix</h4><p>The Boston Consulting Group matrix places each business by <b>market growth</b> (the attractiveness "
                    "of the market and the cash it needs) and <b>relative market share</b> (own share over the largest competitor's, a proxy for "
                    "cost advantage and cash generation). The dividing line for growth is the market average, 6%; for relative share, 1.</p>" + WORK(
                        STEP("Relative market share", "Tequendal's share over the largest competitor's (Exhibit 2).",
                             calc=["Motor: 6.0 / 15.0 = 0.40", "SOAT: 11.0 / 19.0 = 0.58", "Small businesses: 9.0 / 7.5 = 1.20",
                                   "Rueda Segura: 3.0 / 25.0 = 0.12"]),
                        STEP("Underwriting result by line", "Premiums × (1 − combined ratio), 2026.",
                             calc=["Motor: 128 × (1 − 101%) = −1.28 €m", "SOAT: 72 × (1 − 113%) = −9.36 €m",
                                   "Small businesses: 60 × (1 − 88%) = 7.20 €m", "Rueda Segura: 22 × (1 − 104%) = −0.88 €m",
                                   "Total: −1.28 − 9.36 + 7.20 − 0.88 = −4.32 €m"],
                             r="One line earns money; SOAT alone loses more than small businesses earn.")) + T([
                        ["High growth (above 6%)", "<b>Star</b>: small businesses and property (7%, 1.20)",
                         "<b>Question marks</b>: SOAT (8%, 0.58) and Rueda Segura (45%, 0.12)"],
                        ["Low growth (below 6%)", "<b>Cash cow</b>: none", "<b>Dog</b>: motor (3%, 0.40)"],
                    ], ["", "High relative share (above 1)", "Low relative share (below 1)"]) +
                    "<p class=\"reco\">A weak portfolio: no cash cow to fund the rest, one star that the integration shrank (premiums €74m to "
                    "€60m while its market grew 7%), and two question marks that both lose money.</p>"
                    "<h4>4.2 A strategy for each line</h4><ul>"
                    "<li><b>Small businesses and property (star): invest.</b> Give the underwriting authority back to Bogotá, rebuild the team (13 "
                    "to 22), win back the 140 industrial customers through the brokers. It earns a 12% margin and will become the cash cow when "
                    "its market matures.</li>"
                    "<li><b>Rueda Segura (question mark): invest selectively.</b> Growth is 45% but the share is 3%: it is worth it only with "
                    "data-based pricing that brings the 104% combined ratio below 100% (question 5).</li>"
                    "<li><b>SOAT (a question mark that behaves like a dog): exit.</b> A relative share of 0.58 with no route to leadership, a tariff "
                    "Tequendal cannot set and fraud it cannot control; it loses €9.4m and ties up €25m of capital. Stop renewing and run off the "
                    "book in 2027 and 2028. The argument that it brings customers does not hold when it is sold through petrol stations and "
                    "brokers who place the rest elsewhere.</li>"
                    "<li><b>Motor (dog): harvest and reprice.</b> Do not chase volume against the bank insurers; restore prices and the claims "
                    "model so the combined ratio falls below 98%, and keep it as a product the brokers need for their small business customers.</li></ul>"
                    "<h4>4.3 Life cycle</h4><ul>"
                    "<li><b>Motor: maturity</b> (3% growth, few new buyers, competition on price).</li>"
                    "<li><b>SOAT: maturity</b>, with growth that comes from the number of motorbikes, not from new demand; a regulated price.</li>"
                    "<li><b>Small businesses and property: growth</b>, as insurance spreads among small firms (7%).</li>"
                    "<li><b>Rueda Segura: introduction moving into growth</b> (45%; the product and its pricing are still being defined).</li></ul>"
                    "<p class=\"reco\">The life cycle confirms the matrix: Tequendal's future is in the two growing markets, small businesses and "
                    "riders, and that is where Camila should put the capital released by SOAT.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="MIT CISR digital business models: Rueda Segura and Motoya",
             stem="Considering the agreement between Tequendal and Motoya: <b>5.1</b> Using the MIT CISR digital business models, identify "
                  "the position of Tequendal in Rueda Segura and explain it with evidence from the case (35%). <b>5.2</b> Calculate the economics "
                  "of Rueda Segura per insured rider today, with data-based pricing and under Ampara's conditions, and explain what they show "
                  "(35%). <b>5.3</b> What should Tequendal propose to Motoya before June 2027? (30%).",
             answer="<h4>Structure</h4><p>The model and the quadrant, then the numbers per rider under three scenarios, then a proposal that "
                    "follows from both.</p>"
                    "<h4>5.1 The model and Tequendal's position</h4><p>The MIT CISR model classifies digital business models on two axes: "
                    "<b>knowledge of the end customer</b> (partial or complete) and <b>business design</b> (a value chain the company controls, or "
                    "an ecosystem of partners). Four models: <b>Supplier</b> (value chain, partial knowledge, sells through others), "
                    "<b>Omnichannel</b> (value chain, complete knowledge), <b>Modular producer</b> (ecosystem, partial knowledge: a plug-and-play "
                    "product inside other companies' platforms) and <b>Ecosystem driver</b> (ecosystem, complete knowledge: it runs the "
                    "platform and its partners).</p>"
                    "<p>In Rueda Segura, Tequendal is a <b>Modular producer</b>:</p><ul>"
                    "<li>Its cover is a module inside Motoya's app, bought with the weekly instalment; the rider sees Motoya, not Tequendal.</li>"
                    "<li>Motoya owns the customer and the data (kilometres, hours, areas); Tequendal prices everyone with one tariff.</li>"
                    "<li>The platform can swap the module: exclusivity ends in June 2027 and Ampara has offered to replace it.</li></ul>"
                    "<p>Motoya is the <b>Ecosystem driver</b>: it runs the platform where riders finance, pay and insure.</p>"
                    "<h4>5.2 Economics per rider</h4>" + WORK(
                        STEP("Today", "Average premium €260; loss ratio 70%, Motoya's commission 30%, Tequendal's own costs 4%.",
                             f="result per rider = premium × (1 − loss ratio − commission − own costs)",
                             calc=["Today: 260 × (1 − 0.70 − 0.30 − 0.04) = −10.4 €",
                                   "Whole line: 0.085 m riders × −10.4 € = −0.9 €m"]),
                        STEP("With data-based pricing", "Pricing each rider with Motoya's data; assume the loss ratio falls to 60%.",
                             calc=["Data pricing: 260 × (1 − 0.60 − 0.30 − 0.04) = 15.6 €",
                                   "At 300,000 riders: 0.30 m riders × 15.6 € = 4.7 €m"]),
                        STEP("Under Ampara's terms", "Data-based pricing but a 35% commission.",
                             calc=["Ampara terms: 260 × (1 − 0.60 − 0.35 − 0.04) = 2.6 €"],
                             r="The data is worth €26 per rider (from −10.4 to 15.6); a 35% commission would hand most of it to the platform.")) +
                    "<p class=\"reco\">The value of Rueda Segura lies in the data, and the data belongs to Motoya. A module supplier without data "
                    "competes only on commission, a race Tequendal loses.</p>"
                    "<h4>5.3 The proposal to Motoya</h4><ul>"
                    "<li><b>Share the data and the result</b>, not only the premium: a lower base commission (say 28%) plus a share of the "
                    "underwriting profit, so Motoya gains when riders are safer.</li>"
                    "<li><b>Build the pricing together</b>: a joint team, a simple data feed outside Alcotán's Spanish core system, and a pilot "
                    "with 10,000 riders before extending it (a lean test with a clear threshold: loss ratio below 62% in six months).</li>"
                    "<li><b>Add what Ampara cannot</b>: a network of repair shops and clinics for riders (Alcotán's claims model, which did not work "
                    "for cars, fits motorbikes), and fast payment of lost income.</li>"
                    "<li><b>A longer agreement</b> (five years) in exchange, with targets for both sides.</li></ul>"
                    "<p class=\"reco\">Tequendal should not try to become the ecosystem driver, which is Motoya's place, but the best module in "
                    "it: the insurer that prices riders with data and serves them fastest. If the agreement brings the loss ratio to 60%, Rueda "
                    "Segura becomes the next star; if not, Tequendal should let the exclusivity lapse rather than accept 35%.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Stakeholder map and the purpose of a mutual",
             stem="Bearing in mind that Alcotán is a mutual owned by its policyholders: <b>6.1</b> Identify the stakeholders of the decision on "
                  "Tequendal and place them in the most suitable model from the course (40%). <b>6.2</b> Is the Latin American plan consistent "
                  "with the purpose of a mutual? Support your answer with figures from the case (35%). <b>6.3</b> Can Tequendal's business with "
                  "riders create shared value? (25%).",
             answer="<h4>Structure</h4><p>A stakeholder map on Mendelow's power–interest grid with one action for each group; then the purpose "
                    "of a mutual and the figures that test the plan against it; finally shared value with riders.</p>"
                    "<h4>6.1 Stakeholders on the power–interest grid</h4><p>Stakeholders are the groups that affect or are affected by the "
                    "decision. Mendelow's grid places them by <b>power</b> and <b>interest</b>: manage closely those with both, keep satisfied "
                    "the powerful with less interest, keep informed the interested with little power, monitor the rest.</p>" + T([
                        ["Assembly of delegates and member-elected directors (Anselmo Gil)", "High", "High", "Manage closely: they approve capital in March"],
                        ["Rosa Villalba and the management in Valladolid", "High", "High", "Manage closely: agree the numbers before the board"],
                        ["Colombian supervisor", "High", "Medium", "Keep satisfied: capital, complaints (4.4), SOAT run-off"],
                        ["Echeverri family (30%)", "Medium", "High", "Manage closely: its right to sell and its link with brokers"],
                        ["Brokers (85% of premiums)", "Medium", "High", "Keep informed and win back: commissions, speed of decisions"],
                        ["Motoya", "Medium", "High", "Negotiate: the exclusivity ends in June 2027"],
                        ["Tequendal's employees and underwriters", "Low", "High", "Keep informed: retention, local authority"],
                        ["Grupo Sabana", "Medium", "Medium", "Keep satisfied: its offer expires on 28 February"],
                        ["Riders and small business customers", "Low", "Medium", "Monitor: service, claims paid on time"],
                    ], ["Stakeholder", "Power", "Interest", "Action"]) +
                    "<h4>6.2 The plan and the purpose of a mutual</h4><p>A mutual exists to give its members good insurance at a fair cost over "
                    "the long term; it has no shareholders who demand growth. Growing abroad is consistent with that purpose only if it makes the "
                    "mutual stronger for its members: more diversification, more scale in reinsurance, a return that at least matches what the "
                    "money would earn at home.</p>" + WORK(
                        STEP("What the members have given up", "Rebate per member, before and after the cut.",
                             calc=["Rebate 2025: 30 / 1.9 = 15.8 € per member", "Rebate 2026: 15 / 1.9 = 7.9 € per member"]),
                        STEP("How much of the mutual is in Colombia", "Money paid and spent against own funds of €1,450m.",
                             calc=["Money in Colombia: 238 + 48 = 286 €m", "Share of own funds: 286 / 1,450 = 19.7%"],
                             r="Almost a fifth of the members' own funds, earning 2.6%.")) +
                    "<ul><li><b>For consistency</b>: diversification away from a Spanish motor price war; group reinsurance savings (€7m); a "
                    "mutual can take a long view that listed insurers cannot.</li>"
                    "<li><b>Against</b>: solvency from 228% to 196%; the rebate halved; the accounts approved with only 61%; the plan was justified "
                    "in premiums, a growth target, not in value for members.</li></ul>"
                    "<p class=\"reco\">As executed, the plan drifted away from the purpose. It can be made consistent only if it is restated in "
                    "members' terms: a return above 12% on the money in Colombia, a ceiling on capital and a date to check it.</p>"
                    "<h4>6.3 Shared value with riders</h4><p>Shared value means creating economic value by solving a social problem. Riders "
                    "are young, informal workers who lose their income when their motorbike is stolen or they are injured.</p><ul>"
                    "<li><b>Social value</b>: cover for lost income and theft for about €5 a week, for 85,000 people with little access to insurance.</li>"
                    "<li><b>Economic value</b>: a growing market (45%), and data-based pricing that rewards safe riding lowers both accidents and "
                    "claims.</li>"
                    "<li><b>Condition</b>: transparent prices, fast claims and no selling of cover riders do not need; complaints are already 4.4 "
                    "per 10,000 policies.</li></ul>"
                    "<p class=\"reco\">Yes: Rueda Segura is the part of Tequendal closest to the mutual's origins, insurance for working people on "
                    "the road, and the argument Camila can use with the delegates.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="McKinsey 7S, control systems and leadership of the integration",
             stem="Focusing on the way Alcotán has run Tequendal since 2023: <b>7.1</b> Using the most suitable model from the course, diagnose "
                  "why the integration failed and what must change (50%). <b>7.2</b> Evaluate the planning and control system applied to "
                  "Tequendal and propose a better one (25%). <b>7.3</b> What kind of leadership does Camila Restrepo need to exercise? (25%).",
             answer="<h4>Structure</h4><p>The 7S as a table, today against what is needed, with a line on fit; then the control system, from "
                    "the wrong responsibility centre to the right one; finally the leadership, tied to her position between Bogotá and Valladolid.</p>"
                    "<h4>7.1 The McKinsey 7S</h4><p>The 7S model holds that a strategy works only if seven elements pull the same way: three hard "
                    "(strategy, structure, systems) and four soft (shared values, style, staff, skills). At Tequendal each one pulled towards "
                    "“be a Spanish branch”, against a business that needed local judgement.</p>" + T([
                        ["Strategy", "Premium growth; copy the Spanish model", "Profitable specialist: small businesses, riders with data; exit SOAT"],
                        ["Structure", "Country reporting into Madrid's functional committees; claims over €15,000 to Madrid",
                         "Tequendal as a company with its own authority; Alcotán keeps reinsurance, capital and investments"],
                        ["Systems", "Puente migration; monthly report of premiums and agencies", "Keep Tequendal's system with simple data links; report on profit and capital"],
                        ["Shared values", "“The agent is the adviser”", "The mutual's value of service, translated to brokers and riders"],
                        ["Style", "Decisions in monthly committees in Madrid", "Decisions close to the broker, in days"],
                        ["Staff", "Spanish expatriate chief executive; turnover 21%", "Local leadership; retention plan for underwriters"],
                        ["Skills", "Spanish motor and home, agents", "Regional underwriting, broker management, data pricing"],
                    ], ["S", "2023 to 2026", "What is needed"]) +
                    "<p class=\"reco\">The 7S were consistent with each other, but consistent with the wrong strategy. Camila must change the "
                    "hard S first (authority, targets, systems) and keep the soft S of the old Tequendal that brokers still respect.</p>"
                    "<h4>7.2 Planning and control</h4><p>Control systems set what each manager is responsible for and measure it. Tequendal was "
                    "run as a <b>revenue centre</b> (premiums, 70% of the bonus) when it is a <b>profit and investment centre</b>: its manager "
                    "decides prices, risks and capital, so must answer for them.</p><ul>"
                    "<li><b>What failed</b>: a volume target led to the 9% price cut and the 101% motor combined ratio; capital and solvency "
                    "were nobody's target; the report showed activity, not results.</li>"
                    "<li><b>What to put in place</b>: targets on combined ratio, return on capital and solvency; a bonus split between profit "
                    "(40%), combined ratio (30%) and broker and customer indicators (30%); a quarterly scorecard to the board; gates at dates "
                    "agreed in advance.</li></ul>"
                    "<h4>7.3 Leadership</h4><p>Camila needs <b>transformational leadership</b> towards Tequendal, to restore pride and bring back "
                    "brokers and underwriters (she built the business and left because of the integration: her return is itself a message), "
                    "combined with a clear <b>transactional</b> side towards Valladolid: numbers, dates and commitments the board can check. She "
                    "also needs governance on her side: direct reporting to Larrauri, which she has, and a voice for Tequendal in the decisions on "
                    "reinsurance and capital.</p>"
                    "<p class=\"reco\">The integration failed because Alcotán ran a broker insurer with an agent mutual's structure, systems and "
                    "people. Camila's leadership must make Tequendal Colombian again while making it accountable to the mutual in the terms the "
                    "mutual understands: profit, capital and dates.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2030",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What "
                  "is your final recommendation to Camila Restrepo for the board meeting of 26 January 2027? Make a qualitative and quantitative "
                  "proposal for Tequendal for the period 2027 to 2030 (80%). <b>8.2</b> Identify the main risks of your plan and the indicators "
                  "the board and the assembly should follow (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence; the diagnosis behind it; the plan on four axes; the numbers with their "
                    "assumptions, compared with Grupo Sabana's offer; then the risks and a scorecard with a gate.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Keep the 70%, do not buy the 30% now, and refocus Tequendal as a profitable "
                    "specialist in small businesses and riders: exit SOAT, reprice motor, give authority back to Bogotá, with a gate at the end of "
                    "2028 at which Alcotán sells if the numbers are not met.</p>"
                    "<p><b>Diagnosis</b>: a moderately unattractive industry with two attractive segments; a portfolio with one star the "
                    "integration shrank and a SOAT line that loses €9.4m; an acquisition that has destroyed about €85m for Alcotán; a failure of "
                    "implementation more than of the market.</p>"
                    "<p><b>The plan, on four axes</b>:</p><ol>"
                    "<li><b>Portfolio</b>: run off SOAT in 2027 and 2028 and release €25m of capital; reprice motor to a 97% combined ratio; grow "
                    "small businesses 12% a year.</li>"
                    "<li><b>Riders</b>: a new agreement with Motoya on data and shared results; 300,000 riders by 2030 at a 94% combined ratio.</li>"
                    "<li><b>Organisation</b>: a transnational split (group reinsurance and capital; everything else in Bogotá); stop Puente; close "
                    "the agencies that do not pay and restore the brokers' commission.</li>"
                    "<li><b>People and control</b>: rebuild underwriting to 22, retention plans, targets in profit and capital.</li></ol>"
                    "<h4>The numbers</h4><p>Assumptions: motor premiums flat at €128m; small businesses grow 12% a year from €60m; riders at "
                    "€260 each; investment income €22m in 2030; tax 35%.</p>" + WORK(
                        STEP("Premiums in 2030", "Four years of growth in small businesses; SOAT at zero.",
                             calc=["Growth factor: 1.12 × 1.12 × 1.12 × 1.12 = 1.574",
                                   "Small businesses: 60 × 1.574 = 94.4 €m",
                                   "Rueda Segura: 0.30 m riders × 260 € = 78.0 €m",
                                   "Total: 128 + 94.4 + 78.0 = 300.4 €m"]),
                        STEP("Underwriting result in 2030", "Premiums × (1 − target combined ratio): 97%, 88%, 94%.",
                             calc=["Motor: 128 × 3% = 3.8 €m", "Small businesses: 94.4 × 12% = 11.3 €m",
                                   "Rueda Segura: 78.0 × 6% = 4.7 €m", "Total: 3.8 + 11.3 + 4.7 = 19.8 €m"]),
                        STEP("Net profit and Alcotán's share", "Add investment income, take tax off.",
                             calc=["Before tax: 19.8 + 22 = 41.8 €m", "Net profit: 41.8 × 0.65 = 27.2 €m",
                                   "Alcotán's 70%: 27.2 × 0.70 = 19.0 €m"]),
                        STEP("Against the offer", "Selling today gives €150m; keeping means giving that up. The €238m already in is sunk.",
                             calc=["Return on the €150m given up: 19.0 / 150 = 12.7%",
                                   "If the 30% is bought: 27.2 / (150 + 75) = 12.1%"],
                             r="Keeping clears the 12% hurdle if the plan is delivered, with little to spare; buying the 30% adds risk "
                               "for almost no extra return.")) +
                    "<p>The 20% premium target goes: with Spain growing 2% a year (about €2,251m), Latin America would be about 12% of the group "
                    "in 2030, enough if it earns its return.</p>"
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>Motoya signs with Ampara</b>: Rueda Segura disappears and the 2030 profit falls by €4.7m before tax; prepare a "
                    "second platform partner.</li>"
                    ""
                    "<li><b>The assembly refuses capital</b>: the plan needs no new capital; say so.</li>"
                    "<li><b>Colombian peso and interest rates</b>: they move investment income and the profit in euros.</li></ul>" + T([
                        ["Combined ratio", "101.5%", "Below 97%", "About 93%"],
                        ["Net profit (€m)", "8.9", "Above 18", "27"],
                        ["Return on the €150m forgone", "4.1%", "Above 8%", "Above 12%"],
                        ["Solvency ratio", "128%", "Above 150%", "Above 160%"],
                        ["Active brokers", "610", "800", "900"],
                        ["Riders insured", "85,000", "180,000", "300,000"],
                        ["Underwriter turnover", "21%", "Below 12%", "Below 8%"],
                    ], ["Indicator", "2026", "Gate, end of 2028", "Target 2030"]) +
                    "<p class=\"reco\">If at the end of 2028 the combined ratio is above 97% or profit below €18m, Alcotán should sell, with a "
                    "healthier Tequendal that will fetch more than €150m. The board and the assembly get one page each quarter with these seven "
                    "lines.</p>"),
    ],
)

CASES = [N11]
