"""Unit 3, the environment: the framework figures (no company names) and the case figures, in English (L="en") or Spanish (L="es").
Case: McDonald's in the US in 2015 (the course case) for the environment, PESTEL, five forces, strategic groups and sizing; the Castellón
ceramic tile cluster for Porter's Diamond. Case numbers come from the case; scores and rounded shares are an analyst's judgement."""
import math

from svg import Svg, C, text_width, wrap
from bilingual.common import rows


def _ellipse(s, cx, cy, rx, ry, fill, stroke, sw=1.5, dash=None):
    s.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        cx, cy, rx, ry, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))


def _fit(t, size, w, bold=False):
    """Raise if a one-line label would be wider than w px."""
    if text_width(t, size, bold) > w:
        raise ValueError("label too wide (%d > %d): %s" % (text_width(t, size, bold), w, t))
    return t


PM_DIM = [[0], [1, 2], [3, 4], [5], [6], [7]]   # the case's eight facts (pm_rows) by PESTEL dimension, as ex_pestel_sum adds them


def _sc(v):
    return ("%+d" % v).replace("-", "−") if v else "0"


W = {
    "en": dict(
        # ---------------------------------------------------------------- 3.1 environments
        ef_desc="Description: left, the firm and its rivals inside the specific environment (entrants, suppliers, customers, substitutes), inside the "
                "general environment (political, economic, socio-cultural, technological, ecological, legal); right, scanning, monitoring and competitive "
                "intelligence feed forecasts and scenarios.",
        ef_g="General environment → PESTEL", ef_g2="(also demographic and global factors)",
        ef_dims=["Political", "Economic", "Socio-cultural", "Technological", "Ecological", "Legal"],
        ef_s1="Specific environment", ef_s2="→ five forces", ef_firm="Firm and rivals",
        ef_ent="Entrants", ef_sub="Substitutes", ef_sup="Suppliers", ef_cus="Customers",
        ef_out=["outside both:", "the non-relevant", "environment"],
        ef_r="The environment-aware company",
        ef_in=[("Scanning", "watch broadly to detect change early"),
               ("Monitoring", "track trends: hard = measurable facts, soft = probable events"),
               ("Competitive intelligence", "rivals' strengths, weaknesses and next moves")],
        ef_fc=("Forecasts and scenarios", "hard trends get a forecast, soft trends a scenario; both feed the O and T of the SWOT"),
        # McDonald's 2014: one result, pressures from both layers
        el_desc="Description: McDonald's 2014 results in the centre, net income down about 15% and the first fall in like-for-like sales since "
                "2002; left, four pressures from the general environment that no firm controls; right, four from the industry, where McDonald's "
                "can act; an arrow runs from each pressure to the result.",
        el_g=("General environment", "no firm controls it: adapt"),
        el_s=("Specific environment", "the industry: room to act"),
        el_l=[("Strong dollar", "about 70% of revenue is earned abroad"),
              ("Drought", "beef prices soar; the US herd at a 1951 low"),
              ("Fresh-food trend", "millennials want food they can trust"),
              ("Sanctions dispute", "Russia closes some restaurants")],
        el_r=[("Fast casual", "+10.5% in 2014 against +6.1% for fast food"),
              ("Premium burgers", "grew 10× faster than fast food, 2008–13"),
              ("Burger King and Wendy's", "promotions; fresh, made-to-order food"),
              ("Diners switch freely", "trying a rival costs nothing")],
        el_c=("McDonald's, 2014", "−15%", "net income", "first fall in like-for-like sales since 2002"),
        el_so="**So what**: the left column can only be absorbed and adapted to; the right column is where McDonald's can fight back, on "
              "speed, food and price.",
        # impact chain
        ec_desc="Description: two impact chains for McDonald's. A hard trend, diners trading up, runs through fast-casual growth to a measured fall in "
                "young visits; a soft trend, the push for a 15-dollar wage, ends in a scenario, not a forecast.",
        ec_h=["General environment", "Industry (specific)", "McDonald's (the case)", "Effect and response"],
        ec_rows=[(("Hard trend", "a measurable fact"),
                  [("blue", "Diners trade up", "incomes near a record; eating out passed grocery spending in 2015"),
                   ("orange", "Fast casual grows", "+10.5% in 2014 against +6.1% for fast food"),
                   ("white", "Evidence", "visits by 19–21-year-olds −12.9% (2011–14); to fast casual +2.3%"),
                   ("red", "A shrinking core", "its heavy-user segment leaves: a −2 in the profile")]),
                 (("Soft trend", "a probable event"),
                  [("blue", "$15 wage push", "activists campaign; a joint-employer complaint is filed"),
                   ("orange", "Labour cost risk", "every chain would pay more; industry staff turnover is already 60%"),
                   ("white", "Exposure", "it could answer for pay in franchised stores"),
                   ("purple", "A scenario", "not a forecast: plan a response (it already pays $1 above the local minimum)")])],
        ec_so="**So what**: write trend → industry → company → evidence. Fast casual is a hard trend with numbers, so it enters the profile as a −2; "
              "the wage dispute stays a scenario with a response prepared.",
        # ---------------------------------------------------------------- 3.2 PESTEL
        pf_desc="Description: the strategic profile of the environment as a template: six PESTEL dimensions as rows, five levels from very negative "
                "to very positive as columns, a sample profile joining one dot per row; below, the four steps to build it.",
        pf_thr="← threat", pf_opp="opportunity →",
        pf_rows=[("P", "Political", "regulation, stability, trade policy"), ("E", "Economic", "growth, inflation, interest and exchange rates"),
                 ("S", "Socio-cultural", "demography, habits, health, values"), ("T", "Technological", "new technologies, automation, digital"),
                 ("E", "Ecological", "climate, resources, emissions, waste"), ("L", "Legal", "labour, consumer and competition law")],
        pf_sample="● a sample profile: one dot per key variable",
        pf_steps=[("1 Fix the scope", "industry, region and time horizon"), ("2 Pick key variables", "1–2 per dimension that move revenue or cost"),
                  ("3 Score for this firm", "−2 to +2, each with evidence"), ("4 Read the extremes", "the strongest O and T go to the SWOT")],
        # McDonald's profile
        pm_desc="Description: McDonald's US environment in 2015 as a ladder of five levels, each case fact placed on its level: digital at very "
                "positive, eating out at positive, the recovery at indifferent, four facts at negative (sanctions, the strong dollar, the drought, "
                "menu and labour rules) and health at very negative; the net is minus 3.",
        pm_head="McDonald's US, 2015: each case fact placed on its level",
        pm_lv=[("MP", "+2"), ("P", "+1"), ("I", "0"), ("N", "−1"), ("MN", "−2")],
        pm_ann={2: "strongest opportunity: ride it", 0: "neutral: adds nothing to the sum", -2: "strongest threat: answer it"},
        pm_rows=[("P", "Sanctions dispute: Russia shuts some outlets", -1), ("E", "Strong dollar: about 70% of revenue is abroad", -1),
                 ("E", "Recovery: more spending, but diners trade up", 0), ("S", "Eating out passed grocery spending in 2015", 1),
                 ("S", "Health concern; young diners want fresh food", -2), ("T", "Apps, mobile payment, ordering tablets", 2),
                 ("E", "Drought: beef prices soar, herd at a 1951 low", -1), ("L", "Calorie counts on menus; wage and labour rules", -1)],
        pm_sum="Net = +2 + 1 + 0 − 1 − 1 − 1 − 1 − 2 = **−3**: five of the eight facts sit below zero, and the two extremes set the agenda.",
        # profile by dimension
        ps_desc="Description: the eight scores grouped by dimension as a diverging bar chart: political minus 1, economic minus 1, socio-cultural "
                "minus 1, technological plus 2, ecological minus 1, legal minus 1; opportunities add to plus 3, threats to minus 6, net minus 3.",
        ps_dim="Dimension", ps_scores="Scores", ps_net="net",
        ps_dims=["Political", "Economic", "Socio-cultural", "Technological", "Ecological", "Legal"],
        ps_o=("Opportunities", "+1 eating out, +2 digital = **+3**"),
        ps_t=("Threats", "−1 sanctions, −1 dollar, −2 health, −1 drought, −1 rules = **−6**"),
        ps_n=("Net profile", "+3 − 6 = **−3**: hostile, but read the shape: one +2 and one −2"),
        ps_foot="Strongest opportunity: digital (+2). Strongest threat: health (−2). Both lead McDonald's SWOT.",
        # for whom
        pw_desc="Description: three trends scored for McDonald's and for Chipotle on the same scale from minus 2 to plus 2: health and fresh food "
                "minus 2 against plus 2, eating out plus 1 against plus 2, strong dollar minus 1 against 0; sums minus 2 and plus 4.",
        pw_trend="Trend and why the score differs", pw_mcd="McDonald's", pw_chp="Chipotle",
        pw_rows=[("Health concern; young diners want fresh food", "burgers and fries against fresh food with open sourcing", -2, 2),
                 ("Eating out keeps growing", "the growth goes to fast casual: +10.5% against +6.1%", 1, 2),
                 ("Strong dollar", "about 70% of McDonald's revenue is abroad; Chipotle sells mostly in the US", -1, 0)],
        pw_sum="Sum of the three: McDonald's **−2**, Chipotle **+4**. Same trends, opposite signs: score each factor for the company in the case.",
    ),
    "es": dict(
        ef_desc="Descripción: a la izquierda, la empresa y sus rivales dentro del entorno específico (entrantes, proveedores, clientes, sustitutos), "
                "dentro del entorno general (político, económico, sociocultural, tecnológico, ecológico, legal); a la derecha, la observación, el "
                "control y la inteligencia competitiva alimentan previsiones y escenarios.",
        ef_g="Entorno general → PESTEL", ef_g2="(también factores demográficos y globales)",
        ef_dims=["Político", "Económico", "Sociocultural", "Tecnológico", "Ecológico", "Legal"],
        ef_s1="Entorno específico", ef_s2="→ cinco fuerzas", ef_firm="Empresa y rivales",
        ef_ent="Entrantes", ef_sub="Sustitutos", ef_sup="Proveedores", ef_cus="Clientes",
        ef_out=["fuera de ambos:", "el entorno", "no relevante"],
        ef_r="La empresa atenta al entorno",
        ef_in=[("Observación (scanning)", "vigilar a lo ancho para detectar pronto el cambio"),
               ("Control (monitoring)", "seguir tendencias: duras = hechos medibles; blandas = sucesos probables"),
               ("Inteligencia competitiva", "fortalezas, debilidades y próximos movimientos de los rivales")],
        ef_fc=("Previsiones y escenarios", "las tendencias duras dan una previsión; las blandas, un escenario; ambas alimentan las O y A del DAFO"),
        el_desc="Descripción: en el centro, los resultados de McDonald's en 2014, con el beneficio neto cerca de un 15% menor y la primera caída "
                "de las ventas comparables desde 2002; a la izquierda, cuatro presiones del entorno general que ninguna empresa controla; a la "
                "derecha, cuatro del sector, donde McDonald's puede actuar; una flecha va de cada presión al resultado.",
        el_g=("Entorno general", "nadie lo controla: adaptarse"),
        el_s=("Entorno específico", "el sector: margen para actuar"),
        el_l=[("Dólar fuerte", "cerca del 70% de los ingresos viene de fuera"),
              ("Sequía", "el vacuno se dispara; cabaña mínima desde 1951"),
              ("Moda de la comida fresca", "los millennials quieren comida de confianza"),
              ("Disputa por las sanciones", "Rusia cierra algunos restaurantes")],
        el_r=[("Fast casual", "+10,5% en 2014 frente a +6,1% de la comida rápida"),
              ("Hamburguesa gourmet", "creció 10 veces más que la comida rápida, 2008–13"),
              ("Burger King y Wendy's", "promociones; comida fresca hecha al momento"),
              ("El cliente cambia libremente", "probar a un rival no cuesta nada")],
        el_c=("McDonald's, 2014", "−15%", "beneficio neto", "primera caída de las ventas comparables desde 2002"),
        el_so="**Por tanto**: a la columna izquierda solo cabe adaptarse; la derecha es donde McDonald's puede contraatacar, en rapidez, "
              "comida y precio.",
        ec_desc="Descripción: dos cadenas de impacto para McDonald's. Una tendencia dura, el cliente que sube de gama, pasa por el crecimiento de la "
                "comida informal rápida hasta una caída medida de las visitas jóvenes; una tendencia blanda, la campaña por un salario de 15 dólares, "
                "termina en un escenario, no en una previsión.",
        ec_h=["Entorno general", "Sector (específico)", "McDonald's (el caso)", "Efecto y respuesta"],
        ec_rows=[(("Tendencia dura", "un hecho medible"),
                  [("blue", "El cliente sube de gama", "renta cerca de máximos; comer fuera superó al gasto en súper en 2015"),
                   ("orange", "Crece el fast casual", "+10,5% en 2014 frente a +6,1% de la comida rápida"),
                   ("white", "Evidencia", "visitas de 19–21 años −12,9% (2011–14); al fast casual +2,3%"),
                   ("red", "Se encoge el núcleo", "se va su segmento de clientes intensivos: un −2 en el perfil")]),
                 (("Tendencia blanda", "un suceso probable"),
                  [("blue", "Salario de 15 $", "campaña de activistas; denuncia por empleador conjunto"),
                   ("orange", "Riesgo de coste laboral", "todas las cadenas pagarían más; la rotación del sector ya es del 60%"),
                   ("white", "Exposición", "podría responder de los salarios de los franquiciados"),
                   ("purple", "Un escenario", "no una previsión: preparar respuesta (ya paga 1 $ más que el mínimo local)")])],
        ec_so="**Por tanto**: escribe tendencia → sector → empresa → evidencia. El fast casual es una tendencia dura con cifras, así que entra en el "
              "perfil como un −2; la disputa salarial sigue siendo un escenario con una respuesta preparada.",
        pf_desc="Descripción: el perfil estratégico del entorno como plantilla: seis dimensiones PESTEL en filas, cinco niveles de muy negativo a muy "
                "positivo en columnas y un perfil de ejemplo que une un punto por fila; debajo, los cuatro pasos para construirlo.",
        pf_thr="← amenaza", pf_opp="oportunidad →",
        pf_rows=[("P", "Político", "regulación, estabilidad, política comercial"), ("E", "Económico", "PIB, inflación, tipos de interés y de cambio"),
                 ("S", "Sociocultural", "demografía, hábitos, salud, valores"), ("T", "Tecnológico", "nuevas tecnologías, automatización, digital"),
                 ("E", "Ecológico", "clima, recursos, emisiones, residuos"), ("L", "Legal", "derecho laboral, del consumidor y de la competencia")],
        pf_sample="● un perfil de ejemplo: un punto por variable clave",
        pf_steps=[("1 Fija el ámbito", "sector, región y horizonte temporal"), ("2 Elige las variables", "1–2 por dimensión que muevan ingresos o costes"),
                  ("3 Puntúa para esta empresa", "de −2 a +2, cada una con evidencia"), ("4 Lee los extremos", "las O y A más fuertes van al DAFO")],
        pm_desc="Descripción: el entorno de McDonald's en EE. UU. en 2015 como una escalera de cinco niveles, con cada hecho del caso en su "
                "nivel: lo digital en muy positivo, comer fuera en positivo, la recuperación en indiferente, cuatro hechos en negativo (sanciones, "
                "dólar fuerte, sequía, normas de carta y laborales) y la salud en muy negativo; el neto es menos 3.",
        pm_head="McDonald's en EE. UU., 2015: cada hecho del caso en su nivel",
        pm_lv=[("MP", "+2"), ("P", "+1"), ("I", "0"), ("N", "−1"), ("MN", "−2")],
        pm_ann={2: "oportunidad más fuerte: aprovecharla", 0: "neutro: no suma ni resta", -2: "amenaza más fuerte: responderla"},
        pm_rows=[("P", "Sanciones: Rusia cierra algunos locales", -1), ("E", "Dólar fuerte: ~70% de ingresos viene de fuera", -1),
                 ("E", "Recuperación: más gasto, pero se sube de gama", 0), ("S", "Comer fuera crece (en 2015 superó al súper)", 1),
                 ("S", "Salud: los jóvenes piden comida fresca", -2), ("T", "Apps, pago móvil, tabletas de pedido", 2),
                 ("E", "Sequía: vacuno caro, cabaña mínima desde 1951", -1), ("L", "Calorías en carta; normas de salario y empleo", -1)],
        pm_sum="Neto = +2 + 1 + 0 − 1 − 1 − 1 − 1 − 2 = **−3**: cinco de los ocho hechos quedan bajo cero, y los dos extremos marcan la agenda.",
        ps_desc="Descripción: las ocho notas agrupadas por dimensión en un gráfico de barras divergentes: político menos 1, económico menos 1, "
                "sociocultural menos 1, tecnológico más 2, ecológico menos 1, legal menos 1; las oportunidades suman más 3, las amenazas menos 6, neto menos 3.",
        ps_dim="Dimensión", ps_scores="Notas", ps_net="neto",
        ps_dims=["Político", "Económico", "Sociocultural", "Tecnológico", "Ecológico", "Legal"],
        ps_o=("Oportunidades", "+1 comer fuera, +2 digital = **+3**"),
        ps_t=("Amenazas", "−1 sanciones, −1 dólar, −2 salud, −1 sequía, −1 normas = **−6**"),
        ps_n=("Perfil neto", "+3 − 6 = **−3**: hostil, pero lee la forma: un +2 y un −2"),
        ps_foot="Oportunidad más fuerte: lo digital (+2). Amenaza más fuerte: la salud (−2). Las dos encabezan el DAFO de McDonald's.",
        pw_desc="Descripción: tres tendencias puntuadas para McDonald's y para Chipotle en la misma escala de menos 2 a más 2: salud y comida fresca "
                "menos 2 frente a más 2, comer fuera más 1 frente a más 2, dólar fuerte menos 1 frente a 0; sumas menos 2 y más 4.",
        pw_trend="Tendencia y por qué cambia la nota", pw_mcd="McDonald's", pw_chp="Chipotle",
        pw_rows=[("Salud; los jóvenes piden comida fresca", "hamburguesas y patatas frente a comida fresca de origen transparente", -2, 2),
                 ("Comer fuera sigue creciendo", "el crecimiento va al fast casual: +10,5% frente a +6,1%", 1, 2),
                 ("Dólar fuerte", "~70% de los ingresos de McDonald's viene de fuera; Chipotle vende sobre todo en EE. UU.", -1, 0)],
        pw_sum="Suma de las tres: McDonald's **−2**, Chipotle **+4**. Mismas tendencias, signos opuestos: puntúa cada factor para la empresa del caso.",
    ),
}


# ================================================================== 3.1 general and specific environment
def fig_env_frame(L):
    """The framework: the two layers around the firm and the three ways of watching them, with no company."""
    w = W[L]
    s = Svg(640, 330, w["ef_desc"])
    cx, cy = 195, 182
    _ellipse(s, cx, cy, 190, 140, C["blue_s"], C["blue"])
    _ellipse(s, cx, cy, 116, 86, C["orange_s"], C["orange"])
    s.text(cx, 16, w["ef_g"], size=11.5, bold=True, color="blue")
    s.text(cx, 30, w["ef_g2"], size=10, color="muted", italic=True)
    for i, lab in enumerate(w["ef_dims"]):
        a = math.radians(-90 + 60 * i)
        s.text(cx + 151 * math.cos(a), cy + 112 * math.sin(a) + 4, lab, size=10.5, color="blue", bold=True)
    s.text(cx, cy - 66, w["ef_s1"], size=10.5, bold=True, color="orange")
    s.text(cx, cy - 53, w["ef_s2"], size=10.5, bold=True, color="orange")
    s.box(cx - 33, cy - 16, 66, 32, w["ef_firm"], tone="solid_dark", size=10.5, bold=True, pad=4)
    s.text(cx, cy - 37, w["ef_ent"], size=10, color="fg")
    s.text(cx, cy + 46, w["ef_sub"], size=10, color="fg")
    s.text(cx - 53, cy + 4, w["ef_sup"], size=10, color="fg", anchor="end")
    s.text(cx + 53, cy + 4, w["ef_cus"], size=10, color="fg", anchor="start")
    s.arrow(cx, cy - 33, cx, cy - 18, color="orange", sw=1.2)
    s.arrow(cx, cy + 35, cx, cy + 18, color="orange", sw=1.2)
    s.arrow(cx - 49, cy, cx - 34, cy, color="orange", sw=1.2)
    s.arrow(cx + 49, cy, cx + 34, cy, color="orange", sw=1.2)
    for y, t in zip((296, 308, 320), w["ef_out"]):
        s.text(8, y, t, size=10, color="muted", italic=True, anchor="start")
    rx = 412
    s.text(rx + 108, 16, w["ef_r"], size=11.5, bold=True)
    for i, (t, d) in enumerate(w["ef_in"]):
        y = 28 + i * 66
        s.box(rx, y, 182, 58, d, title=t, tone="white", size=10, title_size=10.5)
        s.line(rx + 182, y + 29, rx + 200, y + 29, color="blue", sw=1.4)
    s.arrow(rx + 200, 57, rx + 200, 232, color="blue", sw=1.4)
    s.box(rx, 234, 216, 70, w["ef_fc"][1], title=w["ef_fc"][0], tone="solid_blue", size=10.5, title_size=11)
    return s.render()


def ex_env_layers(L):
    """Case: McDonald's 2014 slump as one result fed from both layers: pressures it can only adapt to (general) and pressures it can
    fight (the industry). Three columns and converging arrows, not the nested layers of the framework."""
    w = W[L]
    s = Svg(640, 330, w["el_desc"])
    for x, (t, sub), tone in ((105, w["el_g"], "blue"), (535, w["el_s"], "orange")):
        s.text(x, 15, _fit(t, 11.5, 200, True), size=11.5, bold=True, color=tone)
        s.text(x, 29, _fit(sub, 10, 200), size=10, color="muted", italic=True)
    ys = []
    for i, ((t, d), (t2, d2)) in enumerate(zip(w["el_l"], w["el_r"])):
        y = 38 + i * 62
        s.box(10, y, 190, 54, d, title=t, tone="blue", size=10, title_size=10.5, pad=6)
        s.box(440, y, 190, 54, d2, title=t2, tone="orange", size=10, title_size=10.5, pad=6)
        ys.append(y + 27)
    bx, by, bw, bh = 238, 86, 164, 152
    s.rect(bx, by, bw, bh, fill="fg", stroke="fg", rx=10)
    t, big, lab, foot = w["el_c"]
    s.text(320, by + 22, t, size=11, bold=True, color="#ffffff")
    s.text(320, by + 70, big, size=36, bold=True, color="#ffffff")
    s.text(320, by + 90, lab, size=11, color="#ffffff")
    for j, ln in enumerate(wrap(foot, bw - 24, 10)):
        s.text(320, by + 114 + j * 13, ln, size=10, color="light")
    for i, y in enumerate(ys):
        ty = by + 26 + i * 33
        s.arrow(201, y, bx - 2, ty, color="blue", sw=1.4)
        s.arrow(439, y, bx + bw + 2, ty, color="orange", sw=1.4)
    s.box(10, 290, 620, 34, w["el_so"], tone="green", size=10.5, pad=14)
    return s.render()


def ex_env_chain(L):
    """Case: a hard trend worked to McDonald's numbers, a soft trend turned into a scenario."""
    w = W[L]
    s = Svg(640, 304, w["ec_desc"])
    xs, bw = [104, 241, 378, 515], 114
    for x, h in zip(xs, w["ec_h"]):
        s.text(x + bw / 2, 20, _fit(h, 10.5, bw + 18, True), size=10.5, bold=True, color="muted")
    for y, ((lt, lb), cells) in zip((30, 132), w["ec_rows"]):
        s.box(10, y, 84, 92, lb, title=lt, tone="grey", size=10, title_size=10.5)
        for i, (x, (tone, t, b)) in enumerate(zip(xs, cells)):
            s.box(x, y, bw, 92, b, title=t, tone=tone, size=9.5, title_size=10, pad=6)
            if i:
                s.arrow(x - 22, y + 46, x - 1, y + 46, color="muted", sw=1.4)
    s.box(10, 236, 620, 60, w["ec_so"], tone="green", size=10.5, pad=20)
    return s.render()


# ================================================================== 3.2 PESTEL and the strategic profile
_TINTS = [("red_s", 1), ("red_s", 0.45), ("grey", 1), ("green_s", 0.45), ("green_s", 1)]


def _profile_grid(s, w, xs, y0, rh, n, top):
    for x, (f, op) in zip(xs, _TINTS):
        s.rect(x - 22, y0 - 8, 44, n * rh + 10, fill=f, stroke="white", rx=4, opacity=op)
    s.text((xs[0] + xs[1]) / 2, top, w["pf_thr"], size=10.5, color="red", bold=True)
    s.text((xs[3] + xs[4]) / 2, top, w["pf_opp"], size=10.5, color="green", bold=True)
    for x, lab, v in zip(xs, ["MN", "N", "I", "P", "MP"], ["−2", "−1", "0", "+1", "+2"]):
        s.text(x, top + 17, lab, size=11, bold=True)
        s.text(x, top + 29, v, size=9.5, color="muted")


def fig_pestel_frame(L):
    """The framework: the strategic profile template (six dimensions × five levels) and the four steps to build it."""
    w = W[L]
    s = Svg(640, 316, w["pf_desc"])
    xs = [372, 420, 468, 516, 564]
    y0, rh = 58, 28
    _profile_grid(s, w, xs, y0, rh, 6, 14)
    pts = []
    for i, ((l, name, ex), sc) in enumerate(zip(w["pf_rows"], [-1, 1, -2, 2, -1, 0])):
        y = y0 + i * rh
        s.line(20, y + rh - 3, 600, y + rh - 3, color="light", sw=1)
        s.pill(20, y + 3, l, tone="solid_blue", size=10, pad=6)
        s.text(48, y + 17, name, size=10.5, bold=True, anchor="start")
        x2 = 48 + text_width(name, 10.5, True) + 8
        s.text(x2, y + 17, _fit(ex, 10, 344 - x2), size=10, color="muted", anchor="start")
        pts.append((xs[sc + 2], y + 12))
    s.path("M" + " L".join("%s,%s" % p for p in pts), color="blue", sw=2)
    for x, y in pts:
        s.circle(x, y, 5.5, tone="solid_blue")
    s.text(348, y0 + 6 * rh + 12, w["pf_sample"], size=10, color="blue", anchor="start")
    s.flow(w["pf_steps"], 10, 252, 620, 56, gap=24, tones=["blue"] * 4, size=10)
    return s.render()


def ex_pestel_profile(L):
    """Case: McDonald's US environment in 2015, each case fact placed on its level of a five-step ladder (levels as rows, not the
    framework's columns and zigzag), so the crowded threat side and the two extremes show at once."""
    w = W[L]
    s = Svg(640, 334, w["pm_desc"])
    s.text(20, 17, w["pm_head"], size=11, bold=True, anchor="start", color="muted")
    tints = {2: ("green_s", 1), 1: ("green_s", 0.5), 0: ("grey", 1), -1: ("red_s", 0.5), -2: ("red_s", 1)}
    tcol = {2: "green", 1: "green", 0: "muted", -1: "red", -2: "red"}
    y = 26
    for (lab, val), v in zip(w["pm_lv"], (2, 1, 0, -1, -2)):
        rs = [r for r in w["pm_rows"] if r[2] == v]
        h = 8 + max(1, (len(rs) + 1) // 2) * 34
        f, op = tints[v]
        s.rect(20, y, 600, h, fill=f, stroke="white", rx=6, opacity=op)
        s.text(46, y + h / 2 - 1, lab, size=12.5, bold=True, color=tcol[v])
        s.text(46, y + h / 2 + 13, val, size=10, color="muted")
        for k, (l, fact, _) in enumerate(rs):
            cx, cy = 76 + (k % 2) * 274, y + 4 + (k // 2) * 34
            s.rect(cx, cy, 268, 28, fill="white", stroke="line", rx=6)
            s.pill(cx + 5, cy + 5, l, tone="solid_blue", size=10, pad=6)
            s.text(cx + 30, cy + 18, _fit(fact, 10, 226), size=10, anchor="start")
        if v in w["pm_ann"] and len(rs) == 1:
            s.text(362, y + h / 2 + 4, _fit(w["pm_ann"][v], 10.5, 244, True), size=10.5, bold=True, italic=True, color=tcol[v], anchor="start")
        y += h + 4
    s.box(20, y + 2, 600, 38, w["pm_sum"], tone="blue", size=10.5, pad=14)
    return s.render()


def ex_pestel_sum(L):
    """Case: the eight McDonald's scores added up by dimension; +3 of opportunities against −6 of threats."""
    w = W[L]
    s = Svg(640, 300, w["ps_desc"])
    dims = list(zip(w["ps_dims"], [[-1], [-1, 0], [1, -2], [2], [-1], [-1]]))
    ax, k, y0, rh = 300, 50, 40, 36
    s.text(104, 24, w["ps_dim"], size=10.5, bold=True, color="muted", anchor="end")
    s.text(112, 24, w["ps_scores"], size=10.5, bold=True, color="muted", anchor="start")
    s.text(ax - k * 1.2, 24, w["pf_thr"], size=10.5, bold=True, color="red")
    s.text(ax, 24, w["ps_net"], size=10.5, bold=True, color="muted")
    s.text(ax + k * 1.3, 24, w["pf_opp"], size=10.5, bold=True, color="green")
    for v in (-2, -1, 1, 2):
        s.line(ax + k * v, y0 - 4, ax + k * v, y0 + 6 * rh - 4, color="light", sw=1, dash="3 3")
    s.line(ax, y0 - 4, ax, y0 + 6 * rh - 4, color="muted", sw=1.4)
    for v in (-2, -1, 0, 1, 2):
        s.text(ax + k * v, y0 + 6 * rh + 12, _sc(v), size=10, color="muted")
    for i, (dim, scs) in enumerate(dims):
        y = y0 + i * rh
        net = sum(scs)
        s.text(104, y + 14, _fit(dim, 10.5, 100, True), size=10.5, bold=True, anchor="end")
        s.text(112, y + 14, " ".join(_sc(v) for v in scs), size=10.5, color="muted", anchor="start")
        tone = "green" if net > 0 else "red"
        x = ax if net > 0 else ax + k * net
        s.rect(x, y + 1, abs(k * net), 18, fill=tone, stroke=tone, rx=3, opacity=0.85)
        s.text(ax + k * net + (6 if net > 0 else -6), y + 14, _sc(net), size=11, bold=True, color=tone,
               anchor="start" if net > 0 else "end")
    for y, key, tone in ((36, "ps_o", "green"), (114, "ps_t", "red"), (192, "ps_n", "blue")):
        s.box(430, y, 200, 70, w[key][1], title=w[key][0], tone=tone, size=10.5, title_size=11)
    s.text(320, 290, _fit(w["ps_foot"], 10.5, 620), size=10.5)
    return s.render()


def ex_pestel_whom(L):
    """Case: the same three trends scored for McDonald's and for Chipotle; the sign depends on the company."""
    w = W[L]
    s = Svg(640, 300, w["pw_desc"])
    sx = {v: 390 + 56 * (v + 2) for v in (-2, -1, 0, 1, 2)}
    s.text(20, 22, w["pw_trend"], size=10.5, bold=True, color="muted", anchor="start")
    for v, x in sx.items():
        s.text(x, 22, _sc(v), size=10.5, bold=True, color="red" if v < 0 else ("green" if v > 0 else "muted"))
        s.line(x, 30, x, 226, color="light", sw=1, dash="3 3")
    for i, (t, why, a, b) in enumerate(w["pw_rows"]):
        y = 36 + i * 64
        s.line(20, y + 60, 620, y + 60, color="light", sw=1)
        s.text(20, y + 16, _fit(t, 10.5, 340, True), size=10.5, bold=True, anchor="start")
        for j, ln in enumerate(_wrap2(why, 10, 340)):
            s.text(20, y + 33 + j * 13, ln, size=10, color="muted", anchor="start")
        ya, yb = y + 18, y + 42
        s.rect(sx[a] - 6, ya - 6, 12, 12, fill="orange", stroke="orange", rx=2)
        s.circle(sx[b], yb, 6.5, fill=C["green"], stroke=C["green"])
        s.text(sx[a] + 12, ya + 4, _sc(a), size=10, bold=True, color="orange", anchor="start")
        s.text(sx[b] + 12, yb + 4, _sc(b), size=10, bold=True, color="green", anchor="start")
    # legend under the scale
    lx = sx[-2] - 6
    s.rect(lx, 232, 12, 12, fill="orange", stroke="orange", rx=2)
    s.text(lx + 18, 242, w["pw_mcd"], size=10, color="muted", anchor="start")
    lx2 = lx + 18 + text_width(w["pw_mcd"], 10) + 20
    s.circle(lx2 + 6, 238, 6.5, fill=C["green"], stroke=C["green"])
    s.text(lx2 + 18, 242, w["pw_chp"], size=10, color="muted", anchor="start")
    s.box(20, 254, 600, 40, w["pw_sum"], tone="blue", size=10.5, pad=20)
    return s.render()


def _wrap2(t, size, width):
    from svg import wrap
    out = wrap(t, width, size)
    if len(out) > 2:
        raise ValueError("needs more than two lines: " + t)
    return out


# ================================================================== 3.3 five forces
W["en"].update(dict(
    ff_desc="Description: Porter's five forces as a template: new entrants above, substitutes below, suppliers left, buyers right and rivalry in "
            "the centre, each with what makes it strong; arrows show what each force does to price or cost; corners: define the industry, score, "
            "conclude, key success factors.",
    ff_t=dict(ent="Threat of new entrants", sub="Threat of substitutes", sup="Supplier power", buy="Buyer power", riv="Rivalry among competitors"),
    ff_b=dict(ent="high when barriers are low: little scale or capital needed, open channels, weak brands, light regulation",
              sub="high when another industry does the same job at a better price-performance and switching is cheap",
              sup="high with few sellers, a critical or unique input, costly switching, or forward integration",
              buy="high when buyers are few and large, the product is standard, switching is free, or they can integrate backwards",
              riv="high with many equal rivals, slow growth, high fixed costs, little differentiation, high exit barriers"),
    ff_arr=["new capacity", "price ceiling", "costs ↑", "prices ↓"],
    ff_c=["**Define the industry first**: product, customers, geography; it decides who is a rival and who a substitute",
          "**Score each force** from 1 (weak, good for profit) to 5 (strong), with its driver and evidence",
          "**Conclude**: the stronger the forces, the less profit stays; the average rates the industry",
          "**Key success factors**: what a firm must master to earn money despite the forces"],
    fc_desc="Description: the five forces of US quick-service restaurants in 2015 as bars from 1 to 5, strongest first: buyers 4, substitutes "
            "4, rivalry 4, entrants 3, suppliers 2, each with its case driver; a dashed line marks the average, 3.4, a medium-low attractiveness; "
            "below, the key success factors.",
    fc_big=("3.4", "out of 5", "medium-low attractiveness", "the average of the five scores"),
    fc_rows=[("Buyer power", 4, "diners switch at no cost; value-seekers watch prices"),
             ("Threat of substitutes", 4, "fast casual +10.5% in 2014 against +6.1% for fast food"),
             ("Rivalry among competitors", 4, "a saturated market; promotions and constant launches"),
             ("Threat of new entrants", 3, "premium burgers grow; scale, ads and sites still protect"),
             ("Supplier power", 2, "fragmented beef suppliers; McDonald's buys at scale")],
    fc_avg="average 3.4",
    fc_scale="1 = weak force, 5 = strong",
    fc_ksf="**Key success factors**: scale in buying and advertising, the best sites, speed, and food people trust",
    sb_desc="Description: left, sales growth in 2014, fast casual 10.5 percent against 6.1 for fast food, and visits by 19 to 21-year-olds from 2011 "
            "to 2014, fast casual plus 2.3 percent and McDonald's minus 12.9; right, 2015 customer satisfaction out of 100: Chipotle 83, Panera 80, "
            "Subway 77, Wendy's 73, Burger King 72, McDonald's 67.",
    sb_g="Sales growth, 2014", sb_gl=["fast casual", "fast food"], sb_gv=["+10.5%", "+6.1%"],
    sb_v="Visits by 19–21-year-olds, 2011–14", sb_vl=["fast casual", "McDonald's"], sb_vv=["+2.3%", "−12.9%"],
    sb_s="Customer satisfaction, 2015 (ACSI, out of 100)",
    sb_leg=["fast casual", "fast food"],
    sb_note="Fast casual does the same job, a quick meal, with food diners rate higher at a price “low enough”: the better its price-performance, "
            "the lower the ceiling on fast-food prices.",
    rv_desc="Description: US burger chains' market shares as one bar: McDonald's 47 percent, Burger King 12, Wendy's 12, the next chain 6 and 23 small "
            "chains of 1 percent each; CR4 77 percent and HHI 2,556; two boxes read the market and the Burger King and Tim Hortons deal.",
    rv_t="US burger chains: market shares (rounded, consistent with the case)",
    rv_seg=["McDonald's 47%", "Burger\nKing 12%", "Wendy's\n12%", "next\n6%", "23 chains × 1%"],
    rv_cr="CR4 = 47 + 12 + 12 + 6 = **77%**",
    rv_hhi="HHI = 47² + 12² + 12² + 6² + 23 × 1² = 2,209 + 144 + 144 + 36 + 23 = **2,556**",
    rv_b1=("Read the market", "concentrated (CR4 77%), yet rivalry is fierce: slow growth, free switching and a leader losing visits invite "
                              "promotions and copycat launches"),
    rv_b2=("Read the deal", "Burger King's 2014 merger with Tim Hortons added coffee and doughnuts, not burgers: the burger HHI does not move. "
                            "Define the market first"),
    su_desc="Description: four drivers of supplier power checked with case evidence, each rated low; supplier power 2 out of 5; but the drought's "
            "beef-price shock is a general-environment factor, not supplier power.",
    su_t="Supplier power, driver by driver: beef, chicken and potatoes",
    su_rows=[("Few, concentrated sellers?", "No: the case calls the US beef industry fragmented"),
             ("Is the buyer vital to them?", "Yes: the largest restaurant seller of chicken; its antibiotics rule moves the poultry industry"),
             ("Unique input, costly to switch?", "No: commodities to a standard specification; chicken can replace beef"),
             ("Can they integrate forwards?", "No: ranchers and processors do not open restaurants")],
    su_low="low",
    su_v=("Supplier power", "**2/5, low**: McDonald's scale sets the terms"),
    su_w=("But beef costs still rise", "the drought cut the US herd to its 1951 low and beef prices soared: a cost shock from the **general environment** "
                                       "(ecological) that hits every chain. It goes in the PESTEL, not in supplier power."),
))
W["es"].update(dict(
    ff_desc="Descripción: las cinco fuerzas de Porter como plantilla: nuevos entrantes arriba, sustitutos abajo, proveedores a la izquierda, clientes a "
            "la derecha y rivalidad en el centro, cada una con lo que la hace fuerte; las flechas muestran qué hace cada fuerza al precio o al coste; "
            "en las esquinas: definir el sector, puntuar, concluir y factores clave de éxito.",
    ff_t=dict(ent="Amenaza de nuevos entrantes", sub="Amenaza de sustitutos", sup="Poder de los proveedores", buy="Poder de los clientes",
              riv="Rivalidad entre competidores"),
    ff_b=dict(ent="alta si las barreras son bajas: poca escala o capital, canales abiertos, marcas débiles, regulación ligera",
              sub="alta si otro sector cumple la misma función con mejor relación precio-prestaciones y cambiar es barato",
              sup="alto con pocos vendedores, un insumo crítico o único, cambio costoso o integración hacia delante",
              buy="alto si los clientes son pocos y grandes, el producto es estándar, cambiar no cuesta o pueden integrarse hacia atrás",
              riv="alta con muchos rivales parecidos, crecimiento lento, costes fijos altos, poca diferenciación y barreras de salida altas"),
    ff_arr=["nueva capacidad", "techo al precio", "costes ↑", "precios ↓"],
    ff_c=["**Define antes el sector**: producto, clientes y geografía; decide quién es rival y quién sustituto",
          "**Puntúa cada fuerza** de 1 (débil, buena para el beneficio) a 5 (fuerte), con su causa y su evidencia",
          "**Concluye**: cuanto más fuertes las fuerzas, menos beneficio queda; la media valora el sector",
          "**Factores clave de éxito**: lo que una empresa debe dominar para ganar dinero pese a las fuerzas"],
    fc_desc="Descripción: las cinco fuerzas de la restauración rápida en EE. UU. en 2015 como barras de 1 a 5, de la más fuerte a la más débil: "
            "clientes 4, sustitutivos 4, rivalidad 4, entrantes 3, proveedores 2, cada una con su causa en el caso; una línea discontinua marca "
            "la media, 3,4, un atractivo medio-bajo; debajo, los factores clave de éxito.",
    fc_big=("3,4", "sobre 5", "atractivo medio-bajo", "la media de las cinco notas"),
    fc_rows=[("Poder de los clientes", 4, "el comensal cambia sin coste y vigila el precio"),
             ("Amenaza de sustitutivos", 4, "fast casual +10,5% en 2014 frente a +6,1% de la rápida"),
             ("Rivalidad entre competidores", 4, "mercado saturado; promociones y lanzamientos sin parar"),
             ("Amenaza de nuevos entrantes", 3, "crece lo gourmet; escala, publicidad y locales protegen"),
             ("Poder de los proveedores", 2, "vacuno fragmentado; McDonald's compra a gran escala")],
    fc_avg="media 3,4",
    fc_scale="1 = fuerza débil, 5 = fuerte",
    fc_ksf="**Factores clave de éxito**: escala en compras y publicidad, los mejores locales, rapidez y una comida de confianza",
    sb_desc="Descripción: a la izquierda, crecimiento de ventas en 2014, fast casual 10,5 por ciento frente a 6,1 de la comida rápida, y visitas de "
            "jóvenes de 19 a 21 años entre 2011 y 2014, fast casual más 2,3 por ciento y McDonald's menos 12,9; a la derecha, satisfacción del "
            "cliente en 2015 sobre 100: Chipotle 83, Panera 80, Subway 77, Wendy's 73, Burger King 72, McDonald's 67.",
    sb_g="Crecimiento de ventas, 2014", sb_gl=["fast casual", "comida rápida"], sb_gv=["+10,5%", "+6,1%"],
    sb_v="Visitas de jóvenes de 19–21 años, 2011–14", sb_vl=["fast casual", "McDonald's"], sb_vv=["+2,3%", "−12,9%"],
    sb_s="Satisfacción del cliente, 2015 (ACSI, sobre 100)",
    sb_leg=["fast casual", "comida rápida"],
    sb_note="El fast casual cumple la misma función, una comida rápida, con una comida que el cliente valora más a un precio «suficientemente "
            "bajo»: cuanto mejor su relación precio-prestaciones, más bajo el techo de precio de la comida rápida.",
    rv_desc="Descripción: cuotas de mercado de las cadenas de hamburguesas de EE. UU. en una barra: McDonald's 47 por ciento, Burger King 12, Wendy's "
            "12, la siguiente cadena 6 y 23 cadenas pequeñas del 1 por ciento; CR4 del 77 por ciento y HHI de 2.556; dos cajas leen el mercado y "
            "la operación de Burger King con Tim Hortons.",
    rv_t="Cadenas de hamburguesas en EE. UU.: cuotas (redondeadas, coherentes con el caso)",
    rv_seg=["McDonald's 47%", "Burger\nKing 12%", "Wendy's\n12%", "otra\n6%", "23 cadenas × 1%"],
    rv_cr="CR4 = 47 + 12 + 12 + 6 = **77%**",
    rv_hhi="HHI = 47² + 12² + 12² + 6² + 23 × 1² = 2.209 + 144 + 144 + 36 + 23 = **2.556**",
    rv_b1=("Lee el mercado", "concentrado (CR4 del 77%), pero con rivalidad feroz: crecimiento lento, cambio sin coste y un líder que pierde "
                             "visitas invitan a promociones y a lanzamientos imitados"),
    rv_b2=("Lee la operación", "la fusión de Burger King con Tim Hortons en 2014 sumó café y dónuts, no hamburguesas: el HHI de las "
                               "hamburguesas no se mueve. Define antes el mercado"),
    su_desc="Descripción: cuatro causas del poder de los proveedores comprobadas con evidencia del caso, todas bajas; poder de los proveedores 2 "
            "sobre 5; pero el encarecimiento del vacuno por la sequía es un factor del entorno general, no poder de los proveedores.",
    su_t="Poder de los proveedores, causa a causa: vacuno, pollo y patata",
    su_rows=[("¿Pocos vendedores concentrados?", "No: el caso describe el sector del vacuno de EE. UU. como fragmentado"),
             ("¿Es vital el cliente para ellos?", "Sí: el mayor vendedor de pollo de la restauración; su norma sobre antibióticos mueve al sector avícola"),
             ("¿Insumo único, caro de cambiar?", "No: materias primas con especificación estándar; el pollo puede sustituir al vacuno"),
             ("¿Pueden integrarse hacia delante?", "No: ganaderos y procesadores no abren restaurantes")],
    su_low="bajo",
    su_v=("Poder de los proveedores", "**2/5, bajo**: la escala de McDonald's fija las condiciones"),
    su_w=("Pero el vacuno sigue encareciéndose", "la sequía llevó la cabaña de EE. UU. a su mínimo desde 1951 y disparó el precio: un golpe "
                                                  "de coste del **entorno general** (ecológico) que afecta a todas las cadenas. Va en el "
                                                  "PESTEL, no en el poder de los proveedores."),
))

_FF_BOX = dict(ent=(225, 8, 190, 82), sub=(225, 250, 190, 82), sup=(10, 118, 165, 104), buy=(465, 118, 165, 104), riv=(225, 122, 190, 96))
_FF_CORNER = [(10, 8), (440, 8), (10, 250), (440, 250)]


def _ff(s, w, titles, bodies, tones, corners, ctones):
    for k, (x, y, bw, bh) in _FF_BOX.items():
        s.box(x, y, bw, bh, bodies[k], title=titles[k], tone=tones[k], size=10, title_size=10.5, pad=7)
    a = w["ff_arr"]
    s.arrow(320, 91, 320, 120, color="fg", sw=1.5, label=a[0], lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(320, 249, 320, 220, color="fg", sw=1.5, label=a[1], lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(176, 170, 223, 170, color="fg", sw=1.5, label=a[2], lsize=10, loff=(0, -6))
    s.arrow(464, 170, 417, 170, color="fg", sw=1.5, label=a[3], lsize=10, loff=(0, -6))
    for (x, y), t, tone in zip(_FF_CORNER, corners, ctones):
        s.box(x, y, 190, 82, t, tone=tone, size=10, pad=7)


def fig_ff_frame(L):
    """The framework: the five forces with what makes each one strong, no industry and no scores."""
    w = W[L]
    s = Svg(640, 340, w["ff_desc"])
    _ff(s, w, w["ff_t"], w["ff_b"], dict(ent="blue", sub="blue", sup="blue", buy="blue", riv="solid_blue"), w["ff_c"],
        ["grey", "white", "blue", "green"])
    return s.render()


def ex_ff_case(L):
    """Case: the five forces of US quick-service restaurants in 2015 as one number and its drivers: ranked bars against the average,
    not the framework's boxes around the rivalry."""
    w = W[L]
    s = Svg(640, 300, w["fc_desc"])
    big, of, verdict, note = w["fc_big"]
    s.rect(10, 18, 160, 214, fill="blue_s", stroke="blue", rx=10)
    s.text(90, 92, big, size=44, bold=True, color="blue")
    s.text(90, 114, of, size=11, color="muted")
    for j, ln in enumerate(wrap(verdict, 140, 12, True)):
        s.text(90, 146 + j * 15, ln, size=12, bold=True, color="fg")
    for j, ln in enumerate(wrap(note, 140, 10)):
        s.text(90, 190 + j * 13, ln, size=10, color="muted", italic=True)
    x0, u, y0, rh = 360, 50, 22, 42
    for v in range(1, 6):
        s.line(x0 + v * u, y0 - 4, x0 + v * u, y0 + 5 * rh - 6, color="light", sw=1)
        s.text(x0 + v * u, y0 + 5 * rh + 8, str(v), size=10, color="muted")
    for i, (name, sc, why) in enumerate(w["fc_rows"]):
        y = y0 + i * rh
        tone = "red" if sc >= 4 else ("orange" if sc == 3 else "green")
        s.text(186, y + 13, _fit(name, 10.5, 170, True), size=10.5, bold=True, anchor="start")
        s.rect(x0, y + 1, sc * u, 16, fill=tone, stroke=tone, rx=3, opacity=0.85)
        s.text(x0 + sc * u + 6, y + 14, "%d" % sc, size=11, bold=True, color=tone, anchor="start")
        s.text(186, y + 31, _fit(why, 9.5, 334), size=9.5, color="muted", anchor="start")
    ax = x0 + 3.4 * u
    s.line(ax, y0 - 10, ax, y0 + 5 * rh - 6, color="blue", sw=1.6, dash="5 3")
    s.text(ax, y0 - 13, w["fc_avg"], size=10, bold=True, color="blue")
    s.text(186, y0 + 5 * rh + 8, _fit(w["fc_scale"], 9.5, 200), size=9.5, color="muted", italic=True, anchor="start")
    s.box(10, 254, 620, 36, w["fc_ksf"], tone="green", size=10.5, pad=14)
    return s.render()


def ex_ff_subs(L):
    """Case: substitutes; fast casual grows faster, keeps the young diners and satisfies more than fast food."""
    w = W[L]
    s = Svg(640, 304, w["sb_desc"])
    # growth, 2014
    s.text(150, 18, w["sb_g"], size=11, bold=True)
    base, k = 128, 8.2
    for i, (lab, v, val, tone) in enumerate(zip(w["sb_gl"], (10.5, 6.1), w["sb_gv"], ("green", "orange"))):
        x = 70 + i * 110
        s.rect(x, base - v * k, 60, v * k, fill=tone, stroke=tone, rx=2, opacity=0.85)
        s.text(x + 30, base - v * k - 5, val, size=10.5, bold=True, color=tone)
        s.text(x + 30, base + 14, lab, size=10, color="muted")
    s.line(50, base, 270, base, color="muted")
    # young visits, diverging
    s.text(150, 172, w["sb_v"], size=11, bold=True)
    ax, k2 = 190, 8
    for i, (lab, v, val, tone) in enumerate(zip(w["sb_vl"], (2.3, -12.9), w["sb_vv"], ("green", "red"))):
        y = 184 + i * 30
        x = ax if v > 0 else ax + v * k2
        s.rect(x, y, abs(v) * k2, 20, fill=tone, stroke=tone, rx=2, opacity=0.85)
        s.text(ax + v * k2 + (6 if v > 0 else -6), y + 14, val, size=10.5, bold=True, color=tone, anchor="start" if v > 0 else "end")
        s.text(ax + 8 if v < 0 else ax - 8, y + 14, lab, size=10, color="muted", anchor="start" if v < 0 else "end")
    s.line(ax, 180, ax, 238, color="muted", sw=1.2)
    # satisfaction
    s.text(475, 18, w["sb_s"], size=11, bold=True)
    data = [("Chipotle", 83, "green"), ("Panera", 80, "green"), ("Subway", 77, "grey"), ("Wendy's", 73, "grey"),
            ("Burger King", 72, "grey"), ("McDonald's", 67, "red")]
    x0, kk = 412, 1.7
    for i, (n, v, tone) in enumerate(data):
        y = 32 + i * 30
        col_ = {"green": C["green"], "grey": C["line"], "red": C["red"]}[tone]
        s.text(x0 - 8, y + 14, n, size=10.5, anchor="end", bold=n == "McDonald's")
        s.rect(x0, y + 2, v * kk, 18, fill=col_, stroke=col_, rx=2, opacity=0.85)
        s.text(x0 + v * kk + 6, y + 15, str(v), size=10.5, bold=True, color="red" if tone == "red" else ("green" if tone == "green" else "fg"),
               anchor="start")
    s.legend(x0, 222, [("green", w["sb_leg"][0]), ("grey", w["sb_leg"][1])], size=10)
    s.box(20, 250, 600, 50, w["sb_note"], tone="blue", size=10.5, pad=20)
    return s.render()


def ex_ff_rivalry(L):
    """Case: rivalry; concentration of the US burger chains with CR4 and HHI, and why the Burger King and Tim Hortons deal leaves it unchanged."""
    w = W[L]
    s = Svg(640, 232, w["rv_desc"])
    s.text(20, 18, w["rv_t"], size=11, bold=True, anchor="start")
    k, x, y = 6, 20, 28
    fills = [(C["blue"], "#ffffff"), (C["blue_s"], C["fg"]), (C["purple_s"], C["fg"]), (C["orange_s"], C["fg"]), (C["grey"], C["muted"])]
    for lab, v, (f, tc) in zip(w["rv_seg"], (47, 12, 12, 6, 23), fills):
        s.rect(x, y, k * v, 36, fill=f, stroke="white", rx=3, sw=1.5)
        s.text(x + k * v / 2, y + 18, lab, size=10, bold=True, color=tc, valign="middle")
        x += k * v
    s.text(20, 86, w["rv_cr"], size=11, anchor="start")
    s.text(20, 106, w["rv_hhi"], size=11, anchor="start")
    s.box(20, 122, 296, 100, w["rv_b1"][1], title=w["rv_b1"][0], tone="blue", size=10.5, title_size=11)
    s.box(326, 122, 294, 100, w["rv_b2"][1], title=w["rv_b2"][0], tone="orange", size=10.5, title_size=11)
    return s.render()


def ex_ff_suppliers(L):
    """Case: supplier power checked driver by driver; low, although beef prices rose (a PESTEL factor)."""
    w = W[L]
    s = Svg(640, 314, w["su_desc"])
    s.text(20, 18, w["su_t"], size=11, bold=True, anchor="start")
    for i, (q, a) in enumerate(w["su_rows"]):
        y = 28 + i * 44
        s.line(20, y + 40, 620, y + 40, color="light", sw=1)
        s.text(20, y + 22, _fit(q, 10.5, 196, True), size=10.5, bold=True, anchor="start")
        for j, ln in enumerate(_wrap2(a, 10.5, 318)):
            s.text(224, y + 15 + j * 14, ln, size=10.5, anchor="start")
        s.pill(574, y + 10, w["su_low"], tone="green", size=10, anchor="middle")
    s.box(20, 212, 200, 92, w["su_v"][1], title=w["su_v"][0], tone="green", size=10.5, title_size=11)
    s.box(232, 212, 388, 92, w["su_w"][1], title=w["su_w"][0], tone="orange", size=10, title_size=11, pad=16)
    return s.render()


# ================================================================== 3.4 Porter's Diamond
W["en"].update(dict(
    df_desc="Description: Porter's Diamond as a template: factor conditions, demand conditions, related and supporting industries, and firm "
            "strategy, structure and rivalry around one place, linked by double arrows; government and chance act from outside; right, what a "
            "firm gains inside a cluster.",
    df_v=dict(riv=("Strategy, structure, rivalry", "strong rivalry at home forces constant improvement"),
              fac=("Factor conditions", "advanced, specialised inputs: skills, research, infrastructure, not cheap labour"),
              dem=("Demand conditions", "demanding home buyers who anticipate what the world will want"),
              rel=("Related and supporting", "competitive suppliers and complementary industries nearby")),
    df_gov=("Government", "acts on the four: education, standards, infrastructure"),
    df_cha=("Chance", "shocks open or close windows: crises, booms, inventions"),
    df_c="the place: one country or region, one industry",
    df_sys=["↔ the four reinforce", "each other: a system"],
    df_r="Why a cluster pays",
    df_gain=[("Productivity", "specialised suppliers, workers, data and infrastructure are close"),
             ("Innovation", "research centres and rivals next door force novelty"),
             ("New firms", "suppliers, banks and know-how make starting cheaper")],
    df_cl=("Cluster", "firms, suppliers and institutions of one activity in one place: where the four determinants meet"),
    dc_desc="Description: a schematic map of the Castellón tile cluster, not to scale: the coast and the port on the right; Castelló with "
            "the university and the Institute of Ceramic Technology; tile makers around l'Alcora, Onda and Vila-real, with frit and glaze makers "
            "among them; arrows show home demand from builders across Spain and exports through the port. Right, what each vertex of the "
            "Diamond finds there, and the evidence of the advantage.",
    dc_sea="Mediterranean",
    dc_port="port",
    dc_itc="ITC and university",
    dc_home="home demand: builders across Spain",
    dc_exp="exports",
    dc_note="schematic map, not to scale",
    dc_r="Four vertices, one place",
    dc_v=[("sq", "Rivalry", "dozens of family tile makers in a few neighbouring towns"),
          ("dia", "Related industries", "world-leading frit, glaze and colour makers next door"),
          ("star", "Factor conditions", "the ITC and the university: research and skilled workers"),
          ("arr", "Demand conditions", "a home market that tiles floors and walls; demanding builders")],
    dc_ev=("Evidence", "over 90% of Spain's tile output comes from the province"),
    dl_desc="Description: a loop of five boxes around the Castellón cluster: rivalry among tile makers creates demand for new glazes; frit and glaze "
            "makers invest in research; new techniques and skilled people spread to every maker; better tiles win abroad and draw new firms, which "
            "feeds rivalry again.",
    dl_c="Castellón: each vertex feeds the next",
    dl_n=[("Rivalry", "many family tile makers a few kilometres apart compete on design and cost"),
          ("Demand on suppliers", "every maker asks for new glazes, colours and designs each season"),
          ("Related industries", "frit and glaze makers invest in R&D with the ITC and now sell worldwide"),
          ("Factor conditions", "new techniques, such as digital printing of designs, and skilled people spread fast"),
          ("Exports and new firms", "better tiles win buyers abroad; growth draws more firms and workers")],
    ds_desc="Description: a diamond-shaped radar scoring two locations for a tile plant from 1 to 5: Castellón scores factor conditions 4, demand 3, "
            "related industries 5 and rivalry 5, average 4.25; a low-wage site scores 2, 2, 1 and 1, average 1.5.",
    ds_ax=dict(riv="Strategy, structure, rivalry", dem="Demand", rel="Related and supporting industries", fac="Factor conditions"),
    ds_leg=["Castellón", "a low-wage site"],
    ds_b=[("Score each vertex 1 to 5", "with evidence; the scores here are an analyst's judgement"),
          ("Castellón", "(4 + 3 + 5 + 5) / 4 = **4.25**; weakest vertex: home demand, so its firms export"),
          ("A low-wage site", "(2 + 2 + 1 + 1) / 4 = **1.5**: cheap labour lifts one basic input; the system is missing")],
))
W["es"].update(dict(
    df_desc="Descripción: el Diamante de Porter como plantilla: condiciones de los factores, condiciones de la demanda, sectores relacionados y de "
            "apoyo, y estrategia, estructura y rivalidad en torno a un lugar, unidos por flechas dobles; el gobierno y el azar actúan desde fuera; "
            "a la derecha, lo que gana una empresa dentro de un clúster.",
    df_v=dict(riv=("Estrategia, estructura, rivalidad", "una fuerte rivalidad interna obliga a mejorar sin parar"),
              fac=("Condiciones de los factores", "insumos avanzados y especializados: talento, investigación, infraestructuras; no mano de obra barata"),
              dem=("Condiciones de la demanda", "compradores nacionales exigentes que anticipan lo que querrá el mundo"),
              rel=("Sectores relacionados y de apoyo", "proveedores competitivos y sectores complementarios cerca")),
    df_gov=("Gobierno", "actúa sobre los cuatro: educación, normas, infraestructuras"),
    df_cha=("Azar", "sucesos que abren o cierran ventanas: crisis, auges, inventos"),
    df_c="el lugar: un país o una región, un sector",
    df_sys=["↔ los cuatro se refuerzan", "entre sí: un sistema"],
    df_r="Por qué compensa un clúster",
    df_gain=[("Productividad", "proveedores especializados, trabajadores, información e infraestructuras cerca"),
             ("Innovación", "los centros de investigación y los rivales de al lado obligan a innovar"),
             ("Nuevas empresas", "proveedores, bancos y conocimiento abaratan empezar")],
    df_cl=("Clúster", "empresas, proveedores e instituciones de una actividad en un lugar: donde se juntan los cuatro determinantes"),
    dc_desc="Descripción: un mapa esquemático del clúster de la baldosa de Castellón, no a escala: la costa y el puerto a la derecha; "
            "Castelló con la universidad y el Instituto de Tecnología Cerámica; fabricantes de baldosas en torno a l'Alcora, Onda y Vila-real, "
            "con fabricantes de fritas y esmaltes entre ellos; flechas para la demanda nacional de los constructores de toda España y la "
            "exportación por el puerto. A la derecha, lo que cada vértice del Diamante encuentra allí y la evidencia de la ventaja.",
    dc_sea="Mediterráneo",
    dc_port="puerto",
    dc_itc="ITC y universidad",
    dc_home="demanda nacional: constructores de toda España",
    dc_exp="exportación",
    dc_note="mapa esquemático, no a escala",
    dc_r="Cuatro vértices, un lugar",
    dc_v=[("sq", "Rivalidad", "decenas de fabricantes familiares en pocos municipios vecinos"),
          ("dia", "Sectores relacionados", "fabricantes de fritas, esmaltes y colores líderes mundiales al lado"),
          ("star", "Condiciones de los factores", "el ITC y la universidad: investigación y trabajadores cualificados"),
          ("arr", "Condiciones de la demanda", "un mercado nacional que alicata suelos y paredes; constructores exigentes")],
    dc_ev=("Evidencia", "más del 90% de la baldosa española sale de la provincia"),
    dl_desc="Descripción: un ciclo de cinco cajas en torno al clúster de Castellón: la rivalidad entre fabricantes crea demanda de nuevos esmaltes; "
            "los fabricantes de fritas y esmaltes invierten en investigación; las nuevas técnicas y el personal cualificado llegan a todos los "
            "fabricantes; las mejores baldosas ganan fuera y atraen nuevas empresas, lo que alimenta de nuevo la rivalidad.",
    dl_c="Castellón: cada vértice alimenta al siguiente",
    dl_n=[("Rivalidad", "muchos fabricantes familiares a pocos kilómetros compiten en diseño y coste"),
          ("Demanda a los proveedores", "cada fabricante pide nuevos esmaltes, colores y diseños cada temporada"),
          ("Sectores relacionados", "los fabricantes de fritas y esmaltes invierten en I+D con el ITC y ya venden en todo el mundo"),
          ("Condiciones de los factores", "las nuevas técnicas, como la impresión digital de diseños, y el personal cualificado se difunden rápido"),
          ("Exportación y nuevas empresas", "las mejores baldosas ganan clientes fuera; el crecimiento atrae más empresas y trabajadores")],
    ds_desc="Descripción: un radar en forma de rombo que puntúa de 1 a 5 dos ubicaciones para una fábrica de baldosas: Castellón puntúa factores 4, "
            "demanda 3, sectores relacionados 5 y rivalidad 5, media 4,25; un lugar de salarios bajos puntúa 2, 2, 1 y 1, media 1,5.",
    ds_ax=dict(riv="Estrategia, estructura, rivalidad", dem="Demanda", rel="Sectores relacionados y de apoyo", fac="Factores"),
    ds_leg=["Castellón", "un lugar de salarios bajos"],
    ds_b=[("Puntúa cada vértice de 1 a 5", "con evidencia; aquí las notas son el juicio de un analista"),
          ("Castellón", "(4 + 3 + 5 + 5) / 4 = **4,25**; vértice más débil: la demanda nacional, por eso sus empresas exportan"),
          ("Un lugar de salarios bajos", "(2 + 2 + 1 + 1) / 4 = **1,5**: la mano de obra barata mejora un insumo básico; falta el sistema")],
))

_DIA = dict(riv=(134, 10, 186, 74), fac=(6, 130, 162, 82), dem=(282, 130, 162, 82), rel=(134, 258, 186, 76))


def _diamond(s, w, verts, gov, cha, centre, csize=9.5, vsize=10):
    for k, (x, y, bw, bh) in _DIA.items():
        s.box(x, y, bw, bh, verts[k][1], title=verts[k][0], tone="blue", size=vsize, title_size=10.5, pad=6)
    s.circle(225, 171, 46, tone="solid_orange", text=centre, size=csize, bold=True)
    for (x1, y1), (x2, y2) in [((185, 85), (110, 129)), ((265, 85), (340, 129)), ((110, 213), (185, 257)), ((340, 213), (265, 257))]:
        s.arrow(x1, y1, x2, y2, color="blue", sw=1.6, head="both")
    s.box(6, 10, 106, 74, gov[1], title=gov[0], tone="dashed", size=9.5, title_size=10.5, pad=6)
    s.box(6, 258, 106, 76, cha[1], title=cha[0], tone="dashed", size=9.5, title_size=10.5, pad=6)
    s.arrow(114, 47, 132, 47, color="muted", sw=1.3, dash="3 3")
    s.arrow(114, 296, 132, 296, color="muted", sw=1.3, dash="3 3")


def fig_diamond_frame(L):
    """The framework: the four determinants, government and chance, and why a cluster pays; no place named."""
    w = W[L]
    s = Svg(640, 340, w["df_desc"])
    _diamond(s, w, w["df_v"], w["df_gov"], w["df_cha"], w["df_c"])
    s.text(328, 40, w["df_sys"][0], size=10, color="blue", italic=True, anchor="start")
    s.text(328, 54, w["df_sys"][1], size=10, color="blue", italic=True, anchor="start")
    rx = 466
    s.text(rx + 82, 16, w["df_r"], size=11.5, bold=True)
    for i, (t, d) in enumerate(w["df_gain"]):
        s.box(rx, 26 + i * 72, 164, 64, d, title=t, tone="green", size=10, title_size=11)
    s.box(rx, 244, 164, 90, w["df_cl"][1], title=w["df_cl"][0], tone="solid_blue", size=10, title_size=11)
    return s.render()


def _sym(s, kind, x, y, k=1.0):
    """Map symbols: sq a tile maker, dia a frit and glaze maker, star the research institute, arr demand."""
    if kind == "sq":
        s.rect(x - 4 * k, y - 4 * k, 8 * k, 8 * k, fill="orange", stroke="orange", rx=1)
    elif kind == "dia":
        s.polygon([(x, y - 6 * k), (x + 6 * k, y), (x, y + 6 * k), (x - 6 * k, y)], fill=C["purple"], stroke=C["purple"])
    elif kind == "star":
        pts = []
        for i in range(10):
            r = (9 if i % 2 == 0 else 4) * k
            a = math.radians(-90 + 36 * i)
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
        s.polygon(pts, fill=C["blue"], stroke=C["blue"])
    else:
        s.arrow(x + 8 * k, y, x - 8 * k, y, color="green", sw=2)


def ex_diamond_case(L):
    """Case: the four vertices found in one place, drawn as a schematic map of the Castellón cluster (not the framework's rhombus):
    tile makers, frit and glaze makers, the research institute, home demand and the port."""
    w = W[L]
    s = Svg(640, 330, w["dc_desc"])
    s.rect(10, 10, 410, 312, fill="white", stroke="light", rx=6)
    coast = [(352, 10), (350, 64), (346, 124), (336, 190), (320, 258), (306, 322)]
    s.polygon(coast + [(420, 322), (420, 10)], fill=C["blue_s"], stroke=C["blue_s"])
    s.path("M" + " L".join("%s,%s" % p for p in coast), color="blue", sw=1.4)
    s.vtext(404, 238, w["dc_sea"], size=10.5, color="blue", bold=False)
    towns = {"Castelló": (286, 112), "l'Alcora": (132, 78), "Onda": (104, 214), "Vila-real": (236, 210)}
    ring = [(-26, 4), (-12, 18), (12, 16), (28, 4), (0, 30)]
    makers = {"l'Alcora": ring, "Onda": ring, "Vila-real": ring, "Castelló": [(-24, 16)]}
    for tw, offs in makers.items():
        x, y = towns[tw]
        for dx, dy in offs:
            _sym(s, "sq", x + dx, y + dy)
    for x, y in ((172, 104), (58, 228), (146, 230), (194, 194), (262, 168)):
        _sym(s, "dia", x, y)
    for tw, (x, y) in towns.items():
        s.circle(x, y, 4.5, fill=C["fg"], stroke=C["fg"])
        s.text(x, y - 10, tw, size=11, bold=True)
    _sym(s, "star", 290, 74)
    s.text(290, 58, w["dc_itc"], size=10, bold=True, color="blue")
    s.circle(346, 128, 6, fill=C["white"], stroke=C["fg"], sw=1.6)
    s.text(334, 150, w["dc_port"], size=10, color="fg", anchor="end", bold=True)
    s.arrow(354, 132, 392, 160, color="green", sw=1.8)
    s.text(354, 180, w["dc_exp"], size=10, bold=True, color="green", anchor="start")
    s.arrow(76, 150, 18, 150, color="green", sw=1.8)
    for j, ln in enumerate(w["dc_home"].split(": ", 1)):
        s.text(20, 126 + j * 12, _fit(ln + (":" if j == 0 else ""), 10, 190, True), size=10, bold=True, color="green", anchor="start")
    s.text(18, 314, w["dc_note"], size=9.5, color="muted", italic=True, anchor="start")
    rx = 432
    s.text(rx + 99, 18, w["dc_r"], size=11.5, bold=True)
    for i, (k, t, d) in enumerate(w["dc_v"]):
        y = 28 + i * 60
        s.rect(rx, y, 198, 54, fill="grey", stroke="line", rx=6)
        _sym(s, k, rx + 15, y + 16, 1.2)
        s.text(rx + 30, y + 20, _fit(t, 10.5, 162, True), size=10.5, bold=True, anchor="start")
        for j, ln in enumerate(_wrap2(d, 9.5, 184)):
            s.text(rx + 8, y + 35 + j * 12, ln, size=9.5, color="fg", anchor="start")
    s.box(rx, 272, 198, 50, w["dc_ev"][1], title=w["dc_ev"][0], tone="solid_blue", size=10, title_size=10.5, pad=6)
    return s.render()


def ex_diamond_loop(L):
    """Case: the four vertices as a self-reinforcing loop in Castellón."""
    w = W[L]
    s = Svg(640, 300, w["dl_desc"])
    cx, cy, rx, ry, bw, bh = 320, 150, 212, 100, 178, 68
    cs = []
    for i, (t, d) in enumerate(w["dl_n"]):
        a = math.radians(-90 + 72 * i)
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        px = min(max(px, bw / 2 + 6), 640 - bw / 2 - 6)
        py = min(max(py, bh / 2 + 6), 300 - bh / 2 - 6)
        s.box(px - bw / 2, py - bh / 2, bw, bh, d, title=t, tone="blue" if i != 4 else "green", size=9.5, title_size=10.5, pad=6)
        cs.append((px, py))
    for i in range(5):
        (x1, y1), (x2, y2) = cs[i], cs[(i + 1) % 5]
        # leave and enter each box at its border
        def edge(x, y, tx, ty):
            dx, dy = tx - x, ty - y
            k = min((bw / 2 + 3) / abs(dx) if dx else 1e9, (bh / 2 + 3) / abs(dy) if dy else 1e9)
            return x + dx * k, y + dy * k
        ax, ay = edge(x1, y1, x2, y2)
        bx, by = edge(x2, y2, x1, y1)
        s.arrow(ax, ay, bx, by, color="orange", sw=1.6, curve=-10)
    s.circle(cx, cy, 44, tone="solid_orange", text=w["dl_c"], size=9.5, bold=True)
    return s.render()


def ex_diamond_score(L):
    """Case: Castellón against a low-wage site, each vertex scored 1 to 5."""
    w = W[L]
    s = Svg(640, 300, w["ds_desc"])
    cx, cy, u = 236, 150, 21
    axes = {"riv": (0, -1), "dem": (1, 0), "rel": (0, 1), "fac": (-1, 0)}
    for lvl in range(1, 6):
        s.polygon([(cx + dx * u * lvl, cy + dy * u * lvl) for dx, dy in axes.values()], fill="white", stroke=C["light"], sw=1)
    for dx, dy in axes.values():
        s.line(cx, cy, cx + dx * u * 5, cy + dy * u * 5, color="light", sw=1)
    cas = {"riv": 5, "dem": 3, "rel": 5, "fac": 4}
    low = {"riv": 1, "dem": 2, "rel": 1, "fac": 2}
    s.raw('<polygon points="%s" fill="%s" fill-opacity="0.75" stroke="%s" stroke-width="1.8"/>' % (
        " ".join("%.1f,%.1f" % (cx + dx * u * cas[a], cy + dy * u * cas[a]) for a, (dx, dy) in axes.items()), C["blue_s"], C["blue"]))
    s.raw('<polygon points="%s" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="5 3"/>' % (
        " ".join("%.1f,%.1f" % (cx + dx * u * low[a], cy + dy * u * low[a]) for a, (dx, dy) in axes.items()), C["orange"]))
    for a, (dx, dy) in axes.items():
        s.circle(cx + dx * u * cas[a], cy + dy * u * cas[a], 4, tone="solid_blue")
        s.circle(cx + dx * u * low[a], cy + dy * u * low[a], 3.5, tone="solid_orange")
    ax = w["ds_ax"]
    s.text(cx, 30, "%s: 5 / 1" % ax["riv"], size=10.5, bold=True)
    s.text(cx, 282, "%s: 5 / 1" % ax["rel"], size=10.5, bold=True)
    s.text(cx + u * 5 + 8, cy - 3, ax["dem"], size=10.5, bold=True, anchor="start")
    s.text(cx + u * 5 + 8, cy + 11, "3 / 2", size=10.5, bold=True, anchor="start")
    s.text(cx - u * 5 - 8, cy - 3, ax["fac"], size=10.5, bold=True, anchor="end")
    s.text(cx - u * 5 - 8, cy + 11, "4 / 2", size=10.5, bold=True, anchor="end")
    s.rect(420, 262, 12, 12, fill="blue_s", stroke="blue", rx=2)
    s.text(438, 272, w["ds_leg"][0], size=10, color="muted", anchor="start")
    s.line(420, 288, 432, 288, color="orange", sw=1.8, dash="5 3")
    s.text(438, 292, w["ds_leg"][1], size=10, color="muted", anchor="start")
    for i, ((t, d), tone) in enumerate(zip(w["ds_b"], ("white", "blue", "orange"))):
        s.box(420, 12 + i * 82, 210, 74, d, title=t, tone=tone, size=10.5, title_size=11)
    return s.render()


# ================================================================== 3.5 strategic groups and competitor analysis
W["en"].update(dict(
    gf_desc="Description: left, a strategic group map as a template: three groups of firms on two strategic dimensions, a dashed mobility barrier "
            "that a move must cross and an empty space; right, Porter's competitor analysis: goals, strategy, assumptions and capabilities give the "
            "rival's response profile; bottom, the competitive intelligence loop.",
    gf_x="Strategic dimension 1 (e.g. price)", gf_y="Strategic dimension 2 (e.g. menu, scope)",
    gf_g=["Group A", "Group B", "Group C"], gf_in="rivalry is fiercest inside a group",
    gf_bar="mobility barrier", gf_empty=["empty space:", "opportunity", "or trap?"],
    gf_ca="Competitor analysis (Porter)",
    gf_comp=[("Future goals", "what drives it"), ("Current strategy", "how it competes today"), ("Assumptions", "what it believes"),
             ("Capabilities", "strengths, weaknesses")],
    gf_resp=("Response profile", "Satisfied?\nNext move?\nWeak spot?\nWhat provokes it?"),
    gf_loop=[("Collect", "public signals only"), ("Interpret", "with the four components"), ("Anticipate", "the rival's next move"),
             ("Act", "first, and ethically")],
    gm_desc="Description: strategic group map of US restaurants in 2015 on price per meal and menu breadth: broad-menu fast food (McDonald's, Burger "
            "King, Wendy's, Taco Bell), focused value chains (Subway, Dunkin' Donuts), fast casual (Chipotle, Panera) and premium burgers (Five Guys, "
            "Shake Shack); a dashed mobility barrier separates low-price from higher-price groups.",
    gm_x="Price per meal", gm_xt=["low", "medium", "high"], gm_y="Menu breadth", gm_yt=["broad", "focused"],
    gm_g=[("Broad-menu fast food", "McDonald's, Burger King,\nWendy's, Taco Bell"), ("Focused value chains", "Subway, Dunkin' Donuts"),
          ("Fast casual", "Chipotle, Panera"), ("Premium burgers", "Five Guys, Shake Shack")],
    gm_menu="McDonald's menu: 121 items\n(33 in 1990)",
    gm_move="its tries: Angus burger,\nBuild Your Own",
    gm_r=[("Rivalry", "fiercest inside the blue group: same diners, same weapons, constant promotions"),
          ("Mobility barrier", "higher-price groups need credibility on food and made-to-order kitchens"),
          ("Stuck between groups", "a 121-item menu slows service but earns no premium: ground lost on every front")],
    gb_desc="Description: McDonald's group on the left and the premium-burger group on the right, separated by a wall of three barriers: credibility, "
            "operations, cost and channel, each with case numbers; below, the two ways out.",
    gb_l=("Broad-menu fast food", "McDonald's"), gb_r=("Premium burgers", "Five Guys, Shake Shack"),
    gb_b=[("Credibility", "diners would not pay $4–5 for an Angus burger beside the Dollar Menu; dropped in 2013 after four years"),
          ("Operations", "a Build Your Own burger takes 7–8 minutes; the drive-through averages 189 seconds"),
          ("Cost and channel", "about $100,000 per store, in-store only, while two-thirds of sales go through the drive-through")],
    gb_so="**So what**: win inside the group (speed, a simpler menu, all-day breakfast) or cross with a separate brand and kitchen; a half-step "
          "does neither.",
    gk_desc="Description: Burger King's public signals from 2010 to 2015 on a timeline, each read as one of Porter's four components: 3G "
            "Capital buys it (future goals), it merges with Tim Hortons (capabilities), it attacks with nugget promotions (current strategy), it "
            "offers a McWhopper (assumptions, inferred); below, the response profile they add up to and what it means for McDonald's.",
    gk_t="Public signals, and the component each one reveals",
    gk_ev=[("2010", "3G Capital buys Burger King", "Future goals", "margins and global growth for its owner, 3G (51%)"),
           ("2014", "merges with Tim Hortons; tax base in Canada", "Capabilities", "scale, lean costs, tax savings of up to $1.2bn to 2018"),
           ("2015", "aggressive nugget promotions", "Current strategy", "a simple menu, limited-time offers, attacks on core items"),
           ("2015", "the “McWhopper” peace offer", "Assumptions (inferred)", "the challenger wins any duel; simple beats 121 items")],
    gk_rp="Response profile",
    gk_q=[("Satisfied?", "no: it is gaining on McDonald's"), ("Next move", "more promotions and stunts"),
          ("Weak spot", "satisfaction 72, friendliness last"), ("Provoked by", "a price cut on its core items")],
    gk_so="**So what for McDonald's**: expect Burger King to match any price cut at once; compete where it is weak, on speed and food people "
          "trust, not on promotions alone.",
))
W["es"].update(dict(
    gf_desc="Descripción: a la izquierda, un mapa de grupos estratégicos como plantilla: tres grupos de empresas en dos dimensiones estratégicas, una "
            "barrera de movilidad discontinua que un movimiento debe cruzar y un espacio vacío; a la derecha, el análisis de la competencia de "
            "Porter: objetivos, estrategia, supuestos y capacidades dan el perfil de respuesta del rival; abajo, el ciclo de la inteligencia competitiva.",
    gf_x="Dimensión estratégica 1 (p. ej., precio)", gf_y="Dimensión estratégica 2 (p. ej., carta, ámbito)",
    gf_g=["Grupo A", "Grupo B", "Grupo C"], gf_in="la rivalidad es máxima dentro de un grupo",
    gf_bar="barrera de movilidad", gf_empty=["espacio vacío:", "¿oportunidad", "o trampa?"],
    gf_ca="Análisis de la competencia (Porter)",
    gf_comp=[("Objetivos futuros", "qué le mueve"), ("Estrategia actual", "cómo compite hoy"), ("Supuestos", "qué cree"),
             ("Capacidades", "fortalezas, debilidades")],
    gf_resp=("Perfil de respuesta", "¿Satisfecho?\n¿Próximo paso?\n¿Punto débil?\n¿Qué le provoca?"),
    gf_loop=[("Recoger", "solo señales públicas"), ("Interpretar", "con los cuatro componentes"), ("Anticipar", "el próximo paso del rival"),
             ("Actuar", "antes, y con ética")],
    gm_desc="Descripción: mapa de grupos estratégicos de la restauración en EE. UU. en 2015 según el precio por comida y la amplitud de la carta: "
            "comida rápida de carta amplia (McDonald's, Burger King, Wendy's, Taco Bell), cadenas económicas especializadas (Subway, Dunkin' Donuts), "
            "fast casual (Chipotle, Panera) y hamburguesa gourmet (Five Guys, Shake Shack); una barrera de movilidad discontinua separa los grupos "
            "baratos de los más caros.",
    gm_x="Precio por comida", gm_xt=["bajo", "medio", "alto"], gm_y="Amplitud de la carta", gm_yt=["amplia", "corta"],
    gm_g=[("Comida rápida de carta amplia", "McDonald's, Burger King,\nWendy's, Taco Bell"), ("Económicas especializadas", "Subway, Dunkin' Donuts"),
          ("Fast casual", "Chipotle, Panera"), ("Hamburguesa gourmet", "Five Guys, Shake Shack")],
    gm_menu="Carta de McDonald's: 121\nproductos (33 en 1990)",
    gm_move="sus intentos: Angus,\nBuild Your Own",
    gm_r=[("Rivalidad", "máxima dentro del grupo azul: mismos clientes, mismas armas, promociones constantes"),
          ("Barrera de movilidad", "los grupos más caros exigen credibilidad en la comida y cocinas que preparen al momento"),
          ("Entre dos grupos", "una carta de 121 productos ralentiza el servicio sin ganar sobreprecio: pierde terreno en todos los frentes")],
    gb_desc="Descripción: el grupo de McDonald's a la izquierda y el de la hamburguesa gourmet a la derecha, separados por un muro de tres barreras: "
            "credibilidad, operaciones, coste y canal, cada una con cifras del caso; debajo, las dos salidas.",
    gb_l=("Comida rápida de carta amplia", "McDonald's"), gb_r=("Hamburguesa gourmet", "Five Guys, Shake Shack"),
    gb_b=[("Credibilidad", "el cliente no pagaba 4–5 $ por una hamburguesa Angus junto al Dollar Menu; retirada en 2013 tras cuatro años"),
          ("Operaciones", "una hamburguesa Build Your Own tarda 7–8 minutos; el autoservicio en coche tarda 189 segundos de media"),
          ("Coste y canal", "unos 100.000 $ por local y solo en sala, cuando dos tercios de las ventas pasan por el autoservicio en coche")],
    gb_so="**Por tanto**: ganar dentro del grupo (rapidez, carta más simple, desayuno todo el día) o cruzar con una marca y una cocina aparte; un "
          "paso a medias no logra ninguna de las dos cosas.",
    gk_desc="Descripción: las señales públicas de Burger King entre 2010 y 2015 en una línea de tiempo, cada una leída como uno de los cuatro "
            "componentes de Porter: 3G Capital la compra (objetivos futuros), se fusiona con Tim Hortons (capacidades), ataca con promociones de "
            "nuggets (estrategia actual), ofrece una McWhopper (supuestos, deducidos); debajo, el perfil de respuesta que suman y lo que implica "
            "para McDonald's.",
    gk_t="Señales públicas y el componente que revela cada una",
    gk_ev=[("2010", "3G Capital compra Burger King", "Objetivos futuros", "margen y crecimiento global para su dueño, 3G (51%)"),
           ("2014", "se fusiona con Tim Hortons; sede fiscal en Canadá", "Capacidades", "escala, costes ajustados, ahorro fiscal de hasta 1.200 M$ hasta 2018"),
           ("2015", "promociones agresivas de nuggets", "Estrategia actual", "carta sencilla, ofertas por tiempo limitado, ataques a productos clave"),
           ("2015", "la oferta de paz «McWhopper»", "Supuestos (deducidos)", "el aspirante gana en cualquier duelo; lo simple gana a 121 productos")],
    gk_rp="Perfil de respuesta",
    gk_q=[("¿Satisfecho?", "no: gana terreno a McDonald's"), ("Próximo paso", "más promociones y golpes de efecto"),
          ("Punto débil", "satisfacción 72, último en amabilidad"), ("Le provoca", "una bajada de precio en sus productos clave")],
    gk_so="**Por tanto, para McDonald's**: Burger King igualará al instante cualquier bajada de precio; hay que competir donde es débil, en "
          "rapidez y en comida de confianza, no solo con promociones.",
))


def fig_groups_frame(L):
    """The framework: a schematic strategic group map, Porter's competitor analysis and the intelligence loop; no company."""
    w = W[L]
    s = Svg(640, 326, w["gf_desc"])
    x0, y0, pw, ph = 70, 14, 292, 216
    s.rect(x0, y0, pw, ph, fill="white", stroke="light", rx=4)
    s.arrow(x0, y0 + ph + 10, x0 + pw, y0 + ph + 10, color="muted", sw=1.2)
    s.text(x0 + pw / 2, y0 + ph + 26, _fit(w["gf_x"], 10.5, pw + 20, True), size=10.5, bold=True)
    s.arrow(x0 - 10, y0 + ph, x0 - 10, y0, color="muted", sw=1.2)
    s.vtext(x0 - 22, y0 + ph / 2, w["gf_y"], size=10.5)
    for (gx, gy, rx_, ry_, c), t in zip([(132, 58, 54, 30, "blue"), (140, 180, 52, 28, "purple"), (306, 172, 46, 30, "orange")], w["gf_g"]):
        _ellipse(s, gx, gy, rx_, ry_, C[c + "_s"], C[c])
        s.text(gx, gy - 6, t, size=10.5, bold=True, color=c)
        for dx in (-18, 0, 18):
            s.circle(gx + dx, gy + 10, 4, fill=C[c], stroke=C[c])
    s.text(80, 106, w["gf_in"], size=10, color="red", italic=True, anchor="start")
    s.line(226, 124, 226, 226, color="fg", sw=2, dash="6 4")
    s.text(232, 136, w["gf_bar"], size=10, bold=True, color="blue", anchor="start")
    s.arrow(194, 178, 258, 174, color="blue", sw=1.5)
    _ellipse(s, 300, 58, 44, 32, C["grey"], C["line"], sw=1.2, dash="4 3")
    for i, t in enumerate(w["gf_empty"]):
        s.text(300, 48 + i * 12, t, size=9.5, color="muted", italic=True)
    rx = 392
    s.text(511, 14, w["gf_ca"], size=11, bold=True)
    for i, (t, d) in enumerate(w["gf_comp"]):
        y = 24 + i * 52
        s.box(rx, y, 120, 44, d, title=t, tone="white", size=10, title_size=10.5, pad=5)
        s.arrow(rx + 122, y + 22, rx + 138, y + 22, color="blue", sw=1.3)
    s.box(rx + 140, 24, 98, 200, w["gf_resp"][1], title=w["gf_resp"][0], tone="solid_blue", size=10.5, title_size=11, pad=6)
    s.flow(w["gf_loop"], 20, 274, 610, 44, gap=26, tones=["orange"] * 4, size=10)
    return s.render()


def ex_groups_map(L):
    """Case: the strategic groups of US restaurants in 2015 on price and menu breadth."""
    w = W[L]
    s = Svg(640, 330, w["gm_desc"])
    x0, y0, pw, ph = 100, 12, 352, 250
    s.rect(x0, y0, pw, ph, fill="white", stroke="light", rx=4)
    s.arrow(x0, y0 + ph + 10, x0 + pw, y0 + ph + 10, color="muted", sw=1.2)
    for t, fx in zip(w["gm_xt"], (0.14, 0.5, 0.86)):
        s.text(x0 + fx * pw, y0 + ph + 24, t, size=10, color="muted")
    s.text(x0 + pw / 2, y0 + ph + 42, w["gm_x"], size=11, bold=True)
    s.arrow(x0 - 10, y0 + ph, x0 - 10, y0, color="muted", sw=1.2)
    s.vtext(x0 - 62, y0 + ph / 2, w["gm_y"], size=11)
    for t, fy in zip(w["gm_yt"], (0.88, 0.12)):
        s.text(x0 - 16, y0 + (1 - fy) * ph + 4, t, size=10, color="muted", anchor="end")
    pos = [(0.26, 0.82, 92, 40, "blue"), (0.22, 0.18, 82, 28, "green"), (0.75, 0.56, 68, 28, "purple"), (0.77, 0.17, 72, 28, "orange")]
    for (fx, fy, rx_, ry_, c), (t, ex) in zip(pos, w["gm_g"]):
        gx, gy = x0 + fx * pw, y0 + (1 - fy) * ph
        _ellipse(s, gx, gy, rx_, ry_, C[c + "_s"], C[c])
        n = ex.count("\n") + 1
        s.text(gx, gy - 6 * n, _fit(t, 10.5, 2 * rx_ - 6, True), size=10.5, bold=True, color=c)
        s.text(gx, gy - 6 * n + 14, ex, size=10, lh=1.2)
    s.text(180, 112, w["gm_menu"], size=9.5, color="red", italic=True, bold=True, lh=1.2)
    bx = x0 + 0.5 * pw
    s.line(bx, y0 + 8, bx, y0 + ph - 8, color="fg", sw=2, dash="6 4")
    s.arrow(232, 128, 302, 194, color="red", sw=1.5)
    s.text(312, 161, w["gm_move"], size=9.5, color="red", bold=True, anchor="start", lh=1.2)
    for i, ((t, d), tone) in enumerate(zip(w["gm_r"], ("red", "blue", "orange"))):
        s.box(470, 12 + i * 96, 160, 88, d, title=t, tone=tone, size=10, title_size=10.5, pad=7)
    return s.render()


def ex_groups_barrier(L):
    """Case: the three mobility barriers between McDonald's group and the premium-burger group."""
    w = W[L]
    s = Svg(640, 310, w["gb_desc"])
    _ellipse(s, 100, 128, 90, 56, C["blue_s"], C["blue"])
    s.text(100, 124, _fit(w["gb_l"][0], 10.5, 170, True), size=10.5, bold=True, color="blue")
    s.text(100, 140, w["gb_l"][1], size=10.5)
    _ellipse(s, 546, 128, 86, 56, C["orange_s"], C["orange"])
    s.text(546, 124, w["gb_r"][0], size=10.5, bold=True, color="orange")
    s.text(546, 140, w["gb_r"][1], size=10)
    for i, (t, d) in enumerate(w["gb_b"]):
        s.box(212, 10 + i * 80, 228, 74, d, title=t, tone="red", size=10, title_size=10.5, pad=7)
    s.arrow(191, 128, 209, 128, color="red", sw=1.8)
    s.arrow(456, 128, 442, 128, color="muted", sw=1.2, dash="3 3", head="none")
    s.box(10, 254, 620, 48, w["gb_so"], tone="green", size=10.5, pad=20)
    return s.render()


def ex_groups_bk(L):
    """Case: Burger King read through its public signals on a timeline, each tagged with the component it reveals, ending in its
    response profile (not the framework's stack of four boxes)."""
    w = W[L]
    s = Svg(640, 330, w["gk_desc"])
    s.text(10, 14, w["gk_t"], size=11, bold=True, color="muted", anchor="start")
    cw, gap, ty = 146, 12, 96
    s.arrow(10, ty, 630, ty, color="line", sw=2)
    for i, (yr, ev, comp, what) in enumerate(w["gk_ev"]):
        x = 10 + i * (cw + gap)
        cx = x + cw / 2
        s.box(x, 24, cw, 56, ev, title=yr, tone="white", size=10, title_size=11, pad=6)
        s.line(cx, 80, cx, ty - 6, color="muted", sw=1.2)
        s.circle(cx, ty, 6, tone="solid_blue")
        s.arrow(cx, ty + 7, cx, 122, color="blue", sw=1.3)
        s.box(x, 124, cw, 64, what, title=comp, tone="blue", size=10, title_size=10.5, pad=6)
    s.box(10, 200, 108, 62, w["gk_rp"], tone="solid_blue", size=11, bold=True, pad=6)
    for i, (q, a) in enumerate(w["gk_q"]):
        x = 126 + i * 128
        s.box(x, 200, 120, 62, a, title=q, tone="blue", size=10, title_size=10.5, pad=6)
    s.box(10, 272, 620, 50, w["gk_so"], tone="orange", size=10.5, pad=24)
    return s.render()


# ================================================================== 3.6 market sizing
W["en"].update(dict(
    zf_desc="Description: market sizing as a template: top-down from the population to customers to market value, bottom-up from outlets to volume to "
            "market value, both meeting in a triangulation box; below, TAM, SAM and SOM as nested bars and the growth formula.",
    zf_td="Top-down: from demand", zf_bu="Bottom-up: from supply",
    zf_tdb=["Population of the market", "people in the segment", "customers who buy", "market (€ a year)"],
    zf_tdl=["× % in the segment", "× % who buy", "× purchases a year × price"],
    zf_bub=["Outlets or firms", "volume per outlet a day", "units a year", "market (€ a year)"],
    zf_bul=["× volume of each", "× days open", "× average price"],
    zf_tri="Triangulate: a gap under 20–30% makes the number credible",
    zf_bars=[("TAM: all spending on the need", 600, "blue"), ("SAM: what our offer and channels can serve", 360, "orange"),
             ("SOM: the share we can win (or hold)", 150, "green")],
    zf_g="growth: size × (1 + g)ⁿ",
    zt_desc="Description: McDonald's US sales on one scale in billions of dollars: top-down from diners gives 23.2 (22.2 to 24.2 if 11 to 12 "
            "percent of meals), bottom-up from restaurants gives 24.3, a 5 percent gap, so about 24; counting all 320 million Americans instead "
            "of adults would give 29.7, a 22 percent gap that points to the wrong population; below, the two calculations.",
    zt_head="McDonald's US sales in $bn a year: three estimates on one scale",
    zt_lanes=[("Top-down, from diners", "blue"), ("Bottom-up, from restaurants", "orange"), ("Top-down, all 320m Americans", "muted")],
    zt_vals=["$23.2bn", "$24.3bn", "$29.7bn"],
    zt_rng="11–12% of meals",
    zt_gap=["5% gap: credible", "22% gap: wrong population"],
    zt_res="about $24bn",
    zt_rows=[("Top-down", "250m adults × 5 meals a week × 52 × 11.5% at McDonald's × $3.10 = **$23.2bn**"),
             ("Bottom-up", "14,300 restaurants × 1,500 visits a day × 365 × $3.10 = **$24.3bn**")],
    zt_shared="the one shared input: $3.10 a visit = $1.7m ÷ (1,500 × 365)",
    zs_desc="Description: three nested rectangles with areas to scale: the TAM, US quick-service sales in 2015, about 207 billion dollars; "
            "inside it the SAM, the burger chains, about 50 billion; inside that the SOM, McDonald's, about 24 billion, half its SAM; arrows "
            "from the SAM into the rest of the TAM show the moves that widen it: all-day breakfast, coffee, chicken.",
    zs_tam=("TAM ≈ $207bn", "US quick-service sales, 2015"),
    zs_sam=("SAM ≈ $50bn", "burger chains"),
    zs_som=("SOM ≈ $24bn", "McDonald's"),
    zs_mv=["all-day breakfast", "coffee against\nStarbucks (McCafé)", "chicken"],
    zs_scale="areas to scale",
    zs_ratio="SOM ÷ SAM ≈ 49%; SAM ÷ TAM ≈ 24%; SOM ÷ TAM ≈ 12%",
    zs_b1=("For an incumbent", "the SOM is the share it can hold. With about half its SAM already won, more burger share is hard to find"),
    zs_b2=("So: widen the SAM", "move into the rest of the TAM: all-day breakfast (the least saturated meal, launched in October 2015), coffee "
                               "against Starbucks, chicken"),
    zg_desc="Description: US quick-service sales from 183 billion dollars in 2012 to the 224 billion forecast for 2017, 4.1 percent a year; right, "
            "fast casual grows faster and McDonald's like-for-like sales fall.",
    zg_t="US quick-service sales ($bn)",
    zg_leg=["from the case (Mintel)", "computed at 4.1% a year"],
    zg_r=[("Growth rate (CAGR)", "(224 / 183)^(1/5) − 1 = **4.1% a year**"), ("Inside the market, 2014", "fast casual **+10.5%**, fast food +6.1%"),
          ("Premium burgers, 2008–13", "grew **10× faster** than fast food"), ("McDonald's, 2014", "first fall in like-for-like sales since **2002**"),
          ("So", "a growing market, a **shrinking slice**")],
))
W["es"].update(dict(
    zf_desc="Descripción: el tamaño de mercado como plantilla: de arriba abajo, de la población a los clientes y al valor del mercado; de abajo "
            "arriba, de los puntos de venta al volumen y al valor del mercado; las dos vías se encuentran en una caja de triangulación; debajo, TAM, "
            "SAM y SOM como barras anidadas y la fórmula del crecimiento.",
    zf_td="Top-down: desde la demanda", zf_bu="Bottom-up: desde la oferta",
    zf_tdb=["Población del mercado", "personas en el segmento", "clientes que compran", "mercado (€ al año)"],
    zf_tdl=["× % en el segmento", "× % que compra", "× compras al año × precio"],
    zf_bub=["Puntos de venta o empresas", "volumen por punto al día", "unidades al año", "mercado (€ al año)"],
    zf_bul=["× volumen de cada uno", "× días de apertura", "× precio medio"],
    zf_tri="Triangula: una diferencia inferior al 20–30% hace creíble la cifra",
    zf_bars=[("TAM: todo el gasto en la necesidad", 600, "blue"), ("SAM: lo que nuestra oferta y canales pueden atender", 380, "orange"),
             ("SOM: la cuota que podemos ganar (o mantener)", 150, "green")],
    zf_g="crecimiento: tamaño × (1 + g)ⁿ",
    zt_desc="Descripción: las ventas de McDonald's en EE. UU. en una sola escala, en miles de millones de dólares: de arriba abajo, desde los "
            "clientes, salen 23,2 (de 22,2 a 24,2 si es el 11 o el 12 por ciento de las comidas); de abajo arriba, desde los restaurantes, 24,3, "
            "un 5 por ciento de diferencia, así que unos 24; contar a los 320 millones de estadounidenses en vez de a los adultos daría 29,7, "
            "un 22 por ciento que delata la población equivocada; debajo, los dos cálculos.",
    zt_head="Ventas de McDonald's en EE. UU., en miles de M$ al año: tres estimaciones en una escala",
    zt_lanes=[("Top-down, desde los clientes", "blue"), ("Bottom-up, desde los locales", "orange"), ("Top-down, los 320 M de habitantes", "muted")],
    zt_vals=["23.200 M$", "24.300 M$", "29.700 M$"],
    zt_rng="11–12% de las comidas",
    zt_gap=["5%: creíble", "22%: población equivocada"],
    zt_res="unos 24.000 M$",
    zt_rows=[("Top-down", "250 M de adultos × 5 comidas a la semana × 52 × 11,5% en McDonald's × 3,10 $ = **23.200 M$**"),
             ("Bottom-up", "14.300 restaurantes × 1.500 visitas al día × 365 × 3,10 $ = **24.300 M$**")],
    zt_shared="el único dato común: 3,10 $ por visita = 1,7 M$ ÷ (1.500 × 365)",
    zs_desc="Descripción: tres rectángulos anidados con áreas a escala: el TAM, ventas de la restauración rápida en EE. UU. en 2015, unos "
            "207.000 millones de dólares; dentro, el SAM, las cadenas de hamburguesas, unos 50.000 millones; dentro de este, el SOM, McDonald's, "
            "unos 24.000 millones, la mitad de su SAM; flechas del SAM hacia el resto del TAM muestran los movimientos que lo amplían: desayuno "
            "todo el día, café, pollo.",
    zs_tam=("TAM ≈ 207.000 M$", "restauración rápida en EE. UU., 2015"),
    zs_sam=("SAM ≈ 50.000 M$", "cadenas de hamburguesas"),
    zs_som=("SOM ≈ 24.000 M$", "McDonald's"),
    zs_mv=["desayuno todo el día", "café frente a\nStarbucks (McCafé)", "pollo"],
    zs_scale="áreas a escala",
    zs_ratio="SOM ÷ SAM ≈ 49%; SAM ÷ TAM ≈ 24%; SOM ÷ TAM ≈ 12%",
    zs_b1=("Para una empresa establecida", "el SOM es la cuota que puede mantener. Con casi la mitad de su SAM ya ganada, es difícil encontrar más "
                                          "cuota en hamburguesas"),
    zs_b2=("Por tanto: ampliar el SAM", "entrar en el resto del TAM: desayuno todo el día (la comida menos saturada, lanzado en octubre de "
                                       "2015), café frente a Starbucks, pollo"),
    zg_desc="Descripción: ventas de la restauración rápida en EE. UU. de 183.000 millones de dólares en 2012 a los 224.000 previstos para 2017, un "
            "4,1 por ciento al año; a la derecha, el fast casual crece más rápido y caen las ventas comparables de McDonald's.",
    zg_t="Ventas de restauración rápida en EE. UU. (miles de M$)",
    zg_leg=["del caso (Mintel)", "calculado al 4,1% anual"],
    zg_r=[("Tasa de crecimiento (TCAC)", "(224 / 183)^(1/5) − 1 = **4,1% al año**"), ("Dentro del mercado, 2014", "fast casual **+10,5%**, comida rápida +6,1%"),
          ("Hamburguesa gourmet, 2008–13", "creció **10 veces más** que la comida rápida"),
          ("McDonald's, 2014", "1.ª caída de ventas comparables desde **2002**"), ("Por tanto", "el mercado crece, su **porción se encoge**")],
))


def _chains(s, w, td, tdl, bu, bul, y0=24, step=46, bh=26):
    s.text(160, 14, w["zf_td"], size=11.5, bold=True, color="blue")
    s.text(480, 14, w["zf_bu"], size=11.5, bold=True, color="orange")
    for items, labs, cx, col in ((td, tdl, 160, "blue"), (bu, bul, 480, "orange")):
        for i, (t, bw) in enumerate(zip(items, (270, 230, 200, 180))):
            y = y0 + i * step
            s.box(cx - bw / 2, y, bw, bh, _fit(t, 10.5, bw - 10, True), tone="solid_" + col if i == 3 else "grey", size=10.5, bold=True, pad=4)
            if i < 3:
                s.arrow(cx, y + bh + 1, cx, y + step - 1, color=col, sw=1.5)
                s.text(cx + 8, y + bh + 14, labs[i], size=10, color=col, anchor="start", bold=True)
    yb = y0 + 3 * step + bh
    s.arrow(250, yb + 2, 292, yb + 18, color="blue", sw=1.4)
    s.arrow(390, yb + 2, 348, yb + 18, color="orange", sw=1.4)
    return yb + 20


def fig_sizing_frame(L):
    """The framework: top-down and bottom-up chains, triangulation, TAM, SAM and SOM; no numbers."""
    w = W[L]
    s = Svg(640, 330, w["zf_desc"])
    y = _chains(s, w, w["zf_tdb"], w["zf_tdl"], w["zf_bub"], w["zf_bul"])
    s.box(140, y, 360, 30, w["zf_tri"], tone="green", size=10.5, bold=True, pad=4)
    for i, (t, bw, tone) in enumerate(w["zf_bars"]):
        yy = y + 46 + i * 24
        s.rect(20, yy, bw, 20, fill=tone + "_s", stroke=tone, rx=4)
        inside = text_width(t, 10.5, True) + 16 < bw
        s.text(28 if inside else 20 + bw + 8, yy + 14, t, size=10.5, bold=True, anchor="start", color=tone)
    s.text(620, y + 46 + 2 * 24 + 14, w["zf_g"], size=10.5, bold=True, color="muted", anchor="end")
    return s.render()


def ex_size_twoways(L):
    """Case: triangulation on one scale: the top-down range, the bottom-up point and a wrong-population estimate, with the gaps marked
    (not the framework's two chains)."""
    w = W[L]
    s = Svg(640, 300, w["zt_desc"])
    s.text(10, 14, w["zt_head"], size=11, bold=True, color="muted", anchor="start")
    X = lambda v: 220 + (v - 21) * 39
    ax = 150
    for i, (lab, tone) in enumerate(w["zt_lanes"]):
        y = 38 + i * 36
        s.text(10, y + 4, _fit(lab, 10.5, 200, True), size=10.5, bold=True, color=tone, anchor="start")
        s.line(X(21), y, X(31), y, color="light", sw=1, dash="2 3")
    s.rect(X(22.2), 33, X(24.2) - X(22.2), 10, fill="blue_s", stroke="blue", rx=4)
    s.text(X(24.2) + 18, 30, w["zt_rng"], size=9.5, color="blue", italic=True, anchor="start")
    for i, (v, tone, lab) in enumerate(zip((23.17, 24.27, 29.66), ("blue", "orange", "muted"), w["zt_vals"])):
        y = 38 + i * 36
        s.line(X(v), y + 7, X(v), ax - 2, color=tone, sw=1, dash="3 3")
        s.circle(X(v), y, 6.5, fill=C[tone], stroke=C[tone])
        s.text(X(v) + (-10 if i == 0 else 10), y + (-9 if i == 0 else 4), lab, size=10.5, bold=True, color=tone,
               anchor="end" if i == 0 else "start")
    s.line(X(21), ax, X(31), ax, color="muted", sw=1.2)
    for v in range(22, 32, 2):
        s.line(X(v), ax, X(v), ax + 4, color="muted", sw=1)
        s.text(X(v), ax + 15, str(v), size=10, color="muted")
    for (a, b, lab, tone, yy) in ((23.17, 24.27, w["zt_gap"][0], "green", ax + 28), (24.27, 29.66, w["zt_gap"][1], "red", ax + 28)):
        s.path("M%.1f,%d L%.1f,%d L%.1f,%d L%.1f,%d" % (X(a), yy - 8, X(a), yy - 4, X(b), yy - 4, X(b), yy - 8), color=tone, sw=1.4)
        s.text((X(a) + X(b)) / 2, yy + 9, _fit(lab, 10, 200, True), size=10, bold=True, color=tone)
    s.pill(10, ax - 4, w["zt_res"], tone="solid_green", size=11)
    rows(s, 10, 196, 620, w["zt_rows"], rh=40, tone="blue", size=10.5)
    s.text(630, 292, w["zt_shared"], size=9.5, color="muted", italic=True, anchor="end")
    return s.render()


def ex_size_tam(L):
    """Case: TAM, SAM and SOM as nested areas to scale, with the moves that widen McDonald's SAM drawn as arrows into the rest of the
    TAM (not the framework's three bars)."""
    w = W[L]
    s = Svg(640, 276, w["zs_desc"])
    k = 340.0                                  # square pixels per $bn
    tx, ty, tw, th = 10, 22, 320, 220
    sw_, sh = 170, 50 * k / 170
    ow, oh = 150, 24.3 * k / 150
    s.rect(tx, ty, tw, th, fill="blue_s", stroke="blue", rx=4)
    s.rect(tx, ty + th - sh, sw_, sh, fill="orange_s", stroke="orange", rx=3)
    s.rect(tx, ty + th - oh, ow, oh, fill="green_s", stroke="green", rx=3)
    s.text(tx + 10, ty + 18, w["zs_tam"][0], size=11.5, bold=True, color="blue", anchor="start")
    s.text(tx + 10, ty + 32, w["zs_tam"][1], size=10, color="muted", anchor="start")
    s.text(tx + 8, ty + th - sh + 16, _fit(w["zs_sam"][0], 10.5, sw_ - 12, True), size=10.5, bold=True, color="orange", anchor="start")
    s.text(tx + 8, ty + th - sh + 30, _fit(w["zs_sam"][1], 10, sw_ - 12), size=10, color="fg", anchor="start")
    s.text(tx + ow / 2, ty + th - oh / 2 - 2, w["zs_som"][0], size=10.5, bold=True, color="green")
    s.text(tx + ow / 2, ty + th - oh / 2 + 12, w["zs_som"][1], size=10, color="fg")
    top, right = ty + th - sh, tx + sw_
    mv = w["zs_mv"]
    s.arrow(tx + 50, top - 2, tx + 50, top - 40, color="purple", sw=1.8)
    s.text(tx + 12, top - 48, mv[0], size=10, bold=True, color="purple", anchor="start")
    s.arrow(right - 2, top + 2, right + 44, top - 34, color="purple", sw=1.8)
    s.text(right + 30, top - 58, mv[1], size=10, bold=True, color="purple", anchor="start", lh=1.2)
    s.arrow(right + 2, top + sh / 2 + 6, right + 50, top + sh / 2 + 6, color="purple", sw=1.8)
    s.text(right + 56, top + sh / 2 + 10, mv[2], size=10, bold=True, color="purple", anchor="start")
    s.text(tx + tw, 14, w["zs_scale"], size=9.5, color="muted", italic=True, anchor="end")
    s.text(tx, 262, w["zs_ratio"], size=10, bold=True, color="muted", anchor="start")
    s.box(344, 22, 286, 104, w["zs_b1"][1], title=w["zs_b1"][0], tone="green", size=10.5, title_size=11, pad=14)
    s.box(344, 138, 286, 104, w["zs_b2"][1], title=w["zs_b2"][0], tone="purple", size=10.5, title_size=11, pad=14)
    return s.render()


def ex_size_growth(L):
    """Case: the US quick-service market grows 4.1% a year, but the growth goes to fast casual, not McDonald's."""
    w = W[L]
    s = Svg(640, 270, w["zg_desc"])
    g = (224 / 183) ** 0.2
    vals = [183 * g ** i for i in range(6)]
    s.text(170, 16, w["zg_t"], size=11, bold=True)
    base, k = 220, 0.78
    for i, v in enumerate(vals):
        x = 34 + i * 50
        ends = i in (0, 5)
        s.rect(x, base - v * k, 36, v * k, fill=C["blue"] if ends else C["blue_s"], stroke=C["blue"], rx=2, opacity=0.85 if ends else None)
        s.text(x + 18, base - v * k - 5, "%d" % round(v), size=10.5, bold=True, color="blue" if ends else "fg")
        s.text(x + 18, base + 14, str(2012 + i), size=10, color="muted")
    s.line(26, base, 334, base, color="muted")
    s.rect(34, 246, 12, 12, fill="blue", stroke="blue", rx=2, opacity=0.85)
    s.text(52, 256, w["zg_leg"][0], size=10, color="muted", anchor="start")
    lx = 52 + text_width(w["zg_leg"][0], 10) + 18
    s.rect(lx, 246, 12, 12, fill="blue_s", stroke="blue", rx=2)
    s.text(lx + 18, 256, w["zg_leg"][1], size=10, color="muted", anchor="start")
    rows(s, 360, 20, 270, w["zg_r"], rh=48)
    return s.render()


# ================================================================== tool slides (Herramientas): one tool, one concept per slide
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


def _tfit(t, size, w_, bold=False):
    """Raise if a one-line label would be wider than w_ px (text_width runs about 4% short)."""
    if text_width(t, size, bold) * 1.05 > w_:
        raise ValueError("label too wide (%d > %d): %s" % (text_width(t, size, bold) * 1.05, w_, t))
    return t


def _badge(s, x, y, n):
    s.circle(x, y, 9, tone="solid_blue", text=str(n), size=10, bold=True)


def _card(s, x, y, bw, tone, title, body, icon=None, solid=False, anchor="start", h_min=0):
    """A heading and a body in one box, sized to its text; returns its height (drawn only when y is not None)."""
    tx = x + (36 if icon else 12)
    hl = wrap(title, x + bw - 10 - tx, 12, True)
    bl = wrap(body, bw - 24, 10.5) if body else []
    h = max(h_min, 14 + 15 * len(hl) + (4 + 13.5 * len(bl) if bl else 0) + 6)
    if y is None:
        return h
    _blk(s, x, y, bw, h, tone, solid=solid)
    if icon:
        s.icon(icon, x + 20, y + 17, size=20, color="white" if solid else tone)
    cx = x + bw / 2
    yy = y + 22
    for ln in hl:
        if anchor == "middle":
            _hd(s, cx, yy, ln, tone, anchor="middle", solid=solid)
        else:
            _hd(s, tx, yy, ln, tone, solid=solid)
        yy += 15
    yy += 4
    for ln in bl:
        s.text(cx if anchor == "middle" else x + 12, yy, ln, size=10.5, color="white" if solid else "fg", anchor=anchor)
        yy += 13.5
    return h


W["en"].update(dict(
    # Porter's five forces
    tff_f=dict(ent=("Threat of new entrants", "strong when the entry barriers are low", "door_in"),
               sub=("Threat of substitutes", "better price-performance, cheap switching", "swap"),
               sup=("Supplier power", "few sellers, a unique input, costly switching", "factory"),
               buy=("Buyer power", "few large buyers, a standard product, free switching", "cart"),
               riv=("Rivalry among competitors", "many equal rivals, slow growth, high fixed costs", None)),
    tff_arr=dict(ent="add capacity:\nprices fall", sub="cap the price", sup="raise\ncosts", buy="cut\nprices"),
    tff_ind=("Industry", "product, buyers, geography"), tff_src="Example: McDonald's in the US, 2015 (unit 3)",
    tff_desc="Porter's five forces. In the centre, the industry (product, buyers, geography) with the rivalry among competitors inside it. "
             "Around it, the four outer forces, each with what makes it strong and what it takes from the industry's profit: new entrants "
             "above, held back by the entry barriers, add capacity so prices fall; substitutes below cap the price; supplier power on the "
             "left raises costs; buyer power on the right cuts prices.",
    # PESTEL
    tpe_s1=("Scope", "geography and time horizon"),
    tpe_s2="Key variables",
    tpe_s3="Score",
    tpe_s4=("Profile", "total the threats and the opportunities apart; mark the two extremes"),
    tpe_thr="threat", tpe_opp="opportunity",
    tpe_lv=["very\nnegative", "negative", "indifferent", "positive", "very\npositive"],
    tpe_src="Example: McDonald's in the US, 2015 (unit 3)",
    tpe_exn=["sanctions", "strong dollar", "recovery", "eating out", "health", "apps, mobile pay", "drought", "calorie counts, wage rules"],
    tpe_rows=[("P", "Political", "regulation, stability, trade"), ("E", "Economic", "growth, inflation, rates"),
              ("S", "Socio-cultural", "demography, habits, values"), ("T", "Technological", "new technology, digital"),
              ("E", "Ecological", "climate, resources, waste"), ("L", "Legal", "labour, consumer, competition law")],
    tpe_desc="PESTEL in four steps. 1, the scope: geography and time horizon. 2, the key variables, one row per dimension: political, "
             "economic, socio-cultural, technological, ecological and legal, with examples. 3, the score of each for the company, from very "
             "negative (−2, a threat) to very positive (+2, an opportunity). 4, the profile joins the scores of a sample company; the "
             "strongest threat (socio-cultural, −2) and the strongest opportunity (technological, +2) are the two extremes.",
    # Porter's Diamond
    tdi_v=dict(riv=("Firm strategy, structure and rivalry", "strong local rivals push each other"),
               fac=("Factor conditions", "advanced inputs built by investing, not cheap labour"),
               dem=("Demand conditions", "demanding home buyers, ahead of the world"),
               rel=("Related and supporting industries", "competitive suppliers nearby")),
    tdi_mid=("The place", "one country or region, in one industry"),
    tdi_feed="the corners feed each other",
    tdi_gov=("Government", "acts on all four from outside"),
    tdi_ch=("Chance", "events nobody controls, also from outside"),
    tdi_desc="Porter's Diamond. In the centre, the place: one country or region, in one industry. Around it, the four corners, which feed "
             "each other: firm strategy, structure and rivalry (top), factor conditions (left), demand conditions (right) and related and "
             "supporting industries (bottom). Government and chance sit on the outer frame and act on all four from outside.",
))
W["es"].update(dict(
    tff_f=dict(ent=("Amenaza de nuevos entrantes", "fuerte si las barreras de entrada son bajas", "door_in"),
               sub=("Amenaza de productos sustitutivos", "mejor calidad-precio, cambio barato", "swap"),
               sup=("Poder de proveedores", "pocos vendedores, un insumo único, cambio costoso", "factory"),
               buy=("Poder de clientes", "pocos clientes grandes, producto estándar, cambio gratis", "cart"),
               riv=("Rivalidad entre competidores", "muchos rivales iguales, crecimiento lento, costes fijos altos", None)),
    tff_arr=dict(ent="más capacidad:\nbajan los precios", sub="ponen techo al precio", sup="suben\ncostes", buy="bajan\nprecios"),
    tff_ind=("Sector", "producto, clientes, geografía"), tff_src="Ejemplo: McDonald's en EE. UU., 2015 (unidad 3)",
    tff_desc="Cinco fuerzas de Porter. En el centro, el sector (producto, clientes, geografía) con la rivalidad entre competidores dentro. "
             "Alrededor, las cuatro fuerzas exteriores, cada una con lo que la hace fuerte y lo que se lleva del beneficio del sector: los "
             "nuevos entrantes arriba, frenados por las barreras de entrada, añaden capacidad y bajan los precios; los productos sustitutivos "
             "abajo ponen techo al precio; el poder de proveedores a la izquierda sube los costes; el poder de clientes a la derecha baja los "
             "precios.",
    tpe_s1=("Ámbito", "geografía y horizonte temporal"),
    tpe_s2="Variables clave",
    tpe_s3="Puntúa",
    tpe_s4=("Perfil", "suma por separado amenazas y oportunidades; señala los dos extremos"),
    tpe_thr="amenaza", tpe_opp="oportunidad",
    tpe_lv=["muy\nnegativa", "negativa", "indiferente", "positiva", "muy\npositiva"],
    tpe_src="Ejemplo: McDonald's en EE. UU., 2015 (unidad 3)",
    tpe_exn=["sanciones", "dólar fuerte", "recuperación", "comer fuera", "salud", "apps, pago móvil", "sequía", "calorías en carta, salarios"],
    tpe_rows=[("P", "Política", "regulación, estabilidad, comercio"), ("E", "Económica", "crecimiento, inflación, tipos"),
              ("S", "Sociocultural", "demografía, hábitos, valores"), ("T", "Tecnológica", "nuevas tecnologías, digital"),
              ("E", "Ecológica", "clima, recursos, residuos"), ("L", "Legal", "derecho laboral, consumo, competencia")],
    tpe_desc="PESTEL en cuatro pasos. 1, el ámbito: geografía y horizonte temporal. 2, las variables clave, una fila por dimensión: política, "
             "económica, sociocultural, tecnológica, ecológica y legal, con ejemplos. 3, la nota de cada una para la empresa, de muy negativa "
             "(−2, una amenaza) a muy positiva (+2, una oportunidad). 4, el perfil une las notas de una empresa de ejemplo; la amenaza más "
             "fuerte (sociocultural, −2) y la oportunidad más fuerte (tecnológica, +2) son los dos extremos.",
    tdi_v=dict(riv=("Estrategia, estructura y rivalidad de las empresas", "rivales locales fuertes se empujan entre sí"),
               fac=("Condiciones de los factores", "insumos avanzados creados invirtiendo, no mano de obra barata"),
               dem=("Condiciones de la demanda", "compradores locales exigentes y adelantados"),
               rel=("Sectores relacionados y de apoyo", "proveedores competitivos cerca")),
    tdi_mid=("El lugar", "un país o una región, en un sector"),
    tdi_feed="los vértices se alimentan entre sí",
    tdi_gov=("Gobierno", "actúa sobre los cuatro desde fuera"),
    tdi_ch=("Azar", "sucesos que nadie controla, también desde fuera"),
    tdi_desc="Diamante de Porter. En el centro, el lugar: un país o una región, en un sector. Alrededor, los cuatro vértices, que se "
             "alimentan entre sí: estrategia, estructura y rivalidad de las empresas (arriba), condiciones de los factores (izquierda), "
             "condiciones de la demanda (derecha) y sectores relacionados y de apoyo (abajo). El gobierno y el azar están en el marco exterior "
             "y actúan sobre los cuatro desde fuera.",
))


def tool_five_forces(L):
    """Tool slide: Porter's five forces; the industry with the rivalry inside (the one solid box), four outer forces with what makes each
    strong, red labels for what each takes from profit, and a wall of entry barriers on the entrants' way in."""
    w = W[L]
    s = Svg(640, 360, w["tff_desc"])
    F, A = w["tff_f"], w["tff_arr"]
    sw_, gap = 144, 48
    fx0, fx1 = _ML + sw_ + gap, _MR - sw_ - gap
    ew = 300
    ex = 320 - ew / 2
    eh = max(_card(s, ex, None, ew, "blue", F[k][0], F[k][1], F[k][2]) for k in ("ent", "sub"))
    _card(s, ex, _MT, ew, "blue", *F["ent"])
    fy0 = _MT + eh + 44
    # the industry frame with the rivalry inside
    it, isub = w["tff_ind"]
    rh = _card(s, fx0 + 10, None, fx1 - fx0 - 20, "blue", F["riv"][0], F["riv"][1], solid=True)
    fh = 48 + rh + 10
    _blk(s, fx0, fy0, fx1 - fx0, fh, "grey")
    _hd(s, fx0 + 12, fy0 + 22, it, "grey")
    s.group("tpl off").text(fx0 + 12, fy0 + 37, _tfit(isub, 10, fx1 - fx0 - 24), size=10, color="muted", anchor="start")
    # the example: McDonald's industry in 2015, each force scored 1 to 5 (unit 3)
    s.src = w["tff_src"]
    sc = dict(zip(("buy", "sub", "riv", "ent", "sup"), (r[1] for r in w["fc_rows"])))
    stone = lambda v: "red" if v >= 4 else ("orange" if v == 3 else "green")
    s.end().group("tex")
    s.text(fx0 + 12, fy0 + 37, "%s: %s" % (w["fc_avg"], w["fc_big"][2]), size=10, anchor="start")
    s.text(fx1 - 12, fy0 + 22, "%d/5" % sc["riv"], size=10, bold=True, color=stone(sc["riv"]), anchor="end")
    s.end()
    _card(s, fx0 + 10, fy0 + 48, fx1 - fx0 - 20, "blue", F["riv"][0], F["riv"][1], solid=True)
    fy1 = fy0 + fh
    sh = max(_card(s, _ML, None, sw_, "blue", *F[k]) for k in ("sup", "buy"))
    sy = (fy0 + fy1) / 2 - max(sh, fh - 20) / 2
    side_h = max(sh, fh - 20)
    for k, x in (("sup", _ML), ("buy", _MR - sw_)):
        _card(s, x, sy, sw_, "blue", *F[k], h_min=side_h)
    red = dict(size=10, bold=True, color="red")
    # new entrants: in through the entry barriers (the wall)
    ey0, ey1 = _MT + eh, fy0
    s.arrow(320, ey0 + _G, 320, ey1 - _G, color="muted", sw=1.4)
    wy = (ey0 + ey1) / 2
    s.rect(309, wy - 10, 22, 20, fill="white", stroke="white", rx=2, sw=0)
    s.icon("wall", 320, wy, size=20, color="orange")
    al = A["ent"].split("\n")
    s.group("tpl off")
    for j, ln in enumerate(al):
        s.text(338, wy + 4 + (j - (len(al) - 1) / 2) * 12.5, ln, anchor="start", **red)
    s.end().group("tex").text(338, wy + 4, "%d/5" % sc["ent"], size=10, bold=True, color=stone(sc["ent"]), anchor="start")
    s.end()
    # substitutes: from below
    sy0 = fy1 + 40
    _card(s, ex, sy0, ew, "blue", *F["sub"])
    s.arrow(320, sy0 - _G, 320, fy1 + _G, color="muted", sw=1.4)
    s.group("tpl off").text(330, (fy1 + sy0) / 2 + 4, A["sub"], anchor="start", **red)
    s.end().group("tex").text(330, (fy1 + sy0) / 2 + 4, "%d/5" % sc["sub"], size=10, bold=True, color=stone(sc["sub"]), anchor="start")
    s.end()
    my = (fy0 + fy1) / 2 + 12
    s.arrow(_ML + sw_ + _G, my, fx0 - _G, my, color="muted", sw=1.4)
    s.arrow(_MR - sw_ - _G, my, fx1 + _G, my, color="muted", sw=1.4)
    for x, t, k in ((_ML + sw_ + gap / 2, A["sup"], "sup"), (_MR - sw_ - gap / 2, A["buy"], "buy")):
        ls = t.split("\n")
        s.group("tpl off")
        for j, ln in enumerate(ls):
            s.text(x, my - 8 - (len(ls) - 1 - j) * 12.5, _tfit(ln, 10, gap - 4, True), **red)
        s.end().group("tex").text(x, my - 8, "%d/5" % sc[k], size=10, bold=True, color=stone(sc[k]))
        s.end()
    s.h = sy0 + eh + _MB
    return s.render()


def tool_pestel(L):
    """Tool slide: PESTEL as the profile of the general environment; the four steps sit on the part of the table they fill:
    1 the scope above it, 2 the rows, 3 the scale, 4 the profile and its two extremes."""
    w = W[L]
    s = Svg(640, 400, w["tpe_desc"])
    # 1 scope
    t, d = w["tpe_s1"]
    _blk(s, _ML, _MT, _MR - _ML, 30, "blue")
    _badge(s, _ML + 16, _MT + 15, 1)
    _hd(s, _ML + 32, _MT + 19, t)
    s.text(_ML + 40 + text_width(t, 12, True), _MT + 19, d, size=10.5, anchor="start")
    xs = [362, 420, 478, 536, 594]
    hy = _MT + 30 + 26
    # 2 key variables and 3 score: the headers
    _badge(s, _ML + 16, hy - 4, 2)          # every left marker (1, 2, the letters, 4) on one centre line
    _hd(s, _ML + 32, hy, w["tpe_s2"])
    _badge(s, xs[0] - 16, hy - 4, 3)
    _hd(s, xs[0] - 1, hy, w["tpe_s3"])
    s.text((xs[0] + xs[1]) / 2, hy + 22, "← " + w["tpe_thr"], size=10, color="red", bold=True)
    s.text((xs[3] + xs[4]) / 2, hy + 22, w["tpe_opp"] + " →", size=10, color="green", bold=True)
    for x, lab, v in zip(xs, w["tpe_lv"], ["−2", "−1", "0", "+1", "+2"]):
        ls = lab.split("\n")
        for j, ln in enumerate(ls):
            s.text(x, hy + 38 + j * 12 + (6 if len(ls) == 1 else 0), _tfit(ln, 10, 56), size=10, color="muted")
        s.text(x, hy + 66, v, size=10, bold=True, color="muted")
    y0, rh, n = hy + 74, 28, 6
    tints = [("red_s", 1), ("red_s", 0.45), ("grey", 1), ("green_s", 0.45), ("green_s", 1)]
    for x, (f, op) in zip(xs, tints):
        s.rect(x - 25, y0 + 2, 50, n * rh, fill=f, stroke="white", rx=4, opacity=op)
    s.src = w["tpe_src"]
    # the example: McDonald's 2015 facts in their rows, each dimension's score the sum of its facts (unit 3)
    pm = w["pm_rows"]
    ex_txt = [", ".join("%s %s" % (w["tpe_exn"][j], _sc(pm[j][2])) for j in grp) for grp in PM_DIM]
    ex_sc = [sum(pm[j][2] for j in grp) for grp in PM_DIM]
    pts, ept = [], []
    for i, ((l, name, ex), sc) in enumerate(zip(w["tpe_rows"], [-1, 1, -2, 2, -1, 0])):
        y = y0 + i * rh
        s.line(_ML, y + rh + 2, _MR, y + rh + 2, color="light", sw=1)
        s.circle(_ML + 16, y + 16, 9, tone="solid_blue", text=l, size=10, bold=True)
        s.text(_ML + 32, y + 20, name, size=10.5, bold=True, anchor="start")
        x2 = _ML + 32 + text_width(name, 10.5, True) + 8
        s.group("tpl off").text(x2, y + 20, _tfit(ex, 10, xs[0] - 30 - x2), size=10, color="muted", anchor="start")
        if text_width(ex_txt[i], 10) > (xs[0] - 30 - x2) * 0.95:
            raise ValueError("PESTEL example too wide: " + ex_txt[i])
        s.end().group("tex").text(x2, y + 20, ex_txt[i], size=10, anchor="start")
        s.end()
        pts.append((xs[sc + 2], y + 16))
        ept.append((xs[ex_sc[i] + 2], y + 16))
    # 4 the profile: the scores joined, the two extremes marked
    s.group("tpl off")
    s.path("M" + " L".join("%s,%s" % p for p in pts), color="blue", sw=2)
    for x, y in pts:
        s.circle(x, y, 5.5, tone="solid_blue")
    lo, hi = pts[2], pts[3]
    s.circle(lo[0], lo[1], 10, tone="none", stroke=C["red"], sw=2)
    s.circle(hi[0], hi[1], 10, tone="none", stroke=C["green"], sw=2)
    s.end().group("tex")
    s.path("M" + " L".join("%s,%s" % p for p in ept), color="blue", sw=2)
    for x, y in ept:
        s.circle(x, y, 5.5, tone="solid_blue")
    for v, tone in ((min(ex_sc), "red"), (max(ex_sc), "green")):
        if ex_sc.count(v) == 1:     # an extreme is marked only when one dimension holds it
            x, y = ept[ex_sc.index(v)]
            s.circle(x, y, 10, tone="none", stroke=C[tone], sw=2)
    s.end()
    by = y0 + n * rh + 26
    t, d = w["tpe_s4"]
    _blk(s, _ML, by, _MR - _ML, 30, "blue")
    _badge(s, _ML + 16, by + 15, 4)
    _hd(s, _ML + 32, by + 19, t)
    s.text(_ML + 40 + text_width(t, 12, True), by + 19, _tfit(d, 10.5, _MR - 12 - _ML - 40 - text_width(t, 12, True)), size=10.5,
           anchor="start")
    # the pointers from step 4 to the two extremes: the example's own, where one dimension holds the extreme
    s.group("tpl off")
    s.arrow(lo[0], by - _G, lo[0], lo[1] + 10 + _G, color="red", sw=1.4)
    s.arrow(hi[0], by - _G, hi[0], hi[1] + 10 + _G, color="green", sw=1.4)
    s.end().group("tex")
    for v, tone in ((min(ex_sc), "red"), (max(ex_sc), "green")):
        if ex_sc.count(v) == 1:
            x, y = ept[ex_sc.index(v)]
            s.arrow(x, by - _G, x, y + 10 + _G, color=tone, sw=1.4)
    s.end()
    s.h = by + 30 + _MB
    return s.render()


def tool_diamond(L):
    """Tool slide: Porter's Diamond; four corners that feed each other (double arrows) around the place (the one solid box), and
    government and chance on the outer frame, acting on all four from outside."""
    w = W[L]
    s = Svg(640, 340, w["tdi_desc"])
    V = w["tdi_v"]
    vw, sw_ = 200, 176
    fy0 = _MT
    hs = {k: _card(s, 0, None, vw, "blue", *V[k]) for k in V}
    top_y = fy0 + 12
    mid_c = top_y + hs["riv"] + 26 + max(hs["fac"], hs["dem"]) / 2
    bot_y = mid_c + max(hs["fac"], hs["dem"]) / 2 + 26
    boxes = dict(riv=(320 - vw / 2, top_y), fac=(_ML + 12, mid_c - hs["fac"] / 2), dem=(_MR - 12 - vw, mid_c - hs["dem"] / 2),
                 rel=(320 - vw / 2, bot_y))
    fy1 = bot_y + hs["rel"] + 12
    s.rect(_ML, fy0, _MR - _ML, fy1 - fy0, fill="none", stroke="line", rx=7, sw=1.2, dash="6 4")
    for k, (x, y) in boxes.items():
        _card(s, x, y, vw, "blue", *V[k], anchor="middle")
    # the place, where the four meet
    t, d = w["tdi_mid"]
    mw = 150
    mh = _card(s, 0, None, mw, "blue", t, d)
    _card(s, 320 - mw / 2, mid_c - mh / 2, mw, "blue", t, d, solid=True, anchor="middle")
    # the corners feed each other: double arrows corner to corner
    def corner(k, cx_side, cy_side):
        x, y = boxes[k]
        return (x + (vw - 24 if cx_side else 24), y + (hs[k] if cy_side else 0))
    pairs = [(corner("riv", 0, 1), corner("fac", 1, 0)), (corner("riv", 1, 1), corner("dem", 0, 0)),
             (corner("fac", 1, 1), corner("rel", 0, 0)), (corner("dem", 0, 1), corner("rel", 1, 0))]
    for (x1, y1), (x2, y2) in pairs:
        dx, dy = x2 - x1, y2 - y1
        L_ = math.hypot(dx, dy)
        ux, uy = dx / L_, dy / L_
        s.arrow(x1 + ux * _G, y1 + uy * _G, x2 - ux * _G, y2 - uy * _G, color="muted", sw=1.4, head="both")
    (x1, y1), (x2, y2) = pairs[1]
    s.text((x1 + x2) / 2 + 12, (y1 + y2) / 2 - 2, w["tdi_feed"], size=10, color="muted", anchor="start")
    # government and chance: context on the outer frame
    for (t, d), (x, y, anchor) in ((w["tdi_gov"], (_ML, fy0, "tl")), (w["tdi_ch"], (_MR - sw_, None, "br"))):
        h = _card(s, 0, None, sw_, "grey", t, d)
        yy = fy0 if anchor == "tl" else fy1 - h
        _card(s, x, yy, sw_, "grey", t, d)
    s.h = fy1 + _MB
    return s.render()
