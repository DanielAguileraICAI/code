"""Brío Fitness (qz-n05): a new exam case written for this page in the format of the Termoibérica class case, with eight questions
in the format of last year's final exam (Veritas). Fictitious company, people and figures."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


BRIO = dict(
    id="qz-n05", kind="new", order=5,
    title="Brío Fitness: the price war",
    toc="Brío Fitness",
    top=[6, 5, 3, 4, 7, 8],
    meta="Competitive strategy and profitability in a price war, the whole course, 10 points, about 3 hours",
    card=dict(sector="Gyms", type="Competitive strategy and profitability",
              brief="A fund-owned low-cost gym chain grew to 64 gyms, but the leader's price cut and rising rents and energy have wiped "
                    "out its profit and put its bank covenant at risk.",
              ask="Should Brío match the price cut, trade up with Brío Plus or cut costs, and what plan should it follow for 2027–2029?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Brío Fitness case, fictitious teaching case",
             title="Brío Fitness: the price war", sub="Case on competitive strategy and profitability"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Brío Fitness: gyms without frills</h4>",
        "<p>Brío Fitness S.L. runs a chain of low-cost gyms from a small head office in Valencia. Its founders, Andrés Vidal and Sonia Llorca, "
        "met as managers of a Spanish hotel chain, where they learned to fill rooms, keep staff lean and run a building that never closes. In March 2016 they opened the first Brío in a former furniture shop in the Russafa district of Valencia, with €400,000 of savings, a family loan and a "
        "lease for the machines. Ten years later, in 2026, Brío had 64 gyms in fourteen Spanish cities, 205,000 members, revenue of €56.5 million "
        "and about 450 employees, a third of them part-time. All fees in this case are given net of VAT.</p>",
        "<p>The model was simple from the first day. A Brío gym has about 1,700 m² of machines and free weights, with no pool, no spa and no "
        "group classes. It is open from 6:00 to midnight every day of the year. Members sign up and pay in an app, enter with a QR code at a "
        "turnstile and can leave at any moment: there is no long-term contract and no joining fee. Two or three people work per shift, mainly to "
        "keep the floor clean and safe. The headline fee was €19.90 a month in 2016 and has been €23.00 since 2023. Vidal liked to say that Brío "
        "sold “a hotel room for the body: clean, safe and always open, with nothing you do not use”.</p>",
        "<p>What made Brío different from other low-cost chains was where it opened. Instead of large boxes on the edge of town, Sonia Llorca "
        "looked for city-centre ground floors, old cinemas and closed supermarkets within walking distance of where people live and work. "
        "Premises are small and dearer per square metre, but members can train before work, at lunchtime or on the way home. In the 2026 member "
        "survey, 62% said they chose Brío for its location, 48% for its price and 35% for its opening hours; 58% walk to the gym.</p>",
        "<p>Growth was fast. Brío had 12 gyms in 2019, 30 "
        "in 2022 and 48 in 2024. In 2023 the private-equity fund Montecalma Partners bought 55% of the company; the founders kept 45%. The "
        "business plan approved by the board in 2024 aimed at 70 gyms in 2026 and 100 in 2028, financed with bank debt, and the fund expects to "
        "sell its stake in 2029. The loan carries a covenant: net debt must stay below <b>4.0 times EBITDA</b>. If Brío breaches it, the banks "
        "can demand early repayment or impose their own conditions, such as a stop to new openings.</p>",
        "<p>The head office is small: finance, marketing, an expansion team of eight that finds and fits out premises, and an IT team of four that maintains the app. Each gym manager's bonus depends on new sign-ups. The board has Vidal as chief executive, two partners of the fund and one independent director; Llorca is operations director.</p>",
        "<h4>2. A market that has filled up</h4>",
        "<p>For a decade low-cost gyms were the engine of Spanish fitness (Exhibit 2). Between 2019 and 2026 the number of gym members in Spain "
        "rose from 5.4 to 6.4 million, and the share of them training in low-cost gyms rose from 22% to 38%. In 2025 and 2026, however, the engine slowed: new low-cost gyms opened much faster than "
        "new members arrived, and the number of members per gym began to fall.</p>",
        "<p><b>Ritmo24.</b> The largest chain belongs to a European group with 1,100 gyms in six countries and buys its machines, software and "
        "energy for the whole group. In Spain it has 230 gyms of about 2,500 m² in retail parks with free parking. In September 2026 Ritmo24 cut its headline fee from €20.50 to €16.50 a month and promised that price "
        "for life to everyone who joined before March 2027. Forty of Brío's 64 gyms are less than two kilometres from a Ritmo24.</p>",
        "<p><b>Nexo Gym.</b> A family-owned chain with 95 gyms, some with a few classes. It followed Ritmo24 to €16.50 only in Valencia and Zaragoza, where it competes head to head with Brío, and kept €21.00 elsewhere.</p>",
        "<p><b>Boutique studios and other substitutes.</b> At the other end, about 600 boutique studios of cycling, HIIT, boxing or yoga charge "
        "€65 to €100 a month for classes in small groups and a community. Municipal sports centres "
        "offer a pool and classes for €25 to €35 a month. Fitness apps with video classes cost about €10 a month, and running and outdoor training "
        "groups are free.</p>",
        "<p><b>PaseFit.</b> Since 2023 a corporate wellness platform, PaseFit, sells companies a single monthly pass that their employees can use "
        "in 2,000 gyms and studios in Spain. In 2026 about 18,000 Brío members, 9% of the total, came through PaseFit. PaseFit pays Brío €9.00 per active user per month and keeps the relationship with the user: the employee books through the PaseFit "
        "app and Brío does not know who they are. In November PaseFit asked all its partner gyms for a 10% cut in its rate for 2027.</p>",
        "<p><b>Costs.</b> Costs rose at the same time. Brío's energy bill per gym went from €90,000 to €115,000 a year, because its city-centre "
        "buildings are old, badly insulated and open eighteen hours a day. A new regulation on the energy efficiency of buildings will require "
        "non-residential premises to reach at least an E rating by 2030; most Brío premises are rated F or G. Rents in city centres rose at "
        "each renewal, and the gyms opened in 2025 and 2026 came with rents of about €240,000 a year, against €190,000 for the older gyms. Three "
        "rises of the minimum wage pushed up the cost of staff.</p>",
        T([
            ["Gyms in Spain", "64", "230", "95", "about 600"],
            ["Headline fee (€ a month)", "23.00", "16.50 (20.50 until August 2026)", "21.00 (16.50 in two cities)", "65 to 100"],
            ["Typical location", "City-centre ground floors", "Retail parks with parking", "Mixed", "City centre"],
            ["Size (m²)", "1,700", "2,500", "1,800", "250"],
            ["Members per gym", "3,200", "4,100", "2,900", "350"],
            ["Fixed costs per gym, depreciation included (€k a year)", "685", "690", "640", "n/a"],
            ["Variable cost per member per month (€)", "2.50", "2.10", "2.40", "n/a"],
            ["Group classes", "No", "No", "Some", "The core of the offer"],
            ["Owner", "Fund 55%, founders 45%", "European group", "Family", "Independent owners"],
        ], ["2026", "Brío", "Ritmo24", "Nexo Gym", "Boutique studios"]),
        "<h4>3. 2026: growth without profit</h4>",
        "<p>Brío opened 16 gyms in 2025 and 2026 but missed its plan: it ended 2026 with 64 gyms instead of 70, because six of the premises it "
        "had negotiated fell through. Revenue grew by 23% in two years, to €56.5 million, but operating profit almost disappeared, from €8.3 "
        "million in 2024 to €1.0 million in 2026 (Exhibit 1). The board had expected €16.5 million.</p>",
        "<p><b>Members.</b> To fill the new gyms, marketing ran promotions almost all year (first month free, three months at half price). The average fee actually paid fell from €22.00 to €21.50, also because of the PaseFit users. Members per gym fell from "
        "3,400 to 3,200 and monthly churn rose from 3.5% to 4.5%, which means that about half of the members who join leave within a year. "
        "Between 18:00 and 21:00 the gyms are full: 31% of the members who left in 2026 gave “it is always full at peak time” as the main "
        "reason, ahead of price (24%).</p>",
        "<p><b>The new gyms.</b> Of the 16 gyms opened in 2025 and 2026, five still had fewer than 2,500 members at the end of 2026. A new gym "
        "costs €1.2 million to fit out and equip and takes about eighteen months to reach its normal number of members. The expansion team "
        "chose premises by footfall and availability; nobody compared the rent of a new gym with the members it could hold.</p>",
        "<p><b>People.</b> Staff turnover reached 38% in 2026. Gym managers are paid on sign-ups, not on members kept. Nobody on the floor is trained to advise members on their training, and the member survey shows that those who "
        "never talk to anyone in the gym leave twice as fast as those who do.</p>",
        "<p><b>The app.</b> Every member enters through the app, so Brío knows who trains, when, how often and in which gym. The data is used to "
        "bill and to open the turnstile. The IT team has proposed using it to warn of members at risk of leaving and to spread visits away "
        "from peak hours, but the project has waited a year for a budget.</p>",
        "<p><b>The covenant.</b> Net debt reached €33 million at the end of 2026, 3.8 times EBITDA. The chief financial officer, Lucía "
        "Ferrándiz, has warned the board that “one bad quarter and the bank sets the rules, not us”.</p>",
        "<p><b>The Brío Plus pilot.</b> In June 2026 Sonia Llorca launched a pilot in four gyms (two in Valencia, one in Alicante and one in "
        "Castellón), chosen because they had a spare room. Brío Plus is a second tier at €10 more a month that adds group classes with an "
        "instructor, a recovery zone and a monthly guest pass. By December, 18% of the members of those gyms had upgraded, the four gyms had "
        "gained 120 members each compared with similar Brío gyms, and monthly churn among Plus members was 2.5%. Each gym needs €60,000 a year "
        "of instructors and a refit of €80,000. Of the 64 gyms, 40 have a room that could host the classes.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board meets on 14 January 2027, and the banks have asked for a new business plan by the end of February. The management team "
        "has prepared three options (Exhibit 2):</p>",
        "<p><b>A. Respond on price.</b> Lower the headline fee from €23.00 to €19.50 and reduce promotions, which cuts the average fee by €2.00, "
        "from €21.50 to €19.50. Marketing estimates that, if Brío does not respond, the 40 gyms near a Ritmo24 will lose 6% of their members.</p>",
        "<p><b>B. Brío Plus.</b> Roll out the second tier to the 40 gyms that have a room for classes, keeping the basic fee at €23.00.</p>",
        "<p><b>C. Brío Lean.</b> Fit every gym with an energy retrofit and self-service reception kiosks, and open only 6 gyms a year instead of 20, all in retail parks with lower rents.</p>",
        "<p>The board is divided. Íñigo Salcedo, the fund's partner, wants to keep opening twenty gyms a year: “in low cost, scale is the only "
        "defence; if we stop, Ritmo24 takes our cities”. Lucía Ferrándiz answers that the covenant does not allow it. Sonia Llorca rejects the "
        "price cut: “we will never be cheaper than Ritmo24, so let's stop pretending; our members come because we are next to their home”. "
        "The independent director has asked for a plan that the board can follow quarter by quarter. Andrés Vidal must present:</p>",
        "<ol><li>A diagnosis of why Brío's profit has collapsed while its revenue grew, and of what is left of its competitive advantage.</li>"
        "<li>How Brío will compete from now on: whether it answers Ritmo24 on price, trades up with Brío Plus, cuts costs with Brío Lean or "
        "combines them, and what it does about PaseFit.</li>"
        "<li>A plan for 2027 to 2029 with numbers: openings, investment, EBITDA and the covenant ratio each year.</li>"
        "<li>The indicators with which the board will know, every quarter, whether the plan is working.</li></ol>",
        "<p>Vidal knows that the fund wants growth and the bank wants safety, and that the 2024 plan of 100 gyms in 2028 is no longer "
        "possible. What he has to decide is what kind of company Brío must be when the fund sells its stake.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Brío Fitness: the average gym and the group", html=T([
            ["Gyms (average open in the year)", "48", "70", "64"],
            ["Members per gym (average)", "3,400", "3,500", "3,200"],
            ["Average fee per member per month, after promotions (€)", "22.00", "22.50", "21.50"],
            ["Other revenue per member per month: personal training, drinks (€)", "1.50", "1.80", "1.50"],
            ["Variable cost per member per month: payment fees, insurance, app (€)", "2.00", "2.00", "2.50"],
            ["Rent per gym (€k a year)", "180", "190", "205"],
            ["Staff per gym (€k a year)", "160", "165", "170"],
            ["Energy per gym (€k a year)", "90", "85", "115"],
            ["Maintenance and other per gym (€k a year)", "70", "70", "75"],
            ["Depreciation of equipment and refit per gym (€k a year)", "120", "120", "120"],
            ["Central costs (€m a year)", "4.0", "5.0", "5.5"],
            ["Monthly churn of members", "3.5%", "3.5%", "4.5%"],
            ["Net debt at year end (€m)", "18", "30", "33"],
        ], ["", "2024 actual", "2026 plan", "2026 actual"], num=(1, 2, 3)) +
            "<p>EBIT per gym = members × (fee + other revenue − variable cost) × 12 − fixed costs (rent, staff, energy, maintenance, "
            "depreciation). Group EBIT = gyms × EBIT per gym − central costs. EBITDA = EBIT + depreciation. Covenant: net debt below 4.0 × "
            "EBITDA. A gym holds at most about 4,000 members before peak hours become too crowded. Cash left each year after interest, taxes "
            "and replacement of worn equipment, before any new investment: about €3m at the 2026 level of EBITDA; each extra euro of EBITDA "
            "adds about 70 cents.</p>"),
        dict(title="Exhibit 2. The Spanish market and the three options", html=T([
            ["Gym members in Spain (million)", "5.4", "5.6", "6.2", "6.4"],
            ["Share of members in low-cost gyms", "22%", "30%", "36%", "38%"],
            ["Low-cost gyms in Spain", "420", "640", "820", "960"],
            ["Average headline fee of low-cost gyms (€ a month)", "19.00", "19.80", "20.60", "18.90"],
        ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) + T([
            ["A. Respond on price", "Average fee €2.00 lower in all 64 gyms", "None",
             "Avoids losing 6% of members in the 40 gyms near a Ritmo24"],
            ["B. Brío Plus", "Tier at €10 more a month in 40 gyms; €60k of instructors per gym a year", "€80k refit per gym",
             "Pilot: 18% of members upgrade, 120 more members per gym, Plus churn 2.5% a month"],
            ["C. Brío Lean: retrofit", "Solar, heat pumps, LED in every gym", "€150k per gym", "Saves €45k of energy per gym a year"],
            ["C. Brío Lean: kiosks", "Self-service reception", "€20k per gym", "Saves €30k of staff per gym a year"],
            ["C. Brío Lean: openings", "6 gyms a year in retail parks instead of 20", "€1.2m per gym",
             "From year 2: 3,600 members, fixed costs €550k a year including €120k depreciation"],
        ], ["Option", "What changes", "Investment", "Expected effect"])),
        dict(title="Exhibit 3. Voices of the organisation (interviews by the CEO, December 2026)", html=T([
            ["Lucía Ferrándiz, chief financial officer", "We are at 3.8 times EBITDA. Twenty openings a year means €24 million of investment "
             "that the bank will not lend us."],
            ["Manager of a pilot gym in Valencia", "Brío Plus brought back people who had left for a cycling studio. The classes are full at "
             "seven in the evening, and those members talk to us."],
            ["Member who left in October", "It is close and it is cheap, but at seven in the evening you queue for every machine. For three "
             "euros more I can go to the big one by the shopping centre."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Brío Fitness operates, in 2027: <b>1.1</b> To evaluate the "
                  "competitive situation of the low-cost gym sector in Spain, identify the most suitable model learned in the course, explain it "
                  "and apply it, concluding on the attractiveness of the sector for a company like Brío (40%). <b>1.2</b> Identify the "
                  "competitive strategy that Brío followed when it was founded and support it with evidence from the case (25%). <b>1.3</b> "
                  "Define which entry barriers protect Brío's business and whether they hold against Ritmo24's price cut (35%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 40/25/35: Porter's five forces with numbers from Exhibit 2 and a verdict on "
                    "attractiveness; the generic strategy at birth with evidence; the barriers and whether they still protect Brío.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the profit an industry allows in the long run: "
                    "rivalry, threat of entry, substitutes, buyer power and supplier power. The stronger the forces, the less profit is left. "
                    "Industry: <b>low-cost gyms in Spain</b>.</p>" + WORK(
                        STEP("Members per low-cost gym", "Members in low-cost gyms (members × share) over the number of low-cost gyms.",
                             calc=["2024: 6,200,000 × 36% = 2,232,000 members",
                                   "2026: 6,400,000 × 38% = 2,432,000 members",
                                   "Per gym 2024: 2,232,000 / 820 = 2,722",
                                   "Per gym 2026: 2,432,000 / 960 = 2,533",
                                   "Members growth: 2,432,000 / 2,232,000 − 1 = 9.0%",
                                   "Gyms growth: 960 / 820 − 1 = 17.1%"],
                             r="Supply grew twice as fast as demand: each gym has fewer members to share."),
                        STEP("Shares of the low-cost segment", "Members of each chain over all low-cost members in 2026.",
                             calc=["Ritmo24: 230 × 4,100 = 943,000 members",
                                   "Ritmo24 share: 943,000 / 2,432,000 = 38.8%",
                                   "Brío: 64 × 3,200 = 204,800 members",
                                   "Brío share: 204,800 / 2,432,000 = 8.4%"],
                             r="Ritmo24 has four and a half times Brío's members.")) +
                    "<ul><li><b>Rivalry: very high.</b> Capacity grows faster than members, fixed costs are high, the service is the same and "
                    "switching is free; the leader started a price war (€20.50 to €16.50; average fee of the segment from €20.60 to €18.90).</li>"
                    "<li><b>Threat of entry: medium to high.</b> A gym costs €1.2m and premises are easy to rent; the segment went from 420 to "
                    "960 gyms in seven years. Scale in buying and brand matter only for large chains.</li>"
                    "<li><b>Substitutes: high.</b> Boutique studios, municipal centres at €25 to €35, apps at €10, outdoor training.</li>"
                    "<li><b>Buyer power: high.</b> Members are individually small, but they leave at any moment with no contract (churn 4.5% a "
                    "month), compare prices in an app, and PaseFit gathers 9% of Brío's members and is asking for a 10% cut.</li>"
                    "<li><b>Supplier power: medium.</b> City-centre landlords raise rents at each renewal (€240k for new gyms against €190k); "
                    "energy prices rose; machines are standard.</li></ul>"
                    "<p class=\"reco\">Verdict: an <b>unattractive</b> segment in 2027: demand still grows a little (+9% in two years) but "
                    "capacity grows faster, and the price war pushes profit towards whoever has the lowest cost, which is not Brío.</p>"
                    "<h4>1.2 Strategy at birth: cost leadership with a focus on proximity</h4><p>In Porter's terms Brío chose a <b>low-cost "
                    "strategy</b>, with a narrow focus on members who want a gym close to home or work. Evidence:</p><ul>"
                    "<li>No pool, no spa, no classes; two or three staff per shift; app and QR code instead of a reception.</li>"
                    "<li>A low fee (€19.90 in 2016) and no contract or joining fee.</li>"
                    "<li>Small city-centre premises within walking distance: 62% join for the location, 58% walk.</li></ul>"
                    "<p class=\"reco\">Low price was the entry ticket; proximity was the real reason to choose Brío over another low-cost "
                    "gym.</p>"
                    "<h4>1.3 Entry barriers and whether they hold</h4><ul>"
                    "<li><b>Locations</b>: good city-centre premises are scarce; a chain that holds them blocks others nearby.</li>"
                    "<li><b>Brand and member base</b>: 205,000 members and an app that knows each of them.</li>"
                    "<li><b>Capital</b>: €1.2m per gym, a barrier for small players, not for a European group.</li>"
                    "<li><b>Scale economies</b>: Brío's are small next to Ritmo24's (1,100 gyms buying together).</li></ul>"
                    "<p>Against Ritmo24 they hold only partly. Ritmo24 does not need to enter Brío's cities: it is already less than 2 km "
                    "from 40 of its 64 gyms, and €6.50 a month is enough for some members to drive to a retail park. Price is no barrier "
                    "for Brío because its cost per member is higher. The barrier that holds is proximity at peak time, and crowding is "
                    "eroding it.</p>"
                    "<p class=\"reco\">Brío must protect what is hard to copy (locations, the relationship with its members, the data in "
                    "its app) rather than fight on the one variable where the leader is stronger.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL at launch and in 2027; SWOT",
             stem="Taking into account the environment in which Brío Fitness operates: <b>2.1</b> Apply the PESTEL model and analyse Brío's "
                  "environment at the moment of its launch (2016) and in 2027 (50%). <b>2.2</b> Elaborate a SWOT diagnosis of Brío at the "
                  "current moment (50%).",
             answer="<h4>Structure</h4><p>A PESTEL table with the two moments side by side and what each change means for Brío; then a SWOT "
                    "whose strengths and weaknesses are internal and whose opportunities and threats come from the PESTEL and the five forces.</p>"
                    "<h4>2.1 PESTEL, 2016 against 2027</h4>" + T([
                        ["Political", "Little public interest in fitness; sport seen as private leisure.",
                         "Public health campaigns against sedentary life; companies encouraged to fund employee wellness, which feeds PaseFit.",
                         "Opportunity, but through an intermediary"],
                        ["Economic", "Recovery after the crisis; cheap rents for empty city-centre shops; low energy prices.",
                         "Rents rising at each renewal (€240k for new gyms); energy from €90k to €115k per gym; three minimum-wage rises; "
                         "households watching every monthly fee.",
                         "Threat"],
                        ["Social", "Low-cost fitness just arriving; 22% of members in low-cost gyms in 2019.",
                         "Training is a habit (6.4m members, 38% in low cost), but the young want community and classes (boutique studios).",
                         "Opportunity and threat"],
                        ["Technological", "Apps and QR access as a novelty that cut staff.",
                         "Apps are standard; data to predict churn and spread peak hours; home video classes; aggregator platforms.",
                         "Opportunity if Brío uses its data"],
                        ["Ecological", "Little concern for the energy use of buildings.",
                         "Pressure to cut emissions; solar and heat pumps pay back in about three years.",
                         "Opportunity (cost and image)"],
                        ["Legal", "Few rules beyond opening licences.",
                         "Energy-efficiency rule: rating E by 2030, most Brío premises are F or G; consumer rules on cancelling subscriptions.",
                         "Threat with a deadline"],
                    ], ["Factor", "At launch (2016)", "In 2027", "For Brío"]) +
                    "<p class=\"reco\">In 2016 the environment pushed Brío forward (cheap premises, low energy, a new habit). In 2027 the "
                    "economic and legal factors raise its fixed costs, while the social and technological ones reward those who offer more "
                    "than a machine.</p>"
                    "<h4>2.2 SWOT today</h4>" + T([
                        ["<b>Strengths</b>: city-centre locations within walking distance (62% join for location); 205,000 members and an app "
                         "with data on every visit; a lean model run by founders who know operations; a pilot (Brío Plus) that worked: 18% "
                         "upgrade, churn 2.5%.",
                         "<b>Weaknesses</b>: cost per member about 26% above Ritmo24; old, energy-hungry buildings; EBIT down to €1.0m; net "
                         "debt at 3.8 × EBITDA, close to the 4.0 limit; churn 4.5%; staff turnover 38%; managers paid on sign-ups; data unused."],
                        ["<b>Opportunities</b>: members who want classes and community but cannot pay €65 to €100; energy retrofit with fast "
                         "payback; corporate wellness; using data to cut churn and spread peak hours.",
                         "<b>Threats</b>: Ritmo24's price war (€16.50 for life); Nexo following in two cities; PaseFit asking for a 10% cut; "
                         "rising rents and energy; the 2030 efficiency rule; a covenant breach that would hand control to the bank."],
                    ], ["Helpful", "Harmful"]) +
                    "<p class=\"reco\">Reading: Brío's strengths (locations, members, data, the Plus pilot) match the opportunities on the "
                    "value side, not on the price side. The dangerous pair is high fixed costs with a leader cutting prices and a covenant "
                    "with almost no room.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Bowman's clock, blue ocean and industry life cycle",
             stem="Ritmo24's price cut has turned the low-cost segment into a price war: <b>3.1</b> List and briefly explain the four stages "
                  "of the industry life cycle and, with the data in Exhibit 2, identify the stage the Spanish low-cost gym segment is in (30%). "
                  "<b>3.2</b> Place Brío, Ritmo24, Nexo Gym and the boutique studios on Bowman's strategic clock and calculate, with the data in "
                  "the case, whether Brío can win a price war against Ritmo24 (40%). <b>3.3</b> Use the four actions framework of blue ocean "
                  "strategy to judge whether Brío Plus creates a new market space or only a better gym (30%).",
             answer="<h4>Structure</h4><p>The four stages and the evidence of the stage; the clock with a cost per member for each chain; "
                    "the four actions grid for Brío Plus with a verdict.</p>"
                    "<h4>3.1 The industry life cycle</h4><ul>"
                    "<li><b>Introduction</b>: few firms, a new idea, the market must be educated.</li>"
                    "<li><b>Growth</b>: sales grow fast, many firms enter, prices fall but profits rise.</li>"
                    "<li><b>Maturity</b>: growth slows, the offer standardises, overcapacity, competition on price, shake-out.</li>"
                    "<li><b>Decline</b>: sales fall, firms exit or harvest.</li></ul>"
                    "<p>The low-cost segment is <b>entering maturity</b>. Its members grew 41% between 2019 and 2022 but only 9% between 2024 "
                    "and 2026, while gyms grew 17% and members per gym fell from 2,722 to 2,533 (question 1). The average headline fee fell "
                    "from €20.60 to €18.90, the leader started a price war and the offer is the same everywhere.</p>"
                    "<p class=\"reco\">In maturity the winners are those with the lowest cost or a real difference; the middle is squeezed.</p>"
                    "<h4>3.2 Bowman's clock and the price war</h4><ul>"
                    "<li><b>Ritmo24</b>: route 2, low price, made possible by scale and cheap retail-park premises.</li>"
                    "<li><b>Brío</b>: between routes 2 and 3, a low price with the added value of proximity; option A would push it into "
                    "route 2 against a leader with lower costs.</li>"
                    "<li><b>Nexo Gym</b>: route 3, a hybrid with some classes at €21.00.</li>"
                    "<li><b>Boutique studios</b>: route 5, focused differentiation at €65 to €100.</li></ul>" + WORK(
                        STEP("Full cost per member per month", "Fixed costs per gym spread over its members, plus the variable cost.",
                             f="cost per member = fixed costs ÷ (members × 12) + variable cost",
                             calc=["Brío: 685,000 / (3,200 × 12) + 2.50 = 20.34 €",
                                   "Ritmo24: 690,000 / (4,100 × 12) + 2.10 = 16.12 €",
                                   "Nexo Gym: 640,000 / (2,900 × 12) + 2.40 = 20.79 €",
                                   "Brío above Ritmo24: 20.34 / 16.12 − 1 = 26.2%"]),
                        STEP("Brío with a full gym", "Even at the 4,000 members a Brío gym can hold.",
                             calc=["Brío at capacity: 685,000 / (4,000 × 12) + 2.50 = 16.77 €"],
                             r="Even full, Brío's cost per member is above Ritmo24's.")) +
                    "<p class=\"reco\">Brío cannot win a price war: Ritmo24 makes money at €16.50 and Brío does not, even with a full gym. "
                    "Moving towards the lowest price means fighting the leader where it is strongest.</p>"
                    "<h4>3.3 Brío Plus and blue ocean</h4>" + T([
                        ["Eliminate", "Price promotions that fill gyms with members who leave (long contracts and joining fees are already gone)."],
                        ["Reduce", "Dependence on machine space at peak time; the price gap with boutique studios."],
                        ["Raise", "Contact with staff, which halves churn; a sense of community."],
                        ["Create", "Classes and recovery inside a €33 gym close to home; a guest pass that brings new members."],
                    ], ["Action", "Brío Plus"]) +
                    "<p>Brío Plus stops comparing only on price and targets non-customers between the low-cost gym and the boutique "
                    "studio: people who want classes but cannot pay €65 to €100. Still, classes exist in Nexo Gym and in municipal centres, "
                    "so the space is less new than it looks.</p>"
                    "<p class=\"reco\">Brío Plus is a step towards a blue ocean, not a blue ocean: a real move away from the price war that "
                    "rivals can copy. It is worth doing because it builds on what Brío has (locations, members) and not on price.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Profit tree, break-even and operating leverage",
             stem="Brío's revenue grew by almost a quarter between 2024 and 2026 while its operating profit almost disappeared: <b>4.1</b> "
                  "Build Brío's profit tree and explain, with numbers, which branches explain the fall of EBIT per gym (40%). <b>4.2</b> "
                  "Calculate the break-even members per gym, the margin of safety and the degree of operating leverage in 2024 and 2026, and "
                  "explain what they mean (35%). <b>4.3</b> Calculate the covenant ratio in 2026 and how far members can fall before Brío "
                  "breaches it (25%).",
             answer="<h4>Structure</h4><p>Profit opened into its drivers with a bridge from 2024 to 2026; then break-even, margin of safety "
                    "and leverage; then the covenant and its headroom.</p>"
                    "<h4>4.1 The profit tree</h4><p>Profit = revenue − costs. Revenue = gyms × members per gym × (fee + other revenue) × 12; "
                    "costs = variable cost per member, the fixed costs of each gym (rent, staff, energy, maintenance, depreciation) and central "
                    "costs.</p>" + WORK(
                        STEP("EBIT per gym", "Contribution of the members less the fixed costs of the gym (Exhibit 1).",
                             calc=["2024: 3,400 × (22.00 + 1.50 − 2.00) × 12 = 877,200 €",
                                   "2026: 3,200 × (21.50 + 1.50 − 2.50) × 12 = 787,200 €",
                                   "Fixed 2024: 180 + 160 + 90 + 70 + 120 = 620 €k",
                                   "Fixed 2026: 205 + 170 + 115 + 75 + 120 = 685 €k",
                                   "EBIT 2024: 877.2 − 620 = 257.2 €k",
                                   "EBIT 2026: 787.2 − 685 = 102.2 €k"]),
                        STEP("Bridge per gym", "Each branch valued on its own; lost members at their 2024 contribution of €21.50 a month.",
                             calc=["Members: 200 × 21.50 × 12 = 51,600 €",
                                   "Fee: 0.50 × 3,200 × 12 = 19,200 €",
                                   "Variable cost: 0.50 × 3,200 × 12 = 19,200 €",
                                   "Fixed costs: 25 + 10 + 25 + 5 = 65 €k",
                                   "Total fall: 51.6 + 19.2 + 19.2 + 65 = 155.0 €k",
                                   "Check: 257.2 − 155.0 = 102.2 €k",
                                   "Fixed share: 65 / 155 = 42%",
                                   "Members share: 51.6 / 155 = 33%"]),
                        STEP("Group", "Gyms × EBIT per gym − central costs.",
                             calc=["2024: 48 × 257.2 − 4,000 = 8,346 €k",
                                   "2026: 64 × 102.2 − 5,500 = 1,041 €k"])) +
                    "<p class=\"reco\">Fixed costs (42%; rent and energy alone €50k) and lost members (33%) explain three quarters of the "
                    "fall. The 16 new gyms added revenue, not profit.</p>"
                    "<h4>4.2 Break-even, margin of safety and operating leverage</h4>" + WORK(
                        STEP("Break-even and margin of safety", "Members needed to cover fixed costs, and the cushion above them.",
                             f=["break-even = fixed costs ÷ contribution per member a year",
                                "margin of safety = (members − break-even) ÷ members"],
                             calc=["Contribution 2024: (22.00 + 1.50 − 2.00) × 12 = 258 €",
                                   "Contribution 2026: (21.50 + 1.50 − 2.50) × 12 = 246 €",
                                   "Break-even 2024: 620,000 / 258 = 2,403 members",
                                   "Break-even 2026: 685,000 / 246 = 2,785 members",
                                   "Margin 2024: (3,400 − 2,403) / 3,400 = 29.3%",
                                   "Margin 2026: (3,200 − 2,785) / 3,200 = 13.0%"]),
                        STEP("Degree of operating leverage", "Contribution over EBIT: how many % EBIT moves per 1% of members.",
                             calc=["DOL 2024: 877.2 / 257.2 = 3.4",
                                   "DOL 2026: 787.2 / 102.2 = 7.7"])) +
                    "<p class=\"reco\">Break-even rose by almost 400 members and the cushion fell from 29% to 13%. With a leverage of 7.7, "
                    "a 5% fall in members cuts EBIT per gym by about 38%: the gym has become fragile.</p>"
                    "<h4>4.3 The covenant</h4>" + WORK(
                        STEP("Ratio and headroom", "EBITDA = EBIT + depreciation; the limit is 4.0 × EBITDA.",
                             calc=["EBITDA 2026: 1,040.8 + 64 × 120 = 8,720.8 €k",
                                   "Ratio 2026: 33,000 / 8,720.8 = 3.78",
                                   "Minimum EBITDA: 33,000 / 4.0 = 8,250 €k",
                                   "Headroom: 8,720.8 − 8,250 = 470.8 €k",
                                   "Headroom in %: 470.8 / 8,720.8 = 5.4%",
                                   "1% fewer members: 64 × 3,200 × 1% × 246 = 503,808 €"])) +
                    "<p class=\"reco\">Brío is at 3.8 times, against 1.3 in 2024. Losing 1% of its members, about 2,000 people, would "
                    "breach the covenant. Any option that lowers EBITDA, or adds debt before it adds EBITDA, is ruled out.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Value chain and VRIO",
             stem="To understand where Brío's competitive advantage comes from: <b>5.1</b> Describe the value chain of a Brío gym, identifying "
                  "which activities create value for the member and which drive the cost (35%). <b>5.2</b> Apply the VRIO model to Brío's main "
                  "resources and capabilities and conclude which of them give a sustainable advantage (45%). <b>5.3</b> Recommend which "
                  "activities Brío should protect and which it could automate or outsource (20%).",
             answer="<h4>Structure</h4><p>Porter's value chain adapted to a gym, with the case's cost figures; a VRIO table; a short "
                    "recommendation.</p>"
                    "<h4>5.1 The value chain of a Brío gym</h4><p>The value chain splits the firm into primary activities, which create and "
                    "deliver the service, and support activities. Applied to an average gym in 2026 (fixed costs €685k):</p><ul>"
                    "<li><b>Site selection and fit-out</b>: finding premises close to members; drives rent (€205k, 30% of fixed costs) and "
                    "depreciation (€120k). The main source of value: 62% join for the location.</li>"
                    "<li><b>Operations</b>: opening eighteen hours, cleaning, machines, energy (€115k), staff (€170k). Value comes from "
                    "hours and cleanliness; crowding at peak time destroys it (31% of leavers).</li>"
                    "<li><b>Marketing and sales</b>: promotions and sign-ups; they bring members who leave, so value is low.</li>"
                    "<li><b>Service and retention</b>: almost absent, yet members who talk to staff leave half as fast.</li>"
                    "<li><b>Support</b>: infrastructure (lean head office, €5.5m), HR (turnover 38%, bonuses on sign-ups), technology (the "
                    "app), procurement (energy and machines without Ritmo24's scale).</li></ul>"
                    "<p class=\"reco\">Value lives in location and hours; cost lives in rent, energy and staff. Retention, the activity "
                    "that would protect members, is the missing link.</p>"
                    "<h4>5.2 VRIO</h4>" + T([
                        ["City-centre locations within walking distance", "Yes", "Yes", "Partly: premises take years to find", "Yes",
                         "Sustained advantage, while crowding does not erode it"],
                        ["Low-cost operating model (app, QR, lean staff)", "Yes", "No", "No", "Yes", "Parity"],
                        ["Members' data in the app (205,000)", "Yes", "Partly", "Yes: PaseFit hides its users from rivals too", "No: unused",
                         "Unused potential advantage"],
                        ["Founders' operations know-how", "Yes", "Partly", "Partly", "Yes", "Temporary advantage"],
                        ["Brío Plus (classes in a low-cost gym)", "Yes", "Yes today", "No: Nexo has classes", "Being built",
                         "Temporary advantage"],
                        ["Access to capital (the fund)", "Yes", "No", "No", "Yes", "Parity, limited by the covenant"],
                    ], ["Resource or capability", "Valuable", "Rare", "Hard to imitate", "Organised", "Implication"]) +
                    "<p class=\"reco\">Only the network of locations gives a sustained advantage. The data could become a second one, but "
                    "Brío is not organised to use it. Scale and cost give no advantage against Ritmo24.</p>"
                    "<h4>5.3 Protect, automate, outsource</h4><ul>"
                    "<li><b>Protect</b>: site selection (with the rent checked against the members a site can hold), the app and the member "
                    "relationship, and a retention team on the floor.</li>"
                    "<li><b>Automate</b>: reception with kiosks (saves €30k per gym) and peak-hour management with the app.</li>"
                    "<li><b>Outsource</b>: cleaning, machine maintenance, energy production through a solar contract.</li></ul>"
                    "<p class=\"reco\">Automate the transaction and invest the saving in the relationship: the opposite of selling Brío "
                    "through PaseFit.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Ansoff matrix: growth options in numbers",
             stem="The 2024 plan aimed at 100 gyms in 2028, and the management team now proposes options A, B and C: <b>6.1</b> Explain the "
                  "Ansoff matrix and classify the fund's plan and options A, B and C in it (25%). <b>6.2</b> Evaluate the options in numbers: "
                  "effect on EBITDA, investment, payback and the covenant ratio, compared with the fund's plan of twenty openings in 2027 "
                  "(50%). <b>6.3</b> Recommend which option or combination Brío should follow and in what order (25%).",
             answer="<h4>Structure</h4><p>The four cells and where each option sits; each option worked out on its own from the 2026 "
                    "EBITDA of €8,720.8k and net debt of €33m; a recommendation with an order.</p>"
                    "<h4>6.1 The Ansoff matrix</h4><p>Ansoff crosses products (existing or new) with markets (existing or new): market "
                    "penetration, market development, product development and diversification, from least to most risky.</p><ul>"
                    "<li><b>Fund's plan, 20 gyms a year in new cities</b>: market development (same product, new places).</li>"
                    "<li><b>A, price cut</b>: market penetration, defending share with price.</li>"
                    "<li><b>B, Brío Plus</b>: product development for existing members and for non-customers who want classes.</li>"
                    "<li><b>C, Brío Lean</b>: penetration with a lower cost base; its retail-park gyms are slow market development.</li></ul>"
                    "<h4>6.2 The options in numbers</h4>" + WORK(
                        STEP("Fund's plan", "Twenty gyms at €1.2m; new gyms add almost no EBITDA in their first year; €3m of cash.",
                             calc=["Investment: 20 × 1.2 = 24 €m",
                                   "Net debt: 33 + 24 − 3 = 54 €m",
                                   "Ratio: 54 / 8.72 = 6.2"],
                             r="A breach in 2027."),
                        STEP("A. Respond on price", "€2.00 less from every member, against the members it avoids losing.",
                             calc=["Cost: 64 × 3,200 × 2.00 × 12 = 4,915,200 €",
                                   "Loss avoided: 40 × 3,200 × 6% × 246 = 1,889,280 €",
                                   "Net: 4,915.2 − 1,889.3 = 3,025.9 €k a year",
                                   "Ratio: 33,000 / (8,720.8 − 4,915.2) = 8.7"],
                             r="Costs €3m a year and breaks the covenant at once."),
                        STEP("B. Brío Plus, per gym", "Upgrades, new members at €246, less instructors; then the 40 gyms.",
                             calc=["Upgrades: 3,200 × 18% × 10 × 12 = 69,120 €",
                                   "New members: 120 × 246 = 29,520 €",
                                   "Net: 69,120 + 29,520 − 60,000 = 38,640 €",
                                   "Payback: 80,000 / 38,640 = 2.1 years",
                                   "40 gyms: 40 × 38,640 = 1,545,600 €",
                                   "Investment: 40 × 80,000 = 3,200,000 €"]),
                        STEP("C. Brío Lean, existing gyms", "Retrofit and kiosks in all 64.",
                             calc=["Saving per gym: 45 + 30 = 75 €k",
                                   "Payback: (150 + 20) / 75 = 2.3 years",
                                   "64 gyms: 64 × 75 = 4,800 €k",
                                   "Investment: 64 × 170 = 10,880 €k",
                                   "New break-even: (685,000 − 75,000) / 246 = 2,480 members"]),
                        STEP("C. A retail-park gym", "From year 2 (Exhibit 2).",
                             calc=["EBIT: 3,600 × 246 − 550,000 = 335,600 €",
                                   "EBITDA: 335,600 + 120,000 = 455,600 €",
                                   "Payback: 1,200,000 / 455,600 = 2.6 years"])) +
                    "<p class=\"reco\">The fund's plan and option A breach the covenant. B and C both pay back in two to three years and "
                    "raise EBITDA; C is the larger lever (€4.8m) and lowers break-even from 2,785 to 2,480 members.</p>"
                    "<h4>6.3 Recommendation</h4><p>Combine <b>C and B, without A</b>, in this order:</p><ol>"
                    "<li><b>2027</b>: kiosks in every gym and the retrofit in half of them (quick savings, covenant first); Brío Plus in the "
                    "40 gyms with a room, the ones that face Ritmo24.</li>"
                    "<li><b>2028</b>: the rest of the retrofit and the first 6 retail-park gyms.</li>"
                    "<li><b>2029</b>: up to 10 openings while the ratio stays below 3.5.</li></ol>"
                    "<p class=\"reco\">Penetration and product development first, market development later: the order of the Ansoff "
                    "matrix is also the order the covenant allows.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="MIT CISR digital business models and Lean Startup",
             stem="Based on the digitalisation models and the entrepreneurship methods seen in the course: <b>7.1</b> Explain the MIT CISR "
                  "framework of digital business models and place Brío in it today, taking into account its app and the PaseFit platform "
                  "(40%). <b>7.2</b> Explain the Lean Startup method and judge whether the Brío Plus pilot is valid evidence to roll the tier "
                  "out to 40 gyms (35%). <b>7.3</b> Propose the next experiment Brío should run before the roll-out, with its hypothesis and "
                  "the metric that would confirm it (25%).",
             answer="<h4>Structure</h4><p>The grid and Brío's place on each axis; the build, measure, learn loop applied to the pilot; one "
                    "experiment with a hypothesis, a metric and a threshold.</p>"
                    "<h4>7.1 The MIT CISR framework</h4><p>Two axes: <b>knowledge of the end customer</b> (partial or complete) and "
                    "<b>business design</b> (value chain or ecosystem). Four models: <b>Supplier</b> (value chain, partial knowledge: sells "
                    "through others, competes on cost); <b>Omnichannel</b> (value chain, complete knowledge: owns the relationship across "
                    "channels); <b>Modular producer</b> (ecosystem, partial knowledge: a plug-and-play service inside others' ecosystems); "
                    "<b>Ecosystem driver</b> (ecosystem, complete knowledge: the destination for a need, curating third parties).</p><ul>"
                    "<li><b>Brío is a value-chain business</b>: it controls its own gyms, staff and app.</li>"
                    "<li><b>For 91% of members knowledge is complete</b>: every visit goes through the app. Brío is an <b>Omnichannel</b> "
                    "business by position, but it does not use the data.</li>"
                    "<li><b>For the 9% from PaseFit it is a Modular producer</b>: PaseFit is the ecosystem driver, owns the user and sets the "
                    "price (€9.00, and now a 10% cut).</li></ul>" + WORK(
                        STEP("What a PaseFit user leaves", "Against a direct member paying the average fee.",
                             calc=["PaseFit user 2027: 9.00 × (1 − 10%) = 8.10 €",
                                   "Direct member: 21.50 + 1.50 − 2.50 = 20.50 €"],
                             r="A PaseFit user brings in less than half of what a direct member leaves, and below the full cost of €20.34.")) +
                    "<p class=\"reco\">Brío should become a complete Omnichannel business (use the data to cut churn and spread peak hours) "
                    "and cap its dependence on PaseFit, or it drifts towards a modular producer that competes on cost.</p>"
                    "<h4>7.2 Lean Startup and the pilot</h4><p>Lean Startup tests a business hypothesis with a minimum viable product, "
                    "measures real behaviour and decides to persevere or pivot (build, measure, learn) before investing at scale.</p><ul>"
                    "<li><b>Good</b>: a real offer at a real price, a comparison with similar gyms, behaviour measured (18% upgrade, 120 more "
                    "members, Plus churn 2.5%).</li>"
                    "<li><b>Weak</b>: only four gyms, chosen because they had a room; six months, so the churn of new members is not yet "
                    "known; no pilot gym faces a Ritmo24 at €16.50; the managers' enthusiasm may have pushed upgrades.</li></ul>"
                    "<p class=\"reco\">Valid evidence that the idea works, not yet that it works in the 40 gyms that matter.</p>"
                    "<h4>7.3 The next experiment</h4><p><b>Hypothesis</b>: in gyms near a Ritmo24, Brío Plus keeps members better than a "
                    "price cut. <b>Test</b>: from February to May 2027, launch Plus in 8 gyms near a Ritmo24 and keep 8 similar gyms as a "
                    "control. <b>Metrics</b>: churn and members against the control, share of upgrades, class occupancy at peak time. "
                    "<b>Threshold</b>: upgrades of at least 15% and churn one point below the control; if not, pivot to a cheaper version.</p>"
                    "<p class=\"reco\">Four months and 8 refits (€640k) buy the evidence before committing €3.2m.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2029",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What "
                  "is your final strategic recommendation to Andrés Vidal for Brío? Make a qualitative and quantitative proposal on the "
                  "strategic plan that the company should follow during the 2027–2029 period (80%). <b>8.2</b> Identify the three main risks "
                  "of your plan and the indicators the board should follow every quarter, with a target for each (20%).",
             answer="<h4>Structure</h4><p>Recommendation in one sentence; the diagnosis behind it; the plan by year; the numbers with their "
                    "assumptions; then risks and a short scorecard.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Do not match Ritmo24's price. Compete as <b>the gym next to home with "
                    "something more</b>: cut fixed costs with Brío Lean, raise value with Brío Plus, keep members with data, and grow again "
                    "only when the covenant allows.</p>"
                    "<p><b>Diagnosis</b>: a mature segment in a price war; a leader with a cost per member 26% lower; Brío's advantage is "
                    "location, not cost; break-even up to 2,785 members and a covenant that breaks with 1% fewer members.</p>"
                    "<p><b>The plan</b>:</p><ol>"
                    "<li><b>2027, fix the gym</b>: kiosks in 64 gyms, retrofit in 32, Brío Plus in the 40 gyms with a room after the "
                    "experiment; no openings; managers paid on members kept; a retention team using app data; PaseFit capped at 10% of "
                    "members.</li>"
                    "<li><b>2028, finish and restart</b>: retrofit in the other 32 gyms; 6 retail-park gyms.</li>"
                    "<li><b>2029, grow</b>: 10 openings while the ratio stays below 3.5.</li></ol>"
                    "<h4>The numbers</h4><p>Assumptions: no price cut, so the 40 gyms lose 6% of members; effects at their full-year rate; "
                    "new gyms add EBITDA from their second year; cash before investment is €3m plus 70% of the extra EBITDA (Exhibit 1).</p>" + WORK(
                        STEP("2027", "Start from €8,720.8k; add Plus, kiosks and half the retrofit; take off the members lost.",
                             calc=["EBITDA: 8,720.8 − 1,889.3 + 1,545.6 + 1,920 + 1,440 = 11,737.1 €k",
                                   "Investment: 3,200 + 1,280 + 4,800 = 9,280 €k",
                                   "Cash: 3,000 + 70% × (11,737.1 − 8,720.8) = 5,111.4 €k",
                                   "Net debt: 33,000 + 9,280 − 5,111.4 = 37,168.6 €k",
                                   "Ratio: 37,168.6 / 11,737.1 = 3.17"]),
                        STEP("2028", "Second half of the retrofit; 6 new gyms.",
                             calc=["EBITDA: 11,737.1 + 32 × 45 = 13,177.1 €k",
                                   "Investment: 32 × 150 + 6 × 1,200 = 12,000 €k",
                                   "Cash: 3,000 + 70% × (13,177.1 − 8,720.8) = 6,119.4 €k",
                                   "Net debt: 37,168.6 + 12,000 − 6,119.4 = 43,049.2 €k",
                                   "Ratio: 43,049.2 / 13,177.1 = 3.27"]),
                        STEP("2029", "The 6 gyms of 2028 mature; 10 openings at €1.2m.",
                             calc=["EBITDA: 13,177.1 + 6 × 455.6 = 15,910.7 €k",
                                   "Cash: 3,000 + 70% × (15,910.7 − 8,720.8) = 8,032.9 €k",
                                   "Net debt: 43,049.2 + 12,000 − 8,032.9 = 47,016.3 €k",
                                   "Ratio: 47,016.3 / 15,910.7 = 2.95"],
                             r="80 gyms at the end of 2029, EBITDA from €8.7m to €15.9m and the ratio from 3.8 to 3.0: a company the "
                               "fund can sell.")) +
                    "<h4>8.2 Risks and indicators</h4><ul>"
                    "<li><b>Ritmo24 goes further</b> (a second cut or openings next to Brío): answer with Plus and retention, never price.</li>"
                    "<li><b>Brío Plus does not repeat the pilot</b>: roll out only after the experiment; stop if upgrades are below 15%.</li>"
                    "<li><b>Savings arrive late</b> (works, permits): kiosks first, retrofit gym by gym; no openings while the ratio is above "
                    "3.5.</li></ul>" + T([
                        ["Financial", "Net debt ÷ EBITDA", "Below 3.5 in 2027, 3.0 in 2029"],
                        ["Financial", "Fixed costs per gym", "From €685k to €610k"],
                        ["Customers", "Monthly churn", "From 4.5% to 3.5%"],
                        ["Customers", "Share of members in Brío Plus", "From 18% to 25% in the Plus gyms"],
                        ["Processes", "Members per gym", "At least 3,200; never below 2,500 in a gym open over 18 months"],
                        ["Learning", "Staff turnover", "From 38% to 25%"],
                    ], ["Perspective", "Indicator", "Target"])),
    ],
)

CASES = [BRIO]
