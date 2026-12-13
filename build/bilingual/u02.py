"""Unit 2, purpose and starting point: the framework figures and the case figures, in English (L="en") or Spanish (L="es").
Cases: El Bulli (2.1, 2.3, 2.4), Termoibérica, the course's fictional class case (2.2), Dropbox (2.5), Airbnb (2.6).
El Bulli's euros per diner are illustrative and shared by 2.4: willingness to pay 1,000, price 250, cost 300, suppliers' floor 200,
8,000 diners a season, €5m of capital at 8%."""
from svg import Svg, C, TONES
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
          "Few, and proved by decisions that cost something", "SMART (2.2.1), and traceable to the mission"],
    mv_axis="specific, short term   ↔   general, long term",
    mv_foot="Read down: each level makes the one above concrete. Read up: every objective traces back to the mission.",
    mv_desc="Description: the hierarchy of goals in four levels, purpose and vision, mission, values and strategic objectives, with the question each "
            "level answers and the test it must pass, from general and long term at the top to specific and short term at the bottom.",
    # case: the chain
    mc_h=["Level", "El Bulli, drafted from the case", "Evidence in the case"],
    mc_b=["Push the limits of cooking through creativity, and be the reference laboratory of culinary innovation",
          "Invent new dishes and techniques and serve them as a tasting menu to diners who travel for a unique experience",
          "Creativity before customers; freedom; rigour; generosity in sharing",
          "Measured by creative output: new dishes created and catalogued every season"],
    mc_e=["Best restaurant in the world five times; techniques copied everywhere", "A new menu every season; about 2 million requests for 8,000 seats",
          "Closed half the year to create; techniques published in catalogues", "1,846 dishes catalogued by 2011; covers stayed near 8,000"],
    mc_foot="Every level points to creativity, not to covers: the chain is coherent.",
    mc_desc="Description: El Bulli's hierarchy of goals drafted from the case: purpose and vision about creativity, a mission about inventing dishes for "
            "diners who travel, values led by creativity first, and objectives measured by new dishes, each with the evidence from the case.",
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
    ch_h=["Level", "Restaurant, to 2011", "Foundation, from 2011"],
    ch_rows=[("Purpose and vision", "Kept: creativity as the engine of cooking", None),
             ("Mission", "Invent dishes and serve them to about 8,000 diners a season",
              "Research creativity and share it with chefs, companies and the public"),
             ("Values", "Kept: creativity first; generosity in sharing", None),
             ("Objectives", "A new menu every season",
              "Research, archives and exhibitions; since 2023 the elBulli1846 museum-laboratory on the old site")],
    ch_why="Why: the restaurant did not pay its way (2.4.1). The mission changed with the conditions; the purpose and the values are what stayed.",
    ch_desc="Description: El Bulli's four levels before and after 2011: purpose, vision and values kept; mission and objectives rewritten when the "
            "restaurant became a foundation.",
)
W["es"].update(
    mv_h=["Nivel", "La pregunta que responde", "La prueba que debe superar"],
    mv_lv=[("Propósito y visión", "por qué importa; adónde quiere llegar"), ("Misión", "la razón de ser de hoy"),
           ("Valores", "cómo se comporta"), ("Objetivos estratégicos", "qué mide")],
    mv_q=["¿Por qué importamos y dónde queremos estar dentro de diez años?", "¿Qué hacemos, para quién y sobre qué ventaja ganamos?",
          "¿Cómo actuamos cuando ninguna regla dice qué hacer?", "¿Qué lograremos, cuánto y para cuándo?"],
    mv_t=["Inspira y mira lejos, pero descarta opciones", "Nombra los tres elementos; no podría ser de un rival",
          "Pocos, y demostrados con decisiones que cuestan algo", "SMART (2.2.1) y vinculados a la misión"],
    mv_axis="específico, corto plazo   ↔   general, largo plazo",
    mv_foot="Hacia abajo, cada nivel concreta el de arriba. Hacia arriba, todo objetivo remonta a la misión.",
    mv_desc="Descripción: la jerarquía de objetivos en cuatro niveles, propósito y visión, misión, valores y objetivos estratégicos, con la pregunta "
            "que responde cada nivel y la prueba que debe superar, de lo general y a largo plazo arriba a lo específico y a corto plazo abajo.",
    mc_h=["Nivel", "El Bulli, redactado a partir del caso", "Pruebas en el caso"],
    mc_b=["Llevar la cocina al límite con la creatividad y ser el laboratorio de referencia de la innovación culinaria",
          "Inventar platos y técnicas nuevos y servirlos como menú degustación a comensales que viajan en busca de una experiencia única",
          "La creatividad antes que el cliente; libertad; rigor; generosidad al compartir",
          "Medidos por la producción creativa: platos nuevos creados y catalogados cada temporada"],
    mc_e=["Mejor restaurante del mundo cinco veces; técnicas copiadas en todas partes", "Un menú nuevo cada temporada; unos 2 millones de peticiones para 8.000 plazas",
          "Cerraba medio año para crear; publicaba sus técnicas en catálogos", "1.846 platos catalogados en 2011; los cubiertos, cerca de 8.000"],
    mc_foot="Todos los niveles apuntan a la creatividad, no a los cubiertos: la cadena es coherente.",
    mc_desc="Descripción: la jerarquía de objetivos de El Bulli redactada a partir del caso: propósito y visión sobre la creatividad, una misión sobre "
            "inventar platos para comensales que viajan, valores encabezados por la creatividad y objetivos medidos en platos nuevos, cada uno con su prueba en el caso.",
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
    ch_h=["Nivel", "Restaurante, hasta 2011", "Fundación, desde 2011"],
    ch_rows=[("Propósito y visión", "Se mantiene: la creatividad como motor de la cocina", None),
             ("Misión", "Inventar platos y servirlos a unos 8.000 comensales por temporada",
              "Investigar la creatividad y compartirla con cocineros, empresas y el público"),
             ("Valores", "Se mantienen: la creatividad primero; generosidad al compartir", None),
             ("Objetivos", "Un menú nuevo cada temporada",
              "Investigación, archivo y exposiciones; desde 2023, el museo-laboratorio elBulli1846 en el antiguo local")],
    ch_why="Por qué: el restaurante no cubría sus costes (2.4.1). La misión cambió con las condiciones; el propósito y los valores son lo que se quedó.",
    ch_desc="Descripción: los cuatro niveles de El Bulli antes y después de 2011: propósito, visión y valores se mantienen; la misión y los objetivos se "
            "reescriben cuando el restaurante se convierte en fundación.",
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


def ex_mvv_chain(L):
    """Case: El Bulli's hierarchy of goals drafted from the case, with the evidence for each level."""
    w = W[L]
    s = Svg(640, 318, w["mc_desc"])
    for x, t in zip((115, 330, 545), w["mc_h"]):
        s.text(x, 18, t, size=11, bold=True, color="orange" if x == 330 else "muted")
    for i in range(4):
        y = 28 + i * 66
        s.box(40, y, 150, 58, "", title=w["mv_lv"][i][0], tone=_LV_TONES[i], size=10, title_size=11.5)
        s.box(206, y, 250, 58, w["mc_b"][i], tone="orange", size=10.5)
        s.box(472, y, 148, 58, w["mc_e"][i], tone="grey", size=9.5)
        s.arrow(191, y + 29, 204, y + 29, color="muted", sw=1.2)
        s.arrow(457, y + 29, 470, y + 29, color="muted", sw=1.2)
    _ladder(s, 22, 30, 256)
    s.text(330, 308, w["mc_foot"], size=10.5, color="green", bold=True)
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
    s = Svg(640, 300, w["ch_desc"])
    for x, t, c in zip((90, 278, 512), w["ch_h"], ("muted", "muted", "orange")):
        s.text(x, 18, t, size=11, bold=True, color=c)
    for i, (lv, before, after) in enumerate(w["ch_rows"]):
        y = 28 + i * 58
        s.box(20, y, 140, 50, "", title=lv, tone=_LV_TONES[i], size=10, title_size=11)
        if after:
            s.box(168, y, 220, 50, before, tone="white", size=10.5)
            s.arrow(390, y + 25, 404, y + 25, color="orange", sw=1.4)
            s.box(406, y, 214, 50, after, tone="orange", size=10)
        else:
            s.box(168, y, 452, 50, before, tone="grey", size=10.5, bold=True)
    s.box(20, 262, 600, 36, w["ch_why"], tone="blue", size=10, pad=22)
    return s.render()


# ====================================================================== 2.2 objectives
W["en"].update(
    sm_t="The SMART check of one target",
    sm_rows=[("S", "Specific", "one variable, one scope: read it in the wording", False),
             ("M", "Measurable", "a unit and a source: read it in the wording", False),
             ("A", "Achievable", "compute the growth it implies against history", True),
             ("R", "Relevant", "trace it up to an element of the mission", True),
             ("T", "Time-bound", "a date, and a date for the review", False)],
    sm_note="orange: needs analysis, not just reading",
    ok_t="From objective to task: the OKR cascade",
    ok_lv=[("Strategic objective", "SMART, several years", "solid_blue"), ("OKR objective", "qualitative, one quarter: the direction", "blue"),
           ("Key results (2 to 5)", "from a start value to a target; each scored from 0 to 1", "green"),
           ("Initiatives", "tasks: done or not done, never scored", "grey")],
    ok_f="Score = (reached − start) / (target − start). An average of 0.6–0.7 is a good stretch; 1.0 every quarter means too easy",
    ok_kpi="A KPI is watched all the time, with or without a target (10.7.1)",
    of_desc="Description: left, the five SMART letters with the test for each, achievable and relevant marked as needing analysis; right, the OKR "
            "cascade from a strategic objective to an OKR objective, its key results and the initiatives, with the scoring formula.",
    # case: SMART check
    sc_h=["As written: 30% abroad by 2027", "Rewritten: 15% abroad by end-2028"],
    sc_rows=[("S", "Specific", "revenue outside Spain and Portugal", True, "same scope", True),
             ("M", "Measurable", "a share of revenue, in %", True, "15%, that is about €35m", True),
             ("A", "Achievable", "needs €84m abroad against €21m today: ×4.0 in a year", False,
              "needs +30% a year from €21m: a stretch, but possible", True),
             ("R", "Relevant", "serves the goal of growing abroad", True, "growth with margin: Mexico at break-even first", True),
             ("T", "Time-bound", "end of 2027", True, "end of 2028, reviewed every quarter", True)],
    sc_foot="Four letters are read in the wording; only the arithmetic shows that the A fails.",
    sc_desc="Description: Termoibérica's target of 30 percent of revenue abroad by 2027 checked letter by letter: it passes specific, measurable, "
            "relevant and time-bound and fails achievable; the rewrite, 15 percent by the end of 2028, passes all five.",
    # case: the calculation
    tc_in="Inputs: Iberia sells €192m (Exhibit 1), assumed to grow 2% a year; abroad sells €21.0m in 2026; target: 30% outside Iberia by 2027",
    tc_steps=["Iberia in 2027 = 192 × 1.02 = **€195.8m**", "Iberia must be 70% of the total: 195.8 / 0.7 = **€279.8m**",
              "Abroad = 279.8 − 195.8 = **€84.0m**, that is 84.0 / 21.0 = **×4.0** in one year",
              "Rewrite, 15% by 2028: Iberia = 192 × 1.02² = €199.8m; abroad = 199.8 × 0.15 / 0.85 = **€35.3m**",
              "Growth needed: (35.3 / 21.0)^½ − 1 = **+30% a year**: stretching but possible"],
    tc_bt="Sales abroad needed (€m)", tc_bars=["today", "2028 at 15%", "2027 at 30%"], tc_foot="×4.0 in one year fails the A",
    tc_desc="Description: step-by-step check of the target of 30 percent of revenue abroad by 2027: it needs 84.0 million euros abroad, four times "
            "today's 21.0; the rewrite of 15 percent by 2028 needs 35.3 million, about 30 percent growth a year.",
    # case: OKR
    oc_lv=[("Strategic objective", "15% of revenue abroad by end-2028", "solid_blue"),
           ("OKR objective, next quarter", "Win the trust of Mexican installers", "blue"),
           ("Initiative (not scored)", "A certification course in Monterrey", "grey")],
    oc_kr="Key results, scored at quarter end",
    oc_krs=[("KR1  Certified installers 35 → 200", "reached 167:  132 / 165", 0.8),
            ("KR2  Claims per 100 units 4.8 → 2.0", "reached 3.4:  1.4 / 2.8", 0.5),
            ("KR3  Lead time 6 → 2 weeks", "reached 2.4 weeks:  3.6 / 4", 0.9)],
    oc_avg="Average (0.8 + 0.5 + 0.9) / 3 = **0.73**: a good stretch. Start values from Exhibit 1; the results are illustrative",
    oc_desc="Description: Termoibérica's OKR cascade: the strategic objective of 15 percent abroad by 2028, the quarterly objective of winning the trust "
            "of Mexican installers, an initiative, and three key results scored 0.8, 0.5 and 0.9, average 0.73.",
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
    sm_note="naranja: exige análisis, no basta con leer",
    ok_t="Del objetivo a la tarea: la cascada OKR",
    ok_lv=[("Objetivo estratégico", "SMART, varios años", "solid_blue"), ("Objetivo OKR", "cualitativo, un trimestre: la dirección", "blue"),
           ("Resultados clave (2 a 5)", "de un inicio a una meta; cada uno puntúa de 0 a 1", "green"),
           ("Iniciativas", "tareas: hechas o no hechas, nunca puntúan", "grey")],
    ok_f="Puntuación = (alcanzado − inicio) / (meta − inicio). Una media de 0,6–0,7 es buena exigencia; 1,0 cada trimestre, demasiado fácil",
    ok_kpi="Un KPI se vigila siempre, con o sin meta (10.7.1)",
    of_desc="Descripción: a la izquierda, las cinco letras SMART con la prueba de cada una, alcanzable y relevante marcadas porque exigen análisis; a la "
            "derecha, la cascada OKR del objetivo estratégico al objetivo OKR, sus resultados clave y las iniciativas, con la fórmula de puntuación.",
    sc_h=["Tal como está: 30% fuera en 2027", "Reformulada: 15% fuera a finales de 2028"],
    sc_rows=[("S", "Específico", "facturación fuera de España y Portugal", True, "mismo ámbito", True),
             ("M", "Medible", "un peso sobre la facturación, en %", True, "15%, es decir, unos 35 M€", True),
             ("A", "Alcanzable", "exige 84 M€ fuera frente a 21 M€ hoy: ×4,0 en un año", False,
              "exige +30% al año desde 21 M€: exigente pero posible", True),
             ("R", "Relevante", "sirve al objetivo de crecer fuera", True, "crecer con margen: México, antes en punto muerto", True),
             ("T", "Temporal", "finales de 2027", True, "finales de 2028, revisado cada trimestre", True)],
    sc_foot="Cuatro letras se leen en el enunciado; solo las cuentas muestran que la A falla.",
    sc_desc="Descripción: la meta de Termoibérica, el 30 por ciento de la facturación fuera en 2027, revisada letra a letra: cumple específico, medible, "
            "relevante y temporal y falla alcanzable; la reformulación, 15 por ciento a finales de 2028, cumple las cinco.",
    tc_in="Datos: Iberia vende 192 M€ (Anexo 1), con un crecimiento supuesto del 2% anual; fuera vende 21,0 M€ en 2026; meta: 30% fuera de Iberia en 2027",
    tc_steps=["Iberia en 2027 = 192 × 1,02 = **195,8 M€**", "Iberia debe ser el 70% del total: 195,8 / 0,7 = **279,8 M€**",
              "Fuera = 279,8 − 195,8 = **84,0 M€**, es decir, 84,0 / 21,0 = **×4,0** en un año",
              "Reformulada, 15% en 2028: Iberia = 192 × 1,02² = 199,8 M€; fuera = 199,8 × 0,15 / 0,85 = **35,3 M€**",
              "Crecimiento necesario: (35,3 / 21,0)^½ − 1 = **+30% al año**: exigente pero posible"],
    tc_bt="Ventas fuera necesarias (M€)", tc_bars=["hoy", "2028 al 15%", "2027 al 30%"], tc_foot="×4,0 en un año: falla la A",
    tc_desc="Descripción: comprobación paso a paso de la meta del 30 por ciento de la facturación fuera en 2027: exige 84,0 millones de euros fuera, cuatro "
            "veces los 21,0 de hoy; la reformulación del 15 por ciento en 2028 exige 35,3 millones, en torno a un 30 por ciento de crecimiento al año.",
    oc_lv=[("Objetivo estratégico", "15% de la facturación fuera a finales de 2028", "solid_blue"),
           ("Objetivo OKR, próximo trimestre", "Ganar la confianza del instalador mexicano", "blue"),
           ("Iniciativa (no puntúa)", "Un curso de certificación en Monterrey", "grey")],
    oc_kr="Resultados clave, puntuados al cierre del trimestre",
    oc_krs=[("RC1  Instaladores certificados 35 → 200", "alcanzado 167:  132 / 165", 0.8),
            ("RC2  Reclamaciones por 100 equipos 4,8 → 2,0", "alcanzado 3,4:  1,4 / 2,8", 0.5),
            ("RC3  Plazo de entrega 6 → 2 semanas", "alcanzado 2,4 sem.:  3,6 / 4", 0.9)],
    oc_avg="Media (0,8 + 0,5 + 0,9) / 3 = **0,73**: buena exigencia. Valores iniciales del Anexo 1; los resultados son ilustrativos",
    oc_desc="Descripción: la cascada OKR de Termoibérica: el objetivo estratégico del 15 por ciento fuera en 2028, el objetivo trimestral de ganar la "
            "confianza del instalador mexicano, una iniciativa y tres resultados clave puntuados 0,8, 0,5 y 0,9, media 0,73.",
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
    s.text(20, 300, w["sm_note"], size=10, color="orange", anchor="start", italic=True)
    rx = 336
    s.text(478, 16, w["ok_t"], size=11.5, bold=True)
    ys = [26, 78, 130, 194]
    hs = [42, 42, 54, 42]
    for i, ((t, sub, tone), y, h) in enumerate(zip(w["ok_lv"], ys, hs)):
        s.box(rx, y, 284, h, sub, title=t, tone=tone, size=10, title_size=11, pad=18)
        if i < 3:
            s.arrow(rx + 142, y + h + 1, rx + 142, ys[i + 1] - 1, color="fg", sw=1.3)
    s.box(rx, 246, 284, 56, w["ok_f"], tone="blue", size=10, pad=18)
    s.text(rx, 322, w["ok_kpi"], size=10, color="muted", anchor="start", italic=True)
    return s.render()


def ex_smart(L):
    """Case: the target as written and as rewritten, letter by letter."""
    w = W[L]
    s = Svg(640, 314, w["sc_desc"])
    s.text(254, 18, w["sc_h"][0], size=11, bold=True, color="orange")
    s.text(500, 18, w["sc_h"][1], size=11, bold=True, color="green")
    for i, (l, name, a, oka, b, okb) in enumerate(w["sc_rows"]):
        y = 28 + i * 52
        s.circle(32, y + 22, 12, tone="solid_blue" if oka else "solid_red", text=l, size=12, bold=True)
        s.text(50, y + 26, name, size=10.5, bold=True, anchor="start")
        s.box(138, y, 232, 44, a, tone="white" if oka else "red", size=10, align="start", pad=16)
        s.text(380, y + 27, "✓" if oka else "✗", size=15, bold=True, color="green" if oka else "red")
        s.box(394, y, 212, 44, b, tone="green" if not oka else "white", size=10, align="start", pad=16)
        s.text(618, y + 27, "✓", size=15, bold=True, color="green")
    s.text(320, 302, w["sc_foot"], size=10.5, color="muted", italic=True)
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
    """Case: Termoibérica's cascade and the OKR for Mexico, scored."""
    w = W[L]
    s = Svg(640, 274, w["oc_desc"])
    ys = [10, 92, 174]
    for i, ((t, sub, tone), y) in enumerate(zip(w["oc_lv"], ys)):
        s.box(20, y, 200, 62, sub, title=t, tone=tone, size=10.5, title_size=10.5, pad=10)
    s.arrow(120, 73, 120, 91, color="fg", sw=1.3)
    s.arrow(221, 123, 238, 123, color="blue", sw=1.3)
    s.arrow(221, 205, 238, 190, color="muted", sw=1.2, dash=True)
    rx = 240
    s.text(rx + 190, 20, w["oc_kr"], size=11, bold=True)
    for i, (t, r, sc) in enumerate(w["oc_krs"]):
        y = 30 + i * 60
        s.rect(rx, y, 380, 52, fill="white", stroke="line", rx=6)
        s.text(rx + 10, y + 16, t, size=10.5, bold=True, anchor="start")
        s.rect(rx + 10, y + 23, 250, 11, fill="grey", stroke="light", rx=3)
        col = C["green"] if sc >= 0.7 else C["orange"]
        s.rect(rx + 10, y + 23, 250 * sc, 11, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(rx + 270, y + 33, num(L, sc, 1), size=12, bold=True, anchor="start", color=col)
        s.text(rx + 10, y + 46, r, size=10, color="muted", anchor="start")
    s.box(rx, 214, 380, 50, w["oc_avg"], tone="blue", size=10.5, pad=14)
    return s.render()


def ex_incentives(L):
    """Case: a units-only bonus and its effects, against a set of key results that guard each other."""
    w = W[L]
    s = Svg(640, 318, w["in_desc"])
    s.text(160, 16, w["in_l"], size=11.5, bold=True, color="red")
    s.box(20, 26, 280, 46, w["in_target"], tone="solid_red", size=10.5)
    for i, t in enumerate(w["in_eff"]):
        y = 92 + i * 66
        s.box(20, y, 280, 56, t, tone="red", size=10.5)
    s.line(10, 49, 10, 92 + 2 * 66 + 28, color="red", sw=1.3)
    for i in range(3):
        s.arrow(10, 92 + i * 66 + 28, 19, 92 + i * 66 + 28, color="red", sw=1.3)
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
    # case: classes
    sk_h=["Group", "P L U", "Class"],
    sk_g=[("A", "Owners (Adrià and Soler)", (1, 1, 1), "Definitive", "they decide what El Bulli is and when it opens"),
          ("B", "Creative team", (1, 1, 0), "Dominant", "the advantage lives in them, and they could leave"),
          ("C", "Critics and guides", (1, 1, 0), "Dominant", "their rankings fill or empty the reservations book"),
          ("D", "Corporate clients", (1, 1, 0), "Dominant", "they pay for the books and consulting that fund it all"),
          ("E", "Trainee cooks", (0, 1, 1), "Dependent", "they need the place and the learning now"),
          ("F", "Diners", (0, 1, 0), "Discretionary", "2 million requests, 8,000 seats: each is replaceable"),
          ("G", "Imitators worldwide", (1, 0, 0), "Dormant", "they can copy the dishes but have no claim")],
    sk_empty="Classes 3 and 5 are empty: not every class has a member.",
    sk_desc="Description: the three attribute circles with El Bulli's groups placed by letter: the owners definitive; the creative team, critics and "
            "corporate clients dominant; trainee cooks dependent; diners discretionary; imitators dormant; and the list of groups with the reason for each.",
    # case: grid
    sg_axis_i="Interest in El Bulli (1–5)", sg_axis_p="Power over El Bulli (1–5)",
    sg_h=["Group", "P", "I", "Action"],
    sg_names={"A": "Owners", "B": "Creative team", "C": "Critics and guides", "D": "Corporate clients", "E": "Trainee cooks", "F": "Diners",
              "G": "Imitators"},
    sg_act={"A": "manage closely", "B": "manage closely", "C": "keep satisfied", "D": "keep satisfied", "E": "keep informed", "F": "keep informed",
            "G": "monitor"},
    sg_conf="The calendar conflict: diners (F) wanted more dates; the owners (A) chose six months of creation. Power settled it.",
    sg_desc="Description: power-interest grid with El Bulli's seven groups placed by scores from 1 to 5, the action for each quadrant, and a note on the "
            "conflict over the calendar, settled in favour of the owners.",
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
    sk_h=["Grupo", "P L U", "Clase"],
    sk_g=[("A", "Propietarios (Adrià y Soler)", (1, 1, 1), "Definitivo", "deciden qué es El Bulli y cuándo abre"),
          ("B", "Equipo creativo", (1, 1, 0), "Dominante", "la ventaja vive en ellos, y podrían irse"),
          ("C", "Críticos y guías", (1, 1, 0), "Dominante", "sus rankings llenan o vacían el libro de reservas"),
          ("D", "Empresas clientes", (1, 1, 0), "Dominante", "pagan los libros y la consultoría que lo financian"),
          ("E", "Cocineros en prácticas", (0, 1, 1), "Dependiente", "necesitan la plaza y el aprendizaje ya"),
          ("F", "Comensales", (0, 1, 0), "Discrecional", "2 millones de peticiones, 8.000 plazas: sustituibles"),
          ("G", "Imitadores en todo el mundo", (1, 0, 0), "Durmiente", "pueden copiar los platos, pero no reclamar nada")],
    sk_empty="Las clases 3 y 5 están vacías: no toda clase tiene miembros.",
    sk_desc="Descripción: los tres círculos de atributos con los grupos de El Bulli situados por letra: los propietarios, definitivos; el equipo creativo, "
            "los críticos y las empresas clientes, dominantes; los cocineros en prácticas, dependientes; los comensales, discrecionales; los imitadores, "
            "durmientes; y la lista de grupos con el motivo de cada uno.",
    sg_axis_i="Interés en El Bulli (1–5)", sg_axis_p="Poder sobre El Bulli (1–5)",
    sg_h=["Grupo", "P", "I", "Acción"],
    sg_names={"A": "Propietarios", "B": "Equipo creativo", "C": "Críticos y guías", "D": "Empresas clientes", "E": "En prácticas",
              "F": "Comensales", "G": "Imitadores"},
    sg_act={"A": "gestionar de cerca", "B": "gestionar de cerca", "C": "mantener satisfecho", "D": "mantener satisfecho", "E": "mantener informado",
            "F": "mantener informado", "G": "vigilar"},
    sg_conf="El conflicto del calendario: los comensales (F) querían más fechas; los propietarios (A) eligieron seis meses de creación. Lo resolvió el poder.",
    sg_desc="Descripción: matriz poder-interés con los siete grupos de El Bulli situados según puntuaciones de 1 a 5, la acción de cada cuadrante y una "
            "nota sobre el conflicto del calendario, resuelto a favor de los propietarios.",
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
             (5, 120, 182, "orange"), (6, 190, 182, "orange"), (7, 155, 146, "solid_green")]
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
    """Case: El Bulli's groups placed in the three circles and listed with the reason for each class."""
    w = W[L]
    s = Svg(640, 330, w["sk_desc"])
    P, Lg, U, r = (92, 118), (176, 118), (134, 190), 66
    _venn(s, *P, r, "blue")
    _venn(s, *Lg, r, "green")
    _venn(s, *U, r, "orange")
    s.text(48, 38, w["st_P"], size=11, bold=True, color="blue")
    s.text(222, 38, w["st_L"], size=11, bold=True, color="green")
    s.text(134, 278, w["st_U"], size=11, bold=True, color="orange")
    spots = [("G", 58, 108, "grey"), ("F", 210, 108, "grey"), ("—", 134, 232, "white"), ("B C D", 134, 88, "orange"),
             ("—", 104, 168, "white"), ("E", 164, 168, "orange"), ("A", 134, 140, "solid_green")]
    for t, x, y, tone in spots:
        s.pill(x, y - 9, t, tone=tone, size=10, anchor="middle", h=18)
    s.text(20, 318, w["sk_empty"], size=10, color="muted", anchor="start", italic=True)
    rx = 290
    s.text(rx + 8, 18, w["sk_h"][0], size=10, bold=True, color="muted", anchor="start")
    s.text(rx + 214, 18, w["sk_h"][1], size=10, bold=True, color="muted")
    s.text(rx + 256, 18, w["sk_h"][2], size=10, bold=True, color="muted", anchor="start")
    cls_tone = {7: "green", 2: "orange", 1: "muted"}
    for i, (k, name, attrs, cls, why) in enumerate(w["sk_g"]):
        y = 26 + i * 40
        s.rect(rx, y, 330, 36, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.circle(rx + 13, y + 18, 9, tone="solid_green" if k == "A" else "solid_dark", text=k, size=10, bold=True)
        s.text(rx + 28, y + 15, name, size=10.5, bold=True, anchor="start")
        s.text(rx + 28, y + 30, why, size=9.5, color="muted", anchor="start")
        _chips(s, rx + 197, y + 13, (_PLU[L], attrs), r=7, gap=17, size=8.5)
        n = sum(attrs)
        s.text(rx + 256, y + 17, cls, size=10, bold=True, anchor="start", color={3: "green", 2: "orange", 1: "muted"}[n])
    return s.render()


def ex_stk_grid(L):
    """Case: El Bulli's groups on the power-interest grid, with the action for each and the calendar conflict."""
    w = W[L]
    s = Svg(640, 300, w["sg_desc"])
    x0, y0, gw, gh = 62, 14, 280, 236
    hw_, hh = gw / 2, gh / 2
    quads = [(0, 0, w["pi_q"][0], "blue"), (1, 0, w["pi_q"][1], "green"), (0, 1, w["pi_q"][2], "grey"), (1, 1, w["pi_q"][3], "orange")]
    for cx, cy, t, tone in quads:
        f, st, _ = TONES[tone]
        s.rect(x0 + cx * hw_, y0 + cy * hh, hw_ - 2, hh - 2, fill=f, stroke=st, rx=6)
        if (cx, cy) == (1, 1):  # bottom-right corner, clear of the F -> A arrow
            s.text(x0 + gw - 10, y0 + gh - 10, t, size=10.5, bold=True, anchor="end", color=st)
        else:
            s.text(x0 + cx * hw_ + 8, y0 + cy * hh + 16, t, size=10.5, bold=True, anchor="start", color=st if tone != "grey" else "muted")
    s.arrow(x0, y0 + gh + 14, x0 + gw, y0 + gh + 14, color="muted", sw=1.2)
    s.text(x0 + gw / 2, y0 + gh + 30, w["sg_axis_i"], size=11, bold=True)
    s.arrow(x0 - 16, y0 + gh, x0 - 16, y0, color="muted", sw=1.2)
    s.vtext(x0 - 26, y0 + gh / 2, w["sg_axis_p"], size=11)
    pts = [("A", 4.8, 4.7), ("B", 4.1, 4.2), ("C", 4, 2.2), ("D", 4.4, 1.2), ("E", 1.6, 4.4), ("F", 1.4, 3.4), ("G", 2.2, 1.4)]

    def pos(pw, it):
        return x0 + (it - 0.5) / 5 * gw, y0 + gh - (pw - 0.5) / 5 * gh
    for k, pw, it in pts:
        x, y = pos(pw, it)
        s.circle(x, y, 10, tone="solid_green" if k == "A" else "solid_dark", text=k, size=10.5, bold=True)
    fx, fy = pos(1.4, 3.4)
    ax, ay = pos(4.8, 4.7)
    s.arrow(fx + 6, fy - 10, ax - 6, ay + 12, color="red", sw=1.3, dash=True)
    rx = 372
    hx = [rx, rx + 128, rx + 146, rx + 158]
    for x, t, a in zip(hx, w["sg_h"], ("start", "middle", "middle", "start")):
        s.text(x, 20, t, size=10.5, bold=True, color="muted", anchor=a)
    for i, (k, pw, it) in enumerate(pts):
        y = 28 + i * 29
        s.rect(rx - 4, y, 264, 25, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        s.circle(rx + 8, y + 12.5, 8, tone="solid_green" if k == "A" else "solid_dark", text=k, size=9.5, bold=True)
        s.text(rx + 21, y + 16.5, w["sg_names"][k], size=10, anchor="start")
        s.text(rx + 128, y + 16.5, "%d" % round(pw), size=10.5, bold=True)
        s.text(rx + 146, y + 16.5, "%d" % round(it), size=10.5, bold=True)
        s.text(rx + 158, y + 16.5, w["sg_act"][k], size=9, anchor="start", color="muted")
    s.box(rx - 4, 238, 264, 56, w["sg_conf"], tone="red", size=10)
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
    vs_vc="value created", vs_own="suppliers' own cost",
    ep_t="Value for shareholders", ep_p="profit after tax", ep_c="capital charge", ep_gap="economic\nprofit < 0",
    ep_f="Economic profit = profit after tax − cost of capital × capital",
    fit_t="Firm–industry fit", fit_i="The industry", fit_f="The firm",
    fit_il=["Customers", "Competitors", "Suppliers"], fit_fl=["Goals and values", "Resources, capabilities", "Structure and systems"],
    vf_desc="Description: left, the value stick from willingness to pay down to the suppliers' floor, cut by price and cost into what the customer, the "
            "firm and the supplier keep, with the forces that move each line; top right, profit after tax against the capital charge; bottom right, the "
            "industry's customers, competitors and suppliers matched with the firm's goals, resources and structure.",
    # case: stick
    vk_t="One diner at El Bulli (illustrative €)",
    vk_lab=["Willingness to pay", "Cost", "Price", "Suppliers' floor"],
    vk_dk="diners keep", vk_sp="suppliers get", vk_loss="El Bulli loses €50:\nprice below cost",
    vk_r=[("Value created", "1,000 − 200 = **€800** a diner"), ("Diners keep", "1,000 − 250 = **€750**"),
          ("Suppliers get", "300 − 200 = **€100**"), ("El Bulli keeps", "250 − 300 = **−€50**"),
          ("So", "it created value and **captured none**")],
    vk_foot="Willingness to pay inferred from about 2 million requests for 8,000 seats; all € illustrative.",
    vk_desc="Description: value stick for one diner at El Bulli, illustrative: willingness to pay 1,000 euros, cost 300, price 250, suppliers' floor 200. "
            "Diners keep 750, suppliers 100, and El Bulli loses 50 because the price is below the cost.",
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
    # case: fit
    vt_i="The industry: haute cuisine", vt_f="The firm: El Bulli",
    vt_ind=[("Customers", "gastronomes who travel for a unique meal: about 2 million requests for 8,000 seats"),
            ("Competitors", "a handful of avant-garde restaurants chasing the same guides and critics"),
            ("Suppliers", "top local produce and fish; no supplier can hold it to ransom")],
    vt_firm=[("Goals and values", "creativity first; a new menu every season"),
             ("Resources and capabilities", "the creative team, the Barcelona workshop, the chef's reputation"),
             ("Structure and systems", "open about six months a year; the rest spent creating")],
    vt_ok=["demand far above capacity", "innovation sets the pace", "quality secured"],
    vt_bad="✗ the economics: each diner cost more than the menu brought in",
    vt_box="Misfit: the restaurant lived off books, talks and consulting. 2011: it closes as a restaurant and becomes a foundation, a firm "
           "built around the creativity rather than the dining room.",
    vt_desc="Description: firm-industry fit for El Bulli: the industry's customers, competitors and suppliers on the left, the firm's goals, resources and "
            "structure on the right, joined by fit arrows; the economics did not fit and led to the 2011 change.",
)
W["es"].update(
    vs_t="El value stick",
    vs_lab=["Disposición a pagar", "Precio", "Coste", "Mínimo del proveedor"],
    vs_sl=["el cliente\nse queda", "la empresa\nse queda", "el proveedor\nrecibe"],
    vs_mv=["↑ diferenciación", "↓ poder del cliente", "↑ poder del proveedor", "↓ liderazgo en costes"],
    vs_vc="valor creado", vs_own="coste propio del proveedor",
    ep_t="Valor para el accionista", ep_p="beneficio después\nde impuestos", ep_c="cargo por capital", ep_gap="beneficio\neconómico < 0",
    ep_f="Beneficio económico = beneficio después de impuestos − coste del capital × capital",
    fit_t="Encaje empresa–sector", fit_i="El sector", fit_f="La empresa",
    fit_il=["Clientes", "Competidores", "Proveedores"], fit_fl=["Objetivos y valores", "Recursos, capacidades", "Estructura y sistemas"],
    vf_desc="Descripción: a la izquierda, el value stick desde la disposición a pagar hasta el mínimo del proveedor, cortado por el precio y el coste en lo que "
            "se quedan el cliente, la empresa y el proveedor, con las fuerzas que mueven cada línea; arriba a la derecha, el beneficio después de impuestos "
            "frente al cargo por capital; abajo a la derecha, los clientes, competidores y proveedores del sector frente a los objetivos, recursos y estructura de la empresa.",
    vk_t="Un comensal en El Bulli (€, ilustrativo)",
    vk_lab=["Disposición a pagar", "Coste", "Precio", "Mínimo del proveedor"],
    vk_dk="los comensales\nse quedan", vk_sp="los proveedores\nreciben", vk_loss="El Bulli pierde 50 €:\nprecio por debajo del coste",
    vk_r=[("Valor creado", "1.000 − 200 = **800 €** por comensal"), ("Los comensales se quedan", "1.000 − 250 = **750 €**"),
          ("Los proveedores reciben", "300 − 200 = **100 €**"), ("El Bulli se queda", "250 − 300 = **−50 €**"),
          ("Por tanto", "creaba valor y **no capturaba nada**")],
    vk_foot="DAP deducida de unos 2 millones de peticiones para 8.000 plazas; todos los € son ilustrativos.",
    vk_desc="Descripción: value stick de un comensal en El Bulli, ilustrativo: disposición a pagar 1.000 euros, coste 300, precio 250, mínimo del proveedor 200. "
            "Los comensales se quedan 750, los proveedores 100 y El Bulli pierde 50 porque el precio está por debajo del coste.",
    ve_t="Una temporada en El Bulli (M€, ilustrativo, antes de impuestos)",
    ve_g=["A 250 € por comensal", "A 350 € por comensal"], ve_rev="ingresos", ve_cost="costes + cargo por capital",
    ve_leg=[("blue", "ingresos"), ("orange", "costes operativos"), ("red", "cargo por capital")],
    ve_r=[("Ingresos", "8.000 × 250 € = **2,0 M€**"), ("Costes operativos", "8.000 × 300 € = 2,4 M€: pérdida **−0,4 M€**"),
          ("Cargo por capital", "8% × 5 M€ de capital = **0,4 M€**"), ("Beneficio económico", "2,0 − 2,4 − 0,4 = **−0,8 M€** por temporada"),
          ("Precio que remunera el capital", "(2,4 + 0,4) / 8.000 = **350 €**")],
    ve_foot="¿Podría ser un negocio? Sí, a 350 €, muy por debajo de los 1.000 € que pagarían. ¿Debería serlo? Es la pregunta del encaje.",
    ve_desc="Descripción: una temporada ilustrativa: ingresos de 2,0 millones de euros frente a costes operativos de 2,4 millones y un cargo por capital de 0,4 "
            "millones, un beneficio económico de menos 0,8 millones; a 350 euros por comensal, unos ingresos de 2,8 millones cubrirían costes y capital.",
    vt_i="El sector: la alta cocina", vt_f="La empresa: El Bulli",
    vt_ind=[("Clientes", "gastrónomos que viajan por una comida única: unos 2 millones de peticiones para 8.000 plazas"),
            ("Competidores", "un puñado de restaurantes de vanguardia que persiguen las mismas guías y críticos"),
            ("Proveedores", "el mejor producto y pescado locales; ningún proveedor puede chantajearlo")],
    vt_firm=[("Objetivos y valores", "la creatividad primero; un menú nuevo cada temporada"),
             ("Recursos y capacidades", "el equipo creativo, el taller de Barcelona, la reputación del chef"),
             ("Estructura y sistemas", "abierto unos seis meses al año; el resto, a crear")],
    vt_ok=["demanda muy superior a la oferta", "la innovación marca el ritmo", "calidad asegurada"],
    vt_bad="✗ las cuentas: cada comensal costaba más de lo que pagaba el menú",
    vt_box="Desajuste: el restaurante vivía de libros, conferencias y consultoría. 2011: cierra como restaurante y se convierte en fundación, una "
           "empresa construida en torno a la creatividad y no al comedor.",
    vt_desc="Descripción: encaje empresa-sector de El Bulli: los clientes, competidores y proveedores del sector a la izquierda, los objetivos, recursos y "
            "estructura de la empresa a la derecha, unidos por flechas de encaje; las cuentas no encajaban y llevaron al cambio de 2011.",
)


def fig_val_frame(L):
    """The framework: value stick (no numbers), economic profit and firm-industry fit; no company."""
    w = W[L]
    s = Svg(640, 334, w["vf_desc"])
    s.text(170, 16, w["vs_t"], size=11.5, bold=True)
    bx, bw = 112, 74
    lv = [40, 112, 188, 252]
    tones = ["blue", "green", "orange"]
    for (top, bot), c in zip(zip(lv, lv[1:]), tones):
        s.rect(bx, top, bw, bot - top, fill=c + "_s", stroke=c, rx=0)
    s.rect(bx, 252, bw, 40, fill="grey", stroke="line", rx=0)
    for y, lab in zip(lv, w["vs_lab"]):
        s.line(bx - 6, y, bx + bw, y, color="fg", sw=1.2)
        s.text(bx - 9, y + 4, lab, size=9.5, anchor="end")
    for (top, bot), c, t in zip(zip(lv, lv[1:]), tones, w["vs_sl"]):
        s.text(bx + bw / 2, (top + bot) / 2, t, size=9.5, color=c, bold=True, valign="middle")
    for y, t, c in zip((40, 112, 188, 202), w["vs_mv"], ("purple", "red", "red", "blue")):
        s.text(bx + bw + 7, y + 4, t, size=9.5, anchor="start", color=c, bold=True)
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d" % (312, 40, 318, 40, 318, 252, 312, 252), color="fg", sw=1.3)
    s.vtext(328, 146, w["vs_vc"], size=10.5, color="fg")
    rx = 352
    s.line(rx - 10, 20, rx - 10, 320, color="light")
    s.text(486, 16, w["ep_t"], size=11.5, bold=True)
    base = 104
    s.rect(rx + 20, base - 56, 60, 56, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.rect(rx + 130, base - 72, 60, 72, fill=C["red"], stroke=C["red"], rx=3, opacity=0.85)
    s.line(rx + 4, base, rx + 200, base, color="muted")
    for j, t in enumerate(w["ep_p"].split("\n")):
        s.text(rx + 50, base + 13 + 11 * j, t, size=9.5, color="muted")
    s.text(rx + 160, base + 13, w["ep_c"], size=9.5, color="muted")
    s.line(rx + 80, base - 56, rx + 204, base - 56, color="fg", dash="3 3")
    s.arrow(rx + 200, base - 73, rx + 200, base - 57, color="red", sw=1.3, head="both")
    for j, t in enumerate(w["ep_gap"].split("\n")):
        s.text(rx + 207, base - 68 + 11 * j, t, size=9.5, bold=True, color="red", anchor="start")
    s.box(rx, 136, 268, 36, w["ep_f"], tone="blue", size=9.5, pad=12)
    s.line(rx - 4, 181, 620, 181, color="light")
    s.text(486, 194, w["fit_t"], size=11.5, bold=True)
    s.text(rx + 50, 210, w["fit_i"], size=10, bold=True, color="muted")
    s.text(rx + 209, 210, w["fit_f"], size=10, bold=True, color="blue")
    for i in range(3):
        y = 218 + i * 38
        s.box(rx, y, 100, 30, w["fit_il"][i], tone="grey", size=10)
        s.box(rx + 150, y, 118, 30, w["fit_fl"][i], tone="blue", size=10)
        s.arrow(rx + 102, y + 15, rx + 148, y + 15, color="green", sw=1.4, head="both")
    return s.render()


def ex_val_stick(L):
    """Case: one diner at El Bulli on the value stick; price below cost, diners keep the value."""
    w = W[L]
    s = Svg(640, 334, w["vk_desc"])
    s.text(200, 16, w["vk_t"], size=11, bold=True)
    y = lambda v: 300 - (v - 200) * 0.30
    bx, bw = 162, 78
    s.rect(bx, y(1000), bw, y(250) - y(1000), fill=C["blue_s"], stroke=C["blue"], rx=0)
    s.rect(bx, y(300), bw, y(200) - y(300), fill=C["orange_s"], stroke=C["orange"], rx=0)
    s.rect(bx, y(300), bw, y(250) - y(300), fill=C["red"], stroke=C["red"], rx=0, opacity=0.85)
    s.rect(bx, y(200), bw, 18, fill="grey", stroke="line", rx=0)
    for v, lab, dy in zip((1000, 300, 250, 200), w["vk_lab"], (4, -3, 4, 13)):
        s.line(bx - 6, y(v), bx + bw, y(v), color="fg", sw=1.2)
        s.text(bx - 9, y(v) + dy, "%s  %s" % (lab, eur(L, v)), size=10, anchor="end")
    s.text(bx + bw / 2, (y(1000) + y(300)) / 2 - 10, w["vk_dk"], size=9.5, color="blue", bold=True, valign="middle")
    s.text(bx + bw / 2, (y(1000) + y(300)) / 2 + 20, eur(L, 750), size=12, color="blue", bold=True, valign="middle")
    s.text(bx + bw + 8, y(200) + 4, w["vk_sp"].replace("\n", " ") + " " + eur(L, 100), size=9, color="orange", bold=True, anchor="start")
    s.arrow(bx + bw + 30, y(275) - 24, bx + bw + 2, y(275), color="red", sw=1.2)
    s.text(bx + bw + 8, y(275) - 44, w["vk_loss"], size=9, color="red", bold=True, anchor="start")
    rows(s, 396, 28, 230, w["vk_r"], rh=46, tone="blue", size=10)
    s.text(20, 330, w["vk_foot"], size=9.5, color="muted", anchor="start", italic=True)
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
    """Case: El Bulli's firm-industry fit before 2011, and the misfit that led to the change."""
    w = W[L]
    s = Svg(640, 322, w["vt_desc"])
    s.box(20, 10, 194, 30, w["vt_i"], tone="solid_dark", size=11, bold=True)
    s.box(426, 10, 194, 30, w["vt_f"], tone="solid_blue", size=11, bold=True)
    for i in range(3):
        y = 50 + i * 70
        s.box(20, y, 194, 62, w["vt_ind"][i][1], title=w["vt_ind"][i][0], tone="grey", size=10, title_size=11)
        s.box(426, y, 194, 62, w["vt_firm"][i][1], title=w["vt_firm"][i][0], tone="blue", size=10, title_size=11)
        s.arrow(218, y + 38, 422, y + 38, color="green", sw=1.5, head="both")
        s.text(320, y + 29, "✓ " + w["vt_ok"][i], size=10, color="green", bold=True)
    s.text(320, 264, w["vt_bad"], size=10.5, color="red", bold=True)
    s.box(20, 271, 600, 44, w["vt_box"], tone="red", size=10.5, pad=18)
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
    lf_lc="product early → process late in the life cycle (6.6.1)",
    lf_desc="Description: left, the build-measure-learn loop through ideas, build, product, measure, data and learn; top right, the decision: a result "
            "that beats the threshold set beforehand means persevere, otherwise pivot; bottom right, innovation by what changes and by how much.",
    # case: loop
    dl_nodes=[("Hypothesis", "people want their files synced on every computer"), ("MVP", "a short video of the product working"),
              ("Shown", "to a site of tech early adopters"), ("Metric", "sign-ups to the beta waiting list"),
              ("Result", "5,000 → 75,000 overnight"), ("Decision", "persevere: build the sync engine")],
    dl_bt="Beta waiting list", dl_before="before", dl_after="after the video", dl_thr="threshold (illustrative): double the list",
    dl_ok="Persevere: the value hypothesis holds before the hard part is built",
    dl_desc="Description: Dropbox's first turn of the loop: the hypothesis, a short video as the MVP, sign-ups to the beta waiting list as the metric, "
            "a jump from 5,000 to 75,000, and the decision to persevere; right, the two list sizes against an illustrative threshold.",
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
    lf_lc="producto al principio → proceso al final del ciclo de vida (6.6.1)",
    lf_desc="Descripción: a la izquierda, el ciclo crear-medir-aprender por ideas, crear, producto, medir, datos y aprender; arriba a la derecha, la decisión: "
            "un resultado que supera el umbral fijado antes significa perseverar y, si no, pivotar; abajo a la derecha, la innovación según qué cambia y cuánto.",
    dl_nodes=[("Hipótesis", "la gente quiere sus archivos sincronizados en cada ordenador"), ("MVP", "un vídeo corto del producto funcionando"),
              ("Mostrado", "en una web de entusiastas de la tecnología"), ("Métrica", "altas en la lista de espera de la beta"),
              ("Resultado", "5.000 → 75.000 en una noche"), ("Decisión", "perseverar: construir el motor de sincronización")],
    dl_bt="Lista de espera de la beta", dl_before="antes", dl_after="tras el vídeo", dl_thr="umbral (ilustrativo): duplicar la lista",
    dl_ok="Perseverar: la hipótesis de valor se cumple antes de construir la parte difícil",
    dl_desc="Descripción: la primera vuelta del ciclo en Dropbox: la hipótesis, un vídeo corto como MVP, las altas en la lista de espera de la beta como "
            "métrica, un salto de 5.000 a 75.000 y la decisión de perseverar; a la derecha, los dos tamaños de la lista frente a un umbral ilustrativo.",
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
    s.box(dcx - 75, 6, 150, 26, w["lf_res"], tone="white", size=10, bold=True)
    s.arrow(dcx, 33, dcx, 43, color="fg", sw=1.3)
    dcy = 76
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


def ex_lean_loop(L):
    """Case: Dropbox's first turn of the loop, the video MVP, and the waiting list against a threshold."""
    w = W[L]
    s = Svg(640, 324, w["dl_desc"])
    _loop(s, w["dl_nodes"], T_=36, B_=284, M1=118, M2=202, bh=56, size=9, pad=10)
    rx = 356
    s.text(488, 18, w["dl_bt"], size=11, bold=True)
    base, k = 226, 0.0024
    for j, (lab, v, c) in enumerate([(w["dl_before"], 5000, "light"), (w["dl_after"], 75000, "green")]):
        x = rx + 14 + j * 66
        fill = C[c]
        s.rect(x, base - v * k, 50, v * k, fill=fill, stroke=C["line"] if c == "light" else fill, rx=2, opacity=0.85 if c == "green" else None)
        if j:
            s.text(x + 25, base - v * k - 6, grp(L, v), size=11, bold=True, color="green")
        else:
            s.text(x - 4, base - 2, grp(L, v), size=10.5, bold=True, anchor="end")
        s.text(x + 25, base + 15, lab, size=10, color="muted")
    yt = base - 10000 * k
    s.line(rx - 6, yt, rx + 136, yt, color="red", dash="4 3", sw=1.3)
    thr = w["dl_thr"].split(": ")
    s.text(rx + 142, yt - 9, thr[0] + ":", size=9.5, color="red", anchor="start")
    s.text(rx + 142, yt + 3, thr[1], size=9.5, color="red", anchor="start")
    s.line(rx - 6, base, rx + 136, base, color="muted")
    s.box(rx, 254, 264, 56, w["dl_ok"], tone="green", size=10.5, pad=12)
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
    s.arrow(170, 172, 170, 184, color="orange", sw=1.4)
    s.box(20, 186, 300, 66, w["dc_piv"], tone="orange", size=10.5, bold=True, pad=14)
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
    # case: Airbnb canvas
    ab_b={"kp": ("Key partners", "**Hosts**, who bring the homes; payment firms; insurers for host protection"),
          "ka": ("Key activities", "Running the platform; trust and safety: two-way reviews, ID checks, payment released after check-in"),
          "kr": ("Key resources", "The platform and its data; the brand; millions of listings and reviews"),
          "vp": ("Value proposition", "Guests: a home or room with a local, often more space for the money. Hosts: income from space they already "
                 "have, with payment and protection handled"),
          "cr": ("Relationships", "Self-service; two-way reviews; support for hosts"),
          "ch": ("Channels", "Website and app; search and word of mouth"),
          "cs": ("Customer segments", "Guests: leisure travellers, families, groups. **Hosts**: people with a spare room or home, property managers"),
          "cost": ("Cost structure", "Technology and staff, marketing, customer support, insurance, payment fees: no property"),
          "rev": ("Revenue streams", "A service fee on each booking: for years about 3% from the host and around 14% from the guest")},
    ab_link="hosts appear twice: a key partner that supplies the rooms and a segment that pays a fee",
    ab_desc="Description: Airbnb's Business Model Canvas from public information: hosts as key partners and as a customer segment, the platform as key "
            "resource, a value proposition for guests and for hosts, and revenue from a service fee on each booking; no property among its costs.",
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
    # case: lean canvas
    ln_b={"kp": ("Problem", "1 hotels full or dear during big events; 2 travellers want a cheap, local stay; 3 residents with space need cash. "
                 "Today: hotels, couch-surfing, classified ads"),
          "ka": ("Solution", "A website to list a spare bed or room and book it online"),
          "kr": ("Key metrics", "Listings; nights booked; hosts who list again"),
          "vp": ("Unique value proposition", "Stay with a local for less than a hotel, even when the city is full"),
          "cr": ("Unfair advantage", "None yet: the honest answer. The network of hosts and reviews would become it"),
          "ch": ("Channels", "Pages of big events and conferences; the press; word of mouth"),
          "cs": ("Customer segments", "Visitors to sold-out events (early adopters); locals with a spare room"),
          "cost": ("Cost structure", "Three founders, the website, trips to meet hosts: very low"),
          "rev": ("Revenue streams", "A fee on each booking")},
    ln_leg="orange: the four blocks that replace canvas blocks. Drafted from Airbnb's public story, not its own canvas",
    ln_desc="Description: a Lean Canvas for AirBed and Breakfast in 2008, drafted from the public story: problem, solution, key metrics and an unfair "
            "advantage that does not exist yet, plus segments, value proposition, channels, costs and revenue.",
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
    ab_b={"kp": ("Socios clave", "**Anfitriones**, que aportan las viviendas; empresas de pagos; aseguradoras de la protección al anfitrión"),
          "ka": ("Actividades clave", "Gestionar la plataforma; confianza y seguridad: reseñas, verificación, cobro liberado tras la llegada"),
          "kr": ("Recursos clave", "La plataforma y sus datos; la marca; millones de anuncios y reseñas"),
          "vp": ("Propuesta de valor", "Huéspedes: una casa o habitación con un vecino del lugar, a menudo más espacio por el dinero. Anfitriones: "
                 "ingresos por un espacio que ya tienen, con el cobro y la protección resueltos"),
          "cr": ("Relación", "Autoservicio; reseñas en los dos sentidos; soporte al anfitrión"),
          "ch": ("Canales", "Web y app; buscadores y boca a boca"),
          "cs": ("Segmentos de clientes", "Huéspedes: viajeros de ocio, familias, grupos. **Anfitriones**: particulares con una habitación o casa libre, gestores de viviendas"),
          "cost": ("Estructura de costes", "Tecnología y plantilla, marketing, atención al cliente, seguros, comisiones de pago: ningún inmueble"),
          "rev": ("Fuentes de ingresos", "Una tarifa de servicio por reserva: durante años, en torno al 3% al anfitrión y al 14% al huésped")},
    ab_link="los anfitriones aparecen dos veces: socio clave que aporta las habitaciones y segmento que paga una tarifa",
    ab_desc="Descripción: el lienzo de modelo de negocio de Airbnb a partir de información pública: los anfitriones como socio clave y como segmento, la "
            "plataforma como recurso clave, una propuesta de valor para huéspedes y para anfitriones e ingresos por una tarifa en cada reserva; ningún inmueble entre sus costes.",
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
    ln_b={"kp": ("Problema", "1 hoteles llenos o caros en los grandes eventos; 2 viajeros que quieren dormir barato y como un local; 3 vecinos con "
                 "espacio libre que necesitan dinero. Hoy: hoteles, couchsurfing, anuncios clasificados"),
          "ka": ("Solución", "Una web para anunciar una cama o habitación libre y reservarla en línea"),
          "kr": ("Métricas clave", "Anuncios; noches reservadas; anfitriones que repiten"),
          "vp": ("Propuesta única de valor", "Dormir en casa de un vecino del lugar por menos que un hotel, incluso con la ciudad llena"),
          "cr": ("Ventaja injusta", "Ninguna todavía: la respuesta honesta. La red de anfitriones y reseñas llegaría a serlo"),
          "ch": ("Canales", "Páginas de grandes eventos y congresos; la prensa; el boca a boca"),
          "cs": ("Segmentos de clientes", "Visitantes de eventos con los hoteles llenos (primeros usuarios); vecinos con una habitación libre"),
          "cost": ("Estructura de costes", "Tres fundadores, la web, viajes para conocer anfitriones: muy baja"),
          "rev": ("Fuentes de ingresos", "Una tarifa por cada reserva")},
    ln_leg="naranja: los cuatro bloques que sustituyen a los del lienzo. Redactado a partir de la historia pública de Airbnb",
    ln_desc="Descripción: un Lean Canvas de AirBed and Breakfast en 2008, redactado a partir de la historia pública: problema, solución, métricas clave y una "
            "ventaja injusta que aún no existe, más segmentos, propuesta de valor, canales, costes e ingresos.",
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


def ex_bmc_airbnb(L):
    """Case: Airbnb on the canvas; hosts are a key partner and a customer segment at once."""
    w = W[L]
    s = Svg(640, 340, w["ab_desc"])
    s.text(20, 16, w["bm_l"], size=10.5, color="muted", bold=True, anchor="start")
    s.text(620, 16, w["bm_r"], size=10.5, color="muted", bold=True, anchor="end")
    lay = _canvas(s, 20, 26, 600, 286, w["ab_b"], size=9, pad=13, tones={"vp": "blue", "cost": "grey", "rev": "green"})
    kx, ky, kw, kh = lay["kp"]
    cx, cy, cw, ch = lay["cs"]
    yb = 26 + 286 + 8
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d" % (kx - 9, ky + 26, kx - 9, yb, cx + cw + 9, yb, cx + cw + 9, cy + 26), color="green", sw=1.5, dash="5 3")
    s.arrow(kx - 9, ky + 26, kx - 1, ky + 26, color="green", sw=1.5)
    s.arrow(cx + cw + 9, cy + 26, cx + cw + 1, cy + 26, color="green", sw=1.5)
    s.text(320, yb + 15, w["ab_link"], size=10, color="green", bold=True)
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
    """Case: AirBed & Breakfast in 2008 on the Lean Canvas, drafted from the public story."""
    w = W[L]
    s = Svg(640, 322, w["ln_desc"])
    _canvas(s, 20, 8, 600, 290, w["ln_b"], size=9.5,
            tones={"kp": "orange", "ka": "orange", "kr": "orange", "cr": "orange", "vp": "blue", "cost": "grey", "rev": "green"})
    s.text(20, 316, w["ln_leg"], size=9.5, color="orange", anchor="start", italic=True)
    return s.render()
