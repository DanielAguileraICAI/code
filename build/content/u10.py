"""Unit 10: making it happen, implementation and control (M10, Mapfre in Latin America).
Running example: the Termoibérica class case (international plan 2022-2027)."""
from svg import Svg, TONES

N = 10
TITLE = "Making it happen: implementation and control"
SHORT = "Implementation and control"

INTRO = [
    "A strategy is worth what its execution delivers. This unit covers <b>implementation</b> (implantación estratégica), module 10 of the "
    "course: how to tell a bad strategy from a badly executed one, how to align the organisation (the McKinsey 7S), how structure, change "
    "management and leadership make a strategy real, and how planning and control systems and the Balanced Scorecard show whether it works.",
    "It is the heaviest unit in the exam. In the Termoibérica class case the 7S (2 points), the Balanced Scorecard (1.5), leadership and "
    "governance (1) and control systems (0.5) add up to 5 of the 10 points, plus part of the integrating question. Termoibérica is the "
    "running example in every step: the 2022 plan to earn 30% of revenue outside Iberia by 2027 reached 10% in 2026, with three "
    "loss-making subsidiaries, a bonus on units sold that pushed 30% discounts in Mexico and a board that could not tell whether the "
    "project was on track.",
    "The course case for the module is <b>Mapfre in Latin America</b>: a Spanish insurer that had to adapt its strategy, organisation "
    "and controls to very different countries. The questions are the same as at Termoibérica: what head office decides and what each "
    "country decides, how each unit is measured, and which indicators tell the board that the strategy is working.",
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


# ------------------------------------------------------------------ 10.1 matrix
def fig_matrix():
    s = Svg(640, 348, "Left: two by two matrix of strategy as formulated (appropriate or not) against strategy as implemented (excellent or poor): "
                      "success, rescue or ruin, trouble, failure. Termoibérica sits in failure; the founder reads it as trouble. "
                      "Right: strategic fit between environment and strategy, organisational fit between strategy and organisation.")
    s.text(245, 18, "Formulation × implementation", size=11.5, bold=True)
    x, y, w, h = 100, 32, 290, 236
    cells = [["growth, value or profit objectives are met", "execution buys time to fix it, or speeds up the fall"],
             ["a good strategy looks bad; risk of dropping it", "hard to diagnose: each problem hides the other"]]
    titles = [["Success (éxito)", "Rescue or ruin"], ["Trouble (problema)", "Failure (fracaso)"]]
    tones = [["green", "orange"], ["orange", "red"]]
    s.matrix(x, y, w, h, 2, 2, cells, titles=titles, tones=tones, size=10.5,
             xticks=["Appropriate", "Inappropriate"], yticks=["Excellent", "Poor"],
             xlabel="Strategy as formulated", ylabel="Strategy as implemented")
    # Termoibérica dots in the bottom row
    # the arrow stays in the Trouble cell and stops 1 px short of the dot just across the border
    s.circle(214, 252, 6, fill="white", stroke="orange", sw=1.8)
    s.text(204, 256, "founder's view", size=10, color="orange", anchor="end")
    s.arrow(221, 252, 248, 252, color="orange", dash="3 3", sw=1.3)
    s.circle(255, 252, 6, fill="orange", stroke="orange")
    s.text(265, 256, "Termoibérica 2026", size=10, color="orange", anchor="start", bold=True)
    # right panel: the two fits
    s.text(523, 18, "Two fits (ajuste)", size=11.5, bold=True)
    s.box(425, 30, 196, 44, "market, rivals, regulation", title="External context", tone="grey", size=10.5)
    s.box(462, 120, 122, 40, "Strategy and objectives", tone="solid_blue", size=11, bold=True)
    s.box(425, 206, 196, 48, "structure, systems, people, culture", title="Organisation", tone="grey", size=10.5)
    s.arrow(523, 76, 523, 118, color="blue", head="both", sw=1.5, label="strategic fit\n(ajuste estratégico)",
            loff=(-10, -2), lanchor="end", lsize=10)
    s.arrow(523, 162, 523, 204, color="green", head="both", sw=1.5, label="organisational fit\n(ajuste organizativo)",
            loff=(-10, -2), lanchor="end", lsize=10)
    s.box(415, 270, 217, 72, "strategic fit broken in Mexico (a heating unit for a cooling market); organisational fit broken in "
                             "all three (Spanish systems, part-time leader)", title="Termoibérica", tone="orange", size=10)
    return s.render()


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


# ------------------------------------------------------------------ 10.2 7S
def fig_7s():
    s = Svg(640, 386, "McKinsey 7S as a hexagon around shared values, each S with Termoibérica's misalignment in a callout; systems is the weakest link.")
    cx, cy = 320, 196
    dx, dy = 112, 104
    pos = {
        "Structure": (cx - 56, cy - dy), "Strategy": (cx + 56, cy - dy), "Systems": (cx + dx, cy),
        "Style": (cx + 56, cy + dy), "Staff": (cx - 56, cy + dy), "Skills": (cx - dx, cy),
    }
    order = ["Structure", "Strategy", "Systems", "Style", "Staff", "Skills"]
    for i, k in enumerate(order):
        a, b = pos[k], pos[order[(i + 1) % 6]]
        s.line(a[0], a[1], b[0], b[1], color="line", sw=1.4)
        s.line(a[0], a[1], cx, cy, color="line", sw=1.4)
    s.line(pos["Strategy"][0], pos["Strategy"][1], pos["Staff"][0], pos["Staff"][1], color="light", sw=1)
    s.line(pos["Structure"][0], pos["Structure"][1], pos["Style"][0], pos["Style"][1], color="light", sw=1)
    s.line(pos["Skills"][0], pos["Skills"][1], pos["Systems"][0], pos["Systems"][1], color="light", sw=1)
    hard = {"Structure", "Strategy", "Systems"}
    for k, (px, py) in pos.items():
        tone = "solid_red" if k == "Systems" else ("blue" if k in hard else "purple")
        s.circle(px, py, 33, tone=tone, text=k, size=10.5, bold=True, sw=1.6)
    s.circle(cx, cy, 40, tone="purple", text="Shared values", size=10.5, bold=True, sw=1.6)
    # callouts
    R, L, W = 480, 6, 154
    calls = [
        ("Strategy", (R, 12, W, 96), "never chose what to standardise and what to adapt: an international strategy (“copy Spain”) by default", (pos["Strategy"][0] + 33, pos["Strategy"][1] - 8), (R, 60)),
        ("Systems: weakest link", (R, 140, W, 112), "Spanish ERP and sales report copied; 80% of bonus on units sold → 30% discounts in Mexico; "
                                                   "board sees only sales and margin", (pos["Systems"][0] + 33, cy), (R, cy)),
        ("Style", (R, 268, W, 76), "centralised engineering culture: 7 months to answer “no” to a cooling-only unit", (pos["Style"][0] + 33, pos["Style"][1] + 4), (R, 304)),
        ("Structure", (L, 26, W, 70), "run part time by the Iberian sales director; no subsidiary voice in Paterna", (pos["Structure"][0] - 33, pos["Structure"][1] - 8), (L + W, 60)),
        ("Skills", (L, 140, W, 112), "35 + 22 + 0 certified installers abroad vs 1,400 at home; nobody in Paterna knows NOM or Chilean rules",
         (pos["Skills"][0] - 33, cy), (L + W, cy)),
        ("Staff", (L, 268, W, 76), "three country heads with nothing in common; none has worked in the factory", (pos["Staff"][0] - 33, pos["Staff"][1] + 4), (L + W, 304)),
    ]
    for t, (bx, by, bw, bh), txt, a, b in calls:
        s.line(a[0], a[1], b[0], b[1], color="red", dash="3 3", sw=1.2)
        s.box(bx, by, bw, bh, txt, title=t, tone="red", size=10, sw=2.2 if t.startswith("Systems") else 1.2)
    s.line(cx, cy - 40, cx, 52, color="red", dash="3 3", sw=1.2)
    s.box(232, 6, 176, 46, "“perfect product” turns into rigidity", title="Shared values", tone="red", size=10)
    s.legend(196, 378, [("blue", "hard S"), ("purple", "soft S"), ("solid_red", "weakest link")], size=10)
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


# ------------------------------------------------------------------ 10.3 structure
def fig_structure():
    s = Svg(640, 352, "Structure follows strategy: a simple firm grows into a functional one; vertical integration, related diversification, "
                      "unrelated diversification and international expansion each lead to their own structure. Termoibérica is still functional.")
    s.text(296, 18, "Strategy (estrategia)", size=11, bold=True, color="orange")
    s.text(459, 18, "Structure that follows", size=11, bold=True, color="blue")
    s.text(587, 18, "Example", size=11, bold=True, color="muted")
    s.box(6, 150, 56, 46, "Simple", tone="grey", size=11, bold=True)
    s.box(106, 150, 90, 46, "Functional", tone="blue", size=11, bold=True)
    s.arrow(63, 173, 104, 173, color="fg", sw=1.4, label="grows", lsize=10, loff=(0, -7))
    rows = [
        ("Vertical integration", "Centralised functional", "one firm, functions run from HQ", "oil, steel: one value chain"),
        ("Related diversification", "Multidivisional (M-form)", "divisions by product or market", "DuPont and GM, 1920s (Chandler)"),
        ("Unrelated diversification", "Holding", "independent companies, financial control", "conglomerates"),
        ("International expansion", "International division", "then global product, by country or matrix", "Termoibérica now: functional + a part-time project"),
    ]
    for i, (st, tit, txt, ex) in enumerate(rows):
        y = 34 + i * 68
        s.arrow(197, 173, 224, y + 29, color="orange", sw=1.3)
        s.box(226, y, 140, 58, st, tone="orange", size=11, bold=True)
        s.arrow(367, y + 29, 390, y + 29, color="blue", sw=1.4)
        s.box(392, y, 136, 58, txt, title=tit, tone="blue", size=10, title_size=10.5)
        s.box(536, y, 98, 58, ex, tone="orange" if i == 3 else "grey", size=10)
    s.box(6, 232, 190, 96, "studied on growth strategies; the change of structure is slow and uneven; a new structure alone does not lift results",
          title="Limits of the rule", tone="white", size=10)
    s.box(226, 310, 408, 38, "**Termoibérica 2027**: international division, full-time director reporting to the CEO; later a light "
                             "matrix (platform × country)", tone="green", size=10.5)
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


# ------------------------------------------------------------------ 10.4 change
def fig_change():
    s = Svg(640, 342, "Lewin's three phases with Termoibérica's actions; individual, group and organisational resistance pushing back; "
                      "five tactics that reduce resistance.")
    s.text(320, 16, "Trigger: results fall and stakeholders complain → change agent: top management (formal and informal changes)",
           size=10.5, color="muted", italic=True)
    phases = [
        ("1. Unfreeze (descongelación)", "make the need felt: €21m vs €42m planned, Chile director resigned, JV exit threat"),
        ("2. Change (cambio)", "international division, cooling range for Mexico, spares stock in Santiago, new KPIs (2027)"),
        ("3. Refreeze (recongelación)", "lock it in: bonus on margin and service, quarterly BSC, rotation through Paterna (2028)"),
    ]
    xs = [14, 226, 438]
    for i, (t, d) in enumerate(phases):
        s.box(xs[i], 28, 188, 84, d, title=t, tone="blue", size=10.5)
        if i:
            s.arrow(xs[i] - 23, 70, xs[i] - 2, 70, color="blue", sw=1.8)
    res = [
        ("Individual resistance", "habits, fear, lost rights: “40 engineers, no time to redesign for 127 V”"),
        ("Group resistance", "Paterna's committees lose their power over product and price"),
        ("Organisational resistance", "routines and culture: “better not to sell than sell non-100%”"),
    ]
    for i, (t, d) in enumerate(res):
        s.box(xs[i], 156, 188, 66, d, title=t, tone="red", size=10)
        s.arrow(xs[i] + 94, 155, xs[i] + 94, 115, color="red", sw=1.6, label="pushes back" if i == 0 else None,
                lsize=10, loff=(6, 4), lanchor="start")
    tactics = ["Information and communication", "Participation and commitment", "Negotiation and incentives",
               "Rapid diffusion of the change", "Support of key people"]
    for k, t in enumerate(tactics):
        x = 14 + k * 123
        s.box(x, 262, 116, 44, t, tone="green", size=10)
        s.line(x + 58, 262, x + 58, 248, color="green", sw=1.4)
    s.line(72, 248, 564, 248, color="green", sw=1.4)
    for i in range(3):
        s.arrow(xs[i] + 94, 248, xs[i] + 94, 225, color="green", sw=1.6)
    s.text(14, 330, "Tactics (tácticas): one per resister. Engineering: a ring-fenced adaptation team paid from the international budget "
                    "(negotiation).", size=10, color="green", anchor="start")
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


# ------------------------------------------------------------------ 10.5 leadership
def fig_leadership():
    s = Svg(640, 338, "Termoibérica international governance: as run in 2024 to 2026 on the left, proposal for 2027 on the right with a "
                      "full-time international director, split decision rights and a quarterly scorecard for the board.")
    s.line(320, 8, 320, 330, color="line", dash="4 4")
    # left: actual
    s.text(160, 18, "2024–2026: how it was run", size=11.5, bold=True, color="red")
    s.box(70, 28, 180, 36, "Board: Soler family + 2 independents", tone="grey", size=10)
    s.line(160, 64, 160, 76, color="muted")
    s.box(110, 76, 100, 26, "CEO", tone="grey", size=10.5, bold=True)
    s.line(160, 102, 160, 114, color="muted")
    s.box(50, 114, 220, 44, "runs international part time: “10% of the business, 50% of my time”", title="Iberian sales director",
          tone="orange", size=10)
    s.line(160, 158, 160, 172, color="muted")
    s.line(57, 172, 263, 172, color="muted")
    cl = [("Mexico", "ex-owner"), ("Chile", "expatriate"), ("Morocco", "partner's nominee")]
    for k, (c, p) in enumerate(cl):
        x = 10 + k * 103
        s.line(x + 47, 172, x + 47, 184, color="muted")
        s.box(x, 184, 94, 48, p, title=c, tone="grey", size=10)
    s.box(10, 248, 300, 42, "Paterna committees decide product, price and quality; subsidiaries have no voice", tone="red", size=10)
    s.arrow(160, 247, 160, 235, color="red", sw=1.4)
    s.text(160, 308, "Board sees a two-page report: sales and margin only", size=10, color="red")
    s.text(160, 324, "Nobody knows how many installers are certified abroad", size=10, color="red")
    # right: proposal
    s.text(480, 18, "2027: proposed governance", size=11.5, bold=True, color="green")
    s.box(380, 28, 200, 36, "Board: quarterly BSC, kill rule per country", tone="green", size=10)
    s.line(480, 64, 480, 76, color="muted")
    s.box(430, 76, 100, 26, "CEO", tone="grey", size=10.5, bold=True)
    s.line(480, 102, 480, 114, color="muted")
    s.box(370, 114, 220, 44, "reports to the CEO; seat on the product committee", title="International director, full time",
          tone="solid_green", size=10)
    s.line(480, 158, 480, 172, color="muted")
    s.line(377, 172, 583, 172, color="muted")
    cr = [("Mexico", "profit centre"), ("Chile", "profit centre"), ("Morocco", "JV board")]
    for k, (c, p) in enumerate(cr):
        x = 330 + k * 103
        s.line(x + 47, 172, x + 47, 184, color="muted")
        s.box(x, 184, 94, 48, p, title=c, tone="green", size=10)
    s.box(330, 244, 146, 86, "platform, brand, quality floor, installer programme", title="Head office decides", tone="blue", size=10)
    s.box(484, 244, 146, 86, "range on the platform, price, channel, local hiring", title="Each country decides", tone="green", size=10)
    return s.render()


def fig_styles():
    s = Svg(640, 312, "Left: leadership style by strategic direction: growth needs an entrepreneur, harvest a professional, stability a caretaker, "
                      "survival a visionary. Right: organisational and personal sources of power.")
    s.text(200, 18, "Style follows the strategic direction", size=11.5, bold=True)
    rows = [
        ("Growth", "Entrepreneur", "innovative, intuitive, optimistic, takes risks"),
        ("Harvest or stable growth", "Professional", "team player, stable, cautious, accepts small changes"),
        ("Stability", "Caretaker", "dominant, calculating, efficient, sticks to priorities"),
        ("Survival", "Visionary", "strong, analytical, demanding, takes risks, flexible with resources"),
    ]
    for i, (d, st, tr) in enumerate(rows):
        y = 30 + i * 60
        hi = i == 3
        s.box(8, y, 118, 52, d, tone="solid_orange" if hi else "orange", size=10.5, bold=True)
        s.arrow(127, y + 26, 148, y + 26, color="fg", sw=1.3)
        s.box(150, y, 242, 52, tr, title=st, tone="solid_blue" if hi else "blue", size=10)
    s.text(8, 286, "Termoibérica abroad has moved from growth to survival: it needs a visionary", size=10.5, color="orange", anchor="start", bold=True)
    s.text(8, 302, "with an entrepreneur's drive, not a loyal caretaker.", size=10.5, color="orange", anchor="start", bold=True)
    s.text(522, 18, "Sources of power (poder)", size=11.5, bold=True)
    s.text(522, 40, "From the post (organisational)", size=10.5, color="blue", bold=True)
    for k, t in enumerate(["Legitimate", "Reward", "Coercive", "Information"]):
        s.box(414 + (k % 2) * 110, 48 + (k // 2) * 34, 104, 28, t, tone="blue", size=10.5)
    s.text(522, 136, "From the person (personal)", size=10.5, color="purple", bold=True)
    for k, t in enumerate(["Expert", "Referent"]):
        s.box(414 + k * 110, 144, 104, 28, t, tone="purple", size=10.5)
    s.box(414, 188, 214, 92, "the new international director needs **expert** power (has run subsidiaries in the Americas) and "
                             "**legitimate** power (reports to the CEO, owns the international budget)", tone="green", size=10)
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


# ------------------------------------------------------------------ 10.6 control
def fig_control():
    s = Svg(640, 346, "Five responsibility centres from discretionary expense to investment centre, what each manager controls (costs, revenue, "
                      "capital), what each is measured on and which Termoibérica unit belongs there.")
    s.text(88, 18, "Responsibility centre", size=10.5, bold=True, color="blue")
    for j, t in enumerate(["costs", "revenue", "capital"]):
        s.text(206 + j * 48, 18, t, size=10.5, bold=True, color="muted")
    s.text(412, 18, "Measured on", size=10.5, bold=True, color="muted")
    s.text(560, 18, "Termoibérica unit", size=10.5, bold=True, color="orange")
    rows = [
        ("Discretionary expense", "(gasto discrecional)", [0.5, 0, 0], "growth of the annual budget", "HR, legal and IT in Paterna", "grey"),
        ("Cost centre", "(centro de costes)", [1, 0, 0], "cost per unit, defects, efficiency", "the Paterna plant", "grey"),
        ("Revenue centre", "(centro de ingresos)", [0, 1, 0], "sales volume or value", "subsidiaries as run in 2024–26 (units)", "orange"),
        ("Profit centre", "(centro de beneficios)", [1, 1, 0], "operating margin", "each country from 2027", "green"),
        ("Investment centre", "(centro de inversión)", [1, 1, 1], "ROI = profit / capital employed", "international division (incl. the €11m purchase)", "grey"),
    ]
    for i, (t, sp, ctl, meas, ex, tone) in enumerate(rows):
        y = 30 + i * 58
        s.box(8, y, 160, 50, sp, title=t, tone="blue", size=10, title_size=10.5)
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
        s.box(486, y, 148, 50, ex, tone=tone, size=10)
    s.arrow(187, 36, 187, 316, color="muted", sw=1.2)
    s.vtext(177, 176, "more autonomy", size=10, color="muted", bold=False)
    s.text(320, 338, "Measure each manager on what he or she really controls, and on what the strategy needs.", size=10.5, color="fg", bold=True)
    return s.render()


def fig_incentive():
    s = Svg(640, 322, "The unit-volume bonus at Termoibérica: discounts in Mexico that lose money on every extra unit, a Chilean director "
                      "penalised for refusing orders he could not deliver; three target pitfalls; and the corrected design.")
    s.text(320, 18, "What you measure is what you get: the unit bonus", size=11.5, bold=True)
    s.box(8, 32, 150, 156, "units sold = **80%** of each country head's bonus; the target is set in units, not margin", title="KPI", tone="orange", size=10.5)
    lanes = [
        (32, "Mexico", "30% discounts to make the number", "price 70 vs variable cost 75 (illustrative): every extra unit loses money; margin −8.5%"),
        (118, "Chile", "refuses orders he cannot deliver in 12 weeks", "ranked last, loses bonus, resigns in October 2026"),
    ]
    for y, c, beh, res in lanes:
        s.arrow(159, 110, 190, y + 35, color="orange", sw=1.4)
        s.box(192, y, 196, 70, beh, title=c, tone="orange", size=10.5)
        s.arrow(389, y + 35, 412, y + 35, color="red", sw=1.6)
        s.box(414, y, 218, 70, res, title="Result", tone="red", size=10.5)
    pits = [("Wrong measure", "units counted, margin and service ignored"),
            ("Wrong level", "€42m abroad planned for 2026; €21m achieved"),
            ("Internal competition", "a ranking of country heads; nobody shares")]
    for k, (t, d) in enumerate(pits):
        s.box(8 + k * 210, 200, 202, 54, d, title=t, tone="grey", size=10)
    s.box(8, 266, 624, 50, "**Fix**: run each country as a profit centre; bonus = 40% operating margin + 30% service (lead time, claims) + "
                           "30% certified installers; cap discounts at 10%", tone="green", size=10.5)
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


# ------------------------------------------------------------------ 10.7 BSC
def fig_bsc():
    s = Svg(640, 396, "Strategy map for Termoibérica's international business: learning and growth, internal processes, customer and financial "
                      "objectives, each with an indicator and a 2027 target, joined by cause-and-effect arrows from bottom to top.")
    s.text(372, 16, "Strategy map: Termoibérica international, targets for 2027", size=11.5, bold=True)
    bands = [("Financial\n(financiera)", "green"), ("Customer\n(clientes)", "orange"),
             ("Internal\nprocesses", "blue"), ("Learning\nand growth", "purple")]
    BY = [26, 112, 198, 284]
    for k, ((t, tone), y) in enumerate(zip(bands, BY)):
        # perspectives separated by rules, not filled bands, so the cause-and-effect arrows cross no box
        s.box(8, y, 104, 80, t, tone=tone, size=10.5, bold=True)
        if k:
            s.line(118, y - 3, 632, y - 3, color="line", sw=1, dash="4 3")
    SX = [126, 299, 472]
    W, H = 154, 50

    def obj(slot, band, title, kpi, w=W):
        x, y = SX[slot], BY[band] + 15
        s.box(x, y, w, H, kpi, title=title, tone="white", size=10, title_size=10.5)
        return x, y

    obj(0, 0, "Price discipline", "avg discount 30% → ≤10%")
    obj(1, 0, "Profitable growth abroad", "sales €21m → €28m; margin −8.4% → ≥0", w=327)
    obj(0, 1, "Customers buy again", "repeat orders ≥60%")
    obj(2, 1, "Fewer failures, fast fix", "claims/100 Mexico 4.8 → 2.0")
    obj(0, 2, "Certify local installers", "57 → 300 abroad")
    obj(1, 2, "One platform, local range", "cooling unit, Mexico, Q3")
    obj(2, 2, "Local spares stock", "lead time Chile 12 → 4 wk")
    obj(0, 3, "Skilled country teams", "turnover Mexico 31% → 15%")
    obj(2, 3, "Aligned incentives", "bonus on margin + service")

    def up(x1, b1, x2, b2):
        s.arrow(x1, BY[b1] + 15, x2, BY[b2] + 15 + H + 1, color="fg", sw=1.4)

    up(203, 3, 203, 2)          # teams -> installers
    up(268, 3, 330, 2)          # teams -> range
    up(549, 3, 549, 2)          # incentives -> spares
    up(203, 2, 203, 1)          # installers -> customers buy again
    up(330, 2, 268, 1)          # range -> customers buy again
    up(549, 2, 549, 1)          # spares -> fewer failures
    up(203, 1, 203, 0)          # buy again -> price discipline
    up(268, 1, 340, 0)          # buy again -> growth
    up(549, 1, 549, 0)          # fewer failures -> growth
    s.arrow(281, 66, 298, 66, color="fg", sw=1.4)   # price discipline -> growth
    s.text(320, 386, "Read bottom-up: if this improves, then that improves. Leading indicators below, financial results on top.",
           size=10.5, color="muted", italic=True)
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


# ------------------------------------------------------------------ backup slides (figs)
def fig_by_unit():
    """10.1: actual vs plan per unit (Exhibit 1), and the cell each unit falls in."""
    s = Svg(640, 304, "Sales against plan in 2026 by unit with operating margin and the cell of the formulation by implementation matrix: "
                      "Iberia 101% success, Mexico 52% failure, Chile 68% trouble, Morocco 28% failure, abroad 50% failure.")
    s.text(18, 18, "Unit", size=10.5, anchor="start", bold=True, color="muted")
    s.text(120, 18, "Sales against plan, 2026", size=10.5, anchor="start", bold=True, color="muted")
    s.text(392, 18, "Margin", size=10.5, bold=True, color="muted")
    s.text(432, 18, "Cell in the matrix", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("Iberia", "192.0 / 190.0", 101, "+10.1%", "Success", "green", "product, network and service fit"),
            ("Mexico", "12.4 / 24.0", 52, "−8.5%", "Failure", "red", "wrong product, 30% discounts"),
            ("Chile", "6.1 / 9.0", 68, "−3.2%", "Trouble", "orange", "product fits; 12-week deliveries"),
            ("Morocco", "2.5 / 9.0", 28, "−21.0%", "Failure", "red", "brand clash; 0 installers"),
            ("Abroad", "21.0 / 42.0", 50, "−8.4%", "Failure", "solid_red", "weak on both axes, not only people")]
    bar = {"green": "#1f7a4d", "orange": "#b8460f", "red": "#b03a3a", "solid_red": "#b03a3a"}
    for i, (u, sp, pct, m, cell, tone, ev) in enumerate(rows):
        y = 28 + i * 48
        s.rect(10, y, 620, 42, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        if i == 4:
            s.line(10, y - 3, 630, y - 3, color="muted", sw=1)
        s.text(18, y + 17, u, size=11, anchor="start", bold=True)
        s.text(18, y + 32, sp, size=9.5, anchor="start", color="muted")
        s.rect(120, y + 12, pct * 2, 18, fill=bar[tone], stroke=bar[tone], rx=3, opacity=0.85)
        s.text(120 + pct * 2 + 6, y + 21, "%d%%" % pct, size=10.5, anchor="start", valign="middle", bold=True)
        s.text(392, y + 21, m, size=10.5, valign="middle", bold=True, color="green" if m.startswith("+") else "red")
        s.pill(432, y + 4, cell, tone=tone, size=10)
        s.text(432, y + 35, ev, size=9.5, anchor="start", color="fg")
    s.line(320, 24, 320, 270, color="muted", sw=1, dash="3 3")
    s.text(320, 284, "100% of plan", size=9.5, color="muted")
    s.text(18, 298, "Chile: fix execution. Mexico and Morocco: decide the strategy first, then execute.", size=10.5, anchor="start",
           bold=True, color="orange")
    return s.render()


def fig_7s_priority():
    """10.2: which S to change first."""
    s = Svg(640, 332, "The seven S placed by time to change and weight in Termoibérica's gap: strategy, systems and structure are quick "
                      "and decisive; skills are decisive but slow; style, staff and shared values follow. Right: the order of the plan.")
    CX0, CX1, CY0, CY1 = 80, 420, 40, 270
    s.text(CX0, 30, "quick and decisive: fix first", size=10, anchor="start", bold=True, color="green")
    s.text(CX1, 30, "decisive but slow: start now", size=10, anchor="end", bold=True, color="orange")
    s.line((CX0 + CX1) / 2, CY0, (CX0 + CX1) / 2, CY1, color="light", sw=1, dash="4 3")
    s.line(CX0, (CY0 + CY1) / 2, CX1, (CY0 + CY1) / 2, color="light", sw=1, dash="4 3")
    s.text(CX0 + 6, CY1 - 6, "quick, smaller weight", size=9.5, anchor="start", color="muted")
    s.text(CX1 - 6, CY1 - 6, "slow, smaller weight: keep at it", size=9.5, anchor="end", color="muted")
    s.arrow(66, CY1, 66, CY0, color="muted", sw=1.2)
    s.vtext(52, (CY0 + CY1) / 2, "weight in the gap", size=10.5)
    s.arrow(CX0, 282, CX1, 282, color="muted", sw=1.2)
    s.text(CX0, 297, "months", size=10, anchor="start", color="muted")
    s.text(CX1, 297, "years", size=10, anchor="end", color="muted")
    s.text((CX0 + CX1) / 2, 297, "time to change", size=10.5, bold=True)

    def P(x, y):
        return CX0 + x * (CX1 - CX0), CY1 - y * (CY1 - CY0)
    pts = [("Strategy", 0.08, 0.95, "#2f5bd3", "r"), ("Systems", 0.22, 0.86, "#b03a3a", "r"), ("Structure", 0.30, 0.72, "#2f5bd3", "r"),
           ("Staff", 0.45, 0.58, "#6b3fb3", "l"), ("Skills", 0.80, 0.82, "#6b3fb3", "r"), ("Style", 0.70, 0.35, "#6b3fb3", "r"),
           ("Shared values", 0.92, 0.45, "#6b3fb3", "l")]
    for name, x, y, c, side in pts:
        px, py = P(x, y)
        s.circle(px, py, 7, fill=c, stroke="#ffffff", sw=1.5)
        if side == "r":
            s.text(px + 11, py + 4, name, size=10.5, anchor="start", bold=True)
        else:
            s.text(px - 11, py + 4, name, size=10.5, anchor="end", bold=True)
    lx = CX0
    for c, t in [("#2f5bd3", "hard S"), ("#6b3fb3", "soft S"), ("#b03a3a", "weakest link (systems)")]:
        s.circle(lx + 6, 318, 6, fill=c, stroke=c)
        s.text(lx + 17, 322, t, size=10, anchor="start", color="muted")
        lx += 17 + len(t) * 5.6 + 18
    s.text(535, 18, "Order of the plan", size=11, bold=True)
    steps = [("1. Strategy", "Dec 2026: the board chooses transnational, what to standardise and what to adapt", "blue"),
             ("2. Systems and structure", "H1 2027: profit centres, a bonus on margin and service, an international division", "blue"),
             ("3. Staff", "2027: country heads chosen for the role and trained in Paterna", "purple"),
             ("4. Skills, style, values", "2027–29: installer academies, answers in weeks, a quality floor", "purple")]
    for k, (t, d, tone) in enumerate(steps):
        s.box(440, 28 + k * 74, 190, 66, d, tone=tone, title=t, size=10, title_size=10.5, align="start", pad=10)
    return s.render()


def fig_intl_structures():
    """10.3: the structure each international strategy calls for (axes of 9.2)."""
    s = Svg(640, 346, "The four international strategies on cost pressure and local adaptation, each with the structure that fits: worldwide "
                      "product divisions, a matrix, an international division and country subsidiaries; Termoibérica moves from the "
                      "international division to a light matrix.")
    X0, Y0, W, H, g = 100, 26, 528, 258, 4
    qw, qh = (W - g) / 2, (H - g) / 2

    def node(x, y, w, t, tone="white"):
        s.box(x, y, w, 18, t, tone=tone, size=9, rx=4, pad=2)

    def conn(px, py, kids_x, ky):
        """Org-chart connector from a parent's bottom centre to children's top centres."""
        mid = (py + ky) / 2
        s.line(px, py, px, mid, color="muted", sw=1)
        s.line(min(kids_x + [px]), mid, max(kids_x + [px]), mid, color="muted", sw=1)
        for kx in kids_x:
            s.line(kx, mid, kx, ky, color="muted", sw=1)

    quads = [(0, 0, "grey", "line", "Global standardisation", "worldwide product divisions", "fg"),
             (1, 0, "green_s", "green", "Transnational", "matrix: product × country", "green"),
             (0, 1, "orange_s", "orange", "International", "international division", "orange"),
             (1, 1, "grey", "line", "Multidomestic", "country subsidiaries", "fg")]
    for c, r, f, st, t, sub, tc in quads:
        qx, qy = X0 + c * (qw + g), Y0 + r * (qh + g)
        s.rect(qx, qy, qw, qh, fill=f, stroke=st, rx=6, sw=1)
        s.text(qx + 10, qy + 17, t, size=11, anchor="start", bold=True, color=tc)
        s.text(qx + 10, qy + 31, sub, size=9.5, anchor="start", color="muted")
        cx = qx + qw / 2
        if t.startswith("Global"):
            node(cx - 25, qy + 40, 50, "HQ", "blue")
            xs = [qx + 24 + k * 75 for k in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for k, x in enumerate(xs):
                node(x, qy + 76, 64, "Product " + "ABC"[k])
            s.text(cx, qy + 112, "each product division serves every country", size=9, color="muted")
        elif t == "Transnational":
            node(cx - 25, qy + 40, 50, "HQ", "blue")
            conn(cx, qy + 58, [qx + 66, qx + 196], qy + 70)
            node(qx + 22, qy + 70, 88, "Product lines")
            node(qx + 152, qy + 70, 88, "Countries")
            s.line(qx + 66, qy + 88, qx + 66, qy + 100, color="muted", sw=1)
            s.line(qx + 196, qy + 88, qx + 196, qy + 100, color="muted", sw=1)
            s.line(qx + 66, qy + 100, qx + 196, qy + 100, color="muted", sw=1)
            s.line(cx, qy + 100, cx, qy + 104, color="muted", sw=1)
            node(cx - 70, qy + 104, 140, "managers with two bosses", "green")
            s.pill(qx + qw - 8, qy + 7, "Termoibérica, step 2", tone="solid_green", size=9, anchor="end", pad=7)
        elif t == "International":
            node(cx - 25, qy + 40, 50, "HQ", "blue")
            conn(cx, qy + 58, [qx + 70, qx + 190], qy + 70)
            node(qx + 22, qy + 70, 96, "Domestic (Iberia)")
            node(qx + 135, qy + 70, 110, "International division", "orange")
            conn(qx + 190, qy + 88, [qx + 150, qx + 190, qx + 230], qy + 100)
            for k, cc in enumerate(["MX", "CL", "MA"]):
                node(qx + 135 + k * 40, qy + 100, 30, cc)
            s.pill(qx + qw - 8, qy + 7, "Termoibérica, step 1", tone="solid_orange", size=9, anchor="end", pad=7)
        else:
            node(cx - 30, qy + 40, 60, "light HQ", "blue")
            xs = [qx + 24 + k * 75 for k in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for k, x in enumerate(xs):
                node(x, qy + 76, 64, "Country %d" % (k + 1))
            s.text(cx, qy + 112, "each country: own range, price and plant", size=9, color="muted")
    s.arrow(84, Y0 + H, 84, Y0, color="muted", sw=1.2)
    s.vtext(70, Y0 + H / 2, "Pressure for cost reduction", size=10.5)
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0 + W / 2, Y0 + H + 30, "Pressure for local adaptation", size=10.5, bold=True)
    s.text(X0 + W / 2, Y0 + H + 50, "Termoibérica: an international division in 2027, then a light matrix as volumes grow.",
           size=10, color="orange", bold=True)
    return s.render()


def fig_calendar():
    """10.4: Lewin's phases on a calendar, with the resisters."""
    s = Svg(640, 292, "Termoibérica's change plan from the board meeting of 18 December 2026 to 2028: unfreeze, change and refreeze with "
                      "a milestone per quarter, and four resisters with the date and tactic for each.")
    X0, cw = 14, 102
    cols = ["Dec 2026", "Q1 2027", "Q2 2027", "Q3 2027", "Q4 2027", "2028"]
    s.box(X0, 8, 136, 26, "1. Unfreeze", tone="blue", size=10.5, bold=True)
    s.box(X0 + 138, 8, 372, 26, "2. Change (2027)", tone="blue", size=10.5, bold=True)
    s.box(X0 + 512, 8, 100, 26, "3. Refreeze", tone="green", size=10.5, bold=True)
    s.line(X0, 58, X0 + 6 * cw, 58, color="muted", sw=1.4)
    for k, c in enumerate(cols):
        x = X0 + k * cw
        s.line(x, 54, x, 62, color="muted", sw=1.2)
        s.text(x + cw / 2, 48, c, size=10, bold=True, color="muted")
    s.line(X0 + 6 * cw, 54, X0 + 6 * cw, 62, color="muted", sw=1.2)
    miles = [("18 December", "board approves the plan; answer the Moroccan partner by year-end"),
             ("January", "gap shown in Paterna; a full-time international director"),
             ("Second quarter", "profit centres and the new bonus; spares stock in Santiago"),
             ("Third quarter", "cooling-only unit for Mexico on the platform"),
             ("Fourth quarter", "first quarterly scorecard to the board; kill-rule review"),
             ("2028", "bonus paid on margin and service; rotation through Paterna")]
    for k, (t, d) in enumerate(miles):
        x = X0 + k * cw
        s.circle(x + cw / 2, 58, 3.5, fill="#2f5bd3", stroke="#2f5bd3")
        s.line(x + cw / 2, 62, x + cw / 2, 70, color="muted", sw=1)
        s.box(x + 3, 70, cw - 6, 90, d, tone="white" if k < 5 else "green", title=t, size=9.5, title_size=10, align="start", pad=6,
              valign="top")
    s.text(X0, 182, "Who resists, when, and the tactic that fits", size=10.5, anchor="start", bold=True, color="muted")
    res = [("Moroccan partner, Dec 2026", "group with real power: own-brand budget unit made in the JV plant → negotiation"),
           ("Engineering director, Q1", "individual: four engineers ring-fenced, paid by the international budget → incentives"),
           ("Paterna committees, Q1–Q2", "group: the international director gets a seat on the product committee → participation"),
           ("Quality culture, 2027–28", "organisational: keep the quality floor, add “good enough locally” → communication")]
    for k, (t, d) in enumerate(res):
        s.box(X0 + k * 154, 190, 148, 94, d, tone="red", title=t, size=9.5, title_size=10, align="start", pad=7, valign="top")
    return s.render()


def fig_rights():
    """10.5: decision rights after 2027."""
    s = Svg(640, 330, "Decision rights from 2027: head office decides platform, brand, quality floor and installer programme; each country "
                      "head decides range, prices within a discount cap, channel and hiring; the international director sets targets; "
                      "the board decides entry and exit.")
    cols = [("B", "Board", "grey"), ("HO", "Head office (CEO, committees)", "blue"), ("ID", "International director", "green"),
            ("CH", "Country head", "orange")]
    CX = [334, 416, 498, 580]
    s.text(18, 34, "Decision", size=10.5, anchor="start", bold=True, color="muted")
    for (k, t, tone), cx in zip(cols, CX):
        s.box(cx - 39, 8, 78, 42, t, tone=tone, size=9.5, bold=True, pad=3)
    rows = [("Platform and components", {"HO": 2, "ID": 1}, "blue"),
            ("Brand and quality floor", {"HO": 2, "ID": 1, "CH": 1}, "blue"),
            ("Installer programme: design", {"HO": 2, "ID": 1}, "blue"),
            ("Range on the platform (cooling unit)", {"CH": 2, "ID": 1, "HO": 1}, "orange"),
            ("Prices, within a 10% discount cap", {"CH": 2, "ID": 1}, "orange"),
            ("Channel and local hiring", {"CH": 2, "ID": 1}, "orange"),
            ("Country targets and budget", {"ID": 2, "CH": 1, "HO": 1}, "green"),
            ("Entry mode and exit (kill rule)", {"B": 2, "ID": 1, "HO": 1}, "grey")]
    for i, (d, marks, tag) in enumerate(rows):
        y = 58 + i * 30
        s.rect(10, y, 620, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        f, st, _ = TONES[tag]
        s.rect(10, y, 6, 26, fill=st, stroke=st, rx=2)
        s.text(24, y + 13, d, size=10.5, anchor="start", valign="middle")
        for (k, _, _), cx in zip(cols, CX):
            v = marks.get(k)
            if v == 2:
                s.circle(cx, y + 13, 7, fill="#2f5bd3", stroke="#2f5bd3")
            elif v == 1:
                s.circle(cx, y + 13, 6, fill="#ffffff", stroke="#2f5bd3", sw=1.5)
    s.circle(24, 312, 7, fill="#2f5bd3", stroke="#2f5bd3")
    s.text(36, 316, "decides", size=10.5, anchor="start")
    s.circle(104, 312, 6, fill="#ffffff", stroke="#2f5bd3", sw=1.5)
    s.text(116, 316, "is consulted", size=10.5, anchor="start")
    s.text(626, 316, "Head office decides what gives scale; countries decide what customers see.", size=10, anchor="end",
           color="green", bold=True)
    return s.render()


def fig_bonus_calc():
    """10.6: the unit bonus worked with the illustrative unit of the worked example."""
    s = Svg(640, 320, "Two options for an illustrative Mexican subsidiary: 1,500 units at list price earn 150 thousand euros but miss the "
                      "unit target; 2,000 units at a 30% discount lose 800 thousand euros and earn the full bonus.")
    s.text(320, 18, "Illustrative unit: list price €2,000, variable cost €1,500, fixed costs €600k a year, target 2,000 units",
           size=10, color="muted")
    cols = [(14, "(a) 1,500 units at list price", "green",
             ["Unit margin: 2,000 − 1,500 = **€500**", "Contribution: 1,500 × €500 = €750k", "Profit: 750 − 600 = **+€150k**"],
             "unit target 75% met → bonus cut", "orange"),
            (330, "(b) 2,000 units at a 30% discount", "red",
             ["Price 2,000 × 0.7 = €1,400; unit margin **−€100**", "Contribution: 2,000 × −€100 = −€200k", "Profit: −200 − 600 = **−€800k**"],
             "unit target 100% met → full bonus", "green")]
    for x, head, tone, steps, bonus, btone in cols:
        cx = x + 148
        s.box(x, 30, 296, 32, head, tone="solid_" + tone, size=11, bold=True)
        ys = [74, 118, 162]
        s.arrow(cx, 62, cx, 73, color="muted", sw=1.3)
        for k, (t, y) in enumerate(zip(steps, ys)):
            s.box(x, y, 296, 32, t, tone="white", size=10.5)
            s.arrow(cx, y + 32, cx, y + 43, color="muted", sw=1.3)
        s.box(x, 206, 296, 36, "**Bonus**: " + bonus, tone=btone, size=10.5)
    s.box(14, 256, 612, 56, "The bonus pays more for (b), which earns **€950k less** (+150 against −800). The country sets its prices, so it "
                            "is a profit centre: measure it on margin and service, and cap discounts.", tone="red", size=10.5, align="start",
          pad=14)
    return s.render()


def fig_baselines():
    """10.7: the baseline and the gap of each scorecard indicator."""
    s = Svg(640, 326, "Each scorecard indicator worked out: 2026 value from Exhibit 1, the 2027 target and the change it asks for, from "
                      "sales abroad and weighted margin to claims, lead time, installers and staff turnover.")
    s.text(22, 18, "Indicator", size=10.5, anchor="start", bold=True, color="muted")
    s.text(226, 18, "2026 value, worked", size=10.5, anchor="start", bold=True, color="muted")
    s.text(468, 18, "Target 2027", size=10.5, bold=True, color="muted")
    s.text(526, 18, "Change needed", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("green", "Sales abroad", "12.4 + 6.1 + 2.5 = €21.0m", "€28m", "+33%"),
            ("green", "Operating margin abroad", "−1.77 / 21.0 = −8.4% (losses / sales)", "≥ 0%", "+€1.77m a year"),
            ("green", "Share of group revenue", "21.0 / 213.0 = 9.9%", "12.7%", "+2.8 points"),
            ("green", "Average discount, Mexico", "30%", "≤ 10%", "−20 points"),
            ("orange", "Claims per 100 units, Mexico", "4.8 (Iberia 1.1)", "2.0", "−58%"),
            ("blue", "Lead time, Chile", "12 weeks (Iberia 2)", "4 weeks", "−67%"),
            ("purple", "Certified installers abroad", "35 + 22 + 0 = 57", "300", "× 5.3"),
            ("purple", "Staff turnover, Mexico", "31% (Iberia 4%)", "15%", "−16 points")]
    for i, (tag, ind, base, tgt, chg) in enumerate(rows):
        y = 28 + i * 32
        s.rect(10, y, 620, 28, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        f, st, _ = TONES[tag]
        s.rect(10, y, 6, 28, fill=st, stroke=st, rx=2)
        s.text(22, y + 14, ind, size=10.5, anchor="start", valign="middle", bold=True)
        s.text(226, y + 14, base, size=10.5, anchor="start", valign="middle")
        s.text(468, y + 14, tgt, size=10.5, valign="middle", bold=True, color="green")
        s.text(526, y + 14, chg, size=10.5, anchor="start", valign="middle")
    lx = 14
    for tag, t in [("green", "financial"), ("orange", "customer"), ("blue", "processes"), ("purple", "learning and growth")]:
        st = TONES[tag][1]
        s.rect(lx, 291, 6, 12, fill=st, stroke=st, rx=2)
        s.text(lx + 12, 301, t, size=10, anchor="start", color="muted")
        lx += 12 + len(t) * 5.6 + 18
    s.text(14, 320, "Margin is weighted by sales: a simple average of −8.5%, −3.2% and −21.0% would give −10.9%. Share: 28 / (192 + 28), Iberia flat.",
           size=9.5, anchor="start", color="muted", italic=True)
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
            kp="Formulation and implementation are judged separately. A sound strategy badly executed is <b>trouble</b>; a weak strategy well "
               "executed is <b>rescue or ruin</b>; both poor is <b>failure</b>. Success needs two fits: <b>strategic fit</b> (strategy ↔ "
               "environment) and <b>organisational fit</b> (strategy ↔ structure, systems and people).",
            fig=fig_matrix(),
            ft="Formulation × implementation: four outcomes, two fits",
            side=["Judge the columns (was the strategy right?) and the rows (was it executed?) with separate evidence.",
                  "The dashed arrow is the founder's misreading: he sees trouble, the evidence says failure.",
                  "Strategic fit is the work of Units 3 and 9; organisational fit is checked with the 7S (10.2.1)."],
            figs=[dict(
                t="Actual vs plan by unit: each country in its cell",
                fig=fig_by_unit(),
                cap="Sales against plan and operating margin in 2026 for each unit (Exhibit 1), and the cell of the matrix the evidence "
                    "puts it in.",
                side=["Bars are actual / plan for 2026 (Exhibit 1); the dashed line is 100% of plan.",
                      "Each country gets its own cell: Chile is trouble (product fits, service fails), Mexico and Morocco are failure.",
                      "This is the first step of the turnaround template (12.8.1): the gap by unit, before the causes."],
            )],
            cap="Left: the four outcomes of formulation × implementation, with Termoibérica placed in it. Right: the two fits a strategy "
                "needs, and where Termoibérica breaks them.",
            how=[
                "Use the matrix to open any “why is the plan failing?” question. Ask two things separately: was the strategy right for the "
                "market (strategic fit)? Was the organisation built to deliver it (organisational fit)? In <b>trouble</b> (problema) the danger "
                "is that managers conclude the strategy was wrong and drop it. In <b>rescue or ruin</b> (rescate o ruina) good execution buys "
                "time to correct a weak strategy, or makes it fail faster. In <b>failure</b> (fracaso) the cause is hard to diagnose because "
                "each problem hides the other.",
                "Termoibérica in 2026: it sold €21.0m abroad against a plan of 24 + 9 + 9 = €42.0m (50%), and all three subsidiaries lost money. "
                "The founder reads it as trouble (“a people problem, not a strategy problem”); the evidence says failure. The strategy was never "
                "made explicit (“replicate Spain”) and did not fit Mexico, which buys cooling units on price and delivery time, while execution "
                "was poor everywhere: 12-week lead times in Chile, 0 certified installers in Morocco. A good answer names the quadrant and gives "
                "one piece of evidence for each axis.",
                "Implementation fails for predictable reasons; the course lists six: it takes longer than planned; key tasks are not defined or "
                "coordinated; staff lack skills and training; events outside the company's control; weak leadership by department heads; and an "
                "information system that does not track progress. Termoibérica shows at least five: the NOM certification took nine months, "
                "nobody worked on the project full time, the country heads never saw the factory, the leader was part time and the board got a "
                "two-page report. Entering three countries at once in 2024 made it worse: simultaneous activities mean more complexity and risk "
                "than a staged roll-out.",
            ],
            trap="Do not conclude “the strategy failed” from the results alone: weak results fit a bad strategy and a bad execution equally "
                 "well. Show evidence on both axes before you place the case. And remember that formulation is done by a few top managers, "
                 "while implementation involves the whole organisation and needs management and leadership skills, not only analysis.",
            more='<div class="tbl"><table><thead><tr><th>Failure factor (course)</th><th>Termoibérica evidence</th></tr></thead><tbody>'
                 "<tr><td>Takes longer than planned</td><td>NOM certification for Mexico took nine months; sales at 50% of plan after two years</td></tr>"
                 "<tr><td>Key tasks undefined, poor coordination</td><td>No one full time; product decisions in Paterna committees with no subsidiary voice</td></tr>"
                 "<tr><td>Insufficient skills and training</td><td>Country heads never worked in the factory; 57 certified installers abroad vs 1,400 at home</td></tr>"
                 "<tr><td>Uncontrollable environment</td><td>No public subsidies for heat pumps in Mexico; regional Asian rivals 35% cheaper</td></tr>"
                 "<tr><td>Weak leadership of department heads</td><td>Sales director part time; engineering sees subsidiary requests as a nuisance</td></tr>"
                 "<tr><td>Information system does not track it</td><td>Board gets sales and margin only; nobody knows the installers certified abroad</td></tr>"
                 "</tbody></table></div>",
            sm=["Place the case: <b>success</b>, <b>trouble</b> (good strategy, poor execution), <b>rescue or ruin</b> or <b>failure</b>, with one piece of evidence per axis.",
                "Two fits: <b>strategic</b> (strategy ↔ market) and <b>organisational</b> (strategy ↔ structure, systems, people).",
                "Termoibérica: an implicit “copy Spain” strategy plus poor execution = failure, not just a people problem."],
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
            title="Termoibérica's international project, S by S",
            kp="The McKinsey 7S (modelo de las 7S) lists seven elements that must be aligned for a strategy to work: three <b>hard</b> ones "
               "(strategy, structure, systems) and four <b>soft</b> ones (style, staff, skills and, at the centre, shared values). They are "
               "interconnected: a change in one forces changes in the others, and a strategy fails if any of them pulls the wrong way.",
            fig=fig_7s(),
            ft="The 7S at Termoibérica: every S out of line",
            side=["Hard S in blue (systems in red), soft S in purple around shared values; each callout is one line of the exam answer.",
                  "Systems is red: an 80% bonus on units rewards discounts, the opposite of the strategy (10.6.1).",
                  "Staff and skills are HR questions: hiring, training and retention are in the HR cycle (8.5.1)."],
            figs=[dict(
                t="Which S to fix first: time to change against weight",
                fig=fig_7s_priority(),
                cap="The seven S placed by how fast each can change and how much of Termoibérica's gap it explains (a judgement from the "
                    "case), and the order of the plan that follows.",
                side=["Each dot is one S, placed by speed of change and weight in the gap: a judgement you must argue with case evidence.",
                      "Top left first: strategy, systems and structure change in months and explain most of the gap.",
                      "Skills (installers) weigh a lot but take years: start them now, in Lewin's change phase (10.4.1)."],
            )],
            cap="The 7S applied to Termoibérica's international project, 2024–2026: every S is out of line with what the three markets need; "
                "systems (incentives and reporting) is marked as the weakest link.",
            how=[
                "How to answer a 7S question: one short bullet per S, always in the same order, each with <b>what is wrong</b>, the <b>case "
                "evidence</b> (a number or a quote) and <b>what it should be</b>; then name the weakest link and say why. The definitions in one "
                "line: strategy (the plan to win), structure (who reports to whom and where decisions are taken), systems (processes, IT, budgets, "
                "KPIs and incentives), style (how top managers behave and decide), staff (who the people are, how they are hired and developed), "
                "skills (what the organisation as a whole is good at) and shared values (the core beliefs).",
                "Termoibérica, S by S. <b>Strategy</b>: never decided what to standardise and what to adapt. <b>Structure</b>: international hangs "
                "off the Iberian sales director (“10% of the business, 50% of my time”). <b>Systems</b>: ERP and sales report copied from Spain; "
                "80% of the bonus on units sold. <b>Style</b>: centralised; a request for a cooling-only unit took seven months and got a no. "
                "<b>Staff</b>: three country heads with different profiles, none trained in Paterna; staff turnover of 31% in Mexico. "
                "<b>Skills</b>: 35 certified installers in Mexico, 22 in Chile and 0 in Morocco against 1,400 at home. <b>Shared values</b>: "
                "“perfect product” turns into rigidity (“better not to sell than sell something that is not 100% Termoibérica”).",
                "Which is the weakest link? Any S scores if it is argued. A strong answer picks <b>systems</b>: the incentive actively rewards "
                "behaviour against the strategy (30% discounts in Mexico; Chile's director penalised for refusing orders he could not deliver) "
                "and it is the quickest to fix. An equally valid answer picks <b>strategy</b> as the root cause: without a decision on what to "
                "standardise and what to adapt, no structure or system can be aligned. Hard S's change in months; soft S's take years, so the plan "
                "starts with the hard ones and keeps working on the soft ones.",
            ],
            trap="The 7S is not seven definitions. Each S must be judged against the strategy (aligned or not) with case evidence, and the "
                 "answer must end with a verdict: which S breaks the chain and what to change first. Do not confuse <b>staff</b> (the people: "
                 "profiles, hiring, numbers) with <b>skills</b> (the capabilities of the organisation as a whole).",
            more='<div class="tbl"><table><thead><tr><th>S</th><th>What is wrong at Termoibérica</th><th>What it should be</th></tr></thead><tbody>'
                 "<tr><td>Strategy</td><td>Implicit “copy Spain”; three countries at once</td><td>Explicit transnational choice: one platform, local ranges</td></tr>"
                 "<tr><td>Structure</td><td>Part-time project under Iberian sales</td><td>International division, full-time head reporting to the CEO</td></tr>"
                 "<tr><td>Systems</td><td>80% of bonus on units; two-page report to the board</td><td>Profit centres; bonus on margin, service and installers; BSC</td></tr>"
                 "<tr><td>Style</td><td>Centralised; seven months to say no</td><td>Decision rights per country; answer in weeks</td></tr>"
                 "<tr><td>Staff</td><td>Three unrelated profiles; 31% turnover in Mexico</td><td>Country heads selected for the role and trained in Paterna</td></tr>"
                 "<tr><td>Skills</td><td>57 certified installers abroad; no local regulation know-how</td><td>Installer academy per country; regulatory expert at HQ</td></tr>"
                 "<tr><td>Shared values</td><td>“100% Termoibérica or nothing”</td><td>Keep quality, add “good enough for the local customer”</td></tr>"
                 "</tbody></table></div>",
            sm=["Hard S: <b>strategy, structure, systems</b>; soft S: <b>style, staff, skills, shared values</b> (centre).",
                "One line per S: what is wrong + case evidence + what it should be; then name the weakest link.",
                "Termoibérica: systems (80% of bonus on units → 30% discounts) or strategy (never chosen) is the weakest link."],
            rule="Every S judged against the strategy, with evidence; end with the weakest link.",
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
            kp="Chandler's rule: <b>structure follows strategy</b> (la estructura sigue a la estrategia). As a firm grows, integrates, "
               "diversifies or goes abroad, it needs a new structure: functional, divisional, holding, international or global. The change comes "
               "with a delay, and a new structure does not raise results on its own.",
            fig=fig_structure(),
            ft="Structure follows strategy: one structure per growth path",
            side=["Read each row left to right: the growth strategy, the structure it calls for, an example.",
                  "The orange cell is Termoibérica today; the green bar is the recommendation for 2027.",
                  "The growth paths are Unit 7's (7.2.1 integration, 7.3.1 diversification); the structure is how the parent runs them."],
            figs=[dict(
                t="Each international strategy and the structure it needs",
                fig=fig_intl_structures(),
                cap="The four international strategies of 9.2.1 with the organisation chart that fits each, and Termoibérica's two-step path.",
                side=["Same axes as the internationalisation matrix (9.2.1); each quadrant shows the organisation chart that fits.",
                      "Termoibérica moves in two steps: an international division in 2027, a light matrix as volumes grow.",
                      "A matrix gives managers two bosses: use it only when product and country both matter."],
            )],
            cap="Each growth strategy calls for its structure (after Chandler). Termoibérica is still a functional company with international "
                "bolted onto Spanish sales.",
            how=[
                "Read the strategy first, then ask whether the structure matches it. Growth in size takes a simple firm (the founder decides) to "
                "a functional structure (production, sales, finance). Vertical integration keeps a centralised functional structure. Related "
                "diversification calls for divisions by product or market: the multidivisional or M-form that DuPont and General Motors adopted "
                "in the 1920s, Chandler's classic examples. Unrelated diversification leads to a holding. International expansion starts with "
                "an international division and then becomes a global structure by product, a structure by country or region, or a matrix.",
                "In a case answer, link the structure to the international strategy of Unit 9 (9.2): an international strategy (the parent's "
                "model replicated from head office) fits an international division; a global strategy fits worldwide product divisions run "
                "from head office; a multidomestic strategy fits country subsidiaries with wide autonomy; a transnational strategy "
                "needs a matrix (product × country) with clear decision rights. Insurance is regulated country by country and sold through local "
                "channels, so an insurer like Mapfre runs Latin America through regional and country management teams under group-wide standards: "
                "the structure follows a strategy of local adaptation.",
                "Termoibérica is a functional company (Paterna makes, Spain sells) that followed, in practice, an international strategy: it "
                "added three subsidiaries reporting to the Iberian sales director part time. The numbers that show the misfit: international is 10% of sales but takes 50% of the sales director's time, "
                "and a product request took 7 months to answer. Recommendation: an international division with a full-time director reporting to "
                "the CEO, a seat on the product committee and clear decision rights (platform at head office, range and price in each country), "
                "moving to a light matrix as volumes grow: the structure of the transnational strategy recommended from 2027.",
            ],
            trap="Do not recommend a matrix by reflex: it gives people two bosses and slows decisions, and it only pays off when both the product "
                 "and the country really matter. Remember the limits of the rule too: it was studied on growth strategies, the transition is "
                 "slow and uneven, and changing the structure alone rarely fixes a strategy (systems, people and style must follow).",
            more='<div class="tbl"><table><thead><tr><th>Structure</th><th>Strengths</th><th>Weaknesses</th><th>Fits</th></tr></thead><tbody>'
                 "<tr><td>Functional</td><td>Specialisation, economies of scale, control</td><td>Slow across functions; top overloaded</td><td>One business, one country</td></tr>"
                 "<tr><td>Multidivisional</td><td>Focus per product or market; clear accountability</td><td>Duplicated functions; units compete</td><td>Related diversification</td></tr>"
                 "<tr><td>Holding</td><td>Low head-office cost; easy to buy and sell units</td><td>Few synergies; financial view only</td><td>Unrelated diversification</td></tr>"
                 "<tr><td>Matrix</td><td>Balances product and country know-how</td><td>Two bosses; conflict, slow decisions</td><td>Transnational strategy</td></tr>"
                 "<tr><td>International division</td><td>A home for foreign business while it is small</td><td>Cut off from product decisions</td><td>Early international expansion</td></tr>"
                 "<tr><td>Project</td><td>Fast, cross-functional, temporary</td><td>Hard to keep learning after the project</td><td>Launches, large contracts</td></tr>"
                 "</tbody></table></div>",
            sm=["Structure follows strategy: size → functional; vertical integration → centralised functional; related diversification → divisions; unrelated → holding; international → international division, then global, by country or matrix.",
                "Match the international strategy: global ↔ product divisions; multidomestic ↔ country units; transnational ↔ matrix.",
                "Termoibérica: international division with a full-time head reporting to the CEO."],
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
            title="Unfreeze, change, refreeze: Termoibérica's change plan",
            kp="A new strategy usually needs <b>organisational change</b> (cambio organizativo). Lewin's model has three phases: <b>unfreeze</b> "
               "(make the need for change felt), <b>change</b> (move to the new structure, systems and behaviour) and <b>refreeze</b> (lock the "
               "new way in). Resistance is inevitable, at individual, group or organisational level, and is managed with five tactics.",
            fig=fig_change(),
            ft="Lewin's three phases, the resisters and the tactics",
            side=["Top: the three phases with Termoibérica's actions. Middle: who pushes back. Bottom: the five tactics.",
                  "Each resister needs its own tactic; one tactic for everybody is a weak exam answer.",
                  "Resisters are stakeholders: rank them by power, legitimacy and urgency as in 2.3.1."],
            figs=[dict(
                t="The change plan on a calendar: December 2026 to 2028",
                fig=fig_calendar(),
                cap="Lewin's phases laid on a calendar from the board meeting of 18 December 2026, with one milestone per quarter and the "
                    "date and tactic for each resister.",
                side=["Read left to right from the board meeting of 18 December 2026; the bands on top are Lewin's three phases.",
                      "The Moroccan partner's year-end deadline makes it the first resister to handle.",
                      "Refreeze is where the new bonus and the quarterly scorecard (10.6.1, 10.7.1) lock the change in."],
            )],
            cap="Lewin's three phases with Termoibérica's actions, the three kinds of resistance pushing back and the five tactics that reduce them.",
            how=[
                "The process has a trigger and an agent. The symptoms that change is needed are worse results and unhappy stakeholders: at "
                "Termoibérica, international sales reached 50% of plan, the Chile director resigned in October 2026 and the Moroccan partner "
                "threatened to leave the joint venture. The agent is top management, which changes formal things (structure, processes, systems, "
                "HR policy) and must also move informal ones (behaviour of people and groups, culture). Change can be gradual (emergent "
                "strategies) or broad (deliberate strategies); Termoibérica needs a broad one.",
                "Write the Lewin plan with dates. <b>Unfreeze</b> (December 2026 to January 2027): show the board and Paterna the gap (€21m sold vs "
                "€42m planned, a −8.4% operating margin abroad) and the cost of doing nothing. <b>Change</b> (2027): international division, "
                "cooling range on the common platform for Mexico, spare-parts stock in Santiago, new KPIs. <b>Refreeze</b> (from 2028): bonus on "
                "margin and service, a quarterly scorecard to the board, every country manager spending time in Paterna.",
                "Name the resisters and match a tactic to each. <b>Individual</b> (habits, fear of the unknown, losing acquired rights): the "
                "engineering director, with 40 engineers and a new European range to launch. <b>Group</b> (group interests, loss of power): the "
                "Paterna committees, which lose decision rights. <b>Organisational</b> (current structure, routines, culture): the “100% "
                "Termoibérica” quality culture. The five tactics: information and communication, participation and commitment, negotiation and "
                "incentives, rapid diffusion of the change, and support from key people. For engineering, a ring-fenced team of, say, four "
                "engineers paid from the international budget (negotiation); for the founder, sponsorship of the installer academy abroad "
                "(support of a key person).",
            ],
            trap="Do not skip unfreezing: announcing a new structure to people who do not see the problem creates resistance, not change. And "
                 "without refreezing (incentives, KPIs, training) the organisation slides back to its old habits within months.",
            more='<div class="tbl"><table><thead><tr><th>Resistance</th><th>Typical causes</th><th>Tactic that fits</th></tr></thead><tbody>'
                 "<tr><td>Individual</td><td>Personality, perceptions, habits, fear of the unknown, losing acquired rights</td><td>Information and communication; training; participation</td></tr>"
                 "<tr><td>Group</td><td>Defending the group's interests, loss of power, resistance to authority</td><td>Negotiation and incentives; support of key people</td></tr>"
                 "<tr><td>Organisational</td><td>Current structure, management routines, culture</td><td>Rapid diffusion; new systems and incentives that refreeze the change</td></tr>"
                 "</tbody></table></div>",
            sm=["Unfreeze (urgency with numbers) → change (structure, systems, people) → refreeze (incentives, KPIs, routines).",
                "Resistance: individual, group, organisational; tactics: information, participation, negotiation and incentives, rapid diffusion, key-people support.",
                "Name each resister with case evidence and give the tactic that fits."],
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
            kp="<b>Leadership</b> (liderazgo) is the ability to move the organisation towards the strategy. Management copes with complexity "
               "through formal authority; leadership copes with change through influence; a company needs both. A leadership answer uses the "
               "leader's activities (set the direction, design the organisation, build a culture of excellence and ethics, manage political "
               "pressure), the style the strategy needs, the sources of power and a clear <b>governance</b> (gobierno).",
            fig=fig_leadership(),
            ft="Governance: as run in 2024–26 and proposed for 2027",
            side=["Compare the two charts: same CEO, but a full-time director, profit centres and a board that sees a scorecard.",
                  "The two boxes at the bottom right are the decision rights: head office for scale, countries for the customer.",
                  "The board's kill rule per country is the fix-or-exit choice of restructuring (7.6.1)."],
            cap="Termoibérica's international governance as it was run in 2024–2026 (left) and a proposal for 2027 (right): a full-time "
                "international director, split decision rights and a quarterly Balanced Scorecard for the board.",
            fig2=fig_styles(),
            ft2="Leadership style and the sources of power",
            side2=["Left: match the strategic direction to the leader's profile. Right: where a leader's power comes from.",
                   "Termoibérica abroad is in survival: a visionary profile with expert and legitimate power.",
                   "Choosing and developing that leader is a staffing decision of the HR cycle (8.5.1)."],
            figs=[dict(
                t="Decision rights: who decides what, from 2027",
                fig=fig_rights(),
                cap="The governance proposal as a grid of decision rights: who decides and who is consulted on each decision, from the "
                    "platform to the kill rule.",
                side=["Each row is one decision; a filled dot decides, a hollow dot is consulted. The left tag groups the rows.",
                      "Head office keeps what gives scale (platform, brand, quality floor); countries decide what customers see.",
                      "It is the transnational split of 9.2.1 written as decision rights."],
            )],
            cap2="Left: the leadership style each strategic direction calls for. Right: the sources of power a leader can use. Termoibérica's "
                 "international business needs a visionary profile with expert power.",
            how=[
                "Diagnose each actor against the leader's activities. <b>CEO</b>: approved a plan without an explicit international strategy and "
                "saw the problems only when travelling (setting the direction failed). <b>Sales director</b>: led the project part time, so "
                "nobody designed the organisation for it. <b>Country heads</b>: an ex-owner who sells well, an expatriate with no international "
                "experience and the partner's nominee; none knew the factory. <b>Board</b>: received two pages of sales and margin, so it could "
                "not tell whether the company was building something that lasts.",
                "Propose a governance with roles, reporting lines and decision rights: an international director, full time, reporting to the CEO "
                "and sitting on the product committee; the country heads report to that director; head office decides the platform, the brand, "
                "the quality floor and the design of the installer programme; each country decides its range on the platform, prices, channels "
                "and local hiring; the board reviews a Balanced Scorecard every quarter with a kill rule per country (10.7). Morocco needs its "
                "own governance inside the joint venture: a JV board with an agreed business plan.",
                "Justify the profile with the course tools. Style follows the strategic direction: <b>entrepreneur</b> for growth, "
                "<b>professional</b> for harvest or stable growth, <b>caretaker</b> for stability, <b>visionary</b> for survival. Apple's "
                "co-founder returning in 1997, with the company in crisis, and cutting the product range drastically is the classic visionary in "
                "a survival situation. Power comes from the post (legitimate, reward, coercive, information) or from the person (expert, "
                "referent). Emotional intelligence (self-awareness, self-regulation, motivation, empathy, social skill) matters most with a JV "
                "partner who has already walked out of a meeting.",
            ],
            trap="“The problem is people” (the founder's view) is half an answer: in the 7S, staff is one S out of seven. New country heads "
                 "under the same structure, incentives and decision rights would fall into the same trap. And leadership is not only the CEO: "
                 "the case asks about the CEO, the project leader, the country heads and the board.",
            more='<div class="tbl"><table><thead><tr><th>Concept</th><th>What to say in the case</th></tr></thead><tbody>'
                 "<tr><td>Management vs leadership</td><td>Strong management without leadership gives a stifling bureaucracy; strong leadership without management gives uncritical followers</td></tr>"
                 "<tr><td>Set the direction</td><td>Scan the environment and stakeholders and turn it into a vision people understand</td></tr>"
                 "<tr><td>Design the organisation</td><td>Structures, teams, systems and incentives that deliver the vision; check the fit</td></tr>"
                 "<tr><td>Culture of excellence and ethics</td><td>Lead by example, codes of conduct, rewards for the right behaviour</td></tr>"
                 "<tr><td>Political pressure</td><td>Know the power structure, negotiate, build consensus, win key supporters</td></tr>"
                 "<tr><td>Emotional intelligence</td><td>Self-awareness, self-regulation, motivation, empathy, social skill</td></tr>"
                 "<tr><td>Learning organisation</td><td>Empowers staff at every level, shares internal information, gathers external information (benchmarking, customers), challenges the status quo and learns from mistakes</td></tr>"
                 "</tbody></table></div>",
            sm=["Leader's activities: set direction, design the organisation, culture of excellence and ethics, manage political pressure.",
                "Style follows strategy: entrepreneur (growth), professional (harvest), caretaker (stability), visionary (survival); power from the post (legitimate, reward, coercive, information) or the person (expert, referent).",
                "Governance answer: who leads, to whom they report, what HQ and each country decide, how the board controls."],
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
            kp="<b>Planning and control systems</b> (sistemas de planificación y control) set objectives, allocate resources and compare results "
               "with the plan to correct deviations. Each unit is run as a <b>responsibility centre</b> that matches what its manager controls: "
               "cost, revenue, profit, investment or discretionary expense. A badly chosen KPI pushes people to act against the strategy.",
            fig=fig_control(),
            ft="Five responsibility centres and where each unit belongs",
            side=["Read across: the type of centre, what its manager controls (filled dot), what it is measured on, the case unit.",
                  "Going down, the manager controls more, so the measure widens from cost to profit to ROI (5.6.1).",
                  "The orange row is the trap: subsidiaries that set prices but were measured like revenue centres."],
            cap="Five responsibility centres, what each manager controls and is measured on, and where each Termoibérica unit belongs.",
            fig2=fig_incentive(),
            ft2="The unit bonus: what you measure is what you get",
            side2=["Follow the arrows: the KPI drives each country head's behaviour, and the behaviour drives the result.",
                   "The three grey boxes are the course's target pitfalls; the green bar is the corrected design.",
                   "Pay design is also in 8.6.1: reward what the strategy needs, not what is easy to count."],
            figs=[dict(
                t="The unit bonus, worked: list price or a 30% discount",
                fig=fig_bonus_calc(),
                cap="The same illustrative subsidiary as the unit's worked example: selling fewer units at list price makes money, hitting "
                    "the unit target at a 30% discount loses it, and the bonus rewards the second.",
                side=["Unit margin = price − variable cost (5.2.1); at a 30% discount it turns negative, so every extra unit loses €100.",
                      "The bonus reads units, the P&amp;L reads margin: the gap between the two options is €950k.",
                      "Fixed costs are the same in both options, so the difference comes only from the unit margin."],
            )],
            cap2="How the unit-volume bonus worked against the strategy at Termoibérica, the three target pitfalls it shows and the corrected "
                 "design. The cost figures are illustrative.",
            how=[
                "Know the vocabulary. Control types: <b>direct supervision</b> (a few people control decisions), <b>cultural systems</b> "
                "(recruitment, socialisation and rewards that make people control themselves), <b>performance targets</b> or KPIs (the unit "
                "chooses how, but must hit the numbers) and <b>internal markets</b> (units buy from and sell to each other). Two planning styles: "
                "<b>strategic planning</b> (the centre allocates the resources and controls how the strategy is carried out) and <b>financial "
                "control</b> (each unit writes its own plan and is held strictly to its financial results, with high bonuses and little "
                "protection). Two levels: <b>implementation control</b> (after the fact: are we executing as planned?) and <b>strategy control</b> "
                "(ahead: is the strategy still valid?).",
                "Pick the centre by what the manager really controls. A plant manager controls costs, not prices: cost centre (cost per unit, "
                "defects). A sales unit that sets neither prices nor costs: revenue centre. A country subsidiary that sets prices and runs its own "
                "costs: profit centre (operating margin). A division that also decides investments: investment centre, measured by ROI = profit / "
                "capital employed; for example, €2.4m of profit on €30m of capital is an ROI of 8%, to compare with the cost of capital. Support "
                "units (HR, legal, IT) are discretionary expense centres, controlled on the growth of their annual budget.",
                "The Termoibérica trap: the subsidiaries were run like revenue centres (targets in units, 80% of the bonus on volume) although "
                "they set prices, so they were really profit centres measured on the wrong thing. Mexico discounted 30% to make the number: if "
                "variable cost is 75% of the list price (an illustrative figure), every extra unit sells at 70 what costs 75 and loses money; "
                "Mexico's margin is −8.5%. Chile's director refused orders he could not deliver in 12 weeks and was ranked last. The course "
                "names three pitfalls of targets: inappropriate measures (easy to count, not what matters), inappropriate levels (too high or too "
                "easy) and excessive internal competition (no reason to share). Fix: country profit centres paid on margin, service and "
                "installers certified.",
            ],
            trap="A KPI that is easy to measure (units, calls, accounts opened) is not necessarily the one that matters. Wells Fargo's retail bank "
                 "is the classic real case: aggressive cross-selling targets led staff to open millions of accounts customers had not asked for, "
                 "a scandal that broke in 2016. Always ask what behaviour the indicator will reward.",
            more='<div class="tbl"><table><thead><tr><th></th><th>Strategic planning</th><th>Financial control</th></tr></thead><tbody>'
                 "<tr><td>Who writes the plan</td><td>The centre, with strong central influence</td><td>Each business unit, negotiated with the centre</td></tr>"
                 "<tr><td>Resources</td><td>Allocated by the centre</td><td>Earned by the unit's results</td></tr>"
                 "<tr><td>Control</td><td>How the strategy is executed; accountability fairly relaxed</td><td>Financial results only; strict accountability</td></tr>"
                 "<tr><td>Managers</td><td>Less autonomy, more support</td><td>High autonomy, high bonuses, fired for poor results</td></tr>"
                 "<tr><td>Fits</td><td>Related businesses that share resources</td><td>A portfolio of unrelated businesses</td></tr>"
                 "</tbody></table></div>",
            sm=["Centres: cost, revenue, profit, investment (ROI), discretionary expense; measure each manager on what he or she controls.",
                "Target pitfalls: wrong measures, wrong levels, internal competition. Implementation control (after) vs strategy control (ahead).",
                "Termoibérica: 80% of bonus on units → 30% discounts in Mexico and a penalised Chile; fix: profit centres paid on margin + service + installers."],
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
            title="A scorecard and strategy map for Termoibérica's international business",
            kp="The <b>Balanced Scorecard</b> (cuadro de mando integral, Kaplan and Norton) translates the strategy into objectives, indicators, "
               "targets and actions in four perspectives: <b>financial</b>, <b>customer</b>, <b>internal processes</b> and <b>learning and "
               "growth</b>. The <b>strategy map</b> (mapa estratégico) links the objectives with cause-and-effect arrows from people and systems "
               "at the bottom to financial results at the top.",
            fig=fig_bsc(),
            ft="Strategy map: Termoibérica international, 2027",
            side=["Read bottom-up: each arrow says “if this improves, then that improves”.",
                  "Each box carries an indicator and a 2027 target, like a SMART objective (2.2.1).",
                  "The leading indicators at the bottom are what the old two-page report missed (10.6.1)."],
            figs=[dict(
                t="Baselines and gaps: each indicator worked out",
                fig=fig_baselines(),
                cap="Every indicator of the strategy map with its 2026 value worked from Exhibit 1, the 2027 target and the change it asks for.",
                side=["Each row works one indicator: its 2026 value from Exhibit 1, the target, and the change it asks for.",
                      "The margin abroad is weighted by sales; a simple average of the three margins would overstate the loss.",
                      "The share target (12.7%) replaces the 30% of the 2022 plan, which needed €82m abroad (9.1.1)."],
            )],
            cap="A strategy map for Termoibérica's international business: each box is an objective with its indicator, today's value and the "
                "2027 target; the arrows read “if this improves, then that improves”.",
            how=[
                "Build it from the bottom: what people and systems must learn (learning and growth) → which processes must excel (internal) → "
                "what customers must see (customer) → what results follow (financial). For each objective give one or two indicators, a numeric "
                "target with a date and the action that will move it: the four columns of the course (objective, indicator, target, action). "
                "Typical indicators: financial (revenue growth, margin, ROA, ROE, productivity), customer (share, acquisition, retention, "
                "satisfaction, customer profitability), processes (lead time, defects, share of sales from new products, development time), "
                "learning (staff satisfaction and retention, training, suggestions put into practice, information available).",
                "Termoibérica, international, 2027. Learning: certified installers abroad 57 → 300 (35 + 22 + 0 today), staff turnover in Mexico "
                "31% → 15%. Processes: lead time in Chile 12 → 4 weeks with a local spare-parts stock; a cooling-only range for Mexico by Q3. "
                "Customers: warranty claims in Mexico 4.8 → 2.0 per 100 units; repeat orders from installers. Financial: average discount 30% → "
                "10% or less; operating margin abroad −8.4% → 0% or better; sales €21m → €28m. The margin abroad is (12.4 × −8.5% + 6.1 × "
                "−3.2% + 2.5 × −21%) / 21.0 = −1.77 / 21.0 = −8.4%.",
                "Say what it corrects. Today's control looks at units and a two-page report of sales and margin: it rewards discounting and hides "
                "the drivers. The scorecard adds <b>leading</b> indicators (installers, lead time, claims) that move before the financial ones, so "
                "the board can see whether the company is building something that lasts, which the independent director could not. Tie the "
                "bonus to it (for example 40% margin, 30% service and claims, 30% installers certified) and set a kill rule per country, for "
                "example: change the entry mode or exit if the margin is still below −5% after eight quarters.",
            ],
            trap="A scorecard is not a list of KPIs in four boxes. Without targets, dates and cause-and-effect links it is a dashboard, not a "
                 "strategy. Keep it short (one or two objectives and two indicators per perspective) and make at least half of the indicators "
                 "leading, non-financial ones.",
            more='<div class="tbl"><table><thead><tr><th>Perspective</th><th>Objective</th><th>Indicators</th><th>Target 2027</th><th>Action</th></tr></thead><tbody>'
                 "<tr><td>Financial</td><td>Profitable growth abroad</td><td>International sales; operating margin abroad</td><td>€28m; ≥0%</td><td>Price floor, mix towards adapted range</td></tr>"
                 "<tr><td>Customer</td><td>Reliable product, fast service</td><td>Claims per 100 units; repeat orders</td><td>Mexico ≤2.0; ≥60%</td><td>Installer certification, service SLAs</td></tr>"
                 "<tr><td>Internal processes</td><td>Serve fast with a product that fits</td><td>Lead time; adapted range launched</td><td>Chile ≤4 weeks; Q3 2027</td><td>Spares stock in Santiago; cooling unit on the platform</td></tr>"
                 "<tr><td>Learning and growth</td><td>Skilled teams and networks</td><td>Certified installers abroad; staff turnover</td><td>300; Mexico ≤15%</td><td>Installer academy; country heads trained in Paterna</td></tr>"
                 "</tbody></table></div>",
            sm=["Four perspectives: financial, customer, internal processes, learning and growth; each objective with indicator, target and action.",
                "Strategy map: learning → processes → customers → financial, with cause-and-effect arrows.",
                "Termoibérica: installers 57 → 300, Chile lead time 12 → 4 weeks, claims 4.8 → 2.0, discount 30% → ≤10%, margin abroad −8.4% → ≥0."],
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
