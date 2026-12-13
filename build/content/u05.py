"""Unit 5: the numbers behind a strategy answer (from the author's consulting frameworks): profit tree, break-even, DOL, NPV,
unit economics and the KPIs in the exhibits, with Starbucks as the case that runs through the unit. The step figures are drawn in
bilingual/u05.py; every number in them was checked with a short script."""
from svg import Svg, C, text_width
import bilingual.u05 as B

N = 5
TITLE = "The numbers: profit tree, break-even and NPV"
SHORT = "The numbers"

INTRO = [
    "The course uses numbers without teaching them: a case gives a results table, a cost structure or an investment, and expects you to turn "
    "it into an argument. This unit gathers the finance and case-interview tools of your consulting framework (the “Rentabilidad” branch: "
    "revenue = customers × frequency × spend per customer, fixed against variable costs, the degree of operating leverage, the value chain "
    "with OEE) and shows how each one feeds a strategy answer.",
    "Six tools: the profit tree to find where profit is lost; break-even to judge a cost structure, a new store or a price cut; operating "
    "leverage (DOL) to read risk; payback, NPV and IRR to decide on an investment; unit economics (CAC, LTV, churn) for subscription and "
    "platform businesses; and the margins and returns (EBITDA, ROE, ROI, plus OEE in a plant) that the exhibits are full of.",
    "One company runs through the unit: Starbucks. Its reported figures (store counts, traffic and ticket, the fiscal 2020 and 2024 accounts, "
    "the Rewards programme) are real and quoted in dollars as published; the market, the store, the roasting line and the Rewards member are "
    "illustrative, in euros, built so that each formula can be seen at work on a business you know.",
    "Rule for the exam: every number ends in a “so…”. “Break-even is 146,000 visits” is arithmetic; “break-even is 400 visits a day and the "
    "store expects 500, so it can lose 20% of its traffic before it loses money” is strategy.",
]

KEYWORDS = [
    ("Contribution margin (margen de contribución)", "price minus variable cost per unit: what each extra sale adds to cover fixed costs."),
    ("Break-even point (punto muerto)", "the volume at which revenue equals total cost: fixed costs / unit contribution."),
    ("Degree of operating leverage (grado de apalancamiento operativo)", "contribution / EBIT: the % change in EBIT for each 1% change in sales."),
    ("NPV (VAN)", "present value of future cash flows at the cost of capital, minus the investment; positive creates value."),
    ("IRR (TIR)", "the discount rate at which NPV is zero; compare it with the cost of capital."),
    ("LTV / CAC", "the margin a customer brings over their life against what it cost to win them; aim above 3."),
    ("EBITDA", "operating profit before depreciation and amortisation; a rough measure of operating cash generation."),
    ("ROE (rentabilidad financiera)", "net income / equity; DuPont splits it into net margin × asset turnover × leverage."),
]

SM_BIG = dict(
    title="The formulas to have ready in the exam",
    sm=[
        "<b>Revenue</b> = customers × purchase frequency × average ticket; <b>profit</b> = revenue − fixed costs − variable costs.",
        "<b>Break-even units</b> = fixed costs / (price − variable cost); in revenue = fixed costs / contribution ratio; "
        "<b>margin of safety</b> = (expected − break-even) / expected.",
        "<b>DOL</b> = contribution / EBIT = %ΔEBIT / %Δsales; EBIT turns negative if sales fall more than 1 / DOL.",
        "<b>NPV</b> = Σ CF<sub>t</sub> / (1 + r)<sup>t</sup> − I<sub>0</sub>; <b>IRR</b>: the r that makes NPV = 0; <b>payback</b>: years until "
        "cumulative cash turns positive.",
        "<b>LTV</b> = monthly margin per customer / monthly churn; <b>LTV / CAC</b> above 3; <b>CAC payback</b> = CAC / monthly margin.",
        "<b>ROE</b> = net margin × asset turnover × assets / equity; <b>OEE</b> = availability × performance × quality.",
    ],
    rule="Every number ends in “so…”: what it means for the decision.",
)


def mini_profit_tree():
    s = Svg(200, 110, "Profit splits into revenue (customers times visits times ticket) and costs (fixed plus variable).")
    s.box(72, 4, 56, 20, "Profit", tone="solid_dark", size=10, bold=True, rx=5, pad=2)
    s.line(100, 24, 58, 36, color="muted")
    s.line(100, 24, 158, 36, color="muted")
    s.box(10, 36, 96, 20, "Revenue", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(124, 36, 70, 20, "Costs", tone="grey", size=10, bold=True, rx=5, pad=2)
    for x, t in [(2, "cust."), (42, "visits"), (82, "ticket")]:
        s.box(x, 66, 30, 20, t, tone="white", size=9, rx=4, pad=1)
    s.text(37, 80, "×", size=10, bold=True)
    s.text(77, 80, "×", size=10, bold=True)
    s.box(122, 66, 32, 20, "fixed", tone="white", size=9, rx=4, pad=1)
    s.text(159, 80, "+", size=10, bold=True)
    s.box(164, 66, 32, 20, "var.", tone="white", size=9, rx=4, pad=1)
    s.line(57, 56, 57, 65, color="muted")
    s.line(159, 56, 159, 62, color="muted")
    s.text(100, 104, "follow the branch that moved", size=9.5, color="orange", bold=True)
    return s.render()


def mini_breakeven():
    s = Svg(200, 110, "One visit's ticket of 4.50 euros split into 1.35 of variable cost and 3.15 of contribution; 420 thousand of fixed costs divided by 3.15 gives 133 thousand visits.")
    s.text(100, 12, "one visit = €4.50", size=9.5, bold=True)
    s.rect(10, 18, 54, 24, fill="red_s", stroke="red", rx=3)
    s.text(37, 34, "var. 1.35", size=9, color="red", bold=True)
    s.rect(64, 18, 126, 24, fill="green_s", stroke="green", rx=3)
    s.text(127, 34, "contribution €3.15", size=9, color="green", bold=True)
    s.text(100, 66, "€420k fixed ÷ €3.15", size=10)
    s.text(100, 86, "= 133k visits", size=10.5, bold=True)
    s.text(100, 102, "365 a day to break even", size=9.5, color="muted")
    return s.render()


def mini_dol():
    s = Svg(200, 110, "A lever on a fulcrum near the left end: a small push on sales moves EBIT a lot at the long end.")
    x1, y1, x2, y2 = 14, 76, 188, 36
    fx = 50
    fy = y1 + (y2 - y1) * (fx - x1) / (x2 - x1)
    s.line(x1, y1, x2, y2, color="fg", sw=3)
    s.polygon([(fx - 9, fy + 16), (fx + 9, fy + 16), (fx, fy + 1)], fill="blue", stroke="blue")
    s.arrow(22, 50, 22, 68, color="orange", sw=2)
    s.text(8, 44, "sales −1%", size=9.5, color="orange", bold=True, anchor="start")
    s.arrow(180, 30, 180, 4, color="red", sw=2.4)
    s.text(172, 22, "EBIT ±7%", size=9.5, color="red", bold=True, anchor="end")
    s.text(fx, fy + 28, "fixed costs", size=9, color="blue", bold=True)
    s.text(140, 92, "long lever =", size=9.5, color="fg")
    s.text(140, 105, "high DOL", size=9.5, color="fg", bold=True)
    return s.render()


def mini_npv():
    s = Svg(200, 110, "Five coins shrinking over five years: one euro later is worth less today at a 10 percent discount rate.")
    vals = [1 / 1.1 ** t for t in range(5)]
    x = 20
    for t, v in enumerate(vals):
        r = 17 * v
        s.circle(x, 52, r, tone="blue" if t else "solid_blue", text="%.2f" % v, size=9, bold=True)
        s.text(x, 86, "today" if t == 0 else "yr %d" % t, size=9, color="muted")
        x += 2 * r + 9 if t < 4 else 0
    s.text(100, 14, "€1 later is worth less today", size=9.5, bold=True)
    s.text(100, 104, "÷ (1 + 10%) each year", size=9.5, color="blue", bold=True)
    return s.render()


def mini_unit_economics():
    s = Svg(200, 110, "A leaky bucket: acquisition pours customers in at a cost, churn leaks them out at the bottom.")
    s.polygon([(62, 30), (138, 30), (128, 92), (72, 92)], fill="white", stroke="fg", sw=1.6)
    s.polygon([(66, 52), (134, 52), (128, 92), (72, 92)], fill="blue_s", stroke="none", sw=0)
    s.arrow(30, 8, 86, 29, color="green", sw=1.6, curve=-12)
    s.text(4, 18, "CAC", size=10, color="green", bold=True, anchor="start")
    s.arrow(118, 93, 150, 106, color="red", sw=1.6)
    s.text(154, 100, "churn", size=10, color="red", bold=True, anchor="start")
    s.text(100, 76, "LTV", size=10, color="blue", bold=True)
    s.text(168, 40, "LTV / CAC", size=9.5, bold=True)
    s.text(168, 54, "> 3", size=10, bold=True, color="green")
    return s.render()


def mini_kpis():
    s = Svg(200, 110, "DuPont as three circles: margin times asset turnover times leverage equals ROE.")
    items = [(26, "margin", "6%"), (82, "asset\nturns", "1.25×"), (138, "lever-\nage", "2.0×")]
    for x, t, v in items:
        s.circle(x, 44, 21, tone="blue", text=t, size=9, bold=True)
        s.text(x, 84, v, size=10, bold=True, color="blue")
    s.text(54, 48, "×", size=12, bold=True)
    s.text(110, 48, "×", size=12, bold=True)
    s.text(176, 40, "=", size=12, bold=True)
    s.text(178, 58, "ROE", size=10, bold=True, color="green")
    s.text(178, 84, "15%", size=10, bold=True, color="green")
    s.text(100, 104, "which lever moved the return?", size=9.5, color="fg")
    return s.render()


CHAPTERS = [
    dict(
        title="The profit tree",
        lead="Break profit into revenue and costs, and revenue into customers, frequency and ticket, until one leaf explains the change.",
        mini=mini_profit_tree(),
        gl="Profit = customers × frequency × ticket − fixed − variable costs; follow the branch that moved.",
        steps=[dict(
            id="u5-profit-tree",
            title="Where did the profit go? Drilling down the profit tree",
            kp="The <b>profit tree</b> (árbol de rentabilidad) breaks profit into the drivers a manager can act on. Profit is <b>revenue</b> minus "
               "<b>costs</b>; revenue is <b>number of customers × purchase frequency × average ticket</b>; costs are <b>variable</b>, which rise with "
               "every unit sold, plus <b>fixed</b>, which stay put whatever the volume. Comparing each node with last year, the plan or a rival and "
               "following the branch that moved turns “profit fell” into one driver that can be explained and priced.",
            rule="Follow the branch that moved, down to one driver, and put a price on the fix.",
            fig=B.fig_tree_frame("en"),
            ft="The framework: profit split into the drivers you can act on",
            side=["Read from left to right: each node is computed from the nodes on its right, so any change in profit sits in at least one "
                  "leaf, and each leaf has its own levers."],
            cap="The profit tree drawn without figures: profit into revenue and costs, revenue into three drivers that multiply, costs into "
                "variable and fixed, and the levers that act on each leaf.",
            pts=[
                ("Revenue or costs",
                 "The first split separates two different problems. A fall in revenue is a market problem: customers left, came less often or "
                 "spent less, and the explanation lies outside the firm, in rivals, substitutes or buyers (the five forces, 3.3.1). A rise in costs "
                 "is an operations problem, and its explanation lies inside, in the activities of the value chain (4.2.1). Saying which side moved, "
                 "with figures, is the first sentence of any profitability answer, and it already tells you which course tool to use next."),
                ("Customers × frequency × ticket",
                 "Revenue splits into three drivers that multiply, so each can move on its own and each has a different cause. The number of "
                 "customers depends on reach and on the offer: segments, channels, stores, conversion. Frequency depends on habit and loyalty: "
                 "loyalty schemes, subscriptions, seasonal products. The average ticket depends on price and mix: up-selling, cross-selling, "
                 "bundles, a premium range. Because the drivers multiply, a 10% fall in one is a 10% fall in revenue even if the others stay flat, "
                 "and a rise in one can hide a fall in another."),
                ("Variable and fixed costs",
                 "Variable costs (materials, packaging, distribution, card commissions, energy per unit) rise with each unit sold; fixed costs "
                 "(rent, salaries, insurance, depreciation, overheads) stay the same within a range of volume. The split matters because the two "
                 "behave differently when volume moves: if sales fall, variable costs fall with them and fixed costs do not. Price minus variable "
                 "cost is the contribution of each unit, the figure that links the tree to break-even (5.2.1) and to operating leverage (5.3.1)."),
                ("Follow the branch that moved",
                 "Put the two periods side by side at each node and go down only where the figure changed. When several leaves moved, price each "
                 "one: a volume effect (the change in units × the old contribution per unit) and a ticket effect (the change in ticket × the new "
                 "units). The effects must add up to the change in profit; if they do not, something was counted twice, which is why the tree has "
                 "to be MECE, mutually exclusive and collectively exhaustive."),
                ("From the leaf to the lever",
                 "The tree ends in a recommendation, not in a diagnosis. Once the leaf that moved is known, the levers on its right become the "
                 "options, and each can be priced with the same arithmetic: what one more visit, one more customer or ten cents on the ticket is "
                 "worth in profit a year. Pricing the levers ranks them and shows which can close the gap; a lever that does not touch the leaf "
                 "that moved rarely fixes the problem."),
            ],
            how=["In an exam answer, open with the branch that moved and its size, then the leaf and why it moved, using case evidence, then the "
                 "lever priced in euros. The profitability template of 12.3.1 follows this order, and the leaf tells you which course tool to bring "
                 "in: the five forces for customers, the value chain for costs."],
            case=dict(name="Starbucks", ctx=[
                "In 2024 Starbucks had a traffic problem. In the last quarter of its fiscal year, sales in US stores open for more than a year fell "
                "6%: transactions fell 10% while the average ticket rose 4%, after years of price rises and long waits at peak hours. In September "
                "2024 the company hired Brian Niccol, who had turned Chipotle around, as chief executive, and his “Back to Starbucks” plan set out "
                "to win back visits with a simpler menu, faster service and less discounting. The figures below follow those percentages in an "
                "illustrative market of 2.0 million customers; the euro amounts are illustrative, not Starbucks' accounts."]),
            figs=[
                dict(case=True, t="Customers × frequency × ticket: Starbucks lost visits (−10%) while its ticket rose (+4%)",
                     fig=B.ex_tree("en"),
                     cap="Starbucks' profit tree in an illustrative market, year 1 to year 2: only two leaves moved.",
                     side=["Customers and fixed costs did not move, so the search stops at two leaves: visits per customer, down from 30 to 27 "
                           "a year, and the ticket, up from €4.80 to €5.00."]),
                dict(case=True, t="Follow the branch that moved: the higher ticket (+€10.8m) offset only half of the lost visits (−€19.8m)",
                     fig=B.ex_bridge("en"),
                     cap="The same market line by line in € million, and the bridge from year-1 profit to year-2 profit.",
                     side=["Each lost visit takes away its contribution, €4.80 − €1.50 = €3.30, not its ticket: the variable cost it saves is "
                           "already netted, so the two effects add up to −€9.0m."]),
                dict(case=True, t="From the leaf to the lever: one visit back per customer a year is worth €7.0m",
                     fig=B.ex_levers("en"),
                     cap="Five levers priced at year-2 figures, in € million of profit a year, against the €9.0m drop.",
                     side=["Winning back visits matches the leaf that moved, which is what Back to Starbucks targets; the two cost levers "
                           "together add €6.1m and cannot close the gap alone."]),
            ],
            trap="Keep the tree MECE: the ticket already includes the price, so price is not a separate branch, and “marketing” is a lever, not a "
                 "driver. Price a lost visit at its contribution, not at its ticket, or the variable cost it saves is counted twice.",
            sm=["Profit = customers × frequency × ticket − variable − fixed costs; follow the branch that moved and price each leaf.",
                "Starbucks (illustrative euros): visits −10% cost €19.8m, the ticket +4% added €10.8m; one visit back a year is worth €7.0m."],
        )],
    ),
    dict(
        title="Fixed and variable costs, break-even",
        lead="Contribution per unit, fixed costs and the volume that covers them: the first test of any plan, store or price change.",
        mini=mini_breakeven(),
        gl="Break-even = fixed costs / (price − variable cost); compare it with the expected volume: that is the margin of safety.",
        steps=[dict(
            id="u5-breakeven",
            title="Break-even for a new store",
            kp="Costs are <b>fixed</b> (costes fijos), which do not change with volume in the short run, or <b>variable</b> (costes variables), "
               "which rise with every unit. Each unit sold brings a <b>contribution margin</b> (margen de contribución), price minus variable cost, "
               "that first covers the fixed costs and then becomes profit. The <b>break-even point</b> (punto muerto) is the volume at which revenue "
               "equals total cost, and the <b>margin of safety</b> (margen de seguridad) is how far the expected volume sits above it.",
            rule="Break-even = fixed / (price − variable), always set against the realistic volume.",
            fig=B.fig_be_frame("en"),
            ft="The framework: where revenue meets total cost",
            side=["Revenue starts at zero and total cost at the fixed costs; the gap between their slopes is the contribution per unit, so the "
                  "larger it is, the sooner the two lines cross."],
            cap="The break-even chart drawn without figures, with the four formulas that read it.",
            pts=[
                ("Fixed and variable costs",
                 "The split depends on the time horizon and on the decision. Over a year, a store's rent, its manager and its equipment are "
                 "fixed; the coffee, milk, cups and card fees of each order are variable; staff hours sit in between, fixed in the short run but "
                 "adjustable to traffic. Classify the costs for the decision at hand: what changes if one more unit is sold, or if the store does "
                 "not open at all."),
                ("Contribution margin",
                 "Price minus variable cost is what each unit adds to cover the fixed costs; divided by the price it gives the contribution ratio, "
                 "the share of each euro of sales left after variable costs. Contribution, not price or revenue, is the right measure of what a "
                 "sale is worth: a lost sale costs its contribution, and a discount comes straight out of it, which is why price cuts hurt most "
                 "where the contribution is thin."),
                ("Break-even point",
                 "Break-even volume is fixed costs ÷ unit contribution; break-even revenue is fixed costs ÷ contribution ratio. It says how many "
                 "units must be sold before the activity stops losing money, which makes it the first test of a new store, product or plant. It "
                 "assumes a constant price and variable cost per unit and fixed costs that do not jump within the range, so state those "
                 "assumptions and recompute if the volume needed requires more capacity."),
                ("Margin of safety",
                 "The margin of safety, (expected volume − break-even) ÷ expected volume, says how much volume can fall before profit turns into a "
                 "loss. It turns break-even into a judgement: 5% is fragile, 30% is comfortable. It is also the inverse of operating leverage at "
                 "that volume (DOL = 1 ÷ margin of safety, 5.3.1), which is why businesses heavy in fixed costs and close to break-even swing so "
                 "hard."),
                ("Testing a price change",
                 "A price cut lowers the contribution of every unit, so it raises break-even and the volume needed to keep the same profit: "
                 "required volume = old volume × old contribution ÷ new contribution. The extra volume needed is always larger, in percentage, "
                 "than the price cut, because the cut comes entirely out of the contribution. The same arithmetic tests a cost increase, and it "
                 "explains why price wars are so costly where contributions are thin (Bowman's clock, 6.4.1)."),
            ],
            how=["In the exam, compute break-even in the case's own unit (visits a day, rooms a night, units a month), compare it with the "
                 "expected volume and turn the gap into a margin of safety; then say whether that margin is enough given what the case says about "
                 "demand risk. Unit 11 applies the same test industry by industry (the store P&amp;L in 11.8.1)."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks ended fiscal 2024 with 40,199 stores worldwide: 52% run by the company and 48% licensed to partners such as airport, "
                "supermarket and bookstore operators. A company-operated store carries its own fixed costs, mainly rent, staff and equipment, so "
                "every new site is a break-even question: how many visits a day must it serve before it covers them? From late 2024 the new "
                "management also chose to rely less on discounts to win back traffic, a choice that changes the contribution of every visit. "
                "The store figures below (€5.00 a visit, €1.50 of variable cost, €511,000 of fixed costs a year) are illustrative, not Starbucks' "
                "accounts."]),
            figs=[
                dict(case=True, t="Break-even and margin of safety: a new Starbucks store needs 400 visits a day and expects 500",
                     fig=B.ex_be_chart("en"),
                     cap="Break-even chart and calculation for one illustrative store open 365 days a year.",
                     side=["At 400 visits a day revenue (€730k) equals total cost; the expected 500 leaves a margin of safety of 20%, so the "
                           "store can lose one visit in five before it loses money."]),
                dict(case=True, t="Contribution: a 10% discount needs 17% more visits just to stand still",
                     fig=B.ex_discount("en"),
                     cap="The same store with every ticket cut by 10%: contribution, break-even and the visits needed to keep the same profit.",
                     side=["The cut takes €0.50 from a €3.50 contribution, so every volume target rises by 3.50 ÷ 3.00 − 1 = 17%: a discount "
                           "pays only if it brings at least that much traffic."]),
            ],
            trap="Break-even divides the fixed costs by the contribution per unit, not by the price; and a margin of safety means nothing without "
                 "a realistic expected volume to measure it against.",
            sm=["Break-even = fixed costs ÷ (price − variable cost); margin of safety = (expected − break-even) ÷ expected.",
                "Starbucks store (illustrative): 400 visits a day against 500 expected, a 20% margin; a 10% discount needs 17% more visits."],
        )],
    ),
    dict(
        title="Operating leverage",
        lead="The mix of fixed and variable costs decides how violently profit reacts when sales move.",
        mini=mini_dol(),
        gl="DOL = contribution / EBIT: with a DOL of 7, a 10% fall in sales cuts EBIT by 70%.",
        steps=[dict(
            id="u5-dol",
            title="Same sales, same profit, different risk",
            kp="The <b>degree of operating leverage</b> (grado de apalancamiento operativo, GAO), contribution ÷ EBIT, measures how strongly "
               "operating profit reacts to a change in sales: with a DOL of 5, a 10% fall in sales cuts EBIT by 50%. It is high when fixed costs "
               "are a large share of total costs, because they do not shrink when sales fall, and it rises sharply as sales approach break-even. "
               "Two firms can have the same sales and the same profit and very different risk.",
            rule="DOL = contribution / EBIT; a high DOL means fill the capacity and fear the downturn.",
            fig=B.fig_dol_frame("en"),
            ft="The framework: the cost mix sets how hard profit swings",
            side=["The two firms earn the same EBIT today; the one with more fixed costs has the steeper line, so it gains more when sales rise "
                  "and reaches zero EBIT after a smaller fall."],
            cap="Operating leverage drawn without figures: two cost structures with the same sales and EBIT, and their EBIT as sales change.",
            pts=[
                ("DOL = contribution ÷ EBIT",
                 "When sales change by a percentage, contribution changes by the same percentage, but EBIT, which is contribution minus fixed "
                 "costs, changes by more. The multiplier is contribution ÷ EBIT, the DOL, equal to %ΔEBIT ÷ %Δsales. It can be computed from a "
                 "cost structure or estimated from two years of reported figures; the second gives an implied DOL that also picks up any costs "
                 "that moved in the meantime."),
                ("Fixed costs make the lever",
                 "The larger the fixed share of the cost base, the bigger the contribution relative to EBIT and the higher the DOL. Airlines, "
                 "hotels, steel plants, software and stores on long leases carry high operating leverage; distributors, consultancies paid by the "
                 "hour and franchisors carry little. High leverage is not bad in itself: it multiplies growth as well as decline, and it is why "
                 "scale pays off once the volume is there (cost leadership, 6.1.1)."),
                ("The cushion: 1 ÷ DOL",
                 "Because EBIT falls by DOL × the fall in sales, it reaches zero when sales fall by 1 ÷ DOL. That figure is the margin of safety "
                 "of break-even analysis (5.2.1) seen from the other side: a DOL of 5 means sales can fall 20% before the operating profit "
                 "disappears. Quoting both in an answer, the multiplier and the cushion, makes the risk concrete."),
                ("Distance to break-even",
                 "The DOL is not a constant of the firm: it depends on how far above break-even the volume sits. Just above break-even EBIT is "
                 "tiny and the DOL explodes; far above it the DOL tends to 1. So always say at which volume it was computed, and expect it to jump "
                 "in a downturn, exactly when the firm can least afford it."),
                ("Lowering the DOL",
                 "A firm can trade margin for safety by turning fixed costs into variable ones: outsourcing, renting instead of owning, paying "
                 "staff by the hour, revenue-sharing contracts, franchising or licensing instead of owning the outlets. The price is a smaller "
                 "share of the upside. Which side of the trade to choose depends on how volatile demand is and how strong the balance sheet is, a "
                 "recurring question in entry modes (9.3.1) and in make-or-buy decisions (7.2.1)."),
            ],
            how=["In an exam answer, compute the DOL from the case's cost structure or from two years of results and translate it into two "
                 "sentences: “a 10% fall in sales cuts EBIT by X%” and “EBIT disappears if sales fall Y%”. Then use it to judge a strategy that "
                 "adds fixed costs or a forecast that is uncertain."],
            case=dict(name="Starbucks", ctx=[
                "Running stores is a fixed-cost business: in fiscal 2024 Starbucks' store operating expenses, mostly staff and occupancy, were 42% "
                "of its revenue. The pandemic showed what that means. In fiscal 2020 comparable transactions fell 22% while the average ticket rose "
                "10%; revenue fell 11% and operating income 62%, and the company put the margin drop mainly down to sales deleverage, the store "
                "costs that stayed while sales fell. Part of the network carries less of that risk: 48% of the stores are licensed, run by partners "
                "who buy their products from Starbucks and pay it royalties. The single-store figures below are illustrative."]),
            figs=[
                dict(case=True, t="DOL in a real P&amp;L: in fiscal 2020 an 11% fall in Starbucks' revenue cut its operating income by 62%",
                     fig=B.ex_fy2020("en"),
                     cap="Starbucks' reported revenue and operating income, fiscal 2019 and 2020, indexed to fiscal 2019 = 100.",
                     side=["The implied DOL of 5.5 mixes operating leverage with the extra costs of the pandemic, but the mechanism is the "
                           "theory's: store costs stayed while traffic fell."]),
                dict(case=True, t="DOL = contribution ÷ EBIT: the new store at 500 visits a day has a DOL of 5",
                     fig=B.ex_store_dol("en"),
                     cap="The illustrative store of 5.2.1 at 500 and at 450 visits a day, in € thousand a year.",
                     side=["A 10% fall in visits removes 10% of the contribution but none of the €511k of fixed costs, so EBIT halves, from "
                           "€127,750 to €63,875."]),
                dict(case=True, t="Distance to break-even: the same store has a DOL of 21 at 420 visits a day and 2 at 800",
                     fig=B.ex_dol_curve("en"),
                     cap="DOL of the illustrative store at different volumes; break-even is 400 visits a day.",
                     side=["With €511k of fixed costs and €3.50 a visit, DOL = visits ÷ (visits − 400): a weak store near break-even is far "
                           "riskier than its sales alone suggest."]),
                dict(case=True, t="Lowering the DOL: a licensed store earns Starbucks the same at 500 visits a day with a DOL of 1",
                     fig=B.ex_licensed("en"),
                     cap="Starbucks' profit from one site, run as its own store or licensed for an illustrative €0.70 a visit.",
                     side=["Licensing gives up most of the upside (+20% instead of +100% when visits rise 20%) in exchange for no fixed costs "
                           "and no loss when traffic falls."]),
            ],
            trap="The DOL is not a fixed trait of a company: it depends on the volume at which it is measured. And it covers operating risk only; "
                 "debt adds financial leverage, which multiplies the swing again below EBIT.",
            sm=["DOL = contribution ÷ EBIT = %ΔEBIT ÷ %Δsales; EBIT falls to zero after a fall in sales of 1 ÷ DOL.",
                "Starbucks: revenue −11%, operating income −62% in fiscal 2020 (DOL about 5.5); a licensed store has a DOL of 1."],
        )],
    ),
    dict(
        title="Payback, NPV and IRR",
        lead="Three ways to judge an investment: how fast the money comes back, how much value it creates and what return it earns.",
        mini=mini_npv(),
        gl="NPV above 0 at the cost of capital creates value; IRR is the rate that makes NPV zero; payback measures risk, not value.",
        steps=[dict(
            id="u5-npv",
            title="Judging a €10m investment",
            kp="An investment is judged on its <b>cash flows</b>, not on its accounting profit. <b>Payback</b> (plazo de recuperación) counts the "
               "years until the cumulative cash turns positive; <b>net present value</b> (VAN) discounts every cash flow at the cost of capital "
               "and subtracts the investment, so a positive NPV means the project creates value; the <b>internal rate of return</b> (TIR) is the "
               "discount rate at which NPV is zero. NPV decides; IRR and payback add return and risk.",
            rule="A positive NPV at the right discount rate decides; payback and IRR add speed and return.",
            fig=B.fig_npv_frame("en"),
            ft="The framework: cash flows, their value today, NPV and IRR",
            side=["A cash flow is worth less today the later it comes; NPV adds those values today and subtracts the investment, and IRR is "
                  "the rate at which the result is zero."],
            cap="Payback, NPV and IRR drawn without figures: cash flows, their value today and the cumulative cash on the left; NPV against the "
                "discount rate on the right.",
            pts=[
                ("Cash flows, not profits",
                 "Start from the cash of each year: the investment at the start, then operating cash flow (profit after tax before depreciation), "
                 "minus extra working capital and later capital spending, plus any residual value at the end. Use only incremental flows, what "
                 "changes because of the project: money already spent (sunk costs) is ignored, and the sales a new product takes from existing "
                 "ones count against it."),
                ("Payback",
                 "Payback counts the years until cumulative cash turns positive, interpolating within the year: years before + amount still to "
                 "recover ÷ that year's cash flow. It is simple and measures exposure, how long the money is at risk, which matters when cash is "
                 "scarce or the future uncertain. But it ignores the time value of money and everything after the payback year, so on its own it "
                 "favours quick, small projects over valuable ones."),
                ("NPV",
                 "NPV = Σ CF<sub>t</sub> ÷ (1 + r)<sup>t</sup> − I<sub>0</sub>, where r is the cost of capital, the return investors could earn "
                 "elsewhere at the same risk. A positive NPV means the project returns more than that and adds that amount of value today, so it is "
                 "the rule that decides: accept projects with a positive NPV and, between exclusive projects, choose the higher NPV. The result "
                 "depends heavily on the rate and the forecasts, so test it at a higher rate and with lower cash flows."),
                ("IRR",
                 "The IRR is the discount rate at which NPV is zero, the return the project earns on its own; it is accepted if it is above the "
                 "cost of capital. It is found by trying two rates either side of zero NPV and interpolating, or with a spreadsheet. Its gap above "
                 "the cost of capital is a measure of safety, but it says nothing about size, so between exclusive projects of different scale or "
                 "timing NPV, not IRR, decides."),
                ("What the numbers miss",
                 "The figures rest on forecasts, so present them with their sensitivity: the fall in cash flows that brings NPV to zero, the rate at "
                 "which the decision changes. They also leave out strategic value: options to expand, learning, the cost of not investing while a "
                 "rival does. In a strategy case NPV is one argument for the decision, to be weighed with the fit of the project to the strategy "
                 "(Units 6 and 7) and its risks."),
            ],
            how=["In the exam, set out the cash flows in a table, discount them at the rate the case gives (or state one), give the NPV and say "
                 "what it means, then add payback for risk and the IRR or a sensitivity for safety. If the case compares options, rank them by NPV "
                 "and explain why a faster payback does not change the ranking."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks roasts most of its own coffee: green beans bought from farmers are roasted and packed in company plants in the United "
                "States and in Amsterdam, which supplies its stores in Europe, the Middle East and Africa. Roasting in-house protects the "
                "consistency on which its premium rests (6.1.1), and it needs capital: a new roasting line is a classic investment decision, "
                "judged on the cash it earns or saves over its life. In 2024, with traffic falling, the same arithmetic also decided where to "
                "spend to win customers back. The €10m line and the two €5m options below are illustrative."]),
            figs=[
                dict(case=True, t="NPV and payback: the €10m roasting line pays back in 2.9 years and creates €3.8m of value at 10%",
                     fig=B.ex_npv_flows("en"),
                     cap="An illustrative roasting line: €10m today, then €3m, €3.5m and €4m a year for three years, discounted at 10%.",
                     side=["The line returns €8.5m more cash than it cost, but only €3.84m of that is value today: the later a cash flow "
                           "arrives, the less it is worth."]),
                dict(case=True, t="IRR: the roasting line earns about 23%, well above its 10% cost of capital",
                     fig=B.ex_irr("en"),
                     cap="NPV of the same line at discount rates from 0% to 30%.",
                     side=["The 13-point gap between the IRR and the cost of capital is the project's safety margin: its cash flows can fall "
                           "28% before the NPV at 10% turns negative."]),
                dict(case=True, t="Payback against NPV: the faster option (1.7 years) creates the least value",
                     fig=B.ex_payback("en"),
                     cap="Two illustrative €5m options to win back traffic: a discount campaign that pays for two years, or equipment for "
                         "faster service that pays for five.",
                     side=["Payback stops counting when the money is back, so it ignores B's last three years; NPV counts them, and B creates "
                           "about 18 times the value of A."]),
            ],
            trap="Payback is not a measure of value, and a higher IRR does not make a better project: between exclusive options of different "
                 "size or life, choose the higher NPV.",
            sm=["NPV = Σ CF<sub>t</sub> ÷ (1 + r)<sup>t</sup> − I<sub>0</sub>; accept if positive; IRR is the r that makes it zero; payback "
                "measures risk.",
                "Roasting line (illustrative): NPV €3.84m at 10%, IRR 23.3%, payback 2.9 years."],
        )],
    ),
    dict(
        title="Unit economics: CAC, LTV and churn",
        lead="In subscription, platform and online businesses profit is decided customer by customer: what it costs to win one and what it brings before it leaves.",
        mini=mini_unit_economics(),
        gl="LTV = monthly margin / churn; LTV / CAC above 3 and CAC paid back within a year are the usual bars.",
        steps=[dict(
            id="u5-unit-economics",
            title="Is each new customer worth what it costs to win?",
            kp="<b>Unit economics</b> (economía unitaria) judges a business customer by customer. The <b>customer acquisition cost</b> (CAC) is "
               "what it costs to win one; the <b>churn</b> (tasa de abandono) is the share of customers lost each period, so the average life is "
               "1 ÷ churn; the <b>lifetime value</b> (LTV) is the margin a customer brings over that life. Growth creates value only while LTV "
               "comfortably exceeds CAC.",
            rule="LTV = monthly margin / churn; grow only while LTV / CAC stays above 3.",
            fig=B.fig_ue_frame("en"),
            ft="The framework: what a customer brings against what it costs",
            side=["The cohort shrinks by the churn rate each month, so the area under its curve, the average life, is 1 ÷ churn; margin × life "
                  "gives the LTV, set against the CAC."],
            cap="Unit economics drawn without figures: a cohort of new customers shrinking month by month, and the formulas that turn it into "
                "LTV ÷ CAC.",
            pts=[
                ("CAC",
                 "CAC = acquisition spend ÷ new customers won, over the same period. The spend includes everything paid to win them: advertising, "
                 "sales staff, referral bonuses, welcome discounts and free products. A blended figure that divides by all new customers, "
                 "including those who would have come anyway, flatters the CAC; the honest figure uses the paid channels and the customers they "
                 "brought."),
                ("Churn and average life",
                 "Churn is the share of customers who leave or go inactive in a period. If it is constant, a cohort shrinks geometrically and the "
                 "average life is 1 ÷ churn: 5% a month means 20 months. Small changes matter: from 5% to 4% a month lengthens the life by a "
                 "quarter. Churn is usually highest in the first months, so look at cohorts, not at the whole base, where loyal old customers hide "
                 "the newcomers who leave."),
                ("LTV",
                 "LTV = margin per period ÷ churn per period, where the margin is revenue minus the variable costs of serving and rewarding the "
                 "customer, not revenue. Using revenue is the most common error and overstates the LTV by the whole cost of the product. For long "
                 "lives the margins should also be discounted, as in NPV (5.4.1), which lowers the LTV further."),
                ("LTV ÷ CAC and CAC payback",
                 "LTV ÷ CAC above 3 is the usual bar: the customer returns three times what they cost, enough to cover the fixed costs and leave a "
                 "profit. CAC payback, CAC ÷ monthly margin, says how long the cash spent to win the customer is at risk; within a year is the "
                 "usual bar. A ratio below 1 means each new customer destroys value, and growing faster only makes the loss bigger."),
                ("Levers",
                 "The ratio improves through four levers: lower churn (a better product, habit, loyalty schemes, switching costs), a higher margin "
                 "per period (price, mix, frequency), a lower CAC (referrals, cheaper channels, better conversion) and a lower cost to serve. "
                 "Because life is 1 ÷ churn, retention is usually the strongest lever. Growth bought with heavy discounts often raises the CAC and "
                 "attracts the customers who leave first, which is how fast-growing platforms (8.2.1) can lose more as they grow."),
            ],
            how=["In the exam, compute the monthly margin, the life from the churn, the LTV and its ratio to CAC, then say which lever moves it "
                 "most and what the case says about that lever. The same reasoning tests subscriptions, platforms and loyalty schemes (8.2.1) and "
                 "the metrics of a start-up (Lean Startup, 2.5.1)."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks Rewards, the loyalty programme run through the Starbucks app, had 33.8 million members active in the previous 90 days "
                "in the United States at the end of fiscal 2024, and their purchases made up about 60% of what was spent in company-operated US "
                "stores. Members collect “stars” that turn into free drinks and food, receive personalised offers and can order and pay ahead in "
                "the app. A member is a customer with a measurable life: Starbucks pays to win them through offers, and the stars they redeem "
                "lower the margin of each visit. The figures per member below are illustrative."]),
            figs=[
                dict(case=True, t="LTV ÷ CAC: a new Rewards member is worth €180 and costs €60 to win",
                     fig=B.ex_rewards("en"),
                     cap="An illustrative cohort of 1,000 new members, 5% of them going inactive each month, and the value of one member.",
                     side=["Three visits a month at €3.00 of margin, kept for an average of 20 months, give an LTV of €180, three times the €60 "
                           "CAC, which is paid back in under seven months."]),
                dict(case=True, t="Levers: one point less churn beats a 10% price rise; growth bought with discounts sinks the ratio to 1.3",
                     fig=B.ex_ue_levers("en"),
                     cap="LTV ÷ CAC of one member when one input changes at a time (illustrative).",
                     side=["Cutting churn from 5% to 4% adds five months of life and lifts LTV ÷ CAC to 3.75; heavy discounts raise the CAC and "
                           "the churn at once and leave the ratio near 1."]),
            ],
            trap="LTV uses the margin, not the revenue: at €5.00 a visit the revenue-based LTV of a member would be €300, two thirds more than the "
                 "real €180, and a ratio built on it would hide a loss.",
            sm=["LTV = monthly margin ÷ monthly churn; LTV ÷ CAC above 3; CAC payback = CAC ÷ monthly margin, within a year.",
                "Rewards member (illustrative): €9 a month × 20 months = €180 against a €60 CAC, a ratio of 3.0."],
        )],
    ),
    dict(
        title="Margins, returns and the KPIs in the exhibits",
        lead="Read the P&amp;L from revenue to net income, the returns that say whether capital is well used, and OEE on the shop floor.",
        mini=mini_kpis(),
        gl="Gross → EBITDA → EBIT → net margin; ROE = net margin × asset turnover × leverage; OEE = A × P × Q.",
        steps=[dict(
            id="u5-kpis",
            title="From the P&amp;L to ROE, and OEE on the shop floor",
            kp="The exhibits of a case speak in <b>margins</b> and <b>returns</b>. The margins follow the P&amp;L down from revenue: <b>gross "
               "margin</b>, <b>EBITDA</b>, <b>EBIT</b> (operating) and <b>net margin</b>, each a subtotal ÷ revenue. The returns relate profit "
               "to the capital used: <b>ROA</b> to total assets, <b>ROE</b> to shareholders' equity, which <b>DuPont</b> splits into net margin × "
               "asset turnover × leverage. On the shop floor, <b>OEE</b> = availability × performance × quality measures how much of a plant's "
               "time produces good output.",
            rule="Margin = profit / revenue; return = profit / capital; DuPont tells you which lever moved ROE.",
            fig=B.fig_kpi_frame("en"),
            ft="The framework: margins, returns and OEE",
            side=["Read the ladder from the top: each step down removes a block of costs and each blue subtotal ÷ revenue is a margin; "
                  "DuPont and OEE split a result into its factors."],
            cap="The margin ladder, DuPont and OEE drawn without figures.",
            pts=[
                ("The margin ladder",
                 "Gross margin (revenue − cost of goods) measures the product and the purchasing; EBITDA also takes off the operating costs, the "
                 "stores, staff and overheads; EBIT subtracts depreciation and amortisation; net income subtracts interest and tax. The step where "
                 "the margin is lost tells you where to look: a weak gross margin points to price or input costs, a big drop to EBITDA to operating "
                 "costs (the value chain, 4.2.1). Compare each margin with the firm's history and with rivals (benchmarking, 4.4.1), because the "
                 "levels differ widely between industries."),
                ("EBITDA",
                 "EBITDA, earnings before interest, tax, depreciation and amortisation, is a rough proxy for operating cash generation and is "
                 "widely used to compare firms with different financing and asset ages. Its limit is that it leaves out the capital the business "
                 "needs: depreciation is the accounting trace of past investment, and a firm that must keep reinvesting heavily can show a strong "
                 "EBITDA and little free cash. Read it next to capital expenditure."),
                ("Returns on capital",
                 "A margin says how much of each euro of sales is profit; a return says how much profit each euro of capital earns. ROA = net "
                 "income ÷ total assets (EBIT ÷ assets in its operating version), ROE = net income ÷ equity, ROI = profit from an investment ÷ the "
                 "investment. Compare returns with the cost of capital: a return below it destroys value even when the margin looks healthy."),
                ("DuPont",
                 "DuPont splits ROE into three ratios: net margin (net income ÷ revenue) × asset turnover (revenue ÷ assets) × leverage (assets ÷ "
                 "equity). The first two multiply into ROA; leverage shows how much of the return comes from debt rather than from the business. "
                 "Two firms with the same ROE can be very different: a high-margin, slow-turnover luxury brand and a thin-margin, fast-turnover "
                 "discounter, or a sound firm and one inflated by debt."),
                ("OEE",
                 "Overall equipment effectiveness = availability (share of the planned time the line runs) × performance (actual speed ÷ rated "
                 "speed) × quality (good output ÷ total output). It shows how much of a plant's capacity turns into sellable product and where the "
                 "rest is lost: breakdowns and changeovers, slow running and short stops, defects and rework. A higher OEE is extra capacity "
                 "without new investment, often the cheaper alternative to building more (12.6.1)."),
            ],
            how=["In the exam, compute the margins from the case's P&amp;L, find the step where the firm falls behind its history or its rivals, and "
                 "use DuPont to say whether a return comes from margin, turnover or debt. If the case is about a plant, decompose OEE before "
                 "recommending new capacity. The Balanced Scorecard (10.7.1) puts these indicators next to customer and process measures."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks' fiscal 2024 accounts give the real figures: $36.2bn of revenue, $5.4bn of operating income (15.0% of revenue) and "
                "$3.8bn of net income (10.4%). Its balance sheet holds an unusual one: shareholders' equity is negative, −$7.4bn, because years of "
                "share buybacks and dividends, partly financed with debt, have returned more cash to shareholders than the profits the company "
                "kept. Behind the stores sit the roasting plants of 5.4.1, where the use of each line's capacity decides how much coffee it "
                "delivers. The roasting-line figures are illustrative."]),
            figs=[
                dict(case=True, t="The margin ladder: Starbucks keeps 15 cents of each sales dollar as operating profit and 10 as net income",
                     fig=B.ex_sbux_pl("en"),
                     cap="Starbucks' fiscal 2024 P&amp;L as reported, in $bn; EBITDA computed as operating income plus depreciation and "
                         "amortisation.",
                     side=["The biggest step is store operating expenses, 42% of revenue: the fixed-cost weight behind the operating leverage "
                           "of 5.3.1, and where to look first."]),
                dict(case=True, t="DuPont: Starbucks' ROE cannot be read because its equity is negative; its ROA of 12% can",
                     fig=B.ex_sbux_dupont("en"),
                     cap="DuPont with Starbucks' fiscal 2024 figures as reported, in $bn.",
                     side=["Net margin × asset turnover gives an ROA of 12.0%; the leverage term is negative, so the −50% ROE is an artefact of "
                           "the balance sheet, not a loss."]),
                dict(case=True, t="OEE: lifting the roasting line from 73% to 80% adds 9% of output without the €10m line",
                     fig=B.ex_oee("en"),
                     cap="Where the planned time of one illustrative roasting line goes: availability, performance and quality.",
                     side=["Performance loses the most time (13.5 points), so slow roasts and short stops are the first target; reaching 80% OEE "
                           "could delay the new line of 5.4.1."]),
            ],
            trap="Margins and returns only mean something against a benchmark (the firm's history, its rivals, the cost of capital), and ROE is "
                 "meaningless when equity is negative or tiny: use ROA or the return on capital employed instead.",
            sm=["Margins: gross → EBITDA → EBIT → net, each ÷ revenue; ROE = net margin × asset turnover × leverage; OEE = A × P × Q.",
                "Starbucks fiscal 2024: operating margin 15.0%, net 10.4%, ROA 12.0%; negative equity makes its ROE unreadable."],
        )],
    ),
]

EXS = [
    ("A chain of gyms (fictional) earned €4.0m in 2025 and €2.6m in 2026. Members fell from 40,000 to 38,000; the fee stayed at €40 a month; "
     "variable cost is €5 per member a month; fixed costs rose from €12.8m to €13.2m. Where did the profit go?",
     "<p>2025: revenue 40,000 × 40 × 12 = €19.2m; variable 40,000 × 5 × 12 = €2.4m; profit = 19.2 − 2.4 − 12.8 = <b>€4.0m</b>.</p>"
     "<p>2026: revenue 38,000 × 480 = €18.24m; variable €2.28m; profit = 18.24 − 2.28 − 13.2 = <b>€2.76m</b>. Drop: €1.24m.</p>"
     "<p>Members: −2,000 × (40 − 5) × 12 = <b>−€0.84m</b> (68% of the drop). Fixed costs: <b>−€0.4m</b> (32%). Fee and unit cost did not move.</p>"
     "<p>So the main problem is churn or acquisition (why did 2,000 members leave? a low-cost rival nearby? five forces), and the second is cost "
     "creep. Recommendation: a retention plan with a target of members back to 40,000, and a freeze on fixed costs.</p>"),
    ("A product sells at €80 with a variable cost of €50; fixed costs are €1.2m a year and the firm expects to sell 50,000 units. (a) Break-even "
     "and margin of safety. (b) A rival cuts prices; your sales director wants a 10% cut. How many units must you sell to keep the same profit?",
     "<p>(a) Contribution = 80 − 50 = €30. Break-even = 1,200,000 / 30 = <b>40,000 units</b>. Margin of safety = (50,000 − 40,000) / 50,000 = "
     "<b>20%</b>. Profit = 10,000 × 30 = €300k.</p>"
     "<p>(b) At €72 the contribution is €22. Break-even rises to 1,200,000 / 22 = 54,545 units. To keep €300k of profit: (1,200,000 + 300,000) / 22 "
     "= <b>68,182 units, +36%</b>.</p>"
     "<p>A 10% cut needs 36% more volume. Unless demand is very price-elastic, do not follow the cut: defend with differentiation or service "
     "(Unit 6).</p>"),
    ("A hotel has sales of €50m, variable costs of €10m and fixed costs of €32m. Tourism is expected to fall 12% next year. What happens to EBIT, "
     "and what would you recommend?",
     "<p>Contribution = 50 − 10 = €40m; EBIT = 40 − 32 = €8m; <b>DOL = 40 / 8 = 5</b>.</p>"
     "<p>Sales −12% → EBIT −5 × 12% = <b>−60%</b>. Check: sales 44, variable 8.8, fixed 32 → EBIT €3.2m. EBIT reaches zero if sales fall 1 / 5 = 20%.</p>"
     "<p>Recommendation: protect volume (corporate and group contracts, yield management that fills rooms at a lower price as long as it covers the "
     "variable cost) and turn some fixed costs into variable ones (outsourced laundry, flexible staffing) before the downturn.</p>"),
    ("Two projects cost €5m each. A returns €3m in each of years 1 and 2. B returns €1m, €2m and then €3m a year in years 3 to 5. The cost of "
     "capital is 10%. Compare payback and NPV and choose.",
     "<p>Payback: A = 1 + 2 / 3 = <b>1.7 years</b>; B: cumulative −4, −2, +1, so 2 + 2 / 3 = <b>2.7 years</b>.</p>"
     "<p>NPV A = 3 / 1.1 + 3 / 1.21 − 5 = 2.73 + 2.48 − 5 = <b>€0.2m</b>. NPV B = 0.91 + 1.65 + 2.25 + 2.05 + 1.86 − 5 = <b>€3.7m</b>.</p>"
     "<p>Choose <b>B</b>: it creates far more value. A only wins if the company is short of cash or the market is so uncertain that cash after "
     "year 2 is unlikely; say so explicitly if the case hints at it.</p>"),
    ("A language-learning app charges €12 a month; variable cost is €3 a month (payment fees, servers, content royalties); monthly churn is 8% and "
     "CAC is €90. Should it double its marketing budget?",
     "<p>Monthly margin = 12 − 3 = €9. Life = 1 / 8% = 12.5 months. LTV = 9 / 0.08 = <b>€112.5</b>. LTV / CAC = 112.5 / 90 = <b>1.25</b>; CAC "
     "payback = 90 / 9 = 10 months.</p>"
     "<p>Not yet: each customer barely repays its cost. Fix retention first: at 5% churn LTV = 9 / 0.05 = €180 (ratio 2.0); with cheaper "
     "acquisition through referrals (CAC €60) the ratio reaches 180 / 60 = <b>3.0</b>. Then scale marketing.</p>"),
    ("Two retailers both have an ROE of 15%. A: net margin 4%, asset turnover 2.5, assets / equity 1.5. B: net margin 10%, asset turnover 0.75, "
     "assets / equity 2.0. Are they equally good businesses?",
     "<p>A: 4% × 2.5 × 1.5 = <b>15%</b>. B: 10% × 0.75 × 2.0 = <b>15%</b>.</p>"
     "<p>Same ROE, different strategies. A earns thin margins on fast-turning assets with little debt: a cost-leadership model (low prices, high "
     "volume). B earns high margins on slow-turning assets and uses more debt: a differentiated, asset-heavy model with more financial risk. The "
     "question for the case is which model the market rewards and which risk the company can carry; ROE alone does not say.</p>"),
]

