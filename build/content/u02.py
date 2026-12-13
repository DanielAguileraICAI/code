"""Unit 2: purpose and starting point: mission, stakeholders and lean startup (module 1, El Bulli)."""
from svg import Svg, C, TONES
import bilingual.u02 as B

N = 2
TITLE = "Purpose and starting point: mission, stakeholders and lean startup"
SHORT = "Purpose and stakeholders"

INTRO = [
    "Module 1 opens the strategy process at the top: what the company is for (mission, vision, values and purpose), what it wants to "
    "achieve (objectives) and whom it must answer to (stakeholders). It also covers how new businesses are born and tested: the Lean "
    "Startup method, innovation and the Business Model Canvas. The class case is <b>El Bulli</b>, the restaurant named the best in the "
    "world five times that still closed as a restaurant in 2011. "
    "Termoibérica, the course's heat-pump case, carries the objectives chapter, and two startups whose early story is public, Dropbox "
    "and Airbnb, carry Lean Startup and the canvas.",
    "The El Bulli questions frame the whole course: <i>where are we now?</i> (why is it the best, what are its challenges), <i>where do we "
    "want to go?</i> (what could it become) and <i>how do we get there?</i> This unit answers the second question and sets the yardstick "
    "for the rest: every strategy you recommend later must serve the mission, respect the key stakeholders and hit the objectives.",
    "In the exam it gives you the opening question of many cases (“Is the mission well formulated?”, “Are the objectives SMART?”, “Who "
    "are the key stakeholders and how should they be managed?”) and the vocabulary for startup cases (MVP, pivot, Lean Canvas).",
]

KEYWORDS = [
    ("Mission (misión)", "why the company exists today: what it does, for whom and on what advantage."),
    ("Vision (visión)", "the inspiring picture of the future the company wants to reach; long term and broad."),
    ("Values (valores)", "the few unbreakable principles that guide behaviour and shape the culture."),
    ("Purpose (propósito)", "the contribution beyond profit that gives the organisation its meaning."),
    ("SMART objectives and OKRs (objetivos SMART y OKR)", "targets that are specific, measurable, achievable, relevant and time-bound; "
     "an OKR pairs one qualitative objective with 2–5 measurable key results."),
    ("Stakeholders (grupos de interés)", "groups with their own goals who affect or are affected by the company; ranked by power, legitimacy and urgency."),
    ("Value creation (creación de valor)", "willingness to pay minus cost; for shareholders, profit above the cost of the capital used."),
    ("MVP (producto mínimo viable)", "the cheapest product that yields validated learning; the core of the build–measure–learn loop."),
]

SM_BIG = dict(
    title="The starting point of a case: four checks",
    sm=[
        "<b>Mission</b>: does it say what, for whom and on what advantage? Does what the company does in the case serve it?",
        "<b>Objectives</b>: run the SMART check and <b>compute</b> the A with the case numbers.",
        "<b>Stakeholders</b>: classify by power, legitimacy and urgency; say who is definitive and one action for each group.",
        "<b>New business</b>: riskiest hypothesis → MVP that tests it → metric → pivot-or-persevere threshold set beforehand.",
    ],
    rule="Mission sets the direction, objectives make it measurable, stakeholders set the limits.",
)


# ------------------------------------------------------------------ 2.1 mission, vision, values
def mini_mvv():
    s = Svg(200, 110, "Small pyramid of four layers: vision on top, then mission, values and objectives at the base.")
    labels = [("Vision", "solid_blue"), ("Mission", "blue"), ("Values", "purple"), ("Objectives", "green")]
    cx, top, lh = 100, 6, 24.5

    def hw(y):
        return 22 + 68 * (y - top) / (4 * lh)
    for i, (t, tone) in enumerate(labels):
        y1, y2 = top + i * lh + 1, top + (i + 1) * lh - 1
        f, st, tc = {"solid_blue": (C["blue"], C["blue"], "#fff"), "blue": (C["blue_s"], C["blue"], C["fg"]),
                     "purple": (C["purple_s"], C["purple"], C["fg"]), "green": (C["green_s"], C["green"], C["fg"])}[tone]
        s.polygon([(cx - hw(y1), y1), (cx + hw(y1), y1), (cx + hw(y2), y2), (cx - hw(y2), y2)], fill=f, stroke=st)
        s.text(cx, (y1 + y2) / 2, t, size=9.5, color=tc, bold=True, valign="middle")
    return s.render()


# ------------------------------------------------------------------ 2.2 objectives
def mini_objectives():
    s = Svg(200, 110, "The five SMART letters checked one by one, with the A failing; below, an OKR key result bar scored 0.7.")
    for i, l in enumerate("SMART"):
        x = 8 + i * 38
        bad = l == "A"
        s.box(x, 6, 32, 30, l, tone="solid_red" if bad else "solid_blue", size=13, bold=True, rx=6, pad=2)
        s.text(x + 16, 54, "✗" if bad else "✓", size=13, bold=True, color="red" if bad else "green")
    s.text(8, 80, "OKR", size=9.5, bold=True, color="blue", anchor="start")
    s.rect(36, 71, 120, 11, fill="grey", stroke="light", rx=3)
    s.rect(36, 71, 84, 11, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.text(162, 80, "0.7", size=10, bold=True, color="green", anchor="start")
    s.text(100, 102, "check each letter, score each result", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 2.3 stakeholders
def _venn_circle(s, cx, cy, r, color):
    s.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C[color], C[color]))


def mini_stakeholders():
    s = Svg(200, 110, "Three small overlapping circles labelled power, legitimacy and urgency; where all three overlap the stakeholder is definitive.")
    _venn_circle(s, 62, 42, 28, "blue")
    _venn_circle(s, 98, 42, 28, "green")
    _venn_circle(s, 80, 72, 28, "orange")
    s.text(48, 38, "P", size=10.5, bold=True, color="blue")
    s.text(112, 38, "L", size=10.5, bold=True, color="green")
    s.text(80, 92, "U", size=10.5, bold=True, color="orange")
    s.circle(80, 52, 7, tone="solid_green")
    s.arrow(87, 52, 132, 52, color="green", sw=1.2)
    s.text(136, 48, "all three:", size=9.5, anchor="start", color="green", bold=True)
    s.text(136, 60, "definitive", size=9.5, anchor="start", color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.4 value
def mini_value():
    s = Svg(200, 110, "Two puzzle pieces, industry and firm, that fit together.")
    s.polygon([(10, 22), (90, 22), (90, 42), (104, 42), (104, 66), (90, 66), (90, 86), (10, 86)], fill=C["grey"], stroke=C["muted"])
    s.polygon([(96, 22), (190, 22), (190, 86), (96, 86), (96, 70), (110, 70), (110, 38), (96, 38)], fill=C["blue_s"], stroke=C["blue"])
    s.text(50, 58, "Industry", size=10.5, bold=True)
    s.text(152, 58, "Firm", size=10.5, bold=True, color="blue")
    s.text(100, 104, "value needs fit", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.5 lean startup
def mini_lean():
    s = Svg(200, 110, "Three circles, build, measure and learn, joined in a loop around the MVP.")
    c = [(100, 24, "Build"), (154, 82, "Measure"), (46, 82, "Learn")]
    for x, y, t in c:
        s.circle(x, y, 21, tone="solid_blue", text=t, size=9, bold=True)
    s.arrow(121, 30, 148, 58, color="blue", sw=1.3, curve=-8)
    s.arrow(132, 88, 68, 88, color="blue", sw=1.3, curve=-8)
    s.arrow(52, 60, 79, 30, color="blue", sw=1.3, curve=-8)
    s.text(100, 66, "MVP", size=10.5, bold=True, color="orange")
    return s.render()


# ------------------------------------------------------------------ 2.6 canvas
def mini_bmc():
    s = Svg(200, 110, "Schematic of the nine-block canvas with the value proposition highlighted in the middle.")
    x, y, w = 6, 6, 188
    cw, g = (w - 4 * 3) / 5, 3
    top = 66
    labs = [("KP", None), ("KA", "KR"), ("VP", None), ("CR", "CH"), ("CS", None)]
    for i, (a, b) in enumerate(labs):
        bx = x + i * (cw + g)
        if b:
            s.box(bx, y, cw, (top - g) / 2, a, tone="white", size=9, bold=True, rx=3, pad=2)
            s.box(bx, y + (top + g) / 2, cw, (top - g) / 2, b, tone="white", size=9, bold=True, rx=3, pad=2)
        else:
            s.box(bx, y, cw, top, a, tone="solid_blue" if a == "VP" else "white", size=9.5, bold=True, rx=3, pad=2)
    s.box(x, y + top + g, (w - g) / 2, 28, "Costs", tone="grey", size=9.5, bold=True, rx=3, pad=2)
    s.box(x + (w + g) / 2, y + top + g, (w - g) / 2, 28, "Revenue", tone="green", size=9.5, bold=True, rx=3, pad=2)
    return s.render()


CHAPTERS = [
    dict(
        title="Mission, vision, values and purpose",
        lead="The hierarchy of goals (jerarquía de objetivos) runs from the inspiring and long term to the specific and measurable; each level makes the one above concrete.",
        mini=mini_mvv(),
        gl="Vision = where to; mission = what, for whom, how; values = how we behave; objectives = what we measure.",
        steps=[dict(
            id="u2-mvv",
            title="The hierarchy of goals, from purpose to objectives",
            kp="A company states its direction as a <b>hierarchy of goals</b> (jerarquía de objetivos). At the top, <b>purpose</b> (propósito) and "
               "<b>vision</b> (visión) say why it matters beyond profit and where it wants to be; the <b>mission</b> (misión) says what it does today, "
               "for whom and on what advantage; the <b>values</b> (valores) say how it behaves; and the <b>strategic objectives</b> (objetivos "
               "estratégicos) say what it will measure and by when. Each level makes the one above concrete, and together they are the yardstick "
               "every later strategy is judged against.",
            rule="Vision inspires, mission defines, values guide, objectives measure.",
            fig=B.fig_mvv_frame("en"),
            ft="The framework: four levels, the question each answers, its test",
            side=["Read across: each level answers one question and must pass one test. Read down: the goals become more specific, more measurable and shorter term."],
            cap="The hierarchy of goals drawn without a company: the case below fills each level and checks it against what the company actually does.",
            pts=[
                ("Purpose and vision", "Purpose is the contribution beyond profit that gives the organisation its meaning; vision is the picture of where "
                 "it wants to be in ten years or more. Both are meant to inspire and to stay stable for long periods, which is why many companies merge "
                 "them into one statement. Their test is that they still rule something out: a vision that any company could sign, such as being the "
                 "best or the leader, orients nothing. The vision is a destination, not a description of today, and confusing it with the mission is "
                 "the most common error in an exam answer."),
                ("Mission", "The mission is today's reason to exist, and a good one names three elements: what the company does, for whom (the customers "
                 "or needs it serves) and on what advantage it wins, meaning the resources and capabilities that Unit 4 tests with VRIO (4.3.1). It "
                 "should also speak to the key stakeholders (2.3.1). A mission that names an outcome instead of an activity, or that could belong to any "
                 "rival, fails the test. Nor is a mission set in stone: it should change when the competitive conditions change."),
                ("Values", "Values are the few principles that guide behaviour when no rule says what to do, and through them the culture shapes how "
                 "the strategy is actually carried out; the 7S check them as shared values (10.2.1). A list of virtues is not a set of values: a value "
                 "is real only when it explains decisions, ideally decisions that cost the company something. A value that no decision reflects is "
                 "decoration, and one that contradicts the mission warns that the two will clash at the first hard choice."),
                ("Strategic objectives", "Objectives translate the mission into what will be measured: the indicator, the amount and the date. They can "
                 "be financial or not, they should stretch, and they become the benchmark for incentives and control, which is why they need the SMART "
                 "check (2.2.1). The condition that matters here is traceability: every objective should serve an element of the mission, or the "
                 "organisation ends up working hard towards results that nobody chose."),
                ("Coherence", "The hierarchy works as a chain, so the real test is coherence. Read down to see whether each level makes the one above "
                 "concrete, and read up to see whether every objective and every decision in the case traces back to the mission. A gap anywhere is a "
                 "diagnosis in itself, for example a mission that promises innovation with objectives that only count sales. When the environment "
                 "changes enough, the lower levels are rewritten; what should survive is the purpose and the values."),
            ],
            how=["In a case, draft or assess each level in order and then check the chain: does the mission name what, for whom and the advantage, "
                 "are the values proved by decisions, do the objectives trace back to the mission? Answer “Assess the mission” in three moves: the "
                 "three elements, coherence with what the company does in the case, and a rewrite."],
            case=dict(name="El Bulli", ctx=[
                "El Bulli, Ferran Adrià's restaurant at Cala Montjoi near Roses, held three Michelin stars and was named the best restaurant in the "
                "world five times (2002 and 2006 to 2009). It opened only about six months a year and served some 8,000 diners a season, chosen from "
                "about two million requests, while the creative team spent the rest of the year inventing the next menu in a workshop in Barcelona. "
                "Every dish was catalogued and published: by 2011 the repertoire counted 1,846 dishes. The restaurant itself lost money and was "
                "sustained by books, talks and consulting for food companies. On 30 July 2011 it closed as a restaurant to become a foundation devoted "
                "to creativity. El Bulli never published its statements in this form: the levels below are drafted from the case facts, as an exam "
                "answer would draft them."]),
            figs=[
                dict(case=True, t="The hierarchy of goals: at El Bulli every level points to creativity, not to covers", fig=B.ex_mvv_chain("en"),
                     cap="El Bulli's four levels drafted from the case, each with the evidence that supports it.",
                     side=["Purpose, mission, values and objectives all name creativity, and the objectives count new dishes, not diners: that is what makes the chain coherent."]),
                dict(case=True, t="Mission: “the best restaurant in the world” fails all three elements, and the case supplies them", fig=B.ex_mission("en"),
                     cap="A tempting candidate mission checked element by element, then rewritten with facts from the case.",
                     side=["“Best in the world” is a ranking the guides awarded, so at most it is a vision; the rewrite names the activity, the customers and the creative advantage."]),
                dict(case=True, t="Values: “creativity before customers” is proved by a decision that costs El Bulli half its year", fig=B.ex_values("en"),
                     cap="Two El Bulli values with the decision each explains, what it costs and what it buys (the extra covers are illustrative).",
                     side=["A value earns the name when it costs something: closing half the year gives up covers, and publishing every technique lets rivals copy it."]),
                dict(case=True, t="Coherence over time: in 2011 El Bulli kept its purpose and values and rewrote its mission", fig=B.ex_mvv_2011("en"),
                     cap="The four levels before and after the restaurant became a foundation.",
                     side=["When the restaurant stopped paying its way (2.4.1), the mission and the objectives changed; the purpose and the values are what carried over."]),
            ],
            trap="Do not confuse vision and mission: the vision is the destination, the mission is today's reason to exist (what, for whom, on what "
                 "advantage). And a mission is not permanent: it should change when the conditions change, as El Bulli's did in 2011.",
            sm=["<b>Purpose and vision</b> = why and where to; <b>mission</b> = what, for whom, on what advantage; <b>values</b> = how we behave, "
                "proved by decisions; <b>objectives</b> = numbers and dates.",
                "Assess a mission in three moves: the three elements, coherence with what the company does in the case, then a rewrite."],
        )],
    ),
    dict(
        title="SMART objectives and OKRs",
        lead="Objectives make the mission operational; SMART is the quality check, and OKRs are the format many companies use to run them quarter by quarter.",
        mini=mini_objectives(),
        gl="SMART checks one target; an OKR pairs an inspiring objective with 2–5 key results scored from 0 to 1.",
        steps=[dict(
            id="u2-objectives",
            title="From a wish to a target: the SMART check and the OKR cascade",
            kp="<b>Strategic objectives</b> (objetivos estratégicos) quantify the mission: what, how much and by when. A good objective is <b>SMART</b>: "
               "specific, measurable, achievable, relevant and time-bound. To run objectives over shorter periods many companies use <b>OKRs</b> "
               "(objectives and key results): one qualitative objective for the quarter with two to five measurable key results, each scored at the "
               "end. Because objectives become the benchmark for incentives, the way they are set decides what people actually do.",
            rule="No number and no date, no objective; check the arithmetic before you call it achievable.",
            fig=B.fig_obj_frame("en"),
            ft="The framework: the SMART check and the OKR cascade",
            side=["Three letters are checked by reading the target; achievable and relevant (orange) need analysis. The cascade turns a multi-year objective into quarterly key results."],
            cap="The SMART letters with the test for each, and the levels from a strategic objective down to tasks, drawn without a company.",
            pts=[
                ("Strategic objectives", "Objectives sit at the bottom of the hierarchy of goals (2.1.1): they turn the mission into amounts and dates. "
                 "They can be financial, such as revenue or margin, or not, such as market share, quality or people, and they should stretch the "
                 "organisation rather than describe what it would do anyway. They also become the reference for incentives and control (10.6.1), which "
                 "gives them a power the mission does not have: people pursue what they are measured on."),
                ("The SMART check", "Specific means one variable and one scope, measurable means a unit and a source, and time-bound means a date and a "
                 "date to review; those three can be checked by reading the wording. Achievable and relevant cannot. Achievable needs arithmetic, the "
                 "growth the target implies compared with history and capacity, and relevant needs tracing the objective up to an element of the "
                 "mission. Achievable does not mean easy, but a target nobody believes stops steering behaviour and is quietly ignored."),
                ("OKRs", "An OKR separates direction from measurement. The objective is qualitative and inspiring and covers one quarter; the key "
                 "results, two to five, each run from a start value to a target and are scored from 0 to 1 as (reached − start) / (target − start). "
                 "An average around 0.6–0.7 means the targets were a good stretch, while 1.0 every quarter means they were too easy. The course slides "
                 "also contrast SMART with FAST goals: frequently discussed, ambitious, specific and transparent."),
                ("Key results, initiatives and KPIs", "Three things are often confused. A key result is an outcome that proves the objective is met; an "
                 "initiative is work done to move a key result and is simply done or not done; a KPI is an indicator watched all the time, with or "
                 "without a target, which the Balanced Scorecard links in a strategy map (10.7.1). Writing tasks as key results is the classic "
                 "mistake: a team can finish every task and move no result."),
                ("What gets measured gets done", "Because rewards follow objectives, a single number invites people to hit it at the expense of "
                 "everything it leaves out: volume at the expense of margin, speed at the expense of quality. The defence is a set of key results that "
                 "guard each other, so that no number can be reached by sacrificing another, with incentives tied to the whole set rather than to one "
                 "figure. This is where objectives meet the control systems of Unit 10 (10.6.1)."),
            ],
            how=["Run the five letters on every target in a case, and always compute the A with the case numbers: the growth the target needs against "
                 "what the company has achieved. Then rewrite the target so that it passes, and attach the key results and indicators that will drive it."],
            case=dict(name="Termoibérica", ctx=[
                "Termoibérica is the course's class case, a fictional company: a heat-pump maker from Paterna (Valencia) that sells through about 1,400 "
                "installers in Spain and Portugal. In December 2022 its board set the target of earning 30% of revenue outside Iberia by 2027, and in "
                "2024 it entered Mexico, Chile and Morocco. By the end of 2026 sales abroad were €21m, about 10% of the group against the 18% planned, "
                "and all three operations were losing money. Targets were set in units sold, 80% of each country manager's bonus depended on volume, "
                "and the board saw only sales and margin. Exhibit 1 gives Iberia's sales (€192m) and, for Mexico, a −8.5% operating margin, 35 "
                "certified installers, 4.8 claims per 100 units and a six-week lead time; the 2% growth for Iberia is an assumption."]),
            figs=[
                dict(case=True, t="SMART: “30% of revenue abroad by 2027” passes four letters and fails the A", fig=B.ex_smart("en"),
                     cap="The board's target checked letter by letter, next to a rewrite that passes all five.",
                     side=["Specific, measurable, relevant and time-bound can be read in the wording; only the arithmetic on the next slide shows that the target is out of reach."]),
                dict(case=True, t="Achievable: the 2027 target needs four times today's sales abroad in one year", fig=B.ex_achievable("en"),
                     cap="Inputs, the arithmetic of the A and the rewrite to 15% by the end of 2028.",
                     side=["Iberia's 70% share fixes the total, so abroad must reach €84m; 15% by 2028 needs about +30% a year, stretching but possible if Mexico stops losing money."]),
                dict(case=True, t="OKR: “win the trust of Mexican installers” scores 0.73 on three key results", fig=B.ex_okr("en"),
                     cap="The cascade from the rewritten objective to a quarterly OKR for Mexico, with each key result scored (results illustrative).",
                     side=["Each score is (reached − start) / (target − start); an average of 0.73 is a good stretch. The course in Monterrey is an initiative, so it is not scored."]),
                dict(case=True, t="What gets measured gets done: a units-only bonus made Mexico sell at 30% discounts", fig=B.ex_incentives("en"),
                     cap="Left, the targets and bonus as the case describes them, and their effects; right, a proposed set of key results that guard each other.",
                     side=["One number was hit at the expense of margin and service; with margin, installers and claims beside sales, no result can be bought by sacrificing another."]),
            ],
            trap="A key result is an outcome, not a task: “run a certification course” is an initiative, “200 certified installers” is a key result. "
                 "And achievable does not mean easy: the target should stretch, but the arithmetic must show that it is possible.",
            sm=["Run SMART on every target and <b>compute</b> the A: 30% abroad by 2027 needs €84m against €21m today, four times more in one year.",
                "OKR = one qualitative objective + 2–5 key results scored (reached − start) / (target − start); 0.6–0.7 is a good stretch; guard each number with another."],
        )],
    ),
    dict(
        title="The stakeholder map: power, legitimacy and urgency",
        lead="Stakeholders pursue their own goals; when those goals collide, the conflict is settled in favour of whoever holds most power.",
        mini=mini_stakeholders(),
        gl="Power + legitimacy + urgency = definitive stakeholder; then manage each group by power and interest.",
        steps=[dict(
            id="u2-stakeholders",
            title="Who can shape the firm: three attributes and the power–interest grid",
            kp="Stakeholders (grupos de interés) are the groups with their own goals who affect or are affected by what the company does: shareholders, "
               "managers and workers inside; customers, suppliers, banks, the state, the local community and society outside. Mitchell, Agle and Wood "
               "rank them by three attributes, <b>power</b> (poder) to impose their will, <b>legitimacy</b> (legitimidad) of their claim and "
               "<b>urgency</b> (urgencia) of their demand: with all three a group is <b>definitive</b>, with two <b>expectant</b>, with one "
               "<b>latent</b>. Mendelow's <b>power–interest grid</b> then turns the map into one action for each group.",
            rule="Conflicts are settled by power: find who has it, and who could gain it.",
            fig=B.fig_stk_frame("en"),
            ft="The framework: three attributes, seven classes, one grid",
            side=["The more circles a group sits in, the more attention it gets; the grid then sets the action by power and interest, from monitor to manage closely."],
            cap="Mitchell's classes, numbered 1 to 7, and Mendelow's power–interest grid, drawn without a company.",
            pts=[
                ("Who the stakeholders are", "A stakeholder is any group whose goals depend on the company or that can influence the company's goals: "
                 "inside, shareholders, managers and workers; outside, customers, suppliers, lenders, the state, the community and society. Their goals "
                 "overlap only in part, so the company is in practice a coalition whose direction is negotiated. The mission (2.1.1) should speak to the "
                 "key groups, and a strategy that ignores a powerful one will meet it at implementation, usually as resistance to change (10.4.1)."),
                ("Power", "Power is the ability to impose one's will on the company, through ownership, control of a scarce resource, the law or the "
                 "capacity to disrupt. It is the attribute that settles conflicts: when goals collide, the group with more power gets its way, which is "
                 "why the five forces (3.3.1) speak of buyer and supplier power. Power is not fixed: a group that organises, finds alternatives or "
                 "gains a lever acquires it, and one that loses its lever drops to the margins."),
                ("Legitimacy", "Legitimacy is the perception that a group's claim is proper, because of a contract, a right, a moral claim or the risk "
                 "it bears. A legitimate group without power can be overruled, but ignoring it damages reputation and can hand power to others who take "
                 "up its cause. Without legitimacy, power alone makes a dormant or a dangerous stakeholder, one the company must watch rather than serve."),
                ("Urgency", "Urgency is the degree to which a claim calls for immediate attention, because delay is costly or the issue is critical to "
                 "the group. It is the most volatile attribute: it appears with an event, such as a closure, a crisis or a deadline, and fades when the "
                 "event passes. Because urgency moves, the classes move too, so the map is a snapshot that must be redrawn at every stage of a change."),
                ("Seven classes", "The three attributes combine into seven classes. With one attribute a group is latent: dormant (power), discretionary "
                 "(legitimacy) or demanding (urgency). With two it is expectant: dominant (power and legitimacy), dangerous (power and urgency) or "
                 "dependent (legitimacy and urgency, so it needs others to act for it). With all three it is definitive and must be attended to first. "
                 "Not every class has a member in every case, and saying so is part of a good answer."),
                ("Power–interest grid", "Mendelow's grid places each group by its power over the company and its interest in what the company does, and "
                 "reads one action per quadrant: manage closely (high power, high interest), keep satisfied (high power, low interest), keep informed "
                 "(low power, high interest) and monitor (low on both). It complements the classes: the classes say who matters, the grid says how to "
                 "handle each group. The moves to watch are groups gaining power, such as a team that organises."),
            ],
            how=["In a case, list the groups, mark power, legitimacy and urgency for each, name the class and give one concrete action from the grid; "
                 "then say which conflict the map predicts and who will win it. If the case describes a change, redraw the map for each stage."],
            case=dict(name="El Bulli", ctx=[
                "El Bulli's groups are easy to list and hard to please at once. The owners, Ferran Adrià and his partner Juli Soler, decided what the "
                "restaurant was and when it opened. A creative team carried the know-how; critics and guides named it the best restaurant in the world "
                "five times; companies paid for its consulting and its books, which funded the rest; trainee cooks came from all over the world to "
                "learn; about 8,000 diners a season were chosen from some two million requests; and kitchens everywhere copied its techniques. When the "
                "restaurant closed in 2011 to become a foundation, the same groups faced a different situation. The power and interest scores below, "
                "from 1 to 5, are illustrative judgements drawn from the case."]),
            figs=[
                dict(case=True, t="The three attributes: El Bulli's owners are definitive, its diners only discretionary", fig=B.ex_stk_classes("en"),
                     cap="Seven El Bulli groups placed in the three circles, with the reason for each class.",
                     side=["Diners had a legitimate claim but neither power nor urgency: with two million requests for 8,000 seats, any one of them could be replaced."]),
                dict(case=True, t="Power–interest grid: the owners and the creative team are managed closely, and power settled the calendar", fig=B.ex_stk_grid("en"),
                     cap="The seven groups placed by illustrative scores from 1 to 5, with the action for each.",
                     side=["The calendar conflict is the grid at work: diners wanted more dates, the owners chose six months of creation, and the group with more power won."]),
                dict(case=True, t="Urgency comes and goes: the 2011 change drops the diners and makes the sponsors definitive", fig=B.ex_stk_2011("en"),
                     cap="Four groups before and after the restaurant became a foundation, with the new action for each.",
                     side=["The classes moved because the situation did: without a dining room the diners have no claim, and the companies that fund the foundation gain urgency."]),
            ],
            trap="Do not classify a group once and for all: urgency and power appear and disappear with events, so a group can move from "
                 "discretionary to definitive in weeks. And legitimacy without power is not enough to win a conflict.",
            sm=["Power + legitimacy + urgency = <b>definitive</b>; two = expectant (dominant, dangerous, dependent); one = latent (dormant, "
                "discretionary, demanding).",
                "Then one action per group from the grid: manage closely, keep satisfied, keep informed, monitor; redraw the map when the situation changes."],
        )],
    ),
    dict(
        title="Value creation and firm–industry fit",
        lead="A company creates value when customers would pay more than it costs to serve them, and creates value for shareholders only when profit beats the cost of capital.",
        mini=mini_value(),
        gl="Value created = willingness to pay − cost; economic profit = profit − cost of capital; the firm must fit its industry.",
        steps=[dict(
            id="u2-value",
            title="Value created, value captured and the fit between firm and industry",
            kp="A company <b>creates value</b> (crea valor) when its customers would pay more for what it offers than it costs to produce: the value "
               "created is the gap between their <b>willingness to pay</b> (disposición a pagar) and what the suppliers need to receive. Price and cost "
               "then split that value between customers, the firm and its suppliers. For shareholders a company creates value only when its profit "
               "beats the cost of the capital it uses, its <b>economic profit</b> (beneficio económico). And the value lasts only when the firm's "
               "goals, resources and structure <b>fit</b> its industry (encaje empresa-sector).",
            rule="A firm creates value only if it earns more than the cost of the capital it uses.",
            fig=B.fig_val_frame("en"),
            ft="The framework: the value stick, economic profit and fit",
            side=["The stick splits value created into what each party keeps; economic profit asks if the firm's share pays for its capital; fit, if the firm suits its industry."],
            cap="The three tests of value creation drawn without figures: the case below puts illustrative euros on each.",
            pts=[
                ("Value created", "The value a firm creates is what its customers would be willing to pay for the offer minus the minimum its suppliers "
                 "of inputs, labour and capital would accept. It moves with two lines only: differentiation raises the willingness to pay, and cost "
                 "efficiency lowers the cost. A firm can create a great deal of value and still keep none of it, which is why the next question is "
                 "always who captures it."),
                ("Value captured", "Price and cost split the value created into three parts: the customer keeps willingness to pay minus price, the firm "
                 "keeps price minus cost, and suppliers get cost minus their own floor. Who gets more depends on bargaining power, the forces of 3.3.1: "
                 "powerful buyers push the price down and powerful suppliers push the cost up. The generic strategies (6.1.1) are the two ways of "
                 "widening the firm's slice, raising the willingness to pay or lowering the cost."),
                ("Economic profit", "Accounting profit is not enough, because the capital tied up in the business has a cost: the return its owners "
                 "could earn elsewhere at similar risk. Economic profit is profit after tax minus the cost of capital times the capital used, and only "
                 "when it is positive does the firm create value for its shareholders. A business can be profitable in the accounts and still destroy "
                 "value, and the price that earns the cost of capital is the honest benchmark for judging whether a business could pay its way."),
                ("Firm–industry fit", "The firm's goals and values, resources and capabilities, and structure and systems must fit its industry's "
                 "customers, competitors and suppliers. Fit is what turns value created into value the firm can keep over time: a firm built for one "
                 "environment loses its advantage when the environment changes or when its own goals pull away from it. A misfit is a diagnosis, and "
                 "the remedy is to change the firm or to move it to where it fits, as Unit 10 discusses for structure (10.3.1)."),
            ],
            how=["In a case, put numbers on the stick, willingness to pay, price, cost and the suppliers' floor, and say who keeps what. Then compute "
                 "economic profit with the capital and its cost, and close with the fit: does the firm's set-up suit its industry, and if not, what must change?"],
            case=dict(name="El Bulli", ctx=[
                "El Bulli is the clearest case of a firm that created enormous value and captured none of it. Diners would have paid far more than the "
                "menu's price: about two million requests competed for some 8,000 seats a season. Yet the restaurant lost money and was kept alive by "
                "the books, talks and consulting work built on its reputation, and in 2011 it closed as a restaurant and became a foundation. The euros "
                "below are illustrative, chosen to make each point of the theory visible: a willingness to pay of €1,000, a price of €250 and a cost "
                "of €300 per diner, a suppliers' floor of €200, and €5m of capital at 8%."]),
            figs=[
                dict(case=True, t="Value created and captured: El Bulli created about €800 a diner, and the diners kept it all", fig=B.ex_val_stick("en"),
                     cap="The value stick for one diner (illustrative euros).",
                     side=["The price was below the cost, so the firm's slice was negative: El Bulli lost €50 a diner while the diners kept €750 of the value it created."]),
                dict(case=True, t="Economic profit: at €250 a diner the restaurant destroyed value; €350 would have paid for its capital", fig=B.ex_val_econ("en"),
                     cap="One season's revenue against operating costs and the capital charge, at the actual price and at the price that earns the capital (illustrative).",
                     side=["At €250 the economic profit is −€0.8m a season; at €350 revenue covers costs and capital. Diners would have paid far more, so the loss was a choice."]),
                dict(case=True, t="Firm–industry fit: El Bulli fitted its diners and its creative goals, not its own economics", fig=B.ex_val_fit("en"),
                     cap="The industry's three groups against the firm's three elements, with the misfit that led to 2011.",
                     side=["The fit worked on every side but the money; the 2011 change rebuilt the firm around creativity, where its goals and resources fit."]),
            ],
            trap="Do not confuse value created with profit: a firm can create a lot of value and keep none of it, as El Bulli did. And an accounting "
                 "profit is not value creation until it beats the cost of the capital used.",
            sm=["<b>Value created</b> = willingness to pay − suppliers' floor; price and cost split it between customers, firm and suppliers.",
                "<b>Economic profit</b> = profit after tax − cost of capital × capital; then check the fit between firm and industry."],
        )],
    ),
    dict(
        title="Lean Startup: build, measure, learn",
        lead="A startup searches for a business model under extreme uncertainty; Lean Startup replaces the long business plan with fast, cheap experiments.",
        mini=mini_lean(),
        gl="Hypothesis → MVP → measure → learn → pivot or persevere; innovation is product, process or management.",
        steps=[dict(
            id="u2-lean",
            title="The build–measure–learn loop, the MVP and the pivot decision",
            kp="A <b>startup</b> is an organisation searching for a business model under extreme uncertainty. The <b>Lean Startup</b> method replaces "
               "the long business plan with a loop of fast experiments: state the riskiest hypothesis, build a <b>minimum viable product</b> (producto "
               "mínimo viable, MVP) that can test it, measure the result against a threshold set beforehand, and learn whether to <b>persevere</b> or "
               "<b>pivot</b>. The aim is to go round the loop as fast and as cheaply as possible, because what a startup really produces at first is "
               "validated learning.",
            rule="Test the riskiest assumption first, with the cheapest experiment that could prove it wrong.",
            fig=B.fig_lean_frame("en"),
            ft="The framework: the loop, the decision and the types of innovation",
            side=["Each turn of the loop ends in one decision, persevere or pivot; the grid on the right classifies what is being changed and by how much."],
            cap="The build–measure–learn loop, the pivot-or-persevere decision and the types of innovation, drawn without a company.",
            pts=[
                ("Startup and hypothesis", "A startup does not yet know who its customers are or what they will pay for, so its plan is a set of "
                 "hypotheses rather than facts. The method asks for two in particular: the value hypothesis (do customers want it?) and the growth "
                 "hypothesis (how will new customers find it?). The order matters: test first the assumption that would kill the business if it were "
                 "false, because every euro spent building on top of it is at risk."),
                ("Minimum viable product", "The MVP is the cheapest product that produces validated learning about the riskiest hypothesis. It can be a "
                 "video, a landing page, a service run by hand behind a website or a prototype; what makes it viable is that it tests the hypothesis, "
                 "not that it is finished. The common mistake is to build too much before the first test, which turns a cheap experiment into an "
                 "expensive launch."),
                ("Measure: actionable metrics", "A test needs a metric that links cause and effect and a threshold fixed before the data arrive. "
                 "Actionable metrics, such as conversion by channel, the cost to acquire a customer or retention by cohort, tell the team what to "
                 "change; vanity metrics, such as total visits or cumulative sign-ups, only go up and teach nothing. A split test (A/B) runs two "
                 "versions at once so that the difference can be put down to the change."),
                ("Pivot or persevere", "If the result beats the threshold the startup perseveres and tests the next riskiest hypothesis; if not, it "
                 "pivots. A pivot is a structured change to one block of the business model, such as the customer segment, the channel, the revenue "
                 "model or the product, while the vision stays. It is not starting again: what the team has learned stays, and only the hypothesis "
                 "that failed is replaced."),
                ("Innovation", "Innovation can be of product, of process or of management, and incremental or radical. Product innovation dominates "
                 "early in an industry's life cycle and process innovation later, once a dominant design exists (6.6.1). Lean Startup is a method for "
                 "managing product and business-model innovation under uncertainty, and established firms use it too, for new businesses their usual "
                 "planning cannot evaluate."),
                ("Funding the search", "Funding follows the evidence. In the first stage the founders, friends and family, accelerators and business "
                 "angels pay for the idea and the first tests; in the seed and early stages venture capital pays once there is proof of demand; growth "
                 "and scale rounds, and finally an exit through a sale or a stock-market listing, come when the model works. Each stage raises more "
                 "money at lower uncertainty, and what the startup can show decides who will fund the next one."),
            ],
            how=["In a case, name the riskiest hypothesis, design the cheapest MVP that could prove it wrong, choose one actionable metric with a "
                 "threshold set beforehand, and say what you would do if it fails: which block of the business model you would pivot."],
            case=dict(name="Dropbox", ctx=[
                "Dropbox is the classic Lean Startup story. Drew Houston and Arash Ferdowsi started it in 2007, with the help of the Y Combinator "
                "accelerator, to keep files in sync across computers. Reliable syncing was hard and slow to build, so before it was finished Houston "
                "posted a short video showing how the product would work, and the beta waiting list jumped from about 5,000 to 75,000 people "
                "overnight. After launch, search advertising turned out to cost $233 to $388 to win a customer for a product that cost $99 a year, so "
                "Dropbox switched to a referral programme that gave extra free space both to the user who invited and to the friend who joined, which "
                "permanently raised sign-ups by 60%. Registered users grew from 100,000 in September 2008 to 4 million in January 2010, and the "
                "company listed on Nasdaq in 2018. The figures come from Houston's public talks; the thresholds in the slides are illustrative."]),
            figs=[
                dict(case=True, t="The loop and the MVP: Dropbox tested demand with a video before it built the product", fig=B.ex_lean_loop("en"),
                     cap="The first turn of Dropbox's loop, from hypothesis to decision, and the waiting list against an illustrative threshold.",
                     side=["The video was an MVP because it tested the value hypothesis without building the expensive part; 75,000 sign-ups cleared any reasonable threshold."]),
                dict(case=True, t="Measure, then pivot: search ads cost $233–388 per customer for a $99 product, so Dropbox changed the channel", fig=B.ex_lean_channel("en"),
                     cap="The cost to acquire a customer through search ads against one year of revenue from a paying customer.",
                     side=["Cost per customer is an actionable metric: 2.4 to 3.9 years to pay it back failed the threshold, so the growth hypothesis was replaced, not the product."]),
                dict(case=True, t="Persevere: the two-sided referral lifted sign-ups by 60%, and users grew from 100,000 to 4 million", fig=B.ex_lean_referral("en"),
                     cap="Registered users before and after the referral programme, with the reasoning behind the decision.",
                     side=["The new channel passed the test, so Dropbox persevered and scaled it: free space costs the firm little, and users who share files bring others in."]),
                dict(case=True, t="Funding the search: each stage of Dropbox's funding came after a proof", fig=B.ex_lean_funding("en"),
                     cap="Dropbox's funding by stage, as the course defines the stages: who paid and what had been proved.",
                     side=["The money grew as uncertainty fell: an accelerator for the idea, a seed round and an early round on the demand shown, then larger rounds and a listing."]),
            ],
            trap="An MVP is not a cheap version of the final product: it is the cheapest test of the riskiest hypothesis. And a pivot is not giving "
                 "up: it changes one block of the model and keeps the vision and what was learned.",
            sm=["Riskiest hypothesis → MVP → one actionable metric with a threshold set beforehand → persevere, or pivot one block.",
                "Funding follows proof: founders and accelerators, then seed and early venture capital, then growth rounds and an exit."],
        )],
    ),
    dict(
        title="Business Model Canvas and Lean Canvas",
        lead="Nine blocks describe how a company creates, delivers and captures value; the Lean Canvas swaps four of them for a startup that is still searching.",
        mini=mini_bmc(),
        gl="BMC: value side on the right, efficiency side on the left; Lean Canvas swaps in problem, solution, metrics and unfair advantage.",
        steps=[dict(
            id="u2-bmc",
            title="The nine blocks of a business model, and the Lean Canvas",
            kp="The <b>Business Model Canvas</b> (lienzo de modelo de negocio) of Osterwalder and Pigneur describes on one page, in nine blocks, how a "
               "company creates, delivers and captures value. The right side is the <b>value side</b>: customer segments, value proposition, channels, "
               "customer relationships and revenue streams. The left side is the <b>efficiency side</b>: key activities, key resources, key partners "
               "and the cost structure. The <b>Lean Canvas</b> adapts it for a startup that is still searching, replacing four blocks with problem, "
               "solution, key metrics and unfair advantage.",
            rule="Describe the business model block by block; in a comparison, write only the blocks that differ.",
            fig=B.fig_bmc_frame("en"),
            ft="The framework: nine blocks, and the four the Lean Canvas swaps",
            side=["Read right to left: who pays and why, then what it takes to deliver it. The orange tags mark the blocks a startup replaces with hypotheses."],
            cap="The nine blocks and the question each one answers, drawn without a company.",
            pts=[
                ("The value side", "The right half starts from the customer segments, the groups for whom the company creates value and who pay, and "
                 "the value proposition, the job the company does for each segment and why it rather than a rival. Channels and customer relationships "
                 "say how each segment is reached, served and kept, and revenue streams say what customers pay for, how and how much. A business can "
                 "serve more than one segment; in a platform two segments need each other, and each needs its own proposition."),
                ("The efficiency side", "The left half lists what it takes to deliver the proposition: the key activities the company must do well, the "
                 "key resources it needs, the key partners who supply or do part of the work, and the cost structure that results. This is where the "
                 "value chain (4.2.1) and the VRIO test (4.3.1) apply: the activities and resources that are rare and hard to copy are where the "
                 "advantage of the model lives."),
                ("Reading the canvas", "The canvas is read as a system, not as nine lists: the revenue streams must exceed the cost structure, and each "
                 "block should support the value proposition. Its main use in a case is comparison: write two models side by side, and the blocks that "
                 "differ are the ones that explain the difference in results. A canvas that could describe any company in the industry has not yet "
                 "found what is particular about this one."),
                ("The Lean Canvas", "Ash Maurya's Lean Canvas keeps segments, the value proposition (as a unique value proposition), channels, costs and "
                 "revenue, and swaps four blocks for a startup that does not yet know its model: problem replaces key partners, solution replaces key "
                 "activities, key metrics replace key resources and unfair advantage replaces customer relationships. Each block is a hypothesis to "
                 "test with the loop of 2.5.1, and “none yet” is an honest answer for the unfair advantage at the start."),
            ],
            how=["In a case, fill the nine blocks with facts from the case, then say which blocks carry the advantage and how revenue covers cost. To "
                 "compare two models, write only the blocks that differ; for a startup, use the Lean Canvas and name its riskiest block."],
            case=dict(name="Airbnb", ctx=[
                "Airbnb began in 2007, when its founders, short of rent, put air mattresses in their San Francisco flat and rented them to visitors to "
                "a design conference whose hotels were full. In 2008 they launched AirBed & Breakfast, a website to rent out a spare bed or room, which "
                "became Airbnb in 2009 and grew into a marketplace of millions of homes around the world. Airbnb owns none of the rooms: hosts list "
                "them, guests book them, and Airbnb earns a service fee on each booking, for years split into about 3% charged to the host and around "
                "14% to the guest, although rates vary by market and the company has been moving many listings to a single fee paid by the host. The "
                "canvases below are drafted from this public story, not taken from Airbnb's own documents."]),
            figs=[
                dict(case=True, t="The nine blocks: Airbnb runs a lodging business without owning a single room", fig=B.ex_bmc_airbnb("en"),
                     cap="Airbnb's canvas, drafted from public information.",
                     side=["Hosts appear twice, as the key partner that supplies the rooms and as a segment that pays a fee: the mark of a two-sided platform."]),
                dict(case=True, t="Comparing two models: Airbnb and a hotel chain differ in four blocks, and those blocks explain its growth", fig=B.ex_bmc_compare("en"),
                     cap="A typical hotel chain and Airbnb, block by block; only the blocks that differ are written out.",
                     side=["Both sell nights to travellers; the difference is on the efficiency side, where a platform replaces buildings and capacity grows by signing up hosts."]),
                dict(case=True, t="Revenue streams: of the €114 a guest pays for a €100 night, Airbnb keeps €17 without owning the room", fig=B.ex_bmc_take("en"),
                     cap="One booking under the split-fee model (illustrative rates).",
                     side=["Revenue grows with bookings rather than with rooms, while costs barely grow with them: that is how the revenue streams fit the cost structure."]),
                dict(case=True, t="The Lean Canvas: AirBed & Breakfast in 2008, every block a hypothesis and no unfair advantage yet", fig=B.ex_bmc_lean("en"),
                     cap="A Lean Canvas for the 2008 startup, drafted from its public story.",
                     side=["The riskiest block was the problem: would strangers pay to sleep in someone's home? The network of hosts and reviews became the unfair advantage only later."]),
            ],
            trap="The canvas describes a model, it does not prove that it works: check that revenue covers costs and that the blocks support each "
                 "other. And in the Lean Canvas an unfair advantage is something rivals cannot easily copy or buy, not a feature.",
            sm=["Right side = value (segments, proposition, channels, relationships, revenue); left side = efficiency (activities, resources, partners, costs).",
                "Compare models by the blocks that differ; for a startup, the Lean Canvas swaps in problem, solution, key metrics and unfair advantage."],
        )],
    ),
]

EXS = [
    ("A fictional food group states: “Our mission is to be the best food company in the world through excellence and innovation.” It makes "
     "chilled ready meals sold in Spanish supermarkets, 70% of them under the retailers' own labels. Assess the mission and rewrite it.",
     "<p><b>Assessment.</b> It fails the three elements: <i>what</i> (“food” is not what it does: chilled ready meals), <i>for whom</i> (no "
     "customer named; in fact it serves two, retailers and the end consumer) and <i>advantage</i> (“excellence and innovation” could be anyone's). "
     "“Be the best in the world” is a vision, and not a credible one for a firm that sells 70% under other people's labels.</p>"
     "<p><b>Rewrite.</b> Mission: “We make fresh, healthy ready meals for Spanish households with little time, and we are the most reliable "
     "partner for the retailers that sell them, with recipes changed every season and delivery within 24 hours.” Vision: “Make a healthy home-style "
     "meal the easiest choice on a weekday.” Then add one SMART objective that measures it (e.g. on-time delivery ≥ 98.5% in 2027).</p>"),
    ("A fictional solar installer sold €4m in Portugal in 2026, a 2% share of a market growing 10% a year. The board's objective is “to grow a "
     "lot in Portugal”. Turn it into a SMART objective for 2028 and an OKR for the next quarter.",
     "<p>Market 2026 = 4 / 0.02 = €200m; 2028 = 200 × 1.1² = €242m. Just keeping a 2% share gives 242 × 0.02 = €4.8m; a 3% share gives "
     "<b>€7.3m</b>.</p><p><b>SMART:</b> “Reach €7.3m of sales in Portugal (3% share) by December 2028, with an operating margin of at least 8%.” "
     "Specific (Portugal, sales), measurable (€, share), achievable (sales +35% a year: 10% from the market and about 22% a year from share), relevant (growth abroad), time-bound (2028).</p>"
     "<p><b>OKR:</b> Objective “Become the installer Lisbon households recommend”. KR1: from 40 to 70 installations a month; KR2: from 2 to 4 "
     "partner electricians; KR3: customer rating from 4.1 to 4.6. If at quarter end it reaches 61, 3 and 4.4: scores 21/30 = 0.7, 1/2 = 0.5, "
     "0.3/0.5 = 0.6, average <b>0.6</b>.</p>"),
    ("A fictional textile company will close a plant with 300 workers in a town of 12,000 people. Classify the stakeholders with power, "
     "legitimacy and urgency, and propose one action for the key ones.",
     "<ul><li><b>Workers and unions</b>: legitimacy and urgency, and power when they can strike or occupy the plant: <b>definitive</b>. Action: "
     "negotiate early (severance, relocation, a retraining plan).</li><li><b>Controlling shareholders</b>: power and legitimacy, urgency if the plant "
     "loses money: <b>definitive</b>. Action: present the closure with its cost and the reputational risk.</li><li><b>Regional government</b>: "
     "power (permits, aid) and legitimacy: <b>dominant</b>. Action: offer a plan to reindustrialise the site.</li><li><b>Town and local shops</b>: "
     "legitimacy and urgency, little power: <b>dependent</b>. Action: keep them informed, fund a local employment office.</li><li><b>Activists "
     "blocking the gates</b> with no direct claim: power and urgency: <b>dangerous</b>. Action: security plus dialogue through the unions.</li>"
     "<li><b>Customers</b>: legitimacy, no urgency if supply is guaranteed: <b>discretionary</b>. Action: secure supply from the other plant.</li></ul>"),
    ("A fictional group has two divisions. Division A: profit after tax €6m on €40m of capital. Division B: €9m on €120m. The cost of capital is "
     "8%. Which division creates value? Which should get the next €20m of investment?",
     "<p>Return on capital: A = 6 / 40 = <b>15%</b>; B = 9 / 120 = <b>7.5%</b>.</p><p>Economic profit: A = 6 − 0.08 × 40 = <b>+€2.8m</b>; B = 9 − 0.08 "
     "× 120 = <b>−€0.6m</b>.</p><p>B makes more accounting profit but destroys value because it earns less than the 8% shareholders require. The "
     "next €20m should go to A if it can be invested at a return above 8%; B needs a plan to lift its return (cut capital or raise margin) before "
     "it gets more money.</p>"),
    ("A fictional app for booking padel courts runs two MVPs. Players: a landing page with 1,500 visitors and 45 sign-ups (threshold set "
     "beforehand: 4%). Clubs: 30 clubs contacted, 9 sign a letter of intent to pay €49 a month (threshold: 20%). What should the founders do?",
     "<p>Players: 45 / 1,500 = <b>3.0%</b> &lt; 4%: the hypothesis that players will sign up on their own fails. Clubs: 9 / 30 = <b>30%</b> &gt; 20%: "
     "the hypothesis that clubs will pay holds.</p><p><b>Pivot</b> the customer segment: keep the vision (fill padel courts with less friction) but "
     "sell to clubs as a booking tool, and let players arrive through their clubs. Potential revenue if the 30% holds across 400 clubs in the "
     "region: 400 × 0.3 × 49 × 12 = <b>€70.6k a year</b>; the next loop should test whether clubs keep paying after three months (churn).</p>"),
    ("In 2011 El Bulli stopped serving dinners and became a foundation devoted to creativity. Which blocks of its business model canvas change?",
     "<p><b>Value proposition</b>: from a unique tasting menu to creative knowledge (research, archives, ideas shared with the culinary world). "
     "<b>Customer segments</b>: from diners to chefs, researchers, companies and the public. <b>Revenue streams</b>: from menus (which did not cover "
     "costs) to sponsorship, partnerships, books and exhibitions. <b>Key activities</b>: from cooking a season's menu to researching, cataloguing "
     "and communicating creativity. <b>Cost structure</b>: no restaurant service costs; research and content costs instead.</p><p>Unchanged: the "
     "key resources (the creative team and the reputation) and the value of creativity first. The change is a re-fit between goals and structure (2.4.1).</p>"),
]
