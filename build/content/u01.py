"""Unit 1: the exam case, map and method. (Exemplar unit: the other units follow this layout.)"""
from svg import Svg

N = 1
TITLE = "The exam case: map and method"
SHORT = "Map of the case"

INTRO = [
    "The CODE final exam is a <b>business case</b> (caso práctico): a company (often fictional, like Termoibérica), exhibits with numbers and "
    "several questions that ask you to apply the course tools to the case, plus a few theory questions. It is 40% of the final grade and you "
    "need at least 5 out of 10.",
    "This unit is the map. It shows where each tool sits in the strategy process, how your consulting framework (market, competition, customers, "
    "company, profitability, go-to-market and risks) translates into the CODE tools, how to read the exhibits and how to write an answer that "
    "scores: conclusion, arguments backed by case numbers, recommendation.",
    "Units 2 to 10 follow the ten course modules and their cases (El Bulli, McDonald's, Inditex, Starbucks, Disney, Netflix, Ikea, Glovo, Amazon "
    "and Mapfre). Unit 5 adds the numbers the course takes for granted, Unit 11 sums up what drives each industry and Unit 12 gives a template "
    "for each type of case.",
]

KEYWORDS = [
    ("Strategy (estrategia)", "the decisions that take the company from where it is to where it wants to be, with an advantage over rivals that lasts."),
    ("Strategic analysis (análisis estratégico)", "diagnosis of the environment (external) and of the company itself (internal); it ends in a SWOT."),
    ("Formulation (formulación)", "choosing the strategy: corporate (which businesses and countries), competitive (how to win in each) and functional."),
    ("Implementation (implantación)", "making the strategy happen: structure, people, systems, culture, leadership and control."),
    ("Competitive advantage (ventaja competitiva)", "what lets a company earn more than the industry average, year after year."),
    ("Recommendation", "the concrete answer to the case: what to do, how, when, and which indicator will show it works."),
]

SM_BIG = dict(
    title="Before you write: the first ten minutes of the exam",
    sm=[
        "<b>Read the questions first</b>, then the case: you only underline what you will use.",
        "<b>Calculate</b> with the exhibits: actual vs plan, each part's share of the total, margins and ratios (1.4.1).",
        "<b>Place each question</b>: phase (analysis, formulation, implementation) and level (corporate, competitive, functional).",
        "<b>One tool per question</b>, applied with case data, and a conclusion at the end of every answer.",
        "<b>Split your time by points</b>: a 2-point question deserves twice the time of a 1-point one.",
    ],
    rule="Question → phase and level → tool → case data → conclusion.",
)


# ------------------------------------------------------------------ figures
def fig_process():
    s = Svg(640, 342, "Strategy process: mission and objectives on top; analysis, formulation and implementation with their tools; control loops back to analysis.")
    s.box(20, 12, 600, 34, "**Mission · vision · values · objectives**  (Unit 2): they set the direction for everything below", tone="blue", size=12)
    cols = [
        (20, "1. Analysis", "Where are we?", "solid_blue",
         [("External", "PESTEL, five forces, Diamond, strategic groups"), ("Internal", "value chain, VRIO, BCG, GE and ADL portfolios"), ("Synthesis", "SWOT (DAFO)")], "Units 3, 4 and 5"),
        (225, "2. Formulation", "Where to, and how?", "solid_orange",
         [("Corporate", "Ansoff, integration, diversification, M&A"), ("Competitive", "cost, differentiation, Bowman, blue ocean"), ("Levers", "digital, ESG, talent, international")], "Units 6, 7, 8 and 9"),
        (430, "3. Implementation", "How do we make it real?", "solid_green",
         [("Organisation", "structure and the 7S"), ("People", "change (Lewin) and leadership"), ("Control", "BSC and responsibility centres")], "Unit 10"),
    ]
    for x, head, q, tone, rows, units in cols:
        s.arrow(x + 95, 46, x + 95, 64, color="blue", sw=1.3)
        s.box(x, 66, 190, 40, q, tone=tone, title=head, size=11)
        for i, (t, b) in enumerate(rows):
            s.box(x, 114 + i * 52, 190, 48, b, title=t, tone="white", size=11, title_size=11)
        s.text(x + 95, 288, units, size=10.5, color="muted", italic=True)
    s.arrow(212, 190, 223, 190, color="fg", sw=1.6)
    s.arrow(417, 190, 428, 190, color="fg", sw=1.6)
    s.arrow(525, 296, 115, 296, color="red", curve=-22, label="control: are the objectives met? If not, go back to analysis",
            lsize=10.5, loff=(0, 26), dash="5 3")
    return s.render()


def mini_process():
    s = Svg(200, 110, "Three boxes: analysis, formulation, implementation, with a control arrow going back to the start.")
    for i, (t, tone) in enumerate([("Analysis", "blue"), ("Formulation", "orange"), ("Execution", "green")]):
        s.box(3 + i * 67, 20, 59, 32, t, tone=tone, size=9, rx=6, pad=2)
        if i:
            s.arrow(3 + i * 67 - 8, 36, 3 + i * 67 - 1, 36, color="fg", sw=1.2)
    s.arrow(164, 58, 34, 58, color="red", curve=-16, dash="4 3", sw=1.2)
    s.text(100, 98, "control closes the loop", size=9.5, color="red")
    return s.render()


def fig_levels():
    s = Svg(640, 270, "Three levels of strategy stacked: corporate, competitive and functional, with the question each answers and the Termoibérica example.")
    s.text(105, 18, "Level", size=11, color="muted", bold=True)
    s.text(305, 18, "The question it answers", size=11, color="muted", bold=True)
    s.text(520, 18, "Example: Termoibérica", size=11, color="muted", bold=True)
    rows = [
        ("Corporate", "solid_blue", "Which businesses and countries is the company in?",
         "Go beyond Iberia: Mexico, Chile and Morocco (30% of revenue abroad by 2027)"),
        ("Competitive\n(business)", "solid_orange", "How does it win in each business against rivals?",
         "Differentiation: a reliable, efficient unit plus a network of 1,400 certified installers"),
        ("Functional", "solid_green", "How does each area (operations, marketing, HR, finance) support it?",
         "Train and certify installers, stock spare parts, ERP and country managers' incentives"),
    ]
    for i, (lvl, tone, q, ex) in enumerate(rows):
        y = 30 + i * 80
        s.box(20 + i * 12, y, 170 - i * 24, 58, lvl, tone=tone, size=13, bold=True)
        s.box(210, y, 190, 58, q, tone="white", size=11.5)
        s.box(415, y, 205, 58, ex, tone="grey", size=11)
        s.arrow(190 - i * 12, y + 29, 208, y + 29, color="muted", sw=1.2)
        if i < 2:
            s.arrow(105, y + 60, 105, y + 78, color="fg", sw=1.4, label="frames", loff=(8, 4), lsize=10, lanchor="start")
    return s.render()


def mini_levels():
    s = Svg(200, 110, "Three stacked bands: corporate (where), competitive (how to win), functional (how each area supports).")
    for i, (t, q, tone) in enumerate([("Corporate", "where?", "solid_blue"), ("Competitive", "how to win?", "solid_orange"), ("Functional", "how to support?", "solid_green")]):
        y = 8 + i * 33
        s.box(10 + i * 10, y, 90 - i * 20, 27, t, tone=tone, size=9.5, bold=True, rx=5)
        s.text(110, y + 17, q, size=9.5, color="fg", anchor="start")
    return s.render()


TREE = [
    ("Market", "size, growth, trends", "PESTEL, life cycle, market sizing", "3, 6"),
    ("Competition", "who, and how hard they press", "five forces, strategic groups", "3"),
    ("Customers", "segments and needs", "value proposition, BMC, blue ocean canvas", "2, 6"),
    ("Company", "capabilities and assets", "value chain, VRIO, benchmarking", "4"),
    ("Product and portfolio", "which businesses matter most", "BCG, McKinsey/GE, ADL", "4"),
    ("Profitability", "revenue and costs", "profit tree, break-even, NPV", "5"),
    ("Go-to-market and growth", "where and how to grow", "Ansoff, integration, M&A, alliances, entry modes", "7, 9"),
    ("Risks and execution", "what can go wrong", "SWOT, 7S, Lewin, BSC, control", "4, 10"),
]


def fig_tree():
    s = Svg(640, 400, "Two columns: the branches of the consulting framework on the left and the CODE tool that answers the same question on the right.")
    s.text(130, 18, "Branch of your case framework", size=11.5, color="muted", bold=True)
    s.text(440, 18, "CODE tool", size=11.5, color="blue", bold=True)
    s.text(605, 18, "Unit", size=10.5, color="muted", bold=True)
    for i, (f, d, tool, u) in enumerate(TREE):
        y = 30 + i * 45
        s.box(20, y, 220, 38, d, title=f, tone="grey", size=10.5, title_size=11.5)
        s.box(300, y, 280, 38, tool, tone="blue", size=11.5, bold=True)
        s.arrow(242, y + 19, 298, y + 19, color="blue", sw=1.4)
        s.text(605, y + 23, u, size=11, color="fg", bold=True)
    return s.render()


def mini_tree():
    s = Svg(200, 110, "Four grey branches on the left joined by arrows to four blue tools on the right.")
    pairs = [("Market", "PESTEL"), ("Competition", "Five forces"), ("Company", "VRIO"), ("Execution", "7S · BSC")]
    for i, (a, b) in enumerate(pairs):
        y = 6 + i * 26
        s.box(4, y, 78, 20, a, tone="grey", size=9.5, rx=5)
        s.box(116, y, 80, 20, b, tone="blue", size=9.5, bold=True, rx=5)
        s.arrow(84, y + 10, 114, y + 10, color="blue", sw=1.2)
    return s.render()


COUNTRIES = [("Spain and\nPortugal", 192.0, 190.0), ("Mexico", 12.4, 24.0), ("Chile", 6.1, 9.0), ("Morocco", 2.5, 9.0)]


def fig_exhibits():
    s = Svg(640, 320, "Left: 2026 plan attainment by country (actual over plan): 101, 52, 68 and 28 percent. Right: non-financial signals by country.")
    s.text(160, 18, "2026 sales / 2026 plan", size=11.5, bold=True)
    x0, base, top = 30, 250, 40
    hmax = base - top
    y100 = base - hmax * 100 / 110
    for i, (p, real, plan) in enumerate(COUNTRIES):
        pct = 100 * real / plan
        c = "#1f7a4d" if pct >= 100 else ("#b8460f" if pct >= 50 else "#b03a3a")
        bx = x0 + 10 + i * 72
        bh = hmax * pct / 110
        s.rect(bx, base - bh, 48, bh, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(bx + 24, base - bh - 6, "%d%%" % round(pct), size=12, bold=True)
        s.text(bx + 24, base + 14, p, size=10.5, color="muted")
        s.text(bx + 24, base + (40 if "\n" in p else 28), "%g / %d" % (real, plan), size=10, color="muted")
    s.line(x0, base, x0 + 296, base, color="muted")
    s.line(x0, y100, x0 + 296, y100, color="fg", dash="5 3")
    s.text(x0 + 298, y100 + 4, "plan", size=10, color="fg", anchor="start")
    rx = 352
    s.text(rx + 134, 18, "Signals that explain it", size=11.5, bold=True)
    for j, h in enumerate(["Ib.", "Mex.", "Chile", "Mor."]):
        s.text(rx + 130 + j * 40, 40, h, size=10.5, color="muted", bold=True)
    rows = [
        ("Operating margin", ["10.1%", "−8.5%", "−3.2%", "−21%"], [0, 1, 1, 1]),
        ("Lead time (weeks)", ["2", "6", "12", "5"], [0, 1, 1, 1]),
        ("Certified installers", ["1,400", "35", "22", "0"], [0, 1, 1, 1]),
        ("Claims per 100", ["1.1", "4.8", "2.6", "n/a"], [0, 1, 1, 0]),
        ("Staff turnover", ["4%", "31%", "18%", "n/a"], [0, 1, 1, 0]),
    ]
    for i, (lab, vals, bad) in enumerate(rows):
        y = 52 + i * 34
        s.rect(rx, y, 268, 28, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        s.text(rx + 6, y + 18, lab, size=10.5, anchor="start")
        for j, v in enumerate(vals):
            s.text(rx + 130 + j * 40, y + 18, v, size=10.5, bold=bool(bad[j]), color="red" if bad[j] else "fg")
    s.box(rx, 228, 268, 52, "Outside Iberia: €21.0m of €213.0m = **9.9%**, against 18% in the 2026 plan and 30% set for 2027",
          tone="orange", size=10.5)
    return s.render()


def mini_exhibits():
    s = Svg(200, 110, "Four plan-attainment bars, 101, 52, 68 and 28 percent, with the plan line at 100 percent.")
    vals = [("Ib.", 101, "#1f7a4d"), ("Mex.", 52, "#b8460f"), ("Chile", 68, "#b8460f"), ("Mor.", 28, "#b03a3a")]
    base = 88
    for i, (p, v, c) in enumerate(vals):
        h = 70 * v / 110
        x = 16 + i * 44
        s.rect(x, base - h, 30, h, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 15, base - h - 3, "%d" % v, size=9, bold=True)
        s.text(x + 15, base + 12, p, size=9, color="muted")
    y100 = base - 70 * 100 / 110
    s.line(8, y100, 192, y100, color="fg", dash="4 3")
    s.line(8, base, 192, base, color="muted")
    return s.render()


def fig_answer():
    s = Svg(640, 300, "Answer pyramid: conclusion on top, three arguments in the middle, case data at the bottom; on the right, each argument in three beats: tool, data, implication.")
    s.box(110, 14, 200, 46, "Conclusion: the answer in one sentence", tone="solid_blue", size=12, bold=True)
    for i in range(3):
        x = 20 + i * 130
        s.line(210, 60, x + 60, 92, color="blue")
        s.box(x, 92, 120, 50, "Argument %d\n(one tool)" % (i + 1), tone="blue", size=11)
        s.line(x + 60, 142, x + 60, 170, color="muted")
        s.box(x + 5, 170, 110, 44, "case data, transformed", tone="grey", size=10.5)
    s.box(20, 232, 380, 50, "Recommendation: what, how, when and which indicator", tone="solid_green", size=12, bold=True)
    rx = 430
    s.text(rx + 95, 18, "Each argument, in three beats", size=11.5, bold=True)
    steps = [("Tool", "what the model says", "blue"), ("Application", "with a case number, ideally calculated", "grey"), ("Implication", "“so…”: what it means for the decision", "orange")]
    for i, (t, d, tone) in enumerate(steps):
        y = 32 + i * 78
        s.box(rx, y, 190, 58, d, title=t, tone=tone, size=11)
        if i < 2:
            s.arrow(rx + 95, y + 59, rx + 95, y + 76, color="fg", sw=1.4)
    s.arrow(402, 257, 428, 257, color="muted", sw=1.2)
    s.text(rx + 95, 268, "MECE: arguments do not overlap", size=10.5, color="muted", italic=True)
    s.text(rx + 95, 284, "and together they answer the question", size=10.5, color="muted", italic=True)
    return s.render()


def mini_answer():
    s = Svg(200, 110, "Small pyramid: conclusion on top, three arguments, data below.")
    s.box(70, 6, 60, 22, "Conclusion", tone="solid_blue", size=9, bold=True, rx=5)
    for i in range(3):
        x = 14 + i * 60
        s.line(100, 28, x + 26, 42, color="blue")
        s.box(x, 42, 52, 22, "Argument", tone="blue", size=9, rx=5)
        s.box(x + 4, 74, 44, 18, "data", tone="grey", size=9, rx=4)
        s.line(x + 26, 64, x + 26, 74, color="muted")
    s.text(100, 105, "what · how · when · KPI", size=9, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="The strategy process: analysis, formulation, implementation",
        lead="Every course tool lives in one of three phases; placing the question in its phase tells you which tool to use.",
        mini=mini_process(),
        gl="Analysis (where are we?) → formulation (where to, and how?) → implementation (how, and with what control?).",
        steps=[dict(
            id="u1-process",
            title="From analysis to implementation: where each tool lives",
            kp="Strategic management is a process in three phases: <b>analysis</b> (where are we?), <b>formulation</b> (where are we going and how?) and "
               "<b>implementation</b> (how do we make it real and keep it on track?). Mission, vision and objectives sit above; control sits below and "
               "feeds information back to the start.",
            fig=fig_process(),
            cap="The three phases with the course tools in each. Control closes the loop: if the indicators fail, you go back to analysis.",
            how=[
                "In the exam every question lives in one phase. “Which trends affect the company?” is external analysis; “which strategy should it follow?” "
                "is formulation; “why is the plan not working?” is implementation. Placing the question tells you which tool to use and what you do not need to repeat.",
                "The <b>SWOT</b> (DAFO) is the bridge: it sums up the analysis (opportunities and threats outside, strengths and weaknesses inside) and its "
                "crossings give the options for formulation. A well-formulated strategy can still fail through poor implementation; Unit 10 shows this "
                "with the formulation × implementation matrix.",
                "Termoibérica is a textbook example: the 2022 analysis (a 23% share of the Iberian market and Asian rivals 20% cheaper) led to a "
                "formulation (30% of revenue abroad by 2027) that failed in implementation: structure, systems and incentives copied from Spain.",
            ],
            trap="Do not recommend a strategy without first saying why (analysis), and do not leave it without saying how it is implemented and measured. "
                 "An answer that describes the tool without applying it to the case scores like a definition.",
            more='<div class="tbl"><table><thead><tr><th>Phase</th><th>Typical case question</th><th>Tools</th><th>Unit</th></tr></thead><tbody>'
                 "<tr><td>Starting point</td><td>What does the company want to be? Whom must it answer to?</td><td>Mission, vision, values, SMART objectives and OKRs, stakeholders</td><td>2</td></tr>"
                 "<tr><td>External analysis</td><td>Which trends affect it? Is the industry attractive?</td><td>PESTEL, five forces, Diamond, strategic groups, life cycle</td><td>3, 6</td></tr>"
                 "<tr><td>Internal analysis</td><td>What is it good at? Which businesses matter?</td><td>Value chain, VRIO, benchmarking, BCG, GE, ADL, the numbers</td><td>4, 5</td></tr>"
                 "<tr><td>Competitive formulation</td><td>How should it compete?</td><td>Generic strategies, Bowman, blue ocean</td><td>6</td></tr>"
                 "<tr><td>Corporate formulation</td><td>Where to grow? Build, ally or buy?</td><td>Ansoff, vertical integration, diversification, M&amp;A, alliances</td><td>7</td></tr>"
                 "<tr><td>Levers</td><td>What do technology, sustainability or talent change?</td><td>Digital business models, ESG, materiality, HR cycle</td><td>8</td></tr>"
                 "<tr><td>International</td><td>Which international strategy? How to enter?</td><td>Internationalisation matrix, entry modes, CAGE, ADDING</td><td>9</td></tr>"
                 "<tr><td>Implementation and control</td><td>Why is it not working? How is it measured?</td><td>7S, structure, Lewin, leadership, BSC, control</td><td>10</td></tr>"
                 "</tbody></table></div>",
            sm=["Analysis → formulation → implementation, with mission and objectives on top and control closing the loop.",
                "The <b>SWOT</b> sums up the analysis and opens the options; the <b>BSC</b> and control systems show whether implementation works."],
            rule="Place each question in its phase before choosing the tool.",
        )],
    ),
    dict(
        title="The three levels of strategy",
        lead="Corporate, competitive and functional strategy answer different questions; mixing them up is the most common exam mistake.",
        mini=mini_levels(),
        gl="Corporate = where the company is; competitive = how each business wins; functional = how each area supports it.",
        steps=[dict(
            id="u1-levels",
            title="Corporate, competitive and functional: three different questions",
            kp="<b>Corporate</b> strategy decides which businesses and markets the company is in; <b>competitive</b> (business) strategy decides how it "
               "wins in each one; <b>functional</b> strategy decides how each area (operations, marketing, HR, finance) supports that way of competing.",
            fig=fig_levels(),
            cap="The three levels with their question and the Termoibérica example. Each level frames the one below; if the level below does not follow, the one above fails.",
            how=[
                "The same company decides at all three levels at once. Disney decides to enter streaming (corporate), how to compete there with its own "
                "catalogue (competitive) and how to produce and distribute the content (functional).",
                "In the case, identify which level the question targets: “should it buy its distributor?” is corporate (vertical integration, Unit 7); "
                "“how does it compete against Asian manufacturers?” is competitive (Unit 6); “which indicators should drive the country managers' bonus?” "
                "is functional and about implementation (Unit 10).",
                "Typical mistake: answering a corporate question with a competitive answer. If you are asked whether to go into Mexico, “differentiation” "
                "is not enough: you have to argue the country, the entry mode and how it fits the rest of the group.",
            ],
            trap="Competitive strategy is defined for each business unit, not for the group: a diversified group can run one business on cost leadership "
                 "and another on differentiation (Inditex: Zara versus Lefties).",
            sm=["<b>Corporate</b>: which businesses and countries (Ansoff, integration, diversification, internationalisation).",
                "<b>Competitive</b>: how each business wins (cost, differentiation, focus, blue ocean).",
                "<b>Functional</b>: how each area supports it; systems, incentives and indicators live here."],
            rule="Corporate = where; competitive = how to win; functional = how each area supports.",
        )],
    ),
    dict(
        title="Your consulting framework, translated into CODE",
        lead="The branches of your factor tree are the same as the course's; the exam wants the name of the tool and its logic.",
        mini=mini_tree(),
        gl="Each branch of your framework (market, competition, company…) has its course tool: name it and apply it.",
        steps=[dict(
            id="u1-tree",
            title="From the factor tree to the course tools",
            kp="A consulting case opens with a factor tree: market, competition, customers, company, product, profitability, go-to-market and risks. "
               "CODE asks for the same thing with an author's name attached: each branch has its course tool, and naming it properly is part of the grade.",
            fig=fig_tree(),
            cap="Left: the branches of your case framework. Right: the CODE tool that answers the same question and the unit that explains it.",
            how=[
                "Your framework splits the problem into branches that do not overlap (MECE). In CODE the branches are the same, but the marker expects the "
                "tool and its logic: not “competition is strong” but “rivalry is high because there is excess capacity and the product is seen as identical” (five forces).",
                "What the course adds to your framework: purpose and stakeholders (U2), PESTEL and the Diamond (U3), value chain, VRIO and portfolio "
                "matrices (U4), generic strategies, Bowman and blue ocean (U6), Ansoff, transaction costs and diversification (U7), digital models, ESG "
                "and talent (U8), the internationalisation matrix, CAGE and ADDING (U9), and the 7S, Lewin, BSC and control (U10).",
                "What your framework adds to the course: numbers. Revenue = customers × frequency × price, fixed and variable costs, break-even, NPV and "
                "market sizing turn an opinion into an argument. Unit 5 gathers them; Unit 11 brings what drives each industry.",
                'The <a href="#cheat-frame">Framework</a> tab puts both on one zoomable map: every branch of the interview framework and every course '
                "tool, plus the industries and the case types. Each tool node shows its diagram and opens the step that teaches it.",
            ],
            trap="Do not put every tool into every answer. Pick the one that answers the question, apply it with case data and conclude: a list of "
                 "tools without a conclusion scores like a definition.",
            more='<div class="tbl"><table><thead><tr><th>If the question says…</th><th>Use</th></tr></thead><tbody>'
                 "<tr><td>“trends”, “environment”, “external factors”</td><td>PESTEL with the impact of each factor (opportunity or threat) and the strategic profile</td></tr>"
                 "<tr><td>“industry attractiveness”, “industry profitability”</td><td>Porter's five forces, each force with its reason</td></tr>"
                 "<tr><td>“why this country or region competes so well”</td><td>Porter's Diamond and clusters</td></tr>"
                 "<tr><td>“sources of advantage”, “what it does well”</td><td>Value chain and VRIO</td></tr>"
                 "<tr><td>“portfolio”, “which businesses to invest in or divest”</td><td>BCG, McKinsey/GE, ADL</td></tr>"
                 "<tr><td>“competitive position”, “how to compete”</td><td>Generic strategies, Bowman's clock, blue ocean</td></tr>"
                 "<tr><td>“grow”, “new products or markets”</td><td>Ansoff; then the mode: organic, alliance or acquisition</td></tr>"
                 "<tr><td>“buy the supplier or distributor”</td><td>Vertical integration and transaction costs</td></tr>"
                 "<tr><td>“international strategy”, “standardise or adapt”</td><td>Internationalisation matrix, CAGE, entry modes</td></tr>"
                 "<tr><td>“why implementation fails”</td><td>McKinsey 7S, structure, Lewin, leadership</td></tr>"
                 "<tr><td>“indicators”, “how will the board know it is on track”</td><td>Balanced Scorecard and strategy map</td></tr>"
                 "<tr><td>“is it profitable?”, “is the investment worth it?”</td><td>Profit tree, break-even, NPV and payback</td></tr>"
                 "</tbody></table></div>",
            sm=["Market → PESTEL and life cycle; competition → five forces; customers → value proposition and blue ocean.",
                "Company → value chain and VRIO; portfolio → BCG and GE; profitability → profit tree and break-even; growth → Ansoff and entry modes; execution → 7S and BSC."],
            rule="Framework branch → course tool → case data → conclusion.",
        )],
    ),
    dict(
        title="Reading the exhibits: from the table to the diagnosis",
        lead="The exhibits hold the numbers you must use; three quick calculations turn the table into a diagnosis.",
        mini=mini_exhibits(),
        gl="Actual / plan, share of the total and non-financial signals: at Termoibérica the problem is abroad, not in Spain.",
        steps=[dict(
            id="u1-exhibits",
            title="Actual versus plan: where Termoibérica's problem is",
            kp="Before writing, calculate three things from the exhibits: the <b>variance</b> against plan, the <b>share</b> of each part in the total "
               "and the <b>non-financial signals</b> (lead time, turnover, claims) that explain the variance.",
            fig=fig_exhibits(),
            cap="Exhibit 1 of the Termoibérica case turned into a diagnosis: plan attainment by country (left) and the signals that explain it (right).",
            how=[
                "Attainment = actual / plan: Mexico 12.4 / 24 = 52%, Chile 6.1 / 9 = 68%, Morocco 2.5 / 9 = 28%; Spain and Portugal 192 / 190 = 101%. "
                "The home market is not the problem: it is abroad.",
                "International share: (12.4 + 6.1 + 2.5) / 213 = 9.9% of sales, against 18% planned for 2026. To reach 30% with Iberia at €192m, sales "
                "abroad would have to be 192 × 0.3 / 0.7 = €82m: almost four times today's. That is why the target is no longer reachable.",
                "The signals explain why: Mexico has the highest staff turnover (31%) and more claims (4.8 per 100 units), Chile the worst lead time "
                "(12 weeks) and Morocco no certified installers at all. These are symptoms of implementation, not of the market: you will use them in the 7S and the BSC.",
            ],
            trap="Do not copy the table into your answer: transform the data (percentages, differences, ratios) and say what they mean. “Mexico sells 12.4” "
                 "is not analysis; “Mexico sells half of plan and loses 8.5% on sales” is.",
            sm=["<b>Actual / plan</b>: Mexico 52%, Chile 68%, Morocco 28%, Iberia 101%.",
                "<b>Share</b>: abroad = 21 / 213 = 9.9% (plan 18%); 30% would need €82m abroad.",
                "<b>Signals</b>: lead time, installers, claims and turnover explain the variance."],
            rule="Three calculations before writing: actual / plan, share of the total and non-financial signals.",
        )],
    ),
    dict(
        title="Writing the answer: conclusion, arguments and recommendation",
        lead="The shape of the answer scores as much as the content: conclusion first, arguments with data, a concrete recommendation.",
        mini=mini_answer(),
        gl="Conclusion first; each argument = tool + data + implication; finish with what, how, when and a KPI.",
        steps=[dict(
            id="u1-answer",
            title="The answer pyramid",
            kp="A good case answer starts with the conclusion, supports it with two or three arguments that do not overlap and backs each argument with "
               "a tool and a number from the case. It ends with a concrete recommendation: what, how, when and with which indicator.",
            fig=fig_answer(),
            cap="Left: the pyramid (conclusion on top, non-overlapping arguments, data at the bottom, recommendation at the end). Right: each argument is written in three beats.",
            how=[
                "The answer in one sentence goes first: “In practice Termoibérica has followed an international strategy: it replicated the Spanish model from Paterna (same catalogue, "
                "processes and decisions) in markets that called for local adaptation and lower costs.” The marker knows from the first line what you are arguing.",
                "Each argument follows tool → data → implication: “Pressure for local adaptation in Mexico is high (127 V grid, NOM certification, demand for "
                "cooling); with a single European catalogue the product arrives expensive and oversized, so it sells 52% of plan.”",
                "The recommendation says what, how, when and how it is measured: “Move to a transnational strategy: a common component platform in Paterna, a "
                "cooling-only range for Mexico in 2027 and spare-parts stock in Santiago within six months; indicator: Chilean lead time under 4 weeks by the end of 2027.”",
            ],
            trap="Answer what is asked, in the order it is asked: if the question has three parts (explain, place, justify with three pieces of evidence), "
                 "write three blocks and give exactly three pieces of evidence.",
            sm=["Conclusion in the first sentence; two or three arguments that do not overlap.",
                "Each argument: tool → case number → “so…”.",
                "Recommendation with what, how, when and an indicator with a target."],
            rule="Conclusion first; always finish with what, how, when and a KPI.",
        )],
    ),
]

EXS = [
    ("Termoibérica sold €184m in 2023 with a 9.8% operating margin. In 2026 Iberia sells €192m at 10.1%, Mexico €12.4m at −8.5%, Chile €6.1m at "
     "−3.2% and Morocco €2.5m at −21%. What is the operating profit in 2023 and in 2026, and how much margin does the international business take away?",
     "<p>2023: 184 × 9.8% = <b>€18.0m</b>.</p><p>2026: Iberia 192 × 10.1% = €19.4m; Mexico 12.4 × (−8.5%) = −€1.05m; Chile 6.1 × (−3.2%) = −€0.20m; "
     "Morocco 2.5 × (−21%) = −€0.53m. Abroad = −€1.78m. Group = 19.4 − 1.8 = <b>€17.6m</b> on €213m = <b>8.3%</b>.</p>"
     "<p>Without the international business the margin would be Iberia's 10.1%: going abroad takes almost 2 points of margin while bringing in less than 10% of sales.</p>"),
    ("Which level of strategy does each question belong to? (a) Should Termoibérica close Morocco? (b) How should it compete in Chile against well-known "
     "brands? (c) How should the country managers' bonus be calculated?",
     "<p>(a) <b>Corporate</b>: it decides which markets the group is in (exit or restructuring, Unit 7; entry mode, Unit 9).</p>"
     "<p>(b) <b>Competitive</b>: how that business wins (differentiation on efficiency and service, Unit 6).</p>"
     "<p>(c) <b>Functional and implementation</b>: the control and incentive system (Unit 10).</p>"),
    ("Name the tool for each question: (a) Is the Spanish heat-pump industry attractive? (b) Why does Termoibérica beat its rivals in Spain? "
     "(c) What kind of international company does it want to be? (d) Which indicators should the board track?",
     "<p>(a) <b>Five forces</b>, with PESTEL for the European renovation subsidies that pull demand.</p>"
     "<p>(b) <b>Value chain and VRIO</b>: the network of 1,400 trained and loyal installers is valuable, rare, hard to imitate (built over decades) "
     "and organised through a points programme.</p><p>(c) The <b>internationalisation matrix</b> (pressure for cost reduction versus local adaptation).</p>"
     "<p>(d) A <b>Balanced Scorecard</b> with its strategy map.</p>"),
    ("If Iberia grows 2% in 2027, how much would Termoibérica need to sell abroad to hit 30% of revenue from outside Iberia? Is it credible?",
     "<p>Iberia 2027 = 192 × 1.02 = €195.8m. If abroad is 30% of the total, Iberia is 70%: total = 195.8 / 0.7 = €279.8m and abroad = "
     "<b>€83.9m</b>.</p><p>Today it sells €21m abroad: it would have to quadruple in one year with all three operations losing money. Not credible; "
     "set a new, lower target tied to implementation indicators (certified installers, lead time, margin by country).</p>"),
    ("Rewrite this answer so that it scores: “Termoibérica's strategy is international because it exports.”",
     "<p><b>Conclusion:</b> in practice Termoibérica has followed an <b>international</b> strategy (the course's quadrant of low adaptation and low cost focus): "
     "it replicated the Spanish model from Paterna in three markets that called for medium or high local adaptation and, in Mexico and Morocco, lower costs.</p><p><b>Evidence:</b> (1) it exports the same catalogue from Paterna to three different climates; "
     "(2) it uses the same translated manual and the same points programme; (3) product, price and quality decisions are taken in Paterna with no say "
     "for the subsidiaries: a request for a cooling-only unit took seven months and was turned down.</p><p><b>Implication:</b> it saves adaptation "
     "costs, but the product does not fit and it does not compete on cost (Mexico sells 52% of plan and Morocco 28%). It is not a global strategy: "
     "a global strategy would have chased scale and low-cost locations, and everything is still made in Paterna.</p>"),
]
