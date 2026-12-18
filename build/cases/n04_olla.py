"""qz-n04 Olla Viva: a Madrid start-up deciding whether to pivot to offices or persevere with home subscriptions.
A new case written for this page in the format of the course case (Termoibérica); the eight questions follow last year's final
exam (Veritas). All companies, people and figures are fictional."""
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


# ================================================================== the case
OLLA = dict(
    id="qz-n04", kind="new", order=4,
    title="Olla Viva: pivot or persevere",
    toc="Olla Viva",
    top=[2, 5, 3, 6, 4, 7, 8],
    meta="Lean Startup, unit economics and the whole course, 10 points, about 3 hours",
    card=dict(sector="Food start-up", type="Lean Startup, pivot and unit economics",
              brief="A Madrid start-up selling home-style meals in glass jars stopped growing at home while an office-fridge pilot took off. "
                    "Cash lasts four months and a fund wants focus.",
              ask="Persevere at home, pivot to offices or do both, and with what plan for 2027 to 2029?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Olla Viva case, fictitious teaching case",
             title="Olla Viva: pivot or persevere", sub="Case on Lean Startup, business models and strategic choice"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        H("1. Olla Viva: home cooking in a glass jar"),
        P("Olla Viva S.L. cooks home-style, healthy ready meals in a central kitchen in Getafe, south of Madrid, and sells them in returnable "
          "glass jars. It was founded in January 2025 by Irene Salvat and Pablo Mena, two industrial engineers who had shared a flat in Chamberí "
          "while working sixty-hour weeks, she at a strategy consultancy and he at an automotive supplier. In 2026 the company had revenue of "
          "€1.93 million, 24 employees and an operating loss (EBITDA) of €1.08 million. Irene, the CEO, looks after customers, finance and "
          "investors; Pablo, the COO, runs the kitchen, purchasing and logistics."),
        P("The idea came from their own fridge. In November 2024, tired of living on takeaways, they posted a form in five WhatsApp groups of "
          "friends and colleagues: a weekly menu of five healthy, home-style meals for €49, delivered on Sunday evening in glass jars to be "
          "returned the following week. They cooked on Saturdays in the kitchen of a restaurant owned by Pablo's uncle in Carabanchel and "
          "delivered in Pablo's car. In the first week 38 people paid by bank transfer; by Christmas there were 90. Irene phoned every customer "
          "after the second delivery, and three weeks later half of the recipes had changed. When they registered the company they painted its "
          "mission on the kitchen wall: “home-style, healthy food for people with no time to cook”."),
        P("During 2025 the founders turned the experiment into a company. They rented a 600 m² kitchen on an industrial estate in Getafe, able "
          "to produce 30,000 meals a month, and hired Nuria Campos as head chef: twelve years in family restaurants in San Sebastián and Madrid, "
          "and the author of the 40 recipes that made the brand. Six cooks joined her. For vegetables they signed a two-year contract, until "
          "December 2027, with Huertas del Tajo, a cooperative of 30 farmers near Aranjuez that supplies 60% of the vegetables, with a minimum "
          "purchase of 9 tonnes a month, enough for about 15,000 meals. Home delivery was outsourced to Pedalea Madrid, a cooperative of nine "
          "riders on electric cargo bikes, paid by the hour under a contract that runs until June 2027. The empty jars come back with the next "
          "delivery: 82% return, and they are washed in the kitchen."),
        P("The money came in three steps: €300k from family and friends in February 2025; a €1.2 million seed round in October 2025 from eleven "
          "business angels, led by Tomás Herrera, a former marketing director of a consumer-goods multinational who invested €400k and joined "
          "the board; and a €400k participative loan from a public agency in May 2026. After the seed round the founders held 72% of the "
          "shares, family and friends 8% and the angels 20%. The board has four members: the two founders, Tomás Herrera and an independent "
          "adviser, Beatriz Lozano, a former finance director of a catering group."),
        H("2. Growing without growing"),
        P("At home, Olla Viva had something its rivals lacked: food that tasted cooked by a person, a jar that looked good on Instagram and a "
          "founding story that journalists liked. The company grew on social media. Followers went from 3,000 to 52,000 in two years, food "
          "influencers posted their Sunday deliveries, a weekend newspaper magazine and a television cooking programme ran features on the "
          "jars, and the team celebrated every 50,000 meals served with a cake in the kitchen. By December 2026 Olla Viva had delivered 287,000 "
          "meals to homes."),
        P("Behind the celebrations, the subscription had stopped growing. From the end of 2025 active subscribers stayed at about 1,000 and then "
          "fell to 900 in December 2026, although paid marketing, almost all of it Instagram and Google ads, rose from €57.6k in the fourth "
          "quarter of 2025 to €84k in the third quarter of 2026 (Exhibit 1). Each new subscriber cost more and stayed for less time: monthly "
          "churn, the share of subscribers who cancel in a month, went from 9% in early 2025 to 26% at the end of 2026. In an exit survey of "
          "300 customers who had cancelled, 41% said the menu repeated itself, 27% mentioned the price, 18% the single delivery on Sunday and "
          "14% other reasons."),
        P("The team's answer was to build. In eighteen months it launched a new app (five months of work and €85k), redesigned the jars, added "
          "25 recipes, created a loyalty programme and a high-protein line. None of these changes was tried with a small group before launch, "
          "and nobody measured whether any of them reduced cancellations. The Monday meeting reviewed followers, meals served and press "
          "mentions. “We were so busy that we thought we were learning,” Pablo admits."),
        P("The market did not help. Healthy prepared meals delivered to homes in Madrid, subscriptions and single orders, were worth about €85 "
          "million in 2026 and grow about 6% a year after the boom of the pandemic years. The leader, Cocinario, belongs to a large food group, "
          "sells €18.7 million a year in Madrid from an industrial kitchen of 200,000 meals a month and charges €5.90 a meal against Olla "
          "Viva's €9.80, with a menu of 60 dishes that changes every week. About thirty small brands share the rest, alongside the delivery "
          "apps and the ready-meal shelves of the supermarkets. A customer can cancel any of them in two clicks, and in 2026 the cost of "
          "reaching the same Instagram audience rose by 35% as all of them bid for it."),
        H("3. An accident in an office"),
        P("In March 2026 Laura Prieto, HR director of Kódigo Labs, a software company with 140 employees in an office in Méndez Álvaro with "
          "no canteen, wrote to Olla Viva. Her employees spent €12 to €15 a day on delivery apps or used the meal vouchers she paid for, €9 "
          "per working day. Could Olla Viva feed them? Irene treated the request as an experiment. She wrote down the hypothesis (“at least "
          "300 meals a month and no cancellation in three months”), rented a smart fridge with a card reader and, from April, had it filled "
          "every morning at eight from a van. Each meal cost €6.50: the company paid half through the app and the employee paid €3.25. In the "
          "first month the employees bought 380 meals."),
        P("The pilot spread by word of mouth among HR directors, and in July Olla Viva hired its first salesperson, Andrés Gil. By the end of "
          "December 2026, 17 companies had signed and one had cancelled because it moved to a building with a canteen: 16 active sites, each "
          "selling about 400 meals a month. About 8% of the meals placed in the fridges go unsold. The app has 2,300 registered employees, and "
          "64% of them buy at least twice a week. Olla Viva owns the fridges, at €4,500 each, and gives every new client its first month free. "
          "Office attendance limits volume: in Madrid employees go to the office 3.2 days a week on average, and Friday sales are a third of "
          "Tuesday's. The table compares the options a company has."),
        T([
            ["Cost to the company", "€4–5 subsidy per meal, plus space and equipment", "€9 per working day for each employee who opts in",
             "None, or an allowance", "€150 a month per fridge; subsidy optional", "Half of each meal: €3.25"],
            ["Price to the employee", "€5–6", "Covered by the voucher, plus any excess", "€12–15 with delivery", "€5.90–7.50 (average €6.40)",
             "€3.25"],
            ["Minimum size", "About 300 employees", "None", "None", "About 50 employees", "About 80 employees (400 meals a month)"],
            ["Time to start", "6 to 12 months", "Immediate", "Immediate", "Two weeks", "Two weeks"],
            ["Food", "Mass catering, hot", "Whatever the bars nearby serve", "Fast food, often late", "Industrial meals, 7-day shelf life",
             "Home-style, cooked the night before"],
            ["Main weakness", "Fixed cost and space", "Expensive; an hour out of the office", "Price and health", "Generic food",
             "8% waste; a single kitchen"],
        ], ["", "Contract canteen", "Meal vouchers", "Delivery apps", "Fresquibox fridges", "Olla Viva Office"]),
        P("Food at work is a different market. Unattended workplace food in Madrid, smart fridges and micro-markets, sold about €14 million in "
          "2026 and is growing 35% a year. The leader, Fresquibox, has raised €20 million, runs 220 fridges in Madrid and Barcelona and sold "
          "€5.6 million in Madrid; the two largest contract caterers have begun to offer fridges to clients too small for a canteen. In November "
          "Benefix, an employee-benefits platform with 1,200 client companies in Spain, 300 of them in Madrid, offered to list Olla Viva Office "
          "in its catalogue, so that employees could pay with their flexible-pay allowance, for a 12% commission on every meal sold through it. "
          "Benefix would also pass leads to Andrés."),
        P("Irene keeps a weekly table with each site's meals, waste and payments, cohort by cohort. “It is the first thing we have done right "
          "since the WhatsApp form,” she says."),
        H("4. What is breaking"),
        P("<b>Cash.</b> On 31 December 2026 Olla Viva had €380k in the bank and burned €95k a month, €26k of it in paid marketing for the home "
          "subscription (Exhibit 2). Cierzo Ventures, a Madrid venture-capital fund that invests in food technology, has offered to lead a "
          "€1.5 million round at a pre-money valuation of €4.5 million on three conditions: focus on offices, 40 active sites by 30 June 2027, "
          "and a board seat with monthly reporting. The offer expires on 31 January 2027. Each new site costs €3,000 of sales time and free "
          "first month, plus the €4,500 fridge."),
        P("<b>The home business.</b> Cocinario has offered €140k to take over the home subscription: the subscribers who agree to the transfer, "
          "the right to sell meals at home under the Olla Viva name for three years, and the riders' contract. The offer is valid until 31 "
          "March 2027. Tomás Herrera calls it “selling our soul for six weeks of burn”."),
        P("<b>The kitchen.</b> The kitchen produced about 19,900 meals in December, two thirds of its capacity. Office meals are different: they "
          "must keep for three days in a fridge and survive a microwave, while home meals are cooked on Saturday for the whole week. The team "
          "now runs two production plans, one on Saturdays and one every night, and the unsold office meals are thrown away, because the food "
          "bank in Getafe will not accept them without a temperature record."),
        P("<b>The people.</b> Nuria Campos is unhappy: she came to cook for families, and the night shift for the fridges has fallen on her team. "
          "Two cooks left in the autumn. Pablo is attached to the home business he built. Andrés signs about two sites a month; reaching 40 by "
          "June would need four."),
        P("<b>The partners.</b> One electric van covers the office route in a morning. If offices replace homes, Pedalea Madrid would lose about "
          "70% of its hours before its contract ends in June 2027. Huertas del Tajo planted for Olla Viva, and its minimum of 9 tonnes a month "
          "runs until December 2027."),
        P("<b>The rules.</b> From 1 March 2027 Madrid will require unattended "
          "fridges with ready meals to send continuous temperature records to a municipal register and to label every jar with all its "
          "allergens. Each of Olla Viva's 16 fridges needs a €600 telemetry kit; new fridges include it at the same price."),
        H("5. The decision"),
        P("The board meets on 14 January 2027 in the meeting room of the Getafe kitchen, and Elena Vidal, the Cierzo partner, will join for the "
          "second hour. The positions are known. Tomás Herrera invested in a consumer brand and proposes to cut costs, fix the menu and "
          "persevere at home. Pablo wants to do both, because the home subscription is the brand, the reason Nuria stays and the volume the "
          "farmers need. Beatriz Lozano, the independent adviser, thinks the numbers have already decided and nobody has read them. Irene "
          "Salvat must present a proposal in three parts:"),
        "<ol><li>A diagnosis: what two years of home subscription and nine months of offices have taught Olla Viva, with the unit economics "
        "of each business and the cash it has left.</li>"
        "<li>The decision: persevere, pivot to offices or do both; what to do with the home subscription and Cocinario's offer; and how Olla "
        "Viva Office will compete against Fresquibox, the caterers and the meal vouchers.</li>"
        "<li>A plan for 2027 to 2029: the experiments of the first six months with their thresholds, the milestones agreed with the fund, the "
        "cash each step needs and the indicators the board will review every month.</li></ol>",
        P("Irene knows that Cierzo's money buys about two years, and that if the company bets on the wrong customer there will be no second "
          "round. On the wall of her office she has framed the WhatsApp form of November 2024."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Home subscription: quarterly figures, 2025 and 2026",
             html=T([
                 ["Instagram followers (thousand)", "3", "8", "15", "24", "33", "41", "48", "52"],
                 ["Meals delivered to homes, cumulative (thousand)", "7", "30", "65", "109", "155", "201", "245", "287"],
                 ["Paid marketing (€k)", "13.0", "31.2", "45.6", "57.6", "66.0", "77.0", "84.0", "78.0"],
                 ["New subscribers", "260", "520", "570", "640", "660", "700", "700", "600"],
                 ["Active subscribers at quarter end", "240", "620", "870", "1,010", "1,030", "1,020", "970", "900"],
                 ["Monthly churn", "9%", "12%", "15%", "18%", "21%", "23%", "25%", "26%"],
             ], ["", "Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26", "Q4 26"], num=(1, 2, 3, 4, 5, 6, 7, 8)) +
             P("Monthly churn: share of active subscribers who cancel in a month, average of the quarter. A subscriber buys on average 3.0 "
               "boxes of five meals a month.")),
        dict(title="Exhibit 2. Unit economics and results",
             html=T([
                 ["Price", "€49 per box of 5 meals (€9.80 a meal)", "€6.50 per meal, half paid by the company"],
                 ["Volume per customer", "3.0 boxes a month", "400 meals a month per site"],
                 ["Revenue per customer per month", "€147", "€2,600 per site"],
                 ["Variable costs", "€35.60 per box: food and jar €19.50, riders €9.00, washing and lost jars €3.10, payment and app €1.50, "
                  "discounts €2.50", "€1,600 per site a month: food and packaging €1,040, unsold meals €90, van route €300, payment, app "
                  "and telemetry €170"],
                 ["Contribution per customer per month", "€40.20 (3 boxes of €13.40)", "€1,000 per site"],
                 ["Acquisition cost", "Paid marketing ÷ new subscribers (Exhibit 1)", "€3,000 of sales time and free first month, plus a "
                  "€4,500 fridge owned by Olla Viva"],
                 ["Cancellations", "Monthly churn in Exhibit 1", "1 in about 70 site-months; the founders plan with 2% a month"],
                 ["Customers on 31 December 2026", "900 subscribers", "16 active sites"],
             ], ["Unit economics, December 2026", "Home subscription", "Olla Viva Office"]) +
             P("Lifetime value (LTV) = monthly contribution ÷ monthly churn.") +
             T([
                 ["Revenue, home subscription", "1,750", "132.3"],
                 ["Revenue, offices", "182", "41.6"],
                 ["Contribution, home subscription", "480", "36.2"],
                 ["Contribution, offices", "70", "16.0"],
                 ["Paid marketing, home subscription", "(305)", "(26.0)"],
                 ["Fixed costs: kitchen, staff, app, head office", "(1,328)", "(121.2)"],
                 ["EBITDA", "(1,083)", "(95.0)"],
                 ["Fridges bought", "(77)", "0"],
                 ["Cash used", "(1,160)", "(95.0)"],
                 ["Cash on 31 December 2026", "380", "380"],
             ], ["Results (€k)", "Year 2026", "December 2026"], num=(1, 2))),
        dict(title="Exhibit 3. Voices of the organisation (December 2026)",
             html=T([
                 ["Tomás Herrera, lead business angel (€400k)", "“I invested in a consumer brand with 52,000 followers, not in a vending-machine "
                  "company. Fix the menu and the families will stay.”"],
                 ["Elena Vidal, partner at Cierzo Ventures", "“We will lead the round if you focus: 40 sites by June. Two businesses on one small "
                  "balance sheet means two half businesses.”"],
                 ["Nuria Campos, head chef", "“I came here to cook for families, not to fill fridges. If the office menu is real food, I want to "
                  "design it; if it is fuel, find someone else.”"],
                 ["Pedalea Madrid, riders' cooperative", "“One van to the offices every morning means 70% fewer hours for us. We have a contract "
                  "until June and nine families.”"],
                 ["Huertas del Tajo, farmers' cooperative", "“We planted for you. Our contract has minimum volumes until December 2027.”"],
                 ["Laura Prieto, HR director, Kódigo Labs", "“My people love it and it costs us far less than the vouchers. Our finance director "
                  "wants the figures every quarter.”"],
                 ["Andrés Gil, salesperson", "“HR directors say yes in the first meeting; the finance director takes six weeks. Benefix would "
                  "open doors I cannot reach.”"],
                 ["A subscriber, online review", "“Great food, but the menu repeats every two weeks. I have paused three times.”"],
             ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces and entry barriers: home and office meals",
             stem="Taking into account the competitive environment in which Olla Viva operates, in 2027: <b>1.1</b> To evaluate the market for "
                  "healthy prepared meals delivered to homes in Madrid, identify the most suitable model learned in the course, explain it and "
                  "apply it, concluding on the attractiveness of that market for a company like Olla Viva (40%). <b>1.2</b> Apply the same model "
                  "to the market for food in the workplace and compare the two markets (30%). <b>1.3</b> Which entry barriers protect each "
                  "business, and which barriers could Olla Viva build in offices? (30%).",
             answer=H("Structure") + P("Three parts, weighted 40/30/30: the five forces of the home market with a verdict; the same forces in "
                                       "offices, side by side; then the barriers that exist and the ones Olla Viva can build.") +
             H("1.1 The model: Porter's five forces") +
             P("The five forces explain how much profit an industry leaves to the firms in it: rivalry, threat of entry, substitutes, buyer power "
               "and supplier power. The stronger the forces, the less profit. The industry here is <b>healthy prepared meals delivered to homes "
               "in Madrid</b>, €85m in 2026, growing 6% a year.") +
             WORK(STEP("The size of the players", "Shares of the home market in 2026.",
                       calc=["Cocinario: 18.7 / 85 = 22%",
                             "Olla Viva at home: 1.75 / 85 = 2.1%",
                             "Cocinario against Olla Viva: 18.7 / 1.75 = 10.7 times"],
                       r="The leader is more than ten times Olla Viva's size at home.")) +
             UL(["<b>Rivalry: high.</b> Cocinario sells at €5.90 a meal against €9.80, changes 60 dishes a week and has a kitchen of 200,000 "
                 "meals a month; thirty small brands, the apps and the supermarkets fight for the rest. With 6% growth, a new customer is taken "
                 "from a rival.",
                 "<b>Threat of entry: high.</b> A kitchen can be rented, recipes copied and Instagram is open to all: Olla Viva itself entered "
                 "with a form and a borrowed kitchen.",
                 "<b>Substitutes: high.</b> Cooking at home, supermarket ready meals, delivery apps, eating out.",
                 "<b>Buyer power: high.</b> No switching cost (two clicks), monthly churn of 26%, and 27% of those who leave cite the price.",
                 "<b>Supplier power: medium.</b> The farmers depend on Olla Viva, but the minimum of 9 tonnes ties the company; the platform "
                 "that sells it customers, Instagram, raised its prices by 35% in 2026."]) +
             RECO("The home market is <b>unattractive for a small player</b>: mature, crowded, with powerful buyers and rising acquisition "
                  "costs. Only scale (Cocinario) or a very loyal niche makes money.") +
             H("1.2 The workplace market, compared") +
             WORK(STEP("Shares of workplace food in Madrid", "Unattended food, €14m in 2026, growing 35% a year.",
                       calc=["Fresquibox: 5.6 / 14 = 40%",
                             "Olla Viva Office: 0.18 / 14 = 1.3%"])) +
             T([
                 ["Rivalry", "High: leader with scale, price war", "Medium and rising: Fresquibox has 40%, caterers entering, but 35% growth leaves room"],
                 ["Threat of entry", "High", "Medium: fridges, routes, B2B sales, and the March 2027 health rule adds cost"],
                 ["Substitutes", "High", "Medium: vouchers, apps and canteens, all dearer for the company or the employee"],
                 ["Buyer power", "High: individuals, no switching cost", "Medium: a company signs, a fridge is installed; 1 cancellation in 70 site-months"],
                 ["Supplier power", "Medium (ads, farmers)", "Medium: farmers, fridge makers, and Benefix as a channel that asks 12%"],
             ], ["Force", "Home meals", "Workplace food"]) +
             RECO("Workplace food is <b>more attractive</b>: faster growth, stickier buyers and a leader that competes on industrial food, not on "
                  "home-style cooking.") +
             H("1.3 Entry barriers") +
             UL(["<b>At home: almost none.</b> Brand and recipes can be copied; followers are not loyalty (churn 26%).",
                 "<b>In offices today: low to medium.</b> The installed fridge and the habit of 2,300 app users are switching costs; the new "
                 "health rule (telemetry, allergen labels) raises the cost of entry.",
                 "<b>Barriers Olla Viva can build</b>: route density by district (one van, more sites, lower cost per site); 12-month contracts "
                 "with HR; recipes designed for three days in a fridge; app data to predict demand per site and cut waste; being the first fully "
                 "compliant operator on 1 March 2027; the Benefix listing."]) +
             RECO("Olla Viva should compete where barriers can be built: in offices, by density in a few districts of Madrid, not in a home market "
                  "where any cook with Instagram can enter.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="Lean Startup: MVP, validated learning and the pivot",
             stem="Considering how Olla Viva was born and how it has grown since: <b>2.1</b> Explain the Lean Startup method and assess whether the "
                  "November 2024 test was a good minimum viable product (30%). <b>2.2</b> Which hypotheses (value and growth) has Olla Viva "
                  "validated and which not, and which of its metrics are vanity metrics and which are actionable? Support your answer with the "
                  "figures of the case (40%). <b>2.3</b> Is the move to offices a pivot? Of what type, and should Olla Viva pivot or "
                  "persevere? (30%).",
             answer=H("Structure") + P("The method and the verdict on the MVP; a table of hypotheses with evidence and the two kinds of metric; "
                                       "then the type of pivot and the decision.") +
             H("2.1 The method and the MVP") +
             P("Lean Startup treats a new business as a set of hypotheses to test. The <b>build, measure, learn</b> loop builds the smallest thing "
               "that tests the riskiest hypothesis (the <b>minimum viable product</b>), measures real behaviour with actionable metrics, and "
               "learns whether to <b>pivot or persevere</b>. Progress is validated learning, not activity.") +
             UL(["<b>A good MVP</b>: a form in five WhatsApp groups, a borrowed kitchen and a private car. Cheap, built in days, and it asked for "
                 "real money: 38 people paid in the first week, 90 by Christmas.",
                 "<b>The loop worked</b>: Irene phoned every customer and half the recipes changed within three weeks.",
                 "<b>Its limit</b>: it tested value among friends of friends, the early adopters. It said nothing about whether strangers bought "
                 "through ads would stay."]) +
             RECO("A textbook MVP for the value hypothesis; the mistake came after it, when the company stopped testing.") +
             H("2.2 Hypotheses and metrics") +
             WORK(STEP("The growth hypothesis in numbers", "Cost of a new subscriber (paid marketing ÷ new subscribers, Exhibit 1) at the start "
                       "and the end, against the vanity metric.",
                       calc=["CAC Q1 2025: 13,000 / 260 = 50 €",
                             "CAC Q4 2026: 78,000 / 600 = 130 €",
                             "CAC increase: 130 / 50 = 2.6 times",
                             "Followers: 52 / 3 = 17.3 times",
                             "Subscribers Q4 26 vs Q4 25: 900 / 1,010 = 89%"],
                       r="Followers grew 17 times while each customer cost 2.6 times more and the base shrank 11%.")) +
             T([
                 ["Value, at home", "38 paid in week one; 1,000 subscribers; but 41% of exits cite a repetitive menu", "Validated for early adopters"],
                 ["Growth, at home", "CAC from €50 to €130; churn from 9% to 26%; base flat then down", "<b>Rejected</b>"],
                 ["Value, in offices", "17 companies signed, 1 cancellation; 400 meals a site; 64% of users buy twice a week", "Validated (small sample)"],
                 ["Growth, in offices", "Two sites a month with one salesperson; Benefix untested", "Still to test"],
             ], ["Hypothesis", "Evidence", "Verdict"]) +
             UL(["<b>Vanity metrics</b>: Instagram followers, cumulative meals served, press mentions, the cake every 50,000 meals. They only go up "
                 "and tell the team nothing about what to do.",
                 "<b>Actionable metrics</b>: CAC per quarter, monthly churn by cohort, contribution per box and per site, meals and waste per "
                 "site, repeat rate. They tie a cause to an effect.",
                 "<b>Build mode</b>: app, jars, 25 recipes, loyalty scheme, none tested or measured on churn. Activity, not learning."]) +
             RECO("At home Olla Viva validated value but not growth; in offices it has run the loop properly, with a written hypothesis and a "
                  "weekly cohort table.") +
             H("2.3 A pivot, and which one") +
             P("A pivot is a structured change of one element of the business model to test a new fundamental hypothesis while keeping the "
               "vision. Moving to offices is a <b>customer segment pivot</b> (companies and their employees instead of households), with a "
               "<b>business architecture</b> change (B2C to B2B) and a new <b>engine of growth</b> (sales and word of mouth instead of paid "
               "ads). The mission, the kitchen, the recipes and the farmers stay.") +
             RECO("<b>Pivot.</b> Persevering means betting again on a growth hypothesis that eighteen months and €305k of marketing in 2026 have "
                  "rejected. The office hypothesis has passed its first tests; its growth engine is the next thing to test.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Unit economics: CAC, LTV, churn and runway",
             stem="Based on the figures of the case (Exhibits 1 and 2): <b>3.1</b> Calculate the CAC, the LTV, the LTV/CAC ratio and the months "
                  "needed to recover the CAC of the home subscription in Q1 2025 and in Q4 2026, and of Olla Viva Office (count the fridge as "
                  "part of the acquisition cost); repeat the office ratio with a monthly churn of 5% (50%). <b>3.2</b> Calculate the runway "
                  "today, without paid marketing at home and with Cierzo's round, and the cash needed to reach 40 sites by June 2027 (30%). "
                  "<b>3.3</b> Conclude: which business creates value? (20%).",
             answer=H("Structure") + P("Each indicator with its formula, a summary table, then the cash and a verdict. The usual benchmark is an "
                                       "LTV/CAC of at least 3.") +
             H("3.1 Unit economics") +
             WORK(STEP("CAC", "Paid marketing of the quarter ÷ new subscribers; for an office site, sales and free month plus the fridge.",
                       f="CAC = acquisition spend ÷ new customers",
                       calc=["Home Q1 2025: 13,000 / 260 = 50 €",
                             "Home Q4 2026: 78,000 / 600 = 130 €",
                             "Office site: 3,000 + 4,500 = 7,500 €"]),
                  STEP("LTV", "Monthly contribution ÷ monthly churn: the contribution over the expected life of a customer.",
                       f="LTV = monthly contribution ÷ monthly churn",
                       calc=["Home Q1 2025: 40.2 / 9% = 447 €",
                             "Home Q4 2026: 40.2 / 26% = 155 €",
                             "Office at 2%: 1,000 / 2% = 50,000 €",
                             "Office at 5%: 1,000 / 5% = 20,000 €"]),
                  STEP("LTV/CAC and payback", "Payback is the months of contribution that repay the CAC.",
                       calc=["Home Q1 2025: 447 / 50 = 8.9",
                             "Home Q4 2026: 155 / 130 = 1.2",
                             "Office at 2%: 50,000 / 7,500 = 6.7",
                             "Office at 5%: 20,000 / 7,500 = 2.7",
                             "Payback home Q1 2025: 50 / 40.2 = 1.2 months",
                             "Payback home Q4 2026: 130 / 40.2 = 3.2 months",
                             "Payback office: 7,500 / 1,000 = 7.5 months",
                             "Life of a subscriber Q4 2026: 1 / 26% = 3.8 months"])) +
             T([
                 ["CAC", "€50", "€130", "€7,500", "€7,500"],
                 ["Monthly churn", "9%", "26%", "2%", "5%"],
                 ["LTV", "€447", "€155", "€50,000", "€20,000"],
                 ["<b>LTV/CAC</b>", "<b>8.9</b>", "<b>1.2</b>", "<b>6.7</b>", "<b>2.7</b>"],
                 ["Payback", "1.2 months", "3.2 months", "7.5 months", "7.5 months"],
             ], ["", "Home Q1 2025", "Home Q4 2026", "Office, 2%", "Office, 5%"]) +
             RECO("The early adopters were very profitable; the customers bought with ads today barely repay their cost (1.2, and a payback of 3.2 "
                  "months for a life of 3.8). An office site is worth 6.7 times its cost, and still 2.7 if churn were 5%.") +
             H("3.2 Cash") +
             WORK(STEP("Runway", "Cash ÷ monthly burn (€k).",
                       f="runway = cash ÷ monthly burn",
                       calc=["Today: 380 / 95 = 4.0 months",
                             "Burn without home ads: 95 − 26 = 69 €k",
                             "Without home ads: 380 / 69 = 5.5 months",
                             "With the round: (380 + 1,500) / 69 = 27 months"]),
                  STEP("Cash to reach 40 sites", "24 new sites at €7,500, plus a telemetry kit for the 16 existing fridges.",
                       calc=["New sites: 40 − 16 = 24",
                             "Openings: 24 × 7,500 = 180,000 €",
                             "Telemetry: 16 × 600 = 9,600 €",
                             "Total: 180,000 + 9,600 = 189,600 €",
                             "Share of today's cash: 189.6 / 380 = 50%"])) +
             RECO("Without the round the cash runs out in April 2027 (in June without home ads, sooner in practice because home contribution falls "
                  "as subscribers leave). The 40-site milestone alone takes half of today's cash: it is only reachable with the round.") +
             H("3.3 Conclusion") +
             UL(["Paid acquisition at home destroys value at the margin: every euro of ads returns about €1.2 of contribution before fixed costs.",
                 "Offices create value even under a pessimistic churn, but the 2% rests on one cancellation in about 70 site-months: it must be "
                 "confirmed with more sites and cohorts."]) +
             RECO("Stop paid marketing at home in January; put the money into office sites, and report site churn by cohort every month.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Competitive strategy: generic strategies, Bowman and blue ocean",
             stem="Taking into account the alternatives that companies in Madrid have to feed their employees: <b>4.1</b> Identify the competitive "
                  "strategy of the home subscription and of Olla Viva Office using Porter's generic strategies and Bowman's strategy clock, and "
                  "support it with evidence (35%). <b>4.2</b> Apply the blue ocean framework (eliminate, reduce, raise, create) to Olla Viva "
                  "Office against canteens, meal vouchers and Fresquibox (35%). <b>4.3</b> Calculate what a client like Kódigo Labs saves and "
                  "conclude whether the office proposition is sustainable against Fresquibox and the caterers (30%).",
             answer=H("Structure") + P("One position for each business with evidence; an ERRC grid; then the client's numbers and a verdict on "
                                       "sustainability.") +
             H("4.1 Generic strategy and Bowman") +
             P("Porter: a firm earns above-average returns by cost leadership or differentiation, across the market or in a focused segment. "
               "Bowman's clock places the offer by price and perceived value.") +
             WORK(STEP("Price positions", "Price per meal against the main rival in each market.",
                       calc=["Home premium vs Cocinario: 9.80 / 5.90 = 1.66",
                             "Office vs Fresquibox: 6.50 / 6.40 = 1.016",
                             "Employee price vs voucher value: 3.25 / 9 = 36%"],
                       r="At home Olla Viva charges 66% more than the leader; in offices it is at price parity with Fresquibox.")) +
             UL(["<b>Home: focused differentiation</b> (Bowman route 5): a premium of 66% for home-style taste, glass jars and a story, aimed at a "
                 "niche of busy professionals. The premium only holds if the customer sees the difference, and 41% leave because the menu "
                 "repeats.",
                 "<b>Office: differentiation in a focused segment</b> (offices of 80 to 300 staff without a canteen) at the market price, close "
                 "to Bowman's <b>hybrid</b> route 3 against vouchers and apps: the employee pays €3.25 instead of €9 to €15 for better food."]) +
             RECO("At home the premium position has lost its basis; in offices Olla Viva offers more value at the same or a lower price.") +
             H("4.2 Blue ocean: the ERRC grid") +
             T([
                 ["Eliminate", "The fridge fee (Fresquibox €150 a month); the 300-employee minimum and the space of a canteen"],
                 ["Reduce", "The cost to the company against vouchers; the start-up time, two weeks against 6 to 12 months"],
                 ["Raise", "Food quality: home-style, cooked the night before, against industrial meals with a 7-day life"],
                 ["Create", "Co-payment in the app; quarterly cost reports for HR and finance; demand data per site"],
             ], ["Action", "Olla Viva Office"]) +
             P("The value curve leaves the industrial fridges and copies the canteen's quality without its fixed cost: a buyer, HR, that none of "
               "the options served well below 300 employees.") +
             H("4.3 What a client saves, and how long it lasts") +
             WORK(STEP("Saving for Kódigo Labs", "Company cost per meal with vouchers (€9) against Olla Viva (€3.25), 400 meals a month.",
                       calc=["Saving per meal: 9.00 − 3.25 = 5.75 €",
                             "Saving share: 5.75 / 9.00 = 64%",
                             "Per month: 400 × 5.75 = 2,300 €",
                             "Per year: 2,300 × 12 = 27,600 €"]),
                  STEP("Against Fresquibox", "If the company pays the fee and a €1.50 subsidy per meal.",
                       calc=["Company with Fresquibox: 150 + 400 × 1.50 = 750 €",
                             "Company with Olla Viva: 400 × 3.25 = 1,300 €",
                             "Employee with Fresquibox: 6.40 − 1.50 = 4.90 €"],
                       r="Fresquibox is cheaper for the company, Olla Viva for the employee.")) +
             UL(["<b>For it</b>: a large, verifiable saving against vouchers; recipes and a chef that industrial players do not have; switching "
                 "costs once a fridge and a habit are in place.",
                 "<b>Against it</b>: Fresquibox has €20m and can cut its fee or improve its food; caterers can copy the model; a price war would "
                 "erase a contribution of €1,000 a site."]) +
             RECO("Sustainable only if Olla Viva keeps the food difference (Nuria, recipes for three days in a fridge) and builds density by "
                  "district, and sells the saving to finance directors rather than competing on price with Fresquibox.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="VRIO, value chain and digital business model",
             stem="Considering Olla Viva's resources and how it works: <b>5.1</b> Apply the VRIO model to Olla Viva's main resources and "
                  "capabilities, and say which of them carry over to offices (40%). <b>5.2</b> Which activities of the value chain change with "
                  "the move to offices? Calculate the use of the kitchen today and with 40 sites if the home business stays as it is (30%). "
                  "<b>5.3</b> Using the MIT CISR digital business models, where is Olla Viva today and where should Olla Viva Office go, given "
                  "Benefix's offer? (30%).",
             answer=H("Structure") + P("A VRIO table with the implication of each resource; the value chain activity by activity with the "
                                       "kitchen calculation; then the MIT CISR quadrant today and the recommended one.") +
             H("5.1 VRIO") +
             P("A resource gives a sustained advantage only if it is Valuable, Rare, hard to Imitate and the firm is Organised to exploit it.") +
             T([
                 ["Nuria's recipes and home-style cooking", "Yes", "Yes", "Partly: she can leave", "Yes", "Advantage while she stays", "Yes"],
                 ["Getafe kitchen, 30,000 meals a month", "Yes", "No", "No", "Yes", "Parity", "Yes"],
                 ["Brand and 52,000 followers", "At home", "No", "No", "Yes", "Parity", "No: HR does not buy on Instagram"],
                 ["Experimenting capability (pilot, cohort table)", "Yes", "Yes", "Partly", "Since 2026", "Temporary advantage", "Yes"],
                 ["Huertas del Tajo supply", "Yes", "Partly", "Partly", "Yes", "Temporary advantage", "Yes"],
                 ["App with 2,300 employees and their data", "Yes", "Yes", "Partly", "Starting", "Temporary advantage", "Yes"],
                 ["Fridges and the morning route", "Yes", "No: Fresquibox has 220", "No", "Yes", "Parity until density", "Yes"],
             ], ["Resource", "V", "R", "I", "O", "Result", "Carries over?"]) +
             RECO("The advantage lies in the cooking and the way of learning, not in the brand: almost everything that matters carries over to "
                  "offices, and the one resource that does not, the Instagram audience, is the one Tomás values most.") +
             H("5.2 Value chain and the kitchen") +
             UL(["<b>Inbound logistics</b>: same farmers; demand becomes steadier on weekdays.",
                 "<b>Operations</b>: recipes that keep three days, a night shift, waste control per fridge.",
                 "<b>Outbound logistics</b>: nine riders on Sundays become one van every morning.",
                 "<b>Marketing and sales</b>: Instagram ads become B2B selling to HR and finance, and possibly Benefix.",
                 "<b>Service</b>: subscriber support becomes account management, fridge maintenance and quarterly reports.",
                 "<b>Support activities</b>: telemetry (technology), night cooks and salespeople (HR), fridges (procurement)."]) +
             WORK(STEP("Use of the kitchen", "Home meals are 3 boxes of 5 a month per subscriber; capacity 30,000 meals a month.",
                       calc=["Home meals today: 900 × 15 = 13,500",
                             "Office meals today: 16 × 400 = 6,400",
                             "Total today: 13,500 + 6,400 = 19,900",
                             "Use today: 19,900 / 30,000 = 66%",
                             "40 sites, home unchanged: 13,500 + 16,000 = 29,500",
                             "Use: 29,500 / 30,000 = 98%"])) +
             RECO("Doing both at the fund's pace fills the kitchen by June and keeps two production plans: “both” is close to the physical limit, "
                  "not only the financial one.") +
             H("5.3 MIT CISR digital business models") +
             P("The model crosses knowledge of the end customer (partial or complete) with business design (own value chain or an ecosystem): "
               "<b>Supplier</b>, <b>Omnichannel</b>, <b>Modular producer</b> and <b>Ecosystem driver</b>.") +
             UL(["<b>Today</b>: Olla Viva controls its value chain and knows its end customers through the subscription and the app: a small "
                 "<b>Omnichannel</b> business at home, and in offices the app already identifies 2,300 users.",
                 "<b>Benefix</b>: selling inside Benefix's catalogue makes Olla Viva a <b>Modular producer</b>, a product plugged into someone "
                 "else's platform, which owns the customer relationship and takes a margin."]) +
             WORK(STEP("The cost of the Benefix channel", "12% of each €6.50 meal sold through the platform.",
                       calc=["Commission per meal: 6.50 × 12% = 0.78 €",
                             "Per site: 400 × 0.78 = 312 €",
                             "Contribution per site: 1,000 − 312 = 688 €"])) +
             RECO("Stay <b>Omnichannel</b> in offices: own the app, the data and the relationship with HR. Use Benefix to generate leads, ideally "
                  "with a one-off fee per signed client, not as the place where every meal is paid. An Ecosystem driver role (other producers in "
                  "the fridges) is a later option.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="BCG matrix, Ansoff and life cycle",
             stem="Looking at Olla Viva as a portfolio of two businesses: <b>6.1</b> Place the home subscription and Olla Viva Office in the BCG "
                  "matrix, with the calculations, say what the matrix recommends for each, and assess Cocinario's offer (40%). <b>6.2</b> Using "
                  "Ansoff's matrix, classify the growth options of Olla Viva Office for 2027 to 2029 (more offices in Madrid, offices in "
                  "Barcelona, hospitals and universities, breakfasts and dinners to take home) and recommend a sequence (35%). <b>6.3</b> In "
                  "which stage of the life cycle is each market, and what does it imply? (25%).",
             answer=H("Structure") + P("The two businesses on the matrix with their numbers and the price Cocinario offers; the Ansoff options in a "
                                       "grid with a sequence; then the life cycle stage of each market.") +
             H("6.1 The BCG matrix") +
             P("The BCG matrix places each business by market growth (high above about 10%) and relative market share (own share ÷ largest "
               "rival's; high above 1). Stars need cash and lead; cash cows fund the rest; question marks need cash to win or must be dropped; "
               "dogs are harvested or sold.") +
             WORK(STEP("Relative market share", "Olla Viva's sales against the leader of each market (€m).",
                       calc=["Home: 1.75 / 18.7 = 0.09",
                             "Office 2026: 0.18 / 5.6 = 0.03",
                             "Office run rate: 16 × 2,600 × 12 = 499,200 €",
                             "Office at run rate: 0.5 / 5.6 = 0.09"]),
                  STEP("Cocinario's price", "The offer per subscriber against the LTV of a subscriber today.",
                       calc=["Price per subscriber: 140,000 / 900 = 156 €",
                             "LTV Q4 2026: 40.2 / 26% = 155 €",
                             "Value of the base: 900 × 155 = 139,500 €"])) +
             UL(["<b>Home subscription: Dog.</b> Growth 6%, relative share 0.09. It does not even generate cash while it needs €26k a month of ads.",
                 "<b>Olla Viva Office: Question mark.</b> Growth 35%, relative share 0.03 to 0.09. It needs cash to gain share before the market "
                 "consolidates around Fresquibox.",
                 "<b>Cocinario's offer</b> pays the value of the existing customers (€156 against an LTV of €155) and takes the riders' contract, "
                 "the Saturday production and the management attention with it."]) +
             RECO("The matrix says: harvest or sell the Dog and use the cash and attention to turn the Question mark into a Star. Cocinario's "
                  "price is fair; the case for selling rests on focus, not on the money.") +
             H("6.2 Ansoff's growth options") +
             T([
                 ["Existing product", "<b>Market penetration</b>: more offices in Madrid, by district", "<b>Market development</b>: offices in "
                  "Barcelona; hospitals and universities"],
                 ["New product", "<b>Product development</b>: breakfasts and dinners to take home for the same employees", "<b>Diversification</b>: "
                  "not considered"],
             ], ["", "Existing market (Madrid offices)", "New market"]) +
             WORK(STEP("The size of the first step", "Benefix's Madrid clients if one in ten signs.",
                       calc=["Benefix leads: 300 × 10% = 30 companies"])) +
             UL(["<b>2027: penetration in Madrid</b>, 70 sites, density per district; Benefix leads alone could give 30.",
                 "<b>2028: product development</b>: breakfast and dinner to take home add meals to the same fridge and route, lowering the cost "
                 "per meal; Friday sales are a third of Tuesday's, so this fills the week.",
                 "<b>2029: market development</b> to Barcelona, which needs a second kitchen and new funding; hospitals and universities as "
                 "pilots first."]) +
             RECO("Least risk first: penetration, then product development on the same sites, then a new city.") +
             H("6.3 Life cycle") +
             UL(["<b>Home meals: maturity.</b> Growth down to 6% after the boom, many rivals, price competition, a leader with scale, rising ad "
                 "costs. Compete on efficiency or a loyal niche; do not buy share.",
                 "<b>Workplace food: growth.</b> 35% a year, new entrants with venture money, rules being written (the March 2027 health rule). "
                 "Win share and density before the shake-out."]) +
             RECO("The portfolio is out of balance: the business that pays the bills is in a mature market and losing share; the one with a future "
                  "is in growth and needs cash now.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Stakeholders, purpose and impact of the pivot",
             stem="Considering the people and organisations affected by the decision: <b>7.1</b> Identify Olla Viva's main stakeholders in the "
                  "decision, classify them by power, legitimacy and urgency, and say who the definitive stakeholders are (40%). <b>7.2</b> Is the "
                  "move to offices consistent with Olla Viva's mission and purpose? Which ESG issues are material, and what do the waste "
                  "figures say? (30%). <b>7.3</b> How should Irene lead the change with the head chef and the kitchen team? (30%).",
             answer=H("Structure") + P("Mitchell's model in a table with an action for each group; the mission test and the material issues with "
                                       "the waste numbers; then a short change plan for the kitchen.") +
             H("7.1 Stakeholders by power, legitimacy and urgency") +
             P("Mitchell's model: one attribute makes a latent stakeholder, two an expectant one, all three a <b>definitive</b> one, who must be "
               "managed first.") +
             T([
                 ["Cierzo Ventures", "Yes: €1.5m", "Yes: future shareholder", "Yes: 31 January", "<b>Definitive</b>", "Agree milestones you can meet"],
                 ["Madrid city council", "Yes: can close fridges", "Yes: the law", "Yes: 1 March", "<b>Definitive</b>", "Telemetry and labels before March"],
                 ["Tomás and the angels", "Yes: board, approve the round", "Yes", "Yes: 14 January", "<b>Definitive</b>", "Show him the unit economics first"],
                 ["Nuria and the cooks", "Yes: the recipes", "Yes", "Medium: may leave", "Dominant", "Give her the office menu"],
                 ["Office clients", "Yes: they pay", "Yes", "Low", "Dominant", "Quarterly cost reports"],
                 ["Pedalea Madrid", "Low", "Yes: contract to June", "Yes: 70% fewer hours", "Dependent", "Honour the contract; van jobs for two riders"],
                 ["Huertas del Tajo", "Low", "Yes: contract to December 2027", "Medium", "Dependent", "Show the office volume"],
                 ["Home subscribers", "Low", "Yes", "Low", "Discretionary", "Serve them well until a decision in March"],
             ], ["Stakeholder", "Power", "Legitimacy", "Urgency", "Type", "Action"]) +
             WORK(STEP("Volume for the farmers", "The minimum of 9 tonnes covers about 15,000 meals a month.",
                       calc=["Office meals at 40 sites: 40 × 400 = 16,000"],
                       r="By June, offices alone would cover the farmers' minimum.")) +
             H("7.2 Mission, purpose and ESG") +
             P("The mission is “home-style, healthy food for people with no time to cook”. It names a need, not a place: office workers who eat "
               "from apps are exactly those people. The pivot keeps the purpose and changes the customer; what changes is the brand story Tomás "
               "invested in.") +
             UL(["<b>Environment</b>: food waste, glass jars (82% return at home, almost all in offices, where jars stay on site), delivery "
                 "emissions (bikes against one van).",
                 "<b>Social</b>: the riders' hours, the farmers' income, nutrition of employees, food safety.",
                 "<b>Governance</b>: a new board seat and monthly reporting; transparency with angels."]) +
             WORK(STEP("Waste in offices", "8% of the meals placed in a fridge go unsold.",
                       calc=["Meals placed per site: 400 / 0.92 = 435",
                             "Unsold per site: 435 − 400 = 35 meals",
                             "Unsold at 40 sites: 40 × 35 = 1,400 meals",
                             "Cost at 40 sites: 40 × 90 = 3,600 € a month"])) +
             RECO("1,400 meals a month thrown away contradicts the purpose. The telemetry required in March gives the temperature record the food "
                  "bank asks for: donate the unsold meals, discount them after 3 pm and use app data to stock each fridge.") +
             H("7.3 Leading the change in the kitchen") +
             UL(["<b>Explain the why with data</b>: show the team the unit economics and the risk of closing, not only the fund's wish.",
                 "<b>Give Nuria ownership</b>: culinary director of an eight-week rotating office menu, the answer also to the 41% who leave home "
                 "for a repetitive menu.",
                 "<b>Fix the night shift</b>: hire for it rather than stretching the current team; two cooks have already left.",
                 "<b>Quick wins</b>: share client feedback and the 64% repeat rate with the kitchen every week.",
                 "<b>Shared values</b>: “home-style” stays the standard; no industrial recipes."]) +
             RECO("Irene should lead with a transformational style: the purpose is the same, the customer is new, and the people who cook it are "
                  "part of the plan rather than its victims.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2029",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What is "
                  "your final recommendation to Irene Salvat? Make a qualitative and quantitative proposal for the strategic plan Olla Viva "
                  "should follow in 2027 to 2029 (80%). <b>8.2</b> Identify the main risks of your plan and the indicators, with targets, that "
                  "the board should review every month (20%).",
             answer=H("Structure") + P("The recommendation in one sentence; the diagnosis behind it; the plan by stages; the numbers with their "
                                       "assumptions; then risks and a scorecard.") +
             H("8.1 Recommendation") +
             RECO("<b>Pivot to offices and accept Cierzo's round.</b> Stop paid marketing at home now, test one last retention change until March "
                  "and then keep or sell the home subscription by a rule agreed today; build density in Madrid before any new city.") +
             P("<b>Diagnosis</b>: the home business is a Dog in a mature market with an LTV/CAC of 1.2; offices are a Question mark in a growing "
               "market with 6.7 (2.7 at 5% churn); the advantage is the cooking and the ability to learn, which carry over; four months of cash.") +
             P("<b>The plan, by stages</b>:") +
             "<ol><li><b>January to March 2027</b>: sign the round; telemetry in all 16 fridges before 1 March; stop home ads; Nuria designs an "
             "eight-week rotating menu; if home churn falls below 15% the home line stays as a small line with no paid ads, otherwise accept "
             "Cocinario's €140k before 31 March.</li>"
             "<li><b>April to December 2027</b>: 40 sites by June and 70 by December, in three districts; a second salesperson; Benefix as a lead "
             "source; two riders move to the van route; 12-month contracts.</li>"
             "<li><b>2028</b>: breakfasts and take-home dinners on the same fridges; break-even; a Series A to fund a second kitchen.</li>"
             "<li><b>2029</b>: Barcelona, with hospitals and universities as pilots.</li></ol>" +
             H("The numbers") +
             WORK(STEP("The round", "€1.5m at a pre-money of €4.5m (€m).",
                       calc=["Post-money: 4.5 + 1.5 = 6.0",
                             "Cierzo's stake: 1.5 / 6.0 = 25%",
                             "Founders after: 72% × 0.75 = 54%"]),
                  STEP("2027 cash", "Assumes average operating burn of €55k a month as sites add contribution (€k).",
                       calc=["Cash available: 380 + 1,500 = 1,880",
                             "New sites 2027: 70 − 16 = 54",
                             "Openings: 54 × 7.5 = 405",
                             "Operating burn: 55 × 12 = 660",
                             "Cash used: 405 + 10 + 660 = 1,075",
                             "Cash end 2027: 1,880 − 1,075 = 805"],
                       r="About €0.8m at the end of 2027 (plus €140k if the home line is sold): enough to reach break-even in 2028."),
                  STEP("Break-even and 2029", "Fixed costs about €125k a month in 2028; €1.9m a year with two kitchens in 2029; 180 sites.",
                       calc=["Break-even sites: 125,000 / 1,000 = 125",
                             "Revenue 2029: 180 × 31,200 = 5,616,000 €",
                             "Contribution 2029: 180 × 12,000 = 2,160,000 €",
                             "EBITDA 2029: 2,160,000 − 1,900,000 = 260,000 €"])) +
             P("From €1.93m of revenue and a loss of €1.08m in 2026 to about €5.6m and a positive EBITDA in 2029, if site churn and contribution "
               "hold.") +
             H("8.2 Risks and the monthly scorecard") +
             UL(["<b>Site churn above plan</b>: the 2% rests on one cancellation.",
                 "<b>Hybrid work</b>: 3.2 office days a week; fewer meals per site.",
                 "<b>Fresquibox</b> cuts its fee or improves its food; caterers copy.",
                 "<b>People and safety</b>: Nuria leaves; a health incident in a fridge."]) +
             T([
                 ["Customers", "Active sites", "40 by June, 70 by December 2027"],
                 ["Customers", "Monthly site churn by cohort", "≤ 2%; review if above 4% for three months"],
                 ["Financial", "Contribution per site and runway", "≥ €1,000; runway ≥ 12 months"],
                 ["Processes", "Cost to open a site; waste", "≤ €7,500; waste from 8% to 5%"],
                 ["Learning", "Kitchen staff turnover; experiments closed per quarter", "No key departures; three experiments"],
             ], ["Perspective", "Indicator", "Target"]) +
             RECO("Stop rule agreed with the board: if site churn or contribution per site miss their targets for a quarter, openings stop until "
                  "the cause is known.")),
    ],
)


CASES = [OLLA]
