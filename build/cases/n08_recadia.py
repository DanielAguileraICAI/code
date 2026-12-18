"""New exam-style case qz-n08 (kind="new"): Recadia, a delivery platform and its riders.

Written in the format of the Termoibérica class case (statement, context, exhibits) with eight questions in the format of last
year's final exam (Veritas). All companies, people and figures are fictitious. Every number in a model answer follows from the
case and its exhibits, or from an assumption the answer states.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N08 = dict(
    id="qz-n08", kind="new", order=8,
    title="Recadia: a delivery platform and its riders",
    toc="Recadia",
    top=[3, 6, 4, 8, 7, 5, 2, 10],
    meta="The whole course on a delivery platform, eight questions, 10 points, about 3 hours",
    card=dict(sector="Delivery platforms", type="Exam-style case: platform strategy, talent and regulation",
              brief="A loss-making Valencian delivery app, third in the big cities and leader in the small ones, mixes employed riders with "
                    "subcontracted fleets; after the Rider Law come a fine, a strike and angry restaurants.",
              ask="Where should Recadia compete, which rider model should it choose and how does it break even in 2028?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Recadia case, fictitious teaching case",
             title="Recadia: a delivery platform and its riders", sub="Case on platform strategy, talent and regulation"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Recadia: from Ruzafa to 34 cities</h4>",
        "<p>Recadia S.L. runs a home delivery app for restaurant meals and groceries. It was founded in Valencia in 2017 by Pablo Ferrándiz and "
        "Sara Llopis, two telecommunications engineers who had spent five years writing route-planning software for a logistics company. The "
        "first version of the app listed 40 restaurants in the Ruzafa neighbourhood, and the first riders were university students on their own "
        "bicycles. In 2026 Recadia operated in 34 Spanish cities, worked with 6,800 partner restaurants and 3,900 riders, delivered 9.96 million "
        "orders and had net revenue of €88.8 million, with an operating loss of €11.0 million. Pablo Ferrándiz is the chief executive; Sara "
        "Llopis is the chief operating officer.</p>",
        "<p>Recadia is a platform with three sides: customers who order, restaurants that cook and riders who deliver. On a restaurant order "
        "it earns a commission of 28% on the bill, which averages €24, plus a delivery fee of €2.20 paid by the customer: €8.92 of net revenue "
        "per order. Out of that it pays the delivery itself, about €1.10 per order of payment fees, customer support and refunds, and €20.0 "
        "million a year of fixed costs (a technology team of 140 engineers, offices in Valencia and Madrid, the dark stores and marketing). "
        "The company website opens with its purpose: “Your city, delivered in 30 minutes, fairly for everyone who makes it possible.”</p>",
        "<p>The founders' idea of advantage was closeness. Seven out of ten partner restaurants are independent businesses, not chains. A new "
        "restaurant goes live in 48 hours with photographs taken by Recadia, and each city has local account managers who visit partners in "
        "person. Until 2021 the commission was 22%, well below that of the global platforms, and Recadia arrived first in many mid-sized "
        "cities (Castellón, Murcia, Albacete, Badajoz, Logroño) where the global players came late or never. To finance its expansion it "
        "raised €12 million in 2019 and €45 million in 2021 from two venture capital funds, Lonja Capital and Turia Ventures, which now own "
        "55% of the shares. In 2022 it raised the commission to 28% to pay for growth. At the end of 2026 it had €24 million in cash.</p>",
        "<p>In 2021, in the middle of the pandemic boom, Recadia launched grocery delivery: 40 dark stores, small warehouses closed to the "
        "public, in the 14 largest cities. A grocery order averages €34; Recadia buys the products, keeps a gross margin of 20% and charges "
        "a €2.10 delivery fee, so it earns €8.90 per order. The dark stores cost €6.5 million a year in rent and staff, which are part of "
        "the €20.0 million of fixed costs. The investors have accepted the losses so far, but in October 2026 they set a condition for any "
        "new plan: Recadia must reach operating break-even in 2028.</p>",
        "<h4>2. A market of giants</h4>",
        "<p>Spaniards spent about €3,000 million on restaurant delivery in 2026. The market grew by more than 25% a year between 2019 and "
        "2021; since then growth has slowed every year, to 8% in the 14 large cities and 5% in the smaller ones in 2026. In 2025 a fourth "
        "platform, Comilón, left Spain and sold its customer base to the leader. Customers move easily between apps: 68% of Recadia's "
        "customers have at least two delivery apps on their phone and compare delivery times and fees before ordering. Restaurants do the "
        "same: 81% of Recadia's partners are also listed on Velocce or Hungrix.</p>",
        "<p><b>Velocce.</b> A European group present in 22 countries, in Spain since 2015 and the leader in the large cities. It has 60 Spanish "
        "cities, a marketing budget that its managers say is larger than Recadia's revenue, and since 2021 it employs all its riders "
        "directly. It uses its data to sell advertising to restaurants and to run its own kitchens, which cook for several virtual brands "
        "that exist only on the app.</p>",
        "<p><b>Hungrix.</b> An American group, listed on the stock exchange, which entered Spain in 2018 and concentrates on the large cities "
        "and the coast. It employs its riders in the large cities and works with fleets in the rest, and it competes with a monthly "
        "subscription that removes the delivery fee.</p>",
        T([
            ["Origin and arrival in Spain", "Valencia, 2017", "European group, 2015", "American group, 2018"],
            ["Spanish cities", "34", "60", "25"],
            ["Share of orders, 14 large cities", "10%", "44%", "31%"],
            ["Share of orders, 20 smaller cities", "41%", "18%", "22%"],
            ["Commission charged to restaurants", "28%", "30%", "27%"],
            ["Rider model", "Hybrid: 36% employed, 64% fleets", "All employed", "Employed in large cities, fleets elsewhere"],
            ["Average delivery time (minutes)", "34", "29", "31"],
            ["App rating (out of 5)", "4.1", "4.4", "4.3"],
        ], ["", "Recadia", "Velocce", "Hungrix"]),
        "<p>The rest of the market belongs to local apps, to restaurant chains with their own delivery and to takeaway. The large chains of "
        "pizza and burgers deliver with their own staff and use the platforms only to reach new customers. In the smaller cities Recadia is "
        "still the reference: it was first, knows the restaurants and has the densest network of riders.</p>",
        "<p>Groceries are a different market. Quick delivery of groceries grew 21% in 2026, but the supermarket chains have entered with their "
        "own apps; the leader, Merkaya Ya, belongs to a national supermarket chain and has 26% of the market against Recadia's 5%. Since 2024 "
        "the city councils of Madrid and Barcelona restrict dark stores in residential streets because of noise and traffic, and other cities "
        "are preparing similar rules. Recadia's grocery business covers its delivery costs but not the €6.5 million of its dark stores.</p>",
        "<p>The rules of the game have also changed for the riders. The Spanish Rider Law of 2021 presumes an employment relationship for "
        "delivery workers organised through a digital platform, and gives workers' representatives the right to be informed about the "
        "algorithms that affect their working conditions. The European directive on platform work, approved in 2024, extends the same "
        "presumption and the transparency of algorithmic management to the whole Union and must be applied from the end of 2026.</p>",
        "<h4>3. Two classes of riders: what broke in 2026</h4>",
        "<p>Until 2021 Recadia's riders were self-employed. After the Rider Law, the founders chose a hybrid model. Recadia hired 1,400 riders "
        "as part-time employees on 25-hour contracts and bought the rest of its capacity from 23 subcontracted fleet companies, which provide "
        "2,500 riders and are paid €13.20 per rider-hour. An employed rider costs Recadia €15.80 per hour, including social security, "
        "equipment and insurance. Fleet riders wear Recadia's jacket and box, use its app and receive their orders from its algorithm, but "
        "they are hired, paid and dismissed by the fleets. Sara Llopis defended the model at the time as the only way to cover Friday nights "
        "and rainy days without paying idle hours on Tuesday afternoons. In the 20 smaller cities almost every rider now comes from a "
        "fleet.</p>",
        "<p><b>Recruitment.</b> Hiring an employee is done online and costs Recadia about €420. The fleets recruit by word of mouth, often "
        "among recent migrants; in the spring of 2026 an inspection in Valencia found fleet riders working without a work permit.</p>",
        "<p><b>Training.</b> Employees receive 12 hours of induction: road safety, food hygiene, the app and customer service. Fleet riders "
        "receive two hours, mostly on how to use the app.</p>",
        "<p><b>The excellence score.</b> Shifts are allocated by the algorithm according to a score from 0 to 100: 40% acceptance rate of "
        "offered orders, 40% speed and 20% customer rating. Riders with the best score choose their shifts first and get the busy weekend "
        "nights, when tips are highest; those who reject orders or ride slowly drop down the ranking. The formula has never been shown to the "
        "workers' representatives. The union says that it punishes illness, rain and riding safely.</p>",
        "<p><b>Pay and careers.</b> Employees earn the hourly wage of their collective agreement plus €0.40 per order above two orders an "
        "hour. What the fleets pay their riders, Recadia does not know. There is no career path: a rider with five years in the company does "
        "the same job as one who started last week.</p>",
        "<p><b>Supervision.</b> Six coordinators supervise 3,900 riders. The human resources director, Nuria Cabanes, sums it up: “We don't "
        "evaluate riders, the algorithm ranks them.” Monthly turnover is 4.5% among employees and 11.8% among fleet riders, and the "
        "differences in lateness, complaints and accidents between the two groups are large (Exhibit 2).</p>",
        "<p>Autumn 2026 brought everything to the surface at once.</p>",
        "<p><b>The inspection.</b> In September the labour inspectorate concluded that the fleet riders were in fact Recadia's workers, "
        "supplied illegally through the fleets, and proposed a fine of €9.6 million plus €21.0 million of unpaid social security "
        "contributions for 2022 to 2025. Recadia can appeal; no court ruling is expected before 2028, and the contributions keep accruing "
        "for every year the model continues.</p>",
        "<p><b>The union.</b> The main union demands direct hiring of all riders, the information on the algorithm that the law grants and "
        "the end of the excellence score. It has asked for the formula three times in writing and has called a strike for the week before "
        "Christmas, the busiest of the year.</p>",
        "<p><b>The fleets.</b> The three largest fleet companies depend on Recadia for 90% of their revenue, and one of them has threatened to "
        "sue if its contract is cancelled. An association of self-employed riders, on the other hand, defends the freedom to work when they "
        "want and opposes fixed contracts.</p>",
        "<p><b>The restaurants.</b> The association of partner restaurants complains about late and cold deliveries and asks Recadia to go "
        "back to a commission of 22%. The app's rating has fallen from 4.5 to 4.1 stars in two years, and in Madrid and Barcelona some of the "
        "best-known restaurants have left Recadia to work only with Velocce.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board of directors meets on 20 December 2026. The management team does not agree. Nuria Cabanes wants to hire every rider: "
        "“We cannot ask restaurants and customers to trust a purpose that our own riders do not believe.” The head of operations, Toni "
        "Sempere, defends the fleets as the only source of flexibility. Sara Llopis proposes a middle way: employ riders where there is enough "
        "density and stop delivering in the smaller cities, where restaurants would deliver with their own staff. Iñaki Zubiri, partner at "
        "Lonja Capital and board member, has asked for one thing: “Fix it, but do not blow up the path to break-even in 2028.” He has also "
        "asked whether the grocery business should be closed. On the table are three options for the riders:</p>",
        "<p><b>Option A.</b> Hire all 2,500 fleet riders directly during 2027, with a new appraisal and pay system, in every city. "
        "<b>Option B.</b> Keep the hybrid model, appeal the fine and audit the fleets more strictly. <b>Option C.</b> Hire the fleet riders "
        "of the 14 large cities and of the grocery business, and turn the 20 smaller cities into a marketplace: Recadia would only list the "
        "restaurants, take a lower commission and leave delivery to the restaurants' own staff. Exhibit 2 gives the parameters of each option.</p>",
        "<p>Pablo Ferrándiz must present a proposal in four parts:</p>",
        "<ol><li>Where Recadia should compete and how: which cities and businesses, and with what competitive position against Velocce and "
        "Hungrix.</li>"
        "<li>The rider model (A, B, C or a combination), with the numbers and a credible path to operating break-even in 2028.</li>"
        "<li>A people and stakeholder plan: appraisal, pay and careers for riders, and how to deal with the union, the inspectorate, the "
        "fleets and the restaurants.</li>"
        "<li>The indicators with which the board will follow the plan every quarter.</li></ol>",
        "<p>The strike is ten days away. Pablo knows that whatever he chooses will be judged at the same time by riders, restaurants, "
        "customers and investors, and that the word “fairly” in Recadia's purpose will be read against what the company decides that "
        "evening.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Results and markets by business, 2026 (€ million unless stated)", html=T([
            ["Orders delivered (million)", "6.60", "2.16", "1.20", "9.96"],
            ["Net revenue per order (€)", "8.92", "8.92", "8.90", ""],
            ["Net revenue", "58.87", "19.27", "10.68", "88.82"],
            ["Delivery cost (employed riders and fleets)", "45.56", "15.00", "8.30", "68.86"],
            ["Other variable costs (€1.10 per order)", "7.26", "2.38", "1.32", "10.96"],
            ["Contribution", "6.05", "1.89", "1.06", "9.00"],
            ["Fixed costs (of which dark stores: 6.50)", "", "", "", "20.00"],
            ["Operating result", "", "", "", "−11.00"],
            ["Market growth in 2026", "8%", "5%", "21%", ""],
            ["Recadia's share of orders", "10%", "41%", "5%", ""],
            ["Share of the largest competitor", "44% (Velocce)", "22% (Hungrix)", "26% (Merkaya Ya)", ""],
        ], ["", "Restaurants, 14 large cities", "Restaurants, 20 smaller cities", "Groceries, 40 dark stores", "Total"], num=(1, 2, 3, 4))),
        dict(title="Exhibit 2. Riders by model, the regulatory bill and the three options, 2026", html=T([
            ["Riders (average)", "1,400", "2,500"],
            ["Rider-hours in the year (million)", "1.85", "3.00"],
            ["Orders delivered (million)", "4.26", "5.70"],
            ["Orders per rider-hour", "2.3", "1.9"],
            ["Cost to Recadia per rider-hour (€)", "15.80", "13.20"],
            ["Monthly turnover", "4.5%", "11.8%"],
            ["Induction training (hours)", "12", "2"],
            ["Late deliveries (over 40 minutes, % of orders)", "6%", "13%"],
            ["Customer complaints per 1,000 orders", "3.1", "7.4"],
            ["Accidents per 100 riders per year", "4.0", "9.5"],
            ["Recruitment cost per hire (€)", "420", "paid by the fleet"],
        ], ["", "Employed riders", "Fleet riders"], num=(1, 2)) +
            "<p>Orders delivered by fleet riders, by business: 2.90 million in the large cities, 2.10 million in the smaller cities and 0.70 "
            "million in groceries.</p>" + T([
                ["Inspection: proposed fine (€m)", "9.6"],
                ["Inspection: unpaid social security contributions, 2022 to 2025 (€m)", "21.0"],
                ["Option A: one-off transition cost for hiring, training, equipment and legal advice (€m)", "4.0"],
                ["Option B: stricter audits of the fleets (€m a year)", "0.6"],
                ["Option C: fleet riders to hire in the large cities and groceries", "about 1,580"],
                ["Option C: one-off transition cost (€m)", "2.5"],
                ["Option C, smaller cities: commission on a €24 bill, with no delivery fee and no delivery cost", "12%"],
                ["Option C, smaller cities: other variable costs (€ per order)", "0.80"],
                ["Option C, smaller cities: expected fall in orders", "30%"],
            ], ["Item", "Value"], num=(1,))),
        dict(title="Exhibit 3. Voices of the organisation (November and December 2026)", html=T([
            ["Employed rider, Valencia, three years at Recadia", "“The hourly wage is fine. What kills me is the score: if I stop at a red "
             "light I lose points against the fleet riders who don't.”"],
            ["Fleet rider, Madrid", "“I don't know who my boss is. The fleet pays me, the app tells me what to do and the customer rates me.”"],
            ["Owner of a fleet company", "“Ninety per cent of my revenue is Recadia. If they hire my riders, my company disappears.”"],
            ["Union delegate", "“The law says we have the right to know how the algorithm decides. We have asked three times.”"],
            ["Toni Sempere, head of operations", "“Fleets give me flexibility for Friday nights and rainy days. With employees I pay idle "
             "hours on Tuesday afternoons.”"],
            ["Owner of a restaurant in Murcia", "“Recadia was the first to believe in us. Now a cold pizza is my bad review, not theirs.”"],
            ["Iñaki Zubiri, Lonja Capital", "“Velocce can lose money for ten more years. We cannot. Every plan must show me 2028.”"],
            ["Nuria Cabanes, HR director", "“For 3,900 people we have six coordinators. Nobody tells a rider what he does well.”"],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Recadia operates, in 2027: <b>1.1</b> To evaluate the "
                  "competitive situation of restaurant delivery in Spain, identify the most suitable model learned in the course, explain it "
                  "and apply it, concluding on the attractiveness of the industry for a company like Recadia (35%). <b>1.2</b> Identify the "
                  "competitive strategy that Recadia followed in its first years and the one it follows in 2026, and support both with "
                  "evidence from the case (30%). <b>1.3</b> Define which entry barriers protect Recadia's business, where they work and how it "
                  "can strengthen them (35%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 35/30/35: Porter's five forces with a verdict on attractiveness; the generic "
                    "strategy at birth and today, with evidence; the barriers, split between large and smaller cities, and how to raise them.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profitability an industry allows: "
                    "rivalry, threat of entry, substitutes, power of buyers and power of suppliers. The stronger they are, the less profit is "
                    "left. The industry here is <b>restaurant delivery platforms in Spain</b>; on a platform there are two groups of buyers "
                    "(customers and restaurants) and the key supplier is the rider.</p>" + WORK(
                        STEP("How concentrated the large cities are", "Shares of orders in the 14 large cities (section 2 table).",
                             calc=["Two global platforms: 44% + 31% = 75%", "Recadia against the leader: 10 / 44 = 0.23"],
                             r="Three quarters of the large-city market is in two global hands; Recadia is a fifth of the leader's size."),
                        STEP("What Recadia keeps from each order", "Net revenue over the money the customer pays (bill plus fee).",
                             calc=["Take rate: 8.92 / (24.00 + 2.20) = 34%"],
                             r="A third of what the customer pays stays with Recadia, and the delivery eats most of it.")) +
                    "<ul><li><b>Rivalry: high.</b> Two global groups with deep pockets, growth down to 8% and 5%, a shake-out (Comilón left in "
                    "2025) and competition on fees, subscriptions and delivery time.</li>"
                    "<li><b>Buyer power: high on both sides.</b> 68% of customers have two or more apps and compare fees; 81% of restaurants "
                    "are on several platforms and their association demands 22% instead of 28%; large chains deliver themselves.</li>"
                    "<li><b>Supplier power: rising.</b> Riders were a cheap, flexible input; the Rider Law, the EU directive, the inspection "
                    "and the union have turned them into a costly, organised one.</li>"
                    "<li><b>Substitutes: medium.</b> Takeaway, chains' own delivery, cooking at home; in groceries, the supermarkets' apps.</li>"
                    "<li><b>Threat of entry: low in delivery, medium in groceries.</b> Network effects city by city and the cost of employing "
                    "riders deter newcomers; supermarket chains enter groceries from their own stores.</li></ul>"
                    "<p class=\"reco\">Verdict: an <b>unattractive</b> industry for a small player. Profit goes to whoever has density and scale "
                    "in each city. For Recadia it is attractive only where it leads (the smaller cities), not in the large ones.</p>"
                    "<h4>1.2 Strategy at birth and in 2026</h4><ul>"
                    "<li><b>At birth: focus.</b> A narrow scope (Valencia, then mid-sized cities where the globals were absent, independent "
                    "restaurants) with a differentiated service (onboarding in 48 hours, local account managers) at a lower commission (22%). "
                    "On Bowman's clock, a hybrid route inside a niche.</li>"
                    "<li><b>In 2026: stuck in the middle.</b> The scope is broad (34 cities, groceries) but Recadia is neither the cheapest "
                    "for restaurants (28% against 27% at Hungrix) nor the best service (34 minutes and 4.1 stars, the worst of the three). It "
                    "has no scale for cost leadership (10% of the large cities) and has lost its differentiation.</li></ul>"
                    "<p class=\"reco\">Recadia grew out of the niche that made it strong and is now caught between two global players on their "
                    "own ground.</p>"
                    "<h4>1.3 Entry barriers and how to strengthen them</h4><ul>"
                    "<li><b>Local network effects</b>: more restaurants attract more customers and vice versa. Real in the 20 smaller cities "
                    "(41% share, first mover), weak in the large ones (10%).</li>"
                    "<li><b>Relationships with independent restaurants</b>: 70% of partners, account managers who visit. Copyable, but slow.</li>"
                    "<li><b>Rider density</b>: the densest network in the smaller cities lowers delivery times.</li>"
                    "<li><b>Capital and regulation</b>: employing riders and complying with algorithm transparency raise the cost of entry for "
                    "everyone, a barrier that favours whoever adapts first.</li></ul>"
                    "<p>To strengthen them: defend density where Recadia leads (exclusive deals with local favourites, loyalty programme), "
                    "become the platform of independent restaurants (tools and data for them), and turn fair employment into a visible "
                    "difference before the directive forces everyone to do it.</p>"
                    "<p class=\"reco\">Recadia's barriers are local, not national: it should build where it already leads and stop fighting "
                    "for share where it does not.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL at founding and in 2027; SWOT",
             stem="Taking into account the environment in which Recadia operates: <b>2.1</b> Apply the PESTEL model and analyse Recadia's "
                  "environment at the moment of its founding (2017) and in 2027 (50%). <b>2.2</b> Elaborate a SWOT diagnosis of Recadia at "
                  "the current moment (50%).",
             answer="<h4>Structure</h4><p>A PESTEL table with the two moments side by side and what each change means for Recadia; then a "
                    "SWOT whose strengths and weaknesses are internal and whose opportunities and threats come from the PESTEL and the five "
                    "forces.</p>"
                    "<h4>2.1 PESTEL, 2017 against 2027</h4>" + T([
                        ["Political", "Gig economy tolerated; little public debate on platform work.",
                         "Governments and unions treat riders as a social issue; city councils restrict dark stores (Madrid, Barcelona).",
                         "Threat"],
                        ["Economic", "Cheap venture capital; investors pay for growth, not profit.",
                         "Capital is scarce and demands profit (break-even 2028); inflation makes customers compare fees.",
                         "Threat"],
                        ["Social", "Young urban customers discover delivery; riders are students on bicycles.",
                         "Delivery is a habit (€3,000m a year), but customers and restaurants care about how riders are treated; many riders "
                         "are recent migrants.",
                         "Opportunity and threat"],
                        ["Technological", "Apps and basic dispatch algorithms.",
                         "AI dispatch, order batching, e-bikes, data for restaurants and advertising; algorithms under legal scrutiny.",
                         "Opportunity"],
                        ["Ecological", "Little concern about urban logistics.",
                         "Low-emission zones, packaging rules, pressure for clean last-mile delivery.",
                         "Opportunity (bicycles and e-bikes)"],
                        ["Legal", "Riders self-employed; no specific rules.",
                         "Rider Law (2021), EU platform work directive applied from the end of 2026: presumption of employment and algorithm "
                         "transparency; inspection of €30.6m.",
                         "Major threat, and a barrier for whoever complies"],
                    ], ["Factor", "At founding (2017)", "In 2027", "For Recadia"]) +
                    "<p class=\"reco\">In 2017 the environment rewarded speed of growth with cheap riders and cheap money; in 2027 it rewards "
                    "compliance, efficiency and profit. The model that made Recadia grow is the one the environment now punishes.</p>"
                    "<h4>2.2 SWOT today</h4>" + T([
                        ["<b>Strengths</b>: leader in the 20 smaller cities (41%); relationships with independent restaurants (70% of partners); "
                         "own technology (140 engineers); 1,400 employed riders who deliver 2.3 orders an hour with fewer complaints and "
                         "accidents; €24m of cash.",
                         "<b>Weaknesses</b>: operating loss of €11.0m and a contribution of only €0.90 per order; 10% share in the large cities; "
                         "worst delivery time and rating of the three; most rider-hours from fleets; groceries that do not cover their dark "
                         "stores; six coordinators for 3,900 riders."],
                        ["<b>Opportunities</b>: the directive raises costs for everyone and rewards whoever complies first; independent "
                         "restaurants want an alternative to the global players; efficiency gains from batching and e-bikes; services and "
                         "data for restaurants.",
                         "<b>Threats</b>: €30.6m of regulatory exposure; strike in the Christmas peak; global rivals that can lose money for "
                         "years; dark store restrictions; restaurants leaving and demanding 22%; investors' deadline."],
                    ], ["Helpful", "Harmful"]) +
                    "<p class=\"reco\">Reading: the strength that matters (leadership and closeness in the smaller cities) meets the opportunity "
                    "of becoming the fair, local alternative; the danger is the weakness in unit economics meeting the regulatory bill and the "
                    "investors' deadline at the same time.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="BCG matrix and industry life cycle",
             stem="Recadia runs three businesses: restaurant delivery in the 14 large cities, restaurant delivery in the 20 smaller cities "
                  "and grocery delivery from dark stores. <b>3.1</b> Explain the purpose of the BCG growth/share matrix, what its axes "
                  "measure and how, and the characteristics of its four quadrants (25%). <b>3.2</b> Place each of Recadia's three businesses "
                  "in the matrix with the data of Exhibit 1 and say what the matrix recommends for each (45%). <b>3.3</b> Identify the stage "
                  "of the industry life cycle of restaurant delivery and of grocery delivery in Spain, and explain what it implies for the "
                  "way Recadia must compete (30%).",
             answer="<h4>Structure</h4><p>The theory of the matrix; the three businesses placed with their relative share computed; then "
                    "the life cycle of each market and what it means.</p>"
                    "<h4>3.1 The BCG matrix</h4><ul>"
                    "<li><b>Purpose</b>: a portfolio tool to decide where a company invests among its businesses, balancing those that "
                    "generate cash and those that consume it.</li>"
                    "<li><b>Axes</b>: vertical, <b>market growth rate</b> (yearly growth of the market, cut-off around 10%); horizontal, "
                    "<b>relative market share</b> (own share divided by the share of the largest competitor, cut-off at 1).</li>"
                    "<li><b>Quadrants</b>: <b>star</b> (high growth, high share: invest to keep the lead); <b>cash cow</b> (low growth, high "
                    "share: harvest cash with little investment); <b>question mark</b> (high growth, low share: invest selectively or leave); "
                    "<b>dog</b> (low growth, low share: hold for cash, refocus or divest).</li></ul>"
                    "<h4>3.2 Recadia's three businesses</h4>" + WORK(
                        STEP("Relative market share", "Recadia's share over the share of the largest competitor (Exhibit 1).",
                             f="relative share = own share ÷ largest competitor's share",
                             calc=["Large cities: 10 / 44 = 0.23", "Smaller cities: 41 / 22 = 1.86", "Groceries: 5 / 26 = 0.19"]),
                        STEP("Cash each business leaves", "Contribution in Exhibit 1; groceries also carry the dark stores.",
                             calc=["Groceries after dark stores: 1.06 − 6.50 = −5.44 €m",
                                   "Share of contribution, large: 6.05 / 9.00 = 67%"],
                             r="The large cities give two thirds of the contribution; groceries burn €5.4m.")) +
                    T([
                        ["Restaurants, large cities", "8%", "0.23", "Dog (close to the growth line)", "Do not fight a share war; defend a profitable niche"],
                        ["Restaurants, smaller cities", "5%", "1.86", "Cash cow", "Protect the lead, invest little, harvest cash"],
                        ["Groceries, dark stores", "21%", "0.19", "Question mark", "Invest only with a path to leadership, else shrink or exit"],
                    ], ["Business", "Growth", "Relative share", "Quadrant", "What the matrix recommends"], num=(1, 2)) +
                    "<ul><li><b>Large cities</b>: by the book a dog, yet it brings 67% of the contribution. The lesson is not to close it but "
                    "to stop paying for share against Velocce and to make each order profitable.</li>"
                    "<li><b>Smaller cities</b>: the cash cow, but a thin one (€1.89m), because almost all its riders come from fleets: its cash "
                    "depends on solving the rider model there cheaply.</li>"
                    "<li><b>Groceries</b>: a question mark with no realistic path to lead (5% against a supermarket chain at 26%) and with "
                    "dark stores restricted by the councils.</li></ul>"
                    "<p class=\"reco\">The portfolio is unbalanced: one thin cow funds a large dog and a question mark that burns €5.4m. "
                    "Harvest the cow, make the dog profitable, and shrink groceries to the dark stores that pay.</p>"
                    "<h4>3.3 Industry life cycle</h4><ul>"
                    "<li><b>Restaurant delivery: maturity.</b> Growth down from over 25% to 8% and 5%; a shake-out (Comilón left); "
                    "competition on price, fees and subscriptions; regulation and standard service. In maturity profit comes from efficiency "
                    "and loyal niches, not from growth.</li>"
                    "<li><b>Grocery delivery: growth, with an early shake-out.</b> 21% growth, but strong incumbents (supermarket chains) "
                    "enter with their own stores and the dark-store model meets regulation.</li></ul>"
                    "<p class=\"reco\">Recadia still behaves as if restaurant delivery were in growth (expansion, share, losses). In a mature "
                    "market it must compete on cost per order and on a focused position, which is consistent with the BCG reading.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="MIT CISR digital business models and lean startup",
             stem="Based on the digital business models seen in the course and Recadia's situation in 2026: <b>4.1</b> Explain the MIT "
                  "CISR framework and the four models it contemplates (25%). <b>4.2</b> Diagnose where Recadia's restaurant business and "
                  "its grocery business stand in the framework, and where option C would take the 20 smaller cities (40%). <b>4.3</b> Before "
                  "committing to option C in all 20 cities, how would you test it with the lean startup approach? Define the hypothesis, the "
                  "minimum viable product, the metrics and the decision rule (35%).",
             answer="<h4>Structure</h4><p>The grid and its four models; each Recadia business placed with evidence; then option C as an "
                    "experiment with numbers to decide.</p>"
                    "<h4>4.1 The MIT CISR framework</h4><p>Two dimensions. <b>Knowledge of the end customer</b>: partial or complete. "
                    "<b>Business design</b>: value chain (the firm controls its own chain of activities) or ecosystem (the firm coordinates a "
                    "network of partners that serve the customer). Four models:</p><ul>"
                    "<li><b>Supplier</b> (value chain, partial knowledge): sells through others; risk of competing only on cost.</li>"
                    "<li><b>Omnichannel</b> (value chain, complete knowledge): owns the customer relationship across channels and sells its own "
                    "products.</li>"
                    "<li><b>Modular producer</b> (ecosystem, partial knowledge): a plug-and-play service that fits many ecosystems.</li>"
                    "<li><b>Ecosystem driver</b> (ecosystem, complete knowledge): the destination for a customer need, curating third-party "
                    "offers and earning from the platform and its data.</li></ul>"
                    "<h4>4.2 Diagnosis</h4><ul>"
                    "<li><b>Restaurants: an ecosystem driver in the making.</b> Recadia owns the customer (the app, its data, ratings) and "
                    "curates the offer of 6,800 restaurants it does not own. But it runs delivery as its own value chain (riders, dispatch), "
                    "which is where its costs and legal risk sit. Against Velocce it is a weak driver: less data, no advertising business, "
                    "no virtual brands.</li>"
                    "<li><b>Groceries: omnichannel.</b> Recadia buys the products, holds stock in its dark stores and sells under its own app: "
                    "a value chain with complete customer knowledge, competing against supermarkets that do the same with more stores.</li>"
                    "<li><b>Option C in the smaller cities: a pure ecosystem driver.</b> Recadia keeps the customer and the curation, earns 12% "
                    "on a €24 bill, and leaves delivery to restaurants as partners. Less revenue per order, no delivery cost, no fleet risk.</li></ul>"
                    "<p class=\"reco\">Option C is not a retreat: it moves the smaller cities to the model where Recadia's real asset (its "
                    "customers and local relationships) earns most and its weakest activity (delivery with fleets) disappears.</p>"
                    "<h4>4.3 Testing option C with lean startup</h4><p>Lean startup replaces a big-bang launch with a build, measure, learn "
                    "loop: state the riskiest hypothesis, test it with a minimum viable product, measure with actionable metrics and then "
                    "persevere or pivot.</p>" + WORK(
                        STEP("What the test must prove", "Option C pays if marketplace orders keep enough volume (Exhibit 2): contribution "
                             "per order today and with option C.",
                             calc=["Today: 1.89 / 2.16 = 0.875 € per order",
                                   "Option C: 24 × 12% − 0.80 = 2.08 € per order",
                                   "Orders kept to match: 0.875 / 2.08 = 42%"],
                             r="Option C beats today's model as long as it keeps more than 42% of the orders; the plan assumes 70%.")) +
                    "<ul><li><b>Hypothesis</b>: in small cities restaurants will deliver with their own staff and customers will keep "
                    "ordering, so that at least 70% of orders stay and complaints do not rise.</li>"
                    "<li><b>MVP</b>: three of the 20 cities for three months (for example one where Recadia is very strong, one average, one "
                    "weak), with a delivery-by-restaurant badge, a simple tracking screen and a guide for restaurants.</li>"
                    "<li><b>Metrics</b>: orders kept against the same months of 2026; restaurants that accept to deliver; delivery time and "
                    "complaints per 1,000 orders; customers lost to Hungrix.</li>"
                    "<li><b>Decision rule</b>: above 70% of orders kept and complaints at today's level, roll out to the 20 cities; between 42% "
                    "and 70%, roll out with a pool of shared employed riders for restaurants without staff (a pivot); below 42%, stop.</li></ul>"
                    "<p class=\"reco\">Test in three cities while the inspection runs: it costs little, answers the riskiest question with data "
                    "and gives the board a rule, not an opinion.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Vertical integration: employ, subcontract or leave delivery to restaurants",
             stem="Taking into account how Recadia organises the delivery of its orders: <b>5.1</b> Explain the vertical integration model "
                  "and the transaction cost logic behind the choice between doing an activity inside, buying it in the market or intermediate "
                  "forms, and place options A, B and C on it (40%). <b>5.2</b> Identify arguments for and against integrating the delivery "
                  "activity by employing all riders (35%). <b>5.3</b> Recommend the degree of integration for each type of city and business "
                  "(25%).",
             answer="<h4>Structure</h4><p>The model and the transaction cost test; the three options placed on it; a for and against table; "
                    "a recommendation by city and business.</p>"
                    "<h4>5.1 The model and the three options</h4><p>Vertical integration means taking over successive stages of the value "
                    "system, backward towards inputs or forward towards the customer; it can be full, partial (taper integration: make part, "
                    "buy part) or a quasi-integration (long-term contracts, control without ownership). The transaction cost logic: integrate "
                    "when using the market is more costly than running the activity inside, which happens when assets are specific, "
                    "uncertainty is high and the exchange is frequent.</p><ul>"
                    "<li><b>Option A: full backward integration</b> of delivery: Recadia employs all the riders.</li>"
                    "<li><b>Option B: taper integration</b>: 36% of riders inside, 64% bought from fleets, with the fleets under Recadia's "
                    "jacket and algorithm, a quasi-integration that the inspectorate reads as illegal supply of workers.</li>"
                    "<li><b>Option C: integration where delivery is core, de-integration elsewhere</b>: employed riders in the large cities and "
                    "groceries; in the smaller cities delivery leaves Recadia's chain and passes to the restaurants.</li></ul>"
                    "<p>Applying the test to delivery: <b>frequency</b> is maximal (10 million orders a year); <b>specificity</b> is real "
                    "(riders trained in Recadia's app, its standards and its brand: the customer sees Recadia's jacket); <b>uncertainty</b> "
                    "is high, and the market option has become legally unsafe. The test points to integration where delivery is part of the "
                    "promise.</p>"
                    "<h4>5.2 For and against employing all riders</h4>" + T([
                        ["Removes the illegal-supply risk and the contributions that accrue every year (about €5m)",
                         "Higher cost per hour (€15.80 against €13.20) and idle hours in quiet periods"],
                        ["Control of quality: employees are late on 6% of orders against 13%, with 3.1 complaints per 1,000 against 7.4",
                         "Less flexibility for peaks (Friday nights, rain)"],
                        ["Employees deliver 2.3 orders an hour against 1.9, so the cost per order is similar",
                         "€4.0m of one-off cost and the recruitment the fleets pay today"],
                        ["Safety (4.0 accidents per 100 against 9.5) and a purpose that becomes credible",
                         "Conflict with fleets (90% dependent, threat to sue) and with self-employed riders who want freedom"],
                        ["A barrier for rivals who have not yet adapted to the directive",
                         "In the smaller cities, with low density, a fixed hourly cost weighs more"],
                    ], ["For", "Against"]) +
                    "<h4>5.3 Recommendation</h4><ul>"
                    "<li><b>Large cities and groceries: integrate.</b> High frequency and density, delivery is part of the promise and of the "
                    "rating gap against Velocce. Cover peaks with part-time and flexible-hour contracts, not fleets.</li>"
                    "<li><b>Smaller cities: de-integrate</b> (option C) after the test of question 4: restaurants deliver, Recadia keeps the "
                    "customer. Where restaurants cannot, a small pool of shared employed riders.</li>"
                    "<li><b>Fleets: end the quasi-integration</b> in six months; offer the best fleet owners jobs as zone managers.</li></ul>"
                    "<p class=\"reco\">Integrate the activity where it creates the difference and the risk; let the market (the restaurants) "
                    "do it where Recadia's asset is the customer, not the delivery.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Options A, B and C in numbers: unit economics and break-even",
             stem="Using Exhibits 1 and 2: <b>6.1</b> Compute Recadia's contribution per order in 2026 and the number of orders it would "
                  "need to break even with today's unit economics; comment on the investors' condition (30%). <b>6.2</b> Compute the annual "
                  "effect on the operating result of options A, B and C, with converted riders delivering 2.3 or 1.9 orders an hour, and set "
                  "it against the regulatory exposure (50%). <b>6.3</b> Conclude which option the numbers favour and which assumption decides "
                  "the result (20%).",
             answer="<h4>Structure</h4><p>Unit economics and break-even first; then the cost per order of each workforce and the three "
                    "options, each with its yearly effect and its one-off cost; then the verdict.</p>"
                    "<h4>6.1 Unit economics and break-even</h4>" + WORK(
                        STEP("Contribution per order", "Total contribution over total orders (Exhibit 1).",
                             f="contribution per order = contribution ÷ orders",
                             calc=["9.00 / 9.96 = 0.90 € per order"]),
                        STEP("Break-even with today's economics", "Orders that pay €20.0m of fixed costs.",
                             f="break-even orders = fixed costs ÷ contribution per order",
                             calc=["20.0 / 0.904 = 22.1 million orders", "Against today: 22.1 / 9.96 = 2.2 times"],
                             r="Recadia would need 2.2 times its orders in a market that grows 5 to 8%: volume cannot do it.")) +
                    "<p class=\"reco\">The investors' condition can only be met by roughly doubling the contribution per order (to about "
                    "€1.80 at 11 million orders) and cutting fixed costs: the rider model is the main lever on the first.</p>"
                    "<h4>6.2 The three options</h4>" + WORK(
                        STEP("Delivery cost per order of each workforce", "Cost per rider-hour over orders per rider-hour (Exhibit 2).",
                             calc=["Employed: 15.80 / 2.3 = 6.87 €", "Fleet: 13.20 / 1.9 = 6.95 €"],
                             r="Employees cost 20% more per hour but slightly less per order."),
                        STEP("Option A at 2.3 orders an hour", "All 5.70m fleet orders delivered by employees; Recadia also takes "
                             "over recruitment (2,500 riders, 4.5% a month).",
                             calc=["Saving: 5.70 × (6.95 − 6.87) = 0.46 €m",
                                   "Hires: 2,500 × 4.5% × 12 = 1,350 a year",
                                   "Recruitment: 1,350 × 420 = 567,000 €",
                                   "Net: 0.57 − 0.46 = 0.11 €m a year more"],
                             r="Roughly neutral, plus €4.0m once."),
                        STEP("Option A at 1.9 orders an hour", "Same 3.00m hours, paid at the employee rate.",
                             calc=["Extra hours cost: 3.00 × (15.80 − 13.20) = 7.80 €m",
                                   "With recruitment: 7.80 + 0.57 = 8.37 €m a year"]),
                        STEP("Option C, smaller cities", "Marketplace: orders fall 30%, 12% of €24, €0.80 of other costs.",
                             calc=["Orders: 2.16 × 0.70 = 1.512 million",
                                   "Contribution: 1.512 × (24 × 12% − 0.80) = 3.14 €m",
                                   "Against today: 3.14 − 1.89 = 1.25 €m better"]),
                        STEP("Option C, large cities and groceries", "3.60m fleet orders converted; 1,580 riders to recruit.",
                             calc=["At 2.3: 3.60 × (6.95 − 6.87) = 0.29 €m saved",
                                   "Recruitment: 1,580 × 4.5% × 12 × 420 = 358,344 €",
                                   "At 1.9: 3.60 / 1.9 × (15.80 − 13.20) = 4.93 €m more"]),
                        STEP("Option C in total", "Both parts together, per year.",
                             calc=["At 2.3: 1.25 + 0.29 − 0.36 = 1.18 €m better",
                                   "At 1.9: 1.25 − 4.93 − 0.36 = −4.04 €m"],
                             r="At 2.3 orders an hour option C improves the result by €1.2m a year, plus €2.5m once."),
                        STEP("Option B and the regulatory bill", "The fine and contributions for four years, plus audits.",
                             calc=["Exposure: 9.6 + 21.0 = 30.6 €m",
                                   "Accruing per year: 21.0 / 4 = 5.25 €m",
                                   "Yearly cost of B: 5.25 + 0.6 = 5.85 €m"],
                             r="B looks free but carries about €5.9m a year of risk and leaves €30.6m on the table.")) +
                    "<h4>6.3 Verdict</h4><ul>"
                    "<li><b>Option B</b> is the most expensive once the accruing liability is counted, and it does not stop the strike.</li>"
                    "<li><b>Option A</b> is close to neutral at 2.3 orders an hour and costs €8.4m a year at 1.9.</li>"
                    "<li><b>Option C</b> is the best at 2.3 (+€1.2m a year) and limits the downside at 1.9 (−€4.0m against −€8.4m), because "
                    "it converts fewer riders and earns more in the smaller cities.</li>"
                    "<li>The €30.6m for 2022 to 2025 remains under every option: it must be negotiated, not avoided.</li></ul>"
                    "<p class=\"reco\">The numbers favour C, and one assumption decides everything: <b>orders per rider-hour</b>. Every 0.1 "
                    "orders an hour less on the converted riders costs about €1.1m a year in option C and €1.8m in option A; the plan must be "
                    "built around reaching 2.3 and then more.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="HR cycle, performance appraisal and stakeholders",
             stem="Taking into account the people who make Recadia's service possible: <b>7.1</b> Identify Recadia's main stakeholders, "
                  "classify them with Mitchell's model (power, legitimacy, urgency) and say which are definitive today (30%). <b>7.2</b> Apply "
                  "the HR cycle, from hire to retire, to Recadia's riders, comparing employed and fleet riders with the evidence of Exhibit 2 "
                  "(40%). <b>7.3</b> Evaluate the excellence score as a performance appraisal system and propose an alternative appraisal and "
                  "pay scheme consistent with Recadia's purpose (30%).",
             answer="<h4>Structure</h4><p>Mitchell's attributes and a classification with evidence; one line per stage of the HR cycle "
                    "with the case's numbers; a critique of the score and a proposal.</p>"
                    "<h4>7.1 Stakeholders with Mitchell's model</h4><p>Power to impose its will, legitimacy of its claim, urgency of its claim. "
                    "With all three a stakeholder is <b>definitive</b>; power and legitimacy make it dominant; legitimacy and urgency, "
                    "dependent; power and urgency, dangerous.</p>" + T([
                        ["Labour inspectorate and courts", "Yes (€30.6m)", "Yes (the law)", "Yes (proposed fine)", "Definitive"],
                        ["Union", "Yes (Christmas strike)", "Yes (right to the algorithm)", "Yes (asked three times)", "Definitive"],
                        ["Investors (55%)", "Yes (board, funding)", "Yes", "Yes (break-even 2028)", "Definitive"],
                        ["Restaurants", "Yes (can leave, 81% multi-homing)", "Yes", "Medium", "Dominant"],
                        ["Riders, individually", "Low", "Yes", "Yes (9.5 accidents per 100)", "Dependent"],
                        ["Fleet companies", "Low (can sue)", "Weak", "Yes (90% of revenue)", "Dependent, close to dangerous"],
                        ["Customers and city councils", "Yes", "Yes", "Low to medium", "Dominant"],
                    ], ["Stakeholder", "Power", "Legitimacy", "Urgency", "Type"]) +
                    "<p class=\"reco\">Three definitive stakeholders must be managed before 20 December: an agreement with the union to stop "
                    "the strike, talks with the inspectorate, and numbers for the investors.</p>"
                    "<h4>7.2 The HR cycle</h4>" + WORK(
                        STEP("Fleet share of capacity", "Rider-hours of each workforce (Exhibit 2).",
                             calc=["3.00 / (1.85 + 3.00) = 62%"]),
                        STEP("Replacement hires a year", "Riders × monthly turnover × 12.",
                             calc=["Employed: 1,400 × 4.5% × 12 = 756 hires",
                                   "Fleets: 2,500 × 11.8% × 12 = 3,540 hires",
                                   "Fleet workforce replaced: 3,540 / 2,500 = 1.4 times"]),
                        STEP("Supervision and accidents", "Riders per coordinator; accidents a year by group.",
                             calc=["3,900 / 6 = 650 riders per coordinator",
                                   "Employed: 1,400 × 4.0 / 100 = 56 accidents",
                                   "Fleets: 2,500 × 9.5 / 100 = 237.5 accidents"])) +
                    "<ul><li><b>Planning</b>: no workforce plan by city and hour; fleets used as a buffer (62% of hours).</li>"
                    "<li><b>Recruitment</b>: online at €420 for employees; word of mouth and riders without permits in the fleets; the fleet "
                    "workforce is replaced 1.4 times a year.</li>"
                    "<li><b>Induction and training</b>: 12 hours against 2, and it shows in lateness (6% against 13%), complaints (3.1 against "
                    "7.4) and about 238 fleet accidents a year against 56.</li>"
                    "<li><b>Appraisal</b>: nobody appraises; the algorithm ranks; one coordinator per 650 riders.</li>"
                    "<li><b>Compensation</b>: employees have a wage and a variable per order; fleet pay is unknown.</li>"
                    "<li><b>Development and retention</b>: no career path, no recognition.</li>"
                    "<li><b>Labour relations and exit</b>: the union's legal request ignored three times; exits not managed.</li></ul>"
                    "<p class=\"reco\">Recadia runs two workforces with one jacket. Whatever option it chooses, the HR cycle must be one for "
                    "every rider who wears it.</p>"
                    "<h4>7.3 The excellence score and an alternative</h4><p>The score is a <b>ranking</b> built on what is easy to count "
                    "(acceptance 40%, speed 40%, rating 20%) with a direct pay effect (shifts with tips). It measures the wrong behaviour: it "
                    "rewards speed over safety, punishes illness and rain, sets riders against each other and is opaque, against the law. It "
                    "contradicts the purpose's word “fairly”.</p><ul>"
                    "<li><b>Appraisal</b>: a behaviourally anchored rating scale on safe riding, punctuality, food handling and customer "
                    "care, plus indicators adjusted by zone and weather; monthly feedback from team captains (one per 40 riders, also a "
                    "career step); the formula shared with workers' representatives.</li>"
                    "<li><b>Pay</b>: the collective agreement wage, a variable per order above a threshold, a quarterly safety and quality "
                    "bonus, and shift choice by seniority and appraisal, not by speed.</li></ul>"
                    "<p class=\"reco\">Replace the ranking with a transparent appraisal that rewards safe, reliable delivery: it is what the "
                    "law, the union and Recadia's own purpose ask for.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2029",
             stem="Based on the situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> You are "
                  "Pablo Ferrándiz. What is your strategic recommendation to the board of 20 December 2026? Make a qualitative and "
                  "quantitative proposal for the 2027–2029 plan, including the rider model and the path to operating break-even in 2028 "
                  "(80%). <b>8.2</b> Identify the three main risks of your plan and the indicators the board should follow every quarter, "
                  "with their targets (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence; the diagnosis behind it; the plan on four axes; the numbers to "
                    "2028 with their assumptions; then risks and a scorecard.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Refocus Recadia as the <b>fair, local platform of independent restaurants</b>: "
                    "employed riders where delivery is the promise (large cities and groceries), a marketplace in the smaller cities after a "
                    "test, a smaller grocery business, and every decision measured by cost per order to reach break-even in 2028.</p>"
                    "<p><b>Diagnosis</b>: an unattractive, mature industry dominated by two global players; Recadia stuck in the middle; a "
                    "portfolio with a thin cash cow, a dog and a question mark that burns €5.4m; a rider model that is illegal, costly in "
                    "quality and contrary to its purpose.</p><ol>"
                    "<li><b>Positioning</b>: focused differentiation. In the large cities, compete for independent restaurants and quality "
                    "(delivery time and rating), not for share; in the smaller cities, defend the lead.</li>"
                    "<li><b>Riders</b>: option C, phased. Hire the 1,580 fleet riders of the large cities and groceries city by city in 2027; "
                    "test the marketplace in three smaller cities (question 4) before rolling it out; no new fleet contracts.</li>"
                    "<li><b>Portfolio</b>: groceries reduced to the 28 dark stores that cover their costs (12 closed); harvest the smaller "
                    "cities.</li>"
                    "<li><b>People and stakeholders</b>: an agreement with the union before the strike (hiring calendar, algorithm committee, "
                    "end of the ranking in March); negotiate the €30.6m with the inspectorate; six months of transition for the fleets; "
                    "marketing and data tools for restaurants that sign exclusive deals, keeping the commission at 28%.</li></ol>"
                    "<h4>The numbers to 2028</h4><p>Assumptions: large-city orders grow 6% a year; employed riders reach 2.5 orders an hour "
                    "with batching and e-bikes; the delivery fee rises €0.40; groceries keep 1.20m orders; option C in all smaller cities from "
                    "2028; €1.0m a year more for captains and HR.</p>" + WORK(
                        STEP("Large cities", "Orders and contribution per order in 2028.",
                             calc=["Orders: 6.60 × 1.06 × 1.06 = 7.42 million",
                                   "Delivery per order: 15.80 / 2.5 = 6.32 €",
                                   "Per order: 24 × 28% + 2.60 − 6.32 − 1.10 = 1.90 €",
                                   "Contribution: 7.42 × 1.90 = 14.10 €m"]),
                        STEP("Groceries and smaller cities", "Same delivery cost; marketplace as in question 6.",
                             calc=["Groceries: 1.20 × (8.90 + 0.40 − 6.32 − 1.10) = 2.26 €m",
                                   "Smaller cities: 3.14 €m"]),
                        STEP("Fixed costs and result", "Twelve dark stores closed, more spent on people.",
                             calc=["Dark stores saved: 6.50 × 12 / 40 = 1.95 €m",
                                   "Fixed costs: 20.00 − 1.95 + 1.00 = 19.05 €m",
                                   "Result: 14.10 + 2.26 + 3.14 − 19.05 = 0.45 €m"],
                             r="Operating break-even in 2028 with a margin of €0.45m: reachable but tight.")) +
                    "<p>One-off costs (€2.5m of transition, and whatever is agreed on the €30.6m) are paid from the €24m of cash. Sensitivity: "
                    "at 2.4 orders an hour the delivery cost rises by €0.26 per order on 8.62m orders, about €2.3m, and the plan ends at a "
                    "loss of about €1.8m. Productivity is the plan's spine.</p>"
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>Productivity does not reach 2.5</b>: stop the conversion in new cities until it does.</li>"
                    "<li><b>The marketplace loses more than 30% of orders</b>: keep a pool of shared riders (decision rule of question 4).</li>"
                    "<li><b>The fee rise costs customers, or restaurants leave</b>: review the price every quarter against the rating and "
                    "the orders per customer.</li></ul>" + T([
                        ["Financial", "Contribution per order", "€0.90 to €1.90 by 2028; operating break-even in 2028"],
                        ["Customers", "App rating and delivery time", "4.1 to 4.4; 34 to 30 minutes"],
                        ["Processes", "Orders per rider-hour; late deliveries", "2.3 to 2.5; under 6%"],
                        ["Learning and people", "Monthly turnover; accidents per 100 riders", "Under 4.5%; under 4.0"],
                    ], ["Perspective", "Indicator", "Target"]) +
                    "<p class=\"reco\">Five numbers on one page every quarter: if contribution per order and productivity are on track, the "
                    "purpose and the break-even are the same plan.</p>"),
    ],
)

CASES = [N08]
