"""Unidad 12: plantillas de caso, una estructura por tipo de caso (la rama «Tipos de caso» del mapa del caso, combinada
con las herramientas de CODE)."""
import re
from svg import Svg as _Svg
import bilingual.u12 as B

_NB = re.compile(r"(\d) (M€|€|M\b|h\b)")


class Svg(_Svg):
    """Svg cuyas cajas unen la cifra y su unidad con un espacio irrompible, para que «5,4 M€» no se parta en dos líneas."""
    def box(self, x, y, w, h, text="", *a, **k):
        if k.get("title"):
            k["title"] = _NB.sub("\\1\u00a0\\2", k["title"])
        return _Svg.box(self, x, y, w, h, _NB.sub("\\1\u00a0\\2", text) if text else text, *a, **k)


N = 12
TITLE = "Plantillas de caso: una estructura por tipo de caso"
SHORT = "Plantillas de caso"


def _n(v, d=0, sign=False):
    """Número con formato español: coma decimal, punto de miles y signo menos tipográfico."""
    s = "%.*f" % (d, abs(v))
    ent, _, dec = s.partition(".")
    ent = "{:,}".format(int(ent)).replace(",", ".")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + ent + ("," + dec if dec else "")


def _g(v):
    """Como %g, con coma decimal: 12.4 -> '12,4'; 24 -> '24'."""
    return ("%g" % v).replace(".", ",").replace("-", "−")


class _F:
    """Formato para hbars (llama a fmt.format(v))."""
    def __init__(self, d=0, pre="", post="", g=False):
        self.d, self.pre, self.post, self.g = d, pre, post, g

    def format(self, v):
        return self.pre + (_g(v) if self.g else _n(v, self.d)) + self.post


INTRO = [
    'La unidad 12 da una plantilla por tipo de caso: entrada en un mercado, F&A, rentabilidad, crecimiento, modelos de negocio, operaciones, lanzamiento y rescate, además de cómo convertir los anexos en un diagnóstico.',
    'El dilema del consejo indica el tipo: reconócelo, dibuja un árbol MECE y rellena cada rama con una herramienta del curso y una cifra.',
    'Termoibérica mezcla tres: entrada de mercado, la compra de Climas del Norte por 11 M€ y un plan que no da resultados.',
]

KEYWORDS = [
    ("Árbol de problemas", "la pregunta del caso dividida en ramas que no se solapan y que juntas la cubren (MECE)."),
    ("Cuota de equilibrio", "costes fijos / (contribución unitaria × unidades del mercado): la cuota necesaria para dejar de perder dinero."),
    ("Sinergias", "valor extra de combinar dos empresas: menos costes, más ingresos u otras ganancias; valen su valor actual."),
    ("Brecha de crecimiento", "ingresos objetivo menos adonde llega la empresa por inercia; las opciones deben cubrirla."),
    ("LTV/CAC", "valor del ciclo de vida del cliente (LTV), su contribución durante toda la relación, dividido entre el coste de "
                "adquisición de cliente (CAC); a partir de 3, más o menos, es sano."),
    ("OEE (eficiencia global del equipo)", "disponibilidad × rendimiento × calidad: la parte del tiempo planificado que produce unidades buenas."),
    ("TAM, SAM, SOM", "mercado total, la parte que tu modelo puede atender y la cuota que puedes ganar de forma realista."),
    ("Desviación", "real menos plan, por unidad, producto o país: el punto de partida de una reconducción."),
]

SM_BIG = dict(
    title="¿Qué plantilla? Lee la pregunta del consejo",
    sm=[
        "«¿Debemos entrar en el país Y?» → <b>entrada en un mercado</b> (12.1). «¿Debemos comprar Y? ¿A qué precio?» → <b>fusiones y "
        "adquisiciones</b> (12.2).",
        "«Los beneficios caen» → <b>rentabilidad</b> (12.3). «¿Cómo llegamos a X €?» → <b>crecimiento</b> (12.4).",
        "«¿Modelo A o modelo B?» → <b>modelos de negocio</b> (12.5). «Costes o retrasos en las operaciones» → <b>cadena de suministro y "
        "OEE</b> (12.6).",
        "«¿Debemos lanzarlo?» → <b>lanzamiento</b> (12.7). «El plan no da resultados» → <b>reconducción</b> (12.8), el tipo de Termoibérica.",
        "Cada plantilla: árbol → una herramienta por rama → las cifras → una recomendación con un KPI.",
    ],
    rule="La pregunta del consejo dice el tipo de caso; el tipo da el árbol.",
)


# ------------------------------------------------------------------ figura común: árbol de problemas


# ------------------------------------------------------------------ mini figures (chapter openers)
def mini_entry():
    s = Svg(200, 110, "La flecha de una empresa entra en la caja de un mercado; dentro, una barra de cuota que debe superar la marca del "
                      "punto muerto.")
    s.circle(22, 50, 16, tone="solid_blue", text="X", size=11, bold=True)
    s.arrow(40, 50, 70, 50, color="fg", sw=1.5)
    s.rect(72, 10, 122, 82, fill="grey", stroke="line", rx=8)
    s.text(133, 28, "mercado Y", size=10, color="fg", bold=True)
    s.rect(84, 44, 98, 12, fill="white", stroke="line", rx=3)
    s.rect(84, 44, 46, 12, fill="blue", stroke="blue", rx=3)
    s.line(144, 38, 144, 62, color="red", sw=2)
    s.text(144, 74, "punto muerto", size=9, color="red")
    s.text(100, 105, "cuota ganada frente a necesaria", size=9, color="muted")
    return s.render()


def mini_ma():
    s = Svg(200, 110, "Dos círculos suman un círculo mayor con sinergias: uno más uno da más de dos solo si el precio es el adecuado.")
    s.circle(28, 48, 22, tone="blue", text="X", size=11, bold=True)
    s.text(58, 53, "+", size=14, bold=True)
    s.circle(82, 48, 18, tone="orange", text="Y", size=11, bold=True)
    s.text(110, 53, "=", size=14, bold=True)
    s.circle(156, 48, 34, tone="green", text="X+Y + sinergias", size=9.5, bold=True)
    s.text(100, 95, "precio < valor independiente\n+ sinergias netas", size=9, color="muted")
    return s.render()


def mini_profit():
    s = Svg(200, 110, "Mini árbol de rentabilidad: el beneficio se divide en ingresos (clientes, frecuencia, gasto) y costes (fijos, "
                      "variables).")
    s.box(4, 40, 52, 24, "Beneficio", tone="solid_blue", size=9.5, rx=5, pad=2, bold=True)
    s.box(64, 14, 50, 22, "Ingresos", tone="blue", size=9, rx=5, pad=2)
    s.box(64, 70, 50, 22, "Costes", tone="red", size=9, rx=5, pad=2)
    s.line(56, 52, 60, 52, color="muted"); s.line(60, 25, 60, 81, color="muted")
    s.line(60, 25, 64, 25, color="muted"); s.line(60, 81, 64, 81, color="muted")
    for i, t in enumerate(["clientes", "frecuencia", "gasto"]):
        y = 2 + i * 17
        s.box(130, y, 66, 15, t, tone="grey", size=9, rx=4, pad=1)
        s.line(122, y + 7, 130, y + 7, color="muted")
    s.line(114, 25, 122, 25, color="muted"); s.line(122, 9, 122, 43, color="muted")
    for i, t in enumerate(["fijos", "variables"]):
        y = 66 + i * 20
        s.box(130, y, 66, 15, t, tone="grey", size=9, rx=4, pad=1)
        s.line(122, y + 7, 130, y + 7, color="muted")
    s.line(114, 81, 122, 81, color="muted"); s.line(122, 73, 122, 93, color="muted")
    return s.render()


def mini_growth():
    s = Svg(200, 110, "Dos barras: hoy y objetivo; la barra del objetivo se llena con la inercia y tres opciones de Ansoff hasta una línea "
                      "discontinua de objetivo.")
    s.rect(24, 50, 40, 46, fill="#8a95a8", stroke="#8a95a8", rx=2)
    s.text(44, 106, "hoy", size=9, color="muted")
    segs = [(50, 46, "#8a95a8"), (40, 10, "#c3ccd9"), (28, 12, "#2f5bd3"), (14, 14, "#2f5bd3"), (2, 12, "#b8460f")]
    for top, h, c in segs:
        s.rect(118, top, 40, h, fill=c, stroke="white", rx=1, sw=0.6)
    s.line(100, 4, 176, 4, color="red", dash="3 2", sw=1.4)
    s.text(138, 106, "objetivo", size=9, color="muted")
    s.text(184, 34, "Ansoff", size=9, color="blue", anchor="middle", bold=True)
    s.arrow(70, 70, 112, 70, color="fg", sw=1.2)
    s.text(91, 63, "brecha", size=9, color="orange", bold=True)
    return s.render()


def mini_bm():
    s = Svg(200, 110, "Dos modelos uno al lado del otro, cada uno con una barra de LTV y otra de CAC; B tiene la barra de LTV más alta.")
    base = 86
    for i, (lab, ltv, cac) in enumerate([("A", 30, 12), ("B", 70, 28)]):
        x = 30 + i * 90
        s.rect(x, base - ltv, 22, ltv, fill="#2f5bd3", stroke="#2f5bd3", rx=2)
        s.rect(x + 26, base - cac, 22, cac, fill="#b8460f", stroke="#b8460f", rx=2)
        s.text(x + 24, base + 13, "modelo " + lab, size=9.5, color="fg", bold=True)
    s.line(20, base, 180, base, color="muted")
    s.text(41, base - 34, "LTV", size=9, color="blue", bold=True)
    s.text(94, base - 18, "CAC", size=9, color="orange", bold=True)
    s.text(100, 108, "", size=9)
    return s.render()


def mini_ops():
    s = Svg(200, 110, "Cadena de suministro de cuatro pasos (compra, fábrica, almacén, entrega) con un OEE del 65 por ciento bajo la "
                      "fábrica.")
    steps = [("compra", "grey"), ("fábrica", "blue"), ("almacén", "grey"), ("entrega", "grey")]
    for i, (t, tone) in enumerate(steps):
        x = 2 + i * 49
        f, st = ("blue_s", "blue") if tone == "blue" else ("grey", "line")
        s.polygon([(x, 30), (x + 41, 30), (x + 47, 43), (x + 41, 56), (x, 56)] + ([(x + 6, 43)] if i else []), fill=f, stroke=st, sw=1.2)
        s.text(x + (26 if i else 22), 46.5, t, size=9, bold=i == 1)
    s.text(77, 74, "OEE 65%", size=10, color="orange", bold=True)
    s.text(77, 88, "D × R × C", size=9, color="muted")
    s.text(100, 16, "coste; tiempo; calidad por paso", size=9, color="muted")
    return s.render()


def mini_launch():
    s = Svg(200, 110, "Tres círculos anidados: TAM, SAM y SOM, la cuota realista.")
    s.circle(70, 56, 48, tone="grey")
    s.circle(70, 70, 33, tone="blue")
    s.circle(70, 84, 16, tone="solid_green")
    s.text(70, 22, "TAM", size=9.5, bold=True)
    s.text(70, 50, "SAM", size=9.5, color="blue", bold=True)
    s.text(70, 88, "SOM", size=9, color="white", bold=True)
    s.text(156, 40, "planifica con", size=9.5, color="muted")
    s.text(156, 54, "el SOM", size=10, color="green", bold=True)
    s.text(156, 76, "prueba con", size=9.5, color="muted")
    s.text(156, 90, "un MVP", size=10, color="blue", bold=True)
    return s.render()


def mini_turn():
    s = Svg(200, 110, "Cuatro flechas en fila: brecha, 7S, cambio, CMI.")
    labels = [("brecha", "#2f5bd3"), ("7S", "#2f5bd3"), ("cambio", "#1f7a4d"), ("CMI", "#1f7a4d")]
    for i, (t, c) in enumerate(labels):
        x = 4 + i * 48
        pts = [(x, 30), (x + 40, 30), (x + 50, 50), (x + 40, 70), (x, 70), (x + 10, 50)]
        s.polygon(pts, fill=c, stroke=c)
        s.text(x + 30, 54, t, size=10.5, color="white", bold=True)
    s.text(100, 92, "real ÷ plan → causa → solución → KPI", size=9, color="muted")
    s.text(100, 18, "un plan que no da resultados", size=9, color="orange", bold=True)
    return s.render()


def mini_exhibits():
    s = Svg(200, 110, "Cuatro barras de cumplimiento del plan, 101, 52, 68 y 28 por ciento, con la línea del plan en el 100 por ciento.")
    vals = [("Ib.", 101, "#1f7a4d"), ("Méx.", 52, "#b8460f"), ("Chile", 68, "#b8460f"), ("Mar.", 28, "#b03a3a")]
    base = 88
    for i, (p, v, c) in enumerate(vals):
        h = 70 * v / 110
        x = 16 + i * 44
        s.rect(x, base - h, 30, h, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 15, base - h - 3, "%d" % v, size=9, bold=True)
        s.text(x + 15, base + 12, p, size=9, color="muted")
    y100 = base - 70 * 100 / 110
    s.line(8, y100, 192, y100, color="fg", dash="4 3")
    s.line(8, base, 192, base, color="muted")
    return s.render()


# ------------------------------------------------------------------ table helper
def qtable(rows):
    body = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ('<div class="tbl"><table><thead><tr><th>Pregunta típica de examen</th><th>Qué debe contener la respuesta</th></tr></thead><tbody>%s'
            "</tbody></table></div>" % body)


# ------------------------------------------------------------------ chapters
# Each step: the template taught as theory (figure drawn without a company), then one real case worked through it (figures in bilingual/u12.py).
CHAPTERS = [
    dict(
        title="Entrada en un mercado",
        lead="¿Debe la empresa entrar en un país o segmento nuevo, y cómo? La cifra decisiva es la cuota necesaria para llegar al punto "
                     "muerto.",
        mini=mini_entry(),
        gl="Mercado, competencia, encaje, economía, modo, riesgos: entra donde la cuota que puedes ganar supera la cuota de equilibrio.",
        steps=[dict(
            id="u12-market-entry",
            title="Plantilla: ¿debe X entrar en el mercado Y, y cómo?",
            kp="Un caso de entrada en un mercado hace dos preguntas a la vez: si la empresa debe entrar en un país o segmento nuevo, y cómo. La "
               "plantilla las responde en un orden fijo, porque cada rama alimenta a la siguiente: un mercado atractivo no vale nada si la "
               "empresa no puede ganar en él, ganar no vale nada si la economía no compensa, y la economía depende del modo de entrada. La cifra "
               "que suele decidir el caso es la <b>cuota de equilibrio</b>: la cuota de mercado necesaria para cubrir los costes fijos de estar "
               "allí, comparada con la cuota que la empresa puede ganar de forma creíble.",
            fig=B.fig_entry("es"),
            ft="La plantilla de entrada: seis ramas, cada una con herramienta y cifra",
            side=["Lee cada fila de izquierda a derecha: la pregunta, la herramienta de la asignatura que la responde y la cifra que hay que "
                  "calcular con los anexos.",
                  "Las tres primeras ramas deciden si entrar; las tres últimas, cómo, y si esa forma compensa."],
            cap="La plantilla de entrada en un mercado dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla de "
                "decisión.",
            pts=[
                ("El mercado: tamaño, crecimiento y reglas", "Empieza por el tamaño y el crecimiento, porque fijan el premio: el valor del mercado, unidades × "
                 "precio, estimado de arriba abajo o de abajo arriba como en 3.6.1, y su tasa de crecimiento, que además sitúa el mercado en su "
                 "ciclo de vida (6.6.1). Un mercado joven crece deprisa pero todavía hay que enseñarle a comprar; uno maduro es grande pero está "
                 "disputado. El PESTEL (3.2.1) añade las reglas del juego, desde los límites a la propiedad extranjera hasta los aranceles y los "
                 "hábitos de consumo, y cada factor debe escribirse como oportunidad o amenaza con su efecto en las cifras, no como una lista."),
                ("La competencia y su reacción", "El tamaño no es beneficio. Las cinco fuerzas (3.3.1) dicen cuánto del valor del mercado "
                 "retienen los participantes: rivales locales fuertes, compradores poderosos o sustitutivos baratos reducen el margen que puede "
                 "ganar un recién llegado. Los grupos estratégicos (3.5.1) sitúan después al entrante: a qué grupo se une y qué altura tienen las "
                 "barreras de movilidad. La pregunta de futuro es la reacción de los que ya están, porque una guerra de precios el primer año "
                 "cambia todas las cifras de la rama económica; la respuesta debe decir qué harán probablemente los rivales y por qué."),
                ("Encaje: qué viaja y qué falta", "Una empresa gana fuera con lo que viaja. El VRIO (4.3.1) comprueba qué recursos siguen dando ventaja en "
                 "el mercado nuevo: una marca o un proceso pueden viajar, una red local no. La distancia CAGE (9.4.1) mide lo que separa los dos "
                 "mercados en cuatro ejes, cultural, administrativo, geográfico y económico, y cada distancia se convierte en un coste o en una "
                 "adaptación. El resultado de esta rama es una lista corta de carencias de capacidades, cada una con la forma de cubrirla: "
                 "adaptar, buscar un socio o crear."),
                ("La economía: la cuota de equilibrio", "La rama económica convierte el análisis en una sola comparación. El punto muerto (5.2.1) da el volumen que cubre "
                 "los costes fijos de estar en el mercado, costes fijos / contribución unitaria; dividido entre las unidades del mercado, se "
                 "convierte en la cuota de equilibrio. El plazo de recuperación y el VAN (5.4.1) añaden el tiempo, porque una entrada "
                 "suele perder dinero los primeros años. El veredicto compara la cuota de equilibrio con la cuota que la empresa puede ganar de "
                 "forma creíble en el año 3, la que las ramas de competencia y encaje acaban de hacer plausible, y la contrasta con una referencia "
                 "probada, como una unidad madura en el país de origen."),
                ("El modo de entrada", "Los modos de entrada de 9.3.1 van de la exportación y la licencia, pasando por la franquicia y la empresa mixta, "
                 "a la adquisición y la filial propia: cada paso añade control y margen, pero también costes fijos, capital y "
                 "riesgo. Por eso el modo cambia la economía: un socio soporta los costes fijos locales y se queda parte del margen, así que la "
                 "cuota de equilibrio baja, y también el beneficio con mucho volumen. La elección sigue la lógica de crear, aliarse o comprar "
                 "(7.4.1): aliarse donde falta conocimiento local o permiso, poseer donde el control importa y el volumen lo paga, y planificar el "
                 "paso de uno a otro."),
                ("Los riesgos y la decisión", "La última rama enumera lo que rompería el plan, normas del país, barreras que suben una "
                 "vez dentro, la reacción de los rivales, y somete la economía a esas pruebas, por ejemplo el plazo de recuperación con la mitad "
                 "de la cuota prevista. El DAFO (4.1.1) sirve aquí como resumen de las ramas anteriores, no como una lista nueva. La decisión "
                 "sigue la regla: entra si la cuota que la empresa puede ganar supera la cuota de equilibrio de un modo que pueda sostener, con "
                 "ese modo, un KPI y una fecha para comprobarlo; si el margen es estrecho, empieza con un piloto."),
            ],
            how=["Para usar la plantilla en un caso, dibuja las seis ramas antes de leer los anexos en detalle, responde las que los anexos "
                 "alimentan con una cifra cada una y termina con las dos cuotas comparadas y un modo elegido. Dos ramas respondidas con cifras "
                 "del caso y una decisión puntúan más que seis ramas nombradas sin datos."],
            case=dict(name="Starbucks en China", ctx=[
                "Starbucks abrió su primera tienda en China continental en Pekín en 1999, en un país que bebía té, donde el café era un lujo y la "
                "mayoría tomaba unas pocas tazas al año. Los minoristas extranjeros se enfrentaban entonces a normas estrictas de propiedad, así "
                "que entró región a región con socios locales, licenciatarios y empresas mixtas en el norte, el este y el sur, y adaptó las "
                "tiendas: más asientos, bebidas con té y comida local. A medida que cada región crecía compró la parte de sus socios; en 2017 pagó "
                "unos 1.300 M$ por la mitad que no tenía de la empresa mixta del este de China, unas 1.300 tiendas, y desde entonces gestiona "
                "todas las tiendas del país. China se convirtió en su segundo mercado, aunque desde 2017 rivales basados en una app, como Luckin "
                "Coffee, compitieron con dureza en precio. Los precios, costes y número de tiendas de las diapositivas económicas son "
                "ilustrativos, elegidos para que se vea cada punto de la plantilla."]),
            figs=[
                dict(case=True, t="¿Podemos ganar allí? CAGE: tres distancias altas, cada una con su respuesta", fig=B.ex_entry_cage("es"),
                     cap="Las cuatro distancias CAGE entre EE. UU. y China en 1999 y cómo respondió Starbucks a cada una.",
                     side=["La distancia no impidió la entrada: le dio forma. Cada distancia alta se convirtió en una adaptación de la tienda o "
                           "en un socio (9.4.1)."]),
                dict(case=True, t="¿Compensa? Una tienda llega al punto muerto con 360 bebidas al día", fig=B.ex_entry_store("es"),
                     cap="Punto muerto de una tienda por día, comparado con lo que vende una tienda madura (cifras ilustrativas).",
                     side=["La cuota de equilibrio a escala de tienda: costes fijos / contribución, por día, comparada con una referencia "
                           "probada y no con la esperanza (5.2.1)."]),
                dict(case=True, t="¿Cómo entrar? Con socio por debajo de 250 tiendas, propias por encima", fig=B.ex_entry_mode("es"),
                     cap="Beneficio de Starbucks en una región con un socio o con tiendas propias, según el número de tiendas (ilustrativo).",
                     side=["El dilema de 9.3.1: el socio no tiene costes fijos regionales y las tiendas propias dan el doble de margen. La "
                           "compra del este de China con 1.300 tiendas lo siguió."]),
                dict(case=True, t="¿Qué podría frenarlo? Una guerra de precios del 12% borra el beneficio", fig=B.ex_entry_risk("es"),
                     cap="Beneficio anual de una tienda madura ante tres golpes del 10%, y el tamaño de cada golpe que lo lleva a cero "
                         "(cifras ilustrativas, las del punto muerto).",
                     side=["La prueba de estrés de los riesgos: bajar el precio quita margen a cada bebida y es lo que más duele; rivales "
                           "con app como Luckin atacaron así desde 2017."]),
            ],
            trap="No respondas «sí, el mercado es grande». China era enorme en 1999, pero el caso dependía de la cuota que Starbucks podía ganar "
                 "tienda a tienda y del modo que le permitía soportar los costes fijos: un mercado grande con una cuota de equilibrio alta es "
                 "una mala entrada.",
            more=qtable([
                ("¿Es atractivo el mercado Y?", "Tamaño y crecimiento con cifras, factores PESTEL como oportunidades o amenazas, las cinco fuerzas con un veredicto"),
                ("¿Debe entrar la empresa?", "Cuota de equilibrio frente a una cuota creíble en el año 3, plazo de recuperación y brechas de capacidades (VRIO, CAGE)"),
                ("¿Qué modo de entrada?", "Cada modo según control, recursos comprometidos, velocidad y riesgo; el que respaldan las cifras y las capacidades"),
                ("¿Fue acertado el modo de entrada? (Termoibérica)", "Por país: qué aportó el modo (velocidad, control, activos locales) y qué salió mal; una alternativa con su motivo"),
            ]),
            sm=["Mercado → competencia → encaje (VRIO, CAGE) → economía (cuota de equilibrio) → modo (9.3.1) → riesgos; la decisión compara la "
                "cuota que puedes ganar con la que necesitas.",
                "Starbucks en China: distancias resueltas con adaptaciones y socios; socios mientras la región era pequeña, tiendas propias "
                "cuando el volumen las pagaba."],
            rule="Entra solo donde la cuota que puedes ganar supera la que necesitas.",
        )],
    ),
    dict(
        title="Fusiones y adquisiciones: comprar una empresa",
        lead="¿Debe la empresa comprar, y cuánto puede pagar? La respuesta es un puente de valor y un plan de integración.",
        mini=mini_ma(),
        gl="Precio máximo = valor independiente + VA de las sinergias − costes de integración; la integración decide si llegan las "
                   "sinergias.",
        steps=[dict(
            id="u12-ma",
            title="Plantilla: ¿debe X comprar Y, y a qué precio?",
            kp="Un caso de fusiones y adquisiciones (M&amp;A) pregunta si comprar una empresa y a qué precio. La plantilla separa las dos "
               "preguntas: primero, si comprar es la forma correcta de llegar al objetivo; después, cuánto vale la empresa objetivo para este "
               "comprador, su valor por sí sola más las sinergias que el comprador puede añadir, menos lo que cuesta combinarlas. La cifra que "
               "decide es el <b>precio máximo (de abandono)</b>: por encima, el comprador regala a los accionistas de la empresa objetivo todas "
               "las sinergias, y más.",
            fig=B.fig_ma("es"),
            ft="La plantilla de M&amp;A: cinco ramas, cada una con herramienta y cifra",
            side=["La primera rama pregunta si comprar; las tres siguientes construyen el precio; la última, qué podría hacer fracasar la "
                  "operación después de firmarla.",
                  "Precio máximo = valor independiente + VA de las sinergias − costes de integración (7.5.1)."],
            cap="La plantilla de fusiones y adquisiciones dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla "
                "de decisión.",
            pts=[
                ("Comprar, crear o aliarse", "Una adquisición es una de las tres formas de conseguir una capacidad, y la más cara: crear, "
                 "aliarse o comprar (7.4.1). Comprar gana cuando la rapidez importa, cuando la capacidad es difícil de crear y cuando existe una "
                 "empresa adecuada; aliarse gana cuando la necesidad es parcial o incierta; crear gana cuando el control y el aprendizaje pesan "
                 "más que el tiempo. La rama parte del objetivo en términos de Ansoff (7.1.1), más del mismo mercado, un mercado nuevo o un "
                 "producto nuevo, y pregunta cuánto costaría y cuánto tardaría crearlo, porque esa es la referencia que el precio debe batir."),
                ("El valor independiente", "El valor independiente es lo que vale la empresa objetivo tal como está, gestionada "
                 "por sus dueños actuales: su mercado (cinco fuerzas, 3.3.1), la posición de sus negocios (BCG y GE, 4.5.1 y 4.6.1) y sus flujos "
                 "de caja (VAN, 5.4.1). En un caso suele estimarse con un múltiplo, EBITDA × el múltiplo del sector, o con la cotización antes de "
                 "cualquier oferta. Es el suelo de la negociación: los accionistas no venderán por menos, así que todo lo que se pague por encima, "
                 "la prima, tiene que salir de las sinergias."),
                ("Las sinergias", "Las sinergias son el valor adicional que crea combinar las dos empresas. Las de costes salen de los "
                 "solapamientos en la cadena de valor (4.2.1), una sola sede, compras conjuntas, distribución compartida; son bastante seguras y "
                 "rápidas. Las de ingresos salen de vender más juntas, con ventas cruzadas, canales nuevos o paquetes; suelen ser mayores pero más "
                 "lentas e inciertas, así que merecen una probabilidad menor. Cada sinergia vale su valor actual, importe anual tras impuestos / "
                 "tasa de descuento (7.5.1), y una buena respuesta muestra por separado las de costes y las de ingresos."),
                ("El precio máximo", "El precio máximo suma el puente de valor: valor independiente + VA de las sinergias − "
                 "costes de integración, los costes únicos de unir sistemas, personas y marcas. Cualquier precio por debajo reparte las sinergias "
                 "entre los dos grupos de accionistas; un precio por encima destruye valor para el comprador por buena que sea la estrategia. La "
                 "prima tiene, por tanto, un techo, y una puja es el momento en que suele cruzarse: la maldición del ganador es pagar más de lo "
                 "que valen las sinergias porque un rival ha pujado."),
                ("Riesgos tras la firma, y la decisión", "La mayoría de las operaciones fracasan después de firmarse, no al firmarlas. Los "
                 "reguladores pueden bloquearlas o exigir ventas de activos; la financiación puede tensar el balance del comprador; la integración "
                 "es donde se ganan o se pierden las sinergias, porque dos culturas, estructuras y sistemas tienen que convertirse en uno (7S, "
                 "10.2.1) y el cambio hay que gestionarlo (Lewin, 10.4.1); rivales y clientes también reaccionan (3.3.1). La decisión sigue la "
                 "regla: comprar solo por debajo del precio máximo, con un plan de quién integra qué, y tratar las sinergias de ingresos como la "
                 "parte incierta del valor."),
            ],
            how=["Para usar la plantilla en un caso, responde por qué comprar antes de cuánto pagar, construye el puente de valor con los anexos "
                 "(valor independiente, sinergias tras impuestos a una tasa de descuento, costes de integración) y compara el precio con el "
                 "precio máximo; después nombra los dos o tres riesgos que borrarían las sinergias."],
            case=dict(name="Disney y 21st Century Fox", ctx=[
                "En diciembre de 2017 Disney acordó comprar la mayor parte de 21st Century Fox, el grupo de cine y televisión de Rupert Murdoch, "
                "por 52.400 M$ en acciones de Disney. Los activos eran el estudio 20th Century Fox (Avatar, X-Men y, en televisión, Los Simpson), "
                "los canales FX y National Geographic, Star India, el 30% del servicio de streaming Hulu y el 39% de la cadena británica Sky. "
                "Disney preparaba su propio servicio de streaming, Disney+, y había decidido dejar de licenciar sus películas a Netflix. En junio "
                "de 2018 Comcast ofreció 65.000 M$ en efectivo y Disney respondió con 71.300 M$ en efectivo y acciones; Comcast se retiró en "
                "julio y la operación se cerró en marzo de 2019. Para obtener la aprobación, Disney tuvo que vender las 22 cadenas deportivas "
                "regionales de Fox, y anunció unos 2.000 M$ anuales de ahorro de costes. La tasa de descuento y el coste de integración de la "
                "diapositiva del precio son ilustrativos."]),
            figs=[
                dict(case=True, t="¿Por qué comprar? Ni crear ni licenciar llenaba Disney+ en 2019", fig=B.ex_ma_modes("es"),
                     cap="Crear, aliarse o comprar comparados para el objetivo de Disney: un gran catálogo para su propio servicio de streaming.",
                     side=["La prueba de 7.4.1: la rapidez y el control pesaban más que el coste y existía una empresa objetivo; licenciar se "
                           "cerraba, porque cada estudio guardaba sus títulos."]),
                dict(case=True, t="¿Qué sinergias? 2.000 M$ anuales de ahorro valen unos 20.000 M$ hoy", fig=B.ex_ma_syn("es"),
                     cap="Los ahorros de costes anunciados por Disney llevados a valor actual (impuestos y tasa de descuento como en la "
                         "diapositiva del precio), y las sinergias de ingresos apartadas según su seguridad.",
                     side=["Las sinergias de costes salen de solapamientos y son bastante seguras; las de ingresos, mayores pero lentas, se "
                           "tratan como potencial y no se pagan."]),
                dict(case=True, t="¿Cuánto podemos pagar? Unos 70.000 M$: Disney pagó 1.100 M$ más", fig=B.ex_ma_price("es"),
                     cap="Un puente de valor para Fox: el primer precio pactado, más las sinergias de costes a valor actual, menos la integración "
                         "(tasa de descuento y coste de integración ilustrativos).",
                     side=["Las sinergias de costes solas llevan el precio máximo a unos 70.000 M$; los últimos 1.100 M$ de los 71.300 M$ tenían "
                           "que salir de las de ingresos, las menos seguras."]),
                dict(case=True, t="¿Qué podría romperla? Ventas forzosas e integración; el streaming compensó", fig=B.ex_ma_after("es"),
                     cap="La rama de riesgos de la plantilla revisada tras el cierre, de 2019 a 2021.",
                     side=["Aparecieron todos los riesgos de la plantilla: ventas forzosas, pérdidas de integración y un estudio cerrado; la "
                           "sinergia de ingresos, Disney+, llegó deprisa."]),
            ],
            trap="No confundas una buena estrategia con una buena operación. Los motivos de Disney para comprar Fox eran sólidos, pero el precio "
                 "es otra pregunta: por encima del precio máximo incluso la adquisición correcta destruye valor, y una puja es cuando los "
                 "compradores lo cruzan.",
            more=qtable([
                ("¿Debe la empresa comprar Y?", "Motivo frente a crear o aliarse; valor independiente; sinergias netas frente a la prima; veredicto con un precio máximo"),
                ("¿Qué sinergias hay?", "De costes, de ingresos y otras, cada una con una cifra en € o al menos un orden de magnitud, y su probabilidad"),
                ("¿Cuáles son los riesgos?", "Pagar de más, financiación, integración (cultura, personas, sistemas), reacción de clientes y rivales, autoridades de competencia"),
                ("¿Cómo la integrarías?", "Quién lidera, qué se fusiona y qué se mantiene separado, 7S de la empresa combinada, plan de Lewin con fechas"),
            ]),
            sm=["Por qué comprar (7.4.1) → valor independiente → sinergias a VA → precio máximo = independiente + VA de las sinergias − "
                "integración → riesgos tras el cierre.",
                "Disney y Fox: la única vía a un catálogo a tiempo, comprado cerca del precio máximo tras la oferta de Comcast; su valor depende "
                "de Disney+."],
            rule="Paga menos que el valor independiente más las sinergias netas, y planifica la integración.",
        )],
    ),
    dict(
        title="Mejorar la rentabilidad",
        lead="Los beneficios caen: encuentra el nodo del árbol de rentabilidad que se movió antes de proponer ninguna palanca.",
        mini=mini_profit(),
        gl="¿Nosotros o el sector? Después ingresos (clientes × frecuencia × gasto) y costes (fijos, variables) hasta que aparece el factor.",
        steps=[dict(
            id="u12-profitability",
            title="Plantilla: los beneficios caen, ¿por qué y cómo arreglarlo?",
            kp="Un caso de rentabilidad parte de un síntoma, el beneficio cae, y pide la causa y el remedio. La plantilla es un diagnóstico "
               "antes de una receta: primero descarta que sea todo el sector, después descompone el beneficio en sus inductores para encontrar "
               "el nodo que se movió y solo entonces elige palancas, que deben encajar con cómo compite la empresa. La herramienta central es el "
               "<b>árbol de rentabilidad</b>: beneficio = ingresos − costes, ingresos = clientes × frecuencia × gasto, costes = coste variable "
               "unitario × unidades + costes fijos.",
            fig=B.fig_profit("es"),
            ft="La plantilla de rentabilidad: primero diagnosticar, luego palancas",
            side=["Las tres primeras ramas diagnostican adónde fue el beneficio; las dos últimas recetan: palancas que encajen con la "
                  "estrategia, y escala si falta.",
                  "Solo vale la pena proponer una palanca que actúe sobre el nodo que se movió, con su efecto en €."],
            cap="La plantilla de rentabilidad dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla de decisión.",
            pts=[
                ("Nosotros o todo el sector", "La primera pregunta separa dos casos muy distintos. Si los márgenes de los rivales también "
                 "caen, la causa está en el sector, un entrante nuevo, un sustitutivo, compradores con más poder o un ciclo de vida que madura "
                 "(cinco fuerzas, 3.3.1; 6.6.1), y la respuesta es estratégica. Si los rivales ganan dinero y la empresa no, la causa está dentro, "
                 "y el benchmarking (4.4.1) con el rival más cercano señala dónde: precio, volumen, coste unitario o mezcla. Basta una comparación "
                 "de márgenes y cuotas para saber en qué caso estás."),
                ("El inductor de ingresos que cayó", "El árbol de rentabilidad (5.1.1) divide los ingresos en clientes × frecuencia × gasto (o "
                 "unidades × precio), y el cambio de cada inductor se multiplica hasta su efecto en euros. Se trata de encontrar el nodo que se "
                 "movió, porque cada nodo tiene causas distintas: menos clientes es un problema de atracción o de rivales; un precio menor, de "
                 "posicionamiento o de poder de los compradores. Un puente del beneficio del año pasado al de este año, inductor a inductor, hace "
                 "visible el diagnóstico."),
                ("Inductores de coste y apalancamiento", "Los costes se dividen en variables por unidad y fijos en total, y cada uno se sigue hasta sus "
                 "inductores en la cadena de valor (4.2.1; inductores de coste, 6.2.1): precios de los insumos, escala, uso de la capacidad, "
                 "salarios. La división explica además por qué pequeños cambios de volumen o de precio producen grandes oscilaciones del "
                 "beneficio: el grado de apalancamiento operativo, GAO = contribución / beneficio (5.3.1), multiplica cualquier cambio de las "
                 "ventas en un cambio mayor del beneficio cuando los costes fijos son altos, en los dos sentidos."),
                ("Palancas que encajan con la estrategia", "Las palancas se eligen después para el nodo que se movió, y deben encajar con la "
                 "estrategia genérica (6.1.1). Un líder en costes protege su ventaja de coste y puede quitar molestias que cuestan poco; un "
                 "diferenciador protege aquello por lo que pagan los compradores y solo recorta donde no se nota. Una bajada de precio necesita la "
                 "prueba del volumen, volumen necesario = margen / (margen − bajada) − 1, y el reloj de Bowman (6.4.1) avisa de que bajar precio "
                 "sin ventaja de coste lleva hacia las rutas que fracasan."),
                ("Comprar escala, y la decisión", "Cuando la causa es estructural, falta de escala en un sector que se concentra, una fusión puede "
                 "bajar costes más deprisa que cualquier palanca interna, y se aplica la plantilla de fusiones y adquisiciones (12.2.1), con las "
                 "sinergias de costes comparadas con la brecha de beneficio. La decisión sigue la regla: actúa sobre el nodo que se movió con dos "
                 "o tres palancas que encajen con la estrategia, cada una con su efecto en euros y un KPI, y nunca recortes costes para curar un "
                 "problema de ingresos."),
            ],
            how=["Para usar la plantilla en un caso, compara primero el margen de la empresa con el de un rival, reconstruye después el árbol de "
                 "rentabilidad de dos años con los anexos y encuentra el nodo que se movió; propón dos o tres palancas sobre ese nodo, cada una "
                 "con su efecto en €, y comprueba que encajan con la estrategia."],
            case=dict(name="Ryanair, de 2013 a 2015", ctx=[
                "Ryanair es la mayor aerolínea de bajo coste de Europa y su líder en costes. En el otoño de 2013 lanzó dos avisos de beneficios: "
                "para llenar los aviones había bajado tarifas, y el beneficio neto del ejercicio a marzo de 2014 cayó un 8%, hasta 523 M€, su "
                "primera caída en cinco años, mientras easyJet, con asientos asignados y aeropuertos principales, presentaba beneficios récord. "
                "Clientes y prensa se quejaban de los cargos y las formas de Ryanair, y su consejero delegado reconoció que la aerolínea debía "
                "dejar de molestar a los clientes sin motivo. La respuesta fue un programa llamado Always Getting Better: asiento asignado, un "
                "segundo bulto de mano gratis, menos cargos, web y app nuevas, una tarifa Business Plus y más vuelos a aeropuertos principales. "
                "En el ejercicio a marzo de 2015 Ryanair transportó un 11% más de pasajeros, llenó el 88% de sus asientos y subió el beneficio "
                "un 66%, hasta 867 M€. La Comisión Europea había bloqueado sus ofertas por Aer Lingus en 2007 y 2013. El beneficio por pasajero "
                "se calcula con los totales publicados."]),
            figs=[
                dict(case=True, t="¿Nosotros o el sector? easyJet ganó un 22% más; Ryanair, un 8% menos", fig=B.ex_profit_peer("es"),
                     cap="Variación del beneficio de Ryanair y de su rival más cercano, easyJet, en sus ejercicios 2014 (publicado; Ryanair "
                         "después de impuestos, ejercicio a marzo; easyJet antes de impuestos, ejercicio a septiembre).",
                     side=["La primera rama de la plantilla: un rival cercano en el mismo mercado prosperaba, así que la causa estaba dentro "
                           "de Ryanair y había que arreglar la empresa."]),
                dict(case=True, t="¿Qué inductor de ingresos cayó? El beneficio por pasajero, no los pasajeros", fig=B.ex_profit_pax("es"),
                     cap="El beneficio de Ryanair dividido en pasajeros × beneficio por pasajero, ejercicios a marzo de 2013 a 2015 (con los "
                         "totales publicados).",
                     side=["El árbol con dos nodos: pasajeros +3%, beneficio por pasajero −11%; el remedio debía actuar sobre la tarifa y los "
                           "motivos para elegir Ryanair."]),
                dict(case=True, t="¿Qué inductor de costes subió? Los fijos amplificaron la caída y la subida", fig=B.ex_profit_dol("es"),
                     cap="Variación de los pasajeros y del beneficio neto, ejercicios a marzo de 2014 y 2015.",
                     side=["El apalancamiento operativo (5.3.1): con casi todos los costes pagados por vuelo, el beneficio se mueve unas seis "
                           "veces más que el volumen, en los dos sentidos."]),
                dict(case=True, t="¿Qué palancas encajan? Arreglos baratos que mantuvieron el coste más bajo", fig=B.ex_profit_levers("es"),
                     cap="Las palancas de Always Getting Better, el nodo del árbol que mueve cada una y lo que costó.",
                     side=["Palancas de un líder en costes (6.1.1): quitar molestias que cuestan poco, añadir ingresos por pasajero y no tocar "
                           "la ventaja de coste."]),
            ],
            trap="No recortes costes para curar un problema de ingresos. Ryanair ya tenía los costes más bajos de Europa; su beneficio cayó porque "
                 "bajaron las tarifas y los motivos para elegirla, así que las palancas tenían que recuperar clientes sin renunciar a la ventaja "
                 "de coste.",
            more=qtable([
                ("¿Por qué han caído los beneficios?", "Comprobación sector frente a empresa; árbol de rentabilidad con cifras; un puente del beneficio del año pasado al de este año"),
                ("Propón medidas para mejorar la rentabilidad", "Dos o tres palancas sobre el nodo que se movió, cada una con su efecto en € y su encaje con la estrategia"),
                ("¿Es buena idea bajar el precio?", "Volumen necesario = contribución antigua / contribución nueva − 1; elasticidad; reacción de los rivales (cinco fuerzas)"),
                ("¿Está la empresa demasiado expuesta a una caída de las ventas?", "GAO = contribución / beneficio; volumen de equilibrio y margen de seguridad"),
            ]),
            sm=["Nosotros o el sector (benchmarking) → árbol de rentabilidad: nodo de ingresos o de costes → palancas que encajan → escala "
                "(12.2.1); el GAO explica por qué el beneficio oscila más que las ventas.",
                "Ryanair 2014: pasajeros +3%, beneficio por pasajero −11%, beneficio −8%; molestias fuera, coste intacto: beneficio +66% en 2015."],
            rule="Encuentra el nodo que se movió antes de proponer una palanca.",
        )],
    ),
    dict(
        title="Estrategia de crecimiento",
        lead="¿Cómo llega la empresa al objetivo? Mide la brecha y llénala con opciones dimensionadas, ponderadas y viables.",
        mini=mini_growth(),
        gl="Brecha = objetivo − inercia; se llena con opciones de Ansoff, cada una con €, probabilidad y método (orgánico, alianza, M&A).",
        steps=[dict(
            id="u12-growth",
            title="Plantilla: ¿cómo crecemos de A € a B €?",
            kp="Un caso de crecimiento da un objetivo, llegar de A € a B € en una fecha, y pregunta cómo. La plantilla convierte el objetivo en "
               "una <b>brecha de crecimiento</b>: la parte del objetivo que el negocio actual no alcanzará por su propia inercia. El resto de la "
               "plantilla llena esa brecha con opciones, cada una dimensionada en euros y ponderada por su probabilidad, financiadas donde la "
               "posición de la empresa es más fuerte y seguidas de una forma que la empresa pueda sostener.",
            fig=B.fig_growth("es"),
            ft="La plantilla de crecimiento: medir la brecha y llenarla con opciones",
            side=["La primera rama mide la brecha; las tres siguientes eligen dónde, con qué negocios y cómo crecer; la última comprueba si la "
                  "empresa puede hacerlo.",
                  "Las opciones se suman, primero las más seguras, hasta que su valor ponderado cubre la brecha."],
            cap="La plantilla de crecimiento dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla de decisión.",
            pts=[
                ("La brecha de crecimiento", "El objetivo tiene que ser primero un objetivo SMART (2.2.1): una cifra y una fecha. "
                 "Después se calcula adónde va el negocio sin hacer nada nuevo, su inercia, base × (1 + g)ⁿ, con g el crecimiento de sus "
                 "mercados. La brecha de crecimiento es el objetivo menos la inercia, y es el tamaño del problema que la estrategia debe "
                 "resolver: un objetivo que parece ambicioso puede esconder una brecha pequeña si el mercado crece deprisa, y uno modesto, una "
                 "brecha grande si el mercado está parado."),
                ("Dónde crecer: Ansoff", "La matriz de Ansoff (7.1.1) enumera dónde buscar: penetración en el mercado, más de lo mismo a los "
                 "mismos clientes; desarrollo de mercados, los mismos productos a clientes o países nuevos; desarrollo de productos, productos "
                 "nuevos para los clientes actuales; y diversificación, las dos cosas nuevas. El riesgo sube de la penetración a la "
                 "diversificación, así que cada opción se dimensiona, € si sale bien, con el tamaño de mercado (3.6.1), y se pondera con una "
                 "probabilidad que baja cuanto más se aleja de lo que la empresa conoce."),
                ("Financiar los negocios mejor situados", "En una empresa con varios negocios el dinero debe ir a las unidades mejor situadas en los "
                 "mercados más atractivos. La matriz BCG (4.5.1) cruza el crecimiento del mercado con la cuota relativa; la matriz McKinsey/GE "
                 "(4.6.1) cruza el atractivo del mercado con la fuerza competitiva, con más factores. Las dos dan un veredicto por unidad, "
                 "invertir, mantener, cosechar o desinvertir, y el plan de crecimiento saca caja de las unidades que se cosechan y la pone en las "
                 "que deben crecer."),
                ("Cómo crecer: crear, aliarse o comprar", "Cada opción puede seguirse de forma orgánica, con una alianza o con una adquisición (crear, aliarse o "
                 "comprar, 7.4.1). Crear conserva el control y cuesta menos, pero es lento; comprar es rápido, pero caro y arriesgado; una alianza "
                 "reparte las dos cosas. En el exterior la misma elección aparece como los modos de entrada de 9.3.1. La regla práctica: comprar "
                 "lo que se necesita deprisa, aliarse para lo que no se puede hacer solo, crear lo que hay que controlar."),
                ("Viabilidad y decisión", "La última rama comprueba la viabilidad: las capacidades que necesita cada opción (VRIO, 4.3.1), lo "
                 "que el centro corporativo puede aportarle (parenting, 7.3.1) y la financiación, con el VAN de cada opción (5.4.1). La decisión "
                 "sigue la regla: suma opciones ponderadas por probabilidad, primero las más seguras, hasta cubrir la brecha; entra en "
                 "diversificación solo donde una capacidad la una al negocio principal; y ten un plan B para la opción mayor, porque es la que más "
                 "riesgo lleva."),
            ],
            how=["Para usar la plantilla en un caso, calcula primero la inercia y la brecha, coloca las opciones del caso en las casillas de "
                 "Ansoff con una cifra en € y una probabilidad cada una, súmalas hasta cubrir la brecha y di cómo se seguirá cada una: un "
                 "objetivo sin las cuentas de la brecha es solo un deseo."],
            case=dict(name="Los servicios de Apple, de 2016 a 2020", ctx=[
                "En enero de 2017, con las ventas del iPhone estancadas, Apple fijó una meta pública: duplicar sus ingresos por servicios, 24.300 "
                "M$ en el ejercicio 2016, para 2020, cerca de un 19% anual. Los servicios eran la App Store, el almacenamiento iCloud, AppleCare, "
                "Apple Pay y Apple Music, lanzado en 2015 después de comprar Beats en 2014 por unos 3.000 M$. Para llegar a la meta, Apple vendió "
                "más servicios a sus propios usuarios, lanzó otros nuevos en 2019, Apple Arcade, Apple TV+, News+ y la Apple Card, emitida con "
                "Goldman Sachs, los agrupó como Apple One en 2020 y ofreció Apple Music y su app de TV en aparatos de otras marcas. En 2020 había "
                "unos 1.500 millones de aparatos de Apple en uso, y los servicios daban un margen bruto de unos dos tercios, cerca del doble que "
                "su hardware. Los ingresos por servicios llegaron a 53.800 M$ en el ejercicio 2020. La tasa de inercia y el tamaño y la "
                "probabilidad de cada opción son ilustrativos."]),
            figs=[
                dict(case=True, t="¿Cuánto mide la brecha? Unos 13.000 M$ por encima de la inercia en 2020", fig=B.ex_growth_gap("es"),
                     cap="Ingresos por servicios de Apple del ejercicio 2016 a la meta de 2020: la inercia, las opciones ponderadas "
                         "(ilustrativo) y el resultado publicado.",
                     side=["La inercia cubre menos de la mitad del aumento; las opciones tenían que llenar 13.000 M$, y los 53.800 M$ "
                           "publicados muestran que lo hicieron, con margen."]),
                dict(case=True, t="¿Dónde podemos crecer? Tres casillas de Ansoff, primero la penetración", fig=B.ex_growth_ansoff("es"),
                     cap="Las opciones de servicios de Apple en la matriz de Ansoff, cada una dimensionada y ponderada por su probabilidad "
                         "(ilustrativo).",
                     side=["La casilla más segura, la penetración, es la que más pesa; la diversificación no hacía falta para cerrar la brecha, "
                           "así que queda vacía (7.1.1)."]),
                dict(case=True, t="¿Qué negocios reciben el dinero? Servicios: 20% de ventas, 34% del margen", fig=B.ex_growth_fund("es"),
                     cap="Ventas netas y margen bruto de Apple por segmento en el ejercicio 2020, y el crecimiento anual del iPhone y de "
                         "los servicios desde el ejercicio 2016 (publicado).",
                     side=["La lógica de cartera de la BCG: financiar el negocio que crece deprisa con margen alto; el iPhone, plano pero el "
                           "mayor, es la vaca lechera y la base de los servicios."]),
                dict(case=True, t="¿Cómo crecemos? Comprar rápido, aliarse por licencias, crear para controlar", fig=B.ex_growth_modes("es"),
                     cap="Los servicios nuevos de Apple y el método por el que llegó cada uno.",
                     side=["Cada método cubrió una carencia distinta: Beats dio a Apple Music un arranque rápido, Goldman Sachs una licencia "
                           "bancaria, sus equipos las plataformas que debe controlar."]),
            ],
            trap="No enumeres las cuatro casillas de Ansoff sin cifras. El caso pregunta si las opciones cierran la brecha: dimensiona cada una, "
                 "pondérala por su probabilidad y súmalas; la meta de Apple era creíble porque vender más a su propia base era a la vez la "
                 "opción mayor y la más segura.",
            more=qtable([
                ("¿Qué opciones de crecimiento tiene la empresa?", "Ansoff con un ejemplo del caso por celda, cada uno dimensionado en € y ordenado por riesgo"),
                ("¿Orgánico, alianza o adquisición?", "Control, velocidad, coste y riesgo de cada método para la opción elegida; las capacidades que le faltan a la empresa"),
                ("¿Qué negocios deben financiarse?", "Posición BCG o GE de cada unidad, con cifras; invertir, mantener, cosechar o desinvertir"),
                ("¿Es realista el objetivo de crecimiento?", "Brecha frente a inercia; opciones ponderadas por riesgo; qué tiene que cumplirse en cada una"),
            ]),
            sm=["Brecha = objetivo − inercia → opciones de Ansoff, cada una € × probabilidad → financiar las unidades mejor situadas (BCG, GE) → "
                "crear, aliarse o comprar → viabilidad.",
                "Servicios de Apple: duplicar 24.300 M$ para 2020; primero la base instalada, después servicios nuevos; 53.800 M$ en el "
                "ejercicio 2020."],
            rule="Mide la brecha y llénala con opciones dimensionadas, ponderadas y viables.",
        )],
    ),
    dict(
        title="Comparar modelos de negocio",
        lead="Dos formas de ganar dinero comparadas por cliente: lo que vale cada cliente frente a lo que cuesta ganarlo.",
        mini=mini_bm(),
        gl="Por cliente: ingresos, contribución, CAC, abandono → LTV/CAC, plazo de recuperación y clientes de equilibrio de cada modelo.",
        steps=[dict(
            id="u12-business-models",
            title="Plantilla: ¿modelo A o modelo B?",
            kp="Un caso de modelos de negocio compara dos formas de ganar dinero con los mismos clientes: vender una vez o por suscripción, "
               "poseer o licenciar, un producto o una plataforma. La plantilla los compara <b>por cliente</b>, porque es ahí donde se "
               "diferencian: lo que paga y cuesta cada cliente, cuánto tiempo se queda y, por tanto, lo que vale a lo largo de su vida, el "
               "<b>valor de vida del cliente</b> (LTV), frente a lo que cuesta captarlo (CAC). Después pregunta qué tamaño debe alcanzar el "
               "negocio, qué riesgo tiene el cambio y qué modelo encaja con cómo compite la empresa.",
            fig=B.fig_bm("es"),
            ft="La plantilla de modelos de negocio: compararlos cliente a cliente",
            side=["Las tres primeras ramas construyen la economía por cliente de cada modelo; las dos últimas comprueban la escala, la "
                  "transición y el encaje con la estrategia.",
                  "LTV = contribución anual por cliente / abandono; un LTV/CAC de 3 o más es sano (5.5.1)."],
            cap="La plantilla de modelos de negocio dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla de decisión.",
            pts=[
                ("Cómo gana dinero cada modelo", "Describe cada modelo con el lienzo de modelo de negocio (2.6.1), o sitúalo en la matriz de "
                 "modelos de negocio digitales (DBM, 8.1.1): quién paga, por qué, con qué frecuencia y por qué canal. El resultado es el ingreso "
                 "por cliente y año de cada modelo. Dos modelos con los mismos clientes pueden diferir por completo aquí: una venta única gana "
                 "mucho una vez y poco después; una suscripción, menos cada periodo, mientras el cliente siga."),
                ("Qué cuesta cada modelo", "El lado del coste tiene tres partes: el coste de captar un cliente (CAC), el de atenderlo cada año "
                 "y el coste fijo de la plataforma. La economía unitaria (5.5.1) los convierte en una contribución por cliente y año. La división "
                 "entre costes fijos y variables fija también el apalancamiento operativo de cada modelo (GAO, 5.3.1): una plataforma con costes "
                 "fijos altos y casi ningún coste por cliente adicional es muy rentable cuando es grande y frágil mientras es pequeña."),
                ("Lo que vale un cliente", "El valor de vida une las dos cosas: LTV = contribución anual / abandono, ya que una tasa de "
                 "abandono del 10% anual significa que un cliente se queda diez años de media. Comparar el LTV con el CAC da el veredicto "
                 "por cliente: 3 o más es sano; por debajo de 1, cada cliente nuevo destruye valor. El abandono es la hipótesis clave, porque el "
                 "LTV es inversamente proporcional a él: duplicar el abandono reduce a la mitad el valor de cada cliente, así que la comparación "
                 "debe repetirse siempre con un abandono mayor."),
                ("La escala y los riesgos del cambio", "Los costes fijos fijan después la escala: clientes de equilibrio = costes fijos / contribución "
                 "por cliente (5.2.1). Cambiar de modelo tiene un coste de transición: los ingresos que llegaban de golpe llegan ahora a lo largo "
                 "de años, así que la empresa ve un bache de ingresos y de caja antes de que la base se reconstruya. Las plataformas (8.2.1) "
                 "añaden sus propios riesgos, alcanzar la masa crítica y depender de las reglas de otra plataforma, y los rivales pueden "
                 "aprovechar el cambio para llevarse clientes."),
                ("Encaje con la estrategia, y la decisión", "El modelo debe encajar con la estrategia (6.1.1) y con los recursos (VRIO, 4.3.1): "
                 "una suscripción encaja con un producto que se usa a menudo, con costes de cambio altos, de una empresa capaz de seguir "
                 "mejorándolo; una venta única, con un producto que se compra rara vez. La decisión sigue la regla: elige el modelo con mejor "
                 "LTV/CAC que la empresa pueda financiar durante la transición, después de estresar el abandono, su hipótesis clave, y nombra las "
                 "capacidades que hay que crear."),
            ],
            how=["Para usar la plantilla en un caso, construye una tabla por cliente de cada modelo (ingresos, contribución, abandono, LTV, CAC), "
                 "repítela con un abandono peor y comprueba después la escala, la caja necesaria durante el cambio y el encaje con la estrategia "
                 "antes de recomendar uno."],
            case=dict(name="Adobe: de Creative Suite a Creative Cloud", ctx=[
                "Hasta 2012 Adobe vendía su software de diseño, Photoshop, Illustrator o InDesign entre otros, como licencias de Creative Suite: "
                "el cliente pagaba una vez, hasta unos 2.600 $ por la colección completa, y luego decidía si comprar cada actualización de pago; "
                "muchos se saltaban varias, y las copias piratas eran habituales. En 2012 Adobe lanzó Creative Cloud, las mismas herramientas "
                "por una cuota mensual, unos 50 $ por todas, con almacenamiento en la nube y actualizaciones continuas, y en mayo de 2013 dejó de "
                "vender versiones nuevas de Creative Suite. Los usuarios protestaron con una petición en línea que reunió decenas de miles de "
                "firmas, y los ingresos cayeron un 8% en el ejercicio 2013, hasta 4.060 M$, porque lo que antes llegaba de golpe empezó a llegar "
                "mes a mes. Desde 2015 los ingresos crecieron deprisa y llegaron a 7.300 M$ en el ejercicio 2017. El patrón de actualizaciones, "
                "el margen y las tasas de abandono de las diapositivas de valor de vida son ilustrativos."]),
            figs=[
                dict(case=True, t="¿Cuánto vale un cliente? Más con suscripción, mientras el abandono sea bajo", fig=B.ex_bm_ltv("es"),
                     cap="Valor de vida de un cliente con cada modelo y dos tasas de abandono (ilustrativo).",
                     side=["LTV = contribución / abandono: al 10% el suscriptor vale 1,6 veces el comprador de licencia, al 20% algo menos; la "
                           "elección depende del abandono (5.5.1)."]),
                dict(case=True, t="¿Qué tamaño, con qué riesgo? El cambio cuesta un bache antes de crecer", fig=B.ex_bm_dip("es"),
                     cap="A la izquierda, ingresos acumulados de un cliente con cada modelo (ilustrativo). A la derecha, ingresos publicados "
                         "de Adobe, ejercicios 2011 a 2017.",
                     side=["El riesgo de transición en cifras: los ingresos cayeron un 8% en el ejercicio 2013 mientras la base cambiaba, y "
                           "subieron un 80% en cuatro años al acumularse suscriptores."]),
                dict(case=True, t="¿Cuál encaja con cómo competimos? Uso diario y cambio costoso: suscripción", fig=B.ex_bm_fit("es"),
                     cap="Cuatro condiciones en las que la suscripción supera a la venta única, y dónde estaba el software de diseño de "
                         "Adobe en cada una (posiciones juzgadas a partir del caso).",
                     side=["Un producto de uso diario, costoso de abandonar y que mejora sin parar encaja con la suscripción; Adobe cumplía "
                           "las cuatro: el riesgo era el abandono y el bache."]),
            ],
            trap="No compares el precio de una licencia con un mes de suscripción. Compara lo que vale un cliente a lo largo de su vida con cada "
                 "modelo, y pruébalo con un abandono mayor: la suscripción solo es mejor mientras los clientes se quedan.",
            more=qtable([
                ("Compara los dos modelos de negocio", "Descripción de cada uno con el lienzo o la DBM; economía por cliente; LTV/CAC y plazo de recuperación lado a lado"),
                ("¿Qué modelo debe adoptar la empresa?", "El de mejor LTV/CAC que la empresa pueda financiar y ejecutar; la hipótesis clave y su prueba de estrés"),
                ("¿Qué riesgos tiene el nuevo modelo?", "Abandono, necesidades de caja, canibalización del modelo antiguo, reacción de los rivales, dependencia de plataformas"),
            ]),
            sm=["Por cliente: ingresos, coste, LTV = contribución / abandono, LTV/CAC → escala (clientes de equilibrio) y bache de transición → "
                "encaje con la estrategia.",
                "Adobe 2013: solo suscripción; ingresos −8% en el ejercicio 2013 y de 4.060 M$ a 7.300 M$ en 2017, porque los diseñadores se "
                "quedaron."],
            rule="Compara modelos por cliente: LTV frente a CAC, y después caja y riesgo.",
        )],
    ),
    dict(
        title="Cadena de suministro y operaciones (OEE)",
        lead="Problemas de coste o de servicio a lo largo de la cadena: sigue el flujo de los pedidos a la entrega y busca primero la "
                     "capacidad oculta.",
        mini=mini_ops(),
        gl="Pedidos → aprovisionamiento → producción → distribución; OEE = disponibilidad × rendimiento × calidad muestra la capacidad "
                   "oculta.",
        steps=[dict(
            id="u12-operations",
            title="Plantilla: ¿cómo reducimos costes o servimos mejor?",
            kp="Un caso de operaciones pregunta cómo reducir costes o servir mejor a los clientes, y la plantilla sigue el flujo del producto: "
               "demanda, aprovisionamiento, producción, distribución y servicio. En cada etapa busca el <b>cuello de botella</b>, el paso que "
               "limita todo el flujo, porque la capacidad extra en cualquier otro sitio se desperdicia. En producción la medida es el <b>OEE</b> "
               "(eficiencia global del equipo), disponibilidad × rendimiento × calidad, la parte del tiempo planificado que produce unidades "
               "buenas: un OEE bajo significa capacidad oculta que se puede recuperar antes de comprar más.",
            fig=B.fig_ops("es"),
            ft="Plantilla de operaciones: sigue el flujo y halla el cuello de botella",
            side=["Las filas siguen el producto del pedido al cliente; el caso suele decidirse en la etapa donde se para el flujo.",
                  "OEE = disponibilidad × rendimiento × calidad: subirlo libera capacidad sin invertir."],
            cap="La plantilla de operaciones dibujada sin empresa: una fila por etapa del flujo, con su herramienta y su cifra, y la regla de "
                "decisión.",
            pts=[
                ("La demanda que atender", "Las operaciones parten de la demanda: unidades por periodo, sus picos y los pedidos "
                 "pendientes, leídos del árbol de rentabilidad (5.1.1) o dimensionados como en 3.6.1. La diferencia entre la demanda y la "
                 "capacidad que la empresa puede entregar es el problema que resolver, y los picos importan tanto como la media, porque una planta "
                 "dimensionada para la media falla en cada pico. Una cartera de pedidos pendientes es la señal más clara de que la restricción "
                 "está en la oferta, no en el mercado."),
                ("Suministro: comprar mejor", "El aprovisionamiento es la primera etapa del flujo. El poder de los proveedores (3.3.1) dice cuánto "
                 "margen hay para negociar: pocos proveedores de un insumo crítico controlan el margen y los plazos. Fabricar o comprar (7.2.1) "
                 "pregunta si una etapa debe hacerse dentro, cuando es específica, incierta y frecuente, o comprarse fuera. La cifra que calcular "
                 "es el peso de cada insumo en el coste de ventas, porque unos pocos insumos suelen llevarse la mayor parte."),
                ("Producción: dónde se pierde capacidad", "La producción es donde suele estar la capacidad oculta. El OEE divide las pérdidas "
                 "en tres: disponibilidad (paradas, averías, cambios de formato), rendimiento (ciclos más lentos de lo diseñado) y calidad "
                 "(defectos y retoques). Multiplicadas, muestran cuánta capacidad nominal se convierte en unidades buenas; un OEE del 60% "
                 "significa que el 40% de la capacidad se paga y se pierde. Cada pérdida es un inductor de coste de la cadena de valor (4.2.1; "
                 "6.2.1) con su propio remedio, y en la etapa cuello de botella es donde más vale cada punto de OEE."),
                ("Distribución: llegar al cliente", "La distribución abarca almacén, transporte y última milla. Los costes de transacción "
                 "(7.2.1) deciden de nuevo qué hacer dentro: una actividad específica y frecuente, como entregar a los clientes propios, puede "
                 "merecer la pena tenerla; una estándar sale más barata externalizada. Sus cifras son el coste por entrega, los días de stock y el "
                 "porcentaje de producto dañado, y a menudo se convierte en el siguiente cuello de botella cuando la producción se arregla."),
                ("El servicio, y la decisión", "La última etapa es lo que ve el cliente: plazo de entrega, tasa de servicio, defectos y "
                 "reclamaciones, los indicadores de procesos del cuadro de mando integral (10.7.1). La decisión sigue la regla: alivia el cuello "
                 "de botella y sube el OEE antes de comprar capacidad; invierte solo cuando la capacidad oculta no cierra la brecha, de la forma "
                 "más rápida disponible, y comprueba el VAN de la inversión (5.4.1). Después vigila la etapa siguiente, porque el cuello de "
                 "botella se mueve."),
            ],
            how=["Para usar la plantilla en un caso, recorre el flujo de la demanda al servicio con una cifra por etapa, encuentra la etapa que "
                 "limita la producción, calcula su OEE y la capacidad que liberaría una mejora realista, y solo entonces compárala con capacidad "
                 "nueva."],
            case=dict(name="El Model 3 de Tesla, 2017–2018", ctx=[
                "Tesla presentó el Model 3, su primer coche para el gran público, en marzo de 2016 y recibió unas 325.000 reservas la primera "
                "semana. La producción empezó en julio de 2017 con la promesa de 5.000 coches por semana a finales de año, pero Tesla fabricó 260 "
                "en el tercer trimestre y 2.425 en el cuarto. La línea de módulos de batería de su Gigafactory de Nevada fue lenta al principio, y "
                "el montaje final de Fremont dependía de tanta automatización que los robots se paraban o iban lentos; Tesla paró las líneas en "
                "febrero y abril de 2018 para arreglarlas, y su consejero delegado admitió que el exceso de automatización había sido un error. "
                "Tesla quitó robots, devolvió personas a algunos puestos y en junio de 2018 añadió una tercera línea de montaje en una carpa junto "
                "a la fábrica. La última semana de junio fabricó unos 5.000 Model 3; la producción pasó de 9.766 coches en el primer trimestre de "
                "2018 a 53.239 en el tercero, cuando entregar los coches se convirtió en el siguiente cuello de botella. Los OEE de las "
                "diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="¿Cuánta demanda atendemos? 325.000 reservas: el límite era la oferta", fig=B.ex_ops_demand("es"),
                     cap="Reservas del Model 3 en la primera semana frente a coches fabricados por trimestre y por semana, 2017 a 2018 "
                         "(publicado).",
                     side=["Una cartera tan grande dice que el mercado espera a la fábrica: la restricción es la oferta, así que el caso pasa "
                           "a dónde pierde capacidad la producción."]),
                dict(case=True, t="¿Dónde pierde capacidad la producción? Un OEE del 42% ocultaba media línea", fig=B.ex_ops_oee("es"),
                     cap="Una cascada de OEE de la línea del Model 3 en la primavera de 2018 (tasas ilustrativas).",
                     side=["Paradas, ciclos lentos de los robots y retoques se llevan cada uno una parte; subir solo el rendimiento añadiría 600 "
                           "coches por semana sin línea nueva."]),
                dict(case=True, t="La decisión: arreglar primero las líneas y luego añadir capacidad rápida", fig=B.ex_ops_ramp("es"),
                     cap="Producción del Model 3 por trimestre según lo publicado, con los arreglos y la línea en carpa; OEE antes y después "
                         "ilustrativos.",
                     side=["La capacidad recuperada sostuvo la mayor parte de la subida; la línea en carpa añadió el resto, rápido y barato: la "
                           "regla de la plantilla, en ese orden."]),
            ],
            trap="No respondas a un problema de capacidad construyendo primero una planta. Las líneas de Tesla podían fabricar mucho más de lo que "
                 "fabricaban; el remedio más barato y rápido era quitar las pérdidas en el cuello de botella, y la línea nueva vino después.",
            more=qtable([
                ("¿Cómo se pueden reducir los costes operativos?", "Coste por etapa de la cadena; OEE antes que inversión; compras (poder de los proveedores, renegociación); cada palanca en €"),
                ("¿Fabricar o comprar (externalizar la logística)?", "Costes de transacción: especificidad de los activos, incertidumbre, frecuencia; coste por entrega propio frente a externalizado; control perdido"),
                ("¿Por qué es malo el servicio?", "Plazo de entrega y reclamaciones por etapa; dónde está el retraso; política de stock y repuestos; indicadores de procesos del CMI"),
            ]),
            sm=["Demanda → aprovisionamiento (poder de proveedores, fabricar o comprar) → producción (OEE = D × R × C) → distribución → "
                "servicio; alivia el cuello de botella antes de invertir.",
                "Model 3 de Tesla: 2.425 coches en el T4 de 2017; menos automatización y menos paradas, luego una línea en carpa: 5.000 por "
                "semana a finales de junio de 2018."],
            rule="Busca la capacidad oculta (OEE) antes de comprar capacidad nueva.",
        )],
    ),
    dict(
        title="Lanzar un producto o una startup",
        lead="¿Hay negocio, y cuál es la prueba más barata que demostraría que no?",
        mini=mini_launch(),
        gl="Problema → TAM/SAM/SOM → ventaja → economía unitaria → canal → un MVP con un umbral para perseverar o pivotar.",
        steps=[dict(
            id="u12-launch",
            title="Plantilla: ¿debemos lanzar X, y cómo?",
            kp="Un caso de lanzamiento pregunta si un producto nuevo o una startup debe seguir adelante, y cómo. Su incertidumbre no está en "
               "las cifras de un negocio que ya existe, sino en hipótesis que nadie ha probado todavía: que el problema existe, que los clientes "
               "pagarán, que se les puede llegar con un coste razonable. La plantilla comprueba el problema, el mercado y la ventaja, después la "
               "<b>economía unitaria</b> y el camino a los primeros clientes, y termina con la prueba más barata de la hipótesis más "
               "arriesgada, el <b>MVP (producto mínimo viable)</b>.",
            fig=B.fig_launch("es"),
            ft="La plantilla de lanzamiento: del problema a la prueba más barata",
            side=["Las tres primeras ramas ponen a prueba la idea; las dos siguientes, el negocio; la última convierte la hipótesis más "
                  "arriesgada en un experimento.",
                  "Planifica sobre el SOM, la cuota que puedes ganar, nunca sobre el TAM."],
            cap="La plantilla de lanzamiento dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla de decisión.",
            pts=[
                ("El problema y quién lo tiene", "Un lanzamiento parte de un problema, no de un producto. El Lean Canvas (2.6.1) pone arriba el "
                 "problema, el segmento que lo tiene y la forma en que se resuelve hoy, porque si nadie tiene el problema nada más importa. La "
                 "prueba es el porcentaje de clientes entrevistados que describen el problema sin que se lo sugieran y lo que pagarían por "
                 "resolverlo (DAP, disposición a pagar); la forma en que lo resuelven hoy es el verdadero competidor."),
                ("Tamaño del mercado: TAM, SAM, SOM", "El tamaño de mercado (3.6.1) va en tres pasos: el TAM, todos los que podrían usar el "
                 "producto; el SAM, la parte que el modelo de negocio puede atender; y el SOM, la cuota que la empresa puede ganar de forma "
                 "realista en sus primeros años. Solo el SOM paga las facturas, así que el plan se construye sobre él, en euros en el año 3, y en "
                 "un modelo en el que pagan pocos cuenta la parte que paga: un TAM enorme con una parte de pago diminuta puede ser un negocio "
                 "pequeño."),
                ("La ventaja frente a los sustitutivos", "La ventaja se mide frente a los sustitutivos que los clientes usan hoy, no frente a un ideal. La "
                 "matriz ERRC (6.5.1) muestra qué elimina, reduce, incrementa y crea la oferta nueva frente a ellos, y las estrategias genéricas "
                 "(6.1.1) dicen si compite en precio o en singularidad. La cifra es el precio frente a los sustitutivos, o el dinero y el tiempo "
                 "que ahorra el cliente."),
                ("La economía unitaria", "La economía unitaria (5.5.1) pregunta qué aporta y qué cuesta un cliente: el CAC, la "
                 "contribución anual y el LTV. El punto muerto (5.2.1) da el número de clientes que cubre los costes fijos, y la caja del banco, "
                 "los meses que quedan antes de que se acabe el dinero. En un modelo freemium el cálculo se hace por cliente de pago, porque los "
                 "usuarios gratuitos solo cuestan."),
                ("Llegar a los primeros clientes", "El bloque de canales del lienzo (2.6.1) elige el primer segmento, los pioneros que más "
                 "sufren el problema, y el canal que llega a ellos, con un CAC por canal; los socios pueden bajar el CAC prestando sus clientes. "
                 "Un producto cuyo CAC supera lo que sus clientes pagan a lo largo de su vida no puede crecer gastando más: necesita un canal más "
                 "barato."),
                ("Una prueba barata, y la decisión", "Lean Startup (2.5.1) convierte la hipótesis más arriesgada en un experimento: crear lo más "
                 "pequeño que la pruebe (el MVP), medir una métrica frente a un umbral fijado antes de la prueba y aprender: perseverar, iterar o "
                 "pivotar. La decisión sigue la regla: lanza a escala solo cuando el SOM supere los clientes de equilibrio y el MVP supere su "
                 "umbral; si no, itera sobre la hipótesis que falló."),
            ],
            how=["Para usar la plantilla en un caso, nombra primero la hipótesis más arriesgada, dimensiona después el SOM frente a los clientes "
                 "de equilibrio, calcula el CAC y el LTV por cliente de pago y propón un MVP con su métrica y sus umbrales."],
            case=dict(name="Dropbox, 2007–2010", ctx=[
                "Dropbox nació en 2007, cuando su fundador, entonces un estudiante que olvidaba una y otra vez su memoria USB, escribió un "
                "programa para mantener los archivos sincronizados entre ordenadores y entró con un socio en el programa de startups Y "
                "Combinator. Un servicio de sincronización que funcione en todos los sistemas es difícil de construir, así que antes de "
                "terminarlo publicaron un vídeo de tres minutos del prototipo dirigido a los pioneros: la lista de espera de la beta pasó de unas "
                "5.000 personas a 75.000 en una noche. Dropbox se lanzó en 2008 en freemium, 2 GB gratis y más espacio de pago. La publicidad en "
                "buscadores le costaba de 233 a 388 $ ganar un cliente de pago de un producto que costaba 99 $ al año, así que la cambió por un "
                "programa de recomendación que daba espacio gratis al usuario y al amigo, y que subió las altas un 60% de forma permanente. Los "
                "usuarios pasaron de unos 100.000 en 2008 a unos 4 millones a principios de 2010. Al salir a bolsa en 2018 tenía más de 500 "
                "millones de usuarios registrados, unos 11 millones de pago, y 1.100 M$ de ingresos en 2017. Los umbrales de la prueba son "
                "ilustrativos."]),
            figs=[
                dict(case=True, t="¿Es el mercado bastante grande? Planificar sobre los que pagan: un 2%", fig=B.ex_launch_som("es"),
                     cap="Usuarios, clientes de pago e ingresos de Dropbox al salir a bolsa en 2018.",
                     side=["El TAM parecía todo el que tuviera un ordenador; la parte que pagaba eran unos 11 millones de personas, así que el "
                           "punto muerto y el LTV se calculan por cliente de pago."]),
                dict(case=True, t="¿Por qué nos elegirían? Nada que llevar encima y sincronía sin esfuerzo", fig=B.ex_launch_edge("es"),
                     cap="Dropbox frente a las formas de mover archivos en 2008, una memoria USB y enviarse los archivos por correo, factor "
                         "a factor (puntuaciones ilustrativas).",
                     side=["La ventaja frente a los sustitutivos, leída con la ERRC: Dropbox competía por singularidad, quitaba el trabajo de "
                           "llevar y sincronizar, y probarlo era gratis."]),
                dict(case=True, t="¿Cómo captar primeros clientes? Los anuncios costaban más que el cliente", fig=B.ex_launch_cac("es"),
                     cap="Coste de ganar un cliente de pago con publicidad en buscadores y con recomendaciones, frente al precio anual.",
                     side=["Un CAC de 2,4 a 3,9 años de ingresos hunde un producto freemium; una recomendación que cuesta un poco de "
                           "almacenamiento convierte a los usuarios en el canal."]),
                dict(case=True, t="¿Cómo lo probamos barato? Un vídeo probó la demanda antes que el producto", fig=B.ex_launch_mvp("es"),
                     cap="La primera vuelta crear, medir, aprender de Dropbox (umbrales ilustrativos).",
                     side=["El MVP probó la hipótesis más arriesgada, la demanda, por el coste de un vídeo; el resultado fijó la vuelta "
                           "siguiente: construir el producto (2.5.1)."]),
            ],
            trap="No planifiques sobre el TAM. Cualquiera con un ordenador podía usar Dropbox, pero solo un 2% pagó: el punto muerto, el LTV y el "
                 "CAC que un canal puede permitirse deben calcularse por cliente de pago.",
            more=qtable([
                ("¿Es viable el negocio?", "Pruebas del problema y de la disposición a pagar (DAP); SOM frente a clientes de equilibrio; LTV/CAC; meses de caja"),
                ("¿Cómo lo validarías?", "La hipótesis más arriesgada, el MVP que la pone a prueba, la métrica y los umbrales para perseverar, iterar o pivotar"),
                ("¿Cómo debe llegar a los clientes?", "Primer segmento, canal y CAC por canal; socios (socios clave del lienzo)"),
            ]),
            sm=["Problema → mercado (TAM, SAM, SOM) → ventaja → economía unitaria (CAC, LTV, clientes de equilibrio) → primeros clientes → MVP "
                "con umbrales fijados antes.",
                "Dropbox: un vídeo como MVP (de 5.000 a 75.000 altas), freemium, recomendaciones en vez de anuncios (CAC de 233–388 $ frente a "
                "99 $); paga un 2%."],
            rule="Dimensiona el SOM, no el TAM, y pon a prueba primero la hipótesis más arriesgada.",
        )],
    ),
    dict(
        title="Un plan que no da resultados",
        lead="El tipo de caso de Termoibérica: diagnostica la brecha, averigua si falló la estrategia o la ejecución, corrige ambas y después "
                     "mide.",
        mini=mini_turn(),
        gl="Real frente a plan → estrategia o ejecución (7S) → corrección de la estrategia y plan de cambio → cuadro de mando con regla de "
                   "salida.",
        steps=[dict(
            id="u12-turnaround",
            title="Plantilla: el plan no da resultados, ¿por qué y qué hacemos ahora?",
            kp="La última plantilla es la que suele pedir la pregunta integradora del examen: un plan que no da resultados. Su núcleo es una "
               "separación: antes de decidir nada, averigua si el plan falló porque la <b>estrategia</b> era equivocada o porque se "
               "<b>ejecutó</b> mal, los dos ejes de la matriz formulación × implantación (10.1.1). Los remedios son completamente distintos: una "
               "estrategia equivocada hay que cambiarla; una buena mal ejecutada, repararla; y una unidad que no se puede salvar, cerrarla. "
               "Después, cada decisión se liga a un KPI que el consejo pueda seguir.",
            fig=B.fig_turn("es"),
            ft="La plantilla de un plan que falla: separar estrategia y ejecución",
            side=["Localiza primero la desviación y comprueba por separado estrategia y ejecución; solo entonces elige qué cambiar, reparar o "
                  "cerrar, y cómo lo sabrá el consejo.",
                  "Los cuadrantes de 10.1.1: éxito, problema, rescate o ruina, fracaso."],
            cap="La plantilla de un plan que no da resultados dibujada sin empresa: una fila por rama, con su herramienta y su cifra, y la regla "
                "de decisión.",
            pts=[
                ("Localizar la desviación", "Un plan que falla se empieza localizando el problema: real frente a plan, unidad a unidad, "
                 "producto a producto, país a país, tal como lo muestran los anexos (12.9.1). El cumplimiento = real / plan y el margen de cada "
                 "unidad suelen revelar que la desviación está concentrada, en unos pocos países, en las tiendas más nuevas o en una línea de "
                 "producto. Localizarla evita el error más común: tratar a toda la empresa de una enfermedad que está en una parte de ella."),
                ("Falla la estrategia o la ejecución", "La matriz formulación × implantación (10.1.1) cruza la calidad de la estrategia con la "
                 "calidad de su ejecución: éxito cuando las dos son buenas, problema cuando una buena estrategia se ejecuta mal, rescate o ruina "
                 "cuando una buena ejecución sostiene una mala estrategia, fracaso cuando las dos son malas. La estrategia se contrasta con el "
                 "mercado (cinco fuerzas, 3.3.1): ¿sigue encajando la posición?, ¿aguantan precios y cuotas frente a los rivales? La ejecución, "
                 "con las 7S (10.2.1) y la estructura (10.3.1): ¿están alineados con la estrategia los sistemas, las personas, las habilidades y "
                 "el estilo?"),
                ("Qué corregir: cambiar, reparar o salir", "La respuesta depende del cuadrante. Una estrategia equivocada se cambia; una buena mal ejecutada se repara a "
                 "través de las S débiles, con un plan de cambio (Lewin, 10.4.1): descongelación, cambio, recongelación. Las unidades que no se "
                 "pueden salvar se cierran o se venden (salida, 7.6.1), comparando el coste de salir con el de quedarse, y un modo de entrada que "
                 "no funciona puede cambiarse (9.3.1). La mayoría de los rescates reales combinan las tres cosas."),
                ("Cómo lo sabrá el consejo", "Cada decisión necesita una medida. Los sistemas de control (10.6.1) y el cuadro de "
                 "mando integral (10.7.1) convierten el plan en cinco a ocho KPI, cada uno con una meta y una fecha, que mezclan indicadores "
                 "adelantados, como las visitas de clientes, la satisfacción o la rotación de personal, con otros retrasados, como el margen y el "
                 "beneficio. Una regla de salida, el nivel al que se cierra una unidad o un proyecto, mantiene honesto el plan."),
                ("La propuesta del consejero delegado", "La respuesta integradora es una propuesta con la voz del consejero "
                 "delegado: el diagnóstico en una frase, el cuadrante, tres decisiones con fechas (qué se cambia, qué se repara, qué se cierra), "
                 "un objetivo revisado con sus cuentas y los KPI. La regla que hay detrás: separa estrategia y ejecución antes de decidir, cambia "
                 "lo que no encaja, arregla lo que se ejecuta mal, sal de lo que no se puede salvar y liga cada decisión a un KPI."),
            ],
            how=["Para usar la plantilla en un caso, reconstruye el real frente al plan por unidad para localizar la desviación, sitúa la empresa "
                 "en la matriz con pruebas en los dos ejes, usa las 7S para el lado de la ejecución y termina con tres decisiones con fecha y "
                 "sus KPI."],
            case=dict(name="Starbucks, 2007–2010", ctx=[
                "En 2006 Starbucks anunció una meta a largo plazo de 40.000 tiendas en el mundo y abría varias tiendas al día. En febrero de 2007 "
                "su presidente, Howard Schultz, advirtió en un memorando interno de que el crecimiento había diluido la experiencia: las máquinas "
                "de espresso automáticas tapaban la vista del barista, las bolsas selladas hacían que el café ya no se moliera en la tienda y "
                "las tiendas se habían vuelto iguales. Desde finales de 2007 cayeron las visitas a las tiendas de EE. UU., y en enero de 2008 "
                "Schultz volvió como consejero delegado. Frenó las aperturas, cerró 600 tiendas en EE. UU., cerca del 70% abiertas desde 2006, y "
                "61 de las 84 de Australia, cerró unas 7.100 tiendas estadounidenses una tarde para volver a formar a los baristas, lanzó Pike "
                "Place Roast, molido en la tienda, instaló máquinas de espresso más bajas, añadió un programa de fidelización y reunió a unos "
                "10.000 encargados en Nueva Orleans. El beneficio neto cayó de 673 M$ en el ejercicio 2007 a 316 M$ en 2008, y llegó a un récord "
                "de 946 M$ en el ejercicio 2010."]),
            figs=[
                dict(case=True, t="¿Dónde está la desviación? En las tiendas nuevas de EE. UU.", fig=B.ex_turn_gap("es"),
                     cap="Beneficio neto y número de tiendas de Starbucks, ejercicios 2006 a 2010 (publicados, redondeados).",
                     side=["Las tiendas crecieron un tercio y el beneficio cayó un 44%: cada tienda ganaba menos, y la mayoría de las cerradas "
                           "en 2008 estaban entre las más nuevas."]),
                dict(case=True, t="¿Estrategia o ejecución? Las 7S señalan a la ejecución", fig=B.ex_turn_7s("es"),
                     cap="Las 7S aplicadas a Starbucks en 2007, con las pruebas de cada S.",
                     side=["Sistemas, valores compartidos y habilidades eran los eslabones débiles y la meta de crecimiento tensaba el resto: "
                           "el cuadrante problema de 10.1.1."]),
                dict(case=True, t="¿Cómo lo sabrá el consejo? Un KPI para cada decisión de 2008", fig=B.ex_turn_fix("es"),
                     cap="Las decisiones de Starbucks en 2008 ordenadas por la causa que tratan, con el KPI que sigue cada una.",
                     side=["Cada decisión responde a una causa y tiene su propio indicador; las visitas y las ventas comparables se vigilan "
                           "antes que el beneficio (10.6.1)."]),
                dict(case=True, t="¿Qué propone el consejero delegado? Mantener la estrategia, reparar, cerrar", fig=B.ex_turn_plan("es"),
                     cap="Las decisiones de Starbucks en 2008 ordenadas como la propuesta del consejero delegado: qué cambia, qué se "
                         "repara, qué se cierra, cuándo, y el resultado.",
                     side=["La respuesta integradora: un diagnóstico en una línea y después decisiones con fecha en cambiar, reparar y "
                           "salir; Starbucks mantuvo su estrategia y arregló el resto."]),
            ],
            trap="No cambies la estrategia cuando lo que falló fue la ejecución. Starbucks no dejó de ser una experiencia de café prémium: arregló "
                 "las tiendas, frenó el plan y cerró las unidades que no se podían salvar, y el beneficio récord de 2010 salió de la misma "
                 "estrategia.",
            more=qtable([
                ("¿Por qué falla el plan?", "Real frente a plan por unidad; cuadrante de la matriz con evidencia en los dos ejes; las dos o tres causas de fondo"),
                ("Aplica las 7S", "Una línea por cada S con evidencia del caso y lo que debería ser; el eslabón más débil con su motivo"),
                ("Diseña un sistema de control / CMI", "Cuatro perspectivas, objetivos con indicadores y metas, mapa de causa y efecto, el incentivo que corrige"),
                ("Pregunta integradora: la propuesta del consejero delegado", "La estrategia en una frase; tres decisiones con fechas; un nuevo objetivo con sus cuentas; cinco KPI"),
            ]),
            sm=["Desviación por unidad → estrategia o ejecución (matriz 10.1.1, 7S) → cambiar, reparar o salir → KPI con metas y regla de salida "
                "→ la propuesta del consejero delegado.",
                "Starbucks 2008, cuadrante problema: menos aperturas, 600 cierres en EE. UU., baristas reformados; beneficio de 316 M$ (2008) a "
                "un récord de 946 M$ (2010)."],
            rule="Diagnostica, encuentra la causa, corrige y después mide: en ese orden.",
        )],
    ),
    dict(
        title="Leer los anexos: de la tabla al diagnóstico",
        lead="Los anexos tienen las cifras que debes usar; tres cálculos rápidos convierten la tabla en un diagnóstico.",
        mini=mini_exhibits(),
        gl="Real / plan, peso en el total y señales no financieras: en Termoibérica el problema está fuera, no en España.",
        steps=[dict(
            id="u12-exhibits",
            title="De la tabla al diagnóstico: tres cálculos",
            kp="Los <b>anexos</b> tienen las cifras que la respuesta debe usar, pero una tabla no es un argumento hasta que se transforma. Tres "
               "cálculos hacen casi todo el trabajo: la <b>variación</b> frente a una referencia (el año anterior, el plan, un rival, el mercado), "
               "la <b>proporción</b> que pone cada cifra en contexto (un margen, el peso de cada parte en el total) y las <b>señales no "
               "financieras</b> (satisfacción, tiempo de servicio, rotación de personal) que explican por qué se movió el dinero. Hechos antes de "
               "escribir, convierten los anexos en un diagnóstico.",
            fig=B.fig_exhibits("es"),
            ft="El marco: tres cálculos convierten un anexo en un diagnóstico",
            side=["De izquierda a derecha: la tabla en bruto, los tres cálculos y el diagnóstico que dan. Comprueba antes unidades, años y "
                  "fuentes; cada resultado es evidencia."],
            cap="Los tres cálculos que convierten un anexo en un diagnóstico, dibujados sin empresa: el caso de abajo los aplica.",
            pts=[
                ("Variación frente a una referencia", "Una cifra sola no dice nada; frente a una referencia dice si las cosas mejoran o empeoran, "
                 "y cuánto. La referencia puede ser el año anterior (crecimiento), el plan u objetivo (desviación), o un rival o el mercado "
                 "(resultado relativo), y la pregunta decide cuál: una pregunta sobre el plan necesita real frente a plan, una sobre la posición "
                 "necesita la empresa frente a sus rivales. La variación es (nuevo − referencia) / referencia, y una caída en una línea se rastrea "
                 "hasta las líneas que la causan, como en el árbol de rentabilidad."),
                ("Proporción: pesos y márgenes", "Los ratios ponen las cifras en proporción: el beneficio entre las ventas da el margen, cada parte "
                 "entre el total da su peso, las ventas entre tiendas o clientes dan la productividad de cada uno. Muestran lo que las cifras "
                 "absolutas esconden: un negocio puede aumentar sus ventas mientras se le estrecha el margen, o una unidad pequeña puede perder la "
                 "mayor parte del dinero. También hacen comparables empresas de tamaños distintos, y por eso las cifras de la asignatura "
                 "son sobre todo ratios."),
                ("Señales no financieras", "Los resultados financieros son el final de una cadena que empieza en los clientes y las operaciones. "
                 "La satisfacción, los tiempos de servicio, las quejas, la rotación de personal y la cuota de mercado se mueven antes y explican por "
                 "qué se movió el dinero. Son la evidencia de las preguntas de implantación (7S) y los indicadores del cuadro de mando "
                 "integral; un diagnóstico que se queda en las cifras financieras describe el síntoma, no la causa."),
                ("De las cifras al diagnóstico", "Los tres cálculos terminan en una frase: dónde está el problema, de qué tamaño es y por qué. Cada "
                 "cifra de esa frase debe ser una que has calculado, no una copiada, y debe apuntar a una decisión. Comprueba unidades, años y "
                 "fuentes antes de usar una cifra, y redondea con sentido: el corrector quiere el razonamiento, no los decimales."),
            ],
            how=["En el examen, dedica los primeros minutos a los anexos con la calculadora: dos o tres variaciones frente a la referencia correcta, "
                 "uno o dos ratios y las señales que los explican. Escribe cada resultado junto a la pregunta que responde, para que acabe como "
                 "evidencia en un argumento."],
            case=dict(name="McDonald's", ctx=[
                "El caso McDonald's termina con once anexos: la cotización frente a la bolsa, cinco años de datos financieros, las ventas mensuales "
                "en EE. UU., el tamaño del mercado de comida rápida en EE. UU., series económicas y de precios de alimentos, el crecimiento de la "
                "carta y la satisfacción del cliente de las cadenas de restaurantes. Juntos contienen la evidencia de todas las preguntas de la "
                "asignatura, pero solo una vez transformados. Los datos financieros son de toda la empresa, en millones de dólares; la satisfacción "
                "va de 0 a 100."]),
            figs=[
                dict(case=True, t="Variación frente a una referencia: beneficio −14,8%, 31 puntos tras la bolsa",
                     fig=B.ex_mcd_change("es"),
                     cap="El anexo 2 en variaciones anuales, y los resultados frente a otras dos referencias: el objetivo de la propia empresa y la bolsa (anexo 1).",
                     side=["Tres referencias, una conclusión: peor que el año anterior, por debajo de su objetivo y muy por detrás del mercado. El problema no es la economía; es McDonald's."]),
                dict(case=True, t="Proporción: margen del 19,9% al 17,3%, porque los costes no bajaron",
                     fig=B.ex_mcd_ratio("es"),
                     cap="Margen neto por año a partir del anexo 2, y la variación de 2014 desglosada: ventas y costes no se movieron juntos.",
                     side=["Perder 665 M$ de ventas costó 828 M$ de beneficio: los costes no bajaron con las ventas (apalancamiento operativo) y otros costes fuera del anexo subieron."]),
                dict(case=True, t="Señales: 121 productos frenaron el servicio y los clientes lo ponen último",
                     fig=B.ex_mcd_signals("es"),
                     cap="La satisfacción de 2015 del anexo 11 y la cadena de señales que da el caso, desde la carta hasta las ventas.",
                     side=["Las señales explican el dinero: una carta más larga frena la cocina, el servicio lento baja la satisfacción y el cliente descontento vuelve menos."]),
                dict(case=True, t="De las cifras al diagnóstico: cuánto, dónde y por qué cayó McDonald's",
                     fig=B.ex_mcd_diagnosis("es"),
                     cap="Los tres cálculos juntos: una cifra para el tamaño, una comparación para el lugar, dos causas para el porqué y, al final, una frase.",
                     side=["Tamaño, lugar y causa: las tres cosas que debe decir un diagnóstico. La frase de abajo es lo que la respuesta argumentará, no un resumen de la tabla."]),
            ],
            trap="No copies la tabla en tu respuesta: transfórmala y di qué significa. «Las ventas fueron 27.441 M$» no es análisis; «las ventas "
                 "bajaron un 2,4% y el beneficio neto un 14,8%, así que los costes no siguieron a las ventas» sí lo es.",
            sm=["<b>Variación</b> frente a la referencia correcta, <b>proporción</b> (márgenes, pesos) y las <b>señales</b> que explican el dinero; "
                "después, una frase de diagnóstico.",
                "McDonald's: beneficio neto −14,8% en 2014, margen neto 19,9% → 17,3%, satisfacción la última (67): una caída propia."],
            rule="Tres cálculos antes de escribir: variación, proporción y señales.",
        )],
    ),
]

EXS = [
    ("Una cadena española de panadería-cafetería (ficticia) prevé abrir 20 tiendas en Portugal. Cada tienda tiene unos costes fijos de "
     "300.000 € al año; el ticket medio es de 6 € con un margen de contribución del 60%. ¿Cuántos tickets al día (360 días de apertura) "
     "necesita una tienda para llegar al punto muerto, y es creíble si las tiendas españolas venden 260 al día?",
     "<p>Contribución por ticket = 6 × 60% = 3,60 €. Punto muerto = 300.000 / 3,60 = 83.333 tickets al año / 360 = <b>232 al día</b>.</p>"
     "<p>Eso es 232 / 260 = 89% del nivel de una tienda española madura, en un país donde la marca es desconocida: ajustado. "
     "Recomendación: abrir primero 5 tiendas en Lisboa, o franquiciar (el socio asume los costes fijos), y fijar la decisión de seguir o "
     "no según los tickets diarios a los seis meses.</p>"),
    ("A un comprador le piden 200 M€ por una empresa objetivo con un EBITDA de 20 M€ en un sector que se valora a 8 veces el EBITDA. "
     "Espera 5 M€ al año de sinergias de costes antes de impuestos (tipo impositivo del 25%, tasa de descuento del 10%) y 6 M€ de costes "
     "de integración. ¿Debe pagar ese precio?",
     "<p>Valor independiente = 20 × 8 = 160 M€, así que la prima es 200 − 160 = <b>40 M€</b> (25%).</p>"
     "<p>Sinergias después de impuestos = 5 × 0,75 = 3,75 M€ al año; VA = 3,75 / 0,10 = 37,5 M€; netas de integración = 37,5 − 6 = "
     "<b>31,5 M€</b>.</p>"
     "<p>La prima supera las sinergias netas en 8,5 M€: a 200 M€ el comprador destruye valor. Precio máximo = 160 + 31,5 = "
     "<b>191,5 M€</b>; negociar por debajo o retirarse.</p>"),
    ("Una empresa tiene unos ingresos de 50 M€, unos costes variables del 60% de los ingresos y unos costes fijos de 15 M€. El volumen cae "
     "un 10% con los mismos precios. ¿Qué le pasa al beneficio y qué dice eso del riesgo?",
     "<p>Contribución = 50 × 40% = 20 M€; beneficio = 20 − 15 = <b>5 M€</b>. Tras la caída: contribución = 45 × 40% = 18 M€; beneficio "
     "= <b>3 M€</b> (−40%).</p><p>GAO = contribución / beneficio = 20 / 5 = 4: cada 1% de volumen mueve el beneficio un 4%. Unos costes "
     "fijos altos hacen frágil a esta empresa; en un caso de rentabilidad, estudia convertir costes fijos en variables (externalización, "
     "retribución variable) antes de bajar el precio.</p>"),
    ("Los ingresos son hoy de 80 M€ y el consejo quiere 120 M€ en cuatro años. La inercia es del 4% al año. Opciones: más ventas a los "
     "clientes actuales (+8 M€, probabilidad del 90%), un país nuevo (+20 M€, 60%) y una nueva línea de producto (+10 M€, 70%). ¿Es "
     "alcanzable el objetivo?",
     "<p>Inercia: 80 × 1,04⁴ = <b>93,6 M€</b>; brecha = 120 − 93,6 = <b>26,4 M€</b>.</p>"
     "<p>Opciones ponderadas por riesgo: 8 × 0,9 + 20 × 0,6 + 10 × 0,7 = 7,2 + 12 + 7 = <b>26,2 M€</b>: justo, sin margen de error. El "
     "país nuevo aporta casi la mitad, así que su modo de entrada y su cuota de equilibrio (12.1) deciden el plan; di qué pasa si se "
     "retrasa un año.</p>"),
    ("Una línea está planificada para 6.000 horas al año, pierde 900 horas en paradas, funciona al 85% de su velocidad nominal y desecha "
     "el 4% de la producción. La demanda crecerá un 10%. ¿Hace falta una segunda línea?",
     "<p>Disponibilidad = 5.100 / 6.000 = 85%; rendimiento 85%; calidad 96%: OEE = 0,85 × 0,85 × 0,96 = <b>69,4%</b>.</p>"
     "<p>Reducir las paradas a 480 horas (disponibilidad del 92%) y los desechos al 2% (calidad del 98%): OEE = 0,92 × 0,85 × 0,98 = "
     "76,6%, que es 76,6 / 69,4 = <b>+10,5%</b> de producción buena. La demanda extra cabe en la línea actual: invertir en mantenimiento "
     "y calidad antes que en una segunda línea.</p>"),
    ("Una cadena de gimnasios (ficticia) compara una cuota mensual (40 € al mes, contribución del 50%, cada mes se va el 4% de los "
     "socios, CAC de 120 €) con un bono de 10 sesiones (90 €, contribución del 60%, cada cliente compra de media 1,5 bonos más, CAC de "
     "30 €). ¿Qué modelo es mejor?",
     "<p>Cuota: 20 € de contribución al mes; permanencia media 1 / 0,04 = 25 meses; LTV = 25 × 20 = <b>500 €</b>; LTV/CAC = 500 / 120 = "
     "<b>4,2</b>; recuperación en 120 / 20 = 6 meses.</p><p>Bono: 90 × 60% = 54 € por bono × 2,5 bonos = <b>135 €</b>; LTV/CAC = 135 / "
     "30 = <b>4,5</b>; se recupera al instante.</p><p>Las ratios son parecidas, pero un socio vale 3,7 veces lo que un cliente de bono. "
     "Elige la cuota si la cadena puede financiar seis meses de recuperación y mantener bajo el abandono: con un 6% al mes, el LTV cae a "
     "333 € y la ratio a 2,8.</p>"),
    ("Termoibérica vendió 184 M€ en 2023 con un margen operativo del 9,8%. En 2026 Iberia vende 192 M€ al 10,1%, México 12,4 M€ al −8,5%, "
     "Chile 6,1 M€ al −3,2% y Marruecos 2,5 M€ al −21%. ¿Cuál es el beneficio operativo en 2023 y en 2026, y cuánto margen resta el negocio internacional?",
     "<p>2023: 184 × 9,8% = <b>18,0 M€</b>.</p><p>2026: Iberia 192 × 10,1% = 19,4 M€; México 12,4 × (−8,5%) = −1,05 M€; Chile 6,1 × (−3,2%) = −0,20 M€; "
     "Marruecos 2,5 × (−21%) = −0,53 M€. Exterior = −1,78 M€. Grupo = 19,4 − 1,8 = <b>17,6 M€</b> sobre 213 M€ = <b>8,3%</b>.</p>"
     "<p>Sin el negocio internacional el margen sería el 10,1% de Iberia: salir fuera resta casi 2 puntos de margen y aporta menos del 10% de las ventas.</p>"),
    ("Si Iberia crece un 2% en 2027, ¿cuánto tendría que vender Termoibérica en el exterior para que el 30% de la facturación venga de fuera de "
     "Iberia? ¿Es creíble?",
     "<p>Iberia 2027 = 192 × 1,02 = 195,8 M€. Si el exterior es el 30% del total, Iberia es el 70%: total = 195,8 / 0,7 = 279,8 M€ y exterior = "
     "<b>83,9 M€</b>.</p><p>Hoy vende 21 M€ fuera: tendría que cuadruplicarlo en un año con las tres filiales en pérdidas. No es creíble; "
     "conviene fijar un objetivo nuevo, más bajo y ligado a indicadores de implantación (instaladores certificados, plazo de entrega, margen por país).</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u12-market-entry': 'Un caso de entrada pregunta si entrar y cómo, por orden: mercado atractivo, podemos ganar, sale rentable, qué modo. La cifra decisiva suele ser la cuota de equilibrio frente a la cuota que la empresa puede ganar de forma creíble.',
    'u12-ma': 'Un caso de F&A pregunta si comprar y a qué precio: primero si comprar es el camino correcto, luego cuánto vale el objetivo para este comprador (valor independiente más sinergias menos coste de integración). Por encima del precio máximo, el comprador regala todas las sinergias.',
    'u12-profitability': 'Un caso de rentabilidad es un diagnóstico antes de una receta: descartar el sector, descomponer el beneficio en factores hasta hallar el nodo que se movió y elegir palancas acordes con cómo compite la empresa. Árbol: beneficio = ingresos − costes.',
    'u12-growth': 'Un caso de crecimiento convierte la meta (de A a B € en una fecha) en una brecha de crecimiento, lo que el negocio actual no alcanzará. Se llena con opciones dimensionadas en euros, ponderadas por probabilidad y viables para la empresa.',
    'u12-business-models': 'Un caso de modelos de negocio compara dos formas de ganar con los mismos clientes, por cliente: lo que paga y cuesta, cuánto se queda (LTV) frente al coste de captarlo (CAC). Después, tamaño, riesgo del cambio y encaje.',
    'u12-operations': 'Un caso de operaciones sigue el flujo de bienes (demanda, suministro, producción, distribución, servicio) y busca el cuello de botella. En producción, OEE = disponibilidad × rendimiento × calidad; un OEE bajo es capacidad oculta que se recupera antes de comprar más.',
    'u12-launch': 'Un caso de lanzamiento pone a prueba supuestos que nadie ha verificado: que el problema existe, que los clientes pagan y que se les alcanza a coste razonable. Se revisan problema, mercado y ventaja, luego la economía unitaria, y se cierra con la prueba más barata de la hipótesis más arriesgada, el MVP.',
    'u12-turnaround': 'La pregunta integradora: el plan no da resultados. Primero se separa una estrategia errónea de una mal ejecutada (matriz formulación × implementación): se cambia la primera, se repara la segunda, se cierra lo que no se salva y cada decisión se ata a un KPI.',
    'u12-exhibits': 'Una tabla se convierte en argumento con tres cálculos: la variación frente a una referencia (año anterior, plan, rival), la proporción que da contexto a cada cifra y las señales no financieras que explican por qué se movió el dinero.',
}
