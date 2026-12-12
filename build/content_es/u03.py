"""Unidad 3: el entorno: PESTEL, cinco fuerzas y el Diamante (módulo 2, McDonald's)."""
import math
from svg import Svg, C, text_width

N = 3
TITLE = "El entorno: PESTEL, cinco fuerzas y el Diamante"
SHORT = "Entorno externo"

INTRO = [
    "El módulo 2 empieza el análisis estratégico desde fuera: el entorno que la empresa no controla pero debe saber leer. La asignatura lo "
    "divide en dos. El <b>entorno general</b> recoge las grandes tendencias, que se estudian con el PESTEL y el perfil estratégico del entorno, "
    "junto con el Diamante de Porter y los clústeres para explicar por qué algunos lugares generan empresas ganadoras. El <b>entorno específico "
    "(o competitivo)</b> es el sector, que se estudia con las cinco fuerzas y los grupos estratégicos. El caso de clase es <b>McDonald's</b>: qué "
    "tendencias amenazan su ventaja, cómo se sitúa frente a sus rivales y cómo compite en el exterior.",
    "En el examen es la pregunta de apertura más habitual: «¿Qué factores externos afectan a la empresa?», «¿Es atractivo el sector?», "
    "«¿Cómo está posicionada la empresa frente a sus competidores?». Una buena respuesta no enumera factores: valora cada uno (oportunidad o "
    "amenaza, y con qué fuerza), lo respalda con una cifra del caso y termina con la implicación. Tu marco de consultoría añade lo que la "
    "asignatura deja implícito: el tamaño y el crecimiento del mercado, estimados de arriba abajo (top-down) y comprobados de abajo arriba (bottom-up).",
    "El análisis externo aporta las oportunidades y las amenazas del DAFO; la unidad 4 añade las fortalezas y las debilidades desde dentro.",
]

KEYWORDS = [
    ("Entorno general", "factores macro que afectan a todas las empresas y que ninguna controla: PESTEL."),
    ("Entorno específico o competitivo", "el sector: rivales, clientes, proveedores, competidores potenciales y sustitutos."),
    ("Perfil estratégico del entorno", "cada variable clave del PESTEL puntuada de muy negativa a muy positiva; los puntos dibujan el perfil."),
    ("Cinco fuerzas de Porter", "nuevos entrantes, proveedores, clientes, sustitutos y rivalidad: juntas fijan cuánto beneficio puede obtener un sector."),
    ("Barreras de entrada", "lo que encarece la entrada: escala, capital, marca, costes de cambio, acceso a los canales, regulación."),
    ("Diamante de Porter", "cuatro determinantes que explican por qué un país o una región es competitivo en un sector."),
    ("Clúster (distrito industrial)", "empresas e instituciones de una misma actividad y un mismo lugar que se hacen unas a otras más productivas e innovadoras."),
    ("Grupo estratégico", "empresas de un sector con estrategias parecidas, separadas de otros grupos por barreras de movilidad."),
]

SM_BIG = dict(
    title="El análisis externo en la respuesta a un caso: cinco pasos",
    sm=[
        "<b>Delimita el perímetro</b>: sector, segmento y geografía (comida rápida de hamburguesas en España, no «alimentación»).",
        "<b>PESTEL</b>: los 5–6 factores que mueven los resultados de esta empresa, cada uno con signo (O o A), fuerza y evidencia.",
        "<b>Cinco fuerzas</b>: cada fuerza valorada con su causa y su tendencia; concluye sobre el atractivo del sector.",
        "<b>Tamaño y crecimiento</b>: una cifra top-down comprobada bottom-up; después TAM, SAM y SOM.",
        "<b>Por tanto</b>: factores clave de éxito y lo que debe hacer la empresa; son las O y A del DAFO.",
    ],
    rule="Cada factor necesita evidencia, un signo y un «por tanto…».",
)

TONE_COL = {"red": C["red"], "orange": C["orange"], "green": C["green"], "blue": C["blue"]}


def _ellipse(s, cx, cy, rx, ry, fill, stroke, sw=1.5, dash=None):
    s.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        cx, cy, rx, ry, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))


def _ell_hit(x1, y1, cx, cy, rx, ry, gap=1.5):
    """Punto donde la línea desde (x1, y1) hacia el centro de una elipse corta su contorno, retrasado gap px (puntas de flecha)."""
    dx, dy = cx - x1, cy - y1
    u = 1 / math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
    t = 1 - u - gap / math.hypot(dx, dy)
    return x1 + t * dx, y1 + t * dy


# ------------------------------------------------------------------ 3.1 entornos
def fig_environments():
    s = Svg(640, 362, "Izquierda: la empresa dentro del entorno específico (entrantes, proveedores, clientes, sustitutos, rivales), que a su vez "
                      "está dentro del entorno general (político, económico, sociocultural, tecnológico, ecológico, legal). Derecha: la "
                      "observación, el control y la inteligencia competitiva alimentan las previsiones.")
    cx, cy = 195, 190
    _ellipse(s, cx, cy, 190, 150, C["blue_s"], C["blue"])
    _ellipse(s, cx, cy, 116, 92, C["orange_s"], C["orange"])
    s.text(cx, 16, "Entorno general → PESTEL", size=11.5, bold=True, color="blue")
    s.text(cx, 31, "(también factores demográficos y globales)", size=10, color="muted", italic=True)
    for i, lab in enumerate(["Político", "Económico", "Sociocultural", "Tecnológico", "Ecológico", "Legal"]):
        a = math.radians(-90 + 60 * i)
        s.text(cx + 151 * math.cos(a), cy + 121 * math.sin(a) + 4, lab, size=10.5, color="blue", bold=True)
    s.text(cx, cy - 66, "Entorno específico", size=10.5, bold=True, color="orange")
    s.text(cx, cy - 53, "→ cinco fuerzas", size=10.5, bold=True, color="orange")
    s.box(cx - 33, cy - 18, 66, 36, "Empresa y rivales", tone="solid_dark", size=10.5, bold=True, pad=4)
    # cada etiqueta queda a >= 4 px de su flecha; cada flecha se detiene 1 px antes de la caja de la empresa
    s.text(cx, cy - 34, "Entrantes", size=10, color="fg")
    s.text(cx, cy + 44, "Sustitutos", size=10, color="fg")
    s.text(cx - 51, cy + 4, "Proveedores", size=10, color="fg", anchor="end")
    s.text(cx + 53, cy + 4, "Clientes", size=10, color="fg", anchor="start")
    s.arrow(cx, cy - 29, cx, cy - 19, color="orange", sw=1.2)
    s.arrow(cx, cy + 30, cx, cy + 19, color="orange", sw=1.2)
    s.arrow(cx - 47, cy, cx - 34, cy, color="orange", sw=1.2)
    s.arrow(cx + 49, cy, cx + 34, cy, color="orange", sw=1.2)
    s.text(8, 356, "fuera: el entorno no relevante", size=10, color="muted", italic=True, anchor="start")

    rx = 410
    s.text(rx + 105, 16, "La empresa atenta al entorno", size=11.5, bold=True)
    inputs = [("Observación", "vigilar a lo ancho para detectar el cambio pronto"),
              ("Control", "seguir tendencias: duras = hechos medibles, blandas = sucesos probables"),
              ("Inteligencia competitiva", "fortalezas, debilidades y próximos movimientos de los rivales")]
    for i, (t, d) in enumerate(inputs):
        y = 30 + i * 66
        s.box(rx, y, 182, 56, d, title=t, tone="white", size=10, title_size=10.5)
        s.line(rx + 182, y + 28, rx + 200, y + 28, color="blue", sw=1.4)
    s.line(rx + 200, 58, rx + 200, 240, color="blue", sw=1.4)
    s.arrow(rx + 200, 240, rx + 200, 254, color="blue", sw=1.4)
    s.box(rx, 256, 215, 62, "escenarios que alimentan la estrategia y las O y A del DAFO", title="Previsiones",
          tone="solid_blue", size=10.5, title_size=11)
    return s.render()


def mini_environments():
    s = Svg(200, 110, "Tres anillos concéntricos: la empresa, el entorno específico que se lee con las cinco fuerzas y el entorno general que se lee con el PESTEL.")
    s.circle(62, 55, 50, tone="blue")
    s.circle(62, 55, 37, tone="orange")
    s.circle(62, 55, 23, tone="solid_dark")
    s.text(62, 58, "empresa", size=9, color="#ffffff", bold=True)
    s.line(104, 28, 132, 22, color="blue")
    s.text(135, 20, "general", size=9.5, color="blue", bold=True, anchor="start")
    s.text(135, 32, "PESTEL", size=9.5, color="blue", anchor="start")
    s.line(94, 73, 132, 78, color="orange")
    s.text(135, 76, "específico", size=9.5, color="orange", bold=True, anchor="start")
    s.text(135, 88, "cinco fuerzas", size=9.5, color="orange", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 3.2 PESTEL
PESTEL_ROWS = [
    ("P", "Límites a la publicidad infantil de comida basura", -1),
    ("E", "Inflación: los hogares pasan a menús económicos", 1),
    ("E", "El salario mínimo sube y encarece la mano de obra", -1),
    ("S", "Conciencia de salud y dieta; debate sobre la obesidad", -2),
    ("S", "Hogares con prisa comen fuera y piden a domicilio", 1),
    ("T", "Apps, quioscos de autopedido, plataformas de reparto", 2),
    ("E", "Normas de envases; huella de carbono de la carne", -1),
    ("L", "Normas de etiquetado nutricional y de alérgenos", 0),
]


def fig_pestel():
    s = Svg(640, 360, "Perfil estratégico del entorno: ocho factores PESTEL de la comida rápida de hamburguesas en Europa puntuados de muy "
                      "negativo a muy positivo; los puntos se unen en un perfil; la suma es menos uno.")
    xs = [352, 400, 448, 496, 544]
    tints = [("red_s", 1), ("red_s", 0.45), ("grey", 1), ("green_s", 0.45), ("green_s", 1)]
    y0, rh = 46, 30
    n = len(PESTEL_ROWS)
    for x, (f, op) in zip(xs, tints):
        s.rect(x - 22, y0 - 8, 44, n * rh + 10, fill=f, stroke="white", rx=4, opacity=op)
    s.text(20, 16, "Factor: comida rápida de hamburguesas en Europa", size=11, bold=True, anchor="start", color="muted")
    s.text(376, 16, "← amenaza", size=10.5, color="red", bold=True)
    s.text(520, 16, "oportunidad →", size=10.5, color="green", bold=True)
    for x, lab in zip(xs, ["MN", "N", "I", "P", "MP"]):
        s.text(x, 34, lab, size=11, bold=True)
    s.text(596, 34, "nota", size=10.5, color="muted", bold=True)
    pts = []
    for i, (l, f, sc) in enumerate(PESTEL_ROWS):
        y = y0 + i * rh
        s.line(20, y + rh - 1, 620, y + rh - 1, color="light", sw=1)
        s.pill(20, y + 5, l, tone="solid_blue", size=10, pad=6)
        s.text(48, y + 19, f, size=10.5, anchor="start")
        pts.append((xs[sc + 2], y + 14))
        s.text(596, y + 19, "%+d" % sc if sc else "0", size=11, bold=True,
               color="red" if sc < 0 else ("green" if sc > 0 else "muted"))
    s.path("M" + " L".join("%s,%s" % p for p in pts), color="blue", sw=2)
    for (x, y), (_, _, sc) in zip(pts, PESTEL_ROWS):
        s.circle(x, y, 6, tone="solid_blue")
    s.box(20, y0 + n * rh + 10, 600, 52, "Suma = −1 + 1 − 1 − 2 + 1 + 2 − 1 + 0 = **−1**: un entorno mixto. Aprovechar la oportunidad más fuerte "
                                          "(digital, +2) y neutralizar la amenaza más fuerte (salud, −2).", tone="blue", size=11)
    return s.render()


def mini_pestel():
    s = Svg(200, 110, "Seis fichas con las letras P, E, S, T, E, L, cada una con una flecha hacia arriba si es una oportunidad o hacia abajo si es una amenaza.")
    marks = [("P", -1), ("E", 1), ("S", -1), ("T", 1), ("E", -1), ("L", 0)]
    for i, (l, d) in enumerate(marks):
        x = 8 + i * 32
        s.box(x, 18, 26, 30, l, tone="solid_blue", size=12, bold=True, rx=5, pad=2)
        if d > 0:
            s.arrow(x + 13, 82, x + 13, 58, color="green", sw=2)
        elif d < 0:
            s.arrow(x + 13, 58, x + 13, 82, color="red", sw=2)
        else:
            s.line(x + 5, 70, x + 21, 70, color="muted", sw=2)
    s.text(100, 104, "↑ oportunidad   ↓ amenaza", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 3.3 cinco fuerzas
def _force_tone(score):
    return "red" if score >= 4 else ("orange" if score == 3 else "green")


def fig_five_forces():
    s = Svg(640, 362, "Las cinco fuerzas de Porter de la comida rápida de hamburguesas en España: entrantes 3, proveedores 2, clientes 3, "
                      "sustitutos 4 y rivalidad 4 sobre 5, cada una con sus causas; la media de 3,2 indica un atractivo medio-bajo.")
    forces = {
        "ent": ((225, 10, 190, 84), "Nuevos entrantes", 3, "Abrir un local es barato, pero la marca, la publicidad, las mejores ubicaciones y la escala de compras protegen a las cadenas"),
        "sub": ((225, 268, 190, 84), "Sustitutos", 4, "Pizza, kebab, cadenas de panaderías, platos preparados, cocina en casa: la misma comida rápida y barata"),
        "sup": ((10, 126, 165, 108), "Proveedores", 2, "Carne, patatas y pan son materias primas con muchos vendedores; las cadenas compran a gran escala"),
        "buy": ((465, 126, 165, 108), "Clientes", 3, "Los comensales no negocian pero cambian sin coste; las apps de reparto concentran los pedidos"),
        "riv": ((225, 130, 190, 100), "Rivalidad", 4, "Mercado maduro; muchas cadenas (Burger King, Telepizza, KFC, Goiko); promociones de precio constantes; costes fijos altos por local"),
    }
    for k, ((x, y, w, h), name, sc, txt) in forces.items():
        tone = _force_tone(sc)
        lvl = {2: "baja", 3: "media", 4: "alta", 5: "muy alta", 1: "muy baja"}[sc]
        s.box(x, y, w, h, txt, title="%s: %d/5 %s" % (name, sc, lvl), tone=tone, size=10, title_size=11)
    s.arrow(320, 95, 320, 128, color="fg", sw=1.5, label="nueva capacidad", lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(320, 267, 320, 232, color="fg", sw=1.5, label="techo de precio", lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(176, 180, 223, 180, color="fg", sw=1.5, label="costes ↑", lsize=10, loff=(0, -6))
    s.arrow(464, 180, 417, 180, color="fg", sw=1.5, label="precios ↓", lsize=10, loff=(0, -6))
    s.box(10, 10, 190, 84, "**Sector**: comida rápida de hamburguesas en España. Nota 1 = fuerza débil (buena para el beneficio), 5 = fuerte", tone="grey", size=10)
    s.box(440, 10, 190, 84, "**Giro digital**: las apps de reparto agregan la demanda y cobran una comisión por pedido: poder de los clientes ↑", tone="white", size=10)
    s.box(10, 268, 190, 84, "Media (3 + 2 + 3 + 4 + 4) / 5 = **3,2**: atractivo medio-bajo; el beneficio va a quien tiene escala", tone="blue", size=10.5)
    s.box(440, 268, 190, 84, "**Factores clave de éxito**: escala de compras, publicidad, mejores ubicaciones, rapidez y regularidad", tone="green", size=10.5)
    return s.render()


def mini_five_forces():
    s = Svg(200, 110, "Gráfico de radar con las notas de las cinco fuerzas: entrantes 3, clientes 3, sustitutos 4, rivalidad 4, proveedores 2.")
    cx, cy, R = 100, 58, 38
    axes = [("Entrantes", 3, -90), ("Clientes", 3, -18), ("Sustit.", 4, 54), ("Rivalidad", 4, 126), ("Proveed.", 2, 198)]
    for lvl in (1, 2, 3, 4, 5):
        pts = [(cx + R * lvl / 5 * math.cos(math.radians(a)), cy + R * lvl / 5 * math.sin(math.radians(a))) for _, _, a in axes]
        s.polygon(pts, fill="white", stroke=C["light"], sw=1)
    for name, v, a in axes:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line(cx, cy, cx + R * ca, cy + R * sa, color="light", sw=1)
        lx, ly = cx + (R + 8) * ca, cy + (R + 8) * sa
        anchor = "middle" if abs(ca) < 0.3 else ("start" if ca > 0 else "end")
        s.text(lx, ly + (3 if abs(sa) < 0.9 else (-1 if sa < 0 else 8)), "%s %d" % (name, v), size=9, anchor=anchor, bold=True)
    pts = [(cx + R * v / 5 * math.cos(math.radians(a)), cy + R * v / 5 * math.sin(math.radians(a))) for _, v, a in axes]
    s.polygon(pts, fill=C["red_s"], stroke=C["red"], sw=1.6, opacity=0.8)
    return s.render()


# ------------------------------------------------------------------ 3.4 diamante
def fig_diamond():
    s = Svg(640, 362, "Diamante de Porter del clúster cerámico de Castellón: condiciones de los factores, condiciones de la demanda, sectores "
                      "relacionados y de apoyo, y estrategia, estructura y rivalidad de las empresas, con el gobierno y el azar actuando desde "
                      "fuera; a la derecha, tres ventajas de los clústeres.")
    boxes = {
        "riv": ((140, 8, 170, 82), "Estrategia, estructura, rivalidad", "cientos de empresas familiares que compiten cara a cara empujan el diseño y el coste"),
        "fac": ((6, 144, 160, 80), "Condiciones de los factores", "arcilla y gas locales, generaciones de trabajadores cualificados, un instituto de investigación cerámica"),
        "dem": ((284, 144, 160, 80), "Condiciones de la demanda", "un mercado nacional habituado a la baldosa; constructores y arquitectos exigentes"),
        "rel": ((140, 270, 170, 86), "Sectores relacionados y de apoyo", "fabricantes de esmaltes y fritas líderes mundiales al lado; proveedores de hornos y maquinaria; un puerto"),
    }
    for k, ((x, y, w, h), t, d) in boxes.items():
        s.box(x, y, w, h, d, title=t, tone="blue", size=10, title_size=10.5)
    cx, cy = 225, 184
    s.circle(cx, cy, 48, tone="solid_orange", text="Clúster de Castellón: más del 90% de la baldosa española", size=9.5, bold=True)
    links = [((185, 91), (110, 143)), ((265, 91), (340, 143)), ((110, 225), (185, 269)), ((340, 225), (265, 269))]
    for (x1, y1), (x2, y2) in links:
        s.arrow(x1, y1, x2, y2, color="blue", sw=1.6, head="both")
    s.box(6, 8, 120, 82, "universidad e instituto de la cerámica; normas; promoción de exportaciones", title="Gobierno", tone="dashed", size=9.5, title_size=10.5)
    s.box(6, 270, 120, 86, "auges y crisis de la construcción; choques en el precio de la energía", title="Azar", tone="dashed", size=9.5, title_size=10.5)
    s.arrow(127, 49, 138, 49, color="muted", sw=1.3, dash="3 3")
    s.arrow(127, 313, 138, 313, color="muted", sw=1.3, dash="3 3")
    s.text(320, 40, "↔ los cuatro se refuerzan", size=10, color="blue", italic=True, anchor="start")
    s.text(320, 54, "entre sí: un sistema", size=10, color="blue", italic=True, anchor="start")

    rx = 468
    s.text(rx + 80, 16, "Por qué compensa un clúster", size=11.5, bold=True)
    gains = [("Productividad", "proveedores, trabajadores, datos e infraestructuras están cerca"),
             ("Innovación", "los centros de investigación y los rivales de al lado obligan a innovar"),
             ("Nuevas empresas", "proveedores, bancos y conocimiento abaratan empezar")]
    for i, (t, d) in enumerate(gains):
        y = 28 + i * 74
        s.box(rx, y, 162, 64, d, title=t, tone="green", size=10, title_size=11)
    s.box(rx, 254, 162, 102, "El calzado de Elche y Alicante (Shoes of Spain); el clúster gallego de automoción en torno a Vigo (CEAGA)",
          title="Ejemplos de la asignatura", tone="grey", size=10, title_size=10.5)
    return s.render()


def mini_diamond():
    s = Svg(200, 110, "Un rombo con cuatro vértices: factores, demanda, sectores relacionados y rivalidad.")
    top, right, bot, left = (100, 22), (146, 57), (100, 92), (54, 57)
    s.polygon([top, right, bot, left], fill=C["blue_s"], stroke=C["blue"], sw=1.6)
    for x, y in (top, right, bot, left):
        s.circle(x, y, 5, tone="solid_blue")
    s.text(100, 13, "rivalidad", size=9.5, bold=True)
    s.text(100, 106, "sectores relacionados", size=9.5, bold=True)
    s.text(45, 61, "factores", size=9.5, bold=True, anchor="end")
    s.text(155, 61, "demanda", size=9.5, bold=True, anchor="start")
    s.text(100, 61, "lugar", size=9.5, color="blue", italic=True)
    return s.render()


# ------------------------------------------------------------------ 3.5 grupos estratégicos
def fig_groups():
    s = Svg(640, 336, "Mapa de grupos estratégicos del mercado de hamburguesas y comida rápida: precio por ticket frente a ámbito geográfico, "
                      "con cinco grupos y dos barreras de movilidad; a la derecha, tres reglas para leer el mapa.")
    x0, y0, w, h = 78, 14, 382, 270
    s.rect(x0, y0, w, h, fill="white", stroke="light", rx=4)
    s.arrow(x0, y0 + h + 10, x0 + w, y0 + h + 10, color="muted", sw=1.2)
    s.text(x0 + w / 2, y0 + h + 40, "Precio por ticket", size=11, bold=True)
    for t, fx in (("bajo", 0.12), ("medio", 0.5), ("alto", 0.88)):
        s.text(x0 + fx * w, y0 + h + 24, t, size=10, color="muted")
    s.arrow(x0 - 10, y0 + h, x0 - 10, y0, color="muted", sw=1.2)
    s.vtext(x0 - 60, y0 + h / 2, "Ámbito geográfico", size=11)
    for t, fy in (("global", 0.15), ("nacional", 0.5), ("local", 0.87)):
        s.text(x0 - 16, y0 + fy * h + 4, t, size=10, color="muted", anchor="end")
    groups = [
        (172, 60, 86, 31, "blue", "Comida rápida global", "McDonald's, Burger King, KFC"),
        (205, 134, 72, 26, "purple", "Pizza a domicilio", "Domino's, Telepizza"),
        (378, 118, 72, 30, "orange", "Hamburguesa gourmet", "Five Guys, Goiko"),
        (170, 232, 70, 26, "green", "Solo a domicilio", "cocinas virtuales"),
        (360, 246, 88, 26, "red", "Hamburgueserías de barrio", "uno o dos locales"),
    ]
    for gx, gy, rx_, ry_, c, t, ex in groups:
        _ellipse(s, gx, gy, rx_, ry_, C[c + "_s"], C[c])
        s.text(gx, gy - 2, t, size=10.5, bold=True, color=c)
        s.text(gx, gy + 12, ex, size=10, color="fg")
    # barreras de movilidad: cada flecha sale del contorno de su grupo y se detiene 1,5 px antes del contorno del grupo de destino
    s.line(292, 168, 456, 168, color="fg", sw=2, dash="6 4")
    tx, ty = _ell_hit(366, 219, 378, 118, 72, 30)
    s.arrow(366, 219, tx, ty, color="red", sw=1.5)
    s.text(361, 186, "capital, sistemas,", size=9.5, color="red", anchor="end", bold=True)
    s.text(361, 198, "marca", size=9.5, color="red", anchor="end", bold=True)
    s.line(266, 30, 266, 100, color="fg", sw=2, dash="6 4")
    tx, ty = _ell_hit(259, 66, 378, 118, 72, 30)
    s.arrow(259, 66, tx, ty, color="blue", sw=1.5)
    s.text(273, 42, "suministro fresco,", size=9.5, color="blue", anchor="start", bold=True)
    s.text(273, 54, "imagen premium", size=9.5, color="blue", anchor="start", bold=True)
    s.text(x0 + 4, y0 + h - 6, "líneas discontinuas = barreras de movilidad", size=9.5, color="muted", italic=True, anchor="start")

    rx = 482
    rules = [("Rivalidad", "es máxima dentro de un grupo: mismos clientes, mismas armas", "red"),
             ("Barreras de movilidad", "protegen el beneficio de un grupo, como las barreras de entrada protegen a un sector", "blue"),
             ("Espacios vacíos", "son oportunidades, o trampas sin demanda", "green")]
    for i, (t, d, tone) in enumerate(rules):
        s.box(rx, 14 + i * 92, 148, 82, d, title=t, tone=tone, size=10, title_size=11)
    return s.render()


def fig_ci():
    s = Svg(640, 326, "Análisis de la competencia: los objetivos futuros, la estrategia actual, los supuestos y las capacidades llevan al perfil "
                      "de respuesta del rival; a la derecha, señales públicas y lo que sugieren; abajo, el límite ético.")
    comps = [("Objetivos futuros", "¿qué le mueve? crecimiento, margen, cuota"), ("Estrategia actual", "¿cómo compite hoy?"),
             ("Supuestos", "¿qué cree de sí mismo y del mercado?"), ("Capacidades", "fortalezas y debilidades")]
    for i, (t, d) in enumerate(comps):
        y = 14 + i * 58
        s.box(14, y, 190, 50, d, title=t, tone="white", size=10, title_size=10.5)
        s.arrow(205, y + 25, 237, y + 25, color="blue", sw=1.3)
    s.box(238, 14, 150, 224, "¿Está satisfecho?\n¿Qué hará ahora?\n¿Dónde es débil?\n¿Qué le provoca más?", title="Perfil de respuesta",
          tone="solid_blue", size=10.5, title_size=11.5)
    s.arrow(407, 126, 389, 126, color="blue", sw=1.4)
    rx = 408
    s.text(rx + 112, 12, "Señal pública → lo que sugiere", size=10.5, bold=True)
    sig = [("12 ofertas de empleo de apps en 3 meses", "relanzamiento de la app antes de un año"),
           ("licencias para 20 autoservicios en rondas", "una apuesta por las afueras"),
           ("menú económico rebajado un 10% dos veces", "pierde clientes: ¿guerra de precios?"),
           ("más publicaciones de producto cada semana", "lanzamiento cercano (ejemplo de clase)")]
    for i, (a, b) in enumerate(sig):
        y = 20 + i * 56
        s.box(rx, y, 224, 26, a, tone="grey", size=10, pad=4)
        s.text(rx + 8, y + 42, "→ " + b, size=10, bold=True, color="orange", anchor="start")
    s.box(14, 252, 612, 66, "recoger datos públicos → interpretar → anticipar → actuar. El límite ético: informes anuales, ofertas de empleo, "
                            "licencias, precios y redes sociales, sí; hacerse pasar por otro o quedarse con datos confidenciales, nunca.",
          title="Inteligencia competitiva", tone="orange", size=10.5, title_size=11, pad=26)
    return s.render()


def mini_groups():
    s = Svg(200, 110, "Dos grupos de empresas separados por un muro; una flecha que sale de un grupo se detiene en el muro: una barrera de movilidad.")
    _ellipse(s, 46, 56, 38, 30, C["blue_s"], C["blue"])
    _ellipse(s, 156, 56, 38, 30, C["orange_s"], C["orange"])
    for x, y in ((34, 48), (54, 44), (44, 68), (60, 62)):
        s.circle(x, y, 4, tone="solid_blue")
    for x, y in ((146, 50), (166, 46), (158, 68)):
        s.circle(x, y, 4, tone="solid_orange")
    for i in range(5):
        s.rect(96, 18 + i * 15, 10, 13, fill=C["muted"], stroke=C["muted"], rx=1)
    s.arrow(68, 56, 92, 56, color="red", sw=1.6)
    s.text(100, 104, "barrera de movilidad", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 3.6 tamaño de mercado
def fig_sizing():
    s = Svg(640, 400, "Tamaño de mercado por dos vías: top-down, de 2,0 millones de adultos a 200.000 clientes y 60 millones de euros; "
                      "bottom-up, de 400 restaurantes a 63 millones de euros; triangulado en unos 60 millones; después TAM 60, SAM 18 y SOM 0,9 millones.")
    s.text(160, 16, "Top-down: desde la demanda", size=11.5, bold=True, color="blue")
    s.text(480, 16, "Bottom-up: desde la oferta", size=11.5, bold=True, color="orange")
    td = [("2,0 M de adultos de 18 a 65 años", 250, "grey"), ("800.000 piden a domicilio", 200, "grey"), ("200.000 clientes objetivo", 170, "grey"),
          ("60 M€ al año", 150, "solid_blue")]
    tl = ["× 40% piden al menos una vez al mes", "× 25% quieren bowls saludables", "× 24 pedidos × 12,5 €"]
    bu = [("400 restaurantes que venden bowls", 250, "grey"), ("14.000 pedidos al día", 200, "grey"), ("5,04 M de pedidos al año", 170, "grey"),
          ("63 M€ al año", 150, "solid_orange")]
    bl = ["× 35 pedidos al día cada uno", "× 360 días", "× 12,5 € de ticket medio"]
    for (items, labs, cx, col) in ((td, tl, 160, "blue"), (bu, bl, 480, "orange")):
        for i, (t, w, tone) in enumerate(items):
            y = 28 + i * 58
            s.box(cx - w / 2, y, w, 32, t, tone=tone, size=11, bold=True)
            if i < 3:
                s.arrow(cx, y + 33, cx, y + 57, color=col, sw=1.5)
                s.text(cx + 8, y + 49, labs[i], size=10, color=col, anchor="start", bold=True)
    s.arrow(237, 220, 300, 263, color="blue", sw=1.4)
    s.arrow(403, 220, 340, 263, color="orange", sw=1.4)
    s.box(170, 264, 300, 40, "Triangular: 60 frente a 63, un 5% de diferencia → mercado ≈ **60 M€**", tone="green", size=11.5)
    s.text(320, 320, "Del mercado a lo que puedes ganar", size=11, bold=True)
    bars = [("TAM 60 M€: toda la ciudad", 600, "blue"), ("SAM 18 M€: 3 distritos que podemos atender (30%)", 330, "orange"),
            ("SOM 0,9 M€: 5% del SAM en el año 3", 120, "green")]
    for i, (t, w, tone) in enumerate(bars):
        y = 328 + i * 23
        f = {"blue": C["blue_s"], "orange": C["orange_s"], "green": C["green_s"]}[tone]
        s.rect(20, y, w, 20, fill=f, stroke=TONE_COL[tone], rx=4)
        # una etiqueta que no cabe en su barra va justo a su derecha
        inside = text_width(t, 10.5, True) * 1.08 + 16 < w
        s.text(28 if inside else 20 + w + 8, y + 14, t, size=10.5, bold=True, anchor="start", color=TONE_COL[tone])
    return s.render()


def mini_sizing():
    s = Svg(200, 110, "Dos flechas se encuentran en una cifra: top-down 60 desde arriba y bottom-up 63 desde abajo dan unos 60 millones.")
    s.arrow(70, 6, 70, 38, color="blue", sw=2)
    s.text(80, 22, "top-down 60 M€", size=9.5, color="blue", bold=True, anchor="start")
    s.box(24, 40, 92, 28, "≈ 60 M€", tone="solid_green", size=11, bold=True, rx=6, pad=2)
    s.arrow(70, 104, 70, 70, color="orange", sw=2)
    s.text(80, 92, "bottom-up 63 M€", size=9.5, color="orange", bold=True, anchor="start")
    s.text(124, 52, "diferencia\ndel 5% ✓", size=9.5, color="green", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo
def fig_env_chain():
    """Apoyo de 3.1.1: una tendencia dura llevada hasta una cifra, una tendencia blanda convertida en escenario."""
    s = Svg(640, 300, "Dos cadenas de impacto para una empresa de hamburguesas: una tendencia dura (el envejecimiento) va del entorno general "
                      "al sector y a la empresa y da un −4,5% de visitas; una tendencia blanda (un posible impuesto a la comida) acaba en un "
                      "escenario, no en una previsión.")
    xs, bw = [104, 241, 378, 515], 114
    for x, h in zip(xs, ["Entorno general", "Sector (específico)", "La empresa (caso)", "Efecto en resultados"]):
        s.text(x + bw / 2, 22, h, size=10.5, bold=True, color="muted")
    rows = [
        (34, ("Tendencia dura", "un hecho medible"),
         [("blue", "Envejecimiento", "población menor de 30 años −10% en diez años"),
          ("orange", "Menos clientes jóvenes", "se reduce el segmento central de la comida rápida"),
          ("white", "Evidencia", "el caso dice que los menores de 30 son el 45% de las visitas"),
          ("red", "−4,5% de visitas", "45% × −10%, si nada cambia")]),
        (136, ("Tendencia blanda", "un suceso probable"),
         [("blue", "Impuesto a la comida", "puede llegar un impuesto a los ultraprocesados"),
          ("orange", "Precios al alza", "la demanda se desplaza a comidas más ligeras"),
          ("white", "Exposición", "los menús principales soportarían el impuesto"),
          ("purple", "Un escenario", "no una previsión: recetas más ligeras listas para lanzar")]),
    ]
    for y, (lt, lb), cells in rows:
        s.box(10, y, 84, 86, lb, title=lt, tone="grey", size=10, title_size=10.5)
        for i, (x, (tone, t, b)) in enumerate(zip(xs, cells)):
            s.box(x, y, bw, 86, b, title=t, tone=tone, size=10, title_size=10.5)
            if i:
                s.arrow(x - 22, y + 43, x - 1, y + 43, color="muted", sw=1.4)
    s.box(10, 238, 620, 52, "**Por tanto**: escribe la cadena tendencia → sector → empresa → cifra.\nAquí: impulsar desayunos y café para recuperar "
                            "el 4,5% de visitas y tener lista una respuesta al impuesto.", tone="green", size=10.5)
    return s.render()


PESTEL_DIMS = [("Político", [-1]), ("Económico", [1, -1]), ("Sociocultural", [-2, 1]), ("Tecnológico", [2]),
               ("Ecológico", [-1]), ("Legal", [0])]


def fig_pestel_sum():
    """Apoyo de 3.2.1: las ocho notas de la diapositiva principal sumadas por dimensión."""
    s = Svg(640, 306, "Las ocho notas del PESTEL agrupadas por dimensión en un gráfico de barras divergentes: político menos 1, económico 0, "
                      "sociocultural menos 1, tecnológico más 2, ecológico menos 1, legal 0; las oportunidades suman más 4, las amenazas "
                      "menos 5, neto menos 1.")
    ax, k, y0, rh = 300, 50, 40, 36
    s.text(104, 24, "Dimensión", size=10.5, bold=True, color="muted", anchor="end")
    s.text(112, 24, "Notas", size=10.5, bold=True, color="muted", anchor="start")
    s.text(ax - k * 1.2, 24, "← amenaza", size=10.5, bold=True, color="red")
    s.text(ax, 24, "neto", size=10.5, bold=True, color="muted")
    s.text(ax + k * 1.3, 24, "oportunidad →", size=10.5, bold=True, color="green")
    for v in (-2, -1, 1, 2):
        s.line(ax + k * v, y0 - 4, ax + k * v, y0 + 6 * rh - 4, color="light", sw=1, dash="3 3")
    s.line(ax, y0 - 4, ax, y0 + 6 * rh - 4, color="muted", sw=1.4)
    for v in (-2, -1, 0, 1, 2):
        s.text(ax + k * v, y0 + 6 * rh + 12, "%+d" % v if v else "0", size=10, color="muted")
    for i, (dim, scs) in enumerate(PESTEL_DIMS):
        y = y0 + i * rh
        net = sum(scs)
        s.text(104, y + 14, dim, size=10.5, bold=True, anchor="end")
        s.text(112, y + 14, " ".join("%+d" % v if v else "0" for v in scs).replace("-", "−"), size=10.5, color="muted", anchor="start")
        if net:
            tone = "green" if net > 0 else "red"
            x = ax if net > 0 else ax + k * net
            s.rect(x, y + 1, abs(k * net), 18, fill=tone, stroke=tone, rx=3, opacity=0.85)
            s.text(ax + k * net + (6 if net > 0 else -6), y + 14, ("%+d" % net).replace("-", "−"), size=11, bold=True,
                   color=tone, anchor="start" if net > 0 else "end")
        else:
            s.text(ax + 6, y + 14, "0", size=11, bold=True, color="muted", anchor="start")
    s.box(430, 36, 200, 70, "+1 menús económicos,\n+1 comer fuera, +2 digital = **+4**", title="Oportunidades", tone="green", size=10.5, title_size=11)
    s.box(430, 114, 200, 70, "−1 publicidad, −1 salarios,\n−2 salud, −1 envases = **−5**", title="Amenazas", tone="red", size=10.5, title_size=11)
    s.box(430, 192, 200, 70, "+4 − 5 = **−1**: un entorno mixto; lee la forma, no solo la suma", title="Perfil neto", tone="blue",
          size=10.5, title_size=11)
    s.text(320, 294, "Mayor oportunidad: tecnológica (+2). Mayor amenaza: conciencia de salud (−2). Las dos van primero en el DAFO.",
           size=10.5, color="fg")
    return s.render()


def fig_concentration():
    """Apoyo de 3.3.1: CR4 y HHI calculados a partir de las cuotas de mercado, antes y después de una fusión."""
    s = Svg(640, 304, "Cuotas de mercado en barras apiladas: A 30%, B 25%, C 20%, D 10% y 15 pequeñas empresas con un 1% cada una dan un CR4 "
                      "del 85% y un HHI de 2.040; si D compra C, la nueva empresa tiene un 30% y el HHI sube 400 puntos hasta 2.440.")
    k = 6

    def bar(y, segs):
        x = 20
        for lab, v, fill, tc in segs:
            s.rect(x, y, k * v, 30, fill=fill, stroke="white", rx=3, sw=1.5)
            s.text(x + k * v / 2, y + 15, lab, size=10.5, bold=True, color=tc, valign="middle")
            x += k * v

    s.text(20, 18, "Hoy: cuotas de mercado (un sector ilustrativo)", size=11, bold=True, anchor="start")
    bar(26, [("A 30%", 30, C["blue"], "#ffffff"), ("B 25%", 25, C["blue_s"], C["fg"]), ("C 20%", 20, C["purple_s"], C["fg"]),
             ("D 10%", 10, C["orange_s"], C["fg"]), ("15 empresas\n× 1%", 15, C["grey"], C["muted"])])
    s.text(20, 78, "CR4 = 30 + 25 + 20 + 10 = **85%**", size=11, anchor="start")
    s.text(20, 98, "HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = **2.040**", size=11, anchor="start")
    s.text(20, 132, "Si D compra C", size=11, bold=True, anchor="start")
    bar(140, [("A 30%", 30, C["blue"], "#ffffff"), ("B 25%", 25, C["blue_s"], C["fg"]), ("C + D 30%", 30, C["orange_s"], C["fg"]),
              ("15 empresas\n× 1%", 15, C["grey"], C["muted"])])
    s.text(20, 192, "HHI = 900 + 625 + 30² + 15 = 900 + 625 + 900 + 15 = **2.440**: sube **400** puntos (2 × 20 × 10)", size=11, anchor="start")
    s.box(20, 210, 296, 84, "CR4 del 85%: pocos grandes que se vigilan entre sí; la rivalidad tiende a ir hacia la marca y el servicio, pero "
                            "una guerra de precios dañaría a los cuatro.", title="Lectura del mercado actual", tone="blue", size=10.5, title_size=11)
    s.box(326, 210, 294, 84, "dos líderes del 30% en vez de uno: la rivalidad baja, y un salto de 400 puntos es el tipo de operación que una "
                             "autoridad de competencia examina con lupa.", title="Lectura de la operación", tone="orange", size=10.5, title_size=11)
    return s.render()


def fig_diamond_score():
    """Apoyo de 3.4.1: los cuatro vértices puntuados para una ubicación candidata y la mejora del más débil."""
    s = Svg(640, 292, "Un radar con forma de diamante: rivalidad 4, demanda 4, sectores relacionados 5 y condiciones de los factores 2 dan "
                      "una media de 3,75; un programa de formación sube las condiciones de los factores a 4 y la media a 4,25.")
    cx, cy, u = 210, 152, 20.8
    axes = {"riv": (0, -1), "dem": (1, 0), "rel": (0, 1), "fac": (-1, 0)}
    for lvl in range(1, 6):
        s.polygon([(cx + dx * u * lvl, cy + dy * u * lvl) for dx, dy in axes.values()], fill="white", stroke=C["light"], sw=1)
    for dx, dy in axes.values():
        s.line(cx, cy, cx + dx * u * 5, cy + dy * u * 5, color="light", sw=1)
    now = {"riv": 4, "dem": 4, "rel": 5, "fac": 2}
    fix = dict(now, fac=4)
    s.polygon([(cx + dx * u * fix[a], cy + dy * u * fix[a]) for a, (dx, dy) in axes.items()], fill="none", stroke=C["green"], sw=1.6)
    s.raw('<polygon points="%s" fill="%s" fill-opacity="0.75" stroke="%s" stroke-width="1.8"/>' % (
        " ".join("%.1f,%.1f" % (cx + dx * u * now[a], cy + dy * u * now[a]) for a, (dx, dy) in axes.items()), C["blue_s"], C["blue"]))
    for a, (dx, dy) in axes.items():
        s.circle(cx + dx * u * now[a], cy + dy * u * now[a], 4, tone="solid_blue")
    s.circle(cx - u * 4, cy, 4, tone="solid_green")
    s.arrow(cx - u * 2 - 6, cy - 8, cx - u * 4 + 6, cy - 8, color="green", sw=1.4)
    s.text(cx, 36, "Estrategia, estructura, rivalidad: 4", size=10.5, bold=True)
    s.text(cx, 274, "Sectores relacionados y de apoyo: 5", size=10.5, bold=True)
    s.text(cx + u * 5 + 8, cy - 3, "Condiciones", size=10.5, bold=True, anchor="start")
    s.text(cx + u * 5 + 8, cy + 11, "de la demanda: 4", size=10.5, bold=True, anchor="start")
    s.text(cx - u * 5 - 8, cy - 3, "Condiciones", size=10.5, bold=True, anchor="end")
    s.text(cx - u * 5 - 8, cy + 11, "de los factores: 2", size=10.5, bold=True, anchor="end", color="red")
    s.text(cx - u * 5 - 8, cy + 27, "→ 4 con formación", size=10, bold=True, anchor="end", color="green")
    s.text(12, 18, "Una ubicación candidata,", size=10, color="muted", italic=True, anchor="start")
    s.text(12, 31, "notas ilustrativas", size=10, color="muted", italic=True, anchor="start")
    s.box(430, 24, 200, 80, "cada uno con evidencia del caso; aquí rivalidad 4, demanda 4, sectores relacionados 5, factores 2",
          title="Puntúa cada vértice de 1 a 5", tone="blue", size=10.5, title_size=11)
    s.box(430, 112, 200, 56, "(2 + 4 + 4 + 5) / 4 = **3,75**: sólido, con un vértice débil", title="Media actual", tone="white",
          size=10.5, title_size=11)
    s.box(430, 176, 200, 96, "sin mano de obra especializada: la formación con la universidad local sube los factores a 4:\n"
                             "(4 + 4 + 4 + 5) / 4 = **4,25**", title="Corrige el vértice débil", tone="green", size=10.5, title_size=11)
    return s.render()


GROUP_DOTS = [  # color, precio, calidad, ámbito (0-1)
    ("blue", 0.14, 0.18, 0.86), ("blue", 0.24, 0.26, 0.80),
    ("purple", 0.32, 0.36, 0.52), ("purple", 0.40, 0.42, 0.58),
    ("orange", 0.80, 0.80, 0.56), ("orange", 0.88, 0.86, 0.48),
    ("green", 0.20, 0.30, 0.16), ("red", 0.74, 0.70, 0.14), ("red", 0.84, 0.78, 0.22),
]

def fig_group_axes():
    """Apoyo de 3.5.1: las mismas nueve empresas con un mal par de ejes y con uno bueno."""
    s = Svg(640, 324, "Las mismas nueve empresas de hamburguesas y comida rápida en dos mapas: con precio frente a calidad todas caen en una "
                      "diagonal y no aparecen grupos; con precio frente a ámbito geográfico se separan en cinco grupos.")
    plots = [(60, "Precio × calidad: ejes que se mueven juntos", "red", "calidad", 2),
             (380, "Precio × ámbito: ejes que separan", "green", "ámbito geográfico", 3)]
    py0, ph, pw = 40, 186, 230
    for x0, title, col_, ylab, yi in plots:
        s.text(x0 + pw / 2, 22, title, size=11, bold=True, color=col_)
        s.rect(x0, py0, pw, ph, fill="grey", stroke="light", rx=4)
        s.arrow(x0, py0 + ph + 8, x0 + pw, py0 + ph + 8, color="muted", sw=1.2)
        s.text(x0 + pw / 2, py0 + ph + 24, "precio por ticket", size=10, color="muted")
        s.arrow(x0 - 8, py0 + ph, x0 - 8, py0, color="muted", sw=1.2)
        s.vtext(x0 - 18, py0 + ph / 2, ylab, size=10, color="muted", bold=False)
        if yi == 2:
            s.line(x0 + 10, py0 + ph - 10, x0 + pw - 10, py0 + 10, color="red", sw=1.2, dash="4 3")
        else:
            for (ex, ey, erx, ery, tone) in [(0.19, 0.83, 0.12, 0.10, "blue"), (0.36, 0.55, 0.10, 0.09, "purple"), (0.84, 0.52, 0.10, 0.09, "orange"),
                                             (0.20, 0.16, 0.07, 0.08, "green"), (0.79, 0.18, 0.11, 0.09, "red")]:
                _ellipse(s, x0 + ex * pw, py0 + (1 - ey) * ph, erx * pw, ery * ph, C[tone + "_s"], C[tone], sw=1.2)
        for d in GROUP_DOTS:
            s.circle(x0 + d[1] * pw, py0 + (1 - d[yi]) * ph, 5.5, fill=C[d[0]], stroke=C[d[0]])
    s.text(70, 62, "todas en una diagonal:", size=10, color="red", bold=True, anchor="start")
    s.text(70, 75, "no aparecen grupos", size=10, color="red", bold=True, anchor="start")
    legend = [[("blue", "comida rápida global"), ("purple", "pizza a domicilio"), ("orange", "hamburguesa gourmet")],
              [("green", "solo a domicilio"), ("red", "hamburgueserías de barrio")]]
    for r, items in enumerate(legend):
        lx, ly = 60, 266 + r * 18
        for c, t in items:
            s.circle(lx + 5, ly, 5, fill=C[c], stroke=C[c])
            s.text(lx + 14, ly + 4, t, size=10, color="muted", anchor="start")
            lx += 24 + text_width(t, 10) + 12
    s.text(320, 314, "Cuantifica la separación: un ticket gourmet de 16 € frente a 8 € en la comida rápida global es el doble de precio.", size=10.5)
    return s.render()


def fig_som_calc():
    """Apoyo de 3.6.1: TAM, SAM y SOM a escala, y el TAM con tres años de crecimiento."""
    s = Svg(640, 304, "Barras a escala: TAM 60 millones de euros, SAM 18 millones (30%), SOM 0,9 millones (5% del SAM, 1,5% del TAM); "
                      "con un crecimiento del 12% anual, el TAM llega a 84 millones en tres años.")
    k = 9
    s.text(630, 18, "barras a escala", size=10, color="muted", italic=True, anchor="end")
    rows = [(18, "**TAM** = gasto de toda la ciudad en bowls saludables a domicilio = **60 M€** al año", 60, "blue", "60 M€"),
            (72, "**SAM** = TAM × 30% (los 3 distritos que podemos atender) = 60 × 0,30 = **18 M€**", 18, "orange", "18 M€"),
            (126, "**SOM** = SAM × 5% (una cuota realista en el año 3) = 18 × 0,05 = **0,9 M€**", 0.9, "green", "0,9 M€ = 1,5% del TAM")]
    for y, t, v, tone, lab in rows:
        s.text(20, y, t, size=11, anchor="start")
        s.rect(20, y + 8, max(k * v, 2), 20, fill=tone + "_s", stroke=tone, rx=3)
        s.text(20 + max(k * v, 2) + 8, y + 22, lab, size=10.5, bold=True, color=tone, anchor="start")
    s.box(20, 196, 300, 92, "si el segmento crece un 12% al año: TAM en 3 años = 60 × 1,12³ = 60 × 1,405 = **84 M€**. Con el SAM aún en el "
                             "30% y la misma cuota del 5%, el SOM llega a unos **1,3 M€**.", title="Añade el crecimiento", tone="blue",
          size=10.5, title_size=11)
    s.text(490, 196, "TAM por año (M€), +12% anual", size=10.5, bold=True)
    s.vbars(360, 204, 260, 92, [("hoy", 60, "blue"), ("año 1", 67.2, "blue"), ("año 2", 75.3, "blue"), ("año 3", 84.3, "green")],
            fmt="{:.0f}")
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="Entorno general y entorno específico",
        lead="El entorno tiene dos capas: las fuerzas macro que afectan a todas las empresas y el sector en el que la empresa compite. Leer las dos es la tarea de una empresa atenta al entorno.",
        mini=mini_environments(),
        gl="General = tendencias PESTEL que nadie controla; específico = el sector y sus cinco fuerzas; observar, controlar y vigilar a los rivales.",
        steps=[dict(
            id="u3-environments",
            title="Dos capas de entorno y cómo las vigila una empresa",
            kp="El <b>entorno general</b> es el sistema socioeconómico que rodea a la empresa: factores demográficos, socioculturales, "
               "político-legales, tecnológicos, económicos y globales, difíciles de prever e imposibles de controlar. El <b>entorno específico "
               "(o competitivo)</b> es la parte más cercana a la actividad de la empresa: rivales, clientes, proveedores, competidores potenciales "
               "y sustitutos. Más allá de ambos queda el entorno no relevante. Una empresa atenta al entorno alimenta sus previsiones con la "
               "<b>observación del entorno</b> (scanning), el <b>control del entorno</b> (monitoring) y la <b>inteligencia competitiva</b>.",
            ft="Dos capas de entorno y la empresa que las vigila",
            side=["Se lee del centro hacia fuera: la empresa, su sector (cinco fuerzas, 3.3.1) y después la capa macro (PESTEL, 3.2.1).",
                  "Columna derecha: tres formas de vigilar que terminan en previsiones; las previsiones se convierten en las O y A del DAFO (4.1.1)."],
            figs=[dict(t="La cadena de impacto: de una tendencia a una cifra", fig=fig_env_chain(),
                       cap="Cifras ilustrativas. Fila superior: una tendencia dura llevada hasta una cifra. Fila inferior: una tendencia blanda convertida en un escenario.",
                       side=["Cada fila se lee de izquierda a derecha: una tendencia solo cuenta cuando llega a las cifras de la propia empresa.",
                             "Las tendencias duras llevan un cálculo (45% × −10% = −4,5%); las blandas, un escenario, como hace el control del entorno (diapositiva principal).",
                             "El −4,5% es la evidencia que convierte el envejecimiento en una amenaza puntuada en el perfil estratégico (3.2.1)."])],
            fig=fig_environments(),
            cap="Izquierda: las dos capas que rodean a la empresa, cada una con su herramienta. Derecha: las tres entradas que convierten las señales en previsiones para la estrategia.",
            how=[
                "Todo análisis externo empieza delimitando la frontera: qué sector, qué segmento, qué geografía. Para McDonald's en España el "
                "entorno específico es el sector de los restaurantes de comida rápida: Burger King, Telepizza, KFC o Goiko como rivales, los "
                "comensales y las plataformas de reparto como clientes, los procesadores de carne y de patata como proveedores. Lo que afecta por "
                "igual a todos los restaurantes y comercios (la inflación, el envejecimiento de la población, un impuesto a las bebidas azucaradas) "
                "pertenece al entorno general.",
                "Las tres entradas cumplen funciones distintas. La observación vigila a lo ancho para detectar el cambio pronto, antes de que "
                "aparezca en las cifras. El control sigue las tendencias ya detectadas: las <b>tendencias duras</b> son hechos medibles (el peso de "
                "la población mayor de 65 años sube cada año) y las <b>tendencias blandas</b> son sucesos probables (puede llegar un impuesto a los "
                "alimentos ultraprocesados). La inteligencia competitiva recoge e interpreta datos de los rivales para anticipar sus movimientos y "
                "acortar el tiempo de respuesta, siempre por medios éticos (3.5.1).",
                "En el examen, cuando una pregunta habla de «entorno» o de «factores externos», organiza la respuesta en estas dos capas y nombra la "
                "herramienta de cada una. Una tendencia solo cuenta por su efecto en el sector, así que escribe la cadena: el envejecimiento "
                "(general) importa a una cadena de hamburgueserías porque reduce su segmento central de clientes jóvenes y desplaza la demanda "
                "hacia otras ocasiones, como el desayuno y el café; si el caso dice que los menores de 30 años hacen el 45% de las visitas, esa "
                "cifra es tu evidencia.",
            ],
            trap="No metas a los rivales ni a los clientes en el PESTEL: son el entorno específico (cinco fuerzas). Y no todas las tendencias "
                 "importan: quédate con las 5–6 que cambian los resultados de esta empresa, cada una con su evidencia.",
            more='<div class="tbl"><table><thead><tr><th>Capa</th><th>Qué contiene</th><th>Herramienta</th><th>Pregunta de examen</th></tr></thead><tbody>'
                 "<tr><td>General</td><td>Político, económico, sociocultural, tecnológico, ecológico, legal; demográfico y global</td><td>PESTEL, perfil estratégico, Diamante</td><td>¿Qué tendencias afectan a la empresa?</td></tr>"
                 "<tr><td>Específico</td><td>Rivales, clientes, proveedores, competidores potenciales, sustitutos</td><td>Cinco fuerzas, grupos estratégicos</td><td>¿Es atractivo el sector? ¿Quiénes son los rivales?</td></tr>"
                 "<tr><td>Vigilancia</td><td>Observación, control (tendencias duras y blandas), inteligencia competitiva</td><td>Previsiones y escenarios</td><td>¿Qué cambiará y qué harán los rivales?</td></tr>"
                 "</tbody></table></div>",
            sm=["Entorno <b>general</b>: tendencias macro que ninguna empresa controla → PESTEL y perfil estratégico del entorno.",
                "Entorno <b>específico</b>: rivales, clientes, proveedores, entrantes y sustitutos → cinco fuerzas y grupos estratégicos.",
                "La observación (detectar), el control (tendencias duras y blandas) y la inteligencia competitiva (rivales) alimentan las previsiones."],
            rule="Primero delimita la frontera: qué sector, qué segmento, qué geografía.",
        )],
    ),
    dict(
        title="El PESTEL y el perfil estratégico del entorno",
        lead="El PESTEL enumera los factores macro; el perfil estratégico puntúa cada uno de muy negativo a muy positivo, y así la lista se convierte en un diagnóstico.",
        mini=mini_pestel(),
        gl="Puntúa cada factor PESTEL de muy negativo a muy positivo y une los puntos: el perfil muestra las amenazas y las oportunidades.",
        steps=[dict(
            id="u3-pestel",
            title="Puntuar el entorno: comida rápida de hamburguesas en Europa",
            kp="El <b>PESTEL</b> repasa seis dimensiones del entorno general: política, económica, sociocultural, tecnológica, ecológica y legal. "
               "La asignatura lo convierte en el <b>perfil estratégico del entorno</b>: se fija el ámbito geográfico, se eligen las variables clave "
               "de cada dimensión y se puntúa cada una en cinco niveles, de muy negativo (MN) a muy positivo (MP), pasando por indiferente (I). "
               "Al unir las puntuaciones se dibuja el perfil.",
            ft="Perfil estratégico: ocho factores PESTEL puntuados de −2 a +2",
            side=["Cada punto es un factor: a la izquierda del centro, una amenaza; a la derecha, una oportunidad. Lee primero los extremos: salud −2, digital +2.",
                  "Los factores puntuados son las O y A del DAFO (4.1.1); los dos extremos dan sus primeros cruces."],
            figs=[dict(t="El cálculo: el perfil sumado por dimensión", fig=fig_pestel_sum(),
                       cap="Las ocho notas de la diapositiva principal agrupadas por dimensión. El −1 neto esconde +4 de oportunidades y −5 de amenazas.",
                       side=["Las barras muestran la nota neta de cada dimensión; la columna gris enumera las notas de los factores que hay detrás.",
                             "Cita los dos totales, +4 y −5, no solo el −1 neto: una suma cercana a cero puede esconder fuerzas intensas en los dos sentidos.",
                             "La misma cautela que con la media de las cinco fuerzas (3.3.1): son los extremos, no la media, los que mueven la estrategia."])],
            fig=fig_pestel(),
            cap="Perfil estratégico del entorno europeo de la comida rápida de hamburguesas tal como lo afronta McDonald's. Las tendencias son "
                "públicas; las notas son el juicio de un analista. Los puntos de la izquierda son amenazas; los de la derecha, oportunidades.",
            how=[
                "Primero fija el ámbito (Europa, España, una región); después elige una o dos variables por dimensión que muevan los ingresos o "
                "los costes de esta empresa, no variables genéricas. Para una cadena de hamburgueserías: la conciencia de salud y el debate sobre "
                "la obesidad (social), los límites a la publicidad de comida poco saludable dirigida a niños (política), las subidas del salario "
                "mínimo (económica), las apps, los quioscos y las plataformas de reparto (tecnológica), las normas sobre envases y la huella de "
                "carbono de la carne de vacuno (ecológica) y el etiquetado nutricional y de alérgenos (legal).",
                "Puntúa y suma: con MN = −2, N = −1, I = 0, P = +1 y MP = +2, los ocho factores de la figura suman −1, un entorno mixto con una "
                "amenaza fuerte (salud, −2) y una oportunidad fuerte (digital, +2). La forma importa más que la suma: la estrategia debe aprovechar "
                "la oportunidad más fuerte y neutralizar la amenaza más fuerte. McDonald's ha hecho públicamente las dos cosas: quioscos de "
                "autopedido, su app y acuerdos de reparto por un lado; opciones más ligeras y cambios de recetas por otro.",
                "En el examen escribe cada factor como tendencia → efecto en la empresa → signo y fuerza, con evidencia: «La inflación empuja a los "
                "hogares hacia comidas más baratas (económico): una oportunidad para los menús económicos, +1, si el caso muestra que crece la "
                "afluencia en la gama económica». Después ordénalos y di a qué dos debe responder la estrategia. El perfil es la fuente de las "
                "oportunidades y amenazas del DAFO (4.1.1).",
            ],
            trap="Un factor no es una amenaza ni una oportunidad en sí mismo: depende de la empresa. El envejecimiento es una amenaza para una "
                 "cadena construida sobre los adolescentes y una oportunidad para otra fuerte en desayunos y café. Di siempre para quién y por qué.",
            more='<div class="tbl"><table><thead><tr><th>Dimensión</th><th>Variables de las diapositivas de la asignatura</th><th>Pregunta</th></tr></thead><tbody>'
                 "<tr><td>Política</td><td>Sistema político, regulación pública, política económica, desregulación</td><td>¿Cambiarán las reglas del juego?</td></tr>"
                 "<tr><td>Económica</td><td>PIB, inflación, paro, tipos de interés, tipos de cambio, balanza de pagos</td><td>¿Gastarán más o menos los clientes, y a qué coste de capital?</td></tr>"
                 "<tr><td>Sociocultural y demográfica</td><td>Envejecimiento, distribución de la renta, incorporación de la mujer al trabajo, familias con dos ingresos, conciencia de salud y dieta, educación</td><td>¿Cómo cambian las necesidades y los hábitos?</td></tr>"
                 "<tr><td>Tecnológica</td><td>Madurez de las tecnologías, nuevas tecnologías disponibles, innovación (digital, materiales, IA)</td><td>¿Puede la tecnología crear un sustituto o recortar nuestros costes?</td></tr>"
                 "<tr><td>Ecológica</td><td>Clima, emisiones, residuos, recursos</td><td>¿Cuánto nos costará o nos aportará la sostenibilidad?</td></tr>"
                 "<tr><td>Legal</td><td>Derecho laboral, salario mínimo, protección del consumidor, etiquetado, derecho de la competencia</td><td>¿Qué debemos cumplir y cuándo?</td></tr>"
                 "<tr><td>Global</td><td>Acuerdos comerciales, economías emergentes, tipos de cambio, aranceles</td><td>¿Dónde están los nuevos mercados y los nuevos rivales?</td></tr>"
                 "</tbody></table></div>",
            sm=["Fija el ámbito, elige 1–2 variables clave por dimensión y puntúa cada una de MN (−2) a MP (+2).",
                "Lee la forma: aprovecha la oportunidad más fuerte (digital, +2) y neutraliza la amenaza más fuerte (salud, −2).",
                "Escribe cada factor como tendencia → efecto → signo, con evidencia del caso; el perfil da las O y A del DAFO."],
            rule="Una tendencia solo es una oportunidad o una amenaza para una empresa concreta: di para quién y por qué.",
        )],
    ),
    dict(
        title="Las cinco fuerzas de Porter y lo que mueve cada una",
        lead="Las cinco fuerzas deciden cuánto del valor que crea un sector se queda en sus empresas; cada fuerza tiene causas que se pueden comprobar en el caso.",
        mini=mini_five_forces(),
        gl="Entrantes, proveedores, clientes, sustitutos y rivalidad: valora cada una por sus causas; cuanto más fuertes, menos beneficio.",
        steps=[dict(
            id="u3-five-forces",
            title="Las cinco fuerzas de la comida rápida de hamburguesas, cada una con sus causas y una nota",
            kp="Las <b>cinco fuerzas de Porter</b> explican la rentabilidad de un sector: la <b>amenaza de nuevos entrantes</b>, el <b>poder de "
               "negociación de los proveedores</b> y el <b>de los clientes</b>, la <b>amenaza de productos sustitutivos</b> y la <b>rivalidad entre "
               "los competidores existentes</b>. Cuanto más fuertes son las fuerzas, menos beneficio queda para las empresas del sector.",
            ft="Cinco fuerzas de la comida rápida de hamburguesas, puntuadas de 1 a 5",
            side=["Color = intensidad: las fuerzas rojas quitan beneficio a las empresas; las verdes se lo dejan. Las flechas muestran qué hace cada fuerza al precio o al coste.",
                  "La media de 3,2 valora el sector; los factores clave de éxito (abajo a la derecha) son lo que una empresa debe dominar para ganar en él.",
                  "Cada estrategia genérica se defiende de estas fuerzas a su manera: ver 6.3.1."],
            figs=[dict(t="El cálculo: la concentración con el CR4 y el HHI", fig=fig_concentration(),
                       cap="Concentración a partir de las cuotas de mercado (ejemplo resuelto 3, más abajo): CR4 y HHI hoy, y el HHI si D compra C.",
                       side=["Longitud de la barra = cuota de mercado. El CR4 suma las cuatro mayores cuotas; el HHI eleva al cuadrado cada cuota, así que las empresas grandes pesan más.",
                             "Úsalo en la fuerza de rivalidad: un CR4 del 85% significa pocos grandes que se vigilan entre sí.",
                             "Una fusión suma 2 × s1 × s2 al HHI (aquí 400): es el salto que miran las autoridades de competencia en las fusiones y adquisiciones (7.5.1)."])],
            fig=fig_five_forces(),
            cap="Las cinco fuerzas de la comida rápida de hamburguesas en España, cada una con sus causas y una nota de 1 (débil, buena para el "
                "beneficio) a 5 (fuerte). Rojo = fuerte, naranja = media, verde = débil. La media de 3,2 apunta a un atractivo medio-bajo.",
            how=[
                "Valora cada fuerza por sus causas, no por intuición. La <b>entrada</b> depende de las barreras: economías de escala, diferenciación "
                "del producto, necesidades de capital, costes de cambio, acceso a la distribución, ventajas en costes independientes de la escala, "
                "la reacción esperada de las empresas establecidas y la regulación. Los <b>clientes</b> tienen poder cuando están concentrados o "
                "compran en volumen, el producto es estándar, cambiar es barato, sus propios márgenes son estrechos o pueden integrarse hacia "
                "atrás. Los <b>proveedores</b> tienen poder cuando unos pocos dominan, su insumo no tiene sustituto, venden a muchos sectores, el "
                "insumo es crítico para la calidad, está diferenciado o es caro cambiarlo, o pueden integrarse hacia delante.",
                "Los <b>sustitutos</b> vienen de otro sector y cumplen la misma función; ponen un techo al precio, y cuanto mejor es su relación "
                "precio-prestaciones, más bajo es el techo. La <b>rivalidad</b> es intensa con muchos competidores o con competidores parecidos, "
                "crecimiento lento, costes fijos altos, poca diferenciación o pocos costes de cambio, capacidad que se añade a grandes saltos y "
                "barreras de salida altas. Cuando el caso da cuotas de mercado, mide la concentración: cuotas del 30%, 25%, 20% y 10% dan un CR4 "
                "= 85%, así que unos pocos grandes se vigilan de cerca y las guerras de precios dañan a todos.",
                "En el examen da a cada fuerza su intensidad, la causa con evidencia del caso, la tendencia y la implicación, y concluye sobre el "
                "sector. Respuesta resuelta para la comida rápida de hamburguesas: entrantes 3 (abrir un local es barato, pero la marca, la "
                "publicidad y las mejores ubicaciones protegen a las cadenas), proveedores 2 (materias primas compradas a escala), clientes 3 (los "
                "comensales cambian sin coste; las apps de reparto concentran los pedidos y cobran comisiones), sustitutos 4 (cualquier comida "
                "rápida), rivalidad 4 (mercado maduro, promociones constantes). Media (3 + 2 + 3 + 4 + 4) / 5 = 3,2: atractivo medio-bajo, así que "
                "ganan quienes tienen escala en compras y en publicidad y una red sólida de locales. El ejercicio de la pizzería de las "
                "diapositivas sigue los mismos pasos (ejemplo resuelto 1, más abajo).",
            ],
            trap="No confundas al cliente con el consumidor final (es la cadena de supermercados, no el comprador, quien negocia con un fabricante "
                 "de alimentos), ni los sustitutos con los rivales: define primero el sector. Y las cinco fuerzas evalúan el sector, no la empresa: "
                 "«McDonald's es fuerte» no es una fuerza.",
            more='<div class="tbl"><table><thead><tr><th>Fuerza</th><th>Fuerte cuando…</th><th>Cifra que buscar en el caso</th><th>Efecto digital</th></tr></thead><tbody>'
                 "<tr><td>Nuevos entrantes</td><td>Las barreras son bajas: poca escala o poco capital necesarios, canales abiertos, marcas débiles, regulación ligera</td><td>Inversión por planta o por local, publicidad / ventas, licencias</td><td>Los canales online bajan las barreras</td></tr>"
                 "<tr><td>Clientes</td><td>Pocos clientes y grandes; producto estándar; bajo coste de cambio; posible integración hacia atrás</td><td>Peso de los 3 mayores clientes en las ventas</td><td>La comparación de precios aumenta el poder del cliente</td></tr>"
                 "<tr><td>Proveedores</td><td>Pocos proveedores; insumo crítico y diferenciado; posible integración hacia delante</td><td>Peso del insumo principal en los costes; número de proveedores</td><td>Las plataformas pueden convertirse en intermediarios poderosos</td></tr>"
                 "<tr><td>Sustitutos</td><td>Mejor relación precio-prestaciones desde otro sector; bajo coste de cambio</td><td>Precio y prestaciones del sustituto frente a los nuestros</td><td>Los productos digitales crean nuevos sustitutos</td></tr>"
                 "<tr><td>Rivalidad</td><td>Rivales numerosos o parecidos, crecimiento lento, costes fijos altos, sin diferenciación, barreras de salida altas</td><td>CR4, crecimiento del mercado, costes fijos / totales, uso de la capacidad</td><td>La transparencia intensifica la competencia en precios</td></tr>"
                 "</tbody></table></div>",
            sm=["Puntúa cada fuerza de 1 a 5 con su causa y su evidencia: entrantes (barreras), clientes y proveedores (concentración, costes de "
                "cambio, integración), sustitutos (precio-prestaciones), rivalidad (crecimiento, costes fijos, diferenciación).",
                "Comida rápida de hamburguesas: 3, 2, 3, 4, 4 → media 3,2, atractivo medio-bajo; el beneficio va a quien tiene escala.",
                "Concluye siempre sobre el atractivo del sector y lo que implica para la empresa."],
            rule="Cada fuerza necesita una intensidad, una causa con evidencia y un «por tanto…».",
        )],
    ),
    dict(
        title="El Diamante de Porter y los clústeres",
        lead="¿Por qué las empresas de algunos países o regiones ganan en un sector? El Diamante responde con cuatro determinantes que se refuerzan entre sí; los clústeres son el lugar donde se juntan.",
        mini=mini_diamond(),
        gl="Factores, demanda, sectores relacionados y rivalidad, más el gobierno y el azar, explican por qué un lugar genera ganadores.",
        steps=[dict(
            id="u3-diamond",
            title="El Diamante aplicado al clúster cerámico de Castellón",
            kp="El <b>Diamante de Porter</b> explica cómo pertenecer a un país, y al sector de ese país, ayuda a una empresa a construir una ventaja "
               "competitiva. Tiene cuatro determinantes: las <b>condiciones de los factores</b> (insumos especializados y difíciles de copiar: mano "
               "de obra cualificada, infraestructuras, ciencia), las <b>condiciones de la demanda</b> (un mercado nacional informado y exigente que "
               "se anticipa a la demanda mundial), los <b>sectores relacionados y de apoyo</b> (proveedores competitivos y sectores complementarios "
               "cercanos) y la <b>estrategia, estructura y rivalidad de las empresas</b> (una fuerte rivalidad interna). El gobierno y el azar "
               "actúan sobre los cuatro. Un <b>clúster</b> (distrito industrial) es donde se concentran: empresas e instituciones en torno a una "
               "actividad en un mismo lugar.",
            ft="Diamante de Porter: el clúster cerámico de Castellón",
            side=["Los cuatro vértices azules se alimentan entre sí (flechas dobles); el gobierno y el azar actúan sobre ellos desde fuera (discontinuo).",
                  "Columna derecha: lo que gana una empresa por estar dentro del clúster. Al elegir adónde ir en el exterior se valoran los mismos clústeres (9.1.1).",
                  "Diamante = por qué un lugar genera ganadores; cinco fuerzas (3.3.1) = por qué un sector gana dinero."],
            figs=[dict(t="Puntuar una ubicación con el Diamante", fig=fig_diamond_score(),
                       cap="El Diamante puntuado para una ubicación candidata (ilustrativo): el vértice más débil es donde la empresa o el gobierno actúan primero.",
                       side=["Cada eje es un vértice puntuado de 1 a 5: la forma azul es la situación actual; el contorno verde, la situación tras la mejora.",
                             "El vértice más débil limita el sistema, así que la mejora va ahí: la formación sube las condiciones de los factores de 2 a 4.",
                             "El gobierno actúa sobre los vértices (cajas discontinuas de la diapositiva principal): un programa con la universidad local es la palanca típica."])],
            fig=fig_diamond(),
            cap="Los cuatro determinantes del clúster cerámico de Castellón, donde se fabrica más del 90% de la baldosa española; el gobierno y "
                "el azar actúan desde fuera. Derecha: por qué compensa pertenecer a un clúster.",
            how=[
                "Usa el Diamante cuando el caso pregunte por qué un país o una región es competitivo en un sector, dónde ubicar una planta o un "
                "centro de I+D, o si una empresa se beneficia de su base de origen. Recorre los cuatro vértices con evidencia y muestra cómo se "
                "alimentan entre sí: en Castellón, la rivalidad entre cientos de empresas cercanas empuja el diseño y el coste; esa concentración "
                "atrajo a fabricantes de esmaltes y fritas líderes mundiales y a proveedores de maquinaria; juntos sostienen una mano de obra "
                "especializada y un instituto de investigación; y un mercado nacional acostumbrado a los suelos de baldosa exigió calidad desde el "
                "principio.",
                "Los clústeres compensan de tres maneras (la lista de la asignatura): <b>productividad</b> (los proveedores especializados, los "
                "trabajadores, la información y las infraestructuras están cerca), <b>innovación</b> (los centros de investigación y los rivales de "
                "al lado obligan a innovar sin parar) y <b>creación de nuevas empresas</b> (proveedores, bancos y conocimiento abaratan empezar). "
                "Los ejemplos de la asignatura son el clúster del calzado de Elche y Alicante (Shoes of Spain) y el clúster de automoción de Galicia "
                "en torno a Vigo (CEAGA).",
                "El Diamante también explica de dónde salió la comida rápida: un mercado nacional con fuerte demanda de comodidad y barrios "
                "residenciales pensados para el coche (demanda), sectores de procesado de alimentos y de franquicias capaces de abastecer un sistema "
                "estándar (sectores relacionados) y una rivalidad feroz entre cadenas nacionales de hamburguesas (rivalidad). En una respuesta de "
                "examen, puntúa cada vértice para la ubicación que se evalúa y concluye: «tres de los cuatro vértices son fuertes (notas de 4, 4 y "
                "5 sobre 5); el débil, las condiciones de los factores con un 2 porque no hay mano de obra especializada, puede corregirse con un "
                "programa de formación en la universidad local».",
            ],
            trap="El Diamante trata de lo competitivo que es un lugar en un sector, no de una empresa concreta ni de la rentabilidad de un sector "
                 "(eso son las cinco fuerzas). Los factores básicos baratos y abundantes, como los salarios bajos, no son la ventaja a la que se "
                 "refiere Porter: lo difícil de copiar son los factores avanzados y especializados.",
            more='<div class="tbl"><table><thead><tr><th>Determinante</th><th>Fuerte cuando…</th><th>Evidencia que buscar en un caso</th></tr></thead><tbody>'
                 "<tr><td>Condiciones de los factores</td><td>Factores avanzados y especializados que otros países no pueden copiar con facilidad</td><td>Universidades e institutos especializados, mano de obra cualificada, infraestructuras</td></tr>"
                 "<tr><td>Condiciones de la demanda</td><td>Los compradores nacionales están informados, son exigentes y se anticipan a las tendencias mundiales</td><td>Estándares de calidad en el país, adopción temprana, clientes sofisticados</td></tr>"
                 "<tr><td>Sectores relacionados y de apoyo</td><td>Proveedores competitivos a escala internacional (capacidad, calidad, competitividad) y sectores complementarios cercanos</td><td>Proveedores locales que exportan, tecnologías compartidas, alianzas</td></tr>"
                 "<tr><td>Estrategia, estructura y rivalidad</td><td>Una fuerte rivalidad interna obliga a mejorar sin parar</td><td>Número de rivales locales, competencia en precio y diseño dentro del país</td></tr>"
                 "<tr><td>Gobierno y azar</td><td>La política mejora los cuatro determinantes; las crisis abren o cierran ventanas</td><td>Centros de investigación, normas, apoyo a la exportación; crisis, auges</td></tr>"
                 "</tbody></table></div>",
            sm=["Cuatro determinantes: <b>factores</b> (avanzados, especializados), <b>demanda</b> (compradores nacionales exigentes), <b>sectores "
                "relacionados</b> (proveedores competitivos cercanos), <b>rivalidad</b> (fuerte dentro del país); el gobierno y el azar actúan sobre los cuatro.",
                "Los clústeres elevan la productividad, la innovación y la creación de empresas (baldosa en Castellón, calzado en Elche, automoción en Vigo).",
                "Úsalo en las preguntas de ubicación y de «por qué este país»; las cinco fuerzas responden a la rentabilidad del sector."],
            rule="El Diamante explica por qué un lugar genera ganadores; las cinco fuerzas, por qué un sector gana dinero.",
        )],
    ),
    dict(
        title="Grupos estratégicos e inteligencia competitiva",
        lead="Dentro de un sector las empresas se agrupan según estrategias parecidas: los verdaderos rivales están en el propio grupo, y la inteligencia competitiva dice qué harán después.",
        mini=mini_groups(),
        gl="Sitúa a los rivales en dos dimensiones estratégicas; la rivalidad es máxima dentro de un grupo y las barreras de movilidad lo protegen.",
        steps=[dict(
            id="u3-groups",
            title="Los grupos estratégicos del mercado de hamburguesas y cómo leer a un rival",
            kp="Un <b>grupo estratégico</b> es un conjunto de empresas de un sector que siguen estrategias parecidas en las dimensiones clave "
               "(precio, ámbito, canal, servicio). El <b>mapa de grupos estratégicos</b> las sitúa en dos de esas dimensiones. Los grupos están "
               "separados por <b>barreras de movilidad</b>, que protegen el beneficio de un grupo igual que las barreras de entrada protegen a un "
               "sector. Después, la <b>inteligencia competitiva</b> estudia a los rivales más cercanos para anticipar sus movimientos.",
            ft="Grupos estratégicos de hamburguesas y comida rápida en España",
            side=["Cada elipse es un grupo con un precio y un ámbito parecidos; las líneas discontinuas son barreras de movilidad, y las flechas, los movimientos que deben cruzarlas.",
                  "La rivalidad es máxima dentro de una elipse; las cinco fuerzas (3.3.1) tratan todo el mapa como un único sector.",
                  "Cambiar de grupo exige recursos nuevos: compruébalos con el VRIO (4.3.1) antes de moverse."],
            ft2="Análisis de la competencia: de las señales públicas a una respuesta",
            side2=["Izquierda: los cuatro componentes que usa Porter para leer a un rival; juntos predicen su respuesta.",
                   "Derecha: señales públicas leídas a lo largo del tiempo; cada una anticipa un movimiento antes de que ocurra.",
                   "El movimiento probable de un rival es una tendencia blanda para el control del entorno (3.1.1) y una amenaza para el DAFO (4.1.1)."],
            figs=[dict(t="Elegir los ejes: por qué fallan el precio y la calidad", fig=fig_group_axes(),
                       cap="Las mismas nueve empresas en dos mapas (posiciones cualitativas). Solo los ejes que no se mueven juntos revelan los grupos.",
                       side=["Izquierda: el precio y la calidad suben juntos, así que todas las empresas caen en una diagonal y no destaca ningún grupo.",
                             "Derecha: el precio y el ámbito son independientes, así que las mismas empresas se separan en cinco grupos con huecos entre ellos.",
                             "Los buenos ejes salen de decisiones estratégicas: costes o diferenciación, ámbito amplio o estrecho (6.1.1)."])],
            fig=fig_groups(),
            cap="Grupos estratégicos del mercado de hamburguesas y comida rápida en España (posiciones cualitativas). Las flechas que cruzan las "
                "líneas discontinuas muestran las barreras de movilidad que una empresa debe superar para cambiar de grupo.",
            fig2=fig_ci(),
            cap2="Análisis de la competencia: cuatro componentes dan el perfil de respuesta del rival; las señales públicas, leídas a lo largo del tiempo, anticipan su próximo movimiento.",
            how=[
                "Elige dos dimensiones que separen estrategias y que no se muevan juntas (precio y ámbito geográfico, no precio y calidad). Sitúa a "
                "las empresas, dibuja los grupos y lee tres cosas. La rivalidad es máxima <b>dentro</b> de un grupo: McDonald's y Burger King luchan "
                "por el mismo cliente con las mismas armas. Las <b>barreras de movilidad</b> explican por qué las empresas no cambian de grupo sin "
                "más: una hamburguesería de barrio que quiera convertirse en cadena nacional necesita capital, sistemas y marca. Los <b>espacios "
                "vacíos</b> son oportunidades o trampas.",
                "La inteligencia competitiva es un ciclo: recoger datos públicos (informes anuales, ofertas de empleo, licencias de apertura, "
                "precios, redes sociales), interpretarlos, anticipar el movimiento y actuar. El análisis de la competencia de Porter ordena la "
                "interpretación: los objetivos futuros del rival, su estrategia actual, sus supuestos y sus capacidades dan su <b>perfil de "
                "respuesta</b> (si está satisfecho, qué hará, dónde es débil, qué le provocará más). Las diapositivas de la asignatura cuentan el "
                "caso de una startup que vio que las publicaciones de un rival se volvían más frecuentes y optimistas, dedujo que se acercaba un "
                "lanzamiento y sacó antes una versión limitada para asegurarse el nombre.",
                "En el examen el detonante es «¿Cómo está posicionada la empresa frente a sus competidores?», que es lo que pregunta el caso "
                "McDonald's. Responde con un mapa, el grupo al que pertenece la empresa con evidencia (precio, ámbito, canal), sus rivales directos "
                "y los indirectos de otros grupos, y termina con el movimiento y su barrera: «si lanza una gama de hamburguesas premium se acerca al "
                "grupo de la hamburguesa gourmet; la barrera es la credibilidad en producto fresco, así que necesita un cambio visible en el "
                "suministro o una marca aparte». Cuantifica cuando puedas: si un ticket de hamburguesa gourmet es de 16 € frente a 8 €, la "
                "diferencia de precio basta para decir que son grupos distintos.",
            ],
            trap="No uses dos ejes que se mueven juntos (precio y calidad): todas las empresas caen en la diagonal y el mapa no muestra nada. Y la "
                 "inteligencia competitiva es legal y ética: fuentes públicas, sin hacerse pasar por otro ni quedarse con datos confidenciales.",
            more='<div class="tbl"><table><thead><tr><th>Dimensiones típicas del mapa</th><th>Ejemplo de separación en grupos</th></tr></thead><tbody>'
                 "<tr><td>Nivel de precio</td><td>Bajo coste frente a premium</td></tr>"
                 "<tr><td>Amplitud de la gama de productos</td><td>Especialista frente a gama completa</td></tr>"
                 "<tr><td>Ámbito geográfico</td><td>Local, nacional, global</td></tr>"
                 "<tr><td>Canal</td><td>Tiendas propias, franquicia, solo a domicilio, online</td></tr>"
                 "<tr><td>Integración vertical</td><td>Fabrica sus insumos frente a comprarlos</td></tr>"
                 "<tr><td>Intensidad de marca y publicidad</td><td>Marca con publicidad masiva frente al boca a boca</td></tr>"
                 "</tbody></table></div>",
            sm=["Sitúa a los rivales en dos dimensiones estratégicas que no se muevan juntas (precio, ámbito, canal): la rivalidad es máxima dentro de un grupo.",
                "Las <b>barreras de movilidad</b> protegen a cada grupo; los espacios vacíos son oportunidades o trampas.",
                "Inteligencia competitiva: señales públicas → interpretar (objetivos, estrategia, supuestos, capacidades) → anticipar → actuar, con ética."],
            rule="Los verdaderos rivales comparten tu grupo; vigila lo que anuncian antes de que se muevan.",
        )],
    ),
    dict(
        title="Tamaño de mercado: top-down y bottom-up",
        lead="Antes de decir que un mercado es atractivo, hay que ponerle una cifra: dos estimaciones independientes que coinciden valen más que una cifra de aspecto preciso.",
        mini=mini_sizing(),
        gl="Top-down desde la demanda, bottom-up desde la oferta; triangula y después acota de TAM a SAM y a SOM.",
        steps=[dict(
            id="u3-sizing",
            title="Dimensionar por dos vías un mercado de comida saludable a domicilio",
            kp="El <b>tamaño de mercado</b> estima cuánto gastan los clientes en un mercado al año. El enfoque <b>de arriba abajo (top-down)</b> "
               "parte de la población, la acota con porcentajes y después multiplica por frecuencia y precio: ingresos = clientes × frecuencia × "
               "gasto por compra. El enfoque <b>de abajo arriba (bottom-up)</b> parte de la oferta: puntos de venta × volumen por punto de venta × "
               "precio. Cuando las dos estimaciones están cerca, la cifra es creíble. Después se divide en <b>TAM</b> (mercado total), <b>SAM</b> "
               "(la parte que se puede atender) y <b>SOM</b> (la parte que se puede ganar de forma realista).",
            ft="Tamaño de mercado por dos vías: bowls saludables a domicilio",
            side=["Dos cadenas independientes, la demanda a la izquierda y la oferta a la derecha, se encuentran en la caja verde; una diferencia inferior al 20–30% hace creíble la cifra.",
                  "Las barras de abajo acotan el mercado a lo que la empresa puede ganar; solo el SOM entra en un plan de lanzamiento (12.7.1)."],
            figs=[dict(t="El cálculo: TAM, SAM, SOM y tres años de crecimiento", fig=fig_som_calc(),
                       cap="Del mercado de 60 M€ de la diapositiva principal a los ingresos con los que puede contar la startup, con las barras dibujadas a escala.",
                       side=["Barras a escala: el SOM es una franja mínima, el 1,5% del TAM. Esos son los ingresos que debe suponer el plan.",
                             "El crecimiento se compone: un 12% anual suma un 40% en tres años (1,12³ = 1,405).",
                             "Lleva el SOM al punto muerto (5.2.1) y al VAN (5.4.1) para ver si entrar compensa."])],
            fig=fig_sizing(),
            cap="Bowls saludables a domicilio en una ciudad de unos 2 millones de adultos (supuestos ficticios). El top-down da 60 M€ y el "
                "bottom-up, 63 M€; la diferencia del 5% hace creíbles los 60 M€. Abajo: de TAM a SAM y a SOM (barras no a escala).",
            how=[
                "Top-down: 2,0 M de adultos × 40% que piden comida a domicilio al menos una vez al mes = 800.000; × 25% que comprarían bowls "
                "saludables = 200.000 clientes; × 24 pedidos al año × 12,5 € = <b>60 M€</b>. Bottom-up: 400 restaurantes que venden bowls en las "
                "apps × 35 pedidos al día = 14.000 pedidos; × 360 días = 5,04 M de pedidos; × 12,5 € = <b>63 M€</b>. La diferencia es del 5%, así "
                "que se usan unos 60 M€. Si las dos estimaciones difieren más de un 20–30%, algún supuesto está mal: hay que encontrarlo (suele ser "
                "la frecuencia o el porcentaje de compradores) antes de seguir.",
                "Después se acota a lo que la empresa puede ganar. SAM: la startup puede repartir en 3 distritos con el 30% de la demanda de la "
                "ciudad, así que 60 × 0,3 = <b>18 M€</b>. SOM: un 5% realista del SAM en el año 3 = <b>0,9 M€</b> de ingresos. Añade el "
                "crecimiento: si el segmento crece un 12% al año, el TAM llega a 60 × 1,12³ = 84 M€ en tres años. Segmenta como hace tu marco "
                "(tipo de producto, gama de precio premium, media o económica, región, edad) cuando el caso dé los datos, y compara con las ventas "
                "y las cuotas de los principales competidores.",
                "En el examen el tamaño de mercado aparece en las preguntas de entrada y de lanzamiento («¿Merece la pena entrar?», «¿Qué tamaño "
                "podría alcanzar el negocio?»). Enuncia cada supuesto y de dónde sale en el caso, muestra la cadena de multiplicaciones, contrasta "
                "con un segundo método y redondea el resultado. Después conéctalo con el resto: un mercado de 60 M€ que crece un 12% con fuerzas "
                "medias es atractivo; que la empresa pueda ganar sus 0,9 M€ depende de sus recursos (unidad 4) y de su economía unitaria (unidad 5).",
            ],
            trap="No confundas el mercado con tus ventas: el TAM es lo que gastan todos los clientes; el SOM, tu cuota realista. Y una única cifra "
                 "top-down construida sobre un porcentaje supuesto es frágil; la comprobación bottom-up es lo que la hace defendible.",
            more='<div class="tbl"><table><thead><tr><th>Método</th><th>Fórmula</th><th>Datos en un caso</th><th>Riesgo principal</th></tr></thead><tbody>'
                 "<tr><td>Top-down (demanda)</td><td>Población × % en el segmento × % de compradores × frecuencia × precio</td><td>Censo, encuestas, tasas de penetración</td><td>Los porcentajes supuestos acumulan errores</td></tr>"
                 "<tr><td>Bottom-up (oferta)</td><td>Puntos de venta o empresas × volumen de cada uno × precio</td><td>Número de puntos de venta, capacidad, ventas por local</td><td>Mide la capacidad, no la demanda</td></tr>"
                 "<tr><td>Cadena de valor o indicador indirecto</td><td>Ventas de un producto ligado × ratio (p. ej., cargadores por coche eléctrico)</td><td>Matriculaciones, ventas del complemento</td><td>El ratio puede ser distinto en el nuevo mercado</td></tr>"
                 "<tr><td>Crecimiento</td><td>Tamaño × (1 + g)<sup>n</sup></td><td>Crecimiento histórico, tendencias del PESTEL</td><td>Extrapolar un auge pasajero</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Top-down</b>: población × porcentaje × frecuencia × precio (2,0 M × 40% × 25% × 24 × 12,5 € = 60 M€).",
                "<b>Bottom-up</b>: puntos de venta × volumen diario × días × precio (400 × 35 × 360 × 12,5 € = 63 M€); una diferencia inferior al 20–30% hace creíble la cifra.",
                "<b>TAM → SAM → SOM</b>: 60 M€ → 18 M€ (el 30% que se puede atender) → 0,9 M€ (5% de cuota en el año 3)."],
            rule="Dimensiónalo dos veces, desde la demanda y desde la oferta, y enuncia cada supuesto.",
        )],
    ),
]

EXS = [
    ("Quieres abrir una pizzería en un municipio de 40.000 habitantes. Ya hay 9 pizzerías, dos de ellas cadenas nacionales de reparto; un "
     "supermercado vende pizzas congeladas a 3 €; la harina, el queso y el tomate llegan de mayoristas que atienden a toda la región. Evalúa las cinco fuerzas.",
     "<ul><li><b>Nuevos entrantes: 4/5 (alta).</b> Una pizzería necesita poco capital, ninguna licencia aparte de los permisos habituales y "
     "ninguna tecnología propia; las únicas barreras son la reputación en el municipio y una buena ubicación.</li><li><b>Proveedores: 2/5 (baja).</b> "
     "Insumos básicos de varios mayoristas; cambiar es fácil.</li><li><b>Clientes: 3/5 (media).</b> Los comensales no negocian, pero cambian "
     "sin coste y comparan en las apps; la comisión de las apps es un segundo apretón del lado de los clientes.</li><li><b>Sustitutos: 4/5 "
     "(alta).</b> Pizza congelada a 3 €, hamburguesas, kebabs, cocina en casa.</li><li><b>Rivalidad: 4/5 (alta).</b> 9 rivales para 40.000 "
     "habitantes (uno por cada 4.400), dos con marca nacional y publicidad; un mercado maduro.</li></ul><p>Media (4 + 2 + 3 + 4 + 4) / 5 = "
     "<b>3,4</b>: un sector poco atractivo para una pizzería estándar. Solo conviene entrar con una diferencia clara (una ocasión o una calidad "
     "que las cadenas no cubren) y una estructura de costes que aguante las promociones de precio.</p>"),
    ("Un operador ficticio de patinetes eléctricos compartidos en Madrid se enfrenta a lo siguiente: (a) el ayuntamiento limita la flota a 3 "
     "operadores con licencia; (b) sube el precio de la electricidad; (c) los jóvenes urbanos evitan tener coche; (d) las baterías duplican su "
     "autonomía; (e) se amplían las zonas de bajas emisiones; (f) una nueva norma exige un seguro para cada trayecto. Construye el perfil "
     "estratégico y concluye.",
     "<p>(a) Político: si la empresa obtiene una de las 3 licencias, el límite frena a los rivales: <b>P, +1</b> (si la pierde, MN). (b) "
     "Económico: la carga sale más cara: <b>N, −1</b>. (c) Sociocultural: más demanda de movilidad compartida: <b>MP, +2</b>. (d) Tecnológico: "
     "menos cambios de batería, menor coste operativo: <b>P, +1</b>. (e) Ecológico: los coches salen del centro: <b>P, +1</b>. (f) Legal: coste "
     "extra por trayecto: <b>N, −1</b>.</p>"
     "<p>Suma = 1 − 1 + 2 + 1 + 1 − 1 = <b>+3</b>: un entorno favorable, condicionado a la licencia. La estrategia debe asegurar primero la "
     "licencia (el factor que pasa de +1 a −2) y trasladar al precio por minuto el coste del seguro y de la electricidad.</p>"),
    ("Un sector tiene estas cuotas de mercado: A 30%, B 25%, C 20%, D 10% y 15 pequeñas empresas con un 1% cada una. Calcula el CR4 y el HHI. "
     "¿Qué dicen sobre la rivalidad? ¿Qué ocurre si D compra C?",
     "<p>CR4 = 30 + 25 + 20 + 10 = <b>85%</b>. HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = <b>2.040</b>.</p>"
     "<p>Un sector concentrado: cuatro empresas se vigilan entre sí, así que la rivalidad tiende a ir por la marca y el servicio más que por "
     "el precio, pero una guerra de precios dañaría a todas.</p><p>Si D compra C, la nueva empresa tiene un 30%: HHI = 900 + 625 + 900 + 15 = "
     "<b>2.440</b>, 400 puntos más. La rivalidad baja (dos líderes del 30%) y la autoridad de competencia probablemente examinaría la operación "
     "con lupa.</p>"),
    ("Una empresa ficticia quiere instalar cargadores domésticos para coches eléctricos en una región con 1,2 M de hogares. El 55% tiene garaje "
     "o vivienda unifamiliar; el 8% de ellos comprará un coche eléctrico en los próximos tres años; el 70% de los compradores instala un cargador "
     "doméstico a 1.100 €. Comprobación bottom-up: 60 instaladores, cada uno con 5 instalaciones a la semana, 46 semanas al año. Dimensiona el mercado.",
     "<p><b>Top-down</b>: 1,2 M × 0,55 = 660.000 hogares × 0,08 = 52.800 compradores × 0,70 = 36.960 cargadores en tres años = 12.320 al año "
     "× 1.100 € = <b>13,6 M€ al año</b>.</p><p><b>Bottom-up</b>: 60 × 5 × 46 = 13.800 instalaciones al año × 1.100 € = <b>15,2 M€ al año</b>.</p>"
     "<p>Diferencia = 15,2 / 13,6 − 1 = 12%: creíble; se toman unos <b>14 M€ al año</b>. La cifra bottom-up mide la capacidad de los "
     "instaladores, así que debería ser la más alta. Si la empresa puede atender las dos ciudades principales (60% de los hogares), SAM ≈ "
     "8,4 M€; una cuota del 10% en el año 3 da un SOM de unos 0,8 M€.</p>"),
    ("Nombra la herramienta para cada pregunta: (a) ¿Por qué tantos de los principales fabricantes de baldosas del mundo están en Castellón? "
     "(b) ¿Es atractivo el sector español de las aerolíneas de bajo coste? (c) ¿Qué tendencias macro amenazan a un fabricante de furgonetas "
     "diésel? (d) ¿Quiénes son los rivales más cercanos de una cadena de hamburguesas gourmet?",
     "<p>(a) El <b>Diamante de Porter</b> y el clúster: factores, demanda, sectores relacionados y rivalidad en un mismo lugar.</p><p>(b) Las "
     "<b>cinco fuerzas</b>: rivalidad, poder de los clientes (comparación de precios), poder de los proveedores (fabricantes de aviones, "
     "aeropuertos) y sustitutos (la alta velocidad ferroviaria).</p>"
     "<p>(c) El <b>PESTEL</b> y el perfil estratégico: zonas de bajas emisiones, normas de CO₂ de la UE, furgonetas eléctricas, precios del "
     "combustible.</p><p>(d) Los <b>grupos estratégicos</b>: un mapa de precio frente a ámbito; sus rivales directos son las otras cadenas de "
     "hamburguesa gourmet, mientras que la comida rápida global es un grupo adyacente.</p>"),
    ("Caso McDonald's, pregunta 1: ¿qué tendencias del entorno externo de McDonald's tienen más impacto en su capacidad de mantener su ventaja "
     "competitiva? Esboza la respuesta.",
     "<p><b>Primero la conclusión</b>: las dos tendencias que más importan son el giro hacia una alimentación más sana (la amenaza más fuerte) "
     "y el pedido digital y a domicilio (la oportunidad más fuerte); los costes laborales y los nuevos rivales agudizan ambas.</p><ul><li><b>"
     "Sociocultural, MN</b>: la conciencia de salud y dieta erosiona la oferta principal; la marca es el símbolo del problema. Implicación: "
     "cambios en el menú y transparencia sobre los ingredientes.</li>"
     "<li><b>Tecnológico, MP</b>: las apps, los quioscos y las plataformas de reparto premian a quien tiene más locales y más datos. Implicación: "
     "usar la red para ganar rapidez y personalización.</li><li><b>Económico y legal, N</b>: las subidas del salario mínimo golpean un modelo "
     "intensivo en mano de obra. Implicación: automatización y menús más simples.</li><li><b>Entorno específico</b>: las cadenas de hamburguesa "
     "gourmet y de comida informal rápida (fast casual) se llevan a los clientes dispuestos a pagar más, y los sustitutos se multiplican en las "
     "apps de reparto.</li></ul><p><b>Por tanto</b>: la ventaja (escala, locales, rapidez, regularidad) se mantiene si lo digital la convierte "
     "en un servicio más rápido y personal y el menú responde a la tendencia de la salud.</p>"),
]
