"""Unidad 4: dentro de la empresa: DAFO, cadena de valor, VRIO, benchmarking y las matrices de cartera (M3, Inditex)."""
from svg import Svg
import bilingual.u04 as B

N = 4
TITLE = "Dentro de la empresa: DAFO, cadena de valor, VRIO y carteras"
SHORT = "Análisis interno"

INTRO = [
    'La unidad 4 mira dentro de la empresa: en qué es buena, dónde crea o pierde valor, qué no pueden copiar los rivales y adónde debe ir el dinero.',
    'Herramientas: DAFO cruzado en opciones, cadena de valor, VRIO, benchmarking y las matrices BCG, McKinsey/GE y Arthur D. Little. El caso es Inditex.',
    'Se puntúa con cifras del caso en cada elemento, un recurso cada vez en el VRIO y los datos que sitúan cada negocio en la matriz.',
]

KEYWORDS = [
    ("DAFO", "fortalezas y debilidades dentro, oportunidades y amenazas fuera; al cruzarlas salen cuatro tipos de estrategia."),
    ("Cadena de valor", "cinco actividades primarias y cuatro de apoyo; el margen es lo que pagan los compradores menos el coste de todas ellas."),
    ("Recursos y capacidades", "activos tangibles e intangibles, y la habilidad de combinarlos para obtener resultados."),
    ("VRIO / VRIN", "valioso, raro, difícil de imitar (y no sustituible) y organizado: la prueba de una ventaja sostenible."),
    ("Benchmarking", "medir un proceso frente al mejor, dentro o fuera del sector, para cerrar la brecha; no es copiar."),
    ("Cuota relativa de mercado", "nuestras ventas divididas entre las del mayor rival; por encima de 1, somos líderes."),
    ("Matriz de cartera", "un mapa de los negocios del grupo sobre un eje externo y otro interno, para decidir dónde invertir, mantener o salir."),
]

SM_BIG = dict(
    title="Qué herramienta interna responde a cada pregunta",
    sm=[
        "<b>«¿Cuál es nuestro punto de partida?»</b> → DAFO con una cifra del caso por elemento y después los cuatro cruces (4.1.1).",
        "<b>«¿Dónde creamos o perdemos valor?»</b> → cadena de valor, actividad por actividad, con costes e interrelaciones (4.2.1).",
        "<b>«¿Es sostenible la ventaja?»</b> → VRIO, un recurso cada vez, nombrando el resultado (4.3.1).",
        "<b>«¿A qué distancia estamos del mejor?»</b> → benchmarking, con la brecha en euros (4.4.1).",
        "<b>«¿Qué negocios reciben el dinero?»</b> → BCG para la caja, GE para una visión multicriterio, ADL para madurez y riesgo (4.5.1 a 4.7.1).",
    ],
    rule="Las herramientas internas explican por qué la empresa gana o pierde; las matrices deciden adónde va el dinero.",
)


# ------------------------------------------------------------------ 4.1 DAFO (minifigura del mapa de la unidad)
def mini_swot():
    s = Svg(200, 110, "DAFO cruzado en pequeño: filas F y D, columnas O y A, y las cuatro posturas atacar, defender, reorientar y sobrevivir.")
    s.box(70, 2, 58, 16, "O", tone="green", size=10, bold=True, rx=5, pad=2)
    s.box(136, 2, 60, 16, "A", tone="red", size=10, bold=True, rx=5, pad=2)
    s.box(4, 38, 46, 32, "F", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(4, 74, 46, 32, "D", tone="orange", size=10, bold=True, rx=5, pad=2)
    for (x, y, t) in [(70, 38, "atacar"), (136, 38, "defender"), (70, 74, "reorientar"), (136, 74, "sobrevivir")]:
        s.box(x, y, 58 if x == 70 else 60, 32, t, tone="white", size=9.5, rx=5, pad=2)
    s.arrow(52, 54, 68, 54, color="fg", sw=1.1)
    s.arrow(99, 20, 99, 36, color="fg", sw=1.1)
    return s.render()


# ------------------------------------------------------------------ 4.2 cadena de valor (minifigura del mapa de la unidad)
def mini_value_chain():
    s = Svg(200, 110, "Cadena de valor en pequeño: una franja de apoyo arriba, cinco flechas primarias, una resaltada, y la punta del margen.")
    s.rect(6, 14, 142, 18, fill="blue_s", stroke="blue", rx=3)
    s.text(77, 27, "apoyo × 4", size=9.5, color="blue", bold=True)
    labs = ["Ent", "Ope", "Sal", "MyV", "Serv"]
    w = 28
    for i, t in enumerate(labs):
        x = 6 + i * w
        hl = i == 2
        f, st = ("orange", "orange") if hl else ("orange_s", "orange")
        pts = [(x, 38), (x + w - 3, 38), (x + w + 3, 56), (x + w - 3, 74), (x, 74), (x + (0 if i == 0 else 6), 56)]
        s.polygon(pts, fill=f, stroke=st, sw=1)
        s.text(x + w / 2 + 2, 60, t, size=9, color="white" if hl else "fg", bold=hl)
    s.polygon([(154, 14), (168, 14), (196, 44), (168, 74), (154, 74)], fill="green_s", stroke="green", sw=1.2)
    s.text(171, 48, "margen", size=9, color="green", bold=True)
    s.text(100, 96, "coste frente a valor, actividad a actividad", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ 4.3 VRIO (minifigura del mapa de la unidad)
def mini_vrio():
    s = Svg(200, 110, "Cuatro círculos V, R, I y O marcados en cadena que acaba en un círculo verde de ventaja sostenible.")
    labs = [("V", "valioso"), ("R", "raro"), ("I", "¿copia?"), ("O", "organizado")]
    for i, (l, d) in enumerate(labs):
        x = [15, 57, 99, 141][i]
        s.circle(x, 40, 11, tone="blue", text=l, size=11, bold=True)
        s.text(x, 68, d, size=9, color="muted")
        if i:
            s.arrow(x - 29, 40, x - 13, 40, color="fg", sw=1.1)
    s.arrow(154, 40, 169, 40, color="fg", sw=1.1)
    s.circle(184, 40, 13, tone="solid_green", text="✓", size=12, bold=True)
    s.text(100, 98, "el primer «no» da el resultado", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.4 benchmarking (minifigura del mapa de la unidad)
def mini_benchmarking():
    s = Svg(200, 110, "Una regla con dos marcas, nosotros y el mejor, y la brecha entre ambas.")
    s.line(12, 58, 188, 58, color="muted", sw=1.4)
    for i in range(9):
        x = 12 + i * 22
        s.line(x, 54, x, 62, color="muted", sw=1)
    s.circle(56, 58, 7, tone="solid_orange")
    s.circle(166, 58, 7, tone="solid_blue")
    s.text(56, 44, "nosotros", size=10, color="orange", bold=True)
    s.text(166, 44, "el mejor", size=10, color="blue", bold=True)
    s.arrow(66, 26, 156, 26, color="red", head="both", sw=1.3)
    s.text(111, 20, "brecha en €", size=9.5, color="red", bold=True)
    s.text(100, 86, "medir → aprender → adaptar", size=10, color="fg", bold=True)
    s.text(100, 101, "no copiar", size=9.5, color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ 4.5 BCG (minifigura del mapa de la unidad)
def mini_bcg():
    s = Svg(200, 110, "Matriz BCG en pequeño: estrella, dilema, vaca lechera y perro, con una flecha de caja de la vaca al dilema.")
    q = [(34, 4, "★ Estrella", "blue"), (118, 4, "? Dilema", "orange"), (34, 54, "€ Vaca", "green"), (118, 54, "✕ Perro", "red")]
    for x, y, t, c in q:
        s.box(x, y, 74, 38, t, tone=c, size=10, bold=True, rx=5, pad=2)
    s.path("M98,53 L98,48 L150,48 L150,43", color="green", sw=1.4, dash="3 2", head="end")
    s.vtext(16, 48, "crecimiento", size=9.5, color="muted")
    s.text(113, 106, "← cuota relativa", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 4.6 McKinsey / GE (minifigura del mapa de la unidad)
def mini_ge():
    s = Svg(200, 110, "Matriz de tres por tres en pequeño, coloreada en verde, ámbar y rojo por diagonales, con las tres estrategias.")
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    zs = {0: "green", 1: "green", 2: "orange", 3: "red", 4: "red"}
    for r in range(3):
        for c in range(3):
            s.rect(28 + c * 30, 6 + r * 30, 28, 28, fill=zt[r + c], stroke=zs[r + c], rx=3, sw=1)
    s.vtext(16, 50, "atractivo", size=9, color="muted")
    s.text(72, 106, "posición", size=9, color="muted")
    for i, (c, t) in enumerate([("green", "invertir"), ("orange", "selectiva"), ("red", "cosechar")]):
        y = 22 + i * 30
        s.rect(122, y - 9, 11, 11, fill=c + "_s", stroke=c, rx=2)
        s.text(138, y, t, size=9.5, anchor="start", color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.7 ADL (minifigura del mapa de la unidad)
def mini_adl():
    s = Svg(200, 110, "Curva del ciclo de vida del sector dividida en cuatro etapas, con tres puntos marcados zona I, II y III.")
    s.path("M8,84 C40,82 52,30 90,24 C122,20 140,26 160,40 C172,48 182,58 192,66", color="blue", sw=2)
    for x in (50, 100, 150):
        s.line(x, 14, x, 88, color="line", dash="3 3")
    for x, t in [(29, "nuevo"), (75, "crecimiento"), (125, "madurez"), (172, "declive")]:
        s.text(x, 102, t, size=9, color="muted")
    for x, y, t, tone in [(72, 40, "I", "solid_green"), (124, 26, "II", "solid_orange"), (176, 59, "III", "solid_red")]:
        s.circle(x, y, 9, tone=tone, text=t, size=9, bold=True)
    s.text(8, 12, "madurez × posición", size=9.5, color="fg", bold=True, anchor="start")
    return s.render()

CHAPTERS = [
    dict(
        title="El DAFO y el DAFO cruzado",
        lead="El DAFO resume el análisis en cuatro casillas; cruzar las casillas es lo que convierte una lista en opciones estratégicas.",
        mini=mini_swot(),
        gl="F y D están dentro, O y A fuera; al cruzarlas salen cuatro posturas: atacar, defender, reorientar, sobrevivir.",
        steps=[dict(
            id="u4-swot",
            title="De cuatro listas a cuatro estrategias: el DAFO cruzado de Inditex",
            kp="Un <b>DAFO</b> sitúa las <b>fortalezas</b> y <b>debilidades</b> internas de la empresa junto a las <b>oportunidades</b> y "
               "<b>amenazas</b> externas de su entorno. Por sí solo, únicamente resume el diagnóstico. Lo que lo vuelve estratégico es el <b>DAFO "
               "cruzado</b>: cada casilla interna se cruza con cada casilla externa, y cada cruce sugiere un tipo de opción: ofensiva, defensiva, de "
               "reorientación o de supervivencia.",
            fig=B.fig_swot_frame("es"),
            ft="El marco: filas internas × columnas externas, cuatro posturas",
            side=["Las filas recogen lo que la empresa controla y las columnas lo que no; cada celda usa su fila para responder a su columna, así que "
                  "el DAFO acaba en opciones."],
            cap="El DAFO cruzado sin empresa: de dónde sale cada casilla y la postura que da cada cruce.",
            pts=[
                ("Fortalezas y debilidades", "Las fortalezas y las debilidades son internas y relativas: una fortaleza es algo que la empresa hace mejor que los "
                                             "rivales con los que compite. «Buenos diseñadores» no es una fortaleza si todos los competidores los tienen. Respalda "
                                             "cada elemento con una cifra del caso; sin ella es solo una opinión."),
                ("Oportunidades y amenazas", "Las oportunidades y las amenazas son tendencias externas que la empresa no controla, tomadas del PESTEL y de las cinco "
                                             "fuerzas. La misma tendencia puede ser las dos cosas: una norma que sube los costes de todos amenaza a los rezagados y "
                                             "favorece a quien ya la cumple. Un hecho de la propia empresa nunca va aquí."),
                ("Los cuatro cruces", "Cruzar las casillas convierte el diagnóstico en opciones. <b>FO</b> (ofensiva) usa una fortaleza para aprovechar una "
                                      "oportunidad; <b>FA</b> (defensiva) usa una fortaleza para frenar una amenaza; <b>DO</b> (reorientación) corrige una "
                                      "debilidad para aprovechar una oportunidad, a menudo con una alianza, una adquisición o formación; <b>DA</b> "
                                      "(supervivencia) limita el daño reduciendo la exposición, reestructurando o saliendo."),
                ("Límites de la herramienta", "El DAFO enumera, no elige: una fortaleza no da una ventaja hasta que supera el VRIO, y la imagen es una foto estrecha. "
                                              "Las opciones se ponen a prueba con las cifras y con las decisiones estratégicas de las unidades siguientes."),
            ],
            how=["El DAFO se construye al final: tres o cuatro elementos por casilla, cada uno con una cifra del caso. Se escribe una "
                 "opción por cruce, nombrando sus dos casillas, y se dice cuál respaldan las cifras."],
            case=dict(name="Inditex", ctx=[
                "Inditex, fundada por Amancio Ortega, abrió su primera tienda Zara en A Coruña en 1975 y hoy es el mayor grupo de "
                "distribución de moda del mundo, dirigido desde Arteixo, con marcas como Zara, Pull&Bear, Massimo Dutti, Bershka, "
                "Stradivarius, Oysho y Zara Home. Su modelo es la rapidez: los diseños nuevos llegan a las tiendas en semanas, buena "
                "parte de la colección se fabrica en lotes pequeños en España, Portugal, Marruecos y Turquía, y los centros logísticos "
                "de España reponen las tiendas dos veces por semana. Zara aporta cerca del setenta por ciento de las ventas. Fuera, la "
                "compra online y la reventa crecen, rivales ultrarrápidos como Shein copian diseños más baratos, la UE endurece sus "
                "normas sobre residuos textiles y en 2022 el grupo salió de Rusia."]),
            figs=[
                dict(case=True, t="Dentro y fuera: el DAFO de Inditex, un hecho público por elemento", fig=B.ex_swot_items("es"),
                     cap="El DAFO de Inditex con hechos públicos: fortalezas y debilidades relativas a los rivales, oportunidades y amenazas del entorno.",
                     side=["La rapidez es una fortaleza porque los rivales planifican la temporada con meses de antelación; el crecimiento online es "
                           "una oportunidad porque Inditex no lo controla."]),
                dict(case=True, t="Los cuatro cruces: una fortaleza, la cadena rápida, sostiene FO y FA",
                     fig=B.ex_swot_cross("es"),
                     cap="Las cuatro opciones de Inditex como mapa: cada una unida al hecho interno que usa y a la tendencia externa a la que responde.",
                     side=["Una fortaleza, la cadena rápida y controlada, responde a una oportunidad y a una amenaza; las dos debilidades, la "
                           "dependencia de Zara y la imagen, piden opciones propias."]),
            ],
            trap="No hay que poner hechos externos en las casillas internas ni al revés: «el mercado crece un 12% al año» es una oportunidad, nunca una "
                 "fortaleza, aunque la empresa se beneficie; «tenemos un 23% de cuota» es una fortaleza, no una oportunidad.",
            sm=["F y D son internas y relativas a los rivales; O y A son externas, del PESTEL y las cinco fuerzas; cada elemento lleva una cifra del caso.",
                "Cruzarlas: FO ofensiva, FA defensiva, DO reorientación, DA supervivencia. Inditex: su rapidez responde al online y a los rivales ultrarrápidos."],
            rule="Listar con cifras y después cruzar: un DAFO sin cruces es solo un diagnóstico.",
        )],
    ),
    dict(
        title="La cadena de valor de Porter",
        lead="Dividir la empresa en las actividades que crean valor y encontrar dónde se gana o se pierde el margen.",
        mini=mini_value_chain(),
        gl="Cinco actividades primarias y cuatro de apoyo; el margen es lo que pagan los compradores menos el coste de las nueve.",
        steps=[dict(
            id="u4-value-chain",
            title="Nueve actividades y sus interrelaciones: la cadena de respuesta rápida de Inditex",
            kp="La <b>cadena de valor</b> divide la empresa en las actividades con las que crea valor para sus compradores: <b>cinco actividades "
               "primarias</b> que fabrican, mueven, venden y atienden el producto, y <b>cuatro actividades de apoyo</b> que sirven a todas ellas. El "
               "valor es lo que los compradores están dispuestos a pagar; el <b>margen</b> es ese valor menos el coste de las nueve actividades. "
               "Leída actividad por actividad, la cadena muestra dónde gana o pierde margen la empresa y, a través de las <b>interrelaciones</b> "
               "entre actividades, dónde una ventaja es difícil de copiar.",
            fig=B.fig_vc_frame("es"),
            ft="El marco: cinco actividades primarias y cuatro de apoyo, un margen",
            side=["Las actividades de apoyo abarcan toda la cadena y las primarias avanzan hacia el comprador; el margen la cierra y la línea "
                  "discontinua es una interrelación."],
            cap="La cadena de valor de Porter sin empresa: qué cubre cada una de las nueve actividades, el margen y una interrelación entre dos actividades.",
            pts=[
                ("Actividades primarias", "Las cinco actividades primarias siguen al producto desde los insumos hasta el comprador: logística interna, "
                                          "operaciones, logística externa, marketing y ventas, y servicio. Su peso varía: en la distribución de moda dominan la "
                                          "logística y las tiendas; en el software, el servicio es grande. Para cada una se pregunta cuánto cuesta y cuánto añade "
                                          "al precio."),
                ("Actividades de apoyo", "Las cuatro actividades de apoyo recorren toda la cadena: aprovisionamiento, desarrollo tecnológico, gestión de "
                                         "recursos humanos e infraestructura de la empresa. No fabrican nada y es fácil pasarlas por alto, pero deciden lo bien "
                                         "que funciona cada actividad primaria; a menudo una fortaleza organizativa se esconde aquí (las 7S)."),
                ("Margen", "El margen es el valor que pagan los compradores menos el coste de las nueve actividades. Crece bajando el coste de "
                           "algunas actividades (escala, experiencia, ubicación) o subiendo lo que pagan los compradores gracias a una "
                           "singularidad. Una actividad más cara no es un problema si sube el valor en más."),
                ("Interrelaciones", "Cómo se gestiona una actividad cambia el coste o el valor de otra: un mejor diseño baja los costes de servicio, una "
                                    "logística más rápida reduce el stock y las rebajas. Las interrelaciones también llegan a las cadenas de proveedores y "
                                    "compradores. Una ventaja construida sobre interrelaciones es más difícil de imitar que una basada en una sola "
                                    "actividad."),
                ("Costear la cadena", "Con cifras, se asignan los costes de la empresa a cada actividad, se hace lo mismo con un rival o referente y se "
                                      "comparan actividad por actividad con lo que cada una ingresa por unidad. Así se ve si el coste extra compra un precio "
                                      "más alto: un diagnóstico del margen."),
            ],
            how=["Se rellenan las nueve casillas con hechos del caso, se señalan las actividades o la interrelación en que la empresa se "
                 "diferencia de sus rivales y se dice qué hace eso al coste o al valor. Si hay costes, se comparan y se cierra con el "
                 "margen."],
            case=dict(name="Inditex", ctx=[
                "Inditex gestiona por sí misma la mayor parte de su cadena. Los diseñadores y los equipos comerciales de la sede de "
                "Arteixo deciden qué fabricar; el tejido se compra de forma central; buena parte de la colección se fabrica en lotes "
                "pequeños en fábricas propias y cercanas de España, Portugal, Marruecos y Turquía, mientras que los básicos de mayor "
                "duración llegan de Asia; los centros logísticos de España envían a las tiendas dos veces por semana; los encargados de "
                "tienda informan de lo que se vende y piden en consecuencia; la publicidad es mínima y se confía en las tiendas en "
                "calles principales y en la tienda online. Fabricar cerca de España cuesta más que comprar en Asia, pero permite "
                "comprar por adelantado solo una parte de cada temporada y vender más a precio completo. Los euros por prenda son "
                "ilustrativos."]),
            figs=[
                dict(case=True, t="Actividades primarias y de apoyo: la rapidez nace en cuatro de nueve",
                     fig=B.ex_vc_chain("es"),
                     cap="Las nueve actividades lado a lado, una cadena media típica que compra en Asia frente a Inditex, y cuánto difiere cada una "
                         "(la cadena típica es ilustrativa).",
                     side=["Inditex se aparta de una cadena típica en aprovisionamiento, RR. HH., operaciones y logística externa; en logística "
                           "interna y servicio, apenas."]),
                dict(case=True, t="Margen: fabricar cerca cuesta 1,20 € más por prenda y ahorra 3,00 €",
                     fig=B.ex_vc_margin("es"),
                     cap="Coste por prenda por actividad de una cadena media que compra en Asia y de Inditex, con un precio de catálogo de 30 € y el "
                         "resto no vendido rebajado un 40% (ilustrativo).",
                     side=["Inditex gasta más en operaciones y logística y menos en marketing; los 1,20 € extra ahorran 3,00 € de rebajas, así que el "
                           "margen sube 1,80 €."]),
                dict(case=True, t="Interrelaciones: la ventaja es el ciclo tienda-diseño, no una actividad",
                     fig=B.ex_vc_links("es"),
                     cap="El ciclo que une tiendas, equipos de diseño, fábricas cercanas y centros logísticos de Inditex, frente a una cadena tradicional.",
                     side=["Los rivales tienen cada caja; les faltan datos de venta que lleguen a diseño y producción en días, y por eso el VRIO "
                           "ve el ciclo difícil de imitar."]),
            ],
            trap="No hay que mezclar los dos grupos. Formar al personal es RR. HH. (apoyo), no servicio; la gestión de equipajes en una aerolínea es una "
                 "actividad primaria (operaciones), mientras que la decisión de comprar o arrendar aviones es aprovisionamiento y el lobby es "
                 "infraestructura de la empresa.",
            sm=["Cinco actividades primarias y cuatro de apoyo; margen = lo que pagan los compradores − el coste de las nueve; coste y valor por actividad.",
                "Después, buscar la interrelación: Inditex paga 1,20 € más por prenda por fabricar cerca y ahorra 3,00 € de rebajas (ilustrativo)."],
            rule="Margen = valor para el comprador menos el coste de las nueve actividades; buscar la interrelación que los rivales no pueden copiar.",
        )],
    ),
    dict(
        title="Recursos, capacidades y la prueba VRIO",
        lead="La visión basada en los recursos pregunta qué tiene la empresa que los rivales no pueden conseguir ni copiar; el VRIO es la prueba.",
        mini=mini_vrio(),
        gl="Valioso, raro, difícil de imitar, organización: el primer «no» dice cuánto dura la ventaja.",
        steps=[dict(
            id="u4-vrio",
            title="De los recursos a una ventaja sostenible",
            kp="La <b>visión basada en los recursos</b> explica por qué empresas del mismo sector obtienen resultados distintos a partir de lo que "
               "cada una tiene y sabe hacer. Los <b>recursos</b> son los activos que la empresa posee o controla, tangibles o intangibles; las "
               "<b>capacidades</b> son su habilidad para combinarlos y obtener resultados. No todo recurso da una ventaja, y la prueba <b>VRIO</b> "
               "los ordena: para sostenerla, un recurso o una capacidad debe ser <b>valioso</b>, <b>raro</b>, <b>difícil de imitar</b> y "
               "aprovechado por una <b>organización</b> preparada para ello, y el primer «no» da el resultado.",
            fig=B.fig_vrio_frame("es"),
            ft="El marco: cuatro preguntas; el primer «no» da el resultado",
            side=["Las preguntas se hacen en orden, un recurso cada vez: un «no» detiene la prueba y da el resultado; cuatro síes dan una ventaja que "
                  "dura mientras se mantienen sus fuentes."],
            cap="La escalera VRIO sin empresa: cada pregunta, el resultado cuando la respuesta es no y qué significa ese resultado.",
            pts=[
                ("Recursos", "Los recursos son lo que la empresa posee o controla. Los tangibles se pueden contar: plantas, tiendas, sistemas, caja. "
                             "Los intangibles no: marcas, saber hacer, patentes, relaciones, cultura. Los intangibles suelen ser la ventaja más "
                             "fuerte, por ser más difíciles de copiar y no aparecer casi nunca en el balance."),
                ("Capacidades", "Una capacidad es la habilidad de la empresa para combinar recursos en un resultado, como lanzar productos con rapidez. "
                                "Vive en rutinas, así que suele estar en las interrelaciones de la cadena de valor, y es la capacidad, no cada recurso, "
                                "la que suele superar la prueba."),
                ("Las preguntas VRIO", "<b>Valioso</b>: ¿baja el coste o sube lo que paga el comprador? Si no, es una desventaja. <b>Raro</b>: ¿lo tienen "
                                       "pocos rivales? Si no, solo paridad. <b>Difícil de imitar</b>: ¿es costoso de copiar, sin sustituto (la N de VRIN)? Si "
                                       "no, es temporal. <b>Organización</b>: ¿la estructura, los sistemas y los incentivos permiten aprovecharlo? Si no, "
                                       "queda sin explotar. Solo cuatro síes dan una ventaja competitiva sostenible."),
                ("Fuentes de inimitabilidad", "Cuatro razones hacen difícil imitar un recurso: singularidad física (una ubicación, una licencia), dependencia de la "
                                              "trayectoria (construido a lo largo de una historia larga), ambigüedad causal (los rivales no saben qué lo hace "
                                              "funcionar) y complejidad social (confianza, cultura, relaciones). Hay que nombrar las que protegen la ventaja."),
                ("Organización", "La O pregunta si la estructura, los sistemas, los incentivos y la cultura (las 7S) permiten a la empresa capturar el "
                                 "valor. Un recurso valioso, raro e inimitable se desperdicia si las decisiones se toman en el sitio equivocado o se "
                                 "premia otra cosa; el remedio es organizativo."),
            ],
            how=["Se enumeran los principales recursos y la capacidad que los combina, se recorre la escalera recurso a recurso con "
                 "evidencia del caso, parando en el primer no, y se nombra el recurso que sostiene la ventaja y lo que la protege."],
            case=dict(name="Inditex", ctx=[
                "Uno a uno, los recursos de Inditex no son excepcionales: centros logísticos en España, fábricas propias y cercanas, "
                "tiendas en calles principales, etiquetas RFID en las prendas, un solo stock para tienda y online, diseñadores y "
                "equipos comerciales en Arteixo y caja neta. A los rivales les ha costado décadas igualar cómo el grupo los combina en "
                "una respuesta rápida: diseños nuevos en tienda en semanas, reposición dos veces por semana, con los encargados de "
                "tienda decidiendo qué pedir. Se construyó paso a paso desde los primeros talleres del fundador en los años setenta."]),
            figs=[
                dict(case=True, t="Recursos y capacidades: activos corrientes forman la respuesta rápida",
                     fig=B.ex_vrio_resources("es"),
                     cap="Los recursos tangibles e intangibles de Inditex, la capacidad que los combina y lo que consigue.",
                     side=["Un rival puede comprar o construir cada recurso de la izquierda; la capacidad del centro es la que da ventas a precio "
                           "completo y visitas frecuentes."]),
                dict(case=True, t="La prueba VRIO: lo que se puede comprar da paridad; el sistema dura",
                     fig=B.ex_vrio_table("es"),
                     cap="La escalera VRIO aplicada a cuatro recursos de Inditex, parando en el primer no.",
                     side=["Las tiendas y el RFID son valiosos pero comunes; un diseño de éxito se copia en semanas; la marca y el sistema de "
                           "respuesta rápida superan las cuatro preguntas."]),
                dict(case=True, t="Difícil de imitar: los rivales ven cada pieza pero no rehacen el conjunto",
                     fig=B.ex_vrio_inimit("es"),
                     cap="Por qué la combinación es difícil de imitar: tres fuentes de inimitabilidad y la organización que la aprovecha.",
                     side=["La dependencia de la trayectoria, la ambigüedad causal y la complejidad social protegen el sistema; la O se cumple porque "
                           "encargados y diseñadores deciden."]),
            ],
            trap="Una capacidad no es un recurso: la pregunta del test del curso sobre Gillette, que combina varias tecnologías para liderar el mercado "
                 "de maquinillas, busca «capacidades organizativas», no recursos tangibles ni intangibles. Y «difícil de imitar» no es lo mismo que "
                 "«patentado»: las patentes caducan y se pueden sortear.",
            sm=["Los recursos (tangibles, intangibles) se combinan en capacidades; el VRIO prueba uno cada vez: valioso, raro, difícil de imitar, organización.",
                "El primer no da el resultado. Inditex: las tiendas dan paridad, un diseño de éxito una ventaja temporal, la respuesta rápida dura."],
            rule="Un recurso cada vez; el primer «no» da el resultado.",
        )],
    ),
    dict(
        title="Benchmarking frente a los mejores",
        lead="Medir un proceso frente a quien mejor lo hace, dentro o fuera del sector, y convertir la brecha en un objetivo.",
        mini=mini_benchmarking(),
        gl="Elegir el KPI, encontrar al mejor, valorar la brecha en €, aprender cómo lo hace, adaptar; nunca solo copiar.",
        steps=[dict(
            id="u4-benchmarking",
            title="Medir la brecha y convertirla en dinero",
            kp="El <b>benchmarking</b> mide un proceso o un resultado de la empresa frente a quien mejor lo hace, un rival, otra unidad del grupo o "
               "una empresa de otro sector, para entender cómo lo consigue el mejor y cerrar la brecha. Es un proceso sistemático y continuo, no una "
               "comparación puntual, y no es copiar: las diapositivas insisten en que no es imitación ni plagio, sino aprendizaje adaptado a la "
               "propia cadena.",
            fig=B.fig_bm_frame("es"),
            ft="El marco: cinco pasos, tres referencias, una brecha valorada en euros",
            side=["El ciclo se repite porque el mejor sigue avanzando; una brecha solo mueve a actuar cuando tiene un valor en euros y un objetivo "
                  "con fecha."],
            cap="El benchmarking sin empresa: los cinco pasos, los tres tipos de referencia, cómo valorar la brecha y cómo obtener los datos.",
            pts=[
                ("Elegir el KPI", "Se parte de un proceso que importa para la estrategia y se eligen KPI que lo miden: plazo, coste por unidad, "
                                  "porcentaje vendido a precio completo, rotación del stock, satisfacción del cliente. Se eligen porque mueven el margen, "
                                  "no porque sus datos sean fáciles de encontrar."),
                ("Elegir la referencia", "El benchmarking <b>competitivo</b> compara con el mejor rival directo, normalmente del grupo estratégico. El "
                                         "<b>interno</b> compara unidades del mismo grupo, con los datos a mano. El <b>funcional</b> busca al mejor en una "
                                         "función en cualquier sector, y a menudo da los mayores saltos."),
                ("Medir la brecha en euros", "Una brecha en puntos porcentuales se convierte en dinero: diferencia en el KPI × el volumen al que se aplica × el "
                                             "valor de una unidad del KPI. Así se ordenan las brechas, se justifica la inversión y se fija un objetivo con fecha "
                                             "para el cuadro de mando integral."),
                ("Aprender cómo, después adaptar", "El resultado del mejor sale de un sistema, no de una práctica visible: hay que entender el mecanismo y adaptarlo a la "
                                                   "propia cadena, recursos y clientes. Copiar una pieza visible añade coste y deja la brecha abierta, por la ambigüedad "
                                                   "causal."),
            ],
            how=["Se nombran el proceso y el KPI, se justifica la referencia, se ponen los dos valores lado a lado y se convierte la "
                 "brecha en euros al año; se explica el mecanismo y se propone un objetivo adaptado, con fecha y responsable."],
            case=dict(name="Inditex", ctx=[
                "Inditex es la referencia frente a la que hacen benchmarking la mayoría de las cadenas de moda, porque vende a precio "
                "completo una parte de su colección inusualmente grande: sus diseños llegan a las tiendas en semanas, así que compra a "
                "ciegas menos parte de cada temporada y menos prendas acaban en rebajas. Las diapositivas toman una cadena hipotética "
                "de gama media, del grupo estratégico de Inditex, que compra sobre todo en Asia y planifica la temporada con meses de "
                "antelación; todas las cifras son ilustrativas."]),
            figs=[
                dict(case=True, t="Elegir el KPI y la referencia: cuatro KPI frente a Inditex", fig=B.ex_bm_kpis("es"),
                     cap="Cuatro KPI de una cadena de gama media frente a Inditex, su referencia competitiva (cifras ilustrativas).",
                     side=["Las cuatro brechas apuntan al mismo lado pero no pesan igual: el plazo mueve a las demás, y las ventas a precio completo "
                           "son el KPI que se traduce en euros."]),
                dict(case=True, t="Medir la brecha en euros: 25 puntos a precio completo = 60 M€ al año", fig=B.ex_bm_value("es"),
                     cap="Ingresos de 600 M€ de stock a precio de catálogo, con el resto rebajado un 40%, al 60% de la cadena, a su objetivo del 70% "
                         "y al 85% de Inditex (ilustrativo).",
                     side=["Cada punto de ventas a precio completo vale 600 × 1% × 40% = 2,4 M€ al año: el objetivo de 10 puntos vale 24 M€ y la "
                           "brecha entera, 60 M€."]),
                dict(case=True, t="Aprender cómo, después adaptar: bajar el plazo donde la moda cambia más",
                     fig=B.ex_bm_learn("es"),
                     cap="El mecanismo detrás de la brecha, para la cadena y para Inditex, y el objetivo adaptado.",
                     side=["Copiar las tiendas o los precios de Inditex dejaría la brecha abierta; acortar el plazo de la parte de la colección que más "
                           "cambia ataca su causa."]),
            ],
            trap="Hacer benchmarking no es copiar el producto ni la marca del líder: las diapositivas insisten en que no es imitación ni plagio. Copiar "
                 "un resultado sin el sistema que lo produce rara vez funciona (ambigüedad causal, 4.3.1).",
            sm=["Elegir el KPI y la referencia (competitiva, interna, funcional), medir la brecha en euros, aprender cómo, adaptar con fecha objetivo.",
                "La cadena frente a Inditex: 25 puntos de ventas a precio completo = 60 M€ al año; el 70% en 2028 = 24 M€, con plazos más cortos."],
            rule="Un benchmark solo sirve cuando la brecha tiene una cifra y una fecha objetivo.",
        )],
    ),
    dict(
        title="La matriz BCG de crecimiento y cuota",
        lead="Situar cada negocio por crecimiento del mercado y cuota relativa para decidir de dónde sale la caja del grupo y adónde va.",
        mini=mini_bcg(),
        gl="Cortes: crecimiento del 10% y cuota relativa de 1; las vacas financian estrellas y dilemas elegidos; los perros se cosechan o venden.",
        steps=[dict(
            id="u4-bcg",
            title="Situar una cartera: cuota relativa, crecimiento y caja",
            kp="Un grupo con varios negocios tiene que decidir adónde va su dinero. La <b>matriz BCG de crecimiento y cuota</b> sitúa cada negocio "
               "con dos cifras: el <b>crecimiento de su mercado</b> y su <b>cuota relativa de mercado</b>, sus ventas divididas entre las de su "
               "mayor rival. Como la cuota baja el coste por la curva de experiencia y el crecimiento exige inversión, las cuatro casillas describen "
               "la caja que cada negocio genera o consume: <b>estrellas</b>, <b>dilemas</b>, <b>vacas lecheras</b> y <b>perros</b>.",
            fig=B.fig_bcg_frame("es"),
            ft="El marco: crecimiento × cuota relativa, cuatro perfiles de caja",
            side=["Cuota en escala logarítmica con corte en 1, crecimiento con corte cerca del 10%; la caja va de las vacas, que necesitan poco, "
                  "a estrellas y dilemas elegidos."],
            cap="La matriz BCG sin empresa: los ejes y los cortes, cada casilla con su perfil de caja y su estrategia, y los flujos de caja.",
            pts=[
                ("Cuota relativa y crecimiento del mercado", "La cuota relativa son las ventas del negocio divididas entre las de su mayor rival (o las del segundo si lidera), así "
                                                             "que solo supera 1 para el líder; se dibuja en escala logarítmica con el corte en 1. El crecimiento es el de todo el "
                                                             "mercado, con corte cerca del 10% anual. El área del círculo muestra las ventas."),
                ("Estrellas", "Crecimiento alto y cuota alta: lidera un mercado que crece. Genera mucha caja pero necesita mucha en capacidad y "
                              "stock, así que su flujo de caja está más o menos equilibrado. Invertir para seguir liderando: cuando el mercado se "
                              "frene, una estrella que conservó su cuota se convierte en vaca lechera."),
                ("Vacas lecheras", "Crecimiento bajo y cuota alta: el líder de un mercado maduro. La cuota le da el coste más bajo por la curva de "
                                   "experiencia y pide poca inversión, así que genera un gran excedente: mantener la posición y usar la caja para "
                                   "financiar el grupo."),
                ("Dilemas", "Crecimiento alto y cuota baja: un mercado atractivo pero por detrás del líder, así que consume mucha caja. El grupo no "
                            "puede apoyarlos a todos: invertir con fuerza en los pocos que pueden llegar a liderar, creciendo solo, con alianzas o "
                            "comprando, y dejar o vender el resto."),
                ("Perros", "Crecimiento bajo y cuota baja: poca caja en ningún sentido y malas perspectivas. Cosechar, reenfocarse en un nicho "
                           "rentable, o vender el negocio o integrarlo en otro. La matriz solo señala un perro: hay que mirar su margen antes de "
                           "decidir."),
                ("Equilibrio y límites", "Una cartera sana tiene vacas que financian estrellas y unos pocos dilemas elegidos, y pocos perros. La matriz muestra "
                                         "con claridad los flujos de caja pero usa solo dos variables: la cuota no es beneficio, la definición del mercado "
                                         "cambia el resultado y se ignoran las sinergias. GE y ADL añaden criterios."),
            ],
            how=["Se calculan la cuota relativa y el crecimiento en una tabla breve, se sitúan los negocios con círculos según las "
                 "ventas, se dice de dónde sale la caja y adónde debe ir, y se anota lo que la matriz deja fuera."],
            case=dict(name="Inditex", ctx=[
                "Inditex es un grupo de marcas, cada una dirigida a un cliente distinto: Zara, la marca principal; Pull&Bear y Bershka "
                "para jóvenes; Stradivarius para mujeres jóvenes; Massimo Dutti en la gama alta; Oysho para lencería, ropa de casa y "
                "deporte; Zara Home para el hogar; Uterqüe para complementos, hasta que se integró en Massimo Dutti. El curso las sitúa "
                "en la BCG con datos de 2015: Bershka estrella, Zara y Stradivarius vacas lecheras, Massimo Dutti, Oysho y Zara Home "
                "dilemas, Pull&Bear y Uterqüe perros. Las ventas son aproximadas; los rivales y los crecimientos son ilustrativos."]),
            figs=[
                dict(case=True, t="Cuota relativa y crecimiento: las cifras que sitúan cada marca (2015)",
                     fig=B.ex_bcg_calc("es"),
                     cap="Cuota relativa y crecimiento del mercado de las ocho marcas de Inditex en 2015 (ventas aproximadas; rivales y crecimientos "
                         "ilustrativos).",
                     side=["Solo Zara, Bershka y Stradivarius lideran sus segmentos; el crecimiento del mercado, no el de la marca, separa estrellas "
                           "de vacas y dilemas de perros."]),
                dict(case=True, t="Vacas lecheras: Zara y Stradivarius suman el 71% y financian el resto",
                     fig=B.ex_bcg_plot("es"),
                     cap="Peso de cada casilla BCG en las ventas de Inditex de 2015, marca a marca, y adónde va la caja de las vacas (ventas aproximadas).",
                     side=["Zara sola es cerca de dos tercios del grupo: las vacas bastan para financiar la estrella y todos los dilemas, así que la "
                           "decisión es dónde rinde más la caja."]),
                dict(case=True, t="Perros: Uterqüe integrada en Massimo Dutti, Pull&Bear mantenida",
                     fig=B.ex_bcg_dog("es"),
                     cap="Los dos perros del ejercicio de 2015 y dos decisiones distintas.",
                     side=["La matriz señala a los perros, no decide: una marca muy pequeña se integró, una grande con clientes propios se mantuvo, y "
                           "la GE explica por qué."]),
            ],
            trap="La cuota relativa no es la cuota de mercado: una cuota del 15% es una cuota relativa de 1,5 si el siguiente rival tiene un 10%. Y el "
                 "eje del crecimiento es el crecimiento del mercado, no el de las ventas propias de la empresa.",
            sm=["Cuota relativa = ventas propias ÷ las del mayor rival (escala log., corte en 1); corte de crecimiento cerca del 10%; círculos según ventas.",
                "Las vacas financian estrellas y dilemas elegidos; los perros se cosechan, reenfocan o venden. Inditex 2015: Zara vaca, Bershka estrella."],
            rule="Cuota relativa = ventas propias / mayor rival; el crecimiento es el del mercado.",
        )],
    ),
    dict(
        title="La matriz McKinsey/GE",
        lead="Una matriz de nueve celdas que sustituye crecimiento y cuota por puntuaciones ponderadas de atractivo de la industria y posición competitiva.",
        mini=mini_ge(),
        gl="Nueve celdas, tres zonas: invertir y crecer, selectiva, cosechar o desinvertir; cada eje es una puntuación ponderada.",
        steps=[dict(
            id="u4-ge",
            title="Puntuaciones ponderadas, nueve celdas y tres zonas",
            kp="La <b>matriz McKinsey/GE</b> responde a la misma pregunta que la BCG, adónde debe ir el dinero del grupo, con ejes más ricos. En vez "
               "del crecimiento del mercado usa el <b>atractivo de la industria</b>, y en vez de la cuota relativa la <b>posición competitiva</b>, y "
               "cada eje se construye como una <b>puntuación ponderada</b> de varios factores. Las nueve celdas forman tres zonas: <b>invertir y "
               "crecer</b>, inversión <b>selectiva</b> y <b>cosechar o desinvertir</b>.",
            fig=B.fig_ge_frame("es"),
            ft="El marco: atractivo × posición, nueve celdas, tres zonas",
            side=["Cada eje es una puntuación ponderada de 1 a 5, dividida en bajo, medio y alto; los colores siguen las diagonales, de crecer "
                  "(arriba a la izquierda) a salir."],
            cap="La matriz GE sin empresa: las nueve celdas en tres zonas, y los factores y la puntuación ponderada de cada eje.",
            pts=[
                ("Atractivo de la industria", "El eje vertical es externo: el atractivo del sector. Sus factores incluyen el tamaño y el crecimiento del mercado, los "
                                              "márgenes, la rivalidad, las barreras de entrada, la ciclicidad y el riesgo, alimentados por las cinco fuerzas y el "
                                              "PESTEL. Un mercado grande y rentable pero lento puede puntuar alto."),
                ("Posición competitiva", "El eje horizontal es interno: la fortaleza del negocio frente a sus rivales. Sus factores incluyen la cuota relativa, "
                                         "la marca, la calidad, la posición en costes, la distribución y la tecnología, tomados de la cadena de valor, el VRIO y "
                                         "el benchmarking."),
                ("Puntuación ponderada", "Para cada eje se eligen factores, se les da un peso de modo que sumen 1, se puntúa de 1 a 5 y se suma peso × nota. El "
                                         "resultado se divide en tercios: bajo por debajo de 2,33, medio hasta 3,67, alto por encima. La celda descansa en "
                                         "factores y pesos explícitos, no en una opinión."),
                ("Tres zonas", "Las tres celdas de arriba a la izquierda son la zona de <b>invertir y crecer</b>. La diagonal de abajo a la izquierda "
                               "a arriba a la derecha es <b>selectiva</b>: invertir solo con un fin claro. Las tres celdas de abajo a la derecha son "
                               "<b>cosechar o desinvertir</b>: recoger la caja o salir."),
                ("La GE frente a la BCG", "La GE puede llevar la contraria a la BCG: un negocio de un mercado lento puede ser perro en la BCG y estar en el "
                                          "centro selectivo si su sector es grande y rentable y su marca fuerte. El precio es la subjetividad en factores, pesos "
                                          "y notas."),
            ],
            how=["Se exponen los factores y los pesos de cada eje, se puntúa con los datos del caso, se muestran las dos sumas "
                 "ponderadas, se sitúa el negocio y se nombran la zona y la estrategia. Si también se pide la BCG, se dice por qué "
                 "difieren."],
            case=dict(name="Inditex", ctx=[
                "El curso también sitúa las marcas de Inditex en la matriz GE, con datos de 2010: Zara sola en la esquina de invertir y "
                "crecer, casi todas las demás en el centro selectivo, Oysho y Uterqüe en la fila inferior, para cosechar o replantear; "
                "Uterqüe acabó integrada en Massimo Dutti. La distribución de moda es un mercado enorme, con buenos márgenes para los "
                "líderes y una rivalidad intensa. Los factores, pesos y notas son ilustrativos."]),
            figs=[
                dict(case=True, t="Puntuación ponderada: los factores, no una opinión, sitúan a Zara",
                     fig=B.ex_ge_score("es"),
                     cap="Las dos puntuaciones ponderadas de Zara, factor a factor (pesos y notas ilustrativos).",
                     side=["El tamaño, los márgenes y las barreras hacen atractivo el sector pese a la rivalidad intensa; la marca y la rapidez hacen "
                           "fuerte a Zara, que cae en invertir y crecer."]),
                dict(case=True, t="Tres zonas: solo Zara recibe dinero para crecer; cinco marcas, selectivo", fig=B.ex_ge_plot("es"),
                     cap="Las marcas de Inditex repartidas en las tres zonas según el ejercicio del curso de 2010, cada una con sus dos puntuaciones "
                         "ponderadas (ilustrativas).",
                     side=["Cinco de las ocho marcas son selectivas: reciben dinero solo con un fin, como crecer online o fuera; Oysho y Uterqüe se "
                           "cosechan o se replantean."]),
                dict(case=True, t="La GE frente a la BCG: Pull&Bear pasa de perro a apuesta selectiva",
                     fig=B.ex_ge_vs_bcg("es"),
                     cap="Pull&Bear en la BCG (ejercicio de 2015) y en la GE (notas ilustrativas).",
                     side=["La BCG solo ve 0,70 y 4%; la GE añade el tamaño y los márgenes del mercado y la marca, y lleva a Pull&Bear de cosechar a "
                           "invertir de forma selectiva."]),
            ],
            trap="Las notas son subjetivas: dos analistas pueden situar el mismo negocio en celdas distintas. Hay que decir qué factores y pesos se han "
                 "usado, y mantener los ejes separados (el atractivo es externo, la posición es interna).",
            sm=["Atractivo (externo) × posición (interna), cada uno Σ peso × nota de 1 a 5; nueve celdas en tres zonas.",
                "Invertir y crecer, selectiva, cosechar o desinvertir. Inditex 2010: solo Zara arriba a la izquierda; Pull&Bear selectiva, no perro."],
            rule="Pesos × notas en cada eje; la celda es un resultado, no una opinión.",
        )],
    ),
    dict(
        title="La matriz de Arthur D. Little",
        lead="Cruza la etapa del ciclo de vida del sector con cinco niveles de posición competitiva para leer el riesgo y la estrategia que cada negocio puede permitirse.",
        mini=mini_adl(),
        gl="Cuatro etapas de madurez × cinco posiciones; la zona I se desarrolla de forma natural, la II de forma selectiva, la III se retira.",
        steps=[dict(
            id="u4-adl",
            title="Madurez del sector, posición competitiva y riesgo",
            kp="La <b>matriz de Arthur D. Little</b> cruza la <b>madurez del sector</b>, su etapa del ciclo de vida (nuevo, crecimiento, madurez, "
               "declive), con la <b>posición competitiva</b> del negocio, en cinco niveles de dominante a marginal. Cada celda lleva dos riesgos, el "
               "del sector y el de la empresa, y cae en una de tres zonas que fijan la estrategia que el negocio puede permitirse: <b>desarrollo "
               "natural</b>, <b>desarrollo selectivo</b> o <b>retirada</b>.",
            fig=B.fig_adl_frame("es"),
            ft="El marco: madurez del sector × posición competitiva, tres zonas",
            side=["El riesgo sectorial baja a medida que el sector madura; el riesgo competitivo sube a medida que la posición se debilita. La zona "
                  "sale de los dos riesgos juntos."],
            cap="La matriz ADL sin empresa: cuatro etapas de madurez, cinco posiciones, las tres zonas y el sentido en que sube cada riesgo.",
            pts=[
                ("Madurez del sector", "El eje horizontal es la etapa del sector en su ciclo de vida, que se juzga por el crecimiento, la estabilidad de la "
                                       "tecnología y de las cuotas, el número de rivales y las barreras de entrada: nuevo (crece deprisa, reglas poco claras), "
                                       "en crecimiento (llegan competidores), maduro (cuotas estables) o en declive (se encoge y se concentra). Es la etapa "
                                       "del sector, no el crecimiento de las ventas propias."),
                ("Posición competitiva", "El eje vertical tiene cinco niveles. Un negocio <b>dominante</b> marca las reglas de su sector; uno <b>fuerte</b> "
                                         "sigue su propia estrategia sin verse amenazado; uno <b>favorable</b> tiene fortalezas en algunos segmentos; uno "
                                         "<b>débil</b> sobrevive pero no sostiene sus resultados; uno <b>marginal</b> apenas es viable."),
                ("Los dos riesgos", "El riesgo sectorial es máximo en los sectores jóvenes, donde la demanda, la tecnología y las reglas son inciertas, y "
                                    "mínimo en los maduros. El riesgo competitivo es máximo en las posiciones débiles y marginales. En un sector maduro, el "
                                    "riesgo depende sobre todo de la posición."),
                ("Tres zonas", "La <b>zona I, desarrollo natural</b>: posiciones fuertes; invertir para crecer con el mercado, o mantener el liderazgo "
                               "y generar caja. La <b>zona II, desarrollo selectivo</b>: el centro; mejorar la posición, buscar un nicho o demostrar "
                               "el negocio, a menudo con un socio o un plazo. La <b>zona III, retirada</b>: posiciones débiles en sectores viejos; "
                               "cosechar, vender o cerrar."),
                ("La ADL frente a la BCG y la GE", "La ADL mantiene los ejes externo e interno de la BCG pero sustituye el crecimiento del mercado por la etapa del "
                                                   "sector, lo que añade una lectura del riesgo; como en la GE, su eje de posición es un juicio sobre varios factores. Las "
                                                   "tres son intuitivas pero solo orientativas: dos dimensiones, una foto estática."),
            ],
            how=["Se justifican con hechos del caso la etapa del sector y la posición de cada negocio, se sitúa, se nombran la zona y "
                 "los dos riesgos, y se da una estrategia con sus medios y, en la zona II, un plazo."],
            case=dict(name="Inditex", ctx=[
                "Los negocios de Inditex están en sectores de etapas distintas. La distribución de moda general, que lidera Zara, es "
                "madura; la ropa deportiva, donde Oysho ha sumado ropa de deporte a su lencería y ropa de casa, ha seguido creciendo; "
                "los artículos para el hogar, el sector de Zara Home, son maduros; la reventa de ropa de segunda mano, en la que el "
                "grupo entró con Zara Pre-Owned en 2022, aún es joven. Uterqüe, una marca pequeña de complementos en un sector maduro, "
                "se integró en Massimo Dutti."]),
            figs=[
                dict(case=True, t="Tres zonas: en los sectores maduros, solo la posición decide la zona", fig=B.ex_adl_plot("es"),
                     cap="Tres negocios de Inditex en sectores maduros sobre una escalera de posiciones, y dos en sectores más jóvenes (etapas y "
                         "posiciones son juicios a partir de hechos públicos).",
                     side=["Zara, Zara Home y Uterqüe están en sectores maduros, así que solo su posición los reparte en las zonas I, II y III; el "
                           "mercado que crece sube a Oysho a la zona I."]),
                dict(case=True, t="Los dos riesgos: la reventa lleva el del sector, Uterqüe el de la posición", fig=B.ex_adl_life("es"),
                     cap="Los mismos negocios en el ciclo de vida del sector, con la posición, los riesgos y la zona de cada uno.",
                     side=["Zara Pre-Owned es joven y débil, así que es una prueba con plazo; Uterqüe tenía reglas conocidas pero una posición "
                           "marginal, y el grupo la retiró."]),
            ],
            trap="No hay que confundir el eje horizontal de la ADL con el crecimiento del mercado (BCG): es la etapa del ciclo de vida del sector. Y "
                 "un sector maduro tiene un riesgo sectorial <b>bajo</b>, no alto: las reglas se conocen y cambian despacio.",
            more="<div class=\"tbl\"><table><thead><tr><th>Matriz</th><th>Eje externo</th><th>Eje interno</th><th>Mejor "
                 "para</th><th>Principal límite</th></tr></thead><tbody><tr><td>BCG</td><td>Crecimiento del mercado</td><td>Cuota "
                 "relativa de mercado</td><td>Flujos de caja entre negocios</td><td>Solo dos variables; cuota no es "
                 "beneficio</td></tr><tr><td>McKinsey/GE</td><td>Atractivo de la industria (ponderado)</td><td>Posición competitiva "
                 "(ponderada)</td><td>Priorizar la inversión con varios criterios</td><td>Pesos y notas "
                 "subjetivos</td></tr><tr><td>ADL</td><td>Madurez del sector (4 etapas)</td><td>Posición competitiva (5 "
                 "niveles)</td><td>Estrategia y riesgo según la etapa del ciclo de vida</td><td>Atractivo reducido a la "
                 "madurez</td></tr></tbody></table></div>",
            sm=["Madurez del sector (4 etapas) × posición competitiva (5 niveles); zona I natural, zona II selectiva, zona III retirada.",
                "La madurez baja el riesgo sectorial y una posición fuerte el competitivo. Inditex: Zara zona I, Pre-Owned zona II, Uterqüe zona III."],
            rule="Etapa del sector × fuerza de la posición = el riesgo que el negocio puede permitirse.",
        )],
    ),
]

EXS = [
    ("Un grupo de herramientas tiene cuatro negocios. Herramientas eléctricas: ventas de 200 M€, crecimiento del mercado del 4%, mayor rival 150 M€. "
     "Robots de jardín: 30 M€, crecimiento del mercado del 25%, somos líderes y el segundo vende 20 M€. Herramientas manuales: 60 M€, crecimiento del "
     "1%, líder 180 M€. Sensores inteligentes: 10 M€, crecimiento del 30%, líder 40 M€. Sitúalos en la BCG y di adónde debe ir la caja.",
     "<p>Cuotas relativas: herramientas eléctricas 200 / 150 = <b>1,33</b> (crecimiento del 4%) → <b>vaca lechera</b>; robots de jardín 30 / 20 = "
     "<b>1,5</b> (25%) → <b>estrella</b>; herramientas manuales 60 / 180 = <b>0,33</b> (1%) → <b>perro</b>; sensores inteligentes 10 / 40 = "
     "<b>0,25</b> (30%) → <b>dilema</b>.</p>"
     "<p>Las herramientas eléctricas son 200 / 300 = 67% de las ventas: financian el grupo. Su caja va primero a los robots de jardín, para mantener "
     "el liderazgo mientras el mercado crece, y después a los sensores inteligentes solo si hay un camino creíble al liderazgo (por ejemplo, un "
     "socio o una adquisición); si no, salir. Herramientas manuales: cosechar (inversión mínima) o vender.</p>"),
    ("El Grupo Alba puntúa su negocio de café. Atractivo: tamaño 0,20 × 4, crecimiento 0,30 × 2, márgenes 0,20 × 3, rivalidad 0,15 × 3, barreras "
     "de entrada 0,15 × 3. Posición: cuota relativa 0,30 × 5, marca 0,25 × 4, distribución 0,25 × 4, coste 0,20 × 3,5. ¿Dónde queda en la matriz "
     "GE y qué significa?",
     "<p>Atractivo = 0,8 + 0,6 + 0,6 + 0,45 + 0,45 = <b>2,9</b> (medio). Posición = 1,5 + 1,0 + 1,0 + 0,7 = <b>4,2</b> (fuerte).</p>"
     "<p>Atractivo medio × posición fuerte = la zona verde junto a la esquina superior izquierda: <b>invertir de forma selectiva para mantener y "
     "ampliar</b> el liderazgo, contener los costes y usar la caja que genera para las bebidas vegetales. La BCG lo llamaba vaca lechera; la GE "
     "coincide en que es fuerte, pero su atractivo medio indica que merece inversión de mantenimiento, no un presupuesto de crecimiento.</p>"),
    ("Aplica la prueba VRIO a cuatro recursos de Termoibérica: (a) la planta de Paterna; (b) la eficiencia de sus bombas de calor para el clima "
     "mediterráneo; (c) la red de 1.400 instaladores certificados; (d) Climas del Norte, el distribuidor mexicano que compró por 11 M€.",
     "<p>(a) Planta: valiosa, pero los rivales también tienen plantas → <b>paridad</b>.</p>"
     "<p>(b) Eficiencia del producto: valiosa y rara hoy en Iberia, pero los grupos japoneses y chinos pueden igualarla en pocos ciclos de "
     "producto → <b>ventaja temporal</b>.</p>"
     "<p>(c) Red de instaladores: valiosa (el 92% de las ventas pasa por instaladores y distribuidores), rara, difícil de imitar (dependencia de la "
     "trayectoria desde 1987 y complejidad social: confianza y un programa de puntos) y organizada → <b>ventaja sostenible</b> en Iberia. Fuera casi "
     "no existe (35, 22 y 0 instaladores).</p>"
     "<p>(d) Climas del Norte: valioso y raro (una red de promotores), pero la empresa no está organizada para explotarlo: un producto que no encaja "
     "y decisiones tomadas en Paterna → <b>ventaja no explotada</b>.</p>"),
    ("Construye un DAFO cruzado de Termoibérica con una estrategia por celda, usando los datos del caso.",
     "<p><b>F</b>: 23% de cuota en Iberia, 1.400 instaladores, margen del 9,8% por encima de la media europea. <b>D</b>: 9,9% de las ventas fuera "
     "(plan 18%), plazo de entrega de 12 semanas a Chile, decisiones centralizadas. <b>O</b>: subvenciones de la UE a la rehabilitación, normas de "
     "eficiencia energética en Chile. <b>A</b>: rivales asiáticos un 20% más baratos en Iberia y un 35% más baratos en México.</p>"
     "<p><b>FO</b>: usar el modelo de instaladores para captar la demanda de rehabilitación subvencionada en Iberia y los programas de eficiencia de "
     "Chile. <b>FA</b>: defender Iberia con servicio e instalación certificada, no con precio. <b>DO</b>: tener repuestos en Santiago y certificar "
     "instaladores locales para que la regulación chilena se convierta en una oportunidad. <b>DA</b>: donde la presión en costes es extrema y el "
     "producto no encaja (México), reducir la exposición: reenfocar la gama o salir.</p>"),
    ("Mesa Viva (ficticia) vende una mesa a 400 €. Coste por mesa por actividad: logística interna 40 €, operaciones 150 €, logística externa 60 €, "
     "marketing y ventas 50 €, servicio 10 €, actividades de apoyo 40 €. Su rival de referencia, al mismo precio: logística interna 35 €, operaciones "
     "120 €, logística externa 40 €, marketing y ventas 50 €, servicio 10 €, apoyo 45 €. ¿Dónde está la brecha y qué harías?",
     "<p>Coste de Mesa Viva = 40 + 150 + 60 + 50 + 10 + 40 = 350 € → margen 50 € (12,5%). Rival = 35 + 120 + 40 + 50 + 10 + 45 = 300 € → margen "
     "100 € (25%).</p>"
     "<p>Brecha de 50 €: operaciones 30 € (60%), logística externa 20 € (40%), logística interna 5 €, apoyo −5 €. La respuesta no es «recortar "
     "costes en todas partes»: hay que centrarse en operaciones (eficiencia de la planta, OEE, distribución en planta) y en logística externa "
     "(muebles desmontados, planificación de rutas). Cerrar ambas brechas duplica el margen hasta el 25%; gastar un poco más en apoyo, como hace "
     "el rival, puede ser parte de cómo lo consigue.</p>"),
    ("Sitúa tres negocios de un grupo de equipos energéticos en la matriz ADL y da a cada uno una estrategia: (a) electrolizadores de hidrógeno, "
     "sector nuevo, posición débil; (b) calderas de gas, sector en declive, posición fuerte; (c) bombas de calor, sector en crecimiento, posición "
     "favorable.",
     "<p>(a) Nuevo × débil → <b>zona II</b>: desarrollo selectivo; demostrar la viabilidad con un socio o un piloto y un plazo, porque carga con "
     "riesgo sectorial y competitivo a la vez.</p>"
     "<p>(b) Declive × fuerte → <b>zona II</b>, en el borde de la zona I: generar caja, invertir solo en mantenimiento y preparar la salida a medida "
     "que la regulación elimina las calderas.</p>"
     "<p>(c) Crecimiento × favorable → <b>zona I</b>: desarrollo natural; invertir para crecer con el mercado y subir a una posición fuerte, con "
     "la caja de las calderas.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u4-swot': 'El DAFO sitúa fortalezas y debilidades internas junto a oportunidades y amenazas externas. Solo es estratégico al cruzar cada casilla interna con cada externa: opciones ofensivas, defensivas, de reorientación o de supervivencia.',
    'u4-value-chain': 'La cadena de valor divide la empresa en cinco actividades primarias y cuatro de apoyo. El margen es el valor para el comprador menos el coste de las nueve, y las interrelaciones entre actividades son donde la ventaja es difícil de copiar.',
    'u4-vrio': 'La visión basada en recursos explica las diferencias de resultados por los recursos (activos) y las capacidades (saber combinarlos). El VRIO los prueba de uno en uno: valioso, raro, difícil de imitar y explotado por la organización; el primer no da el resultado.',
    'u4-benchmarking': 'El benchmarking compara un proceso o resultado con el mejor, sea rival o no, para aprender cómo lo logra y cerrar la brecha. Es sistemático, continuo y adaptado a la cadena propia: ni imitación ni plagio.',
    'u4-bcg': 'La matriz BCG sitúa cada negocio por crecimiento del mercado y cuota relativa (ventas sobre las del mayor rival). Sus cuatro casillas muestran la caja que generan o consumen: estrellas, interrogantes, vacas y perros.',
    'u4-ge': 'La matriz McKinsey/GE responde lo mismo con puntuaciones ponderadas de atractivo del sector y posición competitiva. Sus nueve celdas forman tres zonas: invertir y crecer, inversión selectiva, cosechar o desinvertir.',
    'u4-adl': 'La matriz Arthur D. Little cruza la etapa del ciclo de vida del sector con la posición competitiva del negocio (de dominante a marginal). Cada celda lleva dos riesgos y cae en una zona: desarrollo natural, selectivo o retirada.',
}
