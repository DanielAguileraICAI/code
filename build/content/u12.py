"""Unit 12: case templates, one structure per type of case (the author's "Casos Consultoría" sheet and mega-framework,
merged with the CODE tools)."""
from svg import Svg

N = 12
TITLE = "Case templates: one structure per type of case"
SHORT = "Case templates"

INTRO = [
    "This unit turns your consulting case frameworks (the “Casos Consultoría” sheet and the mega-framework) into one template per type "
    "of case, with the CODE tool on each branch. The exam never says “this is an M&amp;A case”; the board's dilemma does: “should we buy "
    "the distributor?”, “why are margins falling?”, “the plan is not delivering”. Recognise the type, draw the tree, fill each branch with "
    "a tool and a number.",
    "Every template has the same parts: an <b>issue tree</b> (árbol de problemas) whose branches do not overlap and together cover the "
    "question (MECE), the <b>course tool</b> that answers each branch, the <b>numbers to compute</b> from the exhibits, the <b>typical exam "
    "questions</b> and a short worked example. Termoibérica mixes three of them: market entry (Mexico, Chile, Morocco), M&amp;A (the €11m "
    "purchase of Climas del Norte) and a plan that is not delivering (12.8).",
    "Use the trees as a skeleton, not a script: two or three branches answered with case numbers and a conclusion score more than six "
    "branches named without data.",
]

KEYWORDS = [
    ("Issue tree (árbol de problemas)", "the case question split into branches that do not overlap and together cover it (MECE)."),
    ("Break-even share (cuota de equilibrio)", "fixed costs / (unit contribution × market units): the share needed to stop losing money."),
    ("Synergies (sinergias)", "extra value from combining two firms: lower costs, more revenue, or other gains; worth their present value."),
    ("Growth gap (brecha de crecimiento)", "target revenue minus where momentum takes the company; the options must fill it."),
    ("LTV/CAC", "lifetime contribution of a customer divided by the cost of acquiring one; about 3 or more is healthy."),
    ("OEE (eficiencia global del equipo)", "availability × performance × quality: the share of planned time that makes good units."),
    ("TAM, SAM, SOM", "total market, the part your model can serve, and the share you can realistically win."),
    ("Variance (desviación)", "actual minus plan, by unit, product or country: the starting point of a turnaround."),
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
def tree_fig(root, branches, label, rh=56, gap=7, hl=None):
    """Issue tree: root question → branches → course tool → numbers to compute."""
    n = len(branches)
    top = 30
    tot = n * rh + (n - 1) * gap
    s = Svg(640, top + tot + 8, label)
    s.text(230, 18, "Branch: what to find out", size=10.5, bold=True, color="muted")
    s.text(402, 18, "Course tool (section)", size=10.5, bold=True, color="blue")
    s.text(560, 18, "Numbers to compute", size=10.5, bold=True, color="orange")
    mid = top + tot / 2
    s.box(6, mid - 58, 112, 116, root, tone="solid_blue", size=11.5, bold=True)
    first, last = top + rh / 2, top + (n - 1) * (rh + gap) + rh / 2
    s.line(118, mid, 130, mid, color="muted", sw=1.3)
    s.line(130, first, 130, last, color="muted", sw=1.3)
    for i, (name, sub, tool, num) in enumerate(branches):
        y = top + i * (rh + gap)
        cy = y + rh / 2
        s.arrow(130, cy, 142, cy, color="muted", sw=1.3)
        s.box(144, y, 172, rh, sub, title=name, tone="orange" if hl == i else "grey", size=10, title_size=10.5)
        s.arrow(317, cy, 334, cy, color="blue", sw=1.3)
        s.box(336, y, 132, rh, tool, tone="blue", size=10)
        s.arrow(469, cy, 484, cy, color="orange", sw=1.3)
        s.box(486, y, 148, rh, num, tone="orange", size=10)
    return s.render()


def col_label(s, x, y, t, size=10, color="muted"):
    s.text(x, y, t, size=size, color=color)


# ------------------------------------------------------------------ 12.1 market entry
def fig_entry_tree():
    return tree_fig("Should X enter market Y, and how?", [
        ("Market", "size, growth, segments, regulation", "PESTEL (3.2), market sizing (3.6), life cycle (6.6)", "market € = units × price; growth % a year"),
        ("Competition", "who leads, how they will react, substitutes", "five forces (3.3), strategic groups (3.5)", "top-3 share; our price vs rivals %"),
        ("Our fit", "channels, product, partners, know-how", "VRIO (4.3), CAGE distance (9.4)", "capability gaps; distance per country"),
        ("Economics", "investment, margin, time to profit", "break-even (5.2), NPV and payback (5.4)", "break-even share = fixed / (unit margin × market units)"),
        ("Entry mode", "build, buy, partner or license", "entry modes (9.3), build, ally or buy (7.4)", "control vs commitment; price of buying vs time saved"),
        ("Risks", "country, barriers, rivals' reaction", "PESTEL, SWOT (4.1)", "payback if the share is half the plan"),
    ], "Market entry issue tree: market, competition, fit, economics, entry mode and risks, each with its course tool and the numbers to compute.",
        hl=3)


def fig_entry_numbers():
    s = Svg(640, 304, "Worked example: top-down sizing of a 360 million euro market; planned shares of 2, 5 and 8 percent against a break-even share "
                      "of 10 percent with an own subsidiary and 4.2 percent through a distributor.")
    s.text(150, 18, "1. Size the market (top-down)", size=11.5, bold=True)
    rows = [("30m households", 280, "grey"), ("× 40% in the target climate = 12m", 256, "grey"),
            ("× 3% buy a unit each year = 360k units", 232, "blue"), ("× €1,000 = **€360m a year**", 208, "solid_blue")]
    for i, (t, w, tone) in enumerate(rows):
        s.box(150 - w / 2, 28 + i * 42, w, 34, t, tone=tone, size=10.5)
    s.box(10, 204, 280, 92, "Break-even units = fixed costs / unit contribution. Own subsidiary: €5.4m / €150 = 36,000 = **10.0%** of "
                            "360k. Distributor: €1.5m / €100 = 15,000 = **4.2%**.", title="2. Break-even share", tone="white", size=10.5)
    s.text(486, 18, "3. Share we can win vs share we need", size=11.5, bold=True)
    base, k = 226, 15.0
    s.line(340, base, 520, base, color="muted")
    for i, v in enumerate([2, 5, 8]):
        x = 352 + i * 58
        h = v * k
        s.rect(x, base - h, 40, h, fill="blue", stroke="blue", rx=3, opacity=0.85)
        s.text(x + 20, base - h - 5, "%d%%" % v, size=10.5, bold=True)
        s.text(x + 20, base + 14, "year %d" % (i + 1), size=10, color="muted")
    y10, y42 = base - 10 * k, base - 4.17 * k
    s.line(340, y10, 520, y10, color="red", dash="5 3", sw=1.6)
    s.text(526, y10 - 2, "own subsidiary", size=10, color="red", anchor="start", bold=True)
    s.text(526, y10 + 11, "BE 10.0%", size=10, color="red", anchor="start")
    s.line(340, y42, 520, y42, color="green", dash="5 3", sw=1.6)
    s.text(526, y42 - 2, "distributor", size=10, color="green", anchor="start", bold=True)
    s.text(526, y42 + 11, "BE 4.2%", size=10, color="green", anchor="start")
    s.box(340, 248, 292, 48, "Own, year 3: (28,800 − 36,000) × €150 = **−€1.1m**. Distributor, year 2: 18,000 × €100 − €1.5m = **+€0.3m**.",
          tone="green", size=10)
    return s.render()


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


# ------------------------------------------------------------------ 12.2 M&A
def fig_ma_tree():
    return tree_fig("Should X buy Y, and at what price?", [
        ("Rationale", "why buy: growth, capabilities, market power", "Ansoff (7.1), build, ally or buy (7.4)", "time and cost to build it organically"),
        ("Standalone value", "the target's market and its own results", "five forces (3.3), BCG/GE (4.5), profit tree (5.1)", "EBITDA × sector multiple; margin trend"),
        ("Synergies", "cost: staff, IT, sites, scale; revenue: cross-selling, new markets", "value chain overlap (4.2), synergies (7.5)", "PV = annual synergy after tax / discount rate"),
        ("Price and funding", "fair price, premium, other uses of the cash", "NPV (5.4), premium and defences (7.5)", "max price = standalone + PV synergies − integration"),
        ("Integration risks", "culture, people, customers, rivals, antitrust", "7S (10.2), Lewin (10.4), five forces", "share of synergies needed to cover the premium"),
    ], "M&A issue tree: rationale, standalone value, synergies, price and funding, integration risks, each with its course tool and numbers.", hl=3)


def fig_ma_numbers():
    s = Svg(640, 300, "Worked example as a waterfall: standalone value 100, plus 40 of cost synergies and 20 of revenue synergies, minus 12 of "
                      "integration costs gives a maximum value of 148; the price paid is 130, so the buyer creates 18.")
    s.text(220, 18, "Value bridge, €m", size=11.5, bold=True)
    base, k = 250, 1.3

    def Y(v):
        return base - v * k
    cols = [("standalone", 0, 100, "grey", "100"), ("cost\nsynergies", 100, 140, "green", "+40"),
            ("revenue\nsynergies", 140, 160, "green", "+20"), ("integration\ncosts", 148, 160, "red", "−12"),
            ("max\nvalue", 0, 148, "blue", "148"), ("price\npaid", 0, 130, "orange", "130")]
    for i, (lab, lo, hi, tone, val) in enumerate(cols):
        x = 36 + i * 64
        c = {"grey": "#8a95a8", "green": "#1f7a4d", "red": "#b03a3a", "blue": "#2f5bd3", "orange": "#b8460f"}[tone]
        s.rect(x, Y(hi), 48, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 24, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 24, base + 14, lab, size=10, color="muted")
        if 0 < i < 5:
            s.line(x - 16, Y(lo if tone != "red" else hi), x, Y(lo if tone != "red" else hi), color="muted", dash="2 2")
    s.line(30, base, 412, base, color="muted")
    s.line(340, Y(148), 420, Y(148), color="blue", dash="3 3")
    s.arrow(414, Y(148), 414, Y(130), color="green", head="both", sw=1.5)
    s.text(420, Y(140) - 2, "€18m", size=10.5, color="green", anchor="start", bold=True)
    s.text(420, Y(140) + 11, "created", size=10, color="green", anchor="start")
    s.box(478, 30, 156, 262, "Cost synergies: €4m a year after tax / 10% = **€40m**\n\nRevenue synergies: €2m / 10% = **€20m**\n\n"
                             "Integration, one-off: **−€12m**\n\nMax price = 100 + 40 + 20 − 12 = **€148m**\n\nOffer €130m (30% premium): "
                             "**€18m** left for the buyer\n\nOnly half the revenue synergies: **€8m**", title="The calculation",
          tone="white", size=10, align="start", valign="top")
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


# ------------------------------------------------------------------ 12.3 profitability
def fig_profit_tree():
    return tree_fig("Profits are falling: why, and how to fix it?", [
        ("Us or the industry?", "do rivals suffer too?", "five forces (3.3), benchmarking (4.4), life cycle (6.6)", "our margin vs the industry's; share trend"),
        ("Revenue", "customers × frequency × spend per purchase", "profit tree (5.1), Ansoff penetration (7.1)", "change in each driver and its € effect"),
        ("Variable costs", "materials, packaging, delivery, commissions, energy", "value chain (4.2), cost drivers (6.2)", "unit cost; each cost as % of sales"),
        ("Fixed costs", "rent, staff, depreciation, overheads", "break-even (5.2), DOL (5.3)", "break-even volume; DOL = contribution / profit"),
        ("Positioning", "which levers fit how we compete", "generic strategies (6.1), Bowman (6.4)", "volume a price cut needs to break even"),
        ("Inorganic", "merge or buy for scale", "M&A synergies (7.5)", "cost synergies as % of the profit gap"),
    ], "Profitability issue tree: industry or company, revenue, variable costs, fixed costs, positioning and inorganic options.", hl=1)


def fig_profit_numbers():
    s = Svg(640, 300, "Worked example: profit tree with year 1 and year 2 values; visits per customer and spend per visit fall; profit bridge "
                      "from 3.0 to 1.0 million euros.")
    s.text(196, 16, "Profit tree, €m (year 1 → year 2)", size=11.5, bold=True)
    leaves = [("Customers", "100k → 100k", "grey"), ("Visits per customer", "10 → 9", "red"), ("Spend per visit", "€20 → €19", "red"),
              ("Variable cost per visit", "€11 → €11", "grey"), ("Fixed costs", "€6.0m → €6.2m", "orange")]
    ys = [28, 74, 120, 192, 238]
    for (t, v, tone), y in zip(leaves, ys):
        s.box(250, y, 140, 40, v, title=t, tone=tone, size=10, title_size=10)
    s.box(122, 70, 104, 50, "20.0 → 17.1", title="Revenue", tone="red", size=10.5)
    s.box(122, 211, 104, 50, "17.0 → 16.1", title="Costs", tone="grey", size=10.5)
    s.box(6, 138, 92, 54, "3.0 → 1.0", title="Profit", tone="solid_red", size=11)
    for (a, kids) in [((226, 95), [48, 94, 140]), ((226, 236), [212, 258]), ((98, 165), [95, 236])]:
        jx = a[0] + 12
        s.line(a[0], a[1], jx, a[1], color="muted")
        s.line(jx, min(kids), jx, max(kids), color="muted")
        for ky in kids:
            s.line(jx, ky, (250 if a[0] == 226 else 122), ky, color="muted")
    s.text(320, 290, "revenue = 100k × 9 × €19; variable = 900k visits × €11", size=10, color="muted")
    # bridge
    s.text(522, 16, "Profit bridge, €m", size=11.5, bold=True)
    base, k = 220, 46.0

    def Y(v):
        return base - v * k
    steps = [("year 1", 3.0, 0.0, "blue", "3.0"), ("visits", 3.0, 2.1, "red", "−0.9"), ("spend", 2.1, 1.2, "red", "−0.9"),
             ("fixed", 1.2, 1.0, "red", "−0.2"), ("year 2", 1.0, 0.0, "blue", "1.0")]
    for i, (lab, hi, lo, tone, val) in enumerate(steps):
        x = 418 + i * 44
        c = "#2f5bd3" if tone == "blue" else "#b03a3a"
        s.rect(x, Y(hi), 32, max((hi - lo) * k, 2), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 16, base + 14, lab, size=10, color="muted")
    s.line(410, base, 632, base, color="muted")
    s.box(410, 244, 222, 40, "1.8 of the 2.0 lost is commercial: fewer visits, lower spend", tone="orange", size=10)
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


# ------------------------------------------------------------------ 12.4 growth
def fig_growth_tree():
    return tree_fig("How do we grow from €A to €B?", [
        ("Growth gap", "target vs where momentum takes us", "SMART objectives (2.2)", "gap = target − base × (1 + g)ⁿ"),
        ("Where to grow", "same or new products, same or new markets", "Ansoff (7.1), market sizing (3.6)", "size and growth of each option"),
        ("Which businesses", "where to put the money", "BCG (4.5), McKinsey/GE (4.6)", "relative share; market growth"),
        ("How", "organic, alliance or acquisition; integrate or diversify", "modes (7.4), integration (7.2), entry modes (9.3)", "cost, time to revenue, control"),
        ("Can we do it?", "capabilities, parenting fit, funding", "VRIO (4.3), diversification and parenting (7.3)", "capex and NPV per initiative"),
        ("Risks and sequence", "what first, what if it fails", "SWOT (4.1)", "risk-weighted € = € × probability"),
    ], "Growth issue tree: growth gap, where to grow, which businesses, how, feasibility and risks, with tools and numbers.", hl=0)


def fig_growth_numbers():
    s = Svg(640, 330, "Worked example: growth gap waterfall from 200 million euros in 2026; momentum adds 32, penetration 20, new products 25 "
                      "and new markets 21 risk-weighted, reaching 298 against a 300 target.")
    s.text(290, 18, "Closing a growth gap, €m (2026 → 2031)", size=11.5, bold=True)
    base, k = 246, 1.2

    def Y(v):
        return base - (v - 150) * k
    cols = [("2026", 150, 200, "#8a95a8", "200"), ("momentum\n3% a year", 200, 232, "#c3ccd9", "+32"),
            ("penetration", 232, 252, "#2f5bd3", "+20"), ("product\ndevelopment", 252, 277, "#2f5bd3", "+25"),
            ("market dev.\n30 × 70%", 277, 298, "#b8460f", "+21"), ("2031 plan", 150, 298, "#1f7a4d", "298")]
    for i, (lab, lo, hi, c, val) in enumerate(cols):
        x = 40 + i * 84
        s.rect(x, Y(hi), 56, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.9)
        s.text(x + 28, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 28, base + 14, lab, size=10, color="muted")
        if 0 < i < 5:
            s.line(x - 28, Y(lo), x, Y(lo), color="muted", dash="2 2")
    s.line(30, base, 530, base, color="muted")
    s.text(30, base - 4, "≈", size=12, color="muted", anchor="end")
    s.line(30, Y(300), 590, Y(300), color="red", dash="5 3", sw=1.5)
    s.text(632, Y(300) - 4, "target €300m", size=10.5, color="red", anchor="end", bold=True)
    s.text(586, Y(232) + 4, "gap €68m", size=10.5, color="orange", anchor="middle", bold=True)
    s.arrow(586, Y(232) - 8, 586, Y(300) + 3, color="orange", sw=1.3)
    s.box(30, 284, 602, 40, "Gap = 300 − 200 × 1.03⁵ = 300 − 232 = **€68m**. Options: 20 + 25 + 30 × 70% = **€66m**: €2m short, so add a small "
                            "option or accept €298m. Axis starts at €150m.", tone="white", size=10.5)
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


# ------------------------------------------------------------------ 12.5 business models
def fig_bm_tree():
    return tree_fig("Model A or model B?", [
        ("Revenue logic", "who pays, how often, how much, for how long", "BMC (2.6), digital business models (8.1)", "revenue per customer per year"),
        ("Cost logic", "acquisition, platform, fixed vs variable", "unit economics (5.5), DOL (5.3)", "CAC; contribution per customer; fixed cost"),
        ("Lifetime value", "retention and repeat purchases", "unit economics (5.5)", "LTV = yearly contribution / churn; LTV/CAC; payback"),
        ("Scale and risk", "break-even size, rivals' model, platform risk", "five forces (3.3), platforms (8.2)", "break-even customers = fixed / contribution"),
        ("Strategic fit", "does it fit how we compete and what we do well?", "generic strategies (6.1), VRIO (4.3)", "capabilities to build, and their cost"),
    ], "Business model comparison tree: revenue logic, cost logic, lifetime value, scale and risk, strategic fit.", hl=2)


def fig_bm_numbers():
    s = Svg(640, 300, "Worked example: lifetime value and acquisition cost per customer for a one-off sale (180 and 60), a subscription (576 and "
                      "150) and the subscription with 40 percent churn (360 and 150).")
    s.text(186, 18, "Per customer: LTV vs CAC (€)", size=11.5, bold=True)
    s.legend(110, 40, [("solid_blue", "LTV"), ("solid_orange", "CAC")], size=10)
    base, k = 236, 0.28
    groups = [("A: one-off sale", 180, 60, "3.0×"), ("B: subscription", 576, 150, "3.8×"), ("B, churn 40%", 360, 150, "2.4×")]
    for i, (lab, ltv, cac, r) in enumerate(groups):
        x = 36 + i * 108
        for j, (v, c) in enumerate([(ltv, "#2f5bd3"), (cac, "#b8460f")]):
            s.rect(x + j * 42, base - v * k, 36, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
            s.text(x + j * 42 + 18, base - v * k - 5, "%d" % v, size=10.5, bold=True)
        s.text(x + 39, base + 14, lab, size=10, color="muted")
        s.pill(x + 39, base + 22, "LTV/CAC " + r, tone="green" if r != "2.4×" else "red", size=10, anchor="middle")
    s.line(28, base, 356, base, color="muted")
    s.box(372, 30, 262, 262, "**A**: €600 × 30% = €180, once; CAC €60 → LTV/CAC = 3.0; cash comes back at the sale.\n\n"
                             "**B**: €20 × 12 × 60% = €144 a year; churn 25% → LTV = 144 / 0.25 = €576; CAC €150 → 3.8; payback "
                             "150 / 12 = 12.5 months.\n\n**B break-even**: €3m platform / €144 = 20,833 subscribers.\n\n"
                             "**Stress**: churn 40% → LTV = 144 / 0.4 = €360 → 2.4.", title="The calculation", tone="white", size=10,
          align="start", valign="top")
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


# ------------------------------------------------------------------ 12.6 operations
def fig_ops_tree():
    return tree_fig("How do we cut cost or serve better?", [
        ("Demand and orders", "customers, order volume, peaks", "profit tree (5.1), sizing (3.6)", "units per period; peak vs average"),
        ("Supply", "suppliers: how many, where; price, quality, availability", "supplier power (3.3), make or buy (7.2)", "share of COGS per input; saving from renegotiating"),
        ("Production", "capacity, efficiency, packaging", "value chain (4.2), cost drivers (6.2)", "OEE = availability × performance × quality"),
        ("Distribution", "own or outsourced transport; storage; last mile", "transaction costs (7.2), value chain (4.2)", "cost per delivery; stock days; damage %"),
        ("Service level", "lead time, defects, claims", "BSC processes (10.7)", "lead time; claims per 100; fill rate"),
    ], "Supply chain and operations tree: demand, supply, production, distribution and service level, with tools and numbers.", hl=2)


def fig_ops_numbers():
    s = Svg(640, 270, "Worked example: OEE cascade from 8,000 planned hours to 6,800 running hours (availability 85 percent), 5,440 effective "
                      "hours (performance 80 percent) and 5,168 good hours (quality 95 percent): OEE 64.6 percent.")
    s.text(250, 18, "Where the planned hours go (OEE cascade)", size=11.5, bold=True)
    x0, W = 122, 260
    rows = [("Planned time", 8000, None, "100%"), ("Availability 85%", 6800, "−1,200 h stops, changeovers", "85%"),
            ("Performance 80%", 5440, "−1,360 h slow cycles", "68%"), ("Quality 95%", 5168, "−272 h scrap, rework", "64.6%")]
    prev = 8000
    for i, (lab, v, loss, pct) in enumerate(rows):
        y = 32 + i * 50
        w = W * v / 8000
        s.text(x0 - 8, y + 16, lab, size=10.5, anchor="end", bold=True)
        s.rect(x0, y, w, 30, fill="#2f5bd3" if i < 3 else "#1f7a4d", stroke="none", rx=3, opacity=0.88)
        s.text(x0 + 8, y + 19, "{:,} h · {}".format(v, pct), size=10.5, color="white", anchor="start", bold=True)
        if loss:
            lw = W * (prev - v) / 8000
            s.rect(x0 + w, y, lw, 30, fill="red_s", stroke="red", rx=2, dash="3 2")
            s.text(x0 + W + 8, y + 19, loss, size=10, color="red", anchor="start")
        prev = v
    s.box(122, 232, 510, 32, "OEE = 0.85 × 0.80 × 0.95 = **64.6%**. Performance to 90% → 72.7%: **+12.5%** good output, no new line.",
          tone="green", size=10.5)
    return s.render()


def mini_ops():
    s = Svg(200, 110, "Supply chain of four steps, supply, make, store, deliver, with OEE 65 percent under make.")
    steps = [("supply", "grey"), ("make", "blue"), ("store", "grey"), ("deliver", "grey")]
    for i, (t, tone) in enumerate(steps):
        x = 4 + i * 49
        s.box(x, 30, 42, 26, t, tone=tone, size=9, rx=5, pad=2, bold=i == 1)
        if i:
            s.arrow(x - 6, 43, x - 1, 43, color="fg", sw=1.1)
    s.text(74, 74, "OEE 65%", size=10, color="orange", bold=True)
    s.text(74, 88, "A × P × Q", size=9, color="muted")
    s.text(100, 16, "cost · time · quality per step", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 12.7 launch
def fig_launch_tree():
    return tree_fig("Should we launch X, and how?", [
        ("Problem and customer", "who has the pain; what they pay to solve it today", "value proposition, Lean Canvas (2.6)", "% of interviews with the problem; WTP"),
        ("Market size", "TAM, SAM, SOM", "market sizing (3.6)", "SOM in € by year 3"),
        ("Product and edge", "features, substitutes, why us", "blue ocean ERRC (6.5), generic strategies (6.1)", "price vs substitutes; € saved for the customer"),
        ("Unit economics", "CAC, LTV, break-even, cash", "unit economics (5.5), break-even (5.2)", "break-even customers; months of runway"),
        ("Go-to-market", "first segment, channel, partners", "BMC channels (2.6), entry modes (9.3)", "CAC per channel"),
        ("Validate", "MVP, metric, pivot rule", "Lean Startup (2.5)", "threshold to persevere, iterate or pivot"),
    ], "Launch issue tree: problem and customer, market size, product edge, unit economics, go-to-market and validation.", hl=5)


def fig_launch_numbers():
    s = Svg(640, 296, "Worked example: TAM of 720 million euros, SAM of 288 and a year-3 SOM of 5.8 with a break-even of 8,000 shops; "
                      "build-measure-learn loop with thresholds to persevere, iterate or pivot.")
    s.text(160, 18, "Size it: TAM → SAM → SOM", size=11.5, bold=True)
    s.rect(8, 28, 304, 232, fill="grey", stroke="line", rx=10)
    s.text(18, 46, "TAM: 1.2m small shops × €600 a year = €720m", size=10.5, anchor="start", bold=True)
    s.rect(24, 62, 272, 182, fill="blue_s", stroke="blue", rx=10)
    s.text(34, 80, "SAM: 40% with card terminal and online", size=10.5, anchor="start", bold=True, color="blue")
    s.text(34, 94, "= 480k shops = €288m", size=10.5, anchor="start", color="blue")
    s.rect(40, 110, 240, 120, fill="green_s", stroke="green", rx=10)
    s.text(52, 130, "SOM, year 3: 2% of SAM", size=10.5, anchor="start", bold=True, color="green")
    s.text(52, 145, "= 9,600 shops = €5.8m", size=10.5, anchor="start", color="green")
    s.text(52, 172, "Break-even: €2.4m fixed / €300", size=10.5, anchor="start", color="red", bold=True)
    s.text(52, 187, "contribution = 8,000 shops", size=10.5, anchor="start", color="red")
    s.text(52, 210, "SOM clears it by 1,600 shops (20%)", size=10.5, anchor="start", color="fg")
    s.text(160, 282, "Plan on the SOM, never on the TAM", size=10.5, color="muted", italic=True)
    s.text(478, 18, "Test it: build → measure → learn", size=11.5, bold=True)
    s.box(330, 32, 140, 62, "MVP for 200 pilot shops, 3 months", title="Build", tone="blue", size=10)
    s.box(492, 112, 140, 62, "free trial → paid conversion; monthly churn", title="Measure", tone="blue", size=10)
    s.box(330, 192, 140, 74, "≥8% persevere\n4–8% iterate\n<4% pivot", title="Learn", tone="orange", size=10)
    s.arrow(471, 63, 540, 110, color="fg", sw=1.5, curve=-14)
    s.arrow(540, 176, 472, 226, color="fg", sw=1.5, curve=-14)
    s.arrow(400, 190, 400, 96, color="fg", sw=1.5)
    s.text(406, 147, "next loop", size=10, color="muted", anchor="start")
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


# ------------------------------------------------------------------ 12.8 turnaround
def fig_turn_tree():
    return tree_fig("The plan is not delivering: why, and what now?", [
        ("Where is the gap?", "actual vs plan by unit, product, country", "reading exhibits (1.4), formulation × implementation (10.1)", "attainment %, margin by unit, share of the total"),
        ("Wrong strategy?", "does the strategy fit the market?", "five forces (3.3), internationalisation matrix (9.2)", "price gap vs rivals; demand evidence"),
        ("Wrong execution?", "structure, systems, people, style", "7S (10.2), structure (10.3), leadership (10.5)", "lead time, turnover, claims, decision delays"),
        ("Fix", "change the strategy, the organisation, the mode, or exit", "Lewin (10.4), entry modes (9.3), exit (7.6)", "a credible new target; cost of exit vs staying"),
        ("Control", "how the board will know it works", "control systems (10.6), BSC (10.7)", "5 to 8 KPIs with targets; a kill rule"),
    ], "Turnaround issue tree: where the gap is, wrong strategy, wrong execution, fix and control, with tools and numbers.", hl=2)


def fig_turn_numbers():
    s = Svg(640, 334, "Termoibérica as a turnaround: four stages, diagnose, cause, fix and control, with the case numbers; below, a decision for "
                      "each country: fix Mexico, fix Chile, renegotiate or exit Morocco.")
    stages = [
        ("1. Where is the gap?", "abroad €21m vs €42m plan (50%); Mexico 52%, Chile 68%, Morocco 28%; margin abroad −8.4%", "output: the gap, located"),
        ("2. Why? (7S)", "strategy never chosen; bonus on units; part-time leader; 57 installers abroad vs 1,400 at home", "output: root causes"),
        ("3. Fix", "transnational: one platform, local ranges; international division; Lewin plan; JV renegotiated", "output: decisions"),
        ("4. Control (BSC)", "leading KPIs (installers, lead time, claims) + margin; kill rule per country", "output: how we know"),
    ]
    for i, (t, d, o) in enumerate(stages):
        x = 6 + i * 158
        s.box(x, 10, 146, 140, d, title=t, tone="solid_blue" if i == 0 else "blue", size=10.5)
        s.text(x + 73, 168, o, size=10, color="blue", italic=True)
        if i:
            s.arrow(x - 11, 80, x - 1, 80, color="fg", sw=1.6)
    s.text(320, 196, "Decision per country: fix, change the mode, or exit", size=11.5, bold=True)
    ctry = [("Mexico: fix the product", "52% of plan, −8.5%: wrong product. Cooling range on the platform; study regional assembly; stay if margin ≥0 by 2028", "orange"),
            ("Chile: fix the service", "68% of plan, −3.2%: product fits, service fails. Spares in Santiago, installer academy; lead time ≤4 weeks", "green"),
            ("Morocco: renegotiate or exit", "28% of plan, −21%: partner conflict. Basic unit under the partner's brand with a royalty, or exit and export", "red")]
    for i, (t, d, tone) in enumerate(ctry):
        x = 6 + i * 212
        s.box(x, 206, 204, 122, d, title=t, tone=tone, size=10.5)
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


# ------------------------------------------------------------------ table helper
def qtable(rows):
    body = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ('<div class="tbl"><table><thead><tr><th>Typical exam question</th><th>What the answer must contain</th></tr></thead><tbody>%s'
            "</tbody></table></div>" % body)


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Market entry",
        lead="Should the company go into a new country or segment, and how? The deciding number is the share needed to break even.",
        mini=mini_entry(),
        gl="Market, competition, fit, economics, mode, risks; enter where the share you can win beats the break-even share.",
        steps=[dict(
            id="u12-market-entry",
            title="Template: should X enter market Y, and how?",
            kp="A market-entry case asks whether to enter and how. The tree has six branches: the market, the competition, our fit, the "
               "economics, the entry mode and the risks. The number that usually decides it is the <b>break-even share</b>: the share of the "
               "market needed to cover the fixed costs of being there, compared with the share the company can credibly win.",
            fig=fig_entry_tree(),
            cap="The market-entry tree: each branch with the course tool that answers it and the number to compute. The economics branch "
                "(highlighted) usually decides the case.",
            fig2=fig_entry_numbers(),
            cap2="Worked example: size the market top-down, compute the break-even share for each entry mode and compare it with the share "
                 "the plan can win.",
            how=[
                "Draw the tree before reading the exhibits in detail and attach one course tool to each branch: PESTEL and market sizing for "
                "the market; the five forces for the competition; VRIO and CAGE distance for the company's fit; break-even and NPV for the "
                "economics; the entry modes of Unit 9 (exporting, licensing, franchising, joint venture, acquisition, own subsidiary) for how; a "
                "short SWOT for the risks. Answer the branches the exhibits feed and skip the ones with no data.",
                "Worked example (second figure): 30m households, 40% in the target climate, 3% buy a unit each year: 360,000 units × €1,000 = "
                "€360m a year. An own subsidiary costs €5.4m a year and earns €150 per unit, so it breaks even at 5.4m / 150 = 36,000 units = "
                "10.0% share. The plan reaches 8% in year 3: still a loss of (28,800 − 36,000) × €150 = −€1.1m. Through a distributor the fixed "
                "cost falls to €1.5m and the unit margin to €100: break-even at 15,000 units = 4.2%, profitable from year 2 (18,000 × €100 − "
                "€1.5m = +€0.3m). The numbers choose the entry mode.",
                "Typical exam questions: “Is country Y attractive?” (PESTEL, five forces, size and growth), “Which entry mode?” (control, "
                "commitment of resources, speed and risk of each mode, see 9.3), “Was the entry well executed?” (Termoibérica: an acquisition "
                "in Mexico, an own subsidiary in Chile, a 50/50 joint venture in Morocco). A public reference: Walmart left Germany in 2006 after "
                "years of losses against strong local discounters, with a model that did not fit local habits; size alone does not win abroad.",
            ],
            trap="Do not answer “yes, the market is big”. A big market with strong local rivals and a high break-even share is a bad entry; a "
                 "small one where the company can win 20% may be a good one. Always compare the share you need with the share you can win.",
            more=qtable([
                ("Is market Y attractive?", "Size and growth with numbers, PESTEL factors as opportunities or threats, the five forces with a verdict"),
                ("Should the company enter?", "Break-even share vs credible share by year 3, payback, and the capability gaps (VRIO, CAGE)"),
                ("Which entry mode?", "Each mode on control, resources committed, speed and risk; the one the numbers and the capabilities support"),
                ("Was the entry mode right? (Termoibérica)", "Per country: what the mode gave (speed, control, local assets) and what went wrong; an alternative with a reason"),
            ]),
            sm=["Market (PESTEL, size) → competition (five forces) → fit (VRIO, CAGE) → economics (break-even share, NPV) → mode (9.3) → risks.",
                "Break-even share = fixed costs / (unit contribution × market units); compare with a credible share by year 3.",
                "Lower fixed costs (distributor, partner) lower the break-even share: the numbers pick the mode."],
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
            kp="An acquisition case asks whether to buy and at what price. The tree: the strategic rationale, the target's standalone value, "
               "the synergies, the price and funding, and the integration risks. The core equation: <b>maximum price = standalone value + present "
               "value of synergies − integration costs</b>; the premium paid must stay below the net synergies.",
            fig=fig_ma_tree(),
            cap="The M&amp;A tree with the course tool and the number for each branch; price and funding (highlighted) is where the numbers meet.",
            fig2=fig_ma_numbers(),
            cap2="Worked example: the value bridge from standalone value to maximum price, against the price paid.",
            how=[
                "Start with why: is buying better than building or allying (7.4)? Buying is fast and gives control, but it is expensive and hard "
                "to integrate. Then value the target alone: its market (five forces, growth), its position (share, BCG or GE) and its profits "
                "(profit tree, EBITDA × a sector multiple). Then list the synergies by type, as in your framework: cost (staff, IT, sites, "
                "purchasing scale), revenue (selling both ranges in both networks, new countries) and other (reputation, stability, "
                "diversification).",
                "Worked example (second figure): standalone value €100m. Cost synergies of €4m a year after tax at a 10% discount rate are worth "
                "4 / 0.10 = €40m; revenue synergies of €2m a year, €20m; integration costs €12m. Maximum price = 100 + 40 + 20 − 12 = €148m. "
                "An offer at a 30% premium (€130m) leaves €18m for the buyer's shareholders; if only half the revenue synergies arrive, €8m. "
                "Revenue synergies are the least certain, so weight them down.",
                "Typical exam questions: “Should X buy Y?”, “Which synergies?”, “What are the risks?”, “How would you integrate it?”. Integration "
                "is where most deals fail: use the 7S (two cultures, two sets of systems, who leads) and Lewin. Termoibérica bought Climas del "
                "Norte for €11m for speed and its network of developers, then gave it a product those developers did not want: a sound rationale, "
                "a poor integration. Disney's purchases of Pixar (2006), Marvel (2009) and Lucasfilm (2012) are the course's reference for buying "
                "capabilities and content instead of building them.",
            ],
            trap="If you pay a premium equal to all the synergies, all the value goes to the seller's shareholders. And do not count revenue "
                 "synergies at 100%: they depend on customers, rivals and a smooth integration.",
            more=qtable([
                ("Should the company buy Y?", "Rationale vs building or allying; standalone value; net synergies vs premium; verdict with a maximum price"),
                ("Which synergies are there?", "Cost, revenue and other, each with a € figure or at least an order of magnitude, and how likely it is"),
                ("What are the risks?", "Overpaying, funding, integration (culture, people, systems), customer and rival reaction, antitrust"),
                ("How would you integrate it?", "Who leads, what is merged and what is kept apart, 7S of the combined firm, Lewin plan with dates"),
            ]),
            sm=["Rationale (build, ally or buy) → standalone value → synergies (cost, revenue, other) → price → integration risks.",
                "Max price = standalone + PV synergies − integration; PV = annual synergy after tax / discount rate.",
                "Integration (7S, Lewin) decides whether the synergies arrive."],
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
            kp="A profitability case asks why profits fall and how to raise them. First check whether the whole industry suffers or only the "
               "company; then split profit into revenue (customers × frequency × spend) and costs (fixed and variable) until you find the driver "
               "that moved. Only then propose levers, and only those that fit the company's competitive strategy.",
            fig=fig_profit_tree(),
            cap="The profitability tree from your framework, with the course tool and the number for each branch. Revenue (highlighted) is "
                "where most exam cases hide the cause.",
            fig2=fig_profit_numbers(),
            cap2="Worked example: the profit tree with year 1 and year 2 values (left) and the profit bridge driver by driver (right).",
            how=[
                "Step one, us or the industry: compare the company's margin with its rivals' (benchmarking, five forces, life cycle). If everyone "
                "falls, the cause is external (new entrants, substitutes, a price war) and the answer is strategic; if only the company falls, "
                "the cause is internal. Step two, the profit tree (5.1): revenue = customers × purchases per customer × spend per purchase; costs "
                "= fixed + variable per unit × units. Compare each node over time or against a rival.",
                "Worked example (second figure): customers stay at 100,000, visits per customer fall from 10 to 9 and spend per visit from €20 "
                "to €19; variable cost stays at €11 per visit and fixed costs rise from €6.0m to €6.2m. Profit falls from €3.0m to €1.0m: −0.9 "
                "from fewer visits (100,000 visits × €9 of lost contribution), −0.9 from lower spend (900,000 visits × €1) and −0.2 from fixed "
                "costs. The problem is commercial; cutting costs would treat the wrong node.",
                "Levers must fit the strategy (6.1, 6.4): a differentiator raises frequency and spend (loyalty, bundles, cross-selling, premium "
                "versions) before it cuts price; a cost leader attacks unit costs (purchasing, scale, process). Check any price cut: a 10% cut "
                "takes the contribution per visit from €9 to €7, so visits must rise 9 / 7 − 1 = 29% just to stand still. Termoibérica's Mexican "
                "subsidiary is the warning: volume bought with 30% discounts ended in a −8.5% margin. Typical exam questions: “Why has the margin "
                "fallen?”, “Propose three measures”, “Is the price cut a good idea?”.",
            ],
            trap="Do not jump to “cut costs”. Find the driver that moved first, and watch the denominator: a falling margin % can come from "
                 "higher costs or from lower prices, and they need opposite cures.",
            more=qtable([
                ("Why have profits fallen?", "Industry vs company check; profit tree with numbers; a bridge from last year's profit to this year's"),
                ("Propose measures to raise profitability", "Two or three levers on the node that moved, each with its € effect and its fit with the strategy"),
                ("Is a price cut a good idea?", "Volume needed = old contribution / new contribution − 1; elasticity; rivals' reaction (five forces)"),
                ("Is the company too exposed to a fall in sales?", "DOL = contribution / profit; break-even volume and the safety margin"),
            ]),
            sm=["Us or the industry? (benchmark, five forces) → revenue tree → variable costs → fixed costs → levers that fit the strategy.",
                "Bridge the profit change driver by driver: volume, price or spend, variable cost, fixed cost.",
                "A 10% price cut with a 45% contribution margin needs +29% volume just to stand still."],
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
            kp="A growth case asks how to get from today's revenue to a target. Measure the <b>growth gap</b> between the target and where "
               "momentum leads, then fill it with options from the Ansoff matrix (penetration, product development, market development, "
               "diversification), each sized, risk-weighted and given a mode (organic, alliance or acquisition).",
            fig=fig_growth_tree(),
            cap="The growth tree with the course tool and the number for each branch; the growth gap (highlighted) frames everything else.",
            fig2=fig_growth_numbers(),
            cap2="Worked example: momentum and three Ansoff options fill a €68m gap to a €300m target.",
            how=[
                "Gap first: with revenue of €200m, momentum of 3% a year and a target of €300m in five years, momentum gives 200 × 1.03⁵ = €232m "
                "and the gap is €68m. Then list options on the Ansoff matrix (7.1), from least to most risky: penetration (more of the same to "
                "the same customers), product development, market development (new countries or segments, Unit 9) and diversification (7.3). "
                "Size each one with market sizing (3.6) and a credible share.",
                "Weight each option by its probability and add them until the gap closes (second figure): penetration €20m, new products €25m, "
                "new markets €30m × 70% = €21m, so €66m against a €68m gap. Then choose the mode (7.4): organic when the company has the "
                "capabilities and time, an alliance when it needs a partner's assets and wants to share risk, an acquisition when speed matters "
                "and a target exists. Check the fit with the portfolio (BCG, GE), the capabilities (VRIO) and the funding (NPV per initiative).",
                "Typical exam questions: “Which growth options does the company have?” (Ansoff with case examples), “Organic or acquisition?”, "
                "“Which businesses should get the investment?” (portfolio). Public references: Amazon started by selling books online in 1995, "
                "then added categories (product development), countries (market development) and cloud services with AWS (diversification); "
                "Inditex grew mainly by market development, taking the same Zara formula from country to country.",
            ],
            trap="Do not recite the four Ansoff boxes as theory: each option needs a size in euros, a probability, a mode and a reason why the "
                 "company can win it. Diversification is the riskiest box: justify the link with current capabilities.",
            more=qtable([
                ("Which growth options does the company have?", "Ansoff with one case example per box, each sized in € and ranked by risk"),
                ("Organic, alliance or acquisition?", "Control, speed, cost and risk of each mode for the chosen option; the capabilities the company lacks"),
                ("Which businesses should be funded?", "BCG or GE position of each unit, with numbers; invest, hold, harvest or divest"),
                ("Is the growth target realistic?", "Gap vs momentum; risk-weighted options; what has to be true for each"),
            ]),
            sm=["Gap = target − base × (1 + g)ⁿ; fill it with Ansoff options, each sized and risk-weighted.",
                "Then the mode: organic, alliance or acquisition (control, speed, cost, risk).",
                "Check fit: portfolio (BCG, GE), capabilities (VRIO), funding (NPV)."],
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
            kp="A business-model case compares two ways of making money (a product sale or a subscription, own stock or a marketplace, own "
               "stores or franchises). Compare them on revenue logic, cost logic, lifetime value against acquisition cost, scalability and "
               "risk, and fit with the strategy. The key ratios: <b>LTV/CAC</b>, payback in months and break-even customers.",
            fig=fig_bm_tree(),
            cap="The business-model tree with the course tool and the number for each branch; lifetime value (highlighted) usually settles it.",
            fig2=fig_bm_numbers(),
            cap2="Worked example: a one-off sale against a subscription, per customer, with a churn stress test.",
            how=[
                "Describe each model on the Business Model Canvas (2.6) or, if it is digital, with the MIT CISR models (8.1): who pays, for what, "
                "how often and through which channel. Then put numbers on one customer of each model: revenue a year, contribution margin, "
                "acquisition cost (CAC) and how long the customer stays (churn).",
                "Worked example (second figure): model A sells a €600 device with a 30% margin: €180 per customer, once, for a CAC of €60 "
                "(LTV/CAC = 3.0, cash at the sale). Model B charges €20 a month at a 60% margin: €144 a year; with 25% annual churn a customer "
                "stays four years, so LTV = 144 / 0.25 = €576 for a CAC of €150 (3.8), but the CAC comes back only after 150 / 12 = 12.5 months. "
                "With a €3m platform, B breaks even at 3m / 144 = 20,833 subscribers; if churn rises to 40%, LTV falls to €360 and the ratio to "
                "2.4. B creates more value per customer but needs cash and is very sensitive to churn.",
                "Typical exam questions: “Compare the two models”, “Which should the company adopt?”, “What are the risks of moving to B?”. Add "
                "the competitive view: which model rivals use and how they will react (five forces, platforms 8.2). Public references: Netflix "
                "moved from DVDs by mail to streaming subscriptions, and Adobe moved its Creative Suite from licences to the Creative Cloud "
                "subscription in 2013.",
            ],
            trap="Do not compare revenue per sale: a subscription looks small per month and big over a lifetime. Compare the value of a "
                 "customer (LTV) with what it costs to win one (CAC), and the cash needed while the base builds up.",
            more=qtable([
                ("Compare the two business models", "Canvas or DBM description of each; per-customer economics; LTV/CAC and payback side by side"),
                ("Which model should the company adopt?", "The one with the better LTV/CAC that the company can fund and execute; the key assumption and its stress test"),
                ("What are the risks of the new model?", "Churn, cash needs, cannibalisation of the old model, rivals' reaction, platform dependence"),
            ]),
            sm=["Per customer: revenue a year, contribution, CAC, churn → LTV = yearly contribution / churn.",
                "Compare LTV/CAC (about 3 or more is healthy), payback in months and break-even customers = fixed / contribution.",
                "Stress the key assumption (churn) and add how rivals will react."],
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
            kp="An operations case asks how to cut costs or improve service along the supply chain: demand, supply, production and "
               "distribution. In production the key number is <b>OEE</b> (overall equipment effectiveness) = availability × performance × "
               "quality: the share of planned time that produces good units.",
            fig=fig_ops_tree(),
            cap="The supply-chain tree from your framework with the course tool and the number for each branch; production (highlighted) "
                "holds the OEE.",
            fig2=fig_ops_numbers(),
            cap2="Worked example: how 8,000 planned hours shrink to 5,168 good hours, and what a better performance rate is worth.",
            how=[
                "Follow the flow, as in the value chain (4.2): orders (how many, how variable), supply (how many suppliers and where; price, "
                "quality, availability; supplier power from the five forces), production (capacity, efficiency, packaging) and distribution "
                "(own or outsourced transport, storage cost, damage, last mile). For each stage ask cost per unit, time and quality. Make-or-buy "
                "decisions use transaction costs (7.2).",
                "Worked example (second figure): a line planned for 8,000 hours runs 6,800 (availability 85%), at 80% of its rated speed "
                "(performance) and with 5% scrap (quality 95%): OEE = 0.85 × 0.80 × 0.95 = 64.6%. Raising performance to 90% gives 72.7%, "
                "12.5% more good output with no new line. World-class OEE is often quoted at around 85%: the gap shows how much capacity is "
                "hidden in the plant before any investment.",
                "Typical exam questions: “How can the company cut operating costs?”, “Should it outsource logistics?”, “Why are deliveries "
                "late?”. Tie the answer to the competitive strategy: a cost leader pushes OEE and purchasing scale; a differentiator pays for "
                "speed and reliability. Termoibérica's Chilean problem is a distribution one: 10 to 14 weeks from Paterna and no spare parts in "
                "the country. Inditex is the public reference for speed: much of its production is sourced close to Spain and stores receive "
                "new goods twice a week.",
            ],
            trap="Do not turn idle capacity straight into revenue: a plant at 65% OEE can make more, but selling it may need lower prices. And "
                 "do not cut stock blindly: in a service business the spare parts in the country are what keeps customers (Termoibérica, Chile).",
            more=qtable([
                ("How can operating costs be cut?", "Cost per stage of the chain; OEE before capex; purchasing (supplier power, renegotiation); each lever in €"),
                ("Make or buy (outsource logistics)?", "Transaction costs: asset specificity, uncertainty, frequency; cost per delivery in-house vs outsourced; control lost"),
                ("Why is service poor?", "Lead time and claims by stage; where the delay is; stock and spares policy; BSC process indicators"),
            ]),
            sm=["Orders → supply → production → distribution; per stage: cost per unit, time, quality.",
                "OEE = availability × performance × quality; 0.85 × 0.80 × 0.95 = 64.6%.",
                "Make or buy with transaction costs; supplier power with the five forces."],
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
            kp="A launch case asks whether a new product or start-up makes sense and how to test it cheaply. The tree: the problem and customer, "
               "the market size (TAM, SAM, SOM), the product's edge, the unit economics, the go-to-market and the validation plan. The Lean "
               "Startup answer is to test the riskiest assumption with an <b>MVP</b> and a threshold that says persevere or pivot.",
            fig=fig_launch_tree(),
            cap="The launch tree with the course tool and the number for each branch; validation (highlighted) is what the course's Lean "
                "Startup module adds.",
            fig2=fig_launch_numbers(),
            cap2="Worked example: size the opportunity in three layers against break-even (left) and test it with an MVP and fixed thresholds (right).",
            how=[
                "Begin with the customer's problem and the value proposition (Lean Canvas, 2.6): who has the pain, how they solve it today, what "
                "they would pay. Size the market in three layers: TAM (everyone who could buy), SAM (those the model and channel can reach) and "
                "SOM (the share the company can win in three years). Position the product against the substitutes with the strategy canvas and "
                "ERRC (6.5).",
                "Worked example (second figure): 1.2m small shops × €600 a year = €720m TAM; 40% have a card terminal and sell online: SAM "
                "€288m; 2% of the SAM by year 3 = 9,600 shops = €5.8m SOM. With €2.4m of fixed costs and €300 of contribution per shop a year, "
                "break-even is 8,000 shops: the SOM clears it by 20%. The MVP: 200 pilot shops for three months; persevere if at least 8% of free "
                "trials convert to paid, iterate between 4% and 8%, pivot below 4%.",
                "Typical exam questions: “Is the business model viable?”, “How would you validate it before investing?” (build, measure, learn; "
                "MVP; 2.5), “Which type of innovation is it?”. A classic public MVP: Zappos tested online demand for shoes by posting photos of "
                "shoes from local stores and buying a pair only when an order came in. El Bulli, the course case for module 1, is the opposite "
                "lesson: world-class innovation that the restaurant alone did not pay for.",
            ],
            trap="TAM is not your market. Base the plan on the SOM, show why that share is credible (channel, CAC) and state the MVP result that "
                 "would make you stop: a test without a kill threshold is not a test.",
            more=qtable([
                ("Is the business viable?", "Problem and WTP evidence; SOM vs break-even customers; LTV/CAC; months of cash"),
                ("How would you validate it?", "The riskiest assumption, the MVP that tests it, the metric and the persevere, iterate or pivot thresholds"),
                ("How should it reach customers?", "First segment, channel and CAC per channel; partners (BMC key partners)"),
            ]),
            sm=["Problem → TAM/SAM/SOM → edge vs substitutes → unit economics → channel → MVP with a threshold.",
                "Break-even customers = fixed costs / contribution per customer; compare with the SOM.",
                "Persevere, iterate or pivot on a number fixed before the test."],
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
            kp="The Termoibérica case type: a plan approved years ago is not delivering. The template runs in four steps: <b>diagnose</b> the "
               "gap (actual vs plan by unit), find the <b>cause</b> (wrong strategy, wrong execution or both, with the 7S), <b>fix</b> it (a "
               "strategy decision and an implementation plan) and <b>control</b> it (a scorecard with targets and a kill rule per unit).",
            fig=fig_turn_tree(),
            cap="The turnaround tree with the course tool and the number for each branch; execution (highlighted) is where the Termoibérica "
                "case puts most of its points.",
            fig2=fig_turn_numbers(),
            cap2="Termoibérica run through the template: four stages with the case numbers, and a decision for each country.",
            how=[
                "Diagnose with three calculations (1.4): attainment = actual / plan by unit (Mexico 12.4 / 24 = 52%, Chile 68%, Morocco 28%, "
                "Iberia 101%), margin by unit (−8.5%, −3.2%, −21%; −8.4% for the three together) and share of the total (abroad 21 / 213 = 9.9% "
                "against 18% planned). Add the non-financial signals: lead time, claims, staff turnover, certified installers. Then place the "
                "case in the formulation × implementation matrix (10.1).",
                "Cause: test the strategy against the market and the execution against the 7S. Termoibérica's de facto <b>international</b> "
                "strategy (replicate Spain from Paterna, no adaptation) met high pressure for cost and local adaptation in Mexico and Morocco and "
                "medium pressure in Chile (9.2); execution failed in structure, systems and skills (10.2). Fix: an explicit <b>transnational</b> "
                "strategy (common platform, brand, quality and installer programme; range, assembly and service adapted per country), an "
                "international division with a full-time head, a Lewin plan, and a decision per country: fix, change the mode or exit.",
                "Control: a Balanced Scorecard with leading indicators (installers, lead time, claims) and financial ones (margin, discount), a "
                "new target the leading indicators can support (for example €28m abroad in 2027 and €35m in 2028, see 10.7) and a kill rule per "
                "country. Typical exam questions: “Why is the plan failing?”, “Apply the 7S”, “Design a BSC”, “What should the CEO propose to "
                "the board?”. The last one is the integrating question: one page with the strategy, three immediate decisions, the new target "
                "and five KPIs.",
            ],
            trap="Do not jump to “close the losing countries” or “change the people”. Separate strategy from execution first: a unit that fits "
                 "the strategy but is badly run (Chile) deserves a fix, while one whose set-up does not work (the Moroccan JV as designed) may "
                 "need a new mode or an exit.",
            more=qtable([
                ("Why is the plan failing?", "Actual vs plan by unit; matrix quadrant with evidence on both axes; the two or three root causes"),
                ("Apply the 7S", "One line per S with case evidence and what it should be; the weakest link with a reason"),
                ("Design a control system / BSC", "Four perspectives, objectives with indicators and targets, cause-and-effect map, the incentive it corrects"),
                ("Integrating question: the CEO's proposal", "Strategy in one sentence; three decisions with dates; a new target with its arithmetic; five KPIs"),
            ]),
            sm=["Diagnose (actual / plan, margin, share, signals) → cause (strategy vs execution; 7S) → fix (strategy + Lewin + per-unit decision) → control (BSC, kill rule).",
                "Termoibérica: 52% / 68% / 28% of plan; −8.4% margin abroad; an international strategy where a transnational one was needed.",
                "End with a credible new target tied to leading indicators."],
            rule="Diagnose, find the cause, fix, then measure: in that order.",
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
]
