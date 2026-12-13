"""Unit 3: the environment: PESTEL, five forces and the Diamond (module 2, McDonald's)."""
import math
from svg import Svg, C, text_width
import bilingual.u03 as B

N = 3
TITLE = "The environment: PESTEL, five forces and the Diamond"
SHORT = "External environment"

INTRO = [
    "Unit 3 reads the environment the company cannot control: PESTEL and the strategic profile, Porter's Diamond, the five forces, strategic groups and market size.",
    'In the exam it answers: which external factors matter, is the industry attractive, how is the company placed against rivals. Rate each factor, back it with a case number and end with the implication.',
    "Its output is the opportunities and threats of the SWOT. The case is McDonald's.",
]

KEYWORDS = [
    ("General environment", "macro factors that touch every firm and that no firm controls: PESTEL."),
    ("Specific environment", "the industry: rivals, customers, suppliers, potential entrants and substitutes."),
    ("Strategic profile", "each key PESTEL variable scored from very negative to very positive; the dots draw the profile."),
    ("Five forces", "entrants, suppliers, buyers, substitutes and rivalry: together they set how much profit an industry can earn."),
    ("Entry barriers", "what makes entry costly: scale, capital, brand, switching costs, access to channels, regulation."),
    ("Porter's Diamond", "four determinants that explain why a country or region is competitive in an industry."),
    ("Cluster", "firms and institutions in one activity and one place that make each other more productive and innovative."),
    ("Strategic group", "firms in an industry with similar strategies, separated from other groups by mobility barriers."),
]

SM_BIG = dict(
    title="External analysis in a case answer: five moves",
    sm=[
        "<b>Draw the perimeter</b>: industry, segment and geography (burger fast food in Spain, not “food”).",
        "<b>PESTEL</b>: the 5–6 factors that move this company's results, each with sign (O or T), strength and evidence.",
        "<b>Five forces</b>: each force rated with its driver and trend; conclude on the industry's attractiveness.",
        "<b>Size and growth</b>: a top-down number checked bottom-up; then TAM, SAM, SOM.",
        "<b>So what</b>: key success factors and what the company must do; these are the O and T of the SWOT.",
    ],
    rule="Every factor needs evidence, a sign and a so-what.",
)


def _ellipse(s, cx, cy, rx, ry, fill, stroke, sw=1.5, dash=None):
    s.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        cx, cy, rx, ry, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))


# ------------------------------------------------------------------ 3.1
def mini_environments():
    s = Svg(200, 110, "Three nested rings: the firm, the specific environment read with the five forces and the general environment read with PESTEL.")
    s.circle(62, 55, 50, tone="blue")
    s.circle(62, 55, 31, tone="orange")
    s.circle(62, 55, 13, tone="solid_dark")
    s.text(62, 59, "firm", size=9, color="#ffffff", bold=True)
    s.line(104, 28, 132, 22, color="blue")
    s.text(135, 20, "general", size=9.5, color="blue", bold=True, anchor="start")
    s.text(135, 32, "PESTEL", size=9.5, color="blue", anchor="start")
    s.line(88, 70, 132, 78, color="orange")
    s.text(135, 76, "specific", size=9.5, color="orange", bold=True, anchor="start")
    s.text(135, 88, "five forces", size=9.5, color="orange", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 3.2
def mini_pestel():
    s = Svg(200, 110, "Six letter tiles P, E, S, T, E, L, each with an arrow up for an opportunity or down for a threat.")
    marks = [("P", -1), ("E", 1), ("S", -1), ("T", 1), ("E", -1), ("L", 0)]
    for i, (l, d) in enumerate(marks):
        x = 8 + i * 32
        s.box(x, 18, 26, 30, l, tone="solid_blue", size=12, bold=True, rx=5, pad=2)
        if d > 0:
            s.arrow(x + 13, 82, x + 13, 58, color="green", sw=2)
        elif d < 0:
            s.arrow(x + 13, 58, x + 13, 82, color="red", sw=2)
        else:
            s.line(x + 5, 70, x + 21, 70, color="muted", sw=2)
    s.text(100, 104, "↑ opportunity   ↓ threat", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 3.3
def mini_five_forces():
    s = Svg(200, 110, "Radar chart of the five force scores: entrants 3, buyers 3, substitutes 4, rivalry 4, suppliers 2.")
    cx, cy, R = 100, 58, 38
    axes = [("Entrants", 3, -90), ("Buyers", 3, -18), ("Substit.", 4, 54), ("Rivalry", 4, 126), ("Suppliers", 2, 198)]
    for lvl in (1, 2, 3, 4, 5):
        pts = [(cx + R * lvl / 5 * math.cos(math.radians(a)), cy + R * lvl / 5 * math.sin(math.radians(a))) for _, _, a in axes]
        s.polygon(pts, fill="white", stroke=C["light"], sw=1)
    for name, v, a in axes:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line(cx, cy, cx + R * ca, cy + R * sa, color="light", sw=1)
        lx, ly = cx + (R + 8) * ca, cy + (R + 8) * sa
        anchor = "middle" if abs(ca) < 0.3 else ("start" if ca > 0 else "end")
        s.text(lx, ly + (3 if abs(sa) < 0.9 else (-1 if sa < 0 else 8)), "%s %d" % (name, v), size=9, anchor=anchor, bold=True)
    pts = [(cx + R * v / 5 * math.cos(math.radians(a)), cy + R * v / 5 * math.sin(math.radians(a))) for _, v, a in axes]
    s.polygon(pts, fill=C["red_s"], stroke=C["red"], sw=1.6, opacity=0.8)
    return s.render()


# ------------------------------------------------------------------ 3.4
def mini_diamond():
    s = Svg(200, 110, "A rhombus with four corners labelled factors, demand, related industries and rivalry.")
    top, right, bot, left = (100, 22), (152, 57), (100, 92), (48, 57)
    s.polygon([top, right, bot, left], fill=C["blue_s"], stroke=C["blue"], sw=1.6)
    for x, y in (top, right, bot, left):
        s.circle(x, y, 5, tone="solid_blue")
    s.text(100, 13, "rivalry", size=9.5, bold=True)
    s.text(100, 106, "related industries", size=9.5, bold=True)
    s.text(39, 61, "factors", size=9.5, bold=True, anchor="end")
    s.text(161, 61, "demand", size=9.5, bold=True, anchor="start")
    s.text(100, 61, "place", size=9.5, color="blue", italic=True)
    return s.render()


# ------------------------------------------------------------------ 3.5
def mini_groups():
    s = Svg(200, 110, "Two groups of firms separated by a wall; an arrow from one group stops at the wall: a mobility barrier.")
    _ellipse(s, 46, 56, 38, 30, C["blue_s"], C["blue"])
    _ellipse(s, 156, 56, 38, 30, C["orange_s"], C["orange"])
    for x, y in ((34, 48), (54, 44), (44, 68), (60, 62)):
        s.circle(x, y, 4, tone="solid_blue")
    for x, y in ((146, 50), (166, 46), (158, 68)):
        s.circle(x, y, 4, tone="solid_orange")
    for i in range(5):
        s.rect(96, 18 + i * 15, 10, 13, fill=C["muted"], stroke=C["muted"], rx=1)
    s.arrow(68, 56, 92, 56, color="red", sw=1.6)
    s.text(100, 104, "mobility barrier", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 3.6
def mini_sizing():
    s = Svg(200, 110, "Two arrows meet at one number: top-down 60 from above and bottom-up 63 from below give about 60 million.")
    s.arrow(70, 6, 70, 38, color="blue", sw=2)
    s.text(80, 22, "top-down €60m", size=9.5, color="blue", bold=True, anchor="start")
    s.box(24, 40, 92, 28, "≈ €60m", tone="solid_green", size=11, bold=True, rx=6, pad=2)
    s.arrow(70, 104, 70, 70, color="orange", sw=2)
    s.text(80, 92, "bottom-up €63m", size=9.5, color="orange", bold=True, anchor="start")
    s.text(124, 58, "5% gap ✓", size=9.5, color="green", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="General and specific environment",
        lead="The environment has two layers: macro forces that touch every firm and the industry where the firm fights. Reading both is the job of an environment-aware company.",
        mini=mini_environments(),
        gl="General = PESTEL trends nobody controls; specific = the industry and its five forces; scan, monitor and watch rivals.",
        steps=[dict(
            id="u3-environments",
            title="Two layers of environment, and how a company keeps watch",
            kp="The <b>general environment</b> is the socio-economic system around every firm: political, economic, "
               "socio-cultural, technological, ecological and legal forces that no firm controls and few can predict. The <b>specific "
               "environment</b> is the industry where the firm fights: rivals, customers, suppliers, potential "
               "entrants and substitutes. An environment-aware company watches both through <b>scanning</b>, "
               "<b>monitoring</b> and <b>competitive intelligence</b>, and turns what it sees "
               "into forecasts and scenarios.",
            fig=B.fig_env_frame("en"),
            ft="The framework: two layers around the firm and three ways to watch",
            side=["Read from the centre out: the firm and its rivals, the industry (five forces), then the macro layer (PESTEL). "
                  "Right: the three inputs that end in forecasts."],
            cap="The two layers of the environment, each with its tool, and the three ways a company watches them, drawn without a company: the "
                "case below fills them in.",
            pts=[
                ("General environment", "The outer layer holds the macro forces that touch every firm in a country or region at once: politics and "
                 "regulation, the economic cycle, demography and values, technology, climate and resources, and the law. No firm can change them, so "
                 "the question is never whether a trend is good or bad in general but how it moves the demand and the costs of this industry. The "
                 "course reads this layer with PESTEL and the strategic profile, and with Porter's Diamond when the question is why a "
                 "place is competitive. A trend belongs here only if it would hit every rival in the same way."),
                ("Specific environment", "The inner layer is the industry: the firms selling the same thing to the same customers, and the "
                 "suppliers, buyers, potential entrants and substitutes they deal with. Here the firm has some leverage, since it can bargain, "
                 "differentiate or raise barriers, and the forces press differently on each rival. The five forces measure how much profit "
                 "this layer leaves, strategic groups show who the closest rivals are, and market sizing gives its size and growth."),
                ("Drawing the boundary", "Before any analysis, fix the industry, the segment and the geography, because the boundary decides what "
                 "falls in each layer. Define the industry too broadly (“food”) and every trend looks relevant; too narrowly (“burgers sold at "
                 "drive-throughs”) and real substitutes look like outsiders. A useful test: a rival sells the same product to the same customers, a "
                 "substitute does the same job from another industry, and a trend of the general environment hits both. Beyond the two layers lies "
                 "the non-relevant environment, which the analysis can leave out."),
                ("Scanning and monitoring", "Scanning watches broadly to catch weak signals before they show in the numbers; monitoring then follows "
                 "the trends already spotted. The course separates <b>hard trends</b>, measurable facts that are already happening (an ageing "
                 "population, a law already passed), from <b>soft trends</b>, probable events that may not happen (a tax under debate, a technology "
                 "still in tests). Hard trends get a forecast with a number; soft trends get a scenario and a prepared response. Either way a trend "
                 "counts only when the chain reaches the company: trend, effect on the industry, effect on the firm, evidence."),
                ("Competitive intelligence", "Competitive intelligence collects and interprets information about rivals to anticipate their moves "
                 "and cut the time it takes to respond. It works with public sources only: annual reports, job ads, prices, permits, patents, social "
                 "media. Its output joins the forecasts and scenarios as the opportunities and threats of the SWOT, and Porter's competitor analysis "
                 "reads the closest rival in depth."),
            ],
            how=["In an exam, answer any question about “the environment” or “external factors” in these two layers and name the tool for each. "
                 "Draw the boundary in the first line, place each fact in its layer and write every trend as a chain that ends in the company's own "
                 "numbers."],
            case=dict(name="McDonald's in the US, 2015", ctx=[
                "McDonald's, the world's largest restaurant chain, went through its worst stretch in decades between 2012 and 2015: sales fell, net "
                "income dropped by about 15% in 2014 and like-for-like sales fell that year for the first time since 2002. The causes came from both "
                "layers. In the general environment, a strong dollar shrank the value of the roughly 70% of revenue earned abroad, a drought pushed "
                "beef prices up, and diners, millennials above all, wanted fresh food they could trust. In the industry, fast-casual chains such as "
                "Chipotle and Panera and premium burgers such as Shake Shack took the customers willing to pay a little more, while Burger King and "
                "Wendy's fought for the rest. In 2015 a new chief executive had to decide which of these changes to answer first."]),
            figs=[
                dict(case=True, t="Two layers: McDonald's 2014 slump came from both", fig=B.ex_env_layers("en"),
                     cap="McDonald's 2014 results with the pressures behind them, sorted by layer; every fact comes from the case.",
                     side=["Would it hit every US restaurant alike? Then it is general, and McDonald's can only adapt. A named rival, substitute or "
                           "buyer is the industry: there it can act."]),
                dict(case=True, t="General environment: trading up is a hard trend, a $15 wage a soft one", fig=B.ex_env_chain("en"),
                     cap="Two impact chains from the case, read left to right from the general environment to McDonald's.",
                     side=["The hard trend has a number at every step, so it is scored in the profile; the wage dispute may or may not come, so it "
                           "gets a scenario and a response ready."]),
            ],
            trap="Do not put rivals or customers in the PESTEL: they are the specific environment (five forces). And not every trend matters: keep "
                 "the five or six that change this company's results, each with evidence.",
            sm=["<b>General</b> environment: macro trends no firm controls (PESTEL, Diamond); <b>specific</b>: the industry, its five forces and "
                "strategic groups.",
                "Draw the boundary first, then write each trend as trend → industry → company → evidence: hard trends get a forecast, soft trends "
                "a scenario."],
            rule="Draw the boundary first: which industry, which segment, which geography.",
        )],
    ),
    dict(
        title="PESTEL and the strategic profile of the environment",
        lead="PESTEL lists the macro factors; the strategic profile scores each one from very negative to very positive, so the list becomes a diagnosis.",
        mini=mini_pestel(),
        gl="Score each PESTEL factor from very negative to very positive and join the dots: the profile shows threats and opportunities.",
        steps=[dict(
            id="u3-pestel",
            title="Scoring the environment: PESTEL and the strategic profile",
            kp="<b>PESTEL</b> reviews six dimensions of the general environment: political, economic, socio-cultural, technological, ecological and "
               "legal. The course turns the list into the <b>strategic profile of the environment</b>: fix the "
               "scope, choose the key variables in each dimension and score each one for the company on five levels, from very negative (MN) "
               "through indifferent (I) to very positive (MP). Joining the scores draws the profile, and its extremes are the opportunities and "
               "threats that matter.",
            fig=B.fig_pestel_frame("en"),
            ft="The framework: six dimensions scored on five levels",
            side=["Each row is a key variable scored from −2 to +2 for one firm; joining the dots draws the profile. The four steps below turn a list "
                  "of trends into a diagnosis."],
            cap="The strategic profile as a template with a sample shape; the variables and the scores come from the case.",
            pts=[
                ("Six dimensions", "Political covers regulation, stability and trade policy; economic, growth, inflation, interest and exchange "
                 "rates; socio-cultural, demography, habits and values; technological, new technologies and automation; ecological, climate, "
                 "resources and emissions; legal, labour, consumer and competition law. The course also names demographic and global factors, which "
                 "fit under socio-cultural and economic. The six letters are a checklist so that nothing is missed, not a table to fill: a dimension "
                 "with nothing relevant gets nothing."),
                ("Scope and key variables", "Fix the geography and the time horizon first, because the same trend can help in one market and hurt in "
                 "another. Then choose one or two variables per dimension that move this industry's revenue or costs. “Inflation” is generic; "
                 "“inflation pushing households toward cheaper meals” is a key variable for a restaurant chain. Five to eight variables are enough."),
                ("Scoring from MN to MP", "Each variable is scored for the company in the case: very negative (MN, −2), negative (N, −1), "
                 "indifferent (I, 0), positive (P, +1) or very positive (MP, +2). The score joins direction and strength: a −2 threatens the business "
                 "model, a −1 raises a cost or trims demand. Each score needs a fact as evidence, otherwise it is an opinion. The same trend can earn "
                 "opposite scores for two rivals, which is why the profile is built for one firm."),
                ("Reading the profile", "The sum gives a rough verdict on how friendly the environment is, but the shape matters more: a net close "
                 "to zero can hide a strong threat and a strong opportunity that cancel out. Report the total of the opportunities and the total of "
                 "the threats as well as the net, then name the extremes. The strategy should ride the strongest opportunity and neutralise the "
                 "strongest threat."),
                ("From profile to SWOT", "The scored variables become the opportunities (positive scores) and threats (negative scores) of the SWOT "
                 ", ranked by score. Strengths and weaknesses come from inside the firm, and crossing an extreme threat or "
                 "opportunity with them gives the first strategic options."),
            ],
            how=["In an exam, write each factor as trend → effect on the company → score, with a fact from the case, then rank them and say which "
                 "two the strategy must answer. Score for the company in the case, never for the industry in general."],
            case=dict(name="McDonald's in the US, 2015", ctx=[
                "By 2015 Americans were eating out more than ever: in April of that year their spending in restaurants passed their spending in "
                "grocery stores for the first time. But the growth was not going where McDonald's was strong. Concern about obesity and a demand for "
                "fresh, transparent food pushed young diners toward chains such as Chipotle and Panera, and a health law obliged large chains to show "
                "calories on their menus. A drought had cut the US cattle herd to its lowest level since 1951 and sent beef prices up. Abroad, where "
                "McDonald's earned about 70% of its revenue, a strong dollar shrank results and Russia closed some of its restaurants amid the "
                "dispute over sanctions. On the other side, smartphones opened a new channel: ordering apps, mobile payment and ordering tablets in "
                "the restaurant. The scores below are an analyst's judgement built on these facts."]),
            figs=[
                dict(case=True, t="Scoring: five of McDonald's eight 2015 facts sit below zero", fig=B.ex_pestel_profile("en"),
                     cap="McDonald's US environment in 2015: eight case facts placed on the five levels, from very positive (MP) to very negative "
                         "(MN).",
                     side=["The threat side is crowded: five facts below zero against two above. The extremes, digital at +2 and health at −2, set "
                           "the agenda."]),
                dict(case=True, t="Reading the profile: a net −3 made of +3 opportunities and −6 threats", fig=B.ex_pestel_sum("en"),
                     cap="The eight scores grouped by dimension, with the totals of opportunities and threats.",
                     side=["Quote both totals, not only the net: the profile is hostile, but one strong opportunity (+2, digital) gives McDonald's "
                           "something to ride."]),
                dict(case=True, t="Score for the firm: the same trends give McDonald's −2 and Chipotle +4", fig=B.ex_pestel_whom("en"),
                     cap="Three trends from the case scored for McDonald's and for Chipotle on the same scale.",
                     side=["The trend toward fresh food is McDonald's worst threat and Chipotle's best opportunity. A factor is only an opportunity "
                           "or a threat for a given company."]),
            ],
            trap="A factor is not a threat or an opportunity in itself: it depends on the company. Always say for whom and why, and do not score "
                 "without a fact behind the score.",
            sm=["Fix the scope, choose one or two key variables per dimension and score each from MN (−2) to MP (+2) for the company, with "
                "evidence.",
                "Read the shape, not only the sum: McDonald's 2015 nets −3, with digital (+2) to ride and health (−2) to answer; the extremes lead "
                "the SWOT."],
            rule="A trend is only an opportunity or a threat for a given company: say for whom and why.",
        )],
    ),
    dict(
        title="Porter's five forces and what drives each one",
        lead="Five forces decide how much of the value an industry creates stays with its firms; each force has drivers you can check in the case.",
        mini=mini_five_forces(),
        gl="Entrants, suppliers, buyers, substitutes and rivalry: rate each by its drivers; the stronger the forces, the lower the profits.",
        steps=[dict(
            id="u3-five-forces",
            title="How much profit the industry leaves: the five forces and their drivers",
            kp="The <b>five forces</b> explain why some industries earn more than others: the <b>threat of new entrants</b>"
               ", the <b>bargaining power of suppliers</b> and of "
               "<b>buyers</b>, the <b>threat of substitutes</b> and the <b>rivalry among existing "
               "competitors</b>. Each force takes part of the value the industry creates, through lower prices or higher costs, so the "
               "stronger the forces, the less profit is left for the firms.",
            fig=B.fig_ff_frame("en"),
            ft="The framework: five forces around the rivalry, with their drivers",
            side=["Each box says when its force is strong; the arrows show what it does to profit: entrants add capacity, substitutes cap prices, "
                  "suppliers raise costs, buyers cut prices."],
            cap="Porter's five forces with the drivers that make each one strong, drawn without an industry; the four corners are the steps of the "
                "analysis.",
            pts=[
                ("Threat of new entrants", "Entrants bring new capacity and the wish to win share, so incumbents must keep prices low or spend to "
                 "defend themselves, whether or not anyone actually enters. The threat depends on <b>entry barriers</b>: "
                 "economies of scale, differentiation and brand, capital needs, switching costs, access to channels and sites, cost advantages "
                 "independent of scale such as the best locations, regulation, and the reaction newcomers expect from incumbents. High barriers "
                 "protect profits until a new format goes around them."),
                ("Supplier power", "Suppliers capture profit by raising prices or cutting quality. They are strong when a few of them dominate, their "
                 "input is critical or unique, switching costs the buyer a lot, the industry is not an important customer for them, or they could "
                 "integrate forwards and compete. Check each driver with evidence rather than guessing. A rise in input prices caused by a macro "
                 "shock, a drought or a tax, is not supplier power: it hits every buyer of the input and belongs in the PESTEL."),
                ("Buyer power", "Buyers capture profit by pushing prices down or asking for more. They are strong when they are few or buy in volume, "
                 "the product is standard, switching is free, the purchase weighs on their budget, they are well informed, or they could make the "
                 "product themselves. Identify the buyer correctly: for a food maker it is the supermarket chain, not the shopper. Many small buyers "
                 "are weak one by one but strong together when switching is free and prices are visible."),
                ("Threat of substitutes", "A substitute comes from another industry and does the same job for the customer: a video call for a "
                 "business trip, a supermarket ready meal for a restaurant. Substitutes put a ceiling on the price the industry can charge, and the "
                 "better their price-performance and the cheaper the switch, the lower the ceiling. They are easy to miss because they do not look "
                 "like rivals, which is why the industry must be defined first."),
                ("Rivalry among competitors", "Rivalry eats profit through price wars, promotions, advertising and launches. It is intense with many "
                 "or evenly matched rivals, slow growth, high fixed costs, little differentiation or switching costs, capacity added in large steps "
                 "and high exit barriers. Concentration helps to read it: <b>CR4</b> adds the shares of the four largest firms and the <b>HHI</b> "
                 "adds the squares of all the shares, so large firms weigh more; a merger adds 2 × s1 × s2 to the HHI. Concentration alone does not "
                 "settle it: a concentrated market with slow growth can still fight hard."),
                ("From forces to profit", "Score each force from 1 (weak, good for profit) to 5 (strong) with its main driver and its trend, then "
                 "conclude on the industry: the average gives a rough attractiveness and the strongest force shows where the profit leaks. Finish "
                 "with the <b>key success factors</b>, what a firm must master to earn money despite the forces. The model rates the industry, not "
                 "one firm; the generic strategies are ways to defend against each force."),
            ],
            how=["In an exam, define the industry in one line, then give each force a score, the driver with a fact from the case and the trend, and "
                 "close with the average, the key success factors and what they imply for the company."],
            case=dict(name="McDonald's in the US, 2015", ctx=[
                "The case describes a US fast-food market squeezed from several sides. Premium burger chains such as Five Guys and Shake Shack grew "
                "ten times faster than traditional fast food between 2008 and 2013, and fast-casual chains grew 10.5% in 2014 against 6.1% for fast "
                "food. Burger King, merged with Tim Hortons in 2014, attacked with promotions; Wendy's, with fresh made-to-order food, and Taco Bell, "
                "with constant launches, fought for the same diners. On the supply side McDonald's buys beef, chicken and potatoes at a scale no "
                "rival matches, yet a drought sent beef prices soaring. Here the industry is the traditional US fast-food chains: fast casual counts "
                "as a substitute and premium burgers as entrants. The force scores are an analyst's judgement built on these facts."]),
            figs=[
                dict(case=True, t="Five forces scored: three are high, so US fast food averages 3.4", fig=B.ex_ff_case("en"),
                     cap="The five forces of US quick-service restaurants in 2015, ranked by score, each with its case driver; the dashed line is "
                         "the average.",
                     side=["Buyers, substitutes and rivalry all score 4 and pull the average to 3.4; only suppliers are weak, because McDonald's buys "
                           "at scale."]),
                dict(case=True, t="Supplier power, driver by driver: weak, even when beef prices soar", fig=B.ex_ff_suppliers("en"),
                     cap="The four drivers of supplier power checked with facts from the case.",
                     side=["Every driver is rated low, so supplier power is 2 out of 5. The beef-price spike is real but macro: a drought raises the "
                           "cost for every buyer, so it goes in the PESTEL."]),
                dict(case=True, t="Substitutes: fast casual puts a ceiling on fast-food prices", fig=B.ex_ff_subs("en"),
                     cap="Growth, visits by young adults and customer satisfaction, fast casual against fast food (case figures).",
                     side=["Fast casual does the same job, a quick meal, with food diners rate higher (Chipotle 83, McDonald's 67) at prices just "
                           "above: a strong substitute."]),
                dict(case=True, t="Rivalry: a concentrated market (CR4 77%) that still fights hard", fig=B.ex_ff_rivalry("en"),
                     cap="US burger chains' shares: McDonald's close to half and over three times Wendy's or Burger King, as the case says; the "
                         "smaller shares are illustrative.",
                     side=["Concentration alone predicts calm; slow growth, free switching and a leader losing visits explain the promotions. A "
                           "merger outside the market leaves its HHI unchanged."]),
            ],
            trap="Do not mix the layers: a macro shock that hits every firm (a drought, a tax) belongs in the PESTEL, not in supplier or buyer power. "
                 "And the forces rate the industry, not the firm: “McDonald's is strong” is not a force.",
            sm=["Score each force 1–5 with its driver and evidence: entrants (barriers), suppliers and buyers (concentration, switching, "
                "integration), substitutes (price-performance), rivalry (growth, fixed costs, differentiation).",
                "US fast food, 2015: 3, 2, 4, 4, 4 → average 3.4, medium-low attractiveness; profit goes to scale, speed and food people trust."],
            rule="Each force needs an intensity, a driver with evidence and a so-what.",
        )],
    ),
    dict(
        title="Porter's Diamond and clusters",
        lead="Why do firms from some countries or regions win in an industry? The Diamond answers with four determinants that reinforce each other; clusters are where they meet.",
        mini=mini_diamond(),
        gl="Factor and demand conditions, related industries and rivalry, plus government and chance, explain why a place breeds winners.",
        steps=[dict(
            id="u3-diamond",
            title="Why a place breeds winners: Porter's Diamond and clusters",
            kp="<b>Porter's Diamond</b> explains why firms from some countries or regions lead an industry worldwide. Four "
               "determinants reinforce each other: <b>factor conditions</b>, <b>demand conditions</b>, <b>related and supporting industries</b>, "
               "and <b>firm strategy, structure and rivalry</b>; government and chance act on all four from outside. Where the four meet in one "
               "place they form a <b>cluster</b>: firms, suppliers and institutions of one activity that make each other "
               "more productive and innovative.",
            fig=B.fig_diamond_frame("en"),
            ft="The framework: four determinants, government and chance, clusters",
            side=["The four blue vertices feed each other, so a weak one drags the rest down; government and chance act from outside. Right: what a "
                  "firm gains by sitting inside a cluster."],
            cap="Porter's Diamond as a template, without a place: the case below fills each vertex.",
            pts=[
                ("Factor conditions", "Factors are the inputs a place offers: labour, land, capital, infrastructure and knowledge. Porter separates "
                 "basic factors, inherited and easy to find elsewhere (cheap labour, raw materials), from advanced and specialised ones built "
                 "through investment: workers skilled in one trade, research institutes, specific infrastructure. Only the second kind gives a "
                 "lasting advantage, because rivals cannot copy it quickly. A lack of basic factors can even help, by forcing firms to innovate "
                 "around it."),
                ("Demand conditions", "A demanding, well-informed home market pushes firms to improve before foreign rivals do, and if home buyers "
                 "anticipate what the rest of the world will want, local firms arrive abroad with the right product. The quality of the demand "
                 "matters more than its size: sophisticated buyers who complain early are worth more than many easy ones."),
                ("Related and supporting industries", "Competitive suppliers and complementary industries nearby give fast access to inputs, close "
                 "work on new techniques and a steady flow of ideas between firms. The test is whether the suppliers are internationally "
                 "competitive themselves: if they export, they bring world-class quality and technology to their local customers first."),
                ("Strategy, structure and rivalry", "How firms are set up, organised and managed differs by place, and a place wins in industries "
                 "whose usual way of running firms fits what the industry needs. Strong local rivalry is the most powerful vertex: rivals a few "
                 "kilometres apart cannot blame costs or the government, so they push each other on cost, quality and design, and the survivors are "
                 "ready to compete abroad."),
                ("Government and chance", "Government is not a fifth determinant: it acts on the four, through education and research, standards, "
                 "infrastructure and export support, and it can weaken them as well. Chance covers events nobody controls, such as wars, crises, "
                 "sudden changes in input prices or inventions, which open or close windows; a strong diamond lets a place use a shock instead of "
                 "suffering it."),
                ("Clusters", "A cluster is the geographic concentration of firms, suppliers and institutions of one activity: the place where the "
                 "four determinants feed each other. It pays in three ways (the course list): higher <b>productivity</b>, because specialised "
                 "suppliers, workers, information and infrastructure are close; more <b>innovation</b>, because research centres and rivals next "
                 "door force constant novelty; and the creation of <b>new firms</b>, because suppliers, banks and know-how lower the cost of "
                 "starting. Choosing where to locate abroad weighs the same clusters."),
            ],
            how=["In an exam, use the Diamond for “why is this country or region competitive?” and for location questions. Go through the four "
                 "vertices with evidence, show how they feed each other, add government and chance, and conclude on the weakest vertex, which is "
                 "where a firm or a government should act first."],
            case=dict(name="Castellón ceramic tiles", ctx=[
                "Spain is one of the world's leading producers and exporters of ceramic tiles, and almost the whole industry sits in one province, "
                "Castellón, on the Mediterranean coast, where towns such as Onda, l'Alcora and Vila-real hold dozens of tile makers, most of them "
                "family firms. Around them grew world-leading makers of frits, glazes and colours, the coatings that give a tile its finish, along "
                "with machinery suppliers and the Institute of Ceramic Technology (ITC), a research centre linked to the Universitat Jaume I. The "
                "cluster has come through two shocks: the 2008 housing crash, which emptied the home market and pushed firms to export, and the "
                "2022 spike in gas prices, a key cost for ceramic kilns. No single firm explains this success, which is why the Diamond is applied "
                "to the place. The scores on the last slide are an analyst's judgement."]),
            figs=[
                dict(case=True, t="The four vertices in one place: Castellón's tile cluster on a map", fig=B.ex_diamond_case("en"),
                     cap="A schematic map of the Castellón ceramic tile cluster (not to scale): where each vertex of the Diamond sits, and the "
                         "evidence of its advantage.",
                     side=["Every vertex sits within a few towns: no single firm built the skills, the glaze makers or the research institute, so "
                           "the advantage belongs to the place."]),
                dict(case=True, t="Rivalry: in Castellón it starts a loop through suppliers and skills", fig=B.ex_diamond_loop("en"),
                     cap="How each determinant feeds the next in Castellón, read clockwise from rivalry.",
                     side=["The loop is why clusters last: rivalry creates demand for better glazes, the suppliers' research spreads to every maker, "
                           "and success abroad draws more firms in."]),
                dict(case=True, t="Scoring the Diamond: Castellón against a low-wage site for a tile plant", fig=B.ex_diamond_score("en"),
                     cap="Each vertex scored from 1 to 5 for two locations (an analyst's judgement).",
                     side=["Cheap labour lifts one basic factor, nothing else. Castellón wins on three vertices a low-wage site cannot offer; its "
                           "weakest, home demand, is why its firms export."]),
            ],
            trap="The Diamond is about how competitive a place is in an industry, not about one firm and not about an industry's profits (that is "
                 "the five forces). Cheap, abundant basic factors such as low wages are not the advantage Porter means.",
            sm=["Four determinants that feed each other: advanced <b>factors</b>, demanding <b>demand</b>, competitive <b>related industries</b> and "
                "strong local <b>rivalry</b>; government and chance act on them.",
                "Clusters such as Castellón's tiles raise productivity, innovation and new-firm creation: the advantage belongs to the place, not to "
                "one firm."],
            rule="The Diamond explains why a place breeds winners; the five forces explain why an industry earns money.",
        )],
    ),
    dict(
        title="Strategic groups and competitive intelligence",
        lead="Inside an industry firms cluster in groups with similar strategies: your real rivals are in your group, and competitive intelligence tells you what they will do next.",
        mini=mini_groups(),
        gl="Map rivals on two strategic dimensions; rivalry is fiercest inside a group, and mobility barriers protect it.",
        steps=[dict(
            id="u3-groups",
            title="Strategic groups, mobility barriers and reading a rival",
            kp="A <b>strategic group</b> is a set of firms in an industry that follow similar strategies on the key dimensions: "
               "price, range, scope, channel, service. The <b>strategic group map</b> places the firms on two of those dimensions. Groups are "
               "separated by <b>mobility barriers</b>, which protect a group's profits the way entry barriers protect an "
               "industry. The closest rivals sit inside the group, and <b>competitor analysis</b> with <b>competitive intelligence</b> anticipates "
               "what they will do.",
            fig=B.fig_groups_frame("en"),
            ft="The framework: group map, mobility barriers, competitor analysis",
            side=["Left: firms with similar strategies form groups separated by barriers. Right: four components of a rival give its response "
                  "profile; the loop below keeps it current."],
            cap="A strategic group map and Porter's competitor analysis as templates, without an industry.",
            pts=[
                ("Strategic groups", "Firms in the same industry do not all compete with each other equally. Those that make the same strategic "
                 "choices serve the same customers with the same weapons, so rivalry is fiercest inside a group and weaker between groups. The map "
                 "shows each firm's real rivals, the direct ones in its group and the indirect ones nearby, and which groups suffer most from each of "
                 "the five forces."),
                ("Strategic group map", "The two dimensions must be strategic choices that separate firms, and they must not move together. Price and "
                 "quality usually rise together, so every firm falls on one diagonal and no group appears; price and range, or price and geographic "
                 "scope, are independent and split the firms. Good axes come from the generic choices: cost or differentiation, broad or narrow "
                 "scope. Draw each group as a bubble, sized by its sales when the data exist."),
                ("Mobility barriers", "A mobility barrier is whatever makes it costly to move from one group to another: brand and "
                 "credibility, the way operations are set up, specific assets, channels, scale. It explains why profitable groups are not invaded "
                 "at once, and why a move needs new resources (test them with VRIO). Empty spaces on the map are either opportunities nobody "
                 "has seen or positions nobody wants: check the demand before moving there."),
                ("Competitor analysis", "Porter reads a rival through four components: its <b>future goals</b> (what drives it, set by owners and "
                 "managers), its <b>current strategy</b> (how it competes today), its <b>assumptions</b> (what it believes about itself and the "
                 "industry, often inferred) and its <b>capabilities</b> (strengths and weaknesses). Together they give its <b>response profile</b>: "
                 "is it satisfied with its position, what will it do next, where is it vulnerable and what would provoke it most."),
                ("Competitive intelligence", "Competitive intelligence keeps the analysis current: collect public signals (results, job ads, prices, "
                 "launches, statements), interpret them with the four components, anticipate the move and act first. It is legal and ethical by "
                 "definition: public sources only, never misrepresenting yourself or obtaining confidential data. A rival's likely move is a soft "
                 "trend for monitoring and a threat for the SWOT."),
            ],
            how=["In an exam, the trigger is “How is the company positioned against its competitors?”, which the McDonald's case asks. Draw the map "
                 "with two independent axes, place the company with evidence, name its direct rivals, show the move it is tempted by and the barrier "
                 "in the way, then read its closest rival with the four components."],
            case=dict(name="McDonald's in the US, 2015", ctx=[
                "McDonald's had tried for years to serve every kind of diner: by 2014 its US menu had 121 items, against 33 in 1990, and the kitchen "
                "had slowed down. Its drive-through took about 189 seconds, almost a minute more than Wendy's, and it came last among the large "
                "chains in the 2015 customer satisfaction index. It also tried to reach the diners leaving for premium burgers: an Angus burger at "
                "$4–5, dropped in 2013 after four years because customers would not pay that next to the Dollar Menu, and in 2015 a Build Your Own "
                "burger ordered on tablets, which took 7–8 minutes to make. Its closest rival, Burger King, controlled by the investment firm 3G "
                "Capital and merged with Tim Hortons in 2014, competed with a simple menu, limited-time offers and aggressive promotions."]),
            figs=[
                dict(case=True, t="Strategic group map: McDonald's is stuck in a crowded group", fig=B.ex_groups_map("en"),
                     cap="Strategic groups of US restaurants in 2015 on price per meal and menu breadth (positions read from the case).",
                     side=["McDonald's fights Burger King, Wendy's and Taco Bell inside its group, while the growth is on the other side of the "
                           "barrier, where its premium tries failed."]),
                dict(case=True, t="Mobility barriers: why McDonald's could not move into premium burgers", fig=B.ex_groups_barrier("en"),
                     cap="The three barriers between McDonald's group and the premium-burger group, each with a figure from the case.",
                     side=["Each barrier is a resource McDonald's lacks for that group: credibility on food, a kitchen built to cook to order, and "
                           "sales at the counter, not the drive-through."]),
                dict(case=True, t="Competitor analysis: Burger King's signals point to a price fight", fig=B.ex_groups_bk("en"),
                     cap="Burger King's public signals from 2010 to 2015, each read as one of Porter's four components; its assumptions are "
                         "inferred.",
                     side=["The public signals all point one way: a lean, cash-rich challenger that will answer any price cut at once. McDonald's "
                           "should compete where Burger King is weak."]),
            ],
            trap="Do not use two axes that move together (price and quality): every firm falls on the diagonal and the map shows nothing. And "
                 "competitive intelligence is legal and ethical: public sources, never misrepresenting yourself or taking confidential data.",
            sm=["Map rivals on two independent strategic dimensions: rivalry is fiercest inside a group, and mobility barriers protect each group.",
                "Read the closest rival with goals, strategy, assumptions and capabilities, and keep it current with public signals, ethically."],
            rule="Your real rivals share your group; watch what they signal before they move.",
        )],
    ),
    dict(
        title="Market sizing: top-down and bottom-up",
        lead="Before saying a market is attractive, put a number on it: two independent estimates that agree are worth more than one precise-looking figure.",
        mini=mini_sizing(),
        gl="Top-down from demand, bottom-up from supply; triangulate, then narrow from TAM to SAM to SOM.",
        steps=[dict(
            id="u3-sizing",
            title="Sizing a market two ways, then narrowing it to what you can win",
            kp="<b>Market sizing</b> estimates how much customers spend in a market per year. <b>Top-down</b> starts from "
               "demand: the population, narrowed by the share in the segment and the share who buy, times purchases a year and price. "
               "<b>Bottom-up</b> starts from supply: the number of outlets times the volume of each and the price. Two independent estimates that "
               "agree make the number credible. Then the market is narrowed from <b>TAM</b> (total) to <b>SAM</b> (what the firm's offer can "
               "serve) to <b>SOM</b> (what it can win or hold), and projected with its growth rate.",
            fig=B.fig_sizing_frame("en"),
            ft="The framework: top-down and bottom-up, then TAM, SAM and SOM",
            side=["Two chains, demand on the left and supply on the right, meet in the green box; the bars below narrow the market to what the firm "
                  "can win."],
            cap="Market sizing as a template without figures: the case below puts a number in every box.",
            pts=[
                ("Top-down", "Top-down works from the demand side: start from a population you can find (inhabitants, households, firms), narrow it "
                 "with the share in the segment and the share who buy, then multiply by purchases a year and the average price. It is quick and uses "
                 "public data, but each percentage is a guess and the errors multiply along the chain, so state where every number comes from."),
                ("Bottom-up", "Bottom-up works from the supply side: count the outlets or firms that serve the market and multiply by the volume each "
                 "sells and by the price. Data on stores, capacity or sales per site are often in the case or easy to estimate. It measures what is "
                 "sold today rather than what customers would buy, so it misses demand that nobody serves yet."),
                ("Triangulation", "Because the two methods share few assumptions, a gap under 20–30% between them makes the number credible; take a "
                 "rounded figure in between. A larger gap means one assumption is wrong, often the purchase frequency or the share of buyers: find "
                 "it before going on. A third check, such as the leader's sales divided by its market share, helps when the data exist."),
                ("TAM, SAM and SOM", "The <b>TAM</b> (total addressable market) is all spending on the need; the <b>SAM</b> (serviceable available "
                 "market) is the part the firm's products, channels and geography can serve; the <b>SOM</b> (serviceable obtainable market) is the "
                 "share it can realistically win or, for an incumbent, hold. A newcomer plans on its SOM, not on the TAM. An incumbent that already "
                 "holds a large share of its SAM can only grow by widening the SAM: new products, occasions or places."),
                ("Growth rate (CAGR)", "A market is attractive for its size and for its growth. Project it with size × (1 + g)ⁿ, and work out the compound "
                 "annual growth rate (CAGR) from two figures: (end / start)^(1/years) − 1. Look inside the total too: the average can hide one "
                 "segment growing fast and another shrinking, and the firm's own growth can lag the market's."),
            ],
            how=["In an exam, sizing appears in entry and growth questions. Write each assumption with its source in the case, show the chain of "
                 "multiplications, check it with the other method and round the result; then narrow it to SAM and SOM and say what the number means "
                 "for the company."],
            case=dict(name="McDonald's in the US, 2015", ctx=[
                "The case gives enough figures to size McDonald's US business without its accounts. The typical American eats out five times a "
                "week, and 11 to 12% of those meals are eaten at McDonald's. A typical suburban McDonald's serves about 1,500 people a day and sells "
                "about $1.7 million a year, and the chain has 14,300 US restaurants. Market research cited in the case put US quick-service sales at "
                "$183 billion in 2012 and forecast $224 billion for 2017. The case also shows where the growth goes: fast casual grew 10.5% in 2014 "
                "against 6.1% for fast food, while McDonald's like-for-like sales fell for the first time since 2002. The adult population is "
                "rounded and the price per visit is derived from the case, so the results are estimates built on the case's figures, not McDonald's "
                "reported sales."]),
            figs=[
                dict(case=True, t="Triangulation: top-down $23.2bn and bottom-up $24.3bn land 5% apart", fig=B.ex_size_twoways("en"),
                     cap="Three estimates of McDonald's US sales on one scale, built with the case's own figures; the two methods share only the "
                         "price per visit.",
                     side=["Landing 5% apart makes about $24bn credible. Counting all 320m Americans instead of adults opens a 22% gap: the sign of "
                           "a wrong assumption."]),
                dict(case=True, t="TAM, SAM and SOM: McDonald's holds half its SAM, so it must widen it", fig=B.ex_size_tam("en"),
                     cap="US quick-service sales, the burger chains and McDonald's as nested areas to scale (estimates from the case's figures), "
                         "with the moves that widen the SAM.",
                     side=["An incumbent's SOM is what it can hold. With half the burger market already won, growth has to come from new occasions: "
                           "all-day breakfast, coffee, chicken."]),
                dict(case=True, t="Growth rate: the market grows 4.1% a year, but fast casual takes it", fig=B.ex_size_growth("en"),
                     cap="US quick-service sales: 2012 and the 2017 forecast are from the case (Mintel); the years between are computed at the same rate.",
                     side=["A growing market is no comfort if the growth goes elsewhere: fast casual grows +10.5% while McDonald's like-for-like "
                           "sales fall."]),
            ],
            trap="Do not confuse the market with your sales: the TAM is what all customers spend, the SOM is your realistic share. And a single "
                 "top-down figure built on guessed percentages is fragile; the bottom-up check is what makes it defensible.",
            sm=["<b>Top-down</b> (population × shares × frequency × price) and <b>bottom-up</b> (outlets × volume × price); a gap under 20–30% "
                "makes the number credible.",
                "<b>TAM → SAM → SOM</b>, then growth with the CAGR: McDonald's, about $24bn, holds half its SAM in a market growing 4.1% a year."],
            rule="Size it twice, from demand and from supply, and state every assumption.",
        )],
    ),
]

EXS = [
    ("You plan to open a pizzeria in a town of 40,000 people. There are already 9 pizzerias, two of them national delivery chains; a "
     "supermarket sells frozen pizzas at €3; flour, cheese and tomato come from wholesalers that serve the whole region. Assess the five forces.",
     "<ul><li><b>New entrants: 4/5 (high).</b> One pizzeria needs little capital, no licence beyond the usual permits and no proprietary "
     "technology; the only barriers are local reputation and a good site.</li><li><b>Suppliers: 2/5 (low).</b> Commodity inputs from several "
     "wholesalers; switching is easy.</li><li><b>Buyers: 3/5 (medium).</b> Diners do not negotiate, but they switch at zero cost and compare in "
     "apps; the apps' commission is a second buyer-side squeeze.</li><li><b>Substitutes: 4/5 (high).</b> Frozen pizza at €3, burgers, kebabs, "
     "home cooking.</li><li><b>Rivalry: 4/5 (high).</b> 9 rivals for 40,000 people (one per 4,400 inhabitants), two with national brands and "
     "advertising; a mature market.</li></ul><p>Average (4 + 2 + 3 + 4 + 4) / 5 = <b>3.4</b>: an unattractive industry for a standard "
     "pizzeria. Enter only with a clear difference (an occasion or quality the chains do not cover) and a cost base that survives price promotions.</p>"),
    ("A fictional e-scooter sharing operator in Madrid faces: (a) the city caps the fleet at 3 licensed operators; (b) electricity prices "
     "rise; (c) young urban adults avoid owning cars; (d) batteries double their range; (e) low-emission zones widen; (f) a new rule requires "
     "insurance for every ride. Build the strategic profile and conclude.",
     "<p>(a) Political: if the firm wins one of the 3 licences, the cap limits rivals: <b>P, +1</b> (if it loses, MN). (b) Economic: higher "
     "charging cost: <b>N, −1</b>. (c) Socio-cultural: more demand for shared mobility: <b>MP, +2</b>. (d) Technological: fewer battery swaps, "
     "lower operating cost: <b>P, +1</b>. (e) Ecological: cars pushed out of the centre: <b>P, +1</b>. (f) Legal: extra cost per ride: <b>N, −1</b>.</p>"
     "<p>Sum = 1 − 1 + 2 + 1 + 1 − 1 = <b>+3</b>: a favourable environment, conditional on the licence. The strategy must secure the licence "
     "first (the factor that flips from +1 to −2) and pass the insurance and electricity costs into the price per minute.</p>"),
    ("An industry has these market shares: A 30%, B 25%, C 20%, D 10% and 15 small firms with 1% each. Calculate CR4 and the HHI. What do "
     "they say about rivalry? What happens if D buys C?",
     "<p>CR4 = 30 + 25 + 20 + 10 = <b>85%</b>. HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = <b>2,040</b>.</p>"
     "<p>A concentrated industry: four firms watch each other, so rivalry tends to be on brand and service rather than price, but a price war "
     "would hurt everyone.</p><p>If D buys C, the new firm has 30%: HHI = 900 + 625 + 900 + 15 = <b>2,440</b>, up 400 points. Rivalry falls (two "
     "leaders of 30%) and the competition authority would likely examine the deal closely.</p>"),
    ("A fictional company wants to install home chargers for electric cars in a region with 1.2m households. 55% have a garage or a house; 8% "
     "of those will buy an electric car in the next three years; 70% of buyers install a home charger at €1,100. A bottom-up check: 60 "
     "installers, each doing 5 installations a week, 46 weeks a year. Size the market.",
     "<p><b>Top-down</b>: 1.2m × 0.55 = 660k households × 0.08 = 52,800 buyers × 0.70 = 36,960 chargers in three years = 12,320 a year × €1,100 = "
     "<b>€13.6m a year</b>.</p><p><b>Bottom-up</b>: 60 × 5 × 46 = 13,800 installations a year × €1,100 = <b>€15.2m a year</b>.</p><p>Gap = "
     "15.2 / 13.6 − 1 = 12%: credible; take about <b>€14m a year</b>. The bottom-up figure measures installer capacity, so it should be the "
     "higher one. If the firm can serve the two main cities (60% of households), SAM ≈ €8.4m; a 10% share in year 3 gives a SOM of about €0.8m.</p>"),
    ("Name the tool for each question: (a) Why are so many of the world's leading tile makers in Castellón? (b) Is the Spanish low-cost airline "
     "industry attractive? (c) Which macro trends threaten a maker of diesel vans? (d) Who are the closest rivals of a better-burger chain?",
     "<p>(a) <b>Porter's Diamond</b> and the cluster: factors, demand, related industries and rivalry in one place.</p><p>(b) <b>Five "
     "forces</b>: rivalry, buyer power (price comparison), supplier power (aircraft makers, airports) and substitutes (high-speed rail).</p>"
     "<p>(c) <b>PESTEL</b> and the strategic profile: low-emission zones, EU CO₂ rules, electric vans, fuel prices.</p><p>(d) <b>Strategic "
     "groups</b>: map price against scope; its direct rivals are the other better-burger chains, while global fast food is an adjacent group.</p>"),
    ("McDonald's case, question 1: which trends in McDonald's external environment have the greatest impact on its ability to keep its "
     "competitive advantage? Outline the answer.",
     "<p><b>Conclusion first</b>: the two trends that matter most are the shift to healthier eating (the strongest threat) and digital ordering "
     "and delivery (the strongest opportunity); labour costs and new rivals sharpen both.</p><ul><li><b>Socio-cultural, MN</b>: health and "
     "diet awareness erodes the core offer; the brand is the symbol of the problem. Implication: menu changes and transparency on ingredients.</li>"
     "<li><b>Technological, MP</b>: apps, kiosks and delivery platforms reward the firm with most sites and data. Implication: use the network "
     "for speed and personalisation.</li><li><b>Economic and legal, N</b>: minimum-wage rises hit a labour-intensive model. Implication: "
     "automation and simpler menus.</li><li><b>Specific environment</b>: better-burger and fast-casual chains take the customers willing to pay "
     "more, and substitutes multiply on delivery apps.</li></ul><p><b>So what</b>: the advantage (scale, sites, speed, consistency) survives if "
     "digital turns it into faster, more personal service and the menu answers the health trend.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u3-environments': "The general environment (political, economic, socio-cultural, technological, ecological, legal) is outside every firm's control; the specific one is its industry. Firms watch both through scanning, monitoring and competitive intelligence, and turn it into forecasts and scenarios.",
    'u3-pestel': 'PESTEL covers six dimensions of the general environment. The strategic profile fixes the scope, picks key variables and scores each from very negative (MN) to very positive (MP); the extremes are the opportunities and threats.',
    'u3-five-forces': "The five forces (entrants, suppliers, buyers, substitutes, rivalry) each take part of the industry's value, so the stronger they are, the less profit is left.",
    'u3-diamond': "Porter's Diamond explains why firms from some places lead worldwide: factor conditions, demand conditions, related industries and firm strategy and rivalry reinforce each other, with government and chance acting from outside. Where they meet, they form a cluster.",
    'u3-groups': 'A strategic group is a set of firms with similar strategies on key dimensions; mobility barriers protect its profits. Your closest rivals sit in your group, and competitive intelligence anticipates their moves.',
    'u3-sizing': 'Market size is estimated top-down (population, segment, buyers, purchases, price) and bottom-up (outlets, volume, price); two estimates that agree make it credible. Then narrow TAM to SAM to SOM and project it with its growth rate.',
}
