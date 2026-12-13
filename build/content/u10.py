"""Unit 10: making it happen, implementation and control (M10, Mapfre in Latin America).
Every step applies its tool to Mapfre in Latin America (public facts; euro figures illustrative);
the worked examples use the Termoibérica class case (international plan 2022-2027)."""
from svg import Svg
import bilingual.u10 as B

N = 10
TITLE = "Making it happen: implementation and control"
SHORT = "Implementation and control"

INTRO = [
    "A strategy is worth what its execution delivers. This unit covers <b>implementation</b> (implantación estratégica), module 10 of the "
    "course: how to tell a bad strategy from a badly executed one, how to align the organisation (the McKinsey 7S), how structure, change "
    "management and leadership make a strategy real, and how planning and control systems and the Balanced Scorecard show whether it works.",
    "It is the heaviest unit in the exam. In the Termoibérica class case the 7S (2 points), the Balanced Scorecard (1.5), leadership and "
    "governance (1) and control systems (0.5) add up to 5 of the 10 points, plus part of the integrating question. The worked examples at "
    "the end use Termoibérica: the 2022 plan to earn 30% of revenue outside Iberia by 2027 reached 10% in 2026, with three loss-making "
    "subsidiaries, a bonus on units sold that pushed 30% discounts in Mexico and a board that could not tell whether the project was on track.",
    "The course case for the module, applied in every step, is <b>Mapfre in Latin America</b>: a Spanish insurer that had to adapt its "
    "strategy, organisation and controls to very different countries. The questions are the same as at Termoibérica: what head office decides "
    "and what each country decides, how each unit is measured, and which indicators tell the board that the strategy is working. The facts "
    "about Mapfre are public; the country examples and euro figures in its slides are illustrative.",
]

KEYWORDS = [
    ("Implementation (implantación)", "the decisions and activities that put a formulated strategy into practice with limited resources and time."),
    ("Strategic and organisational fit (ajuste estratégico y organizativo)", "strategy matches the environment; organisation (structure, systems, people) matches the strategy."),
    ("McKinsey 7S (las 7S)", "strategy, structure, systems, style, staff, skills and shared values: seven elements that must be aligned."),
    ("Unfreeze, change, refreeze (descongelación, cambio, recongelación)", "Lewin's three phases of organisational change."),
    ("Responsibility centre (centro de responsabilidad)", "a unit run on what its manager controls: cost, revenue, profit, investment or discretionary expense."),
    ("KPI (indicador clave de desempeño)", "a measurable target that says whether a unit is delivering; it also steers behaviour, for better or worse."),
    ("Balanced Scorecard (cuadro de mando integral)", "objectives, indicators, targets and actions in four perspectives: financial, customer, processes, learning."),
    ("Strategy map (mapa estratégico)", "the BSC objectives joined by cause-and-effect arrows from learning up to financial results."),
]

SM_BIG = dict(
    title="Implementation questions in the case: the order of the answer",
    sm=[
        "<b>Diagnose</b>: actual vs plan per unit, then place the case in the formulation × implementation matrix with evidence on both axes (10.1).",
        "<b>Align</b>: one line per S of the 7S with case evidence and what it should be; name the weakest link (10.2).",
        "<b>Organise and govern</b>: the structure the strategy needs, who leads it, who reports to whom, what head office and countries decide (10.3, 10.5).",
        "<b>Change</b>: Lewin with dated actions; each resister named with the tactic that fits (10.4).",
        "<b>Measure</b>: the right responsibility centre and incentive, then a Balanced Scorecard with targets and a strategy map (10.6, 10.7).",
    ],
    rule="Diagnose → align the 7S → organise and govern → change → measure.",
)


# ------------------------------------------------------------------ chapter minis (figures: bilingual/u10.py)
def mini_matrix():
    s = Svg(200, 110, "Two equations: good plan times poor execution equals trouble; weak plan times great execution equals rescue or ruin.")
    rows = [("good plan", "blue", "poor execution", "orange", "trouble", "orange"),
            ("weak plan", "orange", "great execution", "green", "rescue or ruin", "red")]
    for i, (a, ta, b, tb, c, tc) in enumerate(rows):
        y = 8 + i * 46
        s.box(4, y, 50, 34, a, tone=ta, size=9, rx=5, pad=3)
        s.text(62, y + 21, "×", size=12, color="fg", bold=True)
        s.box(70, y, 60, 34, b, tone=tb, size=9, rx=5, pad=3)
        s.text(138, y + 21, "=", size=12, color="fg", bold=True)
        s.box(146, y, 50, 34, c, tone="solid_" + tc, size=9, rx=5, pad=3, bold=True)
    s.text(100, 105, "judge each axis with its own evidence", size=9, color="muted")
    return s.render()

def mini_7s():
    s = Svg(200, 110, "Three hard S on the left and four soft S on the right, every one linked to every other; systems in red.")
    left = [("Strategy", "blue"), ("Structure", "blue"), ("Systems", "solid_red")]
    right = ["Style", "Staff", "Skills", "Shared values"]
    for i in range(3):
        for j in range(4):
            s.line(78, 18 + i * 34, 114, 14 + j * 26, color="line", sw=0.9)
    for i, (t, tone) in enumerate(left):
        s.box(4, 7 + i * 34, 74, 22, t, tone=tone, size=9.5, rx=5, pad=2, bold=True)
    for j, t in enumerate(right):
        s.box(114, 4 + j * 26, 82, 20, t, tone="purple", size=9.5, rx=5, pad=2)
    return s.render()

def mini_structure():
    s = Svg(200, 110, "A strategy pill with an arrow to a small organisation chart: structure follows strategy.")
    s.box(4, 34, 62, 28, "strategy", tone="solid_orange", size=10, bold=True, rx=14)
    s.arrow(68, 48, 92, 48, color="fg", sw=1.4)
    s.box(124, 8, 48, 20, "CEO", tone="blue", size=9, rx=4, pad=2)
    s.line(148, 28, 148, 40, color="muted")
    s.line(114, 40, 182, 40, color="muted")
    for k in range(3):
        xx = 99 + k * 34
        s.line(xx + 15, 40, xx + 15, 50, color="muted")
        s.box(xx, 50, 30, 22, ["Mex", "Chi", "Mor"][k], tone="grey", size=9, rx=4, pad=2)
    s.text(100, 98, "structure follows strategy", size=9.5, color="fg", bold=True)
    return s.render()

def mini_change():
    s = Svg(200, 110, "An ice block melts into water and freezes again into a new shape: unfreeze, change, refreeze.")
    s.rect(8, 26, 44, 44, fill="blue_s", stroke="blue", rx=4, sw=1.4)
    s.path("M78,58 q8,-10 16,0 t16,0 t16,0", color="blue", sw=2)
    s.path("M78,68 q8,-10 16,0 t16,0 t16,0", color="blue", sw=2)
    s.rect(150, 14, 40, 56, fill="green_s", stroke="green", rx=4, sw=1.4)
    s.arrow(55, 48, 72, 48, color="fg", sw=1.3)
    s.arrow(129, 48, 146, 48, color="fg", sw=1.3)
    s.text(30, 88, "unfreeze", size=9.5, color="blue", bold=True)
    s.text(102, 88, "change", size=9.5, color="blue", bold=True)
    s.text(170, 88, "refreeze", size=9.5, color="green", bold=True)
    s.text(100, 104, "resistance pushes back at every step", size=9, color="red")
    return s.render()

def mini_leadership():
    s = Svg(200, 110, "Two overlapping circles: management copes with complexity, leadership copes with change; a company needs both.")
    s.raw('<circle cx="72" cy="50" r="40" fill="#2f5bd3" fill-opacity="0.12" stroke="#2f5bd3" stroke-width="1.4"/>')
    s.raw('<circle cx="128" cy="50" r="40" fill="#b8460f" fill-opacity="0.12" stroke="#b8460f" stroke-width="1.4"/>')
    s.text(54, 54, "manage", size=10, color="blue", bold=True)
    s.text(148, 54, "lead", size=10, color="orange", bold=True)
    s.text(100, 54, "both", size=9.5, color="fg", bold=True)
    s.text(52, 101, "complexity", size=9.5, color="blue")
    s.text(150, 101, "change", size=9.5, color="orange")
    return s.render()

def mini_control():
    s = Svg(200, 110, "Control loop: plan, measure, compare, correct, back to plan.")
    nodes = [(100, 14, "plan"), (168, 52, "measure"), (100, 90, "compare"), (32, 52, "correct")]
    for (x, y, t) in nodes:
        s.box(x - 30, y - 11, 60, 22, t, tone="blue" if t != "correct" else "orange", size=9.5, rx=11, pad=2, bold=True)
    s.arrow(132, 16, 160, 38, color="muted", sw=1.2)
    s.arrow(160, 66, 132, 86, color="muted", sw=1.2)
    s.arrow(68, 86, 40, 66, color="muted", sw=1.2)
    s.arrow(40, 38, 68, 16, color="muted", sw=1.2)
    s.text(100, 56, "variance?", size=9.5, color="red", bold=True)
    return s.render()

def mini_bsc():
    s = Svg(200, 110, "Four stacked layers, learning, processes, customers and money, with an arrow rising through them.")
    layers = [("€ results", "green"), ("customers", "orange"), ("processes", "blue"), ("learning", "purple")]
    for i, (t, tone) in enumerate(layers):
        y = 4 + i * 22
        s.box(40, y, 120, 18, t, tone=tone, size=9.5, rx=4, pad=2, bold=True)
    s.arrow(22, 90, 22, 6, color="fg", sw=1.6)
    s.arrow(178, 90, 178, 6, color="fg", sw=1.6)
    s.text(100, 106, "cause → effect, bottom to top", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Bad strategy or bad execution? The formulation × implementation matrix",
        lead="Before fixing anything, decide whether the strategy was wrong, the execution was wrong, or both.",
        mini=mini_matrix(),
        gl="Good plan × poor execution = trouble; weak plan × great execution = rescue or ruin; both poor = failure.",
        steps=[dict(
            id="u10-matrix",
            title="Four outcomes and two fits",
            kp="<b>Implementation</b> (implantación estratégica) is the set of decisions and activities that turn a formulated strategy into "
               "results, with limited time and resources. The formulation × implementation matrix judges the two separately: whether the strategy "
               "was right for its market, and whether the organisation delivered it. Crossing the two answers gives four outcomes, success, trouble, "
               "rescue or ruin and failure, and each calls for a different remedy, which is why the diagnosis comes before any fix.",
            fig=B.fig_matrix("en"),
            ft="The framework: formulation × implementation, and the two fits",
            side=["The columns ask whether the strategy suits the market, the rows whether the organisation delivered it; each axis is one of the "
                  "two fits on the right."],
            cap="The four outcomes of formulation × implementation and the two fits a strategy needs, drawn without a company: the case below "
                "fills them in.",
            pts=[
                ("Two judgements, not one", "Weak results can come from a strategy that does not suit the market or from an organisation that failed "
                 "to deliver a sound one, and the results alone cannot tell the two apart. The matrix therefore asks two questions, each with its own "
                 "evidence: is the strategy as formulated appropriate, does it fit the customers, rivals and regulation analysed in Units 3 and 9? "
                 "And is the strategy as implemented excellent, were the structure, the systems and the people built to carry it out? Formulation is "
                 "the work of a few top managers, while implementation involves the whole organisation and needs management and leadership as well "
                 "as analysis, which is why the two can fail independently."),
                ("Success and failure", "On the diagonal the two judgements agree. Success, an appropriate strategy well executed, is the only cell "
                 "where growth, value or profit objectives are met as planned. Failure, an inappropriate strategy poorly executed, is the hardest cell "
                 "to diagnose, because each problem hides the other: managers blame the execution for what is a strategic mistake, or rewrite a "
                 "strategy that was never really tried. The way out is to fix the order: decide the strategy first, then align the organisation to it "
                 "with the 7S (10.2.1)."),
                ("Trouble", "Trouble is a sound strategy poorly executed: the plan fits the market, but the organisation does not deliver it, because "
                 "key tasks are not assigned, incentives pull the other way or people lack the skills. Its danger is the wrong conclusion: the results "
                 "look like those of a bad strategy, so managers are tempted to drop a good plan instead of fixing its execution. The remedy is "
                 "organisational, structure, systems, people and leadership (10.3 to 10.6), not a new strategy."),
                ("Rescue or ruin", "Rescue or ruin, which the course also calls roulette, is a weak strategy executed excellently. Good execution can "
                 "rescue it, because a capable organisation notices that the plan is not working and adapts it on the way, turning a deliberate "
                 "strategy into a better emergent one; or it can ruin the firm faster, by pushing it efficiently further down the wrong road. Which of "
                 "the two happens depends on whether the organisation reads its results honestly, so this cell calls for strategy control (10.6.1): "
                 "checking whether the premises of the plan still hold."),
                ("Two fits", "Behind the two axes are the two fits every strategy needs. Strategic fit (ajuste estratégico) links the strategy with "
                 "the external context, the market, the rivals and the regulation, and is tested with the tools of Units 3 and 9. Organisational fit "
                 "(ajuste organizativo) links the strategy with the firm's structure, systems, people and culture, and is tested with the 7S. A "
                 "strategy that breaks the first fit sits in the right-hand column; one that breaks only the second sits in trouble."),
                ("Why implementation fails", "The course lists six predictable causes: it takes longer than planned; key tasks are not defined or "
                 "coordinated; staff lack the skills and training; events outside the firm's control intervene; department heads lead weakly; and the "
                 "information system does not track progress. Running many fronts at once, several countries or products launched together, "
                 "multiplies them, which is why a staged roll-out is less risky than a simultaneous one. Each cause points to a later section of this "
                 "unit, from structure (10.3.1) to control systems (10.6.1)."),
            ],
            how=["To use the matrix in a case, start with actual against plan for each unit, then place each unit with one piece of evidence for "
                 "each axis: a fact about the market for the column and a fact about the organisation for the row. The cell gives the remedy: fix the "
                 "execution in trouble, decide the strategy first in failure, run strategy control in rescue or ruin."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Mapfre was founded in Spain in 1933 as a mutual insurer; today it is a listed group whose majority owner, with about 70% of the "
                "shares, is Fundación Mapfre. From the 1980s it expanded across Latin America, mostly by buying local insurers, until it was present "
                "in practically every country of the region; Brazil became its largest market after Spain, and in 2024 Latin America was the region "
                "that contributed most to the group's profit. Insurance is regulated country by country: each country licenses insurers, sets capital "
                "rules and has its own supervisor, policies are sold by local agents, brokers and banks, and results are earned in local currencies. In "
                "Brazil Mapfre also sells through the branches of Banco do Brasil, in an alliance formed in 2010 and reorganised in 2018. The case "
                "turns on how one group, with one brand and one set of values, implements a strategy across such different countries, and on how to "
                "tell, when a country loses money, whether the strategy or its execution is at fault. The country figures in the slides are "
                "illustrative."]),
            figs=[
                dict(case=True, t="Strategic fit: insurance is regulated and sold country by country, and Mapfre's strategy is built to adapt to each country",
                     fig=B.ex_fit("en"),
                     cap="What the Latin American insurance market demands and Mapfre's answer to each demand, from public facts about the group.",
                     side=["Every demand of the market is local, and so is every answer; what stays common, the brand, the values and the risk rules, "
                           "is what a multidomestic group can share."]),
                dict(case=True, t="Trouble or failure: two illustrative Mapfre countries with the same 105% combined ratio need opposite remedies",
                     fig=B.ex_diagnose("en"),
                     cap="Two illustrative country units with the same loss, placed in the matrix with one piece of evidence for each axis.",
                     side=["A combined ratio above 100% is an underwriting loss (11.4.1). The number is the same; the evidence on each axis decides the "
                           "cell, and the cell decides the remedy."]),
            ],
            trap="Do not conclude “the strategy failed” from the results alone: weak results fit a bad strategy and a bad execution equally well. "
                 "Give evidence on both axes before you place the case, and place each unit separately: one country can be in trouble while another "
                 "is in failure.",
            sm=["Place each unit: <b>success</b>, <b>trouble</b> (good strategy, poor execution), <b>rescue or ruin</b> or <b>failure</b>, with one "
                "piece of evidence per axis.",
                "Two fits: <b>strategic</b> (strategy ↔ market) and <b>organisational</b> (strategy ↔ structure, systems, people). Mapfre: a "
                "multidomestic strategy for a multidomestic industry."],
            rule="Judge the strategy and its execution separately, with evidence for each.",
        )],
    ),
    dict(
        title="The McKinsey 7S: seven pieces that must pull the same way",
        lead="The tool the exam asks for most often in implementation questions: one line per S, with case evidence, and a verdict.",
        mini=mini_7s(),
        gl="Hard S (strategy, structure, systems) and soft S (style, staff, skills, shared values) must all fit the strategy.",
        steps=[dict(
            id="u10-7s",
            title="Seven S that must fit the strategy: Mapfre, S by S",
            kp="The <b>McKinsey 7S</b> (modelo de las 7S) lists seven elements of an organisation that must be aligned for a strategy to work: three "
               "<b>hard</b> ones, strategy, structure and systems, and four <b>soft</b> ones, style, staff, skills and, at the centre, shared values. "
               "They are interconnected, so a change in one forces changes in the others, and a strategy fails if any of them pulls the wrong way. "
               "It is the tool the exam asks for most often in implementation questions.",
            fig=B.fig_7s("en"),
            ft="The framework: seven S around shared values",
            side=["Each S is joined to every other: change one and the rest must follow. The hard S in blue are quick to define and change; the "
                  "soft S in purple take years."],
            cap="The McKinsey 7S with a one-line definition of each S, drawn without a company.",
            pts=[
                ("Seven pieces, all connected", "The point of the model is not the list but the links. A new strategy needs a structure that gives "
                 "someone the power to carry it out, systems that measure and pay for it, people with the skills to do it, and a style and values that "
                 "make it feel right; if one piece stays as it was, it pulls the others back. That is why the 7S is the test of organisational fit, the "
                 "second axis of the matrix in 10.1.1, and why fixing one S usually means changing two or three others."),
                ("The hard S: strategy, structure, systems", "Strategy is the plan to win, where to compete and how; structure is who reports to whom "
                 "and where decisions are taken (10.3.1); systems are the processes, IT, budgets, KPIs and incentives through which work is done and "
                 "rewarded (10.6.1). They are easy to describe and a management decision can change them in months. Systems deserve special attention, "
                 "because incentives are the most direct lever on behaviour: a bonus that rewards the wrong thing beats any speech about the strategy."),
                ("The soft S: style, staff, skills", "Style is how top managers behave, decide and spend their time; staff is who the people are and how "
                 "they are hired, developed and kept (the HR cycle, 8.5.1); skills are what the organisation as a whole is good at. They are harder to "
                 "see and slower to change, often years, because they live in habits and careers. Staff and skills are easy to confuse: staff counts "
                 "and profiles the people, skills describe the capabilities of the organisation."),
                ("Shared values at the centre", "Shared values are the core beliefs that hold the other six together; they sit at the centre because "
                 "every other S is read through them. Values make a strategy easy to implement when they fit it and very hard when they do not: a value "
                 "that once built the firm, an obsession with perfection or with prudence, can turn into rigidity when the strategy asks for speed or "
                 "local adaptation. Values are stated in the mission (2.1.1), but the test is whether behaviour follows them."),
                ("Judging each S and naming the weakest link", "A 7S answer judges each S against the strategy, aligned or not, with case evidence, "
                 "and ends with a verdict: which S breaks the chain and what to change first. Any S can be the weakest link if it is argued, but two "
                 "kinds come up often: systems that reward behaviour against the strategy, and a strategy so vague that nothing can be aligned to it. "
                 "Because hard S change in months and soft S in years, the plan starts with the hard ones and keeps working on the soft ones through "
                 "the change process of 10.4.1."),
            ],
            how=["Answer a 7S question with one short line per S, always in the same order, each with what it is in the case, the evidence (a number "
                 "or a quote) and whether it fits the strategy; then name the weakest link and say why. In a multinational, add the question the case "
                 "usually turns on: which S the group sets for every country and which each country adapts."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Mapfre runs Latin America with one brand and the same corporate values everywhere, while its country companies, most of them local "
                "insurers it bought, keep their own management, products and agent networks. Its stated vision is to be a trusted global insurer, and "
                "its values include solvency, integrity, service and innovation; its majority owner, Fundación Mapfre, holds about 70% of the shares, "
                "which makes for a prudent, long-term style. The 7S question for the case is whether the seven pieces fit a strategy of local adaptation "
                "under group standards. The verdicts in the slides are a judgement from public facts, not Mapfre's own assessment."]),
            figs=[
                dict(case=True, t="The 7S at Mapfre: one brand and shared values hold together country companies that adapt to each market",
                     fig=B.ex_7s("en"),
                     cap="Each S of Mapfre in Latin America with its evidence: green fits a strategy of local adaptation under one brand, orange is "
                         "the S to watch.",
                     side=["Six S line up with local adaptation; systems must serve the group and each country at once, so they are the S to watch."]),
                dict(case=True, t="Judging each S: Mapfre standardises what builds trust and scale and adapts what customers see; systems serve two masters",
                     fig=B.ex_7s_split("en"),
                     cap="For each S, what the group sets for all countries, what each country adapts, and a verdict (a judgement from the case).",
                     side=["The weakest link: systems carry group rules and local tariffs at once, so a KPI set in Madrid can pull a country against "
                           "its own market (10.6.1)."]),
            ],
            trap="The 7S is not seven definitions. Each S must be judged against the strategy with case evidence, and the answer must end with a "
                 "verdict. Do not confuse <b>staff</b> (the people: profiles, hiring, numbers) with <b>skills</b> (what the organisation as a whole "
                 "can do).",
            sm=["Hard S: <b>strategy, structure, systems</b>; soft S: <b>style, staff, skills</b>, with <b>shared values</b> at the centre. One line "
                "per S with evidence, then the weakest link.",
                "Mapfre: one brand and shared values, local companies and channels; systems, with group rules and local tariffs, are the S to watch."],
            rule="Judge every S against the strategy, with evidence; end with the weakest link.",
        )],
    ),
    dict(
        title="Structure follows strategy",
        lead="Each growth path needs its own structure; a structure inherited from the old strategy quietly blocks the new one.",
        mini=mini_structure(),
        gl="Grow → functional; integrate → centralised; diversify → divisions or holding; go abroad → international division, then global.",
        steps=[dict(
            id="u10-structure",
            title="From the functional company to divisions, holdings and international structures",
            kp="Chandler's rule is that <b>structure follows strategy</b> (la estructura sigue a la estrategia): when a firm grows, integrates, "
               "diversifies or goes abroad, the structure that served the old strategy stops working and a new one is needed, functional, "
               "divisional, holding, international or global. The change comes with a delay and does not raise results on its own, but a structure "
               "that does not match the strategy quietly blocks it.",
            fig=B.fig_structure("en"),
            ft="The framework: one structure for each growth path",
            side=["Read each row from left to right: the growth strategy, then the structure it calls for. The box at the bottom left gives the "
                  "limits of the rule."],
            cap="Each growth strategy with the structure that follows it, after Chandler, drawn without a company.",
            fig2=B.fig_intl("en"),
            ft2="The framework: the structure each international strategy needs",
            side2=["Same axes as the internationalisation matrix of 9.2.1; each cell shows the organisation chart that fits that strategy."],
            cap2="The four international strategies with the organisation chart that fits each, drawn without a company.",
            pts=[
                ("Chandler's rule", "Chandler studied how the large American firms of the early twentieth century changed their organisation as they "
                 "grew, and found the same sequence each time: a new strategy created administrative problems the old structure could not solve, "
                 "results suffered, and only then was the structure redesigned. The lesson for a case is to read the strategy first and then ask "
                 "whether the structure lets it work: who has the authority to carry it out, where decisions are taken, and how far the people who "
                 "know the market are from those who decide."),
                ("From simple to functional", "A small firm has a simple structure: the founder decides almost everything. Growth in size leads to a "
                 "functional structure, with departments for production, sales and finance, which brings specialisation, economies of scale and tight "
                 "control. Its weakness appears when the firm adds products or markets: every decision that crosses functions climbs to the top, "
                 "which becomes overloaded and slow. Vertical integration (7.2.1) keeps a centralised functional structure, because the stages of one "
                 "value chain must be coordinated from the centre."),
                ("Divisions and holdings", "Related diversification (7.3.1) calls for a multidivisional structure, the M-form: divisions by product or "
                 "market, each with its own functions and a manager accountable for its results, under a head office that allocates capital and shares "
                 "resources across them. It gives focus and clear accountability at the cost of duplicated functions and of divisions competing for "
                 "resources. Unrelated diversification leads to a holding: independent companies controlled through their financial results by a "
                 "small centre, the financial control style of 10.6.1."),
                ("Going abroad", "International expansion usually starts with an international division that groups the foreign business while it is "
                 "small; it fits the international strategy, the home model replicated abroad. As the foreign business grows, the structure should "
                 "follow the international strategy of 9.2.1: a global strategy fits worldwide product divisions run from head office; a multidomestic "
                 "strategy fits country or regional subsidiaries with wide autonomy; a transnational strategy needs a matrix of product and country "
                 "with clear decision rights (10.5.1)."),
                ("Limits of the rule", "The rule was studied on growth strategies, the transition is slow and uneven, and changing the structure alone "
                 "rarely fixes a strategy: systems, people and style must follow (10.2.1). The influence also runs the other way, because a structure "
                 "shapes what managers see and therefore which strategies they propose. And a matrix should never be recommended by reflex: it gives "
                 "people two bosses and slows decisions, so it pays off only when both the product and the country really matter."),
            ],
            how=["In a case, name the strategy, its growth path and its international strategy, then the structure the firm has, and say whether "
                 "they match; if they do not, recommend the structure that follows the strategy, with who reports to whom and what each level decides "
                 "(10.5.1)."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Mapfre's organisation changed as its strategy did. It began as a single mutual insurer in Spain; it added related lines such as life "
                "insurance, reinsurance (Mapfre Re), assistance and large corporate risks; and from the 1980s it went abroad, mostly by buying local "
                "insurers in Latin America. Its annual reports of 2018 to 2020 describe the result: business units (insurance, reinsurance, assistance "
                "and global risks) crossed with territorial areas (Iberia, Latin America and International) and regional areas, Latin America being "
                "split into Brazil, LatAm North (Mexico, Central America and the Dominican Republic) and LatAm South. Under the regions, each country "
                "has a locally licensed insurer with its own management and board, because insurance is licensed, supervised and sold country by "
                "country."]),
            figs=[
                dict(case=True, t="Structure follows strategy: each step of Mapfre's growth added the structure Chandler predicts, ending in business "
                                  "units × regional areas",
                     fig=B.ex_structure_path("en"),
                     cap="Mapfre's growth path in the rows of Chandler's figure, from public facts and its 2018–2020 annual reports.",
                     side=["Related lines became business units and the expansion abroad became regional areas: together they form a matrix, kept "
                           "light because insurance is run country by country."]),
                dict(case=True, t="Going abroad: high pressure for local adaptation puts Mapfre in the multidomestic cell, so its structure is built on "
                                  "country companies",
                     fig=B.ex_structure_quad("en"),
                     cap="Mapfre's Latin American business on the internationalisation matrix, with the evidence for each axis and the structure "
                         "that follows.",
                     side=["The strategy is multidomestic and so is the structure; group functions that share reinsurance, IT and capital add a "
                           "transnational touch without a full matrix."]),
            ],
            trap="Do not recommend a matrix by reflex: it gives people two bosses and pays off only when product and country both matter. And a new "
                 "organisation chart is not an implementation plan: systems, people and style must follow it.",
            sm=["Structure follows strategy: size → functional; vertical integration → centralised functional; related diversification → divisions; "
                "unrelated → holding; abroad → international division, then product divisions, countries or a matrix.",
                "Match the international strategy: global ↔ product divisions; multidomestic ↔ country companies (Mapfre); transnational ↔ matrix."],
            rule="First the strategy, then the structure that delivers it.",
        )],
    ),
    dict(
        title="Change: Lewin and resistance",
        lead="A new strategy needs organisational change, and change meets resistance; the answer names both and plans for them.",
        mini=mini_change(),
        gl="Unfreeze with numbers, change with people, refreeze with incentives; name each resister and the tactic for it.",
        steps=[dict(
            id="u10-change",
            title="Unfreeze, change, refreeze, and handle resistance",
            kp="A new strategy usually needs <b>organisational change</b> (cambio organizativo). Lewin's model has three phases: <b>unfreeze</b> "
               "(make the need for change felt), <b>change</b> (move to the new structure, systems and behaviour) and <b>refreeze</b> (lock the new "
               "way in). Resistance is inevitable, at individual, group or organisational level, and each kind is reduced with the tactic that fits it.",
            fig=B.fig_change("en"),
            ft="The framework: Lewin's three phases, resistance and tactics",
            side=["Top: the three phases. Middle: the three levels of resistance pushing back. Bottom: the five tactics, each matched to a resister "
                  "rather than used on everyone."],
            cap="Lewin's three phases, the three levels of resistance and the five tactics that reduce it, drawn without a company.",
            pts=[
                ("Trigger and agent", "Change starts with symptoms, results that fall and stakeholders who complain, and needs an agent, normally top "
                 "management. The agent changes formal things, structure, processes, systems and HR policy, and must also move informal ones, the "
                 "behaviour of people and groups and the culture, which do not obey a decision. Change can be gradual, through emergent strategies, or "
                 "broad and planned, through deliberate ones; the bigger the gap between the old way and the new strategy, the more the plan needs all "
                 "three phases."),
                ("Unfreeze", "People do not change what they believe works. Unfreezing makes the need for change felt: it shows the gap between results "
                 "and plan with numbers, the cost of doing nothing and what will stay as it is, which lowers the fear of the unknown. Skipping it is the "
                 "most common mistake: announcing a new structure to people who see no problem creates resistance, not change."),
                ("Change", "In the change phase the organisation moves to the new structure, systems and behaviour. It works best with a clear sequence, "
                 "starting with the hard S that can change quickly (10.2.1), with pilots and early wins that prove the new way works, and with the "
                 "people affected taking part in the design, so that the plan is theirs as well as management's."),
                ("Refreeze", "Refreezing locks the new way in, so that it survives when attention moves elsewhere: incentives and KPIs that reward the "
                 "new behaviour (10.6.1), routines, training and induction that teach it to newcomers, and leaders who model it. Without it the "
                 "organisation slides back to its old habits within months, which is why the new bonus and the new scorecard belong to this phase."),
                ("Three levels of resistance", "Individual resistance comes from personality, habits, fear of the unknown and the loss of acquired "
                 "rights. Group resistance comes from defending the group's interests and power. Organisational resistance comes from the current "
                 "structure, management routines and culture, and survives the people who created it. Resisters are stakeholders, so they can be "
                 "ranked by power, legitimacy and urgency (2.3.1) to decide which to handle first."),
                ("Five tactics", "The course lists five tactics: information and communication, participation and commitment, negotiation and "
                 "incentives, rapid diffusion of the change, and support of key people. Each fits a different resister: information answers fear of "
                 "the unknown, participation answers a group that loses control, negotiation answers someone with real power and something to lose, "
                 "rapid diffusion answers routines that would otherwise survive in parallel, and a respected key person carries the rest. A strong "
                 "answer names each resister with case evidence and gives it its own tactic."),
            ],
            how=["Write the plan as a calendar: the trigger, the three phases with dated actions and a measurable sign of progress, and a table of "
                 "resisters with the level of each and the tactic and concrete offer that fits it."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Mapfre grew in Latin America mostly by buying local insurers and turning them into Mapfre companies: one brand, the group's rules on "
                "solvency, risk and reporting, and reinsurance through the group, while keeping the local teams and agent networks that hold the "
                "customers. Each of those integrations is a change process, and its resisters are predictable: the managers of the acquired company, "
                "who lose autonomy; its agents and brokers, who can take their clients elsewhere; and its staff and routines. The slides apply Lewin to "
                "an illustrative integration; the months, ratios and offers are not Mapfre's own."]),
            figs=[
                dict(case=True, t="Unfreeze, change, refreeze: integrating an acquired insurer into Mapfre, from the gap to the new habits "
                                  "(illustrative plan)",
                     fig=B.ex_change_plan("en"),
                     cap="Lewin's phases on a two-year calendar for an illustrative acquired insurer, with its combined ratio converging on the group's.",
                     side=["Unfreezing starts with the gap in numbers; the change moves brand, rules and systems; refreezing changes what people are "
                           "paid for, which keeps the ratio at 96%."]),
                dict(case=True, t="Resistance and tactics: each group that loses something in the integration gets the tactic that fits it",
                     fig=B.ex_change_resist("en"),
                     cap="Four resisters to the integration, their level of resistance and what they fear, and the tactic and offer for each "
                         "(illustrative).",
                     side=["Agents can walk away with their clients, so they get negotiation, not a memo; managers who lose autonomy get a seat where "
                           "the new rules are made."]),
            ],
            trap="Do not skip unfreezing, and do not stop at the change: without refreezing, incentives, KPIs and routines, the organisation returns "
                 "to its old habits. One tactic for everybody is a weak answer: each resister needs its own.",
            sm=["Unfreeze (the gap in numbers) → change (structure, systems, behaviour) → refreeze (incentives, KPIs, routines). Resistance: "
                "individual, group, organisational.",
                "Tactics: information, participation, negotiation and incentives, rapid diffusion, key people, one per resister. Mapfre integrating "
                "an acquired insurer: negotiation for agents, participation for managers."],
            rule="Unfreeze with numbers, change with people, refreeze with incentives.",
        )],
    ),
    dict(
        title="Leadership and governance",
        lead="Who drives the strategy, with what power and style, and who decides what between head office and the countries.",
        mini=mini_leadership(),
        gl="Management copes with complexity, leadership with change; the governance answer names roles, lines and decision rights.",
        steps=[dict(
            id="u10-leadership",
            title="Who leads, who reports to whom, who decides what",
            kp="<b>Leadership</b> (liderazgo) is the ability to move an organisation towards its strategy. Management copes with complexity through "
               "plans, budgets and formal authority; leadership copes with change through direction, alignment and motivation; a firm needs both. A "
               "leadership answer uses the leader's four activities, the style the strategic direction calls for and the sources of power, and ends "
               "with a clear <b>governance</b> (gobierno corporativo): roles, reporting lines and who decides what.",
            fig=B.fig_styles("en"),
            ft="The framework: style, power and the leader's four activities",
            side=["Left: the style each strategic direction needs. Right: where a leader's power comes from. Bottom: the four activities every "
                  "strategic leader must cover."],
            cap="Leadership style by strategic direction, the sources of power and the leader's four activities, drawn without a company.",
            fig2=B.fig_gov("en"),
            ft2="The framework: governance, from the owners to the units",
            side2=["Governance answers four questions: who has which role, who reports to whom, who decides what, and how the board controls."],
            cap2="A governance template: owners, board, CEO and head office, unit heads, and the decision rights between them, drawn without a company.",
            pts=[
                ("Management and leadership", "Management and leadership answer different problems. Management copes with complexity: it plans, "
                 "budgets, organises and controls, using the authority of the post. Leadership copes with change: it sets a direction, aligns people "
                 "behind it and motivates them, using influence as much as authority. Strong management without leadership gives a stifling "
                 "bureaucracy; strong leadership without management gives enthusiastic followers and no control. Implementing a new strategy needs "
                 "both, which is why the course treats leadership as part of implementation."),
                ("The leader's four activities", "The course gives the strategic leader four activities: set the direction, reading the environment and "
                 "the stakeholders and turning them into a vision people understand; design the organisation, the structure, systems and incentives "
                 "that deliver it (10.3 and 10.6); build a culture of excellence and ethics, by example, codes of conduct and rewards for the right "
                 "behaviour; and manage political pressure, knowing the power structure, negotiating and building consensus. Emotional intelligence, "
                 "self-awareness, self-regulation, motivation, empathy and social skill, is what makes the last two work."),
                ("Style follows the strategic direction", "No style is best in every situation. Growth calls for an entrepreneur, innovative and "
                 "willing to take risks; harvest or stable growth for a professional, a stable team player who accepts small changes; stability for a "
                 "caretaker, efficient and focused on priorities; survival for a visionary, strong, analytical, demanding and flexible with resources. "
                 "In a case, name the direction of each business first (the portfolio tools of Unit 4 help), then say whether its leader's profile "
                 "fits it."),
                ("Sources of power", "A leader's power comes from the post, legitimate power (the authority of the role), reward, coercive and "
                 "information power, or from the person, expert power (what the leader knows) and referent power (how far people identify with the "
                 "leader). Change needs both kinds: the post gives the right to decide, the person gives others a reason to follow, which matters most "
                 "when the leader must win over people the hierarchy does not reach, such as a partner's staff."),
                ("Governance", "Governance (gobierno corporativo) sets who has which role, who reports to whom, who decides what, and how the owners and "
                 "the board control the result. In a multinational the key part is the split of decision rights between head office and the units: "
                 "head office keeps what gives scale and trust, such as the brand, capital, common standards and the decision to enter or leave a "
                 "market; units decide what customers see, such as products, prices, channels and local hiring. The board controls through a scorecard "
                 "(10.7.1) and clear rules for exiting a business (7.6.1)."),
            ],
            how=["In a case, diagnose each actor against the leader's activities, say whether each leader's style and power fit the direction of the "
                 "business, and propose a governance with roles, reporting lines and decision rights; end with how the board will control it."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Mapfre's governance starts with its owner: Fundación Mapfre holds about 70% of the shares through Cartera Mapfre, a long-term majority "
                "owner, and the rest is listed in Madrid. The board of MAPFRE S.A., which includes independent directors, oversees a group executive in "
                "Madrid that runs Latin America through a territorial area and three regional areas; each country company is a locally licensed insurer "
                "with its own board, answering to its own supervisor. In Brazil part of the business is shared with a partner: life, farm and home "
                "insurance sold in Banco do Brasil's branches is run jointly with the bank. The split of decision rights in the slide is a reading of "
                "the case, not Mapfre's internal rulebook, and the country situations of the second slide are illustrative."]),
            figs=[
                dict(case=True, t="Governance: a long-term majority owner, a group board, regions and country companies, and what each one decides",
                     fig=B.ex_gov("en"),
                     cap="Mapfre's governance from its owners to its country companies, with the decisions taken by the group, by each country and "
                         "with the bank partner (a reading of the case).",
                     side=["The group keeps what gives scale and trust: capital, risk, brand, entry and exit. Countries decide what customers see; the "
                           "bank channel is shared."]),
                dict(case=True, t="Style follows direction: one group needs different leaders for a growing bank channel, a mature motor book and an "
                                  "inflation crisis",
                     fig=B.ex_styles("en"),
                     cap="Three illustrative country situations in Mapfre's Latin America, the leader each one needs and the power that leader must use.",
                     side=["The group cannot appoint one profile everywhere: the right country leader depends on whether the business is growing, "
                           "stable or fighting for survival."]),
            ],
            trap="“The problem is people” is half an answer: in the 7S, staff is one S out of seven, and new leaders under the same structure, "
                 "incentives and decision rights fall into the same trap. Leadership is not only the CEO either: a case asks about the board, the "
                 "CEO, the country or project leaders and how they relate.",
            sm=["Leader's activities: direction, organisation, culture and ethics, political pressure. Style follows direction: entrepreneur (growth), "
                "professional (harvest), caretaker (stability), visionary (survival); power from the post or the person.",
                "Governance: roles, reporting lines, decision rights, board control. Mapfre: a foundation owns about 70%; the group decides capital, "
                "risk and brand, countries what customers see."],
            rule="Name the leader, the reporting line and the decision rights.",
        )],
    ),
    dict(
        title="Planning and control systems, responsibility centres",
        lead="A control system tells managers what matters; measure the wrong thing and they will deliver the wrong thing.",
        mini=mini_control(),
        gl="Each unit is a cost, revenue, profit, investment or discretionary-expense centre; its KPI must fit what it controls.",
        steps=[dict(
            id="u10-control",
            title="What each manager controls, and what you measure",
            kp="<b>Planning and control systems</b> (sistemas de planificación y control) set objectives, allocate resources and compare results with "
               "the plan to correct deviations. Each unit is run as a <b>responsibility centre</b> that matches what its manager controls, cost, "
               "revenue, profit, investment or discretionary expense, and is measured accordingly. Because people deliver what they are measured on, "
               "a badly chosen KPI pushes them to act against the strategy.",
            fig=B.fig_control("en"),
            ft="The framework: five responsibility centres",
            side=["Going down, the manager controls more, costs, then revenue, then capital, so the measure widens from cost to profit to ROI (5.6.1)."],
            cap="Five responsibility centres, what each manager controls and is measured on, and a typical unit of each kind, drawn without a company.",
            fig2=B.fig_control_styles("en"),
            ft2="The framework: how to control, and why the measure matters",
            side2=["Top: the control loop, four ways to control and two planning styles. Bottom: the KPI drives behaviour, and three pitfalls make "
                   "it drive the wrong one."],
            cap2="The control loop with its two levels, four ways to control, two planning styles and the three target pitfalls, drawn without a company.",
            pts=[
                ("The control loop", "Control is a loop: plan, execute, measure, compare with the plan and correct. It works at two levels. "
                 "Implementation control looks back and asks whether the plan is being executed as intended; strategy control looks ahead and asks "
                 "whether the premises of the plan, the market, the rivals and the regulation, still hold. A firm that runs only the first can execute "
                 "a dead strategy perfectly, the rescue-or-ruin cell of 10.1.1."),
                ("Four ways to control", "The course distinguishes direct supervision, where a few people take or check the decisions, which works in "
                 "small firms or in a crisis; cultural systems, where selection, socialisation and rewards lead people to control themselves; "
                 "performance targets, KPIs that leave the unit free to choose how but hold it to the numbers; and internal markets, where units buy "
                 "from and sell to each other at agreed prices. Large multinationals combine the last three: a shared culture, targets for each unit "
                 "and internal prices for shared services."),
                ("Strategic planning or financial control", "Two planning styles describe how the centre relates to its units. In strategic planning "
                 "the centre takes part in writing the plans, allocates the resources and controls how the strategy is carried out, with less autonomy "
                 "and more support for the units; it fits related businesses that share resources. In financial control each unit writes its own plan "
                 "and is held strictly to its financial results, with high autonomy and high bonuses; it fits a portfolio of unrelated businesses, the "
                 "holding of 10.3.1."),
                ("Responsibility centres", "A unit is a cost centre if its manager controls only costs (measured on cost per unit, defects, "
                 "efficiency); a revenue centre if it controls sales but not prices or costs (sales volume or value); a profit centre if it controls "
                 "both prices and costs (operating margin); an investment centre if it also decides its investments (ROI = profit / capital employed, "
                 "compared with the cost of capital); and a discretionary expense centre if it is a support function whose output is hard to measure "
                 "(growth of its budget). The rule is to measure each manager on what he or she really controls: someone held to a figure they cannot "
                 "move learns nothing from it."),
                ("What you measure is what you get", "A KPI is not neutral: it tells people what matters, and they deliver it. The course names three "
                 "pitfalls: an inappropriate measure, easy to count rather than important, such as volume instead of margin; an inappropriate level, so "
                 "high that it is ignored or so low that it is met without effort; and excessive internal competition, rankings that give units no "
                 "reason to share. Pay design (8.6.1) follows the same logic: reward what the strategy needs, and check what behaviour an indicator "
                 "will reward before adopting it."),
            ],
            how=["In a case, classify each unit as a responsibility centre by what its manager controls, check whether its KPI and bonus fit that "
                 "centre and the strategy, and work out with the case numbers what the current KPI rewards; then propose the corrected measure."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "Each Mapfre country company sets its own tariffs, underwrites its own risks and holds the capital its local supervisor requires; the "
                "group sets common rules for solvency, risk and reporting and reads every result in euros. That makes the control questions concrete: "
                "what kind of responsibility centre each unit is, what an insurer's country manager should be paid for when premium volume is easy to "
                "buy with low prices, and how to judge a country whose currency falls against the euro, as the Argentine peso and the Brazilian real "
                "have done in recent years. The units, books of policies and exchange rates in the slides are illustrative."]),
            figs=[
                dict(case=True, t="Responsibility centres: a Mapfre country company sets its tariffs and holds its own capital, so it is an "
                                  "investment centre",
                     fig=B.ex_centres("en"),
                     cap="The five responsibility centres with an illustrative Mapfre unit of each kind and the measure that fits it.",
                     side=["The country company controls costs, revenue and its own capital, so it is measured on the return on that capital; a line "
                           "of business inside it is a profit centre."]),
                dict(case=True, t="What you measure is what you get: a bonus on premium growth rewards a 10% price cut that turns a €5m profit into a "
                                  "€6m loss",
                     fig=B.ex_bonus("en"),
                     cap="Two options for an illustrative motor book: the bonus on premium growth pays more for the one that loses money.",
                     side=["Premiums fall per policy but claims follow the number of policies, so cheap growth pushes the combined ratio above 100% "
                           "(11.4.1): measure the ratio, not volume."]),
                dict(case=True, t="Measure what the manager controls: a 30% fall in the currency cuts the euro result by 30% though the country did "
                                  "as planned",
                     fig=B.ex_fx("en"),
                     cap="An illustrative country company with the same result in local currency two years running and a currency that loses 30% "
                         "against the euro.",
                     side=["The country manager controls the local result, not the exchange rate: judge the country in local currency and leave the "
                           "translation risk to the group."]),
            ],
            trap="A KPI that is easy to measure (units sold, premiums written, accounts opened) is not necessarily the one that matters. Wells "
                 "Fargo's retail bank is the classic real case: aggressive cross-selling targets led staff to open millions of accounts customers had "
                 "not asked for, a scandal that broke in 2016. Always ask what behaviour the indicator will reward.",
            sm=["Centres: cost, revenue, profit, investment (ROI), discretionary expense; measure each manager on what he or she controls. "
                "Implementation control looks back, strategy control ahead.",
                "Target pitfalls: wrong measure, wrong level, internal competition. Mapfre: each country is an investment centre, paid on the combined "
                "ratio, not premium growth, in local currency."],
            rule="Measure each manager on what he or she controls and on what the strategy needs.",
        )],
    ),
    dict(
        title="The Balanced Scorecard and the strategy map",
        lead="Four perspectives, a few objectives with targets, and the cause-and-effect arrows that make it a strategy.",
        mini=mini_bsc(),
        gl="Learning → processes → customers → financial: objectives with indicator, target and action, linked by cause and effect.",
        steps=[dict(
            id="u10-bsc",
            title="A scorecard and strategy map that show whether the strategy works",
            kp="The <b>Balanced Scorecard</b> (cuadro de mando integral, Kaplan and Norton) translates the strategy into objectives, indicators, "
               "targets and actions in four perspectives: <b>financial</b>, <b>customer</b>, <b>internal processes</b> and <b>learning and "
               "growth</b>. The <b>strategy map</b> (mapa estratégico) links the objectives with cause-and-effect arrows from people and systems at "
               "the bottom to financial results at the top, so that the board sees not only whether the strategy pays but why.",
            fig=B.fig_bsc("en"),
            ft="The framework: four perspectives, linked by cause and effect",
            side=["Each perspective answers one question, and the arrow says the lower ones drive the upper ones. Every objective needs the four "
                  "columns on the right."],
            cap="The four perspectives of the Balanced Scorecard with their questions and typical indicators, and the four columns of each "
                "objective, drawn without a company.",
            pts=[
                ("Why balance", "Financial results are lagging indicators: they say what has already happened and arrive too late to correct it. The "
                 "scorecard balances them with non-financial, leading indicators, about customers, processes, people and systems, that move first and "
                 "explain the financial results to come. It also balances the short term with the long, and the view of shareholders with that of "
                 "customers and employees, which is why at least half of a good scorecard's indicators are non-financial."),
                ("Financial perspective", "It answers how the strategy looks to shareholders: revenue growth, margins, return on assets or equity "
                 "(5.6.1) and productivity. It sits at the top of the map because every other objective should eventually show up here; an objective "
                 "that leads to no financial result is either missing a link or not strategic."),
                ("Customer perspective", "It answers how customers see the firm, in the segments the strategy targets: market share, acquisition, "
                 "retention, satisfaction and customer profitability. It turns the value proposition into measurable outcomes, so it must follow the "
                 "competitive strategy of Unit 6: a cost leader and a differentiator do not measure the same things."),
                ("Internal processes", "It answers which few processes the firm must excel at to deliver the customer objectives: lead times, defects, "
                 "the share of sales from new products and development time, and in services the speed and quality of the service itself. These are "
                 "the activities of the value chain (4.2.1) where the advantage is built, measured while they happen rather than after."),
                ("Learning and growth", "It answers how the firm keeps improving: the skills, information systems and culture the processes depend on, "
                 "measured through staff satisfaction and retention, training, suggestions put into practice and the information available to the "
                 "people who need it. It sits at the bottom of the map because everything else rests on it, and it is the perspective most often left "
                 "empty."),
                ("Strategy map and the four columns", "The strategy map draws the objectives of the four perspectives with arrows that read “if this "
                 "improves, then that improves”, from learning to processes to customers to financial results; without the arrows the scorecard is a "
                 "dashboard, not a strategy. Each objective then gets the four columns of the course: the objective, its indicator, a numeric target "
                 "with a date, like a SMART objective (2.2.1), and the action that will move it. Keep it short, one or two objectives per perspective, "
                 "and tie the incentives of 10.6.1 to it."),
            ],
            how=["In a case, build the map from the bottom: what people and systems must learn, which processes must excel, what customers must see, "
                 "what results follow. Give each objective an indicator, today's value worked from the case, a target with a date and an action, and "
                 "say what the scorecard corrects in the current control system."],
            case=dict(name="Mapfre in Latin America", ctx=[
                "For an insurer the financial top of the map is well defined: the combined ratio, claims plus expenses over premiums, says whether "
                "underwriting makes money (11.4.1), and the return on the capital each country must hold says whether the business is worth that "
                "capital. What drives them is less visible: pricing each risk right, keeping good customers, paying claims fast, and agents and bank "
                "staff who sell the right products. The scorecard in the slides is an illustrative one for a Mapfre country company: its combined ratio "
                "of 96% is the 68% + 28% of worked example 6, and the other figures are illustrative."]),
            figs=[
                dict(case=True, t="Strategy map: in an illustrative Mapfre country company, trained agents and fast claims lead to retention and a "
                                  "lower combined ratio",
                     fig=B.ex_bsc_map("en"),
                     cap="An illustrative strategy map for a Mapfre country company: each box is an objective with its indicator and target; the "
                         "arrows read “if this improves, then that improves”.",
                     side=["Read it bottom-up: pricing data, trained agents and digital claims drive the processes, the processes keep customers, and "
                           "retention and pricing lower the combined ratio."]),
                dict(case=True, t="Targets with numbers: taking the combined ratio from 96% to 94% adds €10m and lifts the return on local capital "
                                  "from 11.3% to 15%",
                     fig=B.ex_bsc_base("en"),
                     cap="Every indicator of the illustrative scorecard with today's value worked out, the target and the change it asks for.",
                     side=["Two points of combined ratio on €500m of premiums are €10m of underwriting profit; after a 25% tax that is 3.75 points of "
                           "return on €200m of capital."]),
            ],
            trap="A scorecard is not a list of KPIs in four boxes. Without targets, dates and cause-and-effect links it is a dashboard, not a "
                 "strategy. Keep it short, and make at least half of the indicators leading, non-financial ones.",
            sm=["Four perspectives: financial, customer, internal processes, learning and growth; each objective with indicator, target and date, "
                "and action. Strategy map: learning → processes → customers → financial.",
                "Mapfre country scorecard: combined ratio 96% → 94% and return on capital 11.3% → 15% at the top, driven by retention, fast claims, "
                "pricing data and trained agents."],
            rule="Objectives linked bottom-up by cause and effect, each with a target and a date.",
        )],
    ),
]

EXS = [
    ("Termoibérica's Mexican subsidiary has a target of 2,000 units and 80% of its head's bonus depends on it. List price €2,000, variable cost "
     "€1,500 per unit, fixed costs of the subsidiary €600k a year (illustrative figures). Compare (a) selling 1,500 units at list price with "
     "(b) selling 2,000 units at a 30% discount. What does the incentive reward and what does the strategy need?",
     "<p>(a) 1,500 × (2,000 − 1,500) = €750k of contribution − €600k = <b>+€150k</b>.</p>"
     "<p>(b) Price 2,000 × 0.7 = €1,400, below the €1,500 variable cost: 2,000 × (−100) = −€200k − €600k = <b>−€800k</b>.</p>"
     "<p>The bonus pays more for (b), which loses €950k more than (a). The incentive rewards volume; the strategy needs a profitable, lasting "
     "position. Run the subsidiary as a <b>profit centre</b>, pay on margin and service, and cap discounts.</p>"),
    ("Classify each unit as a responsibility centre and give one KPI: (a) the Paterna plant; (b) the HR department; (c) the Chilean "
     "subsidiary from 2027, which sets its own prices; (d) a new international division that decides its own investments; (e) a sales office "
     "that sells at list prices set by head office.",
     "<p>(a) <b>Cost centre</b>: cost per unit and defects per 100 units. (b) <b>Discretionary expense centre</b>: growth of its budget "
     "against plan. (c) <b>Profit centre</b>: operating margin (plus lead time, so that it does not cut service to save cost). "
     "(d) <b>Investment centre</b>: ROI = profit / capital employed, e.g. €2.4m / €30m = 8%. (e) <b>Revenue centre</b>: sales against target, "
     "which is fair here because it cannot touch prices.</p>"),
    ("Place each situation in the formulation × implementation matrix and say what management should do: (a) a retailer picks a fast-growing "
     "region but opens its stores late and understaffed, sales at 60% of plan; (b) a manufacturer executes perfectly a plan to expand a product "
     "whose market shrinks 8% a year; (c) Termoibérica in 2026.",
     "<p>(a) <b>Trouble</b>: good strategy, poor execution. Fix execution (staffing, opening schedule) before touching the strategy; the risk is "
     "dropping a good plan.</p><p>(b) <b>Rescue or ruin</b>: excellent execution of a weak strategy. Use the time it buys to reposition "
     "(harvest, see Unit 6) before execution accelerates the fall.</p><p>(c) <b>Failure</b>: an implicit “copy Spain” strategy that did not fit "
     "Mexico, plus poor execution everywhere (50% of plan, three losses). Both axes need work: an explicit strategy first, then the 7S.</p>"),
    ("The Moroccan partner threatens to leave the joint venture unless a basic, low-cost unit is approved before year end. Which change "
     "tactic would you use, and what concrete offer would you make?",
     "<p>This is group resistance from a partner with real power (plant, permits, network), so the tactic is <b>negotiation and "
     "incentives</b>, backed by <b>participation</b>. Offer: the partner launches the basic unit under its <b>own brand</b>, assembled in the "
     "JV plant with Termoibérica components and a royalty; the Termoibérica brand stays on the premium range for developers and hotels; a JV "
     "board approves a joint business plan. This keeps the €2.5m of sales and the local assembly that avoids tariffs, and protects the brand.</p>"
     "<p>If no agreement is possible, exit through the clause and serve Morocco from Spain or through a distributor, keeping the brand intact.</p>"),
    ("Set a new international sales target for 2028 and check it against a leading indicator. Assume Iberia grows 2% a year and that a "
     "certified installer abroad sells half as much as one in Iberia.",
     "<p>Iberia 2028 = 192 × 1.02² = <b>€199.8m</b>. A target of €35m abroad gives 35 / (199.8 + 35) = <b>14.9%</b> of revenue, and needs "
     "(35 / 21)<sup>1/2</sup> − 1 = 29% growth a year from today's €21m.</p>"
     "<p>Leading check: in Iberia €192m / 1,400 installers = €137k per installer. Abroad at half = €69k, so €35m needs about 35 / 0.069 ≈ "
     "<b>510 certified installers</b>, against 57 today. The scorecard must therefore aim at ~300 by 2027 and ~500 by 2028; if installers "
     "lag, the sales target is not credible.</p>"),
    ("A Spanish insurer runs subsidiaries in several Latin American countries, each regulated locally, some selling through a partner bank "
     "(the situation of the Mapfre module case). Which responsibility centre, planning style and four scorecard indicators would you propose "
     "for each country?",
     "<p><b>Centre</b>: each country is an <b>investment centre</b> (insurers must hold capital per country), measured by return on that "
     "capital, with the combined ratio as its operating core.</p><p><b>Style</b>: closer to strategic planning for the large markets that "
     "share brand, IT and products; closer to financial control for small, stand-alone countries.</p>"
     "<p><b>Scorecard</b>: financial: combined ratio = (claims + expenses) / premiums, e.g. (68 + 28) / 100 = 96%, below 100% means an "
     "underwriting profit; customer: policy retention; processes: days to pay a claim; learning: share of sales through the partner bank's "
     "trained staff. Because the bank channel is a partner's, add shared KPIs to the alliance agreement.</p>"),
]
