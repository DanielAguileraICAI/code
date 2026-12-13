"""Unit 1, the exam method: two framework figures (levels, exhibits) and the case figures, in English (L="en") or Spanish (L="es").
Cases: LEGO's 2003 to 2008 turnaround for the process and the levels; McDonald's (module 2) for the exhibits and the
answer. LEGO figures are rounded public facts; the profit curve of ex_lego_curve is a sketch of its shape only.
McDonald's figures come from the course case and its exhibits ($ millions, 2010 to 2014): sales 24,075 / 27,006 / 27,567 / 28,106 /
27,441; net income 4,946 / 5,503 / 5,465 / 5,586 / 4,758; cost of goods sold 15,704 (2013) and 15,446 (2014); SG&A 2,386 and 2,488."""
from svg import Svg, C, wrap, text_width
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
        # ---------------------------------------------------------------- 1.1 process, LEGO 2003 to 2014
        gc_desc="Description: left, LEGO's strategy process as four cards: analysis in 2003 and 2004 (sales down over a quarter, heavy losses, "
                "too many unique parts, ventures far from the brick), formulation in 2004 (back to the core brick, survive first and then grow), "
                "implementation from 2004 to 2008 (halve the parts, sell the parks, license the games, fix the supply chain) and control on the "
                "results. Right, a sketch of net profit from 2003 to 2014 with the phases as bars under it: a loss of about 1.9 billion Danish "
                "kroner in 2004, profit again in 2005, and the world's largest toy maker by sales in 2014.",
        gc_cards=[("1. Analysis, 2003–04", "sales down over a quarter, heavy losses, too many unique parts, parks, games and clothes losing money", "blue"),
                  ("2. Formulation, 2004", "back to the core brick: survive first, then grow", "orange"),
                  ("3. Implementation, 2004–08", "halve the unique parts, sell the parks, license the games, fix the supply chain", "green"),
                  ("Control", "results against the objectives: profit in 2005, the largest toy maker by sales in 2014", "red")],
        gc_zero="profit = 0", gc_sketch="curve: illustrative shape",
        gc_pts=("2004: loss of about DKK 1.9bn", "2005: profit again", "2014: No. 1 toy maker"),
        # SWOT, options and the choice
        gs_desc="Description: left, LEGO's SWOT around 2004 with numbered items; right, three options it opens, each tagged with the SWOT items "
                "it comes from and tested on two counts: does it stop the losses, and does it build on LEGO's strengths. Carrying on diversifying "
                "and a price war fail; going back to the core brick, surviving first (weaknesses against threats) and then growing (strengths "
                "with opportunities), passes both and was chosen in 2004. Below, the result: profit again in 2005 and, by 2014, the world's "
                "largest toy maker by sales.",
        gs_t="Analysis: LEGO's SWOT around 2004",
        gs_h=[["Strengths", "Weaknesses"], ["Opportunities", "Threats"]],
        gs_q=[[[("S1", "a brick system and a brand parents trust"), ("S2", "hit themes: Star Wars (licensed since 1999), Bionicle")],
               [("W1", "too many unique parts: high costs"), ("W2", "parks, games, clothes that lose money"), ("W3", "a slow, costly supply chain")]],
              [[("O1", "adult fans and online communities"), ("O2", "blockbuster films to license")],
               [("T1", "video games take children's play time"), ("T2", "cheaper compatible bricks")]]],
        gs_ot="Formulation: three options, two tests",
        gs_tests=("Survive", "Strengths"),
        gs_from="from",
        gs_opts=[("A. Carry on diversifying", [("more parks, games and clothes on the brand", ["S1", "O2"])], "n", "q"),
                 ("B. Fight on price", [("cheaper sets to match the copies", ["T2"])], "n", "n"),
                 ("C. Back to the core brick", [("1. Survive (WT): drop what is not the brick, halve the parts", ["W1", "W2", "W3", "×", "T1", "T2"]),
                                                ("2. Then grow (SO): licensed themes, adult fans", ["S1", "S2", "×", "O1", "O2"])], "y", "y")],
        gs_chosen="chosen in 2004",
        gs_res="**It worked:** back in profit in 2005; in 2014 its half-year sales passed Mattel's, making it the world's largest toy maker.",
        # implementation: weakness -> move -> control
        gm_desc="Description: each implementation move answers a weakness of the SWOT. Too many unique parts: halve them and give every new set "
                "a cost target, 2004 to 2006, kept. Parks, games and clothes losing money: sell about 70 percent of the Legoland parks to Merlin "
                "and license the video games, 2005, kept. A slow, costly supply chain: outsource production to Flextronics in 2006; it did not "
                "deliver and was taken back in-house in 2008. Below, the result: a loss of about 1.9 billion kroner in 2004 became a profit in 2005.",
        gm_h=("SWOT weakness", "Move", "Year", "Control"),
        gm_rows=[("W1", "too many unique parts", "Halve the unique parts; a cost target for every new set", "2004–06", "y", "kept"),
                 ("W2", "parks, games, clothes losing money", "Sell about 70% of the Legoland parks to Merlin; license the video games", "2005", "y", "kept"),
                 ("W3", "a slow, costly supply chain", "Outsource production to Flextronics", "2006", "n", "did not deliver: back in-house, 2008")],
        gm_res="**Result:** a loss of about DKK 1.9bn in 2004 became a profit in 2005, and the cash freed by the sales paid for growth from the brick.",
        # ---------------------------------------------------------------- 1.2 levels: framework
        lv_desc="Description: the three levels of strategy stacked: corporate, competitive and functional, each with the question it answers, the "
                "decisions it takes and the course tools for it; each level frames the one below, and the one below supports the one above.",
        lv_h=("Level", "The question it answers", "Typical decisions", "Course tools"),
        lv_rows=[("Corporate", "Which businesses and countries is the company in?", "enter, grow, integrate, diversify, ally, buy or leave",
                  "Ansoff, integration, BCG, GE"),
                 ("Competitive", "How does each business win against its rivals?", "lower cost or uniqueness; whole market or a niche",
                  "generic strategies, Bowman, blue ocean"),
                 ("Functional", "How does each area support that way of competing?", "what operations makes, marketing promises, HR hires, finance funds",
                  "value chain, 7S, BSC")],
        lv_frames="frames", lv_supports="supports",
        lv_note="Each level frames the one below; the one below must deliver exactly what the one above chose.",
        # case: three levels, LEGO, drawn as nested boxes
        gl_desc="Description: LEGO's three levels from 2004 drawn as boxes inside boxes. The corporate box holds the businesses: the Legoland parks, "
                "about 70 percent sold to Merlin in 2005, and the video games, licensed out, move outside the core; the toy business is kept. "
                "Inside it, the competitive strategy: a premium price for a system of play, refreshed by licensed themes such as Star Wars. Inside "
                "that, three functions: operations with about half the unique parts and a supply chain that delivers, marketing to adult fans "
                "and LEGO Ideas, product development to a cost target.",
        gl_corp="Corporate: which businesses does LEGO keep?",
        gl_out=[("Legoland parks", "about 70% sold to Merlin (owned by Blackstone), 2005"), ("Video games", "licensed to outside studios"),
                ("Side ventures", "cut back to focus on the brick")],
        gl_outlab="out of the core",
        gl_keep="kept: the core",
        gl_comp="Competitive: how does the toy business win?",
        gl_comp_t="A premium price for a system of play in which every brick fits every other, refreshed by licensed themes such as Star Wars",
        gl_func="Functional: how does each area support it?",
        gl_funcs=[("Operations", "about half the unique parts; a supply chain that delivers"), ("Marketing", "adult fans and LEGO Ideas"),
                  ("Product development", "every new set to a cost target")],
        # case: fit, before and from 2004
        gf_desc="Description: two chains of LEGO's levels. Before 2004, misaligned: businesses far from the brick, new lines with few classic bricks, "
                "thousands of new parts and costly supply, ending in a loss of about 1.9 billion kroner. From 2004, aligned: keep the brick, a "
                "premium for the system of play, half the parts, cost targets and reliable supply, ending in profit in 2005 and the largest toy "
                "maker by 2014.",
        gf_heads=("Before 2004: the levels pull apart", "From 2004: each serves the one above"),
        gf_lv=("Corporate", "Competitive", "Functional", "Result"),
        gf_rows=[["parks, video games, clothing: far from the brick", "new lines with few classic bricks: the edge blurs",
                  "thousands of new parts; costly, late supply", "a loss of about DKK 1.9bn in 2004"],
                 ["keep the brick; sell or license the rest", "a premium for the system of play, plus licensed themes",
                  "half the parts, cost targets, reliable supply", "profit in 2005; the largest toy maker by 2014"]],
        # case: triage
        gt_desc="Description: five LEGO questions sorted by level: selling the Legoland parks and making or licensing the video games are "
                "corporate; cutting prices against cheaper bricks and targeting adult fans are competitive; limiting the new parts designers "
                "create is functional.",
        gt_qs=["Should LEGO sell its Legoland parks?", "Should it make its own video games or license them out?",
               "Should it cut prices to fight cheaper compatible bricks?", "Should it target adult fans as well as children?",
               "Should designers be limited in the new parts they create?"],
        gt_lv=[("Corporate", "which businesses: growth, diversification and exit"),
               ("Competitive", "how the business wins: generic strategies and Bowman's clock"),
               ("Functional", "how each area supports it: operations, people, control")],
        gt_note="Read the verb: sell, make or license → corporate; cut prices, target → competitive; limit the parts → functional.",
        # ---------------------------------------------------------------- 1.3 exhibits: framework
        xf_desc="Description: the three calculations that turn an exhibit into a diagnosis: change against a reference, proportion (shares and "
                "margins) and non-financial signals, which together give one diagnosis sentence whose numbers become evidence in the arguments.",
        xf_tab="Exhibit: raw figures", xf_cols=("year 1", "year 2", "plan"), xf_rows=["Sales", "Costs", "Profit", "Customers", "Staff"],
        xf_check="units? years? source?",
        xf_calcs=[("1. Change against a reference", "(new − reference) / reference; the reference is last year, the plan, a rival or the market"),
                  ("2. Proportion", "part / total, profit / sales, per store or per customer: what the totals hide"),
                  ("3. Signals", "satisfaction, service time, complaints, staff turnover: why the money moved")],
        xf_diag_t="Diagnosis", xf_diag="where the problem is, how big it is and why, in one sentence",
        xf_ev="each calculated number becomes evidence in an argument",
        xf_note="Transform, never copy: a calculated number is evidence; a copied one is decoration.",
        # case: diagnosis
        dg_desc="Description: McDonald's diagnosis built from its exhibits as one big number and its drivers. How big: net income down 14.8 "
                "percent in 2014 on sales down 2.4 percent. Where: in McDonald's, not the market, since its shares rose 5 percent against 36 for "
                "the S&P 500. Why: it lost customers (satisfaction 67, last of 17 chains; a 189-second drive-through; 121 menu items) and its "
                "costs did not fall with its sales (net margin from 19.9 to 17.3 percent). Below, the diagnosis in one sentence.",
        dg_big=("How big?", "−14.8%", "net income in 2014", "on sales −2.4%", "change", "blue"),
        dg_where=("Where? In McDonald's, not the market", "change", "blue", [("McDonald's shares", 5), ("S&P 500", 36)], "Jan 2013 to Sep 2015"),
        dg_why=[("Why? It lost customers", "signals", "green", "satisfaction 67, last of 17 chains; a 189-second drive-through; 121 menu items"),
                ("Why? Costs did not fall with sales", "proportion", "orange", "net margin 19.9% → 17.3%: losing $665m of sales cost $828m of net income")],
        dg_diag="**Diagnosis:** the slump is McDonald's own: it lost customers by losing speed and trust, and its costs did not fall with its sales.",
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
              ("So", "costs do not fall with sales")],
        # case: signals
        ms_desc="Description: customer satisfaction scores for 2015: Chick-fil-A 86, Chipotle 83, Panera 80, all limited-service restaurants 77, "
                "Wendy's 73, Burger King 72, McDonald's 67. Right: the chain of signals from a 121-item menu to slower service, lower "
                "satisfaction, fewer young visitors and falling sales.",
        ms_t="Customer satisfaction 2015 (Exhibit 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("All chains", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="All chains", ms_drop="−6% in a year",
        ms_chain=[("Menu", "33 items in 1990, 121 in 2014"), ("Service", "189-second drive-through, about a minute slower than Wendy's"),
                  ("Satisfaction", "67, last of 17 chains"), ("Visits", "19–21-year-olds −12.9% (2011–14)"), ("Sales", "−2.4% in 2014")],
        # ---------------------------------------------------------------- 1.4 answer, McDonald's question 2
        wa_desc="Description: an answer to McDonald's question 2 as it would be written, each part tagged in the margin: first the conclusion "
                "that it is stuck in the middle; then three arguments, each in three beats (tool, data, so): generic strategies, strategic groups "
                "and the customers' verdict; last a recommendation with what, how, when and two indicators.",
        wa_tags=("Conclusion", "Argument 1", "Argument 2", "Argument 3", "Recommendation"),
        wa_beats=("tool", "data", "so"),
        wa_con="**McDonald's is stuck in the middle:** no longer the fastest and cheapest, and not trusted on quality.",
        wa_args=[("Porter's generic strategies: its edge was cost and speed.",
                  "Now 121 menu items and a drive-through a minute slower than Wendy's.",
                  "it has given up the advantage that made it the leader."),
                 ("Strategic groups: it sits between two groups.",
                  "Burger King attacks on price and simplicity; fast casual grows 10.5% against 6.1%.",
                  "it is squeezed from below and from above."),
                 ("The customers' verdict (Exhibit 11): they rate it last.",
                  "Satisfaction 67, last of 17 chains, −6% in a year; visits by 19–21-year-olds −12.9%.",
                  "it cannot charge for quality yet.")],
        wa_rec=["**What and how:** go back to speed and value. Cut the menu around the five items that make 30% of sales and simplify the kitchen "
                "before adding all-day breakfast; then upgrade the core ingredients.",
                "**When and KPIs:** by 2017, a drive-through as fast as Wendy's and satisfaction back to 73."],
        # rewrite
        mw_desc="Description: one McDonald's argument written twice and checked against five criteria: the weak sentence has no position, tool, "
                "evidence, number or implication; the strong one has all five.",
        mw_weak="“McDonald's is doing badly because competition is strong.”",
        mw_strong="“By Porter's generic strategies, McDonald's has lost its cost-and-speed edge…”",
        mw_wt="Weak", mw_st="Strong",
        mw_rows=[("Conclusion", "a complaint, not a position", "it has lost its edge: stuck in the middle"),
                 ("Tool", "none named", "generic strategies"),
                 ("Evidence", "“competition is strong”", "the menu grew from 33 to 121 items"),
                 ("Number", "none", "drive-through 189 s, a minute slower than Wendy's"),
                 ("Implication", "none", "it no longer wins on what made it the leader")],
    ),
    "es": dict(
        gc_desc="Descripción: a la izquierda, el proceso estratégico de LEGO en cuatro tarjetas: análisis en 2003 y 2004 (ventas más de un cuarto "
                "más bajas, grandes pérdidas, demasiadas piezas únicas, negocios lejos del ladrillo), formulación en 2004 (volver al ladrillo, "
                "primero sobrevivir y después crecer), implantación de 2004 a 2008 (reducir a la mitad las piezas, vender los parques, ceder en "
                "licencia los juegos, arreglar la cadena de suministro) y control sobre los resultados. A la derecha, un esbozo del beneficio neto "
                "de 2003 a 2014 con las fases como barras debajo: una pérdida de unos 1.900 millones de coronas danesas en 2004, beneficios de nuevo "
                "en 2005 y el mayor fabricante de juguetes del mundo por ventas en 2014.",
        gc_cards=[("1. Análisis, 2003–04", "ventas más de un 25% abajo, grandes pérdidas, demasiadas piezas únicas, parques, juegos y ropa con pérdidas", "blue"),
                  ("2. Formulación, 2004", "volver al ladrillo: primero sobrevivir, después crecer", "orange"),
                  ("3. Implantación, 2004–08", "reducir a la mitad las piezas, vender los parques, licenciar los juegos, arreglar el suministro", "green"),
                  ("Control", "resultados frente a los objetivos: beneficios en 2005, mayor fabricante de juguetes por ventas en 2014", "red")],
        gc_zero="beneficio = 0", gc_sketch="curva: forma ilustrativa",
        gc_pts=("2004: pérdida de unos 1.900 M DKK", "2005: beneficios de nuevo", "2014: n.º 1 del juguete"),
        gs_desc="Descripción: a la izquierda, el DAFO de LEGO hacia 2004 con sus elementos numerados; a la derecha, tres opciones que abre, cada "
                "una marcada con los elementos del DAFO de los que sale y comprobada en dos puntos: si frena las pérdidas y si se apoya en las "
                "fortalezas de LEGO. Seguir diversificando y la guerra de precios fallan; volver al ladrillo, primero sobrevivir (debilidades frente "
                "a amenazas) y después crecer (fortalezas con oportunidades), pasa las dos y se eligió en 2004. Abajo, el resultado: beneficios de "
                "nuevo en 2005 y, en 2014, el mayor fabricante de juguetes del mundo por ventas.",
        gs_t="Análisis: el DAFO de LEGO hacia 2004",
        gs_h=[["Fortalezas", "Debilidades"], ["Oportunidades", "Amenazas"]],
        gs_q=[[[("F1", "un sistema de ladrillos y una marca en la que confían los padres"), ("F2", "temas de éxito: Star Wars (con licencia desde 1999), Bionicle")],
               [("D1", "demasiadas piezas únicas: costes altos"), ("D2", "parques, juegos, ropa con pérdidas"), ("D3", "un suministro lento y caro")]],
              [[("O1", "adultos aficionados y comunidades en internet"), ("O2", "grandes películas para licenciar")],
               [("A1", "los videojuegos quitan tiempo de juego a los niños"), ("A2", "ladrillos compatibles más baratos")]]],
        gs_ot="Formulación: tres opciones, dos pruebas",
        gs_tests=("Sobrevive", "Fortalezas"),
        gs_from="sale de",
        gs_opts=[("A. Seguir diversificando", [("más parques, juegos y ropa con la marca", ["F1", "O2"])], "n", "q"),
                 ("B. Competir en precio", [("sets más baratos para igualar a las copias", ["A2"])], "n", "n"),
                 ("C. Volver al ladrillo", [("1. Sobrevivir (DA): dejar lo que no es el ladrillo, reducir piezas a la mitad", ["D1", "D2", "D3", "×", "A1", "A2"]),
                                            ("2. Después crecer (FO): temas con licencia, adultos aficionados", ["F1", "F2", "×", "O1", "O2"])], "y", "y")],
        gs_chosen="elegida en 2004",
        gs_res="**Funcionó:** beneficios de nuevo en 2005; en 2014 sus ventas del semestre superaron a las de Mattel y fue el mayor fabricante de juguetes del mundo.",
        gm_desc="Descripción: cada medida de implantación responde a una debilidad del DAFO. Demasiadas piezas únicas: reducirlas a la mitad y dar "
                "a cada set nuevo un coste objetivo, de 2004 a 2006, se mantiene. Parques, juegos y ropa con pérdidas: vender cerca del 70 por "
                "ciento de los parques Legoland a Merlin y ceder en licencia los videojuegos, 2005, se mantiene. Un suministro lento y caro: "
                "subcontratar la producción a Flextronics en 2006; no dio resultado y se recuperó en 2008. Abajo, el resultado: una pérdida de unos "
                "1.900 millones de coronas en 2004 pasó a beneficios en 2005.",
        gm_h=("Debilidad del DAFO", "Medida", "Año", "Control"),
        gm_rows=[("D1", "demasiadas piezas únicas", "Reducir a la mitad las piezas únicas; un coste objetivo por set", "2004–06", "y", "se mantiene"),
                 ("D2", "parques, juegos, ropa con pérdidas", "Vender cerca del 70% de los parques Legoland a Merlin; licenciar los videojuegos", "2005", "y", "se mantiene"),
                 ("D3", "un suministro lento y caro", "Subcontratar la producción a Flextronics", "2006", "n", "no dio resultado: vuelve a ser propia, 2008")],
        gm_res="**Resultado:** una pérdida de unos 1.900 M DKK en 2004 pasó a beneficios en 2005, y la caja liberada por las ventas pagó el crecimiento desde el ladrillo.",
        lv_desc="Descripción: los tres niveles de la estrategia apilados: corporativo, competitivo y funcional, cada uno con la pregunta que responde, "
                "las decisiones que toma y sus herramientas de la asignatura; cada nivel enmarca al de debajo y el de debajo apoya al de arriba.",
        lv_h=("Nivel", "La pregunta que responde", "Decisiones típicas", "Herramientas"),
        lv_rows=[("Corporativo", "¿En qué negocios y países está la empresa?", "entrar, crecer, integrar, diversificar, aliarse, comprar o salir",
                  "Ansoff, integración, BCG, GE"),
                 ("Competitivo", "¿Cómo gana cada negocio a sus rivales?", "menor coste o singularidad; todo el mercado o un nicho",
                  "estrategias genéricas, Bowman, océano azul"),
                 ("Funcional", "¿Cómo apoya cada área esa forma de competir?", "qué fabrica operaciones, qué promete marketing, a quién contrata RR. HH.",
                  "cadena de valor, 7S, CMI")],
        lv_frames="enmarca", lv_supports="apoya",
        lv_note="Cada nivel enmarca al de debajo; el de debajo debe cumplir exactamente lo que eligió el de arriba.",
        gl_desc="Descripción: los tres niveles de LEGO desde 2004 dibujados como cajas dentro de cajas. La caja corporativa contiene los negocios: "
                "los parques Legoland, cerca del 70 por ciento vendido a Merlin en 2005, y los videojuegos, cedidos en licencia, salen del núcleo; "
                "el negocio del juguete se queda. Dentro, la estrategia competitiva: un precio superior por un sistema de juego, renovado con temas "
                "con licencia como Star Wars. Dentro de esta, tres funciones: operaciones con cerca de la mitad de piezas únicas y un suministro "
                "que cumple, marketing para adultos aficionados y LEGO Ideas, desarrollo de producto con un coste objetivo.",
        gl_corp="Corporativo: ¿qué negocios conserva LEGO?",
        gl_out=[("Parques Legoland", "cerca del 70% vendido a Merlin (de Blackstone), 2005"), ("Videojuegos", "cedidos en licencia a estudios externos"),
                ("Negocios laterales", "recortados para centrarse en el ladrillo")],
        gl_outlab="fuera del núcleo",
        gl_keep="se queda: el núcleo",
        gl_comp="Competitivo: ¿cómo gana el negocio del juguete?",
        gl_comp_t="Un precio superior por un sistema de juego en el que cada ladrillo encaja con todos, renovado con temas con licencia como Star Wars",
        gl_func="Funcional: ¿cómo lo apoya cada área?",
        gl_funcs=[("Operaciones", "cerca de la mitad de piezas únicas; un suministro que cumple"), ("Marketing", "adultos aficionados y LEGO Ideas"),
                  ("Desarrollo de producto", "cada set nuevo con un coste objetivo")],
        gf_desc="Descripción: dos cadenas con los niveles de LEGO. Antes de 2004, desalineadas: negocios lejos del ladrillo, líneas nuevas con pocos "
                "ladrillos clásicos, miles de piezas nuevas y un suministro caro, con una pérdida de unos 1.900 millones de coronas. Desde 2004, "
                "alineadas: conservar el ladrillo, un sobreprecio por el sistema de juego, la mitad de piezas, costes objetivo y un suministro "
                "fiable, con beneficios en 2005 y el mayor fabricante de juguetes en 2014.",
        gf_heads=("Antes de 2004: cada nivel tira por su lado", "Desde 2004: cada uno sirve al de arriba"),
        gf_lv=("Corporativo", "Competitivo", "Funcional", "Resultado"),
        gf_rows=[["parques, videojuegos, ropa: lejos del ladrillo", "líneas con pocos ladrillos clásicos: la ventaja se difumina",
                  "miles de piezas nuevas; suministro caro y tardío", "una pérdida de unos 1.900 M DKK en 2004"],
                 ["conservar el ladrillo; vender o licenciar el resto", "sobreprecio por el sistema de juego, más temas con licencia",
                  "la mitad de piezas, costes objetivo, suministro fiable", "beneficios en 2005; el mayor fabricante en 2014"]],
        gt_desc="Descripción: cinco preguntas sobre LEGO ordenadas por nivel: vender los parques Legoland y hacer o licenciar los videojuegos son "
                "corporativas; bajar precios frente a ladrillos más baratos y dirigirse a adultos aficionados son competitivas; limitar las piezas "
                "nuevas que crean los diseñadores es funcional.",
        gt_qs=["¿Debe LEGO vender sus parques Legoland?", "¿Debe hacer sus propios videojuegos o cederlos en licencia?",
               "¿Debe bajar precios para frenar a los ladrillos compatibles más baratos?", "¿Debe dirigirse a los adultos aficionados además de a los niños?",
               "¿Debe limitarse cuántas piezas nuevas crean los diseñadores?"],
        gt_lv=[("Corporativo", "en qué negocios: crecimiento, diversificación y salida"),
               ("Competitivo", "cómo gana el negocio: estrategias genéricas y reloj de Bowman"),
               ("Funcional", "cómo lo apoya cada área: operaciones, personas, control")],
        gt_note="El verbo: vender, hacer o licenciar → corporativo; bajar precios, dirigirse → competitivo; limitar piezas → funcional.",
        xf_desc="Descripción: los tres cálculos que convierten un anexo en un diagnóstico: variación frente a una referencia, proporción (pesos y "
                "márgenes) y señales no financieras, que juntos dan una frase de diagnóstico cuyas cifras pasan a ser la evidencia de los argumentos.",
        xf_tab="Anexo: cifras en bruto", xf_cols=("año 1", "año 2", "plan"), xf_rows=["Ventas", "Costes", "Beneficio", "Clientes", "Plantilla"],
        xf_check="¿unidades? ¿años? ¿fuente?",
        xf_calcs=[("1. Variación frente a una referencia", "(nuevo − referencia) / referencia; la referencia es el año anterior, el plan, un rival o el mercado"),
                  ("2. Proporción", "parte / total, beneficio / ventas, por tienda o por cliente: lo que los totales esconden"),
                  ("3. Señales", "satisfacción, tiempo de servicio, quejas, rotación de personal: por qué se movió el dinero")],
        xf_diag_t="Diagnóstico", xf_diag="dónde está el problema, de qué tamaño es y por qué, en una frase",
        xf_ev="cada cifra calculada pasa a ser evidencia en un argumento",
        xf_note="Transforma, nunca copies: una cifra calculada es evidencia; una copiada es decoración.",
        dg_desc="Descripción: el diagnóstico de McDonald's construido con sus anexos como una gran cifra y sus causas. De qué tamaño: el "
                "beneficio neto baja un 14,8 por ciento en 2014 con ventas un 2,4 por ciento más bajas. Dónde: en McDonald's, no en el mercado, "
                "porque su acción sube un 5 por ciento frente al 36 del S&P 500. Por qué: perdió clientes (satisfacción 67, la última de 17 cadenas; "
                "autoservicio de 189 segundos; 121 productos) y sus costes no bajaron con sus ventas (margen neto del 19,9 al 17,3 por ciento). "
                "Abajo, el diagnóstico en una frase.",
        dg_big=("¿De qué tamaño?", "−14,8%", "beneficio neto en 2014", "con ventas −2,4%", "variación", "blue"),
        dg_where=("¿Dónde? En McDonald's, no en el mercado", "variación", "blue", [("Acción de McDonald's", 5), ("S&P 500", 36)], "ene. 2013 a sep. 2015"),
        dg_why=[("¿Por qué? Perdió clientes", "señales", "green", "satisfacción 67, la última de 17 cadenas; autoservicio de 189 segundos; 121 productos en la carta"),
                ("¿Por qué? Los costes no bajaron con las ventas", "proporción", "orange", "margen neto del 19,9% al 17,3%: perder 665 M$ de ventas costó 828 M$ de beneficio")],
        dg_diag="**Diagnóstico:** la caída es de McDonald's: perdió clientes al perder rapidez y confianza, y sus costes no bajaron con sus ventas.",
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
              ("Por tanto", "los costes no bajan con las ventas")],
        ms_desc="Descripción: índice de satisfacción del cliente de 2015: Chick-fil-A 86, Chipotle 83, Panera 80, todas las cadenas 77, Wendy's 73, "
                "Burger King 72, McDonald's 67. A la derecha: la cadena de señales desde una carta de 121 productos hasta un servicio más lento, "
                "menos satisfacción, menos visitas de jóvenes y ventas a la baja.",
        ms_t="Satisfacción del cliente 2015 (anexo 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("Todas", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="Todas", ms_drop="−6% en un año",
        ms_chain=[("Carta", "33 productos en 1990, 121 en 2014"), ("Servicio", "189 segundos en el autoservicio, casi un minuto más que Wendy's"),
                  ("Satisfacción", "67, la última de 17 cadenas"), ("Visitas", "jóvenes de 19 a 21 años −12,9% (2011–14)"), ("Ventas", "−2,4% en 2014")],
        wa_desc="Descripción: una respuesta a la pregunta 2 de McDonald's tal como se escribiría, con cada parte marcada en el margen: primero la "
                "conclusión de que está atrapado a mitad de camino; después tres argumentos, cada uno en tres pasos (herramienta, dato, por tanto): "
                "estrategias genéricas, grupos estratégicos y el veredicto del cliente; al final una recomendación con qué, cómo, cuándo y dos indicadores.",
        wa_tags=("Conclusión", "Argumento 1", "Argumento 2", "Argumento 3", "Recomendación"),
        wa_beats=("herramienta", "dato", "por tanto"),
        wa_con="**McDonald's está atrapado a mitad de camino:** ya no es el más rápido y barato, y no inspira confianza en calidad.",
        wa_args=[("Estrategias genéricas de Porter: su ventaja era coste y rapidez.",
                  "Hoy tiene 121 productos y un autoservicio un minuto más lento que Wendy's.",
                  "ha renunciado a la ventaja que lo hizo líder."),
                 ("Grupos estratégicos: está entre dos grupos.",
                  "Burger King ataca con precio y sencillez; el fast casual crece un 10,5% frente al 6,1%.",
                  "lo aprietan desde abajo y desde arriba."),
                 ("Veredicto del cliente (anexo 11): lo pone el último.",
                  "Satisfacción 67, la última de 17 cadenas, −6% en un año; visitas de 19 a 21 años −12,9%.",
                  "aún no puede cobrar por calidad.")],
        wa_rec=["**Qué y cómo:** volver a la rapidez y al precio. Recortar la carta en torno a los cinco productos que hacen el 30% de las ventas y "
                "simplificar la cocina antes de añadir el desayuno todo el día; después, mejorar los ingredientes básicos.",
                "**Cuándo y KPI:** para 2017, autoservicio tan rápido como Wendy's y satisfacción en 73."],
        mw_desc="Descripción: un argumento sobre McDonald's escrito dos veces y comprobado con cinco criterios: la frase débil no tiene posición, "
                "herramienta, evidencia, cifra ni implicación; la sólida tiene las cinco.",
        mw_weak="«A McDonald's le va mal porque la competencia es fuerte».",
        mw_strong="«Según las estrategias genéricas de Porter, McDonald's ha perdido su ventaja de coste y rapidez…»",
        mw_wt="Débil", mw_st="Sólida",
        mw_rows=[("Conclusión", "una queja, no una posición", "ha perdido su ventaja: a mitad de camino"),
                 ("Herramienta", "ninguna", "estrategias genéricas"),
                 ("Evidencia", "«la competencia es fuerte»", "la carta pasó de 33 a 121 productos"),
                 ("Cifra", "ninguna", "autoservicio de 189 s, un minuto más lento que Wendy's"),
                 ("Implicación", "ninguna", "ya no gana en lo que lo hizo líder")],
    ),
}

TONE3 = ["solid_blue", "solid_orange", "solid_green"]


# ==================================================================== 1.1 the process, applied to LEGO's turnaround
# A sketch of LEGO's net profit, DKK bn: only its shape is meant (crisis, trough, recovery); the figure labels just the facts that are
# certain: a loss of about 1.9bn in 2004, profit again in 2005, the world's largest toy maker by sales in 2014.
SKETCH = [(2003, -1.0), (2004, -1.9), (2005, 0.5), (2006, 1.2), (2008, 1.5), (2010, 3.5), (2012, 5.5), (2014, 7.0)]


def ex_lego_curve(L):
    """Case: LEGO's process as four cards (analysis, formulation, implementation, control), next to a sketch of its profit with the phases
    as bars on the same years."""
    w = W[L]
    s = Svg(640, 300, w["gc_desc"])
    y, ys, bot = 6, [], None
    for i, ((t, b, tone), h) in enumerate(zip(w["gc_cards"], (60, 44, 60, 60))):
        _box(s, 30, y, 230, h, b, title=t, tone=tone, size=10, title_size=10.5)
        ys.append(y + h / 2)
        if bot is not None:
            s.arrow(145, bot + 2, 145, y - 2, color="fg" if i < 3 else "red", sw=1.3, dash=False if i < 3 else "4 3")
        bot = y + h
        y += h + 20
    a, b = ys[3], ys[0]
    s.path("M29,%g L17,%g Q12,%g 12,%g L12,%g Q12,%g 17,%g L28,%g" % (a, a, a, a - 5, b + 5, b, b, b), color="red", dash="5 3", sw=1.3, head="end")
    X = lambda yr: 302 + (yr - 2003) * 29
    Y = lambda v: 158 - v * 15.5
    s.line(292, Y(0), 626, Y(0), color="muted", dash=True, sw=1)
    s.text(626, Y(0) - 5, w["gc_zero"], size=9.5, color="muted", anchor="end")
    s.text(626, Y(0) + 15, w["gc_sketch"], size=9.5, color="muted", anchor="end", italic=True)
    s.path("M" + " L".join("%.1f,%.1f" % (X(a), Y(b)) for a, b in SKETCH), color="fg", sw=2.2)
    marks = [((2004, -1.9), "red", (9, 4, "start")), ((2005, 0.5), "green", (-4, -26, "middle")), ((2014, 7.0), "green", (-4, -11, "end"))]
    for ((yr, v), c, (dx, dy, anc)), t in zip(marks, w["gc_pts"]):
        s.circle(X(yr), Y(v), 5, tone="solid_" + c)
        s.text(X(yr) + dx, Y(v) + dy, t, size=9.5, bold=True, color=c, anchor=anc)
    bars = [(2003, 2004.6, "blue", "1"), (2004, 2005, "orange", "2"), (2004.5, 2008.5, "green", "3"), (2005, 2014, "red", "")]
    for i, (a, b, c, n) in enumerate(bars):
        yb = 214 + i * 16
        s.rect(X(a), yb, X(b) - X(a), 12, fill=C[c], stroke=C[c], rx=3, opacity=0.85 if n else 0.25, dash=not n)
        if n:
            s.text(X(a) + 7, yb + 9.5, n, size=9.5, bold=True, color="white")
        else:
            s.text(X(a) + 6, yb + 9.5, w["gc_cards"][3][0], size=9.5, bold=True, color="red", anchor="start")
    for yr in (2003, 2005, 2008, 2011, 2014):
        s.text(X(yr), 291, str(yr), size=9.5, color="muted")
    return s.render()


def _mark(s, x, y, m):
    tone, t = {"y": ("solid_green", "✓"), "n": ("solid_red", "✗"), "q": ("solid_orange", "?")}[m]
    s.circle(x, y, 11, tone=tone, text=t, size=12, bold=True)


QTONE = [["green", "red"], ["blue", "orange"]]


def _tags(s, x, y, codes, tone_of):
    """SWOT codes as small pills in the colour of their quadrant; '×' (a crossing) as plain text."""
    for c in codes:
        if c == "×":
            s.text(x + 5, y + 11, "×", size=11, bold=True, color="muted")
            x += 13
        else:
            x += s.pill(x, y, c, tone=tone_of[c], size=9, h=15, pad=5) + 3
    return x


def ex_lego_swot(L):
    """Case: LEGO's SWOT around 2004, the three options it opens (each tagged with the items it comes from), two tests, the choice and
    the result."""
    w = W[L]
    s = Svg(640, 340, w["gs_desc"])
    tone_of = {c: QTONE[r][k] for r in range(2) for k in range(2) for c, _ in w["gs_q"][r][k]}
    s.text(158, 18, w["gs_t"], size=11, bold=True)
    cw, ch, gap = 135, 124, 6
    for r in range(2):
        for k in range(2):
            body = "\n".join("**%s** %s" % (c, t) for c, t in w["gs_q"][r][k])
            _box(s, 20 + k * (cw + gap), 28 + r * (ch + gap), cw, ch, body, title=w["gs_h"][r][k], tone=QTONE[r][k], size=10, title_size=10.5)
    s.arrow(299, 156, 317, 156, color="muted", sw=1.6)
    x0, ow, mx = 319, 224, (560, 613)
    s.text(470, 18, w["gs_ot"], size=11, bold=True)
    for xx, t in zip(mx, w["gs_tests"]):
        s.text(xx, 39, t, size=9, bold=True, color="muted")
    y = 46
    for i, (t, stages, m1, m2) in enumerate(w["gs_opts"]):
        chosen = i == 2
        parts = [(wrap(txt, ow - 18, 10), codes) for txt, codes in stages]
        h = 22 + sum(len(tl) * 12.5 + 21 for tl, _ in parts) + 5
        s.rect(x0, y, ow, h, fill=C["green_s"] if chosen else C["white"], stroke=C["green"] if chosen else C["line"], rx=7, sw=2 if chosen else 1.2)
        s.text(x0 + 9, y + 17, t, size=10.5, bold=True, color="green" if chosen else "fg", anchor="start")
        yy = y + 22
        for tl, codes in parts:
            for ln in tl:
                yy += 12.5
                s.text(x0 + 9, yy, ln, size=10, anchor="start")
            yy += 5
            s.text(x0 + 9, yy + 11, w["gs_from"], size=9, color="muted", anchor="start")
            _tags(s, x0 + 14 + text_width(w["gs_from"], 9), yy, codes, tone_of)
            yy += 16
        _mark(s, mx[0], y + h / 2, m1)
        _mark(s, mx[1], y + h / 2, m2)
        if chosen:
            s.pill((mx[0] + mx[1]) / 2, y + h / 2 + 18, w["gs_chosen"], tone="solid_green", size=9.5, anchor="middle", h=17, pad=6)
        y += h + 6
    _box(s, 20, 300, 600, 34, w["gs_res"], tone="green", size=10.5)
    return s.render()


def ex_lego_moves(L):
    """Case: implementation, each move answering one weakness of the SWOT, and what control made of it."""
    w = W[L]
    s = Svg(640, 290, w["gm_desc"])
    for x, t in zip((94, 304, 448, 560), w["gm_h"]):
        s.text(x, 16, t, size=10.5, color="muted", bold=True)
    for i, (code, weak, move, yr, m, res) in enumerate(w["gm_rows"]):
        y = 28 + i * 72
        _box(s, 20, y, 148, 60, weak, title=code, tone="red", size=10, title_size=10.5)
        s.arrow(170, y + 30, 186, y + 30, color="fg", sw=1.5)
        _box(s, 188, y, 232, 60, move, tone="green", size=10.5)
        s.pill(448, y + 21, yr, tone="solid_dark", size=10, anchor="middle", h=18)
        _mark(s, 500, y + 30, m)
        _box(s, 512, y, 112, 60, res, tone="none", size=10, align="start", bold=m == "n", color=C["red"] if m == "n" else C["green"])
    _box(s, 20, 246, 600, 38, w["gm_res"], tone="green", size=10.5)
    return s.render()
# ==================================================================== 1.2 the levels: framework and LEGO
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


def ex_lego_levels(L):
    """Case: LEGO's three levels from 2004 as boxes inside boxes: the corporate portfolio holds the toy business, which holds its functions."""
    w = W[L]
    s = Svg(640, 292, w["gl_desc"])
    s.rect(10, 8, 620, 276, fill=C["blue_s"], stroke=C["blue"], rx=10, sw=1.6)
    s.text(22, 28, w["gl_corp"], size=11.5, bold=True, color="blue", anchor="start")
    for i, (t, b) in enumerate(w["gl_out"]):
        _box(s, 22, 40 + i * 70, 170, 62, b, title=t, tone="dashed", size=10, title_size=10.5)
    s.pill(107, 252, w["gl_outlab"], tone="red", size=9.5, anchor="middle")
    s.rect(206, 40, 414, 234, fill=C["orange_s"], stroke=C["orange"], rx=8, sw=1.4)
    s.pill(610, 46, w["gl_keep"], tone="solid_green", size=9.5, anchor="end")
    s.text(218, 60, w["gl_comp"], size=11, bold=True, color="orange", anchor="start")
    for k, ln in enumerate(wrap(w["gl_comp_t"], 388, 10.5)):
        s.text(218, 80 + k * 13.5, ln, size=10.5, anchor="start")
    s.text(218, 134, w["gl_func"], size=11, bold=True, color="green", anchor="start")
    for k, (t, b) in enumerate(w["gl_funcs"]):
        _box(s, 218 + k * 134, 144, 124, 118, b, title=t, tone="green", size=10, title_size=10.5)
    return s.render()


def ex_lego_fit(L):
    """Case: the same three levels before 2004, pulling apart, and from 2004, each serving the one above; each chain ends in its result."""
    w = W[L]
    s = Svg(640, 292, w["gf_desc"])
    for p, (cx, tone) in enumerate([(160, "red"), (482, "green")]):
        s.pill(cx, 6, w["gf_heads"][p], tone="solid_" + tone, size=10.5, anchor="middle")
        xs, bw = ((20, 62, 26, 66), 216) if p == 0 else ((350,) * 4, 266)
        prev = None
        for i, (lv, t) in enumerate(zip(w["gf_lv"], w["gf_rows"][p])):
            y, x, last = 36 + i * 66, xs[i], i == 3
            _box(s, x, y, bw, 46, t, title=lv, tone="solid_" + tone if last else tone, size=10, title_size=10.5, bold=last)
            if prev:
                s.arrow(prev[0], prev[1], x + bw / 2, y - 2, color=tone, sw=1.5)
            prev = (x + bw / 2, y + 48)
    return s.render()


def ex_lego_triage(L):
    """Case: five LEGO questions placed at their level."""
    w = W[L]
    s = Svg(640, 292, w["gt_desc"])
    lv = [(12, 86, "solid_blue", "blue"), (104, 86, "solid_orange", "orange"), (196, 70, "solid_green", "green")]
    for (y, h, tone, _), (t, b) in zip(lv, w["gt_lv"]):
        _box(s, 410, y, 210, h, b, title=t, tone=tone, size=10.5, title_size=11.5)
    for i, q in enumerate(w["gt_qs"]):
        y = 14 + i * 50
        _box(s, 20, y, 300, 40, q, tone="white", size=10.5)
        c = lv[0 if i < 2 else (1 if i < 4 else 2)][3]
        s.arrow(321, y + 20, 409, y + 20, color=c, sw=1.4)
    s.text(320, 284, w["gt_note"], size=10.5, color="muted", italic=True)
    return s.render()


# ==================================================================== 1.3 the exhibits: framework and McDonald's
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
        s.arrow(459, y + 36, 486, 118, color="muted", sw=1.2)
    _box(s, 488, 70, 132, 96, w["xf_diag"], title=w["xf_diag_t"], tone="solid_blue", size=10.5, title_size=12)
    _box(s, 488, 186, 132, 76, w["xf_ev"], tone="grey", size=10)
    s.arrow(554, 168, 554, 184, color="muted", sw=1.2)
    s.text(320, 290, w["xf_note"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mcd_diagnosis(L):
    """Case: McDonald's diagnosis as one big number and its drivers (how big, where, why), each tagged with the calculation behind it."""
    w = W[L]
    s = Svg(640, 304, w["dg_desc"])
    # how big: the number
    q, big, l1, l2, tag, tone = w["dg_big"]
    s.rect(20, 10, 196, 208, fill="white", stroke="line", rx=8)
    s.text(118, 34, q, size=12, bold=True)
    s.pill(118, 44, tag, tone=tone, size=9, h=15, pad=6, anchor="middle")
    s.text(118, 138, big, size=44, bold=True, color="red")
    s.text(118, 166, l1, size=11)
    s.text(118, 186, l2, size=11, color="muted")
    # where: against the market
    q, tag, tone, bars, period = w["dg_where"]
    x0, x1 = 228, 620
    s.rect(x0, 10, x1 - x0, 88, fill="white", stroke="line", rx=8)
    s.text(x0 + 14, 30, q, size=12, bold=True, anchor="start")
    s.pill(x1 - 12, 19, tag, tone=tone, size=9, h=15, pad=6, anchor="end")
    bx, scale = x0 + 150, 170 / 36
    for i, (lab, v) in enumerate(bars):
        y = 42 + i * 21
        s.text(bx - 8, y + 11, lab, size=10.5, anchor="end")
        s.rect(bx, y, v * scale, 15, fill="red" if i == 0 else "muted", stroke="none", rx=2)
        s.text(bx + v * scale + 6, y + 11.5, "+%d%%" % v, size=10.5, bold=True, anchor="start", color="red" if i == 0 else "fg")
    s.text(x1 - 12, 90, period, size=9, color="muted", anchor="end", italic=True)
    # why: two drivers
    for i, (q, tag, tone, body) in enumerate(w["dg_why"]):
        y = 106 + i * 58
        s.rect(x0, y, x1 - x0, 54, fill=tone + "_s", stroke=tone, rx=8)
        pw = s.pill(x1 - 12, y + 7, tag, tone=tone, size=9, h=15, pad=6, anchor="end")
        if 14 + text_width(q, 11.5, True) + pw + 20 > x1 - x0:
            raise ValueError("why header collides with its tag: " + q)
        s.text(x0 + 14, y + 19, q, size=11.5, bold=True, anchor="start", color=tone)
        lines = wrap(body, x1 - x0 - 28, 9.5)
        if len(lines) > 2:
            raise ValueError("why text too long: " + body)
        s.text(x0 + 14, y + 35, lines, size=9.5, anchor="start")
    # the sentence
    for x in (118, 424):
        s.arrow(x, 219, x, 236, color="muted", sw=1.3)
    _box(s, 20, 238, 600, 58, w["dg_diag"], tone="solid_blue", size=11, pad=14)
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
        y = 14 + i * 64
        _box(s, 400, y, 220, 44, b, title=t, tone="red" if i == 4 else "orange", size=10, title_size=10.5)
        if i:
            s.arrow(510, y - 18, 510, y - 2, color="fg", sw=1.3)
    return s.render()


# ==================================================================== 1.4 the answer, McDonald's question 2
def ex_mcd_answer(L):
    """Case: the pyramid as prose: McDonald's question 2 answered as it would be written, each part tagged in the margin and each argument
    in its three beats (tool, data, so)."""
    w = W[L]
    X0, X1, P, sz, lh, gap = 120, 620, 8, 9.5, 11.9, 5
    beats_c = ("blue", "orange", "green")
    bw = max(text_width(b, 9, True) for b in w["wa_beats"]) + 10
    inner = X1 - X0 - 2 * P             # wraps below keep a margin: text_width runs short, more so on bold runs
    plan, y = [], 8
    con = wrap(w["wa_con"], inner * 0.9, 10.5)
    plan.append(("con", y, len(con) * 13.1 + 2 * P - 2, con)); y += plan[-1][2] + gap
    for a in w["wa_args"]:
        rows = [wrap(t, (inner - bw) * 0.95, sz) for t in a]
        h = sum(len(r) for r in rows) * lh + 2 * 3 + 2 * P - 4
        plan.append(("arg", y, h, rows)); y += h + gap
    rec = [wrap(t, inner * 0.9, sz) for t in w["wa_rec"]]
    h = sum(len(r) for r in rec) * lh + 3 + 2 * P - 4
    plan.append(("rec", y, h, rec)); y += h
    H = int(y + 8)
    if H > 340:
        raise ValueError("answer too tall: %d" % H)
    s = Svg(640, H, w["wa_desc"])
    for k, (kind, y, h, body) in enumerate(plan):
        tone = {"con": "blue", "arg": "orange", "rec": "green"}[kind]
        fill = {"con": "blue_s", "arg": "white", "rec": "green_s"}[kind]
        s.rect(X0, y, X1 - X0, h, fill=fill, stroke=tone if kind != "arg" else "line", rx=6)
        s.line(X0 - 8, y + 3, X0 - 8, y + h - 3, color=tone, sw=2.5)
        tag = w["wa_tags"][k]
        if text_width(tag, 10, True) > X0 - 24:
            raise ValueError("margin tag too wide: " + tag)
        s.text(X0 - 16, y + h / 2, tag, size=10, bold=True, color=tone, anchor="end", valign="middle")
        ty = y + P - 4
        if kind == "con":
            for ln in body:
                s.text(X0 + P, ty + 10.5 * 0.92 + 2, ln, size=10.5, anchor="start"); ty += 13.1
        elif kind == "arg":
            for j, rows in enumerate(body):
                s.text(X0 + P, ty + sz * 0.92 + 1, w["wa_beats"][j], size=9, bold=True, color=beats_c[j], anchor="start")
                for ln in rows:
                    s.text(X0 + P + bw, ty + sz * 0.92 + 1, ln, size=sz, anchor="start"); ty += lh
                ty += 3
        else:
            for rows in body:
                for ln in rows:
                    s.text(X0 + P, ty + sz * 0.92 + 1, ln, size=sz, anchor="start"); ty += lh
                ty += 3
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
