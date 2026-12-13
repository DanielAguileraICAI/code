"""Unit 1, the exam method: two framework figures (levels, exhibits) and the case figures, in English (L="en") or Spanish (L="es").
Cases: El Bulli (module 1) for the process and the levels; McDonald's (module 2) for the factor tree, the exhibits and the answer.
McDonald's figures come from the course case and its exhibits ($ millions, 2010 to 2014): sales 24,075 / 27,006 / 27,567 / 28,106 /
27,441; net income 4,946 / 5,503 / 5,465 / 5,586 / 4,758; cost of goods sold 15,704 (2013) and 15,446 (2014); SG&A 2,386 and 2,488."""
from svg import Svg, C, wrap
from bilingual.common import rows

SALES = [24075, 27006, 27567, 28106, 27441]
NETI = [4946, 5503, 5465, 5586, 4758]
YEARS = [2010, 2011, 2012, 2013, 2014]


def pc(L, v, dec=1, sign=False):
    """Percentage with one decimal: 12.4% / 12,4%; a typographic minus."""
    t = "%.*f" % (dec, abs(v))
    if L == "es":
        t = t.replace(".", ",")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t + "%"


def dec(L, v, d=1):
    t = "%.*f" % (d, v)
    return t.replace(".", ",") if L == "es" else t


def _box(s, x, y, w, h, text="", size=10.5, title=None, title_size=None, pad=8, **kw):
    """box() with a safety margin (text_width runs short on digits and accents) that refuses text taller than the box."""
    pad = pad + 2 + 0.035 * w if kw.get("tone") != "none" else pad + 2
    ts = title_size or size
    tl = wrap(title, w - 2 * pad, ts, True) if title else []
    body = wrap(text, w - 2 * pad, size, kw.get("bold", False)) if text else []
    need = len(tl) * ts * 1.25 + len(body) * size * 1.25 + (3 if tl and body else 0)
    if need > h - 2:
        raise ValueError("box too small (%d > %d): %s" % (need, h, (title or "") + " " + text))
    return s.box(x, y, w, h, text, size=size, title=title, title_size=title_size, pad=pad, **kw)


W = {
    "en": dict(
        # ---------------------------------------------------------------- 1.1 process, El Bulli
        pb_desc="Description: El Bulli's strategy process. On top, the mission. Analysis: best restaurant in the world five times, about two "
                "million requests for 8,000 seats, a restaurant that does not pay its way. Formulation: keep creativity first, three options, the "
                "2011 choice of a foundation. Implementation: close the dining room, turn the team to research and publishing, find funding. "
                "Control loops back to analysis.",
        pb_mis="**Mission** (2.1.1): invent new cooking and serve it as a unique tasting menu; the value that rules: creativity first",
        pb_cols=[("1. Analysis", "Where are we now?"), ("2. Formulation", "Where do we want to go?"), ("3. Implementation", "How do we get there?")],
        pb_items=[["Best restaurant in the world five times; three Michelin stars", "About 2m requests for 8,000 seats a season",
                   "The restaurant does not pay its way; books, talks and consulting do"],
                  ["Keep what the mission puts first: creativity", "Options: carry on, cash in on demand, or create full time",
                   "2011: stop serving dinners and become a creativity foundation"],
                  ["Close the dining room after the 2011 season", "Turn the team, workshop and archive to research and publishing",
                   "Find the funding the restaurant never produced"]],
        pb_loop="control: does the new model keep creating, and does it pay its way?",
        # options
        po_desc="Description: left, El Bulli's SWOT before 2011; right, three options drawn from it and tested against the mission and the money: "
                "carrying on serves the mission but keeps losing money, cashing in on demand pays but dilutes creativity, and the foundation, chosen "
                "in 2011, serves the mission and depends on funding.",
        po_swot_t="Analysis: El Bulli's SWOT before 2011",
        po_swot=[["its own creative techniques; the world's top reputation; a trained team",
                  "about 50 diners a night, half the year; the restaurant loses money"],
                 ["demand far above its seats; books, talks and consulting for food firms",
                  "other kitchens adopt its techniques; fame depends on staying first"]],
        po_swot_h=[["Strengths", "Weaknesses"], ["Opportunities", "Threats"]],
        po_opt_t="Formulation: three options, two tests",
        po_tests=("Mission", "Money"),
        po_opts=[("A. Carry on", "keep the restaurant; books and consulting cover its losses", "y", "n"),
                 ("B. Cash in on demand", "more seats, higher prices, more restaurants", "n", "y"),
                 ("C. Create full time", "stop serving dinners; a foundation devoted to creativity", "y", "q")],
        po_chosen="chosen in 2011",
        po_note="The SWOT gives the options; the mission is the test that picks one.",
        # ---------------------------------------------------------------- 1.2 levels: framework
        lv_desc="Description: the three levels of strategy stacked: corporate, competitive and functional, each with the question it answers, the "
                "decisions it takes and the course tools for it; each level frames the one below, and the one below supports the one above.",
        lv_h=("Level", "The question it answers", "Typical decisions", "Course tools"),
        lv_rows=[("Corporate", "Which businesses and countries is the company in?", "enter, grow, integrate, diversify, ally, buy or leave",
                  "Ansoff, integration, BCG, GE (Units 4, 7, 9)"),
                 ("Competitive", "How does each business win against its rivals?", "lower cost or uniqueness; whole market or a niche",
                  "generic strategies, Bowman, blue ocean (Unit 6)"),
                 ("Functional", "How does each area support that way of competing?", "what operations makes, marketing promises, HR hires, finance funds",
                  "value chain, 7S, BSC (Units 4, 10)")],
        lv_frames="frames", lv_supports="supports",
        lv_note="Each level frames the one below; the one below must deliver exactly what the one above chose.",
        # case: three levels
        lb_desc="Description: El Bulli at the three levels before 2011. Corporate: a portfolio of the restaurant, a creative workshop, books, talks "
                "and consulting. Competitive: the restaurant's differentiation focus, with about 250 requests for every seat. Functional: creation "
                "in the workshop half the year, a large kitchen team, no need to sell, the other businesses funding the restaurant.",
        lb_h=("Level", "The question", "El Bulli before 2011"),
        lb_rows=[("Corporate", "Which businesses is it in?",
                  "A portfolio: the restaurant at Cala Montjoi, a creative workshop in Barcelona, books, talks and consulting for food companies. "
                  "The restaurant earns the fame; the rest earns the money."),
                 ("Competitive", "How does the restaurant win?",
                  "Differentiation focus: a unique tasting menu, new every season, for a niche of gastronomes. Price is not the weapon: about "
                  "250 requests for every seat."),
                 ("Functional", "How does each area support it?",
                  "Creation: half the year in the workshop. Kitchen: a large team, many of them trainees, for about 50 diners a night. Sales: "
                  "none needed. Finance: the other businesses fund the restaurant.")],
        # case: fit
        lf_desc="Description: a chain across the levels at El Bulli: the competitive choice of uniqueness led to functions built for creation, "
                "which gave a cost per diner the menu did not cover; the answer came at the corporate level, other businesses paying for the "
                "restaurant and, in 2011, closing it to keep the creativity.",
        lf_t="Follow one choice down the levels, and back up",
        lf_boxes=[("Competitive", "Win on uniqueness: a menu nobody else can serve, new every season"),
                  ("Functional", "Half the year closed to create; a large team for about 50 diners a night"),
                  ("Result", "A cost per diner the menu price does not cover: the restaurant loses money"),
                  ("Corporate", "Books, talks and consulting pay for it; in 2011, close the restaurant and keep the creativity")],
        lf_note="Each level delivered what the one above chose. Doing it so well had a cost, and the cost had to be solved one level up: "
                "a corporate decision.",
        # case: triage
        lt_desc="Description: five El Bulli questions sorted by level: stopping dinners to become a foundation and opening a second restaurant are "
                "corporate; staying unique as others copy and pricing against demand are competitive; splitting the year between workshop and "
                "dining room is functional.",
        lt_qs=["Should El Bulli stop serving dinners and become a foundation?", "Should it open a second restaurant or lend its name to a hotel?",
               "How can it stay unique when other kitchens copy its techniques?", "Should it charge more, with 250 requests for every seat?",
               "How should the year be split between the workshop and the dining room?"],
        lt_lv=[("Corporate", "which businesses: growth, diversification and exit (Unit 7)"),
               ("Competitive", "how the business wins: generic strategies and Bowman's clock (Unit 6)"),
               ("Functional", "how each area supports it: operations, people, control (Units 8, 10)")],
        lt_note="Read the verb: stop, open, lend → corporate; stay unique, charge → competitive; split the year → functional.",
        # ---------------------------------------------------------------- 1.3 factor tree, McDonald's
        mt_desc="Description: McDonald's 2015 question split into six branches of the factor tree: market, competition, customers, company, "
                "profitability and execution, each with its evidence from the case and the course tool that turns it into an argument.",
        mt_root="How is McDonald's positioned, and what should it change?",
        mt_rows=[("Market", "US quick service grows to $224bn by 2017; fast casual +10.5% against +6.1%", "PESTEL, sizing\n3.2.1, 3.6.1"),
                 ("Competition", "Burger King: simple menu and promotions; Wendy's: fresher and faster", "Five forces, groups\n3.3.1, 3.5.1"),
                 ("Customers", "young adults want fresh food they trust; visits by 19–21s −12.9%", "Value curve\n6.5.1"),
                 ("Company", "speed was its edge; now 121 menu items and a 189-second drive-through", "Value chain, VRIO\n4.2.1, 4.3.1"),
                 ("Profitability", "2014: sales −2.4%, net income −14.8%; margin 19.9% → 17.3%", "Profit tree\n5.1.1"),
                 ("Execution", "1 complaint in 5 is about rude staff; franchisees carry new costs", "7S, HR cycle\n10.2.1, 8.5.1")],
        mt_h=("Branch", "Evidence from the case", "Course tool"),
        # roots
        mr_desc="Description: the three course questions on McDonald's open three different trees: trends lead to the market and competition "
                "branches and PESTEL and the five forces; positioning leads to competition, customers and company and to strategic groups and "
                "generic strategies; international strategy leads to growth abroad and the internationalisation matrix and CAGE.",
        mr_cols=[("Question 1", "Which external trends most threaten its advantage?", "external analysis", "market, competition",
                  "PESTEL and profile (3.2.1); five forces (3.3.1)", "health worries, dearer beef, a strong dollar on the ~70% of revenue earned abroad"),
                 ("Question 2", "How is it positioned against its main rivals?", "competitive level", "competition, customers, company",
                  "strategic groups (3.5.1); generic strategies (6.1.1)", "121 menu items, a 189-second drive-through, satisfaction last (67)"),
                 ("Question 3", "Which international strategy does it follow, and does it work?", "corporate level", "growth abroad, company",
                  "internationalisation matrix (9.2.1); CAGE (9.4.1)", "one brand and supply system; kosher, halal and beef-free menus where needed")],
        mr_lab=("Branches", "Tools", "Evidence"),
        mr_note="Same company, three roots: the question, not the company, decides which branches you draw.",
        # prune
        mp_desc="Description: the six branches of the McDonald's tree pruned for the positioning question: company, competition and customers are "
                "kept as the three arguments; profitability sizes the problem in the conclusion; execution goes to the recommendation; the market is "
                "left as context because it is growing.",
        mp_t="Question 2, positioning: which branches decide it?",
        mp_rows=[("Company", "it lost its speed: 121 items, 189 seconds", "keep: argument 1", "green"),
                 ("Competition", "squeezed by Burger King below and fast casual above", "keep: argument 2", "green"),
                 ("Customers", "they rate it last (67) and the young leave", "keep: argument 3", "green"),
                 ("Profitability", "net income −14.8%: the size of the problem, not its cause", "use in the conclusion", "blue"),
                 ("Execution", "staff and franchisees: how any fix gets done", "use in the recommendation", "orange"),
                 ("Market", "it grows, so it does not explain the slump", "one line of context", "grey")],
        mp_note="Three branches survive and become the three arguments of the answer pyramid (1.5.1).",
        # ---------------------------------------------------------------- 1.4 exhibits: framework
        xf_desc="Description: the three calculations that turn an exhibit into a diagnosis: change against a reference, proportion (shares and "
                "margins) and non-financial signals, which together give one diagnosis sentence whose numbers become evidence in the arguments.",
        xf_tab="Exhibit: raw figures", xf_cols=("year 1", "year 2", "plan"), xf_rows=["Sales", "Costs", "Profit", "Customers", "Staff"],
        xf_check="units? years? source?",
        xf_calcs=[("1. Change against a reference", "(new − reference) / reference; the reference is last year, the plan, a rival or the market"),
                  ("2. Proportion", "part / total, profit / sales, per store or per customer: what the totals hide"),
                  ("3. Signals", "satisfaction, service time, complaints, staff turnover: why the money moved")],
        xf_diag_t="Diagnosis", xf_diag="where the problem is, how big it is and why, in one sentence",
        xf_ev="each calculated number becomes evidence in an argument (1.5.1)",
        xf_note="Transform, never copy: a calculated number is evidence; a copied one is decoration.",
        # case: diagnosis
        md_desc="Description: McDonald's exhibits through the three calculations: change (2014 sales down 2.4 percent, net income down 14.8, shares "
                "up 5 percent against 36 for the market), proportion (net margin from 19.9 to 17.3 percent) and signals (satisfaction 67, last; "
                "drive-through 189 seconds; 121 menu items), joined in one diagnosis.",
        md_tab="The exhibits, raw",
        md_raw=[("Exhibit 2", "sales $28,106m → $27,441m; net income $5,586m → $4,758m (2013 → 2014)"),
                ("Exhibit 1", "shares +5%, S&P 500 +36% (Jan 2013 to Sep 2015)"),
                ("Exhibit 11", "customer satisfaction 71 → 67, last of 17 chains"),
                ("Exhibit 10", "121 menu items in 2014; the text: 33 in 1990")],
        md_calcs=[("1. Change", "2014: sales −2.4%, net income −14.8%; shares +5% against +36% for the market"),
                  ("2. Proportion", "net margin 19.9% → 17.3%: costs did not fall with sales"),
                  ("3. Signals", "satisfaction 67, last; a 189-second drive-through; 121 menu items")],
        md_diag="The slump is McDonald's own: it lost customers by losing speed and trust, and its costs did not fall with its sales.",
        # case: change
        mc_desc="Description: McDonald's sales and net income from 2010 to 2014 with their yearly change: sales 24.1, 27.0, 27.6, 28.1 and 27.4 "
                "billion dollars; net income 4.9, 5.5, 5.5, 5.6 and 4.8. Right: 2014 against 2013, the 2012 result against its own goal, and the "
                "shares against the market.",
        mc_t1="Sales, $bn (Exhibit 2)", mc_t2="Net income, $bn",
        mc_r=[("Against last year", "2014: sales **−2.4%**, net income **−14.8%**"),
              ("Against its own goal", "2012: operating income **+1%**, goal 6–7%"),
              ("Against the market", "shares **+5%**, S&P 500 **+36%** (2013–15)"),
              ("So", "the slump is **McDonald's own**")],
        # case: ratio
        mm_desc="Description: McDonald's net margin from 2010 to 2014: 20.5, 20.4, 19.8, 19.9 and 17.3 percent. Right: the two margins computed, "
                "the dollars lost in 2014 (665 million of sales, 828 million of net income) and why: costs did not fall with sales.",
        mm_t="Net margin = net income / sales",
        mm_r=[("Net margin 2013", "5,586 / 28,106 = **19.9%**"), ("Net margin 2014", "4,758 / 27,441 = **17.3%**"),
              ("Lost in 2014", "sales **−$665m**; net income **−$828m**"),
              ("Why", "cost of goods −1.6%, SG&A **+4.3%**"),
              ("So", "costs do not fall with sales (5.3.1)")],
        # case: signals
        ms_desc="Description: customer satisfaction scores for 2015: Chick-fil-A 86, Chipotle 83, Panera 80, all limited-service restaurants 77, "
                "Wendy's 73, Burger King 72, McDonald's 67. Right: the chain of signals from a 121-item menu to slower service, lower "
                "satisfaction, fewer young visitors and falling sales.",
        ms_t="Customer satisfaction 2015 (Exhibit 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("All chains", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="All chains", ms_drop="−6% in a year",
        ms_chain=[("Menu", "33 items in 1990, 121 in 2014"), ("Service", "189-second drive-through, about a minute slower than Wendy's"),
                  ("Satisfaction", "67, last of 17 chains"), ("Visits", "19–21-year-olds −12.9% (2011–14)"), ("Sales", "−2.4% in 2014")],
        # ---------------------------------------------------------------- 1.5 answer, McDonald's question 2
        ma_desc="Description: the answer pyramid filled for McDonald's question 2: the conclusion that McDonald's is stuck in the middle, three "
                "arguments (generic strategies, strategic groups, the customers' verdict) each with its evidence and implication, and a "
                "recommendation with a date and two indicators.",
        ma_con="**Conclusion:** McDonald's is stuck in the middle: no longer the fastest and cheapest, and not trusted on quality",
        ma_args=[("Generic strategies (6.1.1)", "its edge was cost and speed; now 121 menu items and a drive-through a minute slower than Wendy's",
                  "so it has given up the advantage that made it the leader"),
                 ("Strategic groups (3.5.1)", "Burger King attacks on price and simplicity; fast casual grows 10.5% against 6.1%",
                  "so it is squeezed from below and from above"),
                 ("Customers' verdict (Exhibit 11)", "satisfaction 67, last, −6% in a year; visits by 19–21s −12.9%",
                  "so it cannot charge for quality yet"),
                 ],
        ma_rec="**Recommendation:** go back to speed and value. Cut the menu around the five items that make 30% of sales and simplify the "
               "kitchen before adding all-day breakfast; then upgrade the core ingredients. KPIs: drive-through as fast as Wendy's and "
               "satisfaction back to 73 by 2017.",
        # rewrite
        mw_desc="Description: one McDonald's argument written twice and checked against five criteria: the weak sentence has no position, tool, "
                "evidence, number or implication; the strong one has all five.",
        mw_weak="“McDonald's is doing badly because competition is strong.”",
        mw_strong="“By Porter's generic strategies, McDonald's has lost its cost-and-speed edge…”",
        mw_wt="Weak", mw_st="Strong",
        mw_rows=[("Conclusion", "a complaint, not a position", "it has lost its edge: stuck in the middle"),
                 ("Tool", "none named", "generic strategies (6.1.1)"),
                 ("Evidence", "“competition is strong”", "the menu grew from 33 to 121 items"),
                 ("Number", "none", "drive-through 189 s, a minute slower than Wendy's"),
                 ("Implication", "none", "it no longer wins on what made it the leader")],
    ),
    "es": dict(
        pb_desc="Descripción: el proceso estratégico de El Bulli. Arriba, la misión. Análisis: mejor restaurante del mundo cinco veces, unos dos "
                "millones de solicitudes para 8.000 plazas, un restaurante que no se paga a sí mismo. Formulación: mantener la creatividad primero, "
                "tres opciones, la elección de 2011 de una fundación. Implantación: cerrar el comedor, dedicar el equipo a investigar y publicar, "
                "buscar financiación. El control vuelve al análisis.",
        pb_mis="**Misión** (2.1.1): inventar cocina nueva y servirla como un menú degustación único; el valor que manda: la creatividad primero",
        pb_cols=[("1. Análisis", "¿Dónde estamos?"), ("2. Formulación", "¿Adónde queremos ir?"), ("3. Implantación", "¿Cómo llegamos?")],
        pb_items=[["Mejor restaurante del mundo cinco veces; tres estrellas Michelin", "Unos 2 millones de solicitudes para 8.000 plazas por temporada",
                   "El restaurante no se paga solo; lo pagan libros, conferencias y asesorías"],
                  ["Mantener lo que la misión pone primero: la creatividad", "Opciones: seguir igual, rentabilizar la demanda o crear a tiempo completo",
                   "2011: dejar de servir cenas y ser una fundación de creatividad"],
                  ["Cerrar el comedor tras la temporada de 2011", "Dedicar equipo, taller y archivo a investigar y publicar",
                   "Buscar la financiación que el restaurante nunca generó"]],
        pb_loop="control: ¿sigue creando el nuevo modelo y se paga a sí mismo?",
        po_desc="Descripción: a la izquierda, el DAFO de El Bulli antes de 2011; a la derecha, tres opciones que salen de él, comprobadas frente a la "
                "misión y al dinero: seguir igual sirve a la misión pero sigue perdiendo dinero, rentabilizar la demanda paga pero diluye la "
                "creatividad, y la fundación, elegida en 2011, sirve a la misión y depende de la financiación.",
        po_swot_t="Análisis: el DAFO de El Bulli antes de 2011",
        po_swot=[["técnicas creativas propias; la mejor reputación del mundo; un equipo formado",
                  "unos 50 comensales por noche, medio año; el restaurante pierde dinero"],
                 ["demanda muy superior a sus plazas; libros, conferencias y asesoría a empresas",
                  "otras cocinas adoptan sus técnicas; la fama exige seguir siendo el primero"]],
        po_swot_h=[["Fortalezas", "Debilidades"], ["Oportunidades", "Amenazas"]],
        po_opt_t="Formulación: tres opciones, dos pruebas",
        po_tests=("Misión", "Dinero"),
        po_opts=[("A. Seguir igual", "mantener el restaurante; libros y asesorías cubren sus pérdidas", "y", "n"),
                 ("B. Rentabilizar la demanda", "más plazas, precios más altos, más restaurantes", "n", "y"),
                 ("C. Crear a tiempo completo", "dejar de servir cenas; una fundación dedicada a la creatividad", "y", "q")],
        po_chosen="elegida en 2011",
        po_note="El DAFO da las opciones; la misión es la prueba que elige una.",
        lv_desc="Descripción: los tres niveles de la estrategia apilados: corporativo, competitivo y funcional, cada uno con la pregunta que responde, "
                "las decisiones que toma y sus herramientas de la asignatura; cada nivel enmarca al de debajo y el de debajo apoya al de arriba.",
        lv_h=("Nivel", "La pregunta que responde", "Decisiones típicas", "Herramientas"),
        lv_rows=[("Corporativo", "¿En qué negocios y países está la empresa?", "entrar, crecer, integrar, diversificar, aliarse, comprar o salir",
                  "Ansoff, integración, BCG, GE (unidades 4, 7, 9)"),
                 ("Competitivo", "¿Cómo gana cada negocio a sus rivales?", "menor coste o singularidad; todo el mercado o un nicho",
                  "estrategias genéricas, Bowman, océano azul (unidad 6)"),
                 ("Funcional", "¿Cómo apoya cada área esa forma de competir?", "qué fabrica operaciones, qué promete marketing, a quién contrata RR. HH.",
                  "cadena de valor, 7S, CMI (unidades 4, 10)")],
        lv_frames="enmarca", lv_supports="apoya",
        lv_note="Cada nivel enmarca al de debajo; el de debajo debe cumplir exactamente lo que eligió el de arriba.",
        lb_desc="Descripción: El Bulli en los tres niveles antes de 2011. Corporativo: una cartera con el restaurante, un taller creativo, libros, "
                "conferencias y asesorías. Competitivo: el enfoque en diferenciación del restaurante, con unas 250 solicitudes por plaza. Funcional: "
                "creación en el taller medio año, un gran equipo de cocina, ninguna necesidad de vender, los otros negocios financiando el restaurante.",
        lb_h=("Nivel", "La pregunta", "El Bulli antes de 2011"),
        lb_rows=[("Corporativo", "¿En qué negocios está?",
                  "Una cartera: el restaurante de Cala Montjoi, un taller creativo en Barcelona, libros, conferencias y asesoría a empresas de "
                  "alimentación. El restaurante da la fama; el resto da el dinero."),
                 ("Competitivo", "¿Cómo gana el restaurante?",
                  "Enfoque en diferenciación: un menú degustación único, nuevo cada temporada, para un nicho de gastrónomos. El precio no es el "
                  "arma: unas 250 solicitudes por plaza."),
                 ("Funcional", "¿Cómo lo apoya cada área?",
                  "Creación: medio año en el taller. Cocina: un gran equipo, muchos en prácticas, para unos 50 comensales por noche. Ventas: no "
                  "hacen falta. Finanzas: los otros negocios pagan el restaurante.")],
        lf_desc="Descripción: una cadena entre niveles en El Bulli: la elección competitiva de la singularidad llevó a funciones pensadas para crear, "
                "que dieron un coste por comensal que el menú no cubría; la respuesta llegó en el nivel corporativo, con otros negocios pagando el "
                "restaurante y, en 2011, su cierre para conservar la creatividad.",
        lf_t="Sigue una elección nivel abajo, y de vuelta arriba",
        lf_boxes=[("Competitivo", "Ganar por singularidad: un menú que nadie más puede servir, nuevo cada temporada"),
                  ("Funcional", "Medio año cerrado para crear; un gran equipo para unos 50 comensales por noche"),
                  ("Resultado", "Un coste por comensal que el precio del menú no cubre: el restaurante pierde dinero"),
                  ("Corporativo", "Libros, conferencias y asesorías lo pagan; en 2011, cerrar el restaurante y conservar la creatividad")],
        lf_note="Cada nivel cumplió lo que eligió el de arriba. Hacerlo tan bien tenía un coste, y ese coste hubo que resolverlo un nivel más "
                "arriba: una decisión corporativa.",
        lt_desc="Descripción: cinco preguntas sobre El Bulli ordenadas por nivel: dejar las cenas para ser una fundación y abrir un segundo restaurante "
                "son corporativas; seguir siendo único cuando otros copian y fijar el precio frente a la demanda son competitivas; repartir el año "
                "entre taller y comedor es funcional.",
        lt_qs=["¿Debe El Bulli dejar de servir cenas y ser una fundación?", "¿Debe abrir un segundo restaurante o prestar su nombre a un hotel?",
               "¿Cómo seguir siendo único si otras cocinas copian sus técnicas?", "¿Debe cobrar más, con 250 solicitudes por plaza?",
               "¿Cómo repartir el año entre el taller y el comedor?"],
        lt_lv=[("Corporativo", "en qué negocios: crecimiento, diversificación y salida (unidad 7)"),
               ("Competitivo", "cómo gana el negocio: estrategias genéricas y reloj de Bowman (unidad 6)"),
               ("Funcional", "cómo lo apoya cada área: operaciones, personas, control (unidades 8, 10)")],
        lt_note="Fíjate en el verbo: dejar, abrir, prestar → corporativo; cobrar, seguir siendo único → competitivo; repartir → funcional.",
        mt_desc="Descripción: la pregunta de McDonald's en 2015 dividida en seis ramas del árbol de factores: mercado, competencia, clientes, empresa, "
                "rentabilidad y ejecución, cada una con su evidencia del caso y la herramienta de la asignatura que la convierte en argumento.",
        mt_root="¿Cómo está posicionado McDonald's y qué debe cambiar?",
        mt_rows=[("Mercado", "comida rápida en EE. UU.: 224.000 M$ en 2017; fast casual +10,5% frente a +6,1%", "PESTEL, tamaño\n3.2.1, 3.6.1"),
                 ("Competencia", "Burger King: carta sencilla y promociones; Wendy's: más fresca y más rápida", "Cinco fuerzas, grupos\n3.3.1, 3.5.1"),
                 ("Clientes", "los jóvenes quieren comida fresca y de confianza; visitas de 19 a 21 años −12,9%", "Curva de valor\n6.5.1"),
                 ("Empresa", "su ventaja era la rapidez; hoy 121 productos y 189 segundos en el autoservicio", "Cadena de valor, VRIO\n4.2.1, 4.3.1"),
                 ("Rentabilidad", "2014: ventas −2,4%, beneficio neto −14,8%; margen 19,9% → 17,3%", "Árbol de rentabilidad\n5.1.1"),
                 ("Ejecución", "1 de cada 5 quejas es por personal grosero; los franquiciados pagan los cambios", "7S, ciclo de RR. HH.\n10.2.1, 8.5.1")],
        mt_h=("Rama", "Evidencia del caso", "Herramienta"),
        mr_desc="Descripción: las tres preguntas de la asignatura sobre McDonald's abren tres árboles distintos: las tendencias llevan a las ramas de "
                "mercado y competencia, al PESTEL y a las cinco fuerzas; el posicionamiento lleva a competencia, clientes y empresa, a los grupos "
                "estratégicos y a las estrategias genéricas; la estrategia internacional lleva al crecimiento fuera, a la matriz de "
                "internacionalización y a CAGE.",
        mr_cols=[("Pregunta 1", "¿Qué tendencias externas amenazan más su ventaja?", "análisis externo", "mercado, competencia",
                  "PESTEL y perfil (3.2.1); cinco fuerzas (3.3.1)", "salud, vacuno más caro, un dólar fuerte sobre el ~70% de los ingresos que vienen de fuera"),
                 ("Pregunta 2", "¿Cómo está posicionado frente a sus rivales?", "nivel competitivo", "competencia, clientes, empresa",
                  "grupos estratégicos (3.5.1); estrategias genéricas (6.1.1)", "121 productos, 189 segundos en el autoservicio, satisfacción a la cola (67)"),
                 ("Pregunta 3", "¿Qué estrategia internacional sigue y funciona?", "nivel corporativo", "crecimiento fuera, empresa",
                  "matriz de internacionalización (9.2.1); CAGE (9.4.1)", "una marca y un sistema de compras; menús kosher, halal y sin vacuno donde hace falta")],
        mr_lab=("Ramas", "Herramientas", "Evidencia"),
        mr_note="La misma empresa, tres raíces: la pregunta, no la empresa, decide qué ramas dibujas.",
        mp_desc="Descripción: las seis ramas del árbol de McDonald's podadas para la pregunta de posicionamiento: empresa, competencia y clientes se "
                "quedan como los tres argumentos; la rentabilidad da el tamaño del problema en la conclusión; la ejecución pasa a la recomendación; "
                "el mercado queda como contexto porque crece.",
        mp_t="Pregunta 2, posicionamiento: ¿qué ramas la deciden?",
        mp_rows=[("Empresa", "perdió su rapidez: 121 productos, 189 segundos", "se queda: argumento 1", "green"),
                 ("Competencia", "apretada por Burger King abajo y el fast casual arriba", "se queda: argumento 2", "green"),
                 ("Clientes", "la ponen la última (67) y los jóvenes se van", "se queda: argumento 3", "green"),
                 ("Rentabilidad", "beneficio neto −14,8%: el tamaño del problema, no su causa", "en la conclusión", "blue"),
                 ("Ejecución", "personal y franquiciados: cómo se hace cualquier cambio", "en la recomendación", "orange"),
                 ("Mercado", "crece, así que no explica la caída", "una línea de contexto", "grey")],
        mp_note="Sobreviven tres ramas y se convierten en los tres argumentos de la pirámide de la respuesta (1.5.1).",
        xf_desc="Descripción: los tres cálculos que convierten un anexo en un diagnóstico: variación frente a una referencia, proporción (pesos y "
                "márgenes) y señales no financieras, que juntos dan una frase de diagnóstico cuyas cifras pasan a ser la evidencia de los argumentos.",
        xf_tab="Anexo: cifras en bruto", xf_cols=("año 1", "año 2", "plan"), xf_rows=["Ventas", "Costes", "Beneficio", "Clientes", "Plantilla"],
        xf_check="¿unidades? ¿años? ¿fuente?",
        xf_calcs=[("1. Variación frente a una referencia", "(nuevo − referencia) / referencia; la referencia es el año anterior, el plan, un rival o el mercado"),
                  ("2. Proporción", "parte / total, beneficio / ventas, por tienda o por cliente: lo que los totales esconden"),
                  ("3. Señales", "satisfacción, tiempo de servicio, quejas, rotación de personal: por qué se movió el dinero")],
        xf_diag_t="Diagnóstico", xf_diag="dónde está el problema, de qué tamaño es y por qué, en una frase",
        xf_ev="cada cifra calculada pasa a ser evidencia en un argumento (1.5.1)",
        xf_note="Transforma, nunca copies: una cifra calculada es evidencia; una copiada es decoración.",
        md_desc="Descripción: los anexos de McDonald's pasados por los tres cálculos: variación (en 2014 las ventas bajan un 2,4 por ciento, el "
                "beneficio neto un 14,8 y la acción sube un 5 por ciento frente al 36 del mercado), proporción (margen neto del 19,9 al 17,3 por "
                "ciento) y señales (satisfacción 67, la última; 189 segundos en el autoservicio; 121 productos), unidos en un diagnóstico.",
        md_tab="Los anexos, en bruto",
        md_raw=[("Anexo 2", "ventas 28.106 M$ → 27.441 M$; beneficio neto 5.586 M$ → 4.758 M$ (2013 → 2014)"),
                ("Anexo 1", "acción +5%, S&P 500 +36% (ene. 2013 a sep. 2015)"),
                ("Anexo 11", "satisfacción del cliente 71 → 67, la última de 17 cadenas"),
                ("Anexo 10", "121 productos en la carta en 2014; el texto: 33 en 1990")],
        md_calcs=[("1. Variación", "2014: ventas −2,4%, beneficio neto −14,8%; acción +5% frente al +36% del mercado"),
                  ("2. Proporción", "margen neto 19,9% → 17,3%: los costes no bajaron con las ventas"),
                  ("3. Señales", "satisfacción 67, la última; 189 segundos en el autoservicio; 121 productos")],
        md_diag="La caída es de McDonald's: perdió clientes al perder rapidez y confianza, y sus costes no bajaron con sus ventas.",
        mc_desc="Descripción: ventas y beneficio neto de McDonald's de 2010 a 2014 con su variación anual: ventas de 24,1; 27,0; 27,6; 28,1 y 27,4 "
                "miles de millones de dólares; beneficio neto de 4,9; 5,5; 5,5; 5,6 y 4,8. A la derecha: 2014 frente a 2013, el resultado de 2012 "
                "frente a su propio objetivo y la acción frente al mercado.",
        mc_t1="Ventas, mil M$ (anexo 2)", mc_t2="Beneficio neto, mil M$",
        mc_r=[("Frente al año anterior", "2014: ventas **−2,4%**, beneficio **−14,8%**"),
              ("Frente a su objetivo", "2012: beneficio operativo **+1%**; meta 6–7%"),
              ("Frente al mercado", "acción **+5%**, S&P 500 **+36%** (2013–15)"),
              ("Por tanto", "la caída es **de McDonald's**")],
        mm_desc="Descripción: margen neto de McDonald's de 2010 a 2014: 20,5; 20,4; 19,8; 19,9 y 17,3 por ciento. A la derecha: los dos márgenes "
                "calculados, los dólares perdidos en 2014 (665 millones de ventas, 828 millones de beneficio neto) y el porqué: los costes no "
                "bajaron con las ventas.",
        mm_t="Margen neto = beneficio neto / ventas",
        mm_r=[("Margen neto 2013", "5.586 / 28.106 = **19,9%**"), ("Margen neto 2014", "4.758 / 27.441 = **17,3%**"),
              ("Perdido en 2014", "ventas **−665 M$**; beneficio **−828 M$**"),
              ("Por qué", "coste de ventas −1,6%, gastos generales **+4,3%**"),
              ("Por tanto", "los costes no bajan con las ventas (5.3.1)")],
        ms_desc="Descripción: índice de satisfacción del cliente de 2015: Chick-fil-A 86, Chipotle 83, Panera 80, todas las cadenas 77, Wendy's 73, "
                "Burger King 72, McDonald's 67. A la derecha: la cadena de señales desde una carta de 121 productos hasta un servicio más lento, "
                "menos satisfacción, menos visitas de jóvenes y ventas a la baja.",
        ms_t="Satisfacción del cliente 2015 (anexo 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("Todas", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="Todas", ms_drop="−6% en un año",
        ms_chain=[("Carta", "33 productos en 1990, 121 en 2014"), ("Servicio", "189 segundos en el autoservicio, casi un minuto más que Wendy's"),
                  ("Satisfacción", "67, la última de 17 cadenas"), ("Visitas", "jóvenes de 19 a 21 años −12,9% (2011–14)"), ("Ventas", "−2,4% en 2014")],
        ma_desc="Descripción: la pirámide de la respuesta rellena para la pregunta 2 de McDonald's: la conclusión de que McDonald's está atrapado a "
                "mitad de camino, tres argumentos (estrategias genéricas, grupos estratégicos, el veredicto de los clientes) con su evidencia y su "
                "implicación, y una recomendación con fecha y dos indicadores.",
        ma_con="**Conclusión:** McDonald's está atrapado a mitad de camino: ya no es el más rápido y barato, y no inspira confianza en calidad",
        ma_args=[("Estrategias genéricas (6.1.1)", "su ventaja era coste y rapidez; hoy 121 productos y un autoservicio un minuto más lento que Wendy's",
                  "por tanto, ha renunciado a la ventaja que lo hizo líder"),
                 ("Grupos estratégicos (3.5.1)", "Burger King ataca con precio y sencillez; el fast casual crece un 10,5% frente al 6,1%",
                  "por tanto, lo aprietan desde abajo y desde arriba"),
                 ("Veredicto del cliente (anexo 11)", "satisfacción 67, la última, −6% en un año; visitas de 19 a 21 años −12,9%",
                  "por tanto, aún no puede cobrar por calidad"),
                 ],
        ma_rec="**Recomendación:** volver a la rapidez y al precio. Recortar la carta en torno a los cinco productos que hacen el 30% de las ventas "
               "y simplificar la cocina antes de añadir el desayuno todo el día; después, mejorar los ingredientes básicos. KPI: autoservicio tan "
               "rápido como Wendy's y satisfacción de nuevo en 73 en 2017.",
        mw_desc="Descripción: un argumento sobre McDonald's escrito dos veces y comprobado con cinco criterios: la frase débil no tiene posición, "
                "herramienta, evidencia, cifra ni implicación; la sólida tiene las cinco.",
        mw_weak="«A McDonald's le va mal porque la competencia es fuerte».",
        mw_strong="«Según las estrategias genéricas de Porter, McDonald's ha perdido su ventaja de coste y rapidez…»",
        mw_wt="Débil", mw_st="Sólida",
        mw_rows=[("Conclusión", "una queja, no una posición", "ha perdido su ventaja: a mitad de camino"),
                 ("Herramienta", "ninguna", "estrategias genéricas (6.1.1)"),
                 ("Evidencia", "«la competencia es fuerte»", "la carta pasó de 33 a 121 productos"),
                 ("Cifra", "ninguna", "autoservicio de 189 s, un minuto más lento que Wendy's"),
                 ("Implicación", "ninguna", "ya no gana en lo que lo hizo líder")],
    ),
}

TONE3 = ["solid_blue", "solid_orange", "solid_green"]


# ==================================================================== 1.1 the process, applied to El Bulli
def ex_bulli_process(L):
    """Case: the strategy process filled with El Bulli: the three course questions are the three phases."""
    w = W[L]
    s = Svg(640, 336, w["pb_desc"])
    _box(s, 20, 10, 600, 40, w["pb_mis"], tone="blue", size=10.5, pad=2)
    for i, ((head, q), items) in enumerate(zip(w["pb_cols"], w["pb_items"])):
        x = 20 + i * 205
        s.arrow(x + 95, 51, x + 95, 64, color="blue", sw=1.3)
        _box(s, x, 66, 190, 44, q, title=head, tone=TONE3[i], size=11, title_size=11.5)
        for j, it in enumerate(items):
            tone = "orange" if (i, j) == (1, 2) else ("dashed" if (i, j) == (2, 2) else "white")
            _box(s, x, 118 + j * 54, 190, 48, it, tone=tone, size=10.5, bold=(i, j) == (1, 2))
    s.arrow(212, 196, 223, 196, color="fg", sw=1.6)
    s.arrow(417, 196, 428, 196, color="fg", sw=1.6)
    s.arrow(525, 284, 115, 284, color="red", curve=-20, label=w["pb_loop"], lsize=10.5, loff=(0, 26), dash="5 3")
    return s.render()


def _mark(s, x, y, m):
    tone, t = {"y": ("solid_green", "✓"), "n": ("solid_red", "✗"), "q": ("solid_orange", "?")}[m]
    s.circle(x, y, 11, tone=tone, text=t, size=12, bold=True)


def ex_bulli_options(L):
    """Case: El Bulli's SWOT gives three options; the mission and the money test them."""
    w = W[L]
    s = Svg(640, 300, w["po_desc"])
    s.text(155, 18, w["po_swot_t"], size=11, bold=True)
    s.matrix(20, 30, 270, 220, 2, 2, w["po_swot"], titles=w["po_swot_h"], tones=[["green", "red"], ["blue", "orange"]], size=10, gap=6)
    s.arrow(296, 140, 326, 140, color="muted", sw=1.6)
    s.text(430, 18, w["po_opt_t"], size=11, bold=True)
    s.text(556, 40, w["po_tests"][0], size=10, bold=True, color="muted")
    s.text(600, 40, w["po_tests"][1], size=10, bold=True, color="muted")
    for i, (t, b, m1, m2) in enumerate(w["po_opts"]):
        y = 50 + i * 68
        chosen = i == 2
        _box(s, 330, y, 200, 58, b, title=t, tone="green" if chosen else "white", size=10, title_size=10.5, sw=2 if chosen else 1.2)
        _mark(s, 556, y + 29, m1)
        _mark(s, 600, y + 29, m2)
    s.pill(430, 254, w["po_chosen"], tone="solid_green", size=10, anchor="middle")
    s.text(320, 292, w["po_note"], size=10.5, color="muted", italic=True)
    return s.render()


# ==================================================================== 1.2 the levels: framework and El Bulli
def fig_levels(L):
    """The framework alone: three levels, each with its question, its typical decisions and its course tools."""
    w = W[L]
    s = Svg(640, 290, w["lv_desc"])
    for x, t in zip((85, 245, 408, 555), w["lv_h"]):
        s.text(x, 18, t, size=10.5, color="muted", bold=True)
    for i, (lvl, q, dcs, tools) in enumerate(w["lv_rows"]):
        y = 30 + i * 82
        _box(s, 20 + i * 10, y, 130 - i * 20, 58, lvl, tone=TONE3[i], size=12, bold=True)
        s.arrow(150 - i * 10, y + 29, 163, y + 29, color="muted", sw=1.2)
        _box(s, 165, y, 160, 58, q, tone="white", size=10.5)
        _box(s, 333, y, 150, 58, dcs, tone="grey", size=10)
        _box(s, 491, y, 129, 58, tools, tone="blue", size=10)
        if i < 2:
            s.arrow(72, y + 60, 72, y + 80, color="fg", sw=1.4, label=w["lv_frames"], loff=(-5, 4), lsize=9.5, lanchor="end")
            s.arrow(98, y + 80, 98, y + 60, color="green", sw=1.4, label=w["lv_supports"], loff=(5, 4), lsize=9.5, lanchor="start")
    s.text(320, 280, w["lv_note"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_bulli_levels(L):
    """Case: El Bulli before 2011 at the three levels."""
    w = W[L]
    s = Svg(640, 300, w["lb_desc"])
    for x, t in zip((85, 247, 482), w["lb_h"]):
        s.text(x, 18, t, size=10.5, color="muted", bold=True)
    for i, (lvl, q, body) in enumerate(w["lb_rows"]):
        y = 30 + i * 90
        _box(s, 20 + i * 10, y, 130 - i * 20, 74, lvl, tone=TONE3[i], size=12, bold=True)
        s.arrow(150 - i * 10, y + 37, 163, y + 37, color="muted", sw=1.2)
        _box(s, 165, y, 165, 74, q, tone="white", size=11)
        s.arrow(331, y + 37, 343, y + 37, color="muted", sw=1.2)
        _box(s, 345, y, 275, 74, body, tone=["blue", "orange", "green"][i], size=10)
        if i < 2:
            s.arrow(85, y + 76, 85, y + 88, color="fg", sw=1.3)
    return s.render()


def ex_bulli_fit(L):
    """Case: one competitive choice followed down to the functions, its cost, and the corporate answer."""
    w = W[L]
    s = Svg(640, 250, w["lf_desc"])
    s.text(320, 18, w["lf_t"], size=11.5, bold=True)
    tones = [("orange", "solid_orange"), ("green", "solid_green"), ("red", "solid_red"), ("blue", "solid_blue")]
    for i, (lvl, body) in enumerate(w["lf_boxes"]):
        x = 20 + i * 152
        s.pill(x + 68, 34, lvl, tone=tones[i][1], size=10.5, anchor="middle")
        _box(s, x, 64, 136, 112, body, tone=tones[i][0], size=10.5, bold=i == 3)
        if i:
            s.arrow(x - 15, 120, x - 1, 120, color="fg", sw=1.5)
    _box(s, 20, 192, 600, 48, w["lf_note"], tone="grey", size=10.5)
    return s.render()


def ex_bulli_triage(L):
    """Case: five El Bulli questions placed at their level."""
    w = W[L]
    s = Svg(640, 292, w["lt_desc"])
    lv = [(12, 86, "solid_blue", "blue"), (104, 86, "solid_orange", "orange"), (196, 70, "solid_green", "green")]
    for (y, h, tone, _), (t, b) in zip(lv, w["lt_lv"]):
        _box(s, 410, y, 210, h, b, title=t, tone=tone, size=10.5, title_size=11.5)
    for i, q in enumerate(w["lt_qs"]):
        y = 14 + i * 50
        _box(s, 20, y, 300, 40, q, tone="white", size=10.5)
        c = lv[0 if i < 2 else (1 if i < 4 else 2)][3]
        s.arrow(321, y + 20, 409, y + 20, color=c, sw=1.4)
    s.text(320, 284, w["lt_note"], size=10.5, color="muted", italic=True)
    return s.render()


# ==================================================================== 1.3 the factor tree, applied to McDonald's
def ex_mcd_tree(L):
    """Case: McDonald's positioning question split into six branches, each with case evidence and its course tool."""
    w = W[L]
    s = Svg(640, 314, w["mt_desc"])
    top, rh, gap = 30, 40, 6
    for x, t in zip((206, 378, 563), w["mt_h"]):
        s.text(x, 18, t, size=10.5, color="muted", bold=True)
    mids = [top + i * (rh + gap) + rh / 2 for i in range(len(w["mt_rows"]))]
    mid = (mids[0] + mids[-1]) / 2
    _box(s, 20, mid - 55, 120, 110, w["mt_root"], tone="solid_orange", size=11.5, bold=True, pad=2)
    s.line(140, mid, 148, mid, color="muted", sw=1.3)
    s.line(148, mids[0], 148, mids[-1], color="muted", sw=1.3)
    for i, (b, ev, tool) in enumerate(w["mt_rows"]):
        y = top + i * (rh + gap)
        s.line(148, mids[i], 156, mids[i], color="muted", sw=1.3)
        _box(s, 156, y, 100, rh, b, tone="grey", size=10.5, bold=True, pad=2)
        _box(s, 262, y, 232, rh, ev, tone="orange", size=9.5, pad=2)
        s.arrow(495, mids[i], 505, mids[i], color="blue", sw=1.3)
        _box(s, 506, y, 114, rh, tool, tone="blue", size=9.5, bold=True, pad=0)
    return s.render()


def ex_mcd_roots(L):
    """Case: McDonald's three course questions open three different trees."""
    w = W[L]
    s = Svg(640, 336, w["mr_desc"])
    for i, (qn, q, phase, br, tools, ev) in enumerate(w["mr_cols"]):
        x = 20 + i * 207
        _box(s, x, 10, 186, 64, q, title=qn, tone="solid_dark", size=10.5, title_size=11)
        s.pill(x + 93, 82, phase, tone=["blue", "orange", "blue"][i], size=10, anchor="middle")
        s.arrow(x + 93, 103, x + 93, 113, color="muted", sw=1.2)
        _box(s, x, 114, 186, 46, br, title=w["mr_lab"][0], tone="grey", size=10.5, title_size=10.5)
        s.arrow(x + 93, 161, x + 93, 171, color="muted", sw=1.2)
        _box(s, x, 172, 186, 58, tools, title=w["mr_lab"][1], tone="blue", size=10.5, title_size=10.5)
        s.arrow(x + 93, 231, x + 93, 241, color="muted", sw=1.2)
        _box(s, x, 242, 186, 70, ev, title=w["mr_lab"][2], tone="orange", size=10, title_size=10.5)
    s.text(320, 330, w["mr_note"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mcd_prune(L):
    """Case: the six branches pruned for the positioning question: three stay as arguments."""
    w = W[L]
    s = Svg(640, 314, w["mp_desc"])
    s.text(320, 18, w["mp_t"], size=11.5, bold=True)
    for i, (b, f, verdict, tone) in enumerate(w["mp_rows"]):
        y = 30 + i * 42
        keep = tone == "green"
        _box(s, 20, y, 112, 36, b, tone="grey", size=10.5, bold=True)
        _box(s, 140, y, 270, 36, f, tone="white", size=10, sw=1.2)
        s.arrow(412, y + 18, 432, y + 18, color=tone if tone != "grey" else "muted", sw=1.4)
        _box(s, 434, y, 186, 36, verdict, tone=("solid_green" if keep else tone), size=10.5, bold=keep)
        if i == 2:
            s.line(20, y + 40, 620, y + 40, color="line", sw=1, dash="4 3")
    s.text(320, 300, w["mp_note"], size=10.5, color="muted", italic=True)
    return s.render()


# ==================================================================== 1.4 the exhibits: framework and McDonald's
def fig_exhibits(L):
    """The framework alone: a raw exhibit, the three calculations and the diagnosis they give."""
    w = W[L]
    s = Svg(640, 300, w["xf_desc"])
    # the raw table
    s.rect(20, 30, 180, 200, fill="white", stroke="line", rx=6)
    s.text(110, 20, w["xf_tab"], size=11, bold=True)
    for j, c in enumerate(w["xf_cols"]):
        s.text(108 + j * 34, 50, c, size=8.5, color="muted", bold=True)
    for i, r in enumerate(w["xf_rows"]):
        y = 62 + i * 32
        s.rect(26, y, 168, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=3)
        s.text(32, y + 17, r, size=9.5, anchor="start")
        for j in range(3):
            s.rect(96 + j * 34, y + 9, 24 - (i + j) % 3 * 4, 8, fill="light", stroke="light", rx=2)
    s.text(110, 250, w["xf_check"], size=10, color="muted", italic=True)
    # the three calculations
    tones = ["blue", "orange", "green"]
    ys = [30, 110, 190]
    for (t, b), y, tone in zip(w["xf_calcs"], ys, tones):
        _box(s, 232, y, 226, 72, b, title=t, tone=tone, size=10, title_size=10.5)
        s.arrow(202, 130, 230, y + 36, color="muted", sw=1.2)
        s.arrow(459, y + 36, 486, 120, color="muted", sw=1.2)
    _box(s, 488, 70, 132, 100, w["xf_diag"], title=w["xf_diag_t"], tone="solid_blue", size=10.5, title_size=12)
    _box(s, 488, 182, 132, 80, w["xf_ev"], tone="grey", size=10)
    s.arrow(554, 171, 554, 181, color="muted", sw=1.2)
    s.text(320, 290, w["xf_note"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mcd_diag(L):
    """Case: McDonald's exhibits through the three calculations into one diagnosis (same layout as the framework)."""
    w = W[L]
    s = Svg(640, 300, w["md_desc"])
    s.text(110, 20, w["md_tab"], size=11, bold=True)
    for i, (ex, raw) in enumerate(w["md_raw"]):
        y = 28 + i * 60
        _box(s, 20, y, 182, 54, raw, title=ex, tone="grey", size=9.5, title_size=10, pad=6, align="start")
    tones = ["blue", "orange", "green"]
    for i, ((t, b), tone) in enumerate(zip(w["md_calcs"], tones)):
        y = 30 + i * 80
        _box(s, 232, y, 226, 70, b, title=t, tone=tone, size=10.5, title_size=10.5)
        s.arrow(203, 140, 230, y + 35, color="muted", sw=1.2)
        s.arrow(459, y + 35, 486, 140, color="muted", sw=1.2)
    _box(s, 488, 60, 132, 160, w["md_diag"], tone="solid_blue", size=11, bold=True)
    return s.render()


def _bars(s, L, x0, base, vals, k, step, bw, color, title, ty, prev=None, gsize=9.5):
    s.text(x0 - 6, ty, title, size=10.5, bold=True, anchor="start")
    for i, (yr, v) in enumerate(zip(YEARS, vals)):
        bx = x0 + i * step
        h = v / 1000 * k
        red = i == len(vals) - 1
        c = C["red"] if red else color
        s.rect(bx, base - h, bw, h, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, base - h - 4, dec(L, v / 1000), size=10, bold=True, color="red" if red else "fg")
        s.text(bx + bw / 2, base + 12, str(yr), size=9.5, color="muted")
        if i:
            g = 100 * (v / vals[i - 1] - 1)
            s.text(bx + bw / 2, base + 24, pc(L, g, sign=True), size=gsize, bold=True, color="red" if g < 0 else "green")
    s.line(x0 - 6, base, x0 + 4 * step + bw + 6, base, color="muted")


def ex_mcd_change(L):
    """Case: change against three references: last year, the firm's own goal, the market."""
    w = W[L]
    s = Svg(640, 300, w["mc_desc"])
    _bars(s, L, 36, 128, SALES, 3.3, 58, 38, C["blue"], w["mc_t1"], 18)
    _bars(s, L, 36, 268, NETI, 13, 58, 38, C["blue"], w["mc_t2"], 168)
    rows(s, 352, 26, 270, w["mc_r"], rh=46)
    return s.render()


def ex_mcd_ratio(L):
    """Case: proportion; the net margin by year and why it fell in 2014."""
    w = W[L]
    s = Svg(640, 290, w["mm_desc"])
    s.text(170, 18, w["mm_t"], size=11, bold=True)
    base, k = 246, 9.5
    for i, (yr, sv, nv) in enumerate(zip(YEARS, SALES, NETI)):
        m = 100 * nv / sv
        bx = 40 + i * 58
        red = i == 4
        c = C["red"] if red else C["blue"]
        s.rect(bx, base - m * k, 40, m * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + 20, base - m * k - 5, pc(L, m), size=10.5, bold=True, color="red" if red else "fg")
        s.text(bx + 20, base + 14, str(yr), size=10, color="muted")
    s.line(30, base, 320, base, color="muted")
    rows(s, 350, 26, 274, w["mm_r"], rh=46)
    return s.render()


def ex_mcd_signals(L):
    """Case: non-financial signals; customer satisfaction against rivals and the chain from menu to sales."""
    w = W[L]
    s = Svg(640, 320, w["ms_desc"])
    s.text(170, 18, w["ms_t"], size=11, bold=True)
    x0, k = 118, 2.1
    for i, (n, v) in enumerate(w["ms_bars"]):
        y = 34 + i * 36
        mcd, avg = n == w["ms_mcd"], n == w["ms_avg"]
        c = C["red"] if mcd else (C["muted"] if avg else C["blue"])
        s.text(x0 - 6, y + 15, n, size=10, bold=mcd, anchor="end", color="red" if mcd else "fg")
        s.rect(x0, y + 3, v * k, 18, fill=c, stroke=c, rx=2, opacity=0.85 if not avg else 0.5)
        s.text(x0 + v * k + 5, y + 16, str(v), size=10.5, bold=True, anchor="start", color="red" if mcd else "fg")
        if mcd:
            s.text(x0 + v * k + 26, y + 16, w["ms_drop"], size=10, anchor="start", color="red")
    s.line(x0, 30, x0, 290, color="muted")
    for i, (t, b) in enumerate(w["ms_chain"]):
        y = 14 + i * 61
        _box(s, 400, y, 220, 48, b, title=t, tone="red" if i == 4 else "orange", size=10, title_size=10.5)
        if i:
            s.arrow(510, y - 12, 510, y - 1, color="fg", sw=1.3)
    return s.render()


# ==================================================================== 1.5 the answer, McDonald's question 2
def ex_mcd_pyramid(L):
    """Case: the pyramid filled for McDonald's question 2."""
    w = W[L]
    s = Svg(640, 332, w["ma_desc"])
    _box(s, 40, 8, 560, 46, w["ma_con"], tone="solid_blue", size=11, pad=18)
    for i, (t, ev, so) in enumerate(w["ma_args"]):
        x = 20 + i * 205
        s.line(320, 54, x + 95, 70, color="blue", sw=1.2)
        _box(s, x, 70, 190, 90, ev, title=t, tone="blue", size=10.5, title_size=10.5)
        s.arrow(x + 95, 161, x + 95, 173, color="fg", sw=1.3)
        _box(s, x, 174, 190, 44, so, tone="orange", size=10.5)
    _box(s, 20, 234, 600, 84, w["ma_rec"], tone="green", size=10.5, pad=16, align="start")
    return s.render()


def ex_mcd_rewrite(L):
    """Case: one McDonald's argument written weak and strong, checked against five criteria."""
    w = W[L]
    s = Svg(640, 322, w["mw_desc"])
    _box(s, 140, 8, 170, 66, w["mw_weak"], title=w["mw_wt"], tone="red", size=10.5, title_size=11)
    _box(s, 320, 8, 300, 66, w["mw_strong"], title=w["mw_st"], tone="green", size=10.5, title_size=11)
    for i, (c, weak, strong) in enumerate(w["mw_rows"]):
        y = 84 + i * 46
        _box(s, 20, y, 110, 40, c, tone="solid_dark", size=10.5, bold=True)
        for x, wd, ok, t in [(140, 170, False, weak), (320, 300, True, strong)]:
            s.rect(x, y, wd, 40, fill="white", stroke="line", rx=6)
            s.text(x + 14, y + 25, "✓" if ok else "✗", size=14, bold=True, color="green" if ok else "red")
            _box(s, x + 26, y, wd - 30, 40, t, tone="none", size=10.5, align="start", pad=6)
    return s.render()
