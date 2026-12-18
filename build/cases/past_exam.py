"""Last year's real final exam (2025-26): the Veritas case with its eight questions as set, each 12.5% of the grade.
The case text is a published, copyrighted business-school case: the statement summarises its facts; model answers are written for this page."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

VERITAS = dict(
    id="qz-c05", kind="course", order=0,
    title="Veritas: an organic supermarket when everyone sells organic",
    toc="Veritas (last year's final)",
    top=[3, 6, 8, 2, 4, 7],
    meta="Last year's real final exam, the whole course, 10 points, about 3 hours",
    card=dict(sector="Organic food retail", type="Real final exam 2025–26",
              brief="Spain's first organic supermarket chain and Europe's first B Corp supermarket made its first loss as every grocer began selling organic and greenwashing spread.",
              ask="How can Veritas stay different, and what plan should it follow for 2026–2029?"),
    source="Last year's real final exam (2025–26): the eight questions as set, each worth 12.5% of the grade (1.25 points out of 10). The case "
           "itself is a published business-school case and is not reproduced: the statement below summarises its facts in our own words. The "
           "exam asks about 2025, while the case ends in 2022; the answers use the case's figures and say so where they assume.",
    context=[
        "<p><b>1. The company.</b> Veritas is a Spanish chain of organic supermarkets founded in Barcelona in 2002 by the families of its founder "
        "and CEO, Silvio Elías, and of the Borges oil group, with other partners. The founder had met organic food as a buyer at a Dutch "
        "supermarket chain. The aim was to make organic shopping normal: a specialised supermarket chain, which did not exist in Spain, with enough "
        "volume to cut the price gap that kept customers away (a gap blamed on inefficient logistics, too many intermediaries and wide margins).</p>",
        "<p>The first seven stores (2002–03) sold themselves as “organic products” and only attracted committed believers who bought now and then. "
        "Veritas repositioned to <b>healthy, “real” food for everyone</b>, turned store staff into educators and talked to customers through "
        "workshops, a magazine, newsletters and social media. Sales grew 15–25% a year from 2005; it made profits from 2009 and opened about three "
        "stores a year at €300,000–500,000 each. The price premium over conventional food fell from 50–100% to about 20%.</p>",
        "<p><b>2. The business in 2020.</b> Group sales of <b>€106m</b> (+8%), a 9.5% share of specialised organic retail in Spain (24.8% in "
        "Catalonia), 77 stores, an online channel that grew over 200% in 2020, 770 employees and more than 6,000 certified organic references, "
        "550 of them under its own brand. Everything it sells is organic. In <b>2021 it closed with a loss</b>, the first in a long time.</p>",
        "<p><b>3. The market.</b> Organic food was only 2.5% of food spending in Spain against 12.1% in Denmark, 11.3% in Austria and 6.4% in "
        "Germany (Exhibit 1). In a 2021 survey, 29% of European consumers would not pay more for organic food and only 14% would pay over 10% "
        "more. Health, avoiding pesticides, the environment, animal welfare and taste were the reasons to buy. Generalist grocers moved in: "
        "Carrefour with over 2,000 organic products, online organic shops and organic stores since 2017; Eroski with 1,600 references (6% own "
        "brand); Aldi's organic brand in 21% of its tickets; Lidl, Dia and others with 15% or more of the basic basket certified. Specialists "
        "multiplied too (Naturitas, Herbolario Navarro, Planeta Huerto and others). In 2022 a Catalan farmers' union accused a regional chain "
        "with few organic products of presenting itself as an organic supermarket: unfair competition that also pushed farm-gate prices down.</p>",
        "<p>Veritas's head of communication, marketing and impact summed up the problem: organic is now attractive, but customers do not look "
        "behind the label, and a chain that prints “bio” on its bags may sell a hundred organic products out of ten thousand. Management "
        "admitted that if its strategy rests on an organic product and a price, a large chain could copy it tomorrow.</p>",
        "<p><b>4. Impact.</b> In 2016 Veritas became the first supermarket chain in Europe certified as a <b>B Corp</b>, with 80.3 points "
        "(the threshold is 80, the maximum 200); it reached 96.8 in 2018 and 97.6 in 2020, against 50.9 for an ordinary company (Exhibit 2). "
        "Its impact business model is the reduction of toxins: it sells only organic products. Recertification, now every three years, was due "
        "in 2023, and B Lab updates its assessment regularly. Some initiatives:</p>",
        "<ul><li><b>Suppliers</b>: 530 national suppliers (88%), farmers and distributors of every size; a good-practice manual to move them "
        "towards regenerative farming; a requirement for BPA-free packaging that made some suppliers discover the substance in theirs.</li>"
        "<li><b>Waste</b>: first-grade organic waste it still pays to have collected (“a gold mine”); Segunda Vida beer brewed from unsold bread; "
        "donations of food close to its date, limited by what local charities can absorb; a central kitchen that turns bruised produce into "
        "jams and sauces with at least 70% recovered raw material.</li>"
        "<li><b>Packaging</b>: returnable glass water bottles with an 80% return rate but a heavy logistics cost; an earlier returnable wine "
        "bottle scheme reached 15% returns and was dropped because washing in a distant plant made each bottle dearer than a new one.</li>"
        "<li><b>Energy</b>: 100% renewable electricity, emissions 46% below 2015 despite 42 more stores, refrigerant gases changed (−60%).</li></ul>",
        "<p><b>5. The dilemma.</b> Organic no longer differentiates by itself. Can Veritas link its purpose and impact to the differentiation it "
        "needs, what tensions arise between the two, will customers understand the effort, and can a certification like B Corp protect it "
        "against greenwashing?</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Organic food in Europe, 2020", html=T([
            ["Germany", "14,990", "83.7", "179", "6.4%"],
            ["France", "12,699", "65.2", "195", "6.5%"],
            ["Italy", "3,872", "60.4", "64", "3.5%"],
            ["Spain", "2,528", "46.7", "54", "2.5%"],
        ], ["Country", "Organic retail sales (€m)", "Population (m)", "Per inhabitant (€)", "Organic share of food spending"], num=(1, 2, 3, 4)) +
            "<p>Per-inhabitant spending recomputed from the first two columns (sales ÷ population). Other shares: Denmark 12.1%, Austria 11.3%, "
            "Switzerland 10.8%, Ireland 2.5%.</p>"),
        dict(title="Exhibit 2. Veritas's B Impact Assessment, 2020 (points)", html=T([
            ["Governance", "16.1", "mission locked 10.0, ethics and transparency 5.2"],
            ["Workers", "19.2", "health, wellness and safety 8.4, engagement 3.2"],
            ["Community", "20.2", "economic impact 6.6, supply chain 5.3"],
            ["Customers", "2.8", "customer stewardship only"],
            ["Environment", "39.0", "toxin reduction (impact business model) 13.5, air and climate 10.7, water 1.0"],
            ["Overall", "97.6", "ordinary company 50.9; certification threshold 80; maximum 200"],
        ], ["Impact area", "Score", "Detail"], num=(1,))),
        dict(title="Exhibit 3. Key dates", html=T([
            ["2002–03", "Founded; seven stores selling “organic products”"],
            ["2005–2020", "Repositioned to real food for everyone; sales +15–25% a year"],
            ["2009", "First profits; about three openings a year"],
            ["2016", "First European supermarket chain certified B Corp (80.3 points)"],
            ["2020", "€106m sales, 77 stores, 9.5% of specialised organic retail, 97.6 B points"],
            ["2021", "First loss in a long time"],
            ["2023", "B Corp recertification due"],
        ], ["Year", "Event"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Veritas operates, in 2025: <b>1.1</b> To evaluate the competitive "
                  "situation of the supermarket sector, identify the most suitable model learned in the course, explain it and apply it, concluding "
                  "on the attractiveness of the sector for a company like Veritas (35%). <b>1.2</b> Identify the competitive strategy that Veritas "
                  "followed at its inception and support it with evidence from the case (30%). <b>1.3</b> Define which entry barriers Veritas's "
                  "business has and how it can protect its position against its competitors (35%).",
             answer="<h4>Structure</h4><p>Three parts, weighted 35/30/35: Porter's five forces with a verdict on attractiveness; the generic "
                    "strategy at birth with evidence; the barriers that protect Veritas and how to raise them.</p>"
                    "<h4>1.1 The model: Porter's five forces</h4><p>The five forces explain the long-run profitability an industry allows: rivalry "
                    "among competitors, threat of new entrants, threat of substitutes, bargaining power of buyers and of suppliers. The stronger "
                    "the forces, the less profit is left for the firms in it. Define the industry first: <b>retail sale of organic food in Spain</b>, "
                    "where specialists and the organic ranges of generalist grocers compete.</p>" + WORK(
                        STEP("How much room the market has", "Organic retail sales per inhabitant (Exhibit 1).",
                             calc=["Spain: 2,528 / 46.7 = 54.1 €", "Germany: 14,990 / 83.7 = 179.1 €", "Spain vs Germany: 54.1 / 179.1 = 30%"],
                             r="A Spaniard spends under a third of what a German spends on organic food: the market can still grow a lot."),
                        STEP("Veritas's weight in all organic retail", "Group sales in 2020 against all organic retail sales in Spain.",
                             calc=["Veritas share: 106 / 2,528 = 4.2%"],
                             r="9.5% of the specialist channel, but about 4% of all organic food sold: generalists already sell most of it.")) +
                    "<ul><li><b>Rivalry: high and rising.</b> Every large grocer sells organic: Carrefour (2,000+ products, organic stores since "
                    "2017), Eroski (1,600 references), Aldi (organic in 21% of tickets), Lidl and Dia (15%+); specialists multiply (Naturitas, "
                    "Herbolario Navarro). The organic label no longer separates anyone, so rivalry moves to price.</li>"
                    "<li><b>Threat of entry: high from generalists, medium from new specialists.</b> A grocer that already has stores, logistics "
                    "and buying power only adds a range or converts a store. A new specialist needs scale, a supplier base and credibility.</li>"
                    "<li><b>Substitutes: medium.</b> Buying direct from farmers, box schemes and markets, online pure players, and “natural” or "
                    "“local” products without certification that look organic for less.</li>"
                    "<li><b>Buyer power: high.</b> No switching cost, a lot of choice and limited willingness to pay: 29% would pay nothing extra "
                    "and only 14% over 10%, below Veritas's premium of about 20%. A loyal core of believers is the exception.</li>"
                    "<li><b>Supplier power: low to medium.</b> 530 fragmented national suppliers, mostly small farms; but certified supply in Spain "
                    "is limited and the generalists now compete for it, and branded organic manufacturers have more power.</li></ul>"
                    "<p class=\"reco\">Verdict: a <b>growing but not very attractive</b> industry. Demand has room (54 € per head, 2.5% of food), "
                    "but the structure squeezes margins: generalists with scale, price-sensitive buyers and a label that anyone can carry. The 2021 "
                    "loss is the symptom. It is attractive only for a player whose difference goes beyond the label.</p>"
                    "<h4>1.2 Strategy at birth: focused differentiation</h4><p>In Porter's terms Veritas chose <b>differentiation</b> with a "
                    "<b>narrow scope</b>: a unique offer for the organic segment, at a premium. On Bowman's clock, route 5. Evidence:</p><ul>"
                    "<li><b>A unique offer</b>: 100% certified organic, the first specialised organic supermarket chain in Spain, supermarkets "
                    "instead of small mixed health shops.</li>"
                    "<li><b>A narrow target</b>: the first stores spoke to organic believers (“Veritas, organic products”) and only they came in.</li>"
                    "<li><b>Value built through knowledge</b>: staff as educators, workshops, magazine, newsletters to explain the product.</li>"
                    "<li><b>A premium price</b>: 50–100% above conventional food at the start.</li></ul>"
                    "<p>It was not cost leadership: volume was meant to <b>reduce</b> the premium (to about 20%), not to undercut. The move to "
                    "“real food for everyone” widened the scope towards broad differentiation (route 4).</p>"
                    "<h4>1.3 Entry barriers and how to protect them</h4><p>Barriers Veritas has today:</p><ul>"
                    "<li><b>Brand and trust</b>: 20 years as the pioneer, first B Corp supermarket chain in Europe, 97.6 points against 50.9.</li>"
                    "<li><b>Scale in its niche</b>: 77 stores and 24.8% of Catalonia give density in locations and logistics.</li>"
                    "<li><b>Supplier network and know-how</b>: 530 national suppliers, a good-practice manual, BPA requirements.</li>"
                    "<li><b>Own brand and production</b>: 550 own-brand references and a central kitchen.</li>"
                    "<li><b>People and customer base</b>: trained staff and an online channel that tripled in 2020.</li></ul>"
                    "<p>They are high for a new specialist but <b>low against a generalist</b>: product and price can be copied (“Carrefour could "
                    "do it tomorrow”). To protect its position, Veritas must move its difference from the product to what is hard to copy:</p><ul>"
                    "<li><b>Verifiable impact</b>: product-level traceability and published impact data, so the difference can be proved.</li>"
                    "<li><b>Locked supply</b>: long-term contracts with key producers moving to regenerative farming, exclusive to its own brand.</li>"
                    "<li><b>Switching costs</b>: advice from staff, a loyalty programme, subscriptions and a community around healthy eating.</li>"
                    "<li><b>Circular services</b> generalists do not offer: returnables, compost back to farms.</li>"
                    "<li><b>Density first</b>: defend Catalonia and grow city by city before spreading thin.</li></ul>"
                    "<p class=\"reco\">The organic label is now an entry ticket, not a barrier; Veritas's barriers are trust, suppliers and "
                    "knowledge, and it must invest in making them visible.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL at launch and in 2025; SWOT",
             stem="Taking into account the competitive environment in which Veritas operates: <b>2.1</b> Apply the PESTEL model and analyse "
                  "Veritas's environment at the moment of its launch and in 2025 (50%). <b>2.2</b> Elaborate a SWOT diagnosis of Veritas at the "
                  "current moment (50%).",
             answer="<h4>Structure</h4><p>A PESTEL table with the two moments side by side and the direction of each change, then a SWOT whose "
                    "strengths and weaknesses are internal and whose opportunities and threats come from the PESTEL and the five forces.</p>"
                    "<h4>2.1 PESTEL, 2002 against 2025</h4>" + T([
                        ["Political", "Little public support for organic farming; policy built around conventional farming.",
                         "EU Green Deal and Farm to Fork strategy, with a target of 25% of farmland organic by 2030; public action on food waste and packaging.",
                         "Opportunity"],
                        ["Economic", "Growing economy, but organic 50–100% dearer: inefficient logistics, many intermediaries.",
                         "Food inflation since 2022 makes households trade down; generalists' scale lowers organic prices; limited willingness to pay.",
                         "Threat"],
                        ["Social", "Organic seen as diet food or “hippy”; little awareness; supply scattered.",
                         "Organic is mainstream and attractive: health, animal welfare, local; but buyers do not look behind the label.",
                         "Opportunity and threat"],
                        ["Technological", "Online grocery in its infancy.",
                         "E-commerce is normal (Veritas online +200% in 2020); data, apps and traceability tools such as QR codes.",
                         "Opportunity"],
                        ["Ecological", "Low concern for climate and soil.",
                         "Climate change, water scarcity, biodiversity loss and waste: the reasons for organic and regenerative farming.",
                         "Opportunity"],
                        ["Legal", "EU organic certification rules.",
                         "Stricter EU organic regulation (applied since 2022), BPA limits in packaging, Spanish packaging and food-waste laws, EU rules "
                         "against vague green claims (2024).",
                         "Opportunity (protects the genuine), with compliance costs"],
                    ], ["Factor", "At launch (2002)", "In 2025", "For Veritas"]) +
                    "<p class=\"reco\">In 2002 the environment itself was the barrier (awareness and price); in 2025 it favours organic food and "
                    "verified impact. The threat has moved from the environment to the competition.</p>"
                    "<h4>2.2 SWOT today</h4>" + T([
                        ["<b>Strengths</b>: pioneer and leader of the specialists (9.5%, 24.8% in Catalonia); 100% organic, 6,000+ references, 550 own "
                         "brand; B Corp with 97.6 points; trained staff and a purpose culture; 100% renewable energy, −46% emissions; online channel.",
                         "<b>Weaknesses</b>: first loss in 2021; prices about 20% above conventional; small against generalists (4.2% of all organic "
                         "retail); concentrated in Catalonia; weak B scores in customers (2.8) and water (1.0); circular projects that cost money."],
                        ["<b>Opportunities</b>: a market with room (2.5% of food, 30% of German spending per head); EU push for organic farming and "
                         "rules against greenwashing; regenerative farming as the next standard; e-commerce and data; compost and waste as revenue.",
                         "<b>Threats</b>: generalists selling organic at scale and lower prices; greenwashing that confuses buyers and pushes farm "
                         "prices down; inflation and price sensitivity; new specialists and online pure players."],
                    ], ["Helpful", "Harmful"]) +
                    "<p class=\"reco\">Reading: the strengths that matter (trust, suppliers, verified impact) meet two opportunities (rules against "
                    "greenwashing, regenerative farming). The danger is the weakness on price meeting the generalists' scale.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Competing through purpose, sustainable advantage and B Corp",
             stem="Understanding the original vision with which Veritas was born, as well as the competitive environment in which it currently "
                  "finds itself: <b>3.1</b> Can a company compete through purpose and by generating a positive impact? (35%). <b>3.2</b> Can a "
                  "company like Veritas create a sustainable competitive advantage over time? (30%). <b>3.3</b> Does having a B Corp certification "
                  "make Veritas a more competitive company? (35%).",
             answer="<h4>Structure</h4><p>Each sub-question gets a clear yes or no, the condition that makes it true and the case's evidence.</p>"
                    "<h4>3.1 Competing through purpose: yes, if purpose is the business model</h4><p>Purpose says why the company exists. It "
                    "becomes a way to compete when it creates value customers pay for while it creates value for other stakeholders (shared value). "
                    "Four conditions:</p><ul>"
                    "<li><b>It is built into what is sold</b>: Veritas's impact business model is toxin reduction, because it sells only organic "
                    "food; the purpose is the product, not a campaign.</li>"
                    "<li><b>Customers value it</b>: health is the first reason to buy organic; the premium fell to about 20%, which more people accept.</li>"
                    "<li><b>It pays its way</b>: growth of 15–25% a year and profits from 2009 show it did; the failed wine-bottle scheme and the "
                    "2021 loss show that impact without a business case destroys value.</li>"
                    "<li><b>It is credible</b>: measured and verified (B Corp, integrated report).</li></ul>"
                    "<p class=\"reco\">Yes, but purpose is a source of differentiation, not a substitute for it: once rivals copy the visible part "
                    "(organic products), purpose has to show up in things they cannot copy.</p>"
                    "<h4>3.2 A sustainable advantage: yes, but not on the product</h4><p>Test the resources with VRIO (valuable, rare, hard to "
                    "imitate, organised to exploit):</p>" + T([
                        ["100% organic range", "Yes", "No", "No", "Yes", "Parity"],
                        ["Own brand (550 references)", "Yes", "Partly", "No", "Yes", "Temporary"],
                        ["Store density in Catalonia", "Yes", "Yes", "Partly", "Yes", "Temporary"],
                        ["Trust as pioneer and B Corp", "Yes", "Yes", "Yes (20 years)", "Yes", "Sustained"],
                        ["Supplier network moving to regenerative", "Yes", "Yes", "Yes (relationships)", "Partly (manual)", "Sustained if organised"],
                        ["Staff as educators, purpose culture", "Yes", "Yes", "Yes (culture)", "Partly", "Sustained if organised"],
                    ], ["Resource", "V", "R", "I", "O", "Advantage"]) +
                    "<p class=\"reco\">Yes: on trust, supplier relationships and culture, which take years to build. Not on the product or the "
                    "price, which the generalists already match. It lasts only if Veritas keeps raising the bar (from organic to regenerative).</p>"
                    "<h4>3.3 B Corp: more competitive only if it is used and explained</h4><ul>"
                    "<li><b>For</b>: external verification against greenwashing; a roadmap to improve (80.3 to 97.6 in four years); a first-mover "
                    "story (first in Europe); mission locked in the governance (10 points); appeal to talent, investors and partners.</li>"
                    "<li><b>Against</b>: few shoppers know the seal; it certifies the company, not each product; it costs time and money; any rival "
                    "can certify; and Veritas's own score shows gaps (customers 2.8, water 1.0).</li></ul>"
                    "<p class=\"reco\">The seal alone does not sell more; it makes Veritas more competitive when it is used to improve and turned "
                    "into proof customers understand. It is credibility, not an advantage by itself.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Greenwashing, purpose and ESG",
             stem="Based on the current reality of companies and their stakeholders: <b>4.1</b> Is greenwashing a real threat to companies that "
                  "want to differentiate themselves by being more sustainable and generating a positive impact? (30%). <b>4.2</b> What difference "
                  "exists between competing with purpose and competing through appearance? (30%). <b>4.3</b> What would you recommend Veritas do to "
                  "combat greenwashing practices? (40%).",
             answer="<h4>Structure</h4><p>Define greenwashing and answer with mechanisms and evidence; contrast purpose and appearance point by "
                    "point; then recommendations, each with what it changes and how to measure it.</p>"
                    "<h4>4.1 A real threat: yes</h4><p>Greenwashing is claiming an environmental or social benefit that practice does not back: "
                    "vague words, a few green products used to colour the whole shop, labels and images. It hurts the genuine firm in four ways:</p><ul>"
                    "<li><b>It erases the difference</b>: a shop that prints “bio” on its bags with a hundred organic products out of ten thousand "
                    "looks the same to a buyer who does not check.</li>"
                    "<li><b>It pushes prices down</b>: the farmers' union denounced unfair competition that lowered farm-gate prices.</li>"
                    "<li><b>It breeds distrust</b>: scandals make buyers sceptical of every claim, including true ones.</li>"
                    "<li><b>It is cheap and real impact is not</b>: returnables and renewable energy cost money; a slogan does not.</li></ul>"
                    "<p>It is also an opportunity: EU rules against vague green claims and better-informed buyers reward whoever can prove.</p>"
                    "<h4>4.2 Purpose against appearance</h4>" + T([
                        ["Where it lives", "In the business model, operations and supply chain", "In marketing and packaging"],
                        ["Scope", "The whole offer (100% organic)", "A few products or one line"],
                        ["Evidence", "Measured and verified by a third party (B Corp, integrated report)", "Vague claims and own labels"],
                        ["Trade-offs", "Accepts costs and lower margins (returnables, renewables, supplier support)", "Avoids any cost"],
                        ["Horizon", "Years; decisions consistent over time", "A campaign"],
                        ["Risk", "A durable reputation", "Backlash, fines and loss of trust when exposed"],
                    ], ["", "Competing with purpose", "Competing through appearance"]) +
                    "<p>Veritas against the chain denounced in 2022 is the case's own example.</p>"
                    "<h4>4.3 What Veritas should do</h4><ol>"
                    "<li><b>Prove, do not claim</b>: product-level traceability (a QR code with farm, practices and footprint) and specific "
                    "figures instead of adjectives (100% organic, 100% renewable, −46% emissions). Measure: share of references traceable.</li>"
                    "<li><b>Raise the bar</b>: a regenerative programme with suppliers built on the good-practice manual, so the difference keeps "
                    "moving ahead of what others can copy. Measure: share of fresh produce from regenerative farms.</li>"
                    "<li><b>Make the comparison visible, factually</b>: “everything here is organic” against a share of a range; staff, workshops "
                    "and the app explain how to read labels.</li>"
                    "<li><b>Fix its own weak spot</b>: the customer area scores 2.8 in B Corp; ethical marketing, feedback channels and customer "
                    "education raise it. Measure: the score at the next recertification.</li>"
                    "<li><b>Build alliances</b>: with farmers' unions, certifiers and other B Corps, to push the enforcement of green-claims rules "
                    "and report misleading claims.</li>"
                    "<li><b>Govern its own claims</b>: no claim without evidence, reviewed by the impact director, published in an audited report.</li></ol>"
                    "<p class=\"reco\">The best defence against greenwashing is to make impact verifiable and easy to see: what cannot be proved "
                    "can be copied.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Vertical integration",
             stem="Taking into account the business situation described in the case: <b>5.1</b> Explain what the vertical integration model is "
                  "and analyse whether Veritas's current situation fits into it or not (50%). <b>5.2</b> Identify arguments for and against greater "
                  "vertical integration in Veritas in the future, and make a recommendation with regard to that strategy (50%).",
             answer="<h4>Structure</h4><p>Define the model and its degrees, place Veritas on the chain from farm to customer, then arguments "
                    "for and against, and a recommendation.</p>"
                    "<h4>5.1 The model, and where Veritas stands</h4><p>Vertical integration means taking over successive stages of the value "
                    "system: <b>backward</b>, towards inputs (farming, processing), or <b>forward</b>, towards the customer (distribution, retail). "
                    "It can be full, partial (making part and buying the rest) or a <b>quasi-integration</b> (long-term contracts, alliances, "
                    "control without ownership). The theory: integrate when the cost of using the market (transaction costs, high when assets are "
                    "specific, uncertainty is high and exchanges are frequent) is above the cost of running the activity inside.</p>"
                    "<p>Veritas is a retailer that has integrated part of the chain:</p><ul>"
                    "<li><b>Distribution and retail</b>: its own stores, online shop and logistics; it was founded to cut out intermediaries.</li>"
                    "<li><b>Some processing</b>: a central kitchen that makes products from surplus produce, and 550 own-brand references.</li>"
                    "<li><b>Not farming or manufacturing</b>: it buys from 530 suppliers.</li>"
                    "<li><b>Quasi-integration with suppliers</b>: requirements (organic, BPA-free), a good-practice manual, visits and close work.</li></ul>"
                    "<p class=\"reco\">It fits the model only partially: integrated in distribution and retail, quasi-integrated with suppliers, "
                    "not integrated in production.</p>"
                    "<h4>5.2 More integration: for and against</h4>" + T([
                        ["Secures certified and regenerative supply that generalists now compete for",
                         "Capital: stores already cost €300,000–500,000 each, and the company lost money in 2021"],
                        ["Controls quality and traceability: proof against greenwashing",
                         "Farming is a different business: other skills, weather and crop risk"],
                        ["Captures intermediaries' margins and narrows the price gap",
                         "Less flexibility and variety: 6,000 references from 530 suppliers"],
                        ["A difference hard to copy (own regenerative products)",
                         "Conflict with the suppliers who are part of its impact story"],
                        ["Closes loops: compost from its waste back to the farms",
                         "Low transaction costs: many suppliers, standard certified products, the market works"],
                    ], ["For", "Against"]) +
                    "<p class=\"reco\">Recommendation: no full backward integration (no farms of its own), but deeper <b>quasi-integration</b>: "
                    "long-term contracts with price and volume for key fresh producers who move to regenerative farming; more own-brand products "
                    "where margin and difference are high; a compost loop sold back to suppliers; keep the central kitchen. It gains control and "
                    "proof without the capital and risk of owning the farms.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="BCG matrix and industry life cycle",
             stem="A good tool to understand Veritas's current positioning as a supermarket would be the BCG growth/market share matrix, which "
                  "could in turn be related to the industry life cycle. In the context set out in the case: <b>6.1</b> Explain (i) the purpose and "
                  "objective of the matrix; (ii) what is measured on its axes and how those variables are measured; (iii) each of its quadrants and "
                  "their characteristics (30%). <b>6.2</b> Establish which quadrant you would place Veritas in as a pioneering product against the "
                  "competition, explaining the reasons (40%). <b>6.3</b> List and briefly explain the four stages of the industry life cycle and, in "
                  "relation to the previous answer, point out which phase you believe Veritas is in, with the reasons (30%).",
             answer="<h4>Structure</h4><p>Theory of the matrix in three parts, then the placement with a number, then the life cycle and the link "
                    "between the two.</p>"
                    "<h4>6.1 The BCG matrix</h4><ul>"
                    "<li><b>Purpose</b>: a portfolio tool to decide where a company puts its money among its businesses or products, balancing "
                    "those that generate cash with those that need it.</li>"
                    "<li><b>Axes</b>: vertical, <b>market growth rate</b>, the yearly growth of the market's sales, with a cut-off around 10%. "
                    "Horizontal, <b>relative market share</b>, own share divided by the share of the largest competitor, with the cut-off at 1 "
                    "(above 1, you lead); in the classic drawing high share is on the left. Bubble size shows each business's sales.</li>"
                    "<li><b>Quadrants</b>: <b>star</b> (high growth, high share): a leader in a growing market, needs cash to keep up, invest. "
                    "<b>Cash cow</b> (low growth, high share): generates cash with little investment, harvest it to fund others. <b>Question "
                    "mark</b> (high growth, low share): needs cash and its future is open, invest selectively or leave. <b>Dog</b> (low growth, "
                    "low share): little cash and few prospects, hold or divest.</li></ul>"
                    "<h4>6.2 Veritas: a question mark today, a star in its niche until 2020</h4>" + WORK(
                        STEP("Share of the market it competes in", "Veritas against all organic retail sales in Spain (Exhibit 1).",
                             calc=["Veritas share: 106 / 2,528 = 4.2%"],
                             r="The largest grocers sell more organic food than Veritas, so its relative share is below 1.")) +
                    "<ul><li><b>Growth is high</b>: organic is 2.5% of food spending against 6–12% in neighbouring countries, and Veritas grew "
                    "15–25% a year.</li>"
                    "<li><b>Relative share is low</b> in the market that matters now, all organic food, where Carrefour, Eroski or Aldi sell more.</li>"
                    "<li><b>It consumes cash</b>: the 2021 loss and the investment needed to defend its position fit a question mark.</li></ul>"
                    "<p>As a pioneer it was a <b>star</b> while the relevant market was the specialist channel (leader with 9.5%, 24.8% in "
                    "Catalonia, profitable growth). When the generalists entered, the market widened and Veritas slid to <b>question mark</b>.</p>"
                    "<p class=\"reco\">Implication: invest selectively to win back a leading position where it can (Catalonia, verified impact) or "
                    "it will become a dog when growth slows.</p>"
                    "<h4>6.3 The industry life cycle</h4><ul>"
                    "<li><b>Introduction</b>: low sales, high prices and costs, the market must be educated, few rivals, losses.</li>"
                    "<li><b>Growth</b>: sales rise fast, rivals enter, prices fall, profits grow.</li>"
                    "<li><b>Maturity</b>: growth slows, the product standardises, competition on price, shake-out and consolidation.</li>"
                    "<li><b>Decline</b>: sales fall, firms exit or harvest.</li></ul>"
                    "<p>Spanish organic retail is in <b>late growth moving into maturity</b>. Signs of maturity: organic is mainstream, every "
                    "generalist sells it with its own brand, the price premium fell from 50–100% to 20%, product no longer differentiates, Veritas "
                    "made a loss. Signs of growth still: 2.5% of food spending and 54 € per head against 179 € in Germany.</p>"
                    "<p class=\"reco\">This matches the question mark: the market still grows, but competition has turned to scale and price, so "
                    "Veritas must lock in its difference before maturity arrives.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="MIT CISR digital business models",
             stem="Based on the digitalisation models seen in the course and Veritas's situation described in the case as of 2025: <b>7.1</b> "
                  "Explain in detail the MIT digitalisation framework and the different options contemplated within it (20%). <b>7.2</b> Perform a "
                  "diagnosis of Veritas's current situation using the dimensions of the model and justify the reasoning for the analysis (40%). "
                  "<b>7.3</b> Propose a strategic evolution for Veritas regarding this model, consistent with the competitive strategy that, in "
                  "your opinion, the company should adopt in the future (40%).",
             answer="<h4>Structure</h4><p>The grid and its four models; Veritas placed on each axis with evidence; a path with steps and "
                    "indicators, tied to the competitive strategy.</p>"
                    "<h4>7.1 The MIT CISR framework (digital business models)</h4><p>Two dimensions. <b>Knowledge of the end customer</b>: "
                    "partial (someone else owns the relationship) or complete (the firm knows who buys, what and why). <b>Business design</b>: "
                    "value chain (the firm controls a chain of its own activities and suppliers) or ecosystem (the firm coordinates a network of "
                    "partners that serve the customer). Four models:</p><ul>"
                    "<li><b>Supplier</b> (value chain, partial knowledge): sells through others; risk of becoming a commodity competing on cost.</li>"
                    "<li><b>Omnichannel</b> (value chain, complete knowledge): owns the customer relationship across physical and digital "
                    "channels; the advantage is an integrated customer experience.</li>"
                    "<li><b>Modular producer</b> (ecosystem, partial knowledge): a plug-and-play product or service that fits many ecosystems, "
                    "connected through APIs; must be best in class and efficient.</li>"
                    "<li><b>Ecosystem driver</b> (ecosystem, complete knowledge): the destination for a customer need, curating the offers of "
                    "third parties and earning from the platform and the data.</li></ul>"
                    "<p>The models to the right (complete knowledge) and up (ecosystem) tend to grow faster and earn more; moving between them "
                    "is a strategic choice.</p>"
                    "<h4>7.2 Diagnosis: an omnichannel retailer, half built</h4><ul>"
                    "<li><b>Business design: value chain.</b> Veritas controls its stores, own brand, central kitchen and logistics, and manages "
                    "530 suppliers; partners (charities, the bread beer) are suppliers of its chain, not a platform.</li>"
                    "<li><b>Customer knowledge: fairly complete.</b> It sells direct in stores and online (+200% in 2020), and talks to customers "
                    "through newsletters, emails, workshops and its magazine.</li>"
                    "<li><b>But the data is not used</b>: the case shows no loyalty programme, single customer view or personalisation.</li></ul>"
                    "<p class=\"reco\">Omnichannel by position, not yet by capability. If it does not exploit what it knows about its customers, it "
                    "slides towards a supplier-like position against generalists that have more scale and more data.</p>"
                    "<h4>7.3 The evolution: complete omnichannel, then an ecosystem for healthy, sustainable eating</h4>"
                    "<p>Competitive strategy: <b>differentiation on verified impact and expertise</b> (Bowman route 4), not price.</p><ol>"
                    "<li><b>2026–2027, complete omnichannel</b>: one customer identity across stores, web and app; a loyalty programme; "
                    "personalised offers; traceability of each product in the app; click and collect and a weekly organic box by subscription. "
                    "Indicators: share of sales from identified customers, repeat rate, online share of sales.</li>"
                    "<li><b>2028–2029, towards ecosystem driver</b>: open the platform to third parties under Veritas's curation: local organic "
                    "producers selling direct, nutritionists, cooking workshops, returnable packaging and compost exchange. Veritas's trust is what "
                    "makes others want to join. Indicators: third-party sales on the platform, active partners, revenue from services.</li></ol>"
                    "<p class=\"reco\">Not supplier or modular producer: both give up the customer relationship, which is exactly where Veritas's "
                    "difference lives.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2026-2029",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What "
                  "is your final strategic recommendation to Silvio Elías for the future of Veritas? Make a qualitative and quantitative proposal on "
                  "the future strategic plan that the company should address during the 2026–2029 period (80%). <b>8.2</b> Identify three good "
                  "practices or lessons learned presented by the guest speaker from Ferrovial during the sustainability session, which apply to "
                  "the reality in which Veritas currently finds itself (20%).",
             answer="<h4>Structure</h4><p>Recommendation first, in one sentence; then the diagnosis behind it, the plan on four axes, the numbers "
                    "with their assumptions, the targets as a scorecard, and the risks. Then the three lessons, each tied to a Veritas fact.</p>"
                    "<h4>8.1 Recommendation</h4><p class=\"reco\">Differentiate on <b>verified impact and expertise</b>, not on the organic label: "
                    "become the chain where every product can be proved, grow selectively in Spain and return to profit, with four years of "
                    "dated targets.</p>"
                    "<p><b>Diagnosis</b>: a growing but less attractive industry (generalists, price-sensitive buyers), a question mark in the BCG, "
                    "an advantage that lives in trust, suppliers and culture, and a 2021 loss.</p>"
                    "<p><b>The plan, on four axes</b>:</p><ol>"
                    "<li><b>Offer</b>: from organic to regenerative and traceable; more own brand; staff as advisers.</li>"
                    "<li><b>Channels</b>: complete omnichannel (customer identity, app, subscriptions), then an ecosystem for healthy eating.</li>"
                    "<li><b>Suppliers</b>: long-term contracts with key producers moving to regenerative farming (quasi-integration), compost loop.</li>"
                    "<li><b>Growth</b>: market penetration in Catalonia and selective market development in a few Spanish cities (Ansoff), three "
                    "openings a year, no more until margins recover.</li></ol>"
                    "<h4>The numbers</h4><p>The case gives no figures after 2021; the plan assumes 2025 sales at the 2020 level and states each "
                    "assumption.</p>" + WORK(
                        STEP("Sales per store", "2020 sales over 2020 stores.", calc=["Sales per store: 106 / 77 = 1.38 €m"]),
                        STEP("Openings and their cost", "Three stores a year for four years, at the midpoint of €300,000–500,000.",
                             calc=["New stores: 3 × 4 = 12 stores", "Store capex: 12 × 0.4 = 4.8 €m"]),
                        STEP("Sales from the new stores", "Assume each new store reaches the average once mature.",
                             calc=["New store sales: 12 × 1.38 = 16.6 €m"]),
                        STEP("Sales of the current business", "Stores and online growing 4% a year for four years, a factor of about 1.17.",
                             calc=["Current business 2029: 106 × 1.17 = 124.0 €m"]),
                        STEP("Sales and profit in 2029", "Add both; target a 3% operating margin once the plan matures.",
                             calc=["Sales 2029: 124.0 + 16.6 = 140.6 €m", "Operating profit 2029: 140.6 × 3% = 4.2 €m"],
                             r="About €141m in sales and €4m of operating profit, against a loss in 2021; €4.8m of store capex plus the digital "
                               "investment, to fund from operating cash flow and debt.")) +
                    "<h4>Targets for 2029 (balanced scorecard)</h4>" + T([
                        ["Financial", "Return to profit with growth", "Sales €106m to €141m; operating margin from a loss to 3%"],
                        ["Customers", "Trusted leader of the specialists", "Share of specialised organic retail 9.5% to 12%; 60% of sales from identified customers"],
                        ["Processes", "Provable, regenerative offer", "30% of fresh produce from regenerative farms; every own-brand product traceable"],
                        ["Learning and impact", "Impact that keeps rising", "B Corp score 97.6 to 110 (recertifications 2026 and 2029); customer area 2.8 to 8"],
                    ], ["Perspective", "Objective", "Indicator and target"]) +
                    "<p><b>Risks and milestones</b>: if like-for-like sales do not grow in 2026, stop openings and focus on margin; if the "
                    "loyalty programme does not reach 40% of sales by 2027, review the digital plan; review every year with the board.</p>"
                    "<h4>8.2 Three lessons from the Ferrovial session</h4><p>The talk is not in the material available to this page, so the "
                    "lessons must come from your own notes. A good answer names each lesson and ties it to a Veritas fact. Three lessons that "
                    "large groups usually present on sustainability, and how they apply:</p><ol>"
                    "<li><b>Start from materiality</b>: focus on the few issues that matter for the business and its stakeholders. For Veritas: "
                    "soil, toxins, waste and packaging, not everything.</li>"
                    "<li><b>Targets that are measurable, dated and tied to money</b>: science-based climate targets, executive pay and financing "
                    "linked to them. For Veritas: dated B Corp and regenerative targets, linked to managers' bonuses.</li>"
                    "<li><b>Verification and transparency</b>: a verified integrated report as the answer to scepticism. For Veritas: the best "
                    "weapon against greenwashing.</li></ol>"),
    ],
)

CASES = [VERITAS]
