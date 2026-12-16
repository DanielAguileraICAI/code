"""New exam-style cases qz-n06 to qz-n11 (kind="new"), written in the style of the Termoibérica class case.

All companies, people and figures are fictional. Every number in a model answer follows from the case exhibits.
"""
from working import WORK, STEP


SOURCE = "New case written for this page in the style of the Termoibérica class case. Fictional company and data."


# ------------------------------------------------------------------ helpers
def sec(n, title, text):
    """One numbered section of the case narrative."""
    return "<p><b>%d. %s.</b> %s</p>" % (n, title, text)


def tbl(head, rows, num=None):
    """HTML table in the site's style. `num` = indexes of right-aligned numeric columns (default: all but the first)."""
    if num is None:
        num = set(range(1, len(head)))
    th = "".join('<th class="num">%s</th>' % h if i in num else "<th>%s</th>" % h for i, h in enumerate(head))
    body = "".join("<tr>%s</tr>" % "".join('<td class="num">%s</td>' % c if i in num else "<td>%s</td>" % c
                                           for i, c in enumerate(r)) for r in rows)
    return '<div class="tbl"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, body)


def voices(rows):
    """Exhibit of quotes: who said what."""
    return tbl(["Who", "What they said"], [(w, "“%s”" % q) for w, q in rows], num=set())


def ans(structure, items, reco=None, analysis="Analysis", work=None):
    """Model answer in the SPEC shape: Structure / (Calculations, step by step) / Analysis / Recommendation.
    `work` = WORK(STEP(...), ...) from working.py, for every number the answer calculates."""
    s = "<h4>Structure</h4><p>%s</p>" % structure
    if work:
        s += "<h4>Calculations, step by step</h4>" + work
    if items:
        s += "<h4>%s</h4><ul>%s</ul>" % (analysis, "".join("<li>%s</li>" % i for i in items))
    if reco:
        s += '<h4>Recommendation</h4><p class="reco">%s</p>' % reco
    return s


# ======================================================================
# qz-n06  Banco Valdemora: digital transformation of a regional bank
# ======================================================================
N06 = dict(
    id="qz-n06",
    kind="new",
    order=6,
    title="Banco Valdemora: a regional bank goes digital",
    toc="Banco Valdemora",
    top=[8, 10],
    meta="Digital strategy and implementation, 10 points, about 3 hours",
    card=dict(sector="Banking", type="Digital strategy and implementation",
              brief="A regional bank with older customers launched an app, closed branches and built a farming platform: the app works, but the platform has not taken off.",
              ask="Grow the platform, plug its farm lending into partners' apps, or refocus on its own customers?"),
    source=SOURCE,
    context=[
        sec(1, "A savings bank that became a regional bank",
            "Banco Valdemora was born in 1904 as a provincial savings bank in Castilla y León and became a commercial "
            "bank in 2013, when a foundation linked to the old savings bank kept 62% of the shares and placed the rest with local investors. "
            "At the end of 2023 it had €21bn of assets, 1.1 million active customers, 310 branches and 2,450 employees. Its strength is "
            "proximity: in 180 villages it is the only bank with a branch, and it finances one farm in three in the region. Agriculture and "
            "agri-food SMEs make up 34% of its loan book. Its weakness is age. The average customer is 58, only 19% of new current accounts "
            "were opened by people under 35, and its cost-to-income ratio of 61% compared with 45–50% at the large "
            "national banks. A further 38% of new farm loans came through cooperatives and machinery dealers that sent their members to the "
            "bank: Valdemora knew those farmers through a loan file, not through a relationship."),
        sec(2, "The plan “Valdemora 2027”",
            "In November 2023 the board approved the plan of the new CEO, Lucía Arroyo, who had run the digital unit of a national bank. "
            "It had three pillars and an IT and digital budget of €95m for 2024–2026. First, a new mobile app with fully digital onboarding "
            "and a single customer data platform. Second, a lighter network: close 90 branches (from 310 to 220), turn 40 of the rest into "
            "“agro hubs” with specialised advisers, and add video advice. Third, and most ambitious, <i>Campo Abierto</i>: a digital "
            "platform where farmers would run their farm. Third parties (input distributors, machinery dealers, a crop insurer, an agtech "
            "start-up selling weather and soil data, independent agronomists) would sell through it, while the bank provided payments, "
            "working capital and help with the application for EU farm subsidies. Valdemora would earn a 4% fee on "
            "partner sales and €15 a month from farms buying the premium data service. The targets for 2026 were 18,000 farms, 60 partners "
            "and €9m of platform revenue. The slogan in the board presentation was “the place where the farm is run”."),
        sec(3, "Two years later",
            "By the end of 2026 the results were mixed (Exhibit 1). The app worked: 58% of customers were digitally active and its rating "
            "had improved. Campo Abierto had not taken off. Farmers registered to file the subsidy application, which Valdemora offered "
            "free, and 70% of them used nothing else. The large input distributors refused to join: the platform would show their prices "
            "next to their competitors' and the bank would own the data on their customers. In 2025 the two largest cooperatives of the "
            "region launched their own app for members, with a rival bank inside it. The platform also exposed the bank's IT: the core "
            "banking system dated from 1998, the digital team needed nine months to obtain access to customer data and three releases were "
            "delayed. IT and digital spending reached €118m."),
        sec(4, "Two banks under one roof",
            "The digital team, 140 people led by the chief digital officer, Martín Ochoa, recruited from a neobank, reports to the CEO; "
            "many of them work from Madrid. The branch network, with 1,900 people, reports to the retail director, Ramón Gil, who has spent "
            "31 years at Valdemora. Campo Abierto is a project inside the digital team, while the bank's agricultural specialists sit in "
            "the branches. Branch managers are measured and paid on the loans, insurance and funds sold in their branch; a product that a "
            "customer of the branch buys in the app is credited to “digital”. The average age of branch staff is 52, 35% have had digital "
            "training (the plan said 80%) and the digital team, paid about 40% more than a branch manager, loses 22% of its people every "
            "year. The bank's culture is prudent and personal (“the manager knows the client's grandfather”); the digital team talks about "
            "sprints and minimum viable products. The branch closures were announced from headquarters without negotiating the calendar: "
            "the main union called two strikes in 2025, the mayors of 30 villages protested and the regional government threatened to move "
            "its accounts. The bank answered with mobile branches that visit 60 villages a week."),
        sec(5, "The decision",
            "The board meets on 15 January 2027. The foundation that owns 62% wants stable dividends and no more conflicts with the mayors; "
            "the independent directors want a clear choice. The strategy team has prepared three options for 2027–2029 (Exhibit 2): "
            "(A) grow Campo Abierto by opening it to many more partners and buying the agtech start-up; (B) turn Valdemora's farm credit and "
            "its advance on subsidy payments into plug-in products that cooperatives and dealers can offer inside their own apps through "
            "APIs; (C) close the marketplace, keep the subsidy module inside the bank's app and invest in joining up branches, agro hubs and "
            "app around Valdemora's own customers. Lucía Arroyo knows that, whatever she proposes, the board will also ask why the first two "
            "years went as they did."),
    ],
    exhibits=[
        dict(title="Exhibit 1. “Valdemora 2027”: starting point, plan and actual figures",
             html=tbl(["Indicator", "2023", "Plan 2026", "Actual 2026"], [
                 ("Active customers (thousand)", "1,100", "1,150", "1,060"),
                 ("Digitally active customers (% of active)", "41%", "65%", "58%"),
                 ("New accounts opened by under-35s (%)", "19%", "35%", "27%"),
                 ("Products sold through digital channels (% of sales)", "12%", "40%", "31%"),
                 ("App net promoter score (NPS)", "+4", "+30", "+22"),
                 ("Branches", "310", "220", "236"),
                 ("Employees", "2,450", "2,150", "2,290"),
                 ("Cost-to-income ratio", "61%", "52%", "57%"),
                 ("Net fee income (€m)", "118", "140", "126"),
                 ("Campo Abierto: registered farms", "–", "18,000", "6,300"),
                 ("Campo Abierto: partners selling on the platform", "–", "60", "14"),
                 ("Campo Abierto: farms that bought from a partner in the year", "–", "50%", "12%"),
                 ("Campo Abierto: revenue (€m)", "–", "9.0", "1.8"),
                 ("IT and digital spend, cumulative 2024–2026 (€m)", "–", "95", "118"),
                 ("Staff with digital training (%)", "8%", "80%", "35%"),
                 ("Digital team turnover (% per year)", "–", "10%", "22%"),
             ])),
        dict(title="Exhibit 2. Options for 2027–2029 (strategy team estimates)",
             html=tbl(["", "A. Grow Campo Abierto", "B. Plug-in products (APIs)", "C. Join up branches and app"], [
                 ("Investment 2027–2029 (€m)", "38", "12", "15"),
                 ("Annual contribution at run rate, from 2030 (€m)", "9.0", "4.0", "5.0"),
                 ("Condition to reach the run rate", "25,000 farms and 120 partners", "9 cooperatives and 3 dealer platforms connected",
                  "45% of products sold digitally"),
                 ("Probability of meeting the condition (team estimate)", "35%", "60%", "75%"),
                 ("Who owns the relationship with the farmer", "Valdemora", "The cooperative or the dealer", "Valdemora"),
                 ("Main risk", "Partners stay away; one or two platforms per domain survive", "Thin margin per loan; partners can plug in another bank",
                  "Little growth among farmers who are not customers"),
             ], num=set())),
        dict(title="Exhibit 3. Voices of the organisation (CEO interviews, November 2026)",
             html=voices([
                 ("Branch manager, village in Zamora", "If a client of mine signs a loan in the app, the sale goes to Madrid. Why would I tell him to download it?"),
                 ("Chief digital officer", "We built the platform in fourteen months. The bank took nine of them to give us access to customer data."),
                 ("Head of agribusiness", "Farmers come for the subsidy form, not for a marketplace. What they want from us is credit when the subsidy is late."),
                 ("Commercial director, large input distributor", "Why would I put my prices on a bank's website next to my competitors' and hand it my customer data?"),
                 ("Union representative", "Closing the branch in a village of 400 people is closing the village. Nobody asked us how to do it."),
                 ("President of a cooperative with 3,000 farmers", "Our members already use our app. If Valdemora gave us a button to offer its credit inside it, we would talk tomorrow."),
                 ("Independent director", "Every quarter I am shown the app's NPS. I do not know whether we are building a business."),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="MIT CISR digital business models",
             stem="Explain the MIT CISR digital business model framework (its two axes and its four models). Place Banco Valdemora in 2023, "
                  "the plan “Valdemora 2027” and each of the three options of Exhibit 2 on the framework, with case evidence. Why is the move "
                  "the plan attempted the hardest one?",
             answer=ans(
                 "Draw the two axes, name the four models, then place five points on the grid (Valdemora 2023, the plan, A, B, C). End with "
                 "why the diagonal jump is the hardest and what it implies.",
                 ["<b>The framework.</b> The MIT CISR grid of digital business models crosses <i>knowledge of the "
                  "end customer</i> (partial or complete) with <i>business design</i> (a value chain the company controls, or an ecosystem of "
                  "partners). Four models result: supplier (value chain, partial knowledge), omnichannel (value chain, "
                  "complete knowledge), modular producer (plug-and-play product inside other firms' ecosystems, partial "
                  "knowledge) and ecosystem driver (organises partners and owns the customer). In the research, "
                  "ecosystem drivers do best on growth and margin, suppliers worst.",
                  "<b>Valdemora in 2023: between supplier and omnichannel.</b> It sells its own products through its own branches (value "
                  "chain) and owns the relationship in the villages, but its knowledge is partial: only 41% of customers were digitally active, "
                  "the data sat in a 1998 core system and 38% of new farm loans came through cooperatives and dealers, where Valdemora is in "
                  "practice a supplier inside someone else's chain.",
                  "<b>The plan: ecosystem driver in one jump.</b> Campo Abierto asked third parties to sell through Valdemora (4% fee) and "
                  "wanted to be “the place where the farm is run”, the destination for a whole domain.",
                  "<b>The options.</b> A = ecosystem driver (more partners, buy the agtech start-up). B = modular producer: credit and "
                  "subsidy advances plugged into cooperatives' and dealers' apps through APIs; the cooperative keeps the customer. "
                  "C = omnichannel: one integrated value chain (branches, agro hubs, app) around Valdemora's own customers.",
                  "<b>Why the jump is the hardest.</b> An ecosystem driver needs what the other models need (good products, an experience "
                  "customers choose, a robust platform with data) plus rules that make partners want to join. Valdemora lacked the platform "
                  "(nine months to reach customer data), the partners (14 of 60) and the destination brand (the cooperatives launched their "
                  "own app), and only one or two drivers survive per domain."],
                 "Valdemora should first become a real omnichannel bank for its own customers (C) and act as a modular producer where farmers "
                 "already live, inside the cooperatives' apps (B). Ecosystem driver is a later option, not a starting point.")),
        dict(pts=1.5, topic="Platforms and ecosystems",
             stem="Using the logic of platforms and ecosystems, explain why Campo Abierto has not taken off. Quantify the gap with Exhibit 1 "
                  "(at least three ratios) and say which conditions of an ecosystem driver Valdemora lacks.",
             answer=ans(
                 "First the numbers (actual vs plan), then the mechanism (two sides that need each other), then the missing conditions. "
                 "Close with what to keep.",
                 work=WORK(
                     STEP("Platform against plan", "Exhibit 1 gives the 2026 actuals and the plan for registered farms, partners and "
                          "revenue; the share of the plan reached shows how big the gap is.",
                          f="share of plan = actual ÷ plan",
                          calc=["farms      = 6,300 / 18,000 = 35%",
                                "partners   = 14 / 60 = 23%",
                                "revenue    = 1.8 / 9.0 = 20%"],
                          r="Farms are at 35% of plan, partners at 23% and revenue at 20%."),
                     STEP("Farms that bought through a partner", "The plan assumed half of the registered farms would buy; only 12% did.",
                          f="farms that bought = share that bought × registered farms",
                          calc=["actual         = 12% × 6,300 = 756 farms",
                                "plan           = 50% × 18,000 = 9,000 farms",
                                "share of plan  = 756 / 9,000 = 8%"],
                          r="Only 8% of the planned buying farms exist."),
                     STEP("Revenue per registered farm", "Revenue divided by the registered farms shows how little each farm brings.",
                          f="revenue per farm = platform revenue ÷ registered farms",
                          calc=["actual  = 1,800,000 / 6,300 = 286 €",
                                "plan    = 9,000,000 / 18,000 = 500 €"],
                          r="Each registered farm brings €286 against €500 planned."),
                     STEP("Platform cost overrun", "The platform cost €118m against a budget of €95m (Exhibit 1).",
                          f="overrun = actual cost ÷ budget − 1",
                          calc=["118 / 95 − 1 = 24%"],
                          r="The platform went 24% over budget."),
                 ),
                 items=["<b>The gap.</b> The platform reaches a fraction of the plan on every measure: registered farms, partners, farms that "
                  "bought through a partner, revenue in total and revenue per farm (steps 1 to 3).",
                  "<b>The two sides never met.</b> A platform is worth more to each side the more there is on the other "
                  "(network effects). Farmers came for one free module (70% use only the subsidy form) and partners did not come because "
                  "there were no buyers; buyers did not buy because there were few partners. The proposal to partners was poor: show their "
                  "prices next to rivals' and give the bank their customer data (distributor's quote).",
                  "<b>A rival ecosystem got there first.</b> The two largest cooperatives already own the farmer relationship and launched an "
                  "app with another bank. In a domain only one or two drivers survive.",
                  "<b>Missing conditions.</b> (1) A destination brand for the farm, which the cooperative has and the bank does not; "
                  "(2) a robust digital platform (a 1998 core, nine months to reach data, €118m spent against €95m budgeted); "
                  "(3) data across interactions (most farms use one module); (4) partner governance: pricing, data-sharing and neutrality "
                  "rules; (5) talent to run it (22% turnover in the digital team)."],
                 reco="Stop trying to scale the marketplace. Keep what farmers use and value (the subsidy module and credit when the subsidy is "
                 "late, as the head of agribusiness says) and offer it where farmers already are: inside the cooperatives' apps.")),
        dict(pts=2.0, topic="McKinsey 7S",
             stem="Apply the McKinsey 7S model to Valdemora's digital transformation. For each S, say what is misaligned with the strategy, "
                  "with case evidence, and say which S is the weakest link and why.",
             answer=ans(
                 "One line per S with evidence; separate the hard S (strategy, structure, systems) from the soft ones; then pick the weakest "
                 "link and justify it.",
                 ["<b>Strategy.</b> Unclear: the plan tried to become an ecosystem driver while keeping a branch model, with "
                  "three pillars and no priority. Spending ran 24% over budget (118 vs 95).",
                  "<b>Structure.</b> Two banks: a digital team of 140 under the CEO and a network of 1,900 under the retail "
                  "director. Campo Abierto lives in the digital team, the agricultural specialists in the branches. Nobody owns the farmer "
                  "as a customer across channels.",
                  "<b>Systems.</b> Branch managers are paid on sales in their branch and app sales go to “digital”, so branches "
                  "discourage the app (branch manager's quote). No indicators for partners, data use or platform revenue reach the board "
                  "(independent director). The 1998 core slowed everything.",
                  "<b>Shared values.</b> Prudence and personal relationships versus speed and data. They are also an "
                  "asset: trust in 180 villages is what a fintech does not have.",
                  "<b>Style.</b> Top-down: closures announced without negotiating the calendar, two strikes, protests by 30 mayors.",
                  "<b>Staff (personal).</b> Branch staff average 52 years; digital team paid 40% more and losing 22% a year: two tribes.",
                  "<b>Skills.</b> 35% trained against 80% planned; no skills in partner management or platform pricing; the "
                  "agricultural know-how sits in the branches, far from the platform team.",
                  "<b>Weakest link: systems (incentives).</b> They actively turn 1,900 people against the strategy, explain why digital sales "
                  "stopped at 31% vs 40%, and are the quickest S to change. Structure is a close second."],
                 "Fix systems first (give the branch the credit for its customers' digital sales), then structure (one owner for the farmer "
                 "customer) and skills (training to 80%).")),
        dict(pts=1.0, topic="Change management: Lewin and resistance",
             stem="Which resistances to change (individual, group, organisational) appear in the case? Using Lewin's model (unfreeze, change, "
                  "refreeze), propose how Valdemora should manage the next phase.",
             answer=ans(
                 "Classify the resistances with evidence, then one or two concrete actions per Lewin stage.",
                 ["<b>Individual:</b> fear for the job and habits; staff average 52 years and only 35% trained.",
                  "<b>Group:</b> the union (two strikes), branch managers who lose sales credit and power, mayors and the regional government "
                  "outside the bank.",
                  "<b>Organisational:</b> separate structures, incentives that reward branch sales only, a 1998 core system, a prudent culture.",
                  "<b>Unfreeze:</b> share the facts that make change necessary: cost-to-income 57% vs 45–50% at large banks, only "
                  "27% of new accounts from under-35s. Agree the closure calendar with the union and mayors (participation, not announcement).",
                  "<b>Change:</b> mixed teams per area (agri specialist + digital); give branches the credit for their customers' app "
                  "sales; training up to 80%; quick wins (credit approved in the app when the subsidy is late).",
                  "<b>Refreeze:</b> new incentives and Balanced Scorecard, promotion of respected branch managers who lead the "
                  "change, keep the mobile branches as a visible commitment to villages."],
                 "Tactics from the course: information and communication, participation, negotiation and incentives, and support from key "
                 "people (respected branch managers and the union).")),
        dict(pts=0.5, topic="Theory: digital business models",
             stem="According to the MIT CISR research presented in the course, which statement is correct?",
             opts=[("A modular producer owns the relationship with the end customer and sells through its own channels.", False),
                   ("The ecosystem driver model shows the best results in revenue growth and margin, but it is the hardest to build because it "
                    "needs the capabilities of the other models plus partner governance.", True),
                   ("An omnichannel company organises a network of third parties, including competitors, around its customers and charges them rents.", False),
                   ("Moving from supplier to ecosystem driver is mainly a technology investment.", False)],
             why="The modular producer sees only part of the customer data and plugs into other firms' ecosystems; organising third parties "
                 "and charging them rents describes the ecosystem driver, not the omnichannel model; and the course insists that digital "
                 "transformation is about people and change more than technology, as Valdemora's €118m with poor results shows."),
        dict(pts=1.5, topic="Balanced Scorecard",
             stem="Design a Balanced Scorecard for Valdemora's transformation: for each perspective one objective and two indicators with a "
                  "2028 target, linked in a strategy map. Which problem of the current control system does it correct?",
             answer=ans(
                 "Four perspectives, bottom-up cause and effect (strategy map), targets anchored on Exhibit 1, then the problem it fixes.",
                 ["<b>Learning and growth:</b> objective, a digitally skilled organisation. Staff with digital training 35% → 80%; "
                  "digital team turnover 22% → 12%.",
                  "<b>Internal processes:</b> objective, sell and serve across channels. Products sold digitally 31% → 45%; "
                  "cooperatives and dealer platforms connected through APIs 0 → 12 (9 + 3); farm credit approved in under 48 hours.",
                  "<b>Customers:</b> objective, win young customers and keep farmers. New accounts from under-35s 27% → 33%; digitally "
                  "active customers 58% → 68%; app NPS +22 → +30.",
                  "<b>Financial:</b> objective, efficiency and fee growth. Cost-to-income 57% → 53%; net fee income €126m → €138m.",
                  "<b>Strategy map:</b> trained people and data → faster, joined-up processes and API products → more young and "
                  "digital customers, more farmers reached through cooperatives → fees up and cost-to-income down.",
                  "<b>What it corrects:</b> today branches are judged only on branch sales and the board sees one number (app NPS), so nobody "
                  "knows whether a business is being built. The BSC mixes leading indicators (training, APIs) with lagging ones (fees, "
                  "efficiency), and branch bonuses must include their customers' digital sales."],
                 "Link at least 30% of branch and digital-team variable pay to shared BSC indicators, so both tribes win or lose together.")),
        dict(pts=2.0, topic="Integrating question",
             stem="You are Lucía Arroyo. Write the one-page proposal for the board of 15 January 2027: which option (A, B, C or a combination) "
                  "with the numbers of Exhibit 2, three implementation decisions for the first 100 days, how you will handle the network, the "
                  "union and the mayors, and the five indicators on which the board should judge you every quarter.",
             answer=ans(
                 "Decision first, then the numbers that justify it, then implementation (100 days), stakeholders and the quarterly indicators.",
                 work=WORK(
                     STEP("Payback at full success", "Exhibit 2 gives each option's investment and yearly benefit if everything goes to plan.",
                          f="payback = investment ÷ yearly benefit",
                          calc=["A  = 38 / 9.0 = 4.2 years",
                                "B  = 12 / 4.0 = 3.0 years",
                                "C  = 15 / 5.0 = 3.0 years"],
                          r="If all goes well, A pays back in 4.2 years and B and C in 3.0."),
                     STEP("Expected payback", "Each benefit is weighted by the probability that the option's condition is met; the payback is "
                          "then recomputed on the expected benefit.",
                          f=["expected benefit = benefit × probability of meeting the condition",
                             "expected payback = investment ÷ expected benefit"],
                          calc=["A benefit  = 9.0 × 35% = 3.15 €m a year",
                                "A payback  = 38 / 3.15 = 12.1 years",
                                "",
                                "B benefit  = 4.0 × 60% = 2.4 €m a year",
                                "B payback  = 12 / 2.4 = 5.0 years",
                                "",
                                "C benefit  = 5.0 × 75% = 3.75 €m a year",
                                "C payback  = 15 / 3.75 = 4.0 years"],
                          r="Once the risk is counted, A needs 12.1 years, B 5.0 and C 4.0."),
                     STEP("B and C together", "Add the two investments and the two expected benefits.",
                          calc=["investment        = 12 + 15 = 27 €m",
                                "expected benefit  = 2.4 + 3.75 = 6.15 €m a year",
                                "payback           = 27 / 6.15 = 4.4 years",
                                "versus A          = 4.4 / 12.1 = 36%"],
                          r="B + C pay back in 4.4 years, about a third of A's expected payback."),
                 ),
                 items=["<b>Decision: C + B, freeze A.</b> Omnichannel for Valdemora's own customers and modular producer for the farmers who live in "
                  "the cooperatives' apps (the cooperative president is ready to talk). Keep the subsidy module inside the bank's app; stop "
                  "recruiting partners for the marketplace.",
                  "<b>100 days, three decisions.</b> (1) Incentives: a customer's digital sale counts for his branch. (2) Structure: one head of "
                  "the farm business owning the farmer across branches, agro hubs, app and API channel, with mixed teams. (3) IT: build the API "
                  "and data layer on top of the old core before any new feature.",
                  "<b>Network, union and mayors.</b> Negotiate the remaining 16 closures (236 → 220) with the union: calendar, early retirement and "
                  "retraining rather than lay-offs; keep the mobile branches in 60 villages and sign them with the mayors as a service commitment.",
                  "<b>Five quarterly indicators.</b> Cost-to-income (57% → 53%); digitally active customers (58% → 68%); new accounts from "
                  "under-35s (27% → 33%); cooperatives and dealers connected and farm credit originated through them; staff with digital "
                  "training (35% → 80%)."],
                 reco="Propose C + B for €27m, freeze A, and ask the board to judge the plan on five indicators that cover efficiency, customers, "
                 "the new channel and people, not on app NPS alone.")),
    ],
)


# ======================================================================
# qz-n07  Ondaval Packaging: a plastics converter under ESG pressure
# ======================================================================
N07 = dict(
    id="qz-n07",
    kind="new",
    order=7,
    title="Ondaval Packaging: plastic under ESG pressure",
    toc="Ondaval Packaging",
    top=[8, 3],
    meta="Sustainability and the environment, 10 points, about 3 hours",
    card=dict(sector="Plastic packaging", type="Sustainability and the environment",
              brief="A family packaging maker from Aragón faces a plastic tax, EU recycling rules and clients demanding recycled content, while recycled plastic is scarce and dear.",
              ask="Buy recycled resin, build a recycling plant or switch to fibre trays?"),
    source=SOURCE,
    context=[
        sec(1, "A family packaging maker",
            "Ondaval Packaging was founded in 1971 in the Jalón valley, near Zaragoza, to make plastic boxes for the region's fruit growers. "
            "Fifty-five years later it is a third-generation family company that makes rigid plastic packaging for food and personal care: "
            "PET trays for meat and fish, polypropylene pots for yoghurts and desserts, and HDPE bottles for shampoos and detergents. In 2026 "
            "it had revenue of €240m, 1,150 employees and five plants (three in Aragón and Navarra, one in Portugal and one in the south of "
            "France), and it processed 96,000 tonnes of plastic. Its customers are large food and personal-care brands and the makers of "
            "supermarkets' private labels; the top five account for 58% of sales. Ondaval competes on cost and service: a sample in 48 hours, "
            "plants close to its customers' factories and a thin-wall technology that uses about 12% less material than the average "
            "competitor. Its EBITDA margin, however, fell from 13.8% in 2023 to 12.6% in 2026. The CEO since 2021 is Elena Barrachina, "
            "granddaughter of the founder."),
        sec(2, "Pressure from every side",
            "Regulation came first. Since 2023 Spain taxes non-reusable plastic packaging at €0.45 per kg of non-recycled plastic; Ondaval "
            "invoices the tax to its Spanish customers (40,000 of its 96,000 tonnes), who now push it to cut the bill. The new EU packaging "
            "regulation requires all packaging to be recyclable and sets minimum recycled content for plastic packaging from 2030, and "
            "customers want their suppliers there earlier. Customers came second: the three largest have publicly committed to 30% recycled "
            "content by 2028, ask for the carbon footprint of each product, and one of them moved 9% of its tray volume to a cardboard-tray "
            "maker in 2025. Third, suppliers: food-grade recycled PET (rPET) is scarce, costs about €400 per tonne more than virgin resin, and "
            "most long-term contracts have been taken by bottle makers. Fourth, money: Ondaval's €80m syndicated loan is renewed in 2027 and "
            "the banks offer a sustainability-linked loan whose margin falls by 0.15 percentage points if, by 2029, recycled content reaches "
            "25% and Scope 1+2 emissions fall to 30,000 tonnes of CO2e. Fifth, ownership: the family is negotiating the sale of 30% to a "
            "private equity fund specialised in sustainable industry, which demands an ESG committee on the board, a double materiality "
            "assessment and executive pay linked to ESG targets. Finally, in October 2026 an environmental NGO published photos of plastic "
            "pellets found in a stream next to the Navarra plant, and the local press ran the story for a week."),
        sec(3, "A plan that fell short",
            "In 2022 the family approved “Ondaval Circular 2030”, with targets for 2026 and 2030 (Exhibit 1). Four years on, most indicators "
            "are behind. Recycled content rose from 9% to 14% against 20% planned, because Ondaval could not secure enough rPET. Renewable "
            "electricity reached 31% against 50%, because the family board hesitated for a year before signing a twelve-year power purchase "
            "agreement (PPA). Plant managers' bonuses still depend only on output and scrap rates, and the company's single sustainability "
            "manager reports to the quality director. The plan had no target for Scope 3 emissions, which come mostly from producing the "
            "virgin resin Ondaval buys, nor for the food safety of recycled material. In 2026, for the first time, Ondaval ran a materiality "
            "assessment with 140 customers, employees, suppliers, banks, NGOs and neighbours (Exhibit 2)."),
        sec(4, "Three options",
            "Management has put three options to the board (Exhibit 3). The first is to keep buying recycled resin on the market and pay the "
            "premium; suppliers can guarantee at most 22% recycled content by 2028. The second is a recycling plant in a joint venture (60% "
            "Ondaval, 40% a waste-management group that runs sorting plants in Aragón and Navarra): €42m of capex and 25,000 tonnes a year of "
            "food-grade rPET flakes from 2029, made from used trays collected in the region, at a cost €300 per tonne below the market price of "
            "rPET. The third is a line of moulded-fibre trays for meat: €30m to replace 8,000 tonnes of PET trays; customers are interested, "
            "but the margin is unknown."),
        sec(5, "The board",
            "The board meets on 25 January 2027. The CFO, Javier Lahoz, distrusts the plant: “we make packaging, not waste”. The sales "
            "director wants the fibre line before more customers move to cardboard. Two family members ask whether all this is necessary, or "
            "whether Ondaval could simply comply with the law and pass the costs on. Elena Barrachina must propose a sustainability strategy "
            "that the banks, the fund and the customers will believe."),
    ],
    exhibits=[
        dict(title="Exhibit 1. “Ondaval Circular 2030”: indicators, plan and actual",
             html=tbl(["Indicator", "2023", "Plan 2026", "Actual 2026", "Target 2030"], [
                 ("Revenue (€m)", "221", "250", "240", "–"),
                 ("EBITDA margin", "13.8%", "14.0%", "12.6%", "–"),
                 ("Plastic processed (thousand t)", "94", "98", "96", "–"),
                 ("of which sold in Spain (thousand t)", "39", "41", "40", "–"),
                 ("Recycled content (% of tonnes)", "9%", "20%", "14%", "35%"),
                 ("Products designed for recycling (% of references)", "71%", "85%", "78%", "100%"),
                 ("Scope 1+2 emissions (thousand t CO2e)", "41", "34", "37", "20"),
                 ("Renewable electricity (%)", "22%", "50%", "31%", "100%"),
                 ("Scope 3 emissions (thousand t CO2e)", "270", "no target", "262", "no target"),
                 ("Plastic tax invoiced in Spain (€m)", "16.0", "–", "15.5", "–"),
                 ("Pellet-loss incidents reported", "3", "0", "5", "0"),
                 ("Accident frequency (per million hours worked)", "14.2", "10.0", "12.8", "5.0"),
                 ("Women in management", "18%", "25%", "21%", "35%"),
             ])),
        dict(title="Exhibit 2. Materiality assessment 2026 (average scores from 1 to 5)",
             html=tbl(["Issue", "Importance to stakeholders (impact on people and planet)", "Impact on Ondaval's business (financial)"], [
                 ("A. Recycled content of the packaging", "4.7", "4.6"),
                 ("B. Design for recycling", "4.5", "4.2"),
                 ("C. Food safety of recycled material", "4.4", "4.5"),
                 ("D. Scope 3 emissions (resin production)", "4.2", "3.6"),
                 ("E. Energy and Scope 1+2 emissions", "3.6", "3.9"),
                 ("F. Plastic pellet loss (microplastics)", "3.8", "2.4"),
                 ("G. Health and safety in the plants", "3.9", "3.2"),
                 ("H. ESG governance (board, executive pay)", "3.0", "3.4"),
                 ("I. Diversity in management", "2.8", "2.1"),
                 ("J. Relations with neighbouring communities", "2.2", "1.9"),
                 ("K. Water use", "1.8", "1.6"),
             ]) + "<p>Company rule: an issue is “material” if it scores 3.5 or more on both axes.</p>"),
        dict(title="Exhibit 3. Options and reference data",
             html=tbl(["", "1. Buy recycled resin", "2. Recycling plant (JV 60/40)", "3. Moulded-fibre trays"], [
                 ("Capex (€m)", "0", "42 (Ondaval's share 25.2)", "30"),
                 ("Available from", "2027", "2029", "2028"),
                 ("Recycled content reachable", "22% by 2028", "40% from 2029 (25,000 t from the plant plus today's purchases)", "– (replaces 8,000 t of PET trays)"),
                 ("Cost of recycled resin", "€400/t above virgin", "€300/t below market rPET", "–"),
                 ("Annual saving vs buying rPET on the market", "–", "25,000 t × €300 = €7.5m for the JV", "–"),
                 ("Main risk", "supply and price of rPET", "technology, collection of used trays, JV governance", "unproven margin; fibre does not suit every food"),
             ], num=set()) +
             "<p>Reference data: virgin resin emits 2.2 t CO2e per tonne produced, recycled resin 0.6 t. Spanish plastic tax: €450 per tonne "
             "of non-recycled plastic. Sustainability-linked loan: €80m, margin −0.15 percentage points if both 2029 targets are met.</p>"),
    ],
    questions=[
        dict(pts=1.5, topic="PESTEL and strategic profile",
             stem="Apply PESTEL to Ondaval's environment. For each factor give the case evidence and rate it from very negative to very "
                  "positive (strategic profile), and name the two factors that matter most for the board. How do these changes shift the "
                  "bargaining power of Ondaval's suppliers and customers (five forces)?",
             answer=ans(
                 "Six short lines (factor, evidence, rating), then the profile in one sentence, the two key factors and the link to two of "
                 "the five forces.",
                 ["<b>Political:</b> EU drive against plastic waste; the packaging regulation makes recyclability compulsory and sets "
                  "minimum recycled content from 2030. Negative for laggards, positive for whoever gets there first (−/+).",
                  "<b>Economic:</b> Spanish tax: 40,000 t × 86% non-recycled × €450/t = €15.5m invoiced in 2026; rPET costs €400/t "
                  "more than virgin; banks price ESG (−0.15 pp) and a fund brings capital with ESG conditions (−).",
                  "<b>Social (sociocultural):</b> consumers reject plastic; the three largest customers promise 30% recycled content by 2028; "
                  "one customer moved 9% of its trays to cardboard; NGO campaign on pellets (−−).",
                  "<b>Technological:</b> food-grade recycling of trays and moulded fibre are maturing; Ondaval's thin-wall "
                  "technology already saves 12% of material (+/−).",
                  "<b>Ecological:</b> the footprint is mainly Scope 3 (resin); microplastics are a growing concern (−).",
                  "<b>Legal (legal):</b> tax law, EU regulation, food-contact rules for recycled plastic, ESG reporting and double materiality "
                  "asked by the fund (−).",
                  "<b>Strategic profile:</b> most factors are negative today. The two that matter most are legal-political "
                  "(regulation sets the dates) and social (customers' commitments turn recycled content into a condition for keeping contracts).",
                  "<b>Five forces.</b> Suppliers of rPET gain power: scarce input, contracts taken by bottle makers, a €400/t premium; this is "
                  "the motive for integrating backwards. Customers gain power: concentrated (top five = 58% of sales) and able to switch to a "
                  "substitute (cardboard), so the threat of substitutes rises too."],
                 "The environment rewards the first packaging maker that secures recycled resin and punishes those that only comply. "
                 "Ondaval should treat recycled content as a competitive variable, not a compliance cost.")),
        dict(pts=2.0, topic="Materiality matrix",
             stem="Build the materiality matrix with Exhibit 2: axes, the 3.5 threshold and the issues in each "
                  "quadrant. Which issues are material? Compare with the 2022 plan: which material issues had no target, and which issue is "
                  "a trap if you only look at the business axis? Explain double materiality.",
             answer=ans(
                 "Draw the matrix (x = impact on the business, y = importance to stakeholders), place the eleven issues, then compare with "
                 "the plan and apply double materiality.",
                 work=WORK(
                     STEP("Weight of Scope 3 in the footprint", "Exhibit 1 gives Scope 1+2 (37 thousand t CO2e) and Scope 3 (262 thousand t); "
                          "the share shows why Scope 3 is material even though the plan ignored it.",
                          f=["footprint = Scope 1+2 + Scope 3",
                             "Scope 3 weight = Scope 3 ÷ footprint"],
                          calc=["footprint      = 37 + 262 = 299 thousand t",
                                "Scope 3 weight = 262 / 299 = 87.6%"],
                          r="Scope 3 is 87.6% of the footprint."),
                 ),
                 items=["<b>Material (both ≥ 3.5):</b> A recycled content (4.7 / 4.6), C food safety of recycled material (4.4 / 4.5), B design for "
                  "recycling (4.5 / 4.2), D Scope 3 (4.2 / 3.6), E energy and Scope 1+2 (3.6 / 3.9).",
                  "<b>High for stakeholders only:</b> F pellet loss (3.8 / 2.4) and G health and safety (3.9 / 3.2).",
                  "<b>High for the business only:</b> none; H ESG governance (3.0 / 3.4) is just below on both axes.",
                  "<b>Low:</b> I diversity (2.8 / 2.1), J communities (2.2 / 1.9), K water (1.8 / 1.6).",
                  "<b>Gaps in the plan.</b> Two material issues had no target: Scope 3 (87.6% of the footprint, step 1) and food safety of recycled material, which is the licence to sell rPET trays for food at all.",
                  "<b>The trap: pellet loss.</b> With 2.4 on the business axis it falls out under the company's rule, yet incidents rose from "
                  "3 to 5 against a target of 0, an NGO and the press are on it, and such issues tend to become regulation, fines and "
                  "customer audits. Health and safety is similar: 12.8 accidents per million hours against a 10.0 target.",
                  "<b>Double materiality.</b> An issue is material if it matters for the company's impact on people and "
                  "the planet (inside-out) or for the company's financial value (outside-in). The “both axes” rule is too narrow: under "
                  "double materiality F and G are material too."],
                 reco="Material list for the strategy and the fund: A, B, C, D, E plus F and G. Set targets for the three without one: Scope 3, "
                 "food safety of recycled material and pellet loss.")),
        dict(pts=0.5, topic="Theory: emission scopes",
             stem="The CO2 emitted by the petrochemical plants that produce the virgin resin Ondaval buys is, in Ondaval's carbon footprint:",
             opts=[("Scope 1, because the resin is Ondaval's main raw material.", False),
                   ("Scope 2, because it comes from energy used to make the resin.", False),
                   ("Scope 3, because it occurs in Ondaval's value chain, outside the company.", True),
                   ("Not counted, because Ondaval does not control those plants.", False)],
             why="Scope 1 covers direct emissions from sources the company owns (gas burners, vehicles); Scope 2 the emissions from the "
                 "electricity and heat it buys; Scope 3 all other emissions in its value chain, upstream (purchased materials such as resin, "
                 "transport) and downstream (use and end of life of the product). They do count: for Ondaval they are 87.6% of the footprint."),
        dict(pts=1.5, topic="Circular economy and decarbonisation",
             stem="Using Exhibits 1 and 3, compute: (a) the weight of Scope 3 in Ondaval's footprint; (b) how much Scope 3 would fall if "
                  "recycled content rose from 14% to 35%; (c) how much plastic tax Ondaval's Spanish customers would save, and whether that "
                  "saving pays for buying the extra rPET on the market. Then propose a circular economy and decarbonisation plan with at "
                  "least four levers.",
             answer=ans(
                 "Three calculations, a conclusion from them, then the levers ordered by the waste hierarchy (reduce, reuse, recycle) and by "
                 "emission scope.",
                 work=WORK(
                     STEP("(a) Scope 3 weight", "Exhibit 1 gives Scope 1+2 (37 thousand t CO2e) and Scope 3 (262 thousand t).",
                          f="Scope 3 weight = Scope 3 ÷ (Scope 1+2 + Scope 3)",
                          calc=["footprint       = 37 + 262 = 299 thousand t",
                                "Scope 3 weight  = 262 / 299 = 87.6%",
                                "Scope 1+2:        37 / 299 = 12.4%"],
                          r="Scope 3 is 87.6% of the footprint; Scope 1+2 is 12.4%."),
                     STEP("(b) Scope 3 saved by 35% recycled content", "Exhibit 3 gives the volume (96,000 t) and the emissions of virgin "
                          "and recycled resin; each tonne that switches from virgin to recycled saves the difference.",
                          f=["extra recycled tonnes = volume × (new share − current share)",
                             "saving = extra recycled tonnes × (virgin − recycled emissions per tonne)"],
                          calc=["extra recycled tonnes  = 96,000 × (35% − 14%) = 20,160 t",
                                "saving per tonne      = 2.2 − 0.6 = 1.6 t CO2e",
                                "Scope 3 saved         = 20,160 × 1.6 = 32,256 t",
                                "share of Scope 3      = 32.3 / 262 = 12.3%"],
                          r="About 32 thousand t less Scope 3, 12.3% of it."),
                     STEP("(c) Plastic tax saved", "The plastic tax is paid on the virgin plastic Spanish customers receive (40,000 t at €450 "
                          "per tonne); recycled content lowers the taxed part.",
                          f="tax = Spanish tonnes × (1 − recycled share) × tax per tonne",
                          calc=["tax at 35%        = 40,000 × 65% × 450 = 11,700,000 €",
                                "tax today (14%)   = 40,000 × 86% × 450 = 15,480,000 €",
                                "saving            = 15.48 − 11.7 = 3.78 €m a year",
                                "per point         = 400 × 450 = 180,000 €"],
                          r="Spanish customers save about €3.8m a year, €180k per percentage point."),
                     STEP("(c) Cost of the extra rPET", "Buying the extra recycled tonnes on the market costs a premium over virgin resin; "
                          "compare it with the tax saved.",
                          f="premium = extra recycled tonnes × premium per tonne",
                          calc=["premium           = 20,160 × 400 = 8,064,000 €",
                                "Spanish share     = 40 / 96 = 42%",
                                "share covered     = 3.78 / 8.064 = 47%"],
                          r="The tax saving covers 47% of the €8.1m premium: it does not pay for it alone."),
                 ),
                 items=["<b>(a) Scope 3 weight.</b> Scope 3 is almost nine tenths of the footprint and Scope 1+2 only the rest: "
                  "the climate problem is the resin, not the plants.",
                  "<b>(b) Effect of 35% recycled content.</b> Raising recycled content to 35% cuts about 32 thousand t of Scope 3, "
                  "almost as much as all of Scope 1+2 (37).",
                  "<b>(c) Tax saving.</b> The tax falls by €3.8m a year for Spanish customers, but buying the extra rPET costs €8.1m: the tax "
                  "only applies to the 42% of tonnes sold in Spain, so it does not pay for the premium on its own. Recycled content needs "
                  "cheaper rPET or a better price, not just the tax.",
                  "<b>Circular economy levers.</b> Reduce: extend thin-wall to all lines (12% less material). Design for "
                  "recycling: single-material packs, from 78% to 100% of references. Recycle in a closed loop: collect used trays and turn them "
                  "into food-grade flakes (option 2). Reuse: returnable transport crates for B2B customers. Substitute where it fits: fibre for "
                  "some meat trays.",
                  "<b>Decarbonisation levers.</b> Scope 2: sign the PPA (31% → 100% renewable). Scope 1: electrify heating, "
                  "replace old extruders. Scope 3: recycled content, low-carbon resin from suppliers, logistics. Measure each product with a "
                  "life cycle assessment (LCA) so customers get the product footprint they ask for."],
                 reco="The biggest single lever on both circularity and carbon is recycled content; the PPA is the quickest win for the "
                 "bank's Scope 1+2 target.")),
        dict(pts=1.5, topic="ESG metrics and targets",
             stem="Evaluate the 2022 plan against the 2026 results (Exhibit 1): compute the share of the planned progress achieved on at least "
                  "four indicators and explain why the plan underdelivered. Then propose an ESG dashboard (two indicators each for E, S and G, "
                  "with 2029 targets) that also satisfies the banks and the private equity fund.",
             answer=ans(
                 "Progress achieved = (actual − 2023) / (plan − 2023). Then causes (owner, incentives, governance, supply) and the dashboard.",
                 work=WORK(
                     STEP("Share of planned progress", "For each indicator, Exhibit 1 gives the 2023 starting value, the 2026 target of the "
                          "plan and the 2026 result; the share is the part of the planned distance that was covered.",
                          f="progress achieved = (result − 2023 value) ÷ (target − 2023 value)",
                          calc=["recycled content:       (14 − 9) / (20 − 9) = 45%",
                                "renewable electricity:  (31 − 22) / (50 − 22) = 32%",
                                "Scope 1+2:              (41 − 37) / (41 − 34) = 57%",
                                "design for recycling:   (78 − 71) / (85 − 71) = 50%",
                                "accident frequency:     (14.2 − 12.8) / (14.2 − 10.0) = 33%",
                                "women in management:    (21 − 18) / (25 − 18) = 43%"],
                          r="Six indicators reached between 32% and 57% of the planned progress; pellet incidents went backwards."),
                     STEP("Scope 3 intensity", "Scope 3 emissions per tonne of product, the base for a Scope 3 target.",
                          f="intensity = Scope 3 emissions ÷ tonnes sold",
                          calc=["intensity = 262 / 96 = 2.73 t CO2e per tonne of product"],
                          r="Today 2.73 t CO2e per tonne; the target is 2.4 or less."),
                     STEP("Value of the loan targets", "The margin discount on the sustainability-linked loan if the targets are met.",
                          f="yearly saving = margin discount × loan amount",
                          calc=["saving = 0.15% × 80,000,000 = 120,000 € a year"],
                          r="About €120k a year: small."),
                 ),
                 items=["<b>Progress.</b> Pellet incidents went backwards (3 → 5 against 0), and the other six indicators reached "
                  "only between a third and a little over half of the planned progress (step 1).",
                  "<b>Why.</b> No owner with power (one manager under the quality director); incentives on output and scrap only; the family "
                  "board delayed the PPA a year; rPET supply was never secured; no capex plan behind the targets; Scope 3 and food safety "
                  "had no targets at all.",
                  "<b>Environmental (E).</b> Recycled content ≥ 30% (the bank asks 25%, customers 30%); Scope 1+2 ≤ 30 thousand t (the bank's "
                  "target); Scope 3 intensity from 2.73 t CO2e per tonne of product (step 2) to ≤ 2.4; pellet incidents 0 with an audited "
                  "pellet-handling programme.",
                  "<b>Social (S).</b> Accident frequency ≤ 6 per million hours; women in management 30%.",
                  "<b>Governance (G).</b> An ESG committee of the board with an independent chair; at least 20% of executive and plant-manager "
                  "variable pay tied to ESG indicators; annual double materiality assessment and an externally verified report.",
                  "<b>Money at stake.</b> Meeting the loan targets saves about €120k a year (step 3): small. The real value is the fund's "
                  "capital and keeping the customers that represent 58% of sales."],
                 reco="Fewer, owned and paid-for indicators: each with a target, an owner and a weight in someone's bonus.")),
        dict(pts=1.5, topic="Options: buy, integrate or substitute",
             stem="Compare the three options of Exhibit 3 with the numbers (cost of recycled content, savings, payback, recycled content "
                  "reached, emissions) and their risks. Which do you choose, and how does option 2 relate to vertical integration?",
             answer=ans(
                 "One block per option with its numbers, then the vertical integration logic, then the choice.",
                 work=WORK(
                     STEP("Option 1: buy on the market", "Exhibit 3: recycled content goes from 14% to 22% by buying rPET at a premium of "
                          "€400 a tonne; the plastic tax Spanish customers pay (€450 a tonne on 40,000 t) falls with it.",
                          f=["extra recycled tonnes = volume × (new share − current share)",
                             "net cost = extra tonnes × premium − tax saved"],
                          calc=["extra recycled tonnes = 96,000 × 8% = 7,680 t",
                                "extra cost            = 7,680 × 400 = 3,072,000 € a year",
                                "tax saved             = 40,000 × 8% × 450 = 1,440,000 €",
                                "net cost              = 3.07 − 1.44 = 1.63 €m a year"],
                          r="Net cost about €1.6m a year, no capex, but it stops at 22%."),
                     STEP("Option 2: recycling plant", "Exhibit 3: the joint venture (JV) saves €300 a tonne on 25,000 t; Ondaval owns 60% and "
                          "puts in €25.2m.",
                          f=["Ondaval's saving = JV saving × Ondaval's share",
                             "payback = Ondaval's investment ÷ Ondaval's yearly saving"],
                          calc=["JV saving         = 25,000 × 300 = 7,500,000 € a year",
                                "Ondaval's share   = 7.5 × 60% = 4.5 €m a year",
                                "payback           = 25.2 / 4.5 = 5.6 years"],
                          r="Ondaval's saving is €4.5m a year, payback 5.6 years."),
                     STEP("Option 2: Scope 3 avoided", "At 40% recycled content from 2029, the extra recycled tonnes against today avoid the "
                          "difference between virgin and recycled resin emissions (1.6 t CO2e per tonne, Exhibit 3).",
                          calc=["extra recycled tonnes = 96,000 × (40% − 14%) = 24,960 t",
                                "Scope 3 avoided       = 24,960 × 1.6 = 39,936 t CO2e"],
                          r="About 40 thousand t CO2e less Scope 3."),
                     STEP("Option 3: share of volume", "Fibre trays cover 8,000 t of the 96,000 t sold.",
                          f="share of volume = fibre tonnes ÷ total tonnes",
                          calc=["fibre share     = 8,000 / 96,000 = 8.3%",
                                "stays plastic   = 100% − 8.3% = 91.7%"],
                          r="Option 3 touches 8.3% of volume; 92% of the business stays plastic."),
                 ),
                 items=["<b>Option 1, buy on the market.</b> It needs no capex, but it stops at 22%: short of customers' 30% "
                  "and of 35% in 2030.",
                  "<b>Option 2, recycling plant.</b> Recycled content reaches 40% from 2029 and Scope 3 falls by about 40 thousand t "
                  "CO2e. Risks: technology, collecting enough used trays, governing the JV.",
                  "<b>Option 3, fibre trays.</b> €30m for 8,000 t, margin unknown, a new capability. It hedges the "
                  "cardboard threat but does not solve the 92% of the business that stays plastic.",
                  "<b>Vertical integration.</b> Option 2 is backward integration into a supplier activity. The "
                  "transaction cost view supports it: the input is scarce, quality-specific (food grade) and uncertain in price and supply, so "
                  "using the market is expensive and risky. The JV shares the capex and brings the partner's collection know-how that Ondaval "
                  "lacks."],
                 reco="Option 1 now as a bridge to 22% in 2028, option 2 for 40% from 2029, and option 3 only as a small pilot co-financed with an "
                 "interested meat customer.")),
        dict(pts=1.5, topic="Integrating question",
             stem="You are Elena Barrachina. Write the one-page note for the family board of 25 January 2027: Ondaval's sustainability "
                  "strategy and how it becomes a competitive advantage rather than a compliance cost, the investment decision, two governance "
                  "changes, and the five ESG indicators the board and the fund will follow.",
             answer=ans(
                 "Positioning in one sentence, decision with numbers, governance, indicators. Answer the family's question (“why not just "
                 "comply?”) explicitly.",
                 ["<b>Strategy.</b> Become the closed-loop food packaging supplier of Iberia: recycled content and recyclability as the reason "
                  "customers choose Ondaval, backed by a cost advantage (own rPET €300/t below market) and by the tax customers save (about "
                  "€180k per point of recycled content in Spain).",
                  "<b>Why not just comply.</b> Customers want 30% by 2028 and one already moved 9% of its trays; rPET is scarce, so latecomers "
                  "will pay more or not get it; the fund and the banks price ESG. Compliance alone means losing volume and margin.",
                  "<b>Decision.</b> Options 1 + 2 (Ondaval's €25.2m in the JV, payback 5.6 years, 40% recycled content from 2029) and a fibre "
                  "pilot with a customer. Sign the twelve-year PPA now.",
                  "<b>Governance.</b> (1) An ESG committee of the board with an independent chair and a sustainability director reporting to the "
                  "CEO with a team; (2) 20–30% of executive and plant-manager bonuses tied to the ESG indicators below.",
                  "<b>Five indicators.</b> Recycled content (14% → 30% in 2029); Scope 1+2 (37 → 30 thousand t); Scope 3 intensity (2.73 → 2.4 t "
                  "CO2e per t); pellet incidents (5 → 0); accident frequency (12.8 → 6)."],
                 "Approve options 1 + 2, the PPA and the ESG committee in this meeting: they answer the customers, the banks and the fund at "
                 "once.")),
    ],
)


# ======================================================================
# qz-n08  Recadia: a delivery platform and its riders
# ======================================================================
N08 = dict(
    id="qz-n08",
    kind="new",
    order=8,
    title="Recadia: a delivery platform and its riders",
    toc="Recadia",
    top=[8, 2],
    meta="Talent, stakeholders and regulation, 10 points, about 3 hours",
    card=dict(sector="Delivery platforms", type="Talent, stakeholders and regulation",
              brief="A loss-making Valencian delivery app mixes employed riders with subcontracted fleets; after the Rider Law come a fine, a strike and angry restaurants.",
              ask="Hire every fleet rider, keep the hybrid model or leave the smaller cities?"),
    source=SOURCE,
    context=[
        sec(1, "From an app to 3,900 riders",
            "Recadia was founded in Valencia in 2017 by two telecom engineers, Pablo Ferrándiz (now CEO) and Sara Llopis (now chief operating "
            "officer). It started by delivering restaurant meals and since 2021 it also delivers groceries from 40 dark stores, small "
            "warehouses closed to the public. In 2026 it operated in 34 Spanish cities, delivered 9.96 million orders and had revenue of €89m "
            "and an operating loss of €11m. Two venture capital funds own 55% of the shares and want the company to break even in 2028. "
            "Recadia earns a 28% commission on the restaurant bill (the average order is €24) plus a €2.20 delivery fee paid by the customer. "
            "Its website opens with its purpose: “Your city, delivered in 30 minutes, fairly for everyone who makes it possible.”"),
        sec(2, "The rider law and the hybrid model",
            "Until 2021 Recadia's riders were self-employed. That year Spain's rider law (Ley Rider) presumed an employment "
            "relationship for delivery workers organised through a digital platform, and gave workers' representatives the right to be "
            "informed about the algorithms that affect their working conditions. Recadia chose a hybrid model. It hired 1,400 riders as "
            "part-time employees on 25-hour contracts and bought the rest of its capacity from 23 subcontracted fleet companies, which "
            "provide 2,500 riders and are paid €13.20 per rider-hour. An employed rider costs Recadia €15.80 per hour, including social "
            "security, equipment and insurance. Fleet riders wear Recadia's jacket and box, use its app and receive their orders from its "
            "algorithm, but they are hired, paid and dismissed by the fleets."),
        sec(3, "How riders are managed",
            "Hiring an employee is done online and costs about €420; the fleets recruit by word of mouth, often among recent migrants, and an "
            "inspection in Valencia found riders without work permits. Employees get 12 hours of induction (road safety, food hygiene, the "
            "app, customer service); fleet riders get two. Shifts are allocated by the algorithm according to an “excellence score” from 0 to "
            "100: 40% acceptance rate of offered orders, 40% speed and 20% customer rating. Riders with the best score choose their shifts "
            "first and get the busy weekend nights, when tips are highest; those who reject orders or ride slowly drop down the ranking. "
            "Employees earn the hourly wage of their collective agreement plus €0.40 per order above two orders an hour; what the fleets pay "
            "their riders, Recadia does not know. Six coordinators supervise 3,900 riders and there is no career path. The unions say the "
            "score punishes illness, rain and riding safely. Monthly turnover is 4.5% among employees and 11.8% among fleet riders."),
        sec(4, "Autumn 2026",
            "In September the labour inspectorate (Inspección de Trabajo) concluded that the fleet riders were in fact Recadia's workers, "
            "supplied illegally through the fleets, and proposed a fine of €9.6m plus €21m of unpaid social "
            "security contributions for 2022–2025. Recadia can appeal; no court ruling is expected before 2028. The main union demands direct "
            "hiring of all riders, the information on the algorithm that the law grants and the end of the excellence score, and it has called "
            "a strike for the week before Christmas. The three largest fleet companies depend on Recadia for 90% of their revenue, and one has "
            "threatened to sue if its contract is cancelled. An association of self-employed riders, on the other hand, defends the freedom "
            "to work when they want. The 6,800 partner restaurants complain about late and cold deliveries, and their association asks for a "
            "22% commission. The app's rating has fallen from 4.5 to 4.1 stars, and the city councils of Madrid and Barcelona are restricting "
            "new dark stores. Two global platforms already work only with employed riders in the large cities."),
        sec(5, "The decision",
            "The board meets on 20 December 2026. Pablo Ferrándiz has three options: (A) hire all fleet riders directly during 2027, with a "
            "new appraisal and pay system; (B) keep the hybrid model, appeal the fine and audit the fleets more strictly; (C) stop delivering "
            "in the 20 smallest cities, where Recadia would act only as a marketplace and restaurants would deliver with their own staff, and "
            "concentrate its own riders in the 14 largest. The investors have one condition: the plan must not push break-even beyond 2028."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Riders by model, 2026",
             html=tbl(["", "Own employees", "Subcontracted fleets"], [
                 ("Riders (average)", "1,400", "2,500"),
                 ("Rider-hours in the year (million)", "1.85", "3.00"),
                 ("Orders delivered (million)", "4.26", "5.70"),
                 ("Orders per rider-hour", "2.3", "1.9"),
                 ("Cost to Recadia per rider-hour (€)", "15.80", "13.20"),
                 ("Monthly turnover", "4.5%", "11.8%"),
                 ("Induction training (hours)", "12", "2"),
                 ("Late deliveries (more than 40 minutes, % of orders)", "6%", "13%"),
                 ("Customer complaints per 1,000 orders", "3.1", "7.4"),
                 ("Accidents per 100 riders per year", "4.0", "9.5"),
                 ("Recruitment cost per hire (€)", "420", "paid by the fleet"),
             ])),
        dict(title="Exhibit 2. Economics and the regulatory bill, 2026",
             html=tbl(["Item", "Value"], [
                 ("Orders delivered (million)", "9.96"),
                 ("Average order value (€)", "24.00"),
                 ("Commission charged to restaurants", "28%"),
                 ("Delivery fee paid by the customer (€ per order)", "2.20"),
                 ("Revenue per order (€): 24.00 × 28% + 2.20", "8.92"),
                 ("Delivery cost: own riders and fleets (€m)", "68.8"),
                 ("Other variable costs: payments, support, refunds (€ per order)", "1.10"),
                 ("Fixed costs: technology, offices, dark stores, marketing (€m)", "20.0"),
                 ("Operating result (€m)", "−11.0"),
                 ("Inspection: proposed fine (€m)", "9.6"),
                 ("Inspection: unpaid social security contributions 2022–2025 (€m)", "21.0"),
                 ("Option A: one-off transition cost: hiring, training, equipment, legal (€m)", "4.0"),
             ])),
        dict(title="Exhibit 3. Voices (November and December 2026)",
             html=voices([
                 ("Employed rider, Valencia, three years at Recadia", "The hourly wage is fine. What kills me is the score: if I stop at a red light I lose points against the fleet riders who don't."),
                 ("Fleet rider, Madrid", "I don't know who my boss is. The fleet pays me, the app tells me what to do and the customer rates me."),
                 ("Owner of a fleet company", "Ninety per cent of my revenue is Recadia. If they hire my riders, my company disappears."),
                 ("Union delegate", "The law says we have the right to know how the algorithm decides. We have asked three times."),
                 ("Head of operations", "Fleets give me flexibility for Friday nights and rainy days. With employees I pay idle hours on Tuesday afternoons."),
                 ("Restaurant owner", "A cold pizza is my bad review, not Recadia's."),
                 ("Board member, venture capital fund", "Fix it, but do not blow up the path to break-even in 2028."),
                 ("HR director", "We don't evaluate riders, the algorithm ranks them. For 3,900 people we have six coordinators."),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Stakeholders: Mitchell and the power–interest grid",
             stem="Identify Recadia's main stakeholders and classify them with Mitchell's model (power, legitimacy, urgency) and with the "
                  "power–interest grid. Who are the definitive stakeholders today, and how should Recadia manage each group?",
             answer=ans(
                 "Define the three attributes, classify each stakeholder with evidence, then place them on the power–interest "
                 "grid and give one line of action per quadrant.",
                 ["<b>Mitchell's attributes:</b> power to impose its will, legitimacy of its claim, urgency of its claim. A group with all three "
                  "is a definitive stakeholder; with two it is dominant (power + legitimacy), dependent (legitimacy + urgency) or dangerous "
                  "(power + urgency).",
                  "<b>Labour inspectorate and courts: definitive.</b> Power (€30.6m of exposure, 2.8 times the 2026 operating loss), legitimacy "
                  "(the law), urgency (the proposed fine is on the table).",
                  "<b>Unions: definitive.</b> Power (a strike in the Christmas peak), legitimacy (the law grants them information on the "
                  "algorithm), urgency (they asked three times).",
                  "<b>Investors (55%): definitive.</b> Board seats and funding, a legitimate claim and a deadline (break-even 2028).",
                  "<b>Riders: dependent</b> on their own (legitimacy, urgency: 9.5 accidents per 100 fleet riders a year), definitive when they "
                  "act through the union.",
                  "<b>Fleet companies: dependent.</b> Contracts and survival at stake (90% of revenue) but little power, apart from suing.",
                  "<b>Restaurants and customers: dominant.</b> Power to switch platform (rating 4.5 → 4.1, demand for a 22% commission) and "
                  "legitimate claims, but less urgency on the rider issue. City councils: dominant on dark stores.",
                  "<b>Power–interest grid.</b> Manage closely: inspectorate, unions, investors, restaurants. Keep satisfied: customers and city "
                  "councils. Keep informed: fleet companies, the self-employed riders' association, individual riders."],
                 "Before 20 December: negotiate with the union to stop the strike (hiring calendar and an algorithm committee), open talks with "
                 "the inspectorate on regularisation, and show the investors the cost-per-order numbers of question 5.",
                 work=WORK(
                     STEP("Exposure to the inspectorate", "The proposed fine plus the unpaid social security contributions, compared with "
                          "the 2026 operating loss of €11m.",
                          calc=["exposure          = 9.6 + 21.0 = 30.6 €m",
                                "against the loss  = 30.6 / 11 = 2.8 times"])))),
        dict(pts=2.0, topic="HR cycle: from hire to retire",
             stem="Apply the “from hire to retire” HR cycle (planning, recruitment and selection, induction and training, performance "
                  "appraisal, compensation, development and retention, labour relations and exit) to Recadia's riders. For each stage, "
                  "compare employed and fleet riders with the evidence of Exhibit 1 and say what fails.",
             answer=ans(
                 "One line per stage of the HR cycle, each with a number from the case, then the overall diagnosis.",
                 ["<b>Planning.</b> Fleets are used as a buffer for peaks: 62% of the rider-hours come from "
                  "fleets. There is no workforce plan by city and hour that could cover peaks with employees.",
                  "<b>Recruitment and selection.</b> Employees: online, €420 per hire. Fleets: word of mouth, riders "
                  "without permits found in Valencia (legal risk). The fleet workforce is replaced 1.4 times a year, "
                  "against 0.54 for employees.",
                  "<b>Induction and training.</b> 12 hours against 2, and it shows: accidents 4.0 vs 9.5 per 100 riders, late "
                  "deliveries 6% vs 13%, complaints 3.1 vs 7.4 per 1,000 orders.",
                  "<b>Performance appraisal.</b> Nobody appraises riders: the algorithm ranks them. Six coordinators "
                  "for 3,900 riders, one per 650 (see the steps above).",
                  "<b>Compensation.</b> Employees: hourly wage plus €0.40 per order above two an hour. Fleet riders: unknown "
                  "per-order pay. The score rewards speed and acceptance, not safety or care.",
                  "<b>Development and retention.</b> No career path (rider, team captain, coordinator), no emotional salary "
                  "beyond choosing shifts, so turnover stays high.",
                  "<b>Labour relations and exit.</b> The union's legal request for information on the algorithm was "
                  "ignored three times; exits are not managed."],
                 "Recadia runs two workforces. The fleet tier concentrates turnover, accidents, complaints and legal risk: the HR cycle must "
                 "be one for all riders, whatever contract model is chosen.",
                 work=WORK(
                     STEP("Fleet share of rider-hours", "Exhibit 1 gives the rider-hours of each workforce; the share of fleets shows how much "
                          "of the capacity is outside the company.",
                          f="fleet share = fleet hours ÷ (employee hours + fleet hours)",
                          calc=["total hours  = 1.85 + 3.00 = 4.85 million",
                                "fleet share  = 3.00 / 4.85 = 62%"],
                          r="62% of the rider-hours come from fleets."),
                     STEP("Replacement hires", "Monthly turnover over twelve months gives the riders who must be replaced in a year; "
                          "at €420 a hire, the cost for employees follows.",
                          f=["replacement hires = riders × monthly turnover × 12",
                             "times replaced = replacement hires ÷ riders"],
                          calc=["employees  = 1,400 × 4.5% × 12 = 756 hires",
                                "cost        = 756 × 420 = 317,520 €  (€0.32m)",
                                "times       = 756 / 1,400 = 0.54 a year",
                                "",
                                "fleets      = 2,500 × 11.8% × 12 = 3,540 hires",
                                "times       = 3,540 / 2,500 = 1.4 a year"],
                          r="The fleet workforce is replaced 1.4 times a year, employees 0.54 times."),
                     STEP("Riders per coordinator", "Exhibit 1 and the case give 3,900 riders and six coordinators.",
                          calc=["riders per coordinator = 3,900 / 6 = 650"],
                          r="One coordinator for every 650 riders."),
                 ))),
        dict(pts=1.5, topic="Performance appraisal and pay",
             stem="Evaluate the excellence score as a performance appraisal system (what it measures, which method it resembles, its side "
                  "effects). Propose an appraisal method and a pay scheme for riders, and use Exhibit 1 to compute the productivity that "
                  "converted fleet riders must reach for direct hiring to cost no more per order than the fleets.",
             answer=ans(
                 "Critique of the score, then the proposal (appraisal + pay), then the break-even productivity.",
                 ["<b>What the score is.</b> A multi-person comparison (ranking) built only on results that are easy to measure: acceptance 40%, "
                  "speed 40%, rating 20%. It has a direct pay effect, because it decides who gets the shifts with tips.",
                  "<b>Side effects.</b> It measures the wrong things (a rider who stops at a red light loses points), punishes illness and rain, "
                  "pushes risk (9.5 accidents per 100 fleet riders), creates internal competition and is opaque, against the law's transparency "
                  "rule. The course calls this an inappropriate measure: easy to count, wrong behaviour.",
                  "<b>Appraisal proposal.</b> A behaviourally anchored scale (BARS) on four or five behaviours (safe riding, punctuality, food "
                  "handling, customer care) plus objective indicators adjusted by zone and weather (orders per hour, late deliveries) and "
                  "filtered customer ratings. Monthly feedback from team captains (one per 40 riders, about 100 captains, which is also a career "
                  "step). Publish the formula to the workers' representatives.",
                  "<b>Pay proposal.</b> Fixed hourly wage (collective agreement) + variable pay per order above a threshold + a quality and safety "
                  "bonus (no accidents, complaints under 3 per 1,000) + skill-based pay for certifications (cargo bike, groceries) + shift choice "
                  "by seniority as emotional salary.",
                  "<b>Break-even productivity.</b> A converted rider must deliver about 20% more orders an hour than today's fleet riders. "
                  "Employed riders already deliver 2.3, so it is reachable with training and lower turnover, but not automatic."],
                 "Replace the ranking with a transparent appraisal that rewards safe, reliable delivery, and make 2.3 orders an hour the "
                 "productivity target of the new system.",
                 work=WORK(
                     STEP("Break-even productivity", "Exhibit 1 gives the fleet cost per rider-hour and the fleet orders per rider-hour; an "
                          "employee costs €15.80 an hour, so the question is how many orders an hour make that hour as cheap per order as "
                          "a fleet hour.",
                          f=["fleet cost per order = fleet cost per hour ÷ fleet orders per hour",
                             "break-even orders per hour = employee cost per hour ÷ fleet cost per order"],
                          calc=["fleet cost per order   = 13.20 / 1.9 = 6.95 €",
                                "break-even orders/hour = 15.80 / 6.95 = 2.27",
                                "increase on today      = 2.27 / 1.9 − 1 = 20%"],
                          r="Converted riders must reach 2.27 orders an hour, about 20% more than the 1.9 of fleet riders today; employees "
                            "already reach 2.3."),
                     STEP("Team captains", "One captain for every 40 riders, as proposed above, applied to the 3,900 riders.",
                          calc=["captains = 3,900 / 40 = 97.5, about 100"]),
                 ))),
        dict(pts=0.5, topic="Theory: appraisal methods",
             stem="Which performance appraisal method combines elements of the critical incident method and the graphic rating scale, "
                  "scoring the employee on examples of real behaviours in the job?",
             opts=[("360-degree feedback.", False),
                   ("Behaviourally anchored rating scale (BARS).", True),
                   ("Management by objectives (MBO).", False),
                   ("Written essay.", False)],
             why="BARS uses a rating scale whose points are anchored on concrete job behaviours, taken from critical incidents: it is specific "
                 "and quantifiable but slow to build. 360-degree feedback collects views from everyone around the employee; MBO judges the "
                 "achievement of agreed objectives; the written essay is a free description by the appraiser."),
        dict(pts=1.5, topic="Regulation and the numbers",
             stem="Using Exhibits 1 and 2, compare option A (hire all fleet riders) with option B (keep the hybrid model and appeal). Compute "
                  "the cost per order of each model, the annual effect of option A if converted riders deliver 1.9 or 2.3 orders an hour, and "
                  "set it against the regulatory exposure. What does the comparison say?",
             answer=ans(
                 "Cost per order first, then option A in two scenarios (including the recruitment cost Recadia would take over), then the "
                 "exposure of option B, then the conclusion.",
                 ["<b>Cost per order.</b> Employed riders cost 20% more per hour but are already cheaper per order, because they deliver "
                  "21% more orders an hour.",
                  "<b>Option A at 2.3 orders an hour.</b> It saves a little on hours, but Recadia also takes over recruitment. Net: about "
                  "€0.1m a year of extra cost, roughly neutral, plus €4.0m once.",
                  "<b>Option A at 1.9 orders an hour.</b> Productivity decides the case: at today's fleet productivity the conversion costs "
                  "about €8m a year more.",
                  "<b>Option B.</b> Keeps today's cost but leaves €30.6m on the table for 2022–2025, and the contribution claim "
                  "keeps growing by about €5m for every further year if the court agrees with the inspectorate.",
                  "<b>Scale of the problem.</b> The contribution per order covers only part of the €20m of fixed costs, hence the loss of "
                  "about €11m. Every 10 cents of delivery cost per order is about €1m.",
                  "<b>Quality.</b> If fleet orders reached employee quality, complaints would fall by about 24,500 a year."],
                 "Option A is close to cost-neutral if converted riders reach 2.27–2.3 orders an hour, and it removes a liability that grows by "
                 "about €5m a year. Option B is a bet on the courts with the brand and the strike as collateral.",
                 work=WORK(
                     STEP("Cost per order of each model", "Exhibit 1 gives the cost per rider-hour and the orders per rider-hour of each "
                          "workforce; dividing one by the other gives the delivery cost of one order.",
                          f="cost per order = cost per rider-hour ÷ orders per rider-hour",
                          calc=["employees  = 15.80 / 2.3 = 6.87 €",
                                "fleets     = 13.20 / 1.9 = 6.95 €",
                                "",
                                "cost per hour, employees vs fleets = 15.80 / 13.20 − 1 = 20%",
                                "orders per hour, employees vs fleets = 2.3 / 1.9 − 1 = 21%"],
                          r="Employees cost 20% more per hour but 0.08 € less per order."),
                     STEP("Option A at 2.3 orders an hour", "Hire the fleet riders and let them reach the productivity of today's employees: "
                          "the 5.70 million fleet orders then need fewer hours, at the employee cost per hour. Recadia also takes over the "
                          "recruitment that the fleets pay today.",
                          f=["hours needed = fleet orders ÷ orders per hour",
                             "saving = fleet cost today − cost of the same orders with employees"],
                          calc=["hours needed    = 5.70 / 2.3 = 2.478 million",
                                "cost with A      = 2.478 × 15.80 = 39.15 €m",
                                "cost today       = 3.00 × 13.20 = 39.60 €m",
                                "saving           = 39.60 − 39.15 = 0.45 €m",
                                "",
                                "hires a year     = 2,500 × 4.5% × 12 = 1,350",
                                "recruitment cost = 1,350 × 420 = 567,000 €  (0.57 €m)",
                                "net extra cost   = 0.57 − 0.45 = 0.12 €m"],
                          r="About €0.1m a year of extra cost, roughly neutral, plus €4.0m once."),
                     STEP("Option A at 1.9 orders an hour", "Same conversion, but the riders keep their current productivity: all 3.00 million "
                          "hours are paid at the employee rate.",
                          calc=["cost with A      = 3.00 × 15.80 = 47.40 €m",
                                "extra cost       = 47.40 − 39.60 = 7.80 €m",
                                "with recruitment = 7.80 + 0.57 = 8.37 €m"],
                          r="€7.8m a year more (€8.4m with recruitment): productivity decides the case."),
                     STEP("Regulatory exposure of option B", "Option B keeps the cost but not the liability: the fine and the unpaid "
                          "contributions of Exhibit 2, and the contributions that keep accruing, spread over the four years 2022–2025.",
                          calc=["exposure         = 9.6 + 21 = 30.6 €m",
                                "per extra year   = 21 / 4 = 5.25 €m"],
                          r="€30.6m on the table, growing by about €5m for every further year."),
                     STEP("Scale of the problem", "Exhibit 2 gives revenue per order, delivery cost, other variable costs and fixed costs: "
                          "the contribution per order shows why Recadia loses money.",
                          f=["contribution per order = revenue per order − delivery cost per order − other variable costs per order",
                             "operating result = orders × contribution per order − fixed costs"],
                          calc=["revenue per order    = 24.00 × 28% + 2.20 = 8.92 €",
                                "delivery per order   = 68.8 / 9.96 = 6.91 €",
                                "contribution        = 8.92 − 6.91 − 1.10 = 0.91 €",
                                "total contribution  = 9.96 × 0.91 = 9.06 €m",
                                "operating result    = 9.06 − 20.0 = −10.94 €m",
                                "10 cents per order  = 9.96 × 0.10 = 1.0 €m"],
                          r="The contribution of about €9.1m does not cover €20m of fixed costs: a loss of about €11m."),
                     STEP("Quality gain", "If fleet orders had the complaint rate of employee orders (Exhibit 1), complaints would fall by "
                          "the difference per 1,000 orders times the fleet orders.",
                          calc=["fewer complaints = 5,700,000 × (7.4 − 3.1) / 1,000 = 24,510 a year"]),
                 ))),
        dict(pts=1.0, topic="Purpose and values",
             stem="Recadia's purpose promises deliveries “fairly for everyone who makes it possible”. Is it consistent with the way Recadia "
                  "manages its riders and with its strategy? What would make it credible?",
             answer=ans(
                 "Define purpose and values, test them against the evidence, then say what turns a slogan into a commitment.",
                 ["<b>Concepts.</b> The mission says what the company does, for whom and how; values guide behaviour and "
                  "decisions; purpose is the contribution beyond profit that gives meaning to the work. They only count if they "
                  "guide hard decisions.",
                  "<b>The test fails.</b> Two classes of riders with different training (12 vs 2 hours) and safety (4.0 vs 9.5 accidents); an "
                  "opaque score; information denied to the union three times; riders without permits in the fleets; a fleet rider who does not "
                  "know who his boss is. Stakeholders read the purpose against these facts, so today it damages trust.",
                  "<b>What makes it credible.</b> Proof points: one standard of training, safety and pay for every rider who wears the jacket; "
                  "a transparent algorithm reviewed with workers' representatives; published indicators (accidents, turnover, complaints); a "
                  "rider council that meets the management every quarter."],
                 "Keep the purpose, but only with three visible commitments behind it in 2027; otherwise drop the word “fairly”.")),
        dict(pts=2.0, topic="Integrating question",
             stem="You are Pablo Ferrándiz. Write the proposal for the board of 20 December 2026: the rider model you choose (A, B, C or a mix) "
                  "with the numbers, the changes along the HR cycle, how you will deal with the union, the inspectorate, the fleets and the "
                  "investors, and the five indicators you will report in 2027.",
             answer=ans(
                 "Decision and numbers, HR changes, stakeholder plan, indicators. Keep the investors' condition (break-even 2028) visible.",
                 ["<b>Decision: A, phased over 2027, with a review of C.</b> Hire fleet riders directly city by city, largest cities first. It is "
                  "close to cost-neutral at 2.3 orders an hour (about +€0.1m a year, €4.0m once) and removes a liability of €30.6m that grows by "
                  "about €5m a year. Review the 20 smallest cities with their own numbers before deciding on C. Cover peaks with part-time and "
                  "flexible-hour contracts or a licensed temporary work agency, not with fleets.",
                  "<b>HR cycle.</b> Workforce plan by city and hour; recruitment with legal checks; 12 hours of induction for everyone; team "
                  "captains (one per 40 riders); BARS appraisal and transparent indicators instead of the ranking; pay = hourly wage + variable "
                  "per order + safety and quality bonus; a career path rider → captain → coordinator.",
                  "<b>Union.</b> An agreement before the strike: hiring calendar, an algorithm committee with workers' representatives, the end "
                  "of the ranking from March 2027.",
                  "<b>Inspectorate.</b> Regularise the riders and negotiate on the 2022–2025 bill rather than wait for 2028.",
                  "<b>Fleets.</b> Six months of transition; offer the best fleet owners roles as zone managers; no new contracts.",
                  "<b>Investors.</b> Break-even depends on contribution per order (€0.91 today): every 10 cents saved is €1m. The new model "
                  "must hold delivery cost at or below €6.87 per order.",
                  "<b>Five indicators for 2027.</b> Orders per rider-hour (≥ 2.3); delivery cost per order (≤ €6.87); monthly turnover (≤ 4.5%); "
                  "accidents per 100 riders (≤ 4.0); complaints per 1,000 orders (≤ 3.5)."],
                 "Choose direct employment, phased and tied to a productivity target, and sign it with the union before Christmas: it fixes "
                 "the legal risk, the brand and the riders at almost no extra cost per order.")),
    ],
)


# ======================================================================
# qz-n09  Orvalia Hotels: an acquisition to beat seasonality
# ======================================================================
N09 = dict(
    id="qz-n09",
    kind="new",
    order=9,
    title="Orvalia Hotels: buying into the city?",
    toc="Orvalia Hotels",
    top=[7, 5],
    meta="M&A and corporate growth, 10 points, about 3 hours",
    card=dict(sector="Hotels", type="M&A and corporate growth",
              brief="A beach-resort chain from Alicante, half empty in winter, weighs buying a 19-hotel city chain that a fund is selling for €530m.",
              ask="Bid for the city chain, at what price, and what to do if not?"),
    source=SOURCE,
    context=[
        sec(1, "A resort family",
            "Orvalia Hotels was founded in 1979 in Alicante by Tomás Orts, who turned a family guesthouse into a chain of beach resorts. His "
            "son, also Tomás Orts, has been executive chairman since 2015; the CFO, Nuria Sempere, joined from an audit firm in 2019. In 2026 "
            "Orvalia ran 28 resort hotels (four and five stars) on the Costa Blanca, the Costa del Sol and the Canary Islands, with 9,800 rooms, "
            "revenue of €410m and EBITDA of €98m. Net debt was €180m, 1.8 times EBITDA. Its guests are families and couples on holiday: 35% of "
            "room nights are sold through tour operators, 40% through online travel agencies (OTAs) and 25% directly, many of them to the 1.2 "
            "million members of its loyalty club, Orvalia Club. Its problem is the calendar. Mainland hotels are 92% full in July and August "
            "but only 48% between November and February, and nine of them close for three months every winter; only the Canary hotels work "
            "all year. Growth on the coast is also hard: few beachfront plots are left and two regions have frozen new tourist beds."),
        sec(2, "An urban chain for sale",
            "In September 2026 a private equity fund put Plazuela Urban Hotels up for sale, seven years after buying it. Plazuela has 19 "
            "four-star hotels with 3,100 rooms in Madrid, Barcelona, Valencia, Seville, Málaga, Bilbao, Lisbon and Porto: 5 owned, 11 leased "
            "and 3 run under management contracts. In 2026 it had revenue of €165m and EBITDA of €38m. Its customers are business travellers "
            "(45% of room nights), city-break tourists and events: meetings, incentive trips, conferences and exhibitions (MICE). Occupancy is "
            "81% across the year, with peaks in spring and autumn and a trough in August. Plazuela is known for a strong revenue management "
            "team that changes prices hundreds of times a day, a modern cloud property management system and a lifestyle brand that does well "
            "with guests under 40. The fund asks €530m for the company, free of debt. The CEO, Andrés Villalba, and 14 hotel general managers "
            "will receive a retention bonus if they stay 18 months after the sale."),
        sec(3, "The case for the deal",
            "Tomás Orts sees the deal as the answer to seasonality: cities fill in winter, when his resorts are empty. Nuria Sempere's team "
            "and its advisers have valued Plazuela on its own (standalone) at €430m with a discounted cash flow model and have estimated the "
            "synergies of putting both chains together (Exhibit 2). Cost synergies would come from purchasing for 12,900 rooms, "
            "shared central services and moving bookings from OTAs to the direct channel. Revenue synergies would come from offering city "
            "stays to Orvalia Club members, selling winter incentive trips and conferences in the resorts to Plazuela's corporate clients, and "
            "reopening three mainland resorts in winter for events. The deal would be financed with €350m of new bank debt and €180m of equity "
            "from the family holding. Orvalia's bank loans carry a covenant: net debt must stay at or below four times EBITDA."),
        sec(4, "The doubts",
            "Not everybody is convinced (Exhibit 3). The two chains sell in different ways: a resort sells months ahead, much of it to tour "
            "operators, while a city hotel sells at the last minute on mobile phones. Six of Plazuela's eleven leases contain a change-of-"
            "control clause that requires the landlord's consent. Plazuela's revenue managers fear being moved onto Orvalia's systems. "
            "Integration would cost €20m after tax (IT migration, rebranding, severance), and Orvalia has never run a city hotel. A rival "
            "resort chain is also bidding, which pushes the price up. The strategy team has also costed two alternatives: a commercial alliance "
            "with an urban chain (a shared loyalty programme and joint sales of events) and organic growth with a new brand, “Orvalia City”, "
            "opening six leased hotels by 2031."),
        sec(5, "The decision",
            "Binding offers are due on 31 January 2027. Two members of the family fear the debt; an independent director asks what Orvalia "
            "knows about city hotels that the fund does not. The board has asked Nuria Sempere for a recommendation: bid or not, at what "
            "price, and what to do otherwise."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Orvalia and Plazuela in 2026",
             html=tbl(["", "Orvalia Hotels", "Plazuela Urban Hotels"], [
                 ("Hotels", "28", "19"),
                 ("Rooms", "9,800", "3,100"),
                 ("Revenue (€m)", "410", "165"),
                 ("EBITDA (€m)", "98", "38"),
                 ("EBITDA margin", "23.9%", "23.0%"),
                 ("Average occupancy over the year", "71%", "81%"),
                 ("Occupancy November–February (mainland for Orvalia)", "48%", "79%"),
                 ("Occupancy July–August", "92%", "66%"),
                 ("Average daily rate (€)", "132", "148"),
                 ("Room nights by channel: tour operators / OTAs / direct", "35% / 40% / 25%", "5% / 55% / 40%"),
                 ("Hotels owned / leased / managed", "24 / 4 / 0", "5 / 11 / 3"),
                 ("Net debt (€m)", "180", "sold free of debt"),
                 ("Employees", "4,600", "1,750"),
             ])),
        dict(title="Exhibit 2. The deal and the alternatives (advisers' and strategy team's estimates)",
             html=tbl(["Deal item", "Value"], [
                 ("Asking price, enterprise value, free of debt (€m)", "530"),
                 ("Standalone value of Plazuela, discounted cash flow (€m)", "430"),
                 ("Recent urban hotel deals in Spain and Portugal, EV/EBITDA", "11.0x–12.5x"),
                 ("Cost synergies, run-rate EBITDA (€m): purchasing 4.0, central services 3.5, OTA commissions saved 2.5", "10.0"),
                 ("Revenue synergies, run-rate EBITDA (€m): Club city stays, winter events in resorts, incentive trips", "6.0"),
                 ("Tax rate on synergies", "25%"),
                 ("Phasing", "year 1: 50% of cost synergies, no revenue synergies; 100% of both from year 2"),
                 ("One-off integration costs, after tax, paid at closing (€m)", "20"),
                 ("Discount rate", "10%"),
                 ("Financing (€m)", "350 bank debt + 180 family equity"),
                 ("Bank covenant", "net debt / EBITDA ≤ 4.0x"),
             ]) +
             "<p>Value synergies as a perpetuity without growth: annual after-tax amount / discount rate.</p>" +
             tbl(["Alternative", "Acquire Plazuela", "Alliance with an urban chain", "Organic: “Orvalia City”"], [
                 ("Capital needed (€m)", "530 + 20 integration", "none", "60 (fit-out of 6 leased hotels)"),
                 ("EBITDA added at run rate (€m)", "38 + 16 synergies", "3.0, minus 0.5 a year of running cost", "12.0 (6 hotels × 2.0)"),
                 ("Time to full effect", "2 years", "1 year", "5–6 years (2032)"),
                 ("Control", "full", "low (contract)", "full"),
                 ("Reversibility", "low", "high", "medium (leases of 15–20 years)"),
                 ("Main risk", "overpaying, integration, debt", "dependence on the partner, limited synergies", "no urban know-how, slow, rents"),
             ], num=set())),
        dict(title="Exhibit 3. Voices (December 2026)",
             html=voices([
                 ("Tomás Orts, executive chairman", "Every winter we close nine hotels and send 1,200 people home. Cities fill in winter. We will not see a deal like this again this decade."),
                 ("Nuria Sempere, CFO", "At 530 we pay today for synergies we have not delivered yet. And at almost four times EBITDA, one bad summer breaks the covenant."),
                 ("Andrés Villalba, CEO of Plazuela", "Our guests book on their phone on Tuesday for Thursday. A resort sells a year ahead to a tour operator. Those are two different businesses."),
                 ("Head of Orvalia Club", "Forty per cent of our members live in Madrid, Barcelona or Valencia, and we offer them nothing between October and May."),
                 ("Revenue manager, Plazuela", "We change prices hundreds of times a day. If they move us onto the resorts' system, half my team will leave."),
                 ("Landlord of six Plazuela hotels", "A change of control needs my consent. My rents are below market. We will talk."),
                 ("Independent director", "What do we know about running city hotels that the fund does not?"),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Growth logic: Ansoff and related growth",
             stem="What kind of growth would buying Plazuela be, in Ansoff's matrix and in the course's terms (horizontal integration, related "
                  "or unrelated diversification, internal or external development)? Use Exhibit 1 to give at least three arguments with "
                  "numbers for the strategic logic of the deal, and state its main strategic doubt.",
             answer=ans(
                 "Classify the move first, then the arguments for it with numbers, then the doubt that could make the classification wrong.",
                 ["<b>Classification.</b> Same industry, bought rather than built: horizontal growth through external development. In Ansoff's matrix it is market development (new segments: business travel, events, city breaks; "
                  "new places: cities and Portugal) with a different product, the urban hotel, so it sits on the border with related "
                  "diversification: the value must come from shared resources (loyalty club, purchasing, "
                  "distribution, know-how).",
                  "<b>Counter-seasonality.</b> Plazuela is 79% full in November–February when Orvalia's mainland hotels are at 48%, and 66% in "
                  "July–August when Orvalia is at 92%. Together: revenue €575m, EBITDA €136m; Plazuela would be 28.7% of revenue, "
                  "earned mostly in Orvalia's empty months.",
                  "<b>Customers and channels.</b> 1.2 million Club members, 40% of them in the cities where Plazuela operates. Plazuela sells "
                  "40% direct against Orvalia's 25%, and both pay OTAs heavily (40% and 55% of room nights), so moving bookings direct saves "
                  "commissions.",
                  "<b>Capabilities Orvalia lacks.</b> Revenue management, a cloud property system and a brand that works with under-40s.",
                  "<b>No room to grow at home.</b> Few beachfront plots and frozen tourist beds: growth must come from somewhere else.",
                  "<b>The doubt: how related is it?</b> Plazuela sells 5% through tour operators against Orvalia's 35%, books at the last minute "
                  "and serves business travellers. If few activities can really be shared, the deal behaves like unrelated diversification, "
                  "where value comes only from the parent's management skills, and Orvalia has none in cities (independent director)."],
                 "The strategic logic is real (seasonality, Club, channels), but it rests on revenue synergies between two different ways of "
                 "selling a room. That is what the price must be tested against.",
                 work=WORK(
                     STEP("Size of the combined group", "Add the revenue and EBITDA of Orvalia and Plazuela from Exhibit 1, and see how much "
                          "of the group Plazuela would be.",
                          f="Plazuela's share = Plazuela revenue ÷ combined revenue",
                          calc=["revenue  = 410 + 165 = 575 €m",
                                "EBITDA   = 98 + 38 = 136 €m",
                                "share    = 165 / 575 = 28.7%"],
                          r="Plazuela would be 28.7% of the combined revenue."),
                 ))),
        dict(pts=2.0, topic="Synergies, premium and NPV",
             stem="Classify the synergies of Exhibit 2 (cost, revenue, other). Compute the acquisition premium and the net present value of "
                  "the synergies (after tax, perpetuity at 10%, with the phasing and the integration costs). Repeat with a 50% haircut on "
                  "revenue synergies. Is the premium justified? What is the most you would bid?",
             answer=ans(
                 "Classification, premium, NPV of synergies step by step in two scenarios, comparison with the premium, walk-away price.",
                 ["<b>Classification.</b> Cost (economies of scale): purchasing €4.0m, central services €3.5m, OTA commissions €2.5m. Revenue: "
                  "Club city stays, winter events and incentive trips (€6.0m). Others, not in the numbers: steadier cash flows across the year, "
                  "diversification, talent (revenue management), technology and a younger brand.",
                  "<b>Premium.</b> €100m, a 23.3% premium over the standalone value.",
                  "<b>Phasing.</b> In year 1 Orvalia misses half the cost synergies and all the revenue synergies; that shortfall is "
                  "discounted one year and taken off the perpetuity.",
                  "<b>NPV of synergies.</b> €92.5m after integration costs. Against a €100m premium, the deal destroys €7.5m of value even "
                  "if every synergy is delivered.",
                  "<b>With a 50% haircut on revenue synergies</b> (prudent, as they are the least certain): NPV falls to €72.0m and the "
                  "deal destroys about €28m.",
                  "<b>Walk-away price.</b> Standalone value + NPV of synergies: €522.5m if everything goes right, €502m in the prudent case "
                  "and €481.6m with cost synergies only."],
                 "At €530m the premium is not justified: it pays the seller for more than the synergies are worth even in the best case. Bid "
                 "around €480m (cost synergies only) and walk away above €500m.",
                 work=WORK(
                     STEP("Acquisition premium", "The premium is what the asking price of Exhibit 2 pays above the standalone value of Plazuela.",
                          f=["premium = asking price − standalone value",
                             "premium % = premium ÷ standalone value"],
                          calc=["premium   = 530 − 430 = 100 €m",
                                "premium % = 100 / 430 = 23.3%"],
                          r="Orvalia would pay €100m, 23.3%, over the standalone value."),
                     STEP("Synergies after tax, as perpetuities", "Exhibit 2 gives the run-rate EBITDA of the synergies; tax at 25% leaves "
                          "the annual cash, and a perpetuity without growth turns it into a value today.",
                          f=["after-tax synergy = run-rate EBITDA × (1 − tax rate)",
                             "value of a perpetuity = annual amount ÷ discount rate"],
                          calc=["cost       = 10.0 × (1 − 25%) = 7.5 €m a year",
                                "revenue    = 6.0 × (1 − 25%) = 4.5 €m a year",
                                "",
                                "cost value    = 7.5 / 0.10 = 75 €m",
                                "revenue value = 4.5 / 0.10 = 45 €m",
                                "total value   = 75 + 45 = 120 €m"]),
                     STEP("Phasing in year 1", "In year 1 only half of the cost synergies arrive and no revenue synergies; the perpetuity "
                          "assumed the full amount from year 1, so the missing cash is discounted one year and deducted.",
                          f="PV of the shortfall = missing cash in year 1 ÷ (1 + discount rate)",
                          calc=["missing cost synergies = 7.5 × 50% = 3.75 €m",
                                "missing in year 1      = 3.75 + 4.5 = 8.25 €m",
                                "PV of the shortfall    = 8.25 / 1.10 = 7.5 €m"]),
                     STEP("NPV of the synergies", "Value of the synergies, less the year-1 shortfall, less the integration costs of "
                          "€20m paid at closing.",
                          f=["NPV = value of synergies − PV of the shortfall − integration costs",
                             "value created or destroyed = NPV − premium"],
                          calc=["NPV       = 120 − 7.5 − 20 = 92.5 €m",
                                "result    = 92.5 − 100 = −7.5 €m"],
                          r="NPV of €92.5m against a €100m premium: €7.5m of value destroyed even if every synergy is delivered."),
                     STEP("With a 50% haircut on revenue synergies", "Revenue synergies are the least certain, so halve them: the perpetuity "
                          "and the year-1 shortfall change.",
                          calc=["revenue per year = 4.5 × 50% = 2.25 €m",
                                "revenue value    = 2.25 / 0.10 = 22.5 €m",
                                "year-1 shortfall = 3.75 + 2.25 = 6.0 €m",
                                "PV of shortfall  = 6.0 / 1.10 = 5.5 €m",
                                "NPV              = 75 + 22.5 − 5.5 − 20 = 72.0 €m",
                                "result           = 72.0 − 100 = −28.0 €m"],
                          r="NPV of €72.0m: the deal destroys about €28m."),
                     STEP("Walk-away price", "The most Orvalia can pay without destroying value is the standalone value plus the NPV of the "
                          "synergies it expects to deliver. The cautious case counts only the cost synergies.",
                          f="maximum price = standalone value + NPV of synergies",
                          calc=["all synergies   = 430 + 92.5 = 522.5 €m",
                                "50% haircut     = 430 + 72.0 = 502.0 €m",
                                "",
                                "PV of shortfall = 3.75 / 1.10 = 3.41 €m",
                                "NPV, cost only  = 75 − 3.41 − 20 = 51.6 €m",
                                "cost only price = 430 + 51.6 = 481.6 €m"],
                          r="Walk-away between €500m and €522m; bid around €480m on cost synergies alone."),
                 ))),
        dict(pts=1.0, topic="Valuation multiple and leverage",
             stem="Using Exhibits 1 and 2, compute the EV/EBITDA multiple of the asking price and of the standalone value and compare them "
                  "with recent deals. Then compute Orvalia's leverage after the deal and its headroom against the covenant. What does it mean "
                  "for the bid?",
             answer=ans(
                 "Two multiples, comparison with the market range, leverage and headroom, implication.",
                 ["<b>Multiples.</b> The asking price is 13.9x EBITDA and the standalone value 11.3x, against recent deals at 11.0x–12.5x. The "
                  "asking price is above the top of the range, which would be worth €475m.",
                  "<b>Leverage after the deal.</b> Net debt of €530m on EBITDA of €136m is 3.9x, against a covenant of 4.0x.",
                  "<b>Headroom.</b> The covenant allows €544m of net debt: only €14m of room. Put differently, EBITDA could fall "
                  "only by €3.5m, or 2.6%, before the covenant breaks: one bad summer, as the CFO says."],
                 "At €530m the bid is expensive on multiples and dangerous on debt. A lower price, more equity or a sale-and-leaseback of some "
                 "of Plazuela's five owned hotels would be needed to keep leverage near 3.5x.",
                 work=WORK(
                     STEP("EV/EBITDA multiples", "Divide the asking price and the standalone value of Exhibit 2 by Plazuela's EBITDA of "
                          "Exhibit 1, and compare with the 11.0x–12.5x of recent deals.",
                          f="EV/EBITDA = enterprise value ÷ EBITDA",
                          calc=["asking price     = 530 / 38 = 13.9x",
                                "standalone value = 430 / 38 = 11.3x",
                                "top of the range = 12.5 × 38 = 475 €m"],
                          r="The asking price is above the top of the market range, which would give €475m."),
                     STEP("Leverage after the deal", "The deal adds €350m of new bank debt to Orvalia's net debt of €180m and Plazuela's "
                          "EBITDA to Orvalia's.",
                          f="leverage = net debt ÷ EBITDA",
                          calc=["net debt = 180 + 350 = 530 €m",
                                "EBITDA   = 98 + 38 = 136 €m",
                                "leverage = 530 / 136 = 3.9x"],
                          r="Leverage of 3.9x against a covenant of 4.0x."),
                     STEP("Headroom against the covenant", "How much more debt the covenant allows, and how far EBITDA can fall before it "
                          "is breached.",
                          f=["maximum net debt = covenant × EBITDA",
                             "minimum EBITDA = net debt ÷ covenant"],
                          calc=["maximum net debt = 4.0 × 136 = 544 €m",
                                "room             = 544 − 530 = 14 €m",
                                "minimum EBITDA   = 530 / 4.0 = 132.5 €m",
                                "possible fall    = 136 − 132.5 = 3.5 €m",
                                "fall in %        = 3.5 / 136 = 2.6%"],
                          r="Only €14m of debt room: EBITDA can fall just 2.6% before the covenant breaks."),
                 ))),
        dict(pts=1.5, topic="Integration risks",
             stem="Identify the main integration risks of the deal (financial, legal, operational, cultural and people, customers and brand, "
                  "competitors) with case evidence, and propose how to reduce each one in the first 100 days.",
             answer=ans(
                 "One line per risk family with the evidence and the mitigation, then the integration approach in one sentence.",
                 ["<b>Financial.</b> Paying more than the synergies are worth (question 2) and leverage of 3.9x (question 3). Mitigation: "
                  "walk-away price, more equity, track synergies quarterly against the plan.",
                  "<b>Legal.</b> Six leases with change-of-control clauses and landlords with below-market rents who will ask for more. "
                  "Mitigation: make landlord consent a condition before signing and price any rent increase into the bid.",
                  "<b>Operational.</b> Two property and revenue management systems; Plazuela's is newer. Mitigation: keep Plazuela's systems and "
                  "move Orvalia's direct channel towards them, not the other way round.",
                  "<b>Cultural and people.</b> A family resort culture against a fund-run urban chain; the CEO and 14 general managers are tied "
                  "only for 18 months; the revenue team threatens to leave. Mitigation: retention plans of 36 months linked to synergy targets, "
                  "Villalba as head of the urban division, no forced move to resort processes.",
                  "<b>Customers and brand.</b> Rebranding a lifestyle brand liked by under-40s could lose them; OTAs may push Plazuela down "
                  "their rankings if bookings move direct. Mitigation: keep the Plazuela brand, link it to Orvalia Club, move channels gradually.",
                  "<b>Competitors.</b> A rival bidder (risk of overpaying: the winner's curse) and urban chains reacting with offers to "
                  "Plazuela's corporate clients. Mitigation: discipline on price; early calls to the top corporate accounts."],
                 "Integrate the back office (purchasing, central services, loyalty) and preserve the front office (brand, revenue management, "
                 "general managers) under an integration office that reports to the board every month.")),
        dict(pts=0.5, topic="Theory: acquisition premium",
             stem="Which statement about acquisition premiums is correct?",
             opts=[("A premium is justified whenever the target is a well-run company with a strong brand.", False),
                   ("A premium is justified only if the present value of the synergies, net of integration costs, is at least as large as the "
                    "premium; since premiums often exceed 30% and most acquisitions destroy value for the buyer, the buyer should set a "
                    "walk-away price before bidding.", True),
                   ("Revenue synergies are more certain than cost synergies, so they should carry most of the premium.", False),
                   ("The premium is the difference between the price paid and the book value of the target's assets.", False)],
             why="The buyer's shareholders only gain if the synergies it creates are worth more than what it pays above standalone value. A good "
                 "company is already in the standalone value; revenue synergies are the least certain; and the premium is measured against "
                 "the standalone (or pre-bid market) value, not against book value."),
        dict(pts=1.5, topic="Alternatives: alliance or organic growth",
             stem="Compare the acquisition with the alliance and with organic growth (Exhibit 2) on control, speed, capital, risk, "
                  "reversibility and EBITDA per euro invested. Under which conditions would each be the best choice?",
             answer=ans(
                 "A short comparison with numbers, then the condition under which each option wins.",
                 ["<b>Acquisition.</b> €550m for €54m of EBITDA at run rate (10.2 times), in about two "
                  "years. Full control, low reversibility, the highest risk (price, debt, integration).",
                  "<b>Alliance.</b> A long-term commercial contract: €2.5m a year with no capital, in one year, "
                  "fully reversible, little control. It tests the riskiest assumption of the deal, the revenue synergies from Club members and "
                  "events, at almost no cost.",
                  "<b>Organic growth.</b> €60m for €12m of EBITDA (5.0 times), the cheapest per euro, but only from 2032, "
                  "and it needs urban know-how Orvalia does not have; the leases lock it in for 15–20 years. No sharing of profits and no "
                  "cultures to merge, as the course notes, but slow.",
                  "<b>When each wins.</b> Acquisition: only at a price below the walk-away (about €500m) and with Plazuela's team retained. "
                  "Alliance: when the fit is uncertain, as now, or the price is too high. Organic: once Orvalia has learned the urban business, "
                  "for example after two or three years of alliance."],
                 "If the price stays at €530m, the better path is alliance now and organic growth later, opening first in Madrid and Valencia, "
                 "where many Club members live.",
                 work=WORK(
                     STEP("Capital per euro of EBITDA", "For each option, the capital needed and the EBITDA it adds at run rate (Exhibit 2); "
                          "the ratio shows what each euro of EBITDA costs.",
                          f="capital per euro of EBITDA = capital needed ÷ EBITDA added",
                          calc=["acquisition capital = 530 + 20 = 550 €m",
                                "acquisition EBITDA  = 38 + 16 = 54 €m",
                                "acquisition ratio   = 550 / 54 = 10.2x",
                                "",
                                "alliance EBITDA     = 3.0 − 0.5 = 2.5 €m a year, no capital",
                                "",
                                "organic EBITDA      = 6 × 2.0 = 12 €m",
                                "organic ratio       = 60 / 12 = 5.0x"],
                          r="Organic growth is the cheapest per euro (5.0x) but arrives in 2032; the alliance needs no capital; the acquisition "
                            "costs 10.2x."),
                 ))),
        dict(pts=2.0, topic="Integrating question",
             stem="You are Nuria Sempere. Write the recommendation for the board before the binding offer of 31 January 2027: bid or not, at "
                  "what maximum price and with which conditions; how you would finance and integrate Plazuela if Orvalia wins; and what Orvalia "
                  "should do if it loses or walks away.",
             answer=ans(
                 "Decision and price, conditions, financing, integration model with indicators, plan B. Use the numbers of questions 2 and 3.",
                 ["<b>Decision.</b> Bid, with discipline: first offer €480m (430 + 51.6 of cost-only synergy value), walk-away €500m (prudent "
                  "synergy value 72.0 gives 502). Do not follow the rival bidder above it: at €530m Orvalia would destroy between €7.5m and €28m.",
                  "<b>Conditions.</b> Consent from the landlords of the six leases; retention of Villalba and the revenue team for 36 months; "
                  "Plazuela keeps its brand and systems.",
                  "<b>Financing.</b> At €500m with the same €180m of equity, debt is €320m and leverage 3.7x, "
                  "below 4.0x with room for a weak season; a sale-and-leaseback of some owned hotels would add more room.",
                  "<b>Integration.</b> Plazuela as the urban division, led by its CEO; integrate purchasing, central services, Club and event "
                  "sales; an integration office tracking synergies quarterly. Indicators: cost synergies delivered (€5m in year 1, half the run "
                  "rate), winter occupancy of mainland resorts (48% → 55%), direct booking share, Club members' city stays, retention of "
                  "general managers, leverage (≤ 3.75x).",
                  "<b>Plan B if Orvalia loses or walks away.</b> A commercial alliance with an urban chain (possibly with Plazuela's new owner) "
                  "for €2.5m a year at no capital, and a pilot of “Orvalia City” with two leased hotels in Madrid and Valencia."],
                 "Bid up to €500m and no further: the strategic logic is sound, but at €530m Orvalia would pay the seller for synergies that "
                 "only Orvalia can create.",
                 work=WORK(
                     STEP("Financing at the walk-away price", "At a price of €500m, with the same €180m of equity from the family holding, the "
                          "rest is new bank debt; leverage is net debt over the combined EBITDA of Exhibit 1.",
                          f=["new debt = price − equity",
                             "leverage = (Orvalia's net debt + new debt) ÷ combined EBITDA"],
                          calc=["new debt   = 500 − 180 = 320 €m",
                                "net debt   = 180 + 320 = 500 €m",
                                "leverage   = 500 / 136 = 3.7x"],
                          r="Leverage of 3.7x, below the 4.0x covenant."),
                     STEP("Cost synergies in year 1", "The indicator for year 1 is half of the run-rate cost synergies of Exhibit 2.",
                          calc=["year 1 target = 10.0 × 50% = 5.0 €m"]),
                 ))),
    ],
)


# ======================================================================
# qz-n10  Aceites Valcorza: integrate, grow or diversify?
# ======================================================================
N10 = dict(
    id="qz-n10",
    kind="new",
    order=10,
    title="Aceites Valcorza: integrate, grow or diversify?",
    toc="Aceites Valcorza",
    top=[7, 6],
    meta="Corporate strategy and industry life cycle, 10 points, about 3 hours",
    card=dict(sector="Olive oil", type="Corporate strategy and industry life cycle",
              brief="A family olive-oil packer from Jaén, with over half its volume in private label, was exposed when drought sent bulk oil prices soaring.",
              ask="Buy olive groves or sign supply contracts, and where should it grow?"),
    source=SOURCE,
    context=[
        sec(1, "A bottler in Jaén",
            "Aceites Valcorza was founded in 1962 by Manuel Valcorza as a trader of bulk olive oil and became a bottler with its own brand in "
            "the 1980s. Today it buys bulk oil from about 40 cooperative mills in Jaén and Córdoba, blends it, refines part of it "
            "and bottles it in its plant near Jaén. In 2026 it sold 62,000 tonnes, with revenue of €310m, EBITDA of €17.0m (5.5% of revenue) "
            "and 410 employees. It has four businesses (Exhibit 2): the Valcorza brand in Spanish supermarkets, well known in Andalusia and "
            "Madrid; private-label oil for two of the largest Spanish supermarket chains, which is 55% of its volume; branded "
            "extra virgin olive oil (EVOO) exported to the United States, Mexico and China; and bulk sales and by-products. The CEO is Manuel "
            "Valcorza, the founder's son, aged 61. His daughter Inés, 34, runs exports and is expected to succeed him; the CFO, Rafael Moya, "
            "came from a food multinational."),
        sec(2, "Two years of drought",
            "In 2023 and 2024 drought halved the Spanish olive harvest. The price of bulk EVOO at origin, €2.4/kg in 2019, reached €7.9/kg in "
            "2024 (Exhibit 1). Valcorza buys 85% of its oil on the spot market, so it paid the new prices at once, but its private-label "
            "contracts revised prices only every quarter and the supermarkets resisted each increase. EBITDA fell to €4m in 2024, Valcorza "
            "lost a private-label tender, and many households switched to sunflower oil. By 2026 the price had come back to €4.1/kg and "
            "volumes had partly recovered, but the family had learned that supply and price risk are the core of its business. Exports taught "
            "a second lesson: American importers ask for single-estate oil traceable to the grove and the harvest, which Valcorza, buying from "
            "40 cooperatives, struggles to guarantee."),
        sec(3, "A mature market at home, growth abroad",
            "Spanish households buy less olive oil than they used to, and supermarkets sell a growing share under their own labels. "
            "Valcorza's branded sales in Spain shrink 4% a year, its private label grows 1% and its exports grow 14%. Meanwhile new uses of the "
            "olive are appearing: extracts from olive leaves and from mill residues are sold as cosmetics and food supplements "
            "(nutraceuticals) through pharmacies, a small market that grows fast in Spain. The two supermarket chains that buy Valcorza's "
            "private label negotiate hard: they can switch to several other bottlers, they decide which brands get shelf space, and in "
            "2024 they made Valcorza absorb most of the price increase for a whole quarter."),
        sec(4, "Proposals on the table",
            "Two proposals deal with supply (Exhibit 3). Manuel wants to buy a 2,400-hectare irrigated hedgerow olive estate with its own mill "
            "near Úbeda for €52m: “a Valcorza should own olive trees”. At maturity it would produce 14,000 tonnes of oil a year at an all-in "
            "cost of €3.9/kg. Inés prefers five-year contracts with four second-degree cooperatives for 25,000 tonnes a year, at the market "
            "price but within a floor and a cap, with a premium for traceable oil and a team of Valcorza agronomists working with the growers. "
            "Five more proposals deal with growth: a private-label tender with a third supermarket chain, a premium EVOO brand in the United "
            "States, new formats in Spain, olive-based cosmetics and nutraceuticals, and a 40 MW solar farm on land the family owns, proposed "
            "by Manuel's brother, who sits on the board. The CFO reminds everybody that net debt is €40m and that the banks will not lend "
            "beyond 3.5 times EBITDA."),
        sec(5, "The decision",
            "The family board (Manuel, his brother, Inés, the CFO and one independent director) meets in February 2027. Manuel has asked Inés "
            "to prepare the plan: how to secure supply, where to grow, and what to do with private label."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Market data (simplified)",
             html=tbl(["", "2019", "2022", "2024", "2026"], [
                 ("Spanish household olive oil consumption (thousand t)", "400", "390", "300", "345"),
                 ("Private-label share of olive oil sold in Spanish supermarkets", "52%", "58%", "63%", "61%"),
                 ("US olive oil imports, index (2019 = 100)", "100", "118", "112", "131"),
                 ("World exports of bottled EVOO, index (2019 = 100)", "100", "121", "118", "140"),
                 ("Olive-based cosmetics and nutraceuticals sold in Spain (€m)", "40", "62", "85", "110"),
             ]) +
             tbl(["Bulk EVOO price at origin (€/kg)", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "Average"], [
                 ("Yearly average", "2.4", "2.6", "3.1", "3.6", "6.2", "7.9", "5.3", "4.1", "4.4"),
             ])),
        dict(title="Exhibit 2. Valcorza by business, 2026",
             html=tbl(["Business", "Volume (thousand t)", "Revenue (€m)", "Gross margin", "Gross profit (€m)", "Volume growth 2024–2026 (per year)"], [
                 ("Branded oil, Spain", "16", "96", "18%", "17.3", "−4%"),
                 ("Private label, Spain", "34", "150", "6%", "9.0", "+1%"),
                 ("Branded EVOO exports (US, Mexico, China)", "8", "56", "26%", "14.6", "+14%"),
                 ("Bulk sales and by-products", "4", "8", "9%", "0.7", "0%"),
                 ("<b>Total</b>", "<b>62</b>", "<b>310</b>", "<b>13.4%</b>", "<b>41.6</b>", ""),
             ]) +
             "<p>Overheads (sales, marketing, structure): €24.6m. EBITDA: €17.0m. Net debt: €40m. Banks' limit: net debt of 3.5 times "
             "EBITDA. 85% of the oil is bought on the spot market from about 40 cooperatives.</p>"),
        dict(title="Exhibit 3. Supply and growth options",
             html=tbl(["Supply option", "A. Buy an olive estate with a mill", "B. Five-year contracts with four cooperatives"], [
                 ("Investment (€m)", "52", "none; €1.2m a year for agronomists and traceability software"),
                 ("Volume covered", "14,000 t a year at maturity (2029)", "25,000 t a year from 2027"),
                 ("Cost or price of the oil", "all-in production cost €3.9/kg", "market price at origin with a floor of €3.2/kg and a cap of €5.6/kg, plus a quality premium of €0.10/kg"),
                 ("Quality and traceability", "full", "high (Valcorza agronomists in the groves)"),
                 ("Flexibility", "low: trees last 50 years; water rights were cut by half in 2023", "medium: renegotiated every five years"),
             ], num=set()) +
             tbl(["Growth option", "Investment (€m)", "Extra revenue by 2029 (€m)", "Gross margin", "Notes"], [
                 ("G0. Private-label tender with a third supermarket chain", "0", "55", "5%", "three-year contract, price revised every quarter"),
                 ("G1. Premium EVOO brand in the United States", "9 (2027–2029, €3m a year)", "40", "26%", "own import office and a national distributor"),
                 ("G2. New formats in Spain: spray, flavoured, organic, single-dose for hotels", "3", "12", "22%", "existing supermarket and hotel channels"),
                 ("G3. Olive-based cosmetics and nutraceuticals", "6", "10", "45%", "pharmacy channel, new regulation and R&amp;D"),
                 ("G4. 40 MW solar farm on family land", "28", "–", "–", "€2.4m of cash a year; no link with oil"),
             ], num={1, 2, 3})),
    ],
    questions=[
        dict(pts=1.5, topic="Industry life cycle",
             stem="Use the industry life cycle (introduction, growth, maturity, decline) to place Valcorza's markets, with evidence from "
                  "Exhibits 1 and 2 (compute growth rates). Which strategy does each stage call for, and what does it imply for Valcorza's "
                  "portfolio?",
             answer=ans(
                 "One line per market with its growth rate and stage, the strategy that stage calls for, then the portfolio conclusion.",
                 ["<b>Olive oil in Spain: maturity sliding into decline.</b> Household consumption falls 13.8% from 2019 to 2026, "
                  "about 2.1% a year; private label up from 52% to 61% of supermarket volume (commoditisation); Valcorza's brand −4% a year. "
                  "Strategy: efficiency, defend a profitable segment or niche, harvest what does not pay. In decline the course options are "
                  "leadership, niche, harvest or divest.",
                  "<b>Branded EVOO abroad: growth.</b> US imports index 131, about 3.9% a year; world exports of bottled EVOO 140, about 4.9% a "
                  "year; Valcorza's exports +14% a year. Strategy: invest in brand, distribution and traceable supply to win share while the "
                  "market grows.",
                  "<b>Olive cosmetics and nutraceuticals: introduction to early growth.</b> €40m to €110m in seven years, about 15.5% a year, "
                  "from a small base. Strategy: small bets, learn, find partners; the dominant design and channel are not set yet.",
                  "<b>Bulk and by-products: mature commodity</b> (0% growth, 9% margin).",
                  "<b>Portfolio.</b> The mature domestic businesses generate the cash (branded Spain: €17.3m of gross profit), the growth "
                  "business earns the best margin (exports 26%) and private label is 48% of revenue but only 22% of gross profit."],
                 "Use the cash of the mature Spanish brand to fund exports, treat private label as a business to harvest or reprice, and "
                 "enter cosmetics only with a small bet.",
                 work=WORK(
                     STEP("Growth of the markets", "Where each market stands in its life cycle. Spanish household consumption and the "
                          "cosmetics market are taken from Exhibit 1 (2019 to 2026, seven years); the US and world indexes start at 100 in 2019.",
                          f=["change = value 2026 ÷ value 2019 − 1",
                             "yearly rate = (value 2026 ÷ value 2019) to the power 1/7, minus 1"],
                          calc=["Spanish consumption    = 345 / 400 − 1 = −13.8%",
                                "   per year           = −2.1%",
                                "US olive oil imports  = 131 / 100 = 1.31; per year +3.9%",
                                "world bottled exports = 140 / 100 = 1.40; per year +4.9%",
                                "olive cosmetics       = 110 / 40 = 2.75; per year +15.5%"],
                          r="Spain is mature and sliding; exports and the US market are growing; cosmetics is small and fast."),
                     STEP("Weight of private label", "How much of Valcorza's revenue and gross profit comes from private label (Exhibit 2).",
                          f="share = private label ÷ total",
                          calc=["share of revenue       = 150 / 310 = 48%",
                                "share of gross profit  = 9.0 / 41.6 = 22%"],
                          r="Private label is about half of revenue but a fifth of gross profit."),
                 ))),
        dict(pts=2.0, topic="Vertical integration and transaction costs",
             stem="Explain the transaction cost view of vertical integration. Use it to evaluate options A (buy the estate) and B (long-term "
                  "contracts): for A compute the annual saving at the 2019–2026 average price, the payback, and the result in a cheap year "
                  "(2019) and an expensive one (2024); for B compute its yearly cost and the effect of the cap in 2024 and of the floor in "
                  "2019. What does each option really buy Valcorza, and can it afford it?",
             answer=ans(
                 "Theory in three lines, option A with numbers, option B with numbers, then the comparison (what is bought, at what risk, with "
                 "what debt).",
                 ["<b>Transaction cost view.</b> Every market transaction has costs: searching, negotiating, "
                  "contracting, monitoring, enforcing and making investments specific to the partner. A firm should integrate when these exceed "
                  "the internal administrative costs of doing the activity itself (Ct &gt; Cadm), which is likely when the asset is specific, "
                  "uncertainty is high and transactions are frequent. Long-term contracts and alliances are hybrids in between.",
                  "<b>A: saving.</b> At the average price the estate saves €7.0m a year and pays back in 7.4 years. It covers 23% of needs.",
                  "<b>A: volatility.</b> In 2019 own oil would have cost €21.0m more than buying it; in 2024 it would have saved €56.0m. "
                  "And a drought hits Valcorza's own trees too (water rights were cut by half in 2023).",
                  "<b>A: affordability.</b> Net debt would be €92m against EBITDA of €17.0m, 5.4x, above the banks' 3.5x. Farming is also a new "
                  "capability with high administrative costs, and 50-year trees are the most specific, least reversible asset possible.",
                  "<b>B: cost.</b> €3.7m a year (quality premium plus agronomists and software). It covers 40% of needs, with no capital.",
                  "<b>B: effect.</b> In 2024 the cap would have saved €57.5m; in 2019 the floor would have cost €20.0m. Over 2019–2026 the cap "
                  "saves €2.9/kg and the floor costs €1.5/kg: a net €1.4/kg in eight years, about €4.4m a year on 25,000 t, roughly what B "
                  "costs.",
                  "<b>What each option buys.</b> Both are insurance against price and supply risk, not a profit engine. A buys ownership and "
                  "rigidity with debt Valcorza cannot carry; B buys a band of prices, almost twice the volume and the traceability exports need "
                  "(the specific asset is traceable single-estate oil, which a hybrid contract with agronomists can secure)."],
                 "Choose B now. Revisit A later only as a minority stake or joint venture with a cooperative mill, never with debt above 3.5x.",
                 work=WORK(
                     STEP("Option A: saving and payback", "What owning the estate saves a year against buying at the average price of 2019–2026 "
                          "(Exhibit 1), how long the €52m takes to come back, and what share of the 62,000 t it covers.",
                          f=["saving per kg = average market price − own cost per kg",
                             "saving a year = saving per kg × tonnes ÷ 1,000 (€/kg × t = thousand €)",
                             "payback = investment ÷ saving a year"],
                          calc=["first four years           = 2.4 + 2.6 + 3.1 + 3.6 = 11.7",
                                "last four years            = 6.2 + 7.9 + 5.3 + 4.1 = 23.5",
                                "average price             = (11.7 + 23.5) / 8 = 4.4 €/kg",
                                "saving per kg             = 4.4 − 3.9 = 0.5 €/kg",
                                "saving a year             = 0.5 × 14,000 / 1,000 = 7.0 €m",
                                "payback                   = 52 / 7.0 = 7.4 years",
                                "share of needs            = 14 / 62 = 23%"],
                          r="A saves €7.0m a year on average and pays back in 7.4 years, covering 23% of needs."),
                     STEP("Option A: cheap and expensive year", "The same comparison at the lowest price (2019) and at the peak (2024): "
                          "a negative figure is a cost of owning.",
                          f="result = (market price − own cost) × tonnes ÷ 1,000",
                          calc=["2019   = (2.4 − 3.9) × 14,000 / 1,000 = −21.0 €m",
                                "2024   = (7.9 − 3.9) × 14,000 / 1,000 = 56.0 €m"],
                          r="Owning loses €21.0m in a cheap year and saves €56.0m in an expensive one: it is insurance, not a steady saving."),
                     STEP("Option A: affordability", "Net debt after paying €52m for the estate, over EBITDA, against the banks' limit of 3.5x.",
                          f="leverage = (net debt + investment) ÷ EBITDA",
                          calc=["net debt   = 40 + 52 = 92 €m",
                                "leverage   = 92 / 17.0 = 5.4x"],
                          r="5.4x is above the 3.5x the banks accept."),
                     STEP("Option B: yearly cost", "The quality premium of €0.10/kg on 25,000 t, plus the €1.2m a year of agronomists and "
                          "traceability software (Exhibit 3).",
                          f="cost = premium × tonnes ÷ 1,000 + agronomists and software",
                          calc=["premium         = 0.10 × 25,000 / 1,000 = 2.5 €m",
                                "yearly cost     = 2.5 + 1.2 = 3.7 €m",
                                "share of needs  = 25 / 62 = 40%"],
                          r="B costs €3.7m a year, needs no capital and covers 40% of needs."),
                     STEP("Option B: effect of the cap and the floor", "The cap of €5.6/kg protects in years above it and the floor of "
                          "€3.2/kg costs in years below it. First the two extreme years, then every year of Exhibit 1.",
                          f="cap saving = (price − cap) × tonnes ÷ 1,000; floor cost = (floor − price) × tonnes ÷ 1,000",
                          calc=["cap in 2024        = (7.9 − 5.6) × 25,000 / 1,000 = 57.5 €m",
                                "floor in 2019      = (3.2 − 2.4) × 25,000 / 1,000 = 20.0 €m",
                                "cap, all years     = 0.6 + 2.3 = 2.9 €/kg (2023 and 2024)",
                                "floor, all years   = 0.8 + 0.6 + 0.1 = 1.5 €/kg (2019 to 2021)",
                                "net per kg         = 2.9 − 1.5 = 1.4 €/kg in eight years",
                                "net per year       = 1.4 / 8 = 0.175 €/kg",
                                "in money           = 0.175 × 25,000 / 1,000 = 4.4 €m a year"],
                          r="The cap and floor are worth about €4.4m a year on average, roughly what B costs (€3.7m)."),
                 ))),
        dict(pts=1.5, topic="Ansoff matrix",
             stem="Classify the five growth options of Exhibit 3 in Ansoff's matrix and rank them with numbers (gross profit added a year and "
                  "per euro invested). Which two would you prioritise, and why?",
             answer=ans(
                 "Classify each option, compute gross profit and gross profit per euro, rank, choose two.",
                 ["<b>G0, market penetration:</b> same product, same market. €2.75m of gross profit with no investment, "
                  "but at a 5% margin, quarterly price revision (the problem of 2024) and more dependence on supermarkets.",
                  "<b>G1, market development:</b> same product, new market. €10.4m a year for €9m: "
                  "€1.16 of gross profit a year per euro invested.",
                  "<b>G2, product development:</b> new formats, same market. €2.64m for €3m: €0.88 per euro.",
                  "<b>G3, related diversification:</b> new product, new market (pharmacies). €4.5m for €6m: €0.75 per euro.",
                  "<b>G4, unrelated diversification:</b> €2.4m of cash for €28m: €0.09 per euro, about a tenth of the others.",
                  "<b>Ranking by return:</b> G1 (1.16) &gt; G2 (0.88) &gt; G3 (0.75) &gt; G4 (0.09); G0 needs no capital but adds the most "
                  "risk per euro of gross profit."],
                 "Prioritise G1 (a growth-stage market, the highest return, and it uses the brand and the traceable supply from option B) and "
                 "G2 (cheap, defends the mature Spanish brand through existing channels). Keep G3 as a later pilot; reject G4.",
                 work=WORK(
                     STEP("Gross profit added and return per euro", "For each growth option of Exhibit 3: the extra revenue by 2029 times "
                          "its gross margin, then that gross profit over the investment. G0 needs no investment and G4 is judged on its "
                          "cash flow, not on gross profit.",
                          f=["gross profit added = extra revenue × gross margin",
                             "return per euro = gross profit added ÷ investment"],
                          calc=["G0   = 55 × 5% = 2.75 €m (no investment)",
                                "G1   = 40 × 26% = 10.4 €m;  10.4 / 9 = 1.16 per euro",
                                "G2   = 12 × 22% = 2.64 €m;  2.64 / 3 = 0.88 per euro",
                                "G3   = 10 × 45% = 4.5 €m;   4.5 / 6 = 0.75 per euro",
                                "G4   = 2.4 / 28 = 0.09 per euro (cash a year)"],
                          r="Ranking by return: G1 (1.16), G2 (0.88), G3 (0.75), G4 (0.09)."),
                 ))),
        dict(pts=1.0, topic="Related and unrelated diversification",
             stem="Is olive-based cosmetics a related diversification and the solar farm an unrelated one? Using the course concepts "
                  "(economies of scope, shared resources, parenting, market power), explain whether either can create synergy (1 + 1 &gt; 2) "
                  "for Valcorza.",
             answer=ans(
                 "Test each option against the sources of synergy of related and unrelated diversification.",
                 ["<b>Cosmetics: related, but only partly.</b> It can share resources: raw material (olive leaves and mill residues, accessible "
                  "through the cooperatives of option B), the image of Andalusian olive quality and some R&amp;D on olive compounds: economies "
                  "of scope. But the channel (pharmacies), the customer and the regulation are new, so the synergy is "
                  "real but small; a partnership with a cosmetics laboratory would capture it at lower risk.",
                  "<b>Solar farm: unrelated.</b> It shares nothing with oil: no customers, channels, skills or market power. In unrelated "
                  "diversification value can only come from the parent (parenting, restructuring, portfolio management), and Valcorza has no "
                  "energy expertise. It also uses €28m, which would take net debt to €68m, 4.0x EBITDA, above the banks' 3.5x.",
                  "<b>Conclusion.</b> 1 + 1 &gt; 2 is possible, modestly, with cosmetics; with solar 1 + 1 = 2 at best, and the family can invest "
                  "in it from its own holding without loading the company."],
                 "Keep the company focused on olive oil; let the family invest in solar outside it if it wishes.",
                 work=WORK(
                     STEP("Debt after the solar farm", "Net debt if the company pays the €28m for the solar farm, over EBITDA, against the "
                          "banks' limit of 3.5x (Exhibit 2).",
                          f="leverage = (net debt + investment) ÷ EBITDA",
                          calc=["net debt   = 40 + 28 = 68 €m",
                                "leverage   = 68 / 17.0 = 4.0x"],
                          r="4.0x is above the 3.5x the banks accept."),
                 ))),
        dict(pts=0.5, topic="Theory: transaction costs",
             stem="From the transaction cost perspective, a company should integrate an activity vertically when:",
             opts=[("the activity is part of its value chain.", False),
                   ("the costs of using the market (search, negotiation, contracting, monitoring, specific investments) exceed the internal "
                    "administrative costs of doing it in-house.", True),
                   ("the supplier earns a higher margin than the company.", False),
                   ("the company has spare cash to invest.", False)],
             why="Every activity is in some value chain and a supplier's margin or spare cash are not reasons by themselves. The test compares "
                 "the two ways of organising the transaction: the market when Ct &lt; Cadm (the course example of a fast-food chain buying its "
                 "meat), the hierarchy when Ct &gt; Cadm (carmakers making their engines)."),
        dict(pts=1.5, topic="Competitive strategy by business",
             stem="Which generic strategy (cost leadership, differentiation or focus) does each of Valcorza's businesses follow, or should it "
                  "follow? Is Valcorza at risk of being stuck in the middle? Use Exhibit 2.",
             answer=ans(
                 "Per business: the strategy it needs and whether Valcorza has the advantage to play it; then the stuck-in-the-middle test.",
                 ["<b>Private label: needs cost leadership.</b> Revenue per kg of €4.41 against a bulk price of €4.1 in 2026: about "
                  "€0.3/kg to cover bottling, logistics and profit. Valcorza has no cost advantage in the oil (spot purchases) and faces two "
                  "very powerful buyers (private label is 61% of supermarket volume). Margin 6%: a price taker.",
                  "<b>Branded Spain: differentiation.</b> €6.0/kg, margin 18%, but volume −4% a year in a mature market.",
                  "<b>Exports: differentiation with focus</b> on premium traceable EVOO: €7.0/kg, margin 26%, +14% a year. "
                  "18% of revenue but 35% of gross profit.",
                  "<b>Bulk: commodity</b>, no strategy beyond selling at market price.",
                  "<b>Stuck in the middle.</b> Yes, the risk is real: 55% of volume is a cost business in which Valcorza "
                  "has no cost advantage, run in the same plant and with the same spot sourcing as a premium brand. Private-label bottles compete "
                  "with Valcorza's own brand on the same shelf and the 2024 crisis showed who carries the price risk."],
                 "Make differentiation the strategy: premium, traceable oil for the brand and exports. Keep private label only with prices "
                 "indexed to the origin price, as volume to fill the plant, and let it shrink below 45% of volume.",
                 work=WORK(
                     STEP("Revenue per kilo by business", "The average selling price of each business, to see which one is a commodity and "
                          "which one earns a premium (Exhibit 2; revenue in €m over volume in thousand t gives €/kg).",
                          f="revenue per kg = revenue ÷ volume",
                          calc=["private label   = 150 / 34 = 4.41 €/kg",
                                "branded Spain   = 96 / 16 = 6.0 €/kg",
                                "branded exports = 56 / 8 = 7.0 €/kg"],
                          r="Exports sell at €7.0/kg and private label at €4.41/kg, barely above the bulk price."),
                     STEP("Private label against the bulk price", "What is left per kilo after paying the 2026 bulk price of €4.1/kg.",
                          f="margin per kg = revenue per kg − bulk price",
                          calc=["private label   = 4.41 − 4.1 = 0.31 €/kg"],
                          r="About €0.3/kg to cover bottling, logistics and profit."),
                     STEP("Weight of exports", "The share of revenue and of gross profit that comes from branded exports (Exhibit 2).",
                          f="share = exports ÷ total",
                          calc=["share of revenue       = 56 / 310 = 18%",
                                "share of gross profit  = 14.6 / 41.6 = 35%"],
                          r="Exports are 18% of revenue but 35% of gross profit."),
                 ))),
        dict(pts=2.0, topic="Integrating question",
             stem="You are Inés Valcorza. Write the plan for the family board: supply strategy, growth priorities with the numbers, what to do "
                  "with private label, the effect on debt, and the indicators you will follow for three years.",
             answer=ans(
                 "Supply, growth, private label, debt check, indicators; address your father's wish to own trees.",
                 ["<b>Supply: option B.</b> 40% of needs under five-year contracts for €3.7m a year, no capital, with traceable oil for "
                  "exports. No estate purchase: it would take debt to 5.4x. To answer the wish to own trees, offer a minority stake in a "
                  "cooperative mill or a lease of a small estate later, within the debt limit.",
                  "<b>Growth: G1 + G2.</b> €12m for €13.04m of extra gross profit a year by 2029; exports from €56m to €96m. "
                  "G3 as a pilot with a cosmetics laboratory, no capex until it proves itself. No G4 inside the company.",
                  "<b>Debt check.</b> In a year of calm prices, B's €3.7m reduces EBITDA to €13.3m. Spending the €12m at once "
                  "would give 3.9x, above 3.5x; so phase it: G2's €3m and G1's first €3m in 2027 give 3.5x, at the limit, and G1's later "
                  "tranches are paid from the new gross profit. Without B's cost, the same €12m would give 3.1x.",
                  "<b>Private label.</b> Only contracts with prices indexed to the origin price; do not bid for G0 at quarterly prices; reduce "
                  "it from 55% to below 45% of volume as exports grow.",
                  "<b>Indicators 2027–2029.</b> Share of oil bought on the spot market (85% → 45%); gross margin (13.4% → "
                  "16%); export revenue (€56m → €96m); share of gross profit from growth businesses (35% → 45%); net debt / EBITDA (≤ 3.5x)."],
                 "Secure the oil by contract, grow abroad with the brand, shrink the commodity business and keep the family's ambitions "
                 "within the debt the banks will accept.",
                 work=WORK(
                     STEP("Growth of G1 and G2", "The investment, the extra gross profit and the exports in 2029 if both options go ahead "
                          "(Exhibit 3; the gross profits are those computed in the Ansoff question).",
                          calc=["investment            = 9 + 3 = 12 €m",
                                "extra gross profit    = 10.4 + 2.64 = 13.04 €m a year",
                                "export revenue 2029   = 56 + 40 = 96 €m"],
                          r="€12m buys €13.04m of extra gross profit a year and takes exports from €56m to €96m."),
                     STEP("Debt check", "Net debt over EBITDA after option B's cost, with all the investment at once and then phased, "
                          "against the banks' limit of 3.5x. In a year of calm prices B's €3.7m a year reduces EBITDA.",
                          f=["EBITDA after B = EBITDA − cost of B",
                             "leverage = (net debt + investment) ÷ EBITDA"],
                          calc=["EBITDA after B         = 17.0 − 3.7 = 13.3 €m",
                                "all €12m in 2027      = (40 + 12) / 13.3 = 3.9x",
                                "phased, G2 plus G1    = 3 + 3 = 6 €m",
                                "leverage, phased      = (40 + 6) / 13.3 = 3.5x",
                                "without B's cost      = (40 + 12) / 17.0 = 3.1x"],
                          r="All at once gives 3.9x, above the limit; phased, 3.5x, at the limit."),
                     STEP("Spot purchases after option B", "Share of oil still bought on the spot market once B covers 40% of needs.",
                          calc=["spot share   = 85% − 40% = 45%"],
                          r="Spot purchases fall from 85% to 45%."),
                 ))),
    ],
)


# ======================================================================
# qz-n11  Alcotán Seguros: a Latin American plan that is not delivering
# ======================================================================
N11 = dict(
    id="qz-n11",
    kind="new",
    order=11,
    title="Alcotán Seguros: a Latin American plan that is not delivering",
    toc="Alcotán Seguros",
    top=[10, 9],
    meta="Implementation and control, 10 points, about 3 hours",
    card=dict(sector="Insurance", type="Implementation and control",
              brief="A Spanish mutual insurer entered Colombia, Peru and Panama with three different entry modes, and its Latin American plan loses money and misses its targets.",
              ask="Exit, relaunch or focus, and how to organise, lead and control the region?"),
    source=SOURCE,
    context=[
        sec(1, "A mutual that crossed the Atlantic",
            "Alcotán Seguros is a Spanish mutual insurer founded in Valladolid in 1932 by transport cooperatives. It has no "
            "shareholders: it belongs to its 1.9 million policyholders, who elect most of its board in their assembly, and it can "
            "only increase its capital from retained profits or subordinated debt. It sells non-life insurance (motor 46% of premiums, home "
            "28%, small business 16%, health 10%) through 2,600 exclusive agents who are the heart of its culture: “the agent is the "
            "customer's adviser”. In 2023 it wrote €2.0bn of gross premiums with 4,100 employees and a combined ratio "
            "(claims plus expenses over premiums) of 94%. With the Spanish motor market in a price war, the CEO, Ignacio "
            "Larrauri, a former CFO, launched the plan “Alcotán América” in 2022: by 2027, 25% of premiums should come from Latin America."),
        sec(2, "Three countries, three ways in",
            "<i>Colombia (2023).</i> Alcotán paid €210m for 70% of Tequendal Seguros, a Bogotá insurer of motor and small businesses with "
            "1,100 employees that sells through 900 independent brokers and agents. The founding family kept 30% and a seat on the board. In "
            "2025 the Colombian supervisor raised capital requirements and Alcotán had to inject €60m more. <i>Peru (2024).</i> Alcotán "
            "created a new licensed insurer and signed a ten-year exclusive bancassurance agreement with Banco Costandina, a "
            "mid-sized bank with 380 branches and 2.4 million customers, which sells Alcotán's home insurance and the credit-life cover linked "
            "to its loans. Alcotán paid the bank €45m upfront for access and pays it 28% of premiums as commission; the new insurer needed €30m "
            "of capital. <i>Panama (2024).</i> A hub of 40 people writing large corporate risks and reinsurance for Central America, with €12m "
            "of capital."),
        sec(3, "Three years later",
            "By 2026 the plan was far behind (Exhibit 1). All three countries lost money on underwriting. In Colombia premiums beat the plan, "
            "but because the local team had cut motor prices by 12% to reach its target; the loss ratio rose to 79%, and the best underwriters "
            "had left in the year after the purchase. In Peru the bank's staff, paid on loans, added credit-life insurance to almost every loan "
            "and hardly sold home insurance; 31% of policies were cancelled in their first year, complaints to the supervisor multiplied and in "
            "October 2026 the supervisor opened an inquiry into the sale of insurance tied to loans. Banco Costandina now wants its commission "
            "raised to 35% or the right to bring in a second insurer. Panama was small and slow: every large risk needed the approval of the "
            "reinsurance committee in Madrid, which meets once a month."),
        sec(4, "Madrid decides",
            "Alcotán is organised by functions (actuarial and underwriting, claims, the agent network, IT, finance), all in Madrid and "
            "Valladolid. An International Department of six people, led by Pedro Azcona, formerly head of the agent network, reports to the "
            "CFO, and the three country CEOs report to him (Exhibit 2). Products, tariffs, claims rules, reinsurance and IT are decided by "
            "Madrid's functional committees, so a new product takes seven or eight months in Latin America against three in Spain. Country CEOs "
            "are evaluated on premium growth, 70% of their bonus; capital and combined ratio are not in their targets. The monthly report to "
            "the executive committee shows premiums and number of policies, and the board of the mutual reviews Latin America once a year. Two "
            "of the three country CEOs are Spanish expatriates: in Colombia a former regional agency director from Galicia, in Peru an actuary "
            "from Madrid with no experience of banks. The Spanish core IT system cannot handle Peru's electronic invoicing, and Tequendal still "
            "runs its own system in parallel. Local staff turnover is 19% in Colombia and 24% in Peru, where competitors hire away the few "
            "local actuaries. The CEO visits the region twice a year."),
        sec(5, "The board of 22 January 2027",
            "Board members elected by the policyholders ask why the surplus of Spanish members is paying for losses in Lima. Three options are "
            "on the table: <i>exit</i> (sell the 70% of Tequendal, for which the founding family has offered €190m, end the Peruvian agreement "
            "paying a €15m penalty, keep Panama); <i>reboot</i> (create a Latin American division in Bogotá with its own CEO, local pricing and "
            "claims); or <i>focus</i> (keep Colombia, renegotiate Peru, fold Panama into Colombia). Ignacio Larrauri knows the board will not "
            "accept another volume target. He must explain what went wrong and how Alcotán will organise, lead and control its business in the "
            "region."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Results by country, 2026",
             html=tbl(["", "Spain", "Colombia", "Peru", "Panama"], [
                 ("Gross written premiums 2026, actual (€m)", "2,060", "238", "74", "18"),
                 ("Gross written premiums 2026, plan (€m)", "2,050", "220", "160", "40"),
                 ("Loss ratio (claims / premiums)", "64%", "79%", "41%", "58%"),
                 ("Expense ratio, including commissions", "30%", "30%", "66%", "45%"),
                 ("Combined ratio", "94%", "109%", "107%", "103%"),
                 ("Underwriting result (€m)*", "123.6", "−21.4", "−5.2", "−0.5"),
                 ("Capital invested 2023–2026 (€m)", "–", "270 (210 purchase + 60 injection)", "75 (45 access fee + 30 capital)", "12"),
                 ("Policies cancelled in their first year", "9%", "14%", "31%", "–"),
                 ("Complaints to the supervisor per 10,000 policies", "1.2", "3.5", "9.8", "0.4"),
                 ("Local staff turnover", "5%", "19%", "24%", "11%"),
                 ("Local actuaries and underwriters", "–", "14", "2", "1"),
                 ("Months to launch a new product", "3", "7", "8", "5"),
                 ("Share of the country CEO's bonus linked to premium growth", "–", "70%", "70%", "70%"),
             ]) +
             "<p>* Underwriting result ≈ premiums × (100% − combined ratio); simplified, before investment income.</p>"),
        dict(title="Exhibit 2. Who decides what today",
             html="<p>Reporting line: board of the mutual → CEO → CFO → International Department (6 people) → country CEOs of Colombia, "
                  "Peru and Panama.</p>" +
                  tbl(["Decision", "Who decides today", "Typical time"], [
                      ("New product and tariff", "actuarial committee, Madrid", "7–8 months"),
                      ("Claims above €20,000", "claims director, Madrid", "3 weeks per claim"),
                      ("Reinsurance of large risks", "reinsurance committee, Madrid (monthly)", "4–6 weeks"),
                      ("IT changes", "IT department, Madrid (Spanish core system)", "next yearly release"),
                      ("Hiring of local managers", "country CEO, with approval from HR in Madrid", "2–3 months"),
                      ("Country targets and bonuses", "CFO and International Department", "yearly, based on premiums"),
                      ("Relationship with Banco Costandina", "International Department", "one meeting a quarter"),
                  ], num=set())),
        dict(title="Exhibit 3. Voices of the organisation (interviews, December 2026)",
             html=voices([
                 ("CEO of Colombia (expatriate)", "Madrid gave me a growth target and nothing else. I delivered 108% of the premium plan. Nobody told me the motor tariff was too cheap until the claims came in."),
                 ("Founding family, Tequendal (30%)", "They bought a Colombian insurer and run it like a Spanish branch. Our best underwriters left in the first year."),
                 ("Head of bancassurance, Banco Costandina", "Your products are designed for agents who visit homes. Our customers buy on the phone in five minutes. And you take eight months to change a form."),
                 ("Actuary in Lima (resigned)", "I priced home insurance for Lima's earthquake risk with Spanish tables. I left."),
                 ("Actuarial director, Madrid", "We sign off every tariff because the solvency of the whole mutual is at stake. Decentralising pricing is decentralising risk."),
                 ("Pedro Azcona, International Department", "Six people in Madrid cannot run three insurers. I report to the CFO, who sees us as a cost line."),
                 ("Board member elected by policyholders", "Our members in Valladolid ask why their surplus is paying for losses in Lima."),
             ])),
    ],
    questions=[
        dict(pts=1.0, topic="International strategy and entry modes",
             stem="Which international strategy (global, multidomestic, transnational, international) has Alcotán followed in practice, and "
                  "which one do the pressures of insurance in Latin America call for? Comment briefly on the three entry modes.",
             answer=ans(
                 "Locate the strategy followed with evidence, then the pressures (cost vs local responsiveness), the strategy they call for, "
                 "and one line on the entry modes.",
                 ["<b>Followed in practice: international (home replication).</b> Products, tariffs, claims rules, IT and values are Spanish and "
                  "decided in Madrid; the countries execute. Evidence: Spanish tables for Lima's earthquake risk, products designed for agents, "
                  "the Spanish core system.",
                  "<b>Pressures.</b> Local responsiveness is high: each country has its own supervisor and capital rules, local risks, different "
                  "channels (brokers in Colombia, a bank in Peru) and consumer protection rules. Pressure for cost integration is moderate: "
                  "capital, reinsurance, risk models and IT platforms gain from scale.",
                  "<b>Called for: multidomestic, with transnational elements.</b> Local products, pricing, claims and channels; shared "
                  "reinsurance, capital management and risk standards from the group.",
                  "<b>Entry modes.</b> Colombia, acquisition: fast and with a local licence and team, but the team left when Madrid took over. "
                  "Peru, new insurer plus an exclusive alliance: access to 2.4 million customers, but total dependence on a partner whose "
                  "incentives differ. Panama, a small greenfield hub: low risk, low impact."],
                 "Move from replicating Spain to a multidomestic model with group guardrails on capital and risk.")),
        dict(pts=2.0, topic="McKinsey 7S",
             stem="Apply the McKinsey 7S to “Alcotán América”, with case evidence for each S. Which S are hard and which soft, and which is "
                  "the weakest link?",
             answer=ans(
                 "One line per S with evidence; group hard and soft; choose and justify the weakest link.",
                 ["<b>Strategy.</b> A volume goal (25% of premiums by 2027) without saying what kind of insurer Alcotán wants to be in "
                  "the region; three different models at once (acquisition, bancassurance, hub). Result: 13.8% of premiums "
                  "from Latin America against 17.0% planned, and losses in all three countries.",
                  "<b>Structure.</b> Functional and centralised; a six-person department under the CFO with no authority over the "
                  "functions that decide; products take 7–8 months against 3 in Spain.",
                  "<b>Systems.</b> Bonuses 70% on premium growth; no combined ratio, capital or conduct indicators; a monthly report "
                  "of premiums and policies; a Spanish IT core that cannot handle Peruvian invoicing; two systems in Colombia.",
                  "<b>Shared values.</b> “The agent is the customer's adviser” does not fit a bank that owns the customer; "
                  "mutual prudence clashes with the growth push; members question paying for Lima.",
                  "<b>Style.</b> Madrid-centred and slow: the CEO visits twice a year, the board reviews the region once a year.",
                  "<b>Staff (personal).</b> Expatriate CEOs without local or bank experience; turnover 19% and 24%; Peru has 2 local actuaries.",
                  "<b>Skills.</b> Alcotán knows how to manage exclusive agents; it lacks bancassurance, broker management and local "
                  "risk pricing.",
                  "<b>Hard and soft.</b> Hard: strategy, structure, systems. Soft: shared values, style, staff, skills.",
                  "<b>Weakest link: systems.</b> The premium-based bonus explains the two big failures: Colombia reached 108% of plan "
                  "by cutting prices and ended at a 109% combined ratio; Peru pushed credit-life and got 31% cancellations and 9.8 complaints per "
                  "10,000 policies, about 8 times Spain."],
                 "Change the control system first (it drives the behaviour), then the structure (it drives the speed), then staff and skills.",
                 work=WORK(
                     STEP("Latin America's share of premiums", "Actual premiums of the three countries against the plan, as a share of the "
                          "group's total with Spain (Exhibit 1, 2026).",
                          f="Latin America share = Latin America premiums ÷ (Spain + Latin America)",
                          calc=["actual Latin America   = 238 + 74 + 18 = 330 €m",
                                "actual share           = 330 / (2,060 + 330) = 13.8%",
                                "plan Latin America     = 220 + 160 + 40 = 420 €m",
                                "planned share          = 420 / (2,050 + 420) = 17.0%"],
                          r="Latin America is 13.8% of premiums against 17.0% in the plan."),
                     STEP("Colombia against its premium plan", "How far Colombia beat the volume target that the bonus rewarded.",
                          f="achievement = actual premiums ÷ plan premiums",
                          calc=["Colombia   = 238 / 220 = 108%"],
                          r="108% of plan, reached by cutting prices, with a 109% combined ratio."),
                     STEP("Peru's complaints against Spain", "Complaints to the supervisor per 10,000 policies, Peru over Spain.",
                          f="ratio = complaints in Peru ÷ complaints in Spain",
                          calc=["Peru / Spain   = 9.8 / 1.2 = 8.2 times"],
                          r="Peru has about 8 times Spain's complaints."),
                 ))),
        dict(pts=1.5, topic="Structure follows strategy",
             stem="Explain the idea that structure follows strategy and the typical sequence of structures as a firm grows and goes abroad. Is "
                  "Alcotán's structure consistent with its international strategy? Propose the structure you would adopt, with reporting "
                  "lines and what is decided centrally and locally, using Exhibit 2.",
             answer=ans(
                 "The idea and the sequence, the diagnosis of the current misfit, then the proposal (chart in words and a decision split).",
                 ["<b>The idea (Chandler).</b> A new strategy creates new administrative needs; if the structure does not change, performance "
                  "falls until it does. Typical path: simple → functional → multidivisional or holding as the firm diversifies → international "
                  "division → global structures (global functional, area or multinational divisions, matrix) as foreign business grows. The "
                  "change is neither instant nor automatic.",
                  "<b>Diagnosis.</b> Alcotán added an international division, but a tiny one (6 people) buried under the CFO, while every real "
                  "decision stays in Madrid's functions (Exhibit 2): tariffs 7–8 months, claims above €20,000 three weeks each, reinsurance "
                  "once a month, IT once a year. A multidomestic strategy with a centralised functional structure is a misfit.",
                  "<b>Proposal: a Latin American area division.</b> A regional CEO in Bogotá reporting to the group CEO and sitting on the "
                  "executive committee; country CEOs report to the regional CEO; regional teams for actuarial pricing, claims, bancassurance "
                  "and broker management, and an IT adaptation team.",
                  "<b>Decided locally:</b> products, tariffs within the risk appetite, claims, channels and partners, hiring.",
                  "<b>Decided by the group:</b> risk appetite and capital allocation, the reinsurance programme, actuarial standards and "
                  "solvency, audit, brand. Local chief risk officers report with a dotted line to group risk, which answers the actuarial "
                  "director's concern."],
                 "Move from functional + small international department to an area division with local decision rights inside group "
                 "guardrails.")),
        dict(pts=1.5, topic="Control systems and responsibility centres",
             stem="What kind of responsibility centre is each country today, judging by how it is measured, and what should it be? Use "
                  "Exhibit 1 to compute the underwriting result and the return on capital invested of each country, and explain how the "
                  "control system pushed managers into behaviours against the strategy.",
             answer=ans(
                 "Today's type, the numbers, the type each unit should be, the dysfunctional behaviours.",
                 ["<b>Today: revenue centres.</b> Countries are judged on premiums (70% of the bonus), not on costs, "
                  "claims or capital.",
                  "<b>Underwriting result</b> (premiums × (100% − combined ratio)): Colombia −€21.4m, Peru −€5.2m, Panama −€0.5m; "
                  "Latin America −€27.1m, against +€123.6m in Spain.",
                  "<b>Return on capital invested</b> (underwriting result / capital): Colombia −7.9%, Peru −6.9%, Panama about −4%; "
                  "region −7.6%.",
                  "<b>What they should be.</b> Colombia and Peru: investment centres, judged on return on the capital "
                  "they consume, because capital is the scarce resource of a mutual. Panama: a profit centre.",
                  "<b>Behaviours against the strategy.</b> Colombia cut prices 12% to reach 108% of the premium plan and lost €21.4m. Peru let the "
                  "bank push credit-life: 31% cancellations, 9.8 complaints per 10,000 policies and a supervisor inquiry. Nobody owned capital "
                  "(“the capital is Madrid's problem”). The course calls this an inappropriate measure: easy to count, wrong behaviour.",
                  "<b>The bank's demand.</b> A 35% commission adds 7 points of expenses, taking Peru's combined ratio to 114% and its "
                  "underwriting loss to €10.4m a year at today's premiums."],
                 "Turn countries into investment centres with targets on combined ratio and return on capital, plus conduct indicators, and "
                 "cap the weight of premium growth in bonuses.",
                 work=WORK(
                     STEP("Underwriting result by country", "What each country earns from insurance before investment income "
                          "(Exhibit 1, 2026): premiums times the gap between 100% and the combined ratio.",
                          f="underwriting result = premiums × (100% − combined ratio)",
                          calc=["Spain       = 2,060 × (100% − 94%)  = 123.6 €m",
                                "Colombia    = 238 × (100% − 109%)   = −21.4 €m",
                                "Peru        = 74 × (100% − 107%)    = −5.2 €m",
                                "Panama      = 18 × (100% − 103%)    = −0.5 €m",
                                "Latin America = −21.4 − 5.2 − 0.5   = −27.1 €m"],
                          r="Latin America loses €27.1m a year against a €123.6m profit in Spain."),
                     STEP("Return on capital invested", "The underwriting result over the capital put into each country (Exhibit 1), "
                          "since capital is the scarce resource of a mutual.",
                          f=["return on capital = underwriting result ÷ capital invested",
                             "capital invested = purchase + injection, or access fee + capital"],
                          calc=["region capital = 270 + 75 + 12 = 357 €m",
                                "Colombia       = −21.4 / 270 = −7.9%",
                                "Peru           = −5.2 / 75 = −6.9%",
                                "Panama         = −0.5 / 12 = −4.2%",
                                "region         = −27.1 / 357 = −7.6%"],
                          r="Every country destroys capital: −7.9%, −6.9% and −4.2%, −7.6% for the region."),
                     STEP("Effect of the bank's 35% commission", "Peru today pays 28% of premiums as commission; at 35% the expense "
                          "ratio rises by the difference, and with it the combined ratio and the loss.",
                          f=["new expense ratio = expense ratio + (35% − 28%)",
                             "new combined ratio = loss ratio + new expense ratio"],
                          calc=["added expenses    = 35% − 28% = 7%",
                                "expense ratio     = 66% + 7% = 73%",
                                "combined ratio    = 41% + 73% = 114%",
                                "underwriting loss = 74 × (100% − 114%) = −10.4 €m"],
                          r="Peru would lose €10.4m a year at today's premiums."),
                 ))),
        dict(pts=0.5, topic="Theory: responsibility centres",
             stem="A unit whose manager is evaluated on the return obtained on the capital assigned to it is a:",
             opts=[("cost centre.", False), ("revenue centre.", False), ("profit centre.", False), ("investment centre.", True)],
             why="A cost centre is judged on the use of resources, a revenue centre on sales, a profit centre on profit (revenue minus costs) and "
                 "an investment centre on the return on the investment it uses. For an insurer, whose scarce resource is regulatory capital, the "
                 "country units that consume capital should be investment centres."),
        dict(pts=1.0, topic="Leadership and governance",
             stem="What has failed in the leadership and governance of “Alcotán América” (CEO, board of the mutual, International Department, "
                  "country CEOs, partners)? Propose a governance model and the profile of the person who should lead Latin America.",
             answer=ans(
                 "Failure by actor, then governance, then the profile.",
                 ["<b>CEO.</b> Set a volume target, delegated the region to a department under the CFO and visits twice a year: no direction, no "
                  "presence.",
                  "<b>Board of the mutual.</b> Reviews the region once a year, without directors who know Latin American insurance, and with "
                  "members worried about their surplus.",
                  "<b>International Department.</b> Six people with responsibility but no authority over the functions.",
                  "<b>Country CEOs.</b> Expatriates without local, broker or bank experience; the local talent leaves (19% and 24%).",
                  "<b>Partners.</b> One meeting a quarter with the bank; the Tequendal family, owner of 30%, sidelined.",
                  "<b>Governance proposal.</b> A regional CEO on the group executive committee; a Latin America committee of the board with two "
                  "independent directors with regional insurance experience, meeting every quarter on a scorecard; local boards with independent "
                  "directors (supervisors value them); a monthly steering committee with the bank that includes conduct indicators; the "
                  "Tequendal family chairs the Colombian board.",
                  "<b>Profile.</b> A Latin American insurance executive with bancassurance and broker experience, credible with supervisors, "
                  "able to lead a turnaround (the course's visionary profile for survival situations) and fluent in the group's language of "
                  "risk and capital."],
                 "Leadership from the region, with the board watching quarterly, not yearly.")),
        dict(pts=1.5, topic="Balanced Scorecard",
             stem="Design a Balanced Scorecard for Alcotán's Latin American business for 2028: for each perspective one objective and two "
                  "indicators with targets, linked in a strategy map. Show how it corrects the problems of the current premium-based system.",
             answer=ans(
                 "Four perspectives built from the bottom up, targets anchored in Exhibit 1, the strategy map in one line, then the correction.",
                 ["<b>Learning and growth:</b> local capability. Local actuaries in Peru 2 → 8; local staff turnover "
                  "24% → 12% in Peru and 19% → 10% in Colombia; bank staff trained in insurance sales.",
                  "<b>Internal processes:</b> fast and fair local products. Months to launch a product 8 → 3; 100% of tariffs "
                  "priced with local data; 100% of credit-life sales with information and free choice of insurer.",
                  "<b>Customers:</b> keep customers and partners. First-year cancellations in Peru 31% → 15%; complaints per 10,000 "
                  "policies 9.8 → 3.0; satisfaction of brokers and of the bank.",
                  "<b>Financial:</b> profitable growth. Combined ratio ≤ 99% in Colombia (109% today) and ≤ 100% in Peru (107%); "
                  "return on capital from −7.6% to positive; premiums €420m (the 2026 plan) only as a third indicator.",
                  "<b>Strategy map:</b> local talent and systems → fast local products and fair selling → loyal customers, "
                  "satisfied partners and supervisor → profitable premiums and a return on capital.",
                  "<b>What it corrects.</b> Today 70% of the bonus rewards premiums and nothing measures capital, claims or conduct. Proposed "
                  "bonus weights: 40% combined ratio and return on capital, 30% customers and conduct, 30% premium growth."],
                 "The scorecard turns “sell more” into “sell well, at a price that pays for the capital”, and gives the board something to "
                 "review every quarter.")),
        dict(pts=1.0, topic="Integrating question",
             stem="You are Ignacio Larrauri. Write the one-page proposal for the board of 22 January 2027: which option (exit, reboot, focus or "
                  "a mix) with the numbers, three implementation decisions for the first 100 days (including your answer to Banco Costandina), a "
                  "realistic new target for 2029 and the five indicators the board should review every quarter.",
             answer=ans(
                 "Option with numbers, three decisions, the new target, the indicators.",
                 ["<b>Option: focus + reboot.</b> Selling Tequendal at €190m against €270m invested crystallises an €80m loss, while bringing "
                  "Colombia's combined ratio to 98% would turn −€21.4m into +€4.8m a year. Fix Colombia with a local team, run the "
                  "region from Bogotá, fold Panama into it.",
                  "<b>Answer to the bank.</b> No to 35%: it would push Peru's combined ratio to 114% and the loss to €10.4m a year. Offer 28% plus "
                  "a bonus tied to low cancellations and complaints, and accept a non-exclusive deal if needed. If the bank insists on 35%, exit: "
                  "the €15m penalty is about 1.4 years of the loss.",
                  "<b>100 days.</b> (1) Appoint a regional CEO in Bogotá reporting to the CEO, with local pricing within group risk limits. "
                  "(2) New bonuses from 2027: at most 30% on premiums, 40% on combined ratio and return on capital, 30% on customers and conduct. "
                  "(3) Peru: stop automatic credit-life sales and cooperate with the supervisor; Colombia: reprice motor, rehire underwriters, "
                  "give the Tequendal family the chair of the local board.",
                  "<b>New target for 2029.</b> Drop the 25% share. Latin American premiums of about €400m with a combined ratio of 98% or better "
                  "and a positive return on capital in every country.",
                  "<b>Five quarterly indicators.</b> Combined ratio by country; return on capital by country; first-year cancellations and "
                  "complaints per 10,000 policies; months to launch a product; local staff turnover."],
                 "Ask the board to judge Alcotán América on profit and conduct, not on volume, and to review it every quarter.",
                 work=WORK(
                     STEP("Selling Tequendal", "The loss from selling the 70% of Tequendal at the family's offer, against the capital Alcotán "
                          "put into Colombia (Exhibit 1).",
                          f="loss on sale = capital invested − sale price",
                          calc=["loss on sale   = 270 − 190 = 80 €m"],
                          r="Selling crystallises an €80m loss."),
                     STEP("Fixing Colombia", "What Colombia would earn if its combined ratio came down to 98% on today's premiums of €238m.",
                          f="underwriting result = premiums × (100% − combined ratio)",
                          calc=["Colombia at 98%   = 238 × (100% − 98%) = 4.8 €m a year"],
                          r="From −€21.4m to +€4.8m a year."),
                     STEP("Cost of exiting Peru", "The penalty for ending the bank agreement, in years of the loss Peru would make at a "
                          "35% commission (computed in the control question: €10.4m).",
                          f="years of loss = penalty ÷ yearly loss",
                          calc=["penalty in years   = 15 / 10.4 = 1.4 years"],
                          r="The €15m penalty equals about 1.4 years of that loss."),
                 ))),
    ],
)


CASES = [N06, N07, N08, N09, N10, N11]
