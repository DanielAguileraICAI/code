"""Unidad 7: crecimiento. Ansoff, integración vertical y costes de transacción, diversificación y parenting, crear/aliarse/comprar, fusiones y adquisiciones, reestructuración y abandono."""
from svg import Svg, C

N = 7
TITLE = "Crecimiento: Ansoff, integración, diversificación y fusiones y adquisiciones (M5, Disney)"
SHORT = "Estrategia corporativa"


def _n(v, d=1):
    """Número con formato español: coma decimal y punto de miles."""
    s = "%.*f" % (d, v)
    neg = s.startswith("-")
    ent, _, dec = s.lstrip("-").partition(".")
    ent = "{:,}".format(int(ent)).replace(",", ".")
    return ("−" if neg else "") + ent + ("," + dec if dec else "")


class _F:
    """Formato para hbars/vbars (llaman a fmt.format(v))."""
    def __init__(self, d=1, pre="", post=""):
        self.d, self.pre, self.post = d, pre, post

    def format(self, v):
        return self.pre + _n(v, self.d) + self.post


INTRO = [
    "La Unidad 7 trata la estrategia corporativa: <b>¿en qué negocios y mercados debe estar la empresa y cómo llega a ellos?</b> "
    "Responde tres preguntas por orden: la dirección del crecimiento (Ansoff), los límites de la empresa (integración vertical y "
    "diversificación) y el método (desarrollo interno, alianzas o fusiones y adquisiciones). Termina con el movimiento contrario: la "
    "reestructuración y el abandono.",
    "El caso del curso es <b>The Walt Disney Company</b> (módulo 5), un manual de estrategia corporativa: diversificación relacionada en torno a "
    "sus personajes (cine, parques, productos de consumo, televisión, streaming), desarrollo de mercados en el extranjero (Tokio, París, Hong Kong, "
    "Shanghái) con fórmulas de entrada distintas, grandes adquisiciones (Pixar, Marvel, Lucasfilm, 21st Century Fox) e integración hacia delante "
    "en el streaming con Disney+.",
    "En el examen responde a «¿cómo debe crecer la empresa?», «¿debe comprar a su proveedor?», «¿crear, aliarse o comprar?», «¿es buena idea esta "
    "adquisición y cuánto hay que pagar?» y «¿qué hacer con la división que pierde dinero?». Tu marco de consultoría para fusiones y adquisiciones "
    "(sinergias, valor independiente, riesgos) encaja aquí y añade los números.",
]

KEYWORDS = [
    ("Estrategia corporativa", "decide en qué negocios compite la empresa y cómo crean juntos más valor que por separado (sinergia)."),
    ("Matriz de Ansoff (matriz producto-mercado)", "cuatro direcciones de crecimiento: penetración en el mercado, desarrollo de productos, desarrollo de mercados y diversificación."),
    ("Integración vertical", "hacer dentro lo que hacían los proveedores (hacia atrás) o los clientes (hacia delante); compensa cuando los costes de transacción superan a los de administración."),
    ("Diversificación relacionada", "negocios nuevos que comparten recursos o actividades con los actuales: economías de alcance y poder de mercado."),
    ("Parenting", "cómo aporta valor el centro corporativo a negocios no relacionados: funciones centrales, reestructuración y gestión de la cartera."),
    ("Fusión y adquisición (M&amp;A)", "crecimiento externo uniéndose a otra empresa o comprándola, normalmente con una prima superior al 30%."),
    ("Alianza estratégica", "cooperación entre empresas que mantienen su personalidad jurídica: contratos, franquicia, licencia, subcontratación, spin-off, consorcio, joint venture."),
    ("Reestructuración", "redefinir el campo de actividad de la empresa: reestructurar activos, capital o gestión, o abandonar mediante venta, cosecha o liquidación."),
]

SM_BIG = dict(
    title="Cómo responder a «¿cómo debe crecer?»",
    sm=[
        "<b>Dirección</b>: sitúa cada opción en la matriz de Ansoff y mide qué parte de la brecha de crecimiento cubre (7.1.1).",
        "<b>Límites</b>: fabricar o comprar comparando costes de transacción y de administración (7.2.1); antes la diversificación relacionada que la no relacionada (7.3.1).",
        "<b>Método</b>: crear, aliarse o comprar, según velocidad, control, coste, riesgo de integración y reversibilidad (7.4.1).",
        "<b>Si se compra</b>: prima por debajo de las sinergias netas; enumera los riesgos; control al 50% y al 80% (7.5.1).",
        "<b>Qué dejar</b>: reestructura activos, capital o gestión, o abandona mediante venta, cosecha o liquidación (7.6.1).",
    ],
    rule="Dónde crecer → dónde poner el límite de la empresa → crear, aliarse o comprar → cuánto vale.",
)


# ------------------------------------------------------------------ 7.1 Ansoff
def fig_ansoff():
    s = Svg(640, 318, "Izquierda: matriz de Ansoff con ejemplos de Disney en cada celda. Derecha: cascada de la brecha de crecimiento de 100 M€ hoy a un objetivo de 150 M€: penetración +15, desarrollo de productos +12, desarrollo de mercados +15; queda una brecha de 8.")
    s.text(255, 18, "Matriz producto-mercado de Ansoff (Disney)", size=11.5, bold=True)
    s.matrix(110, 32, 290, 214, 2, 2,
             [["más visitantes y más gasto por visitante en los parques actuales", "nuevas películas y series; Disney+ (2019) para las mismas familias"],
              ["la fórmula del parque en el extranjero: Tokio 1983, París 1992, Hong Kong 2005, Shanghái 2016", "Disney Cruise Line (1998), relacionada a través de los personajes"]],
             titles=[["1. Penetración en el mercado", "2. Desarrollo de productos"], ["3. Desarrollo de mercados", "4. Diversificación"]],
             tones=[["green", "blue"], ["blue", "orange"]], size=10,
             xticks=["Productos existentes", "Productos nuevos"], yticks=["Mercados\nexistentes", "Mercados\nnuevos"])
    s.text(255, 286, "el riesgo y las capacidades nuevas crecen de la celda 1 a la 4", size=10, color="orange", italic=True)
    s.arrow(112, 296, 398, 296, color="orange", sw=1.2)
    # brecha de crecimiento
    s.text(528, 18, "Brecha de crecimiento (M€, ficticio)", size=11.5, bold=True)
    base, k = 252, 1.3
    data = [("Hoy", 0, 100, "grey"), ("1", 100, 15, "green"), ("2", 115, 12, "blue"), ("3", 127, 15, "blue"),
            ("Brecha", 142, 8, "red"), ("Meta", 0, 150, "dark")]
    for i, (lab, start, v, tone) in enumerate(data):
        bx = 432 + i * 32
        col = {"grey": C["line"], "green": C["green"], "blue": C["blue"], "red": C["red"], "dark": C["fg"]}[tone]
        top = base - (start + v) * k
        s.rect(bx, top, 24, v * k, fill=col, stroke=col, rx=2, opacity=0.85 if tone != "red" else 0.55, dash="3 2" if tone == "red" else False)
        txt = ("%d" % v) if lab in ("Hoy", "Meta", "Brecha") else "+%d" % v
        s.text(bx + 12, top - 5, txt, size=10, bold=True, color="red" if tone == "red" else "fg")
        s.text(bx + 12, base + 13, lab, size=10, color="red" if tone == "red" else "muted")
        if i < len(data) - 1:
            s.line(bx + 24, top, bx + 32, top, color="muted", dash="2 2")
    s.line(428, base, 626, base, color="muted")
    s.text(528, 284, "100 + 15 + 12 + 15 = 142: brecha de 8", size=10, color="fg")
    s.text(528, 298, "→ diversificar, comprar o bajar la meta", size=10, color="red", bold=True)
    return s.render()


def mini_ansoff():
    s = Svg(200, 110, "Tres escalones crecientes: penetración, desarrollo de productos o mercados, diversificación; el riesgo sube en cada escalón.")
    steps = [(6, 76, 60, 28, "Penetración", "green"), (70, 52, 60, 52, "Desarrollo\nprod./merc.", "blue"), (134, 28, 60, 76, "Diversifi-\ncación", "orange")]
    for x, y, w, h, t, tone in steps:
        s.rect(x, y, w, h, fill=C[tone + "_s"], stroke=C[tone], rx=4)
        s.text(x + w / 2, y + 15, t, size=9, bold=True, color=tone, valign="top" if False else "baseline")
    s.arrow(14, 62, 124, 16, color="red", sw=1.4)
    s.text(46, 30, "riesgo ↑", size=10, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.2 integración vertical
def fig_integration():
    s = Svg(640, 322, "Izquierda: qué incluyen los costes de transacción y los de administración. Derecha: coste de una pieza comprada o fabricada en dos escenarios; una pieza estándar sale más barata comprada, una específica sale más barata fabricada.")
    s.box(20, 26, 196, 104, "búsqueda, negociación, contratación, supervisión, ejecución, inversiones específicas para un socio (riesgo de hold-up)",
          title="Costes de transacción (Ct)", tone="orange", size=10.5, title_size=11.5)
    s.box(20, 140, 196, 84, "coordinación y gastos generales, menos incentivos en una unidad interna, capital inmovilizado",
          title="Costes de administración (Cadm)", tone="purple", size=10.5, title_size=11.5)
    s.box(20, 234, 196, 72, "especificidad de los activos, incertidumbre, frecuencia de la transacción",
          title="Ct sube con", tone="grey", size=10.5, title_size=11.5)
    s.text(438, 16, "Coste por pieza (€): comprar fuera o fabricar dentro", size=11.5, bold=True)
    base, k = 262, 1.6
    scen = [(244, "A. Pieza estándar, mucha oferta", "(McDonald's y su carne)", 4, "Ct 4 < Cadm 10 → comprar"),
            (436, "B. Pieza específica, poca oferta", "(fabricante de coches y motores)", 18, "Ct 18 > Cadm 10 → fabricar")]
    for x0, t1, t2, ct, verdict in scen:
        s.text(x0 + 92, 38, t1, size=10.5, bold=True)
        s.text(x0 + 92, 52, t2, size=10, color="muted")
        # barra de comprar
        bx = x0 + 40
        s.rect(bx, base - 96 * k, 46, 96 * k, fill="light", stroke="line", rx=2)
        s.text(bx + 23, base - 48 * k, "precio\n96", size=10, color="muted", valign="middle")
        s.rect(bx, base - (96 + ct) * k, 46, ct * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
        s.text(bx - 4, base - (96 + ct / 2) * k + 4, "Ct %d" % ct, size=10, color="orange", bold=True, anchor="end")
        s.text(bx + 23, base - (96 + ct) * k - 5, "%d" % (96 + ct), size=11, bold=True)
        s.text(bx + 23, base + 13, "Comprar", size=10.5, bold=True)
        # barra de fabricar
        mx = x0 + 104
        s.rect(mx, base - 100 * k, 46, 100 * k, fill="light", stroke="line", rx=2)
        s.text(mx + 23, base - 50 * k, "coste\npropio\n100", size=10, color="muted", valign="middle")
        s.rect(mx, base - 110 * k, 46, 10 * k, fill=C["purple"], stroke=C["purple"], rx=2, opacity=0.9)
        s.text(mx + 50, base - 105 * k + 4, "Cadm 10", size=10, color="purple", bold=True, anchor="start")
        s.text(mx + 23, base - 110 * k - 5, "110", size=11, bold=True)
        s.text(mx + 23, base + 13, "Fabricar", size=10.5, bold=True)
        s.box(x0 + 14, 282, 160, 26, verdict, tone="green", size=10.5, bold=True)
    s.line(236, base, 626, base, color="muted")
    return s.render()


def mini_integration():
    s = Svg(200, 110, "Un proveedor, la empresa y un distribuidor en fila; una flecha hacia el proveedor es integración hacia atrás y una flecha hacia el distribuidor es integración hacia delante.")
    for x, w, t, tone in [(6, 56, "Proveedor", "grey"), (72, 56, "Empresa", "solid_blue"), (134, 62, "Distribuidor", "grey")]:
        s.box(x, 42, w, 26, t, tone=tone, size=9.5, rx=5, pad=2, bold=tone != "grey")
    s.arrow(92, 40, 36, 40, color="orange", curve=20, sw=1.5)
    s.text(64, 14, "hacia atrás", size=9.5, color="orange", bold=True)
    s.arrow(108, 70, 164, 70, color="green", curve=20, sw=1.5)
    s.text(136, 104, "hacia delante", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.3 diversificación
def fig_divers():
    s = Svg(640, 346, "Izquierda: diversificación relacionada en Disney, un mismo fondo de personajes que alimenta cine, parques, productos de consumo, streaming y televisión mediante vínculos horizontales. Derecha: diversificación no relacionada, una oficina corporativa sobre negocios sin relación que aporta valor mediante parenting, reestructuración y gestión de la cartera. Abajo: la prueba 1 + 1 > 2 con números.")
    s.text(165, 16, "Relacionada: vínculos horizontales (Disney)", size=11.5, bold=True, color="blue")
    # un fondo compartido a la izquierda, cinco negocios a la derecha, un vínculo de doble sentido con cada uno
    s.box(14, 30, 112, 160, "Disney, Pixar, Marvel, Star Wars", title="Personajes e historias", tone="solid_blue", size=10, title_size=11)
    for i, t in enumerate(["Cine", "Parques y cruceros", "Productos de consumo", "Streaming y TV", "Juegos y licencias"]):
        y = 30 + i * 34
        s.box(176, y, 140, 24, t, tone="blue", size=10)
        s.arrow(127, y + 12, 175, y + 12, color="blue", sw=1.2, head="both")
    s.box(14, 204, 148, 64, "competencias y actividades compartidas: marca, personajes, marketing", title="Economías de alcance", tone="green", size=10, title_size=10.5)
    s.box(168, 204, 148, 64, "poder de negociación conjunto; integración vertical", title="Poder de mercado", tone="green", size=10, title_size=10.5)
    # no relacionada
    s.text(480, 16, "No relacionada: vínculos verticales", size=11.5, bold=True, color="purple")
    s.box(410, 28, 140, 32, "Oficina corporativa", tone="solid_dark", size=11, bold=True)
    for i, t in enumerate(["Electrónica", "Servicios financieros", "Música"]):
        x = 340 + i * 97
        s.box(x, 100, 89, 34, t, tone="grey", size=10)
        s.arrow(440 + i * 40, 61, x + 44.5, 99, color="purple", sw=1.2)
    roles = [("Parenting", "funciones centrales competentes, saber hacer directivo"),
             ("Reestructu-\nración", "de activos, capital y gestión"),
             ("Cartera", "matriz BCG: caja de las vacas lecheras a estrellas y dilemas")]
    for i, (t, d) in enumerate(roles):
        s.box(340 + i * 97, 148, 89, 120, d, title=t, tone="purple", size=10, title_size=10.5)
    s.box(14, 282, 612, 54, "Prueba 1 + 1 > 2: el negocio A vale 60 M€ y B 40 M€ por separado. Juntos, con un canal compartido, valen 110 M€:\n"
          "sinergia de 10 M€ (10%). Si juntos solo valen 100 M€, el accionista no gana nada que no pudiera lograr\nteniendo acciones de los dos.",
          tone="grey", size=10.5)
    return s.render()


def mini_divers():
    s = Svg(200, 110, "U invertida: los resultados suben de un negocio único a la diversificación relacionada y bajan con la no relacionada.")
    s.line(20, 90, 194, 90, color="muted")
    s.line(20, 90, 20, 6, color="muted")
    s.vtext(11, 48, "resultados", size=9, color="muted", bold=False)
    s.path("M24,84 Q100,-10 186,70", color="blue", sw=2)
    s.circle(31.6, 75, 4, tone="solid_blue")
    s.circle(102.5, 33.5, 4.5, tone="solid_green")
    s.circle(177.4, 62.4, 4, tone="solid_orange")
    s.text(34, 103, "único", size=9.5, color="muted")
    s.text(86, 103, "relacionada", size=9.5, color="green", bold=True)
    s.text(198, 103, "no relacionada", size=9.5, color="orange", bold=True, anchor="end")
    return s.render()


# ------------------------------------------------------------------ 7.4 crear, aliarse o comprar
def fig_modes():
    s = Svg(640, 332, "Comparación de crear, aliarse y comprar según velocidad, control, coste, riesgo de integración y reversibilidad, con valoraciones en verde, naranja y rojo, y los ejemplos de Disney de cada uno.")
    heads = [("Crear", "desarrollo interno", "blue"),
             ("Aliarse", "alianzas y joint ventures (cooperación)", "purple"),
             ("Comprar", "fusiones y adquisiciones", "orange")]
    xs = [150, 310, 470]
    for (t, d, tone), x in zip(heads, xs):
        s.box(x, 6, 150, 48, d, title=t, tone=tone, size=9.5, title_size=12)
    rows = [
        ("Velocidad", [("lenta: años para crear capacidades", "red"), ("media: usa los activos del socio", "orange"), ("rápida: en el negocio desde el primer día", "green")]),
        ("Control", [("total", "green"), ("compartido: exige confianza", "orange"), ("total por encima del 50% de las acciones", "green")]),
        ("Coste y capital", [("repartido en el tiempo, sin prima", "green"), ("compartido con el socio", "green"), ("precio más una prima, a menudo > 30%", "red")]),
        ("Riesgo de integración", [("ninguno: una sola cultura", "green"), ("conflictos con el socio, fuga de know-how", "orange"), ("choque cultural; la mayoría destruye valor", "red")]),
        ("Reversibilidad", [("baja: inversión hundida", "orange"), ("alta: se deshace el acuerdo", "green"), ("baja: cuesta volver a vender", "red")]),
    ]
    for i, (lab, cells) in enumerate(rows):
        y = 62 + i * 40
        s.box(20, y, 122, 34, lab, tone="grey", bold=True, size=10.5)
        for x, (t, tone) in zip(xs, cells):
            s.box(x, y, 150, 34, t, tone=tone, size=10)
    s.box(20, 266, 122, 58, "Disney", tone="solid_orange", bold=True, size=11.5)
    ex = ["los parques de EE. UU.; Disney Cruise Line (1998)", "Tokyo Disneyland (licencia); Hong Kong y Shanghái (joint ventures)",
          "Pixar 2006, Marvel 2009, Lucasfilm 2012, 21st Century Fox 2019"]
    for x, t in zip(xs, ex):
        s.box(x, 266, 150, 58, t, tone="white", size=10)
    return s.render()


def fig_alliances():
    s = Svg(640, 348, "Siete tipos de cooperación de más laxa a más estrecha: contrato a largo plazo, franquicia, licencia, subcontratación, spin-off, consorcio y joint venture o UTE, cada uno con su definición y un ejemplo.")
    s.text(330, 16, "Siete tipos de cooperación (alianzas), de más laxa a más estrecha", size=11.5, bold=True)
    s.arrow(24, 30, 24, 334, color="purple", sw=1.4)
    s.vtext(13, 182, "más activos compartidos y más compromiso", size=10, color="purple")
    rows = [
        ("Contrato a largo plazo", "dos empresas cooperan en una actividad concreta; no se crea una empresa nueva", "Eroski: envíos de dinero con Banesto y MoneyGram", "blue"),
        ("Franquicia", "el franquiciado vende el producto o formato del franquiciador en una zona, a cambio de un canon (distribución, servicios, industrial)", "McDonald's: cerca del 95% de sus locales, franquiciados", "blue"),
        ("Licencia", "el derecho a usar patentes, marcas, diseños o know-how, a cambio de un royalty", "Tokyo Disneyland; café Starbucks de Nestlé en tiendas (2018)", "blue"),
        ("Subcontratación", "otra empresa hace parte del producto según tus indicaciones; tú respondes del producto final", "el montaje del iPhone por Foxconn", "blue"),
        ("Spin-off", "la empresa apoya a sus empleados para crear una empresa nueva, que después le hace de proveedor", "un equipo interno de informática convertido en proveedor", "green"),
        ("Consorcio", "varias empresas hacen juntas lo que ninguna podría hacer sola", "Airbus, nacido como consorcio europeo en 1970", "purple"),
        ("Joint venture / UTE", "los socios crean una tercera empresa para la actividad común; una UTE es temporal, para un proyecto", "Inditex y Trent (Tata) en la India; Hong Kong Disneyland", "purple"),
    ]
    for i, (t, d, ex, tone) in enumerate(rows):
        y = 28 + i * 45
        s.circle(46, y + 20, 11, tone="solid_" + tone if tone != "purple" else "purple", text=str(i + 1), size=10.5, bold=True)
        s.box(62, y, 128, 40, t, tone=tone, bold=True, size=10.5)
        s.box(196, y, 266, 40, d, tone="white", size=10, align="start")
        s.box(468, y, 156, 40, ex, tone="orange", size=9.5)
    return s.render()


def mini_modes():
    s = Svg(200, 110, "Una necesidad de crecer se divide en tres caminos: crear, aliarse o comprar.")
    s.box(4, 40, 58, 30, "necesidad\nde crecer", tone="grey", size=9.5, rx=5, pad=2)
    for i, (t, sub, tone) in enumerate([("Crear", "lento, propio", "blue"), ("Aliarse", "compartido", "purple"), ("Comprar", "rápido, con prima", "orange")]):
        y = 4 + i * 36
        s.box(100, y, 96, 30, sub, title=t, tone=tone, size=9, title_size=10, rx=5, pad=2)
        s.arrow(63, 55, 98, y + 15, color="muted", sw=1.2)
    return s.render()


# ------------------------------------------------------------------ 7.5 fusiones y adquisiciones
def fig_ma():
    s = Svg(640, 356, "Puente de sinergias: valor independiente de la empresa objetivo 200, más sinergias de costes 50 y de ingresos 20, menos costes de integración 15, da 255 para el comprador, frente a un precio de 270 con una prima del 35%. Los recuadros laterales calculan sinergias netas, prima y resultado. Abajo: control según participación, minoritario por debajo del 50%, mayoritario del 50 al 80%, absoluto por encima del 80%.")
    s.text(232, 18, "¿Vale la operación lo que se paga? (M€, ficticio)", size=11.5, bold=True)
    base, k = 252, 0.72
    bars = [("Valor\nindependiente", 0, 200, "grey", "200"), ("+ Sinergias\nde costes", 200, 50, "green", "+50"),
            ("+ Sinergias\nde ingresos", 250, 20, "green", "+20"), ("− Costes de\nintegración", 255, 15, "red", "−15"),
            ("= Valor para\nel comprador", 0, 255, "blue", "255"), ("Precio pagado\n(prima 35%)", 0, 270, "price", "270")]
    for i, (lab, start, v, tone, txt) in enumerate(bars):
        bx = 40 + i * 66 + 11
        if tone == "price":
            s.rect(bx, base - 200 * k, 44, 200 * k, fill=C["line"], stroke=C["line"], rx=2)
            s.rect(bx, base - 270 * k, 44, 70 * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
            s.text(bx + 22, base - 235 * k + 4, "+70", size=10, color="white", bold=True)
            top = base - 270 * k
        else:
            col = {"grey": C["line"], "green": C["green"], "red": C["red"], "blue": C["blue"]}[tone]
            top = base - (start + v) * k
            s.rect(bx, top, 44, v * k, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(bx + 22, top - 5, txt, size=10.5, bold=True, color="red" if tone == "red" else "fg")
        s.text(bx + 22, base + 13, lab, size=9.5, color="muted")
        if i < 3:
            s.line(bx + 44, base - (start + v) * k, bx + 66, base - (start + v) * k, color="muted", dash="2 2")
    s.line(30, base, 438, base, color="muted")
    s.line(331, base - 255 * k, 425, base - 255 * k, color="red", dash="3 2")
    s.text(437, base - 262 * k + 3, "−15", size=10.5, color="red", bold=True, anchor="start")
    rx = 466
    s.box(rx, 34, 158, 52, "50 + 20 − 15 = 55 M€", title="Sinergias netas", tone="blue", size=10.5, title_size=11)
    s.box(rx, 92, 158, 52, "35% × 200 = 70 M€", title="Prima pagada", tone="orange", size=10.5, title_size=11)
    s.box(rx, 150, 158, 52, "55 − 70 = **−15 M€** para los accionistas del comprador", title="Resultado", tone="red", size=10.5, title_size=11)
    s.box(rx, 208, 158, 52, "55 / 200 = **27,5%**", title="Prima máxima", tone="green", size=10.5, title_size=11)
    # franja de control
    s.text(20, 318, "Control según el %", size=10.5, bold=True, anchor="start")
    x0, w = 130, 490
    segs = [(0, 50, "control minoritario", "grey"), (50, 80, "control mayoritario", "blue"), (80, 100, "absoluto", "solid_blue")]
    for a, b, t, tone in segs:
        s.box(x0 + w * a / 100, 302, w * (b - a) / 100, 24, t, tone=tone, size=10, bold=True, rx=3)
    for v in (0, 50, 80, 100):
        s.text(x0 + w * v / 100, 342, "%d%%" % v, size=10, color="muted")
    return s.render()


def fig_ma_tree():
    s = Svg(640, 336, "El marco de fusiones y adquisiciones del autor: sinergias a la izquierda (costes, crecimiento, otras) y riesgos a la derecha (financieros, legales, competidores, operativos, cultura, tecnología), sobre el valor independiente.")
    s.box(20, 8, 290, 30, "Sinergias: lo que suma la operación (+)", tone="solid_green", bold=True, size=11.5)
    syn = [("Costes: economías de escala", "personal, edificios, transporte, distribución, producción, I+D; sistemas y back office"),
           ("Crecimiento: acceso", "patentes, tecnología y nuevos productos; canales de venta (vender las dos gamas en las dos redes de tiendas); clientes; talento; nuevos países"),
           ("Otras", "reputación, estabilidad, diversificación, nuevas capacidades")]
    for i, (t, d) in enumerate(syn):
        s.box(20, 48 + i * 76, 290, 68, d, title=t, tone="green", size=10, title_size=11)
    s.box(330, 8, 290, 30, "Riesgos: lo que puede salir mal (−)", tone="solid_red", bold=True, size=11.5)
    risks = [("Financieros", "precio pagado, financiación, errores al estimar flujos o sinergias, coste de oportunidad"),
             ("Legales", "autoridades de competencia, permisos en mercados regulados, patentes"),
             ("Competidores", "su reacción (bajadas de precio, captación de clientes); sustitutivos"),
             ("Operativos", "integrar sistemas, producción, logística e I+D"),
             ("Cultura y reputación", "motivación, salarios, nueva jerarquía, luchas de poder; clientes que se van; marca"),
             ("Tecnológicos", "viabilidad, escalabilidad, riesgo de imitación o sustitución")]
    for i, (t, d) in enumerate(risks):
        x = 330 + (i % 2) * 148
        y = 48 + (i // 2) * 76
        s.box(x, y, 142, 68, d, title=t, tone="red", size=9.5, title_size=10.5)
    s.box(20, 282, 600, 46, "**Primero, el valor independiente**: el mercado (fase, competidores, sustitutivos) y la empresa (cuota, resultados recientes, "
          "ingresos y estructura de costes). Las sinergias se suman a él; los riesgos se descuentan.", tone="grey", size=10.5)
    return s.render()


def mini_ma():
    s = Svg(200, 110, "Dos barras: sinergias netas que valen el 27,5% del valor de la empresa objetivo frente a una prima pagada del 35%; la diferencia destruye valor.")
    base = 92
    for x, v, lab, tone in [(18, 27.5, "sinergias", "green"), (78, 35, "prima", "orange")]:
        col = C[tone]
        s.rect(x, base - v * 2, 40, v * 2, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(x + 20, base - v * 2 - 4, _n(v, 1 if v % 1 else 0) + "%", size=9.5, bold=True)
        s.text(x + 20, base + 12, lab, size=9.5, color="muted")
    s.line(8, base, 126, base, color="muted")
    s.line(58, base - 55, 118, base - 55, color="red", dash="3 2")
    s.text(160, 36, "prima", size=9.5, color="red", bold=True)
    s.text(160, 48, "> sinergias", size=9.5, color="red", bold=True)
    s.text(160, 64, "= valor", size=9.5, color="red", bold=True)
    s.text(160, 76, "destruido", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.6 reestructuración y abandono
def fig_restr():
    s = Svg(640, 334, "Detonantes y causas a la izquierda; primero arreglar el negocio por dentro reestructurando activos, capital o gestión; si no basta, comparar las tres salidas: venta 40, cosecha con valor actual 34,4, liquidación 25; vender. Abajo: los descuentos de liquidación de Chevrolet y la venta de IBM a Lenovo.")
    s.box(20, 26, 160, 56, "pérdidas; sin sinergias con el resto del grupo", title="Detonantes", tone="red", size=10, title_size=11)
    s.box(20, 90, 160, 154, "dirección poco eficiente, exceso de crecimiento, estrategia competitiva inadecuada, altos costes, nuevos competidores, "
          "cambios estructurales de la demanda", title="Causas", tone="grey", size=10, title_size=11)
    s.arrow(182, 120, 206, 120, color="muted", sw=1.3)
    s.text(300, 18, "1. Arreglarlo por dentro", size=11.5, bold=True, color="blue")
    fixes = [("Activos", "vender activos improductivos"), ("Capital", "cambiar el mix de deuda y fondos propios"),
             ("Gestión", "nuevo equipo, estructura y líneas de reporte (Disney, 2023)")]
    for i, (t, d) in enumerate(fixes):
        s.box(210, 26 + i * 74, 180, 66, d, title=t, tone="blue", size=10, title_size=11)
    s.arrow(392, 120, 414, 120, color="red", sw=1.3, label="si no", lsize=10, loff=(0, -8))
    s.text(520, 18, "2. O salir: el mayor valor (M€)", size=11.5, bold=True, color="red")
    exits = [("Venta (OPV, a otra empresa, MBO)", 40.0, "green", "oferta de un comprador"),
             ("Cosecha", 34.4, "orange", "VA al 10% de 15, 12, 9 y 6"),
             ("Liquidación", 25.0, "grey", "vender los activos uno a uno")]
    for i, (t, v, tone, sub) in enumerate(exits):
        y = 34 + i * 50
        s.text(420, y, t, size=10.5, bold=True, anchor="start")
        col = C["line"] if tone == "grey" else C[tone]
        s.rect(420, y + 6, v * 4, 16, fill=col, stroke=col, rx=3, opacity=0.9)
        s.text(420 + v * 4 + 5, y + 18, _n(v), size=10.5, bold=True, anchor="start")
        s.text(420, y + 36, sub, size=9.5, color="muted", anchor="start")
    s.box(420, 188, 204, 56, "Vender: 40 > 34,4 > 25. Salir pronto: los compradores pagan antes de que el declive sea evidente.", tone="green", size=10.5)
    s.box(20, 258, 300, 68, "La cosecha en la práctica: antes de dejar Europa a finales de 2015, Chevrolet vendía un Aveo de 12.605 € de tarifa por "
          "8.605 € (−4.000 €, 32%).", tone="orange", size=10.5)
    s.box(326, 258, 298, 68, "La venta en la práctica: IBM vendió su negocio de PC a Lenovo en 2005 y se centró en servicios y consultoría.",
          tone="orange", size=10.5)
    return s.render()


def mini_restr():
    s = Svg(200, 110, "Un negocio con pérdidas se bifurca en dos opciones: arreglarlo (activos, capital, gestión) o abandonarlo (venta, cosecha, liquidación).")
    s.box(4, 38, 62, 34, "unidad con\npérdidas", tone="grey", size=9.5, rx=5, pad=2)
    s.box(96, 6, 100, 44, "activos; capital; gestión", title="Arreglar", tone="blue", size=9, title_size=10, rx=5, pad=3)
    s.box(96, 60, 100, 44, "venta; cosecha; liquidación", title="Salir", tone="red", size=9, title_size=10, rx=5, pad=3)
    s.arrow(67, 50, 94, 30, color="blue", sw=1.3)
    s.arrow(67, 62, 94, 80, color="red", sw=1.3)
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo
def fig_ansoff_calc():
    s = Svg(640, 300, "Brecha de crecimiento de ParqueSol: 80 hoy más 10 de penetración, 8 de desarrollo de productos y 12 de desarrollo de mercados "
                      "llegan a 110 frente a un objetivo de 120, una brecha de 10. Comprar boleras añadiría 15 de ingresos pero solo 3 de beneficio "
                      "por un precio de 90, una rentabilidad del 3,3%.")
    s.text(20, 18, "ParqueSol (ficticio): 80 M€ hoy, quiere 120 M€ en cuatro años (M€)", size=11.5, bold=True, anchor="start")
    base, k, slot, bw = 236, 1.45, 62, 38
    data = [("Hoy", "", 0, 80, "grey"), ("(a)", "penetración", 80, 10, "green"), ("(b)", "desarrollo\nproducto", 90, 8, "blue"),
            ("(c)", "desarrollo\nmercado", 98, 12, "blue"), ("Brecha", "", 110, 10, "red"), ("Meta", "", 0, 120, "dark")]
    for i, (lab, cell, start, v, tone) in enumerate(data):
        x = 24 + i * slot + (slot - bw) / 2
        c = {"grey": C["line"], "green": C["green"], "blue": C["blue"], "red": C["red"], "dark": C["fg"]}[tone]
        top = base - (start + v) * k
        s.rect(x, top, bw, v * k, fill=c, stroke=c, rx=2, opacity=0.55 if tone == "red" else 0.85, dash="3 2" if tone == "red" else False)
        s.text(x + bw / 2, top - 5, ("+%d" % v) if lab.startswith("(") else "%d" % v, size=10.5, bold=True,
               color="red" if tone == "red" else "fg")
        s.text(x + bw / 2, base + 14, lab, size=10, bold=True, color="red" if tone == "red" else "fg")
        if cell:
            s.text(x + bw / 2, base + 26, cell, size=9.5, color=tone, lh=1.15)
        if i < len(data) - 1:
            s.line(x + bw, top, x + slot, top, color="muted", dash="2 2")
    s.line(24, base, 24 + 6 * slot, base, color="muted")
    s.text(20, 288, "80 + 10 + 8 + 12 = 110 M€: faltan 10 M€ para el objetivo", size=10.5, bold=True, color="red", anchor="start")
    rx, rw = 410, 218
    s.box(rx, 34, rw, 76, "Cierra la brecha (110 + 15 = 125), pero 15 × 20% de margen = **3 M€** de beneficio al año, por un precio de 90 M€",
          title="Opción (d): comprar boleras, +15 M€", tone="orange", size=10, title_size=10.5, align="start")
    s.box(rx, 118, rw, 58, "3 / 90 = **3,3%** al año, en la celda de más riesgo (diversificación no relacionada)", title="Rentabilidad sobre el precio",
          tone="red", size=10, title_size=10.5, align="start")
    s.box(rx, 184, rw, 92, "Hacer (a), (b) y (c) en ese orden. Después, bajar el objetivo a unos 110 M€ o buscar un movimiento relacionado que use "
          "los personajes (licencias) en lugar de las boleras.", title="Recomendación", tone="green", size=10, title_size=10.5,
          align="start")
    return s.render()


def fig_ansoff_levers():
    s = Svg(640, 300, "Las palancas dentro de cada celda de Ansoff: penetración, desarrollo de productos, desarrollo de mercados y diversificación, "
                      "con los movimientos de Disney, y el riesgo creciente de izquierda a derecha.")
    cols = [("1. Penetración en el mercado", "mismo producto, mismo mercado", "green",
             ["atraer a quien nunca compró la categoría", "quitar clientes a los rivales", "más visitas y más gasto por visitante (parques Disney)",
              "comprar un rival para quedarse con sus clientes"]),
            ("2. Desarrollo de productos", "producto nuevo, mismo mercado", "blue",
             ["mejorar el producto tradicional", "ampliar la gama", "productos nuevos para las mismas familias: Disney+ (2019)"]),
            ("3. Desarrollo de mercados", "mismo producto, mercado nuevo", "blue",
             ["nuevos segmentos: tipo de cliente, renta", "nuevos canales y nuevos usos", "nuevas regiones: Tokio, París, Hong Kong, Shanghái"]),
            ("4. Diversificación", "producto nuevo, mercado nuevo", "orange",
             ["relacionada: comparte un recurso (7.3.1)", "no relacionada: solo la une el centro corporativo", "normalmente por adquisición o alianza (7.4.1)",
              "Disney Cruise Line (1998)"])]
    for i, (t, sub, tone, levers) in enumerate(cols):
        x = 20 + i * 152
        s.box(x, 12, 144, 58, sub, title=t, tone="solid_" + tone if tone != "blue" else "solid_blue", size=9.5, title_size=10.5)
        for j, lv in enumerate(levers):
            s.box(x, 76 + j * 44, 144, 40, lv, tone=tone, size=10)
    s.arrow(20, 274, 620, 274, color="orange", sw=1.4, label="el riesgo y las capacidades nuevas crecen de la celda 1 a la 4",
            lsize=10.5, lcolor="orange", loff=(0, -7))
    s.text(320, 294, "Ansoff dice dónde crecer; el método (crear, aliarse o comprar) es otra decisión", size=9.5, color="muted", italic=True)
    return s.render()


def fig_integration_calc():
    s = Svg(640, 322, "Fabricar o comprar 50.000 bisagras: comprar cuesta 100 más 30 de costes de transacción más 20 de entregas tardías, 150 en total; "
                      "fabricar cuesta 60 de máquinas, 55 de materiales y mano de obra y 15 de coordinación, 130. Derecha: las rectas de coste según "
                      "el volumen se cruzan en unas 27.800 bisagras.")
    s.text(160, 18, "50.000 bisagras al año (miles de €)", size=11.5, bold=True)
    base, k = 262, 1.2
    stacks = [(30, "Comprar", [("2,00 € × 50.000 = 100", 100, C["line"], "fg"), ("búsqueda, control 30", 30, C["orange"], "#ffffff"),
                               ("entregas tardías 20", 20, C["orange"], "#ffffff")], "150: 3,00 € cada una"),
              (170, "Fabricar", [("máquinas 60", 60, C["light"], "fg"), ("material, personal 55", 55, C["line"], "fg"),
                                 ("coordinación 15", 15, C["purple"], "#ffffff")], "130: 2,60 € cada una")]
    for x, lab, segs, tot in stacks:
        y = base
        for t, v, c, tc in segs:
            s.rect(x, y - v * k, 118, v * k, fill=c, stroke="#ffffff", rx=2, sw=1.5, opacity=0.9 if tc == "#ffffff" else None)
            s.text(x + 59, y - v * k / 2 + 3.5, t, size=9.5, color=tc, bold=tc == "#ffffff")
            y -= v * k
        s.text(x + 59, y - 6, tot, size=10.5, bold=True)
        s.text(x + 59, base + 15, lab, size=11, bold=True)
    s.line(24, base, 294, base, color="muted")
    s.box(30, 286, 264, 28, "Fabricar ahorra 150 − 130 = **20.000 €** (13%)", tone="green", size=10.5)
    # gráfico del punto de cruce
    X0, X1, Y0 = 356, 608, 262
    s.text(482, 18, "Coste según volumen: dónde se cruzan", size=11.5, bold=True)

    def px(q):
        return X0 + (X1 - X0) * q / 60

    def py(v):
        return Y0 - v * 1.1
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y0, X0, py(180), color="muted")
    for q in (0, 20, 40, 60):
        s.text(px(q), Y0 + 14, _n(q * 1000, 0), size=9.5, color="muted")
    for v in (50, 100, 150):
        s.text(X0 - 5, py(v) + 3, str(v), size=9.5, color="muted", anchor="end")
        s.line(X0, py(v), X1, py(v), color="light", sw=0.8)
    s.text(482, Y0 + 30, "bisagras al año", size=10, color="muted")
    s.line(px(0), py(50), px(60), py(170), color="orange", sw=2)
    s.line(px(0), py(75), px(60), py(141), color="purple", sw=2)
    s.text(px(60) - 4, py(170) - 8, "Comprar = 50 + 2,00 × q", size=10, color="orange", bold=True, anchor="end")
    s.text(px(60) - 4, 158, "Fabricar = 75 + 1,10 × q", size=10, color="purple", bold=True, anchor="end")
    qx = 25 / 0.9
    s.line(px(qx), py(50 + 2 * qx), px(qx), Y0, color="muted", dash="3 2")
    s.circle(px(qx), py(50 + 2 * qx), 4, tone="solid_dark")
    s.text(px(qx) - 8, py(50 + 2 * qx) - 10, "27.800", size=10, bold=True, anchor="end")
    s.text(px(13), Y0 - 10, "comprar sale más barato", size=9.5, color="orange", italic=True)
    s.text(px(46), Y0 - 10, "fabricar sale más barato", size=9.5, color="purple", italic=True)
    s.circle(px(50), py(150), 3.5, tone="solid_orange")
    s.circle(px(50), py(130), 3.5, tone="purple", fill=C["purple"])
    s.text(482, 306, "Con 30.000: comprar 110, fabricar 108, casi igual", size=10, color="fg")
    return s.render()


def fig_integration_boundaries():
    s = Svg(640, 296, "Dónde ponen sus límites tres empresas del curso: Inditex mantiene dentro el diseño, gran parte de la producción, la logística y sus "
                      "tiendas; McDonald's compra la carne y franquicia la mayoría de los restaurantes; Disney pasó de licenciar películas a "
                      "Netflix a su propio Disney+.")
    W, G, X = 112, 20, 112

    def row(y, items, h=44):
        xs = []
        for i, (t, tone) in enumerate(items):
            x = X + i * (W + G)
            s.box(x, y, W, h, t, tone=tone, size=10)
            xs.append(x)
            if i:
                s.arrow(x - G + 1, y + h / 2, x - 1, y + h / 2, color="muted", sw=1.3)
        return xs
    s.text(14, 50, "Inditex", size=11.5, bold=True, anchor="start")
    row(28, [("Diseño", "solid_blue"), ("Gran parte de la producción", "solid_blue"), ("Logística", "solid_blue"), ("Tiendas propias", "solid_blue")])
    s.text(X, 88, "por qué: velocidad del diseño a la tienda (respuesta rápida, 4.2.1)", size=10, color="blue", italic=True, anchor="start")
    s.text(14, 130, "McDonald's", size=11.5, bold=True, anchor="start")
    row(108, [("Carne: comprada a muchos proveedores", "dashed"), ("Restaurantes: cerca del 95% franquiciados", "purple"), ("Marca, formato y menú", "solid_blue")])
    s.text(X, 168, "por qué: la carne es un input estándar (Ct bajo); los franquiciados aportan capital", size=10, color="blue", italic=True, anchor="start")
    s.text(14, 214, "Disney", size=11.5, bold=True, anchor="start")
    s.box(X, 188, W, 66, "Estudios: películas y series", tone="solid_blue", size=10)
    x2 = X + W + G
    s.box(x2, 188, W, 30, "hasta 2017: licencias a Netflix", tone="dashed", size=9.5)
    s.box(x2, 224, W, 30, "2019: Disney+", tone="solid_blue", size=10)
    s.arrow(X + W + 1, 203, x2 - 1, 203, color="muted", sw=1.3, dash=True)
    s.arrow(X + W + 1, 239, x2 - 1, 239, color="blue", sw=1.3)
    s.box(x2 + W + G, 188, 2 * W + G, 66, "**Integración hacia delante**: Disney es ahora dueña de la relación con el espectador y de sus datos", tone="green", size=10)
    s.legend(X, 282, [("solid_blue", "dentro de la empresa"), ("purple", "contrato (franquicia)"), ("dashed", "comprado en el mercado")], size=10)
    return s.render()


def fig_divers_tests():
    s = Svg(640, 274, "Tres pruebas para entrar en un negocio que vale 40 por sí solo: el sector rinde un 12% frente a un coste de capital del 9%; "
                      "el precio de 48 lleva una prima de 8; las actividades compartidas añaden sinergias por 10. Valor creado 40 + 10 − 48 = +2.")
    s.text(320, 18, "Un grupo estudia comprar un negocio que vale 40 M€ por sí solo (ficticio, M€)", size=11.5, bold=True)
    tests = [("1. Atractivo", "¿Merece la pena el sector? Rentabilidad del capital del 12% frente a un coste de capital del 9% (cinco fuerzas, 3.3.1)",
              "la supera", "green"),
             ("2. Coste de entrada", "¿Entrar cuesta menos de lo que crea? Precio de 48 M€ por 40 M€ de valor independiente: prima de 8 (20%)",
              "ojo: −8", "orange"),
             ("3. Mejor dentro", "¿Vale más dentro del grupo? Un canal compartido ahorra 0,6 M€ y suma 0,4 M€ al año: 1,0 / 0,10 = 10 M€",
              "la supera: +10", "green")]
    for i, (t, d, verdict, tone) in enumerate(tests):
        x = 20 + i * 206
        s.box(x, 32, 188, 108, d, title=t, tone="blue", size=10, title_size=11, align="start", valign="top")
        s.pill(x + 94, 112, verdict, tone=tone, size=10, anchor="middle")
        s.arrow(x + 94, 141, x + 94, 169, color="muted", sw=1.3)
    s.box(20, 170, 600, 50, "Valor creado = independiente 40 + sinergias 10 − precio 48 = **+2 M€**. Supera la prueba por poco: cualquier precio por encima "
          "de 50 M€ destruye valor.", tone="green", size=10.5)
    s.text(20, 244, "Las pruebas 2 y 3 juntas son el puente de sinergias (7.5.1): prima frente a sinergias netas.", size=10, color="muted", anchor="start")
    s.text(20, 262, "Diversificar porque sobra caja, o por prestigio, no supera la prueba 3.", size=10, color="muted", anchor="start")
    return s.render()


def fig_divers_bcg():
    s = Svg(640, 300, "Gestión de la cartera por un centro corporativo no relacionado sobre una matriz BCG: la vaca lechera A genera 30, el centro da 10 a la "
                      "estrella B y 12 al dilema C y se queda 8; el perro D se vende.")
    X0, Y0, W, H = 78, 28, 300, 224
    mx, my = X0 + W / 2, Y0 + H / 2
    s.line(X0, Y0, X0 + W, Y0, color="line")
    s.line(X0, Y0 + H, X0 + W, Y0 + H, color="line")
    s.line(X0, Y0, X0, Y0 + H, color="line")
    s.line(X0 + W, Y0, X0 + W, Y0 + H, color="line")
    s.line(mx, Y0, mx, Y0 + H, color="line", dash="4 3")
    s.line(X0, my, X0 + W, my, color="line", dash="4 3")
    s.text(X0 + 8, Y0 + 16, "Estrellas", size=10.5, bold=True, color="muted", anchor="start")
    s.text(X0 + W - 8, Y0 + 16, "Dilemas", size=10.5, bold=True, color="muted", anchor="end")
    s.text(X0 + 8, Y0 + H - 8, "Vacas lecheras", size=10.5, bold=True, color="muted", anchor="start")
    s.text(X0 + W - 8, Y0 + H - 8, "Perros", size=10.5, bold=True, color="muted", anchor="end")
    s.text(X0 + W / 4, Y0 + H + 15, "alta", size=10, color="muted")
    s.text(X0 + 3 * W / 4, Y0 + H + 15, "baja", size=10, color="muted")
    s.text(mx, Y0 + H + 32, "Cuota de mercado relativa", size=11, bold=True)
    s.vtext(X0 - 16, Y0 + H / 4, "alto", size=10, color="muted", bold=False)
    s.vtext(X0 - 16, Y0 + 3 * H / 4, "bajo", size=10, color="muted", bold=False)
    s.vtext(X0 - 34, my, "Crecimiento del mercado", size=11)
    A, B, Cq, D = (150, 196, 30), (150, 82, 22), (300, 84, 17), (306, 196, 15)
    s.circle(A[0], A[1], A[2], tone="solid_green", text="A", size=12, bold=True)
    s.circle(B[0], B[1], B[2], tone="solid_blue", text="B", size=12, bold=True)
    s.circle(Cq[0], Cq[1], Cq[2], tone="orange", text="C", size=12, bold=True)
    s.circle(D[0], D[1], D[2], tone="grey", text="D", size=11, bold=True)
    s.arrow(A[0], A[1] - A[2] - 1, B[0], B[1] + B[2] + 1, color="green", sw=1.8)
    s.text(A[0] - 8, 137, "10 M€", size=10.5, bold=True, color="green", anchor="end")
    dx, dy = Cq[0] - A[0], Cq[1] - A[1]
    L = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / L, dy / L
    s.arrow(A[0] + ux * (A[2] + 1), A[1] + uy * (A[2] + 1), Cq[0] - ux * (Cq[2] + 1), Cq[1] - uy * (Cq[2] + 1), color="green", sw=1.8)
    s.text(248, 150, "12 M€", size=10.5, bold=True, color="green", anchor="start")
    s.arrow(D[0] + D[2] + 1, D[1], 372, D[1], color="red", sw=1.4, dash=True)
    s.text(344, 184, "vender", size=10, bold=True, color="red")
    rx, rw = 404, 224
    s.text(rx, 30, "La caja que reparte el centro (M€, ficticio)", size=11, bold=True, anchor="start")
    items = [("A, vaca lechera", "genera **+30**: mercado maduro, cuota alta", "green"),
             ("B, estrella", "recibe **10** para mantener su cuota mientras crece el mercado", "blue"),
             ("C, dilema", "recibe **12** para ganar cuota, o acabará siendo un perro", "orange"),
             ("D, perro", "se vende o se cosecha (7.6.1); el centro se queda **8**", "grey")]
    for i, (t, d, tone) in enumerate(items):
        s.box(rx, 42 + i * 56, rw, 50, d, title=t, tone=tone, size=10, title_size=10.5, align="start")
    return s.render()


def fig_modes_calc():
    s = Svg(640, 320, "PagoYa entra en México: crear cuesta 25 por 8 al año desde el año 4, VAN 35,1; una joint venture 50/50 cuesta 10 por 6 al "
                      "año desde el año 2, VAN 44,5; comprar cuesta 70 por 10 al año desde el año 1, VAN 30,0. Tasa de descuento del 10%.")
    s.text(20, 18, "PagoYa (fintech ficticia) entra en México: M€, descuento al 10%, beneficios perpetuos", size=11.5, bold=True, anchor="start")
    heads = [("Crear", "blue"), ("Joint venture 50/50", "purple"), ("Comprar una fintech local", "orange")]
    xs = [150, 310, 470]
    for (t, tone), x in zip(heads, xs):
        s.box(x, 30, 154, 28, t, tone="solid_" + tone if tone != "purple" else "purple", size=11, bold=True)
    rows = [("Pago hoy", ["25 M€", "10 M€", "70 M€"]),
            ("Beneficio para PagoYa", ["8 M€ al año desde el año 4", "la mitad de 12 M€ = 6 M€ al año desde el año 2", "10 M€ al año desde el año 1"]),
            ("Valor al empezar los beneficios", ["8 / 0,10 = 80 en el año 3", "6 / 0,10 = 60 en el año 1", "10 / 0,10 = 100 hoy"]),
            ("Descontado a hoy", ["80 / 1,1³ = 60,1", "60 / 1,1 = 54,5", "100"])]
    for i, (lab, cells) in enumerate(rows):
        y = 64 + i * 41
        s.box(20, y, 124, 36, lab, tone="grey", size=10, bold=True)
        for x, t in zip(xs, cells):
            s.box(x, y, 154, 36, t, tone="white", size=10)
    y = 64 + 4 * 41
    s.box(20, y, 124, 36, "VAN", tone="grey", size=11, bold=True)
    for x, t, tone in zip(xs, ["60,1 − 25 = **35,1 M€**", "54,5 − 10 = **44,5 M€**", "100 − 70 = **30,0 M€**"], ["grey", "green", "grey"]):
        s.box(x, y, 154, 36, t, tone=tone, size=10.5)
    s.box(20, 272, 604, 42, "**Joint venture**: el mayor valor, rápida y reversible, y el banco aporta licencias y clientes. Pactar una "
          "opción de compra sobre la mitad del socio para más adelante.", tone="green", size=10, align="start")
    return s.render()


def fig_modes_disney():
    s = Svg(640, 270, "Cronología de los parques de Disney y de cómo entró en cada uno: los parques de EE. UU., construidos por la propia empresa; Tokio 1983 por licencia; París "
                      "1992 con accionistas externos, 100% propio desde 2017; Hong Kong 2005 y Shanghái 2016 como joint ventures.")
    Y = 136

    def px(yr):
        return 40 + (yr - 1950) * 8.1
    s.line(px(1950), Y, px(2020), Y, color="muted", sw=1.4)
    for yr in (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=9.5, color="muted")
    ev = [(1955, 96, "up", "Parques de EE. UU. (1955, 1971)", "construidos por Disney", "solid_blue"),
          (1983, 296, "down", "Tokio 1983", "licencia: una empresa japonesa es la dueña y paga royalties", "purple"),
          (1992, 360, "up", "París 1992", "abrió con accionistas externos", "grey"),
          (2005, 440, "down", "Hong Kong 2005", "joint venture con el Gobierno de Hong Kong", "purple"),
          (2016, 556, "up", "Shanghái 2016", "joint venture con un grupo estatal de Shanghái", "purple"),
          (2017, 572, "down", "París 2017", "Disney compra al resto: 100% propio", "orange")]
    dot = {"solid_blue": C["blue"], "purple": C["purple"], "grey": C["muted"], "orange": C["orange"]}
    for yr, cx, side, t, d, tone in ev:
        x, w, bh = px(yr), 122, 62
        bx = min(max(cx - w / 2, 8), 632 - w)
        by = 30 if side == "up" else 176
        y_axis, y_box = (Y - 5, by + bh + 1) if side == "up" else (Y + 5, by - 1)
        if bx + 6 < x < bx + w - 6:     # guía recta
            s.line(x, y_axis, x, y_box, color="muted", dash="2 2")
        else:                            # guía en codo hasta el centro del recuadro
            y_mid = (y_axis + y_box) / 2
            s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (x, y_axis, x, y_mid, bx + w / 2, y_mid, bx + w / 2, y_box),
                   color="muted", dash="2 2")
        s.circle(x, Y, 4, tone="grey", fill=dot[tone], stroke=dot[tone])
        s.box(bx, by, w, bh, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.legend(14, 262, [("solid_blue", "crear"), ("purple", "aliarse (licencia, JV)"), ("orange", "comprar"), ("grey", "sociedad cotizada")], size=10)
    return s.render()


def fig_ma_calc():
    s = Svg(640, 314, "Oferta de BuyCo por TargetCo: valor independiente 1.000, prima 300, sinergias netas 130, así que la operación destruye 170. "
                      "El precio máximo es 22,60 por acción frente a una oferta de 26.")
    s.text(20, 18, "BuyCo ofrece 26 € por acción de TargetCo: cotiza a 20 €, 50 M de acciones (ficticio)", size=11.5, bold=True, anchor="start")
    steps = [("1. Valor independiente", "20 € × 50 M de acciones = **1.000 M€**", "grey"),
             ("2. Prima ofrecida", "(26 − 20) / 20 = 30% de 1.000 = **300 M€**", "orange"),
             ("3. Sinergias netas", "12 / 0,10 + 4 / 0,10 − 30 = 120 + 40 − 30 = **130 M€**", "green"),
             ("4. Resultado para BuyCo", "130 − 300 = **−170 M€**: la operación destruye valor", "red")]
    for i, (t, d, tone) in enumerate(steps):
        s.box(20, 32 + i * 62, 318, 54, d, title=t, tone=tone, size=10.5, title_size=11, align="start")
    # escala de precios
    def py(p):
        return 244 - (p - 19.8) * 28
    bx = 452
    s.text(540, 34, "Precio por acción", size=11, bold=True)
    s.rect(bx, py(22.6), 34, py(20) - py(22.6), fill=C["green"], stroke=C["green"], rx=2, opacity=0.8)
    s.rect(bx, py(26), 34, py(22.6) - py(26), fill=C["red"], stroke=C["red"], rx=2, opacity=0.75)
    for p, num, lab, c in [(20, "20,00 €", "cotización", "fg"), (22.6, "22,60 €", "precio máximo", "green"), (26, "26,00 €", "oferta", "red")]:
        s.line(bx - 26, py(p), bx, py(p), color="muted")
        s.text(bx - 30, py(p) + 4, num, size=10.5, bold=True, color=c, anchor="end")
        s.text(bx - 30, py(p) + 17, lab, size=9.5, color="muted", anchor="end")
    s.text(bx + 42, (py(20) + py(22.6)) / 2 - 2, "+13% = 130 / 1.000:", size=10, color="green", bold=True, anchor="start")
    s.text(bx + 42, (py(20) + py(22.6)) / 2 + 11, "el techo de las sinergias", size=10, color="green", anchor="start")
    s.text(bx + 42, (py(22.6) + py(26)) / 2 - 2, "3,40 € × 50 M acciones", size=10, color="red", bold=True, anchor="start")
    s.text(bx + 42, (py(22.6) + py(26)) / 2 + 11, "= 170 M€ de más", size=10, color="red", anchor="start")
    s.box(360, 268, 268, 40, "Con el 60% de las acciones BuyCo tiene **control mayoritario** (50 a 80%), no absoluto.", tone="blue", size=10, align="start")
    return s.render()


def fig_ma_types():
    s = Svg(640, 300, "Tres tipos de fusión: natural, en la que A y B forman una nueva empresa C; por absorción, en la que A absorbe a B; de escisión, "
                      "en la que A segrega una unidad que se fusiona con B. Abajo: cómo se pagan las operaciones y los instrumentos para sociedades cotizadas.")
    panels = [("Fusión natural", "A y B desaparecen en una nueva empresa C"),
              ("Fusión por absorción", "B es absorbida y desaparece; A sobrevive"),
              ("Fusión de escisión", "A segrega la unidad a, que se fusiona con B")]
    for i, (t, d) in enumerate(panels):
        x0 = 14 + i * 208
        s.text(x0 + 100, 18, t, size=11, bold=True)
        s.box(x0 + 8, 30, 70, 32, "A", tone="blue", size=12, bold=True)
        s.box(x0 + 122, 30, 70, 32, "B", tone="orange", size=12, bold=True)
        if i == 0:
            s.box(x0 + 50, 112, 100, 36, "C (nueva)", tone="solid_green", size=11.5, bold=True)
            s.arrow(x0 + 43, 63, x0 + 80, 111, color="muted", sw=1.3)
            s.arrow(x0 + 157, 63, x0 + 120, 111, color="muted", sw=1.3)
        elif i == 1:
            s.box(x0 + 50, 112, 100, 36, "A (mayor)", tone="solid_blue", size=11.5, bold=True)
            s.arrow(x0 + 43, 63, x0 + 80, 111, color="muted", sw=1.3)
            s.arrow(x0 + 157, 63, x0 + 120, 111, color="muted", sw=1.3)
        else:
            s.box(x0 + 8, 112, 70, 36, "A (menor)", tone="blue", size=10.5, bold=True)
            s.box(x0 + 102, 112, 90, 36, "B + unidad a", tone="solid_orange", size=10.5, bold=True)
            s.arrow(x0 + 43, 63, x0 + 43, 111, color="muted", sw=1.3)
            s.arrow(x0 + 157, 63, x0 + 157, 111, color="muted", sw=1.3)
            s.arrow(x0 + 79, 56, x0 + 101, 116, color="orange", sw=1.3, dash=True)
            s.text(x0 + 100, 76, "unidad a", size=9.5, color="orange", bold=True, anchor="start")
        s.text(x0 + 100, 168, d, size=9.5, color="muted")
    s.line(14, 184, 626, 184, color="light")
    s.text(20, 204, "Cómo se paga y se lanza una adquisición", size=11, bold=True, anchor="start")
    s.box(20, 214, 196, 72, "en efectivo, con deuda (préstamos sobre la empresa comprada) o con acciones del comprador", title="Pago", tone="grey", size=10, title_size=10.5)
    s.box(222, 214, 196, 72, "una OPA a todos los accionistas de una empresa cotizada: la OPA de Orange sobre Jazztel", title="Empresa cotizada", tone="grey",
          size=10, title_size=10.5)
    s.box(424, 214, 202, 72, "menos del 50%, minoritario; del 50 al 80%, mayoritario; más del 80%, absoluto; vender acciones al público es una OPV",
          title="Control según participación", tone="grey", size=10, title_size=10.5)
    return s.render()


def fig_restr_calc():
    s = Svg(640, 300, "Una división sin beneficio: cosecharla da 8, 6 y 4 más 2 de los activos en tres años, un valor actual de "
                      "16,7 al 10%; un rival ofrece 18; liquidar hoy da 12. Vender.")
    s.text(170, 18, "Cosecha: caja por año y su valor actual (M€)", size=11.5, bold=True)
    base, k = 150, 11
    cols = [("Año 1", 8, 0, "÷ 1,1", "7,27"), ("Año 2", 6, 0, "÷ 1,1²", "4,96"), ("Año 3", 4, 2, "÷ 1,1³", "4,51")]
    for i, (yr, cash, assets, f, pv) in enumerate(cols):
        x = 50 + i * 96
        s.rect(x, base - cash * k, 56, cash * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.85)
        if assets:
            s.rect(x, base - (cash + assets) * k, 56, assets * k, fill=C["line"], stroke=C["line"], rx=2)
            s.text(x + 28, base - (cash + assets / 2) * k + 4, "activos 2", size=9.5, color="fg")
        s.text(x + 28, base - (cash + assets) * k - 6, ("%d + %d" % (cash, assets)) if assets else str(cash), size=11, bold=True)
        s.text(x + 28, base + 15, yr, size=10.5, color="muted")
        s.text(x + 28, base + 34, f, size=10.5, color="fg")
        s.box(x - 4, base + 42, 64, 26, pv, tone="orange", size=11, bold=True)
    s.line(36, base, 306, base, color="muted")
    s.box(36, 232, 270, 50, "VA = 7,27 + 4,96 + 4,51 = **16,7 M€**", tone="orange", size=11)
    s.text(36, 296, "cosecha = no invertir, precios agresivos, sacar la caja, cerrar", size=9.5, color="muted", anchor="start")
    # comparación
    rx = 340
    s.text(rx + 144, 18, "Comparar las opciones (M€)", size=11.5, bold=True)
    s.hbars(rx, 34, 288, [("Venta a un rival", 18.0, "green"), ("Cosecha", 16.7, "orange"), ("Liquidación", 12.0, "grey")],
            bar_h=22, gap=10, label_w=104, fmt=_F(1), size=10.5)
    s.box(rx, 136, 288, 56, "**Vender**: 18 > 16,7 > 12, pero solo 1,3 M€ por encima de la cosecha: un pequeño error en las estimaciones cambia la respuesta.",
          tone="green", size=10, align="start")
    s.box(rx, 200, 288, 56, "Mantenerla no es una opción: necesita **5 M€ al año** de inversión y no da beneficio operativo.",
          tone="red", size=10, align="start")
    s.text(rx, 280, "Antes, revisar la causa: si es mala gestión, arreglarla", size=9.5, color="muted", anchor="start")
    s.text(rx, 293, "por dentro puede valer más que cualquier salida.", size=9.5, color="muted", anchor="start")
    return s.render()


def fig_restr_causes():
    s = Svg(640, 300, "Seis causas de un negocio con pérdidas y su remedio: la dirección poco eficiente, el exceso de crecimiento, la estrategia "
                      "inadecuada y los altos costes suelen arreglarse por dentro; los nuevos competidores y una caída estructural de la demanda suelen llevar al abandono.")
    s.text(20, 18, "Causa de las pérdidas", size=11, bold=True, anchor="start")
    s.text(268, 18, "Remedio", size=11, bold=True, anchor="start")
    rows = [("Dirección poco eficiente", "Gestión: nuevo equipo, estructura y líneas de reporte", "blue"),
            ("Exceso de crecimiento", "Capital: deuda o fondos propios nuevos; vender activos no esenciales", "blue"),
            ("Estrategia competitiva inadecuada", "Gestión, con una nueva estrategia genérica (6.1.1)", "blue"),
            ("Altos costes", "Activos: vender los improductivos y recortar la base de costes", "blue"),
            ("Nuevos competidores con ventaja", "Salir vendiendo mientras aún paguen", "red"),
            ("Caída estructural de la demanda", "Cosechar o vender: la fase de declive (6.6.1)", "red")]
    for i, (cause, remedy, tone) in enumerate(rows):
        y = 28 + i * 40 + (14 if i >= 4 else 0)
        s.box(20, y, 210, 32, cause, tone="grey", size=10.5)
        s.arrow(231, y + 16, 267, y + 16, color=tone, sw=1.4)
        s.box(268, y, 230, 32, remedy, tone=tone, size=10)
    s.line(510, 28, 510, 180, color="blue", sw=2)
    s.text(522, 92, "Arreglar dentro", size=11, bold=True, color="blue", anchor="start")
    s.text(522, 108, "activos, capital,", size=10, color="blue", anchor="start")
    s.text(522, 121, "gestión", size=10, color="blue", anchor="start")
    s.line(510, 202, 510, 274, color="red", sw=2)
    s.text(522, 228, "Salir", size=11, bold=True, color="red", anchor="start")
    s.text(522, 244, "venta, cosecha,", size=10, color="red", anchor="start")
    s.text(522, 257, "liquidación", size=10, color="red", anchor="start")
    s.text(20, 294, "En el curso: las cuatro primeras suelen arreglarse por dentro; las dos últimas, a menudo no.", size=10, color="muted", anchor="start")
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="Dónde crecer: la matriz producto-mercado de Ansoff",
        lead="El crecimiento va en cuatro direcciones según el producto y el mercado sean nuevos o no; el riesgo crece a medida que la empresa se aleja de lo que conoce.",
        mini=mini_ansoff(),
        gl="Producto actual o nuevo × mercado actual o nuevo: el riesgo crece cuanto más se aleja la empresa de lo que conoce.",
        steps=[dict(
            id="u7-ansoff",
            title="Cuatro direcciones de crecimiento y la brecha de crecimiento",
            kp="La matriz de Ansoff (matriz producto-mercado) cruza <b>productos existentes o nuevos</b> con <b>mercados existentes o nuevos</b>. Tres "
               "celdas son de expansión: <b>penetración en el mercado</b>, <b>desarrollo de productos</b> y <b>desarrollo de mercados</b>; la cuarta, "
               "la <b>diversificación</b>, supone productos nuevos para mercados nuevos. El riesgo y la necesidad de capacidades nuevas crecen al "
               "alejarse de la celda 1.",
            fig=fig_ansoff(),
            ft="Las cuatro direcciones de Ansoff y la brecha de crecimiento",
            side=["Lee la matriz de la celda 1 a la 4: cada paso que se aleja del producto y el mercado actuales exige más capacidades nuevas y conlleva más riesgo.",
                  "La cascada mide cada celda; lo que las tres celdas de expansión dejan sin cubrir es la brecha para la diversificación o las fusiones y adquisiciones (7.3.1, 7.5.1)."],
            figs=[dict(t="El cálculo: cerrar la brecha de crecimiento de ParqueSol", fig=fig_ansoff_calc(),
                       cap="Ejemplo resuelto 1 de esta unidad: clasificar cada opción, sumar lo que aporta y juzgar la que cierra la brecha por su rentabilidad, no por sus ingresos.",
                       side=["El mismo puente que la diapositiva principal: hoy más cada celda de Ansoff da el punto de llegada; el resto es la brecha.",
                             "Juzga la opción que cierra la brecha por el beneficio por euro pagado: 3 / 90 = 3,3%, muy por debajo de cualquier coste de capital (VAN, 5.4.1)."]),
                  dict(t="Dentro de cada celda de Ansoff: las palancas del crecimiento", fig=fig_ansoff_levers(),
                       cap="Las palancas del curso para cada dirección, con los movimientos de Disney cuando los hay.",
                       side=["Cada columna es una celda; los recuadros son las palancas que la hacen realidad. Úsalas para nombrar la opción que describe el caso.",
                             "Comprar un rival para quedarse con sus clientes sigue siendo penetración: el método (7.4.1) no cambia la celda."])],
            cap="Izquierda: las cuatro direcciones con los movimientos de Disney. Derecha: la brecha de crecimiento; lo que aportan las tres celdas de expansión se queda a 8 M€ del objetivo.",
            how=[
                "La <b>penetración</b> vende más de lo mismo en el mismo mercado: atraer a quien nunca compró la categoría, quitar clientes a los rivales, "
                "aprovechar una ventaja en costes o comprar un rival para quedarse con su cartera de clientes. El <b>desarrollo de productos</b> lanza "
                "productos nuevos o mejorados para los clientes actuales (innovación tecnológica, una gama más amplia). El <b>desarrollo de mercados</b> "
                "lleva los productos actuales a nuevos segmentos (otros tipos de cliente, rentas o canales), nuevos usos o nuevas regiones. La "
                "<b>diversificación</b> cambia las dos cosas y se trata en 7.3.1.",
                "Disney ha usado las cuatro: más visitantes y más gasto por visitante en sus parques (penetración); nuevas películas y, en 2019, Disney+ "
                "para las mismas familias (desarrollo de productos); la fórmula del parque en el extranjero, Tokio 1983, París 1992, Hong Kong 2005 y "
                "Shanghái 2016 (desarrollo de mercados); y negocios nuevos como Disney Cruise Line en 1998 (diversificación, relacionada a través de los personajes).",
                "Úsala con números mediante la <b>brecha de crecimiento</b> (figura, derecha). Una empresa con 100 M€ de ingresos quiere 150 M€ en tres años. "
                "La penetración aporta 15 M€, el desarrollo de productos 12 M€ y el desarrollo de mercados 15 M€: 100 + 15 + 12 + 15 = 142 M€. Los 8 M€ que "
                "faltan exigen un movimiento con más riesgo, diversificación o una adquisición, o bajar el objetivo.",
                "En el examen, clasifica en una celda cada opción que ofrece el caso, mide lo que aporta con los datos de los anexos y propón un orden: "
                "primero el crecimiento más barato y con menos riesgo. Después di cómo (crear, aliarse o comprar, 7.4.1).",
            ],
            trap="Ansoff dice <b>dónde</b> crecer, no <b>cómo</b>: el mismo desarrollo de mercados puede ser orgánico, una alianza o una adquisición. Y un "
                 "país nuevo con el mismo producto es desarrollo de mercados, no diversificación.",
            more='<div class="tbl"><table><thead><tr><th>Celda</th><th>Producto</th><th>Mercado</th><th>Palancas típicas</th><th>Riesgo</th></tr></thead><tbody>'
                 "<tr><td>Penetración en el mercado</td><td>Existente</td><td>Existente</td><td>Promoción, precio, fidelización, distribución, comprar la cartera de clientes de un rival</td><td>Bajo</td></tr>"
                 "<tr><td>Desarrollo de productos</td><td>Nuevo</td><td>Existente</td><td>Innovación en productos tradicionales, una gama más amplia</td><td>Medio</td></tr>"
                 "<tr><td>Desarrollo de mercados</td><td>Existente</td><td>Nuevo</td><td>Nuevos segmentos o canales, nuevos usos, nuevas regiones o países</td><td>Medio</td></tr>"
                 "<tr><td>Diversificación</td><td>Nuevo</td><td>Nuevo</td><td>Negocios relacionados o no relacionados; normalmente por adquisición o alianza</td><td>Alto</td></tr>"
                 "</tbody></table></div>",
            sm=["Penetración (mismo producto, mismo mercado) → desarrollo de productos / desarrollo de mercados → diversificación: el riesgo crece.",
                "Brecha de crecimiento = objetivo − hoy − lo que aporta cada celda; el resto debe venir de la diversificación, de fusiones y adquisiciones o de un objetivo más bajo."],
            rule="Clasifica cada opción de crecimiento en Ansoff, mídela y empieza por las celdas de menos riesgo.",
        )],
    ),
    dict(
        title="Fabricar o comprar: integración vertical y costes de transacción",
        lead="Una empresa trae una actividad dentro cuando usar el mercado cuesta más que gestionarla internamente.",
        mini=mini_integration(),
        gl="Hacia atrás, a los proveedores; hacia delante, a los clientes; integrar si los costes de transacción superan a los de administración.",
        steps=[dict(
            id="u7-integration",
            title="Costes de transacción frente a costes de administración",
            kp="La integración vertical lleva a la empresa actividades de sus proveedores (<b>hacia atrás</b>) o de sus clientes (<b>hacia delante</b>). "
               "Toda transacción de mercado tiene <b>costes de transacción</b> (búsqueda, negociación, contratación, supervisión, ejecución e inversiones "
               "específicas para la operación); hacerlo dentro tiene <b>costes de administración</b>. Si Ct &lt; Cadm, se compra en el mercado; si "
               "Ct &gt; Cadm, se integra.",
            fig=fig_integration(),
            ft="Fabricar o comprar: costes de transacción frente a administración",
            side=["Cada escenario apila el precio de mercado más Ct (Comprar) frente al coste propio más Cadm (Fabricar); gana la barra más baja.",
                  "Ct sube con la especificidad de los activos, la incertidumbre y la frecuencia: la pieza específica del escenario B lleva Ct de 4 a 18."],
            figs=[dict(t="El cálculo: fabricar o comprar 50.000 bisagras", fig=fig_integration_calc(),
                       cap="Ejemplo resuelto de esta unidad: el coste completo de cada opción con 50.000 bisagras y el volumen al que cambia la respuesta.",
                       side=["Ct − Cadm = 50 − 15 = 35.000 €, más que los 15.000 € en que la producción propia (115) supera al precio de mercado (100): fabricar.",
                             "Fabricar arrastra el coste fijo de las máquinas, así que necesita volumen: lógica del punto muerto (5.2.1), aquí en unas 27.800 bisagras."]),
                  dict(t="Dónde ponen el límite Inditex, McDonald's y Disney", fig=fig_integration_boundaries(),
                       cap="Tres empresas del curso, tres respuestas a fabricar o comprar: integrar por velocidad, comprar los inputs estándar, integrar hacia delante por el cliente.",
                       side=["En azul, lo que se hace dentro; en gris, lo que se compra en el mercado; en morado, un contrato intermedio (una franquicia).",
                             "Disney+ es integración hacia delante: Disney dejó de vender películas a Netflix y asumió ella misma la relación con el espectador."])],
            cap="Izquierda: qué incluye cada tipo de coste. Derecha: una pieza estándar sale más barata comprada (100 frente a 110); una pieza específica con "
                "costes de transacción altos sale más barata fabricada (110 frente a 114).",
            how=[
                "El escenario A es un input estándar con muchos proveedores: precio de mercado de 96 € más 4 € de costes de transacción = 100 €, frente a "
                "100 € de producción interna más 10 € de administración = 110 €. Comprar. El ejemplo del curso es McDonald's y la carne: un input estándar "
                "con muchos proveedores, así que lo externaliza.",
                "El escenario B es una pieza diseñada para un solo producto: pocos proveedores, inversiones que solo sirven para esta relación y el riesgo "
                "de hold-up elevan los costes de transacción a 18 €, de modo que comprar cuesta 114 € frente a 110 € fabricarla. Integrar. Por eso los "
                "fabricantes de coches hacen sus propios motores. Los costes de transacción suben con la <b>especificidad de los activos</b>, la "
                "<b>incertidumbre</b> y la <b>frecuencia</b> de la transacción.",
                "La integración también da poder de mercado (control de los inputs o del acceso a los clientes), pero añade rigidez: capital inmovilizado, "
                "menos presión sobre la unidad interna y el riesgo de quedarse atado a una tecnología antigua. Disney se integró hacia delante cuando decidió "
                "en 2017 dejar de licenciar sus nuevas películas a Netflix y lanzó Disney+ en 2019, quedándose con la relación con el espectador; Inditex "
                "(Unidad 4) controla el diseño, gran parte de su producción, la logística y sus propias tiendas para ganar velocidad.",
                "En el caso, ante «¿debe comprar a su proveedor o a su distribuidor?», enumera los costes de transacción con evidencias del caso (pocos "
                "proveedores, problemas de calidad, entregas tardías, moldes específicos), estima los dos lados con los números de los anexos y decide. "
                "Después añade el lado estratégico: ¿la integración protege una fuente de ventaja (6.2.1) o solo inmoviliza capital?",
            ],
            trap="No compares solo el precio: el proveedor puede ser más barato que tu coste propio (tiene escala) y aun así integrar puede salir mejor si "
                 "los costes de transacción son altos, como en el escenario B. Y la integración no es todo o nada: los contratos a largo plazo y las "
                 "participaciones minoritarias son opciones intermedias.",
            more='<div class="tbl"><table><thead><tr><th>Coste de transacción</th><th>Qué es</th><th>Señal en el caso</th></tr></thead><tbody>'
                 "<tr><td>Búsqueda</td><td>Encontrar y evaluar proveedores o distribuidores</td><td>Pocos proveedores, mercados nuevos</td></tr>"
                 "<tr><td>Negociación y contratación</td><td>Acordar precio, volúmenes y calidad y ponerlo por escrito</td><td>Especificaciones complejas, renegociaciones frecuentes</td></tr>"
                 "<tr><td>Supervisión</td><td>Comprobar calidad, plazos y cumplimiento</td><td>Defectos, reclamaciones, entregas tardías</td></tr>"
                 "<tr><td>Ejecución</td><td>Hacer cumplir a la otra parte; litigios</td><td>Pleitos, penalizaciones</td></tr>"
                 "<tr><td>Inversiones específicas</td><td>Activos que solo sirven para esta relación (moldes, plantas dedicadas)</td><td>Riesgo de hold-up por la otra parte</td></tr>"
                 "</tbody></table></div>",
            sm=["Hacia atrás (proveedor) o hacia delante (cliente). Integrar si los costes de transacción (búsqueda, negociación, contratación, supervisión, "
                "ejecución, inversiones específicas) superan a los de administración.",
                "McDonald's compra la carne (Ct &lt; Cadm); los fabricantes de coches hacen sus motores (Ct &gt; Cadm); Disney+ es integración hacia delante."],
            rule="Comprar cuando Ct < Cadm, fabricar cuando Ct > Cadm; la especificidad de los activos es lo que dispara Ct.".replace("<", "&lt;").replace(">", "&gt;"),
        )],
    ),
    dict(
        title="Diversificación relacionada o no relacionada, y qué aporta el centro",
        lead="La diversificación solo crea valor si los negocios valen más juntos que por separado: por recursos compartidos o por un centro corporativo que los gestiona mejor.",
        mini=mini_divers(),
        gl="Relacionada: vínculos horizontales (alcance, poder de mercado). No relacionada: vínculos verticales (parenting, reestructuración, cartera).",
        steps=[dict(
            id="u7-diversification",
            title="Sinergias horizontales frente a un centro que aporta valor",
            kp="La diversificación debe crear <b>sinergia</b>: 1 + 1 &gt; 2. En la <b>diversificación relacionada</b> el valor sale de los vínculos "
               "horizontales entre negocios: competencias básicas y actividades compartidas (economías de alcance) y poder de mercado. En la "
               "<b>diversificación no relacionada</b> (conglomerados) sale de los vínculos verticales con la oficina corporativa: <b>parenting</b>, "
               "<b>reestructuración</b> y <b>gestión de la cartera</b>. Los resultados suelen alcanzar su máximo con la diversificación relacionada.",
            fig=fig_divers(),
            ft="De dónde viene la sinergia: relacionada o no relacionada",
            side=["A la izquierda, los vínculos van de lado entre negocios que comparten un recurso; a la derecha, solo bajan desde la oficina corporativa.",
                  "El recuadro de abajo es la prueba para ambas: juntos deben valer más que por separado, con un número (1 + 1 &gt; 2)."],
            figs=[dict(t="El cálculo: tres pruebas antes de entrar en un negocio", fig=fig_divers_tests(),
                       cap="Las tres comprobaciones del texto, aplicadas con números a una adquisición ficticia.",
                       side=["Sector atractivo, entrada más barata que el valor creado y una unidad que está mejor dentro del grupo: las tres deben superarse.",
                             "La prueba del sector son las cinco fuerzas (3.3.1); la de estar mejor dentro es la sinergia a la que se puede poner un número."]),
                  dict(t="Gestión de la cartera: el centro mueve la caja", fig=fig_divers_bcg(),
                       cap="Un centro corporativo no relacionado en acción sobre una matriz BCG: la caja de la vaca lechera financia la estrella y el dilema; el perro se va.",
                       side=["La misma matriz que en 4.5.1: el tamaño del círculo son los ingresos de la unidad y las flechas, la caja que mueve el centro.",
                             "Es el papel de cartera de un centro no relacionado: solo aporta valor si asigna la caja mejor que el mercado de capitales."])],
            cap="Izquierda: los negocios de Disney comparten un mismo fondo de personajes e historias. Derecha: un conglomerado cuyos únicos vínculos pasan por la "
                "oficina corporativa. Abajo: los números que demuestran la sinergia.",
            how=[
                "Disney es diversificación relacionada: los mismos personajes e historias alimentan el cine, los parques temáticos y los cruceros, los productos "
                "de consumo, los videojuegos, la televisión y el streaming. Una película de éxito aumenta las visitas a los parques y la venta de productos, y "
                "los parques mantienen vivos a los personajes entre película y película. Los negocios comparten un recurso intangible (la marca y los "
                "personajes) y actividades (marketing, licencias).",
                "La diversificación no relacionada no comparte operaciones, así que la oficina corporativa debe aportar el valor por sí misma: funciones "
                "centrales competentes y experiencia en gestión (<b>parenting</b>); la <b>reestructuración</b> de los negocios que compra, de activos (vender "
                "los improductivos), capital (cambiar el mix de deuda y fondos propios) y gestión (nuevo equipo y estructura); y la <b>gestión de la cartera</b> "
                "con la matriz BCG (Unidad 4) para llevar caja de las vacas lecheras a las estrellas y los dilemas. La imagen del curso es un grupo que "
                "abarca electrónica, servicios financieros, cine y música.",
                "Compruébalo con números: dos negocios que valen 60 M€ y 40 M€ por separado solo valen 110 M€ juntos si el recurso compartido ahorra costes o "
                "añade ingresos por valor de 10 M€ (10%). Si el único vínculo es que el grupo financia a los dos, el accionista podría diversificar por su "
                "cuenta comprando acciones de ambos: no hay sinergia, y por eso los conglomerados suelen cotizar con descuento.",
                "En el caso, ante la pregunta de si entrar en un negocio nuevo: clasifícalo (¿relacionado a través de qué recurso?), nombra la sinergia y ponle "
                "un número, y haz tres comprobaciones: ¿es atractivo el nuevo sector (cinco fuerzas)? ¿cuesta entrar menos que el valor que se va a crear? "
                "¿estará el negocio mejor dentro del grupo que solo?",
            ],
            trap="Compartir clientes o un nombre no es sinergia si no cambia costes o ingresos. Y el curso advierte de los motivos de los directivos: el "
                 "crecimiento por el crecimiento, el prestigio y la retribución de los ejecutivos pueden empujar una diversificación que destruye valor.",
            more='<div class="tbl"><table><thead><tr><th></th><th>Relacionada</th><th>No relacionada</th></tr></thead><tbody>'
                 "<tr><td>De dónde sale el valor</td><td>Vínculos horizontales entre negocios</td><td>Vínculos verticales con la oficina corporativa</td></tr>"
                 "<tr><td>Mecanismos</td><td>Competencias básicas, actividades compartidas (economías de alcance), poder de mercado: negociación conjunta, integración vertical</td><td>Parenting, reestructuración de activos, capital y gestión, gestión de la cartera (BCG)</td></tr>"
                 "<tr><td>Ejemplo</td><td>Disney: personajes en cine, parques, productos y streaming</td><td>Un grupo en electrónica, servicios financieros, cine y música</td></tr>"
                 "<tr><td>Riesgo principal</td><td>Sinergias sobrestimadas o copiadas por los rivales</td><td>El centro añade coste pero no valor; descuento de conglomerado</td></tr>"
                 "</tbody></table></div>",
            sm=["Relacionada: competencias y actividades compartidas (economías de alcance) y poder de mercado. Disney: personajes en cine, parques, productos y streaming.",
                "No relacionada: parenting, reestructuración (activos, capital, gestión) y gestión de la cartera (BCG). Prueba: ¿valen más juntos que por separado?"],
            rule="Diversifica solo donde puedas nombrar el recurso compartido, o la habilidad del centro, y ponerle un número.",
        )],
    ),
    dict(
        title="Crear, aliarse o comprar: desarrollo interno, alianzas y fusiones y adquisiciones",
        lead="Una vez clara la dirección, toca elegir el método: hacerlo uno mismo, cooperar con un socio o comprar una empresa que ya funciona.",
        mini=mini_modes(),
        gl="Crear: control, pero lento. Aliarse: compartido, más rápido, reversible. Comprar: rápido y con control, pero prima y riesgo de integración.",
        steps=[dict(
            id="u7-modes",
            title="Elegir el método de crecimiento y los siete tipos de alianza",
            kp="El crecimiento puede ser <b>interno</b> (desarrollo interno: invertir en la propia estructura de la empresa) o <b>externo</b> (desarrollo "
               "externo: fusiones y adquisiciones, o cooperación). Las alianzas son la vía intermedia: las empresas ponen en común recursos y capacidades "
               "pero mantienen su personalidad jurídica y económica. La elección depende de la velocidad, el control, el coste, el riesgo de integración "
               "y lo fácil que sea dar marcha atrás.",
            fig=fig_modes(),
            ft="Crear, aliarse o comprar: cinco criterios comparados",
            side=["Lee una fila para comparar los métodos en un criterio: verde es una fortaleza, rojo una debilidad.",
                  "Velocidad frente a control y reversibilidad es el dilema habitual; la última fila muestra que Disney usó los tres."],
            cap="Los tres métodos comparados en cinco criterios (verde = fortaleza, rojo = debilidad), con los ejemplos de Disney.",
            fig2=fig_alliances(),
            ft2="Siete tipos de alianza, de más laxa a más estrecha",
            side2=["El número ordena el vínculo del más laxo (un contrato sobre una actividad) al más estrecho (una empresa de propiedad conjunta).",
                   "La licencia y la joint venture también son formas de entrar en un país (9.3.1): el mismo dilema entre control y compromiso."],
            figs=[dict(t="El cálculo: crear, aliarse o comprar para PagoYa", fig=fig_modes_calc(),
                       cap="Ejemplo resuelto de esta unidad: los tres métodos valorados con el VAN, con los beneficios como rentas perpetuas al 10%.",
                       side=["Una renta perpetua vale beneficio / tasa un año antes del primer cobro; después se descuenta a hoy (VAN, 5.4.1).",
                             "El valor es un criterio más: añade velocidad, control y reversibilidad de la primera diapositiva antes de recomendar."]),
                  dict(t="Los parques de Disney: una fórmula, cuatro métodos de entrada", fig=fig_modes_disney(),
                       cap="El mismo desarrollo de mercados (7.1.1) hecho de cuatro maneras a lo largo de sesenta años.",
                       side=["Siempre la misma celda de Ansoff; lo que cambia es quién invierte, quién controla y quién se lleva el beneficio.",
                             "La licencia (Tokio) no necesitó capital de Disney; las joint ventures repartieron la inversión con un socio local."])],
            cap2="Los siete tipos de cooperación del curso, del más laxo (un contrato sobre una actividad) al más estrecho (una empresa de propiedad conjunta).",
            how=[
                "El desarrollo interno evita repartir beneficios con socios, combinar cadenas de valor y fusionar culturas, pero lleva mucho tiempo y exige "
                "capacidades nuevas. Las adquisiciones son rápidas, y la velocidad importa en tecnología (Apple compró Siri en lugar de desarrollarlo), pero "
                "cuestan una prima y conllevan riesgo de integración. Las alianzas dan acceso a mercados, dinero, experiencia en marketing, costes más bajos o "
                "tecnología nueva con menos capital, si el socio tiene fortalezas complementarias y únicas y ambos están dispuestos a confiar el uno en el otro.",
                "Los parques de Disney muestran toda la gama: los parques de EE. UU. se construyeron con medios propios; Tokyo Disneyland (1983) es una "
                "licencia, propiedad de una empresa japonesa que lo gestiona y paga royalties a Disney; Hong Kong (2005) y Shanghái (2016) son joint ventures "
                "con el Gobierno de Hong Kong y con un grupo estatal de Shanghái; Disneyland París pasó a ser 100% propio en 2017. Pixar (2006), Marvel (2009), "
                "Lucasfilm (2012) y 21st Century Fox (2019) fueron adquisiciones: velocidad y activos creativos que no se podían crear.",
                "Ponle números. Un mercado deja 20 M€ de beneficio al año. Comprar un actor local cuesta 120 M€ (40 M€ de ellos de prima) y captura el "
                "beneficio desde el año 1. Crear cuesta 50 M€, pero lo captura desde el año 5, cuando los rivales ya se han quedado con los mejores clientes. "
                "Una joint venture 50/50 cuesta 30 M€ y captura 10 M€ al año desde el año 1, con una opción para comprar después la parte del socio.",
                "Después nombra con precisión el tipo de alianza (segunda figura): contrato a largo plazo, franquicia, licencia, subcontratación, spin-off, "
                "consorcio o joint venture (la UTE es una temporal, para un proyecto). Starbucks usa varias: tiendas con licencia gestionadas por socios en "
                "aeropuertos y en muchos países, y el acuerdo de 2018 por el que Nestlé vende café Starbucks en supermercados.",
            ],
            trap="Una joint venture es una empresa nueva propiedad de los socios; un consorcio o un contrato a largo plazo no lo son. En una franquicia el "
                 "franquiciado lleva todo el negocio con tu formato y paga cánones; en una licencia el licenciatario solo paga por usar un activo "
                 "(una marca, una patente, un know-how).",
            sm=["Crear = control, lento; aliarse = compartido, más rápido, reversible; comprar = rápido, control total, prima y riesgo de integración.",
                "Alianzas: contrato, franquicia, licencia, subcontratación, spin-off, consorcio, JV/UTE. Parques Disney: propios (EE. UU.), licencia (Tokio), JV (Hong Kong, Shanghái), 100% propio (París)."],
            rule="Elige el método por velocidad, control, coste y reversibilidad, y nombra con precisión el tipo de alianza.",
        )],
    ),
    dict(
        title="Fusiones y adquisiciones: sinergias, prima, riesgos y defensas",
        lead="Una adquisición solo crea valor si las sinergias, netas de costes de integración, valen más que la prima pagada.",
        mini=mini_ma(),
        gl="Valor para el comprador = independiente + sinergias − costes de integración; pagar más que eso destruye valor.",
        steps=[dict(
            id="u7-ma",
            title="¿Creará valor la operación? El puente de sinergias",
            kp="En una <b>fusión</b> dos empresas se combinan en una sola entidad jurídica; en una <b>adquisición</b> una compra las acciones de otra y ambas "
               "pueden seguir existiendo. El comprador suele pagar una <b>prima</b> sobre el valor de mercado, a menudo superior al 30%, y el curso cita que "
               "entre el 70% y el 90% de las adquisiciones destruyen valor para los accionistas del comprador. Una operación solo funciona si las "
               "<b>sinergias netas</b> superan la prima.",
            fig=fig_ma(),
            ft="El puente de sinergias: valor para el comprador frente al precio",
            side=["Las barras suman desde el valor independiente de la empresa objetivo; la última barra es el precio. Si es más alta, la operación destruye valor.",
                  "Las sinergias se valoran como rentas perpetuas: 5 M€ al año al 10% = 50 M€, la lógica del VAN de 5.4.1."],
            cap="El puente de sinergias de una operación ficticia: la empresa objetivo vale 255 M€ para este comprador, que paga 270 M€. Abajo: qué control da cada participación.",
            fig2=fig_ma_tree(),
            ft2="La lista de comprobación de M&amp;A: sinergias y riesgos",
            side2=["La izquierda suma valor y la derecha lo resta; ambas se apoyan en el valor independiente de abajo.",
                   "Es la plantilla de los casos de M&amp;A de 12.2.1: valorar la empresa objetivo sola, sumar sinergias, descontar los riesgos y fijar el precio."],
            figs=[dict(t="El cálculo: la oferta de BuyCo por TargetCo", fig=fig_ma_calc(),
                       cap="Ejemplo resuelto de esta unidad: comparar la prima con las sinergias netas y hallar el precio máximo por acción.",
                       side=["Prima y sinergias netas en la misma unidad (M€): 300 frente a 130. Precio máximo = 20 × (1 + 130 / 1.000) = 22,60 €.",
                             "El 60% de las acciones da el control mayoritario, como en la franja de la primera diapositiva."]),
                  dict(t="Tipos de fusión y cómo se paga una operación", fig=fig_ma_types(),
                       cap="Los tres tipos de fusión del curso y los instrumentos para pagar y lanzar una adquisición.",
                       side=["En una fusión queda una sola entidad jurídica; en una adquisición pueden seguir las dos, una dueña de las acciones de la otra.",
                             "La escisión aparece dos veces en el curso: aquí como tipo de fusión, y el spin-off en 7.4.1 como alianza (los empleados crean un proveedor)."])],
            cap2="Tu marco de M&A: sinergias y riesgos sobre el valor independiente. Úsalo como lista de comprobación en una pregunta de fusiones y adquisiciones.",
            how=[
                "Lee el puente. La empresa objetivo vale 200 M€ por sí sola. Unas sinergias de costes de 5 M€ al año valen 50 M€ (una renta perpetua al 10%: "
                "5 / 0,10), las sinergias de ingresos de 2 M€ al año 20 M€, y los costes de integración son 15 M€: la empresa objetivo vale 255 M€ para este "
                "comprador. Pagar una prima del 35% (270 M€) destruye 15 M€; la prima máxima es 55 / 200 = 27,5%.",
                "Enumera sinergias y riesgos con tu marco (segunda figura). Sinergias: de costes (escala en personal, edificios, transporte, distribución, "
                "producción, I+D), de crecimiento (acceso a patentes y tecnología, canales, clientes, talento) y otras (reputación, estabilidad, "
                "diversificación). Riesgos: financieros (precio, financiación, estimaciones erróneas, coste de oportunidad), legales (autoridades de "
                "competencia, permisos), reacción de los competidores, integración operativa, cultura y reputación, y tecnología.",
                "Motivaciones que da el curso: velocidad, recursos que amplían la oferta, sinergias (competencias básicas, actividades compartidas, poder de "
                "mercado), consolidación de un sector (Delta y Northwest en 2008, United y Continental en 2010) y entrada en nuevos segmentos. Limitaciones: "
                "primas altas, rivales que copian las sinergias, el ego de los directivos y la cultura: Daimler y Chrysler se fusionaron en 1998 y se separaron "
                "en 2007. Disney mantuvo la cultura creativa de Pixar tras comprarla en 2006, una de las razones por las que esa operación se cita como un éxito.",
                "Tipos y control: una fusión puede ser natural (dos empresas crean una nueva), por absorción (una absorbe a la otra) o de escisión (una empresa "
                "segrega una unidad que se fusiona con otra). Las adquisiciones se pagan en efectivo, con deuda o con acciones; en las empresas cotizadas el "
                "instrumento es la OPA, como la de Orange sobre Jazztel, y la venta de acciones al público es una OPV. El control depende de la "
                "participación: por debajo del 50%, minoritario; del 50 al 80%, mayoritario; por encima del 80%, absoluto.",
            ],
            trap="No cuentes sinergias que el comprador podría lograr sin comprar (bastaría un contrato de suministro) o que los rivales pueden copiar. La prima "
                 "se paga el primer día, mientras que las sinergias llegan después y son inciertas: descuéntalas y resta los costes de integración.",
            more='<div class="tbl"><table><thead><tr><th>Táctica antiadquisición</th><th>Cómo funciona</th><th>Problema</th></tr></thead><tbody>'
                 "<tr><td>Chantaje (greenmail)</td><td>Un tiburón compra acciones suficientes para amenazar con tomar el control y obliga a la empresa a recomprárselas con prima</td><td>Se paga al tiburón con el dinero de los accionistas</td></tr>"
                 "<tr><td>Blindajes (golden parachutes)</td><td>Indemnizaciones altas para los directivos que pierden el puesto tras una toma de control; reducen su incentivo a oponerse a la operación</td><td>Pueden premiar más a los directivos que a los accionistas</td></tr>"
                 "<tr><td>Píldoras venenosas (poison pills)</td><td>Derechos de los accionistas actuales a comprar acciones baratas si triunfa una OPA hostil, lo que encarece mucho la empresa objetivo</td><td>Pueden atrincherar a la dirección frente a una buena oferta</td></tr>"
                 "</tbody></table></div>"
                 "<p>Estas tácticas pueden proteger a varios grupos de interés, no solo a los directivos, pero plantean cuestiones éticas cuando los directivos no actúan en el mejor interés de los accionistas.</p>",
            sm=["Valor para el comprador = independiente + VA(sinergias de costes) + VA(sinergias de ingresos) − costes de integración; prima máxima = sinergias netas / valor independiente.",
                "Riesgos: precio, financiación, legales, competidores, integración, cultura (Daimler y Chrysler). Control: &lt;50% minoritario, 50 a 80% mayoritario, &gt;80% absoluto."],
            rule="Paga una prima inferior a las sinergias netas, o retírate.",
        )],
    ),
    dict(
        title="Reestructuración y abandono: lo que la empresa deja de hacer",
        lead="Cuando un negocio destruye valor, el centro intenta primero arreglarlo (activos, capital, gestión) y, si no, lo abandona mediante venta, cosecha o liquidación.",
        mini=mini_restr(),
        gl="Arreglarlo (activos, capital, gestión) o abandonarlo: venta, cosecha o liquidación, la que más valga.",
        steps=[dict(
            id="u7-restructuring",
            title="Arreglarlo o dejarlo",
            kp="La reestructuración redefine el campo de actividad de la empresa. Sus razones son crear valor para el accionista, los mercados turbulentos y "
               "la necesidad de centrarse en el negocio central; sus detonantes, los negocios con pérdidas o sin sinergias. Por dentro, el centro puede "
               "reestructurar <b>activos</b>, <b>capital</b> o <b>gestión</b>; si no basta, opta por el abandono mediante <b>venta</b>, <b>cosecha</b> "
               "o <b>liquidación</b>.",
            fig=fig_restr(),
            ft="Arreglar por dentro o salir: opciones de reestructuración",
            side=["Lee de izquierda a derecha: diagnostica la causa, prueba los tres arreglos internos y solo entonces compara las salidas por su valor.",
                  "La cosecha es un valor actual: 15, 12, 9 y 6 descontados al 10% dan 34,4, como en el VAN (5.4.1)."],
            figs=[dict(t="El cálculo: vender, cosechar o liquidar una división", fig=fig_restr_calc(),
                       cap="Ejemplo resuelto de esta unidad: descontar la caja de la cosecha año a año y compararla con la oferta y con el valor de los activos.",
                       side=["La caja de cada año se divide entre 1,1 elevado a su año: 8 / 1,1 + 6 / 1,1² + 6 / 1,1³ = 16,7.",
                             "Cuando dos salidas están tan cerca, revisa las estimaciones: la oferta de un comprador es segura, la caja de la cosecha no."]),
                  dict(t="De la causa de las pérdidas al remedio", fig=fig_restr_causes(),
                       cap="Cada causa que enumera el curso, con el tipo de reestructuración que le corresponde.",
                       side=["Las filas azules suelen arreglarse dentro de la empresa; las rojas suelen acabar en abandono.",
                             "Una caída estructural de la demanda es la fase de declive del ciclo de vida: cosechar o vender pronto (6.6.1)."])],
            cap="Del diagnóstico a la decisión: arreglar lo que se pueda arreglar; si no, comparar las tres salidas y quedarse con la de mayor valor.",
            how=[
                "Empieza por el diagnóstico: ¿por qué pierde dinero el negocio? El curso enumera la dirección poco eficiente, el exceso de crecimiento, una "
                "estrategia competitiva inadecuada, los altos costes, los nuevos competidores y los cambios estructurales de la demanda. Las cuatro primeras "
                "suelen poder arreglarse por dentro; las dos últimas, a menudo no.",
                "Arreglar por dentro: la reestructuración de activos vende los improductivos; la de capital cambia el mix de deuda y fondos propios (añadiendo "
                "deuda o capital); la de gestión cambia el equipo directivo, la estructura y las líneas de reporte. La reorganización de Disney en 2023 en tres "
                "segmentos (Disney Entertainment, ESPN y Parks, Experiences and Products), con unos 7.000 despidos, es una reestructuración de gestión y de costes.",
                "Abandonar: <b>venta</b> (una OPV, una venta a otra empresa o al equipo directivo en un MBO), <b>cosecha</b> (dejar de invertir, precios "
                "agresivos y sacar la caja antes de cerrar) o <b>liquidación</b> (vender los activos). Elige la que más valga: en la figura un comprador "
                "ofrece 40 M€, la cosecha da 15 M€, 12 M€, 9 M€ y 6 M€ en cuatro años, un valor actual al 10% de 13,6 + 9,9 + 6,8 + 4,1 = 34,4 M€, y los "
                "activos se venden por 25 M€. Vender.",
                "En el caso: diagnostica la causa, di si puede arreglarse por dentro y con qué tipo de reestructuración, y si no, compara las tres salidas con "
                "números. Añade el lado de las personas (Unidad 10): anunciar pronto la salida protege el precio de venta, pero exige un plan para la plantilla "
                "y los clientes.",
            ],
            trap="La cosecha no rescata un negocio: lo deja encoger a propósito mientras saca la caja, y puede acelerar el declive. Y la unidad con pérdidas no "
                 "siempre es la que hay que dejar: comprueba antes si da a las demás sinergias (clientes compartidos, capacidad) que desaparecerían con ella.",
            more='<div class="tbl"><table><thead><tr><th>Salida</th><th>Formas</th><th>Encaja cuando</th><th>Ejemplo</th></tr></thead><tbody>'
                 "<tr><td>Venta</td><td>OPV, venta a otra empresa, venta al equipo directivo (MBO)</td><td>Alguien valora el negocio más que tú</td><td>El negocio de PC de IBM a Lenovo, 2005</td></tr>"
                 "<tr><td>Cosecha</td><td>Sin inversión nueva, precios agresivos, sacar la caja antes de liquidar</td><td>Clientes fieles, declive lento, sin comprador</td><td>La liquidación de Chevrolet antes de dejar Europa, 2015</td></tr>"
                 "<tr><td>Liquidación</td><td>Vender los activos uno a uno</td><td>Sin comprador y sin caja que cosechar</td><td>El último recurso</td></tr>"
                 "</tbody></table></div>",
            sm=["Reestructurar activos (vender los improductivos), capital (mix de deuda y fondos propios) o gestión (equipo, estructura, líneas de reporte).",
                "Abandonar mediante venta (OPV, venta a otra empresa, MBO), cosecha (sin inversión, sacar la caja) o liquidación; elegir el mayor valor: venta 40 M€ &gt; VA de la cosecha 34,4 M€ &gt; liquidación 25 M€."],
            rule="Diagnostica la causa, arregla lo que se pueda y, si no se puede, sal por el mayor valor.",
        )],
    ),
]

EXS = [
    ("Un fabricante de muebles compra 50.000 bisagras al año a 2,00 € cada una. Buscar, negociar y supervisar al proveedor cuesta 30.000 € al año, y "
     "las entregas tardías cuestan otros 20.000 € en producción parada. Fabricar las bisagras exige máquinas con 60.000 € de amortización anual, "
     "1,10 € de materiales y mano de obra por bisagra y 15.000 € de gastos de coordinación. ¿Fabricar o comprar? ¿Y si el volumen baja a 30.000?",
     "<p><b>Comprar</b>: 50.000 × 2,00 = 100.000 € + costes de transacción 30.000 + 20.000 = <b>150.000 €</b> (3,00 € por bisagra).</p>"
     "<p><b>Fabricar</b>: 60.000 + 50.000 × 1,10 + 15.000 = <b>130.000 €</b> (2,60 € por bisagra). Los costes de transacción (50.000 €) superan a los "
     "de administración (15.000 €) en más de lo que el coste de producción propio supera al precio de mercado (115.000 − 100.000 = 15.000 €): fabricar, "
     "con un ahorro de 20.000 € (13%).</p>"
     "<p>Con 30.000 bisagras: comprar = 60.000 + 50.000 = 110.000 €; fabricar = 60.000 + 33.000 + 15.000 = 108.000 €. Casi igual: las máquinas son un "
     "coste fijo, así que la integración solo compensa con volumen suficiente. Comprueba antes si un contrato mejor (penalizaciones por retraso) reduciría los costes de transacción.</p>"),
    ("ParqueSol, una cadena ficticia de parques infantiles con 80 M€ de ingresos, quiere 120 M€ en cuatro años. Opciones: (a) abonos anuales y más gasto "
     "por visita en sus tres parques, +10 M€; (b) centros de juego cubiertos para las mismas familias en las mismas ciudades, +8 M€; (c) un parque en "
     "Portugal, +12 M€; (d) comprar una cadena de boleras en otras ciudades, +15 M€ de ingresos con un margen del 20%, por 90 M€. Clasifica las opciones "
     "y cierra la brecha.",
     "<p>(a) <b>Penetración en el mercado</b>; (b) <b>desarrollo de productos</b> (producto nuevo, mismos clientes); (c) <b>desarrollo de mercados</b> "
     "(mismo producto, país nuevo); (d) <b>diversificación</b> por adquisición (producto nuevo, clientes nuevos).</p>"
     "<p>80 + 10 + 8 + 12 = 110 M€: una brecha de 10 M€. La opción (d) la cierra (125 M€), pero aporta 15 × 20% = 3 M€ de beneficio al año por 90 M€, "
     "una rentabilidad del 3,3%: pobre, y en la celda de más riesgo.</p><p><b>Recomendación</b>: hacer (a), (b) y (c) en ese orden, y bajar el objetivo "
     "a unos 110 M€ o buscar una diversificación relacionada que use los personajes (por ejemplo, licencias) en lugar de las boleras.</p>"),
    ("PagoYa, una fintech española ficticia, quiere entrar en México. Crear: 25 M€ hoy, beneficio de 8 M€ al año desde el año 4. Joint venture 50/50 con "
     "un banco mexicano: 10 M€ hoy, beneficio de 12 M€ al año desde el año 2, la mitad para PagoYa. Comprar una fintech local: 70 M€ hoy, beneficio de "
     "10 M€ al año desde el año 1 (sinergias incluidas). Tasa de descuento del 10%, beneficios como rentas perpetuas. ¿Qué método?",
     "<p><b>Crear</b>: (8 / 0,10) / 1,1³ = 80 / 1,331 = 60,1 → VAN 60,1 − 25 = <b>35,1 M€</b>.</p>"
     "<p><b>Joint venture</b>: (6 / 0,10) / 1,1 = 54,5 → VAN 54,5 − 10 = <b>44,5 M€</b>.</p>"
     "<p><b>Comprar</b>: 10 / 0,10 = 100 → VAN 100 − 70 = <b>30,0 M€</b>.</p>"
     "<p>La joint venture crea más valor, es rápida y reversible, y el banco aporta licencias y clientes. Sus riesgos son el control compartido y los "
     "conflictos con el socio: pactar una opción para comprar más adelante la mitad del socio. Comprar es lo más rápido, pero el precio deja el menor valor.</p>"),
    ("BuyCo ofrece 26 € por acción de TargetCo, que cotiza a 20 € y tiene 50 millones de acciones. Sinergias esperadas: 12 M€ al año de ahorro de costes y "
     "4 M€ al año de beneficio adicional por ingresos, como rentas perpetuas al 10%; los costes de integración son 30 M€. (a) ¿Crea valor la operación "
     "para BuyCo? (b) ¿Cuál es el precio máximo por acción? (c) ¿Qué controla BuyCo con el 60% de las acciones?",
     "<p>(a) Valor independiente = 20 × 50 millones = 1.000 M€. Prima = 6 / 20 = 30%, 300 M€. Sinergias netas = 12 / 0,10 + 4 / 0,10 − 30 = 120 + 40 − 30 = "
     "<b>130 M€</b>. 130 − 300 = <b>−170 M€</b>: destruye valor.</p>"
     "<p>(b) Prima máxima = 130 / 1.000 = 13%: <b>22,60 €</b> por acción.</p>"
     "<p>(c) El 60% es <b>control mayoritario</b> (del 50 al 80%): controla el consejo y consolida TargetCo, pero quedan accionistas minoritarios; por "
     "encima del 80% tendría el control absoluto.</p>"),
    ("Clasifica cada cooperación: (a) Nestlé vende café y cápsulas Starbucks en supermercados desde 2018; (b) empresarios locales que gestionan "
     "restaurantes McDonald's; (c) Airbus en 1970; (d) Inditex y Trent (grupo Tata) venden Zara en la India; (e) Foxconn monta iPhones; (f) tres "
     "constructoras hacen juntas un tramo de autopista.",
     "<p>(a) <b>Licencia</b>: el derecho a usar una marca. (b) <b>Franquicia</b> (de servicios: marca, formato y know-how). (c) <b>Consorcio</b>: "
     "varias empresas hacen lo que ninguna podría sola. (d) <b>Joint venture</b>: una empresa propiedad de ambos socios. (e) <b>Subcontratación</b>: Apple "
     "mantiene la responsabilidad del producto. (f) <b>UTE</b>: una unión temporal de empresas para un proyecto.</p>"),
    ("La división de un grupo ya no tiene beneficio operativo y necesita 5 M€ al año de inversión para seguir siendo competitiva. Un rival ofrece 18 M€ por "
     "ella. Si el grupo deja de invertir, la división genera 8 M€, 6 M€ y 4 M€ en tres años y después cierra, vendiendo sus activos por 2 M€. Vender los "
     "activos hoy daría 12 M€. Tasa de descuento del 10%. ¿Qué debe hacer el grupo?",
     "<p><b>Venta</b>: <b>18 M€</b> hoy.</p>"
     "<p><b>Cosecha</b>: 8 / 1,1 + 6 / 1,1² + (4 + 2) / 1,1³ = 7,27 + 4,96 + 4,51 = <b>16,7 M€</b>.</p>"
     "<p><b>Liquidación</b>: <b>12 M€</b>.</p>"
     "<p>Vender: 18 &gt; 16,7 &gt; 12. Antes de decidir, revisa la causa (si fuera mala gestión, una reestructuración de la gestión podría valer más que "
     "cualquier salida) y si la división da al resto del grupo sinergias que se perderían.</p>"),
]
