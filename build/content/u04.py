"""Unit 4: inside the company: SWOT, value chain, VRIO, benchmarking and the portfolio matrices (M3, Inditex)."""
from svg import Svg
import bilingual.u04 as B

N = 4
TITLE = "Inside the company: SWOT, value chain, VRIO and portfolios"
SHORT = "Internal analysis"

INTRO = [
    'Unit 4 looks inside the company: what it is good at, where it creates or loses value, what rivals cannot copy and where the money should go.',
    'Tools: SWOT crossed into options, value chain, VRIO, benchmarking and the BCG, McKinsey/GE and Arthur D. Little matrices. The case is Inditex.',
    'Points come from case numbers on every item, one resource at a time in VRIO, and the figures that place each business in a matrix.',
]

KEYWORDS = [
    ("SWOT", "strengths and weaknesses inside, opportunities and threats outside; crossing them gives four kinds of strategy."),
    ("Value chain", "five primary and four support activities; the margin is what buyers pay minus the cost of all of them."),
    ("Resources and capabilities", "tangible and intangible assets, and the skill of combining them into results."),
    ("VRIO / VRIN", "valuable, rare, hard to imitate (and not substitutable), organised: the test for a sustained advantage."),
    ("Benchmarking", "measuring a process against the best, inside or outside the industry, to close the gap; it is not copying."),
    ("Relative market share", "our sales divided by the largest rival's; above 1 means we lead."),
    ("Portfolio matrix", "a map of the group's businesses on an external and an internal axis, to decide where to invest, hold or exit."),
]

SM_BIG = dict(
    title="Which internal tool answers which question",
    sm=[
        "<b>“What is our starting point?”</b> → SWOT with a case number per item, then the four crossings (4.1.1).",
        "<b>“Where do we create or lose value?”</b> → value chain, activity by activity, with costs and links (4.2.1).",
        "<b>“Is the advantage sustainable?”</b> → VRIO, one resource at a time, naming the outcome (4.3.1).",
        "<b>“How far are we from the best?”</b> → benchmarking, with the gap in euros (4.4.1).",
        "<b>“Which businesses get the money?”</b> → BCG for cash, GE for a multi-criteria view, ADL for maturity and risk (4.5.1 to 4.7.1).",
    ],
    rule="Inside tools explain why the company wins or loses; the matrices decide where the money goes.",
)


# ------------------------------------------------------------------ 4.1 SWOT (mini figure for the unit map)
def mini_swot():
    s = Svg(200, 110, "Small cross-SWOT: rows S and W, columns O and T, and the four postures attack, defend, reorient, survive.")
    s.box(70, 2, 58, 16, "O", tone="green", size=10, bold=True, rx=5, pad=2)
    s.box(136, 2, 60, 16, "T", tone="red", size=10, bold=True, rx=5, pad=2)
    s.box(4, 38, 46, 32, "S", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(4, 74, 46, 32, "W", tone="orange", size=10, bold=True, rx=5, pad=2)
    for (x, y, t) in [(70, 38, "attack"), (136, 38, "defend"), (70, 74, "reorient"), (136, 74, "survive")]:
        s.box(x, y, 58 if x == 70 else 60, 32, t, tone="white", size=9.5, rx=5, pad=2)
    s.arrow(52, 54, 68, 54, color="fg", sw=1.1)
    s.arrow(99, 20, 99, 36, color="fg", sw=1.1)
    return s.render()


# ------------------------------------------------------------------ 4.2 value chain (mini figure for the unit map)
def mini_value_chain():
    s = Svg(200, 110, "Small value chain: a support band on top, five primary chevrons, one highlighted, and the margin tip.")
    s.rect(6, 14, 142, 18, fill="blue_s", stroke="blue", rx=3)
    s.text(77, 27, "support × 4", size=9.5, color="blue", bold=True)
    labs = ["In", "Ops", "Out", "M&S", "Serv"]
    w = 28
    for i, t in enumerate(labs):
        x = 6 + i * w
        hl = i == 2
        f, st = ("orange", "orange") if hl else ("orange_s", "orange")
        pts = [(x, 38), (x + w - 3, 38), (x + w + 3, 56), (x + w - 3, 74), (x, 74), (x + (0 if i == 0 else 6), 56)]
        s.polygon(pts, fill=f, stroke=st, sw=1)
        s.text(x + w / 2 + 2, 60, t, size=9, color="white" if hl else "fg", bold=hl)
    s.polygon([(154, 14), (168, 14), (196, 44), (168, 74), (154, 74)], fill="green_s", stroke="green", sw=1.2)
    s.text(171, 48, "margin", size=9, color="green", bold=True)
    s.text(100, 96, "cost vs value, activity by activity", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ 4.3 VRIO (mini figure for the unit map)
def mini_vrio():
    s = Svg(200, 110, "Four circles V, R, I, O ticked in a chain that ends in a green sustained-advantage circle.")
    labs = [("V", "value"), ("R", "rare"), ("I", "copy?"), ("O", "organised")]
    for i, (l, d) in enumerate(labs):
        x = [15, 57, 99, 141][i]
        s.circle(x, 40, 11, tone="blue", text=l, size=11, bold=True)
        s.text(x, 68, d, size=9, color="muted")
        if i:
            s.arrow(x - 29, 40, x - 13, 40, color="fg", sw=1.1)
    s.arrow(154, 40, 169, 40, color="fg", sw=1.1)
    s.circle(184, 40, 13, tone="solid_green", text="✓", size=12, bold=True)
    s.text(100, 98, "first “no” names the outcome", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.4 benchmarking (mini figure for the unit map)
def mini_benchmarking():
    s = Svg(200, 110, "A ruler with two markers, us and the best, and the gap between them.")
    s.line(12, 58, 188, 58, color="muted", sw=1.4)
    for i in range(9):
        x = 12 + i * 22
        s.line(x, 54, x, 62, color="muted", sw=1)
    s.circle(56, 58, 7, tone="solid_orange")
    s.circle(166, 58, 7, tone="solid_blue")
    s.text(56, 44, "us", size=10, color="orange", bold=True)
    s.text(166, 44, "best", size=10, color="blue", bold=True)
    s.arrow(66, 26, 156, 26, color="red", head="both", sw=1.3)
    s.text(111, 20, "gap in €", size=9.5, color="red", bold=True)
    s.text(100, 86, "measure → learn → adapt", size=10, color="fg", bold=True)
    s.text(100, 101, "not copy", size=9.5, color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ 4.5 BCG (mini figure for the unit map)
def mini_bcg():
    s = Svg(200, 110, "Small BCG grid: star, question mark, cash cow and dog, with an arrow of cash from the cow to the question mark.")
    q = [(34, 4, "★ Star", "blue"), (118, 4, "? Question", "orange"), (34, 54, "€ Cow", "green"), (118, 54, "✕ Dog", "red")]
    for x, y, t, c in q:
        s.box(x, y, 74, 38, t, tone=c, size=10, bold=True, rx=5, pad=2)
    s.path("M98,53 L98,48 L150,48 L150,43", color="green", sw=1.4, dash="3 2", head="end")
    s.vtext(16, 48, "growth", size=9.5, color="muted")
    s.text(113, 106, "← relative share", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 4.6 McKinsey / GE (mini figure for the unit map)
def mini_ge():
    s = Svg(200, 110, "Small three-by-three grid coloured green, amber and red along the diagonals, with the three strategies.")
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    zs = {0: "green", 1: "green", 2: "orange", 3: "red", 4: "red"}
    for r in range(3):
        for c in range(3):
            s.rect(28 + c * 30, 6 + r * 30, 28, 28, fill=zt[r + c], stroke=zs[r + c], rx=3, sw=1)
    s.vtext(16, 50, "attractiveness", size=9, color="muted")
    s.text(72, 106, "position", size=9, color="muted")
    for i, (c, t) in enumerate([("green", "invest, grow"), ("orange", "selective"), ("red", "harvest, exit")]):
        y = 22 + i * 30
        s.rect(122, y - 9, 11, 11, fill=c + "_s", stroke=c, rx=2)
        s.text(138, y, t, size=9.5, anchor="start", color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.7 ADL (mini figure for the unit map)
def mini_adl():
    s = Svg(200, 110, "Industry life-cycle curve split into four stages, with three dots marked zone I, II and III.")
    s.path("M8,84 C40,82 52,30 90,24 C122,20 140,26 160,40 C172,48 182,58 192,66", color="blue", sw=2)
    for x in (50, 100, 150):
        s.line(x, 14, x, 88, color="line", dash="3 3")
    for x, t in [(29, "new"), (75, "growth"), (125, "mature"), (172, "decline")]:
        s.text(x, 102, t, size=9, color="muted")
    for x, y, t, tone in [(72, 40, "I", "solid_green"), (124, 26, "II", "solid_orange"), (176, 59, "III", "solid_red")]:
        s.circle(x, y, 9, tone=tone, text=t, size=9, bold=True)
    s.text(8, 12, "maturity × position", size=9.5, color="fg", bold=True, anchor="start")
    return s.render()

CHAPTERS = [
    dict(
        title="SWOT and the cross-SWOT",
        lead="The SWOT sums up the analysis in four boxes; crossing the boxes is what turns a list into strategic options.",
        mini=mini_swot(),
        gl="S and W are inside, O and T outside; crossing them gives four postures: attack, defend, reorient, survive.",
        steps=[dict(
            id="u4-swot",
            title="From four lists to four strategies: Inditex's cross-SWOT",
            kp="A <b>SWOT</b> sets the company's internal <b>strengths</b> and <b>weaknesses</b> next to the "
               "external <b>opportunities</b> and <b>threats</b> of its environment. On its own it only summarises the "
               "diagnosis. The <b>cross-SWOT</b> is what makes it strategic: each inside box is crossed with each outside box, and "
               "every crossing suggests a kind of option: offensive, defensive, reorientation or survival.",
            fig=B.fig_swot_frame("en"),
            ft="The framework: inside rows × outside columns, four postures",
            side=["Rows hold what the firm controls, columns what it does not; each cell uses its row to answer its column, so the SWOT ends in "
                  "options, not in four lists."],
            cap="The cross-SWOT without a company: where each box comes from and the posture each crossing gives.",
            pts=[
                ("Strengths and weaknesses", "Strengths and weaknesses are internal and, above all, relative: a strength is something the firm does "
                 "better than the rivals it meets, a weakness something it does worse. “Good designers” is not a strength if every competitor has "
                 "them. The evidence comes from the inside analysis of this unit, the value chain (4.2.1), the VRIO test (4.3.1) and benchmarking "
                 "(4.4.1), and from the numbers of Unit 5; an item without a figure from the case is only an opinion."),
                ("Opportunities and threats", "Opportunities and threats are external trends that the firm does not control but that change its "
                 "demand, its costs or its rivals. They come from PESTEL (3.2.1) and the five forces (3.3.1), and the same trend can be both, "
                 "depending on the firm: a new rule that raises everyone's costs threatens the laggards and favours whoever already complies. A fact "
                 "about the firm itself never goes here, however favourable it is."),
                ("The four crossings", "Crossing the boxes turns the diagnosis into options. <b>SO</b> (offensive) uses a strength to seize an "
                 "opportunity; <b>ST</b> (defensive) uses a strength to blunt a threat; <b>WO</b> (reorientation) fixes a weakness so the firm can "
                 "seize an opportunity, often through an alliance, an acquisition or training (7.4.1); <b>WT</b> (survival) limits the damage where a "
                 "weakness meets a threat, by cutting exposure, restructuring or exiting (7.6.1). The slides say it in one line: build on strengths, "
                 "work on weaknesses, seize opportunities and protect the company from threats."),
                ("Limits of the tool", "The SWOT is a good starting point but not an action plan: it lists, it does not choose. A strength need not "
                 "give an advantage until it passes the VRIO test; its view of the outside is narrow next to PESTEL and the five forces; it is a "
                 "snapshot of a target that keeps moving; and it tends to push strategy along a single dimension. The options in the cells must "
                 "therefore be tested with the numbers and the strategic choices of later units."),
            ],
            how=["In an exam case, build the SWOT last, from the analysis already done, with three or four items per box and a figure from the case "
                 "in each. Then write one option per crossing as a full sentence that names the two boxes it uses, and say which option the numbers "
                 "support."],
            case=dict(name="Inditex", ctx=[
                "Inditex, founded by Amancio Ortega, opened its first Zara store in A Coruña in 1975 and is today the world's largest fashion retailer, "
                "run from Arteixo with brands such as Zara, Pull&Bear, Massimo Dutti, Bershka, Stradivarius, Oysho and Zara Home. Its model is "
                "speed: new designs reach the stores within weeks, a large part of the range is made in small batches in Spain and nearby countries "
                "such as Portugal, Morocco and Turkey, and logistics centres in Spain restock the stores twice a week. Zara brings in about seventy "
                "per cent of group sales. Outside, online shopping and resale keep growing, ultra-fast online rivals such as Shein copy designs at "
                "lower prices, the EU is tightening its rules on textile waste, and in 2022 the group left Russia. The items below are public facts; "
                "the crossings are options drawn from them, not the group's announced plan."]),
            figs=[
                dict(case=True, t="Inside and outside: Inditex's SWOT, one public fact per item", fig=B.ex_swot_items("en"),
                     cap="Inditex's SWOT from public facts: strengths and weaknesses relative to rivals, opportunities and threats from the environment.",
                     side=["Speed is a strength because rivals plan their season months ahead; online growth is an opportunity, not a strength, because "
                           "Inditex does not control it."]),
                dict(case=True, t="The four crossings: one strength, the fast chain, carries SO and ST", fig=B.ex_swot_cross("en"),
                     cap="Inditex's four options as a map: each joined to the inside fact it uses and the outside trend it answers.",
                     side=["One strength, the fast, controlled chain, answers an opportunity and a threat; the two weaknesses, the dependence on "
                           "Zara and the image, need options of their own."]),
            ],
            trap="Do not put external facts in the internal boxes or the reverse: “the market grows 12% a year” is an opportunity, never a strength, even "
                 "if the company benefits from it; “we hold a 23% share” is a strength, not an opportunity.",
            sm=["S and W are inside and relative to rivals; O and T are outside, from PESTEL and the five forces; every item carries a case figure.",
                "Cross them: SO offensive, ST defensive, WO reorientation, WT survival. Inditex: its speed answers online growth and ultra-fast rivals."],
            rule="List with numbers, then cross: a SWOT without crossings is only a diagnosis.",
        )],
    ),
    dict(
        title="Porter's value chain",
        lead="Split the company into the activities that create value and find where the margin is made or lost.",
        mini=mini_value_chain(),
        gl="Five primary and four support activities; the margin is what buyers pay minus the cost of all nine.",
        steps=[dict(
            id="u4-value-chain",
            title="Nine activities and their links: Inditex's quick-response chain",
            kp="The <b>value chain</b> splits a company into the activities through which it creates value for its buyers: "
               "<b>five primary activities</b> that make, move, sell and service the product, and <b>four support activities</b> that serve all of "
               "them. Value is what buyers are willing to pay; the <b>margin</b> is that value minus the cost of all nine activities. Read activity "
               "by activity, the chain shows where the firm makes or loses its margin and, through the <b>links</b> between "
               "activities, where an advantage is hard to copy.",
            fig=B.fig_vc_frame("en"),
            ft="The framework: five primary and four support activities, one margin",
            side=["Support activities span the whole chain; primary ones flow towards the buyer. The margin closes the chain, and the dashed link "
                  "shows that activities affect each other."],
            cap="Porter's value chain without a company: what each of the nine activities covers, the margin, and a link between two activities.",
            pts=[
                ("Primary activities", "The five primary activities follow the product from its inputs to the buyer: inbound logistics receives and "
                 "stores the inputs, operations turns them into the product, outbound logistics stores and delivers it, marketing and sales get buyers "
                 "to choose and pay for it, and service keeps its value after the sale. Their weight varies by industry: in fashion retail logistics "
                 "and stores dominate, in software operations is small and service large. For each one the analysis asks what it costs and what it "
                 "adds to what the buyer pays."),
                ("Support activities", "The four support activities run across the whole chain: procurement (how and from whom every input is bought), "
                 "technology development (R&D, product and process design, IT), human resource management (hiring, training, pay and incentives in "
                 "every activity) and firm infrastructure (planning, finance, legal, management and its systems). They are easy to overlook because "
                 "they make nothing themselves, but they decide how well every primary activity works, and an organisational strength often hides "
                 "here (the 7S, 10.2.1)."),
                ("Margin", "The margin is the value buyers pay minus the total cost of the nine activities, so it grows in two ways: by lowering the "
                 "cost of some activities (the cost drivers of 6.2.1: scale, experience, location) or by raising what buyers pay through uniqueness "
                 "built into them. An activity that costs more is not a problem if it raises value by more, so the analysis must read both sides, "
                 "cost and value, activity by activity."),
                ("Links", "Activities are not independent: how one is run changes the cost or the value of another. Better design can cut service "
                 "costs; faster logistics can cut stock and markdowns. Links also reach outside the firm, to suppliers' and buyers' chains, which is "
                 "where integration decisions start (7.2.1). An advantage built on links is harder to imitate than one built on a single activity, "
                 "because a rival has to copy the whole system (4.3.1)."),
                ("Costing the chain", "To use the chain with numbers, assign the firm's costs to each activity, do the same for a rival or a benchmark "
                 "(4.4.1) and compare them activity by activity, together with what each one earns per unit. The comparison shows where the firm is "
                 "cheaper or dearer and whether the extra cost buys a higher price, which turns the chain from a list into a diagnosis of the margin."),
            ],
            how=["In an exam case, fill the nine boxes with facts from the case rather than with the generic definitions, then point to the one or two "
                 "activities, or the link, where the firm differs from its rivals and say what that does to cost or to value. If the case gives costs, "
                 "build the activity-by-activity comparison and close with the margin."],
            case=dict(name="Inditex", ctx=[
                "Inditex runs most of its chain itself. Designers and commercial teams at the head office in Arteixo decide what to make; fabric is "
                "bought centrally; much of the range is made in small batches by the group's own and nearby factories in Spain, Portugal, Morocco and "
                "Turkey, while longer-lasting basics come from Asia; everything passes through logistics centres in Spain, which ship to the stores "
                "twice a week; store managers report what sells and order accordingly; and the group spends little on advertising, relying on stores "
                "on prime streets and its online shop. Making near Spain costs more than sourcing everything in Asia, but it lets the group buy only "
                "part of each season in advance and sell more at full price. The euros per garment below are illustrative, chosen to make each "
                "point of the theory visible."]),
            figs=[
                dict(case=True, t="Primary and support activities: Inditex's speed is built in four of nine", fig=B.ex_vc_chain("en"),
                     cap="The nine activities side by side, a typical mid-market chain sourcing in Asia against Inditex, and how far each one differs "
                         "(the typical chain is illustrative).",
                     side=["Procurement, HR, operations and outbound logistics are where Inditex departs from a typical chain; inbound logistics and "
                           "service look much like a rival's."]),
                dict(case=True, t="Margin: making near Spain costs €1.20 more a garment and saves €3.00",
                     fig=B.ex_vc_margin("en"),
                     cap="Cost per garment by activity for a mid-market chain sourcing in Asia and for Inditex, with a €30 list price and the unsold "
                         "rest marked down 40% (illustrative).",
                     side=["Inditex spends more on operations and logistics and less on marketing; the extra €1.20 saves €3.00 of markdowns, so the "
                           "margin rises by €1.80."]),
                dict(case=True, t="Links: the store-to-design loop, not one activity, is the advantage", fig=B.ex_vc_links("en"),
                     cap="The loop that links Inditex's stores, design teams, nearby factories and logistics centres, against a traditional chain.",
                     side=["Rivals have each box too; what they lack is sales data that reach design and production within days, which is why VRIO "
                           "finds the loop hard to imitate."]),
            ],
            trap="Do not mix the two groups. Training staff is HR (support), not service; baggage handling at an airline is a primary activity "
                 "(operations), while the buy-or-lease decision on aircraft is procurement and lobbying is firm infrastructure.",
            sm=["Five primary and four support activities; margin = what buyers pay − the cost of all nine; read cost and value activity by activity.",
                "Then look for the link: Inditex pays €1.20 more a garment to make near Spain and saves €3.00 of markdowns (illustrative)."],
            rule="Margin = value to the buyer minus the cost of all nine activities; look for the link rivals cannot copy.",
        )],
    ),
    dict(
        title="Resources, capabilities and the VRIO test",
        lead="The resource-based view asks what the company has that rivals cannot get or copy; VRIO is the test.",
        mini=mini_vrio(),
        gl="Valuable, rare, hard to imitate, organised: the first ‘no’ tells you how long the advantage lasts.",
        steps=[dict(
            id="u4-vrio",
            title="From resources to a sustained advantage",
            kp="The <b>resource-based view</b> explains why firms in the same industry perform differently by what each one has and knows how to do. "
               "<b>Resources</b> are the assets a firm owns or controls, tangible or intangible; <b>capabilities</b> are its "
               "ability to combine them into results. Not every resource gives an advantage, and the <b>VRIO</b> test sorts them: to sustain one, a "
               "resource or capability must be <b>valuable</b>, <b>rare</b>, <b>hard to imitate</b> and exploited by an <b>organisation</b> built "
               "for it, and the first “no” names the outcome.",
            fig=B.fig_vrio_frame("en"),
            ft="The framework: four questions; the first “no” names the outcome",
            side=["Ask the questions in order, one resource at a time: a “no” stops the test and names the outcome; four yeses give an advantage "
                  "that lasts while its sources hold."],
            cap="The VRIO ladder without a company: each question, the outcome when the answer is no, and what that outcome means.",
            pts=[
                ("Resources", "Resources are what the firm owns or controls. Tangible resources can be seen and counted: plants, stores, logistics "
                 "centres, systems, cash. Intangible resources cannot: brands, reputation, know-how, patents, relationships with suppliers and "
                 "customers, culture. Intangibles are usually the stronger source of advantage because they are harder to buy or copy, and most of "
                 "them never appear on the balance sheet."),
                ("Capabilities", "A capability is the firm's ability to combine resources so that they produce a result, such as launching products "
                 "quickly or running stores at low cost. It lives in routines, the repeated ways in which people coordinate across activities, which "
                 "is why it often sits in the links of the value chain (4.2.1). Ordinary resources can make an extraordinary capability, and the "
                 "capability, not each resource, is usually what passes the test."),
                ("The VRIO questions", "<b>Valuable</b>: does it cut cost or raise what buyers pay? If not, it is a disadvantage. <b>Rare</b>: do few "
                 "rivals have it? If many do, it only gives parity. <b>Hard to imitate</b>: is it costly to copy, with no substitute that does the "
                 "same job (the N of VRIN)? If not, the advantage is temporary. <b>Organised</b>: do structure, systems and incentives let the firm "
                 "exploit it? If not, the advantage stays unused. Only four yeses give a sustained competitive advantage."),
                ("Sources of inimitability", "A resource is hard to imitate for four reasons: physical uniqueness (a location, a licence), path "
                 "dependence (it was built over a long history that cannot be bought quickly), causal ambiguity (rivals cannot tell which part makes it "
                 "work) and social complexity (it rests on trust, culture and relationships). An advantage lasts as long as these hold, so the analysis "
                 "should name the ones that protect it."),
                ("Organisation", "The O asks whether the firm is set up to capture the value: structure, management systems, incentives and culture "
                 "(the 7S, 10.2.1). A firm can own a valuable, rare and inimitable resource and still waste it if decisions are taken in the wrong "
                 "place or people are rewarded for something else. When the O fails, the fix is organisational, not a new resource."),
            ],
            how=["In an exam case, list the firm's main resources and the capability that combines them, then run the ladder one resource at a time "
                 "in a short table, with the case evidence behind each yes and a stop at the first no. Close by saying which resource sustains the "
                 "advantage and which source of inimitability protects it."],
            case=dict(name="Inditex", ctx=[
                "Taken one by one, Inditex's resources are not exceptional: logistics centres in Spain, own and nearby factories, stores on prime "
                "streets, RFID tags on its garments, a single stock for stores and online, designers and commercial teams in Arteixo, and net cash. "
                "What rivals have found hard to match for decades is the way the group combines them into quick response: new designs in the stores "
                "within weeks and restocking twice a week, with store managers deciding what to order. The system was built step by step from the "
                "founder's first workshops in the 1970s, while many large chains have since tried to speed up their own supply chains. The VRIO "
                "answers below are judgements from public facts, not the group's own assessment."]),
            figs=[
                dict(case=True, t="Resources and capabilities: ordinary assets combine into quick response",
                     fig=B.ex_vrio_resources("en"),
                     cap="Inditex's tangible and intangible resources, the capability that combines them and what it delivers.",
                     side=["A rival can buy or build every resource on the left; the capability in the middle is what delivers full-price sales and "
                           "frequent visits."]),
                dict(case=True, t="The VRIO test: what rivals can buy gives parity; the system lasts", fig=B.ex_vrio_table("en"),
                     cap="The VRIO ladder run on four Inditex resources, stopping at the first no.",
                     side=["Stores and RFID are valuable but common; a hit design is copied within weeks; the brand and the quick-response system "
                           "pass all four questions."]),
                dict(case=True, t="Hard to imitate: rivals see every piece but cannot rebuild the whole",
                     fig=B.ex_vrio_inimit("en"),
                     cap="Why the combination is hard to imitate: three sources of inimitability and the organisation that exploits it.",
                     side=["Path dependence, causal ambiguity and social complexity protect the system; the O holds because store managers and "
                           "designers are given the decisions."]),
            ],
            trap="A capability is not a resource: the course quiz on Gillette combining several technologies to lead the razor market wants "
                 "“organisational capabilities”, not tangible or intangible resources. And “hard to imitate” is not “patented”: patents expire "
                 "and can be invented around.",
            sm=["Resources (tangible, intangible) combine into capabilities; VRIO tests one at a time: valuable, rare, hard to imitate, organised.",
                "The first no names the outcome. Inditex: stores give parity, a hit design a head start, the quick-response system lasts."],
            rule="One resource at a time; the first “no” names the outcome.",
        )],
    ),
    dict(
        title="Benchmarking against the best",
        lead="Measure a process against whoever does it best, inside or outside the industry, and turn the gap into a target.",
        mini=mini_benchmarking(),
        gl="Pick the KPI, find the best, value the gap in €, learn how they do it, adapt; never just copy.",
        steps=[dict(
            id="u4-benchmarking",
            title="Measuring the gap and turning it into money",
            kp="<b>Benchmarking</b> measures a process or a result of the firm against whoever does it best, a rival, another unit of the group or "
               "a firm in another industry, in order to understand how the best achieves it and to close the gap. It is a systematic and continuous "
               "process rather than a one-off comparison, and it is not copying: the slides stress that it is neither imitation nor plagiarism but "
               "learning, adapted to the firm's own chain.",
            fig=B.fig_bm_frame("en"),
            ft="The framework: five steps, three references, a gap valued in euros",
            side=["The loop repeats because the best keeps moving; a gap only drives action once it has a value in euros and a dated target."],
            cap="Benchmarking without a company: the five steps, the three kinds of reference, how to value the gap and how to get the data.",
            pts=[
                ("Choose the KPI", "Start from a process that matters for the strategy and pick the KPIs (5.6.1) that measure it: lead time, cost per "
                 "unit, share sold at full price, stock turns, customer satisfaction. A KPI chosen because its data are easy to find, rather than "
                 "because it drives the margin, gives a precise answer to the wrong question."),
                ("Choose the reference", "There are three kinds of reference. <b>Competitive</b> benchmarking compares with the best direct rival, "
                 "usually in the firm's strategic group (3.5.1). <b>Internal</b> benchmarking compares units of the same group, which is easy because "
                 "the data are at hand. <b>Functional</b> benchmarking looks for the best at a function in any industry, which often gives the largest "
                 "leaps. The data can be bought, exchanged in an alliance, obtained in a merger or brought in by hiring people or advisers who know "
                 "the other firm."),
                ("Measure the gap in euros", "A gap in percentage points does not tell management whether it is worth closing, so convert it: the "
                 "difference in the KPI × the volume it applies to × the value of one unit of the KPI. The figure ranks the gaps, justifies the "
                 "investment needed to close them and becomes a target with a date, which the Balanced Scorecard then tracks (10.7.1)."),
                ("Learn how, then adapt", "The best's result comes from a system, not from one visible practice, so the key step is to understand the "
                 "mechanism behind the gap and then adapt it to the firm's own chain, resources and customers. Copying a visible piece without the "
                 "system behind it adds cost and leaves the gap open, because of the causal ambiguity of 4.3.1."),
            ],
            how=["In an exam case, name the process and its KPI, choose and justify the reference, set the two values side by side and turn the gap into "
                 "euros a year; then explain the mechanism that produces it and propose an adapted target with a date and an owner."],
            case=dict(name="Inditex", ctx=[
                "Inditex is the reference that most fashion chains benchmark against, because it sells an unusually large part of its range at full "
                "price: its designs reach the stores within weeks, so less of each season is bought on a guess and fewer garments end up in the sales. "
                "The slides below take a hypothetical mid-market fashion chain in Inditex's strategic group, which sources mostly in Asia and plans "
                "its season months ahead. Its figures, and the values used for Inditex's lead time, full-price share, stock turns and online share, "
                "are illustrative, chosen to make each point of the theory visible."]),
            figs=[
                dict(case=True, t="Choose the KPI and the reference: four KPIs against Inditex", fig=B.ex_bm_kpis("en"),
                     cap="Four KPIs of a mid-market chain against Inditex, its competitive reference (illustrative figures).",
                     side=["All four gaps point the same way but weigh differently: lead time drives the others, and full-price sales is the KPI that "
                           "turns straight into euros."]),
                dict(case=True, t="Measure the gap in euros: 25 points of full-price sales = €60m a year", fig=B.ex_bm_value("en"),
                     cap="Revenue from €600m of stock at list price, the unsold rest marked down 40%, at the chain's 60%, its 70% target and "
                         "Inditex's 85% (illustrative).",
                     side=["Each point of full-price share is worth 600 × 1% × 40% = €2.4m a year: the 10-point target is worth €24m, the whole gap "
                           "€60m."]),
                dict(case=True, t="Learn how, then adapt: cut lead time where fashion moves fastest",
                     fig=B.ex_bm_learn("en"),
                     cap="The mechanism behind the gap, for the chain and for Inditex, and the adapted target.",
                     side=["Copying Inditex's stores or prices would leave the gap open; shortening the lead time of the fast-changing part of the "
                           "range attacks its cause."]),
            ],
            trap="Benchmarking is not copying the leader's product or brand: the slides stress that it is neither imitation nor plagiarism. Copying a "
                 "result without the system that produces it rarely works (causal ambiguity, 4.3.1).",
            sm=["Choose the KPI and the reference (competitive, internal, functional), measure the gap in euros, learn how, adapt with a dated target.",
                "The chain against Inditex: 25 points of full-price sales = €60m a year; 70% by 2028 = €24m, through shorter lead times."],
            rule="A benchmark is only useful once the gap has a number and a target date.",
        )],
    ),
    dict(
        title="The BCG growth-share matrix",
        lead="Place each business by market growth and relative share to decide where the group's cash comes from and where it goes.",
        mini=mini_bcg(),
        gl="Growth cut-off 10%, relative share cut-off 1: cows fund stars and chosen question marks; dogs are harvested or sold.",
        steps=[dict(
            id="u4-bcg",
            title="Plotting a portfolio: relative share, growth and cash",
            kp="A group with several businesses must decide where its money goes. The <b>BCG growth-share matrix</b> places each business by two "
               "numbers: the <b>growth of its market</b> and its <b>relative market share</b>, its sales divided by "
               "those of its largest rival. Because share lowers cost through the experience curve and growth calls for investment, the four boxes "
               "describe the cash each business generates or consumes: <b>stars</b>, <b>question marks</b>, <b>cash cows</b> "
               "and <b>dogs</b>.",
            fig=B.fig_bcg_frame("en"),
            ft="The framework: market growth × relative share, four cash profiles",
            side=["Share on a log scale with the cut at 1, growth with the cut near 10%; cash flows from the cows, which need little, to the stars "
                  "and the chosen question marks."],
            cap="The BCG matrix without a company: the axes and cut-offs, each box with its cash profile and strategy, and the flows of cash.",
            pts=[
                ("Relative share and market growth", "Relative share is the business's sales divided by those of its largest rival, or of the second "
                 "if the business leads, so it is above 1 only for the leader; it is drawn on a logarithmic scale with the cut at 1. Market growth is "
                 "the growth of the whole market, not of the firm, with a cut-off near 10% a year in the course. The area of each circle shows the "
                 "business's sales, so the picture also shows how much of the group each one is."),
                ("Stars", "High growth and high share: the business leads a market that is still growing. It generates a lot of cash but needs a lot "
                 "too, for capacity and stock to keep its lead, so its cash flow is roughly balanced. The strategy is to invest to hold the lead, "
                 "because when the market slows a star that kept its share becomes a cash cow."),
                ("Cash cows", "Low growth and high share: the leader of a mature market. Its share gives it the lowest cost through the experience "
                 "curve, and the slow market needs little investment, so it generates a large surplus. The strategy is to hold the position, keep "
                 "costs low and use the cash to fund the rest of the group, without starving the cow itself."),
                ("Question marks", "High growth and low share: the business is in an attractive market but behind the leader, so it consumes a lot of "
                 "cash just to keep up. The group cannot back them all: it should pick the few that can become leaders, invest heavily in them, by "
                 "building, allying or buying (7.4.1), and drop or sell the rest."),
                ("Dogs", "Low growth and low share: little cash either way and weak prospects. The options are to harvest (minimum investment, take the "
                 "cash), to refocus on a profitable niche, or to sell the business or fold it into another one (7.6.1). The matrix only flags them: a "
                 "dog may still be profitable or serve the rest of the group, so its margin has to be checked before deciding."),
                ("Balance and limits", "A healthy portfolio has cows that fund stars and a few chosen question marks, and few dogs. The matrix is "
                 "simple and shows the flows of cash clearly, but it rests on two variables only: share is not profit, the definition of the market "
                 "changes the result, and synergies between businesses are ignored. The GE (4.6.1) and ADL (4.7.1) matrices add the missing criteria."),
            ],
            how=["In an exam case, compute relative share and market growth for each business in a small table, place them on the matrix with circles "
                 "sized by sales, say where the cash comes from and where it should go, and add one sentence on what the matrix leaves out."],
            case=dict(name="Inditex", ctx=[
                "Inditex is a group of brands, each aimed at a different customer: Zara, the flagship; Pull&Bear and Bershka for young customers; "
                "Stradivarius for young women; Massimo Dutti upmarket; Oysho for underwear, homewear and sportswear; Zara Home for the home; and "
                "Uterqüe for accessories, until it was folded into Massimo Dutti. The course places the brands on the BCG with 2015 data: Bershka a "
                "star, Zara and Stradivarius cash cows, Massimo Dutti, Oysho and Zara Home question marks, and Pull&Bear and Uterqüe dogs. The sales "
                "below are approximate, and the rivals and growth rates are illustrative, set to reproduce that placement."]),
            figs=[
                dict(case=True, t="Relative share and growth: the numbers that place each brand (2015)",
                     fig=B.ex_bcg_calc("en"),
                     cap="Relative share and market growth for Inditex's eight brands in 2015 (sales approximate; rivals and growth illustrative).",
                     side=["Only Zara, Bershka and Stradivarius lead their segments; the market's growth, not the brand's, splits stars from cows "
                           "and question marks from dogs."]),
                dict(case=True, t="Cash cows: Zara and Stradivarius bring 71% of sales and fund the rest", fig=B.ex_bcg_plot("en"),
                     cap="Share of Inditex's 2015 sales in each BCG box, brand by brand, and where the cows' cash goes (sales approximate).",
                     side=["Zara alone is about two thirds of the group: the cows can fund the star and every question mark, so the choice is where "
                           "the cash earns most, not whether there is cash."]),
                dict(case=True, t="Dogs: Uterqüe folded into Massimo Dutti, Pull&Bear kept", fig=B.ex_bcg_dog("en"),
                     cap="The two dogs of the 2015 exercise and two different decisions.",
                     side=["The matrix flags dogs, it does not decide: a tiny brand was folded in, a large one with its own customers was kept, and the "
                           "GE view explains why."]),
            ],
            trap="Relative share is not market share: a 15% share is a relative share of 1.5 if the next rival has 10%. And the growth axis is the "
                 "market's growth, not the company's own sales growth.",
            sm=["Relative share = our sales ÷ the largest rival's (log scale, cut at 1); market growth cut near 10%; circles sized by sales.",
                "Cows fund stars and chosen question marks; dogs are harvested, refocused or sold. Inditex 2015: Zara the cow, Bershka the star."],
            rule="Relative share = our sales / largest rival; the growth is the market's.",
        )],
    ),
    dict(
        title="The McKinsey/GE matrix",
        lead="A nine-cell matrix that replaces growth and share with weighted scores for industry attractiveness and competitive position.",
        mini=mini_ge(),
        gl="Nine cells, three zones: invest and grow, selective, harvest or divest; each axis is a weighted score.",
        steps=[dict(
            id="u4-ge",
            title="Weighted scores, nine cells and three zones",
            kp="The <b>McKinsey/GE matrix</b> answers the same question as the BCG, where the group's money should go, with richer axes. Instead of "
               "market growth it uses <b>industry attractiveness</b>, and instead of relative share <b>competitive "
               "position</b>, each built as a <b>weighted score</b> of several factors. The nine cells fall into three "
               "zones: <b>invest and grow</b>, <b>selective</b> investment, and <b>harvest or divest</b>.",
            fig=B.fig_ge_frame("en"),
            ft="The framework: attractiveness × position, nine cells, three zones",
            side=["Each axis is a weighted score from 1 to 5, split into low, medium and high; the colours fall along the diagonals, from growth at "
                  "the top left to exit at the bottom right."],
            cap="The GE matrix without a company: the nine cells in three zones, and the factors and weighted score behind each axis.",
            pts=[
                ("Industry attractiveness", "The vertical axis is external: how attractive the industry is for any firm in it. Its factors include "
                 "market size and growth, average margins, the intensity of rivalry, entry barriers, cyclicality and risk, so the five forces (3.3.1) "
                 "and PESTEL (3.2.1) feed it. Growth becomes one factor among several, and a large, profitable but slow market can still score high."),
                ("Competitive position", "The horizontal axis is internal: how strong the business is against its rivals in that industry. Its "
                 "factors include relative share, brand, product quality, cost position, distribution and technology, so it draws on the value chain "
                 "(4.2.1), VRIO (4.3.1) and benchmarking (4.4.1). Share, again, is one factor among several."),
                ("Weighted scoring", "For each axis, choose the factors, give each a weight so that the weights add up to 1, score the business from 1 "
                 "to 5 on each and add weight × score. The result, between 1 and 5, is split into thirds: low below 2.33, medium up to 3.67, high "
                 "above. The cell is therefore the result of explicit factors and weights, which can be discussed and changed, not an opinion."),
                ("Three zones", "The three cells of the top-left corner form the <b>invest and grow</b> zone: attractive industries where the business "
                 "is strong. The diagonal from bottom left to top right is <b>selective</b>: invest only for a clear purpose, such as improving the "
                 "position or holding a profitable niche. The three cells of the bottom-right corner are <b>harvest or divest</b>: take the cash or "
                 "exit (7.6.1)."),
                ("GE against BCG", "Because it adds criteria the BCG leaves out, the GE can disagree with it: a business in a slow market can be a dog "
                 "on the BCG and still sit in the selective centre of the GE if its industry is large and profitable and its brand strong. Its price "
                 "is subjectivity: two analysts can choose different factors, weights and scores and place the same business in different cells."),
            ],
            how=["In an exam case, set out the factors and weights of each axis, score the business from the case data, show the two weighted sums, "
                 "place it on the grid and name the zone and the strategy. If the BCG was asked too, say where the two matrices agree and why they "
                 "differ."],
            case=dict(name="Inditex", ctx=[
                "The course also places Inditex's brands on the GE matrix, with 2010 data: Zara alone in the invest-and-grow corner, most other "
                "brands in the selective centre, and Oysho and Uterqüe in the bottom row, to harvest or rethink; Uterqüe was later folded into Massimo "
                "Dutti. Fashion retail is a huge market with good margins for the leaders and fierce rivalry, which is why the factors matter more "
                "than growth alone. The factors, weights and scores below are illustrative judgements from public facts, set to reproduce the "
                "course's placement; they show how the scores are built, not the group's own assessment."]),
            figs=[
                dict(case=True, t="Weighted scoring: Zara's factors, not an opinion, put it top left", fig=B.ex_ge_score("en"),
                     cap="Zara's two weighted scores, factor by factor (illustrative weights and scores).",
                     side=["Size, margins and barriers make the industry attractive despite fierce rivalry; brand and speed make Zara's position "
                           "strong, so it lands in invest and grow."]),
                dict(case=True, t="Three zones: only Zara gets growth money, five brands selective money", fig=B.ex_ge_plot("en"),
                     cap="Inditex's brands sorted into the three zones after the course's 2010 exercise, each with its two weighted scores "
                         "(illustrative).",
                     side=["Five of the eight brands are selective: they get money only for a purpose, such as growing online or abroad; Oysho and "
                           "Uterqüe are harvested or rethought."]),
                dict(case=True, t="GE against BCG: Pull&Bear moves from dog to selective bet",
                     fig=B.ex_ge_vs_bcg("en"),
                     cap="Pull&Bear on the BCG (2015 exercise) and on the GE (illustrative scores).",
                     side=["The BCG sees only 0.70 and 4%; the GE adds the size and margins of the market and the brand, and moves Pull&Bear from "
                           "harvest to selective investment."]),
            ],
            trap="The scores are subjective: two analysts can place the same business in different cells. Say which factors and weights you used, "
                 "and keep the axes apart (attractiveness is external, position is internal).",
            sm=["Attractiveness (external) × position (internal), each Σ weight × score from 1 to 5; nine cells in three zones.",
                "Invest and grow, selective, harvest or divest. Inditex 2010: only Zara in the top-left corner; Pull&Bear selective, not a dog."],
            rule="Weights × scores on each axis; the cell is a result, not an opinion.",
        )],
    ),
    dict(
        title="The Arthur D. Little matrix",
        lead="Crosses the industry's life-cycle stage with five levels of competitive position to read the risk and the strategy each business can afford.",
        mini=mini_adl(),
        gl="Four stages of maturity × five positions; zone I develops naturally, zone II selectively, zone III withdraws.",
        steps=[dict(
            id="u4-adl",
            title="Industry maturity, competitive position and risk",
            kp="The <b>Arthur D. Little matrix</b> crosses the <b>maturity of the industry</b>, its stage in the life cycle (embryonic, growth, "
               "maturity, ageing), with the <b>competitive position</b> of the business, on five levels from dominant to marginal. Each cell carries "
               "two risks, the industry's and the firm's, and falls into one of three zones that set the strategy the business can afford: "
               "<b>natural development</b>, <b>selective development</b> or <b>withdrawal</b>.",
            fig=B.fig_adl_frame("en"),
            ft="The framework: industry maturity × competitive position, three zones",
            side=["Industry risk falls as the industry matures; competitive risk rises as the position weakens. The zone follows from the two risks "
                  "together."],
            cap="The ADL matrix without a company: four stages of maturity, five positions, the three zones and the direction in which each risk rises.",
            pts=[
                ("Industry maturity", "The horizontal axis is the industry's stage in its life cycle (6.6.1), judged by its growth, the stability of "
                 "its technology and market shares, the number of rivals and the entry barriers. Embryonic industries grow fast with unclear rules; "
                 "growing ones attract entrants; mature ones have stable shares and known rules; ageing ones shrink and consolidate. It is the stage "
                 "of the industry, not the growth of the firm's own sales."),
                ("Competitive position", "The vertical axis has five levels. A <b>dominant</b> business sets the rules of its industry; a <b>strong</b> "
                 "one can follow its own strategy without being threatened; a <b>favourable</b> one has strengths in some segments; a <b>weak</b> one "
                 "survives but cannot sustain its results; a <b>marginal</b> one is barely viable. The judgement draws on share, but also on the value "
                 "chain, VRIO and benchmarking."),
                ("The two risks", "Industry risk is highest in young industries, where demand, technology and rules are still uncertain, and lowest in "
                 "mature ones. Competitive risk is highest for weak and marginal positions, which can be pushed out. A mature industry therefore "
                 "carries low industry risk, and the risk of a business in it depends mostly on its position."),
                ("Three zones", "<b>Zone I, natural development</b>, covers strong positions at most stages: invest to grow with the market, or hold "
                 "the lead and generate cash. <b>Zone II, selective development</b>, covers the middle: improve the position, find a niche or prove the "
                 "business before investing more, often with a partner or a deadline. <b>Zone III, withdrawal</b>, covers weak positions in older "
                 "industries: harvest the cash, sell or close (7.6.1)."),
                ("ADL against BCG and GE", "ADL keeps the BCG's logic of an external and an internal axis but replaces market growth with the stage of "
                 "the industry, which adds a reading of risk; like the GE, its position axis is a judgement over several factors. All three are "
                 "simple and intuitive but only indicative: two dimensions, a static picture, and wrong decisions if they are read mechanically."),
            ],
            how=["In an exam case, justify the stage of each business's industry and its position with case facts, place it in its cell, name the zone "
                 "and the two risks it carries, and give a strategy with its means and, in zone II, a deadline."],
            case=dict(name="Inditex", ctx=[
                "Inditex's businesses sit in industries at different stages. Mainstream fashion retail, which Zara leads, is mature; sportswear, where "
                "Oysho has added activewear to its underwear and homewear, has kept growing; home goods, Zara Home's industry, is mature; and the "
                "resale of second-hand clothing, which the group entered with Zara Pre-Owned in 2022, is still young. Uterqüe, a small accessories "
                "brand in a mature industry, was folded into Massimo Dutti. The stages and positions below are judgements from public facts, not the "
                "group's own assessment."]),
            figs=[
                dict(case=True, t="Three zones: in mature industries, position alone sets the zone", fig=B.ex_adl_plot("en"),
                     cap="Three Inditex businesses in mature industries on a ladder of positions, and two in younger industries (stages and "
                         "positions are judgements from public facts).",
                     side=["Zara, Zara Home and Uterqüe all face mature industries, so their positions alone split them into zones I, II and III; "
                           "Oysho's growing market lifts it to zone I."]),
                dict(case=True, t="The two risks: resale carries the industry's, Uterqüe the position's", fig=B.ex_adl_life("en"),
                     cap="The same businesses on the industry life cycle, with the position, the risks and the zone of each.",
                     side=["Zara Pre-Owned is young and weak, so it is a test with a deadline; Uterqüe faced known rules but held a marginal position, "
                           "so the group withdrew it."]),
            ],
            trap="Do not confuse ADL's horizontal axis with market growth (BCG): it is the stage of the industry's life cycle. And a mature industry "
                 "carries <b>low</b> industry risk, not high: the rules are known and change slowly.",
            more='<div class="tbl"><table><thead><tr><th>Matrix</th><th>External axis</th><th>Internal axis</th><th>Best for</th><th>Main limit</th></tr></thead><tbody>'
                 "<tr><td>BCG</td><td>Market growth</td><td>Relative market share</td><td>Cash flows between businesses</td><td>Two variables only; share is not profit</td></tr>"
                 "<tr><td>McKinsey/GE</td><td>Industry attractiveness (weighted)</td><td>Competitive position (weighted)</td><td>Prioritising investment with several criteria</td><td>Subjective weights and scores</td></tr>"
                 "<tr><td>ADL</td><td>Industry maturity (4 stages)</td><td>Competitive position (5 levels)</td><td>Strategy and risk by life-cycle stage</td><td>Attractiveness reduced to maturity</td></tr>"
                 "</tbody></table></div>",
            sm=["Industry maturity (4 stages) × competitive position (5 levels); zone I natural, zone II selective, zone III withdrawal.",
                "Maturity lowers industry risk, a strong position lowers competitive risk. Inditex: Zara zone I, Pre-Owned zone II, Uterqüe zone III."],
            rule="Stage of the industry × strength of the position = the risk the business can afford.",
        )],
    ),
]

EXS = [
    ("A tools group has four businesses. Power tools: sales €200m, market growth 4%, largest rival €150m. Garden robots: €30m, market growth 25%, "
     "we lead and the second sells €20m. Hand tools: €60m, growth 1%, leader €180m. Smart sensors: €10m, growth 30%, leader €40m. Place them in "
     "the BCG and say where the cash should go.",
     "<p>Relative shares: power tools 200 / 150 = <b>1.33</b> (growth 4%) → <b>cash cow</b>; garden robots 30 / 20 = <b>1.5</b> (25%) → "
     "<b>star</b>; hand tools 60 / 180 = <b>0.33</b> (1%) → <b>dog</b>; smart sensors 10 / 40 = <b>0.25</b> (30%) → <b>question mark</b>.</p>"
     "<p>Power tools are 200 / 300 = 67% of sales: they fund the group. Their cash goes first to garden robots, to keep the lead while the market "
     "grows, and then to smart sensors only if there is a credible path to leadership (for example a partner or an acquisition); otherwise exit. "
     "Hand tools: harvest (minimum investment) or sell.</p>"),
    ("Grupo Alba scores its coffee business. Attractiveness: size 0.20 × 4, growth 0.30 × 2, margins 0.20 × 3, rivalry 0.15 × 3, entry barriers "
     "0.15 × 3. Position: relative share 0.30 × 5, brand 0.25 × 4, distribution 0.25 × 4, cost 0.20 × 3.5. Where is it in the GE matrix and what "
     "does that mean?",
     "<p>Attractiveness = 0.8 + 0.6 + 0.6 + 0.45 + 0.45 = <b>2.9</b> (medium). Position = 1.5 + 1.0 + 1.0 + 0.7 = <b>4.2</b> (strong).</p>"
     "<p>Medium attractiveness × strong position = the green zone next to the top-left corner: <b>invest selectively to hold and grow</b> the "
     "lead, keep costs down and use the cash it generates for plant drinks. Note that BCG called it a cash cow; GE agrees that it is strong, but "
     "its medium attractiveness says it deserves maintenance investment, not a growth budget.</p>"),
    ("Run the VRIO test on four Termoibérica resources: (a) the Paterna plant; (b) the efficiency of its heat pumps for the Mediterranean "
     "climate; (c) the network of 1,400 certified installers; (d) Climas del Norte, the Mexican distributor it bought for €11m.",
     "<p>(a) Plant: valuable, but rivals have plants too → <b>parity</b>.</p>"
     "<p>(b) Product efficiency: valuable and rare in Iberia today, but Japanese and Chinese groups can match it in a few product cycles → "
     "<b>temporary advantage</b>.</p>"
     "<p>(c) Installer network: valuable (92% of sales go through installers and distributors), rare, hard to imitate (path dependence since 1987 "
     "and social complexity: trust and a points programme) and organised → <b>sustained advantage</b> in Iberia. Abroad it hardly exists "
     "(35, 22 and 0 installers).</p>"
     "<p>(d) Climas del Norte: valuable and rare (a network of developers), but the company is not organised to exploit it: a product that does "
     "not fit and decisions taken in Paterna → <b>unused advantage</b>.</p>"),
    ("Build a cross-SWOT for Termoibérica with one strategy per cell, using the case data.",
     "<p><b>S</b>: 23% Iberian share, 1,400 installers, 9.8% margin above the European average. <b>W</b>: 9.9% of sales abroad (plan 18%), "
     "12-week lead time to Chile, centralised decisions. <b>O</b>: EU renovation subsidies, energy-efficiency rules in Chile. <b>T</b>: Asian "
     "rivals 20% cheaper in Iberia and 35% cheaper in Mexico.</p>"
     "<p><b>SO</b>: use the installer model to capture subsidised renovation demand in Iberia and Chile's efficiency programmes. <b>ST</b>: "
     "defend Iberia on service and certified installation, not on price. <b>WO</b>: stock spare parts in Santiago and certify local installers so "
     "Chile's regulation becomes an opportunity. <b>WT</b>: where cost pressure is extreme and the product does not fit (Mexico), cut exposure: "
     "refocus the range or exit.</p>"),
    ("Mesa Viva (fictional) sells a table at €400. Cost per table by activity: inbound €40, operations €150, outbound €60, marketing and sales €50, "
     "service €10, support activities €40. Its benchmark rival, at the same price: inbound €35, operations €120, outbound €40, marketing and sales "
     "€50, service €10, support €45. Where is the gap and what would you do?",
     "<p>Mesa Viva's cost = 40 + 150 + 60 + 50 + 10 + 40 = €350 → margin €50 (12.5%). Rival = 35 + 120 + 40 + 50 + 10 + 45 = €300 → margin €100 (25%).</p>"
     "<p>Gap €50: operations €30 (60%), outbound logistics €20 (40%), inbound €5, support −€5. The answer is not “cut costs everywhere”: focus on "
     "operations (plant efficiency, OEE, layout) and outbound (flat-pack, route planning). Closing both gaps doubles the margin to 25%; spending "
     "a little more on support, as the rival does, may be part of how it gets there.</p>"),
    ("Place three businesses of an energy-equipment group in the ADL matrix and give each a strategy: (a) hydrogen electrolysers, embryonic "
     "industry, weak position; (b) gas boilers, ageing industry, strong position; (c) heat pumps, growth industry, favourable position.",
     "<p>(a) Embryonic × weak → <b>zone II</b>: selective development; prove viability with a partner or a pilot and a deadline, since it carries "
     "both industry and competitive risk.</p>"
     "<p>(b) Ageing × strong → <b>zone II</b>, edge of zone I: generate cash, invest only in maintenance, prepare the exit as regulation "
     "phases boilers out.</p>"
     "<p>(c) Growth × favourable → <b>zone I</b>: natural development; invest to grow with the market and move up to a strong position, funded "
     "by the boilers' cash.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u4-swot': 'A SWOT sets internal strengths and weaknesses beside external opportunities and threats. It becomes strategic only when each inside box is crossed with each outside box: offensive, defensive, reorientation or survival options.',
    'u4-value-chain': 'The value chain splits the firm into five primary and four support activities. Margin is the value to the buyer minus the cost of all nine, and links between activities are where an advantage is hard to copy.',
    'u4-vrio': 'The resource-based view explains performance gaps by resources (assets) and capabilities (ability to combine them). VRIO tests one at a time: valuable, rare, hard to imitate, exploited by the organisation; the first no gives the outcome.',
    'u4-benchmarking': "Benchmarking compares a process or result with the best performer, rival or not, to learn how it does it and close the gap. It is systematic, continuous and adapted to the firm's own chain, neither imitation nor plagiarism.",
    'u4-bcg': "The BCG matrix places each business by market growth and relative share (sales over the largest rival's). The four boxes show cash generated or consumed: stars, question marks, cash cows and dogs.",
    'u4-ge': 'The McKinsey/GE matrix answers the same question with weighted scores for industry attractiveness and competitive position. Its nine cells fall in three zones: invest and grow, selective investment, harvest or divest.',
    'u4-adl': "The Arthur D. Little matrix crosses the industry's life-cycle stage with the business's competitive position (dominant to marginal). Each cell carries two risks and falls in a zone: natural development, selective development or withdrawal.",
}
