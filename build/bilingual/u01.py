"""Unit 1, the exam method: one framework figure (levels) and the case figures, in English (L="en") or Spanish (L="es").
Cases: LEGO's 2003 to 2008 turnaround for the process and the levels; McDonald's (module 2) for the answer.
LEGO figures are rounded public facts; the profit curve of ex_lego_curve is a sketch of its shape only.
The exhibits figures (framework and McDonald's) moved to bilingual/u12.py with their chapter, now 12.9."""
from svg import Svg, C, wrap, text_width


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
        gs_tests=("stops the losses", "builds on strengths"),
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
        # ---------------------------------------------------------------- 1.3 answer, McDonald's question 2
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
        gs_tests=("frena las pérdidas", "usa las fortalezas"),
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


def _mark(s, x, y, m, r=11, size=12):
    tone, t = {"y": ("solid_green", "✓"), "n": ("solid_red", "✗"), "q": ("solid_orange", "?")}[m]
    s.circle(x, y, r, tone=tone, text=t, size=size, bold=True)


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
    """Case: LEGO's SWOT around 2004, the three options it opens (each tagged with the items it comes from and marked on the two tests
    inside its own box), the choice and the result. Both panels share one top and one bottom; the result sits under both."""
    w = W[L]
    tone_of = {c: QTONE[r][k] for r in range(2) for k in range(2) for c, _ in w["gs_q"][r][k]}
    TOP, GAP = 30, 8                       # panel top (under the two headings) and the gap between boxes
    x0, ow = 312, 308                      # the options panel, to the right margin
    # options: title, then per stage its text and its "from" tags, then the two tests; heights first, to size the SWOT to match
    opts = []
    for t, stages, m1, m2 in w["gs_opts"]:
        parts = [(wrap(txt, ow - 20, 10), codes) for txt, codes in stages]
        h = 8 + 14 + sum(len(tl) * 13 + 4 + 18 for tl, _ in parts) + 4 + 16 + 8
        opts.append((t, parts, m1, m2, h))
    right_h = sum(o[4] for o in opts) + GAP * (len(opts) - 1)
    cw = (x0 - 18 - 20 - 6) / 2            # two SWOT columns between the left margin and the arrow
    need = 0
    for r in range(2):
        for k in range(2):
            body = "\n".join("**%s** %s" % (c, t) for c, t in w["gs_q"][r][k])
            pad = 8 + 2 + 0.035 * cw
            need = max(need, 11.5 * 1.25 + 3 + len(wrap(body, cw - 2 * pad, 10.5)) * 13.1 + 2 * pad)
    ch = max(need, (right_h - 6) / 2)
    left_h = 2 * ch + 6
    panel_h = max(left_h, right_h)
    s = Svg(640, 10, w["gs_desc"])
    s.text(20, 18, w["gs_t"], size=11, bold=True, anchor="start")
    s.text(x0, 18, w["gs_ot"], size=11, bold=True, anchor="start")
    for r in range(2):
        for k in range(2):
            body = "\n".join("**%s** %s" % (c, t) for c, t in w["gs_q"][r][k])
            _box(s, 20 + k * (cw + 6), TOP + r * (ch + 6), cw, ch, body, title=w["gs_h"][r][k], tone=QTONE[r][k], size=10.5, title_size=11.5,
                 align="start", valign="top")
    s.arrow(20 + 2 * cw + 6 + 4, TOP + left_h / 2, x0 - 4, TOP + left_h / 2, color="muted", sw=1.4)
    y = TOP
    for i, (t, parts, m1, m2, h) in enumerate(opts):
        chosen = i == len(opts) - 1
        s.rect(x0, y, ow, h, fill=C["green_s"] if chosen else C["white"], stroke=C["green"] if chosen else C["line"], rx=7, sw=2 if chosen else 1.2)
        s.text(x0 + 10, y + 8 + 11, t, size=10.5, bold=True, color="green" if chosen else "fg", anchor="start")
        if chosen:                         # the choice, on the title row at the right
            pw = text_width(w["gs_chosen"], 9, True) + 12
            s.pill(x0 + ow - 10 - pw, y + 8, w["gs_chosen"], tone="solid_green", size=9, h=15, pad=6)
        yy = y + 8 + 14
        for tl, codes in parts:
            for ln in tl:
                yy += 13
                s.text(x0 + 10, yy, ln, size=10, anchor="start")
            yy += 4
            s.text(x0 + 10, yy + 11, w["gs_from"], size=9, color="muted", anchor="start")
            _tags(s, x0 + 18 + text_width(w["gs_from"], 9), yy, codes, tone_of)
            yy += 18
        yy += 4                            # the two tests, as marked labels on the last row
        tx = x0 + 10
        for m, lab in zip((m1, m2), w["gs_tests"]):
            _mark(s, tx + 7, yy + 8, m, r=7, size=9)
            s.text(tx + 18, yy + 11.5, lab, size=9.5, color="fg", anchor="start")
            tx += 18 + text_width(lab, 9.5) + 16
        y += h + GAP
    yr = TOP + panel_h + 12
    res = w["gs_res"]                      # one line if it fits; otherwise broken at its ';', never with a one-word last line
    if text_width(res, 10.5) > 600 - 28 and ";" in res:
        a, b = res.split(";", 1); res = a + ";\n" + b.strip()
    rh = len(wrap(res, 600 - 28, 10.5)) * 13.2 + 16
    s.box(20, yr, 600, rh, res, tone="green", size=10.5, pad=14)
    s.h = yr + rh + 16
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


# ==================================================================== 1.3 the answer, McDonald's question 2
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
