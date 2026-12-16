"""Unit 2, purpose and starting point: the framework figures and the case figures, in English (L="en") or Spanish (L="es").
Cases: El Bulli (2.1, 2.3, 2.4), Termoibérica, the course's fictional class case (2.2), Dropbox (2.5), Airbnb (2.6).
El Bulli's euros per diner are illustrative and shared by 2.4: willingness to pay 1,000, price 250, cost 300, suppliers' floor 200,
8,000 diners a season, €5m of capital at 8%."""
from svg import Svg, C, TONES, text_width, wrap, matrix_axes, axes_room
from bilingual.common import money, num, pct, rows


def grp(L, v):
    """1,846 in English, 1.846 in Spanish."""
    t = "{:,}".format(int(round(v)))
    return t.replace(",", ".") if L == "es" else t


def eur(L, v):
    """€1,000 / 1.000 €, whole euros, typographic minus."""
    t = grp(L, abs(v))
    sg = "−" if v < 0 else ""
    return sg + (t + " €" if L == "es" else "€" + t)


def meur(L, v, dec=1):
    """€2.0m / 2,0 M€."""
    t = num(L, abs(v), dec)
    sg = "−" if v < 0 else ""
    return sg + (t + " M€" if L == "es" else "€" + t + "m")


def usd(L, v):
    return (grp(L, v) + " $") if L == "es" else "$" + grp(L, v)


def _chips(s, x, y, attrs, r=7, gap=17, size=9):
    """P, L, U discs: filled when the group holds the attribute, pale when it does not."""
    for j, (l, on) in enumerate(zip(attrs[0], attrs[1])):
        s.circle(x + j * gap, y, r, tone=("solid_blue", "solid_green", "solid_orange")[j] if on else "dashed", text=l, size=size, bold=True)


def _venn(s, cx, cy, r, color):
    s.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C[color], C[color]))


W = {"en": dict(), "es": dict()}

# ====================================================================== 2.1 mission, vision, values
W["en"].update(
    mv_h=["Level", "The question it answers", "The test it must pass"],
    mv_lv=[("Purpose and vision", "why it matters; where it wants to be"), ("Mission", "today's reason to exist"),
           ("Values", "how it behaves"), ("Strategic objectives", "what it measures")],
    mv_q=["Why do we matter, and where do we want to be in ten years?", "What do we do, for whom, and on what advantage do we win?",
          "How do we act when no rule says what to do?", "What will we achieve, how much, and by when?"],
    mv_t=["Inspiring and long term, yet it rules some options out", "Names all three elements; could not belong to a rival",
          "Few, and proved by decisions that cost something", "SMART, and traceable to the mission"],
    mv_axis="specific, short term   ↔   general, long term",
    mv_foot="Read down: each level makes the one above concrete. Read up: every objective traces back to the mission.",
    mv_desc="Description: the hierarchy of goals in four levels, purpose and vision, mission, values and strategic objectives, with the question each "
            "level answers and the test it must pass, from general and long term at the top to specific and short term at the bottom.",
    # case: what the purpose rules out
    pp_head=("Purpose and vision, drafted from the case",
             "Push the limits of cooking through creativity, and be the reference laboratory of culinary innovation"),
    pp_lt="Demand against seats, one season",
    pp_big="1 seat for every 250 requests",
    pp_sub="about 8,000 seats for about 2 million requests",
    pp_leg=["a seat", "a request turned away"],
    pp_rt="What the purpose rules out",
    pp_out=[("✗  Serving the demand", "about 8,000 diners a season, and no more"),
            ("✗  Opening all year", "about six months closed, creating in Barcelona"),
            ("✗  A stable menu", "a new menu every season: 1,846 dishes by 2011"),
            ("✗  Profit from the dining room", "it lost money; books and consulting paid")],
    pp_keep=("✓  What it keeps", "creativity as the engine of cooking"),
    pp_foot="“Be the best restaurant” rules out nothing; this purpose gives up four things a restaurant normally pursues.",
    pp_desc="Description: El Bulli's purpose and vision drafted from the case; a grid of 250 dots with one filled shows one seat for every 250 "
            "requests; beside it, the four things the purpose rules out, serving the demand, opening all year, a stable menu and profit from the "
            "dining room, and what it keeps, creativity.",
    # case: the mission
    ms_cand="A candidate mission:  “To be the best restaurant in the world”",
    ms_bad=[("What it does ✗", "a ranking, not an activity: it says nothing of what El Bulli does"),
            ("For whom ✗", "no customer named: diners, chefs, the world?"),
            ("Advantage ✗", "silent on how it wins: any ambitious rival could say it")],
    ms_good=[("What it does ✓", "invents dishes and techniques and serves them as a tasting menu"),
             ("For whom ✓", "diners who travel for a unique experience, and the chefs who learn from it"),
             ("Advantage ✓", "a creative team that spends half the year inventing, and the chef's reputation")],
    ms_from="from the case",
    ms_new="Draft mission: “We invent new dishes and techniques and serve them as a tasting menu to diners who travel for a unique "
           "experience, on a creative process no rival runs: half of every year spent creating.”",
    ms_foot="“Best in the world” is an outcome the guides awarded, not what El Bulli does: at most a vision.",
    ms_desc="Description: the candidate mission “to be the best restaurant in the world” fails what, for whom and advantage; below each failure, the "
            "element supplied by the case; at the bottom, the rewritten mission that joins the three.",
    # case: values
    va_h=["Value", "Decision it explains", "What it costs", "What it buys"],
    va_rows=[("Creativity before customers", "Open only about six months a year; the team creates in a Barcelona workshop the rest",
              "Half the possible covers: about 8,000 more diners a year if it opened all year (illustrative)",
              "A new menu every season: the advantage the mission names"),
             ("Generosity in sharing", "Publish every dish and technique in its catalogues and books",
              "Kitchens all over the world copy its techniques", "Reputation, and income from books, talks and consulting")],
    va_foot="Each value forces a choice that costs El Bulli something: that is what makes it a value, not decoration.",
    va_desc="Description: two El Bulli values, creativity before customers and generosity in sharing, each followed by the decision it explains, what "
            "that decision costs and what it buys.",
    # case: 2011
    ch_h=["Restaurant, to 2011", "Foundation, from 2011"], ch_date="30 July 2011",
    ch_rows=[("Purpose and vision", "Kept: creativity as the engine of cooking", None),
             ("Mission", "Invent dishes and serve them to about 8,000 diners a season",
              "Research creativity and share it with chefs, companies and the public"),
             ("Values", "Kept: creativity first; generosity in sharing", None),
             ("Objectives", "A new menu every season",
              "Research, archives and exhibitions; since 2023 the elBulli1846 museum-laboratory on the old site")],
    ch_why="Why: the restaurant did not pay its way. The mission changed with the conditions; the purpose and the values are what stayed.",
    ch_desc="Description: a timeline cut by 30 July 2011: the purpose and vision and the values run across the date unchanged; the mission and the "
            "objectives of the restaurant are rewritten for the foundation.",
)
W["es"].update(
    mv_h=["Nivel", "La pregunta que responde", "La prueba que debe superar"],
    mv_lv=[("Propósito y visión", "por qué importa; adónde quiere llegar"), ("Misión", "la razón de ser de hoy"),
           ("Valores", "cómo se comporta"), ("Objetivos estratégicos", "qué mide")],
    mv_q=["¿Por qué importamos y dónde queremos estar dentro de diez años?", "¿Qué hacemos, para quién y sobre qué ventaja ganamos?",
          "¿Cómo actuamos cuando ninguna regla dice qué hacer?", "¿Qué lograremos, cuánto y para cuándo?"],
    mv_t=["Inspira y mira lejos, pero descarta opciones", "Nombra los tres elementos; no podría ser de un rival",
          "Pocos, y demostrados con decisiones que cuestan algo", "SMART y vinculados a la misión"],
    mv_axis="específico, corto plazo   ↔   general, largo plazo",
    mv_foot="Hacia abajo, cada nivel concreta el de arriba. Hacia arriba, todo objetivo remonta a la misión.",
    mv_desc="Descripción: la jerarquía de objetivos en cuatro niveles, propósito y visión, misión, valores y objetivos estratégicos, con la pregunta "
            "que responde cada nivel y la prueba que debe superar, de lo general y a largo plazo arriba a lo específico y a corto plazo abajo.",
    pp_head=("Propósito y visión, redactados a partir del caso",
             "Llevar la cocina al límite con la creatividad y ser el laboratorio de referencia de la innovación culinaria"),
    pp_lt="Demanda frente a plazas, una temporada",
    pp_big="1 plaza por cada 250 peticiones",
    pp_sub="unas 8.000 plazas para unos 2 millones de peticiones",
    pp_leg=["una plaza", "una petición rechazada"],
    pp_rt="Lo que el propósito descarta",
    pp_out=[("✗  Atender la demanda", "unos 8.000 comensales por temporada, y no más"),
            ("✗  Abrir todo el año", "unos seis meses cerrado, creando en Barcelona"),
            ("✗  Un menú estable", "un menú nuevo cada temporada: 1.846 platos en 2011"),
            ("✗  Ganar dinero con el comedor", "perdía dinero; pagaban libros y consultoría")],
    pp_keep=("✓  Lo que mantiene", "la creatividad como motor de la cocina"),
    pp_foot="«Ser el mejor restaurante» no descarta nada; este propósito renuncia a cuatro cosas de un restaurante normal.",
    pp_desc="Descripción: el propósito y la visión de El Bulli redactados a partir del caso; una cuadrícula de 250 puntos con uno relleno muestra una "
            "plaza por cada 250 peticiones; al lado, las cuatro cosas que descarta el propósito, atender la demanda, abrir todo el año, un menú "
            "estable y ganar dinero con el comedor, y lo que mantiene, la creatividad.",
    ms_cand="Una misión candidata:  «Ser el mejor restaurante del mundo»",
    ms_bad=[("Qué hace ✗", "un ranking, no una actividad: no dice qué hace El Bulli"),
            ("Para quién ✗", "no nombra al cliente: ¿comensales, cocineros, el mundo?"),
            ("Ventaja ✗", "no dice cómo gana: cualquier rival ambicioso podría firmarla")],
    ms_good=[("Qué hace ✓", "inventa platos y técnicas y los sirve como menú degustación"),
             ("Para quién ✓", "comensales que viajan en busca de una experiencia única, y los cocineros que aprenden de ella"),
             ("Ventaja ✓", "un equipo creativo que dedica medio año a inventar y la reputación del chef")],
    ms_from="del caso",
    ms_new="Borrador de misión: «Inventamos platos y técnicas nuevos y los servimos como menú degustación a comensales que viajan en busca de "
           "una experiencia única, con un proceso creativo que ningún rival tiene: medio año dedicado a crear.»",
    ms_foot="«El mejor del mundo» es un resultado que otorgaron las guías, no lo que hace El Bulli: como mucho, una visión.",
    ms_desc="Descripción: la misión candidata «ser el mejor restaurante del mundo» falla en qué hace, para quién y ventaja; bajo cada fallo, el elemento "
            "que aporta el caso; abajo, la misión reformulada que une los tres.",
    va_h=["Valor", "Decisión que explica", "Lo que cuesta", "Lo que compra"],
    va_rows=[("La creatividad antes que el cliente", "Abrir solo unos seis meses al año; el resto, el equipo crea en un taller en Barcelona",
              "La mitad de los cubiertos posibles: unos 8.000 comensales más al año si abriera todo el año (ilustrativo)",
              "Un menú nuevo cada temporada: la ventaja que nombra la misión"),
             ("Generosidad al compartir", "Publicar cada plato y cada técnica en sus catálogos y libros",
              "Cocinas de todo el mundo copian sus técnicas", "Reputación e ingresos por libros, conferencias y consultoría")],
    va_foot="Cada valor obliga a una elección que le cuesta algo a El Bulli: por eso es un valor y no decoración.",
    va_desc="Descripción: dos valores de El Bulli, la creatividad antes que el cliente y la generosidad al compartir, cada uno seguido de la decisión "
            "que explica, lo que cuesta esa decisión y lo que compra.",
    ch_h=["Restaurante, hasta 2011", "Fundación, desde 2011"], ch_date="30 de julio de 2011",
    ch_rows=[("Propósito y visión", "Se mantiene: la creatividad como motor de la cocina", None),
             ("Misión", "Inventar platos y servirlos a unos 8.000 comensales por temporada",
              "Investigar la creatividad y compartirla con cocineros, empresas y el público"),
             ("Valores", "Se mantienen: la creatividad primero; generosidad al compartir", None),
             ("Objetivos", "Un menú nuevo cada temporada",
              "Investigación, archivo y exposiciones; desde 2023, el museo-laboratorio elBulli1846 en el antiguo local")],
    ch_why="Por qué: el restaurante no cubría sus costes. La misión cambió con las condiciones; el propósito y los valores son lo que se quedó.",
    ch_desc="Descripción: una línea de tiempo cortada por el 30 de julio de 2011: el propósito y la visión y los valores la cruzan sin cambios; la "
            "misión y los objetivos del restaurante se reescriben para la fundación.",
)

_LV_TONES = ["solid_blue", "blue", "purple", "green"]


def _ladder(s, x, y, h=20):
    s.line(x, y + 4, x, y + h, color="blue", sw=1.6)
    s.path("M%d,%d L%d,%d L%d,%d" % (x - 6, y + 14, x, y + 2, x + 6, y + 14), color="blue", sw=1.6)
    s.path("M%d,%d L%d,%d L%d,%d" % (x - 6, y + h - 10, x, y + h + 2, x + 6, y + h - 10), color="blue", sw=1.6)


def fig_mvv_frame(L):
    """The framework: four levels, the question each answers and the test it must pass; no company."""
    w = W[L]
    s = Svg(640, 318, w["mv_desc"])
    for x, t in zip((115, 316, 530), w["mv_h"]):
        s.text(x, 18, t, size=11, bold=True, color="muted")
    for i in range(4):
        y = 28 + i * 66
        lv, sub = w["mv_lv"][i]
        s.box(40, y, 150, 58, sub, title=lv, tone=_LV_TONES[i], size=10, title_size=11.5)
        s.box(206, y, 220, 58, w["mv_q"][i], tone="white", size=10.5)
        s.box(442, y, 178, 58, w["mv_t"][i], tone="grey", size=10.5)
        s.arrow(191, y + 29, 204, y + 29, color="muted", sw=1.2)
        s.arrow(427, y + 29, 440, y + 29, color="muted", sw=1.2)
    _ladder(s, 22, 30, 256)
    s.vtext(12, 158, w["mv_axis"], size=10, color="blue")
    s.text(330, 308, w["mv_foot"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mvv_purpose(L):
    """Case: what El Bulli's purpose rules out: one seat for every 250 requests (a dot grid), and four things a restaurant normally pursues."""
    w = W[L]
    s = Svg(640, 318, w["pp_desc"])
    s.box(20, 8, 600, 50, w["pp_head"][1], title=w["pp_head"][0], tone="solid_blue", size=10.5, title_size=10.5, pad=12)
    # left: 250 dots, one of them a seat
    s.text(160, 82, w["pp_lt"], size=11, bold=True)
    pitch, x0, y0 = 10.4, 35, 96
    for r in range(10):
        for c in range(25):
            fill = C["green"] if (r, c) == (0, 0) else C["light"]
            s.raw('<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s"/>' % (x0 + c * pitch, y0 + r * pitch, fill))
    s.raw('<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="%s" stroke-width="1.5"/>' % (x0, y0, C["green"]))
    s.text(160, 222, w["pp_big"], size=16, bold=True, color="green")
    s.text(160, 240, w["pp_sub"], size=10, color="muted")
    a, b = w["pp_leg"]
    lx = 160 - (26 + text_width(a, 10) + 22 + text_width(b, 10)) / 2
    s.raw('<circle cx="%.1f" cy="262" r="4" fill="%s"/>' % (lx + 4, C["green"]))
    s.text(lx + 13, 266, a, size=10, color="muted", anchor="start")
    lx2 = lx + 13 + text_width(a, 10) + 22
    s.raw('<circle cx="%.1f" cy="262" r="4" fill="%s"/>' % (lx2, C["light"]))
    s.text(lx2 + 9, 266, b, size=10, color="muted", anchor="start")
    for j, ln in enumerate(wrap(w["pp_foot"], 280, 10)):
        s.text(20, 288 + 13 * j, ln, size=10, color="muted", italic=True, anchor="start")
    # right: what it rules out, and what it keeps
    s.text(470, 82, w["pp_rt"], size=11, bold=True, color="red")
    for i, (t, n) in enumerate(w["pp_out"]):
        s.box(320, 90 + i * 46, 300, 40, n, title=t, tone="red", size=10, title_size=10.5, align="start", pad=10)
    s.box(320, 274, 300, 40, w["pp_keep"][1], title=w["pp_keep"][0], tone="green", size=10, title_size=10.5, align="start", pad=10)
    return s.render()


def ex_mission(L):
    """Case: a weak candidate mission fails the three elements; the case supplies each one; the rewrite joins them."""
    w = W[L]
    s = Svg(640, 322, w["ms_desc"])
    s.box(20, 8, 600, 32, w["ms_cand"], tone="orange", size=11.5, bold=True)
    for i in range(3):
        x = 20 + i * 207
        t, b = w["ms_bad"][i]
        s.box(x, 50, 186, 64, b, title=t, tone="red", size=10, title_size=11)
        s.arrow(x + 93, 115, x + 93, 133, color="green", sw=1.4)
        s.text(x + 99, 128, w["ms_from"], size=9.5, color="green", anchor="start")
        t, b = w["ms_good"][i]
        s.box(x, 134, 186, 74, b, title=t, tone="green", size=10, title_size=11)
        s.arrow(x + 93, 209, x + 93, 225, color="blue", sw=1.4)
    s.box(20, 226, 600, 62, w["ms_new"], tone="solid_blue", size=10.5, pad=26)
    s.text(320, 310, w["ms_foot"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_values(L):
    """Case: each El Bulli value, the decision it explains, what it costs and what it buys."""
    w = W[L]
    s = Svg(640, 296, w["va_desc"])
    xs = [20, 174, 328, 482]
    for x, t in zip(xs, w["va_h"]):
        s.text(x + 69, 18, t, size=11, bold=True, color="muted")
    tones = ["purple", "white", "red", "green"]
    for r, row in enumerate(w["va_rows"]):
        y = 28 + r * 118
        for j, (x, t) in enumerate(zip(xs, row)):
            s.box(x, y, 138, 108, t, tone=tones[j], size=10.5, bold=j == 0)
            if j:
                s.arrow(x - 15, y + 54, x - 1, y + 54, color="muted", sw=1.3)
    s.text(320, 286, w["va_foot"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mvv_2011(L):
    """Case: the hierarchy before and after 2011; purpose and values kept, mission and objectives rewritten."""
    w = W[L]
    s = Svg(640, 340, w["ch_desc"])
    mid = 330
    s.text(170, 18, w["ch_h"][0], size=11, bold=True, color="muted")
    s.text(490, 18, w["ch_h"][1], size=11, bold=True, color="orange")
    s.line(mid, 34, mid, 290, color="orange", sw=1.6, dash="5 4")
    s.pill(mid, 24, w["ch_date"], tone="solid_orange", size=9.5, anchor="middle", h=18, pad=7)
    lcol = {0: "blue", 1: "blue", 2: "purple", 3: "green"}
    for i, (lv, before, after) in enumerate(w["ch_rows"]):
        y = (56, 116, 184, 244)[i]
        s.text(20, y - 6, lv, size=10.5, bold=True, color=lcol[i], anchor="start")
        if after:
            s.box(20, y, 290, 42, before, tone="white", size=10)
            s.arrow(312, y + 21, 348, y + 21, color="orange", sw=1.5)
            s.box(350, y, 270, 42, after, tone="orange", size=10)
        else:
            s.rect(20, y, 600, 34, fill="grey", stroke="line", rx=17)
            s.text(320, y + 21, before, size=10.5, bold=True)
            s.arrow(560, y + 17, 612, y + 17, color="muted", sw=1.4)
    s.box(20, 298, 600, 38, w["ch_why"], tone="blue", size=10, pad=22)
    return s.render()


# ====================================================================== 2.2 objectives
W["en"].update(
    sm_t="The SMART check of one target",
    sm_rows=[("S", "Specific", "one variable, one scope: read it in the wording", False),
             ("M", "Measurable", "a unit and a source: read it in the wording", False),
             ("A", "Achievable", "compute the growth it implies against history", True),
             ("R", "Relevant", "trace it up to an element of the mission", True),
             ("T", "Time-bound", "a date, and a date for the review", False)],
    ok_t="OKR: Objectives and Key Results",
    ok_lv=[("Strategic objective", "SMART, several years", "solid_blue"), ("OKR objective", "qualitative, one quarter: the direction", "blue"),
           ("Key results (2 to 5)", "from a start value to a target; each scored from 0 to 1", "green"),
           ("Initiatives", "tasks: done or not done, never scored", "grey")],
    ok_f="Score = (reached − start) / (target − start). An average of 0.6–0.7 is a good stretch; 1.0 every quarter means too easy",
    ok_kpi="A KPI is watched all the time, with or without a target",
    of_desc="Description: left, the five SMART letters with the test for each, achievable and relevant marked as needing analysis; right, the OKR "
            "cascade from a strategic objective to an OKR objective, its key results and the initiatives, with the scoring formula.",
    # case: the target annotated
    sa_lab="The target as written (December 2022)",
    sa_seg=[("Earn ", None), ("30% of revenue", "M"), (" ", None), ("outside Iberia", "S"), (" ", None), ("by 2027", "T")],
    sa_note={"S": "one variable, one scope", "M": "a unit: a share of revenue", "T": "a date: the end of 2027"},
    sa_R=("Relevant ✓", "it serves the board's goal of growing abroad"),
    sa_A=("Achievable ✗", "€84m abroad against €21m today: ×4.0 in one year"),
    sa_rw_lab="The rewrite passes all five",
    sa_rw="Earn 15% of revenue outside Iberia by end-2028, with Mexico at break-even first",
    sa_rw_note="A: about €35m abroad, +30% a year from €21m, a stretch but possible; reviewed every quarter",
    sa_foot="Three letters can be read in the words, R in the mission; only the arithmetic shows that the A fails.",
    sa_desc="Description: Termoibérica's target written out, with the words that make it specific, measurable and time-bound underlined, "
            "relevant marked as passing and achievable as failing, ×4.0 in one year; below, the rewrite to 15 percent by the end of 2028 that passes all five.",
    # case: the calculation
    tc_in="Inputs: Iberia sells €192m (Exhibit 1), assumed to grow 2% a year; abroad sells €21.0m in 2026; target: 30% outside Iberia by 2027",
    tc_steps=["Iberia in 2027 = 192 × 1.02 = **€195.8m**", "Iberia must be 70% of the total: 195.8 / 0.7 = **€279.8m**",
              "Abroad = 279.8 − 195.8 = **€84.0m**, that is 84.0 / 21.0 = **×4.0** in one year",
              "Rewrite, 15% by 2028: Iberia = 192 × 1.02² = €199.8m; abroad = 199.8 × 0.15 / 0.85 = **€35.3m**",
              "Growth needed: (35.3 / 21.0)^½ − 1 = **+30% a year**: stretching but possible"],
    tc_bt="Sales abroad needed (€m)", tc_bars=["today", "2028 at 15%", "2027 at 30%"], tc_foot="×4.0 in one year fails the A",
    tc_desc="Description: step-by-step check of the target of 30 percent of revenue abroad by 2027: it needs 84.0 million euros abroad, four times "
            "today's 21.0; the rewrite of 15 percent by 2028 needs 35.3 million, about 30 percent growth a year.",
    # case: OKR scored
    ok2_obj=("Objective for Mexico, next quarter", "Win the trust of Mexican installers"),
    ok2_up="It serves the strategic objective: 15% of revenue abroad by end-2028",
    ok2_krs=[("KR1  Certified installers", 35, 200, 167, "35", "200", "167"),
             ("KR2  Claims per 100 units", 4.8, 2.0, 3.4, "4.8", "2.0", "3.4"),
             ("KR3  Lead time in weeks", 6, 2, 2.4, "6", "2", "2.4")],
    ok2_st="start", ok2_tg="target",
    ok2_avg="average score", ok2_sum="(0.8 + 0.5 + 0.9) / 3",
    ok2_band="0.6–0.7: a good stretch", ok2_easy="1.0 every quarter: too easy",
    ok2_init="Initiative, not scored: a certification course in Monterrey, done or not done",
    ok2_foot="Start values from Exhibit 1; the results reached are illustrative.",
    ok2_desc="Description: Termoibérica's quarterly OKR for Mexico: three key results drawn as tracks from start to target, reached at 0.8, 0.5 "
             "and 0.9 of the way; the average, 0.73, sits just above the 0.6 to 0.7 band of a good stretch; the certification course is an initiative, not scored.",
    # case: incentives
    in_l="As set in the case: one number", in_r="A set that protects itself (proposal)",
    in_target="Target in units sold; 80% of each manager's bonus on volume",
    in_eff=["Mexico sold with 30% discounts to hit the number: operating margin −8.5%",
            "Chile turned down orders it could not deliver on time, and was ranked badly",
            "The board saw sales and margin only: nobody knew how many installers abroad were certified"],
    in_kr=[("Sales abroad €21m → €27m", "the growth itself"), ("Mexico's operating margin −8.5% → 0%", "guards against discounts"),
           ("Certified installers abroad 57 → 250", "guards against selling with no network"),
           ("Claims per 100 units in Mexico 4.8 → 3.0", "guards against a product that fails")],
    in_bonus="Bonus on the whole set: no number can be hit at the expense of the others",
    in_desc="Description: left, Termoibérica's units-only target and volume bonus with its effects: 30 percent discounts in Mexico, orders refused in "
            "Chile, a board blind to installers; right, a proposed set of four key results that guard each other.",
)
W["es"].update(
    sm_t="La prueba SMART de una meta",
    sm_rows=[("S", "Específico", "una variable, un ámbito: se lee en el enunciado", False),
             ("M", "Medible", "una unidad y una fuente: se lee en el enunciado", False),
             ("A", "Alcanzable", "calcula el crecimiento que exige frente al histórico", True),
             ("R", "Relevante", "remóntalo a un elemento de la misión", True),
             ("T", "Temporal", "una fecha, y otra para la revisión", False)],
    ok_t="OKR: Objetivos y Resultados Clave",
    ok_lv=[("Objetivo estratégico", "SMART, varios años", "solid_blue"), ("Objetivo OKR", "cualitativo, un trimestre: la dirección", "blue"),
           ("Resultados clave (2 a 5)", "de un inicio a una meta; cada uno puntúa de 0 a 1", "green"),
           ("Iniciativas", "tareas: hechas o no hechas, nunca puntúan", "grey")],
    ok_f="Puntuación = (alcanzado − inicio) / (meta − inicio). Una media de 0,6–0,7 es buena exigencia; 1,0 cada trimestre, demasiado fácil",
    ok_kpi="Un KPI se vigila siempre, con o sin meta",
    of_desc="Descripción: a la izquierda, las cinco letras SMART con la prueba de cada una, alcanzable y relevante marcadas porque exigen análisis; a la "
            "derecha, la cascada OKR del objetivo estratégico al objetivo OKR, sus resultados clave y las iniciativas, con la fórmula de puntuación.",
    sa_lab="La meta tal como está (diciembre de 2022)",
    sa_seg=[("Obtener el ", None), ("30% de la facturación", "M"), (" ", None), ("fuera de Iberia", "S"), (" ", None), ("en 2027", "T")],
    sa_note={"S": "una variable, un ámbito", "M": "una unidad: un peso sobre la facturación", "T": "una fecha: finales de 2027"},
    sa_R=("Relevante ✓", "sirve al objetivo del consejo de crecer fuera"),
    sa_A=("Alcanzable ✗", "84 M€ fuera frente a 21 M€ hoy: ×4,0 en un año"),
    sa_rw_lab="La reformulación cumple las cinco",
    sa_rw="Obtener el 15% de la facturación fuera de Iberia a finales de 2028, con México antes en punto muerto",
    sa_rw_note="A: unos 35 M€ fuera, +30% al año desde 21 M€, exigente pero posible; revisada cada trimestre",
    sa_foot="Tres letras se leen en las palabras y la R en la misión; solo las cuentas muestran que la A falla.",
    sa_desc="Descripción: la meta de Termoibérica escrita, con subrayadas las palabras que la hacen específica, medible y temporal, relevante "
            "marcada como cumplida y alcanzable como fallida, ×4,0 en un año; debajo, la reformulación al 15 por ciento a finales de 2028 que cumple las cinco.",
    tc_in="Datos: Iberia vende 192 M€ (Anexo 1), con un crecimiento supuesto del 2% anual; fuera vende 21,0 M€ en 2026; meta: 30% fuera de Iberia en 2027",
    tc_steps=["Iberia en 2027 = 192 × 1,02 = **195,8 M€**", "Iberia debe ser el 70% del total: 195,8 / 0,7 = **279,8 M€**",
              "Fuera = 279,8 − 195,8 = **84,0 M€**, es decir, 84,0 / 21,0 = **×4,0** en un año",
              "Reformulada, 15% en 2028: Iberia = 192 × 1,02² = 199,8 M€; fuera = 199,8 × 0,15 / 0,85 = **35,3 M€**",
              "Crecimiento necesario: (35,3 / 21,0)^½ − 1 = **+30% al año**: exigente pero posible"],
    tc_bt="Ventas fuera necesarias (M€)", tc_bars=["hoy", "2028 al 15%", "2027 al 30%"], tc_foot="×4,0 en un año: falla la A",
    tc_desc="Descripción: comprobación paso a paso de la meta del 30 por ciento de la facturación fuera en 2027: exige 84,0 millones de euros fuera, cuatro "
            "veces los 21,0 de hoy; la reformulación del 15 por ciento en 2028 exige 35,3 millones, en torno a un 30 por ciento de crecimiento al año.",
    ok2_obj=("Objetivo para México, próximo trimestre", "Ganar la confianza del instalador mexicano"),
    ok2_up="Sirve al objetivo estratégico: 15% de la facturación fuera a finales de 2028",
    ok2_krs=[("RC1  Instaladores certificados", 35, 200, 167, "35", "200", "167"),
             ("RC2  Reclamaciones por 100 equipos", 4.8, 2.0, 3.4, "4,8", "2,0", "3,4"),
             ("RC3  Plazo de entrega en semanas", 6, 2, 2.4, "6", "2", "2,4")],
    ok2_st="inicio", ok2_tg="meta",
    ok2_avg="puntuación media", ok2_sum="(0,8 + 0,5 + 0,9) / 3",
    ok2_band="0,6–0,7: buena exigencia", ok2_easy="1,0 cada trimestre: demasiado fácil",
    ok2_init="Iniciativa, no puntúa: un curso de certificación en Monterrey, hecho o no hecho",
    ok2_foot="Valores iniciales del Anexo 1; los resultados alcanzados son ilustrativos.",
    ok2_desc="Descripción: el OKR trimestral de Termoibérica para México: tres resultados clave dibujados como pistas del inicio a la meta, "
             "recorridas en 0,8, 0,5 y 0,9; la media, 0,73, queda justo por encima de la franja de 0,6 a 0,7 de buena exigencia; el curso de certificación es una iniciativa y no puntúa.",
    in_l="Tal como estaba en el caso: una sola cifra", in_r="Un conjunto que se protege solo (propuesta)",
    in_target="Meta en unidades vendidas; el 80% del bonus de cada director, ligado al volumen",
    in_eff=["México vendió con descuentos del 30% para cumplir la cifra: margen operativo −8,5%",
            "Chile rechazó pedidos que no podía entregar a tiempo y quedó mal clasificado",
            "El consejo solo veía ventas y margen: nadie sabía cuántos instaladores había certificados fuera"],
    in_kr=[("Ventas fuera 21 → 27 M€", "el crecimiento en sí"), ("Margen operativo de México −8,5% → 0%", "frena los descuentos"),
           ("Instaladores certificados fuera 57 → 250", "frena vender sin red"),
           ("Reclamaciones por 100 equipos en México 4,8 → 3,0", "frena vender un producto que falla")],
    in_bonus="Bonus sobre el conjunto: ninguna cifra puede cumplirse a costa de las demás",
    in_desc="Descripción: a la izquierda, la meta de Termoibérica en unidades y el bonus por volumen con sus efectos: descuentos del 30 por ciento en "
            "México, pedidos rechazados en Chile, un consejo que no veía a los instaladores; a la derecha, un conjunto propuesto de cuatro resultados clave que se protegen entre sí.",
)


def _smart_row(s, x, y, w_, letter, name, note, warn, size=10.5):
    if warn:
        s.rect(x, y, w_, 44, fill="orange_s", stroke="orange", rx=6)
    s.circle(x + 18, y + 22, 12, tone="solid_orange" if warn else "solid_blue", text=letter, size=12, bold=True)
    s.text(x + 38, y + 18, name, size=11, bold=True, anchor="start")
    s.text(x + 38, y + 33, note, size=size, color="muted", anchor="start")


def fig_obj_frame(L):
    """The framework: the five SMART tests (left) and the OKR cascade with its scoring rule (right); no company."""
    w = W[L]
    s = Svg(640, 334, w["of_desc"])
    s.text(160, 16, w["sm_t"], size=11.5, bold=True)
    for i, (l, name, note, warn) in enumerate(w["sm_rows"]):
        _smart_row(s, 20, 28 + i * 52, 290, l, name, note, warn, size=10)
    rx = 336
    s.text(478, 16, w["ok_t"], size=11.5, bold=True)
    ys = [26, 84, 142, 204]
    hs = [38, 38, 42, 38]
    for i, ((t, sub, tone), y, h) in enumerate(zip(w["ok_lv"], ys, hs)):
        s.box(rx, y, 284, h, sub, title=t, tone=tone, size=10, title_size=11, pad=18)
        if i < 3:
            s.arrow(rx + 142, y + h + 2, rx + 142, ys[i + 1] - 2, color="fg", sw=1.3)
    s.box(rx, 252, 284, 56, w["ok_f"], tone="blue", size=10, pad=18)
    s.text(rx, 324, w["ok_kpi"], size=10, color="muted", anchor="start", italic=True)
    return s.render()


def ex_smart(L):
    """Case: the target written out, the words that pass S, M and T underlined, R passing and A failing; then the rewrite."""
    w = W[L]
    s = Svg(640, 318, w["sa_desc"])
    s.text(320, 16, w["sa_lab"], size=11, bold=True, color="orange")
    s.rect(20, 24, 600, 46, fill="white", stroke="line", rx=7)
    fs = 16
    tw = sum(text_width(seg, fs, True) for seg, _ in w["sa_seg"])
    x = 320 - tw / 2
    marks = []
    for seg, letter in w["sa_seg"]:
        sw_ = text_width(seg, fs, True)
        s.text(x, 53, seg, size=fs, bold=True, anchor="start", color="blue" if letter else "fg")
        if letter:
            s.line(x, 59, x + sw_, 59, color="blue", sw=2.4)
            marks.append((x + sw_ / 2, letter))
        x += sw_
    for (sx, letter), cx in zip(marks, (150, 320, 490)):
        s.line(sx, 60, cx, 86, color="blue", sw=1.2)
        s.circle(cx, 98, 12, tone="solid_blue", text=letter, size=12, bold=True)
        s.text(cx + 17, 103, "✓", size=13, bold=True, color="green", anchor="start")
        for j, ln in enumerate(wrap(w["sa_note"][letter], 150, 9.5)):
            s.text(cx, 125 + 12 * j, ln, size=9.5, color="muted")
    for k, ((t_, n), tone, letter) in enumerate(((w["sa_R"], "green", "R"), (w["sa_A"], "red", "A"))):
        bx = 20 + k * 310
        s.box(bx, 152, 290, 52, n, title=t_, tone=tone, size=10, title_size=11, align="start", pad=44)
        s.circle(bx + 22, 178, 12, tone="solid_blue" if tone == "green" else "solid_red", text=letter, size=12, bold=True)
    s.text(320, 224, w["sa_rw_lab"], size=11, bold=True, color="green")
    s.box(20, 232, 600, 34, w["sa_rw"], tone="green", size=11, bold=True, pad=12)
    s.text(320, 284, w["sa_rw_note"], size=10, color="green")
    s.text(320, 308, w["sa_foot"], size=10, color="muted", italic=True)
    return s.render()


def _step(s, x, y, w_, h, n, text, tone="white", ntone="solid_blue", size=10.5):
    f, st, _ = TONES[tone]
    s.rect(x, y, w_, h, fill=f, stroke=st, rx=7)
    s.circle(x + 17, y + h / 2, 10, tone=ntone, text=n, size=10.5, bold=True)
    s.box(x + 30, y, w_ - 32, h, text, tone="none", size=size, align="start", pad=20)


def ex_achievable(L):
    """Case: the arithmetic of the A, and the rewrite."""
    w = W[L]
    s = Svg(640, 314, w["tc_desc"])
    s.box(20, 8, 370, 46, w["tc_in"], tone="grey", size=10)
    tones = [("white", "solid_blue")] * 2 + [("red", "solid_red")] + [("green", "solid_green")] * 2
    for i, (t, (tone, nt)) in enumerate(zip(w["tc_steps"], tones)):
        _step(s, 20, 62 + i * 50, 370, 44, str(i + 1), t, tone=tone, ntone=nt)
    s.text(515, 22, w["tc_bt"], size=11.5, bold=True)
    base, k = 276, 2.6
    for j, (lab, v, c) in enumerate(zip(w["tc_bars"], (21.0, 35.3, 84.0), ("grey", "green", "red"))):
        x = 420 + j * 70
        fill = C["light"] if c == "grey" else C[c]
        s.rect(x, base - v * k, 50, v * k, fill=fill, stroke=fill, rx=2, opacity=None if c == "grey" else 0.85)
        s.text(x + 25, base - v * k - 6, num(L, v, 1), size=10.5, bold=True)
        s.text(x + 25, base + 14, lab, size=10, color="muted")
    s.line(410, base, 620, base, color="muted")
    s.text(515, 308, w["tc_foot"], size=10.5, bold=True, color="red")
    return s.render()


def ex_okr(L):
    """Case: the quarter's OKR for Mexico, each key result a track from start to target with the point reached, and the average score."""
    w = W[L]
    s = Svg(640, 314, w["ok2_desc"])
    s.box(20, 8, 410, 42, w["ok2_obj"][1], title=w["ok2_obj"][0], tone="blue", size=11, title_size=10, pad=10, bold=True)
    s.text(20, 66, w["ok2_up"], size=9.5, color="muted", anchor="start", italic=True)
    x0, tl = 30, 330
    scores = []
    for i, (lab, st, tg, rc, st_t, tg_t, rc_t) in enumerate(w["ok2_krs"]):
        y = 112 + i * 60
        sc = (rc - st) / (tg - st)
        scores.append(round(sc, 1))
        col = C["green"] if sc >= 0.7 else C["orange"]
        s.text(20, y - 22, lab, size=10.5, bold=True, anchor="start")
        s.rect(x0, y - 4, tl, 8, fill=C["light"], stroke=C["light"], rx=4)
        s.rect(x0, y - 4, tl * sc, 8, fill=col, stroke=col, rx=4, opacity=0.9)
        s.raw('<circle cx="%.1f" cy="%.1f" r="6.5" fill="#ffffff" stroke="%s" stroke-width="2"/>' % (x0 + tl * sc, y, col))
        s.text(x0 + tl * sc, y - 10, rc_t, size=10, bold=True, color=col)
        s.text(x0, y + 18, "%s %s" % (w["ok2_st"], st_t), size=9.5, color="muted", anchor="start")
        s.text(x0 + tl, y + 18, "%s %s" % (w["ok2_tg"], tg_t), size=9.5, color="muted", anchor="end")
        s.text(x0 + tl + 18, y + 5, num(L, sc, 1), size=15, bold=True, color=col, anchor="start")
    avg = sum(scores) / len(scores)
    cx = 548
    s.rect(466, 8, 154, 236, fill="grey", stroke="line", rx=8)
    s.text(cx, 40, w["ok2_sum"], size=10, color="muted")
    s.text(cx, 84, num(L, avg, 2), size=34, bold=True, color="green")
    s.text(cx, 104, w["ok2_avg"], size=10.5, bold=True, color="green")
    sx, sw_ = 484, 128
    s.rect(sx, 140, sw_, 10, fill=C["white"], stroke=C["line"], rx=5)
    s.rect(sx + 0.6 * sw_, 140, 0.1 * sw_, 10, fill=C["green_s"], stroke=C["green"], rx=0)
    s.polygon([(sx + avg * sw_ - 6, 130), (sx + avg * sw_ + 6, 130), (sx + avg * sw_, 138)], fill=C["green"], stroke=C["green"])
    s.text(sx, 164, "0", size=9.5, color="muted")
    s.text(sx + sw_, 164, "1", size=9.5, color="muted")
    for j, ln in enumerate(wrap(w["ok2_band"], 140, 9.5) + wrap(w["ok2_easy"], 140, 9.5)):
        s.text(cx, 190 + 13 * j, ln, size=9.5, color="muted")
    s.box(20, 266, 410, 28, w["ok2_init"], tone="dashed", size=10, pad=8)
    for j, ln in enumerate(wrap(w["ok2_foot"], 150, 9)):
        s.text(cx, 268 + 12 * j, ln, size=9, color="muted", italic=True)
    return s.render()


def ex_incentives(L):
    """Case: a units-only bonus and its effects, against a set of key results that guard each other."""
    w = W[L]
    s = Svg(640, 318, w["in_desc"])
    s.text(160, 16, w["in_l"], size=11.5, bold=True, color="red")
    s.box(20, 26, 280, 46, w["in_target"], tone="solid_red", size=10.5)
    for i, t in enumerate(w["in_eff"]):
        y = 92 + i * 66
        s.box(34, y, 266, 56, t, tone="red", size=10.5)
    s.line(10, 49, 10, 92 + 2 * 66 + 28, color="red", sw=1.3)
    for i in range(3):
        s.arrow(10, 92 + i * 66 + 28, 32, 92 + i * 66 + 28, color="red", sw=1.3)
    s.line(10, 49, 19, 49, color="red", sw=1.3)
    rx = 330
    s.text(475, 16, w["in_r"], size=11.5, bold=True, color="green")
    for i, (kr, why) in enumerate(w["in_kr"]):
        y = 26 + i * 54
        s.rect(rx, y, 290, 46, fill="white" if i else "grey", stroke="green" if i else "line", rx=6)
        s.text(rx + 10, y + 19, kr, size=10.5, bold=True, anchor="start")
        s.text(rx + 10, y + 36, why, size=10, color="green" if i else "muted", anchor="start")
    s.box(rx, 246, 290, 56, w["in_bonus"], tone="solid_green", size=10.5)
    return s.render()


# ====================================================================== 2.3 stakeholders
W["en"].update(
    st_P="Power", st_L="Legitimacy", st_U="Urgency", st_none="8 = none of the three: not a stakeholder",
    st_cls=[("Definitive: all three", "green", [(7, "solid_green", "Definitive: attend to them first")]),
            ("Expectant: two attributes", "orange", [(4, "orange", "Dominant: power + legitimacy"), (5, "orange", "Dangerous: power + urgency"),
                                                     (6, "orange", "Dependent: legitimacy + urgency")]),
            ("Latent: one attribute", "muted", [(1, "grey", "Dormant: power"), (2, "grey", "Discretionary: legitimacy"),
                                               (3, "grey", "Demanding: urgency")])],
    pi_t="Power–interest grid (Mendelow)",
    pi_q=["Keep satisfied", "Manage closely", "Monitor", "Keep informed"], pi_hi="high", pi_lo="low", pi_int="interest →", pi_pow="power →",
    sf_desc="Description: left, three overlapping circles, power, legitimacy and urgency, with seven numbered classes; top right, the classes grouped as "
            "definitive, expectant and latent; bottom right, the power-interest grid with its four actions.",
    # case: classes as an attention ladder
    sk_tiers=[("Definitive", "all three: attend first", "solid_green"), ("Expectant", "two attributes", "solid_orange"),
              ("Latent", "one attribute", "solid_dark")],
    sk_g=[("A", "Owners (Adrià and Soler)", (1, 1, 1), "Definitive", "they decide what El Bulli is and when it opens"),
          ("B", "Creative team", (1, 1, 0), "Dominant", "they hold the advantage, and could leave"),
          ("C", "Critics and guides", (1, 1, 0), "Dominant", "their rankings fill or empty the book"),
          ("D", "Corporate clients", (1, 1, 0), "Dominant", "they pay for the books and consulting"),
          ("E", "Trainee cooks", (0, 1, 1), "Dependent", "they need the place and the learning now"),
          ("F", "Diners", (0, 1, 0), "Discretionary", "250 requests per seat: each is replaceable"),
          ("G", "Imitators worldwide", (1, 0, 0), "Dormant", "they copy the dishes but have no claim")],
    sk_empty="Two classes are empty: dangerous (power and urgency) and demanding (urgency only).",
    sk_desc="Description: El Bulli's seven groups ranked in three tiers by the attributes they hold: the owners definitive; the creative team, "
            "critics and corporate clients dominant and trainee cooks dependent; diners discretionary and imitators dormant; two classes empty.",
    # case: power and interest as bars
    sg_h=["power over El Bulli", "interest in El Bulli", "action"],
    sg_names={"A": "Owners", "B": "Creative team", "C": "Critics and guides", "D": "Corporate clients", "E": "Trainee cooks", "F": "Diners",
              "G": "Imitators"},
    sg_act={"A": "manage closely", "B": "manage closely", "C": "keep satisfied", "D": "keep satisfied", "E": "keep informed", "F": "keep informed",
            "G": "monitor"},
    sg_hi="3 or more = high",
    sg_conf="The calendar conflict: the diners (power 1) wanted more dates; the owners (power 5) chose six months of creation. Power settled it.",
    sg_desc="Description: El Bulli's seven groups as rows, power drawn to the left and interest to the right on illustrative scores from 1 to 5, "
            "the action that follows for each, and the calendar conflict between diners and owners, settled by power.",
    # case: 2011 moves
    mo_h=["Group", "Restaurant, to 2011", "Foundation, from 2011", "New action"],
    mo_rows=[("Diners", (0, 1, 0), "Discretionary", (0, 0, 0), "None: no restaurant, no claim", "keep the public informed: exhibitions, books"),
             ("Critics and guides", (1, 1, 0), "Dominant", (1, 0, 0), "Dormant: no table left to judge", "monitor"),
             ("Partner companies and sponsors", (1, 1, 0), "Dominant", (1, 1, 1), "Definitive: they fund the foundation", "manage closely"),
             ("Kitchen team and trainees", (0, 1, 1), "Dependent", (0, 1, 1), "Dependent: jobs end in July 2011", "a fair exit and help to find new kitchens")],
    mo_foot="Urgency and legitimacy come and go with the situation: redraw the map at every stage of a change.",
    mo_desc="Description: four El Bulli groups before and after the 2011 change: diners stop being stakeholders, critics become dormant, sponsors "
            "become definitive and the kitchen team stays dependent with urgency at its peak; the new action for each.",
)
W["es"].update(
    st_P="Poder", st_L="Legitimidad", st_U="Urgencia", st_none="8 = ninguno de los tres: no es grupo de interés",
    st_cls=[("Definitivo: los tres", "green", [(7, "solid_green", "Definitivo: atenderlo primero")]),
            ("Expectantes: dos atributos", "orange", [(4, "orange", "Dominante: poder + legitimidad"), (5, "orange", "Peligroso: poder + urgencia"),
                                                      (6, "orange", "Dependiente: legitimidad + urgencia")]),
            ("Latentes: un atributo", "muted", [(1, "grey", "Durmiente: poder"), (2, "grey", "Discrecional: legitimidad"),
                                               (3, "grey", "Exigente: urgencia")])],
    pi_t="Matriz poder–interés (Mendelow)",
    pi_q=["Mantener satisfecho", "Gestionar de cerca", "Vigilar", "Mantener informado"], pi_hi="alto", pi_lo="bajo", pi_int="interés →",
    pi_pow="poder →",
    sf_desc="Descripción: a la izquierda, tres círculos superpuestos, poder, legitimidad y urgencia, con siete clases numeradas; arriba a la derecha, las "
            "clases agrupadas en definitivo, expectantes y latentes; abajo a la derecha, la matriz poder-interés con sus cuatro acciones.",
    sk_tiers=[("Definitivo", "los tres: atenderlo primero", "solid_green"), ("Expectantes", "dos atributos", "solid_orange"),
              ("Latentes", "un atributo", "solid_dark")],
    sk_g=[("A", "Propietarios (Adrià y Soler)", (1, 1, 1), "Definitivo", "deciden qué es El Bulli y cuándo abre"),
          ("B", "Equipo creativo", (1, 1, 0), "Dominante", "la ventaja vive en ellos; podrían irse"),
          ("C", "Críticos y guías", (1, 1, 0), "Dominante", "sus rankings llenan o vacían el libro"),
          ("D", "Empresas clientes", (1, 1, 0), "Dominante", "pagan los libros y la consultoría"),
          ("E", "Cocineros en prácticas", (0, 1, 1), "Dependiente", "necesitan la plaza y el aprendizaje ya"),
          ("F", "Comensales", (0, 1, 0), "Discrecional", "250 peticiones por plaza: sustituibles"),
          ("G", "Imitadores en el mundo", (1, 0, 0), "Durmiente", "copian los platos, pero no reclaman nada")],
    sk_empty="Dos clases están vacías: peligroso (poder y urgencia) y exigente (solo urgencia).",
    sk_desc="Descripción: los siete grupos de El Bulli ordenados en tres escalones según los atributos que tienen: los propietarios, definitivos; "
            "el equipo creativo, los críticos y las empresas clientes, dominantes, y los cocineros en prácticas, dependientes; los comensales, "
            "discrecionales, y los imitadores, durmientes; dos clases vacías.",
    sg_h=["poder sobre El Bulli", "interés en El Bulli", "acción"],
    sg_names={"A": "Propietarios", "B": "Equipo creativo", "C": "Críticos y guías", "D": "Empresas clientes", "E": "En prácticas",
              "F": "Comensales", "G": "Imitadores"},
    sg_act={"A": "gestionar de cerca", "B": "gestionar de cerca", "C": "mantener satisfecho", "D": "mantener satisfecho", "E": "mantener informado",
            "F": "mantener informado", "G": "vigilar"},
    sg_hi="3 o más = alto",
    sg_conf="El conflicto del calendario: los comensales (poder 1) querían más fechas; los propietarios (poder 5) eligieron seis meses de creación. Lo resolvió el poder.",
    sg_desc="Descripción: los siete grupos de El Bulli en filas, el poder hacia la izquierda y el interés hacia la derecha con puntuaciones "
            "ilustrativas de 1 a 5, la acción que se deriva para cada uno y el conflicto del calendario entre comensales y propietarios, resuelto por el poder.",
    mo_h=["Grupo", "Restaurante, hasta 2011", "Fundación, desde 2011", "Nueva acción"],
    mo_rows=[("Comensales", (0, 1, 0), "Discrecional", (0, 0, 0), "Ninguna: sin restaurante, sin reclamación", "informar al público: exposiciones, libros"),
             ("Críticos y guías", (1, 1, 0), "Dominante", (1, 0, 0), "Durmiente: ya no hay mesa que juzgar", "vigilar"),
             ("Empresas socias y patrocinadores", (1, 1, 0), "Dominante", (1, 1, 1), "Definitivo: financian la fundación", "gestionar de cerca"),
             ("Equipo de cocina y en prácticas", (0, 1, 1), "Dependiente", (0, 1, 1), "Dependiente: el trabajo acaba en julio de 2011",
              "una salida justa y ayuda para encontrar otras cocinas")],
    mo_foot="La urgencia y la legitimidad van y vienen con la situación: vuelve a dibujar el mapa en cada etapa de un cambio.",
    mo_desc="Descripción: cuatro grupos de El Bulli antes y después del cambio de 2011: los comensales dejan de ser grupo de interés, los críticos pasan a "
            "durmientes, los patrocinadores a definitivos y el equipo de cocina sigue dependiente con la urgencia al máximo; la nueva acción para cada uno.",
)

_PLU = {"en": "PLU", "es": "PLU"}


def fig_stk_frame(L):
    """The framework: Mitchell's three circles and seven classes, and Mendelow's grid; no company."""
    w = W[L]
    s = Svg(640, 332, w["sf_desc"])
    P, Lg, U, r = (110, 122), (200, 122), (155, 200), 74
    _venn(s, *P, r, "blue")
    _venn(s, *Lg, r, "green")
    _venn(s, *U, r, "orange")
    s.text(62, 34, w["st_P"], size=11.5, bold=True, color="blue")
    s.text(250, 34, w["st_L"], size=11.5, bold=True, color="green")
    s.text(155, 296, w["st_U"], size=11.5, bold=True, color="orange")
    marks = [(1, 76, 110, "grey"), (2, 234, 110, "grey"), (3, 155, 246, "grey"), (4, 155, 92, "orange"),
             (5, 115, 171, "orange"), (6, 195, 171, "orange"), (7, 155, 148, "solid_green")]
    for n, x, y, tone in marks:
        s.circle(x, y, 11, tone=tone, text=str(n), size=11, bold=True)
    s.text(20, 322, w["st_none"], size=10, color="muted", anchor="start")
    rx, y = 330, 14
    for head, hc, items in w["st_cls"]:
        s.text(rx, y + 4, head, size=10.5, bold=True, color=hc, anchor="start")
        y += 8
        for n, tone, name in items:
            s.circle(rx + 9, y + 9, 8, tone=tone, text=str(n), size=9.5, bold=True)
            s.text(rx + 23, y + 13, name, size=10, anchor="start")
            y += 18
        y += 6
    s.line(rx, 186, 620, 186, color="light")
    s.text(475, 201, w["pi_t"], size=10.5, bold=True)
    x0, y0, cw, ch = 432, 210, 92, 38
    tones = ["blue", "green", "grey", "orange"]
    for k, (q, tone) in enumerate(zip(w["pi_q"], tones)):
        cx, cy = x0 + (k % 2) * (cw + 4), y0 + (k // 2) * (ch + 4)
        s.box(cx, cy, cw, ch, q, tone=tone, size=10, bold=True)
    s.text(x0 - 6, y0 + ch / 2 + 4, w["pi_hi"], size=9.5, color="muted", anchor="end")
    s.text(x0 - 6, y0 + ch + 4 + ch / 2 + 4, w["pi_lo"], size=9.5, color="muted", anchor="end")
    s.text(x0 + cw / 2, y0 + 2 * ch + 18, w["pi_lo"], size=9.5, color="muted")
    s.text(x0 + cw + 4 + cw / 2, y0 + 2 * ch + 18, w["pi_hi"], size=9.5, color="muted")
    s.text(x0 + cw + 2, y0 + 2 * ch + 32, w["pi_int"], size=10, bold=True)
    s.vtext(x0 - 46, y0 + ch + 2, w["pi_pow"], size=10)
    return s.render()


def ex_stk_classes(L):
    """Case: El Bulli's groups ranked in three tiers, definitive, expectant and latent, each card with its attributes, class and reason."""
    w = W[L]
    s = Svg(640, 322, w["sk_desc"])
    by = {3: [], 2: [], 1: []}
    for g in w["sk_g"]:
        by[sum(g[2])].append(g)
    cls_col = {3: "green", 2: "orange", 1: "muted"}
    y = 8
    for n, (tier, sub, tone) in zip((3, 2, 1), w["sk_tiers"]):
        gs = by[n]
        ncol = 1 if len(gs) == 1 else 2
        nrow = (len(gs) + ncol - 1) // ncol
        ch, gap = 62, 8
        th = nrow * ch + (nrow - 1) * gap
        s.box(20, y, 128, th, sub, title=tier, tone=tone, size=9.5, title_size=11.5, pad=8)
        cw = (462 - (ncol - 1) * 8) / ncol
        for k, (key, name, attrs, cls, why) in enumerate(gs):
            cx, cy = 158 + (k % ncol) * (cw + 8), y + (k // ncol) * (ch + gap)
            s.rect(cx, cy, cw, ch, fill="white", stroke="line", rx=7)
            s.circle(cx + 15, cy + 16, 9, tone="solid_green" if n == 3 else "solid_dark", text=key, size=10, bold=True)
            s.text(cx + 30, cy + 20, name, size=10.5, bold=True, anchor="start")
            _chips(s, cx + cw - 46, cy + 16, (_PLU[L], attrs), r=7, gap=16, size=8.5)
            s.text(cx + 30, cy + 37, cls, size=10, bold=True, anchor="start", color=cls_col[n])
            s.text(cx + 30, cy + 52, why, size=9.5, color="muted", anchor="start")
        y += th + 10
    s.text(20, y + 12, w["sk_empty"], size=10, color="muted", italic=True, anchor="start")
    return s.render()


def ex_stk_power(L):
    """Case: each El Bulli group as a row, power to the left and interest to the right (1 to 5), the action that follows, and the conflict."""
    w = W[L]
    s = Svg(640, 314, w["sg_desc"])
    pts = [("A", 5, 5), ("B", 4, 4), ("C", 4, 2), ("D", 4, 1), ("G", 2, 1), ("E", 2, 4), ("F", 1, 3)]
    zl, zr, u = 168, 312, 25
    s.text(zl - 2.5 * u, 18, w["sg_h"][0], size=10.5, bold=True, color="blue")
    s.text(zr + 2.5 * u, 18, w["sg_h"][1], size=10.5, bold=True, color="green")
    s.text(500, 18, w["sg_h"][2], size=10.5, bold=True, color="muted", anchor="start")
    tone = {"manage closely": "green", "keep satisfied": "blue", "keep informed": "orange", "monitor": "grey",
            "gestionar de cerca": "green", "mantener satisfecho": "blue", "mantener informado": "orange", "vigilar": "grey"}
    y0, ph = 30, 30
    yb = y0 + len(pts) * ph
    s.rect(zl - 5.2 * u, y0 - 6, 2.7 * u, yb - y0 + 4, fill=C["blue_s"], stroke="none", rx=4, opacity=0.7)
    s.rect(zr + 2.5 * u, y0 - 6, 2.7 * u, yb - y0 + 4, fill=C["green_s"], stroke="none", rx=4, opacity=0.9)
    for i, (k, pw, it) in enumerate(pts):
        y = y0 + i * ph
        if k in ("A", "F"):
            s.rect(14, y - 3, 612, ph - 2, fill="none", stroke="red", rx=6, dash="4 3")
        s.rect(zl - pw * u, y + 3, pw * u, 18, fill=C["blue"], stroke=C["blue"], rx=3, opacity=0.85)
        s.text(zl - pw * u - 6, y + 16, str(pw), size=10.5, bold=True, color="blue", anchor="end")
        s.circle((zl + zr) / 2 - 52, y + 12, 8, tone="solid_green" if k == "A" else "solid_dark", text=k, size=9.5, bold=True)
        s.text((zl + zr) / 2 - 40, y + 16, w["sg_names"][k], size=10, anchor="start")
        s.rect(zr, y + 3, it * u, 18, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
        s.text(zr + it * u + 6, y + 16, str(it), size=10.5, bold=True, color="green", anchor="start")
        a = w["sg_act"][k]
        s.pill(500, y + 3, a, tone=tone[a], size=9.5, h=18, pad=7)
    s.text(zl - 3.85 * u, yb + 12, w["sg_hi"], size=9, color="blue")
    s.text(zr + 3.85 * u, yb + 12, w["sg_hi"], size=9, color="green")
    s.box(20, yb + 24, 600, 44, w["sg_conf"], tone="red", size=10.5, pad=14)
    return s.render()


def ex_stk_2011(L):
    """Case: four groups before and after the 2011 change, with the new action for each."""
    w = W[L]
    s = Svg(640, 306, w["mo_desc"])
    cols = [(20, 128), (156, 132), (308, 170), (488, 132)]
    for (x, cw), t in zip(cols, w["mo_h"]):
        s.text(x + cw / 2, 18, t, size=10.5, bold=True, color="orange" if x == 308 else "muted")
    for i, (g, a1, c1, a2, c2, act) in enumerate(w["mo_rows"]):
        y = 28 + i * 62
        s.box(cols[0][0], y, cols[0][1], 54, g, tone="solid_dark", size=10.5, bold=True)
        n1, n2 = sum(a1), sum(a2)
        tone1 = {3: "green", 2: "orange", 1: "grey"}[n1]
        tone2 = {3: "green", 2: "orange", 1: "grey", 0: "white"}[n2]
        x, cw = cols[1]
        f, st, _ = TONES[tone1]
        s.rect(x, y, cw, 54, fill=f, stroke=st, rx=6)
        _chips(s, x + 16, y + 16, (_PLU[L], a1))
        s.text(x + 10, y + 43, c1, size=10.5, bold=True, anchor="start")
        s.arrow(x + cw + 2, y + 27, cols[2][0] - 2, y + 27, color="orange", sw=1.4)
        x, cw = cols[2]
        f, st, _ = TONES[tone2]
        s.rect(x, y, cw, 54, fill=f, stroke=st, rx=6, dash=n2 == 0)
        _chips(s, x + 16, y + 16, (_PLU[L], a2))
        s.box(x, y + 26, cw, 28, c2, tone="none", size=9.5, bold=True, align="start", pad=8)
        x, cw = cols[3]
        s.box(x, y, cw, 54, act, tone="white", size=10)
    s.text(320, 298, w["mo_foot"], size=10.5, color="muted", italic=True)
    return s.render()


# ====================================================================== 2.4 value
W["en"].update(
    vs_t="The value stick",
    vs_lab=["Willingness to pay", "Price", "Cost", "Suppliers' floor"],
    vs_sl=["customer\nkeeps", "firm\nkeeps", "supplier\ngets"],
    vs_mv=["↑ differentiation", "↓ buyer power", "↑ supplier power", "↓ cost leadership"],
    vs_mv2=["raises the most the customer would pay", "pushes the price down", "raises the cost", "lowers the cost"],
    vs_read="Each band is what one party keeps. Value created = willingness to pay − suppliers' minimum.",
    vs_vc="value created", vs_own="suppliers' own cost",
    ep_t="Value for shareholders", ep_p="profit after tax", ep_c="capital charge", ep_gap="economic\nprofit < 0",
    ep_f="Economic profit = profit after tax − cost of capital × capital",
    fit_t="Firm–industry fit", fit_i="The industry", fit_f="The firm",
    fit_il=["Customers", "Competitors", "Suppliers"], fit_fl=["Goals and values", "Resources, capabilities", "Structure and systems"],
    vf_desc="Description: the value stick, from willingness to pay down to the suppliers' minimum, cut by price and cost into what the customer, the "
            "firm and the supplier keep, with the lever that moves each line.",
    # case: who keeps the value created
    vp_t="Who keeps the value one diner creates (illustrative €)",
    vp_big=("€800 created", "willingness to pay €1,000 − suppliers' floor €200"),
    vp_why=("Why El Bulli's slice is negative", "the price, €250, was below the cost, €300, while diners would have paid €1,000"),
    vp_bars=[("Diners", 750, "blue", "willingness to pay − price: 1,000 − 250"), ("Suppliers", 100, "orange", "cost − their floor: 300 − 200"),
             ("El Bulli", -50, "red", "price − cost: 250 − 300")],
    vp_sum="750 + 100 − 50 = 800: the diners keep 94% of the value El Bulli creates",
    vp_foot="Willingness to pay inferred from about 2 million requests for 8,000 seats; all € illustrative.",
    vp_desc="Description: the 800 euros of value one El Bulli diner creates, split as bars from zero: diners keep 750, suppliers get 100 and "
            "El Bulli loses 50 because its price of 250 is below its cost of 300; all euros illustrative.",
    # case: economic profit
    ve_t="One season at El Bulli (€m, illustrative, before tax)",
    ve_g=["At €250 a diner", "At €350 a diner"], ve_rev="revenue", ve_cost="costs + capital charge",
    ve_leg=[("blue", "revenue"), ("orange", "operating costs"), ("red", "capital charge")],
    ve_r=[("Revenue", "8,000 × €250 = **€2.0m**"), ("Operating costs", "8,000 × €300 = €2.4m: loss **−€0.4m**"),
          ("Capital charge", "8% × €5m of capital = **€0.4m**"), ("Economic profit", "2.0 − 2.4 − 0.4 = **−€0.8m** a season"),
          ("Price that earns the capital", "(2.4 + 0.4) / 8,000 = **€350**")],
    ve_foot="Could it be a business? Yes, at €350, far below the €1,000 diners would pay. Should it be? That is the fit question.",
    ve_desc="Description: one illustrative season: revenue of 2.0 million euros against operating costs of 2.4 million and a capital charge of 0.4 million, "
            "an economic profit of minus 0.8 million; at 350 euros a diner revenue of 2.8 million would cover costs and capital.",
    # case: fit check and the two ways out
    vf2_t="The firm against its industry, before 2011",
    vf2_tiles=[("Customers ✓", "demand far above capacity", "green"), ("Competitors ✓", "innovation sets the pace", "green"),
               ("Suppliers ✓", "top produce, quality secured", "green"), ("The economics ✗", "each diner cost more than the menu brought in", "red")],
    vf2_diag="A misfit is a diagnosis: two ways out",
    vf2_opt=[("✗  Change the firm", "charge €350 or more and open all year (illustrative): against its creative goals", "dashed", "not chosen"),
             ("✓  Move it to where it fits", "a foundation for creativity, funded by partners, books and exhibitions", "green", "chosen in 2011")],
    vf2_foot="The goals, the team and the reputation fitted; only the dining room as a business did not, so the dining room went.",
    vf2_desc="Description: El Bulli checked against its industry before 2011: customers, competitors and suppliers fit, the economics do not; "
             "the misfit leads to two ways out, changing the firm by raising prices and opening all year, not chosen, or moving it to a foundation, chosen in 2011.",
)
W["es"].update(
    vs_t="El value stick",
    vs_lab=["Disposición a pagar", "Precio", "Coste", "Mínimo del proveedor"],
    vs_sl=["el cliente\nse queda", "la empresa\nse queda", "el proveedor\nrecibe"],
    vs_mv=["↑ diferenciación", "↓ poder del cliente", "↑ poder del proveedor", "↓ liderazgo en costes"],
    vs_mv2=["sube lo máximo que pagaría el cliente", "empuja el precio hacia abajo", "sube el coste", "baja el coste"],
    vs_read="Cada franja es lo que se queda cada uno. Valor creado = disposición a pagar − mínimo del proveedor.",
    vs_vc="valor creado", vs_own="coste propio del proveedor",
    ep_t="Valor para el accionista", ep_p="beneficio después\nde impuestos", ep_c="cargo por capital", ep_gap="beneficio\neconómico < 0",
    ep_f="Beneficio económico = beneficio después de impuestos − coste del capital × capital",
    fit_t="Encaje empresa–sector", fit_i="El sector", fit_f="La empresa",
    fit_il=["Clientes", "Competidores", "Proveedores"], fit_fl=["Objetivos y valores", "Recursos, capacidades", "Estructura y sistemas"],
    vf_desc="Descripción: el value stick, desde la disposición a pagar hasta el mínimo del proveedor, cortado por el precio y el coste en lo que se "
            "quedan el cliente, la empresa y el proveedor, con la palanca que mueve cada línea.",
    vp_t="Quién se queda el valor que crea un comensal (€ ilustrativos)",
    vp_big=("800 € creados", "disposición a pagar 1.000 € − mínimo del proveedor 200 €"),
    vp_why=("Por qué la parte de El Bulli es negativa", "el precio, 250 €, estaba por debajo del coste, 300 €, y los comensales habrían pagado 1.000 €"),
    vp_bars=[("Comensales", 750, "blue", "disposición a pagar − precio: 1.000 − 250"), ("Proveedores", 100, "orange", "coste − su mínimo: 300 − 200"),
             ("El Bulli", -50, "red", "precio − coste: 250 − 300")],
    vp_sum="750 + 100 − 50 = 800: los comensales se quedan el 94% del valor que crea El Bulli",
    vp_foot="DAP deducida de unos 2 millones de peticiones para 8.000 plazas; todos los € son ilustrativos.",
    vp_desc="Descripción: los 800 euros de valor que crea un comensal de El Bulli, repartidos en barras desde cero: los comensales se quedan 750, "
            "los proveedores reciben 100 y El Bulli pierde 50 porque su precio de 250 está por debajo de su coste de 300; euros ilustrativos.",
    ve_t="Una temporada en El Bulli (M€, ilustrativo, antes de impuestos)",
    ve_g=["A 250 € por comensal", "A 350 € por comensal"], ve_rev="ingresos", ve_cost="costes + cargo por capital",
    ve_leg=[("blue", "ingresos"), ("orange", "costes operativos"), ("red", "cargo por capital")],
    ve_r=[("Ingresos", "8.000 × 250 € = **2,0 M€**"), ("Costes operativos", "8.000 × 300 € = 2,4 M€: pérdida **−0,4 M€**"),
          ("Cargo por capital", "8% × 5 M€ de capital = **0,4 M€**"), ("Beneficio económico", "2,0 − 2,4 − 0,4 = **−0,8 M€** por temporada"),
          ("Precio que remunera el capital", "(2,4 + 0,4) / 8.000 = **350 €**")],
    ve_foot="¿Podría ser un negocio? Sí, a 350 €, muy por debajo de los 1.000 € que pagarían. ¿Debería serlo? Es la pregunta del encaje.",
    ve_desc="Descripción: una temporada ilustrativa: ingresos de 2,0 millones de euros frente a costes operativos de 2,4 millones y un cargo por capital de 0,4 "
            "millones, un beneficio económico de menos 0,8 millones; a 350 euros por comensal, unos ingresos de 2,8 millones cubrirían costes y capital.",
    vf2_t="La empresa frente a su sector, antes de 2011",
    vf2_tiles=[("Clientes ✓", "demanda muy superior a la oferta", "green"), ("Competidores ✓", "la innovación marca el ritmo", "green"),
               ("Proveedores ✓", "el mejor producto, calidad asegurada", "green"), ("Las cuentas ✗", "cada comensal costaba más de lo que pagaba el menú", "red")],
    vf2_diag="Un desajuste es un diagnóstico: dos salidas",
    vf2_opt=[("✗  Cambiar la empresa", "cobrar 350 € o más y abrir todo el año (ilustrativo): contra sus objetivos creativos", "dashed", "descartada"),
             ("✓  Llevarla adonde encaja", "una fundación para la creatividad, financiada por socios, libros y exposiciones", "green", "elegida en 2011")],
    vf2_foot="Los objetivos, el equipo y la reputación encajaban; solo el comedor como negocio no, y el comedor se fue.",
    vf2_desc="Descripción: El Bulli frente a su sector antes de 2011: clientes, competidores y proveedores encajan, las cuentas no; el desajuste "
             "abre dos salidas, cambiar la empresa subiendo precios y abriendo todo el año, descartada, o llevarla a una fundación, elegida en 2011.",
)


def fig_val_frame(L):
    """The framework: the value stick alone, no numbers. Willingness to pay down to the suppliers' floor, cut by price and
    cost into the three shares, with the lever that moves each line and what it does."""
    w = W[L]
    s = Svg(640, 372, w["vf_desc"])
    s.text(320, 20, w["vs_t"], size=13, bold=True)
    bx, bw = 250, 116
    lv = [46, 134, 226, 300]
    tones = ["blue", "green", "orange"]
    for (top, bot), c in zip(zip(lv, lv[1:]), tones):
        s.rect(bx, top, bw, bot - top, fill=c + "_s", stroke=c, rx=0)
    s.rect(bx, 300, bw, 28, fill="grey", stroke="line", rx=0)
    for y, lab in zip(lv, w["vs_lab"]):
        s.line(bx - 8, y, bx + bw, y, color="fg", sw=1.3)
        s.text(bx - 12, y + 4, lab, size=11.5, anchor="end")
    for (top, bot), c, t in zip(zip(lv, lv[1:]), tones, w["vs_sl"]):
        s.text(bx + bw / 2, (top + bot) / 2, t, size=11.5, color=c, bold=True, valign="middle")
    for y, t, t2, c in zip((46, 134, 220, 254), w["vs_mv"], w["vs_mv2"], ("purple", "red", "red", "blue")):
        s.text(bx + bw + 12, y + 4, t, size=11.5, anchor="start", color=c, bold=True)
        s.text(bx + bw + 12, y + 18, t2, size=10, anchor="start", color="muted")
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d" % (102, 46, 94, 46, 94, 300, 102, 300), color="fg", sw=1.4)
    s.vtext(80, 173, w["vs_vc"], size=12, color="fg")
    s.text(320, 356, w["vs_read"], size=10.5, color="fg")
    return s.render()


def ex_val_split(L):
    """Case: the €800 one diner creates, split as bars from zero: diners +750, suppliers +100, El Bulli −50."""
    w = W[L]
    s = Svg(640, 322, w["vp_desc"])
    s.text(20, 18, w["vp_t"], size=11, bold=True, anchor="start")
    s.box(20, 28, 190, 64, w["vp_big"][1], title=w["vp_big"][0], tone="solid_blue", size=9.5, title_size=17, pad=10)
    s.box(226, 28, 394, 64, w["vp_why"][1], title=w["vp_why"][0], tone="red", size=10, title_size=10.5, pad=12)
    x0, k = 210, 0.48
    for i, (lab, v, tone, f) in enumerate(w["vp_bars"]):
        y = 120 + i * 54
        s.text(24, y + 18, lab, size=11, bold=True, anchor="start", color=tone)
        if v >= 0:
            s.rect(x0, y, v * k, 26, fill=C[tone], stroke=C[tone], rx=3, opacity=0.85)
            s.text(x0 + v * k + 8, y + 18, eur(L, v), size=12, bold=True, color=tone, anchor="start")
        else:
            s.rect(x0 + v * k, y, -v * k, 26, fill=C[tone], stroke=C[tone], rx=3, opacity=0.9)
            s.text(x0 + v * k - 8, y + 18, eur(L, v), size=12, bold=True, color=tone, anchor="end")
        s.text(x0 + 6, y + 41, f, size=9.5, color="muted", anchor="start")
    s.line(x0, 112, x0, 272, color="fg", sw=1.4)
    s.text(320, 296, w["vp_sum"], size=10.5, bold=True, color="blue")
    s.text(320, 314, w["vp_foot"], size=9.5, color="muted", italic=True)
    return s.render()


def ex_val_econ(L):
    """Case: El Bulli's season, economic profit at €250 and the price that earns the capital."""
    w = W[L]
    s = Svg(640, 314, w["ve_desc"])
    s.text(176, 16, w["ve_t"], size=11, bold=True)
    base, k = 232, 64
    for g, (lab, rev) in enumerate(zip(w["ve_g"], (2.0, 2.8))):
        gx = 36 + g * 160
        s.rect(gx, base - rev * k, 52, rev * k, fill=C["blue"], stroke=C["blue"], rx=2, opacity=0.85)
        s.text(gx + 26, base - rev * k - 6, num(L, rev, 1), size=10.5, bold=True)
        s.rect(gx + 60, base - 2.4 * k, 52, 2.4 * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.85)
        s.rect(gx + 60, base - 2.8 * k, 52, 0.4 * k, fill=C["red"], stroke=C["red"], rx=2, opacity=0.85)
        s.text(gx + 86, base - 2.8 * k - 6, num(L, 2.8, 1), size=10.5, bold=True)
        s.text(gx + 56, base + 16, lab, size=10, bold=True)
        ep = rev - 2.8
        s.text(gx + 56, base + 31, ("economic profit " if L == "en" else "benef. económico ") + num(L, ep, 1).replace("−0,0", "0,0").replace("−0.0", "0.0"),
               size=10.5, bold=True, color="red" if ep < 0 else "green")
    s.line(24, base, 336, base, color="muted")
    s.legend(24, 286, w["ve_leg"], size=9.5)
    rows(s, 352, 28, 272, w["ve_r"], rh=46, tone="blue", size=10.5)
    s.text(320, 308, w["ve_foot"], size=10, color="muted", italic=True)
    return s.render()


def ex_val_fit(L):
    """Case: El Bulli's fit checked block by block, the one misfit, and the two ways out of it."""
    w = W[L]
    s = Svg(640, 300, w["vf2_desc"])
    s.text(20, 16, w["vf2_t"], size=11, bold=True, anchor="start")
    tw = (600 - 3 * 10) / 4
    for i, (t_, n, tone) in enumerate(w["vf2_tiles"]):
        s.box(20 + i * (tw + 10), 26, tw, 64, n, title=t_, tone=tone, size=10, title_size=11, pad=8)
    rx = 20 + 3 * (tw + 10) + tw / 2
    s.box(190, 112, 260, 30, w["vf2_diag"], tone="solid_dark", size=10.5, bold=True, pad=8)
    s.path("M%.1f,91 L%.1f,127 L452,127" % (rx, rx), color="red", sw=1.5, head="end")
    for j, (t_, n, tone, tag) in enumerate(w["vf2_opt"]):
        bx = 30 + j * 310
        s.box(bx, 172, 270, 70, n, title=t_, tone=tone, size=10, title_size=11, pad=12)
        s.arrow(320 + (-60 if j == 0 else 60), 143, bx + 135, 171, color="green" if j else "muted", sw=1.4, dash=j == 0)
        s.pill(bx + 135, 236, tag, tone="solid_green" if j else "white", size=9.5, anchor="middle", h=18, pad=8)
    s.text(320, 286, w["vf2_foot"], size=10, color="muted", italic=True)
    return s.render()


# ====================================================================== 2.5 lean startup
W["en"].update(
    lf_nodes=[("Ideas", "the riskiest hypothesis"), ("Build", "the MVP"), ("Product", "the cheapest test"),
              ("Measure", "actionable metrics"), ("Data", "result vs threshold"), ("Learn", "pivot or persevere")],
    lf_goal=["Goal: minimise the", "time round the loop"],
    lf_res="Result of the test", lf_q="beats the threshold\nset before?", lf_yes="yes", lf_no="no",
    lf_per="Persevere: test the next riskiest hypothesis", lf_piv="Pivot: keep the vision, change one block",
    lf_it="Types of innovation", lf_cols=["Incremental", "Radical"],
    lf_rows=[("Product", "better features", "a new category"), ("Process", "less waste, shorter cycles", "a new way to make or deliver"),
             ("Management", "new routines", "a new way to run the firm")],
    lf_lc="product early → process late in the life cycle",
    lf_desc="Description: left, the build-measure-learn loop through ideas, build, product, measure, data and learn; top right, the decision: a result "
            "that beats the threshold set beforehand means persevere, otherwise pivot; bottom right, innovation by what changes and by how much.",
    # case: the MVP against the product
    lm_skip=("Not built yet: the product", "reliable sync on every computer, hard and slow to build"),
    lm_mvp=("Built instead: the MVP", "a short video of the product working, shown to a site of tech early adopters"),
    lm_arrow="far cheaper",
    lm_hyp=("It tests the value hypothesis", "do people want their files synced on every computer?"),
    lm_met=("Metric", "sign-ups to the beta waiting list, against a threshold set before"),
    lm_x="×15 overnight",
    dl_bt="Beta waiting list", dl_before="before", dl_after="after the video", dl_thr="threshold (illustrative): double the list",
    dl_ok="Persevere: the value hypothesis holds before the hard part is built",
    dl_desc="Description: left, what Dropbox did not build, reliable sync, and what it built instead, a short video, which tests the value "
            "hypothesis with sign-ups to the beta waiting list as the metric; right, the list jumping from 5,000 to 75,000 against an illustrative threshold.",
    # case: channel
    dc_t="Search ads, measured (US $)", dc_cac="cost to win\none customer", dc_rev="revenue from one\npayer in a year",
    dc_thr="threshold (illustrative): CAC ≤ first-year revenue",
    dc_r=[("Metric", "cost to acquire a customer (CAC)"), ("Result", "**$233–388** per customer, $99 product"),
          ("Payback", "233 / 99 = **2.4** to 388 / 99 = **3.9** years"), ("Decision", "**pivot the channel**: same product, same vision")],
    dc_piv="Pivot: a referral programme, extra free space both for the user who invites and for the friend who joins",
    dc_desc="Description: Dropbox's search advertising cost 233 to 388 dollars to win a customer who paid 99 dollars a year, against an illustrative "
            "threshold of first-year revenue; payback of 2.4 to 3.9 years; the decision is to pivot the channel to referrals.",
    # case: referral
    dr_t="Registered users (millions)", dr_b=["Sep 2008", "Jan 2010"], dr_v=["100,000", "4 million"],
    dr_r=[("The channel", "a referral with a reward on both sides"), ("Result", "sign-ups **+60%**, for good"),
          ("Why it fits", "free space costs little, and users share files"), ("Decision", "**persevere**: scale the channel that works")],
    dr_desc="Description: Dropbox's registered users grew from 100,000 in September 2008 to 4 million in January 2010; the two-sided referral raised "
            "sign-ups by 60 percent, and the decision was to persevere.",
    # case: funding
    df_st=[("Idea and first tests", "the founders; the Y Combinator accelerator (summer 2007)", "the idea and a first prototype of the folder that syncs itself"),
           ("Seed and early stage", "Sequoia: a $1.2m seed (2007) and a $6m round (2008)", "a working demo, then the waiting list (5,000 → 75,000) and a public launch"),
           ("Growth, scale and exit", "venture capital in larger rounds; a Nasdaq listing in 2018", "growth by referral with paying users: 4 million users in 2010")],
    df_who="Who funded Dropbox", df_proof="What it had proved", df_ax="uncertainty falls; the amount raised rises",
    df_desc="Description: Dropbox's three funding stages as the course defines them: founders and Y Combinator, a Sequoia seed and early round, then "
            "venture capital and a 2018 listing, each with the proof that came before it.",
)
W["es"].update(
    lf_nodes=[("Ideas", "la hipótesis más arriesgada"), ("Crear", "el MVP"), ("Producto", "la prueba más barata"),
              ("Medir", "métricas accionables"), ("Datos", "resultado frente al umbral"), ("Aprender", "pivotar o perseverar")],
    lf_goal=["Meta: reducir el tiempo", "de cada vuelta"],
    lf_res="Resultado de la prueba", lf_q="¿supera el umbral\nfijado antes?", lf_yes="sí", lf_no="no",
    lf_per="Perseverar: probar la siguiente hipótesis más arriesgada", lf_piv="Pivotar: mantener la visión, cambiar un bloque",
    lf_it="Tipos de innovación", lf_cols=["Incremental", "Radical"],
    lf_rows=[("Producto", "mejores prestaciones", "una categoría nueva"), ("Proceso", "menos desperdicio y ciclos cortos", "otra forma de fabricar o entregar"),
             ("Gestión", "rutinas nuevas", "otra forma de dirigir la empresa")],
    lf_lc="producto al principio → proceso al final del ciclo de vida",
    lf_desc="Descripción: a la izquierda, el ciclo crear-medir-aprender por ideas, crear, producto, medir, datos y aprender; arriba a la derecha, la decisión: "
            "un resultado que supera el umbral fijado antes significa perseverar y, si no, pivotar; abajo a la derecha, la innovación según qué cambia y cuánto.",
    lm_skip=("Sin construir todavía: el producto", "una sincronización fiable en cada ordenador, difícil y lenta de construir"),
    lm_mvp=("Construido en su lugar: el MVP", "un vídeo corto del producto funcionando, mostrado en una web de entusiastas de la tecnología"),
    lm_arrow="mucho más barato",
    lm_hyp=("Prueba la hipótesis de valor", "¿quiere la gente sus archivos sincronizados en cada ordenador?"),
    lm_met=("Métrica", "altas en la lista de espera de la beta, frente a un umbral fijado antes"),
    lm_x="×15 en una noche",
    dl_bt="Lista de espera de la beta", dl_before="antes", dl_after="tras el vídeo", dl_thr="umbral (ilustrativo): duplicar la lista",
    dl_ok="Perseverar: la hipótesis de valor se cumple antes de construir la parte difícil",
    dl_desc="Descripción: a la izquierda, lo que Dropbox no construyó, una sincronización fiable, y lo que construyó en su lugar, un vídeo corto, "
            "que prueba la hipótesis de valor con las altas en la lista de espera como métrica; a la derecha, la lista saltando de 5.000 a 75.000 frente a un umbral ilustrativo.",
    dc_t="Anuncios en buscadores, medidos (US $)", dc_cac="coste de ganar\nun cliente", dc_rev="ingreso de un cliente\nde pago en un año",
    dc_thr="umbral (ilustrativo): CAC ≤ ingreso del primer año",
    dc_r=[("Métrica", "coste de adquisición de cliente (CAC)"), ("Resultado", "**233–388 $** por cliente, producto de 99 $"),
          ("Recuperación", "233 / 99 = **2,4** a 388 / 99 = **3,9** años"), ("Decisión", "**pivotar el canal**: mismo producto y visión")],
    dc_piv="Pivote: un programa de recomendación, con espacio gratis extra para quien invita y para el amigo que se da de alta",
    dc_desc="Descripción: los anuncios en buscadores de Dropbox costaban de 233 a 388 dólares por cliente ganado, que pagaba 99 dólares al año, frente a un "
            "umbral ilustrativo del ingreso del primer año; recuperación de 2,4 a 3,9 años; la decisión es pivotar el canal hacia la recomendación.",
    dr_t="Usuarios registrados (millones)", dr_b=["sep. 2008", "ene. 2010"], dr_v=["100.000", "4 millones"],
    dr_r=[("El canal", "recomendación con premio para las dos partes"), ("Resultado", "altas **+60%**, de forma permanente"),
          ("Por qué encaja", "el espacio cuesta poco y se comparten archivos"), ("Decisión", "**perseverar**: escalar el canal que funciona")],
    dr_desc="Descripción: los usuarios registrados de Dropbox pasaron de 100.000 en septiembre de 2008 a 4 millones en enero de 2010; la recomendación con "
            "premio para las dos partes subió las altas un 60 por ciento, y la decisión fue perseverar.",
    df_st=[("Idea y primeras pruebas", "los fundadores; la aceleradora Y Combinator (verano de 2007)", "la idea y un primer prototipo de la carpeta que se sincroniza sola"),
           ("Semilla y primeras rondas", "Sequoia: una semilla de 1,2 M$ (2007) y una ronda de 6 M$ (2008)", "una demo que funcionaba, después la lista de espera (5.000 → 75.000) y el lanzamiento público"),
           ("Crecimiento, escala y salida", "capital riesgo en rondas mayores; salida a bolsa en el Nasdaq en 2018", "crecimiento por recomendación con usuarios de pago: 4 millones en 2010")],
    df_who="Quién financió a Dropbox", df_proof="Qué había demostrado", df_ax="la incertidumbre baja; la cantidad captada sube",
    df_desc="Descripción: las tres etapas de financiación de Dropbox tal como las define la asignatura: los fundadores e Y Combinator, una semilla y una "
            "primera ronda de Sequoia, y después capital riesgo y la salida a bolsa de 2018, cada una con la prueba que la precedió.",
)


def _loop(s, nodes, cx=170, T_=50, B_=290, L_=76, R_=264, M1=128, M2=212, bw=124, bh=48, size=9.5, goal=None, pad=5):
    """Six stations on a rectangle, joined clockwise; each arrow stops 1 px short of the next box."""
    pos = [(cx, T_), (R_, M1), (R_, M2), (cx, B_), (L_, M2), (L_, M1)]
    tones = ["white", "solid_blue", "white", "solid_blue", "white", "solid_blue"]
    for (x, y), (t, sub), tone in zip(pos, nodes, tones):
        s.box(x - bw / 2, y - bh / 2, bw, bh, sub, title=t, tone=tone, size=size, title_size=10.5, pad=pad)
    h2, w2 = bh / 2, bw / 2
    legs = [
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx + w2 + 1, T_, R_ - 8, T_, R_, T_, R_, T_ + 8, R_, M1 - h2 - 1),
        "M%s,%s L%s,%s" % (R_, M1 + h2 + 1, R_, M2 - h2 - 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (R_, M2 + h2 + 1, R_, B_ - 8, R_, B_, R_ - 8, B_, cx + w2 + 1, B_),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx - w2 - 1, B_, L_ + 8, B_, L_, B_, L_, B_ - 8, L_, M2 + h2 + 1),
        "M%s,%s L%s,%s" % (L_, M2 - h2 - 1, L_, M1 + h2 + 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (L_, M1 - h2 - 1, L_, T_ + 8, L_, T_, L_ + 8, T_, cx - w2 - 1, T_),
    ]
    for d in legs:
        s.path(d, color="blue", sw=2, head="end")
    if goal:
        s.text(cx, (M1 + M2) / 2 - 4, goal[0], size=10.5, color="muted", italic=True)
        s.text(cx, (M1 + M2) / 2 + 11, goal[1], size=10.5, color="muted", italic=True)


def fig_lean_frame(L):
    """The framework: the loop, the pivot-or-persevere decision and the types of innovation; no company."""
    w = W[L]
    s = Svg(640, 336, w["lf_desc"])
    _loop(s, w["lf_nodes"], bh=44, goal=w["lf_goal"])
    rx = 344
    dcx = rx + 70
    s.box(dcx - 75, 4, 150, 24, w["lf_res"], tone="white", size=10, bold=True)
    s.arrow(dcx, 30, dcx, 44, color="fg", sw=1.3)
    dcy = 77
    s.polygon([(dcx - 70, dcy), (dcx, dcy - 32), (dcx + 70, dcy), (dcx, dcy + 32)], fill=C["grey"], stroke=C["fg"])
    s.text(dcx, dcy, w["lf_q"], size=9, bold=True, valign="middle")
    s.arrow(dcx + 71, dcy, rx + 160, dcy, color="green", sw=1.4, label=w["lf_yes"], lsize=10, loff=(0, -5))
    s.box(rx + 162, dcy - 30, 114, 60, w["lf_per"], tone="green", size=10, pad=8)
    s.arrow(dcx, dcy + 33, dcx, dcy + 47, color="orange", sw=1.4, label=w["lf_no"], lsize=10, loff=(6, 4), lanchor="start")
    s.box(rx, dcy + 48, 276, 30, w["lf_piv"], tone="orange", size=10.5, bold=True)
    s.line(rx - 6, 164, 620, 164, color="light")
    s.text(482, 180, w["lf_it"], size=11, bold=True)
    x1, x2, cw = rx + 70, rx + 174, 100
    s.text(x1 + cw / 2, 196, w["lf_cols"][0], size=10, bold=True, color="blue")
    s.text(x2 + cw / 2, 196, w["lf_cols"][1], size=10, bold=True, color="orange")
    for i, (lab, inc, rad) in enumerate(w["lf_rows"]):
        y = 202 + i * 38
        s.box(rx, y, 66, 34, lab, tone="solid_dark", size=9, bold=True, pad=2)
        s.box(x1, y, cw, 34, inc, tone="blue", size=9.5, pad=5)
        s.box(x2, y, cw, 34, rad, tone="orange", size=9.5, pad=5)
    s.text(482, 324, w["lf_lc"], size=9.5, color="muted")
    s.arrow(rx, 330, 620, 330, color="muted", sw=1.2)
    return s.render()


def ex_lean_mvp(L):
    """Case: the product Dropbox did not build yet, the video it built instead, what the video tested, and the waiting list against a threshold."""
    w = W[L]
    s = Svg(640, 320, w["dl_desc"])
    s.box(20, 8, 140, 104, w["lm_skip"][1], title=w["lm_skip"][0], tone="dashed", size=10, title_size=10.5, pad=10)
    s.box(190, 8, 150, 104, w["lm_mvp"][1], title=w["lm_mvp"][0], tone="green", size=10, title_size=10.5, pad=10)
    s.arrow(162, 60, 188, 60, color="green", sw=1.5)
    s.text(175, 127, w["lm_arrow"], size=9.5, color="green", bold=True)
    s.arrow(265, 114, 265, 134, color="blue", sw=1.5)
    s.box(20, 136, 320, 50, w["lm_hyp"][1], title=w["lm_hyp"][0], tone="blue", size=10.5, title_size=11, pad=12)
    s.arrow(180, 188, 180, 206, color="muted", sw=1.3)
    s.box(20, 208, 320, 50, w["lm_met"][1], title=w["lm_met"][0], tone="grey", size=10, title_size=10.5, pad=10)
    s.box(20, 268, 320, 44, w["dl_ok"], tone="solid_green", size=10.5, bold=True, pad=12)
    rx = 368
    s.text(488, 18, w["dl_bt"] + ": " + w["lm_x"], size=11, bold=True, color="green")
    base, k = 236, 0.0026
    for j, (lab, v, c) in enumerate([(w["dl_before"], 5000, "light"), (w["dl_after"], 75000, "green")]):
        x = rx + 14 + j * 66
        fill = C[c]
        s.rect(x, base - v * k, 50, v * k, fill=fill, stroke=C["line"] if c == "light" else fill, rx=2, opacity=0.85 if c == "green" else None)
        if j:
            s.text(x + 25, base - v * k - 6, grp(L, v), size=12, bold=True, color="green")
        else:
            s.text(x - 4, base - 2, grp(L, v), size=11, bold=True, anchor="end")
        s.text(x + 25, base + 15, lab, size=10, color="muted")
    yt = base - 10000 * k
    s.line(rx + 4, yt, rx + 136, yt, color="red", dash="4 3", sw=1.3)
    thr = w["dl_thr"].split(": ")
    s.text(rx + 142, yt - 9, thr[0] + ":", size=9.5, color="red", anchor="start")
    s.text(rx + 142, yt + 3, thr[1], size=9.5, color="red", anchor="start")
    s.line(rx + 4, base, rx + 136, base, color="muted")
    return s.render()


def ex_lean_channel(L):
    """Case: Dropbox's search ads measured against an illustrative threshold; pivot the channel."""
    w = W[L]
    s = Svg(640, 262, w["dc_desc"])
    s.text(170, 18, w["dc_t"], size=11, bold=True)
    x0, k = 128, 0.48
    for y, lab in ((40, w["dc_cac"]), (94, w["dc_rev"])):
        parts = lab.split("\n") if "\n" in lab else _wrap2(lab)
        for j, t in enumerate(parts):
            s.text(x0 - 8, y + 11 + 12 * j - 6 * (len(parts) - 1) + 2, t, size=10, bold=True, anchor="end")
    s.rect(x0, 40, 233 * k, 26, fill=C["red"], stroke=C["red"], rx=3, opacity=0.85)
    s.rect(x0 + 233 * k, 40, (388 - 233) * k, 26, fill=C["red_s"], stroke=C["red"], rx=3, dash="3 2")
    s.text(x0 + 233 * k - 6, 57, usd(L, 233), size=10.5, bold=True, color="white", anchor="end")
    s.text(x0 + 388 * k - 6, 57, usd(L, 388), size=10.5, bold=True, color="red", anchor="end")
    s.rect(x0, 94, 99 * k, 26, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.text(x0 + 99 * k - 5, 111, usd(L, 99), size=10, bold=True, color="white", anchor="end")
    xt = x0 + 99 * k
    s.line(xt, 32, xt, 128, color="fg", dash="4 3", sw=1.3)
    s.line(x0, 132, x0 + 400 * k, 132, color="muted")
    for v in (0, 100, 200, 300, 400):
        s.line(x0 + v * k, 132, x0 + v * k, 136, color="muted")
        s.text(x0 + v * k, 147, usd(L, v), size=9, color="muted")
    s.text(x0 + 200 * k, 164, w["dc_thr"], size=9.5, color="muted", italic=True)
    s.arrow(170, 172, 170, 190, color="orange", sw=1.4)
    s.box(20, 192, 300, 62, w["dc_piv"], tone="orange", size=10.5, bold=True, pad=14)
    rows(s, 346, 26, 276, w["dc_r"], rh=50, tone="red", size=10.5)
    return s.render()


def _wrap2(t):
    """Split a label into two lines at the space nearest its middle."""
    m = len(t) // 2
    cut = min((i for i, ch in enumerate(t) if ch == " "), key=lambda i: abs(i - m))
    return [t[:cut], t[cut + 1:]]


def ex_lean_referral(L):
    """Case: the referral channel works; users from 100,000 to 4 million."""
    w = W[L]
    s = Svg(640, 290, w["dr_desc"])
    s.text(160, 18, w["dr_t"], size=11, bold=True)
    base, k = 236, 50
    for j, (lab, v, t) in enumerate(zip(w["dr_b"], (0.1, 4.0), w["dr_v"])):
        x = 60 + j * 140
        s.rect(x, base - v * k, 70, max(v * k, 2), fill=C["green"], stroke=C["green"], rx=2, opacity=0.85)
        s.text(x + 35, base - v * k - 6, t, size=11, bold=True, color="green")
        s.text(x + 35, base + 16, lab, size=10.5, color="muted")
    s.line(30, base, 300, base, color="muted")
    s.arrow(140, 196, 196, 56, color="green", sw=1.4, dash=True)
    s.text(150, 112, "×40", size=13, bold=True, color="green", anchor="end")
    rows(s, 336, 26, 286, w["dr_r"], rh=58, tone="green", size=10.5)
    return s.render()


def ex_lean_funding(L):
    """Case: Dropbox's funding stages, who paid and what had been proved."""
    w = W[L]
    s = Svg(640, 272, w["df_desc"])
    for i, (t, who, proof) in enumerate(w["df_st"]):
        x = 20 + i * 210
        s.box(x, 10, 180, 36, t, tone="solid_blue", size=11, bold=True)
        s.box(x, 56, 180, 74, who, title=w["df_who"], tone="white", size=10.5, title_size=10.5)
        s.box(x, 140, 180, 82, proof, title=w["df_proof"], tone="green", size=10.5, title_size=10.5)
        if i:
            s.arrow(x - 29, 28, x - 1, 28, color="fg", sw=1.4)
    s.arrow(20, 240, 620, 240, color="muted", sw=1.3, label=w["df_ax"], loff=(0, 20), lsize=10.5)
    return s.render()


# ====================================================================== 2.6 canvas
W["en"].update(
    bm_l="← efficiency: what it takes", bm_r="value: who pays, and why →",
    bm_b={"kp": ("Key partners", "Who supplies or does part of the work?"), "ka": ("Key activities", "What must we do well?"),
          "kr": ("Key resources", "Which assets does the model need?"),
          "vp": ("Value proposition", "Which job do we do for each segment, and why us rather than a rival?"),
          "cr": ("Customer relationships", "What relationship does each segment expect?"),
          "ch": ("Channels", "How do we reach them and deliver?"), "cs": ("Customer segments", "For whom do we create value? Who pays?"),
          "cost": ("Cost structure", "What are the main costs, fixed and variable?"),
          "rev": ("Revenue streams", "What do they pay for, how and how much?")},
    bm_lean={"kp": "Lean: Problem", "ka": "Lean: Solution", "kr": "Lean: Key metrics", "cr": "Lean: Unfair advantage"},
    bm_leg="orange tag: the block the Lean Canvas swaps for a startup that is still searching",
    bf_desc="Description: the nine blocks of the Business Model Canvas, each with the question it answers: the efficiency side on the left, the value side "
            "on the right, costs and revenue at the bottom; orange tags mark the four blocks the Lean Canvas replaces.",
    # case: the value side as a two-sided platform
    pl_ab=("Airbnb", "owns no rooms"),
    pl_seg="Customer segment", pl_prop="Value proposition",
    pl_g=("Guests", "leisure travellers, families, groups"),
    pl_gp="a home or room with a local, often more space for the money",
    pl_h=("Hosts", "people with a spare room or home; property managers"),
    pl_hp="income from space they already have, with payment and protection handled",
    pl_ar=["book and pay", "a room", "list rooms", "payouts"],
    pl_rev="two-way reviews",
    pl_t3="The other three blocks of the value side",
    pl_blocks=[("Channels", "website and app; search; word of mouth"), ("Relationships", "self-service; two-way reviews; support for hosts"),
               ("Revenue streams", "a fee on each booking, paid by both sides")],
    pl_foot="Each side comes because the other is there: more hosts bring more guests, and more guests bring more hosts.",
    pl_desc="Description: Airbnb's value side as a two-sided platform: guests and hosts, each a customer segment with its own value proposition, "
            "joined through the platform by bookings, payments and two-way reviews; below, channels, relationships and revenue streams.",
    # case: compare
    cp_h=["Block", "A hotel chain", "Airbnb"],
    cp_rows=[("Key resources", "hotels it owns, leases or manages", "a platform; the rooms belong to the hosts"),
             ("Key activities", "running rooms: cleaning, reception, maintenance", "running a marketplace: matching, trust, payments"),
             ("Cost structure", "property, staff, maintenance: mostly fixed", "technology, marketing, support: few costs tied to rooms"),
             ("Revenue streams", "the room rate", "a fee on each booking")],
    cp_same="Same in both: customer segments (travellers) and channels (websites and apps)",
    cp_so="So: to add a room, a hotel builds or signs a lease; Airbnb signs up a host. That is how a platform adds capacity faster than any builder.",
    cp_desc="Description: a typical hotel chain and Airbnb compared block by block: they differ in key resources, key activities, cost structure and "
            "revenue streams, and share segments and channels.",
    # case: take
    tk_t="A €100 night, split-fee model (illustrative rates)",
    tk_g="the guest pays", tk_w="where it goes",
    tk_note="The 3 comes out of the host's €100 (orange); the 14 is added on top for the guest. Rates vary by market and over time", tk_host="host", tk_ab="Airbnb", tk_price="host's price", tk_fee="guest fee",
    tk_r=[("Host's price", "**€100** a night"), ("Guest fee, about 14%", "the guest pays 100 + 14 = **€114**"),
          ("Host fee, about 3%", "the host receives 100 − 3 = **€97**"), ("Airbnb keeps", "3 + 14 = **€17**, 15% of what the guest pays"),
          ("So", "revenue grows with **bookings, not rooms**")],
    tk_desc="Description: one illustrative 100-euro night: the guest pays 114 euros, the host's price plus a guest fee of about 14 percent; the host "
            "receives 97 after a fee of about 3 percent; Airbnb keeps 17.",
    # case: the Lean Canvas as ranked hypotheses
    lr_h=["Swapped block", "What the 2008 Lean Canvas says", "Risk, riskiest first"],
    lr_rows=[("Problem", "Would strangers pay to sleep in someone's home? Hotels are full or dear during big events", 4, "test first"),
             ("Solution", "A website to list a spare bed or room and book it online", 3, ""),
             ("Key metrics", "Listings, nights booked, hosts who list again", 2, ""),
             ("Unfair advantage", "None yet, the honest answer: the network of hosts and reviews would become it", 1, "later")],
    lr_kept="Kept from the canvas: customer segments, value proposition (made unique), channels, costs, revenue",
    lr_foot="Risk is a judgement; drafted from Airbnb's public story, not from its own documents.",
    lr_desc="Description: the four blocks the Lean Canvas swaps in, as AirBed and Breakfast might have written them in 2008, ranked by risk: "
            "the problem first, then the solution, the key metrics, and an unfair advantage that did not exist yet; below, the five blocks kept from the canvas.",
)
W["es"].update(
    bm_l="← eficiencia: lo que hace falta", bm_r="valor: quién paga y por qué →",
    bm_b={"kp": ("Socios clave", "¿Quién suministra o hace parte del trabajo?"), "ka": ("Actividades clave", "¿Qué debemos hacer bien?"),
          "kr": ("Recursos clave", "¿Qué activos necesita el modelo?"),
          "vp": ("Propuesta de valor", "¿Qué necesidad cubrimos a cada segmento y por qué nosotros y no un rival?"),
          "cr": ("Relación con clientes", "¿Qué relación espera cada segmento?"),
          "ch": ("Canales", "¿Cómo llegamos a ellos y les entregamos?"), "cs": ("Segmentos de clientes", "¿Para quién creamos valor? ¿Quién paga?"),
          "cost": ("Estructura de costes", "¿Cuáles son los costes principales, fijos y variables?"),
          "rev": ("Fuentes de ingresos", "¿Por qué pagan, cómo y cuánto?")},
    bm_lean={"kp": "Lean: Problema", "ka": "Lean: Solución", "kr": "Lean: Métricas clave", "cr": "Lean: Ventaja injusta"},
    bm_leg="etiqueta naranja: el bloque que el Lean Canvas cambia para una startup que todavía busca su modelo",
    bf_desc="Descripción: los nueve bloques del lienzo de modelo de negocio, cada uno con la pregunta que responde: el lado de la eficiencia a la izquierda, "
            "el del valor a la derecha, costes e ingresos abajo; las etiquetas naranjas marcan los cuatro bloques que sustituye el Lean Canvas.",
    pl_ab=("Airbnb", "sin habitaciones propias"),
    pl_seg="Segmento de clientes", pl_prop="Propuesta de valor",
    pl_g=("Huéspedes", "viajeros de ocio, familias, grupos"),
    pl_gp="una casa o habitación con un vecino del lugar, a menudo más espacio por el dinero",
    pl_h=("Anfitriones", "particulares con una habitación o casa libre; gestores de viviendas"),
    pl_hp="ingresos por un espacio que ya tienen, con el cobro y la protección resueltos",
    pl_ar=["reservan y pagan", "una habitación", "anuncian", "cobran"],
    pl_rev="reseñas en los dos sentidos",
    pl_t3="Los otros tres bloques del lado del valor",
    pl_blocks=[("Canales", "web y app; buscadores; boca a boca"), ("Relación", "autoservicio; reseñas en los dos sentidos; soporte al anfitrión"),
               ("Fuentes de ingresos", "una tarifa por cada reserva, que pagan los dos lados")],
    pl_foot="Cada lado acude porque está el otro: más anfitriones atraen más huéspedes, y más huéspedes atraen más anfitriones.",
    pl_desc="Descripción: el lado del valor de Airbnb como plataforma de dos lados: huéspedes y anfitriones, cada uno un segmento con su propia "
            "propuesta de valor, unidos a través de la plataforma por reservas, pagos y reseñas en los dos sentidos; debajo, canales, relación y fuentes de ingresos.",
    cp_h=["Bloque", "Una cadena hotelera", "Airbnb"],
    cp_rows=[("Recursos clave", "hoteles propios, arrendados o gestionados", "una plataforma; las habitaciones son de los anfitriones"),
             ("Actividades clave", "operar habitaciones: limpieza, recepción, mantenimiento", "operar un mercado: emparejar, confianza, pagos"),
             ("Estructura de costes", "inmuebles, plantilla, mantenimiento: sobre todo fijos", "tecnología, marketing, atención: pocos costes ligados a habitaciones"),
             ("Fuentes de ingresos", "la tarifa de la habitación", "una tarifa por cada reserva")],
    cp_same="Iguales en los dos: segmentos de clientes (viajeros) y canales (webs y apps)",
    cp_so="Por tanto: para sumar una habitación, el hotel construye o firma un arrendamiento; Airbnb da de alta a un anfitrión. Así una plataforma "
          "añade capacidad más rápido que cualquier constructor.",
    cp_desc="Descripción: una cadena hotelera típica y Airbnb comparadas bloque a bloque: difieren en recursos clave, actividades clave, estructura de costes "
            "y fuentes de ingresos, y comparten segmentos y canales.",
    tk_t="Una noche de 100 €, modelo de tarifa dividida (tasas ilustrativas)",
    tk_g="paga el huésped", tk_w="adónde va",
    tk_note="El 3 sale de los 100 € del anfitrión (naranja); el 14 lo paga el huésped encima. Las tasas varían por mercado y año", tk_host="anfitrión", tk_ab="Airbnb", tk_price="precio del anfitrión", tk_fee="tarifa del huésped",
    tk_r=[("Precio del anfitrión", "**100 €** la noche"), ("Tarifa del huésped, en torno al 14%", "el huésped paga 100 + 14 = **114 €**"),
          ("Tarifa del anfitrión, en torno al 3%", "el anfitrión recibe 100 − 3 = **97 €**"), ("Airbnb se queda", "3 + 14 = **17 €**, el 15% de lo que paga el huésped"),
          ("Por tanto", "ingresos ligados a **reservas, no a habitaciones**")],
    tk_desc="Descripción: una noche ilustrativa de 100 euros: el huésped paga 114 euros, el precio del anfitrión más una tarifa de en torno al 14 por ciento; "
            "el anfitrión recibe 97 tras una tarifa de en torno al 3 por ciento; Airbnb se queda 17.",
    lr_h=["Bloque que cambia", "Lo que dice el Lean Canvas de 2008", "Riesgo, el mayor primero"],
    lr_rows=[("Problema", "¿Pagarían unos desconocidos por dormir en casa de alguien? Los hoteles están llenos o caros en los grandes eventos", 4, "probar primero"),
             ("Solución", "Una web para anunciar una cama o habitación libre y reservarla en línea", 3, ""),
             ("Métricas clave", "Anuncios, noches reservadas, anfitriones que repiten", 2, ""),
             ("Ventaja injusta", "Ninguna todavía, la respuesta honesta: la red de anfitriones y reseñas llegaría a serlo", 1, "después")],
    lr_kept="Se mantienen del lienzo: segmentos de clientes, propuesta de valor (ahora única), canales, costes e ingresos",
    lr_foot="El riesgo es un juicio; redactado a partir de la historia pública de Airbnb, no de sus documentos.",
    lr_desc="Descripción: los cuatro bloques que incorpora el Lean Canvas, tal como AirBed and Breakfast podría haberlos escrito en 2008, ordenados "
            "por riesgo: primero el problema, después la solución, las métricas clave y una ventaja injusta que aún no existía; debajo, los cinco bloques que se mantienen.",
)


def _canvas(s, x, y, w_, h, blocks, gap=4, size=9.5, tones=None, tags=None, pad=6):
    """blocks: key -> (title, text). Standard 9-block layout; tones: key -> tone; tags: key -> orange tag text."""
    top_h = h * 0.72
    cw = (w_ - 4 * gap) / 5
    col = lambda i: x + i * (cw + gap)
    half = (top_h - gap) / 2
    lay = {
        "kp": (col(0), y, cw, top_h), "ka": (col(1), y, cw, half), "kr": (col(1), y + half + gap, cw, half),
        "vp": (col(2), y, cw, top_h), "cr": (col(3), y, cw, half), "ch": (col(3), y + half + gap, cw, half),
        "cs": (col(4), y, cw, top_h),
        "cost": (x, y + top_h + gap, (w_ - gap) / 2, h - top_h - gap),
        "rev": (x + (w_ - gap) / 2 + gap, y + top_h + gap, (w_ - gap) / 2, h - top_h - gap),
    }
    for k, (bx, by, bw, bh) in lay.items():
        t, txt = blocks[k]
        tone = (tones or {}).get(k, "white")
        s.box(bx, by, bw, bh, txt, title=t, tone=tone, size=size, title_size=10, align="start", valign="top", pad=pad)
        if tags and k in tags:
            s.pill(bx + bw / 2, by + bh - 22, tags[k], tone="solid_orange", size=8.5, anchor="middle", h=16, pad=5)
    return lay


def fig_bmc_frame(L):
    """The framework: the nine blocks and their questions, with the four Lean Canvas swaps tagged; no company."""
    w = W[L]
    s = Svg(640, 336, w["bf_desc"])
    s.text(20, 16, w["bm_l"], size=10.5, color="muted", bold=True, anchor="start")
    s.text(620, 16, w["bm_r"], size=10.5, color="muted", bold=True, anchor="end")
    _canvas(s, 20, 26, 600, 286, w["bm_b"], size=10, tones={"vp": "blue", "cost": "grey", "rev": "green"}, tags=w["bm_lean"])
    s.text(20, 330, w["bm_leg"], size=10, color="orange", anchor="start", italic=True)
    return s.render()


def ex_bmc_platform(L):
    """Case: Airbnb's value side as a two-sided platform: two segments, each with its proposition, joined through the platform."""
    w = W[L]
    s = Svg(640, 314, w["pl_desc"])
    cx, cy = 320, 104
    for j, (seg, prop, tone) in enumerate(((w["pl_g"], w["pl_gp"], "blue"), (w["pl_h"], w["pl_hp"], "green"))):
        bx = 20 if j == 0 else 440
        s.text(bx + 90, 40, w["pl_seg"], size=9.5, bold=True, color="muted")
        s.box(bx, 46, 180, 60, seg[1], title=seg[0], tone="solid_" + tone, size=10, title_size=12, pad=10)
        s.box(bx, 114, 180, 76, prop, title=w["pl_prop"], tone=tone, size=10, title_size=10, pad=10)
    s.circle(cx, cy, 42, tone="solid_dark")
    s.text(cx, cy - 6, w["pl_ab"][0], size=13, bold=True, color="#ffffff")
    for j, ln in enumerate(wrap(w["pl_ab"][1], 64, 8.5)):
        s.text(cx, cy + 10 + 10 * j, ln, size=8.5, color="#ffffff")
    ar = w["pl_ar"]

    def lab(x, y, txt, col, up):
        lines = wrap(txt, 70, 9, True)
        y0 = y - 11 * (len(lines) - 1) if up else y
        for j, ln in enumerate(lines):
            s.text(x, y0 + 11 * j, ln, size=9, color=col, bold=True)
    s.arrow(202, 80, 280, 92, color="blue", sw=1.5)
    lab(240, 74, ar[0], "blue", True)
    s.arrow(280, 118, 202, 136, color="blue", sw=1.5)
    lab(240, 146, ar[1], "blue", False)
    s.arrow(438, 80, 360, 92, color="green", sw=1.5)
    lab(400, 74, ar[2], "green", True)
    s.arrow(360, 118, 438, 136, color="green", sw=1.5)
    lab(400, 146, ar[3], "green", False)
    s.path("M115,28 Q320,-8 525,28", color="purple", sw=1.4, dash="5 3", head="both")
    s.text(320, 30, w["pl_rev"], size=9.5, color="purple", bold=True)
    s.text(320, 212, w["pl_t3"], size=10.5, bold=True, color="muted")
    bw = (600 - 2 * 10) / 3
    for i, (t_, n) in enumerate(w["pl_blocks"]):
        s.box(20 + i * (bw + 10), 220, bw, 58, n, title=t_, tone="white" if i < 2 else "green", size=10, title_size=10.5, pad=10)
    s.text(320, 302, w["pl_foot"], size=10, color="muted", italic=True)
    return s.render()


def ex_bmc_compare(L):
    """Case: a hotel chain and Airbnb differ in four blocks."""
    w = W[L]
    s = Svg(640, 310, w["cp_desc"])
    for x, t, c in zip((80, 260, 485), w["cp_h"], ("muted", "muted", "orange")):
        s.text(x, 18, t, size=11, bold=True, color=c)
    for i, (b, h, a) in enumerate(w["cp_rows"]):
        y = 28 + i * 50
        s.box(20, y, 120, 44, b, tone="solid_orange", size=10.5, bold=True, pad=4)
        s.box(148, y, 224, 44, h, tone="white", size=10.5)
        s.box(380, y, 240, 44, a, tone="orange", size=10.5)
    s.box(20, 230, 600, 26, w["cp_same"], tone="grey", size=10.5)
    s.box(20, 264, 600, 40, w["cp_so"], tone="solid_blue", size=10.5)
    return s.render()


def ex_bmc_take(L):
    """Case: Airbnb's revenue on one illustrative booking."""
    w = W[L]
    s = Svg(640, 270, w["tk_desc"])
    s.text(20, 18, w["tk_t"], size=11, bold=True, anchor="start")
    x0, k = 24, 2.5
    s.text(x0, 48, w["tk_g"] + " " + eur(L, 114), size=10.5, bold=True, anchor="start")
    s.rect(x0, 56, 100 * k, 34, fill=C["light"], stroke=C["line"], rx=2)
    s.text(x0 + 50 * k, 77, w["tk_price"] + " " + eur(L, 100), size=10, color="fg")
    s.rect(x0 + 100 * k, 56, 14 * k, 34, fill=C["green"], stroke=C["green"], rx=2, opacity=0.85)
    s.text(x0 + 107 * k, 77, "14", size=10, bold=True, color="white")
    s.text(x0 + 114 * k, 104, w["tk_fee"] + " ≈ 14%", size=9.5, color="green", anchor="end")
    s.text(x0, 140, w["tk_w"], size=10.5, bold=True, anchor="start")
    s.rect(x0, 148, 97 * k, 34, fill=C["blue_s"], stroke=C["blue"], rx=2)
    s.text(x0 + 48.5 * k, 169, w["tk_host"] + " " + eur(L, 97), size=10.5, bold=True, color="blue")
    s.rect(x0 + 97 * k, 148, 3 * k, 34, fill=C["orange"], stroke=C["orange"], rx=1, opacity=0.9)
    s.rect(x0 + 100 * k, 148, 14 * k, 34, fill=C["green"], stroke=C["green"], rx=2, opacity=0.85)
    s.text(x0 + 107 * k, 169, "14", size=10, bold=True, color="white")
    s.text(x0 + 98.5 * k, 142, "3", size=10, bold=True, color="orange")
    s.text(x0 + 114 * k, 198, w["tk_ab"] + " " + eur(L, 17) + " = 3 + 14", size=10.5, bold=True, color="green", anchor="end")
    s.box(x0 - 4, 212, 290, 44, w["tk_note"], tone="grey", size=9.5, pad=10)
    rows(s, 336, 26, 286, w["tk_r"], rh=48, tone="green", size=10.5)
    return s.render()


def ex_bmc_lean(L):
    """Case: the four blocks the Lean Canvas swaps in for AirBed & Breakfast in 2008, ranked by risk, with the blocks kept below."""
    w = W[L]
    s = Svg(640, 324, w["lr_desc"])
    for x, t_, a in zip((20, 150, 470), w["lr_h"], ("start", "start", "start")):
        s.text(x, 18, t_, size=10.5, bold=True, color="muted", anchor=a)
    for i, (blk, txt, r, tag) in enumerate(w["lr_rows"]):
        y = 28 + i * 58
        s.box(20, y, 120, 50, blk, tone="solid_orange", size=10.5, bold=True, pad=6)
        s.box(150, y, 306, 50, txt, tone="orange" if i == 0 else "white", size=10, align="start", pad=16)
        s.rect(470, y + 18, 150, 14, fill=C["light"], stroke=C["light"], rx=7)
        s.rect(470, y + 18, 150 * r / 4, 14, fill=C["red"], stroke=C["red"], rx=7, opacity=0.25 + 0.65 * r / 4)
        if tag:
            s.text(470, y + 46, tag, size=9.5, bold=True, color="red" if i == 0 else "muted", anchor="start")
    s.box(20, 266, 600, 30, w["lr_kept"], tone="grey", size=10, pad=10)
    s.text(320, 314, w["lr_foot"], size=9.5, color="muted", italic=True)
    return s.render()


# ====================================================================== tool slides (Herramientas): one slide per tool
# Unified tool style: canvas 640 wide, margins 20 left/right and 16 top/bottom, no title or footer inside the svg; headings 12 bold in
# the block's tone, body 10.5, secondary 10 muted; boxes rx 7 with tone_s fill and tone stroke 1.2; flow arrows muted 1.4, 4px off edges.
_ML, _MR, _MT, _MB, _G = 20, 620, 16, 16, 4


def _blk(s, x, y, w_, h, tone="blue", solid=False, dash=False):
    """A box in the unified style; grey is context."""
    if solid:
        s.rect(x, y, w_, h, fill=tone, stroke=tone, rx=7, sw=1.2)
    elif tone == "grey":
        s.rect(x, y, w_, h, fill="grey", stroke="line", rx=7, sw=1.2, dash=dash)
    else:
        s.rect(x, y, w_, h, fill=tone + "_s", stroke=tone, rx=7, sw=1.2, dash=dash)


def _hd(s, x, y, t, tone="blue", anchor="start", solid=False):
    s.text(x, y, t, size=12, bold=True, color="white" if solid else ("fg" if tone == "grey" else tone), anchor=anchor)


def _lines(s, x, y, t, width, size=10.5, color="fg", bold=False, anchor="start", lh=None):
    """Wrapped text from (x, y) baseline; returns the baseline after the last line."""
    lh = lh or size * 1.28
    for ln in wrap(t, width, size, bold):
        s.text(x, y, ln, size=size, color=color, bold=bold, anchor=anchor)
        y += lh
    return y


def _fit(t, size, w_, bold=False):
    """Raise if a one-line label would be wider than w_ px (text_width runs about 4% short)."""
    if text_width(t, size, bold) * 1.05 > w_:
        raise ValueError("label too wide (%d > %d): %s" % (text_width(t, size, bold) * 1.05, w_, t))
    return t


def _flow(s, x1, y1, x2, y2, color="muted", **kw):
    s.arrow(x1, y1, x2, y2, color=color, sw=1.4, **kw)


W["en"].update(
    # mission, vision, values and purpose: the chain from purpose to objectives, values across every level
    tmv_rows=[("Purpose", "why the firm exists, beyond making money", "decades"), ("Vision", "where it wants to be", "10+ years"),
              ("Mission", None, "today"), ("Objectives", "a figure and a date for each goal", "short term")],
    tmv_mis3=["what", "for whom", "advantage"],
    tmv_chain="the chain: each level makes the one above concrete",
    tmv_val=("Values", "how the firm acts at every level", "few, and proved by decisions that cost something"),
    tmv_desc="Mission, vision, values and purpose. The chain from top to bottom: purpose, why the firm exists beyond making money, for "
             "decades; vision, where it wants to be in ten years or more; mission, what it does today, for whom and on what advantage; "
             "objectives, a figure and a date for each goal; each level makes the one above concrete. The values, how the firm acts, run "
             "beside every level.",
    # stakeholders: Mitchell's classes, then the power-interest grid
    tsk_att=[("Power", "can impose its will on the firm"), ("Legitimacy", "its claim is seen as proper"), ("Urgency", "its claim cannot wait")],
    tsk_none="Outside all three circles: not a stakeholder",
    tsk_head="Mitchell's classes",
    tsk_tiers=["Definitive: all three", "Expectant: two", "Latent: one"],
    tsk_rows=[(7, "Definitive", "attend to it first"), (4, "Dominant", "expects a formal say"), (5, "Dangerous", "may turn to coercion"),
              (6, "Dependent", "needs a powerful ally"), (1, "Dormant", "could act if it gains a claim"),
              (2, "Discretionary", "no pressure"), (3, "Demanding", "loud, but cannot impose")],
    tsk_grid="Power-interest grid (Mendelow)", tsk_src="Example: El Bulli (unit 2)",
    tsk_q=["Keep satisfied", "Manage closely", "Monitor", "Keep informed"],
    tsk_pow="Power", tsk_int="Interest", tsk_lo="low", tsk_hi="high",
    tsk_desc="Stakeholders. Left, three overlapping circles, power, legitimacy and urgency, make seven numbered classes. Top right, Mitchell's "
             "classes: definitive with all three attributes; dominant, dangerous and dependent with two; dormant, discretionary and "
             "demanding with one. Bottom right, the power-interest grid (Mendelow) gives each group one action: keep satisfied (high power, "
             "low interest), manage closely (both high), monitor (both low) or keep informed (low power, high interest).",
    # Lean Startup: one build-measure-learn loop; learn is the decision, persevere or pivot
    tlc_n=[("Ideas", "the riskiest hypothesis: do customers want it, and how will new ones arrive?"),
           ("Minimum viable product", "the cheapest test that could prove the hypothesis wrong"),
           ("Data", "one actionable metric against a threshold set before the test")],
    tlc_v=["Build", "Measure", "Learn"],
    tlc_q="Does it clear the threshold?",
    tlc_yes="yes", tlc_no="no",
    tlc_per=("Persevere", "test the next hypothesis"),
    tlc_piv=("Pivot", "change one block of the model, keep the vision"),
    tlc_blocks=["customer segment", "channel", "revenue model", "product"],
    tlc_next="next turn",
    tlc_desc="Lean Startup. The build-measure-learn loop: ideas, the riskiest hypothesis, are built into a minimum viable product, the "
             "cheapest test that could prove it wrong; measuring it gives data, one actionable metric against a threshold set beforehand; "
             "learning is the decision: if the result clears the threshold, persevere and test the next hypothesis; if not, pivot one block "
             "of the model (customer segment, channel, revenue model or product) and keep the vision; both lead back to ideas for the next turn.",
)
W["es"].update(
    tmv_rows=[("Propósito", "por qué existe la empresa, más allá del dinero", "décadas"), ("Visión", "adónde quiere llegar", "10+ años"),
              ("Misión", None, "hoy"), ("Objetivos", "una cifra y una fecha para cada meta", "corto plazo")],
    tmv_mis3=["qué", "para quién", "ventaja"],
    tmv_chain="la cadena: cada nivel concreta el de arriba",
    tmv_val=("Valores", "cómo actúa la empresa en todos los niveles", "pocos, y demostrados con decisiones que cuestan algo"),
    tmv_desc="Misión, visión, valores y propósito. La cadena de arriba abajo: propósito, por qué existe la empresa más allá del dinero, "
             "para décadas; visión, adónde quiere llegar en diez años o más; misión, qué hace hoy, para quién y con qué ventaja; objetivos, "
             "una cifra y una fecha para cada meta; cada nivel concreta el de arriba. Los valores, cómo actúa la empresa, acompañan a todos "
             "los niveles.",
    tsk_att=[("Poder", "puede imponer su voluntad a la empresa"), ("Legitimidad", "su reclamación se ve como justa"),
             ("Urgencia", "su reclamación no puede esperar")],
    tsk_none="Fuera de los tres círculos: no es grupo de interés",
    tsk_head="Clases de Mitchell",
    tsk_tiers=["Definitivo: los tres", "Expectantes: dos", "Latentes: uno"],
    tsk_rows=[(7, "Definitivo", "atenderlo primero"), (4, "Dominante", "espera voz formal"), (5, "Peligroso", "puede recurrir a la coacción"),
              (6, "Dependiente", "necesita un aliado con poder"), (1, "Durmiente", "actuaría si gana una causa"),
              (2, "Discrecional", "sin presión"), (3, "Exigente", "ruidoso, pero no se impone")],
    tsk_grid="Matriz poder-interés (Mendelow)", tsk_src="Ejemplo: El Bulli (unidad 2)",
    tsk_q=["Mantener satisfecho", "Gestionar de cerca", "Vigilar", "Mantener informado"],
    tsk_pow="Poder", tsk_int="Interés", tsk_lo="bajo", tsk_hi="alto",
    tsk_desc="Grupos de interés. A la izquierda, tres círculos superpuestos, poder, legitimidad y urgencia, forman siete clases numeradas. "
             "Arriba a la derecha, las clases de Mitchell: definitivo con los tres atributos; dominante, peligroso y dependiente con dos; "
             "durmiente, discrecional y exigente con uno. Abajo a la derecha, la matriz poder-interés (Mendelow) da a cada grupo una acción: "
             "mantener satisfecho (poder alto, interés bajo), gestionar de cerca (los dos altos), vigilar (los dos bajos) o mantener informado "
             "(poder bajo, interés alto).",
    tlc_n=[("Ideas", "la hipótesis más arriesgada: ¿lo quieren los clientes y cómo llegarán los nuevos?"),
           ("Producto mínimo viable", "la prueba más barata que pueda demostrar que la hipótesis es falsa"),
           ("Datos", "una métrica accionable frente a un umbral fijado antes de la prueba")],
    tlc_v=["Crear", "Medir", "Aprender"],
    tlc_q="¿Supera el umbral?",
    tlc_yes="sí", tlc_no="no",
    tlc_per=("Perseverar", "probar la siguiente hipótesis"),
    tlc_piv=("Pivotar", "cambiar un bloque del modelo, mantener la visión"),
    tlc_blocks=["segmento de clientes", "canal", "modelo de ingresos", "producto"],
    tlc_next="siguiente vuelta",
    tlc_desc="Lean Startup. El ciclo crear-medir-aprender: las ideas, la hipótesis más arriesgada, se crean como producto mínimo viable, la "
             "prueba más barata que pueda demostrar que es falsa; medirlo da datos, una métrica accionable frente a un umbral fijado antes; "
             "aprender es la decisión: si el resultado supera el umbral, perseverar y probar la siguiente hipótesis; si no, pivotar un bloque "
             "del modelo (segmento de clientes, canal, modelo de ingresos o producto) y mantener la visión; las dos vuelven a las ideas para "
             "la siguiente vuelta.",
)


def tool_mvv(L):
    """Tool slide: mission, vision, values and purpose drawn plainly as the chain purpose, vision, mission, objectives (each level makes
    the one above concrete, with its time horizon), and the values beside every level."""
    w = W[L]
    s = Svg(640, 260, w["tmv_desc"])
    rx0, rw, rh, gap = _ML, 440, 36, 26
    vx = rx0 + rw + 24
    col = rx0 + 12 + max(text_width(t, 12, True) for t, _, _ in w["tmv_rows"]) + 14
    ys = [_MT + i * (rh + gap) for i in range(4)]
    for y, (t, d, hz) in zip(ys, w["tmv_rows"]):
        _blk(s, rx0, y, rw, rh, "blue")
        _hd(s, rx0 + 12, y + 23, t)
        s.text(rx0 + rw - 12, y + 22, hz, size=10, color="muted", anchor="end")
        room = rx0 + rw - 12 - text_width(hz, 10) - 12 - col
        if d:
            s.text(col, y + 22, _fit(d, 10.5, room), size=10.5, anchor="start")
        else:
            cx = col
            for c in w["tmv_mis3"]:
                cx += s.pill(cx, y + 9, c, tone="white", size=10, h=19, pad=7) + 5
            if cx - 5 > col + room:
                raise ValueError("mission chips too wide")
        # each level makes the one above concrete
        if y != ys[-1]:
            _flow(s, rx0 + 40, y + rh + _G, rx0 + 40, y + rh + gap - _G)
    s.text(rx0 + 50, ys[0] + rh + gap / 2 + 4, w["tmv_chain"], size=10, color="muted", anchor="start")
    # the values run beside every level: a purple block joined to each one
    t, d, d2 = w["tmv_val"]
    vy0, vy1 = ys[0], ys[-1] + rh
    _blk(s, vx, vy0, _MR - vx, vy1 - vy0, "purple")
    _hd(s, vx + 12, vy0 + 23, t, "purple")
    yy = _lines(s, vx + 12, vy0 + 44, d, _MR - vx - 24)
    _lines(s, vx + 12, yy + 4, d2, _MR - vx - 24, size=10, color="muted")
    for y in ys:
        s.line(rx0 + rw, y + rh / 2, vx, y + rh / 2, color="purple", sw=1.2, dash="3 3")
    s.h = vy1 + _MB
    return s.render()


def _venn3(s, cx, cy, r):
    for (dx, dy), c in zip(((-50, -42), (50, -42), (0, 42)), ("blue", "green", "orange")):
        _venn(s, cx + dx, cy + dy, r, c)


LIST_STEP = 24   # numbered-ball lists: one ball per row on one centre line, 8 px clear between balls (r 8)


def tool_stakeholders(L):
    """Tool slide: stakeholders in one analysis; Mitchell's three attributes as circles and seven numbered classes (who matters),
    then the power-interest grid (Mendelow) with one action per group."""
    w = W[L]
    s = Svg(640, 380, w["tsk_desc"])
    cx, cy, r = 150, 188, 66
    _venn3(s, cx, cy, r)
    (p, pd), (lg, ld), (u, ud) = w["tsk_att"]
    s.icon("bolt", _ML + 9, _MT + 10, size=18, color="blue")
    _hd(s, _ML + 22, _MT + 15, p, "blue")
    _lines(s, _ML, _MT + 31, pd, 116, size=10, color="muted")
    lx = 284
    s.icon("scale", lx - text_width(lg, 12, True) - 13, _MT + 10, size=18, color="green")
    _hd(s, lx, _MT + 15, lg, "green", anchor="end")
    _lines(s, lx, _MT + 31, ld, 116, size=10, color="muted", anchor="end")
    uy = cy + 42 + r + 22
    s.icon("clock", cx - text_width(u, 12, True) / 2 - 7, uy - 5, size=18, color="orange")
    _hd(s, cx + 6, uy, u, "orange", anchor="middle")
    s.text(cx, uy + 15, ud, size=10, color="muted")
    s.text(_ML, uy + 38, w["tsk_none"], size=10, color="muted", anchor="start")
    # numbered regions; the most attention (7) is the one solid mark
    # each overlap's ball at the point farthest from every circle edge, so it sits inside its own region (Daniel)
    marks = {7: (cx, cy - 15, "solid_orange"), 4: (cx, cy - 42, "orange"), 5: (cx - 25, cy, "orange"), 6: (cx + 25, cy, "orange"),
             1: (cx - 86, cy - 48, "grey"), 2: (cx + 86, cy - 48, "grey"), 3: (cx, cy + 76, "grey")}
    for n, (x, y, tone) in marks.items():
        s.circle(x, y, 10.5, tone=tone, text=str(n), size=10.5, bold=True)
    # Mitchell's classes, most attention first
    tier_of = {7: 0, 4: 1, 5: 1, 6: 1, 1: 2, 2: 2, 3: 2}
    chip = {0: "solid_orange", 1: "orange", 2: "grey"}
    px0 = 322
    _hd(s, px0, _MT + 15, w["tsk_head"])
    b, cur = _MT + 15, None    # one vertical rhythm: heading, tier labels and ball rows sit LIST_STEP apart (baselines)
    nx = px0 + 22
    dx = nx + max(text_width(n_, 10.5, True) for _, n_, _ in w["tsk_rows"]) + 10
    for n, name, note in sorted(w["tsk_rows"]):     # 1 to 7 down the page: latent, expectant, definitive
        t = tier_of[n]
        if t != cur:
            b += LIST_STEP
            s.text(px0, b, w["tsk_tiers"][t], size=10, color="muted", bold=True, anchor="start")
            cur = t
        b += LIST_STEP
        s.circle(px0 + 8, b - 4, 8, tone=chip[t], text=str(n), size=9.5, bold=True)
        s.text(nx, b, name, size=10.5, bold=True, anchor="start")
        s.text(dx, b, _fit(note, 10, _MR - dx), size=10, color="muted", anchor="start")
    # then the power-interest grid: one action per group; its heading one step plus a section gap below
    gy0 = b + LIST_STEP + 10 - 13
    _hd(s, px0, gy0 + 13, w["tsk_grid"])
    gx0 = px0 + axes_room(w["tsk_lo"], w["tsk_hi"])    # the y title on the column's left edge
    cw, ch, g = (_MR - gx0 - 4) / 2, 34, 4
    cy0 = gy0 + 22
    style = {0: ("orange", False), 1: ("orange", True), 2: ("grey", False), 3: ("blue", False)}
    s.src = w["tsk_src"]
    for k, name in enumerate(w["tsk_q"]):
        x, y = gx0 + (k % 2) * (cw + g), cy0 + (k // 2) * (ch + g)
        tone, solid = style[k]
        _blk(s, x, y, cw, ch, tone, solid=solid)
        s.group("tpl off")
        s.text(x + cw / 2, y + ch / 2 + 4, _fit(name, 10.5, cw - 10, True), size=10.5, bold=True,
               color="white" if solid else ("fg" if tone == "grey" else tone))
        # the example: El Bulli's groups in the cell their power and interest give (unit 2)
        s.end().group("tex")
        gs = [w["sg_names"][g] for g in sorted(w["sg_act"]) if w["sg_act"][g] == name.lower()]
        for j, nm in enumerate(gs):
            if text_width(nm, 10, True) + 22 > cw:
                raise ValueError("stakeholder name too wide for its cell: " + nm)
            s.tag(x + 12, y + ch / 2 - 6.5 * (len(gs) - 1) + 13 * j, nm, tone="white" if solid else ("muted" if tone == "grey" else tone),
                  r=3.5, color="#ffffff" if solid else "fg")
        s.end()
    yb = matrix_axes(s, gx0, cy0, gx0 + 2 * cw + g, cy0 + 2 * ch + g, w["tsk_pow"], w["tsk_int"], w["tsk_lo"], w["tsk_hi"],
                     w["tsk_lo"], w["tsk_hi"])
    s.h = max(yb, uy + 38) + 3 + _MB
    return s.render()


def tool_lean_cycle(L):
    """Tool slide: Lean Startup as one loop; ideas, minimum viable product and data joined by build and measure, then learn as the
    decision (persevere, or pivot one block and keep the vision), and both outcomes back to ideas for the next turn."""
    w = W[L]
    s = Svg(640, 360, w["tlc_desc"])
    gap = 56
    bw = (_MR - _ML - 2 * gap) / 3
    xs = [_ML + i * (bw + gap) for i in range(3)]
    heads = [wrap(t, bw - 24, 12, True) for t, _ in w["tlc_n"]]
    bodies = [wrap(d, bw - 24, 10.5) for _, d in w["tlc_n"]]
    bh = max(16 + 15 * len(h_) + 4 + 13.5 * len(b_) for h_, b_ in zip(heads, bodies)) + 4
    y0 = _MT
    for x, hl, bl in zip(xs, heads, bodies):
        _blk(s, x, y0, bw, bh, "blue")
        yy = y0 + 22
        for ln in hl:
            _hd(s, x + 12, yy, ln)
            yy += 15
        yy += 4
        for ln in bl:
            s.text(x + 12, yy, ln, size=10.5, anchor="start")
            yy += 13.5
    my = y0 + bh / 2
    for i in range(2):
        x1, x2 = xs[i] + bw + _G, xs[i + 1] - _G
        _flow(s, x1, my, x2, my)
        s.text((x1 + x2) / 2, my - 7, w["tlc_v"][i], size=10.5, bold=True)
    # learn: the decision under the data
    dcx, hw, hh = xs[2] + bw / 2, 78, 34
    dcy = y0 + bh + 28 + hh
    _flow(s, dcx, y0 + bh + _G, dcx, dcy - hh - _G)
    s.text(dcx + 8, y0 + bh + 18, w["tlc_v"][2], size=10.5, bold=True, anchor="start")
    s.polygon([(dcx - hw, dcy), (dcx, dcy - hh), (dcx + hw, dcy), (dcx, dcy + hh)], fill=C["blue_s"], stroke=C["blue"], sw=1.2)
    qs = wrap(w["tlc_q"], 96, 10.5, True)
    for j, ln in enumerate(qs):
        s.text(dcx, dcy - (len(qs) - 1) * 6.5 + j * 13 + 4, ln, size=10.5, bold=True)
    # yes: persevere
    t, d = w["tlc_per"]
    pw_ = 190
    px_ = dcx - hw - 40 - pw_
    ph = 50
    py_ = dcy - ph / 2
    _blk(s, px_, py_, pw_, ph, "green")
    _hd(s, px_ + 12, py_ + 21, t, "green")
    s.text(px_ + 12, py_ + 39, _fit(d, 10.5, pw_ - 20), size=10.5, anchor="start")
    s.arrow(dcx - hw - _G, dcy, px_ + pw_ + _G, dcy, color="green", sw=1.4, label=w["tlc_yes"], lsize=10.5, lbold=True, loff=(0, -6))
    # no: pivot one block of the model
    t, d = w["tlc_piv"]
    vy = dcy + hh + 26
    vx = xs[0] + bw / 2 + 40
    vh = 58
    _blk(s, vx, vy, _MR - vx, vh, "orange")
    s.arrow(dcx, dcy + hh + _G, dcx, vy - _G, color="red", sw=1.4, label=w["tlc_no"], lsize=10.5, lbold=True, loff=(8, 4), lanchor="start")
    _hd(s, vx + 12, vy + 21, t, "orange")
    s.text(vx + 20 + text_width(t, 12, True), vy + 21, _fit(d, 10.5, _MR - vx - 32 - text_width(t, 12, True)), size=10.5, anchor="start")
    cx_ = vx + 12
    for b in w["tlc_blocks"]:
        cx_ += s.pill(cx_, vy + 31, b, tone="white", size=10, h=19, pad=7) + 5
    if cx_ - 5 > _MR - 8:
        raise ValueError("pivot chips too wide")
    # both outcomes go back to ideas: the next turn
    rx = xs[0] + bw / 2
    s.path("M%s,%s L%s,%s" % (px_ - _G, dcy, rx, dcy), color="muted", sw=1.4)
    s.path("M%s,%s L%s,%s L%s,%s" % (vx - _G, vy + vh / 2, rx, vy + vh / 2, rx, y0 + bh + _G), color="muted", sw=1.4, head="end")
    s.text(rx - 8, (y0 + bh + dcy) / 2 + 4, w["tlc_next"], size=10, color="muted", anchor="end")
    s.h = vy + vh + _MB
    return s.render()
