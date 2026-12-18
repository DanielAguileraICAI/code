"""Course material: the teacher's class case (Termoibérica). The statement and questions are the PDF's, translated into English; model answers are written for this page."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

TERMO = dict(
    id="qz-c01", kind="course", order=1,
    title="Termoibérica: from Paterna to the world",
    toc="Termoibérica (class case)",
    top=[9, 10],
    meta="International strategy and implementation, 10 points",
    card=dict(sector="Heating and cooling", type="International strategy and implementation",
              brief="A Valencian heat-pump maker entered Mexico, Chile and Morocco at once with its Spanish model, and two years later all three operations lose money.",
              ask="Which international strategy, implementation plan and control system should the CEO bring to the board?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Termoibérica case, fictitious teaching case",
             title="Termoibérica: from Paterna to the world", sub="Case on internationalisation and strategy implementation"),
    source="The teacher's class case for 2026–27 (fictitious company), with the statement and the questions as they appear in the PDF, translated "
           "into English. The PDF numbers the questions 1–7 and 9: there is no question 8, and the integrating question has no points printed "
           "(the other seven add up to 9, so it is taken as 1 point).",
    context=[
        "<h4>1. Termoibérica: from Paterna to the world</h4>",
        "<p>Termoibérica S.A. makes air-source heat pumps and ventilation systems for homes and small buildings at its plant in Paterna "
        "(Valencia). Founded in 1987 by Vicente Soler, an engineer who started out installing air-conditioning units for hotels on the coast, the "
        "company had revenue of €184 million in 2023 with 920 employees and an operating margin of 9.8%, above the European industry average. "
        "Since 2019 it has been run by his daughter, Marta Soler, an industrial engineer with an MBA and eight years at a German heating and "
        "air-conditioning multinational.</p>",
        "<p>Termoibérica's advantage has always been twofold: a reliable, efficient product adapted to the Mediterranean climate, and a network of "
        "1,400 installers in Spain and Portugal that the company trains, certifies and keeps loyal through a points programme. 92% of sales go "
        "through those installers and through professional distributors; the brand is hardly known to end consumers. Manufacturing is concentrated "
        "in Paterna, with compressors and heat exchangers bought from Asian and European suppliers.</p>",
        "<p>In 2022 the board of directors, on which the three Soler siblings and two independent directors sit, asked Marta for a growth plan. "
        "The diagnosis was clear: the Iberian heat-pump market was growing fast thanks to European renovation subsidies, but the company already "
        "held a 23% share and the large Japanese and Chinese groups were entering with prices 20% lower. Continuing to depend on a single market "
        "was risky. The plan, approved in December 2022, set one target: by 2027, 30% of revenue should come from outside the Iberian "
        "Peninsula.</p>",
        "<p>Marta ruled out northern Europe (dominated by German and Nordic manufacturers with products for cold climates) and chose three markets "
        "where climate, language or proximity played in her favour: Mexico, Chile and Morocco. So as not to spread resources thin, the three "
        "countries would be entered in parallel during 2024, with a total budget of €28 million over three years and a project team in Paterna "
        "led by the commercial director, Jorge Ferrer, the founder's trusted right-hand man for twenty years.</p>",
        "<h4>2. Three markets, three realities</h4>",
        "<p>The project team started from one premise: the product that succeeded in Spain should succeed in any temperate climate if it was sold "
        "just as well. It was decided to export the same catalogue from Paterna, with the same installation manual translated and the same points "
        "programme for installers. Each country, however, called for a different entry mode.</p>",
        "<p><b>Mexico.</b> This was the big bet: 130 million inhabitants, a growing urban middle class and a boom in new housing in Monterrey, "
        "Guadalajara and Querétaro. To save time, Termoibérica bought 100% of Climas del Norte for €11 million, a Monterrey distributor with 60 "
        "employees and good relations with property developers. The surprises soon came. The Mexican market mainly demands cooling, not heating, "
        "and Termoibérica's flagship unit, optimised to heat in winter, turned out to be expensive and oversized. The electricity grid (127 V and "
        "60 Hz against the European 230 V and 50 Hz) forced a redesign of components and NOM certification, which took nine months. Korean and "
        "Chinese brands, manufacturing in the region itself, sold equivalent units 35% cheaper. And developers did not buy on energy efficiency "
        "but on price and delivery time: the public subsidies that had driven heat pumps in Spain did not exist.</p>",
        "<p><b>Chile.</b> A small market (19 million inhabitants), but with very demanding energy-efficiency regulation for buildings and a cold "
        "winter in the centre and south, which suited the product. The company chose its own sales subsidiary in Santiago, set up from scratch with "
        "a general manager sent from Valencia, Andrés Martí, and five local employees. The product was well received and the subsidiary got its "
        "units approved for the public programmes to replace wood-burning heaters. The problem was logistics and service: orders took between ten "
        "and fourteen weeks to arrive from Paterna, there was no stock of spare parts in the country, and Chilean installers, used to other brands, "
        "did not know the units. Sales grew, but slowly, and every breakdown without a spare part damaged the brand's reputation.</p>",
        "<p><b>Morocco.</b> An expanding construction market, two hours' flight from Valencia, with high tariffs on imported finished products but "
        "low ones on components. Entry was through a 50% joint venture with Groupe Benali, a family group from Casablanca with businesses in "
        "electrical distribution and a small assembly plant. The partner provided the plant, the permits and the sales network; Termoibérica, the "
        "technology and the components. The plan was to assemble locally and sell to developers and hotels. Disagreements arose from the first "
        "quarter: Benali wanted to launch a basic, low-cost unit under its own brand and to sell to households as well; Paterna insisted that the "
        "Termoibérica brand could not be associated with a low-end product and that the plant had to meet Spanish quality standards before "
        "producing a single unit.</p>",
        T([
            ["Entry mode", "Acquisition of a distributor (€11m)", "Own sales subsidiary", "50/50 joint venture with local assembly"],
            ["What the market buys", "Cooling, price and delivery time", "Efficient heating, demanding regulation", "New construction, hotels, price sensitivity"],
            ["Pressure for cost reduction", "Very high (Asian competitors with regional manufacturing)", "Medium", "High (tariffs on the finished product)"],
            ["Pressure for local adaptation", "High (voltage, NOM certification, use for cooling)", "Medium (approvals, service)", "High (range, brand, channel to households)"],
            ["Main obstacle in 2025", "Unsuitable and expensive product", "Logistics and after-sales service", "Conflict with the partner over brand and quality"],
        ], ["", "Mexico", "Chile", "Morocco"]),
        "<h4>3. Two years of implementation: what broke</h4>",
        "<p>At the end of 2026 the figures were far from the plan. International sales came to €21 million (10% of the group, against the 18% "
        "planned for that year) and all three operations were losing money. But what worried Marta Soler most was not the numbers; it was what "
        "she saw when she travelled.</p>",
        "<p><b>Structure.</b> The international project still depended on the commercial director for Spain, Jorge Ferrer, who managed it in "
        "his spare moments between his Iberian responsibilities. The managers of Mexico, Chile and Morocco reported to him, but decisions on "
        "product, price and quality were taken in the Paterna committees, where nobody from the subsidiaries had a voice. A request from Monterrey "
        "to make a cooling-only version took seven months to get an answer; the answer was no.</p>",
        "<p><b>Systems.</b> The ERP, the quality system and the sales dashboard had been copied as they were from Spain. Each subsidiary's targets "
        "were set in units sold, and 80% of the managers' incentives depended on that volume. In Mexico units were sold at 30% discounts to reach "
        "the figure; in Chile, the manager turned down orders he could not deliver on time and came out badly in the ranking. Every quarter the "
        "board received a two-page report with sales and margin by country, with no indicators of service, installer training or customer "
        "satisfaction. Nobody knew how many certified installers there were outside Spain.</p>",
        "<p><b>Staff and skills.</b> The three country managers were very different: in Mexico the former owner of the distributor stayed on, a "
        "good salesman but a stranger to Termoibérica's technical culture; in Chile, a Valencian expatriate with no previous experience outside "
        "Spain; in Morocco, an executive appointed by the partner. None of them had spent time in the factory or knew the installer programme that "
        "sustained the Iberian business. In Paterna, on the other hand, nobody talked about Mexican certifications, the Chilean efficiency law or "
        "the Moroccan market; the engineers saw the subsidiaries' requests as nuisances that delayed the launch of the new European range.</p>",
        "<p><b>Style and shared values.</b> Termoibérica's culture is that of a family company of engineers: a perfect product, centralised "
        "decisions, long relationships with installers. In Spain it worked because everyone was an hour from the factory. With a six-hour time "
        "difference with Monterrey and a Moroccan partner who did not understand why a basic unit was a problem, the culture turned into "
        "rigidity. At a meeting in Casablanca, Paterna's head of quality went as far as saying that he would rather not sell than sell something "
        "that was not one hundred per cent Termoibérica. The partner got up from the table.</p>",
        "<p><b>Strategy.</b> Marta realised that the company had never decided what kind of international company it wanted to be. It had been "
        "taken for granted that replicating Spain was enough. There was no answer to basic questions: do we manufacture in Paterna or close to each "
        "market? Do we keep a single catalogue or adapt it? What does headquarters decide and what does each country decide? Are the subsidiaries "
        "measured on volume, on margin or on building an installer network like the Spanish one?</p>",
        "<p>In October 2026 the Chilean manager resigned. In November, the Moroccan partner sent a formal registered notice announcing that, if "
        "the basic unit was not approved before the end of the year, it would exercise the exit clause of the joint venture.</p>",
        "<h4>4. The decision</h4>",
        "<p>The board of directors meets on 18 December 2026. The two independent directors have asked for the whole project to be reconsidered; "
        "one of the Soler siblings proposes closing Mexico and Morocco and keeping only Chile; the founder, who still attends the meetings, argues "
        "that the problem is one of people and not of strategy. At that meeting Marta Soler has to present a proposal in three parts:</p>",
        "<ol><li>An explicit international strategy: what position Termoibérica takes on the pressure for cost reduction and for local adaptation, "
        "what is standardised and what is adapted, and whether the entry modes chosen are still the right ones.</li>"
        "<li>An implementation plan: what changes in structure, systems, staff, skills, style and values are needed for that strategy to work, and "
        "what leadership the project needs.</li>"
        "<li>A control system: with which indicators the board will know, quarter by quarter, whether implementation is progressing, and when a "
        "country should be corrected or abandoned.</li></ol>",
        "<p>The target of 30% international revenue in 2027 can no longer be reached. Marta wants to propose a new one, but she knows that, unless "
        "the way of executing changes, any figure will be worth no more than the paper it is written on.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Results by country in 2026 (millions of euros)", html=T([
            ["Sales 2026", "192.0", "12.4", "6.1", "2.5"],
            ["Sales forecast in the plan for 2026", "190.0", "24.0", "9.0", "9.0"],
            ["Operating margin", "10.1%", "−8.5%", "−3.2%", "−21.0%"],
            ["Average delivery time (weeks)", "2", "6", "12", "5"],
            ["Installers certified by the company", "1,400", "35", "22", "0"],
            ["Warranty claims per 100 units", "1.1", "4.8", "2.6", "n/a"],
            ["Local staff turnover", "4%", "31%", "18%", "n/a"],
        ], ["", "Spain and Portugal", "Mexico", "Chile", "Morocco (JV, 50%)"], num=(1, 2, 3, 4))),
        dict(title="Exhibit 2. Voices of the organisation (CEO interviews, November 2026)", html=T([
            ["Manager of Mexico (former owner of Climas del Norte)", "They bought me for my network of developers and then gave me a product my "
             "developers do not want. I ask for a cooling-only unit and Valencia answers with a three-line email."],
            ["Manager of Chile (before resigning)", "Every time a customer asks me for a spare part I have to explain that it takes twelve weeks. I "
             "kept to the quality standard and was penalised in my bonus for not reaching the units."],
            ["Moroccan partner, Groupe Benali", "We provided the plant, the permits and the network. They provide the rules. A joint venture is not a franchise."],
            ["Engineering director, Paterna", "We have a new range to launch in Europe and 40 engineers. I cannot put a team on redesigning for 127 "
             "volts every time Mexico asks for something."],
            ["Jorge Ferrer, commercial director", "The international project is 10% of the business and takes 50% of my time. Someone has to work on "
             "this full time, and it is not me."],
            ["Independent director", "I do not know whether we are doing well or badly. They show me sales and margin, but I do not know whether we "
             "are building something that will last."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        dict(pts=1.5, topic="Internationalisation matrix",
             stem="Explain the internationalisation matrix (pressure for cost reduction against pressure for local adaptation) and its four strategies. Which "
                  "strategy has Termoibérica actually followed between 2024 and 2026, even though it never formulated it? Justify it with three pieces of evidence from the case.",
             answer="<h4>Structure</h4><p>Three blocks, as the question asks: (1) the matrix and its four strategies; (2) the verdict for Termoibérica; (3) three "
                    "pieces of evidence, then one line on what it implies.</p>"
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("Plan attainment by country", "Sales in 2026 as a share of the sales in the plan for 2026 (Exhibit 1, €m): the measure "
                             "of how far each operation is from the plan.",
                             f="plan attainment = sales 2026 ÷ sales in the plan for 2026",
                             calc=["Mexico   = 12.4 / 24.0 = 52%",
                                   "Chile    = 6.1 / 9.0 = 68%",
                                   "Morocco  = 2.5 / 9.0 = 28%"],
                             r="Mexico and Morocco, with high pressure on both axes, reach only 52% and 28% of the plan.")) +
                    "<h4>The matrix</h4><p>Vertical axis: pressure for cost reduction (global integration). Horizontal axis: pressure for local adaptation (responsiveness).</p><ul>"
                    "<li><b>International</b> (low, low): exploit the parent's knowledge and core competences abroad; key resources and decisions centralised; little "
                    "adaptation. Strength: leverages what made the company good at home at low adaptation cost. Limit: poor local fit, misses local ideas.</li>"
                    "<li><b>Multidomestic</b> (low cost pressure, high local): products, prices and marketing adapted country by country; decentralised. Strength: "
                    "local fit. Limits: no scale economies, hard to transfer knowledge, risk of over-adaptation.</li>"
                    "<li><b>Global standardisation</b> (high cost, low local): one standard product made at scale in the cheapest locations; centralised. Strength: "
                    "scale and experience economies. Limit: ignores local needs.</li>"
                    "<li><b>Transnational</b> (high, high): efficiency, local adaptation and learning at once; each value-chain activity sits where it works best, "
                    "some centralised, some local. Strength: the best of both. Limit: complex to coordinate.</li></ul>"
                    "<h4>Verdict and evidence</h4><p>In practice Termoibérica followed an <b>international strategy</b>: replicate the Spanish model and run it from Paterna.</p><ul>"
                    "<li><b>Same product and programme everywhere</b>: the same catalogue exported from Paterna to three different climates, the same translated "
                    "manual and the same installer points programme (“sell it the same way”).</li>"
                    "<li><b>Centralised decisions</b>: product, price and quality decided in Paterna committees where no subsidiary has a voice; the cooling-only "
                    "request from Monterrey took seven months and was refused.</li>"
                    "<li><b>Systems copied from home</b>: ERP, quality system, dashboard and unit-volume targets copied from Spain.</li></ul>"
                    "<p>It is not a global strategy: a global strategy chases scale and low-cost locations, while Termoibérica makes everything in Paterna and is 35% "
                    "more expensive than regional rivals in Mexico. Nor is it multidomestic or transnational: nothing was adapted.</p>"
                    "<p class=\"reco\">Implication: an international strategy only works where both pressures are low; Mexico and Morocco show high pressures on both "
                    "axes, which explains plan attainment of 52% and 28%.</p>"),
        dict(pts=1.5, topic="Placing the countries; strategy from 2027",
             stem="Place each of the three countries in the matrix according to the pressures described in the case and argue which international strategy "
                  "Termoibérica should adopt from 2027. State explicitly which elements you would propose to standardise (product, brand, processes, installer programme) and which to adapt in each country.",
             answer="<h4>Structure</h4><p>Place each country with the case's evidence, draw the conclusion, then a standardise/adapt table.</p>"
                    "<h4>Placement</h4><ul>"
                    "<li><b>Mexico: high cost, high local.</b> Regional Asian makers 35% cheaper and developers who buy on price and delivery; 127 V / 60 Hz, NOM "
                    "certification and demand for cooling rather than heating.</li>"
                    "<li><b>Morocco: high cost, high local.</b> Tariffs on finished goods and price-sensitive buyers; the partner wants a basic range, its own brand "
                    "and a channel to households.</li>"
                    "<li><b>Chile: medium, medium.</b> The product fits (cold winters, demanding efficiency rules); what needs adapting is approvals and service.</li></ul>"
                    "<h4>Strategy from 2027</h4><p>A <b>transnational</b> strategy: keep what is a global asset and adapt what the markets demand. Standardising "
                    "everything has already failed; adapting everything would destroy the scale of a €213m company.</p>"
                    + T([
                        ["Core platform (compressor and exchanger modules, controls)", "Standardise", "Standardise", "Standardise"],
                        ["Brand promise and quality standards", "Standardise", "Standardise", "Standardise for the Termoibérica brand; a second brand for the basic unit"],
                        ["Installer certification programme (the VRIO asset)", "Standardise the method, local trainers", "Standardise", "Standardise"],
                        ["Range", "Adapt: cooling-only or reversible unit for 127 V", "Keep the current range", "Adapt: basic unit, assembled locally"],
                        ["Sourcing and assembly", "Adapt: regional components or assembly to close the 35% gap", "Ship from Paterna", "Local assembly from kits (low tariffs on components)"],
                        ["Price, channel and service", "Adapt to developers", "Adapt: spare-parts stock in Santiago, local service", "Adapt: hotels and developers; households under the second brand"],
                    ], ["Element", "Mexico", "Chile", "Morocco"]) +
                    "<p class=\"reco\">Recommendation: transnational, organised by region (an Americas hub for Mexico and Chile), with headquarters owning the platform, "
                    "brand, quality and installer method and each country owning range variants, price, channel and service.</p>"),
        dict(pts=1, topic="Entry modes",
             stem="Compare the three entry modes chosen (acquisition, own subsidiary, joint venture) in terms of control, resource commitment, speed and risk. Was "
                  "the entry mode right in each country? Propose, if appropriate, an alternative mode for one of them and justify it.",
             answer="<h4>Comparison</h4>" + T([
                 ["Acquisition (Mexico)", "High", "High (€11m upfront)", "Fast: a network on day one", "High: paying for assets that may not fit; integration"],
                 ["Own subsidiary (Chile)", "Total", "Medium", "Slow: built from scratch", "Medium-high: all risk is yours, but small"],
                 ["50/50 JV (Morocco)", "Shared: deadlock risk", "Medium", "Medium-fast: partner's plant and permits", "Partner conflict, leakage of know-how"],
             ], ["Mode", "Control", "Commitment", "Speed", "Risk"]) +
                    "<h4>Assessment</h4><ul><li><b>Mexico</b>: the acquisition bought speed and a developer network, but it was premature: €11m for a channel with no product that "
                    "fits. The mode is not the main problem; the product is.</li>"
                    "<li><b>Chile</b>: a subsidiary suits a small, regulated market where brand and service control matter. The failure is logistics (12 weeks), not the mode: keep it.</li>"
                    "<li><b>Morocco</b>: a JV made sense for tariffs and permits, but 50/50 without an agreed scope (brand, range, customers) builds in deadlock; "
                    "the partner has the exit clause.</li></ul>"
                    "<p class=\"reco\">Alternative for Morocco: turn the JV into a <b>supply and licence agreement</b>. The partner launches its basic unit under its "
                    "own brand with Termoibérica components and pays a royalty; Termoibérica keeps its brand for hotels and developers and sells components, which "
                    "enter with low tariffs. It removes the deadlock, protects the brand and keeps a foothold with little capital.</p>"),
        dict(pts=2, topic="McKinsey 7S",
             stem="Apply the McKinsey 7S model to Termoibérica's international project. For each S, state what is failing or misaligned with the strategy, with "
                  "evidence from the case, and say which of the seven you consider the weakest link and why.",
             answer="<h4>Structure</h4><p>One line per S with its evidence (hard S first: strategy, structure, systems; then soft: shared values, style, staff, skills), then the weakest link.</p>"
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Strategy</b>: never decided what kind of international company to be; it assumed replicating Spain was enough (Q1).</li>"
                    "<li><b>Structure</b>: international run part-time by Spain's commercial director (“10% of the business, 50% of my time”); decisions in Paterna "
                    "committees with no subsidiary voice; seven months to answer the cooling-only request.</li>"
                    "<li><b>Systems</b>: ERP, quality and dashboard copied from Spain; targets in units and 80% of bonus on volume, which pushed 30% discounts in Mexico "
                    "(margin −8.5%) and penalised Chile for protecting service; board sees only sales and margin; nobody counts installers abroad.</li>"
                    "<li><b>Shared values</b>: “perfect product, centralised decisions” turned into rigidity abroad: “rather not sell than sell something not 100% Termoibérica”; the partner walked out.</li>"
                    "<li><b>Style</b>: centralised and top-down; the founder still frames it as a people problem; no dialogue with subsidiaries or partner.</li>"
                    "<li><b>Staff</b>: mismatched country managers (a seller outside the technical culture, an expatriate with no experience abroad, a partner "
                    "appointee); turnover 31% in Mexico and 18% in Chile; Chile's manager resigned.</li>"
                    "<li><b>Skills</b>: the Iberian core skill (building an installer network) was not transferred: 35, 22 and 0 certified installers against 1,400 at "
                    "home; Paterna lacks regulatory knowledge of the new markets; engineering capacity is tied to the European range.</li></ul>"
                    "<h4>Weakest link</h4><p class=\"reco\"><b>Strategy</b>: because nobody decided what success abroad meant, every other S was copied from Spain by "
                    "default (structure, systems, staff). Systems are the most urgent symptom to fix, because the volume bonus actively pushes against the strategy; "
                    "shared values are the slowest to change.</p>"),
        dict(pts=1.5, topic="Balanced Scorecard",
             stem="Design a Balanced Scorecard for Termoibérica's international business: for each of the four perspectives (financial, customers, internal "
                  "processes, learning and growth) propose a strategic objective and two indicators with their 2027 target. Explain how the perspectives are causally "
                  "linked (strategy map) and which problem of the current incentive system your proposal fixes.",
             answer="<h4>Scorecard</h4>" + T([
                 ["Financial", "Profitable international growth", "International sales ≥ €28m (2026: €21m); operating margin abroad ≥ −2% (2026: −8.4%)"],
                 ["Customers", "Installers and customers who trust the brand abroad", "Certified installers abroad ≥ 150 (2026: 57); warranty claims ≤ 2.0 per 100 units (Mexico 4.8)"],
                 ["Internal processes", "Serve fast with a product that fits", "Lead time in Chile ≤ 4 weeks (12) with spare-parts fill rate ≥ 95%; cooling-only unit for Mexico launched by Q3 2027"],
                 ["Learning and growth", "Local teams that know the Termoibérica model", "Local staff turnover ≤ 15% (Mexico 31%); 100% of country managers and trainers certified in Paterna"],
             ], ["Perspective", "Objective", "Indicators and 2027 targets"]) +
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("International sales 2026", "Sales of the three countries abroad (Exhibit 1, €m), and the growth the 2027 target "
                             "asks for.",
                             calc=["sales abroad 2026 = 12.4 + 6.1 + 2.5 = 21.0 €m",
                                   "growth to target  = 28 / 21.0 − 1 = 33%"]),
                        STEP("Operating margin abroad 2026", "Operating profit of each country (operating margin × sales), added up and divided by "
                             "the sales abroad.",
                             f="margin abroad = sum of operating profits ÷ sales abroad",
                             calc=["Mexico   = −8.5% × 12.4 = −1.054 €m",
                                   "Chile    = −3.2% × 6.1 = −0.195 €m",
                                   "Morocco  = −21.0% × 2.5 = −0.525 €m",
                                   "profit   = −1.054 − 0.195 − 0.525 = −1.774 €m",
                                   "margin   = −1.774 / 21.0 = −8.4%"],
                             r="The international business lost €1.8m in 2026, a margin of −8.4%."),
                        STEP("Certified installers abroad 2026", "Installers certified by the company in each country (Exhibit 1).",
                             calc=["installers = 35 + 22 + 0 = 57"]),
                        STEP("Weights of the new bonus", "The four weights of the example must add up to the whole bonus.",
                             calc=["weights = 30% + 20% + 25% + 25% = 100%"])) +
                    "<h4>Strategy map</h4><p>Trained, stable local teams and dedicated engineering (learning) → fast service, a fitting product and certified installers "
                    "(processes) → installers who recommend the brand and fewer claims (customers) → sales at healthy prices and positive margin (financial).</p>"
                    "<p class=\"reco\">Incentive fix: today 80% of the bonus rides on units, so managers buy volume with discounts (Mexico −30%) and are punished for "
                    "protecting service (Chile). Pay instead on a balanced mix, e.g. 30% margin, 20% sales, 25% certified installers and claims, 25% lead time and "
                    "customer satisfaction.</p>"),
        dict(pts=1, topic="Leadership and governance",
             stem="Analyse the role of leadership in the implementation: what failed in the project's leadership (CEO, commercial director, country managers, "
                  "board)? Propose a governance structure for the international business (who leads it, who they report to, what headquarters decides and what each "
                  "country decides) and justify the profile of the person who should run it.",
             answer="<h4>What failed</h4><ul><li><b>CEO</b>: delegated a strategic bet to a part-time manager and never made the strategy explicit.</li>"
                    "<li><b>Commercial director</b>: no time, Spain first, and a gatekeeper between subsidiaries and Paterna.</li>"
                    "<li><b>Country managers</b>: wrong profiles and no authority over product or price.</li>"
                    "<li><b>Board</b>: approved a 30% target with no implementation plan and reads only sales and margin.</li></ul>"
                    "<h4>Governance</h4><p>Create an <b>International division</b> led by a full-time international director reporting to the CEO and sitting on the "
                    "management committee; the country managers report to this director. A monthly international committee with engineering, operations and quality, "
                    "plus a dedicated engineering cell for the regional variants. Headquarters decides platform and technology, brand, quality standards, the "
                    "installer method and capital allocation; each country decides range variants within the platform, price, channel, local hiring and service.</p>"
                    "<p class=\"reco\">Profile: an experienced international general manager from HVAC or industrial equipment who has run subsidiaries in Latin America, "
                    "knows installer channels, has technical credibility with Paterna's engineers and a participative, transformational style able to change a "
                    "centralised culture without losing its quality.</p>"),
        dict(pts=0.5, topic="Theory: planning and control systems",
             stem="Define the concept of planning and control systems and explain, with an example from the case, how a badly designed control system can push the organisation "
                  "into behaviour that goes against the strategy.",
             answer="<p><b>Definition.</b> The formal processes that translate the strategy into objectives, budgets and targets for each responsibility centre, "
                    "measure actual performance against them and trigger corrections: plan → execute → measure → correct. Incentives are tied to them.</p>"
                    "<p><b>Example.</b> Subsidiaries were measured on units and 80% of the bonus depended on volume, while the strategy needed margin, service and an "
                    "installer network. Mexico gave 30% discounts to hit the number (margin −8.5%); Chile's manager, who protected service by refusing orders he could "
                    "not deliver, was penalised and resigned. What gets measured is what gets done.</p>"),
        dict(pts=1, topic="Integrating question: proposal to the board",
             stem="<b>Integrating question.</b> You are Marta Soler. Write, in one page, the proposal you will take to the board on 18 December: international strategy, three immediate "
                  "implementation decisions (including the answer to the Moroccan partner), the new international revenue target for 2028 and the five indicators "
                  "on which you will ask the board to assess you each quarter.",
             answer="<h4>Structure</h4><p>Answer first, then the four blocks the question lists. One page means short paragraphs, numbers and no theory repetition.</p>"
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("Plan attainment and loss abroad", "Sales 2026 against the plan, and the operating loss of the three countries "
                             "(Exhibit 1, €m).",
                             f="plan attainment = sales 2026 ÷ sales in the plan for 2026",
                             calc=["Mexico  = 12.4 / 24.0 = 52%",
                                   "Chile   = 6.1 / 9.0 = 68%",
                                   "Morocco = 2.5 / 9.0 = 28%",
                                   "",
                                   "loss    = 8.5% × 12.4 + 3.2% × 6.1 + 21.0% × 2.5",
                                   "loss    = 1.054 + 0.195 + 0.525 = 1.774 €m a year"],
                             r="Abroad we reached 52%, 68% and 28% of the plan and lose about €1.8m a year."),
                        STEP("International revenue target for 2028", "Mexico, Chile and Morocco add up to the target; its weight in the group "
                             "assumes that Iberia (€192m in 2026) grows 4% a year for two years.",
                             calc=["target 2028    = 24 + 12 + 4 = 40 €m",
                                   "Iberia 2028    = 192 × 1.04 × 1.04 = 207.7 €m",
                                   "group 2028     = 207.7 + 40 = 247.7 €m",
                                   "share abroad   = 40 / 247.7 = 16.1%"],
                             r="International revenue of €40m, about 16% of a group of €248m.")) +
                    "<h4>Model proposal</h4><p><b>Diagnosis in one line.</b> We sold 52%, 68% and 28% of plan abroad and lose €1.8m a year there because we exported "
                    "the Spanish model without deciding what kind of international company we are; it is a strategy and execution problem, not only people.</p>"
                    "<p><b>Strategy.</b> Transnational with an Americas focus: one platform, brand, quality standard and installer programme; range, sourcing, price and "
                    "service adapted per country. We keep Mexico and Chile and restructure Morocco.</p>"
                    "<p><b>Three immediate decisions.</b> (1) Appoint a full-time international director reporting to me, with a dedicated engineering cell of four "
                    "engineers. (2) Replace the volume bonus and the two-page report with a balanced scorecard from Q1 2027. (3) Morocco: we will not launch a low-end "
                    "unit under our brand; we offer the partner a supply and licence agreement for its own-brand basic unit using our components; if it refuses, we "
                    "exercise the exit clause and supply components only. In parallel: spare-parts stock in Santiago within six months and a cooling-only unit for Mexico by Q3 2027.</p>"
                    "<p><b>New target.</b> International revenue of <b>€40m in 2028</b> (Mexico 24, Chile 12, Morocco components and royalties 4), about 16% of a "
                    "€248m group (assuming Iberia grows 4% a year, to about €208m), with the international operating margin at break-even or better. 30% stays the long-term ambition, not a date.</p>"
                    "<p class=\"reco\"><b>Five quarterly indicators:</b> international sales and operating margin by country; certified installers abroad; lead time "
                    "and spare-parts fill rate; warranty claims per 100 units; local staff turnover. If a country misses margin and installer targets for four quarters "
                    "in a row, we bring an exit proposal.</p>"),
    ],
)


CASES = [TERMO]
