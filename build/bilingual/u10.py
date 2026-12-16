"""Unit 10, implementation and control: the framework figures (no company) and the Mapfre in Latin America case figures,
in English (L="en") or Spanish (L="es").
Public facts used: founded in 1933 as a Spanish mutual; Fundación MAPFRE holds about 70% through Cartera MAPFRE; Latin America
from the 1980s, mostly by buying local insurers; business units (insurance, reinsurance, assistance, global risks) and regional
areas (Brazil, LatAm North, LatAm South) in the 2018-2020 annual reports; the alliance with Banco do Brasil (2010, reorganised
in 2018). Every figure for a country, a book of policies or a bonus is illustrative and says so."""
from svg import Svg, C, TONES

W = {
    "en": dict(
        mx=dict(
            desc="Description: left, a two by two matrix of the strategy as formulated (appropriate or not) against the strategy as implemented "
                 "(excellent or poor): success, rescue or ruin, trouble, failure. Right: strategic fit between the external context and the strategy, "
                 "organisational fit between the strategy and the organisation.",
            t="Formulation × implementation",
            cells=[["growth, value or profit objectives are met", "execution buys time to fix it, or speeds up the fall"],
                   ["a good strategy looks bad; risk of dropping it", "hard to diagnose: each problem hides the other"]],
            titles=[["Success", "Rescue or ruin"], ["Trouble", "Failure"]],
            xt=["Appropriate", "Inappropriate"], yt=["Excellent", "Poor"], xl="Strategy as formulated", yl="Strategy as implemented",
            fits="Two fits", ext="External context", ext_t="market, rivals, regulation", strat="Strategy and objectives",
            org="Organisation", org_t="structure, systems, people, culture", sfit="strategic\nfit", ofit="organisational\nfit",
            note="the columns test the strategic fit, the rows the organisational fit"),
        fit=dict(
            desc="Description: the strategic fit of Mapfre in Latin America. Left, what the market demands: local regulation, local distribution, "
                 "local risks, local currencies. Right, Mapfre's answer to each: local companies, local channels including Banco do Brasil, local "
                 "products, results read in local currency. Bottom: the verdict, a multidomestic strategy for a multidomestic industry.",
            l="What the market demands", r="Mapfre's answer",
            rows=[("Regulation", "each country licenses insurers, sets capital rules and has its own supervisor (SUSEP in Brazil, CNSF in Mexico)",
                   "Local companies", "a locally licensed insurer in each country, with its own capital and board"),
                  ("Distribution", "policies are sold by local agents and brokers and, in Brazil above all, through bank branches",
                   "Local channels", "the agent networks of the insurers it bought; in Brazil, an alliance with Banco do Brasil since 2010"),
                  ("Risks and needs", "different risks in each country: farms in Brazil, cars in the big cities, earthquakes and storms",
                   "Local products", "products and tariffs designed country by country, such as farm insurance sold in Brazil's bank branches"),
                  ("Money", "local currencies and inflation: results in euros move with the peso and the real",
                   "Local results", "growth reported in local currency as well as in euros")],
            verdict="**Strategic fit**: a multidomestic industry met with a multidomestic strategy. On top, what the group keeps the "
                    "same everywhere: one brand, one set of values, group rules for solvency and risk."),
        dg=dict(
            desc="Description: two illustrative Mapfre country units, both with a combined ratio of 105 percent, drawn as waterfalls. Country A, "
                 "whose strategy fits, falls to 97 percent once its tariffs are repriced and claims are paid in 10 days: trouble. Country B, with "
                 "no channel of its own, only falls to 103 percent after clearing its claims backlog and keeping its agents: failure.",
            a_t="Country A: the strategy fits", a_e="motor through a strong agent network, a top-three share",
            b_t="Country B: the strategy does not fit", b_e="a small share, no channel where banks sell most policies",
            a=[("today", 105), ("tariffs\nrepriced", -6), ("claims in\n10 days", -2), ("execution\nfixed", 97)],
            b=[("today", 105), ("backlog\ncleared", -1), ("agents\nkept", -1), ("execution\nfixed", 103)],
            a_v="**Trouble**: fixing the execution alone takes it below 100%. Keep the strategy; reprice and speed up claims.",
            b_v="**Failure**: still above 100% with the execution fixed. Decide the strategy first: a bank partner, or exit.",
            be="100%: break-even; above it, an underwriting loss",
            ill="Illustrative units and points; bars start at 90%"),
        s7=dict(
            desc="Description: the McKinsey 7S as a hexagon around shared values: three hard S (strategy, structure, systems) and three soft S "
                 "(style, staff, skills), every one linked to every other, each with its definition in a callout.",
            names={"Strategy": "Strategy", "Structure": "Structure", "Systems": "Systems", "Style": "Style", "Staff": "Staff",
                   "Skills": "Skills", "Values": "Shared values"},
            defs={"Strategy": "the plan to win: where to compete, how, and what it rules out",
                  "Systems": "processes, IT, budgets, KPIs and incentives: how work and pay run day to day",
                  "Style": "how top managers behave, decide and spend their time",
                  "Structure": "who reports to whom, and where decisions are taken",
                  "Skills": "what the organisation as a whole is good at",
                  "Staff": "who the people are; how they are hired, developed and kept",
                  "Values": "the core beliefs that hold the other six together"},
            hard="hard S", soft="soft S"),
        s7c=dict(
            desc="Description: Mapfre's other six S as arrows towards its strategy, adapting to each country under one brand. Structure, style, "
                 "staff, skills and shared values point straight at it; systems pull two ways, towards KPIs set in Madrid and towards the local "
                 "market.",
            h="Each S at Mapfre, with its evidence",
            tgt_t="Strategy", tgt="adapt to each country under one brand, within group rules",
            rows=[("Structure", "hard", "regional areas over locally licensed country companies"),
                  ("Systems", "hard", "group rules for solvency, risk and reporting; local tariffs and agents' commissions"),
                  ("Style", "soft", "prudent and long term: a foundation owns about 70%"),
                  ("Staff", "soft", "local teams kept from the insurers it bought"),
                  ("Skills", "soft", "underwriting, claims, agent networks, running a bank alliance"),
                  ("Shared values", "soft", "solvency, integrity, service and innovation, under one brand")],
            two=("KPIs set in Madrid", "local market"),
            ok="pulls towards the strategy", watch="pulls two ways: the S to watch (a judgement)"),
        sp=dict(
            desc="Description: a table of the seven S at Mapfre: what the group sets for all countries, what each country adapts, and a verdict. "
                 "Six S are aligned; systems are the S to watch, with two masters.",
            h=["S", "Set by the group", "Adapted in each country", "Verdict"],
            rows=[("Strategy", "hard", "one aim: to be a trusted global insurer", "a plan per country: lines, channels, growth", "aligned", "green"),
                  ("Structure", "hard", "regional areas and corporate areas in Madrid", "a licensed company with its own CEO and board", "aligned", "green"),
                  ("Systems", "hard", "solvency, risk and reporting rules; reinsurance", "products, tariffs, agents' commissions", "two masters", "orange"),
                  ("Style", "soft", "a prudent, long-term majority owner", "country managers run the day to day", "aligned", "green"),
                  ("Staff", "soft", "group HR policies and training", "local teams kept from the insurers bought", "aligned", "green"),
                  ("Skills", "soft", "underwriting, claims and reinsurance know-how", "the local market, regulator and channels", "aligned", "green"),
                  ("Shared values", "soft", "one brand and the same values everywhere", "the same: not adapted", "aligned", "green")],
            foot="The group keeps the S that build trust and scale; the countries adapt the ones customers see."),
        st=dict(
            desc="Description: structure follows strategy. A simple firm grows into a functional one; vertical integration, related diversification, "
                 "unrelated diversification and international expansion each lead to their own structure. A box lists the limits of the rule.",
            s_h="Strategy", t_h="Structure that follows", simple="Simple", func="Functional", grows="grows",
            rows=[("Vertical integration", "Centralised functional", "one firm, its functions run from head office"),
                  ("Related diversification", "Multidivisional (M-form)", "divisions by product or market, each with its own functions"),
                  ("Unrelated diversification", "Holding", "independent companies, financial control from a small centre"),
                  ("International expansion", "International division", "then global product divisions, countries or regions, or a matrix")],
            lim_t="Limits of the rule",
            lim="studied on growth strategies; the change of structure is slow and uneven; a new structure alone does not lift results"),
        iq=dict(
            desc="Description: the four international strategies on pressure for cost reduction and pressure for local adaptation, each with the "
                 "organisation chart that fits: worldwide product divisions, a matrix, an international division and country subsidiaries.",
            q=[("Global standardisation", "worldwide product divisions"), ("Transnational", "matrix: product × country"),
               ("International", "international division"), ("Multidomestic", "country subsidiaries")],
            hq="HQ", prod="Product ", lines="Product lines", countries="Countries", two="managers with two bosses", dom="Domestic",
            idiv="International division", cc=["C1", "C2", "C3"], light="light HQ", country="Country ",
            serves="each product division serves every country", own="each country: own range, price and plant",
            ycost="Pressure for cost reduction", xloc="Pressure for local adaptation"),
        sc=dict(
            desc="Description: Mapfre's growth in four steps on a timeline, each adding a layer of structure: a head office organised by "
                 "function for the mutual founded in 1933; business units for the related lines; country companies, each licensed locally, for "
                 "the insurers bought in Latin America from the 1980s; regional areas grouping them, as in the 2018 to 2020 annual reports.",
            when=["1933", "growing in Spain", "from the 1980s", "2018–2020"],
            steps=["A mutual insurer in Spain", "Related lines: life, reinsurance, assistance, risks",
                   "Latin America, mostly by buying local insurers", "A group in many countries, run by region"],
            layers=["Head office organised by function", "Business units, one per line of business", "Regional areas: Brazil, LatAm North and South",
                    "Country companies, each licensed locally"],
            new="layer added at that step", old="layers kept from before",
            res="**Result** in the 2018–2020 annual reports: business units × regional areas over country companies, a matrix kept light"),
        sq=dict(
            desc="Description: two gauges for Mapfre's business in Latin America. Pressure for local adaptation is high: local licences and capital "
                 "rules, agents, brokers and banks, local risks. Pressure for cost reduction is medium: scale in reinsurance, IT and capital. "
                 "Result: a multidomestic strategy run through country companies, with group functions that share scale.",
            lo="low", hi="high",
            g=[("Pressure for local adaptation", "high", 0.86, "orange", ["local licences and capital rules", "agents, brokers and banks",
                                                                        "local risks and products"]),
               ("Pressure for cost reduction", "medium", 0.5, "blue", ["scale in reinsurance", "shared IT systems", "capital pooled by the group"])],
            s_t="Multidomestic strategy", s="adapt to each country",
            t_t="Structure that follows", t="country companies under regional areas, plus group functions that share scale in reinsurance, IT "
                                            "and capital: a step towards transnational, without a full matrix"),
        ch=dict(
            desc="Description: Lewin's three phases, unfreeze, change and refreeze; individual, group and organisational resistance pushing back; "
                 "five tactics that reduce resistance.",
            trig="Trigger: results fall and stakeholders complain → change agent: top management (formal and informal changes)",
            ph=[("1. Unfreeze", "make the need felt: show the gap with numbers and the cost of doing nothing"),
                ("2. Change", "move the structure, the systems and behaviour; pilots and quick wins"),
                ("3. Refreeze", "lock the new way in: incentives, KPIs, routines and training")],
            res=[("Individual resistance", "habits, fear of the unknown, losing acquired rights"),
                 ("Group resistance", "defending the group's interests, loss of power"),
                 ("Organisational resistance", "the current structure, management routines, culture")],
            push="pushes back",
            tac=["Information and communication", "Participation and commitment", "Negotiation and incentives", "Rapid diffusion of the change",
                 "Support of key people"],
            foot="Tactics: one for each resister, chosen by what that resister fears or wants."),
        cp=dict(
            desc="Description: an illustrative plan to integrate an acquired local insurer into Mapfre over two years: unfreeze by showing the gap, "
                 "change brand, rules and systems, refreeze with new targets and habits; below, the combined ratio of the acquired insurer falling "
                 "from 104 to 96 percent.",
            bands=["1. Unfreeze", "2. Change", "3. Refreeze"],
            cols=["Months 0–3", "3–6", "6–12", "12–18", "18–24", "24 on"],
            m=[("Show the gap", "combined ratio 104% against the group's 96%; say what stays local"),
               ("One brand", "the Mapfre name on offices and policies; reporting to the regional area"),
               ("Group rules", "underwriting, solvency and risk rules; reinsurance through the group"),
               ("Systems", "policy and claims systems migrated; agents' commissions redesigned"),
               ("New targets", "bonus on the combined ratio and retention, not on premium volume"),
               ("New habits", "group values and code of conduct in every induction")],
            ct="Combined ratio of the acquired insurer (illustrative)", grp="group 96%"),
        cr=dict(
            desc="Description: four resisters to the integration of an acquired insurer, with their level of resistance and fear, and the tactic "
                 "and concrete offer that fits each: participation, negotiation and incentives, information and rapid diffusion, support of key people.",
            hl="Who resists, at what level, and why", hr="The tactic that fits, and the concrete offer",
            rows=[("Managers of the acquired insurer", "group: they lose autonomy over products and tariffs",
                   "Participation and commitment", "they keep running the company and sit on the regional committee that sets the rules"),
                  ("Agents and brokers", "individual: each fears new commissions and products, and can take clients to a rival",
                   "Negotiation and incentives", "commissions guaranteed for a year; new products sold first through them"),
                  ("Underwriting and claims staff", "organisational: old routines, rules and systems",
                   "Information and rapid diffusion", "training before the switch, one migration date, no old system kept in parallel"),
                  ("Long-serving staff", "individual: fear of the new owner and of losing acquired rights",
                   "Support of key people", "a respected local manager sponsors the change and explains what stays")]),
        ls=dict(
            desc="Description: left, leadership style by strategic direction: growth needs an entrepreneur, harvest a professional, stability a "
                 "caretaker, survival a visionary. Right, the sources of power from the post and from the person, and management against "
                 "leadership. Bottom, the leader's four activities.",
            t="Style follows the strategic direction",
            rows=[("Growth", "Entrepreneur", "innovative, intuitive, optimistic, takes risks"),
                  ("Harvest or stable growth", "Professional", "team player, stable, cautious, accepts small changes"),
                  ("Stability", "Caretaker", "dominant, calculating, efficient, sticks to priorities"),
                  ("Survival", "Visionary", "strong, analytical, demanding, takes risks, flexible with resources")],
            pw="Sources of power", post="From the post", pers="From the person",
            pp=["Legitimate", "Reward", "Coercive", "Information"], pe=["Expert", "Referent"],
            ml="Management copes with complexity (plans, budgets, control); leadership copes with change (direction, alignment, motivation). "
               "A firm needs both.",
            act_t="The leader's four activities",
            act=["Set the direction", "Design the organisation", "Build a culture of excellence and ethics", "Manage political pressure"]),
        gv=dict(
            desc="Description: a governance template: owners elect a board, the board appoints the CEO and head office, who lead the unit heads. "
                 "Right: what the board does, what head office decides and what each unit decides.",
            own="Owners (shareholders)", board="Board", ceo="CEO and head office", unit="Unit head",
            b_t="The board", b="approves the strategy, controls it with a scorecard, decides entry and exit",
            h_t="Head office decides", h="what gives scale and trust: brand, capital, standards, entry and exit",
            u_t="Each unit decides", u="what customers see: products, prices, channels, local hiring",
            foot="Governance = roles + reporting lines + decision rights + how the board controls"),
        gc=dict(
            desc="Description: Mapfre's governance. Top: the owners, Fundación MAPFRE with about 70 percent through Cartera MAPFRE and listed "
                 "shareholders with about 30 percent, and the reporting line from the board of MAPFRE S.A. to the country companies. Below: who "
                 "decides what, from the decisions the group keeps, through those shared with the bank partner in Brazil, to those each country takes.",
            own_t="Who owns it", fm="Fundación MAPFRE, through Cartera MAPFRE: about 70%", oth="listed in Madrid: about 30%",
            line_t="Who reports to whom",
            line=["MAPFRE S.A. board, with independent directors", "Group executive in Madrid",
                  "Regional areas: Brazil, LatAm North, LatAm South", "Country companies: own board, own supervisor"],
            dec_t="Who decides what",
            g_t="The group decides", g=["brand and values", "capital and risk appetite", "reinsurance", "entering, buying or leaving a country"],
            p_t="Shared with the partner", p="life, farm and home cover sold in Banco do Brasil's branches",
            c_t="Each country decides", c=["products and tariffs, within risk rules", "agents and channels", "claims service", "local hiring"],
            note="A reading of the case, not Mapfre's internal rulebook"),
        sl=dict(
            desc="Description: three illustrative Mapfre country businesses placed by market growth and by the health of their results: a growing "
                 "bank channel, a mature motor book and a currency and inflation crisis. Each label gives the strategic direction, the leader it "
                 "needs and the power that leader must use.",
            x="Market growth", y="Results: crisis to healthy", ill="positions are illustrative",
            pts=[("Growth → entrepreneur", "a bank channel selling life, farm and home cover in branches. Power: expert and referent",
                   0.86, 0.82, "green", (388, 78)),
                  ("Harvest → professional", "a mature motor book with many rivals: small, steady gains. Power: legitimate and information",
                   0.14, 0.82, "blue", (74, 78)),
                  ("Survival → visionary", "a currency and inflation crisis: reprice often, protect capital. Power: legitimate and reward",
                   0.44, 0.17, "red", (334, 178))],
            foot="One group, three country businesses: three leader profiles, not one."),
        rc=dict(
            desc="Description: five responsibility centres from discretionary expense to investment centre, what each manager controls (costs, "
                 "revenue, capital), what each is measured on and a typical unit of each kind.",
            h=["Responsibility centre", "costs", "revenue", "capital", "Measured on", "Typical unit"],
            rows=[("Discretionary expense centre", [0.5, 0, 0], "growth of the annual budget", "support functions: HR, legal, IT"),
                  ("Cost centre", [1, 0, 0], "cost per unit, defects, efficiency", "a plant or a service centre"),
                  ("Revenue centre", [0, 1, 0], "sales volume or value", "a sales office at prices set above it"),
                  ("Profit centre", [1, 1, 0], "operating margin", "a business or country that sets its own prices"),
                  ("Investment centre", [1, 1, 1], "ROI = profit / capital employed", "a division that also decides its investments")],
            auto="more autonomy", foot="Measure each manager on what he or she controls, and on what the strategy needs."),
        cs=dict(
            desc="Description: the control loop with implementation control and strategy control; four ways to control; two planning styles, "
                 "strategic planning and financial control; and what you measure is what you get, with three target pitfalls.",
            loop="The control loop", nodes=["plan", "measure", "compare", "correct"], var="gap?",
            ic="**Implementation control**: did we do it?", sc="**Strategy control**: is the plan still valid?",
            ways="Four ways to control",
            w4=[("Direct supervision", "a few people take or check the decisions"),
                ("Cultural systems", "selection, socialisation, rewards: people control themselves"),
                ("Performance targets", "KPIs: the unit chooses how, but must hit the numbers"),
                ("Internal markets", "units buy from and sell to each other")],
            styles="Two planning styles",
            s2=[("Strategic planning", "the centre allocates resources and controls how the strategy is carried out; fits related businesses"),
                ("Financial control", "each unit plans and is held to strict financial results; fits unrelated businesses")],
            wy="What you measure is what you get", flow=["the KPI chosen", "the behaviour it rewards", "the result for the strategy"],
            pit=[("Wrong measure", "easy to count, not what matters"), ("Wrong level", "too high to be credible, or too easy"),
                 ("Internal competition", "rankings that stop units sharing")]),
        rcc=dict(
            desc="Description: the units of an illustrative Mapfre country company nested by what each manager controls. The country company, "
                 "an investment centre measured on the return on its local capital, contains a line of business such as motor, a profit centre, "
                 "which contains an agency office, a revenue centre; a claims-handling centre is a cost centre. Corporate areas in Madrid, "
                 "outside, are a discretionary expense centre.",
            hq_t="Corporate areas in Madrid: discretionary expense centre",
            hq="legal, HR, communication: output hard to measure → budget against plan",
            co_t="Country company: investment centre",
            co="controls costs, revenue and its own local capital → return on that capital",
            lob_t="Line of business, such as motor: profit centre", lob="controls prices and costs → combined ratio, underwriting result",
            ag_t="Agency office: revenue centre", ag="controls its sales, at tariffs set above it → premiums written against target",
            cl_t="Claims-handling centre: cost centre", cl="controls the cost of handling claims → cost per claim, days to pay",
            note="The wider the box, the more its manager controls, and the wider the measure."),
        bn=dict(
            desc="Description: two options for an illustrative motor book of 100 million euros of premiums with a combined ratio of 95 percent: "
                 "same prices and 5 percent more policies earn 5.25 million; a 10 percent price cut with 20 percent more policies loses 6.0 "
                 "million, yet a bonus on premium growth pays more for it.",
            top="Illustrative motor book: €100m of premiums, loss ratio 65%, expense ratio 30% (combined ratio 95%)",
            a_h="(a) Same prices, 5% more policies",
            a=["Premiums: 100 × 1.05 = **€105.0m**", "Claims + expenses: (65 + 30) × 1.05 = €99.75m",
               "Combined ratio 95%; result **+€5.25m**"],
            a_b="premium growth +5% → bonus cut",
            b_h="(b) Prices −10%, 20% more policies",
            b=["Premiums: 100 × 1.20 × 0.90 = **€108.0m**", "Claims + expenses: (65 + 30) × 1.20 = €114.0m",
               "Combined ratio 105.6%; result **−€6.0m**"],
            b_b="premium growth +8% → full bonus",
            bonus="Bonus",
            foot="The bonus pays more for (b), which earns **€11.25m less**. Claims follow the policies; the price cut does not reduce them. "
                 "Measure the country on the combined ratio and the return on its capital."),
        fx=dict(
            desc="Description: an illustrative country company that earns 1,000 million in local currency in two years running; the currency "
                 "loses 30 percent against the euro, so its result in euros falls from 100 to 70 million. The country manager is judged in local "
                 "currency, the group reads the euro result.",
            l_t="Result in local currency (millions)", r_t="Result in euros (€m)", y1="Year 1", y2="Year 2",
            l_n="on plan both years", r_n="the currency loses 30%:\n10 → 14.3 per euro", div="÷ exchange rate",
            c_t="The country manager", c="judged in local currency, and in real terms where inflation is high: on plan",
            g_t="The group", g="reads the euro result for capital and dividends: −30%, a risk the group bears and manages, not the country"),
        bsc=dict(
            desc="Description: the Balanced Scorecard: four perspectives, financial, customer, internal processes and learning and growth, each with "
                 "its question and typical indicators, linked by cause and effect from bottom to top; right, the four columns of each objective.",
            bands=[("Financial", "green", "How do shareholders see us?", "revenue growth, margin, ROA, ROE, productivity"),
                   ("Customer", "orange", "How do customers see us?", "share, acquisition, retention, satisfaction, customer profitability"),
                   ("Internal processes", "blue", "What must we excel at?", "lead time, defects, share of sales from new products, development time"),
                   ("Learning and growth", "purple", "How do we keep improving?",
                    "staff satisfaction and retention, training, suggestions applied, information available")],
            ce="cause → effect", each="Each objective",
            cols=[("Objective", "what must improve"), ("Indicator", "how it is measured"), ("Target and date", "how much, by when"),
                  ("Action", "what will move it")],
            lead="leading indicators below, lagging financial results on top",
            foot="Read bottom-up: if this improves, then that improves."),
        bm=dict(
            desc="Description: an illustrative strategy map for a Mapfre country company: learning (pricing data, skilled agents, digital claims), "
                 "processes (price each risk right, advise well, pay claims fast), customers (keep good customers, customers recommend us) and "
                 "financial results (underwriting profit, return on local capital), with targets and cause-and-effect arrows.",
            t="Strategy map: an illustrative Mapfre country company",
            bands=["Financial", "Customer", "Internal processes", "Learning and growth"],
            o=dict(f0=("Underwriting profit", "combined ratio 96% → 94%"), f2=("Return on local capital", "ROE 11.3% → 15%"),
                   c1=("Keep good customers", "policy retention 80% → 85%"), c2=("Customers recommend us", "NPS +20 → +30"),
                   p0=("Price each risk right", "motor tariffs updated every quarter"), p1=("Advise well", "policies per customer 1.3 → 1.5"),
                   p2=("Pay claims fast", "days to pay 20 → 10"),
                   l0=("Pricing data", "claims history in one database"), l1=("Skilled agents", "trained 60% → 90%"),
                   l2=("Digital claims", "reported by app 20% → 50%"))),
        bb=dict(
            desc="Description: every indicator of the illustrative scorecard worked out: the combined ratio of 96 percent as 68 plus 28, the "
                 "underwriting result on 500 million of premiums, the return on 200 million of local capital, retention, net promoter score, "
                 "days to pay a claim, agents trained and claims reported by app, each with its target and the change it asks for.",
            h=["Indicator", "Today, worked", "Target", "Change needed"],
            rows=[("green", "Combined ratio", "68% + 28% = 96%", "94%", "−2 points"),
                  ("green", "Underwriting result", "€500m × (100% − 96%) = €20m", "€30m", "+€10m (+50%)"),
                  ("green", "Return on local capital", "(20 + 10) × 0.75 / 200 = 11.3%", "15%", "+3.75 points"),
                  ("orange", "Policy retention", "80%: 1 customer in 5 leaves a year", "85%", "1 leaver in 4 kept"),
                  ("orange", "Net promoter score", "+20", "+30", "+10 points"),
                  ("blue", "Days to pay a motor claim", "20", "10", "−50%"),
                  ("purple", "Agents trained in new products", "300 of 500 = 60%", "90%", "+150 agents"),
                  ("purple", "Claims reported by app", "20%", "50%", "× 2.5")],
            leg=[("green", "financial"), ("orange", "customer"), ("blue", "processes"), ("purple", "learning and growth")],
            foot="Illustrative: €500m premiums, €200m capital, €10m investment income, 25% tax.\nThe 68% + 28% is the combined ratio of worked example 6."),
    ),
    "es": dict(
        mx=dict(
            desc="Descripción: a la izquierda, una matriz de dos por dos de la estrategia formulada (apropiada o no) frente a la estrategia "
                 "implantada (excelente o deficiente): éxito, rescate o ruina, problema, fracaso. A la derecha, el ajuste estratégico entre el "
                 "contexto externo y la estrategia, y el ajuste organizativo entre la estrategia y la organización.",
            t="Formulación × implantación",
            cells=[["se cumplen los objetivos de crecimiento, valor o beneficio", "la ejecución gana tiempo para corregirla, o acelera la caída"],
                   ["una buena estrategia parece mala; riesgo de abandonarla", "difícil de diagnosticar: cada problema oculta al otro"]],
            titles=[["Éxito", "Rescate o ruina"], ["Problema", "Fracaso"]],
            xt=["Apropiada", "Inapropiada"], yt=["Excelente", "Deficiente"], xl="Estrategia formulada", yl="Estrategia implantada",
            fits="Dos ajustes", ext="Contexto externo", ext_t="mercado, rivales, regulación", strat="Estrategia y objetivos",
            org="Organización", org_t="estructura, sistemas, personas, cultura", sfit="ajuste\nestratégico", ofit="ajuste\norganizativo",
            note="las columnas prueban el ajuste estratégico; las filas, el organizativo"),
        fit=dict(
            desc="Descripción: el ajuste estratégico de Mapfre en Latinoamérica. A la izquierda, lo que exige el mercado: regulación local, "
                 "distribución local, riesgos locales, monedas locales. A la derecha, la respuesta de Mapfre a cada uno: compañías locales, canales "
                 "locales con Banco do Brasil, productos locales, resultados leídos en moneda local. Abajo, el veredicto: una estrategia "
                 "multidoméstica para un sector multidoméstico.",
            l="Lo que exige el mercado", r="La respuesta de Mapfre",
            rows=[("Regulación", "cada país autoriza a las aseguradoras, fija el capital y tiene su supervisor (SUSEP en Brasil, CNSF en México)",
                   "Compañías locales", "una aseguradora autorizada en cada país, con su propio capital y su consejo"),
                  ("Distribución", "las pólizas las venden agentes y corredores locales y, sobre todo en Brasil, las oficinas bancarias",
                   "Canales locales", "las redes de agentes de las aseguradoras que compró; en Brasil, una alianza con Banco do Brasil desde 2010"),
                  ("Riesgos y necesidades", "riesgos distintos en cada país: el campo en Brasil, los coches en las grandes ciudades, terremotos y tormentas",
                   "Productos locales", "productos y tarifas diseñados país por país, como el seguro agrario vendido en las oficinas del banco en Brasil"),
                  ("Dinero", "monedas e inflación locales: el resultado en euros se mueve con el peso y el real",
                   "Resultados locales", "crecimiento publicado en moneda local además de en euros")],
            verdict="**Ajuste estratégico**: un sector multidoméstico con una estrategia multidoméstica. Por encima, lo que el grupo "
                    "mantiene igual: una marca, unos valores, reglas de grupo de solvencia y riesgo."),
        dg=dict(
            desc="Descripción: dos unidades de país ilustrativas de Mapfre, ambas con un ratio combinado del 105 por ciento, dibujadas como "
                 "cascadas. El país A, cuya estrategia encaja, baja al 97 por ciento al revisar sus tarifas y pagar los siniestros en 10 días: "
                 "problema. El país B, sin canal propio, solo baja al 103 por ciento tras resolver su atasco de siniestros y retener a sus "
                 "agentes: fracaso.",
            a_t="País A: la estrategia encaja", a_e="autos con una red de agentes fuerte, entre los tres primeros",
            b_t="País B: la estrategia no encaja", b_e="cuota pequeña, sin canal donde los bancos venden casi todo",
            a=[("hoy", 105), ("tarifas\nrevisadas", -6), ("siniestros\nen 10 días", -2), ("ejecución\narreglada", 97)],
            b=[("hoy", 105), ("atasco\nresuelto", -1), ("agentes\nretenidos", -1), ("ejecución\narreglada", 103)],
            a_v="**Problema**: arreglar solo la ejecución lo baja del 100%. Mantener la estrategia; revisar tarifas y acelerar siniestros.",
            b_v="**Fracaso**: sigue por encima del 100% con la ejecución arreglada. Decidir antes la estrategia: un banco socio, o salir.",
            be="100%: equilibrio; por encima, pérdida técnica",
            ill="Unidades y puntos ilustrativos; las barras empiezan en el 90%"),
        s7=dict(
            desc="Descripción: las 7S de McKinsey como un hexágono alrededor de los valores compartidos: tres S duras (estrategia, estructura, "
                 "sistemas) y tres blandas (estilo, personal, habilidades), cada una unida a todas las demás y con su definición en una nota.",
            names={"Strategy": "Estrategia", "Structure": "Estructura", "Systems": "Sistemas", "Style": "Estilo", "Staff": "Personal",
                   "Skills": "Habilidades", "Values": "Valores compartidos"},
            defs={"Strategy": "el plan para ganar: dónde competir, cómo y qué descarta",
                  "Systems": "procesos, informática, presupuestos, KPI e incentivos: cómo funcionan el trabajo y la retribución",
                  "Style": "cómo se comportan, deciden y reparten su tiempo los altos directivos",
                  "Structure": "quién depende de quién y dónde se toman las decisiones",
                  "Skills": "en qué es buena la organización en su conjunto",
                  "Staff": "quiénes son las personas; cómo se seleccionan, desarrollan y retienen",
                  "Values": "las creencias centrales que mantienen unidas a las otras seis"},
            hard="S duras", soft="S blandas"),
        s7c=dict(
            desc="Descripción: las otras seis S de Mapfre como flechas hacia su estrategia, adaptarse a cada país con una sola marca. Estructura, "
                 "estilo, personal, habilidades y valores compartidos apuntan directamente a ella; los sistemas tiran hacia dos lados, hacia los "
                 "KPI fijados en Madrid y hacia el mercado local.",
            h="Cada S en Mapfre, con su evidencia",
            tgt_t="Estrategia", tgt="adaptarse a cada país con una sola marca, dentro de las reglas del grupo",
            rows=[("Estructura", "hard", "áreas regionales sobre compañías de país autorizadas localmente"),
                  ("Sistemas", "hard", "reglas de grupo de solvencia, riesgo e información; tarifas y comisiones locales"),
                  ("Estilo", "soft", "prudente y de largo plazo: una fundación tiene cerca del 70%"),
                  ("Personal", "soft", "equipos locales de las aseguradoras que compró"),
                  ("Habilidades", "soft", "suscripción, siniestros, redes de agentes, gestionar una alianza bancaria"),
                  ("Valores compartidos", "soft", "solvencia, integridad, servicio e innovación, con una sola marca")],
            two=("KPI fijados en Madrid", "mercado local"),
            ok="tira hacia la estrategia", watch="tira hacia dos lados: la S que vigilar (un juicio)"),
        sp=dict(
            desc="Descripción: una tabla de las siete S en Mapfre: lo que fija el grupo para todos los países, lo que adapta cada país y un veredicto. "
                 "Seis S están alineadas; los sistemas son la S que vigilar, con dos amos.",
            h=["S", "Lo fija el grupo", "Lo adapta cada país", "Veredicto"],
            rows=[("Estrategia", "hard", "un objetivo: ser una aseguradora global de confianza", "un plan por país: ramos, canales, crecimiento", "alineada", "green"),
                  ("Estructura", "hard", "áreas regionales y áreas corporativas en Madrid", "una compañía autorizada con su consejero delegado y su consejo", "alineada", "green"),
                  ("Sistemas", "hard", "reglas de solvencia, riesgo e información; reaseguro", "productos, tarifas, comisiones de los agentes", "dos amos", "orange"),
                  ("Estilo", "soft", "un accionista mayoritario prudente y de largo plazo", "los directivos del país llevan el día a día", "alineado", "green"),
                  ("Personal", "soft", "políticas de RR. HH. y formación del grupo", "equipos locales de las aseguradoras compradas", "alineado", "green"),
                  ("Habilidades", "soft", "saber hacer en suscripción, siniestros y reaseguro", "el mercado, el supervisor y los canales locales", "alineadas", "green"),
                  ("Valores compartidos", "soft", "una marca y los mismos valores en todas partes", "los mismos: no se adaptan", "alineados", "green")],
            foot="El grupo se queda las S que dan confianza y escala; los países adaptan las que ve el cliente."),
        st=dict(
            desc="Descripción: la estructura sigue a la estrategia. Una empresa simple crece hasta ser funcional; la integración vertical, la "
                 "diversificación relacionada, la no relacionada y la expansión internacional llevan cada una a su estructura. Un recuadro "
                 "recoge los límites de la regla.",
            s_h="Estrategia", t_h="Estructura que la sigue", simple="Simple", func="Funcional", grows="crece",
            rows=[("Integración vertical", "Funcional centralizada", "una empresa, con sus funciones dirigidas desde la sede"),
                  ("Diversificación relacionada", "Multidivisional (forma M)", "divisiones por producto o mercado, cada una con sus funciones"),
                  ("Diversificación no relacionada", "Holding", "empresas independientes, control financiero desde un centro pequeño"),
                  ("Expansión internacional", "División internacional", "luego divisiones mundiales de producto, por países o regiones, o matricial")],
            lim_t="Límites de la regla",
            lim="se estudió en estrategias de crecimiento; el cambio de estructura es lento y desigual; una estructura nueva no mejora sola los resultados"),
        iq=dict(
            desc="Descripción: las cuatro estrategias internacionales según la presión por reducir costes y la presión por adaptación local, cada "
                 "una con el organigrama que le encaja: divisiones mundiales de producto, una matriz, una división internacional y filiales por país.",
            q=[("Estandarización global", "divisiones mundiales de producto"), ("Transnacional", "matriz: producto × país"),
               ("Internacional", "división internacional"), ("Multidoméstica", "filiales por país")],
            hq="Sede", prod="Producto ", lines="Líneas de producto", countries="Países", two="directivos con dos jefes", dom="Nacional",
            idiv="División internacional", cc=["P1", "P2", "P3"], light="sede ligera", country="País ",
            serves="cada división de producto atiende a todos los países", own="cada país: su gama, su precio y su planta",
            ycost="Presión por reducir costes", xloc="Presión por adaptación local"),
        sc=dict(
            desc="Descripción: el crecimiento de Mapfre en cuatro etapas sobre una línea de tiempo, cada una añadiendo una capa de estructura: una "
                 "sede organizada por funciones para la mutua fundada en 1933; unidades de negocio para los ramos relacionados; compañías de país, "
                 "cada una autorizada en local, para las aseguradoras compradas en Latinoamérica desde los ochenta; áreas regionales que las "
                 "agrupan, como en los informes anuales de 2018 a 2020.",
            when=["1933", "creciendo en España", "desde los ochenta", "2018–2020"],
            steps=["Una mutua de seguros en España", "Ramos relacionados: vida, reaseguro, asistencia, riesgos",
                   "Latinoamérica, sobre todo comprando aseguradoras locales", "Un grupo en muchos países, dirigido por regiones"],
            layers=["Sede organizada por funciones", "Unidades de negocio, una por ramo", "Áreas regionales: Brasil, LatAm Norte y Sur",
                    "Compañías de país, cada una autorizada en local"],
            new="capa añadida en esa etapa", old="capas que ya estaban",
            res="**Resultado** en los informes anuales de 2018–2020: unidades de negocio × áreas regionales sobre compañías de país, una matriz ligera"),
        sq=dict(
            desc="Descripción: dos indicadores para el negocio de Mapfre en Latinoamérica. La presión por adaptación local es alta: licencias y "
                 "reglas de capital locales, agentes, corredores y bancos, riesgos locales. La presión por reducir costes es media: escala en el "
                 "reaseguro, la informática y el capital. Resultado: una estrategia multidoméstica con compañías de país y funciones de grupo que "
                 "comparten escala.",
            lo="baja", hi="alta",
            g=[("Presión por adaptación local", "alta", 0.86, "orange", ["licencias y reglas de capital locales", "agentes, corredores y bancos",
                                                                       "riesgos y productos locales"]),
               ("Presión por reducir costes", "media", 0.5, "blue", ["escala en el reaseguro", "informática compartida", "capital común del grupo"])],
            s_t="Estrategia multidoméstica", s="adaptarse a cada país",
            t_t="Estructura que la sigue", t="compañías de país bajo áreas regionales, más funciones de grupo que comparten escala en reaseguro, "
                                             "informática y capital: un paso hacia lo transnacional, sin una matriz completa"),
        ch=dict(
            desc="Descripción: las tres fases de Lewin, descongelación, cambio y recongelación; la resistencia individual, de grupo y organizativa "
                 "frenando; cinco tácticas que reducen la resistencia.",
            trig="Detonante: peores resultados y grupos de interés descontentos → agente: la alta dirección (cambios formales e informales)",
            ph=[("1. Descongelación", "hacer sentir la necesidad: mostrar la brecha con cifras y el coste de no hacer nada"),
                ("2. Cambio", "mover la estructura, los sistemas y la conducta; pruebas piloto y victorias rápidas"),
                ("3. Recongelación", "consolidar la nueva forma de trabajar: incentivos, KPI, rutinas y formación")],
            res=[("Resistencia individual", "hábitos, miedo a lo desconocido, pérdida de derechos adquiridos"),
                 ("Resistencia de grupo", "defensa de los intereses del grupo, pérdida de poder"),
                 ("Resistencia organizativa", "la estructura actual, las rutinas de gestión, la cultura")],
            push="frena",
            tac=["Información y comunicación", "Participación y compromiso", "Negociación e incentivos", "Difusión rápida del cambio",
                 "Apoyo de personas clave"],
            foot="Tácticas: una para cada resistencia, elegida según lo que esa resistencia teme o quiere."),
        cp=dict(
            desc="Descripción: un plan ilustrativo para integrar en Mapfre una aseguradora local comprada en dos años: descongelar mostrando la "
                 "brecha, cambiar marca, reglas y sistemas, recongelar con nuevos objetivos y hábitos; debajo, el ratio combinado de la aseguradora "
                 "comprada bajando del 104 al 96 por ciento.",
            bands=["1. Descongelación", "2. Cambio", "3. Recongelación"],
            cols=["Meses 0–3", "3–6", "6–12", "12–18", "18–24", "24 en adelante"],
            m=[("Mostrar la brecha", "ratio combinado del 104% frente al 96% del grupo; decir qué sigue siendo local"),
               ("Una marca", "el nombre Mapfre en oficinas y pólizas; dependencia del área regional"),
               ("Reglas de grupo", "reglas de suscripción, solvencia y riesgo; reaseguro a través del grupo"),
               ("Sistemas", "pólizas y siniestros migrados; nuevas comisiones de los agentes"),
               ("Nuevos objetivos", "bonus por ratio combinado y retención, no por volumen de primas"),
               ("Nuevos hábitos", "valores y código de conducta del grupo en cada acogida")],
            ct="Ratio combinado de la aseguradora comprada (ilustrativo)", grp="grupo 96%"),
        cr=dict(
            desc="Descripción: cuatro resistencias a la integración de una aseguradora comprada, con su nivel y su miedo, y la táctica y la oferta "
                 "concreta que encaja con cada una: participación, negociación e incentivos, información y difusión rápida, apoyo de personas clave.",
            hl="Quién se resiste, a qué nivel y por qué", hr="La táctica que encaja y la oferta concreta",
            rows=[("Directivos de la aseguradora comprada", "de grupo: pierden autonomía sobre productos y tarifas",
                   "Participación y compromiso", "siguen dirigiendo la compañía y se sientan en el comité regional que fija las reglas"),
                  ("Agentes y corredores", "individual: cada uno teme nuevas comisiones y productos, y puede llevarse clientes a un rival",
                   "Negociación e incentivos", "comisiones garantizadas durante un año; los productos nuevos se venden primero a través de ellos"),
                  ("Personal de suscripción y siniestros", "organizativa: rutinas, reglas y sistemas antiguos",
                   "Información y difusión rápida", "formación antes del cambio, una sola fecha de migración, sin sistema antiguo en paralelo"),
                  ("Plantilla veterana", "individual: miedo al nuevo dueño y a perder derechos adquiridos",
                   "Apoyo de personas clave", "un directivo local respetado patrocina el cambio y explica qué se mantiene")]),
        ls=dict(
            desc="Descripción: a la izquierda, el estilo de liderazgo según la dirección estratégica: el crecimiento necesita un emprendedor, la "
                 "cosecha un profesional, la estabilidad un conservador y la supervivencia un visionario. A la derecha, las fuentes de poder del "
                 "puesto y de la persona, y gestión frente a liderazgo. Abajo, las cuatro actividades del líder.",
            t="El estilo sigue a la dirección estratégica",
            rows=[("Crecimiento", "Emprendedor", "innovador, intuitivo, optimista, asume riesgos"),
                  ("Cosecha o crecimiento estable", "Profesional", "trabaja en equipo, estable, prudente, acepta cambios pequeños"),
                  ("Estabilidad", "Conservador", "dominante, calculador, eficiente, fiel a sus prioridades"),
                  ("Supervivencia", "Visionario", "fuerte, analítico, exigente, asume riesgos, flexible con los recursos")],
            pw="Fuentes de poder", post="Del puesto", pers="De la persona",
            pp=["Legítimo", "De recompensa", "Coercitivo", "De información"], pe=["Experto", "Referente"],
            ml="La gestión afronta la complejidad (planes, presupuestos, control); el liderazgo afronta el cambio (dirección, alineamiento, "
               "motivación). Una empresa necesita los dos.",
            act_t="Las cuatro actividades del líder",
            act=["Marcar la dirección", "Diseñar la organización", "Crear una cultura de excelencia y ética", "Gestionar la presión política"]),
        gv=dict(
            desc="Descripción: una plantilla de gobierno corporativo: los propietarios eligen al consejo, el consejo nombra al consejero delegado y "
                 "a la sede, que dirigen a los responsables de las unidades. A la derecha: qué hace el consejo, qué decide la sede y qué decide "
                 "cada unidad.",
            own="Propietarios (accionistas)", board="Consejo", ceo="Consejero delegado y sede", unit="Responsable de unidad",
            b_t="El consejo", b="aprueba la estrategia, la controla con un cuadro de mando, decide entradas y salidas",
            h_t="Decide la sede", h="lo que da escala y confianza: marca, capital, estándares, entradas y salidas",
            u_t="Decide cada unidad", u="lo que ve el cliente: productos, precios, canales, contratación local",
            foot="Gobierno = roles + líneas de dependencia + derechos de decisión + cómo controla el consejo"),
        gc=dict(
            desc="Descripción: el gobierno de Mapfre. Arriba, los propietarios, Fundación MAPFRE con cerca del 70 por ciento a través de Cartera "
                 "MAPFRE y accionistas en bolsa con cerca del 30, y la línea de dependencia del consejo de MAPFRE S.A. a las compañías de país. "
                 "Abajo, quién decide qué: de lo que se queda el grupo, pasando por lo que comparte con el banco socio en Brasil, a lo que decide "
                 "cada país.",
            own_t="De quién es", fm="Fundación MAPFRE, a través de Cartera MAPFRE: cerca del 70%", oth="en bolsa en Madrid: cerca del 30%",
            line_t="Quién depende de quién",
            line=["Consejo de MAPFRE S.A., con independientes", "Dirección del grupo en Madrid",
                  "Áreas regionales: Brasil, LatAm Norte, LatAm Sur", "Compañías de país: su consejo, su supervisor"],
            dec_t="Quién decide qué",
            g_t="Decide el grupo", g=["marca y valores", "capital y apetito de riesgo", "reaseguro", "entrar, comprar o salir de un país"],
            p_t="Con el socio", p="vida, agrarios y hogar vendidos en las oficinas de Banco do Brasil",
            c_t="Decide cada país", c=["productos y tarifas, con reglas de riesgo", "agentes y canales", "servicio de siniestros",
                                       "contratación local"],
            note="Una lectura del caso, no el reglamento interno de Mapfre"),
        sl=dict(
            desc="Descripción: tres negocios de país ilustrativos de Mapfre situados según el crecimiento del mercado y la salud de sus resultados: "
                 "un canal bancario que crece, una cartera madura de autos y una crisis de moneda e inflación. Cada etiqueta da la dirección "
                 "estratégica, el líder que necesita y el poder que ese líder debe usar.",
            x="Crecimiento del mercado", y="Resultados: de crisis a sanos", ill="posiciones ilustrativas",
            pts=[("Crecimiento → emprendedor", "un canal bancario que vende vida, agrarios y hogar en oficinas. Poder: experto y referente",
                   0.86, 0.82, "green", (388, 78)),
                  ("Cosecha → profesional", "una cartera madura de autos con muchos rivales: mejoras pequeñas y constantes. Poder: legítimo y de "
                   "información", 0.14, 0.82, "blue", (74, 78)),
                  ("Supervivencia → visionario", "una crisis de moneda e inflación: retarificar a menudo, proteger el capital. Poder: legítimo y de "
                   "recompensa", 0.44, 0.17, "red", (334, 178))],
            foot="Un grupo, tres negocios de país: tres perfiles de líder, no uno."),
        rc=dict(
            desc="Descripción: cinco centros de responsabilidad, del gasto discrecional al centro de inversión: qué controla cada responsable "
                 "(costes, ingresos, capital), por qué se mide cada uno y una unidad típica de cada tipo.",
            h=["Centro de responsabilidad", "costes", "ingresos", "capital", "Se mide por", "Unidad típica"],
            rows=[("Centro de gasto discrecional", [0.5, 0, 0], "crecimiento del presupuesto anual", "funciones de apoyo: RR. HH., jurídico, informática"),
                  ("Centro de costes", [1, 0, 0], "coste por unidad, defectos, eficiencia", "una planta o un centro de servicios"),
                  ("Centro de ingresos", [0, 1, 0], "volumen o valor de ventas", "una oficina de ventas con precios fijados desde arriba"),
                  ("Centro de beneficios", [1, 1, 0], "margen operativo", "un negocio o un país que fija sus propios precios"),
                  ("Centro de inversión", [1, 1, 1], "ROI = beneficio / capital empleado", "una división que además decide sus inversiones")],
            auto="más autonomía", foot="Medir a cada responsable por lo que controla y por lo que necesita la estrategia."),
        cs=dict(
            desc="Descripción: el ciclo de control con el control de la implantación y el control estratégico; cuatro formas de controlar; dos "
                 "estilos de planificación, planificación estratégica y control financiero; y se obtiene lo que se mide, con tres trampas de los objetivos.",
            loop="El ciclo de control", nodes=["planificar", "medir", "comparar", "corregir"], var="¿brecha?",
            ic="**Control de implantación**: ¿lo hicimos?", sc="**Control estratégico**: ¿vale aún el plan?",
            ways="Cuatro formas de controlar",
            w4=[("Supervisión directa", "unos pocos toman o revisan las decisiones"),
                ("Sistemas culturales", "selección, socialización y recompensas: autocontrol"),
                ("Objetivos de desempeño", "KPI: la unidad elige cómo, pero cumple las cifras"),
                ("Mercados internos", "las unidades se compran y venden entre sí")],
            styles="Dos estilos de planificación",
            s2=[("Planificación estratégica", "el centro asigna los recursos y controla cómo se ejecuta la estrategia; encaja con negocios relacionados"),
                ("Control financiero", "cada unidad planifica y responde estrictamente de sus resultados financieros; encaja con negocios no relacionados")],
            wy="Se obtiene lo que se mide", flow=["el KPI elegido", "la conducta que premia", "el resultado para la estrategia"],
            pit=[("Medida inadecuada", "fácil de contar, no lo que importa"), ("Nivel inadecuado", "demasiado alto para ser creíble, o demasiado fácil"),
                 ("Competencia interna", "rankings que frenan el compartir")]),
        rcc=dict(
            desc="Descripción: las unidades de una compañía de país ilustrativa de Mapfre, unas dentro de otras según lo que controla cada "
                 "responsable. La compañía de país, centro de inversión medido por la rentabilidad de su capital local, contiene un ramo como "
                 "autos, centro de beneficios, que contiene una oficina de agencia, centro de ingresos; un centro de siniestros es un centro de "
                 "costes. Fuera, las áreas corporativas en Madrid son un centro de gasto discrecional.",
            hq_t="Áreas corporativas en Madrid: centro de gasto discrecional",
            hq="jurídico, RR. HH., comunicación: resultado difícil de medir → presupuesto frente al plan",
            co_t="Compañía de país: centro de inversión",
            co="controla costes, ingresos y su propio capital local → rentabilidad de ese capital",
            lob_t="Ramo, como autos: centro de beneficios", lob="controla precios y costes → ratio combinado, resultado técnico",
            ag_t="Oficina de agencia: centro de ingresos", ag="controla sus ventas, con tarifas fijadas desde arriba → primas emitidas frente al objetivo",
            cl_t="Centro de siniestros: centro de costes", cl="controla el coste de tramitar siniestros → coste por siniestro, días hasta pagar",
            note="Cuanto más ancho el recuadro, más controla su responsable y más amplia es su medida."),
        bn=dict(
            desc="Descripción: dos opciones para una cartera de autos ilustrativa de 100 millones de euros de primas con un ratio combinado del 95 "
                 "por ciento: mismos precios y un 5 por ciento más de pólizas ganan 5,25 millones; bajar precios un 10 por ciento con un 20 por "
                 "ciento más de pólizas pierde 6,0 millones, y aun así un bonus por crecimiento de primas paga más por ella.",
            top="Cartera de autos ilustrativa: 100 M€ de primas, siniestralidad del 65%, gastos del 30% (ratio combinado del 95%)",
            a_h="(a) Mismos precios, un 5% más de pólizas",
            a=["Primas: 100 × 1,05 = **105,0 M€**", "Siniestros + gastos: (65 + 30) × 1,05 = 99,75 M€",
               "Ratio combinado 95%; resultado **+5,25 M€**"],
            a_b="crecimiento de primas +5% → bonus recortado",
            b_h="(b) Precios −10%, un 20% más de pólizas",
            b=["Primas: 100 × 1,20 × 0,90 = **108,0 M€**", "Siniestros + gastos: (65 + 30) × 1,20 = 114,0 M€",
               "Ratio combinado 105,6%; resultado **−6,0 M€**"],
            b_b="crecimiento de primas +8% → bonus completo",
            bonus="Bonus",
            foot="El bonus paga más por (b), que gana **11,25 M€ menos**. Los siniestros siguen a las pólizas; la bajada de precio no los reduce. "
                 "Hay que medir al país por el ratio combinado y la rentabilidad de su capital."),
        fx=dict(
            desc="Descripción: una compañía de país ilustrativa que gana 1.000 millones en moneda local dos años seguidos; la moneda pierde un 30 "
                 "por ciento frente al euro, así que su resultado en euros cae de 100 a 70 millones. Al director del país se le juzga en moneda "
                 "local; el grupo lee el resultado en euros.",
            l_t="Resultado en moneda local (millones)", r_t="Resultado en euros (M€)", y1="Año 1", y2="Año 2",
            l_n="según el plan los dos años", r_n="la moneda pierde un 30%:\n10 → 14,3 por euro", div="÷ tipo de cambio",
            c_t="El director del país", c="se le juzga en moneda local, y en términos reales donde la inflación es alta: según el plan",
            g_t="El grupo", g="lee el resultado en euros para el capital y los dividendos: −30%, un riesgo que asume y gestiona el grupo, no el país"),
        bsc=dict(
            desc="Descripción: el cuadro de mando integral: cuatro perspectivas, financiera, clientes, procesos internos y aprendizaje y crecimiento, "
                 "cada una con su pregunta y sus indicadores típicos, unidas por causa y efecto de abajo arriba; a la derecha, las cuatro columnas "
                 "de cada objetivo.",
            bands=[("Financiera", "green", "¿Cómo nos ven los accionistas?", "crecimiento de ingresos, margen, ROA, ROE, productividad"),
                   ("Clientes", "orange", "¿Cómo nos ven los clientes?", "cuota, captación, retención, satisfacción, rentabilidad por cliente"),
                   ("Procesos internos", "blue", "¿En qué debemos destacar?", "plazo de entrega, defectos, ventas de productos nuevos, tiempo de desarrollo"),
                   ("Aprendizaje y crecimiento", "purple", "¿Cómo seguimos mejorando?",
                    "satisfacción y retención del personal, formación, sugerencias aplicadas, información disponible")],
            ce="causa → efecto", each="Cada objetivo",
            cols=[("Objetivo", "qué debe mejorar"), ("Indicador", "cómo se mide"), ("Meta y fecha", "cuánto y para cuándo"),
                  ("Acción", "qué lo moverá")],
            lead="indicadores adelantados abajo, resultados financieros arriba",
            foot="Se lee de abajo arriba: si esto mejora, aquello mejora."),
        bm=dict(
            desc="Descripción: un mapa estratégico ilustrativo para una compañía de país de Mapfre: aprendizaje (datos de tarificación, agentes "
                 "formados, siniestros digitales), procesos (tarificar bien cada riesgo, asesorar bien, pagar rápido los siniestros), clientes "
                 "(retener a los buenos clientes, que nos recomienden) y resultados financieros (beneficio técnico, rentabilidad del capital "
                 "local), con metas y flechas de causa y efecto.",
            t="Mapa estratégico: una compañía de país de Mapfre (ilustrativo)",
            bands=["Financiera", "Clientes", "Procesos internos", "Aprendizaje y crecimiento"],
            o=dict(f0=("Beneficio técnico", "ratio combinado 96% → 94%"), f2=("Rentabilidad del capital", "ROE local 11,3% → 15%"),
                   c1=("Retener buenos clientes", "retención de pólizas 80% → 85%"), c2=("Que nos recomienden", "NPS +20 → +30"),
                   p0=("Tarificar bien cada riesgo", "tarifas de autos revisadas cada trimestre"), p1=("Asesorar bien", "pólizas por cliente 1,3 → 1,5"),
                   p2=("Pagar rápido", "días hasta pagar un siniestro 20 → 10"),
                   l0=("Datos de tarificación", "historial de siniestros unificado"), l1=("Agentes formados", "formados 60% → 90%"),
                   l2=("Siniestros digitales", "declarados por app 20% → 50%"))),
        bb=dict(
            desc="Descripción: cada indicador del cuadro de mando ilustrativo calculado: el ratio combinado del 96 por ciento como 68 más 28, el "
                 "resultado técnico sobre 500 millones de primas, la rentabilidad de 200 millones de capital local, la retención, el NPS, los días "
                 "hasta pagar un siniestro, los agentes formados y los siniestros declarados por app, cada uno con su meta y el cambio que exige.",
            h=["Indicador", "Hoy, calculado", "Meta", "Cambio necesario"],
            rows=[("green", "Ratio combinado", "68% + 28% = 96%", "94%", "−2 puntos"),
                  ("green", "Resultado técnico", "500 M€ × (100% − 96%) = 20 M€", "30 M€", "+10 M€ (+50%)"),
                  ("green", "Rentabilidad del capital local", "(20 + 10) × 0,75 / 200 = 11,3%", "15%", "+3,75 puntos"),
                  ("orange", "Retención de pólizas", "80%: 1 cliente de cada 5 se va al año", "85%", "1 de cada 4 se queda"),
                  ("orange", "NPS (recomendación neta)", "+20", "+30", "+10 puntos"),
                  ("blue", "Días hasta pagar (autos)", "20", "10", "−50%"),
                  ("purple", "Agentes formados", "300 de 500 = 60%", "90%", "+150 agentes"),
                  ("purple", "Siniestros declarados por app", "20%", "50%", "× 2,5")],
            leg=[("green", "financiera"), ("orange", "clientes"), ("blue", "procesos"), ("purple", "aprendizaje y crecimiento")],
            foot="Ilustrativo: 500 M€ de primas, 200 M€ de capital, 10 M€ de ingresos financieros, impuestos del 25%.\nEl 68% + 28% es el ratio combinado del ejemplo resuelto 6."),
    ),
}


# ------------------------------------------------------------------ helpers
def _matrix(s, w, x, y, gw, gh, cells, size=10.5):
    # the columns run from inappropriate to appropriate, low to high like the arrow under them: success is the top right
    s.matrix(x, y, gw, gh, 2, 2, [r[::-1] for r in cells], titles=[r[::-1] for r in w["titles"]], tones=[["orange", "green"], ["red", "orange"]],
             size=size, xticks=w["xt"][::-1], yticks=w["yt"], xlabel=w["xl"], ylabel=w["yl"])


HEX = ["Structure", "Strategy", "Systems", "Style", "Staff", "Skills"]
HARD = {"Structure", "Strategy", "Systems"}


def _hex(s, w, cx=320, cy=184, dx=112, dy=94, r=33):
    """The 7S hexagon: six S around shared values, every S linked to every other. Returns the positions."""
    pos = {"Structure": (cx - 56, cy - dy), "Strategy": (cx + 56, cy - dy), "Systems": (cx + dx, cy),
           "Style": (cx + 56, cy + dy), "Staff": (cx - 56, cy + dy), "Skills": (cx - dx, cy)}
    for i, k in enumerate(HEX):
        a, b = pos[k], pos[HEX[(i + 1) % 6]]
        s.line(a[0], a[1], b[0], b[1], color="line", sw=1.4)
        s.line(a[0], a[1], cx, cy, color="line", sw=1.4)
    for a, b in (("Strategy", "Staff"), ("Structure", "Style"), ("Skills", "Systems")):
        s.line(pos[a][0], pos[a][1], pos[b][0], pos[b][1], color="light", sw=1)
    for k, (px, py) in pos.items():
        s.circle(px, py, r, tone="blue" if k in HARD else "purple", text=w["names"][k] if "names" in w else k, size=10, bold=True, sw=1.6)
    return pos


def _callouts(s, pos, texts, titles, tones, cx=320, cy=184, r=33, big=None):
    """Six callouts around the hexagon (left and right columns) and one on top for shared values."""
    R, Lx, Wd = 482, 6, 152
    hs = big or {"top": 72, "mid": 92, "bot": 66}
    lay = {"Strategy": ((R, 26, Wd, hs["top"]), (pos["Strategy"][0] + r - 4, pos["Strategy"][1] - 10), (R, 26 + hs["top"] / 2)),
           "Systems": ((R, cy - hs["mid"] / 2, Wd, hs["mid"]), (pos["Systems"][0] + r, cy), (R, cy)),
           "Style": ((R, 326 - hs["bot"] - 8, Wd, hs["bot"]), (pos["Style"][0] + r - 4, pos["Style"][1] + 10), (R, 326 - hs["bot"] / 2 - 8)),
           "Structure": ((Lx, 26, Wd, hs["top"]), (pos["Structure"][0] - r + 4, pos["Structure"][1] - 10), (Lx + Wd, 26 + hs["top"] / 2)),
           "Skills": ((Lx, cy - hs["mid"] / 2, Wd, hs["mid"]), (pos["Skills"][0] - r, cy), (Lx + Wd, cy)),
           "Staff": ((Lx, 326 - hs["bot"] - 8, Wd, hs["bot"]), (pos["Staff"][0] - r + 4, pos["Staff"][1] + 10), (Lx + Wd, 326 - hs["bot"] / 2 - 8))}
    for k, ((bx, by, bw, bh), a, b) in lay.items():
        s.line(a[0], a[1], b[0], b[1], color=tones[k] if tones[k] in ("orange", "red", "green") else "muted", dash="3 3", sw=1.2)
        s.box(bx, by, bw, bh, texts[k], title=titles[k], tone=tones[k], size=10, sw=2 if tones[k] == "orange" else 1.2)
    s.line(cx, cy - 40, cx, 52, color=tones["Values"] if tones["Values"] in ("orange", "green") else "muted", dash="3 3", sw=1.2)
    s.box(186, 2, 268, 50, texts["Values"], title=titles["Values"], tone=tones["Values"], size=10)


def _centres(s, w, case=False):
    """Five responsibility centres: what each manager controls (dots), what each is measured on, and a unit of each kind."""
    h = w["h"]
    s.text(88, 18, h[0], size=10.5, bold=True, color="blue")
    for j in range(3):
        s.text(206 + j * 48, 18, h[1 + j], size=10.5, bold=True, color="muted")
    s.text(412, 18, h[4], size=10.5, bold=True, color="muted")
    s.text(560, 18, h[5], size=10.5, bold=True, color="orange" if case else "muted")
    for i, (t, ctl, meas, ex) in enumerate(w["rows"]):
        y = 28 + i * 58
        s.box(8, y, 160, 50, t, tone="blue", size=10.5, bold=True)
        for j, v in enumerate(ctl):
            cx = 206 + j * 48
            if v == 1:
                s.circle(cx, y + 25, 11, tone="solid_green")
            elif v == 0.5:
                s.circle(cx, y + 25, 11, tone="green", sw=1.4)
                s.text(cx, y + 29, "½", size=10, color="green", bold=True)
            else:
                s.circle(cx, y + 25, 11, tone="white")
        s.box(348, y, 130, 50, meas, tone="grey", size=10)
        s.box(486, y, 148, 50, ex, tone=("green" if i == 4 else "orange") if case else "grey", size=10,
              sw=2 if case and i == 4 else 1.2)
    s.arrow(187, 34, 187, 314, color="muted", sw=1.2)
    s.vtext(177, 174, w["auto"], size=10, color="muted", bold=False)
    s.text(320, 334, w["foot"], size=10.5, color="green" if case else "fg", bold=True)


def _quads(s, X0, Y0, Wd, Hd, q, g=4, sub_size=9.5):
    qw, qh = (Wd - g) / 2, (Hd - g) / 2
    spec = [(0, 0, "grey", "line", "fg"), (1, 0, "green_s", "green", "green"), (0, 1, "orange_s", "orange", "orange"), (1, 1, "grey", "line", "fg")]
    out = []
    for (c, r, f, st, tc), (t, sub) in zip(spec, q):
        qx, qy = X0 + c * (qw + g), Y0 + r * (qh + g)
        s.rect(qx, qy, qw, qh, fill=f, stroke=st, rx=6, sw=1)
        s.text(qx + 10, qy + 17, t, size=11, anchor="start", bold=True, color=tc)
        s.text(qx + 10, qy + 31, sub, size=sub_size, anchor="start", color="muted")
        out.append((qx, qy, qw, qh))
    return out


# ------------------------------------------------------------------ 10.1 formulation x implementation
def fig_matrix(L):
    """The framework: the four outcomes and the two fits, no company."""
    w = W[L]["mx"]
    s = Svg(640, 320, w["desc"])
    s.text(245, 18, w["t"], size=11.5, bold=True)
    _matrix(s, w, 100, 32, 290, 236, w["cells"])
    s.text(523, 18, w["fits"], size=11.5, bold=True)
    s.box(425, 30, 196, 44, w["ext_t"], title=w["ext"], tone="grey", size=10.5)
    s.box(462, 120, 122, 40, w["strat"], tone="solid_blue", size=11, bold=True)
    s.box(425, 206, 196, 48, w["org_t"], title=w["org"], tone="grey", size=10.5)
    s.arrow(523, 76, 523, 118, color="blue", head="both", sw=1.5, label=w["sfit"], loff=(-10, -2), lanchor="end", lsize=10)
    s.arrow(523, 162, 523, 204, color="green", head="both", sw=1.5, label=w["ofit"], loff=(-10, -2), lanchor="end", lsize=10)
    s.box(425, 266, 196, 44, w["note"], tone="white", size=10)
    return s.render()


def ex_fit(L):
    """Case: Mapfre's strategic fit, row by row: what the market demands and Mapfre's answer."""
    w = W[L]["fit"]
    s = Svg(640, 336, w["desc"])
    s.text(156, 18, w["l"], size=11, bold=True, color="orange")
    s.text(482, 18, w["r"], size=11, bold=True, color="blue")
    for i, (lt, ltx, rt, rtx) in enumerate(w["rows"]):
        y = 28 + i * 62
        s.box(8, y, 296, 54, ltx, title=lt, tone="orange", size=10)
        s.arrow(306, y + 27, 330, y + 27, color="fg", sw=1.5)
        s.box(332, y, 300, 54, rtx, title=rt, tone="blue", size=10)
    s.box(8, 280, 624, 50, w["verdict"], tone="green", size=10.5, pad=16)
    return s.render()


def ex_diagnose(L):
    """Case: two illustrative Mapfre countries with the same 105% combined ratio as waterfalls: fixing the execution takes A below
    100% (trouble) but leaves B above it (failure)."""
    w = W[L]["dg"]
    s = Svg(640, 324, w["desc"])

    def Y(v):
        return 216 - (v - 90) * 9.5

    for x0, key, tone in ((8, "a", "orange"), (336, "b", "red")):
        s.text(x0, 18, w[key + "_t"], size=11.5, bold=True, color=tone, anchor="start")
        s.text(x0, 34, w[key + "_e"], size=10, color="muted", anchor="start")
        level = None
        for k, (lab, v) in enumerate(w[key]):
            bx = x0 + 16 + k * 72
            if k == 0 or k == len(w[key]) - 1:
                top, bot = Y(v), Y(90)
                fill = C["red"] if v > 100 else C["green"]
                s.rect(bx, top, 56, bot - top, fill=fill, stroke=fill, rx=2, opacity=0.85)
                s.text(bx + 28, top - 6, "%d%%" % v, size=11, bold=True, color="red" if v > 100 else "green")
                level = v
            else:
                a, b = level, level + v
                s.rect(bx, Y(a), 56, Y(b) - Y(a), fill=C["green"], stroke=C["green"], rx=2, opacity=0.55)
                s.text(bx + 28, Y(b) + 13, ("%d" % v).replace("-", "−"), size=10.5, bold=True, color="green")
                level = b
            if k < len(w[key]) - 1:
                s.line(bx + 56, Y(level), bx + 72, Y(level), color="muted", sw=1, dash="2 2")
            s.text(bx + 28, 230, lab, size=9.5, color="fg")
        s.line(x0, Y(100), x0 + 296, Y(100), color="fg", sw=1.2, dash="5 3")
        s.line(x0 + 8, Y(90), x0 + 296, Y(90), color="muted", sw=1)
        s.box(x0, 252, 296, 56, w[key + "_v"], tone=tone, size=10, align="start", pad=9)
    s.line(8, 316, 30, 316, color="fg", sw=1.2, dash="5 3")
    s.text(36, 319.5, w["be"], size=9.5, color="fg", anchor="start")
    s.text(632, 319.5, w["ill"], size=9.5, color="muted", anchor="end", italic=True)
    return s.render()


# ------------------------------------------------------------------ 10.2 the 7S
def fig_7s(L):
    """The framework: the 7S hexagon with each S defined, no company."""
    w = W[L]["s7"]
    s = Svg(640, 340, w["desc"])
    pos = _hex(s, w)
    s.circle(320, 184, 40, tone="purple", text=w["names"]["Values"], size=10, bold=True, sw=1.6)
    tones = {k: ("blue" if k in HARD else "purple") for k in HEX}
    tones["Values"] = "purple"
    _callouts(s, pos, w["defs"], w["names"], tones, big={"top": 64, "mid": 72, "bot": 58})
    s.legend(250, 334, [("blue", w["hard"]), ("purple", w["soft"])], size=10)
    return s.render()


def ex_7s(L):
    """Case: each S of Mapfre as an arrow towards its strategy; five point straight at it, systems pull two ways."""
    w = W[L]["s7c"]
    s = Svg(640, 326, w["desc"])
    s.text(8, 16, w["h"], size=10.5, bold=True, color="muted", anchor="start")
    s.box(502, 26, 130, 262, w["tgt"], title=w["tgt_t"], tone="solid_blue", size=10.5, title_size=12)
    for i, (name, kind, ev) in enumerate(w["rows"]):
        y = 26 + i * 45
        cy = y + 19
        watch = i == 1
        s.box(8, y, 100, 38, name, tone="blue" if kind == "hard" else "purple", size=10.5, bold=True, pad=4)
        s.box(114, y, 252, 38, ev, tone="orange" if watch else "white", size=10, align="start", pad=8,
              sw=1.8 if watch else 1.2)
        if watch:
            s.arrow(374, cy, 490, cy, color="orange", sw=2.4, head="both")
            s.text(374, cy - 6, w["two"][0], size=9.5, color="orange", bold=True, anchor="start")
            s.text(490, cy + 14, w["two"][1], size=9.5, color="orange", bold=True, anchor="end")
        else:
            s.arrow(370, cy, 498, cy, color="green", sw=2.4)
    s.legend(8, 312, [("green", w["ok"]), ("orange", w["watch"])], size=10)
    return s.render()


def ex_7s_split(L):
    """Case: S by S, what the group sets and what each country adapts, with a verdict."""
    w = W[L]["sp"]
    s = Svg(640, 320, w["desc"])
    hx = [14, 104, 302, 520]
    for x, t in zip(hx, w["h"]):
        s.text(x, 18, t, size=10.5, anchor="start", bold=True, color="muted")
    for i, (sname, kind, grp, loc, verdict, tone) in enumerate(w["rows"]):
        y = 26 + i * 38
        s.rect(8, y, 624, 34, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        st = C["blue"] if kind == "hard" else C["purple"]
        s.rect(8, y, 6, 34, fill=st, stroke=st, rx=2)
        s.box(14, y, 90, 34, sname, tone="none", size=10.5, bold=True, align="start", pad=6)
        s.box(98, y, 200, 34, grp, tone="none", size=10, align="start", pad=6)
        s.box(296, y, 200, 34, loc, tone="none", size=10, align="start", pad=6)
        s.pill(520, y + 8, verdict, tone=tone, size=9.5, h=18)
    s.text(320, 312, w["foot"], size=10.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 10.3 structure follows strategy
def fig_structure(L):
    """The framework: each growth path and the structure that follows it (Chandler), no company."""
    w = W[L]["st"]
    s = Svg(640, 320, w["desc"])
    s.text(301, 18, w["s_h"], size=11, bold=True, color="orange")
    s.text(516, 18, w["t_h"], size=11, bold=True, color="blue")
    s.box(6, 150, 56, 46, w["simple"], tone="grey", size=11, bold=True)
    s.box(106, 150, 90, 46, w["func"], tone="blue", size=11, bold=True)
    s.arrow(63, 173, 104, 173, color="fg", sw=1.4, label=w["grows"], lsize=10, loff=(0, -7))
    for i, (stg, tit, txt) in enumerate(w["rows"]):
        y = 28 + i * 72
        s.arrow(197, 173, 224, y + 30, color="orange", sw=1.3)
        s.box(226, y, 150, 60, stg, tone="orange", size=11, bold=True)
        s.arrow(377, y + 30, 398, y + 30, color="blue", sw=1.4)
        s.box(400, y, 232, 60, txt, title=tit, tone="blue", size=10, title_size=10.5)
    s.box(6, 232, 190, 84, w["lim"], title=w["lim_t"], tone="white", size=10)
    return s.render()


def fig_intl(L):
    """The framework: the structure each international strategy calls for (axes of 9.2.1), no company."""
    w = W[L]["iq"]
    s = Svg(640, 318, w["desc"])
    X0, Y0, Wd, Hd = 100, 26, 528, 250
    qs = _quads(s, X0, Y0, Wd, Hd, w["q"])

    def node(x, y, wd, t, tone="white"):
        s.box(x, y, wd, 18, t, tone=tone, size=9, rx=4, pad=2)

    def conn(px, py, kids_x, ky):
        mid = (py + ky) / 2
        s.line(px, py, px, mid, color="muted", sw=1)
        s.line(min(kids_x + [px]), mid, max(kids_x + [px]), mid, color="muted", sw=1)
        for kx in kids_x:
            s.line(kx, mid, kx, ky, color="muted", sw=1)

    for k, (qx, qy, qw, qh) in enumerate(qs):
        cx = qx + qw / 2
        if k == 0:
            node(cx - 25, qy + 40, 50, w["hq"], "blue")
            xs = [qx + 24 + j * 75 for j in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for j, x in enumerate(xs):
                node(x, qy + 76, 64, w["prod"] + "ABC"[j])
            s.text(cx, qy + 112, w["serves"], size=9, color="muted")
        elif k == 1:
            node(cx - 25, qy + 40, 50, w["hq"], "blue")
            conn(cx, qy + 58, [qx + 66, qx + 196], qy + 70)
            node(qx + 18, qy + 70, 96, w["lines"])
            node(qx + 148, qy + 70, 96, w["countries"])
            s.line(qx + 66, qy + 88, qx + 66, qy + 100, color="muted", sw=1)
            s.line(qx + 196, qy + 88, qx + 196, qy + 100, color="muted", sw=1)
            s.line(qx + 66, qy + 100, qx + 196, qy + 100, color="muted", sw=1)
            s.line(cx, qy + 100, cx, qy + 104, color="muted", sw=1)
            node(cx - 70, qy + 104, 140, w["two"], "green")
        elif k == 2:
            node(cx - 25, qy + 40, 50, w["hq"], "blue")
            conn(cx, qy + 58, [qx + 70, qx + 190], qy + 70)
            node(qx + 22, qy + 70, 96, w["dom"])
            node(qx + 130, qy + 70, 120, w["idiv"], "orange")
            conn(qx + 190, qy + 88, [qx + 150, qx + 190, qx + 230], qy + 100)
            for j, cc in enumerate(w["cc"]):
                node(qx + 135 + j * 40, qy + 100, 30, cc)
        else:
            node(cx - 32, qy + 40, 64, w["light"], "blue")
            xs = [qx + 24 + j * 75 for j in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for j, x in enumerate(xs):
                node(x, qy + 76, 64, w["country"] + str(j + 1))
            s.text(cx, qy + 112, w["own"], size=9, color="muted")
    s.arrow(84, Y0 + Hd, 84, Y0, color="muted", sw=1.2)
    s.vtext(70, Y0 + Hd / 2, w["ycost"], size=10.5)
    s.arrow(X0, Y0 + Hd + 14, X0 + Wd, Y0 + Hd + 14, color="muted", sw=1.2)
    s.text(X0 + Wd / 2, Y0 + Hd + 30, w["xloc"], size=10.5, bold=True)
    return s.render()


COLS = [[0], [0, 1], [0, 1, 3], [0, 1, 2, 3]]   # layers present after each step, top to bottom
NEW = [0, 1, 3, 2]                               # the layer each step added


def ex_structure_path(L):
    """Case: Mapfre's growth on a timeline; each step adds a layer of structure to the ones before (a staircase of stacks)."""
    w = W[L]["sc"]
    s = Svg(640, 326, w["desc"])
    s.arrow(8, 34, 632, 34, color="muted", sw=1.3)
    for k in range(4):
        x0 = 8 + k * 158
        cx = x0 + 75
        s.circle(cx, 34, 5, fill=C["orange"], stroke=C["orange"])
        s.text(cx, 24, w["when"][k], size=10.5, bold=True, color="orange")
        s.box(x0, 46, 150, 50, w["steps"][k], tone="orange", size=10)
        s.arrow(cx, 97, cx, 110, color="muted", sw=1.3)
        # the layers in reporting order (head office on top); the one this step added is solid
        for j, li in enumerate(COLS[k]):
            y = 112 + j * 38
            s.box(x0, y, 150, 34, w["layers"][li], tone="solid_blue" if li == NEW[k] else "grey", size=9.5, pad=6, bold=li == NEW[k])
    s.legend(8, 276, [("solid_blue", w["new"]), ("grey", w["old"])], size=10)
    s.box(8, 284, 624, 38, w["res"], tone="green", size=10.5, pad=12)
    return s.render()


def ex_structure_quad(L):
    """Case: the two pressures behind Mapfre's international strategy in Latin America as gauges, then the structure that follows."""
    w = W[L]["sq"]
    s = Svg(640, 296, w["desc"])
    for i, (t, val, p, tone, chips) in enumerate(w["g"]):
        y0 = 8 + i * 86
        s.text(44, y0 + 12, t, size=11.5, bold=True, color=tone, anchor="start")
        s.text(596, y0 + 12, val, size=11.5, bold=True, color=tone, anchor="end")
        s.rect(44, y0 + 20, 552, 14, fill="grey", stroke="line", rx=7, sw=1)
        s.rect(44, y0 + 20, 552 * p, 14, fill=C[tone], stroke=C[tone], rx=7, sw=1, opacity=0.8)
        s.line(320, y0 + 17, 320, y0 + 37, color="muted", sw=1, dash="2 2")
        s.circle(44 + 552 * p, y0 + 27, 9, fill=C[tone], stroke="white", sw=2)
        s.text(38, y0 + 31, w["lo"], size=9.5, color="muted", anchor="end")
        s.text(602, y0 + 31, w["hi"], size=9.5, color="muted", anchor="start")
        x = 44
        for c in chips:
            x += s.pill(x, y0 + 44, c, tone=tone, size=10, bold=False) + 8
    s.box(8, 192, 196, 96, w["s"], title=w["s_t"], tone="solid_orange", size=10.5, title_size=12)
    s.arrow(206, 240, 230, 240, color="fg", sw=1.6)
    s.box(232, 192, 400, 96, w["t"], title=w["t_t"], tone="green", size=10.5, title_size=11.5, pad=14)
    return s.render()


# ------------------------------------------------------------------ 10.4 change
def fig_change(L):
    """The framework: Lewin's three phases, three kinds of resistance, five tactics, no company."""
    w = W[L]["ch"]
    s = Svg(640, 332, w["desc"])
    s.text(320, 16, w["trig"], size=10.5, color="muted", italic=True)
    xs = [14, 226, 438]
    for i, (t, d) in enumerate(w["ph"]):
        s.box(xs[i], 28, 188, 78, d, title=t, tone="green" if i == 2 else "blue", size=10.5)
        if i:
            s.arrow(xs[i] - 23, 67, xs[i] - 2, 67, color="blue", sw=1.8)
    for i, (t, d) in enumerate(w["res"]):
        s.box(xs[i], 150, 188, 62, d, title=t, tone="red", size=10)
        s.arrow(xs[i] + 94, 149, xs[i] + 94, 109, color="red", sw=1.6, label=w["push"] if i == 0 else None,
                lsize=10, loff=(6, 4), lanchor="start")
    for k, t in enumerate(w["tac"]):
        x = 14 + k * 123
        s.box(x, 252, 116, 44, t, tone="green", size=10)
        s.line(x + 58, 252, x + 58, 238, color="green", sw=1.4)
    s.line(72, 238, 564, 238, color="green", sw=1.4)
    for i in range(3):
        s.arrow(xs[i] + 94, 238, xs[i] + 94, 215, color="green", sw=1.6)
    s.text(14, 322, w["foot"], size=10.5, color="green", anchor="start", bold=True)
    return s.render()


def ex_change_plan(L):
    """Case: an illustrative two-year plan to integrate an acquired insurer into Mapfre, on Lewin's phases, with the combined ratio."""
    w = W[L]["cp"]
    s = Svg(640, 324, w["desc"])
    X0, cw = 14, 102
    s.box(X0, 6, 100, 24, w["bands"][0], tone="blue", size=9.5, bold=True, pad=2)
    s.box(X0 + 104, 6, 302, 24, w["bands"][1], tone="blue", size=10.5, bold=True)
    s.box(X0 + 410, 6, 202, 24, w["bands"][2], tone="green", size=10.5, bold=True)
    s.line(X0, 56, X0 + 6 * cw, 56, color="muted", sw=1.4)
    for k, c in enumerate(w["cols"]):
        x = X0 + k * cw
        s.line(x, 52, x, 60, color="muted", sw=1.2)
        s.text(x + cw / 2, 46, c, size=10, bold=True, color="muted")
        s.circle(x + cw / 2, 56, 3.5, fill=C["blue"], stroke=C["blue"])
        s.line(x + cw / 2, 60, x + cw / 2, 66, color="muted", sw=1)
        t, d = w["m"][k]
        s.box(x + 3, 66, cw - 6, 112, d, tone="green" if k >= 4 else "white", title=t, size=9.5, title_size=10, align="start", pad=6, valign="top")
    s.line(X0 + 6 * cw, 52, X0 + 6 * cw, 60, color="muted", sw=1.2)
    # the combined ratio path under the calendar
    s.text(X0, 198, w["ct"], size=10.5, anchor="start", bold=True, color="muted")
    vals = [104, 104, 102, 100, 98, 96]

    def Y(v):
        return 308 - (v - 95) * 9
    gy = Y(96)
    s.line(X0, gy, X0 + 6 * cw, gy, color="green", dash=True, sw=1.2)
    s.text(X0 + 6 * cw, gy + 14, w["grp"], size=10, color="green", anchor="end", bold=True)
    pts = [(X0 + k * cw + cw / 2, Y(v)) for k, v in enumerate(vals)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="orange", sw=2)
    for (x, y), v in zip(pts, vals):
        s.circle(x, y, 4, fill=C["orange"], stroke=C["orange"])
        s.text(x, y - 8, "%d%%" % v, size=10, bold=True, color="orange")
    return s.render()


def ex_change_resist(L):
    """Case: each resister to the integration with the tactic and the concrete offer that fits."""
    w = W[L]["cr"]
    s = Svg(640, 322, w["desc"])
    s.text(150, 16, w["hl"], size=10.5, bold=True, color="red")
    s.text(470, 16, w["hr"], size=10.5, bold=True, color="green")
    for i, (who, why, tac, offer) in enumerate(w["rows"]):
        y = 26 + i * 74
        s.box(8, y, 284, 66, why, title=who, tone="red", size=10, pad=16)
        s.arrow(294, y + 33, 318, y + 33, color="fg", sw=1.5)
        s.box(320, y, 312, 66, offer, title=tac, tone="green", size=10, pad=16)
    return s.render()


# ------------------------------------------------------------------ 10.5 leadership and governance
def fig_styles(L):
    """The framework: style follows the strategic direction, sources of power, management vs leadership, the leader's activities."""
    w = W[L]["ls"]
    s = Svg(640, 334, w["desc"])
    s.text(200, 18, w["t"], size=11.5, bold=True)
    for i, (d, st, tr) in enumerate(w["rows"]):
        y = 28 + i * 58
        s.box(8, y, 118, 50, d, tone="orange", size=10.5, bold=True)
        s.arrow(127, y + 25, 148, y + 25, color="fg", sw=1.3)
        s.box(150, y, 242, 50, tr, title=st, tone="blue", size=10)
    s.text(522, 18, w["pw"], size=11.5, bold=True)
    s.text(522, 38, w["post"], size=10.5, color="blue", bold=True)
    for k, t in enumerate(w["pp"]):
        s.box(414 + (k % 2) * 110, 46 + (k // 2) * 32, 104, 26, t, tone="blue", size=10.5)
    s.text(522, 128, w["pers"], size=10.5, color="purple", bold=True)
    for k, t in enumerate(w["pe"]):
        s.box(414 + k * 110, 136, 104, 26, t, tone="purple", size=10.5)
    s.box(414, 176, 214, 82, w["ml"], tone="white", size=10)
    s.text(320, 280, w["act_t"], size=11, bold=True, color="green")
    for k, t in enumerate(w["act"]):
        s.box(8 + k * 157, 288, 150, 40, t, tone="green", size=10)
    return s.render()


def fig_gov(L):
    """The framework: a governance template, roles, reporting lines and decision rights, no company."""
    w = W[L]["gv"]
    s = Svg(640, 300, w["desc"])
    s.box(90, 20, 170, 34, w["own"], tone="grey", size=10.5, bold=True)
    s.arrow(175, 55, 175, 71, color="muted", sw=1.3)
    s.box(90, 72, 170, 34, w["board"], tone="grey", size=10.5, bold=True)
    s.arrow(175, 107, 175, 123, color="muted", sw=1.3)
    s.box(90, 124, 170, 34, w["ceo"], tone="blue", size=10.5, bold=True)
    s.line(175, 158, 175, 172, color="muted")
    s.line(65, 172, 285, 172, color="muted")
    for k in range(3):
        x = 10 + k * 110
        s.line(x + 55, 172, x + 55, 184, color="muted")
        s.box(x, 184, 104, 40, w["unit"], tone="green", size=10)
    s.box(350, 20, 282, 62, w["b"], title=w["b_t"], tone="grey", size=10)
    s.box(350, 92, 282, 62, w["h"], title=w["h_t"], tone="blue", size=10)
    s.box(350, 164, 282, 62, w["u"], title=w["u_t"], tone="green", size=10)
    s.arrow(261, 89, 348, 51, color="muted", dash="3 3", sw=1.2)
    s.arrow(261, 141, 348, 123, color="blue", dash="3 3", sw=1.2)
    s.arrow(320, 204, 348, 196, color="green", dash="3 3", sw=1.2)
    s.box(8, 246, 624, 40, w["foot"], tone="white", size=10.5, bold=True)
    return s.render()


def ex_gov(L):
    """Case: Mapfre's owners and reporting line in one strip each, then a spectrum of decision rights from the group, through the bank
    partner, to each country."""
    w = W[L]["gc"]
    s = Svg(640, 330, w["desc"])
    s.text(8, 15, w["own_t"], size=10.5, bold=True, color="muted", anchor="start")
    s.box(8, 22, 435, 28, w["fm"], tone="purple", size=10, bold=True, rx=5, pad=4)
    s.box(447, 22, 185, 28, w["oth"], tone="grey", size=10, rx=5, pad=4)
    s.text(8, 70, w["line_t"], size=10.5, bold=True, color="muted", anchor="start")
    for k, t in enumerate(w["line"]):
        x = 8 + k * 162
        s.box(x, 77, 138, 36, t, tone="blue", size=9.5, rx=5, pad=8)
        if k:
            s.arrow(x - 22, 95, x - 2, 95, color="blue", sw=1.4)
    s.text(320, 136, w["dec_t"], size=11.5, bold=True)
    s.arrow(8, 146, 632, 146, color="muted", sw=1.4, head="both")
    zones = [(8, 228, "blue", w["g_t"], w["g"]), (246, 148, "orange", w["p_t"], [w["p"]]), (404, 228, "green", w["c_t"], w["c"])]
    for x, wd, tone, t, items in zones:
        s.text(x + wd / 2, 166, t, size=11, bold=True, color=tone)
        if len(items) == 1:
            s.box(x, 174, wd, 84, items[0], tone=tone, size=10, pad=8)
        else:
            for j, it in enumerate(items):
                s.box(x, 174 + j * 33, wd, 28, it, tone=tone, size=10, rx=5, pad=4)
    s.text(320, 322, w["note"], size=9.5, color="muted", italic=True)
    return s.render()


def ex_styles(L):
    """Case: three illustrative Mapfre country businesses placed by market growth and health of results, each labelled with the
    strategic direction, the leader it needs and the power that leader uses."""
    w = W[L]["sl"]
    s = Svg(640, 322, w["desc"])
    X0, X1, Y0, Y1 = 60, 628, 12, 266
    s.line(X0 + (X1 - X0) / 2, Y0, X0 + (X1 - X0) / 2, Y1, color="light", sw=1, dash="4 3")
    s.line(X0, (Y0 + Y1) / 2, X1, (Y0 + Y1) / 2, color="light", sw=1, dash="4 3")
    s.arrow(X0, Y1, X1, Y1, color="muted", sw=1.3)
    s.arrow(X0, Y1, X0, Y0, color="muted", sw=1.3)
    s.text((X0 + X1) / 2, Y1 + 17, w["x"], size=10.5, bold=True)
    s.vtext(44, (Y0 + Y1) / 2, w["y"], size=10.5)
    s.text(X1, Y1 + 17, w["ill"], size=9.5, color="muted", anchor="end", italic=True)
    for t, d, fx, fy, tone, (bx, by) in w["pts"]:
        px, py = X0 + fx * (X1 - X0), Y1 - fy * (Y1 - Y0)
        s.circle(px, py, 11, tone="solid_" + tone, sw=2)
        s.box(bx, by, 232, 74, d, title=t, tone=tone, size=10, title_size=11, align="start", pad=9)
    s.text(320, 312, w["foot"], size=10.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 10.6 control
def fig_control(L):
    """The framework: five responsibility centres, no company."""
    w = W[L]["rc"]
    s = Svg(640, 340, w["desc"])
    _centres(s, w)
    return s.render()


def fig_control_styles(L):
    """The framework: the control loop, four ways to control, two planning styles and the target pitfalls, no company."""
    w = W[L]["cs"]
    s = Svg(640, 334, w["desc"])
    s.text(100, 16, w["loop"], size=11, bold=True)
    nodes = [(104, 40), (164, 78), (104, 116), (44, 78)]
    for (x, y), t in zip(nodes, w["nodes"]):
        s.box(x - 32, y - 11, 64, 22, t, tone="orange" if t == w["nodes"][3] else "blue", size=9.5, rx=11, pad=2, bold=True)
    s.arrow(137, 44, 158, 66, color="muted", sw=1.2)
    s.arrow(158, 90, 137, 112, color="muted", sw=1.2)
    s.arrow(71, 112, 50, 90, color="muted", sw=1.2)
    s.arrow(50, 66, 71, 44, color="muted", sw=1.2)
    s.text(104, 82, w["var"], size=10, color="red", bold=True)
    s.box(8, 140, 188, 26, w["ic"], tone="white", size=9.5, align="start", pad=6)
    s.box(8, 170, 188, 26, w["sc"], tone="white", size=9.5, align="start", pad=6)
    s.text(316, 16, w["ways"], size=11, bold=True)
    for k, (t, d) in enumerate(w["w4"]):
        s.box(212 + (k % 2) * 104, 26 + (k // 2) * 86, 100, 80, d, title=t, tone="purple", size=9.5, title_size=10)
    s.text(532, 16, w["styles"], size=11, bold=True)
    for k, (t, d) in enumerate(w["s2"]):
        s.box(428, 26 + k * 86, 204, 80, d, title=t, tone="blue" if k == 0 else "green", size=9.5, title_size=10)
    s.line(8, 206, 632, 206, color="light", sw=1)
    s.text(320, 224, w["wy"], size=11, bold=True, color="red")
    for k, t in enumerate(w["flow"]):
        x = 8 + k * 214
        s.box(x, 234, 196, 30, t, tone="grey", size=10.5, bold=True)
        if k:
            s.arrow(x - 17, 249, x - 2, 249, color="red", sw=1.5)
    for k, (t, d) in enumerate(w["pit"]):
        s.box(8 + k * 214, 274, 196, 52, d, title=t, tone="red", size=10)
    return s.render()


def ex_centres(L):
    """Case: the units of an illustrative Mapfre country company nested by what each manager controls, each with its centre and measure."""
    w = W[L]["rcc"]
    s = Svg(640, 300, w["desc"])
    s.box(8, 8, 624, 44, w["hq"], title=w["hq_t"], tone="grey", size=10, align="start", pad=10, dash=True)
    s.rect(8, 62, 624, 204, fill="green_s", stroke="green", rx=8, sw=2.2)
    s.text(22, 82, w["co_t"], size=11.5, bold=True, color="green", anchor="start")
    s.text(22, 98, w["co"], size=10, anchor="start")
    s.rect(22, 110, 380, 144, fill="blue_s", stroke="blue", rx=7, sw=1.6)
    s.text(34, 129, w["lob_t"], size=10.5, bold=True, color="blue", anchor="start")
    s.text(34, 145, w["lob"], size=10, anchor="start")
    s.box(36, 160, 352, 80, w["ag"], title=w["ag_t"], tone="orange", size=10, align="start", pad=14)
    s.box(414, 110, 204, 144, w["cl"], title=w["cl_t"], tone="purple", size=10, align="start", pad=10)
    s.text(320, 290, w["note"], size=10.5, bold=True, color="green")
    return s.render()


def ex_bonus(L):
    """Case: a bonus on premium growth against the combined ratio, worked on an illustrative motor book."""
    w = W[L]["bn"]
    s = Svg(640, 330, w["desc"])
    s.text(320, 16, w["top"], size=10, color="muted")
    cols = [(14, w["a_h"], "green", w["a"], w["a_b"], "orange"), (330, w["b_h"], "red", w["b"], w["b_b"], "green")]
    for x, head, tone, steps, bonus, btone in cols:
        cx = x + 148
        s.box(x, 24, 296, 30, head, tone="solid_" + tone, size=11, bold=True)
        s.arrow(cx, 56, cx, 72, color="muted", sw=1.3)
        for k, t in enumerate(steps):
            y = 74 + k * 48
            s.box(x, y, 296, 28, t, tone="white", size=10.5)
            s.arrow(cx, y + 30, cx, y + 46, color="muted", sw=1.3)
        s.box(x, 218, 296, 32, "**" + w["bonus"] + "**: " + bonus, tone=btone, size=10.5)
    s.box(14, 262, 612, 60, w["foot"], tone="red", size=10, align="start", pad=26)
    return s.render()


def ex_fx(L):
    """Case: the same local result, 30% less in euros: judge the country in local currency."""
    w = W[L]["fx"]
    s = Svg(640, 300, w["desc"])
    base = 196
    s.text(160, 18, w["l_t"], size=11, bold=True)
    s.text(480, 18, w["r_t"], size=11, bold=True)
    for k, (lab, v) in enumerate(((w["y1"], 1000), (w["y2"], 1000))):
        x = 74 + k * 112
        h = v * 0.13
        s.rect(x, base - h, 60, h, fill=C["green"], stroke=C["green"], rx=2, opacity=0.85)
        s.text(x + 30, base - h - 6, "1,000" if L == "en" else "1.000", size=10.5, bold=True)
        s.text(x + 30, base + 14, lab, size=10, color="muted")
    s.text(160, 46, w["l_n"], size=10, color="green", bold=True)
    for k, (lab, v) in enumerate(((w["y1"], 100), (w["y2"], 70))):
        x = 394 + k * 112
        h = v * 1.3
        col = C["blue"] if k == 0 else C["red"]
        s.rect(x, base - h, 60, h, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(x + 30, base - h - 6, ("€%dm" if L == "en" else "%d M€") % v, size=10.5, bold=True)
        s.text(x + 30, base + 14, lab, size=10, color="muted")
    s.text(560, 46, w["r_n"], size=10, color="red", bold=True, anchor="end")
    s.line(40, base, 300, base, color="muted")
    s.line(360, base, 620, base, color="muted")
    s.arrow(306, 120, 354, 120, color="fg", sw=1.5, label=w["div"], lsize=9.5, loff=(0, -8))
    s.box(8, 230, 308, 62, w["c"], title=w["c_t"], tone="green", size=10)
    s.box(324, 230, 308, 62, w["g"], title=w["g_t"], tone="blue", size=10)
    return s.render()


# ------------------------------------------------------------------ 10.7 Balanced Scorecard
def fig_bsc(L):
    """The framework: four perspectives with their questions and indicators, cause and effect, the four columns, no company."""
    w = W[L]["bsc"]
    s = Svg(640, 336, w["desc"])
    BY = [10, 84, 158, 232]
    for (t, tone, q, ind), y in zip(w["bands"], BY):
        s.box(8, y, 104, 66, t, tone=tone, size=10.5, bold=True)
        s.box(120, y, 318, 66, ind, title=q, tone="white", size=10, title_size=10.5)
    s.arrow(452, 296, 452, 12, color="fg", sw=1.8)
    s.vtext(464, 154, w["ce"], size=10, color="muted")
    s.text(552, 18, w["each"], size=11, bold=True)
    for k, (t, d) in enumerate(w["cols"]):
        s.box(476, 26 + k * 50, 156, 44, d, title=t, tone="grey", size=10)
    s.box(476, 232, 156, 66, w["lead"], tone="white", size=10)
    s.text(320, 324, w["foot"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_bsc_map(L):
    """Case: an illustrative strategy map for a Mapfre country company."""
    w = W[L]["bm"]
    o = w["o"]
    s = Svg(640, 340, w["desc"])
    s.text(320, 14, w["t"], size=11.5, bold=True)
    tones = ["green", "orange", "blue", "purple"]
    BY = [22, 102, 182, 262]
    for k, (t, y) in enumerate(zip(w["bands"], BY)):
        s.rect(8, y, 624, 74, fill=tones[k] + "_s", stroke="none", rx=6, opacity=0.55)
        s.text(16, y + 13, t, size=10, bold=True, color=tones[k], anchor="start")
    SX = [14, 236, 458]
    Wd, H = 168, 50

    def obj(slot, band, key, wd=Wd):
        x, y = SX[slot], BY[band] + 19
        t, kpi = o[key]
        s.box(x, y, wd, H, kpi, title=t, tone=tones[band], size=10, title_size=10.5)

    obj(0, 0, "f0", wd=Wd + 222)
    obj(2, 0, "f2")
    obj(1, 1, "c1")
    obj(2, 1, "c2")
    obj(0, 2, "p0")
    obj(1, 2, "p1")
    obj(2, 2, "p2")
    obj(0, 3, "l0")
    obj(1, 3, "l1")
    obj(2, 3, "l2")

    def up(x, b1, b2):
        s.arrow(x, BY[b1] + 19, x, BY[b2] + 19 + H + 1, color="fg", sw=1.4)

    # slot 0 arrows run right of centre so they clear the lane labels
    up(SX[0] + 148, 3, 2)
    for sl in (1, 2):
        up(SX[sl] + Wd / 2, 3, 2)
    up(SX[0] + 148, 2, 0)
    up(SX[1] + Wd / 2, 2, 1)
    up(SX[2] + Wd / 2, 2, 1)
    up(SX[1] + Wd / 2, 1, 0)
    s.arrow(SX[2] - 1, BY[1] + 44, SX[1] + Wd + 1, BY[1] + 44, color="fg", sw=1.4)
    s.arrow(SX[0] + Wd + 223, BY[0] + 44, SX[2] - 1, BY[0] + 44, color="fg", sw=1.4)
    return s.render()


def ex_bsc_base(L):
    """Case: the baseline and the gap of each indicator of the illustrative scorecard."""
    w = W[L]["bb"]
    s = Svg(640, 334, w["desc"])
    hx = [22, 222, 468, 520]
    s.text(hx[0], 18, w["h"][0], size=10.5, anchor="start", bold=True, color="muted")
    s.text(hx[1], 18, w["h"][1], size=10.5, anchor="start", bold=True, color="muted")
    s.text(hx[2], 18, w["h"][2], size=10.5, bold=True, color="muted")
    s.text(hx[3], 18, w["h"][3], size=10.5, anchor="start", bold=True, color="muted")
    for i, (tag, ind, base, tgt, chg) in enumerate(w["rows"]):
        y = 26 + i * 32
        s.rect(10, y, 620, 28, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        st = TONES[tag][1]
        s.rect(10, y, 6, 28, fill=st, stroke=st, rx=2)
        s.text(hx[0], y + 14, ind, size=10.5, anchor="start", valign="middle", bold=True)
        s.text(hx[1], y + 14, base, size=10.5, anchor="start", valign="middle")
        s.text(hx[2], y + 14, tgt, size=10.5, valign="middle", bold=True, color="green")
        s.text(hx[3], y + 14, chg, size=10.5, anchor="start", valign="middle")
    s.legend(14, 297, w["leg"], size=10)
    s.text(14, 316, w["foot"], size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


# ====================================================================== tool slides (Herramientas): 7S and Balanced Scorecard
# Unified tool style: margins 20/16, headings 12 bold in the block's tone, body 10.5, secondary 10 muted, boxes rx 7 with a 1.2
# stroke, muted arrows; no title, subtitle or reading line inside the svg (the slide and its how-to carry them).
import math
from svg import wrap as _wrap

W["en"].update(
    tl_7s=("7S model", "Checks whether the seven pieces of the organisation fit each other and the strategy, around the shared "
                       "values."),
    tl_bsc=("Balanced Scorecard", "Links objectives in four perspectives by cause and effect, from learning and growth up to the "
                                  "financial result, each with its indicator and target."),
    t7=dict(names=["Strategy", "Structure", "Systems", "Style", "Staff", "Skills"], centre="Shared values",
            hard="Hard S", soft="Soft S", weak="weakest link",
            desc="Description: the 7S model as a hexagon around the shared values, every piece linked to every other. Left, the "
                 "three hard S: strategy, structure and systems. Right, the three soft S: style, staff and skills. The link from "
                 "strategy to style is drawn red and dashed, crossed out: the weakest link."),
    tb=dict(layers=["Financial", "Customers", "Internal processes", "Learning and growth"],
            objs=["more revenue per customer", "customers who buy again", "orders delivered in 24 h",
                  "staff trained on the new system"],
            lead="leading indicators",
            card=[("indicator", "% of orders in 24 h"), ("current value", "62 %"),
                  ("target with a date", "90 % by Dec 2027"), ("action", "a regional warehouse")],
            desc="Description: the four perspectives stacked, learning and growth at the base, then internal processes, customers "
                 "and financial at the top. One objective in each, linked upwards by cause and effect: staff trained on the new system, "
                 "orders delivered in 24 h, customers who buy again, more revenue per customer. A bracket marks the lower three as "
                 "leading indicators. The internal-process objective opens into its indicator, current value, target with a date and "
                 "action."),
)
W["es"].update(
    tl_7s=("Modelo de las 7S", "Comprueba si las siete piezas de la organización encajan entre sí y con la estrategia, alrededor de "
                               "los valores compartidos."),
    tl_bsc=("Cuadro de mando integral", "Une objetivos de cuatro perspectivas por causa y efecto, del aprendizaje y crecimiento al "
                                  "resultado financiero, cada uno con su indicador y su meta."),
    t7=dict(names=["Estrategia", "Estructura", "Sistemas", "Estilo", "Personal", "Habilidades"], centre="Valores compartidos",
            hard="S duras", soft="S blandas", weak="eslabón más débil",
            desc="Descripción: el modelo de las 7S como un hexágono alrededor de los valores compartidos, con cada pieza unida a "
                 "todas las demás. A la izquierda, las tres S duras: estrategia, estructura y sistemas. A la derecha, las tres S "
                 "blandas: estilo, personal y habilidades. El vínculo de la estrategia con el estilo va en rojo, discontinuo y "
                 "tachado: el eslabón más débil."),
    tb=dict(layers=["Financiera", "Clientes", "Procesos internos", "Aprendizaje y crecimiento"],
            objs=["más ingresos por cliente", "clientes que repiten", "pedidos entregados en 24 h",
                  "plantilla formada en el sistema nuevo"],
            lead="indicadores adelantados",
            card=[("indicador", "% de pedidos en 24 h"), ("valor actual", "62 %"),
                  ("meta con fecha", "90 % en dic. 2027"), ("acción", "un almacén regional")],
            desc="Descripción: las cuatro perspectivas apiladas, aprendizaje y crecimiento en la base, luego procesos internos, "
                 "clientes y financiera arriba. Un objetivo en cada una, unidos hacia arriba por causa y efecto: plantilla formada en "
                 "el sistema nuevo, pedidos entregados en 24 h, clientes que repiten, más ingresos por cliente. Una llave marca las tres "
                 "de abajo como indicadores adelantados. El objetivo de procesos internos se abre en su indicador, valor actual, meta "
                 "con fecha y acción."),
)


def _para(s, x, y, text, width, size=10.5, color="fg", anchor="start", bold=False, lh=1.25):
    """Wrapped text from baseline y (wrap a little narrow: the browser font runs wider than the estimate). Returns the next baseline."""
    lines = _wrap(text, width * 0.92, size, bold)
    s.text(x, y, "\n".join(lines), size=size, color=color, anchor=anchor, bold=bold, lh=lh)
    return y + len(lines) * size * lh


def _rim(cx, cy, r, tx, ty, gap=4):
    """Point on a circle's rim towards (tx, ty), pushed `gap` px outside."""
    dx, dy = tx - cx, ty - cy
    d = math.hypot(dx, dy) or 1
    return cx + dx / d * (r + gap), cy + dy / d * (r + gap)


def tool_7s(L):
    """Tool slide: the seven S as a hexagon around the shared values, every piece linked to every other; hard S left, soft S right,
    and one link crossed out as the weakest link."""
    w = W[L]["t7"]
    s = Svg(640, 302, w["desc"])
    cx, cy, r, R = 320, 151, 40, 50
    pts = [(cx - 90, cy - 95), (cx - 180, cy), (cx - 90, cy + 95), (cx + 90, cy - 95), (cx + 180, cy), (cx + 90, cy + 95)]
    weak = (0, 3)
    for i in range(6):
        for j in range(i + 1, 6):
            if (i, j) == weak:
                continue
            (x1, y1), (x2, y2) = pts[i], pts[j]
            s.line(*_rim(x1, y1, r, x2, y2, 0), *_rim(x2, y2, r, x1, y1, 0), color="line", sw=1.2)
    for x, y in pts:
        s.line(*_rim(x, y, r, cx, cy, 0), *_rim(cx, cy, R, x, y, 0), color="line", sw=1.2)
    (x1, y1), (x2, y2) = pts[weak[0]], pts[weak[1]]
    a, b = _rim(x1, y1, r, x2, y2), _rim(x2, y2, r, x1, y1)
    s.line(*a, *b, color="red", sw=1.6, dash="5 4")
    s.line(cx - 5, y1 - 5, cx + 5, y1 + 5, color="red", sw=1.8)
    s.line(cx + 5, y1 - 5, cx - 5, y1 + 5, color="red", sw=1.8)
    s.text(cx, y1 - 12, w["weak"], size=10.5, color="red", bold=True)
    for k, ((x, y), t) in enumerate(zip(pts, w["names"])):
        tone = "blue" if k < 3 else "purple"
        s.circle(x, y, r, tone=tone, sw=1.2)
        s.text(x, y, t, size=10.5, bold=True, color=tone, valign="middle")
    s.circle(cx, cy, R, tone="purple", fill=C["purple"], stroke=C["purple"], sw=1.2)
    n = len(_wrap(w["centre"], (2 * R - 10) * 0.92, 10.5, True))
    _para(s, cx, cy + 4 - (n - 1) * 6.3, w["centre"], 2 * R - 10, size=10.5, color="#ffffff", anchor="middle", bold=True, lh=1.2)
    s.text(20, cy + 4, w["hard"], size=12, bold=True, color="blue", anchor="start")
    s.text(620, cy + 4, w["soft"], size=12, bold=True, color="purple", anchor="end")
    return s.render()


def tool_bsc(L):
    """Tool slide: the four perspectives stacked, one objective each linked upwards by cause and effect, the lower three marked as
    leading indicators, and one objective opened into indicator, current value, target with a date and action."""
    w = W[L]["tb"]
    s = Svg(640, 266, w["desc"])
    LX, LW, LH, G, T = 44, 368, 50, 12, 16
    OX, OW, OH = 228, 172, 34
    ys = [T + i * (LH + G) for i in range(4)]
    for i, (y, name, obj) in enumerate(zip(ys, w["layers"], w["objs"])):
        s.rect(LX, y, LW, LH, fill="grey", stroke="line", rx=7, sw=1.2)
        _para(s, LX + 12, y + LH / 2 + 4 - (6.5 if len(_wrap(name, 160 * 0.92, 12, True)) > 1 else 0), name, 160, size=12,
              bold=True, lh=1.1)
        oy = y + (LH - OH) / 2
        if i == 0:
            s.rect(OX, oy, OW, OH, fill="blue", stroke="blue", rx=7, sw=1.2)
        else:
            s.rect(OX, oy, OW, OH, fill="blue_s", stroke="blue", rx=7, sw=1.2)
        n = len(_wrap(obj, (OW - 12) * 0.92, 10.5))
        _para(s, OX + OW / 2, oy + OH / 2 + 4 - (n - 1) * 6.3, obj, OW - 12, color="#ffffff" if i == 0 else "fg",
              anchor="middle", lh=1.2, bold=i == 0)
        if i:
            s.arrow(OX + OW / 2, oy - 4, OX + OW / 2, ys[i - 1] + (LH + OH) / 2 + 4, color="muted", sw=1.4)
    # leading indicators: the lower three
    by0, by1 = ys[1] + 4, ys[3] + LH - 4
    s.path("M%s,%s H%s V%s H%s" % (LX - 6, by0, LX - 14, by1, LX - 6), color="muted", sw=1.2)
    s.vtext(LX - 20, (by0 + by1) / 2, w["lead"], size=10, color="muted", bold=False)
    # one objective opened: indicator, current value, target with a date, action
    i = 2
    oy = ys[i] + (LH - OH) / 2
    CX, CW = 436, 184
    rh = 46
    cy0 = ys[i] + LH / 2 - 2 * rh
    s.rect(CX, cy0, CW, 4 * rh, fill="blue_s", stroke="blue", rx=7, sw=1.2)
    for k, (lab, val) in enumerate(w["card"]):
        y = cy0 + k * rh
        if k:
            s.line(CX + 10, y, CX + CW - 10, y, color="line", sw=1)
        s.text(CX + 12, y + 17, lab, size=10, color="muted", anchor="start")
        _para(s, CX + 12, y + 33, val, CW - 24, lh=1.15)
    s.line(OX + OW + 4, oy + OH / 2, CX - 4, oy + OH / 2, color="muted", sw=1.2, dash="4 3")
    return s.render()
