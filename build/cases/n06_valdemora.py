"""New exam-style case qz-n06 (kind="new"): Banco Valdemora, a regional bank going digital.

The statement follows the format of the course case (Termoibérica); the eight questions follow last year's final exam (Veritas),
1.25 points each. All companies, people and figures are fictional. Every number in a model answer follows from the case.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

R = lambda s: '<p class="reco">%s</p>' % s
UL = lambda items: "<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items)


N06 = dict(
    id="qz-n06", kind="new", order=6,
    title="Banco Valdemora: a regional bank goes digital",
    toc="Banco Valdemora",
    top=[8, 3, 4, 6, 2, 10],
    meta="Exam-style case, the whole course, 10 points, about 3 hours",
    card=dict(sector="Banking", type="Digital transformation, the whole course",
              brief="A regional bank of farms and villages launched an app, closed branches and built a farming platform: the app works, the "
                    "platform has not taken off and the territory is up in arms.",
              ask="Which digital business model, plan and control system should the CEO take to the board for 2027–2029?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Banco Valdemora case, fictitious teaching case",
             title="Banco Valdemora: a regional bank goes digital", sub="Case on digital transformation and strategy implementation"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Banco Valdemora: from savings bank to app</h4>",
        "<p>Banco Valdemora S.A. is the bank of the farms and villages of Castilla y León. It was born in 1904 as the Caja de Ahorros de "
        "Valdemora, a provincial savings bank founded by a group of landowners and parish priests to lend to farmers who had no access to "
        "credit, and it became a commercial bank in 2013, when the reform of the savings banks forced it to transfer its business to a "
        "public limited company. The Fundación Valdemora, heir to the old savings bank, kept 62% of the shares; the rest was placed with some "
        "9,000 local investors and two regional business families. The bank has its head office in Palencia. At the end of 2023 it had €21bn "
        "of assets, 1.1 million active customers, 310 branches, 2,450 employees and gross income of €520m, and it earned a net profit of "
        "€96m.</p>",
        "<p>Its advantage has always been proximity. In 180 villages it is the only bank with a branch, and it finances one farm in three in "
        "the region. Agriculture and agri-food SMEs account for 34% of the loan book, and the bank's 120 agricultural specialists know the "
        "crops, the cooperatives and the calendar of the EU farm subsidies better than any rival. Farmers say that the Valdemora manager "
        "“knows the client's grandfather”, and default on farm loans has stayed below 1.5% through three droughts. The foundation spends the "
        "dividends it receives, about €40m a year, on social work, culture and rural development, which gives the bank a reputation in the "
        "region that no national competitor has.</p>",
        "<p>Its weaknesses are age and cost. The average customer is 58 years old and only 19% of the new current accounts of 2023 were opened "
        "by people under 35. The cost-to-income ratio was 61%, against 45–50% at the large national banks, and the app was rated 2.9 out of 5 "
        "in the stores. A further 38% of new farm loans came through cooperatives and machinery dealers that sent their members to the bank "
        "for financing: Valdemora knew those farmers through a loan file, not through a relationship.</p>",
        "<p>In September 2023 the board appointed a new chief executive, Lucía Arroyo, 47, an economist from Valladolid who had led the digital "
        "unit of a national bank for six years. The chairman of the foundation and of the board, Ignacio Peral, summed up her mandate in the "
        "press release: “to modernise the bank without losing what makes it different”.</p>",
        "<h4>2. The plan “Valdemora 2027”</h4>",
        "<p>In November 2023 the board approved the plan “Valdemora 2027”, with an IT and digital budget of €95m for 2024–2026. The two national banks present in the region were closing branches "
        "in villages and competing on price and on their apps; Caja Rural del Duero, a cooperative bank with deep roots among cereal growers, "
        "was the main rival in farm credit; and neobanks offered free accounts and instant payments and were winning the young customers of "
        "Valladolid, Burgos and León. Interest rates, after a decade at zero, had risen in 2022 and 2023 and had inflated the margins of every "
        "bank, but analysts expected them to fall again from 2025. And the national campaign of 2022 against the financial exclusion of older "
        "people had made the banks commit to keep in-person service for those who needed it. The plan had three pillars.</p>",
        "<p><b>A new app.</b> Fully digital onboarding in ten minutes, a single customer data platform, and loans, insurance and funds that "
        "could be bought from the phone. The targets for 2026 were 65% of customers digitally active, 35% of new accounts opened by people "
        "under 35 and 40% of products sold through digital channels.</p>",
        "<p><b>A lighter network.</b> Close 90 branches (from 310 to 220), turn 40 of the rest into “agro hubs” with specialised farm advisers, "
        "add video advice for customers whose branch closed, and reduce the staff from 2,450 to 2,150 through early retirement. Each branch "
        "closed would save about €0.4m a year, and the average employee costs the bank €62,000 a year. The cost-to-income ratio would fall to "
        "52%.</p>",
        "<p><b>Campo Abierto.</b> The most ambitious pillar: a digital platform where farmers would run their farm. Third parties (input "
        "distributors, machinery dealers, a crop insurer, an agtech start-up selling weather and soil data, independent agronomists) would sell "
        "through it, while the bank provided payments, working capital and help with the application for the EU farm subsidies. Valdemora "
        "would earn a 4% fee on partner sales and €15 a month from farms buying the premium data service. The targets for 2026 were 18,000 "
        "farms, 60 partners and €9m of revenue, with a budget of €22m inside the €95m. The slogan of the board presentation was “the place "
        "where the farm is run”.</p>",
        T([
            ["Branches in the region", "310", "190", "240", "0"],
            ["Share of farm lending in the region", "31%", "24%", "22%", "under 1%"],
            ["Cost-to-income ratio", "61%", "55%", "47%", "losses"],
            ["Average age of the customer", "58", "55", "47", "31"],
            ["App rating in the stores (out of 5)", "2.9", "3.6", "4.5", "4.7"],
            ["Why customers choose it", "Proximity, knowledge of the farm, trust", "Farm credit, ties with the cooperatives",
             "Price, product range, app", "Free account, instant payments"],
        ], ["Banking in Castilla y León, 2023", "Banco Valdemora", "Caja Rural del Duero", "Two national banks (together)", "Neobanks"],
            num=(1, 2, 3, 4)),
        "<h4>3. Two years of implementation: what worked and what broke</h4>",
        "<p>By the end of 2026 the results were mixed (Exhibit 1). Gross income had reached €548m and net profit €104m, helped more by interest "
        "rates than by the plan. The cost-to-income ratio stood at 57%, not 52%, and IT and digital spending had reached €118m against the "
        "€95m budgeted. The strategy team estimated that the expected fall in rates would remove about €30m a year of gross income by "
        "2028.</p>",
        "<p><b>The app.</b> The app worked. Onboarding took eleven minutes, the rating rose to 4.3, 58% of customers were digitally active and "
        "the share of new accounts opened by people under 35 rose from 19% to 27%. Digital sales, however, stopped at 31% of products against "
        "40% planned.</p>",
        "<p><b>Campo Abierto.</b> The platform was built in fourteen months by a team of 60 people and an external developer, and it was "
        "launched in May 2025 in the nine provinces at once, with eleven modules and a €3m advertising campaign, before any pilot with real "
        "farmers. It cost €31m against the €22m budgeted. Farmers registered to file the subsidy application, which Valdemora offered free, "
        "and 70% of them used nothing else. The large input distributors refused to join: the platform would show their prices next to their "
        "competitors' and the bank would own the data on their customers. In 2025 the two largest cooperatives of the region, Unión Cerealista "
        "del Duero and Agrocampo, launched their own app for their 21,000 member farms, with Caja Rural del Duero inside it.</p>",
        "<p><b>A signal from Benavente.</b> In October 2025 the agro hub of Benavente (Zamora), on its own initiative, began to offer through "
        "the app an advance on the EU subsidy payment, approved in 48 hours, to farmers whose payment was late. In three months 900 farms took "
        "it, with an average advance of €14,000 and no defaults. The pilot cost €0.4m, mostly the time of two analysts and a simple form built "
        "on the existing app. The head of agribusiness, Elena Robles, asked to extend it to all the agro hubs; the digital team, busy with the "
        "marketplace roadmap, put it in the queue for 2027.</p>",
        "<p><b>Technology.</b> The core banking system dated from 1998. The digital team needed nine months to obtain access to customer data, "
        "three releases of Campo Abierto were delayed, and the single customer data platform promised in the plan was half built.</p>",
        "<p><b>Structure and incentives.</b> The digital team, which grew from 25 to 140 people, is led by the chief digital officer, Martín "
        "Ochoa, recruited from a neobank, and reports to the CEO; many of its members work from Madrid. The branch network, with 1,900 people, "
        "reports to the retail director, Ramón Gil, who has spent 31 years at Valdemora. Campo Abierto is a project inside the digital team, "
        "while the agricultural specialists sit in the branches. Branch managers are measured and paid on the loans, insurance and funds sold "
        "in their branch; a product that a customer of the branch buys in the app is credited to “digital”. Every quarter the board receives a "
        "two-page report with app downloads, app rating and net promoter score.</p>",
        "<p><b>People.</b> The average age of branch staff is 52 and only 35% have had digital training (the plan said 80%). The digital team, "
        "paid about 40% more than a branch manager, loses 22% of its people every year. The culture of the bank is prudent and personal; the "
        "digital team talks about sprints and minimum viable products. In the corridors of Palencia the two groups are known as “the bank” "
        "and “Madrid”.</p>",
        "<p><b>The territory.</b> The branch closures were announced from the head office in February 2025 without negotiating the calendar. "
        "The main union called two strikes, the mayors of 30 villages protested in front of the head office and the regional government, "
        "which keeps part of its accounts at Valdemora, threatened to move them. The bank froze the closures at 236 branches and answered with "
        "four mobile branches that visit 60 villages a week.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board meets on 15 January 2027. The strategy team has prepared three options for 2027–2029 (Exhibit 2): (A) grow Campo "
        "Abierto by opening it to many more partners and buying the agtech start-up; (B) turn Valdemora's farm credit and its advance on "
        "subsidy payments into plug-in products that cooperatives and dealers can offer inside their own apps through APIs; (C) close the "
        "marketplace, keep the subsidy module inside the bank's app and invest in joining up branches, agro hubs and app around Valdemora's "
        "own customers. The options are not exclusive, but the budget is limited.</p>",
        "<p>The positions are known. Ignacio Peral wants stable dividends for the foundation and no more conflicts with the mayors: “this bank "
        "exists for the villages”. Martín Ochoa defends option A: platforms are won by whoever gets there first, and stopping now would waste "
        "€31m. Elena Robles defends option B: farmers want credit where they already are, and Benavente proves it. Ramón Gil believes the "
        "problem is not the strategy but that the app was built against the branches. The two independent directors ask for a clear choice "
        "with numbers and want to know why the first two years went as they did. Lucía Arroyo has to present a proposal in four parts:</p>",
        "<ol><li>A diagnosis: the environment, Valdemora's competitive position, its portfolio of businesses and what it can build on.</li>"
        "<li>A strategic choice: which digital business model Valdemora should pursue, which option or combination of options, and with "
        "what numbers.</li>"
        "<li>An implementation plan: organisation, incentives, people, the network and the territory, and how the next digital products "
        "will be tested before they are scaled.</li>"
        "<li>A control system: the targets for 2029 and the indicators on which the board should judge the plan every quarter.</li></ol>",
        "<p>Lucía Arroyo knows that the bank has had three years and €118m to show that it can change. She also knows that the board will not "
        "give her another three without numbers, and that the villages, the union and the cooperatives will be watching what Valdemora does "
        "next.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. “Valdemora 2027”: starting point, plan and actual figures", html=T([
            ["Active customers (thousand)", "1,100", "1,150", "1,060"],
            ["Digitally active customers (% of active)", "41%", "65%", "58%"],
            ["New accounts opened by under-35s (%)", "19%", "35%", "27%"],
            ["Products sold through digital channels (% of sales)", "12%", "40%", "31%"],
            ["App net promoter score", "+4", "+30", "+22"],
            ["Branches", "310", "220", "236"],
            ["Employees", "2,450", "2,150", "2,290"],
            ["Gross income (€m)", "520", "560", "548"],
            ["Operating costs (€m)", "317", "291", "312"],
            ["Cost-to-income ratio", "61%", "52%", "57%"],
            ["Net fee income (€m)", "118", "140", "126"],
            ["Net profit (€m)", "96", "120", "104"],
            ["Campo Abierto: registered farms", "n. a.", "18,000", "6,300"],
            ["Campo Abierto: partners selling on the platform", "n. a.", "60", "14"],
            ["Campo Abierto: registered farms that bought from a partner", "n. a.", "50%", "12%"],
            ["Campo Abierto: revenue (€m)", "n. a.", "9.0", "1.8"],
            ["Campo Abierto: cost, cumulative 2024–2026 (€m)", "n. a.", "22", "31"],
            ["IT and digital spending, cumulative 2024–2026 (€m)", "n. a.", "95", "118"],
            ["Staff with digital training (%)", "8%", "80%", "35%"],
            ["Digital team turnover (% a year)", "n. a.", "10%", "22%"],
        ], ["Indicator", "2023", "Plan 2026", "Actual 2026"], num=(1, 2, 3))),
        dict(title="Exhibit 2. Business lines in 2026 and the strategy team's options for 2027–2029", html=T([
            ["Farm and agri-food lending", "160", "3%", "31%", "24%"],
            ["SME lending (other sectors)", "95", "3%", "21%", "19%"],
            ["Residential mortgages", "120", "2%", "14%", "22%"],
            ["Insurance and asset management", "70", "7%", "12%", "16%"],
            ["Consumer lending and cards", "60", "6%", "8%", "20%"],
            ["Campo Abierto (digital services for farms)", "1.8", "35%", "6%", "20%"],
            ["Treasury and other", "41.2", "n. a.", "n. a.", "n. a."],
            ["Total", "548", "", "", ""],
        ], ["Business line", "Gross income 2026 (€m)", "Market growth in the region (% a year)", "Valdemora's share of the regional market",
            "Share of the largest rival"], num=(1, 2, 3, 4)) +
            "<p>The banking market of the region as a whole grew 4% a year in 2024–2026. For Campo Abierto, share is the percentage of the "
            "region's 105,000 farms registered on the platform; the largest rival is the cooperatives' app.</p>" + T([
            ["Investment 2027–2029 (€m)", "38", "12", "15"],
            ["Annual contribution at run rate, from 2030 (€m)", "9.0", "4.0", "5.0"],
            ["Condition to reach the run rate", "25,000 farms and 120 partners", "9 cooperatives and 3 dealer platforms connected",
             "45% of products sold digitally"],
            ["Probability of meeting the condition (team estimate)", "35%", "60%", "75%"],
            ["Who owns the relationship with the farmer", "Valdemora", "The cooperative or the dealer", "Valdemora"],
            ["Main risk", "Partners stay away; one or two platforms per domain survive", "Thin margin per loan; partners can plug in another bank",
             "Little growth among farmers who are not customers"],
        ], ["Option", "A. Grow Campo Abierto", "B. Plug-in products (APIs)", "C. Join up branches and app"])),
        dict(title="Exhibit 3. Voices of the organisation (CEO interviews, November 2026)", html=T([
            ["Branch manager, village in Zamora", "If a client of mine signs a loan in the app, the sale goes to Madrid. Why would I tell him to "
             "download it?"],
            ["Martín Ochoa, chief digital officer", "We built the platform in fourteen months. The bank took nine of them to give us access to "
             "customer data."],
            ["Elena Robles, head of agribusiness", "Farmers come for the subsidy form, not for a marketplace. What they want from us is credit "
             "when the subsidy is late."],
            ["Commercial director, large input distributor", "Why would I put my prices on a bank's website next to my competitors' and hand it "
             "my customer data?"],
            ["Union representative", "Closing the branch in a village of 400 people is closing the village. Nobody asked us how to do it."],
            ["President of Unión Cerealista del Duero", "Our members already use our app. If Valdemora gave us a button to offer its credit "
             "inside it, we would talk tomorrow."],
            ["Independent director", "Every quarter I am shown the app's rating. I do not know whether we are building a business."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Banco Valdemora operates, in 2027: <b>1.1</b> To evaluate the "
                  "competitive situation of retail banking in Castilla y León, identify the most suitable model learned in the course, explain "
                  "it and apply it, concluding on the attractiveness of the sector for a bank like Valdemora (35%). <b>1.2</b> Identify the "
                  "competitive strategy that Valdemora has followed historically and support it with evidence from the case (30%). <b>1.3</b> "
                  "Define which entry barriers protect Valdemora's business and how it can defend its position against national banks, "
                  "neobanks and the cooperatives' app (35%).",
             answer="<h4>Structure</h4><p>Three parts weighted 35/30/35: Porter's five forces with a verdict on attractiveness, backed by the "
                    "cost gap with the national banks; the generic strategy with evidence; the barriers and how to defend them.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profitability an industry allows: "
                    "rivalry, threat of entry, substitutes, and the bargaining power of buyers and suppliers. The stronger they are, the less "
                    "profit is left. Industry: <b>retail and farm banking in Castilla y León</b>.</p>" + WORK(
                        STEP("Valdemora's cost gap", "What Valdemora's 2026 costs would be at the national banks' 47% cost-to-income "
                             "(table in section 2 and Exhibit 1).",
                             f="excess cost = actual costs − gross income × rivals' cost-to-income",
                             calc=["Costs at 47%: 548 × 47% = 257.6 €m",
                                   "Excess cost: 312 − 257.6 = 54.4 €m a year"],
                             r="Valdemora spends about €54m a year more than a national bank would on the same income.")) +
                    UL(["<b>Rivalry: high.</b> Two national banks with 47% cost-to-income and apps rated 4.5; Caja Rural del Duero with 24% "
                        "of farm lending; a market growing 4% a year; products (accounts, mortgages) that look the same.",
                        "<b>Threat of entry: high in retail, low in farm credit.</b> Neobanks need no branches (free accounts, average customer "
                        "31). Farm credit needs knowledge of crops and subsidies, which they lack.",
                        "<b>Substitutes: rising.</b> The cooperatives' app with 21,000 member farms, dealer financing at the point of sale, "
                        "payment apps.",
                        "<b>Buyer power: medium and rising.</b> Switching an account takes minutes in an app; large farms and agri-food SMEs "
                        "negotiate; the elderly rural customer has little choice.",
                        "<b>Supplier power: medium.</b> Deposits are cheap but the rate cycle is set by the ECB; scarce digital talent (22% "
                        "turnover) and the IT vendors of a 1998 core have power."]) +
                    R("Verdict: a <b>mature, moderately unattractive</b> industry, squeezed by low-cost rivals and new entrants in retail. It "
                      "stays attractive only in the niche where knowledge matters: farm and agri-food banking.") +
                    "<h4>1.2 Historical strategy: focused differentiation</h4><p>In Porter's terms Valdemora has competed by "
                    "<b>differentiation with a narrow scope</b> (route 5 on Bowman's clock): a different service for a segment, the farms and "
                    "villages of one region, not low prices.</p>" +
                    UL(["<b>Narrow scope</b>: one region, 34% of the loan book in agriculture and agri-food, one farm in three financed.",
                        "<b>Differentiation by knowledge and proximity</b>: 120 agricultural specialists, the only branch in 180 villages, the "
                        "manager who “knows the client's grandfather”, default below 1.5% through three droughts.",
                        "<b>Not cost leadership</b>: 61% cost-to-income against 47%, an app rated 2.9."]) +
                    R("A sound focus strategy, but the focus was paid for with a high-cost network; the digital plan tried to fix the cost "
                      "without losing the difference.") +
                    "<h4>1.3 Entry barriers and how to defend them</h4>" +
                    UL(["<b>Knowledge and data of the farm</b>: crops, subsidy calendar, 120 specialists, a low default record.",
                        "<b>Trust and the foundation</b>: €40m a year of social work, 120 years in the region.",
                        "<b>Physical presence</b>: 236 branches and 40 agro hubs where no one else is.",
                        "<b>Regulation and capital</b>: a banking licence and solvency rules stop most fintechs from lending."]) +
                    "<p>They are high against neobanks in farm credit but <b>low in everyday banking</b>, and the cooperatives' app attacks the "
                    "barrier that matters most, the relationship with the farmer. To defend:</p>" +
                    UL(["Turn knowledge into speed: the Benavente advance approved in 48 hours is hard for a national bank to copy.",
                        "Be inside the cooperatives' app instead of fighting it, so the rival bank does not keep that channel alone.",
                        "Close the €54m cost gap so the price of everyday products does not push young customers away."]) +
                    R("Valdemora's barriers are knowledge, trust and presence, not technology; the plan must use digital tools to make them "
                      "faster and cheaper, not to replace them.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL and SWOT in 2027",
             stem="Taking into account the environment in which Banco Valdemora operates: <b>2.1</b> Apply the PESTEL model and analyse the "
                  "environment of a regional bank like Valdemora in 2027, saying for each factor whether it is an opportunity or a threat "
                  "(50%). <b>2.2</b> Elaborate a SWOT diagnosis of Valdemora at the current moment and draw the main strategic implication "
                  "(50%).",
             answer="<h4>Structure</h4><p>A PESTEL table with one line per factor, its evidence and its sign for Valdemora; then a SWOT whose "
                    "strengths and weaknesses are internal and whose opportunities and threats come from the PESTEL and the five forces; then "
                    "a line crossing the two (what the SWOT means).</p>"
                    "<h4>2.1 PESTEL in 2027</h4><p>PESTEL scans the macro-environment, the factors no company controls, to find the ones that "
                    "will change the industry.</p>" + T([
                        ["Political", "Pressure from mayors and the regional government against closures; EU farm policy and its subsidies; "
                         "rural depopulation on the political agenda.", "Threat (closures) and opportunity (subsidy-linked credit)"],
                        ["Economic", "Rates expected to fall, about €30m a year less gross income by 2028; farm income volatile with droughts "
                         "and prices; late subsidy payments.", "Threat to margins, opportunity in working-capital credit"],
                        ["Social", "Ageing villages (average customer 58) and a 2022 campaign against the financial exclusion of older "
                         "people; young customers who want an app.", "Both: two segments with opposite needs"],
                        ["Technological", "Mobile banking, APIs and open banking, cloud cores, data and satellite agronomy; neobanks "
                         "with apps rated 4.7.", "Opportunity, and a threat if Valdemora stays slow"],
                        ["Ecological", "Droughts and climate risk on the farm book; EU demands on sustainable farming; green finance.",
                         "Risk on the loan book, opportunity in transition loans"],
                        ["Legal", "Banking solvency rules, open-banking rules that let third parties plug into banks, data protection, "
                         "commitments on in-person service for older people.", "Opportunity for plug-in products, compliance cost"],
                    ], ["Factor", "Evidence in 2027", "For Valdemora"]) +
                    R("The environment pushes in two directions at once: digital and cheaper for the young and for efficiency, present and "
                      "human for the villages. Open banking makes the plug-in model (option B) possible.") +
                    "<h4>2.2 SWOT today</h4>" + T([
                        ["<b>Strengths</b>: farm knowledge and 31% of farm lending; only bank in 180 villages; trust and a foundation that "
                         "returns €40m a year; low default; an app that now works (4.3, 58% digitally active); the Benavente product.",
                         "<b>Weaknesses</b>: 57% cost-to-income, about €54m a year above a national bank; a 1998 core; two cultures and "
                         "incentives against the app; 35% of staff trained; Campo Abierto at 35% of its farm target."],
                        ["<b>Opportunities</b>: open banking and APIs; cooperatives ready to talk (21,000 farms); late subsidies that create "
                         "demand for advances; green and transition finance for farms; young customers in the cities.",
                         "<b>Threats</b>: falling rates; neobanks and national banks in everyday banking; the cooperatives' app with a rival "
                         "bank inside; political conflict over closures; droughts."],
                    ], ["Helpful", "Harmful"]) +
                    R("Implication: use the strengths (farm knowledge, trust) to seize the open-banking opportunity through the cooperatives, "
                      "and fix the cost weakness before falling rates expose it. The SWOT points to options B and C, not to A.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="VRIO and value chain",
             stem="Understanding the resources and capabilities that Banco Valdemora has built over 120 years: <b>3.1</b> Identify its main "
                  "resources and capabilities and apply the VRIO model to them (50%). <b>3.2</b> Using Porter's value chain, explain which "
                  "activities the digital plan has changed and where Valdemora creates or loses value (25%). <b>3.3</b> Conclude whether "
                  "Valdemora has a sustainable competitive advantage and on which resources the 2027–2029 plan should be built (25%).",
             answer="<h4>Structure</h4><p>A VRIO table (one row per resource, four yes/no questions and the result), then the value chain "
                    "with the activities the plan touched, then a conclusion that links both to the choice of options.</p>"
                    "<h4>3.1 VRIO</h4><p>VRIO asks four questions of each resource: is it Valuable (exploits an opportunity or neutralises a "
                    "threat), Rare, costly to Imitate, and is the firm Organised to capture its value? Only a yes to all four gives a "
                    "sustained advantage.</p>" + T([
                        ["Knowledge of farms and subsidies (120 specialists, low default)", "Yes", "Yes", "Yes", "Partly", "Advantage not fully exploited"],
                        ["Trust and the foundation's social role", "Yes", "Yes", "Yes", "Yes", "Sustained advantage"],
                        ["Network of 236 branches and 40 agro hubs", "Yes", "Yes", "No (costly but copiable)", "Partly", "Temporary advantage, high cost"],
                        ["The new app (4.3, 58% active)", "Yes", "No", "No", "Yes", "Competitive parity"],
                        ["Campo Abierto platform", "Doubtful", "No", "No", "No", "Disadvantage today"],
                        ["Agile product capability (Benavente, 48 hours)", "Yes", "Yes", "Yes", "No", "Potential advantage, not organised"],
                    ], ["Resource or capability", "V", "R", "I", "O", "Result"]) +
                    R("The advantage lies in farm knowledge and trust, not in technology. The weak letter is O: incentives credit app sales to "
                      "“digital”, the specialists sit far from the product team and Benavente waited in a queue.") +
                    "<h4>3.2 Value chain</h4><p>The value chain splits the firm into primary activities (for a bank: origination and sales, "
                    "credit analysis, servicing, after-sales) and support activities (infrastructure, HR, technology, procurement).</p>" +
                    UL(["<b>Sales and origination</b>: moved to the app (31% digital) but 38% of farm loans still come through cooperatives and "
                        "dealers: value captured by others.",
                        "<b>Credit analysis</b>: the real source of value (default below 1.5%); Benavente shows it can be made faster.",
                        "<b>Servicing</b>: branches closed, mobile branches added; value at risk in the villages.",
                        "<b>Technology</b>: €118m spent but a 1998 core; data took nine months to reach the team.",
                        "<b>Human resources</b>: two tribes, 35% trained, 22% turnover in digital."]) +
                    R("Value is created in credit analysis and lost in high-cost servicing and in a technology layer that slows everything.") +
                    "<h4>3.3 Conclusion</h4><p>Valdemora has a <b>sustained advantage only in a niche</b>: knowing and financing the farm, backed by "
                    "trust. The plan should build on it: speed up credit analysis (the Benavente model), take it to where farmers already are "
                    "(cooperatives' apps) and organise the bank so that knowledge reaches the product.</p>" +
                    R("Build 2027–2029 on knowledge and trust, and fix the O of VRIO first; do not build on a platform that has no V, R or I.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="BCG matrix and industry life cycle",
             stem="A good tool to understand Banco Valdemora's businesses is the BCG growth-share matrix, which can also be related to the "
                  "industry life cycle. With the data of Exhibit 2: <b>4.1</b> Explain the purpose of the matrix, what its axes measure and "
                  "its four quadrants (25%). <b>4.2</b> Place each business line of Valdemora in the matrix, with the calculations, and "
                  "comment on the balance of the portfolio (45%). <b>4.3</b> Relate the result to the life cycle of retail banking and "
                  "recommend what to do with each line (30%).",
             answer="<h4>Structure</h4><p>Theory in a few lines, then the relative shares as a worked calculation, a table placing each line, "
                    "the weight of each quadrant in gross income, and finally the life cycle and the strategy per line.</p>"
                    "<h4>4.1 The matrix</h4><p>The BCG matrix helps a company allocate cash among its businesses. The vertical axis is market "
                    "growth (attractiveness and cash needed), the horizontal axis is <b>relative market share</b>: own share divided by the "
                    "share of the largest rival (above 1 means leadership, a proxy for cost advantage and cash generated). Quadrants: "
                    "<b>stars</b> (high growth, high share: invest), <b>cash cows</b> (low growth, high share: harvest and fund the rest), "
                    "<b>question marks</b> (high growth, low share: invest selectively or exit), <b>dogs</b> (low growth, low share: "
                    "maintain, reposition or divest). Growth cut-off: 4%, the growth of the region's banking market.</p>"
                    "<h4>4.2 Valdemora's portfolio</h4>" + WORK(
                        STEP("Relative market share", "Valdemora's share divided by the largest rival's share (Exhibit 2).",
                             f="relative share = own share ÷ largest rival's share",
                             calc=["Farm lending: 31 / 24 = 1.29",
                                   "SME lending: 21 / 19 = 1.11",
                                   "Mortgages: 14 / 22 = 0.64",
                                   "Insurance and funds: 12 / 16 = 0.75",
                                   "Consumer lending: 8 / 20 = 0.40",
                                   "Campo Abierto: 6 / 20 = 0.30"]),
                        STEP("Weight of each quadrant", "Gross income of the lines in each quadrant over the €548m total.",
                             calc=["Cash cows: (160 + 95) / 548 = 46.5%",
                                   "Question marks: (70 + 60 + 1.8) / 548 = 24.1%",
                                   "Dogs: 120 / 548 = 21.9%"],
                             r="Almost half of gross income comes from cash cows; there is no star.")) + T([
                        ["Farm and agri-food lending", "3%", "1.29", "Cash cow (the core)"],
                        ["SME lending", "3%", "1.11", "Cash cow (weak leader)"],
                        ["Residential mortgages", "2%", "0.64", "Dog"],
                        ["Insurance and asset management", "7%", "0.75", "Question mark"],
                        ["Consumer lending and cards", "6%", "0.40", "Question mark"],
                        ["Campo Abierto", "35%", "0.30", "Question mark (small, far behind)"],
                    ], ["Line", "Market growth", "Relative share", "Quadrant"], num=(1, 2)) +
                    R("An unbalanced portfolio: strong cash cows, three question marks competing for cash and no star. The money spent on "
                      "Campo Abierto (€31m for €1.8m of income) went to the question mark with the weakest position.") +
                    "<h4>4.3 Life cycle and recommendations</h4><p>Retail banking is in <b>maturity</b>: growth of 2–4%, consolidation, "
                    "price competition, branch closures and efficiency as the main lever. Digital farm services are in the "
                    "<b>introduction/emerging</b> stage: fast growth, no dominant design, a shake-out to come (the cooperatives' app already "
                    "leads).</p>" +
                    UL(["<b>Farm lending</b>: protect and milk it, but make it faster (Benavente) and carry it into the cooperatives' apps.",
                        "<b>SME lending</b>: keep, digitise processes to defend a weak leadership.",
                        "<b>Mortgages</b>: price for profit, sell through the app, do not chase volume.",
                        "<b>Insurance and funds</b>: the most promising question mark: sell to the existing base through the app (fees).",
                        "<b>Consumer lending</b>: invest only in digital, pre-approved offers to existing customers.",
                        "<b>Campo Abierto</b>: stop investing in the marketplace; keep the subsidy module as a feeder of farm credit."]) +
                    R("Use the cash cows to fund the efficiency and digital sales that a mature industry demands, not a new platform race.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="MIT CISR digital business models",
             stem="Based on the digitalisation models seen in the course and Banco Valdemora's situation at the end of 2026: <b>5.1</b> Explain "
                  "the MIT CISR framework of digital business models, its two dimensions and its four models (20%). <b>5.2</b> Diagnose "
                  "Valdemora in 2023 and after the plan, quantify how far Campo Abierto is from its targets and explain why it has not taken "
                  "off (40%). <b>5.3</b> Place options A, B and C on the framework and propose a strategic evolution for Valdemora (40%).",
             answer="<h4>Structure</h4><p>The grid with its two axes and four models; the diagnosis with the platform's numbers against plan; "
                    "then the options on the grid and a recommended path.</p>"
                    "<h4>5.1 The framework</h4><p>The MIT CISR framework crosses <b>knowledge of the end customer</b> (partial or complete) with "
                    "<b>business design</b> (a value chain the company controls, or an ecosystem of partners). Four models: <b>supplier</b> "
                    "(value chain, partial knowledge: sells through others), <b>omnichannel</b> (value chain, complete knowledge: one integrated "
                    "experience across channels), <b>modular producer</b> (ecosystem, partial knowledge: plug-and-play products inside other "
                    "firms' ecosystems) and <b>ecosystem driver</b> (ecosystem, complete knowledge: organises partners around a customer domain "
                    "and owns the relationship). Ecosystem drivers show the best growth and margins in the research, but need the capabilities "
                    "of the other models plus partner governance.</p>"
                    "<h4>5.2 Diagnosis</h4>" + WORK(
                        STEP("Campo Abierto against plan", "Actual 2026 over plan 2026 (Exhibit 1).",
                             f="share of plan = actual ÷ plan",
                             calc=["Farms: 6,300 / 18,000 = 35%",
                                   "Partners: 14 / 60 = 23%",
                                   "Revenue: 1.8 / 9.0 = 20%"]),
                        STEP("Farms that bought from a partner", "Share that bought times registered farms, actual and plan.",
                             calc=["Actual: 12% × 6,300 = 756 farms",
                                   "Plan: 50% × 18,000 = 9,000 farms",
                                   "Share of plan: 756 / 9,000 = 8%"],
                             r="Only 8% of the planned buying farms exist: the two sides of the platform never met.")) +
                    UL(["<b>2023: between supplier and omnichannel.</b> Own products through own branches (value chain), close relationships "
                        "in the villages, but partial knowledge: 41% digitally active, data in a 1998 core, 38% of farm loans through "
                        "cooperatives and dealers, where Valdemora acts as a supplier.",
                        "<b>The plan: ecosystem driver in one jump</b> (“the place where the farm is run”), the hardest move on the grid.",
                        "<b>Why it failed</b>: no network effects (farmers came for one free module, partners did not come because there were no "
                        "buyers); a poor proposal to partners (prices next to rivals, data to the bank); a rival ecosystem first (the "
                        "cooperatives' app with 21,000 farms); no robust platform (nine months to reach data); no destination brand for the "
                        "farm."]) +
                    R("Today Valdemora is moving towards omnichannel with its own customers (58% active, app 4.3) but failed as an ecosystem "
                      "driver.") +
                    "<h4>5.3 Options and evolution</h4>" + T([
                        ["A. Grow Campo Abierto", "Ecosystem driver", "Same jump that failed; 35% probability"],
                        ["B. Plug-in products (APIs)", "Modular producer", "Uses farm credit knowledge where farmers already are; 60%"],
                        ["C. Join up branches and app", "Omnichannel", "Builds on the app that works and on trust; 75%"],
                    ], ["Option", "MIT CISR model", "Fit"]) +
                    R("Recommended path: become a true <b>omnichannel</b> bank for its own customers (C) and, at the same time, a "
                      "<b>modular producer</b> of farm credit inside the cooperatives' and dealers' apps (B). Ecosystem driver is a later "
                      "option, once data, platform and partners exist, not a starting point.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Lean startup: the launch of Campo Abierto and the Benavente pilot",
             stem="Considering how Banco Valdemora has launched its new digital products: <b>6.1</b> Explain the lean startup method and its "
                  "key concepts (35%). <b>6.2</b> Compare the launch of Campo Abierto with the Benavente pilot using the lean startup logic "
                  "and the case's numbers (35%). <b>6.3</b> Propose how Valdemora should test and scale its next digital products in "
                  "2027, with the hypotheses, the minimum viable product and the metrics (30%).",
             answer="<h4>Structure</h4><p>The method and its vocabulary; the two launches compared side by side with their cost per farm; a "
                    "concrete experiment plan for 2027.</p>"
                    "<h4>6.1 The method</h4><p>Lean startup treats a new product as a set of <b>hypotheses</b> about customers to be tested "
                    "quickly and cheaply. The cycle is <b>build, measure, learn</b>: build a <b>minimum viable product</b> (the smallest version "
                    "that tests the riskiest hypothesis), measure real behaviour with <b>actionable metrics</b> (not vanity metrics such as "
                    "downloads), learn, and then <b>persevere or pivot</b> (change one element of the model while keeping what was learned). "
                    "Validated learning comes before scale.</p>"
                    "<h4>6.2 Two launches compared</h4>" + WORK(
                        STEP("Overrun and cost per farm of Campo Abierto", "Cost against budget, then the cost per registered farm and per "
                             "farm that actually bought (Exhibit 1 and question 5).",
                             calc=["Overrun: 31 / 22 − 1 = 41%",
                                   "Per registered farm: 31,000,000 / 6,300 = 4,921 €",
                                   "Per buying farm: 31,000,000 / 756 = 41,005 €"]),
                        STEP("The Benavente pilot", "Cost per farm served and credit advanced in three months (section 3).",
                             calc=["Cost per farm: 400,000 / 900 = 444 €",
                                   "Credit advanced: 900 × 14,000 = 12,600,000 €"],
                             r="Benavente reached more paying farms than the marketplace (900 against 756) at about 1% of its cost.")) + T([
                        ["Starting point", "A vision: “the place where the farm is run”", "A customer problem: the subsidy is late"],
                        ["Product", "Eleven modules, fourteen months, nine provinces at once", "A simple form on the existing app"],
                        ["Measure", "Registered farms, app rating (vanity)", "Farms that took the advance, defaults (actionable)"],
                        ["Learning", "70% use only the free module: ignored", "Demand proven in three months"],
                        ["Decision", "Persevere and ask for more money (option A)", "Should be scaled; waiting in the queue"],
                    ], ["", "Campo Abierto", "Benavente pilot"]) +
                    R("Campo Abierto was a big-bang launch, the opposite of lean; the 70% who used only the subsidy module were the signal to "
                      "pivot towards subsidy-linked credit, which Benavente confirmed.") +
                    "<h4>6.3 The 2027 experiments</h4>" +
                    UL(["<b>Hypothesis 1</b>: cooperative members will take a subsidy advance offered inside their cooperative's app. MVP: one "
                        "API button with Unión Cerealista del Duero for one province, three months. Metric: farms that take it, cost per farm, "
                        "default. Threshold: 1,000 farms and default below 1%.",
                        "<b>Hypothesis 2</b>: Valdemora's farm customers will buy insurance and funds in the app if their branch gets the credit. "
                        "MVP: change incentives in 20 branches against 20 control branches. Metric: digital sales per customer.",
                        "<b>Hypothesis 3</b>: older customers in villages without a branch will use video advice with help from the mobile "
                        "branch. Metric: repeat use, complaints.",
                        "<b>Rules</b>: small budgets (under €0.5m each), a mixed team of specialists and developers, a monthly review where the "
                        "board decides persevere, pivot or stop."]) +
                    R("Scale only what has passed a cheap test: Benavente first, through the cooperatives, before any new platform spending.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="McKinsey 7S, stakeholders and change management",
             stem="Taking into account how the plan “Valdemora 2027” has been implemented: <b>7.1</b> Apply the McKinsey 7S model to "
                  "Valdemora's digital transformation, indicating what is misaligned in each S and which is the weakest link (40%). "
                  "<b>7.2</b> Identify the stakeholders affected by the transformation and map them by power and interest (30%). <b>7.3</b> "
                  "Using Lewin's model, propose how to manage the next phase of change, including the branch closures still pending (30%).",
             answer="<h4>Structure</h4><p>A 7S table (hard and soft S, evidence, misalignment) and the weakest link; a power and interest "
                    "map with the action for each stakeholder; the three Lewin stages with concrete actions and the numbers of the gap.</p>"
                    "<h4>7.1 The 7S</h4><p>The 7S model holds that a strategy works only when seven elements are aligned: three hard (strategy, "
                    "structure, systems) and four soft (shared values, style, staff, skills).</p>" + T([
                        ["Strategy", "Three pillars with no priority; ecosystem driver attempted while keeping a branch model"],
                        ["Structure", "Two banks: digital (140, CEO) and network (1,900, retail director); no owner of the farmer as a customer"],
                        ["Systems", "Branch pay on branch sales, app sales credited to “digital”; board sees app rating only; 1998 core"],
                        ["Shared values", "Prudence and personal trust against speed and data: “the bank” and “Madrid”"],
                        ["Style", "Top-down: closures announced without negotiation, two strikes, 30 mayors protesting"],
                        ["Staff", "Branch staff average 52; digital team paid 40% more and losing 22% a year"],
                        ["Skills", "35% trained against 80%; no partner or platform management; farm know-how far from the product team"],
                    ], ["S", "Misalignment in Valdemora"]) +
                    R("Weakest link: <b>systems</b>, the incentives. They turn 1,900 people against the app (the Zamora manager's quote), "
                      "explain why digital sales stopped at 31% against 40%, and are the quickest S to change.") +
                    "<h4>7.2 Stakeholders</h4>" + T([
                        ["High power, high interest", "Foundation (62%), regional government, union, cooperatives", "Manage closely: involve in "
                         "the plan, agree the calendar, offer the cooperatives a partnership"],
                        ["High power, lower interest", "Banking supervisor, national banks", "Keep satisfied: solvency, compliance"],
                        ["Lower power, high interest", "Mayors, older customers, branch staff, partners of Campo Abierto", "Keep informed: "
                         "mobile branches, training, a clear message to partners"],
                        ["Lower power, lower interest", "Urban young customers, minority shareholders", "Monitor"],
                    ], ["Group", "Stakeholders", "Action"]) +
                    R("The foundation, the union, the regional government and the cooperatives can each stop the plan: they must be part of "
                      "it, not informed after the fact as in February 2025.") +
                    "<h4>7.3 Lewin: unfreeze, change, refreeze</h4>" + WORK(
                        STEP("The size of the gap", "People still to train to reach the 80% target, digital leavers a year, closures pending "
                             "(Exhibit 1).",
                             calc=["To train: 2,290 × (80% − 35%) = 1,031 people",
                                   "Digital leavers: 140 × 22% = 31 people a year",
                                   "Closures pending: 236 − 220 = 16 branches"])) +
                    UL(["<b>Unfreeze</b>: share the facts (cost-to-income 57% against 47%, €30m less income from rates); agree the 16 closures "
                        "with the union and the mayors before announcing them; tell the story of Benavente as the bank's own success.",
                        "<b>Change</b>: mixed teams per customer segment (specialists plus developers); branch credit for its customers' app "
                        "sales; train about 1,030 people; quick wins such as the subsidy advance in every agro hub.",
                        "<b>Refreeze</b>: new incentives and a balanced scorecard; promote respected branch managers who lead the change; sign the "
                        "mobile-branch service with the mayors as a lasting commitment."]) +
                    R("The tactics: communication, participation and negotiation with the union and mayors, and support from respected insiders; "
                      "coercion already produced two strikes.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2029",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> "
                  "What is your final strategic recommendation to Lucía Arroyo for the future of Banco Valdemora? Make a qualitative and "
                  "quantitative proposal on the strategic plan that the bank should address during the 2027–2029 period, using the options "
                  "of Exhibit 2 (80%). <b>8.2</b> Identify the main risks of your plan and the indicators the board should track every "
                  "quarter (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence; the diagnosis behind it; the plan on four axes; the numbers (options "
                    "and the 2029 income statement) with their assumptions; then the risks and the quarterly indicators.</p>"
                    "<h4>8.1 Recommendation</h4>" +
                    R("Choose <b>C + B and freeze A</b>: an omnichannel bank for its own customers and a modular producer of farm credit inside "
                      "the cooperatives' apps, funded by the cash cows and paid for by closing the cost gap.") +
                    "<p><b>Diagnosis</b>: a mature industry squeezed by low-cost rivals (question 1), an advantage in farm knowledge and trust "
                    "that is badly organised (question 3), a portfolio with cash cows and no star (question 4) and an ecosystem bet that failed "
                    "(question 5).</p><ol>"
                    "<li><b>Customers</b>: one integrated experience across branch, agro hub, app and video; insurance and funds sold to the "
                    "existing base.</li>"
                    "<li><b>Farm credit everywhere</b>: the Benavente advance in all agro hubs and, through APIs, in the apps of 9 cooperatives "
                    "and 3 dealer platforms.</li>"
                    "<li><b>Efficiency</b>: the 16 pending closures agreed, 140 early retirements, an API and data layer over the old core.</li>"
                    "<li><b>Organisation</b>: one head of the farm business owning the farmer across channels; shared incentives.</li></ol>" + WORK(
                        STEP("Payback if everything goes to plan", "Investment over annual contribution (Exhibit 2).",
                             calc=["A: 38 / 9.0 = 4.2 years", "B: 12 / 4.0 = 3.0 years", "C: 15 / 5.0 = 3.0 years"]),
                        STEP("Expected payback", "Contribution weighted by the probability of meeting each condition.",
                             calc=["A benefit: 9.0 × 35% = 3.15 €m", "A payback: 38 / 3.15 = 12.1 years",
                                   "B benefit: 4.0 × 60% = 2.4 €m", "B payback: 12 / 2.4 = 5.0 years",
                                   "C benefit: 5.0 × 75% = 3.75 €m", "C payback: 15 / 3.75 = 4.0 years",
                                   "B and C invested: 12 + 15 = 27 €m",
                                   "B and C benefit: 2.4 + 3.75 = 6.15 €m",
                                   "B and C payback: 27 / 6.15 = 4.4 years"]),
                        STEP("Income statement 2029", "Assumptions: rates remove €30m of income; fees grow 20% with digital sales; 16 "
                             "closures at €0.4m each; 140 fewer employees at €62,000.",
                             calc=["Fee growth: 126 × 20% = 25.2 €m",
                                   "Income 2029: 548 − 30 + 25.2 = 543.2 €m",
                                   "Fewer staff: 2,290 − 2,150 = 140 people",
                                   "Branch savings: 16 × 0.4 = 6.4 €m",
                                   "Staff savings: 140 × 0.062 = 8.7 €m",
                                   "Costs 2029: 312 − 6.4 − 8.7 = 296.9 €m",
                                   "Cost-to-income: 296.9 / 543.2 = 54.7%",
                                   "Pre-provision profit: 543.2 − 296.9 = 246.3 €m"],
                             r="Profit before provisions rises from €236m to about €246m despite the fall in rates; cost-to-income falls to "
                               "about 55%. The 52% of the old plan is not realistic by 2029; B and C add about €6m a year from 2030.")) +
                    R("€27m for B and C pays back in about 4.4 years on expected figures, against 12.1 for A: the board gets more value for "
                      "less money and less risk.") +
                    "<h4>8.2 Risks and quarterly indicators</h4>" +
                    UL(["<b>Risks</b>: the cooperatives plug in another bank (mitigate with exclusivity periods and speed); rates fall faster "
                        "than €30m; a drought raises farm defaults; new conflict over closures; IT delays on the API layer.",
                        "<b>Milestones</b>: if fewer than 4 cooperatives are connected by the end of 2027, review B; if digital sales do not "
                        "reach 38% by 2028, review C."]) + T([
                        ["Financial", "Cost-to-income", "57% to 55%"],
                        ["Customers", "Digitally active customers; new accounts from under-35s", "58% to 68%; 27% to 33%"],
                        ["Processes", "Cooperatives and dealer platforms connected; farm credit through them", "0 to 12; €100m a year"],
                        ["People", "Staff with digital training; digital team turnover", "35% to 80%; 22% to 12%"],
                    ], ["Perspective", "Indicator", "Target 2029"]) +
                    R("Judge the plan every quarter on these leading and lagging indicators, not on app rating alone.")),
    ],
)

CASES = [N06]
