"""Course material: the teacher's class case (Termoibérica), the class cases with their discussion questions, the slide questions,
plus a theory quick-check (new). Statements are summarised and translated; model answers are written for this page."""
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
    source="The teacher's class case for 2026–27, in exam format (fictional company). Summarised and translated for this page; the exhibits keep the "
           "original figures. The PDF numbers the questions 1–7 and 9: there is no question 8, and the integrating question has no points printed "
           "(the other seven add up to 9, so it is taken as 1 point).",
    context=[
        "<p><b>1. The company.</b> Termoibérica makes air-source heat pumps and ventilation units for homes and small buildings at its plant "
        "in Paterna (Valencia). Founded in 1987, it sold €184m in 2023 with 920 employees and a 9.8% operating margin, above the European industry average. "
        "The founder's daughter, an industrial engineer with an MBA and eight years at a German HVAC multinational, has been CEO since 2019.</p>",
        "<p>Its advantage has always been twofold: a reliable, efficient product designed for the Mediterranean climate, and a network of <b>1,400 installers</b> "
        "in Spain and Portugal that the company trains, certifies and keeps loyal with a points programme. 92% of sales go through these installers and "
        "professional distributors; end consumers hardly know the brand. Manufacturing is concentrated in Paterna, with compressors and heat exchangers "
        "bought from Asian and European suppliers.</p>",
        "<p><b>2. The 2022 plan.</b> The Iberian heat-pump market was growing fast on EU renovation subsidies, but Termoibérica already held a 23% share and "
        "Japanese and Chinese groups were entering with prices 20% lower. In December 2022 the board (three founding-family siblings and two independent "
        "directors) approved a target: <b>30% of revenue from outside Iberia by 2027</b>. Northern Europe was ruled out (German and Nordic makers, cold-climate "
        "products). Mexico, Chile and Morocco were chosen for climate, language or proximity, entered in parallel during 2024 with a €28m budget over three "
        "years and a project team in Paterna led by the commercial director, the founder's right-hand man for twenty years.</p>",
        "<p><b>3. Three markets.</b> The team assumed that the product that won in Spain would win in any temperate climate if sold the same way: the same "
        "catalogue exported from Paterna, the same translated installation manual and the same installer points programme. Each country needed a different "
        "entry mode (Exhibit 2).</p>",
        "<ul><li><b>Mexico</b>, the big bet: Termoibérica bought 100% of a Monterrey distributor (60 staff, good links with property developers) for €11m. The market "
        "wants cooling, not heating, so the flagship unit was expensive and oversized; the 127 V / 60 Hz grid forced a redesign and NOM certification (nine "
        "months); Korean and Chinese brands making in the region sell equivalent units 35% cheaper; developers buy on price and delivery time; there are no subsidies.</li>"
        "<li><b>Chile</b>: a small market (19 million people) with demanding energy-efficiency rules and cold winters that fit the product. Own sales subsidiary "
        "in Santiago, set up from scratch with a general manager sent from Valencia and five local staff. The units were approved for public wood-stove "
        "replacement programmes, but orders took 10 to 14 weeks to arrive from Paterna, there was no spare-parts stock in the country and Chilean installers did not know the units.</li>"
        "<li><b>Morocco</b>: a construction boom two hours from Valencia, with high tariffs on imported finished goods and low ones on components. 50/50 joint "
        "venture with a Casablanca family group that owns electrical distribution and a small assembly plant: the partner brings the plant, permits and sales "
        "network; Termoibérica the technology and components. From the first quarter they disagreed: the partner wanted a basic low-cost unit under its own "
        "brand, sold to households too; Paterna refused to link its brand to a low-end product and demanded Spanish quality standards before producing a single unit.</li></ul>",
        "<p><b>4. Two years of implementation: what broke.</b> By the end of 2026 international sales were €21m (10% of the group against 18% planned for that "
        "year) and all three operations were losing money.</p>",
        "<ul><li><b>Structure.</b> The international project still depended on Spain's commercial director, who ran it part-time. The three country managers "
        "reported to him, but product, price and quality decisions were taken in Paterna committees where no subsidiary had a voice. A request from Monterrey "
        "for a cooling-only version took seven months to get an answer: no.</li>"
        "<li><b>Systems.</b> ERP, quality system and sales dashboard were copied from Spain. Subsidiary targets were set in units sold and 80% of the managers' "
        "bonus depended on volume: Mexico sold with 30% discounts to hit the number; Chile's manager turned down orders he could not deliver on time and ranked "
        "badly. Each quarter the board got a two-page report with sales and margin by country, with no service, installer-training or customer-satisfaction "
        "indicators. Nobody knew how many certified installers there were outside Spain.</li>"
        "<li><b>Staff and skills.</b> Mexico kept the distributor's former owner (a good seller, foreign to the technical culture); Chile had a Valencian "
        "expatriate with no previous experience abroad; Morocco a manager appointed by the partner. None had been through the factory or knew the installer "
        "programme that sustains the Iberian business. In Paterna nobody knew about Mexican certification, Chilean efficiency law or the Moroccan market; "
        "engineers saw subsidiary requests as distractions from launching the new European range.</li>"
        "<li><b>Style and shared values.</b> A family firm of engineers: perfect product, centralised decisions, long relationships with installers. It worked "
        "when everyone was an hour from the factory; six time zones from Monterrey and with a partner who did not see why a basic unit was a problem, culture "
        "turned into rigidity. At a meeting in Casablanca, Paterna's head of quality said he would rather not sell than sell something not 100% Termoibérica. The partner left the table.</li>"
        "<li><b>Strategy.</b> The CEO realised that the company had never decided what kind of international company it wanted to be: manufacture in Paterna or "
        "near each market? One catalogue or adapted ones? What does headquarters decide and what does each country decide? Measure subsidiaries on volume, on "
        "margin or on building an installer network like the Spanish one?</li></ul>",
        "<p>In October 2026 the Chilean general manager resigned. In November the Moroccan partner announced it would exercise the JV exit clause unless the "
        "basic unit was approved by year-end.</p>",
        "<p><b>5. The decision.</b> The board meets on 18 December 2026. The independent directors want the whole project reconsidered; one sibling proposes "
        "closing Mexico and Morocco and keeping only Chile; the founder, who still attends, says the problem is people, not strategy. The CEO must bring a "
        "three-part proposal: (1) an explicit international strategy (position on cost and local-adaptation pressures, what to standardise and what to adapt, "
        "whether the entry modes still fit); (2) an implementation plan (structure, systems, staff, skills, style and values, and the leadership the project "
        "needs); (3) a control system (the indicators that tell the board each quarter whether implementation is on track, and when to correct or exit a "
        "country). The 30% target for 2027 is out of reach; she wants a new one, knowing that without changing how they execute any number is meaningless.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Results by country, 2026 (€m)", html=T([
            ["Sales 2026", "192.0", "12.4", "6.1", "2.5"],
            ["Sales in the plan for 2026", "190.0", "24.0", "9.0", "9.0"],
            ["Operating margin", "10.1%", "−8.5%", "−3.2%", "−21.0%"],
            ["Average lead time (weeks)", "2", "6", "12", "5"],
            ["Installers certified by the company", "1,400", "35", "22", "0"],
            ["Warranty claims per 100 units", "1.1", "4.8", "2.6", "n/a"],
            ["Local staff turnover", "4%", "31%", "18%", "n/a"],
        ], ["", "Spain and Portugal", "Mexico", "Chile", "Morocco (JV, 50%)"], num=(1, 2, 3, 4))),
        dict(title="Exhibit 2. The three entries (from the case)", html=T([
            ["Entry mode", "Acquisition of a distributor (€11m)", "Own sales subsidiary", "50/50 JV with local assembly"],
            ["What the market buys", "Cooling, price and delivery time", "Efficient heating, demanding regulation", "New construction and hotels, price-sensitive"],
            ["Pressure for cost reduction", "Very high (Asian rivals making in the region)", "Medium", "High (tariffs on finished goods)"],
            ["Pressure for local adaptation", "High (voltage, NOM certification, cooling use)", "Medium (approvals, service)", "High (range, brand, channel to households)"],
            ["Main obstacle in 2025", "Product unsuitable and expensive", "Logistics and after-sales service", "Conflict with the partner over brand and quality"],
        ], ["", "Mexico", "Chile", "Morocco"])),
        dict(title="Exhibit 3. Voices of the organisation (CEO interviews, November 2026, paraphrased)", html=T([
            ["Mexico manager (former owner of the distributor)", "They bought me for my developer network and then gave me a product my developers do not want. I ask for a cooling-only unit and get a three-line email from Valencia."],
            ["Chile manager (before resigning)", "Every spare part takes twelve weeks. I met the quality standard and was penalised in my bonus for missing the units."],
            ["Moroccan partner", "We brought the plant, the permits and the network. They set the rules. A joint venture is not a franchise."],
            ["Engineering director, Paterna", "We have a new range to launch in Europe and 40 engineers. I cannot put a team on redesigning for 127 volts every time Mexico asks."],
            ["Commercial director", "International is 10% of the business and 50% of my time. Someone has to do this full time, and it is not me."],
            ["Independent director", "I do not know whether we are doing well or badly. They show me sales and margin, not whether we are building something that lasts."],
        ], ["Who", "What they said"])),
    ],
    questions=[
        dict(pts=1.5, topic="Internationalisation matrix",
             stem="Explain the internationalisation matrix (pressure for cost reduction against pressure for local adaptation) and its four strategies. Which "
                  "strategy has Termoibérica actually followed in 2024–2026, even though it never formulated it? Justify it with three pieces of evidence from the case.",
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
                  "Termoibérica should adopt from 2027. State which elements you would standardise (product, brand, processes, installer programme) and which you would adapt in each country.",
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
             stem="Define planning and control systems and explain, with an example from the case, how a badly designed control system can push the organisation "
                  "into behaviour that goes against the strategy.",
             answer="<p><b>Definition.</b> The formal processes that translate the strategy into objectives, budgets and targets for each responsibility centre, "
                    "measure actual performance against them and trigger corrections: plan → execute → measure → correct. Incentives are tied to them.</p>"
                    "<p><b>Example.</b> Subsidiaries were measured on units and 80% of the bonus depended on volume, while the strategy needed margin, service and an "
                    "installer network. Mexico gave 30% discounts to hit the number (margin −8.5%); Chile's manager, who protected service by refusing orders he could "
                    "not deliver, was penalised and resigned. What gets measured is what gets done.</p>"),
        dict(pts=1, topic="Integrating question: proposal to the board",
             stem="You are the CEO. Write, in one page, the proposal you will take to the board on 18 December: international strategy, three immediate "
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

MCD = dict(
    id="qz-c02", kind="course", order=2,
    title="McDonald's: the external environment and its international strategy",
    toc="McDonald's (class case)",
    top=[3, 9, 6],
    meta="External analysis, competitive position, international strategy, 10 points",
    card=dict(sector="Fast food", type="External analysis and international strategy",
              brief="The world's largest restaurant chain, almost all franchised, saw like-for-like sales fall as customers wanted healthier food and fast-casual chains and delivery apps grew.",
              ask="Which trends threaten its advantage, and does its international strategy work?"),
    source="The class case of module 2. The three discussion questions are the course's; the case text itself is a copyrighted business-school case and is "
           "not reproduced. The context below uses only widely known public facts; points were added here for practice.",
    context=[
        "<p><b>Context (public facts).</b> McDonald's is the largest restaurant chain in the world by sales, with around 40,000 restaurants in over 100 "
        "countries, roughly 95% of them run by franchisees. The company earns mainly from rents and royalties paid by franchisees, and it owns or leases much "
        "of the real estate under its restaurants. Its advantage rests on scale in purchasing and advertising, a highly standardised operating system, "
        "prime locations and one of the most valuable brands in the world.</p>",
        "<p>In the mid-2010s comparable sales fell for several years. Customers were shifting towards healthier and fresher food, “fast casual” chains "
        "offered better perceived quality at slightly higher prices, coffee chains and convenience stores competed for breakfast and snacks, and delivery "
        "apps began to change how people buy food. The company answered with a turnaround: a simpler menu, all-day breakfast in the US, more refranchising, "
        "kiosks and a mobile app, and delivery partnerships.</p>",
        "<p>Abroad, the core menu and the operating system are the same everywhere, but menus are adapted (no beef in India, local burgers and desserts in "
        "Asia and Europe) and most supplies are sourced locally.</p>",
    ],
    questions=[
        dict(pts=3.5, topic="PESTEL: the trends that matter",
             stem="Which trends in McDonald's external environment will have the greatest impact on its ability to maintain its competitive advantage?",
             answer="<h4>Structure</h4><p>A PESTEL, but only the factors that touch the sources of the advantage (scale, standardisation, locations, brand, "
                    "franchise model), each with its direction (opportunity or threat) and its impact. Finish with the two or three that matter most.</p>"
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Sociocultural (threat, high)</b>: health and freshness trends, concern about obesity and ultra-processed food; younger customers value "
                    "authenticity and customisation. It erodes the brand and the value of a standard menu.</li>"
                    "<li><b>Technological (opportunity and threat, high)</b>: delivery platforms, apps, kiosks and data-driven loyalty. Scale lets McDonald's invest "
                    "more than rivals; but aggregators take 15–30% commissions and own the customer relationship.</li>"
                    "<li><b>Economic (mixed, medium)</b>: in downturns value seekers trade down to McDonald's (opportunity); wage and food-cost inflation squeeze "
                    "franchisee margins (threat), and a strong dollar cuts reported foreign earnings.</li>"
                    "<li><b>Legal and political (threat, medium)</b>: minimum-wage rises, labelling and sugar taxes, advertising limits to children, joint-employer rules for franchises.</li>"
                    "<li><b>Ecological (threat, medium)</b>: packaging waste, beef's carbon footprint and sustainable sourcing pressure from regulators and investors.</li></ul>"
                    "<p class=\"reco\">Conclusion: the trends with the greatest impact are the <b>sociocultural</b> shift to healthier, fresher food and the "
                    "<b>technological</b> shift to digital ordering and delivery; both attack the core of the advantage (a standard menu sold through physical "
                    "restaurants). McDonald's must refresh the menu and own its digital channel (app and loyalty) rather than depend on aggregators.</p>"),
        dict(pts=3, topic="Competitive position",
             stem="How is McDonald's positioned vis-à-vis its main competitors?",
             answer="<h4>Structure</h4><p>Name the rivals by strategic group, place McDonald's on price and perceived quality, then judge its generic strategy "
                    "and where the pressure comes from (five forces).</p>"
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Strategic groups</b>: global burger chains (Burger King, Wendy's), chicken and other quick-service chains (KFC, Subway), fast-casual "
                    "chains (higher price, fresher image), coffee chains and convenience stores (breakfast and snacks), and delivery-led virtual brands.</li>"
                    "<li><b>Position</b>: the leader of quick-service on scale, convenience and price; a <b>cost leader with brand parity</b>: low price thanks to purchasing "
                    "and operating scale, while the brand and locations keep it close to rivals on perceived value. It loses on perceived food quality against fast casual.</li>"
                    "<li><b>Five forces</b>: rivalry high (many chains, low switching costs); substitutes high (fast casual, delivery, supermarkets, eating at home); "
                    "buyers individually weak but price-sensitive; suppliers weak against McDonald's scale; new entrants find it hard to match the real estate and brand, "
                    "but virtual brands enter cheaply through delivery apps.</li></ul>"
                    "<p class=\"reco\">Conclusion: strong on cost, convenience and reach, weaker on perceived quality and health. Its position is sustainable if it "
                    "keeps the cost advantage and closes the quality gap enough (fresh beef, menu simplification) to stop losing customers to fast casual.</p>"),
        dict(pts=3.5, topic="International strategy",
             stem="What international strategy does McDonald's employ? Is it effective? How?",
             answer="<h4>Structure</h4><p>Place it in the internationalisation matrix with evidence on each axis, then judge effectiveness with results and limits.</p>"
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Cost pressure: high.</b> Quick-service is a low-margin, price-driven business: global purchasing, standard processes and equipment, and "
                    "global marketing keep costs down.</li>"
                    "<li><b>Local adaptation: medium.</b> Core products and the operating system are standard, but menus adapt to religion, taste and price level "
                    "(no beef in India, local items in Asia and Europe), supplies are sourced locally and franchisees are local business people.</li>"
                    "<li>So McDonald's follows a <b>transnational</b> strategy (“think global, act local”): a global platform (brand, operating system, core menu, "
                    "real-estate model) with local adaptation at the edges and ideas that travel between countries.</li></ul>"
                    "<h4>Effectiveness</h4><p>Effective: the franchise and real-estate model lets it grow with franchisees' capital, standardisation protects the "
                    "brand promise in every country, and local menus and suppliers reduce the CAGE distance (cultural and administrative). The limits: complexity "
                    "(menu proliferation slowed service before the turnaround), exposure to local politics and brand boycotts, and dependence on franchisees' profitability.</p>"
                    "<p class=\"reco\">Verdict: effective, because it standardises what creates scale and adapts only what customers notice; keep the core global and "
                    "let countries add a limited, data-tested local menu.</p>"),
    ],
)

BULLI = dict(
    id="qz-c03", kind="course", order=3,
    title="elBulli: purpose, strategy levels and stakeholders",
    toc="elBulli (class case)",
    top=[2, 1],
    meta="Strategy basics, mission and stakeholders, 10 points",
    card=dict(sector="Fine dining", type="Strategy basics and stakeholders",
              brief="Ferran Adrià's restaurant, voted the world's best several times, lost money, lived off books, consulting and licences, and finally became a foundation.",
              ask="Is elBulli a business, what is its strategy at each level, and where should it go?"),
    source="The class case of module 1: the questions are the ones the intro deck asks about elBulli; points were added here for practice. The context uses "
           "widely reported public facts.",
    context=[
        "<p><b>Context (public facts).</b> elBulli was the restaurant of chef Ferran Adrià at Cala Montjoi (Roses, Catalonia). It held three Michelin stars and "
        "was named the best restaurant in the world five times in the 2000s. It opened only around six months a year, for dinner, serving a long tasting "
        "menu to roughly 8,000 diners a season, against a widely reported million or more reservation requests. The other half of the year the team worked "
        "in a creative workshop in Barcelona, developing hundreds of new dishes and documenting them.</p>",
        "<p>The restaurant itself was widely reported to lose money; the brand was sustained by other activities: books and catalogues, consulting for food "
        "companies, licensing, catering, a hotel and fast-food concepts. In 2011 the restaurant closed and turned into a foundation devoted to culinary creativity and innovation.</p>",
    ],
    questions=[
        dict(pts=2, topic="Where are we now?",
             stem="Where is elBulli now? Why is it the best restaurant in the world, and what are its challenges?",
             answer="<h4>Structure</h4><p>Situation analysis: internal (what makes it unique) and external (what is changing), ending in the challenges.</p>"
                    "<h4>Analysis</h4><ul><li><b>Why the best</b>: a capability for radical culinary innovation (new techniques, a new menu every season), a "
                    "creative process separated from service (six months of workshop), a team and a chef with unmatched reputation, and a unique experience. In VRIO "
                    "terms the creative capability is valuable, rare, hard to imitate (tacit, path-dependent, socially complex) and organised by the workshop.</li>"
                    "<li><b>Challenges</b>: the restaurant loses money (8,000 covers a season cannot pay a large creative team); dependence on one chef; the pressure "
                    "to keep surprising every year; imitation of its techniques by other restaurants.</li></ul>"
                    "<p class=\"reco\">Conclusion: elBulli is a world-class creative laboratory whose restaurant is not, on its own, a sustainable business.</p>"),
        dict(pts=1.5, topic="Is elBulli a business?",
             stem="Is elBulli a business? Could it be? Should it be?",
             answer="<p><b>As a restaurant, no</b>: it creates enormous value (one million requests for 8,000 seats means willingness to pay far above the price) "
                    "but captures little of it, because capacity is tiny and prices are kept accessible for haute cuisine.</p>"
                    "<p><b>It could be</b> if it captured more value: more covers, higher prices or auctions, or monetising the knowledge it creates (books, "
                    "consulting, licensing, products), which is what the wider group did.</p>"
                    "<p class=\"reco\"><b>Should it be?</b> Only if that does not destroy what creates the value: the purpose is creativity, not profit. The right answer "
                    "keeps the creative core protected (a foundation or a lab) and lets separate businesses capture value from the brand and the knowledge.</p>"),
        dict(pts=2, topic="The three levels of strategy",
             stem="Which strategy does elBulli follow? Answer at the three levels: corporate (which other businesses, and why), competitive and functional (which "
                  "teams it needs and what they must excel at).",
             answer="<ul><li><b>Corporate</b>: the group diversifies into related businesses that monetise the brand and the creative knowledge: books, consulting "
                    "for food companies, catering, licensing, fast-food concepts. They are related diversification: they share the brand and the know-how, and they fund the lab.</li>"
                    "<li><b>Competitive</b>: <b>differentiation focus</b>: a unique, innovative experience for a tiny global niche of gastronomes; price is not the lever.</li>"
                    "<li><b>Functional</b>: a creative team (workshop) that must excel at innovation and documentation; a kitchen team that must excel at precise, "
                    "consistent execution of complex dishes; a front-of-house team that must excel at the experience. HR is key: young cooks come for the learning.</li></ul>"),
        dict(pts=1.5, topic="Mission, vision and creativity",
             stem="What do you think of elBulli's creative process? Should creativity or customers come first? Write a mission and a vision for elBulli.",
             answer="<p>The creative process is the core capability: closing half the year to create is what makes the experience impossible to copy. Creativity "
                    "comes first <b>for elBulli</b> because its value proposition is surprise; customers come to be surprised, so serving them means innovating. A "
                    "mass-market restaurant would put customer feedback first.</p>"
                    "<p><b>Mission</b>: to create new culinary experiences through constant creativity and to share the knowledge with the world of gastronomy. "
                    "<b>Vision</b>: to be the reference laboratory of culinary innovation. <b>Values</b>: creativity, freedom, rigour, generosity in sharing.</p>"),
        dict(pts=1.5, topic="Stakeholders",
             stem="Which stakeholders matter for elBulli, and how would you classify them?",
             answer="<p>Use Mitchell's attributes (power, legitimacy, urgency):</p><ul>"
                    "<li><b>Definitive</b> (all three): the chef and partners (owners), the creative and kitchen team.</li>"
                    "<li><b>Dominant</b> (power and legitimacy): diners and the gastronomic critics and guides that make the reputation; partner businesses that fund the lab.</li>"
                    "<li><b>Dependent or latent</b>: suppliers of rare products, the local community of Roses and the natural park, young cooks who want to train there.</li></ul>"
                    "<p class=\"reco\">Implication: the business model must keep the team and the reputation-makers on board; the money comes from the related businesses, not from diners.</p>"),
        dict(pts=1.5, topic="Where to go and how",
             stem="Where should elBulli go, what could it become, and how would it get there?",
             answer="<p>Two coherent paths: (a) <b>keep the restaurant</b> but capture more value (more covers or higher prices) and protect the creative season; "
                    "(b) <b>turn into a foundation and lab</b> that creates and shares knowledge, funded by books, consulting, licensing and partnerships. Path (b) "
                    "fits the purpose and the economics (the restaurant lost money) and is what happened in 2011.</p>"
                    "<p class=\"reco\">How: separate the creative core (non-profit lab) from the businesses that monetise it, sign partnerships with food and tech "
                    "companies, and measure success by innovation output and reach, not covers.</p>"),
    ],
)

SLIDES = dict(
    id="qz-c04", kind="course", order=4,
    title="Questions from the slides",
    toc="Slide questions",
    top=[3, 4],
    meta="The quiz and discussion questions that appear in the decks, 4 points",
    card=dict(type="Question bank",
              brief="The quiz and discussion questions from the class slides, each with a worked answer."),
    source="Questions that appear on the course slides (units 2 and 3 of the course), translated. Answers written for this page.",
    questions=[
        dict(pts=1, topic="Value chain: primary activities",
             stem="When evaluating its primary activities, an airline would examine:",
             opts=[("Its employee training programmes", False), ("Baggage handling", True),
                   ("Its criteria for deciding whether to buy or lease aircraft", False), ("The effectiveness of its lobbying", False)],
             why="<p>Baggage handling is part of <b>operations and service</b>, a primary activity. Training is HR management, buy-or-lease is procurement and "
                 "lobbying is firm infrastructure: all support activities.</p>"),
        dict(pts=1, topic="Resources and capabilities",
             stem="Gillette combines several technologies to achieve unprecedented success in the shaving industry. This is an example of its…",
             opts=[("tangible resources", False), ("intangible resources", False), ("organisational capabilities", True), ("strong primary activities", False)],
             why="<p>Combining resources (here, several technologies) into an outcome is a <b>capability</b>: the organisational skill to coordinate resources. "
                 "The technologies themselves are resources; the ability to combine them is the capability.</p>"),
        dict(pts=2, topic="Five forces: a new pizzeria",
             stem="If you were considering opening a new pizzeria in your community, what would the threat of new entrants be? How would you assess the other Porter forces for this industry? Explain.",
             answer="<h4>Analysis</h4><ul><li><b>Threat of new entrants: high.</b> Low capital (a small premises and an oven), no scale economies worth "
                    "having locally, easy access to suppliers, and delivery apps that give any newcomer instant reach. Brand loyalty is weak.</li>"
                    "<li><b>Rivalry: high.</b> Many local pizzerias and chains, similar products, price promotions, and delivery comparison on the same app.</li>"
                    "<li><b>Substitutes: high.</b> Any other takeaway, frozen pizza, cooking at home.</li>"
                    "<li><b>Buyers: medium-high.</b> Individually small but with zero switching costs and prices visible on apps; the aggregators themselves are "
                    "powerful buyers of your capacity (15–30% commission).</li>"
                    "<li><b>Suppliers: low to medium.</b> Commodity ingredients with many suppliers; the exception is the delivery platform if most orders come through it.</li></ul>"
                    "<p class=\"reco\">Conclusion: an unattractive industry on average. Enter only with a clear differentiation (quality, a niche, a location with "
                    "little competition) or a cost advantage, and keep your own ordering channel to limit dependence on aggregators.</p>"),
    ],
)

THEORY = dict(
    id="qz-n12", kind="new", order=12,
    title="Theory quick check: definitions and distinctions",
    toc="Theory quick check",
    top=[2, 3, 4, 6, 7, 9, 10],
    meta="Short theory questions like the ones the exam adds to the case, 10 points",
    card=dict(type="Question bank",
              brief="Ten short questions on definitions and distinctions, like the theory items the exam adds to a case."),
    source="New questions written for this page, built on the definitions the course expects (mission, vision, five forces, VRIO, generic strategies, "
           "Ansoff, the four international strategies, 7S, BSC).",
    questions=[
        dict(pts=1, topic="Mission and vision",
             stem="Which statement is a vision rather than a mission?",
             opts=[("“We design, make and sell efficient heat pumps through certified installers in Iberia.”", False),
                   ("“To be the reference in clean home climate wherever the sun shines.”", True),
                   ("“Quality, trust and long relationships.”", False),
                   ("“Reach 30% of revenue abroad by 2027.”", False)],
             why="<p>A <b>vision</b> is an inspiring image of the future the company wants. The first is a <b>mission</b> (what it does, for whom and how), the "
                 "third are <b>values</b> and the fourth an <b>objective</b>.</p>"),
        dict(pts=1, topic="Stakeholders (Mitchell)",
             stem="A group of neighbours protests urgently against a new plant; it has a legitimate claim but no power over the company. In Mitchell's typology it is a…",
             opts=[("definitive stakeholder", False), ("dependent stakeholder", True), ("dominant stakeholder", False), ("dormant stakeholder", False)],
             why="<p>Legitimacy + urgency without power = <b>dependent</b>: it depends on others with power (regulators, media) to be heard. Power + legitimacy = "
                 "dominant; all three = definitive; power alone = dormant.</p>"),
        dict(pts=1, topic="Five forces",
             stem="Which factor raises the threat of new entrants?",
             opts=[("Strong economies of scale in production", False), ("High switching costs for customers", False),
                   ("Easy access to distribution through online marketplaces", True), ("Incumbents' control of the best locations", False)],
             why="<p>Easy access to distribution lowers an <b>entry barrier</b>, so the threat rises. The other three are barriers that protect incumbents.</p>"),
        dict(pts=1, topic="VRIO",
             stem="A resource is valuable and rare but easy to imitate. According to VRIO it gives…",
             opts=[("a competitive disadvantage", False), ("competitive parity", False), ("a temporary competitive advantage", True), ("a sustained competitive advantage", False)],
             why="<p>Valuable + rare but imitable = <b>temporary advantage</b> (until rivals copy it). Add costly to imitate and organised to exploit it, and it becomes sustained.</p>"),
        dict(pts=1, topic="Generic strategies",
             stem="What is the main risk of being “stuck in the middle”?",
             answer="<p>Trying to be both cheaper and more differentiated without achieving either: costs are higher than the cost leader's and the offer is less "
                    "distinctive than the differentiator's, so the company loses price-sensitive customers to one and quality-seeking customers to the other, and "
                    "earns below-average returns. (Exception: a blue-ocean move that breaks the trade-off by eliminating and reducing costly factors while raising and creating others.)</p>"),
        dict(pts=1, topic="Ansoff",
             stem="A heat-pump maker starts selling its existing units to hotels in Morocco. In Ansoff's matrix this is…",
             opts=[("market penetration", False), ("product development", False), ("market development", True), ("diversification", False)],
             why="<p>Existing product, new market (a new country and segment) = <b>market development</b>.</p>"),
        dict(pts=1, topic="Vertical integration",
             stem="According to transaction-cost logic, when should a company integrate an activity instead of buying it in the market?",
             answer="<p>When the <b>cost of using the market</b> (searching, negotiating, writing and enforcing contracts, the risk of opportunism when assets are "
                    "specific or supply is uncertain) is <b>higher than the cost of organising it inside</b> (administration, loss of focus and flexibility). If "
                    "market transaction costs are lower, outsource (as McDonald's does with its meat suppliers).</p>"),
        dict(pts=1, topic="International strategies",
             stem="Which strategy fits an industry with low pressure for cost reduction and high pressure for local adaptation?",
             opts=[("International", False), ("Multidomestic", True), ("Global standardisation", False), ("Transnational", False)],
             why="<p>Low cost pressure + high local responsiveness = <b>multidomestic</b>: decentralised, products adapted country by country.</p>"),
        dict(pts=1, topic="7S",
             stem="Which are the hard and which the soft S in McKinsey's 7S, and why does the distinction matter?",
             answer="<p><b>Hard</b>: strategy, structure, systems (easy to write down and change by decision). <b>Soft</b>: shared values, style, staff, skills "
                    "(culture and people, slow to change). It matters because implementation usually fails in the soft S: changing the org chart is quick, "
                    "changing values and skills takes years, and the seven must be aligned with shared values at the centre.</p>"),
        dict(pts=1, topic="Balanced Scorecard",
             stem="Name the four BSC perspectives in their causal order and give one indicator for each.",
             answer="<p><b>Learning and growth</b> (staff turnover, hours of training) → <b>internal processes</b> (lead time, defect rate) → <b>customers</b> "
                    "(satisfaction, retention, market share) → <b>financial</b> (revenue growth, margin, ROI). Improvements at the base drive the results at the top; "
                    "the strategy map draws these cause-and-effect arrows.</p>"),
    ],
)

CASES = [TERMO, MCD, BULLI, SLIDES, THEORY]
