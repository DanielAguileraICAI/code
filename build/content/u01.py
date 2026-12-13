"""Unit 1: the exam case, map and method. (Exemplar unit: the other units follow this layout.)"""
from svg import Svg
import bilingual.u01 as B

N = 1
TITLE = "The exam case: map and method"
SHORT = "Map of the case"

INTRO = [
    "The CODE final exam is a <b>business case</b> (caso práctico): a company (often fictional, like Termoibérica), exhibits with numbers and "
    "several questions that ask you to apply the course tools to the case, plus a few theory questions. It is 40% of the final grade and you "
    "need at least 5 out of 10.",
    "This unit is the map. It shows where each tool sits in the strategy process, at which level of strategy each question is asked, how to "
    "read the exhibits and how to write an answer that scores: conclusion, arguments backed by case numbers, recommendation. Each method is "
    "taught first and then applied to a case: LEGO's turnaround after its 2003–2004 crisis for what strategy is and its levels, and the "
    "course's McDonald's case (module 2) for the exhibits and the answer.",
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
        "<b>Calculate</b> with the exhibits: actual vs plan, each part's share of the total, margins and ratios (1.3.1).",
        "<b>Place each question</b>: phase (analysis, formulation, implementation) and level (corporate, competitive, functional).",
        "<b>One tool per question</b>, applied with case data, and a conclusion at the end of every answer.",
        "<b>Split your time by points</b>: a 2-point question deserves twice the time of a 1-point one.",
    ],
    rule="Question → phase and level → tool → case data → conclusion.",
)


# ------------------------------------------------------------------ figures
def fig_process():
    s = Svg(640, 342, "Strategy process: mission and objectives on top; analysis, formulation and implementation with their tools; control loops back to analysis.")
    s.box(20, 12, 600, 34, "**Mission; vision; values; objectives**  (Unit 2): they set the direction for everything below", tone="blue", size=12)
    cols = [
        (20, "1. Analysis", "Where are we?", "solid_blue",
         [("External", "PESTEL, five forces, Diamond, strategic groups"), ("Internal", "value chain, VRIO, BCG, GE and ADL portfolios"), ("Synthesis", "SWOT (DAFO)")], "Units 3, 4 and 5"),
        (228, "2. Formulation", "Where to, and how?", "solid_orange",
         [("Corporate", "Ansoff, integration, diversification, M&A"), ("Competitive", "cost, differentiation, Bowman, blue ocean"), ("Levers", "digital, ESG, talent, international")], "Units 6, 7, 8 and 9"),
        (436, "3. Implementation", "How do we make it real?", "solid_green",
         [("Organisation", "structure and the 7S"), ("People", "change (Lewin) and leadership"), ("Control", "BSC and responsibility centres")], "Unit 10"),
    ]
    for x, head, q, tone, rows, units in cols:
        s.arrow(x + 92, 46, x + 92, 64, color="blue", sw=1.3)
        s.box(x, 66, 184, 40, q, tone=tone, title=head, size=11)
        for i, (t, b) in enumerate(rows):
            s.box(x, 114 + i * 52, 184, 48, b, title=t, tone="white", size=11, title_size=11)
        s.text(x + 92, 288, units, size=10.5, color="muted", italic=True)
    s.arrow(206, 190, 226, 190, color="fg", sw=1.6)
    s.arrow(414, 190, 434, 190, color="fg", sw=1.6)
    s.arrow(528, 296, 112, 296, color="red", curve=-22, label="control: are the objectives met? If not, go back to analysis",
            lsize=10.5, loff=(0, 26), dash="5 3")
    return s.render()


def mini_process():
    s = Svg(200, 110, "Three boxes: analysis, formulation, implementation, with a control arrow going back to the start.")
    # a cycle: analysis -> formulation -> implementation, and control back to analysis
    for t, tone, x, y in [('Analysis', "blue", 6, 8), ('Formulation', "orange", 126, 8), ('Execution', "green", 66, 58)]:
        s.box(x, y, 68, 26, t, tone=tone, size=9, rx=6, pad=2)
    s.arrow(80, 21, 120, 21, color="fg", sw=1.2)
    s.arrow(150, 39, 128, 56, color="fg", sw=1.2)
    s.arrow(70, 56, 46, 39, color="red", sw=1.2, dash="4 3")
    s.text(100, 104, 'control closes the loop', size=9.5, color="red")
    return s.render()


def mini_levels():
    s = Svg(200, 110, "Three stacked bands: corporate (where), competitive (how to win), functional (how each area supports).")
    for i, (t, q, tone) in enumerate([("Corporate", "where?", "solid_blue"), ("Competitive", "how to win?", "solid_orange"), ("Functional", "how to support?", "solid_green")]):
        y = 8 + i * 33
        s.box(10 + i * 10, y, 90 - i * 20, 27, t, tone=tone, size=9.5, bold=True, rx=5)
        s.text(110, y + 17, q, size=9.5, color="fg", anchor="start")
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
    s.text(100, 105, "what; how; when; KPI", size=9, color="green", bold=True)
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
            title="What strategy is: three phases and one loop",
            kp="A <b>strategy</b> (estrategia) is the set of decisions that take a company from where it is to where it wants to be, with an "
               "advantage over its rivals that lasts. <b>Strategic management</b> (dirección estratégica) turns those decisions into a process in "
               "three phases: <b>analysis</b> (where are we?), <b>formulation</b> (where do we want to go, and how?) and <b>implementation</b> "
               "(how do we get there and stay on course?), under a mission and objectives that set the direction and with control closing the "
               "loop. Every course tool lives in one phase, so placing a case question in its phase is the first step of any answer.",
            fig=fig_process(),
            ft="The framework: three phases under the mission, closed by control",
            side=["Read left to right: each phase answers its own question with its own tools. The mission sets the direction from above; "
                  "the red loop feeds results back to analysis."],
            cap="The strategy process with the course tools in each phase, drawn without a company: the case below fills it in.",
            pts=[
                ("Mission and objectives", "Above the three phases sit the mission, vision and values, which say what the company is for, and the "
                 "objectives, which turn that purpose into targets with a number and a date (2.1.1, 2.2.1). They are the yardstick for everything "
                 "below: an option that makes money but betrays the mission is a poor strategy, and an objective that the analysis shows to be "
                 "out of reach has to be rewritten before any strategy can be judged against it."),
                ("Analysis", "Analysis asks where the company stands. Outside, it reads the general environment and the industry (PESTEL, five "
                 "forces, strategic groups, Unit 3); inside, it looks for what the company does better than its rivals and what it lacks (value "
                 "chain, VRIO, portfolios, Unit 4), with the numbers of Unit 5 to measure both. It ends in a SWOT (4.1.1), the bridge to the next "
                 "phase, because crossing strengths and weaknesses with opportunities and threats produces the options to choose from. An analysis "
                 "that lists facts without saying what they mean for the decision has not finished its job."),
                ("Formulation", "Formulation chooses among those options: where the company competes and how it grows (corporate strategy, Units "
                 "7 and 9), how each business wins against its rivals (competitive strategy, Unit 6), and how technology, sustainability and talent "
                 "help (Unit 8). A sound formulation picks one option and gives up the others, and it can be traced back to the analysis: it "
                 "exploits a strength, answers a threat or closes a gap the SWOT revealed. 1.2.1 shows the three levels at which these choices "
                 "are made."),
                ("Implementation", "Implementation makes the chosen strategy real through structure, people, systems, culture and leadership "
                 "(Unit 10; the 7S in 10.2.1). It is where most strategies fail, because a sound choice carried out by an organisation built for "
                 "the old one produces the same results as a poor choice. The formulation × implementation matrix (10.1.1) separates the two "
                 "causes, and the difference matters in a case: one calls for a new strategy, the other for fixing how the current one is executed."),
                ("Control", "Control compares what happened with what the objectives promised and sends the gap back to the start: a new analysis "
                 "and, if needed, a new formulation. It needs indicators fixed in advance, financial and non-financial, which is what the Balanced "
                 "Scorecard organises (10.7.1). The loop is what makes strategy a process rather than a plan written once: the environment "
                 "changes, the company learns, and the strategy is revised."),
            ],
            how=["To use the framework in a case, place each question in its phase before answering: “which trends matter?” is analysis, “what "
                 "should it do?” is formulation, “why is the plan not working?” is implementation and control. The phase tells you which tools to "
                 "open, what you can take as given from earlier questions, and how the answer must end: with a diagnosis, a choice or a correction."],
            case=dict(name="LEGO", ctx=[
                "LEGO, the Danish maker of the plastic brick, is privately owned: today 75% by KIRKBI, the holding company of the founding Kirk "
                "Kristiansen family, and 25% by the LEGO Foundation. By the early 2000s it had moved far from the brick: Legoland theme parks, "
                "video games, clothing and new toy lines that needed thousands of new parts, while video games competed for children's time and "
                "cheaper compatible bricks competed on price. In 2003 sales fell by more than a quarter and the company lost about DKK 1.4 billion "
                "before tax; in 2004 it lost about DKK 1.9 billion, the worst result in its history. That year Jørgen Vig Knudstorp became the "
                "first chief executive from outside the founding family. His plan put survival first and growth second: back to the core brick, "
                "sell or license what lay outside it, cut complexity and fix the supply chain. LEGO was back in profit in 2005, and in 2014, helped "
                "by The LEGO Movie, its half-year sales passed Mattel's, making it the world's largest toy maker. The case shows the three phases "
                "working: a diagnosis, one choice among options, and the execution and control that made it pay. The options in the slides are an "
                "analyst's reading of the case and the profit curve is a sketch of its shape; the labelled figures are rounded public facts."]),
            figs=[
                dict(case=True, t="The process at LEGO: a diagnosis, one choice, execution, then profit", fig=B.ex_lego_curve("en"),
                     cap="LEGO's strategy process from 2003 to 2014. The profit curve is an illustrative sketch of its shape; the labelled points "
                         "are rounded public figures.",
                     side=["Each phase answers the one before: the losses (analysis) set the choice (back to the brick), and the profit of 2005 "
                           "(control) confirmed it."]),
                dict(case=True, t="Formulation: LEGO's SWOT points to the core brick, and that choice worked", fig=B.ex_lego_swot("en"),
                     cap="LEGO's SWOT around 2004 and three options it opens, tagged with the items they come from; the options and their marks "
                         "are an analyst's reading of the case.",
                     side=["The chosen option is two SWOT crossings in order: survival (weaknesses × threats) first, then offensive growth "
                           "(strengths × opportunities)."]),
                dict(case=True, t="Implementation: each move fixed a SWOT weakness; control undid a misstep", fig=B.ex_lego_moves("en"),
                     cap="LEGO's main implementation moves, the weakness each one answers and what the results showed (rounded public facts).",
                     side=["Control is not only a final check: the outsourcing to Flextronics did not deliver, and LEGO reversed it within two "
                           "years."]),
            ],
            trap="Do not recommend a strategy without saying why (analysis), and do not leave it without saying how it is carried out and measured "
                 "(implementation and control). Describing the phases without placing the case in them scores like a definition.",
            sm=["Analysis → formulation → implementation, with the mission and objectives on top and control closing the loop.",
                "LEGO 2004: losses and too many parts (analysis), back to the brick (formulation), parts halved and parks sold "
                "(implementation): profit in 2005."],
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
            kp="Strategy is decided at three <b>levels</b> that answer different questions. <b>Corporate</b> strategy decides which businesses and "
               "markets the company is in and how resources flow among them; <b>competitive</b> (business) strategy decides how each business wins "
               "against its rivals; <b>functional</b> strategy decides how each area (operations, marketing, people, finance) supports that way of "
               "competing. Telling them apart matters because each level has its own tools, and an answer given at the wrong level misses the question.",
            fig=B.fig_levels("en"),
            ft="The framework: three levels, each with its question and its tools",
            side=["Read each row left to right: the level, its question, the decisions it takes and its tools. Each level frames the one below "
                  "and depends on it."],
            cap="The three levels of strategy with the question each answers, drawn without a company: the case below fills them in.",
            pts=[
                ("Corporate strategy", "The corporate level looks at the company as a portfolio: which industries and countries it is in, whether "
                 "to grow, integrate, diversify or leave, and how money and talent are spread among the businesses. Its tools are Ansoff and the "
                 "methods of growth (7.1.1, 7.4.1), vertical integration (7.2.1), diversification (7.3.1), the portfolio matrices (4.5.1, 4.6.1) and "
                 "international strategy (Unit 9). It is decided at the top, and its test is whether the whole is worth more than the businesses "
                 "would be apart."),
                ("Competitive strategy", "The competitive level works inside one business: how it earns more than its rivals, through a lower cost "
                 "or through something unique that buyers pay for, across the market or in a niche (6.1.1). Its tools are Porter's generic "
                 "strategies, Bowman's clock and the blue ocean (Unit 6), backed by the value chain and VRIO (Unit 4). Because it is set business "
                 "by business, a group with several businesses can run a different competitive strategy in each, and should not force one on all."),
                ("Functional strategy", "The functional level turns the way of competing into what each area does every day: what operations "
                 "makes and how, what marketing promises, whom HR hires and how it pays them, how finance funds it all. Functional choices are "
                 "where a strategy becomes visible and where most of its cost sits. They are also the first place to look when a strategy that "
                 "looks right on paper does not deliver (7S, 10.2.1; control, 10.6.1)."),
                ("How the levels fit", "Each level frames the one below and depends on it: the corporate choice of a business sets the arena, "
                 "the competitive strategy sets what must be excellent, and the functions must deliver exactly that. The fit runs both ways. A "
                 "differentiation strategy carried out by functions tuned for low cost fails, and a business whose functions deliver the strategy "
                 "at a cost it cannot recover needs an answer from the level above. In a case, check the chain from top to bottom."),
            ],
            how=["To use the framework, read the verb of the question: enter, buy, leave or grow point to the corporate level; compete, position "
                 "or win point to the competitive level; organise, hire, pay or measure point to the functional level. Answer at that level with "
                 "its tools, then check in one line that the levels above and below are consistent with your answer."],
            case=dict(name="LEGO", ctx=[
                "In 2004 LEGO was a group of businesses built around the brick: the toy business with its many themes, some licensed (Star Wars "
                "since 1999), four Legoland theme parks, video games, clothing and other branded products. The turnaround acted at every level. "
                "At the corporate level LEGO chose which businesses to keep: in 2005 it sold about 70% of the Legoland parks to Merlin "
                "Entertainments, owned by the investment firm Blackstone, licensed its video games to outside studios and centred the group on "
                "the brick. At the business level it chose how the toy business wins: a premium-priced system of play in which every brick fits "
                "every other, refreshed by licensed themes, instead of a price war with cheaper copies. At the functional level operations cut the "
                "number of unique components by about half and fixed the supply chain, after an outsourcing to Flextronics that was reversed in "
                "2008; marketing turned to adult fans and online communities, later through LEGO Ideas, where fans propose sets; and product "
                "development worked to cost targets. The figures are rounded public facts."]),
            figs=[
                dict(case=True, t="Three levels at LEGO: drop the parks, win on the brick, cut the parts", fig=B.ex_lego_levels("en"),
                     cap="LEGO from 2004 at each level of strategy, drawn as boxes inside boxes: each level works inside the frame the one above sets.",
                     side=["Selling the parks changed which businesses LEGO is in; the premium is how the toy business wins; fewer parts is how "
                           "operations support that premium."]),
                dict(case=True, t="How the levels fit: LEGO's losses ended once all three pulled one way", fig=B.ex_lego_fit("en"),
                     cap="The same three levels before 2004 and from 2004, each chain ending in its result.",
                     side=["Before 2004 the costs of the lower levels outgrew any premium. The fix began at the top: once the portfolio was the "
                           "brick again, the levels below could line up."]),
                dict(case=True, t="Reading the verb: five LEGO questions sorted into their level", fig=B.ex_lego_triage("en"),
                     cap="Five questions an exam could ask about LEGO's turnaround, each placed in its level; the level tells you which "
                         "tools to open.",
                     side=["Licensing the video games is corporate because it decides which businesses LEGO runs itself; targeting adult fans is "
                           "competitive: it sets whom the toy business serves."]),
            ],
            trap="Competitive strategy is set for each business, not for the group: a group can run one business on low cost and another on "
                 "differentiation. And a corporate question (enter, buy, close) is not answered with a competitive strategy: it needs the business, "
                 "the mode and the fit with the rest of the group.",
            sm=["<b>Corporate</b>: which businesses and countries; <b>competitive</b>: how each business wins; <b>functional</b>: how each area "
                "supports it.",
                "LEGO: keep the brick and sell the parks (corporate), a premium system of play (competitive), half the parts and a fan "
                "community (functional)."],
            rule="Corporate = where; competitive = how to win; functional = how each area supports.",
        )],
    ),
    dict(
        title="Reading the exhibits: from the table to the diagnosis",
        lead="The exhibits hold the numbers you must use; three quick calculations turn the table into a diagnosis.",
        mini=mini_exhibits(),
        gl="Actual / plan, share of the total and non-financial signals: at Termoibérica the problem is abroad, not in Spain.",
        steps=[dict(
            id="u1-exhibits",
            title="From the table to the diagnosis: three calculations",
            kp="The <b>exhibits</b> (anexos) hold the numbers the answer must use, but a table is not an argument until it is transformed. Three "
               "calculations do most of the work: the <b>change</b> against a reference (last year, the plan, a rival, the market), the "
               "<b>proportion</b> that puts each figure in context (a margin, each part's weight in the total) and the <b>non-financial "
               "signals</b> (satisfaction, service time, staff turnover) that explain why the money moved. Done before writing, they turn the "
               "exhibits into a diagnosis.",
            fig=B.fig_exhibits("en"),
            ft="The framework: three calculations turn an exhibit into a diagnosis",
            side=["Read left to right: the raw table, the three calculations, the diagnosis they give. Check units, years and sources first; each "
                  "result becomes evidence in an argument."],
            cap="The three calculations that turn an exhibit into a diagnosis, drawn without a company: the case below applies them.",
            pts=[
                ("Change against a reference", "A number alone says nothing; against a reference it says whether things are getting better or "
                 "worse, and by how much. The reference can be last year (growth), the plan or objective (variance, desviación), or a rival or the "
                 "market (relative performance), and the question decides which: a question about the plan needs actual against plan, a question "
                 "about position needs the company against its rivals. The change is (new − reference) / reference, and a fall in one line is "
                 "traced to the lines that cause it, as in the profit tree."),
                ("Proportion: shares and margins", "Ratios put figures in proportion: profit over sales gives the margin, each part over the total "
                 "gives its weight, sales over stores or customers gives the productivity of each. They show what absolute numbers hide: a "
                 "business can grow its sales while its margin shrinks, or a small unit can lose most of the money. They also make firms of "
                 "different sizes comparable, which is why the course's numbers are mostly ratios."),
                ("Non-financial signals", "Financial results are the end of a chain that starts with customers and operations. Satisfaction "
                 "scores, service times, complaints, staff turnover and market share move first and explain why the money moved. They are the "
                 "evidence for implementation questions (7S) and the indicators of the Balanced Scorecard; a diagnosis that stops "
                 "at the financial numbers describes the symptom, not the cause."),
                ("From numbers to a diagnosis", "The three calculations end in one sentence: where the problem is, how big it is and why. Every "
                 "number in that sentence should be one you calculated, not one you copied, and it should point to a decision. Check the units, "
                 "years and sources before using a figure, and round sensibly: the marker wants the reasoning, not the decimals."),
            ],
            how=["In the exam, spend the first minutes with the exhibits and a calculator: two or three changes against the right reference, one or "
                 "two ratios, and the signals that explain them. Write each result next to the question it answers, so that it ends up as evidence "
                 "in an argument."],
            case=dict(name="McDonald's", ctx=[
                "The McDonald's case closes with eleven exhibits: the share price against the stock market, five years of financial data, monthly "
                "US sales, the size of the US quick-service market, economic and food-price series, the growth of the menu and the customer "
                "satisfaction scores of the restaurant chains. Together they hold the evidence for every course question, but only once they are "
                "transformed. The financial data cover the whole company in millions of dollars; the satisfaction scores run from 0 to 100."]),
            figs=[
                dict(case=True, t="Change against a reference: net income −14.8%, 31 points behind the market",
                     fig=B.ex_mcd_change("en"),
                     cap="Exhibit 2 as yearly changes, and the results against two other references: the company's own goal and the stock market (Exhibit 1).",
                     side=["Three references, one conclusion: worse than last year, below its own goal and far behind the market. The problem is not the economy; it is McDonald's."]),
                dict(case=True, t="Proportion: margin 19.9% → 17.3%, because costs did not fall with sales",
                     fig=B.ex_mcd_ratio("en"),
                     cap="Net margin by year from Exhibit 2, and the 2014 change broken down: sales and costs did not move together.",
                     side=["Losing $665m of sales cost $828m of net income: costs stayed while sales fell (operating leverage). Costs not shown in the exhibit rose too."]),
                dict(case=True, t="Signals: a 121-item menu slowed service, and customers rate it last (67)",
                     fig=B.ex_mcd_signals("en"),
                     cap="Exhibit 11's satisfaction scores for 2015 and the chain of signals the case gives, from the menu to the sales.",
                     side=["The signals explain the money: a longer menu slows the kitchen, slower service lowers satisfaction, unhappy customers come less often. Each link is a case figure."]),
                dict(case=True, t="From numbers to a diagnosis: how big, where and why McDonald's fell",
                     fig=B.ex_mcd_diagnosis("en"),
                     cap="The three calculations joined: one number for the size, one comparison for the place, two drivers for the cause, then one sentence.",
                     side=["Size, place and cause: the three things a diagnosis must say. The sentence at the bottom is what the answer will argue from, not a summary of the table."]),
            ],
            trap="Do not copy the table into your answer: transform it and say what it means. “Sales were $27,441m” is not analysis; “sales fell "
                 "2.4% and net income 14.8%, so costs did not follow sales” is.",
            sm=["<b>Change</b> against the right reference, <b>proportion</b> (margins, shares) and the <b>signals</b> that explain the money; then "
                "one diagnosis sentence.",
                "McDonald's: net income −14.8% in 2014, net margin 19.9% → 17.3%, satisfaction last (67): a slump of its own."],
            rule="Three calculations before writing: change, proportion and signals.",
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
            kp="A case answer is read by a marker who wants to know, from the first line, what you conclude. The <b>answer pyramid</b> (pirámide "
               "de la respuesta) puts the conclusion on top, supports it with two or three arguments that do not overlap, rests each argument on a course tool and a number from the case, and ends with a recommendation: what, how, when "
               "and with which indicator. The structure is part of the grade because it shows the reasoning, not only the result.",
            fig=fig_answer(),
            ft="The framework: conclusion, arguments, evidence and recommendation",
            side=["Left: write top-down, conclusion first, with arguments that do not overlap and rest on case data. Right: every argument in "
                  "three beats: tool, case number, “so…”."],
            cap="The answer pyramid and the three beats of each argument, drawn without a company: the case below fills them in.",
            pts=[
                ("Conclusion first", "The first sentence answers the question as asked, with a position the marker can check: not a topic but a "
                 "claim that could be wrong. Writing it first forces you to decide before you write, and lets the marker read every later "
                 "paragraph as support for it. If the question has several parts, each part gets its own conclusion, in the order asked."),
                ("Supporting arguments", "The arguments are the reasons the conclusion is true. They must not overlap, so that each one adds "
                 "something, and together they must be enough to carry the conclusion. Two or three is the right number: one looks thin, five "
                 "dilute the strongest. Keep the ones that decide the question and leave the rest out: a tour of every tool scores like a list "
                 "of definitions."),
                ("Tool, data, implication", "Each argument is written in three beats: the course tool and what it says; the case evidence that "
                 "applies it, ideally a number you calculated from the exhibits; and the implication, the “so…” that ties it back to the "
                 "conclusion. A tool without data is a definition, data without a tool is a description, and either one without an implication "
                 "leaves the marker to finish the reasoning."),
                ("Recommendation", "The answer ends with what the company should do: the action, how it is carried out, by when, and the "
                 "indicator with a target that will show it is working. The indicator links the answer to control and makes the "
                 "recommendation testable. A recommendation that could be given to any company (“improve quality”) scores little; one that names "
                 "the lever, the date and the number scores in full."),
            ],
            how=["In the exam, write the conclusion sentence before anything else, then one short paragraph per argument (tool, case number, "
                 "so…), then the recommendation. Spend the time a question is worth: a two-point question deserves twice the words of a one-point one."],
            case=dict(name="McDonald's", ctx=[
                "The second course question on McDonald's asks how it is positioned against its main competitors. The case gives what the answer "
                "needs: its traditional strength (fast, cheap and consistent food from a network that buys at a scale no rival matches), the rivals "
                "on each side (Burger King and Wendy's in fast food; Chipotle, Panera and premium burgers such as Shake Shack in fast casual) and "
                "the figures that show what went wrong: a menu grown to 121 items, a drive-through almost a minute slower than Wendy's, the lowest "
                "customer satisfaction among the big chains and fewer visits from young adults. Five items still make about 30% of its sales. The "
                "recommendation below is one defensible option, not the case's solution."]),
            figs=[
                dict(case=True, t="The pyramid as prose: McDonald's answer, conclusion first, tagged by part",
                     fig=B.ex_mcd_answer("en"),
                     cap="An answer to McDonald's question 2 as you would write it, each part tagged in the margin; the recommendation is one defensible option.",
                     side=["Each argument runs tool, data, “so…”; the three cover the company, its rivals and its customers. The KPIs make the recommendation testable."]),
                dict(case=True, t="Tool, data, implication: one McDonald's argument written weak and strong",
                     fig=B.ex_mcd_rewrite("en"),
                     cap="The same claim written twice and checked against five criteria: the strong version adds the tool, the evidence, a number and the implication.",
                     side=["Read row by row: each criterion the weak sentence misses costs marks. The strong one can be checked against the case, line by line."]),
            ],
            trap="Answer what is asked, in the order it is asked: if the question has three parts (explain, place, justify with three pieces of "
                 "evidence), write three blocks and give exactly three pieces of evidence.",
            sm=["Conclusion in the first sentence; two or three arguments that do not overlap, each tool → case number → “so…”.",
                "Recommendation with what, how, when and a KPI with a target. McDonald's: stuck in the middle; back to speed and value."],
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
