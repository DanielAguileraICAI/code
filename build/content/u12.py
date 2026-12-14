"""Unit 12: case templates, one structure per type of case (the "Case types" branch of the case map, merged with the
CODE tools)."""
from svg import Svg
import bilingual.u12 as B

N = 12
TITLE = "Case templates: one structure per type of case"
SHORT = "Case templates"

INTRO = [
    'Unit 12 gives one template per type of case: market entry, M&A, profitability, growth, business models, operations, launch and turnaround, plus how to turn exhibits into a diagnosis.',
    "The board's dilemma tells the type: recognise it, draw a MECE issue tree, fill each branch with a course tool and a number.",
    'Termoibérica mixes three: market entry, the €11m Climas del Norte purchase and a plan that is not delivering.',
]

KEYWORDS = [
    ("Issue tree", "the case question split into branches that do not overlap and together cover it (MECE)."),
    ("Break-even share", "fixed costs / (unit contribution × market units): the share needed to stop losing money."),
    ("Synergies", "extra value from combining two firms: lower costs, more revenue, or other gains; worth their present value."),
    ("Growth gap", "target revenue minus where momentum takes the company; the options must fill it."),
    ("LTV/CAC", "lifetime contribution of a customer divided by the cost of acquiring one; about 3 or more is healthy."),
    ("OEE", "availability × performance × quality: the share of planned time that makes good units."),
    ("TAM, SAM, SOM", "total market, the part your model can serve, and the share you can realistically win."),
    ("Variance", "actual minus plan, by unit, product or country: the starting point of a turnaround."),
]

SM_BIG = dict(
    title="Which template? Read the board's question",
    sm=[
        "“Should we enter country Y?” → <b>market entry</b> (12.1). “Should we buy Y? At what price?” → <b>M&amp;A</b> (12.2).",
        "“Profits are falling” → <b>profitability</b> (12.3). “How do we reach €X?” → <b>growth</b> (12.4).",
        "“Model A or model B?” → <b>business models</b> (12.5). “Costs or delays in operations” → <b>supply chain and OEE</b> (12.6).",
        "“Should we launch it?” → <b>launch</b> (12.7). “The plan is not delivering” → <b>turnaround</b> (12.8), the Termoibérica type.",
        "Each template: tree → one tool per branch → the numbers → a recommendation with a KPI.",
    ],
    rule="The board's question names the case type; the type gives the tree.",
)


# ------------------------------------------------------------------ shared issue-tree figure


# ------------------------------------------------------------------ mini figures (chapter openers)
def mini_entry():
    s = Svg(200, 110, "A company arrow entering a market box; inside, a share bar that must pass the break-even mark.")
    s.circle(22, 50, 16, tone="solid_blue", text="X", size=11, bold=True)
    s.arrow(40, 50, 70, 50, color="fg", sw=1.5)
    s.rect(72, 10, 122, 82, fill="grey", stroke="line", rx=8)
    s.text(133, 28, "market Y", size=10, color="fg", bold=True)
    s.rect(84, 44, 98, 12, fill="white", stroke="line", rx=3)
    s.rect(84, 44, 46, 12, fill="blue", stroke="blue", rx=3)
    s.line(144, 38, 144, 62, color="red", sw=2)
    s.text(144, 74, "break-even", size=9, color="red")
    s.text(100, 105, "share we win vs share we need", size=9, color="muted")
    return s.render()


def mini_ma():
    s = Svg(200, 110, "Two circles add up to a bigger circle with synergies: one plus one makes more than two only if the price is right.")
    s.circle(28, 48, 22, tone="blue", text="X", size=11, bold=True)
    s.text(58, 53, "+", size=14, bold=True)
    s.circle(82, 48, 18, tone="orange", text="Y", size=11, bold=True)
    s.text(110, 53, "=", size=14, bold=True)
    s.circle(156, 48, 34, tone="green", text="X+Y + synergies", size=9.5, bold=True)
    s.text(100, 104, "price < standalone + net synergies", size=9, color="muted")
    return s.render()


def mini_profit():
    s = Svg(200, 110, "Mini profit tree: profit splits into revenue (customers, frequency, spend) and costs (fixed, variable).")
    s.box(4, 40, 46, 24, "Profit", tone="solid_blue", size=9.5, rx=5, pad=2, bold=True)
    s.box(64, 14, 50, 22, "Revenue", tone="blue", size=9, rx=5, pad=2)
    s.box(64, 70, 50, 22, "Costs", tone="red", size=9, rx=5, pad=2)
    s.line(50, 52, 57, 52, color="muted"); s.line(57, 25, 57, 81, color="muted")
    s.line(57, 25, 64, 25, color="muted"); s.line(57, 81, 64, 81, color="muted")
    for i, t in enumerate(["customers", "frequency", "spend"]):
        y = 2 + i * 17
        s.box(130, y, 66, 15, t, tone="grey", size=9, rx=4, pad=1)
        s.line(122, y + 7, 130, y + 7, color="muted")
    s.line(114, 25, 122, 25, color="muted"); s.line(122, 9, 122, 43, color="muted")
    for i, t in enumerate(["fixed", "variable"]):
        y = 66 + i * 20
        s.box(130, y, 66, 15, t, tone="grey", size=9, rx=4, pad=1)
        s.line(122, y + 7, 130, y + 7, color="muted")
    s.line(114, 81, 122, 81, color="muted"); s.line(122, 73, 122, 93, color="muted")
    return s.render()


def mini_growth():
    s = Svg(200, 110, "Two bars: today and target; the target bar is filled by momentum and three Ansoff options up to a dashed target line.")
    s.rect(24, 50, 40, 46, fill="#8a95a8", stroke="#8a95a8", rx=2)
    s.text(44, 106, "today", size=9, color="muted")
    segs = [(50, 46, "#8a95a8"), (40, 10, "#c3ccd9"), (28, 12, "#2f5bd3"), (14, 14, "#2f5bd3"), (2, 12, "#b8460f")]
    for top, h, c in segs:
        s.rect(118, top, 40, h, fill=c, stroke="white", rx=1, sw=0.6)
    s.line(100, 4, 176, 4, color="red", dash="3 2", sw=1.4)
    s.text(138, 106, "target", size=9, color="muted")
    s.text(184, 34, "Ansoff", size=9, color="blue", anchor="middle", bold=True)
    s.arrow(70, 70, 112, 70, color="fg", sw=1.2)
    s.text(91, 63, "gap", size=9, color="orange", bold=True)
    return s.render()


def mini_bm():
    s = Svg(200, 110, "Two models side by side, each with an LTV bar and a CAC bar; B has a taller LTV bar.")
    base = 86
    for i, (lab, ltv, cac) in enumerate([("A", 30, 12), ("B", 70, 28)]):
        x = 30 + i * 90
        s.rect(x, base - ltv, 22, ltv, fill="#2f5bd3", stroke="#2f5bd3", rx=2)
        s.rect(x + 26, base - cac, 22, cac, fill="#b8460f", stroke="#b8460f", rx=2)
        s.text(x + 24, base + 13, "model " + lab, size=9.5, color="fg", bold=True)
    s.line(20, base, 180, base, color="muted")
    s.text(41, base - 34, "LTV", size=9, color="blue", bold=True)
    s.text(94, base - 18, "CAC", size=9, color="orange", bold=True)
    s.text(100, 108, "", size=9)
    return s.render()


def mini_ops():
    s = Svg(200, 110, "Supply chain of four steps, supply, make, store, deliver, with OEE 65 percent under make.")
    steps = [("supply", "grey"), ("make", "blue"), ("store", "grey"), ("deliver", "grey")]
    for i, (t, tone) in enumerate(steps):
        x = 2 + i * 49
        f, st = ("blue_s", "blue") if tone == "blue" else ("grey", "line")
        s.polygon([(x, 30), (x + 41, 30), (x + 47, 43), (x + 41, 56), (x, 56)] + ([(x + 6, 43)] if i else []), fill=f, stroke=st, sw=1.2)
        s.text(x + (26 if i else 22), 46.5, t, size=9, bold=i == 1)
    s.text(77, 74, "OEE 65%", size=10, color="orange", bold=True)
    s.text(77, 88, "A × P × Q", size=9, color="muted")
    s.text(100, 16, "cost; time; quality per step", size=9, color="muted")
    return s.render()


def mini_launch():
    s = Svg(200, 110, "Three nested circles: TAM, SAM and SOM, the realistic share.")
    s.circle(70, 56, 48, tone="grey")
    s.circle(70, 70, 33, tone="blue")
    s.circle(70, 84, 16, tone="solid_green")
    s.text(70, 22, "TAM", size=9.5, bold=True)
    s.text(70, 50, "SAM", size=9.5, color="blue", bold=True)
    s.text(70, 88, "SOM", size=9, color="white", bold=True)
    s.text(156, 40, "plan on", size=9.5, color="muted")
    s.text(156, 54, "the SOM", size=10, color="green", bold=True)
    s.text(156, 76, "test with", size=9.5, color="muted")
    s.text(156, 90, "an MVP", size=10, color="blue", bold=True)
    return s.render()


def mini_turn():
    s = Svg(200, 110, "Four chevrons in a row: gap, 7S, fix, BSC.")
    labels = [("gap", "#2f5bd3"), ("7S", "#2f5bd3"), ("fix", "#1f7a4d"), ("BSC", "#1f7a4d")]
    for i, (t, c) in enumerate(labels):
        x = 4 + i * 48
        pts = [(x, 30), (x + 40, 30), (x + 50, 50), (x + 40, 70), (x, 70), (x + 10, 50)]
        s.polygon(pts, fill=c, stroke=c)
        s.text(x + 26, 54, t, size=10.5, color="white", bold=True)
    s.text(100, 92, "actual vs plan → cause → fix → KPIs", size=9, color="muted")
    s.text(100, 18, "a plan that is not delivering", size=9, color="orange", bold=True)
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


# ------------------------------------------------------------------ table helper
def qtable(rows):
    body = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ('<div class="tbl"><table><thead><tr><th>Typical exam question</th><th>What the answer must contain</th></tr></thead><tbody>%s'
            "</tbody></table></div>" % body)


# ------------------------------------------------------------------ chapters
# Each step: the template taught as theory (figure drawn without a company), then one real case worked through it (figures in bilingual/u12.py).
CHAPTERS = [
    dict(
        title="Market entry",
        lead="Should the company go into a new country or segment, and how? The deciding number is the share needed to break even.",
        mini=mini_entry(),
        gl="Market, competition, fit, economics, mode, risks; enter where the share you can win beats the break-even share.",
        steps=[dict(
            id="u12-market-entry",
            title="Template: should X enter market Y, and how?",
            kp="A market-entry case asks two questions at once: whether the company should go into a new country or segment, and how. The "
               "template answers them in a fixed order, because each branch feeds the next: an attractive market is worth nothing if the company "
               "cannot win in it, winning is worth nothing if the economics do not pay, and the economics depend on the entry mode. The number "
               "that usually decides the case is the <b>break-even share</b>: the share of the market needed to cover the "
               "fixed costs of being there, set against the share the company can credibly win.",
            fig=B.fig_entry("en"),
            ft="The market-entry template: six branches, a tool and a number each",
            side=["Read each row left to right: the question, the course tool that answers it and the number to compute from the exhibits.",
                  "The first three branches decide whether to enter; the last three decide how, and whether that way pays."],
            cap="The market-entry template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("The market: size, growth and rules", "Start with size and growth, which set the prize: market value, units × price, and a growth rate that also places it in "
                                                       "its life cycle. PESTEL adds the rules of the game, each factor written as an opportunity or a threat with its effect "
                                                       "on the numbers."),
                ("The competition and its reaction", "Size is not profit: the five forces say how much value players keep, and strong rivals, powerful buyers or cheap "
                                                     "substitutes shrink a newcomer's margin. Ask how incumbents will react, since a first-year price war changes every "
                                                     "number."),
                ("Fit: what travels and what is missing", "A company wins abroad with what travels. VRIO tests which resources still give an advantage there: a brand may travel, "
                                                          "a local network does not. CAGE distance measures cultural, administrative, geographic and economic gaps."),
                ("The economics: the break-even share", "The economics branch is one comparison. Break-even volume = fixed costs / unit contribution, divided by the market's "
                                                        "units to give the break-even share; payback and NPV add time. Set it against the share the company can credibly win by "
                                                        "year 3."),
                ("The entry mode", "Entry modes run from exporting and licensing, through franchising and joint ventures, to acquisitions and "
                                   "subsidiaries: each step adds control and margin, but also fixed costs, capital and risk. A partner carries local fixed "
                                   "costs, so the break-even share falls, and so does profit at high volume."),
                ("The risks and the decision", "The last branch lists what would break the plan, country rules, rising barriers, rivals' reaction, and tests the "
                                               "economics against it, for example payback at half the planned share. Rule: enter if the share the company can win "
                                               "beats the break-even share of a mode it can carry; if the gap is thin, pilot first."),
            ],
            how=["Draw the six branches first, answer those the exhibits feed with a number each, and end with the two shares compared "
                 "and a mode chosen."],
            case=dict(name="Starbucks in China", ctx=[
                "Starbucks opened its first mainland China store in Beijing in 1999, in a tea-drinking country where coffee was a "
                "luxury. Under strict foreign-ownership rules it entered region by region with local partners, licensees and joint "
                "ventures in the north, east and south, adapting stores with more seats, tea-based drinks and local food. In 2017 it "
                "paid about $1.3bn for the half of the East China joint venture it did not own, some 1,300 stores, and has since run "
                "every mainland store itself. China became its second-largest market, though from 2017 app-based rivals such as Luckin "
                "Coffee competed hard on price. Prices, costs and store counts in the slides are illustrative."]),
            figs=[
                dict(case=True, t="Can we win there? CAGE: three high distances, each with its own answer", fig=B.ex_entry_cage("en"),
                     cap="The four CAGE distances between the US and China in 1999, and how Starbucks answered each.",
                     side=["Distance did not stop the entry; it shaped it. Each high distance became an adaptation of the store or a partner (9.4.1)."]),
                dict(case=True, t="Does it pay? A store breaks even at 360 drinks a day, 80% of a mature one", fig=B.ex_entry_store("en"),
                     cap="Break-even of one store per day, set against what a mature store sells (illustrative figures).",
                     side=["The break-even share at store level: fixed costs / contribution, per day, compared with a proven benchmark rather "
                           "than with hope (5.2.1)."]),
                dict(case=True, t="Which way in? Partners pay below 250 stores, own stores above", fig=B.ex_entry_mode("en"),
                     cap="Starbucks' profit from one region through a partner or with its own stores, by number of stores (illustrative).",
                     side=["The mode trade-off of 9.3.1: a partner has no regional fixed costs, own stores keep twice the margin. Buying out "
                           "East China at 1,300 stores followed it."]),
                dict(case=True, t="What could stop it? A 12% price war wipes out a mature store's profit", fig=B.ex_entry_risk("en"),
                     cap="One mature store's yearly profit under three shocks of 10%, and the size of each shock that takes it to zero "
                         "(illustrative figures, as in the break-even slide).",
                     side=["The stress test of the risk branch: a price cut removes margin on every drink, so it hurts most; app-based "
                           "rivals such as Luckin attacked on price from 2017."]),
            ],
            trap="Do not answer “yes, the market is big”. China was huge in 1999, but the case turned on the share Starbucks could win store by "
                 "store and on the mode that let it carry the fixed costs: a big market with a high break-even share is a bad entry.",
            more=qtable([
                ("Is market Y attractive?", "Size and growth with numbers, PESTEL factors as opportunities or threats, the five forces with a verdict"),
                ("Should the company enter?", "Break-even share vs credible share by year 3, payback, and the capability gaps (VRIO, CAGE)"),
                ("Which entry mode?", "Each mode on control, resources committed, speed and risk; the one the numbers and the capabilities support"),
                ("Was the entry mode right? (Termoibérica)", "Per country: what the mode gave (speed, control, local assets) and what went wrong; an alternative with a reason"),
            ]),
            sm=["Market → competition → fit (VRIO, CAGE) → economics (break-even share) → mode (9.3.1) → risks; the decision compares the share "
                "you can win with the share you need.",
                "Starbucks in China: distances answered with adaptations and partners; partners while a region was small, own stores once the "
                "volume paid for them."],
            rule="Enter only where the share you can win beats the share you need.",
        )],
    ),
    dict(
        title="M&A: buying a company",
        lead="Should the company buy, and how much can it pay? The answer is a value bridge and an integration plan.",
        mini=mini_ma(),
        gl="Max price = standalone value + PV of synergies − integration costs; integration decides whether synergies arrive.",
        steps=[dict(
            id="u12-ma",
            title="Template: should X buy Y, and at what price?",
            kp="An M&amp;A case asks whether to buy a company and at what price. The template keeps the two questions apart: first whether "
               "buying is the right way to reach the goal at all, then what the target is worth to this buyer, its value on its own plus the "
               "synergies the buyer can add, minus what it costs to combine them. The number that decides it is the <b>walk-away price</b>"
               ": above it the buyer hands the target's shareholders all the synergies, and more.",
            fig=B.fig_ma("en"),
            ft="The M&amp;A template: five branches, a tool and a number each",
            side=["The first branch asks whether to buy at all; the next three build the price; the last asks what could make the deal fail "
                  "after signing.",
                  "Walk-away price = standalone value + present value of synergies − integration costs (7.5.1)."],
            cap="The M&amp;A template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("Buy, build or ally", "An acquisition is one of three ways to get a capability, and the most expensive: build, ally or buy. Buy when speed "
                                       "matters and the capability is hard to build; ally when the need is partial or uncertain; build when control and "
                                       "learning matter more than time."),
                ("The standalone value", "The standalone value is what the target is worth as it is, usually EBITDA × the sector's multiple, or the share price "
                                         "before any bid. It is the floor of the negotiation: everything paid above it, the premium, must come from synergies."),
                ("The synergies", "Synergies are the extra value created by combining the two firms. Cost synergies are fairly certain and quick; revenue "
                                  "synergies are often larger but less certain, so give them a lower probability. Each is worth yearly amount after tax / "
                                  "discount rate."),
                ("The walk-away price", "The walk-away price is standalone value + PV of synergies − integration costs, the one-off costs of merging systems, "
                                        "people and brands. Above it, value is destroyed for the buyer, and a bidding war is where it is usually crossed: the "
                                        "winner's curse."),
                ("Risks after signing, and the decision", "Most deals fail after signing, not at it. Regulators can block the deal, and integration is where synergies are won or "
                                                          "lost, as two cultures and systems become one (7S) and the change is managed (Lewin). Rule: buy only below the "
                                                          "walk-away price, with a plan for who integrates what."),
            ],
            how=["Answer why buy before how much, build the value bridge from the exhibits, compare the price with the walk-away price, "
                 "and name the two or three risks that would erase the synergies."],
            case=dict(name="Disney and 21st Century Fox", ctx=[
                "In December 2017 Disney agreed to buy most of 21st Century Fox, Rupert Murdoch's film and television group, for "
                "$52.4bn in Disney shares. The assets included the 20th Century Fox studio (Avatar, X-Men, The Simpsons), the FX and "
                "National Geographic channels, Star India, 30% of Hulu and 39% of Sky. Disney was preparing Disney+ and had decided to "
                "stop licensing its films to Netflix. In June 2018 Comcast bid $65bn in cash and Disney answered with $71.3bn in cash "
                "and shares; Comcast withdrew in July and the deal closed in March 2019. Disney sold Fox's 22 regional sports networks "
                "for approval and announced about $2bn a year of cost savings. The discount rate and integration cost are illustrative."]),
            figs=[
                dict(case=True, t="Why buy? Building or licensing could not fill Disney+ by 2019", fig=B.ex_ma_modes("en"),
                     cap="Build, ally or buy compared for Disney's goal: a large library for its own streaming service.",
                     side=["The test of 7.4.1: speed and control mattered more than cost, and a target existed; licensing was closing as each "
                           "studio kept its titles."]),
                dict(case=True, t="Which synergies? $2bn a year of cost cuts is worth about $20bn today", fig=B.ex_ma_syn("en"),
                     cap="Disney's announced cost savings taken to present value (tax and discount rate as in the price slide), and the "
                         "revenue synergies set apart by how certain they were.",
                     side=["Cost synergies come from overlaps and are fairly certain; revenue synergies are larger but slower, so a careful "
                           "buyer prices the first and treats the second as upside."]),
                dict(case=True, t="What is the most we can pay? About $70bn: Disney paid $1.1bn above", fig=B.ex_ma_price("en"),
                     cap="A value bridge for Fox: the first agreed price, plus cost synergies at present value, minus integration (discount rate "
                         "and integration cost illustrative).",
                     side=["Cost synergies alone lift the walk-away price to about $70bn; the last $1.1bn of the $71.3bn had to come from revenue "
                           "synergies, the less certain kind."]),
                dict(case=True, t="What could break it? Disposals and integration cost, streaming paid off", fig=B.ex_ma_after("en"),
                     cap="The risks branch of the template checked after closing, 2019 to 2021.",
                     side=["The risks of the template all appeared: forced disposals, integration losses and a studio closed; the revenue "
                           "synergy, Disney+, arrived fast."]),
            ],
            trap="Do not confuse a good strategy with a good deal. Disney's reasons to buy Fox were strong, but the price is a separate question: "
                 "above the walk-away price even the right acquisition destroys value, and a bidding war is when buyers cross it.",
            more=qtable([
                ("Should the company buy Y?", "Rationale vs building or allying; standalone value; net synergies vs premium; verdict with a maximum price"),
                ("Which synergies are there?", "Cost, revenue and other, each with a € figure or at least an order of magnitude, and how likely it is"),
                ("What are the risks?", "Overpaying, funding, integration (culture, people, systems), customer and rival reaction, antitrust"),
                ("How would you integrate it?", "Who leads, what is merged and what is kept apart, 7S of the combined firm, Lewin plan with dates"),
            ]),
            sm=["Why buy (7.4.1) → standalone value → synergies at PV → walk-away price = standalone + PV of synergies − integration → risks "
                "after closing.",
                "Disney and Fox: the only route to a library in time, bought near the walk-away line after Comcast's bid; its value rests on "
                "Disney+."],
            rule="Pay less than standalone value plus net synergies, and plan the integration.",
        )],
    ),
    dict(
        title="Raising profitability",
        lead="Profits are falling: find the node of the profit tree that moved before proposing any lever.",
        mini=mini_profit(),
        gl="Us or the industry? Then revenue (customers × frequency × spend) and costs (fixed, variable) until the driver shows.",
        steps=[dict(
            id="u12-profitability",
            title="Template: profits are falling, why and how to fix it?",
            kp="A profitability case starts from a symptom, profits are falling, and asks for the cause and the cure. The template is a "
               "diagnosis before a prescription: first rule out the whole industry, then break profit into its drivers to find the node that "
               "moved, and only then choose levers, which must fit how the company competes. The tool at its centre is the <b>profit tree</b>"
               ": profit = revenue − costs, revenue = customers × frequency × spend, costs = variable cost per unit × "
               "units + fixed costs.",
            fig=B.fig_profit("en"),
            ft="The profitability template: diagnose first, then choose levers",
            side=["The first three branches diagnose where the profit went; the last two prescribe: levers that fit the strategy, and scale if "
                  "it is missing.",
                  "A lever is worth proposing only if it acts on the node that moved, with its € effect."],
            cap="The profitability template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("Us or the whole industry", "The first question separates two cases. If rivals' margins fall too, the cause is in the industry and the answer is "
                                             "strategic. If rivals earn well and the company does not, the cause is inside, and benchmarking shows where: price, "
                                             "volume, cost per unit or mix."),
                ("The revenue driver that fell", "The profit tree splits revenue into customers × frequency × spend (or units × price), and each driver's change is "
                                                 "multiplied out to its euro effect. Find the node that moved: fewer customers means attraction or rivals, a lower price "
                                                 "means positioning or buyer power."),
                ("The cost drivers and operating leverage", "Costs split into variable costs per unit and fixed costs in total, each traced to its drivers: input prices, scale, "
                                                            "capacity use, wages. Operating leverage, DOL = contribution / profit, magnifies any change in sales when fixed costs "
                                                            "are high, both ways."),
                ("Levers that fit the strategy", "Choose levers for the node that moved, and fit them to the generic strategy: a cost leader protects its cost gap; a "
                                                 "differentiator cuts costs only where buyers do not notice. A price cut needs the volume test, volume needed = margin / "
                                                 "(margin − cut) − 1."),
                ("Buying scale, and the decision", "When the cause is structural, too little scale in a consolidating industry, a merger can cut costs faster than any "
                                                   "internal lever, and the M&amp;A template applies. Rule: act on the node that moved with two or three levers, each with "
                                                   "its euro effect and a KPI; never cut costs to cure a revenue problem."),
            ],
            how=["Compare the margin with a rival's, rebuild the profit tree for two years, find the node that moved, and propose two or "
                 "three levers on it, each with its € effect and a check that it fits the strategy."],
            case=dict(name="Ryanair, 2013 to 2015", ctx=[
                "Ryanair is Europe's largest low-cost airline and its cost leader. In autumn 2013 it issued two profit warnings: to "
                "fill its planes it had cut fares, and profit after tax for the year to March 2014 fell 8%, to €523m, its first fall in "
                "five years, while easyJet, with allocated seats and main airports, reported record profits. Customers complained about "
                "Ryanair's fees and manners, and its chief executive conceded it had to stop annoying them for no reason. The answer, "
                "Always Getting Better, brought allocated seating, a second free small bag, lower fees, a new website and app, a "
                "Business Plus fare and more flights to main airports. In the year to March 2015 Ryanair carried 11% more passengers, "
                "filled 88% of its seats and raised profit by 66%, to €867m. The European Commission had blocked its Aer Lingus bids in "
                "2007 and 2013. Profit per passenger is computed from the reported totals."]),
            figs=[
                dict(case=True, t="Us or the industry? easyJet's profit rose 22% as Ryanair's fell 8%", fig=B.ex_profit_peer("en"),
                     cap="Profit change of Ryanair and of its closest rival, easyJet, in their 2014 financial years (reported; Ryanair after "
                         "tax, year to March; easyJet before tax, year to September).",
                     side=["The first branch of the template: a close rival in the same market thrived, so the cause was inside Ryanair and "
                           "the answer had to be a company fix."]),
                dict(case=True, t="Which revenue driver fell? Profit per passenger, not passengers", fig=B.ex_profit_pax("en"),
                     cap="Ryanair's profit split into passengers × profit per passenger, years to March 2013 to 2015 (from reported totals).",
                     side=["The profit tree on two nodes: passengers rose 3% while profit per passenger fell 11%, so the cure had to work on "
                           "fares and the reasons to fly Ryanair."]),
                dict(case=True, t="Which cost driver rose? Fixed costs amplified the fall, then the rise", fig=B.ex_profit_dol("en"),
                     cap="Change in passengers and in profit after tax, years to March 2014 and 2015.",
                     side=["Operating leverage (5.3.1): with most costs paid per flight, profit moves about six times as much as volume, in both "
                           "directions."]),
                dict(case=True, t="Which levers fit? Cheap fixes that kept the lowest cost", fig=B.ex_profit_levers("en"),
                     cap="The levers of Always Getting Better, the node of the profit tree each one moves and what it cost.",
                     side=["A cost leader's levers (6.1.1): remove irritants that cost little, add revenue per passenger and leave the cost gap "
                           "untouched."]),
            ],
            trap="Do not cut costs to cure a revenue problem. Ryanair already had the lowest costs in Europe; its profit fell because fares and the "
                 "reasons to choose it fell, so the levers had to win customers back without giving up the cost lead.",
            more=qtable([
                ("Why have profits fallen?", "Industry vs company check; profit tree with numbers; a bridge from last year's profit to this year's"),
                ("Propose measures to raise profitability", "Two or three levers on the node that moved, each with its € effect and its fit with the strategy"),
                ("Is a price cut a good idea?", "Volume needed = old contribution / new contribution − 1; elasticity; rivals' reaction (five forces)"),
                ("Is the company too exposed to a fall in sales?", "DOL = contribution / profit; break-even volume and the safety margin"),
            ]),
            sm=["Us or the industry (benchmark) → profit tree: revenue or cost node → levers that fit the strategy → scale (12.2.1); DOL "
                "explains why profit swings more than sales.",
                "Ryanair 2014: passengers +3%, profit per passenger −11%, profit −8%; irritants fixed, cost lead kept: +66% profit in 2015."],
            rule="Find the node that moved before proposing a lever.",
        )],
    ),
    dict(
        title="Growth strategy",
        lead="How does the company reach the target? Size the gap, then fill it with options that are sized, weighted and feasible.",
        mini=mini_growth(),
        gl="Gap = target − momentum; fill it with Ansoff options, each with €, probability and mode (organic, alliance, M&A).",
        steps=[dict(
            id="u12-growth",
            title="Template: how do we grow from €A to €B?",
            kp="A growth case gives a target, reach €B from €A by a date, and asks how. The template turns the target into a <b>growth gap</b>"
               ": the part of the target that the current business will not reach on its own momentum. The rest of the "
               "template fills that gap with options, each sized in euros and weighted by its probability, funded where the company's position "
               "is strongest and pursued in a way the company can carry.",
            fig=B.fig_growth("en"),
            ft="The growth template: size the gap, then fill it with options",
            side=["The first branch sizes the gap; the next three choose where, with which businesses and how to grow; the last tests whether "
                  "the company can do it.",
                  "Options are added safest first until their risk-weighted value covers the gap."],
            cap="The growth template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("The growth gap", "The target must first be a SMART objective: a number and a date. The momentum is where the business goes without new "
                                   "action, base × (1 + g)ⁿ with g the growth of its markets; the growth gap, target minus momentum, is the problem to "
                                   "solve."),
                ("Where to grow: Ansoff", "Ansoff's matrix lists where to look: market penetration, the same products to the same customers; market development, "
                                          "new customers or countries; product development, new products; and diversification, both new. Risk rises along that "
                                          "order, so size each option in € and weight it by a falling probability."),
                ("Funding the best-placed businesses", "In a multi-business company the money should flow to the units best placed in the most attractive markets. The BCG "
                                                       "matrix reads market growth against relative share; the McKinsey/GE matrix, attractiveness against competitive "
                                                       "strength. Verdicts: invest, hold, harvest or divest."),
                ("How to grow: build, ally or buy", "Each option can be pursued organically, through an alliance or by acquisition: build, ally or buy. Building keeps "
                                                    "control but is slow; buying is fast but expensive and risky; an alliance shares both. Rule of thumb: buy what you need "
                                                    "fast, ally for what you cannot do alone, build what you must control."),
                ("Feasibility and the decision", "The last branch tests feasibility: the capabilities each option needs (VRIO), what the corporate centre can add "
                                                 "(parenting) and the funding, with each option's NPV. Rule: add risk-weighted options, safest first, until they cover "
                                                 "the gap; diversify only where a capability links it to the core."),
            ],
            how=["Compute the momentum and the gap first, place the case's options in Ansoff's boxes with a € figure and a probability "
                 "each, and add them until the gap is covered: a target without the gap arithmetic is only a wish."],
            case=dict(name="Apple's services, 2016 to 2020", ctx=[
                "In January 2017, with iPhone sales no longer growing, Apple set a public goal: to double its services revenue, $24.3bn "
                "in fiscal 2016, by 2020, about 19% a year. Services meant the App Store, iCloud, AppleCare, Apple Pay and Apple Music, "
                "launched in 2015 after Apple bought Beats in 2014 for about $3bn. Apple sold more services to its own users, launched "
                "Apple Arcade, Apple TV+, News+ and the Apple Card (with Goldman Sachs) in 2019, bundled them as Apple One in 2020, and "
                "put Apple Music and its TV app on other makers' devices. By 2020 about 1.5 billion Apple devices were in use, and "
                "services earned a gross margin of about two-thirds, roughly double that of hardware. Services revenue reached $53.8bn "
                "in fiscal 2020. The momentum rate and the size and probability of each option are illustrative."]),
            figs=[
                dict(case=True, t="How big is the growth gap? About $13bn above momentum by 2020", fig=B.ex_growth_gap("en"),
                     cap="Apple's services revenue from fiscal 2016 to the 2020 goal: momentum, then risk-weighted options (illustrative), and "
                         "the reported result.",
                     side=["Momentum covers less than half of the increase; the options had to fill $13bn, and the reported $53.8bn shows they "
                           "did, with room to spare."]),
                dict(case=True, t="Where can we grow? Three Ansoff boxes, penetration first", fig=B.ex_growth_ansoff("en"),
                     cap="Apple's services options on Ansoff's matrix, each sized and weighted by its probability (illustrative).",
                     side=["The safest box, penetration, carries the largest weight; diversification was not needed to close the gap, so it "
                           "stays empty (7.1.1)."]),
                dict(case=True, t="Which businesses get the money? Services: 20% of sales, 34% of gross profit", fig=B.ex_growth_fund("en"),
                     cap="Apple's net sales and gross profit by segment in fiscal 2020, and the yearly growth of the iPhone and of services "
                         "from fiscal 2016 (reported).",
                     side=["The portfolio logic of BCG: fund the fast-growing, high-margin business; the flat iPhone, still the largest, is "
                           "the cash cow and the base that services sell to."]),
                dict(case=True, t="How do we grow? Buy for speed, ally for licences, build for control", fig=B.ex_growth_modes("en"),
                     cap="Apple's new services and the mode each one came by.",
                     side=["Each mode filled a different gap: Beats gave Apple Music a running start, Goldman Sachs a banking licence, its own "
                           "teams the platforms it must control."]),
            ],
            trap="Do not list Ansoff's four boxes without numbers. The case asks whether the options close the gap: size each one, weight it by "
                 "its probability and add them up; Apple's goal was credible because selling more to its own base was both the largest option and "
                 "the safest.",
            more=qtable([
                ("Which growth options does the company have?", "Ansoff with one case example per box, each sized in € and ranked by risk"),
                ("Organic, alliance or acquisition?", "Control, speed, cost and risk of each mode for the chosen option; the capabilities the company lacks"),
                ("Which businesses should be funded?", "BCG or GE position of each unit, with numbers; invest, hold, harvest or divest"),
                ("Is the growth target realistic?", "Gap vs momentum; risk-weighted options; what has to be true for each"),
            ]),
            sm=["Gap = target − momentum → options in Ansoff, each € × probability → fund the best-placed units (BCG, GE) → build, ally or buy → "
                "can we do it?",
                "Apple's services: double $24.3bn by 2020; the installed base first, new services second; $53.8bn in fiscal 2020."],
            rule="Size the gap, then fill it with options that are sized, weighted and feasible.",
        )],
    ),
    dict(
        title="Comparing business models",
        lead="Two ways of making money compared per customer: what each customer is worth against what it costs to win.",
        mini=mini_bm(),
        gl="Per customer: revenue, contribution, CAC, churn → LTV/CAC, payback and break-even customers for each model.",
        steps=[dict(
            id="u12-business-models",
            title="Template: model A or model B?",
            kp="A business-model case compares two ways of making money from the same customers: selling once or by subscription, owning or "
               "licensing, a product or a platform. The template compares them <b>per customer</b>, because that is where the models differ: what "
               "each customer pays and costs, how long customers stay and therefore what one is worth over its life, the <b>lifetime value</b> "
               "(LTV), set against the cost of acquiring one (CAC). Then it asks how large the business must become, how risky the switch is "
               "and which model fits how the company competes.",
            fig=B.fig_bm("en"),
            ft="The business-model template: compare the models per customer",
            side=["The first three branches build each model's economics per customer; the last two test scale, the transition and the fit with "
                  "strategy.",
                  "LTV = yearly contribution per customer / churn; an LTV/CAC of about 3 or more is healthy (5.5.1)."],
            cap="The business-model template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("How each model makes money", "Describe each model with the Business Model Canvas, or the digital business model grid: who pays, for what, how often "
                                               "and through which channel. The output is revenue per customer per year: a one-off sale earns a large amount once, a "
                                               "subscription a smaller amount every period."),
                ("What each model costs", "The cost side has three parts: the cost of acquiring a customer (CAC), the cost of serving one each year and the fixed "
                                          "cost of the platform. Unit economics turns them into a yearly contribution per customer; a platform with high fixed "
                                          "costs is very profitable once large, and fragile while small."),
                ("What a customer is worth", "Lifetime value is LTV = yearly contribution / churn, since a churn of 10% a year means a customer stays ten years. LTV "
                                             "against CAC gives the verdict: about 3 or more is healthy, below 1 each new customer destroys value. Doubling churn "
                                             "halves LTV, so repeat the comparison at a higher churn."),
                ("Scale and the risks of switching", "Fixed costs set the scale: break-even customers = fixed costs / contribution per customer. Switching models has a "
                                                     "transition cost: revenue that arrived at once now arrives over years, so revenue and cash dip before the base "
                                                     "rebuilds."),
                ("Fit with the strategy, and the decision", "The model must fit the strategy and the resources (VRIO): a subscription suits a product used often, with high "
                                                            "switching costs; a one-off sale a product bought rarely. Rule: choose the model with the better LTV/CAC that the "
                                                            "company can fund through the transition, after stressing churn."),
            ],
            how=["Build a per-customer table for each model (revenue, contribution, churn, LTV, CAC), repeat it at a worse churn, then "
                 "check scale, cash needed during the switch and fit with the strategy."],
            case=dict(name="Adobe: from Creative Suite to Creative Cloud", ctx=[
                "Until 2012 Adobe sold Photoshop, Illustrator, InDesign and other design software as Creative Suite licences: a "
                "customer paid once, up to about $2,600 for the full collection, then decided whether to buy each paid upgrade; many "
                "skipped several, and pirated copies were common. In 2012 Adobe launched Creative Cloud, the same tools for about $50 a "
                "month, with cloud storage and continuous updates, and in May 2013 it stopped selling new Creative Suite versions. "
                "Users protested with an online petition of tens of thousands of signatures, and revenue fell 8% in fiscal 2013, to "
                "$4.06bn, as income that arrived at once began to arrive monthly. From 2015 revenue grew fast, reaching $7.3bn in "
                "fiscal 2017. The upgrade pattern, margin and churn rates in the lifetime-value slides are illustrative."]),
            figs=[
                dict(case=True, t="What is a customer worth? More by subscription, while churn stays low", fig=B.ex_bm_ltv("en"),
                     cap="Lifetime value of one customer under each model at two churn rates (illustrative).",
                     side=["LTV = contribution / churn: at 10% the subscriber is worth 1.6 times the licence buyer, at 20% slightly less; the "
                           "choice rests on churn (5.5.1)."]),
                dict(case=True, t="How big, how risky? The switch costs a dip before revenue grows", fig=B.ex_bm_dip("en"),
                     cap="Left: revenue to date from one customer under each model (illustrative). Right: Adobe's reported revenue, fiscal "
                         "2011 to 2017.",
                     side=["The transition risk in numbers: revenue fell 8% in fiscal 2013 while the base switched, then rose 80% in four years "
                           "as subscribers accumulated."]),
                dict(case=True, t="Which fits how we compete? Daily use and lock-in favour subscription", fig=B.ex_bm_fit("en"),
                     cap="Four conditions under which a subscription beats a one-off sale, and where Adobe's design software stood on "
                         "each (positions judged from the case).",
                     side=["A product used daily, costly to leave and improved all the time suits a subscription; Adobe met all four, so the "
                           "risk lay in churn and in the dip."]),
            ],
            trap="Do not compare the price of a licence with one month of subscription. Compare what a customer is worth over its life under "
                 "each model, and test it at a higher churn: the subscription is only better while customers stay.",
            more=qtable([
                ("Compare the two business models", "Canvas or DBM description of each; per-customer economics; LTV/CAC and payback side by side"),
                ("Which model should the company adopt?", "The one with the better LTV/CAC that the company can fund and execute; the key assumption and its stress test"),
                ("What are the risks of the new model?", "Churn, cash needs, cannibalisation of the old model, rivals' reaction, platform dependence"),
            ]),
            sm=["Per customer: revenue, cost, LTV = contribution / churn, LTV/CAC → scale (break-even customers) and the transition dip → fit "
                "with the strategy.",
                "Adobe 2013: subscription only; revenue −8% in fiscal 2013, then from $4.06bn to $7.3bn by 2017, because designers stayed."],
            rule="Compare models per customer: LTV against CAC, then cash and risk.",
        )],
    ),
    dict(
        title="Supply chain and operations (OEE)",
        lead="Cost or service problems along the chain: follow the flow from orders to delivery and find hidden capacity first.",
        mini=mini_ops(),
        gl="Orders → supply → production → distribution; OEE = availability × performance × quality shows hidden capacity.",
        steps=[dict(
            id="u12-operations",
            title="Template: how do we cut costs or serve better?",
            kp="An operations case asks how to cut costs or serve customers better, and the template follows the flow of goods: demand, supply, "
               "production, distribution and service. At each stage it looks for the <b>bottleneck</b>, the step that "
               "limits the whole flow, because extra capacity anywhere else is wasted. In production the measure is the <b>OEE</b>, availability × performance × quality, the share of planned time that produces good units: a low OEE means "
               "hidden capacity that can be recovered before buying more.",
            fig=B.fig_ops("en"),
            ft="The operations template: follow the flow, find the bottleneck",
            side=["The rows follow the goods from order to customer; the case is usually decided at the stage where the flow stops.",
                  "OEE = availability × performance × quality: raising it frees capacity without new investment."],
            cap="The operations template drawn without a company: one row per stage of the flow, with its course tool and its number, and the "
                "decision rule.",
            pts=[
                ("The demand to serve", "Operations start from demand: units per period, peaks and backlog. The gap between demand and deliverable capacity is "
                                        "the problem, and peaks matter as much as the average, because a plant sized for the average fails at every peak. A "
                                        "backlog shows the constraint is on the supply side."),
                ("Supply: buying better", "Supply is the first stage of the flow. Supplier power says how much room there is to negotiate; make or buy asks "
                                          "whether a stage should be in-house, when it is specific, uncertain and frequent. Compute each input's weight in the "
                                          "cost of sales."),
                ("Production: where capacity is lost", "Production is where hidden capacity usually sits. The OEE multiplies availability (stops, breakdowns), performance "
                                                       "(slow cycles) and quality (scrap, rework); an OEE of 60% means 40% of capacity is paid for and lost. At the bottleneck "
                                                       "a point of OEE is worth most."),
                ("Distribution: reaching the customer", "Distribution covers storage, transport and the last mile. Transaction costs decide what to keep in-house: a specific, "
                                                        "frequent activity such as delivery to one's own customers may be worth owning. Its numbers are cost per delivery, days "
                                                        "of stock and share of goods damaged."),
                ("Service, and the decision", "The last stage is what the customer sees: lead time, fill rate, defects and claims. Rule: relieve the bottleneck and "
                                              "raise the OEE before buying capacity; invest only when hidden capacity cannot close the gap, and test its NPV. Then "
                                              "watch the next stage, because the bottleneck moves."),
            ],
            how=["Walk the flow from demand to service with one number per stage, find the limiting stage, compute its OEE and the "
                 "capacity a realistic improvement would free, and only then compare it with new capacity."],
            case=dict(name="Tesla's Model 3, 2017–2018", ctx=[
                "Tesla unveiled the Model 3, its first mass-market car, in March 2016 and took about 325,000 reservations in the first "
                "week. Production began in July 2017 with a promise of 5,000 cars a week by year-end, but Tesla built 260 in the third "
                "quarter and 2,425 in the fourth. The battery-module line at its Nevada Gigafactory was slow, and final assembly at "
                "Fremont relied on so much automation that robots stopped or ran slowly; Tesla halted the lines in February and April "
                "2018, and its chief executive admitted excessive automation had been a mistake. Tesla removed robots, put people back "
                "on some stations and in June 2018 added a third assembly line in a tent. In the last week of June it built about 5,000 "
                "Model 3s; output rose from 9,766 cars in the first quarter of 2018 to 53,239 in the third, when delivery became the "
                "next bottleneck. The OEE rates are illustrative."]),
            figs=[
                dict(case=True, t="How much demand must we serve? 325,000 reservations: supply was the limit", fig=B.ex_ops_demand("en"),
                     cap="Model 3 reservations in the first week against cars built per quarter and per week, 2017 to 2018 (reported).",
                     side=["A backlog this large says the market is waiting for the factory: the constraint is supply, so the case moves on "
                           "to where production loses capacity."]),
                dict(case=True, t="Where does production lose capacity? An OEE near 42% hid half the line", fig=B.ex_ops_oee("en"),
                     cap="An OEE cascade for the Model 3 line in spring 2018 (illustrative rates).",
                     side=["Stops, slow robot cycles and rework each take a share; raising the performance rate alone would add 600 cars a week "
                           "without a new line."]),
                dict(case=True, t="The decision: fix the lines first, then add the fastest new capacity", fig=B.ex_ops_ramp("en"),
                     cap="Model 3 production per quarter as reported, with the line fixes and the tent line; OEE before and after illustrative.",
                     side=["Recovered capacity carried most of the ramp; the tent line added the rest quickly and cheaply: the rule of the "
                           "template, in that order."]),
            ],
            trap="Do not answer a capacity problem by building a plant first. Tesla's lines could make far more than they did; the cheaper and "
                 "faster cure was to remove the losses at the bottleneck, and the new line came after.",
            more=qtable([
                ("How can operating costs be cut?", "Cost per stage of the chain; OEE before capex; purchasing (supplier power, renegotiation); each lever in €"),
                ("Make or buy (outsource logistics)?", "Transaction costs: asset specificity, uncertainty, frequency; cost per delivery in-house vs outsourced; control lost"),
                ("Why is service poor?", "Lead time and claims by stage; where the delay is; stock and spares policy; BSC process indicators"),
            ]),
            sm=["Demand → supply (supplier power, make or buy) → production (OEE = A × P × Q) → distribution → service; relieve the bottleneck "
                "before investing.",
                "Tesla's Model 3: 2,425 cars in Q4 2017; less automation and fewer stops, then a tent line: 5,000 a week by end-June 2018."],
            rule="Find hidden capacity (OEE) before buying new capacity.",
        )],
    ),
    dict(
        title="Launching a product or a start-up",
        lead="Is there a business, and what is the cheapest test that would prove it wrong?",
        mini=mini_launch(),
        gl="Problem → TAM/SAM/SOM → edge → unit economics → channel → an MVP with a persevere-or-pivot threshold.",
        steps=[dict(
            id="u12-launch",
            title="Template: should we launch X, and how?",
            kp="A launch case asks whether a new product or start-up should go ahead, and how. Its uncertainty is not in the figures of an "
               "existing business but in assumptions nobody has tested yet: that the problem exists, that customers will pay, that they can be "
               "reached at a reasonable cost. The template checks the problem, the market and the edge, then the <b>unit economics</b> "
               "and the way to the first customers, and ends with the cheapest test of the riskiest assumption, the "
               "<b>MVP</b>.",
            fig=B.fig_launch("en"),
            ft="The launch template: from the problem to the cheapest test",
            side=["The first three branches test the idea, the next two the business, and the last turns the riskiest assumption into an "
                  "experiment.",
                  "Plan on the SOM, the share you can win, never on the TAM."],
            cap="The launch template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("The problem and who has it", "A launch starts from a problem, not a product. The Lean Canvas puts the problem, the segment that has it and how it is "
                                               "solved today at the top. The evidence is the share of interviewed customers who describe it unprompted and what they "
                                               "would pay to solve it."),
                ("Market size: TAM, SAM, SOM", "Market sizing has three steps: the TAM, everyone who could use the product; the SAM, the part the business model can "
                                               "serve; and the SOM, the share the company can realistically win in its first years. Build the plan on the SOM, in "
                                               "euros by year 3."),
                ("The edge over substitutes", "The edge is measured against the substitutes customers use today, not an ideal. The ERRC grid shows what the new offer "
                                              "eliminates, reduces, raises and creates against them; the number is the price against substitutes, or the money and "
                                              "time saved."),
                ("The unit economics", "Unit economics asks what one customer brings and costs: the CAC, the contribution per year and the LTV. Break-even "
                                       "gives the customers that cover the fixed costs, and cash in the bank gives the months of runway. In freemium, "
                                       "calculate per paying customer."),
                ("Reaching the first customers", "The channels block of the canvas chooses the first segment, the early adopters who feel the problem most, and the "
                                                 "channel that reaches them, with a CAC per channel. A product whose CAC exceeds what customers pay over their life "
                                                 "needs a cheaper channel."),
                ("A cheap test, and the decision", "Lean Startup turns the riskiest assumption into an experiment: build the smallest thing that tests it (the MVP), "
                                                   "measure one metric against a threshold set beforehand, and persevere, iterate or pivot. Rule: launch at scale only "
                                                   "when the SOM clears the break-even customers and the MVP its threshold."),
            ],
            how=["Name the riskiest assumption first, size the SOM against the break-even customers, compute the CAC and LTV per paying "
                 "customer, and propose an MVP with its metric and thresholds."],
            case=dict(name="Dropbox, 2007–2010", ctx=[
                "Dropbox began in 2007, when its founder, a student who kept forgetting his USB stick, wrote software to keep files in "
                "sync between computers, and joined the Y Combinator start-up programme with a co-founder. A sync service that works on "
                "every system is hard to build, so before finishing it they posted a three-minute video of the prototype aimed at early "
                "adopters: the beta waiting list went from about 5,000 people to 75,000 overnight. Dropbox launched in 2008 as "
                "freemium, 2 GB free and more space for a fee. Paid search ads cost $233 to $388 per paying customer for a product that "
                "cost $99 a year, so it switched to a referral programme giving free space to both user and friend, which raised "
                "sign-ups by 60% for good. Users grew from about 100,000 in 2008 to around 4 million in early 2010. When it listed in "
                "2018 it had over 500 million registered users, about 11 million paying, and $1.1bn of revenue in 2017. The test "
                "thresholds are illustrative."]),
            figs=[
                dict(case=True, t="Is the market big enough? Plan on the payers: about 2% of users", fig=B.ex_launch_som("en"),
                     cap="Dropbox's users, payers and revenue at its 2018 listing.",
                     side=["The TAM looked like everyone with a computer; the share that paid was about 11 million people, so break-even and "
                           "LTV are computed per payer."]),
                dict(case=True, t="Why would customers pick us? Nothing to carry, sync with no effort", fig=B.ex_launch_edge("en"),
                     cap="Dropbox against the ways people moved files in 2008, a USB stick and emailing files to themselves, factor by "
                         "factor (scores illustrative).",
                     side=["The edge over substitutes, read with ERRC: Dropbox competed on uniqueness, removing the work of carrying and "
                           "syncing, and a free tier made trying it cost nothing."]),
                dict(case=True, t="How do we reach first customers? Ads cost more than a customer paid", fig=B.ex_launch_cac("en"),
                     cap="Cost to win one paying customer through paid search and through referrals, against the yearly price.",
                     side=["A CAC of 2.4 to 3.9 years of revenue sinks a freemium product; a referral that costs a little storage makes users "
                           "the channel."]),
                dict(case=True, t="How do we test it cheaply? A video tested demand before the product", fig=B.ex_launch_mvp("en"),
                     cap="Dropbox's first build, measure, learn loop (thresholds illustrative).",
                     side=["The MVP tested the riskiest assumption, demand, for the cost of a video; the result set the next loop: build the "
                           "product (2.5.1)."]),
            ],
            trap="Do not plan on the TAM. Everyone with a computer could use Dropbox, but only about 2% ever paid: break-even, LTV and the CAC a "
                 "channel can afford must be computed per paying customer.",
            more=qtable([
                ("Is the business viable?", "Problem and WTP evidence; SOM vs break-even customers; LTV/CAC; months of cash"),
                ("How would you validate it?", "The riskiest assumption, the MVP that tests it, the metric and the persevere, iterate or pivot thresholds"),
                ("How should it reach customers?", "First segment, channel and CAC per channel; partners (BMC key partners)"),
            ]),
            sm=["Problem → market (TAM, SAM, SOM) → edge → unit economics (CAC, LTV, break-even customers) → first customers → MVP with "
                "thresholds set before.",
                "Dropbox: a video as MVP (5,000 → 75,000 sign-ups), freemium, referrals instead of ads (CAC $233–388 against $99); about 2% pay."],
            rule="Size the SOM, not the TAM, and test the riskiest assumption first.",
        )],
    ),
    dict(
        title="A plan that is not delivering",
        lead="The Termoibérica case type: diagnose the gap, find whether strategy or execution failed, fix both, then measure.",
        mini=mini_turn(),
        gl="Actual vs plan → strategy or execution (7S) → strategy fix and change plan → scorecard with a kill rule.",
        steps=[dict(
            id="u12-turnaround",
            title="Template: the plan is not delivering, why and what now?",
            kp="The last template is the one the exam's integrating question usually asks for: a plan that is not delivering. Its core is a "
               "separation: before deciding anything, find out whether the plan failed because the <b>strategy</b> was wrong or because it was "
               "badly <b>executed</b>, the two axes of the formulation × implementation matrix (10.1.1). The cures differ completely: a wrong "
               "strategy must be changed, a good one badly executed must be repaired, and a unit that cannot be saved must be closed. Each "
               "decision is then tied to a KPI the board can watch.",
            fig=B.fig_turn("en"),
            ft="The turnaround template: separate strategy from execution",
            side=["Locate the gap first, then test strategy and execution separately; only then choose what to change, repair or close, and how "
                  "the board will know.",
                  "The quadrants of 10.1.1: success, trouble, rescue or ruin, failure."],
            cap="The turnaround template drawn without a company: one row per branch, with its course tool and its number, and the decision rule.",
            pts=[
                ("Locating the gap", "A turnaround starts by locating the problem: actual against plan, unit by unit, product by product, country by "
                                     "country. Attainment = actual / plan usually shows a concentrated gap, which avoids treating the whole company for a "
                                     "disease in one part."),
                ("Wrong strategy or wrong execution", "The formulation × implementation matrix crosses the quality of the strategy with that of its execution: success when "
                                                      "both are good, trouble when a good strategy is badly executed, rescue or ruin when good execution carries a bad "
                                                      "strategy, failure when both are bad. Test execution with the 7S."),
                ("What to fix: change, repair or exit", "The answer depends on the quadrant. A wrong strategy is changed; a good strategy badly executed is repaired through "
                                                        "the weak S with a change plan (Lewin): unfreeze, change, refreeze. Units that cannot be saved are closed or sold."),
                ("How the board will know", "Every decision needs a measure. Control systems and the balanced scorecard turn the turnaround into five to eight "
                                            "KPIs, each with a target and a date, mixing leading indicators such as customer traffic with lagging ones such as "
                                            "margin. An exit rule keeps the plan honest."),
                ("The CEO's proposal", "The integrating answer is a proposal in the chief executive's voice: the diagnosis in one sentence, the quadrant, "
                                       "three dated decisions (change, repair, close), a revised target with its arithmetic, and the KPIs."),
            ],
            how=["Rebuild actual against plan by unit to locate the gap, place the company on the matrix with evidence on both axes, use "
                 "the 7S for execution, and end with three dated decisions and their KPIs."],
            case=dict(name="Starbucks, 2007–2010", ctx=[
                "In 2006 Starbucks announced a goal of 40,000 stores worldwide and was opening several a day. In February 2007 its "
                "chairman, Howard Schultz, warned in an internal memo that growth had diluted the experience: automatic espresso "
                "machines blocked the view of the barista, flavour-locked bags meant coffee was no longer ground in the store, and the "
                "stores had become alike. From late 2007 US store traffic fell, and in January 2008 Schultz returned as chief "
                "executive. He slowed openings, closed 600 US stores, about 70% of them opened since 2006, and 61 of the 84 in "
                "Australia, shut some 7,100 US stores for an afternoon to retrain baristas, launched Pike Place Roast, ground in the "
                "store, installed lower espresso machines, added a loyalty programme and gathered about 10,000 store managers in New "
                "Orleans. Net earnings fell from $673m in fiscal 2007 to $316m in fiscal 2008, then reached a record $946m in fiscal "
                "2010."]),
            figs=[
                dict(case=True, t="Where is the gap? In the newest US stores, as earnings halved", fig=B.ex_turn_gap("en"),
                     cap="Starbucks' net earnings and store count, fiscal 2006 to 2010 (reported, rounded).",
                     side=["Stores grew by a third while earnings fell 44%: each store earned less, and most stores closed in 2008 were among "
                           "the newest."]),
                dict(case=True, t="Wrong strategy or wrong execution? The 7S point to execution", fig=B.ex_turn_7s("en"),
                     cap="The 7S applied to Starbucks in 2007, with the evidence for each S.",
                     side=["Systems, shared values and skills were the weak links and the growth goal strained the rest: the trouble quadrant "
                           "of 10.1.1."]),
                dict(case=True, t="How will the board know? A KPI for each decision of 2008", fig=B.ex_turn_fix("en"),
                     cap="Starbucks' decisions of 2008 sorted by the cause they treat, with the KPI that tracks each.",
                     side=["Each decision answers one cause and has its own indicator, with traffic and comparable sales watched before profit "
                           "(10.6.1)."]),
                dict(case=True, t="What does the CEO propose? Keep the strategy, repair, close the weakest", fig=B.ex_turn_plan("en"),
                     cap="Starbucks' 2008 decisions laid out as the chief executive's proposal: what changes, what is repaired, what is "
                         "closed, when, and the result.",
                     side=["The integrating answer: a one-line diagnosis, then dated decisions sorted into change, repair and exit; "
                           "Starbucks kept its strategy and fixed the rest."]),
            ],
            trap="Do not change the strategy when the execution failed. Starbucks did not stop being a premium coffee experience: it repaired the "
                 "stores, slowed the plan and closed the units that could not be saved, and the record profit of 2010 came from the same strategy.",
            more=qtable([
                ("Why is the plan failing?", "Actual vs plan by unit; matrix quadrant with evidence on both axes; the two or three root causes"),
                ("Apply the 7S", "One line per S with case evidence and what it should be; the weakest link with a reason"),
                ("Design a control system / BSC", "Four perspectives, objectives with indicators and targets, cause-and-effect map, the incentive it corrects"),
                ("Integrating question: the CEO's proposal", "Strategy in one sentence; three decisions with dates; a new target with its arithmetic; five KPIs"),
            ]),
            sm=["Gap by unit → strategy or execution (matrix 10.1.1, 7S) → change, repair or exit → KPIs with targets and an exit rule → the "
                "CEO's proposal.",
                "Starbucks 2008, the trouble quadrant: slower openings, 600 US closures, baristas retrained; earnings $316m (2008), record $946m "
                "(2010)."],
            rule="Diagnose, find the cause, fix, then measure: in that order.",
        )],
    ),
    dict(
        title="Reading the exhibits: from the table to the diagnosis",
        lead="The exhibits hold the numbers you must use; three quick calculations turn the table into a diagnosis.",
        mini=mini_exhibits(),
        gl="Actual / plan, share of the total and non-financial signals: at Termoibérica the problem is abroad, not in Spain.",
        steps=[dict(
            id="u12-exhibits",
            title="From the table to the diagnosis: three calculations",
            kp="The <b>exhibits</b> hold the numbers the answer must use, but a table is not an argument until it is transformed. Three "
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
                ("Change against a reference", "A number alone says nothing; against a reference it says whether things are better or worse, and by how much. The "
                                               "reference can be last year (growth), the plan (variance), or a rival or the market, and the question decides which. "
                                               "Change = (new − reference) / reference."),
                ("Proportion: shares and margins", "Ratios put figures in proportion: profit over sales gives the margin, each part over the total its weight, sales over "
                                                   "stores or customers their productivity. They show what absolute numbers hide, such as sales growing while the margin "
                                                   "shrinks."),
                ("Non-financial signals", "Financial results are the end of a chain that starts with customers and operations. Satisfaction, service times, "
                                          "complaints, staff turnover and market share move first and explain why the money moved; they evidence implementation "
                                          "questions (7S). Stopping at financial numbers describes the symptom, not the cause."),
                ("From numbers to a diagnosis", "The three calculations end in one sentence: where the problem is, how big it is and why. Every number in it should be "
                                                "one you calculated, and it should point to a decision. The marker wants the reasoning, not the decimals."),
            ],
            how=["In the exam, spend the first minutes with the exhibits and a calculator: two or three changes against the right "
                 "reference, one or two ratios, and the signals that explain them, each result written next to the question it answers."],
            case=dict(name="McDonald's", ctx=[
                "The McDonald's case closes with eleven exhibits: the share price against the stock market, five years of financial "
                "data, monthly US sales, the size of the US quick-service market, economic and food-price series, the growth of the "
                "menu and the customer satisfaction scores of the restaurant chains. They hold the evidence for every course question, "
                "but only once transformed. The financial data cover the whole company in millions of dollars; the satisfaction scores "
                "run from 0 to 100."]),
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
]

EXS = [
    ("A Spanish bakery-café chain (fictional) plans 20 shops in Portugal. Each shop has fixed costs of €300k a year; the average ticket is "
     "€6 with a 60% contribution margin. How many tickets a day (360 trading days) does a shop need to break even, and is it credible if the "
     "Spanish shops sell 260 a day?",
     "<p>Contribution per ticket = 6 × 60% = €3.60. Break-even = 300,000 / 3.60 = 83,333 tickets a year / 360 = <b>232 a day</b>.</p>"
     "<p>That is 232 / 260 = 89% of the mature Spanish level, in a country where the brand is unknown: thin. Recommendation: open 5 shops "
     "in Lisbon first, or franchise (the partner carries the fixed costs), and set the go/no-go on tickets per day after six months.</p>"),
    ("A buyer is asked €200m for a target with an EBITDA of €20m in a sector valued at 8 times EBITDA. It expects €5m a year of cost "
     "synergies before tax (25% tax rate, 10% discount rate) and €6m of integration costs. Should it pay the price?",
     "<p>Standalone value = 20 × 8 = €160m, so the premium is 200 − 160 = <b>€40m</b> (25%).</p>"
     "<p>Synergies after tax = 5 × 0.75 = €3.75m a year; PV = 3.75 / 0.10 = €37.5m; net of integration = 37.5 − 6 = <b>€31.5m</b>.</p>"
     "<p>The premium exceeds the net synergies by €8.5m: at €200m the buyer destroys value. Maximum price = 160 + 31.5 = <b>€191.5m</b>; "
     "negotiate below it or walk away.</p>"),
    ("A firm has revenue of €50m, variable costs of 60% of revenue and fixed costs of €15m. Volume falls 10% at the same prices. What "
     "happens to profit, and what does it say about the risk?",
     "<p>Contribution = 50 × 40% = €20m; profit = 20 − 15 = <b>€5m</b>. After the fall: contribution = 45 × 40% = €18m; profit = <b>€3m</b> "
     "(−40%).</p><p>DOL = contribution / profit = 20 / 5 = 4: every 1% of volume moves profit 4%. High fixed costs make this firm fragile; "
     "in a profitability case, look at turning fixed costs into variable ones (outsourcing, variable pay) before cutting price.</p>"),
    ("Revenue is €80m today and the board wants €120m in four years. Momentum is 4% a year. Options: more sales to current customers "
     "(+€8m, 90% likely), a new country (+€20m, 60%) and a new product line (+€10m, 70%). Is the target reachable?",
     "<p>Momentum: 80 × 1.04⁴ = <b>€93.6m</b>; gap = 120 − 93.6 = <b>€26.4m</b>.</p>"
     "<p>Risk-weighted options: 8 × 0.9 + 20 × 0.6 + 10 × 0.7 = 7.2 + 12 + 7 = <b>€26.2m</b>: just enough, with no margin for error. The new "
     "country carries almost half of it, so its entry mode and break-even share (12.1) decide the plan; say what happens if it slips a year.</p>"),
    ("A line is planned for 6,000 hours a year, loses 900 hours to stops, runs at 85% of its rated speed and scraps 4% of output. Demand "
     "will grow 10%. Do you need a second line?",
     "<p>Availability = 5,100 / 6,000 = 85%; performance 85%; quality 96%: OEE = 0.85 × 0.85 × 0.96 = <b>69.4%</b>.</p>"
     "<p>Cut stops to 480 hours (availability 92%) and scrap to 2% (quality 98%): OEE = 0.92 × 0.85 × 0.98 = 76.6%, which is 76.6 / 69.4 = "
     "<b>+10.5%</b> good output. The extra demand fits in the current line: invest in maintenance and quality before a second line.</p>"),
    ("A gym chain (fictional) compares a monthly membership (€40 a month, 50% contribution, 4% of members leave each month, CAC €120) with "
     "a 10-session pass (€90, 60% contribution, each customer buys 1.5 more passes on average, CAC €30). Which model is better?",
     "<p>Membership: €20 of contribution a month; average stay 1 / 0.04 = 25 months; LTV = 25 × 20 = <b>€500</b>; LTV/CAC = 500 / 120 = "
     "<b>4.2</b>; payback 120 / 20 = 6 months.</p><p>Pass: 90 × 60% = €54 per pass × 2.5 passes = <b>€135</b>; LTV/CAC = 135 / 30 = "
     "<b>4.5</b>; paid back at once.</p><p>The ratios are similar, but a member is worth 3.7 times a pass customer. Choose membership if the "
     "chain can fund six months of payback and keep churn low: at 6% a month, LTV falls to €333 and the ratio to 2.8.</p>"),
    ("Termoibérica sold €184m in 2023 with a 9.8% operating margin. In 2026 Iberia sells €192m at 10.1%, Mexico €12.4m at −8.5%, Chile €6.1m at "
     "−3.2% and Morocco €2.5m at −21%. What is the operating profit in 2023 and in 2026, and how much margin does the international business take away?",
     "<p>2023: 184 × 9.8% = <b>€18.0m</b>.</p><p>2026: Iberia 192 × 10.1% = €19.4m; Mexico 12.4 × (−8.5%) = −€1.05m; Chile 6.1 × (−3.2%) = −€0.20m; "
     "Morocco 2.5 × (−21%) = −€0.53m. Abroad = −€1.78m. Group = 19.4 − 1.8 = <b>€17.6m</b> on €213m = <b>8.3%</b>.</p>"
     "<p>Without the international business the margin would be Iberia's 10.1%: going abroad takes almost 2 points of margin while bringing in less than 10% of sales.</p>"),
    ("If Iberia grows 2% in 2027, how much would Termoibérica need to sell abroad to hit 30% of revenue from outside Iberia? Is it credible?",
     "<p>Iberia 2027 = 192 × 1.02 = €195.8m. If abroad is 30% of the total, Iberia is 70%: total = 195.8 / 0.7 = €279.8m and abroad = "
     "<b>€83.9m</b>.</p><p>Today it sells €21m abroad: it would have to quadruple in one year with all three operations losing money. Not credible; "
     "set a new, lower target tied to implementation indicators (certified installers, lead time, margin by country).</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u12-market-entry': 'A market-entry case asks whether to enter and how, in order: attractive market, can we win, does it pay, which mode. The deciding number is usually the break-even share against the share the company can credibly win.',
    'u12-ma': 'An M&A case asks whether to buy and at what price: first whether buying is the right route, then what the target is worth to this buyer (standalone value plus synergies minus integration cost). Above the walk-away price the buyer gives away all the synergies.',
    'u12-profitability': 'A profitability case is a diagnosis before a prescription: rule out the industry, break profit into drivers to find the node that moved, then choose levers that fit how the firm competes. Profit tree: revenue − costs.',
    'u12-growth': 'A growth case turns the target (€A to €B by a date) into a growth gap, the part the current business will not reach. Fill it with options sized in euros, weighted by probability and feasible for the company.',
    'u12-business-models': 'A business-model case compares two ways to earn from the same customers, per customer: what each pays and costs, how long they stay (LTV) against the cost of acquiring them (CAC). Then size, switch risk and fit.',
    'u12-operations': 'An operations case follows the flow of goods (demand, supply, production, distribution, service) and looks for the bottleneck. In production, OEE = availability × performance × quality; a low OEE is hidden capacity to recover before buying more.',
    'u12-launch': 'A launch case tests assumptions nobody has verified: the problem exists, customers pay, they can be reached at a fair cost. Check problem, market and edge, then unit economics, and end with the cheapest test of the riskiest assumption, the MVP.',
    'u12-turnaround': 'The integrating question: the plan is not delivering. First separate a wrong strategy from a badly executed one (formulation × implementation matrix): change the first, repair the second, close what cannot be saved, and tie each decision to a KPI.',
    'u12-exhibits': 'A table becomes an argument after three calculations: the change against a reference (last year, plan, rival), the proportion that gives each figure context, and the non-financial signals that explain why the money moved.',
}
