"""Unit 9: going abroad, international strategy (module 9: Amazon in emerging markets; class case Termoibérica)."""
from svg import Svg, TONES, text_width

N = 9
TITLE = "Going abroad: international strategy"
SHORT = "International strategy"

INTRO = [
    "Module 9 of the course (case: Amazon in emerging markets) and the class case Termoibérica deal with the same decision: why go abroad, "
    "where, with which international strategy and how to enter. In the exam it usually carries the heaviest questions: explain the "
    "internationalisation matrix and place the company, compare entry modes, judge whether a country is worth it.",
    "The tools fit together in a sequence. Motives and risks say why (9.1); the matrix of cost pressure against local adaptation says which "
    "strategy (9.2); entry modes say how (9.3); CAGE measures how far each country really is (9.4); ADDING tests whether going abroad creates "
    "value (9.5); the regional view and the RATs and CATs tests say whether your capabilities travel (9.6).",
    "Your market-entry framework adds the numbers: market size and growth, competitors and their reaction, barriers and country risk, the "
    "company's resources and the economics of the decision (initial investment, payback, expected share), ending in the go-to-market choice: "
    "organic, partnership or joint venture, acquisition, or licence and franchise. Termoibérica is the running example: Mexico (acquisition), "
    "Chile (own subsidiary) and Morocco (50/50 joint venture).",
]

KEYWORDS = [
    ("Multinational (multinacional)", "a company that operates in two or more countries and manages them to maximise the profit of the group as a whole."),
    ("Pressure for cost reduction (presión por reducir costes)", "how hard price competition pushes for standard products, scale and cheap locations; the vertical axis of the matrix."),
    ("Pressure for local adaptation (presión por adaptación local)", "how much customers, standards, channels and governments require a different offer in each country; the horizontal axis."),
    ("Global vs multidomestic industry (industria global / multidoméstica)", "global when a firm's position in one country depends on its position in others; multidomestic when each country competes on its own."),
    ("Entry mode (modo de entrada)", "how the firm enters a country: export, licence or franchise, alliance or joint venture, wholly owned subsidiary."),
    ("Offshoring and outsourcing (deslocalización y externalización)", "moving an activity to another country, and contracting it out to another firm; the two can be combined."),
    ("CAGE", "cultural, administrative, geographic and economic distance between two countries."),
    ("ADDING", "six ways going abroad can create value: adding volume, decreasing costs, differentiating, improving industry attractiveness, normalising risk, generating knowledge."),
]

SM_BIG = dict(
    title="The international question in five moves",
    sm=[
        "<b>Why</b>: motives with a number (home share, price gap, concentration) and the risks of each country with their fix (9.1.1); ADDING tests the value (9.5.1).",
        "<b>Where</b>: market size and growth, discounted by CAGE distance (9.4.1); region by region before going global (9.6.1).",
        "<b>Which strategy</b>: place the industry and each country on cost pressure × local adaptation; name the strategy, what to standardise and what to adapt (9.2.1).",
        "<b>How to enter</b>: export, licence or franchise, joint venture or own subsidiary, compared on control, commitment, speed and risk, plus payback (9.3.1).",
        "<b>With what</b>: are your capabilities relevant, appropriable and transferable (RATs)? What do partners and acquisitions bring (CATs)? (9.6.1)",
    ],
    rule="Why → where → which strategy → how to enter → with what capabilities.",
)


def _tone(t):
    return TONES[t][0], TONES[t][1]


# ------------------------------------------------------------------ 9.1 motives and risks
def fig_motives():
    s = Svg(640, 332, "Termoibérica's motives to go abroad on the left and the four families of international risk with their fix on the right, "
                      "both feeding the 2022 plan in the centre; below, a currency shock in Mexico worked out.")
    s.text(104, 16, "Why go abroad", size=11.5, bold=True, color="green")
    s.text(536, 16, "What can go wrong, and the fix", size=11.5, bold=True, color="red")
    motives = [("Home market near its ceiling", "23% of Iberia; growth hangs on subsidies"),
               ("Price pressure at home", "Japanese and Chinese groups 20% cheaper"),
               ("Concentration risk", "Iberia = 192 / 213 = 90% of 2026 sales"),
               ("Location and learning", "assemble behind tariffs; learn cooling")]
    risks = [("Political", "unrest, arbitrary rules → diversify, local partners"),
             ("Economic", "counterfeits, piracy → protect IP and channel"),
             ("Currency", "peso, dirham vs euro → costs in local currency"),
             ("Management", "culture, language, income → local managers")]
    for i, (t, d) in enumerate(motives):
        y = 26 + i * 52
        s.box(14, y, 180, 46, d, tone="green", title=t, size=10, title_size=10.5)
        s.line(194, y + 23, 210, y + 23, color="green", sw=1.4)
    for i, (t, d) in enumerate(risks):
        y = 26 + i * 52
        s.box(446, y, 180, 46, d, tone="red", title=t, size=10, title_size=10.5)
        s.line(446, y + 23, 430, y + 23, color="red", sw=1.4)
    s.line(210, 49, 210, 205, color="green", sw=1.4)
    s.line(430, 49, 430, 205, color="red", sw=1.4)
    s.box(244, 98, 152, 58, "Plan 2022: 30% of revenue from outside Iberia by 2027", tone="solid_blue", size=11, bold=True)
    s.arrow(210, 127, 243, 127, color="green", sw=1.6)
    s.arrow(430, 127, 397, 127, color="red", sw=1.6)
    s.text(320, 178, "motives push, risks threaten:", size=10, color="muted", italic=True)
    s.text(320, 192, "go where the risks can be managed", size=10, color="muted", italic=True)
    # currency worked example
    s.line(14, 236, 626, 236, color="light")
    s.text(14, 252, "Currency risk, worked: Mexico", size=11, anchor="start", bold=True)
    s.box(14, 262, 140, 58, "Mexico sells **MXN 250m** a year", tone="grey", size=10.5)
    s.box(196, 258, 196, 28, "at 20 MXN/€ = **€12.5m**", tone="green", size=10.5)
    s.box(196, 296, 196, 28, "euro +15%: 23 MXN/€ = **€10.9m**", tone="red", size=10.5)
    s.line(154, 291, 174, 291, color="muted", sw=1.4)
    s.path("M174,291 L174,272 L195,272", color="muted", head="end")
    s.path("M174,291 L174,310 L195,310", color="muted", head="end")
    s.box(430, 258, 196, 66, "**−13%** in euros with the same customers. Fix: assemble or buy in pesos (a natural hedge).", tone="orange", size=10.5)
    s.arrow(392, 272, 429, 272, color="green")
    s.arrow(392, 310, 429, 310, color="red")
    return s.render()


def fig_offshore():
    s = Svg(640, 282, "Offshoring waterfall: a part that costs 100 euros at home is quoted at 70 abroad, but transport and tariffs (+8), "
                      "coordination (+5), extra inventory (+3), quality and IP protection (+4) and wage inflation (+5) bring it to 95.")
    base, sc, slot, x0, bw = 236, 1.9, 75, 26, 50

    def y(v):
        return base - v * sc
    cols = [("Home\ncost", 0, 100, "#576274", "€100"), ("Quoted\nabroad", 0, 70, "#2f5bd3", "€70"),
            ("Transport,\ntariffs", 70, 78, "#b03a3a", "+8"), ("Coordination,\ntravel", 78, 83, "#b03a3a", "+5"),
            ("Extra stock\n(lead time)", 83, 86, "#b03a3a", "+3"), ("Quality,\nIP protection", 86, 90, "#b03a3a", "+4"),
            ("Wage inflation\n(2 years)", 90, 95, "#b03a3a", "+5"), ("True\ncost", 0, 95, "#b8460f", "€95")]
    for i, (lab, lo, hi, c, val) in enumerate(cols):
        x = x0 + i * slot
        s.rect(x, y(hi), bw, (hi - lo) * sc, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + bw / 2, y(hi) - 6, val, size=11, bold=True, color="red" if val.startswith("+") else "fg")
        if 1 <= i <= 6:
            s.line(x + bw, y(hi), x + slot, y(hi), color="muted", dash="3 2")
        for j, ln in enumerate(lab.split("\n")):
            s.text(x + bw / 2, base + 15 + j * 12, ln, size=9.5, color="muted")
    s.line(x0 - 6, base, x0 + 7 * slot + bw + 6, base, color="muted")
    s.text(232, 22, "Visible saving: 100 → 70 = 30%.", size=11, color="blue", bold=True, anchor="start")
    s.text(232, 38, "Real saving after hidden costs: 100 → 95 = 5%.", size=11, color="orange", bold=True, anchor="start")
    return s.render()


def mini_motives():
    s = Svg(200, 110, "A balance with motives on the heavier left pan and risks on the right pan.")
    s.polygon([(100, 50), (88, 96), (112, 96)], fill="light", stroke="muted")
    s.line(30, 58, 170, 42, color="fg", sw=2.2)
    s.line(30, 58, 30, 70, color="muted")
    s.line(170, 42, 170, 54, color="muted")
    s.path("M8,70 Q30,86 52,70 Z", color="green", fill="green_s", sw=1.4)
    s.path("M148,54 Q170,70 192,54 Z", color="red", fill="red_s", sw=1.4)
    s.text(30, 100, "motives", size=10, color="green", bold=True)
    s.text(170, 84, "risks", size=10, color="red", bold=True)
    s.text(6, 22, "scale, cost,", size=9, color="green", anchor="start")
    s.text(6, 33, "risk spreading", size=9, color="green", anchor="start")
    s.text(196, 12, "political,", size=9, color="red", anchor="end")
    s.text(196, 23, "currency, culture", size=9, color="red", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 9.2 matrix
def fig_matrix():
    s = Svg(640, 366, "Internationalisation matrix: pressure for cost reduction against pressure for local adaptation, with global "
                      "standardisation, transnational, international and multidomestic quadrants. Mexico and Morocco sit high on both "
                      "pressures, Chile in the middle; Termoibérica's de facto international strategy moves to transnational in 2027.")
    X0, Y0, W, H = 92, 24, 316, 300
    # neutral quadrants are drawn as a frame of lines; only the two quadrants the move connects are filled
    s.line(X0, Y0, X0 + W, Y0, color="line", sw=1)
    s.line(X0 + W, Y0, X0 + W, Y0 + H, color="line", sw=1)
    s.line(X0, Y0 + H, X0 + W, Y0 + H, color="line", sw=1)
    s.line(X0, Y0, X0, Y0 + H, color="line", sw=1)
    s.line(X0 + W / 2, Y0, X0 + W / 2, Y0 + H, color="line", sw=1)
    s.line(X0, Y0 + H / 2, X0 + W, Y0 + H / 2, color="line", sw=1)
    for c, r, f, st in [(1, 0, "green_s", "green"), (0, 1, "orange_s", "orange")]:
        s.rect(X0 + c * W / 2, Y0 + r * H / 2, W / 2, H / 2, fill=f, stroke=st, rx=0, sw=1)
    s.text(X0 + 8, Y0 + 18, "Global standardisation", size=11, anchor="start", bold=True)
    s.text(X0 + 8, Y0 + 32, "pharma, chips, Lenovo", size=9.5, anchor="start", color="muted")
    s.text(X0 + W / 2 + 8, Y0 + 18, "Transnational", size=11, anchor="start", bold=True, color="green")
    s.text(X0 + W / 2 + 8, Y0 + 32, "ABB, P&G", size=9.5, anchor="start", color="muted")
    s.text(X0 + 8, Y0 + H - 22, "International", size=11, anchor="start", bold=True, color="orange")
    s.text(X0 + 8, Y0 + H - 8, "Ikea, Rolex, Starbucks", size=9.5, anchor="start", color="muted")
    s.text(X0 + W - 8, Y0 + H - 22, "Multidomestic", size=11, anchor="end", bold=True)
    s.text(X0 + W - 8, Y0 + H - 8, "Nestlé, Unilever, Philips", size=9.5, anchor="end", color="muted")

    def pt(local, cost):
        return X0 + local / 5 * W, Y0 + H - cost / 5 * H
    for name, lv, cv in [("Mexico", 4.1, 4.6), ("Morocco", 3.7, 3.9), ("Chile", 2.5, 2.5)]:
        x, y = pt(lv, cv)
        s.circle(x, y, 6.5, fill="#17202e", stroke="#ffffff", sw=1.5)
        if name == "Chile":
            s.text(x + 10, y - 8, name, size=10.5, anchor="start", bold=True)
        else:
            s.text(x + 10, y + 4, name, size=10.5, anchor="start", bold=True)
    s.pill(171, 237, "Termoibérica 2024–26", tone="orange", size=10, anchor="middle")
    s.pill(X0 + W / 2 + 4, 119, "2027: transnational", tone="solid_green", size=10)
    # the move ends 1 px short of the transnational quadrant; the pill sits just inside it
    s.path("M171,236 L171,128.5 L%s,128.5" % (X0 + W / 2 - 1), color="green", sw=1.8, head="end")
    s.text(178, 204, "replicated\nSpain", size=9.5, anchor="start", color="orange", italic=True)
    # axes
    s.arrow(40, Y0 + H, 40, Y0, color="muted", sw=1.2)
    s.vtext(26, Y0 + H / 2, "Pressure for cost reduction", size=11)
    s.text(X0 - 6, Y0 + 10, "high", size=10, anchor="end", color="muted")
    s.text(X0 - 6, Y0 + H - 2, "low", size=10, anchor="end", color="muted")
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0, Y0 + H + 30, "low", size=10, anchor="start", color="muted")
    s.text(X0 + W, Y0 + H + 30, "high", size=10, anchor="end", color="muted")
    s.text(X0 + W / 2, Y0 + H + 32, "Pressure for local adaptation", size=11, bold=True)
    # evidence panel
    rx, rw = 426, 204
    s.text(rx + rw / 2, 18, "Case evidence", size=11.5, bold=True)
    s.box(rx, 28, rw, 70, "Cost: Asian rivals 35% cheaper, made in the region. Adapt: 127 V / 60 Hz grid, NOM certificate, demand for cooling.",
          tone="white", title="Mexico: 52% of plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 104, rw, 70, "Cost: high tariffs on finished units. Adapt: partner wants a budget range; price-sensitive buyers.",
          tone="white", title="Morocco: 28% of plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 180, rw, 58, "Medium on both: strict efficiency rules, product fits cold winters; service gaps.",
          tone="white", title="Chile: 68% of plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 246, rw, 92, "Standardise the component platform, brand, quality and installer programme; adapt range, assembly and service country by country.",
          tone="green", title="Recommendation from 2027", size=10, title_size=10.5, align="start")
    return s.render()


def fig_industries():
    s = Svg(640, 292, "Global versus multidomestic industries: supply structure against market accessibility. Aircraft, shipbuilding and cars "
                      "are global; law firms, tax advice, restaurants and packaged food are multidomestic; heat pumps sit in between.")
    X0, Y0, W, H = 70, 18, 360, 222
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    # the two zones are unstroked triangles: drawn as paths so the label check uses the real diagonal, not a bounding box
    s.path("M%s,%s L%s,%s L%s,%s Z" % (X0, Y0 + H, X0, Y0 + H * 0.3, X0 + W * 0.62, Y0 + H), color="none", fill="orange_s", sw=0)
    s.path("M%s,%s L%s,%s L%s,%s Z" % (X0 + W, Y0, X0 + W * 0.38, Y0, X0 + W, Y0 + H * 0.7), color="none", fill="blue_s", sw=0)

    def pt(a, b):
        return X0 + a / 5 * W, Y0 + H - b / 5 * H
    pts = [("Aircraft", 4.6, 4.7, "end"), ("Shipbuilding", 4.0, 4.2, "end"), ("Cars", 3.6, 3.7, "end"),
           ("Heat pumps (the case)", 2.6, 3.0, "end"), ("Law firms", 0.8, 2.0, "start"), ("Packaged food", 1.6, 1.4, "start"),
           ("Tax advice", 0.5, 1.0, "start"), ("Restaurants", 1.1, 0.6, "start")]
    for name, a, b, side in pts:
        x, y = pt(a, b)
        c = "#2f5bd3" if a + b > 6 else ("#b8460f" if a + b < 4 else "#17202e")
        s.circle(x, y, 5.5, fill=c, stroke="#ffffff", sw=1.4)
        s.text(x + (9 if side == "start" else -9), y + 4, name, size=10, anchor=side, bold=name.startswith("Heat"))
    s.arrow(X0, Y0 + H + 12, X0 + W, Y0 + H + 12, color="muted", sw=1.2)
    s.text(X0, Y0 + H + 26, "difficult", size=10, anchor="start", color="muted")
    s.text(X0 + W, Y0 + H + 26, "easy", size=10, anchor="end", color="muted")
    s.text(X0 + W / 2, Y0 + H + 42, "B. Market accessibility (barriers, similar demand)", size=10.5, bold=True)
    s.arrow(52, Y0 + H, 52, Y0, color="muted", sw=1.2)
    s.vtext(38, Y0 + H / 2, "A. Supply structure: national → global", size=10.5)
    rx = 452
    s.box(rx, 18, 178, 92, "Few large rivals, and world supply concentrated in a few countries: the more of both, the more global.",
          tone="blue", title="A. Supply structure", size=10, align="start")
    s.box(rx, 118, 178, 92, "Low barriers to enter each country and similar tastes across countries: the more of both, the more global.",
          tone="blue", title="B. Market accessibility", size=10, align="start")
    s.legend(rx, 232, [("blue", "global industry")], size=10)
    s.text(rx, 248, "→ global or transnational strategy", size=9.5, anchor="start", color="muted")
    s.legend(rx, 268, [("orange", "multidomestic industry")], size=10)
    s.text(rx, 284, "→ multidomestic strategy", size=9.5, anchor="start", color="muted")
    return s.render()


def mini_matrix():
    s = Svg(200, 110, "Two crossing arrows for cost pressure and local adaptation with the letters G, T, I and M in the quadrants and a curved arrow from I to T.")
    s.arrow(100, 104, 100, 6, color="muted", sw=1.3)
    s.arrow(24, 56, 192, 56, color="muted", sw=1.3)
    s.text(106, 14, "cost", size=9, color="muted", anchor="start")
    s.text(190, 68, "adaptation", size=9, color="muted", anchor="end")
    for x, y, t, c in [(58, 34, "Global", "fg"), (146, 34, "Transnat.", "green"), (58, 86, "International", "orange"), (146, 92, "Multidom.", "fg")]:
        s.text(x, y, t, size=9.5, color=c, bold=True)
    s.path("M62,76 Q66,44 118,30", color="green", sw=1.6, head="end", dash="4 2")
    return s.render()


# ------------------------------------------------------------------ 9.3 entry modes
def fig_entry():
    s = Svg(640, 372, "Entry modes as a staircase of ownership and control against investment and risk: exporting, licensing, franchising, "
                      "strategic alliance, joint venture, own subsidiary greenfield and acquisition, with Termoibérica's three entries highlighted.")
    steps = [("Exporting", "Martín Códax wines", "grey"), ("Licensing", "patents, brands", "grey"),
             ("Franchising", "McDonald's", "grey"), ("Strategic alliance", "McDonald's + Coca-Cola", "grey"),
             ("Joint venture", "Morocco 50/50 (case)", "orange")]
    for i, (t, ex, tone) in enumerate(steps):
        x, y = 34 + i * 86, 296 - i * 46
        s.box(x, y, 124, 40, ex, tone=tone, title=t, size=9.5, title_size=10.5)
    s.box(464, 66, 166, 40, "Chile (case)", tone="orange", title="Own subsidiary: greenfield", size=9.5, title_size=10.5)
    s.box(464, 20, 166, 40, "Mexico (case)", tone="orange", title="Own subsidiary: acquisition", size=9.5, title_size=10.5)
    s.box(196, 20, 222, 40, "Bought 100% of a distributor for €11m: fastest, but the product did not fit.", tone="white", size=9.5, align="start")
    s.arrow(418, 40, 463, 40, color="orange", sw=1.4)
    s.box(196, 66, 222, 40, "Built from scratch: full control, slow; 12-week deliveries and no spare parts.", tone="white", size=9.5, align="start")
    s.arrow(418, 86, 463, 86, color="orange", sw=1.4)
    s.box(430, 176, 200, 52, "Partner brings plant, permits and network; shared control broke over brand and quality.", tone="white", size=9.5, align="start")
    s.arrow(470, 175, 470, 153, color="orange", sw=1.4)
    s.box(430, 246, 200, 50, "Speed: acquisition fastest, greenfield slowest; partners sit in between.", tone="grey", size=9.5, align="start")
    s.arrow(10, 340, 10, 20, color="muted", sw=1.2)
    s.vtext(27, 180, "Investment and risk", size=11)
    s.arrow(34, 350, 630, 350, color="muted", sw=1.2)
    s.text(332, 366, "Ownership and control →", size=11, bold=True)
    return s.render()


def fig_entry_compare():
    s = Svg(640, 244, "Termoibérica's three entries rated on control, commitment, speed, risk and local know-how, with a verdict for each: "
                      "Mexico keep and adapt the range, Chile fix service, Morocco renegotiate the joint venture.")
    cols = ["Control", "Commitment", "Speed", "Risk", "Know-how"]
    x0, cw, gap = 146, 62, 4
    for k, c in enumerate(cols):
        s.text(x0 + k * (cw + gap) + cw / 2, 30, c, size=10, bold=True, color="muted")
    s.text(556, 30, "Verdict", size=10, bold=True, color="muted")
    rows = [("Mexico", "acquisition, €11m", ["High", "High", "High", "High", "High"], "orange",
             "Right mode, wrong product: keep it and add a cooling-only range."),
            ("Chile", "own subsidiary", ["High", "Medium", "Low", "Medium", "Low"], "green",
             "Right mode; fix service: local parts stock and a local manager."),
            ("Morocco", "joint venture 50/50", ["Low", "Medium", "Medium", "Medium", "High"], "red",
             "Renegotiate: license a budget brand to the partner, or buy him out.")]
    tone_of = {"High": "solid_blue", "Medium": "blue", "Low": "white"}
    for i, (c, m, rates, vt, verdict) in enumerate(rows):
        y = 42 + i * 64
        s.box(14, y, 126, 56, m, tone="grey", title=c, size=10, title_size=11.5)
        for k, r in enumerate(rates):
            s.box(x0 + k * (cw + gap), y, cw, 56, r, tone=tone_of[r], size=10.5, bold=r == "High")
        s.box(482, y, 148, 56, verdict, tone=vt, size=9.5, align="start")
    s.text(14, 238, "Control, commitment and risk rise together; speed and local know-how decide between modes with similar control.",
           size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


def mini_entry():
    s = Svg(200, 110, "Four rising bars: export, licence, joint venture, own subsidiary; more control means more risk.")
    for i, (t, h) in enumerate([("export", 16), ("licence", 32), ("JV", 50), ("own", 70)]):
        x = 18 + i * 44
        s.rect(x, 88 - h, 34, h, fill="#2f5bd3", stroke="#2f5bd3", rx=3, opacity=0.35 + 0.18 * i)
        s.text(x + 17, 101, t, size=9, color="fg")
    s.text(10, 14, "more control = more", size=9.5, color="muted", anchor="start")
    s.text(10, 26, "money and risk", size=9.5, color="muted", anchor="start")
    s.line(8, 88, 192, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.4 CAGE
def fig_cage():
    s = Svg(640, 352, "CAGE distance from Spain to Mexico, Chile and Morocco on the cultural, administrative, geographic and economic "
                      "dimensions, coloured low, medium or high, with case evidence; right, the industries each distance hurts most.")
    cols = ["Spain → Mexico", "Spain → Chile", "Spain → Morocco"]
    cx = [124, 246, 368]
    for x, c in zip(cx, cols):
        s.text(x + 58, 28, c, size=10.5, bold=True)
    s.text(561, 28, "Hurts most", size=10.5, bold=True, color="muted")
    rows = [
        ("C", "Cultural", [("Low", "shared language; buyers want price and lead time"), ("Low", "shared language; installers used to other brands"),
                           ("High", "Arabic and French; a family partner with other norms")],
         "language and identity: TV, food, wine"),
        ("A", "Administrative", [("Medium", "NOM certificate took nine months"), ("Low", "strict efficiency rules, units approved"),
                                 ("Medium", "high tariffs on finished units, low on parts")],
         "goods states see as strategic: energy, telecoms, aerospace"),
        ("G", "Geographic", [("High", "over 9,000 km, six hours' time gap, hot climate"), ("High", "over 10,000 km, 12-week deliveries"),
                             ("Low", "two hours' flight from Valencia")],
         "low value per kg, fragile, needs service: cement, glass"),
        ("E", "Economic", [("Medium", "127 V / 60 Hz grid; no subsidies"), ("Low", "highest income of the three"),
                           ("High", "lower incomes, price-sensitive buyers")],
         "income-driven demand or labour cost: cars, textiles"),
    ]
    tone = {"Low": "green", "Medium": "orange", "High": "red"}
    for i, (l, name, cells, hurt) in enumerate(rows):
        y = 40 + i * 64
        s.box(14, y, 104, 58, name, tone="solid_blue", title=l, size=10, title_size=16)
        for x, (lv, ev) in zip(cx, cells):
            s.box(x, y, 116, 58, ev, tone=tone[lv], title=lv, size=9.5, title_size=10)
        s.box(492, y, 138, 58, hurt, tone="white", size=9.5, align="start")
    s.box(14, 304, 616, 40, "Geographic distance in euros: Chile's lead time is 12 weeks against 2 in Spain, so 10 extra weeks × €6.1m / 52 = "
          "**€1.2m** of stock tied up in transit, before the sales lost for lack of spare parts.", tone="grey", size=10.5, align="start")
    return s.render()


def mini_cage():
    s = Svg(200, 110, "Four bars for Spain to Morocco: cultural high, administrative medium, geographic low, economic high.")
    s.text(100, 14, "Spain → Morocco", size=9.5, bold=True)
    for i, (l, h, c) in enumerate([("C", 60, "#b03a3a"), ("A", 36, "#b8460f"), ("G", 14, "#1f7a4d"), ("E", 54, "#b03a3a")]):
        x = 30 + i * 38
        s.rect(x, 88 - h, 28, h, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 14, 102, l, size=10.5, bold=True)
    s.line(22, 88, 178, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.5 ADDING
def fig_adding():
    s = Svg(640, 356, "ADDING scorecard: each lever moves one term of the value equation; Ikea, the course example, scores high on adding "
                      "volume, decreasing costs and differentiating; Termoibérica in 2026 scores low on most letters except generating knowledge.")
    terms = [("Value =", None), ("Volume", "#2f5bd3"), ("× (", None), ("WTP", "#1f7a4d"), ("−", None), ("Cost", "#b8460f"), (")", None),
             ("± risk", "#b03a3a"), ("+ knowledge", "#6b3fb3")]
    x = 92
    for t, c in terms:
        if c:
            w = text_width(t, 12, True) + 18
            s.rect(x, 14, w, 26, fill=c, stroke=c, rx=13)
            s.text(x + w / 2, 31.5, t, size=12, color="#ffffff", bold=True)
        else:
            w = len(t) * 7 + 8
            s.text(x + w / 2, 31.5, t, size=13, bold=True)
        x += w + 6
    s.text(320, 58, "Value created abroad: each letter moves one term", size=10, color="muted", italic=True)
    hx = [14, 176, 262, 446]
    for x, h in zip(hx, ["Lever", "Moves", "Ikea (course)", "Termoibérica 2026"]):
        s.text(x, 82, h, size=10.5, anchor="start", bold=True, color="muted")
    rows = [("A", "Adding volume", "Volume", "#2f5bd3", 4, "model earns above-normal margins", 2, "+€21m (+11%), but −€1.8m loss"),
            ("D", "Decreasing costs", "Cost", "#b8460f", 5, "scale in design, sourcing, logistics", 1, "no shared sourcing; adapting adds cost"),
            ("D", "Differentiating", "WTP", "#1f7a4d", 4, "“Swedishness” sells abroad", 2, "installer network not transferred"),
            ("I", "Improving industry", "Margin", "#17202e", 1, "fragmented industry, little change", 1, "small player vs Asian groups"),
            ("N", "Normalising risk", "Risk", "#b03a3a", 2, "somewhat, not critical", 1, "Iberia still 90% of sales"),
            ("G", "Generating knowledge", "Knowledge", "#6b3fb3", 2, "some; could be more", 3, "cooling know-how from Mexico")]
    for i, (l, name, mv, c, ik, ikt, tb, tbt) in enumerate(rows):
        y = 90 + i * 43
        s.rect(10, y, 620, 38, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(24, y + 26, l, size=18, bold=True, color=c)
        s.text(44, y + 23, name, size=10.5, anchor="start", bold=True)
        s.pill(176, y + 9, mv, tone="white", size=10, h=20)
        for k in range(5):
            s.circle(270 + k * 13, y + 12, 4.5, fill=c if k < ik else "white", stroke=c, sw=1.2)
        s.text(262, y + 31, ikt, size=9.5, anchor="start", color="muted")
        for k in range(5):
            s.circle(454 + k * 13, y + 12, 4.5, fill=c if k < tb else "white", stroke=c, sw=1.2)
        s.text(446, y + 31, tbt, size=9.5, anchor="start", color="fg")
    return s.render()


def mini_adding():
    s = Svg(200, 110, "Six letter tiles A D D I N G; under A a warning that volume is not value.")
    for k, l in enumerate("ADDING"):
        x = 10 + k * 31
        s.rect(x, 22, 27, 34, fill="#2f5bd3" if k else "#b8460f", stroke="#2f5bd3" if k else "#b8460f", rx=4, opacity=0.9)
        s.text(x + 13.5, 45, l, size=14, color="#ffffff", bold=True)
    s.text(23, 74, "volume ≠ value", size=9.5, color="orange", bold=True, anchor="start")
    s.text(100, 96, "six ways abroad can pay", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.6 regional, RATs and CATs
def fig_rats():
    s = Svg(640, 344, "RATs test for three capabilities Termoibérica takes abroad and CATs test for two capabilities it obtained abroad, "
                      "with yes, partly or no for each criterion and the action each result calls for.")
    cx = [242, 312, 382]
    cw = 66

    def head(y, title, cols, arrow_txt):
        s.rect(10, y, 620, 28, fill="#2f5bd3", stroke="#2f5bd3", rx=5)
        s.text(18, y + 18, title, size=11, color="#ffffff", bold=True, anchor="start")
        for x, c in zip(cx, cols):
            s.text(x + cw / 2, y + 18, c, size=9.5, color="#ffffff", bold=True)
        s.text(542, y + 18, arrow_txt, size=10, color="#ffffff", bold=True)

    def row(y, cap, sub, marks, action, atone):
        s.box(14, y, 222, 40, sub, tone="none", title=cap, size=9.5, title_size=10.5, align="start")
        mk = {"yes": "green", "no": "red", "part": "orange"}
        for x, m in zip(cx, marks):
            s.pill(x + cw / 2, y + 11, m, tone=mk[m], size=10, anchor="middle")
        s.box(454, y + 2, 176, 36, action, tone=atone, size=9.5, align="start")
        s.line(14, y + 44, 630, y + 44, color="light")

    head(10, "RATs: what it takes abroad", ["Relevant?", "Appropriable?", "Transferable?"], "Iberia → abroad")
    row(44, "Heating engineering", "relevant in Chile, not in cooling-led Mexico", ["part", "yes", "yes"],
        "Transfer to Chile; design a cooling unit for Mexico", "blue")
    row(92, "Installer network (1,400)", "trained and loyal over decades", ["yes", "yes", "no"],
        "Rebuild locally: 35, 22 and 0 certified abroad today", "orange")
    row(140, "Brand and quality standard", "partner wants a budget brand", ["yes", "part", "yes"],
        "Protect: second brand for a budget range", "blue")
    head(194, "CATs: what it got abroad", ["Complement.?", "Appropriable?", "Transferable?"], "abroad → group")
    row(228, "Developers' network (Mexico)", "bought with Climas del Norte", ["yes", "part", "no"],
        "Secure: retain the team (31% turnover) and the owner", "orange")
    row(276, "Plant and permits (Morocco)", "belong to the JV partner", ["yes", "no", "part"],
        "Renegotiate the JV or license the budget range", "red")
    s.text(14, 336, "Fails transferable → rebuild locally; fails appropriable → profits leak to partners or copycats; fails relevant → adapt.",
           size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


def fig_regional():
    s = Svg(640, 300, "Termoibérica's markets in three bands of distance from Iberia: Morocco and France near, Italy and Germany in the same "
                      "bloc, Mexico and Chile in another region; right, trade blocs and the case for building one region at a time.")
    bands = [(14, 92, "green", "Near", "2 to 3 hours away"), (112, 92, "blue", "Same bloc", "EU single market"),
             (210, 108, "orange", "Other region", "shared language, far")]
    for x, w, tone, t, sub in bands:
        f, st = _tone(tone)
        s.rect(x, 14, w, 212, fill=f, stroke=st, rx=6, sw=1)
        s.text(x + w / 2, 32, t, size=11, bold=True, color=tone)
        s.text(x + w / 2, 46, sub, size=9, color="muted")
    s.box(20, 58, 80, 70, "JV; €2.5m in 2026", tone="solid_orange", title="Morocco", size=9.5, title_size=10.5)
    s.box(20, 138, 80, 48, "not entered", tone="white", title="France", size=9.5, title_size=10.5)
    s.box(118, 58, 80, 70, "not entered; no tariffs, same rules", tone="white", title="Italy, Germany", size=9.5, title_size=10.5)
    s.box(216, 58, 96, 70, "acquisition; over 9,000 km; €12.4m", tone="solid_orange", title="Mexico", size=9.5, title_size=10.5)
    s.box(216, 138, 96, 70, "subsidiary; over 10,000 km; €6.1m", tone="solid_orange", title="Chile", size=9.5, title_size=10.5)
    s.arrow(14, 246, 318, 246, color="muted", sw=1.4)
    s.text(166, 264, "more distance: higher cost to serve and manage", size=9.5, color="muted", italic=True)
    s.text(14, 284, "filled = markets entered from Iberia", size=9.5, color="muted", anchor="start")
    rx = 336
    s.box(rx, 14, 294, 82, "Trade blocs cut tariffs and align rules inside a region: the EU single market, USMCA (Mexico, US, Canada), "
          "Mercosur, ASEAN and the Pacific Alliance (Chile, Colombia, Mexico, Peru).", tone="blue", title="Distance still matters", size=10, align="start")
    s.box(rx, 104, 294, 66, "Three distant markets at once in 2024, run part-time from Paterna: management stretched, no regional scale.",
          tone="orange", title="Termoibérica", size=10, align="start")
    s.box(rx, 178, 294, 108, "One region at a time: fix Morocco as near-shore assembly for Iberia and North Africa; make Mexico the hub for "
          "North America once a cooling range exists; keep Chile as a service-led bridgehead.", tone="green", title="Build regional scale first",
          size=10, align="start")
    return s.render()


def mini_regional():
    s = Svg(200, 110, "Three regions as circles; most dots, the firm's sales, sit in the home region.")
    s.circle(60, 48, 34, fill="blue_s", stroke="blue")
    s.circle(150, 32, 23, fill="white", stroke="line")
    s.circle(152, 84, 18, fill="white", stroke="line")
    for x, y in [(46, 36), (62, 28), (74, 44), (52, 56), (66, 64), (40, 50), (78, 30)]:
        s.circle(x, y, 3, tone="solid_blue")
    s.circle(150, 44, 3, tone="solid_blue")
    s.text(60, 100, "home region", size=9.5, color="blue", bold=True)
    s.text(150, 32, "Americas", size=8.5, color="muted")
    s.text(152, 87, "Asia", size=8.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ backup slides (figs)
def fig_target30():
    """9.1: how far the 2022 target was, worked from Exhibit 1."""
    s = Svg(640, 304, "The 30% target worked out: with Iberia at 192 million euros, 30% abroad needs 82.3 million euros of foreign sales, "
                      "3.9 times the 21 million sold in 2026; stacked bars compare 2026 actual, 2026 plan and the 30% target.")
    s.box(14, 12, 190, 92, "Iberia **€192m**; abroad **€21.0m** (Mexico 12.4, Chile 6.1, Morocco 2.5); share abroad 21 / 213 = **9.9%**",
          tone="grey", title="Inputs (Exhibit 1, 2026)", size=10, align="start", pad=12)
    s.arrow(204, 58, 227, 58, color="muted", sw=1.4)
    s.box(228, 12, 190, 92, "share abroad = X / (Iberia + X) = 30%, so X = 0.30 × 192 / 0.70",
          tone="blue", title="Formula (Iberia held flat)", size=10, align="start", pad=12)
    s.arrow(418, 58, 441, 58, color="muted", sw=1.4)
    s.box(442, 12, 184, 92, "X = **€82.3m** abroad in 2027: 3.9 × the €21m of 2026, or +€61m in one year",
          tone="orange", title="Result", size=10, align="start", pad=12)
    s.text(14, 128, "Group revenue split (€m)", size=10.5, anchor="start", bold=True, color="muted")
    sc, x0 = 1.5, 124
    bars = [("2026 actual", 192, 21.0, "21", "abroad 9.9%", "blue"),
            ("2026 plan", 190, 42.0, "42", "abroad 18.1%", "blue"),
            ("2027 at 30%", 192, 82.3, "82.3", "abroad 30%", "orange")]
    for i, (lab, ib, ab, abt, share, c) in enumerate(bars):
        y = 138 + i * 32
        s.text(x0 - 8, y + 11, lab, size=10.5, anchor="end", valign="middle")
        s.rect(x0, y, ib * sc, 22, fill="#576274", stroke="#576274", rx=2, opacity=0.8)
        s.text(x0 + ib * sc / 2, y + 11, "Iberia %g" % ib, size=10, color="#ffffff", bold=True, valign="middle")
        col = "#2f5bd3" if c == "blue" else "#b8460f"
        s.rect(x0 + ib * sc, y, ab * sc, 22, fill=col, stroke=col, rx=2, opacity=0.9)
        s.text(x0 + ib * sc + ab * sc / 2, y + 11, abt, size=10, color="#ffffff", bold=True, valign="middle")
        s.text(x0 + (ib + ab) * sc + 8, y + 11, share, size=10.5, anchor="start", valign="middle", bold=True,
               color="orange" if c == "orange" else "fg")
    s.box(14, 244, 612, 52, "**What it means**: the motive was sound (90% of sales in one region), but the target asked for\n"
                            "almost four times the sales abroad in one year. A credible target comes from what execution can\n"
                            "deliver: €28m in 2027, 28 / (192 + 28) = 12.7% of the group.", tone="green", size=10, align="start", pad=16)
    return s.render()


def fig_split():
    """9.2: the transnational split, activity by activity."""
    s = Svg(640, 334, "Transnational strategy for Termoibérica, value-chain activity by activity: platform, brand, quality floor and installer "
                      "programme are standardised at head office; sourcing sits in between; assembly, range, price, channel and service are "
                      "adapted in each country.")
    TX0, TX1 = 204, 412
    s.text(14, 20, "Activity (value chain)", size=10.5, anchor="start", bold=True, color="muted")
    s.text(TX0, 20, "Standardise at HQ", size=10.5, anchor="start", bold=True, color="blue")
    s.text(TX1, 20, "Adapt locally", size=10.5, anchor="end", bold=True, color="orange")
    s.text(428, 20, "Termoibérica from 2027", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("Platform (technology)", 0.06, "one platform: compressor, exchanger, controls"),
            ("Brand, quality floor", 0.12, "one brand and one minimum standard everywhere"),
            ("Installer programme", 0.24, "one design; certified locally (57 today)"),
            ("Component sourcing", 0.5, "shared parts bought centrally; regional suppliers for Mexico"),
            ("Assembly", 0.74, "Paterna, plus local assembly in Morocco behind tariffs"),
            ("Service and spares", 0.82, "spares in Santiago: lead time 12 → 4 wk"),
            ("Product range", 0.88, "cooling-only unit for Mexico; budget range in Morocco"),
            ("Price and channel", 0.94, "developers in Mexico, installers in Chile, households in Morocco")]
    for i, (act, p, ev) in enumerate(rows):
        y = 30 + i * 34
        s.rect(10, y, 620, 30, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(18, y + 15, act, size=10.5, anchor="start", bold=True, valign="middle")
        s.line(TX0, y + 15, TX1, y + 15, color="line", sw=1.4)
        s.line(TX0, y + 10, TX0, y + 20, color="line", sw=1.2)
        s.line(TX1, y + 10, TX1, y + 20, color="line", sw=1.2)
        s.line((TX0 + TX1) / 2, y + 12, (TX0 + TX1) / 2, y + 18, color="line", sw=1)
        cx = TX0 + p * (TX1 - TX0)
        fill = "#2f5bd3" if p < 0.4 else ("#b8460f" if p > 0.6 else "#6b3fb3")
        s.circle(cx, y + 15, 6.5, fill=fill, stroke="#ffffff", sw=1.5)
        txt = ev if text_width(ev, 9.5) < 194 else _wrap2(ev, 194, 9.5)
        s.text(428, y + 15, txt, size=9.5, anchor="start", valign="middle", color="fg", lh=1.15)
    s.text(320, 322, "Transnational is not the middle on every row: it is both ends at once, chosen activity by activity.",
           size=10.5, color="green", bold=True)
    return s.render()


def _wrap2(t, width, size):
    """Split a short note into at most two lines that fit width."""
    words, a = t.split(" "), ""
    for k, w in enumerate(words):
        cand = (a + " " + w).strip()
        if text_width(cand, size) > width:
            return a + "\n" + " ".join(words[k:])
        a = cand
    return a


def fig_payback():
    """9.3: Mexico's acquisition, payback worked."""
    s = Svg(640, 272, "Cumulative profit from Mexico after paying 11 million euros: on the plan (24 million euros of sales at 8%) it pays back "
                      "in 5.7 years; at the 2026 margin of minus 8.5% on 12.4 million it never pays back.")
    X0, X1, Y0, Y1 = 62, 392, 14, 240
    per = (X1 - X0) / 8

    def Y(v):
        return 60 - v * 9
    s.line(X0, Y1, X1, Y1, color="light", sw=1)
    s.line(X0, Y0, X0, Y1, color="muted", sw=1.2)
    s.line(X0, Y(0), X1, Y(0), color="muted", sw=1.2)
    for v, t in [(5, "+€5m"), (0, "0"), (-11, "−€11m"), (-20, "−€20m")]:
        s.line(X0 - 4, Y(v), X0, Y(v), color="muted", sw=1)
        s.text(X0 - 7, Y(v), t, size=10, anchor="end", valign="middle", color="muted")
    for k in range(9):
        s.text(X0 + k * per, 253, str(k), size=10, color="muted")
    s.text((X0 + X1) / 2, 268, "years after the purchase", size=10, color="muted")
    s.line(X0, Y(-11), X1, Y(-11 + 1.92 * 8), color="green", sw=2.2)
    s.line(X0, Y(-11), X1, Y(-11 - 1.054 * 8), color="red", sw=2.2)
    pb = 11 / 1.92
    px = X0 + pb * per
    s.line(px, Y(0), px, Y1, color="green", sw=1, dash="3 3")
    s.circle(px, Y(0), 4.5, fill="#1f7a4d", stroke="#ffffff", sw=1.2)
    s.text(px - 8, Y(0) - 9, "payback 5.7 years", size=10.5, anchor="end", bold=True, color="green")
    s.circle(X0, Y(-11), 4.5, fill="#17202e", stroke="#ffffff", sw=1.2)
    s.text(70, 28, "plan: €24m at 8%", size=10, anchor="start", color="green", bold=True)
    s.text(70, 41, "= +€1.92m a year", size=10, anchor="start", color="green")
    s.text(70, 212, "2026: €12.4m at −8.5%", size=10, anchor="start", color="red", bold=True)
    s.text(70, 225, "= −€1.05m a year: never", size=10, anchor="start", color="red")
    s.box(410, 12, 220, 76, "= investment / yearly profit\n= 11 / (24 × 8%) = 11 / 1.92\n= **5.7 years**",
          tone="blue", title="Payback (5.4.1)", size=10, align="start", pad=12)
    s.box(410, 96, 220, 66, "11 / 5 = €2.2m a year: €27.5m of sales at 8%, or a 9.2% margin on €24m",
          tone="grey", title="To pay back in 5 years", size=10, align="start", pad=12)
    s.box(410, 170, 220, 90, "the €11m (39% of the €28m budget) is repaid only by margin: a cooling range that fits and a cap on "
                             "discounts, not more volume", tone="orange", title="What it means", size=10, align="start", pad=12)
    return s.render()


def fig_transit():
    """9.4: geographic distance turned into working capital."""
    s = Svg(640, 282, "Stock tied up by long lead times: weekly sales times extra weeks against Iberia's two weeks gives 0.95 million euros "
                      "in Mexico, 1.17 million in Chile and 0.14 million in Morocco, 2.27 million in all; a Santiago stock frees 0.94 million.")
    s.text(320, 18, "Stock in transit = weekly sales × extra weeks of lead time (Iberia: 2 weeks)", size=11, bold=True)
    cols = [(22, "Country", "start"), (150, "Sales €m", "middle"), (232, "Weekly (÷ 52)", "middle"),
            (312, "Lead time", "middle"), (382, "Extra weeks", "middle"), (428, "Tied up (€m)", "start")]
    for x, t, a in cols:
        s.text(x, 44, t, size=10, bold=True, color="muted", anchor=a)
    rows = [("Mexico", 12.4, 6, "orange"), ("Chile", 6.1, 12, "red"), ("Morocco", 2.5, 5, "orange")]
    for i, (c, sales, lt, tone) in enumerate(rows):
        y = 54 + i * 40
        s.rect(10, y, 620, 34, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        cy = y + 17
        s.text(22, cy, c, size=11, anchor="start", bold=True, valign="middle")
        s.text(150, cy, "%.1f" % sales, size=10.5, valign="middle")
        s.text(232, cy, "%.2f" % (sales / 52), size=10.5, valign="middle")
        s.text(312, cy, "%d weeks" % lt, size=10.5, valign="middle")
        s.text(382, cy, "%d − 2 = %d" % (lt, lt - 2), size=10.5, valign="middle")
        v = sales / 52 * (lt - 2)
        f, st = _tone(tone)
        s.rect(428, y + 8, v * 110, 18, fill=st, stroke=st, rx=3, opacity=0.85)
        s.text(428 + v * 110 + 6, cy, "€%.2fm" % v, size=10.5, anchor="start", valign="middle", bold=True)
    s.text(22, 186, "Total abroad: €2.27m tied up, about 11% of the €21m sold abroad, before the sales lost for lack of spare parts.",
           size=10.5, anchor="start", bold=True)
    s.box(10, 200, 620, 72, "Spare parts and finished units stocked in Santiago cut Chile's lead time from 12 to 4 weeks (the\n"
                            "scorecard target): 2 extra weeks instead of 10, so 6.1 / 52 × 2 = **€0.23m** tied up. The local\n"
                            "stock frees **€0.94m** and wins back orders refused for late delivery.", tone="green", title="The fix, worked: Chile", size=10, align="start", pad=12)
    return s.render()


def fig_volume_value():
    """9.5: A for volume against value, from Exhibit 1."""
    s = Svg(640, 292, "Operating profit abroad in 2026: Mexico minus 1.05, Chile minus 0.20, Morocco minus 0.53 million euros, minus 1.77 in "
                      "all, against plus 2.12 million if the same 21 million euros earned Iberia's 10.1% margin.")
    s.text(320, 18, "Value = volume × (WTP − cost): the margin term decides the sign", size=11.5, bold=True)
    ZX, sc = 388, 70
    rows = [("Mexico", "12.4 × −8.5%", -1.054, "red", False),
            ("Chile", "6.1 × −3.2%", -0.195, "red", False),
            ("Morocco", "2.5 × −21.0%", -0.525, "red", False),
            ("Abroad, 2026", "21.0 × −8.4%", -1.774, "solid_red", True),
            ("Same €21m at Iberia's margin", "21.0 × 10.1%", 2.121, "green", True)]
    s.line(ZX, 32, ZX, 206, color="muted", sw=1.2)
    s.text(ZX, 216, "0", size=10, color="muted")
    for i, (lab, form, v, tone, b) in enumerate(rows):
        y = 34 + i * 34
        if i == 4:
            s.line(14, y - 5, 626, y - 5, color="light")
        s.text(14, y + 10, lab, size=10.5, anchor="start", bold=True, valign="middle")
        s.text(14 + text_width(lab, 10.5, True) + 8, y + 10, form, size=10, anchor="start", valign="middle", color="muted")
        f, st, _ = TONES[tone]
        w = abs(v) * sc
        s.rect(ZX - w if v < 0 else ZX, y, w, 20, fill=st, stroke=st, rx=3, opacity=0.85)
        lab_v = ("−€%.2fm" % abs(v)) if v < 0 else ("+€%.2fm" % v)
        if v < 0:
            s.text(ZX - w - 6, y + 10, lab_v, size=10.5, anchor="end", valign="middle", bold=True, color="red")
        else:
            s.text(ZX + w + 6, y + 10, lab_v, size=10.5, anchor="start", valign="middle", bold=True, color="green")
    s.box(14, 226, 300, 58, "+€21m of sales = +11% on Iberia's €192m: the letter A scores on volume.",
          tone="blue", title="A: volume", size=10, align="start", pad=12)
    s.box(326, 226, 300, 58, "−€1.77m a year instead of +€2.12m: a value gap of €3.9m a year. Fix the margin before adding volume.",
          tone="red", title="Value: margin", size=10, align="start", pad=12)
    return s.render()


def fig_installers():
    """9.6: rebuilding a capability that fails 'transferable'."""
    s = Svg(640, 304, "Installers needed abroad for the 2026 plan if an installer abroad sells half as much as in Iberia: Mexico 350 against 35 "
                      "today, Chile 131 against 22, Morocco 131 against 0; 612 against 57 in all.")
    s.box(14, 12, 190, 70, "€192m with 1,400 installers = **€137k** of sales per installer", tone="grey", title="Iberia today", size=10, align="start", pad=12)
    s.arrow(204, 47, 227, 47, color="muted", sw=1.4)
    s.box(228, 12, 190, 70, "abroad an installer sells half as much: **€69k** (illustrative)", tone="orange", title="Assumption", size=10, align="start", pad=12)
    s.arrow(418, 47, 441, 47, color="muted", sw=1.4)
    s.box(442, 12, 184, 70, "= sales planned for 2026 / €69k per installer", tone="blue", title="Installers needed", size=10, align="start", pad=12)
    sc, x0 = 0.86, 150
    rows = [("Mexico", "plan €24m", 350, 35), ("Chile", "plan €9m", 131, 22), ("Morocco", "plan €9m", 131, 0)]
    for i, (c, pl, need, now) in enumerate(rows):
        y = 100 + i * 46
        s.text(14, y + 13, c, size=11, anchor="start", bold=True, valign="middle")
        s.text(14, y + 28, pl, size=10, anchor="start", valign="middle", color="muted")
        s.rect(x0, y + 2, need * sc, 15, fill="blue_s", stroke="blue", rx=3)
        s.text(x0 + need * sc + 6, y + 9.5, "%d needed" % need, size=10.5, anchor="start", valign="middle", bold=True, color="blue")
        if now:
            s.rect(x0, y + 21, now * sc, 15, fill="#b8460f", stroke="#b8460f", rx=3, opacity=0.9)
        else:
            s.line(x0, y + 21, x0, y + 36, color="orange", sw=2)
        s.text(x0 + max(now * sc, 1) + 6, y + 28.5, "%d certified today" % now, size=10.5, anchor="start", valign="middle", color="orange")
    s.text(14, 248, "Total: 612 needed for the €42m plan against 57 today, about 11 times more.", size=10.5, anchor="start", bold=True)
    s.box(14, 258, 612, 40, "Fails “transferable” → rebuild it: an installer academy per country, budgeted in time and money; the scorecard "
                            "asks for 300 by 2027.", tone="green", size=10, align="start", pad=12)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Why go abroad, and what can go wrong",
        lead="A good answer gives the motive with a number and the risks country by country, each with the way it is managed.",
        mini=mini_motives(),
        gl="Motives: location, scale, risk spreading, reverse innovation. Risks: political, economic, currency, management.",
        steps=[dict(
            id="u9-motives",
            title="Motives, risks and the hidden costs of offshoring",
            kp="A company goes abroad to <b>optimise where each value-chain activity sits</b> (for performance, cost or risk), to grow beyond a "
               "saturated home market and spread its fixed costs, and to learn: <b>reverse innovation</b> designs products in emerging markets "
               "and brings them home. The risks are <b>political</b> (unrest, arbitrary decisions, expropriation), <b>economic</b> (piracy and "
               "counterfeits), <b>currency</b> and <b>management</b> (culture, language, income, distribution). Offshoring saves on wages but "
               "carries hidden costs.",
            fig=fig_motives(),
            ft="Motives and risks of going abroad, with a currency shock",
            cap="Termoibérica's motives (left) and the four families of risk with their fix (right), both feeding the 2022 plan; below, a currency shock in Mexico worked out.",
            side=["Read across: each motive carries a case number, each risk its fix; the 2022 plan in the centre is what both feed.",
                  "The currency box is the exam pattern: local sales ÷ exchange rate, before and after the shock, then the hedge.",
                  "Concentration (90% of sales in Iberia) is the same idea as the N of ADDING, normalising risk (9.5.1)."],
            how=[
                "<b>Motives with numbers.</b> Termoibérica had 23% of the Iberian market, Japanese and Chinese groups were entering 20% cheaper and "
                "90% of its 2026 sales still came from Spain and Portugal (192 / 213): growth, scale and risk spreading all pointed abroad. The "
                "course's location examples: research labs where the talent is (Microsoft runs labs abroad, such as Cambridge in the UK and "
                "Bangalore), production where it is cheap (Nike's contract factories) or close to the customer (Volkswagen's plant in Chattanooga, "
                "Tennessee). Reverse innovation: Deere designed simpler tractors in Pune, India, for Indian farmers and later sold them elsewhere.",
                "<b>Risks and how they are managed.</b> Political risk is managed by diversifying markets, building coalitions with local "
                "stakeholders and putting influential locals on the board; Renault's exit from Russia in 2022, handing over its stake in AvtoVAZ for "
                "a symbolic price, shows what is at stake. Economic and currency risk shrink when the value chain is spread (outsourcing, "
                "offshoring) and costs are matched with revenues in the same currency. Country-risk ratings (Coface, Euromoney) and Transparency "
                "International's Corruption Perceptions Index (0 very corrupt, 100 very clean) put a number on the risk; cultural maps help with "
                "management risk.",
                "<b>Currency, worked.</b> If Mexico sells MXN 250m at 20 pesos per euro, that is €12.5m. If the euro rises to 23 pesos (+15%), the "
                "same sales are worth 250 / 23 = <b>€10.9m</b>, a 13% fall without losing a single customer. Assembling or buying components in "
                "pesos would offset part of it: a natural hedge.",
                "<b>Offshoring and its hidden costs.</b> Moving production to a low-wage country saves wages, benefits, energy, regulation and taxes, "
                "but adds transport and tariffs, coordination, extra inventory for longer lead times, quality and intellectual-property protection, "
                "slower response to the market and wage inflation. In the second figure a part that costs €100 at home is quoted at €70 abroad but "
                "really costs <b>€95</b>: a 5% saving, not 30%. In the exam, net the hidden costs before recommending offshoring.",
            ],
            fig2=fig_offshore(),
            cap2="Offshoring an illustrative part: the visible saving of 30% shrinks to 5% once the hidden costs are added.",
            ft2="Offshoring: a 30% saving that shrinks to 5%",
            side2=["Read left to right: the quote abroad, then each hidden cost stacked on top of it, ending at the true cost.",
                   "Same discipline as the profit tree (5.1.1): net every cost line before you claim the saving.",
                   "Offshoring moves the activity to another country; outsourcing hands it to another firm (make or buy, 7.2.1)."],
            figs=[dict(
                t="The 30% target, worked: €82m abroad, not €21m",
                fig=fig_target30(),
                cap="How far the 2022 target was: with Iberia flat at €192m, 30% of revenue abroad means €82.3m of foreign sales, almost four "
                    "times the €21m sold in 2026.",
                side=["Solve for X: the sales abroad that make X / (192 + X) equal 30%. Iberia is held flat at its 2026 level.",
                      "The motive was right, the pace was not: a target needs a credible path, as SMART objectives ask (2.2.1).",
                      "The replacement target sits in the scorecard (10.7.1): €28m abroad in 2027."],
            )],
            trap="Outsourcing and offshoring are different decisions: outsourcing hands the activity to another firm (it may stay in the same "
                 "country); offshoring moves it to another country (it may stay in-house). And “to grow” is not a motive a board accepts on its "
                 "own: say what going abroad does to cost, risk or learning.",
            more='<div class="tbl"><table><thead><tr><th>Question</th><th>What to look at (course slides)</th></tr></thead><tbody>'
                 "<tr><td>Where to go?</td><td>Location characteristics (institutions, clusters, natural endowments), fit with the firm (distance, capabilities, "
                 "business model), government incentives and their bargaining power, and the competitive effect (competition for inputs and customers)</td></tr>"
                 "<tr><td>When to go?</td><td>Four clocks: the firm's (slack resources, experience), the location's (maturity, changing conditions, foreign "
                 "presence), the incentives' (generosity falls over time) and the competitors' (benefits of entering early against the cost of waiting)</td></tr>"
                 "<tr><td>What can go wrong?</td><td>Political (unrest, arbitrary decisions), economic (piracy, counterfeits), currency, management "
                 "(culture, language, income, channels); for each, a mitigation</td></tr>"
                 "<tr><td>Hidden costs of offshoring</td><td>Higher indirect costs, coordination, extra inventory from longer lead times, slower "
                 "response to the market, protecting intellectual property, wage inflation</td></tr>"
                 "</tbody></table></div>",
            sm=["Motives: optimise location (performance, cost, risk), scale and growth, reverse innovation; give the number (home share, price gap, concentration).",
                "Risks: political, economic, currency, management; for each, its fix.",
                "Offshoring: net the hidden costs (transport, coordination, inventory, IP, wage inflation) before claiming the saving."],
            rule="Motive with a number, risks with a fix, offshoring net of hidden costs.",
        )],
    ),
    dict(
        title="The internationalisation matrix: four strategies",
        lead="Two pressures pull in opposite directions; where the industry and each country sit decides which international strategy fits.",
        mini=mini_matrix(),
        gl="Cost pressure × local adaptation: global, multidomestic, transnational, international. Termoibérica: international → transnational.",
        steps=[dict(
            id="u9-matrix",
            title="Cost pressure against local adaptation",
            kp="Every company abroad faces two opposing pressures: to <b>reduce costs</b> (standard products, scale, cheap locations) and to "
               "<b>adapt to local markets</b> (tastes, standards, channels, governments). Crossing them gives four strategies: <b>international</b> "
               "(both low: exploit the parent's know-how and core competences abroad, centralised), <b>global standardisation</b> (cost high, "
               "adaptation low), <b>multidomestic</b> (adaptation high, cost low) and <b>transnational</b> (both high: some activities centralised, "
               "others local, with learning flowing both ways).",
            fig=fig_matrix(),
            ft="The internationalisation matrix: four strategies",
            cap="The matrix with the three Termoibérica markets placed from the case (Mexico and Morocco high on both pressures, Chile medium on both), its de facto strategy in 2024–26 and the move proposed for 2027.",
            side=["Each dot is a country placed with case evidence; the panel on the right gives that evidence country by country.",
                  "The axes are market pressures; the quadrant you choose is the strategy. The green arrow is the move proposed for 2027.",
                  "Each quadrant has a structure that fits it (10.3.1): transnational needs a matrix with clear decision rights."],
            how=[
                "<b>The four strategies.</b> <b>Global standardisation</b>: standard product, decisions at the centre, scale and the cheapest "
                "locations (pharmaceuticals, semiconductors, aircraft, Caterpillar); strong on cost and uniform quality, weak at adapting, dependent "
                "on a few plants and exposed to tariffs and transport. <b>Multidomestic</b>: decisions in each country, products designed locally "
                "(Nestlé, Unilever); adapts well and spots local niches, but loses scale, shares knowledge badly and can over-adapt. "
                "<b>Transnational</b>: each activity where it works best, some central and some local, knowledge flowing both ways (ABB, P&amp;G); "
                "scale and adaptation at once, but hard to coordinate. <b>International</b>: the parent's competences exported with little change "
                "(the course cites Ikea, Kellogg and Pfizer; Starbucks and Rolex in its chart); cheap to run, weak at adapting and at learning locally.",
                "<b>Reading the pressures.</b> Cost pressure is high when products are commoditised, rivals have low-cost plants and tariffs or "
                "transport bite; adaptation pressure is high when needs, technical standards, channels or host governments differ. Levitt argued "
                "that markets converge so the global product wins; the course's answer is that one size rarely fits all, as Coca-Cola's canned "
                "Georgia coffee for Japan shows. The industry sets the starting point (second figure): global industries (aircraft, shipbuilding, "
                "cars) have few large rivals and open, similar markets; multidomestic ones (food, restaurants, tax advice, law firms) have local "
                "rivals and closed or different markets.",
                "<b>Termoibérica, 2024–26.</b> Its de facto strategy was <b>international</b>: it replicated the Spanish model (the same catalogue "
                "exported from Paterna, the same translated manual and installer points programme, every product, price and quality decision taken "
                "in Paterna) without seeking scale or location economies, so it was not truly global even though the product was standard. The "
                "markets asked for more: Mexico high on cost (Asian rivals 35% cheaper with regional plants) and on adaptation (127 V and 60 Hz, NOM "
                "certification, demand for cooling); Morocco high and high (tariffs on finished units, a partner asking for a budget range); Chile "
                "medium and medium. Result: 52%, 28% and 68% of plan.",
                "<b>In the exam.</b> Recommend <b>transnational</b> and say what is standardised and what is adapted, country by country: standardise "
                "the component platform, the brand, quality standards and the installer programme (scale and reputation); adapt the range (a "
                "cooling-only unit for Mexico), assembly and sourcing (local assembly in Morocco, regional sourcing for Mexico) and service "
                "(spare-parts stock in Santiago). That split is what the question scores, not the name of the quadrant alone.",
            ],
            fig2=fig_industries(),
            cap2="Global or multidomestic industry? The supply structure and the accessibility of markets decide; heat pumps sit in between.",
            ft2="Global or multidomestic industry: where heat pumps sit",
            side2=["Two questions place an industry: how concentrated is world supply (A), and how open and alike are the markets (B)?",
                   "Global industries start near the top of the matrix (cost pressure); multidomestic ones near local adaptation.",
                   "Supply structure is a five forces reading (3.3.1): few large rivals and concentrated supply."],
            figs=[dict(
                t="Transnational in practice: standardise or adapt, by activity",
                fig=fig_split(),
                cap="The transnational recommendation for Termoibérica broken down by value-chain activity: what head office standardises, "
                    "what each country adapts, and the case evidence for each choice.",
                side=["Each row is a value-chain activity (4.2.1); the dot shows where the decision sits: head office (left) or each country (right).",
                      "This split is what the exam question scores: naming the quadrant without it earns little.",
                      "The same split becomes decision rights in 10.5.1: head office for platform and brand, countries for range and price."],
            )],
            trap="A standard product does not make a strategy global: global standardisation needs scale and location economies (cheapest plant, "
                 "global sourcing). Exporting the home model unchanged, decided at headquarters, is international. And the axes are pressures "
                 "from the market, not choices: the strategy is the choice.",
            more='<div class="tbl"><table><thead><tr><th>Strategy</th><th>Pressures (cost / local)</th><th>Strengths</th><th>Limitations</th><th>Examples</th></tr></thead><tbody>'
                 "<tr><td>International</td><td>Low / low</td><td>Spreads the parent's knowledge and core competences; low cost of adaptation</td><td>Little local adaptation; misses local ideas and innovations</td><td>Ikea, Kellogg, Starbucks, Rolex</td></tr>"
                 "<tr><td>Global standardisation</td><td>High / low</td><td>Integration across businesses; scale economies and lower cost; uniform quality worldwide</td><td>Little local adaptation; dependence on a few plants; tariffs and transport</td><td>Pharma, semiconductors, Caterpillar, Lenovo</td></tr>"
                 "<tr><td>Multidomestic</td><td>Low / high</td><td>Adapts products and services; spots attractive local niches</td><td>Few scale economies; knowledge hard to transfer; risk of over-adaptation</td><td>Nestlé, Unilever, Philips</td></tr>"
                 "<tr><td>Transnational</td><td>High / high</td><td>Scale and adaptation; each activity in its best location; knowledge flows</td><td>Hard to pick locations and to keep knowledge flowing</td><td>ABB, P&amp;G, Bertelsmann</td></tr>"
                 "</tbody></table></div>",
            sm=["Axes: pressure for cost reduction × pressure for local adaptation; they are market pressures, read from case evidence.",
                "International (low, low), global standardisation (cost high), multidomestic (adaptation high), transnational (both high), each with strengths and limits.",
                "Termoibérica: international in practice → transnational: standard platform, brand, quality, installer programme; adapted range, assembly, service."],
            rule="Place the pressures with evidence, then say what you standardise and what you adapt.",
        )],
    ),
    dict(
        title="Entry modes: from exporting to a wholly owned subsidiary",
        lead="More control costs more money and more risk; the right mode depends on what must be protected, how fast and with whose knowledge.",
        mini=mini_entry(),
        gl="Export → licence or franchise → alliance or JV → own subsidiary: more control, more commitment, more risk.",
        steps=[dict(
            id="u9-entry",
            title="Export, licence, joint venture or own subsidiary",
            kp="The course gives four entry modes (modos de entrada) in rising order of ownership, control, investment and risk: <b>exporting</b>, "
               "<b>contractual agreements</b> (licences and franchises), <b>strategic alliances and joint ventures</b> (empresa mixta) and "
               "<b>wholly owned subsidiaries</b> (filial 100%), built from scratch (greenfield) or bought. Firms often climb the ladder country by "
               "country as they learn.",
            fig=fig_entry(),
            ft="Entry modes: a staircase of control, cost and risk",
            cap="Entry modes as a staircase of ownership and control against investment and risk, with the three Termoibérica entries highlighted.",
            side=["Read up the stairs: each step adds ownership and control, and with them investment and risk.",
                  "The orange boxes are the case: Mexico bought, Chile built, Morocco shared. The white notes say what each mode gave.",
                  "It is the build, ally or buy choice of Unit 7 (7.4.1) applied to one country."],
            how=[
                "<b>Pros and cons.</b> <b>Export</b> keeps location and experience economies at home but pays transport and trade barriers and "
                "depends on local agents (Bodegas Martín Códax). <b>Licences and franchises</b> cost little and risk little, but give up global "
                "coordination, location economies and control over technology (McDonald's franchises). <b>Joint ventures and alliances</b> bring "
                "the partner's local knowledge, shared cost and risk and political cover, but weaken control over technology and quality and make "
                "coordination harder (McDonald's and Coca-Cola have been partners since 1955). <b>An own subsidiary</b> protects technology and "
                "allows global coordination, at the highest cost and risk.",
                "<b>Choosing.</b> Ask what must be protected (technology, brand, quality → more control), how fast you must be (buying is fastest), "
                "how much local knowledge you lack (a partner), what the law allows and what tariffs do. Amazon in emerging markets shows the range: "
                "in India foreign-owned e-commerce firms may only run a marketplace, not sell their own stock, so it built a marketplace of local "
                "sellers; in the Middle East it bought Souq.com in 2017 and relaunched it as Amazon.ae; in China it bought Joyo.com in 2004 but "
                "closed its local marketplace in 2019, beaten by Alibaba and JD.com.",
                "<b>Termoibérica.</b> Mexico: buying Climas del Norte for €11m gave speed and the developers' network, but the product did not fit "
                "and the former owner stayed on as manager. Chile: an own subsidiary built from scratch gave control, slowly, with 12-week deliveries "
                "and no spare parts. Morocco: a 50/50 joint venture to assemble locally behind high tariffs on finished units, with the partner's "
                "plant, permits and network, but a clash over brand and quality; as the partner put it, a joint venture is not a franchise.",
                "<b>The economics in the answer.</b> Add the market-entry numbers: initial investment, payback and expected share. Mexico's €11m pays "
                "back only when the margin turns: at today's −8.5% on €12.4m it loses €1.05m a year; at 8% on the planned €24m it would earn "
                "€1.92m and pay back in 11 / 1.92 = <b>5.7 years</b>. Then judge each mode (second figure): Mexico, right mode but wrong product; "
                "Chile, right mode, fix logistics; Morocco, renegotiate (license a second, budget brand to the partner and keep the Termoibérica "
                "brand premium) or buy the partner out.",
            ],
            fig2=fig_entry_compare(),
            cap2="Termoibérica's three entries compared on the criteria the case asks for (control, commitment, speed, risk) plus local know-how, with a verdict for each.",
            ft2="Termoibérica's three entries, rated and judged",
            side2=["Rate each entry on the criteria the question names, then give one verdict per country, not one for all three.",
                   "A dark cell means high. Control, commitment and risk rise together; speed and know-how separate the modes.",
                   "Morocco's verdict (license a budget brand or buy out the partner) is a restructuring choice, as in 7.6.1."],
            figs=[dict(
                t="Mexico's €11m acquisition: payback worked",
                fig=fig_payback(),
                cap="Cumulative profit from the Mexican acquisition: on the plan it pays back in 5.7 years; at the 2026 margin it never does. "
                    "Yearly profit is held flat for simplicity.",
                side=["Payback = investment / yearly profit (5.4.1). The green line is the plan, the red line 2026 as it is.",
                      "The price paid is sunk; the decision now turns on the margin that would repay it: €2.2m a year for a 5-year payback.",
                      "Margin depends on the product and on discounts: hence a cooling range and a discount cap (10.6.1)."],
            )],
            trap="A company going abroad for the first time normally starts with exporting, which is cheap and keeps control, not with a subsidiary "
                 "or a joint venture (a classic test question). And in a joint venture standards cannot be imposed unilaterally: control is shared "
                 "by contract, which is exactly what broke in Morocco.",
            more='<div class="tbl"><table><thead><tr><th>Mode</th><th>Advantages</th><th>Disadvantages</th><th>Use it when</th></tr></thead><tbody>'
                 "<tr><td>Export</td><td>Location and experience economies at home; low commitment</td><td>Transport costs, trade barriers, dependence on local agents</td><td>First step; light, high-value products; low tariffs</td></tr>"
                 "<tr><td>Licence or franchise</td><td>Low cost and risk; fast roll-out with local capital</td><td>No global coordination; no location economies; little control over technology</td><td>Brand or know-how easy to codify; many small markets</td></tr>"
                 "<tr><td>Alliance or joint venture</td><td>Partner's local knowledge; shared cost and risk; political cover</td><td>Shared control over technology and quality; harder coordination; partner conflicts</td><td>Local know-how or permits are scarce; the law requires a local partner</td></tr>"
                 "<tr><td>Own subsidiary (greenfield or acquisition)</td><td>Protects technology; global coordination; location and experience economies</td><td>Highest cost and risk; acquisitions add integration risk</td><td>Core technology or brand to protect; large, stable market</td></tr>"
                 "</tbody></table></div>",
            sm=["Ladder: export → licence or franchise → alliance or JV → own subsidiary (greenfield or acquisition): more control, commitment and risk.",
                "Choose by what must be protected, speed, local knowledge needed, legal limits and tariffs; add investment and payback.",
                "Termoibérica: Mexico acquisition (fast, product unfit), Chile subsidiary (control, slow service), Morocco JV (local assembly, control conflict)."],
            rule="Compare modes on control, commitment, speed and risk, then add the payback.",
        )],
    ),
    dict(
        title="CAGE: how far away is the new country?",
        lead="Distance between two countries is cultural, administrative, geographic and economic; a map shows only one of the four.",
        mini=mini_cage(),
        gl="Cultural, administrative, geographic, economic distance between two countries; which one bites depends on the industry.",
        steps=[dict(
            id="u9-cage",
            title="The four distances of CAGE",
            kp="The <b>CAGE</b> framework measures the distance between the home and the host country on four dimensions: <b>cultural</b> "
               "(language, religion, social norms, trust), <b>administrative and political</b> (trade blocs, currency, colonial ties, legal "
               "institutions, hostility), <b>geographic</b> (physical distance, borders, transport, climate, time zones) and <b>economic</b> "
               "(income, the cost and quality of resources, infrastructure). A large market that is far on the dimension that matters for your "
               "industry can be worth less than a small, close one.",
            fig=fig_cage(),
            ft="CAGE: Spain's distance to Mexico, Chile and Morocco",
            cap="Spain's distance to Termoibérica's three markets on each CAGE dimension, with case evidence; the right column shows which industries each distance hurts most.",
            side=["Read across: each cell is one distance for one pair of countries, low, medium or high, with case evidence.",
                  "The right column says which industries each distance hurts; heat pumps suffer most on A and G.",
                  "Distance feeds the entry mode (9.3.1): far on culture or rules calls for a local partner."],
            figs=[dict(
                t="Geographic distance in euros: stock tied up in transit",
                fig=fig_transit(),
                cap="Lead times from Exhibit 1 turned into working capital: €2.27m tied up abroad, €1.17m of it in Chile, and what a "
                    "local stock in Santiago frees.",
                side=["Extra weeks are measured against Iberia's 2-week lead time (Exhibit 1); weekly sales = yearly sales / 52.",
                      "Stock tied up is working capital: cash the company cannot use elsewhere, a cost of distance.",
                      "The fix uses the scorecard's lead-time target of 4 weeks for Chile (10.7.1)."],
            )],
            how=[
                "<b>Which distance matters.</b> Cultural distance hurts products with high language content or national identity (TV, food, wine); "
                "administrative distance hurts what governments see as strategic (electricity, aerospace, telecoms); geographic distance hurts goods "
                "with a low value-to-weight ratio, fragile or perishable goods and services that need closeness; economic distance hurts products "
                "whose demand depends on income (cars) or where cost differences decide (textiles). Heat pumps are bulky, need certification and need "
                "installers and spare parts nearby: for Termoibérica administrative and geographic distance matter most.",
                "<b>Termoibérica.</b> Mexico and Chile are culturally close (shared language) but geographically far (over 9,000 km, six hours' time "
                "difference with Monterrey) and administratively costly (nine months for the NOM certificate in Mexico). Morocco is two hours away by "
                "plane but culturally and economically distant (different business norms, lower incomes, tariffs on finished units). Each country is "
                "close on some dimensions and far on others: there is no single closest market, only the closest for this industry.",
                "<b>A number for distance.</b> Chile's 12-week lead time against 2 weeks in Spain means about 10 extra weeks of stock in transit or "
                "in warehouses: on €6.1m of sales that is 6.1 × 10 / 52 = <b>€1.2m</b> of working capital tied up, before counting the sales lost "
                "for lack of spare parts. A local stock in Santiago turns geographic distance into a manageable cost.",
                "<b>In the exam: Amazon in emerging markets.</b> CAGE explains why the same model travels differently. In India, administrative "
                "distance (foreign e-commerce limited to a marketplace), economic distance (cash on delivery, lower incomes, weaker logistics) and "
                "cultural distance (many languages; Amazon added Hindi and other Indian languages) forced adaptation; in China, local rivals with no "
                "distance at all won. Score each dimension with evidence, then say which ones the strategy must overcome and how.",
            ],
            trap="CAGE measures the distance between two countries, not how attractive one country is: Morocco is close to Spain geographically and "
                 "far culturally; Mexico is the reverse. Always name the pair (from Spain to Mexico).",
            more='<div class="tbl"><table><thead><tr><th>Dimension</th><th>Distance grows with…</th><th>Industries most affected</th></tr></thead><tbody>'
                 "<tr><td>Cultural</td><td>Different languages, ethnicities, religions, social norms; weak social networks; lack of trust</td><td>High language content (TV), national identity (food), country quality labels (wine)</td></tr>"
                 "<tr><td>Administrative</td><td>No shared trade bloc, currency or political ties; no colonial links; hostility; weak legal and financial institutions</td><td>Goods the state treats as staples (electricity), national champions (aerospace), national security (telecoms)</td></tr>"
                 "<tr><td>Geographic</td><td>Physical remoteness, no common border, poor transport and communication links, different climates and time zones</td><td>Low value-to-weight (cement), fragile or perishable (glass, meat), communication-intensive (financial services)</td></tr>"
                 "<tr><td>Economic</td><td>Different incomes; different cost and quality of natural, financial and human resources; different information</td><td>Demand varying with income (cars), labour and other cost differences (textiles)</td></tr>"
                 "</tbody></table></div>",
            sm=["CAGE: cultural, administrative, geographic and economic distance between a pair of countries.",
                "Which dimension bites depends on the industry: for heat pumps, administrative (certification) and geographic (service, logistics).",
                "Put a number on distance: extra weeks of lead time × sales = working capital; months of certification; tariff points."],
            rule="Score the four distances for the pair, then say which ones matter for this industry.",
        )],
    ),
    dict(
        title="ADDING: does going abroad create value?",
        lead="Selling more abroad is not the same as creating value; the ADDING scorecard checks the six ways an international move can pay.",
        mini=mini_adding(),
        gl="Adding volume, Decreasing costs, Differentiating, Improving industry, Normalising risk, Generating knowledge.",
        steps=[dict(
            id="u9-adding",
            title="The ADDING value scorecard",
            kp="<b>ADDING</b> lists six sources of value from going abroad: <b>A</b>dding volume (more units over which to spread the business "
               "model; the course slide calls it adding value), <b>D</b>ecreasing costs (scale in development, purchasing, distribution and "
               "overheads), <b>D</b>ifferentiating (a higher willingness to pay), <b>I</b>mproving industry attractiveness (more bargaining power, "
               "less rivalry), <b>N</b>ormalising risk (spreading it across markets) and <b>G</b>enerating knowledge (learning that flows back).",
            fig=fig_adding(),
            ft="The ADDING scorecard: Ikea against Termoibérica",
            cap="Each ADDING lever moves one term of the value equation. Scorecard from 1 to 5: Ikea (the course's example) against Termoibérica in 2026.",
            side=["Each row is one letter: the term of the value equation it moves, then a score from 1 to 5 with its evidence.",
                  "Compare the columns: Ikea is strong on A and on both D's; Termoibérica scores only on G.",
                  "The key letter points to a quadrant of 9.2.1: D on cost leans global, D on WTP leans local."],
            figs=[dict(
                t="Adding volume is not adding value: the 2026 arithmetic",
                fig=fig_volume_value(),
                cap="Sales times operating margin for each country in 2026: €21m of extra volume produced a €1.77m loss, against €2.12m of "
                    "profit at Iberia's margin.",
                side=["Each bar is sales × operating margin from Exhibit 1; bars to the left of zero lose money.",
                      "The green bar is the same €21m at Iberia's 10.1% margin: what the volume would be worth with a sound margin.",
                      "The margin term works like the unit margin of break-even (5.2.1): more volume at a negative margin only adds loss."],
            )],
            how=[
                "<b>The logic.</b> Value created = volume × (willingness to pay − cost), adjusted for risk and for what the firm learns. Each letter "
                "moves one term: A the volume, the first D the cost, the second D the willingness to pay, I the margin through the structure of the "
                "industry, N the risk and G the future. A move that only adds volume at a negative margin destroys value.",
                "<b>Ikea in the course.</b> Its model earns above-normal margins wherever it goes (A strong); scale lowers its costs in product "
                "development, sourcing and distribution (D strong); “Swedishness” is a plus outside Sweden (differentiation good); the furniture "
                "industry is fragmented, so going abroad hardly changes it (I weak); risk spreading and learning help somewhat (N and G modest).",
                "<b>Termoibérica in 2026.</b> A: +€21m, 11% more volume (21 / 192), but the three countries lose €1.8m (−1.05 − 0.20 − 0.53). D on "
                "cost: nothing yet, with no shared sourcing and adaptations that add cost. D on differentiation: efficiency travels, but the "
                "installer network, its real advantage, has not been transferred (35, 22 and 0 certified installers). I: a small player abroad "
                "facing Asian groups. N: still 90% of sales in Iberia. G: the most promising letter, as Mexico's demand for cooling could feed a new "
                "range for southern Spain. The scorecard explains why the plan does not create value yet.",
                "<b>In the exam.</b> When asked whether internationalisation creates value, go letter by letter with case evidence and one number per "
                "letter where you can, then say which two letters the strategy should be built on. It also links to the matrix (9.2.1): if "
                "decreasing costs is the key letter, lean global; if differentiating through local fit, multidomestic; if knowledge must flow both "
                "ways, transnational.",
            ],
            trap="Adding volume is not adding value: Termoibérica added 11% of sales abroad and lost €1.8m doing it. And do not score all six letters "
                 "high: a credible scorecard has two or three strong letters and says so.",
            sm=["A volume, D costs, D differentiation (willingness to pay), I industry attractiveness, N risk, G knowledge.",
                "Value = volume × (WTP − cost), adjusted for risk and learning; growth at a negative margin destroys value.",
                "Termoibérica 2026: +11% volume but −€1.8m; only G looks promising today."],
            rule="Score each letter with evidence; value needs margin, not just volume.",
        )],
    ),
    dict(
        title="Regional or global? RATs, CATs and staying close",
        lead="Distance still matters: most firms win region by region, and only capabilities that travel justify going far.",
        mini=mini_regional(),
        gl="Regional first; take abroad what is relevant, appropriable and transferable; buy what is complementary.",
        steps=[dict(
            id="u9-regional",
            title="Regional versus global, and whether your capabilities travel",
            kp="Going global quickly is rarely wise: distance still matters, and trade blocs (the EU, USMCA, Mercosur, ASEAN) cut tariffs and align "
               "rules inside a region, so most large firms make most of their sales in their home region. Before going far, test your capabilities: "
               "are they <b>Relevant, Appropriable and Transferable</b> (RATs) in the new market? And what you obtain abroad through a partner or an "
               "acquisition: is it <b>Complementary, Appropriable and Transferable</b> (CATs)?",
            fig=fig_rats(),
            ft="RATs and CATs: which capabilities travel",
            cap="RATs test for what Termoibérica takes abroad and CATs test for what it got through its Mexican acquisition and its Moroccan partner, with the action each result calls for.",
            side=["Top: what Termoibérica takes abroad (RATs). Bottom: what it obtained abroad (CATs). Each pill is one test.",
                  "A “no” does not kill the capability: the right column says what to do about it.",
                  "RATs is VRIO (4.3.1) asked again for a new country: is the resource still valuable there, and can it travel?"],
            how=[
                "<b>Regional before global.</b> Shared language, culture, legal systems and infrastructure, and free-trade areas, make the next "
                "country in the region cheaper to serve than a distant one. Truly global firms, with balanced sales in Europe, the Americas and Asia, "
                "are a small minority. eBay, the course's example, grew in Europe and Latin America through joint ventures and acquisitions but "
                "struggled in Asia with little local know-how and a centralised management style.",
                "<b>RATs.</b> A capability only travels if it is relevant to local customers, if the firm can keep the profits it generates "
                "(appropriable: not leaked to partners or copied) and if it can be moved without losing its value (transferable). Termoibérica's "
                "heating engineering is relevant in Chile but not in Mexico, which wants cooling; its installer network, 1,400 trained and loyal "
                "installers in Iberia, is relevant everywhere but not transferable: abroad it has 35, 22 and 0 certified installers. That capability "
                "has to be rebuilt country by country, which takes years and money.",
                "<b>CATs.</b> When the capability comes from abroad, ask whether it complements yours, whether you can appropriate it and whether it "
                "can be moved to the rest of the group. Climas del Norte's network of developers complemented Termoibérica, but it sits with the "
                "former owner and a team with 31% turnover; Benali's plant and permits complement it too, but belong to a partner who can walk away.",
                "<b>In the exam.</b> If asked which markets to prioritise or whether to go further, build the regional argument with distance and "
                "trade blocs (second figure), then run RATs and CATs on the two or three capabilities that make the company win at home. For "
                "Termoibérica: consolidate before adding countries; Morocco, two hours from Paterna, is the natural near-shore assembly base if the "
                "partnership is fixed; Mexico can become the hub for North America (USMCA) once a cooling range exists.",
            ],
            fig2=fig_regional(),
            cap2="Termoibérica's markets by distance from Iberia, the trade blocs around them and the case for building one region at a time.",
            ft2="Regional first: Termoibérica's markets by distance",
            side2=["The three bands are distance from Iberia; filled boxes are the markets entered.",
                   "Termoibérica skipped the near bands and went far first, the opposite of the regional pattern.",
                   "Distance here is mostly geographic and administrative, the two CAGE dimensions that matter for heat pumps (9.4.1)."],
            figs=[dict(
                t="Rebuilding the installer network: how many are needed",
                fig=fig_installers(),
                cap="The capability that fails “transferable”, in numbers: installers needed for the 2026 plan if an installer abroad "
                    "sells half as much as in Iberia (an illustrative assumption), against those certified today.",
                side=["Productivity in Iberia (€192m / 1,400 installers) is the benchmark; abroad it is assumed at half.",
                      "Mexico also sells to developers, so its 350 is an upper bound; Morocco starts from zero.",
                      "The scorecard (10.7.1) turns this into a leading indicator: 300 certified installers by 2027."],
            )],
            trap="Do not run the tests on every capability: pick the ones behind the home advantage. A capability that fails “transferable” is not "
                 "useless abroad; it has to be rebuilt locally, and the plan must budget the time and money for it.",
            sm=["Regional first: distance and trade blocs make the home region cheaper to serve; truly global firms are rare.",
                "RATs for what you take abroad (relevant, appropriable, transferable); CATs for what you get abroad (complementary, appropriable, transferable).",
                "Termoibérica: the installer network is relevant but not transferable, so it must be rebuilt in each country."],
            rule="Take abroad only what passes RATs; budget to rebuild what does not.",
        )],
    ),
]

EXS = [
    ("Cantábrica Conservas (fictional) sells canned fish in Mexico for MXN 180m a year at 21 pesos per euro; all its costs are in euros "
     "(€7.2m). What happens to its profit if the euro rises to 24 pesos, and how could it protect itself?",
     "<p>Today: 180 / 21 = €8.57m of sales; profit = 8.57 − 7.2 = <b>€1.37m</b>.</p><p>At 24 pesos: 180 / 24 = €7.50m; profit = 7.50 − 7.2 = "
     "<b>€0.30m</b>, a fall of 78% with the same customers and volumes.</p><p>Protection: forward contracts for the next 12 months; a natural "
     "hedge by moving some costs to pesos (local packaging, a local distributor paid in pesos); prices revised in pesos when the currency moves.</p>"),
    ("Lumen Óptica (fictional) makes a lens housing for €40 in Spain. An Asian supplier quotes €26, half of it labour. Freight and tariffs add "
     "€4, extra inventory for an 8-week longer lead time €1.20, quality audits and IP protection €1.50 and coordination €1.00. Local wages rise "
     "12% a year. Is offshoring worth it over three years?",
     "<p>Year 1: 26 + 4 + 1.20 + 1.50 + 1.00 = <b>€33.70</b>, a saving of €6.30 (16%), not the 35% the quote suggests (14 / 40).</p>"
     "<p>Year 3: labour 13 × 1.12² = €16.31, so the quote becomes €29.31 and the total <b>€37.01</b>: the saving falls to €2.99 (7%).</p>"
     "<p>Conclusion: a thin, shrinking saving that adds slower response and IP risk. Look first at nearshoring or automation in Spain.</p>"),
    ("Hidrovalle (fictional) makes industrial water pumps (70% of sales: standard products, German and Chinese rivals, buyers who compare on "
     "price) and a garden range for consumers (30%: different tastes, plugs and retail channels in each country). Which international strategy "
     "fits each business?",
     "<p><b>Industrial pumps</b>: cost pressure high, local adaptation low → <b>global standardisation</b>: one range, two plants sized for scale, "
     "global sourcing, central decisions.</p><p><b>Garden range</b>: adaptation high, cost pressure medium → <b>multidomestic</b>, or "
     "transnational if motors and electronics can be shared: common modules from the central plant, local design, packaging and channels.</p>"
     "<p>The strategy is chosen per business, not for the whole group: the two can coexist.</p>"),
    ("Alba Moda (fictional) wants to enter Colombia, with expected sales of €10m in year 3 and a 12% operating margin in its own stores. "
     "Options: (a) franchise, with a 6% royalty on sales and no investment; (b) a 50/50 joint venture with a local retailer, €3m of investment "
     "for its half; (c) an own subsidiary, €8m. Compare yearly profit in year 3 and payback.",
     "<p>(a) Franchise: 6% × €10m = <b>€0.6m</b> a year with no capital at risk.</p><p>(b) JV: 50% × 12% × €10m = <b>€0.6m</b>; payback "
     "3 / 0.6 = 5 years.</p><p>(c) Own subsidiary: 12% × €10m = <b>€1.2m</b>; payback 8 / 1.2 = 6.7 years.</p><p>The franchise earns as much "
     "as the JV without capital but gives up control of brand and store experience; the subsidiary doubles profit at the highest risk. For a "
     "fashion brand, a staged route fits: a JV or franchise to learn the market, with an option to buy control in year 4 or 5.</p>"),
    ("A Spanish online grocer (fictional) hesitates between Portugal and Mexico. Use CAGE to compare them for this business.",
     "<p><b>Cultural</b>: Mexico closer in language, Portugal close in habits; roughly even. <b>Administrative</b>: Portugal shares the EU single "
     "market and the euro; Mexico has its own rules and currency. <b>Geographic</b>: Lisbon is about 500 km from Madrid against about 9,000 km "
     "for Mexico City, decisive for perishables and for running a delivery network. <b>Economic</b>: similar incomes and infrastructure with "
     "Portugal; larger differences with Mexico.</p><p>For an online grocer, geographic and administrative distance dominate: <b>Portugal "
     "first</b>, even if Mexico is a bigger market.</p>"),
    ("Single choice (course question): a domestic company expanding abroad for the first time normally (a) sets up a foreign subsidiary to keep "
     "its home standards; (b) starts with licences or franchises; (c) starts with low-risk, controlled exporting; (d) forms a joint venture "
     "with a well-known foreign producer.",
     "<p><b>(c)</b>. Exporting needs little investment, keeps production and control at home and teaches the firm about the market before it "
     "commits more. Subsidiaries and joint ventures come later, as knowledge and volume grow; licences give up control over the technology from "
     "the start.</p>"),
]
