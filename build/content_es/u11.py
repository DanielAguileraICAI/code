"""Unidad 11: industrias, qué mueve cada sector (de la hoja Industrias del autor más los sectores de los casos del curso)."""
from svg import Svg, text_width

N = 11
TITLE = "Industrias: qué mueve cada sector"
SHORT = "Industrias"


def _es_p1_n(v):
    """Número con coma decimal (formato español): 62.5 -> '62,5'."""
    return ("%g" % v).replace(".", ",")


class _es_p1_fmt:
    """Formato español para hbars, que llama a fmt.format(v)."""
    @staticmethod
    def format(v):
        return _es_p1_n(v)


INTRO = [
    "Todo caso de examen se sitúa en un sector: bombas de calor en Termoibérica, comida rápida en McDonald's, distribución de moda en "
    "Inditex, streaming en Netflix, seguros en Mapfre. Saber cómo gana dinero ese sector permite leer los anexos más rápido y argumentar con "
    "la cifra correcta: una caída de 4 puntos en el factor de ocupación es una crisis para una aerolínea, una subida de 4 puntos en el ratio "
    "combinado se come el beneficio técnico de una aseguradora y una bajada de precios del 20% obliga a un fabricante industrial a triplicar "
    "su volumen.",
    "Esta unidad parte de la hoja Industrias del autor (cadenas de valor, fuentes de ingresos, estructuras de costes y KPI por sector) y de "
    "los sectores de los casos del curso y del caso de clase. Cada capítulo tiene las mismas partes: un diagrama de la economía del sector "
    "con su estructura de costes típica y su KPI principal, cómo gana dinero, las cinco fuerzas de un vistazo, los KPI y las tendencias que "
    "importan y qué suele preguntar un caso de ese sector, con las herramientas del curso que lo responden.",
    "Las cifras marcadas como típicas, aproximadas o ilustrativas son órdenes de magnitud para razonar, no datos de ninguna empresa real. En "
    "el examen mandan siempre las cifras de los anexos; estos rangos sirven para juzgar si las cifras de la empresa del caso son buenas o malas.",
]

KEYWORDS = [
    ("Estructura de costes", "cómo se reparte el coste total entre fijo y variable; decide cuánto reacciona el beneficio al volumen."),
    ("Apalancamiento operativo", "con costes fijos altos, un pequeño cambio de volumen mueve mucho el beneficio (ver 5.3.1)."),
    ("Punto muerto (umbral de rentabilidad)", "el volumen, factor de ocupación o utilización con el que los ingresos cubren justo todos los costes."),
    ("Economía unitaria (unit economics)", "ingreso y coste de una unidad: un asiento, un paquete, un pedido, una póliza."),
    ("Indicador clave de rendimiento (KPI)", "la cifra que mejor sigue el motor del beneficio del sector: factor de ocupación, ratio combinado, comisión (take rate)…"),
    ("Reparto del beneficio (profit pool)", "cómo se reparte el beneficio total de un sector entre los eslabones de su cadena de valor o sus líneas de producto."),
    ("Sistema de valor", "la cadena de empresas desde la materia prima hasta el cliente final; cada capítulo dibuja el de su sector."),
]


# ------------------------------------------------------------------ utilidades
def hseg(s, x, y, w, h, parts, size=10, total=100.0):
    """Barra horizontal al 100%. parts = [(etiqueta, valor, relleno, color del texto)]; la etiqueta solo se dibuja si cabe."""
    cx = x
    for lab, v, c, tc in parts:
        ww = w * v / total
        s.rect(cx, y, ww, h, fill=c, stroke="white", rx=0, sw=1)
        if lab and text_width(lab, size, True) + 3 < ww:
            s.text(cx + ww / 2, y + h / 2, lab, size=size, color=tc, bold=True, valign="middle")
        cx += ww


def vseg(s, x, y, w, h, parts, total=100.0):
    """Barra vertical al 100% desde arriba. parts = [(valor, relleno)]. Devuelve la y central de cada segmento."""
    mids, cy = [], y
    for v, c in parts:
        hh = h * v / total
        s.rect(x, cy, w, hh, fill=c, stroke="white", rx=0, sw=1)
        mids.append(cy + hh / 2)
        cy += hh
    return mids


# Nombres de las cinco fuerzas (en esta edición las dos listas están en español, para que ninguna tabla muestre inglés):
# FF_EN, la forma corta, la de todas las tablas por defecto; FF_ES, la forma corta con el término completo del curso entre
# paréntesis, para la primera tabla de la unidad (las llamadas con names=FF_ES).
FF_ES = ["Rivalidad (rivalidad entre competidores)", "Poder de los clientes (poder de negociación de los clientes)",
         "Poder de los proveedores (poder de negociación de los proveedores)", "Nuevos entrantes (amenaza de nuevos entrantes)",
         "Sustitutivos (amenaza de productos sustitutivos)"]
FF_EN = ["Rivalidad", "Poder de los clientes", "Poder de los proveedores", "Nuevos entrantes", "Sustitutivos"]


def ff(rows, names=FF_EN, title="Cinco fuerzas en resumen"):
    """Tabla de las cinco fuerzas: rows = [(presión, por qué)] en el orden rivalidad, clientes, proveedores, entrantes, sustitutivos."""
    body = "".join("<tr><td>%s</td><td><b>%s</b></td><td>%s</td></tr>" % (n, p, w) for n, (p, w) in zip(names, rows))
    return ("<p><b>%s</b></p>" % title + '<div class="tbl"><table><thead><tr><th>Fuerza</th><th>Presión</th><th>Por qué</th></tr></thead>'
            "<tbody>%s</tbody></table></div>" % body)


BLUE, ORANGE, GREEN, RED, PURPLE, MUTED = "#2f5bd3", "#b8460f", "#1f7a4d", "#b03a3a", "#6b3fb3", "#576274"


# ------------------------------------------------------------------ 1 aerolíneas
def fig_airlines():
    s = Svg(640, 334, "Economía de una aerolínea: a la izquierda, ingresos por billetes, ingresos complementarios y carga; a la derecha, costes 70% fijos "
                      "y 30% variables; ambos se encuentran en el factor de ocupación de equilibrio del 82,5%. De 100 asientos, 82,5 pagan los costes, "
                      "3,5 son el beneficio y 14 vuelan vacíos.")
    s.text(20, 18, "Ingresos: yield 8,0 céntimos por pasajero-km", size=11.5, bold=True, anchor="start", color="blue")
    rev = ["**Billetes**: básica, turista premium, business",
           "**Complementarios**: maletas, asiento, comida, wifi",
           "**Carga, millas de fidelización, comisiones**"]
    for i, t in enumerate(rev):
        s.box(20, 28 + i * 36, 280, 30, t, tone="blue", size=10.5, align="start")
    s.arrow(160, 131, 160, 163, color="blue", label="yield 8,0 c", lsize=10)

    s.text(330, 18, "Costes: CASK 6,6 céntimos por asiento-km", size=11.5, bold=True, anchor="start", color="orange")
    s.rect(330, 28, 203, 26, fill="blue", stroke="blue", rx=3)
    s.rect(533, 28, 87, 26, fill="orange", stroke="orange", rx=3)
    s.text(431.5, 41, "Fijos 70%", size=11, color="white", bold=True, valign="middle")
    s.text(576.5, 41, "Variables 30%", size=10, color="white", bold=True, valign="middle")
    for i, t in enumerate(["flota: leasing o amortización", "pilotos, tripulación y personal de tierra", "TI, seguros, slots de aeropuerto",
                           "marketing y gastos generales"]):
        s.text(336, 70 + i * 13, t, size=10, anchor="start")
    for i, t in enumerate(["combustible", "tasas de aeropuerto", "mantenimiento", "catering", "derechos de CO₂", "comisiones"]):
        s.text(538, 70 + i * 13, t, size=10, anchor="start")
    s.arrow(431, 116, 431, 163, color="orange", label="CASK 6,6 c", lsize=10)

    s.box(20, 164, 600, 40, "Factor de ocupación de equilibrio = CASK / yield = 6,6 / 8,0 = **82,5%**\n"
                            "Factor de ocupación real **86%** → RASK = yield × factor de ocupación = 8,0 × 0,86 = **6,88 c** por asiento-km",
          tone="white", size=11)

    x0, W, y = 40, 560, 232
    be, lf = 0.825, 0.86
    xb, xl = x0 + W * be, x0 + W * lf
    s.text(x0, 224, "100 asientos en el avión", size=10.5, color="muted", anchor="start", bold=True)
    s.rect(x0, y, W * be, 32, fill="blue", stroke="blue", rx=0)
    s.rect(xb, y, W * (lf - be), 32, fill="green", stroke="green", rx=0)
    s.rect(xl, y, W * (1 - lf), 32, fill="#e1e5ec", stroke="line", rx=0)
    s.text(x0 + W * be / 2, y + 16, "82,5 asientos pagan flota, tripulación, combustible y tasas", size=11, color="white", bold=True, valign="middle")
    s.text((xl + x0 + W) / 2, y + 16, "14 vacíos", size=10.5, color="muted", valign="middle")
    s.line(xb, 214, xb, 270, color="fg", dash="3 2")
    s.line(xl, 214, xl, 270, color="green", dash="3 2")
    s.text(xb - 4, 222, "equilibrio 82,5%", size=10.5, anchor="end", bold=True)
    s.text(xl + 4, 222, "real 86%", size=10.5, anchor="start", bold=True, color="green")
    s.arrow(512, 286, 512, 265, color="green", sw=1.4)
    s.text(505, 290, "3,5 asientos = todo el beneficio", size=10.5, anchor="end", bold=True, color="green")
    s.text(x0, 308, "Margen = (6,88 − 6,6) / 6,88 ≈ 4%, el 3–5% típico del sector", size=10.5, color="muted", anchor="start")
    s.text(x0, 324, "Con 4 puntos menos de ocupación (86% → 82%) el vuelo pierde dinero: apalancamiento operativo muy alto",
           size=10.5, color="red", anchor="start")
    return s.render()


def mini_airlines():
    s = Svg(200, 110, "Margen frente a factor de ocupación: la línea cruza el cero en el equilibrio del 82,5% y llega al +4% con un 86%.")

    def X(v):
        return 24 + (v - 0.74) / 0.20 * 166

    def Y(m):
        return 52 - m * 3.0
    s.line(24, 52, 192, 52, color="muted")
    s.line(24, 10, 24, 92, color="muted")
    pts = []
    for i in range(21):
        v = 0.74 + i * 0.01
        pts.append("%.1f,%.1f" % (X(v), Y(100 * (1 - 6.6 / (8.0 * v)))))
    s.path("M" + " L".join(pts), color="blue", sw=2)
    s.circle(X(0.825), 52, 2.8, tone="solid_dark")
    s.text(X(0.825) + 14, 66, "equilibrio 82,5%", size=9, anchor="start", bold=True)
    s.circle(X(0.86), Y(4.07), 3.5, tone="solid_green")
    s.text(X(0.86) + 5, 48, "86% → +4%", size=9, anchor="start", color="green", bold=True)
    s.text(28, 12, "margen", size=9, anchor="start", color="muted")
    s.text(108, 104, "factor de ocupación 74% → 94%", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 2 logística
def fig_logistics():
    s = Svg(640, 326, "El recorrido de un paquete en cinco etapas, con su parte típica del coste de entrega: primera milla 10%, largo recorrido 20%, "
                      "clasificación 15%, almacén y aduanas 10%, última milla 45%. Debajo: transportistas intensivos en activos, con un 70% de costes "
                      "fijos, y transitarios ligeros en activos que compran su capacidad.")
    s.text(20, 16, "El recorrido de un paquete y su parte del coste de entrega (típico, aprox.)", size=11.5, bold=True, anchor="start")
    stages = [("Primera milla", "recogida en origen", 10), ("Largo recorrido", "carretera, tren, avión, barco", 20),
              ("Clasificación", "hub: escaneo, cross-docking", 15), ("Almacén", "almacenaje, aduanas", 10),
              ("Última milla", "furgoneta o taquilla", 45)]
    base, k = 200, 2.4
    for i, (t, b, v) in enumerate(stages):
        x = 20 + i * 123
        last = i == 4
        s.box(x, 26, 108, 48, b, title=t, tone="orange" if last else "grey", size=10, title_size=10.5)
        if i:
            s.arrow(x - 14, 50, x - 1, 50, color="fg", sw=1.3)
        bh = v * k
        c = ORANGE if last else BLUE
        s.rect(x + 28, base - bh, 52, bh, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 54, base - bh - 5, "%d%%" % v, size=11, bold=True)
    s.line(20, base, 620, base, color="muted")
    for j, t in enumerate(["el tramo más caro:", "una parada por paquete,", "entregas fallidas, devoluciones"]):
        s.text(450, 104 + j * 13, t, size=10, color="orange")
    s.arrow(518, 117, 539, 117, color="orange", sw=1.3)
    s.text(320, 214, "10 + 20 + 15 + 10 + 45 = 100% del coste de entregar un paquete", size=10, color="muted")

    s.box(20, 228, 260, 62, "Flota, hubs y TI propios. Costes variables: combustible, energía, peajes, embalaje. Beneficio = utilización.",
          title="Con activos propios: integradores, paquetería", tone="blue", size=10, title_size=10.5)
    s.box(360, 228, 260, 62, "Compran capacidad y venden servicio puerta a puerta y saber aduanero. Margen = precio de venta − capacidad comprada.",
          title="Sin activos propios: transitarios, brókers, 3PL", tone="purple", size=10, title_size=10.5)
    s.arrow(359, 259, 281, 259, color="purple", label="compra\ncapacidad", lsize=10, loff=(0, -18))
    hseg(s, 20, 298, 260, 18, [("fijos 70%", 70, BLUE, "white"), ("var. 30%", 30, ORANGE, "white")], size=9.5)
    s.pill(360, 297, "KPI: utilización; coste por entrega; OTIF", tone="green", size=10)
    return s.render()


def mini_logistics():
    s = Svg(200, 110, "Dos camiones: medio lleno cuesta 1,70 por paquete y lleno al 90% cuesta 1,08 (índice: camión lleno = 1).")
    for i, (u, idx) in enumerate([(0.5, "1,70"), (0.9, "1,08")]):
        x = 8 + i * 98
        c = ORANGE if i == 0 else GREEN
        s.rect(x, 20, 62, 36, fill="white", stroke="fg", rx=2, sw=1.2)
        s.rect(x + 1, 21, 60 * u, 34, fill=c, stroke="none", rx=1, opacity=0.75)
        s.rect(x + 62, 32, 20, 24, fill="grey", stroke="fg", rx=3, sw=1.2)
        s.circle(x + 14, 60, 5, tone="solid_dark")
        s.circle(x + 70, 60, 5, tone="solid_dark")
        s.text(x + 41, 82, "%d%% lleno" % (u * 100), size=9.5, bold=True)
        s.text(x + 41, 96, "coste/paquete %s" % idx, size=9.5, color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 3 banca
def fig_banking():
    s = Svg(640, 350, "Economía bancaria: los depósitos a cerca del 1% financian préstamos a cerca del 4,5%; el diferencial es el margen de intereses. "
                      "Cascada por cada 100 de ingresos: margen de intereses 70, comisiones 20, seguros 5, mercados 5, costes menos 50, pérdidas "
                      "crediticias menos 15, beneficio 35. A la derecha, un pago con tarjeta y cómo se reparte su comisión.")
    s.box(20, 24, 140, 50, "ahorradores, empresas", title="Depositantes", tone="grey", size=10.5)
    s.box(250, 18, 140, 62, "gana el diferencial:\n4,5 − 1,0 = 3,5 puntos", title="Banco", tone="solid_blue", size=10.5)
    s.box(480, 24, 140, 50, "hipotecas, consumo, empresas", title="Prestatarios", tone="grey", size=10.5)
    s.arrow(161, 38, 249, 38, color="blue", label="€ en depósitos", lsize=10)
    s.arrow(391, 38, 479, 38, color="blue", label="€ en préstamos", lsize=10)
    s.arrow(479, 62, 391, 62, color="green", label="interés ≈ 4,5%", lsize=10, loff=(0, 14))
    s.arrow(249, 62, 161, 62, color="orange", label="interés ≈ 1%", lsize=10, loff=(0, 14))
    s.text(320, 100, "margen de intereses (NII) = préstamos × 4,5% − depósitos × 1%", size=10, color="muted")

    s.text(20, 124, "Por cada 100 € de ingresos (banca minorista típica)", size=11, bold=True, anchor="start")
    s.text(20, 140, "KPI: NIM; ratio de eficiencia; coste del riesgo; ROE; CET1", size=10, color="muted", anchor="start")
    base, k = 312, 1.5
    items = [("NII", 0, 70, BLUE, "70"), ("Comis.", 70, 90, BLUE, "+20"), ("Seguros", 90, 95, BLUE, "+5"), ("Mercados", 95, 100, BLUE, "+5"),
             ("Ingresos", 0, 100, "#17202e", "100"), ("Costes", 50, 100, RED, "−50"), ("Pérdidas\ncrediticias", 35, 50, RED, "−15"),
             ("Beneficio", 0, 35, GREEN, "35")]
    levels = [70, 90, 95, 100, 100, 50, 35]
    for i, (lab, lo, hi, c, v) in enumerate(items):
        x = 24 + i * 50
        s.rect(x, base - hi * k, 32, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, base - hi * k - 4, v, size=10, bold=True)
        s.text(x + 16, base + 13, lab, size=9.5, color="muted")
        if i < 7:
            s.line(x + 32, base - levels[i] * k, x + 50, base - levels[i] * k, color="line", dash="2 2")
    s.line(20, base, 412, base, color="muted")

    s.text(525, 124, "Pagos: un negocio de comisiones", size=11, bold=True)
    s.box(430, 136, 190, 30, "El **titular** paga 100 €", tone="white", size=10.5)
    s.arrow(525, 167, 525, 191, color="orange", label="tasa de descuento ≈ 1–2%", loff=(-6, 4), lanchor="end", lsize=10)
    s.box(430, 192, 190, 30, "El **comercio** recibe ≈ 98–99 €", tone="white", size=10.5)
    s.arrow(525, 223, 525, 245, color="orange", label="reparto de la tasa", loff=(-6, 4), lanchor="end", lsize=10)
    for j, (t, b) in enumerate([("Emisor", "intercambio"), ("Red", "tasa de marca"), ("Adquirente", "margen")]):
        s.box(430 + j * 64, 246, 62, 40, b, title=t, tone="orange", size=9, title_size=9.5, pad=3)
    s.text(525, 304, "Límite UE al intercambio en tarjetas", size=9.5, color="muted")
    s.text(525, 317, "de consumo: 0,2% débito, 0,3% crédito", size=9.5, color="muted")
    s.text(525, 337, "KPI: volumen de pagos × comisión", size=10, color="orange", bold=True)
    return s.render()


def mini_banking():
    s = Svg(200, 110, "Tipo de los depósitos 1% y tipo de los préstamos 4,5%: el diferencial de 3,5 puntos es el margen de intereses del banco.")
    base = 86
    s.line(54, base - 14, 134, base - 14, color="green", dash="3 2")
    s.line(120, base - 63, 134, base - 63, color="green", dash="3 2")
    s.rect(18, base - 14, 36, 14, fill="orange", stroke="orange", rx=2, opacity=0.85)
    s.rect(84, base - 63, 36, 63, fill="blue", stroke="blue", rx=2, opacity=0.85)
    s.line(8, base, 138, base, color="muted")
    s.text(36, base - 18, "1%", size=9.5, bold=True)
    s.text(102, base - 67, "4,5%", size=9.5, bold=True)
    s.text(36, 100, "depósitos", size=9.5, color="muted")
    s.text(102, 100, "préstamos", size=9.5, color="muted")
    s.arrow(134, base - 15, 134, base - 62, color="green", head="both", sw=1.2)
    s.text(139, 44, "diferencial", size=9.5, color="green", bold=True, anchor="start")
    s.text(139, 57, "3,5 puntos", size=9.5, color="green", bold=True, anchor="start")
    s.text(139, 70, "= NII", size=9.5, color="green", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 4 seguros
def fig_insurance():
    s = Svg(640, 334, "Seguros: las primas de 100 se cobran por adelantado y se invierten como float; los siniestros se pagan después, en uno o dos "
                      "años los de cola corta y a lo largo de décadas los de cola larga. A la derecha, de cada 100 de prima: siniestros 67, gastos fijos "
                      "18, gastos variables 10, beneficio técnico 5: ratio combinado del 95%.")
    s.text(20, 18, "Ciclo invertido: se cobra antes y se paga después", size=11.5, bold=True, anchor="start")
    ax = 160
    s.rect(64, 62, 326, 78, fill="blue_s", stroke="blue", rx=6)
    s.text(227, 96, "Float: invertido en bonos, inmuebles, hipotecas", size=10.5, color="blue", bold=True)
    s.text(227, 113, "→ ingresos financieros ≈ 4 € por cada 100 €", size=10.5, color="blue")
    s.arrow(50, 32, 50, ax - 1, color="green", sw=2.2)
    s.text(58, 46, "100 € de primas, cobradas antes", size=10.5, color="green", bold=True, anchor="start")
    s.line(40, ax, 396, ax, color="fg", sw=1.4)
    for x, t in [(50, "0"), (100, "1"), (150, "2"), (215, "5"), (290, "10"), (370, "30 años")]:
        s.line(x, ax - 3, x, ax + 3, color="fg")
        s.text(x + 4 if x == 50 else x, ax - 6, t, size=9, color="muted", anchor="start" if x == 50 else "middle")
    for x, h in zip([56, 70, 84, 98, 112, 126], [46, 56, 40, 30, 20, 12]):
        s.rect(x, ax + 2, 11, h, fill="red", stroke="red", rx=1, opacity=0.8)
    for j, h in enumerate([10, 9, 9, 8, 8, 7, 7, 6, 6, 5]):
        s.rect(170 + j * 22, ax + 2, 11, h, fill="red", stroke="red", rx=1, opacity=0.8)
    s.text(270, ax + 30, "cola larga: responsabilidad civil, vida, rentas (décadas)", size=9.5, color="red")
    s.text(56, ax + 74, "cola corta: autos, hogar, pagados en 1–2 años", size=10, color="red", anchor="start")
    s.text(56, ax + 90, "siniestros ≈ 67 € de cada 100 €, pagados con el tiempo", size=10, color="muted", anchor="start")
    s.pill(20, 268, "KPI: ratio combinado; siniestralidad; ratio de solvencia; retención", tone="green", size=10)

    s.text(436, 18, "Por cada 100 € de prima (típico)", size=11, bold=True, anchor="start")
    s.arrow(254, 42, 443, 42, color="muted", label="a dónde va cada 100 €", lsize=10)
    mids = vseg(s, 444, 30, 46, 250, [(67, RED), (18, BLUE), (10, ORANGE), (5, GREEN)])
    labs = [("Siniestros 67", "siniestralidad 67%", "red"), ("Gastos fijos 18", "personal, TI, peritos", "blue"),
            ("Gastos variables 10", "corredores, reaseguro", "orange")]
    for m, (a, b, c) in zip(mids, labs):
        s.text(498, m - 3, a, size=10, color=c, bold=True, anchor="start")
        s.text(498, m + 9, b, size=9.5, color="muted", anchor="start")
    s.text(498, mids[3] + 6, "Beneficio técnico 5", size=10, color="green", bold=True, anchor="start")
    s.text(620, 298, "siniestros 67 + gastos 28 = ratio combinado 95%", size=10, bold=True, anchor="end")
    s.text(620, 313, "+ ingresos financieros ≈ 4", size=10, color="blue", bold=True, anchor="end")
    s.text(620, 328, "= resultado antes de impuestos ≈ 9 por cada 100 €", size=10, color="green", bold=True, anchor="end")
    return s.render()


def mini_insurance():
    s = Svg(200, 110, "Un fondo común: entran 100 de primas y salen 67 de siniestros, 28 de gastos y 5 de margen; mientras tanto, el float genera intereses.")
    s.arrow(4, 51, 29, 51, color="green", sw=1.6, label="100", lsize=9.5)
    s.box(30, 28, 64, 46, "fondo de primas", tone="blue", size=9.5, bold=True)
    for y, t, c in [(36, "67 siniestros", RED), (51, "28 gastos", ORANGE), (66, "5 margen", GREEN)]:
        s.arrow(95, y, 112, y, color=c, sw=1.4)
        s.text(116, y + 3.5, t, size=9.5, color=c, bold=True, anchor="start")
    s.text(100, 14, "ratio combinado 95%", size=9.5, bold=True)
    s.text(100, 90, "float invertido hasta", size=9, color="blue")
    s.text(100, 101, "pagar los siniestros", size=9, color="blue")
    return s.render()


# ------------------------------------------------------------------ 5 energía
def fig_energy():
    s = Svg(640, 374, "Petróleo y gas en tres segmentos: el upstream gana el precio del crudo menos el coste de extracción y oscila con él; el midstream "
                      "cobra tarifas por volumen y es estable; el downstream gana el margen de refino. El crudo es cerca del 85% de los costes de una "
                      "refinería. Debajo: la cadena eléctrica, de la generación a la comercialización.")
    xs, w = [20, 228, 436], 184
    heads = [("Upstream\nexploración y producción", ORANGE), ("Midstream\ntransporte y almacenamiento", BLUE),
             ("Downstream\nrefino y venta", GREEN)]
    earns = ["**(precio del crudo − coste de extracción) × barriles**\nmucho capex, riesgo de pozo seco, precio de mercado",
             "**tarifa × volumen transportado o almacenado**\ncontratos regulados o take-or-pay",
             "**margen de refino × volumen procesado**\n(productos − crudo), más las gasolineras"]
    kpis = [("KPI: precio de equilibrio del crudo,", "coste de extracción por barril,", "reposición de reservas"),
            ("KPI: volumen transportado,", "utilización, % de la capacidad", "bajo contrato"),
            ("KPI: margen de refino por barril,", "utilización, volumen minorista", "")]
    lines = [[0, 14, -10, 16, -14, 6, 18, -8, 12, -16, 4, 15, -6],
             [12, 12, 13, 12, 12, 13, 12, 12, 13, 12, 12, 13, 12],
             [6, 10, 4, -2, 8, 12, 5, 0, 9, 11, 3, 7, 10]]
    for i, x in enumerate(xs):
        t, c = heads[i]
        pts = [(x, 12), (x + w - 10, 12), (x + w + 8, 31), (x + w - 10, 50), (x, 50)]
        if i:
            pts.append((x + 12, 31))
        s.polygon(pts, fill=c, stroke=c)
        s.text(x + w / 2 + (5 if i else 0), 31, t, size=10.5, color="white", bold=True, valign="middle")
        s.box(x, 60, w, 58, earns[i], tone="white", size=10)
        s.rect(x, 126, w, 58, fill="grey", stroke="light", rx=5)
        s.text(x + 6, 137, "beneficio en un ciclo de precios", size=9, color="muted", anchor="start")
        s.line(x + 6, 164, x + w - 6, 164, color="line", dash="3 2")
        s.path("M" + " L".join("%.1f,%.1f" % (x + 10 + j * 13.7, 164 - v) for j, v in enumerate(lines[i])), color=c, sw=1.8)
        for j, kt in enumerate(kpis[i]):
            if kt:
                s.text(x + 4, 200 + j * 12, kt, size=9.5, anchor="start")

    s.text(20, 244, "Estructura de costes del downstream (refinería típica, aprox.)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 252, 450, 22, [("crudo 85%", 85, GREEN, "white"), ("", 6, ORANGE, "white"), ("", 5, PURPLE, "white"), ("", 4, MUTED, "white")])
    for j, (c, t) in enumerate([(ORANGE, "energía 6%"), (PURPLE, "otros gastos 5%"), (MUTED, "logística, venta 4%")]):
        s.rect(482, 240 + j * 14, 9, 9, fill=c, stroke=c, rx=2)
        s.text(496, 248 + j * 14, t, size=9.5, anchor="start")

    pw = [("Generación eléctrica", "vende MWh a precio de mercado", 20), ("Redes (transporte y distribución)", "retribución regulada", 235),
          ("Comercialización", "margen estrecho, abandono de clientes", 450)]
    for t, b, x in pw:
        s.box(x, 290, 170, 46, b, title=t, tone="grey", size=10, title_size=10.5)
    s.arrow(191, 313, 234, 313, color="fg", label="MWh", lsize=10)
    s.arrow(406, 313, 449, 313, color="fg", label="MWh", lsize=10)
    s.text(20, 354, "Transición: las renovables y la electrificación (bombas de calor, coches eléctricos) recortan la demanda de crudo;",
           size=10, color="green", anchor="start", bold=True)
    s.text(20, 367, "las refinerías añaden biocombustibles y combustible sostenible de aviación (SAF)",
           size=10, color="green", anchor="start", bold=True)
    return s.render()


def mini_energy():
    s = Svg(200, 110, "Beneficio a lo largo de un ciclo de precios: el upstream oscila, el midstream se mantiene plano y el downstream se mueve con el "
                      "margen de refino.")
    rows = [("Upstream", ORANGE, [0, 12, -9, 13, -11, 5, 14, -7, 10, -12, 8]),
            ("Midstream", BLUE, [6, 6, 7, 6, 6, 7, 6, 6, 7, 6, 6]),
            ("Downstream", GREEN, [3, 6, 1, -2, 5, 7, 2, 0, 6, 4, 2])]
    for i, (t, c, vals) in enumerate(rows):
        yc = 20 + i * 34
        s.text(4, yc + 4, t, size=9.5, anchor="start", bold=True, color=c)
        s.line(74, yc, 196, yc, color="light", dash="2 2")
        s.path("M" + " L".join("%.1f,%.1f" % (76 + j * 12, yc - v) for j, v in enumerate(vals)), color=c, sw=1.6)
    return s.render()


# ------------------------------------------------------------------ 6 automoción
def fig_automotive():
    s = Svg(640, 346, "Automoción: un reloj de arena que va de muchos proveedores Tier 2 y Tier 1 a pocos fabricantes y después a muchos concesionarios "
                      "y conductores, con la posventa y la financiación de vuelta. A la derecha, un reparto del beneficio ilustrativo: vehículos nuevos, "
                      "75% de los ingresos con un 4% de margen; posventa, 15%, y financiación, 10%, con un 15%. Abajo: costes 55% fijos y 45% variables.")
    cx = 140
    tiers = [(24, 230, 34, "**Tier 2**: acero, química, chips, celdas", "grey"),
             (80, 180, 34, "**Tier 1**: frenos, asientos, electrónica", "grey"),
             (136, 120, 40, "**OEM**: diseño, montaje, marca", "solid_blue"),
             (196, 180, 34, "**Concesionarios**: franquicia o agencia", "grey"),
             (252, 230, 34, "**Conductores y flotas**", "white")]
    for y, w, h, t, tone in tiers:
        s.box(cx - w / 2, y, w, h, t, tone=tone, size=10.5)
    flows = ["materiales, piezas", "sistemas completos", "coches al por mayor", "coche, crédito, servicio"]
    for i in range(4):
        y1 = tiers[i][0] + tiers[i][2]
        y2 = tiers[i + 1][0]
        s.arrow(cx, y1 + 1, cx, y2 - 1, color="fg", sw=1.3, label=flows[i], lsize=10)
    s.path("M256,269 Q280,269 280,247 L280,178 Q280,156 258,156 L201,156", color="green", sw=1.6, head="end")
    s.vtext(292, 206, "posventa y financiación: alto margen", size=10, color="green")

    s.text(475, 18, "Reparto del beneficio (profit pool)", size=10.5, bold=True)
    s.text(475, 32, "por cada 100 € de ingresos (ilustrativo)", size=10.5, bold=True)
    x0, y0, W, k = 330, 270, 290, 8.0
    s.line(x0, y0, x0 + W + 2, y0, color="fg")
    s.line(x0, y0, x0, 122, color="fg")
    for m in (5, 10, 15):
        s.line(x0 - 3, y0 - m * k, x0, y0 - m * k, color="fg")
        s.text(x0 - 5, y0 - m * k + 3.5, "%d%%" % m, size=9.5, color="muted", anchor="end")
    pool = [(0.75, 4, BLUE), (0.15, 15, GREEN), (0.10, 15, PURPLE)]
    xx = x0
    for share, m, c in pool:
        ww = W * share
        s.rect(xx, y0 - m * k, ww, m * k, fill=c, stroke="white", rx=0, sw=1, opacity=0.85)
        xx += ww
    s.text(x0 + W * 0.375, y0 - 16, "Vehículos nuevos: 75% × 4% = 3,0", size=10, color="white", bold=True, valign="middle")
    s.text(x0 + W * 0.825, y0 - 15 * k - 5, "2,25", size=10, bold=True, color="green")
    s.text(x0 + W * 0.95, y0 - 15 * k - 5, "1,5", size=10, bold=True, color="purple")
    s.text(340, 168, "Posventa: 15% × 15% de margen = 2,25", size=10, color="green", bold=True, anchor="start")
    s.text(340, 184, "Financiación: 10% × 15% de margen = 1,5", size=10, color="purple", bold=True, anchor="start")
    s.text(340, 208, "Beneficio total = 3,0 + 2,25 + 1,5 = 6,75", size=10, bold=True, anchor="start")
    s.text(x0 + W * 0.375, 283, "75% de los ingresos", size=9.5, color="muted")
    s.text(x0 + W * 0.825, 283, "15%", size=9.5, color="muted")
    s.text(x0 + W * 0.95, 283, "10%", size=9.5, color="muted")
    s.text(475, 297, "peso en los ingresos →", size=9.5, color="muted")

    hseg(s, 20, 304, 600, 20, [("Fijos 55%: plantas, maquinaria, I+D, personal, marketing", 55, BLUE, "white"),
                               ("Variables 45%: piezas, materiales, mano de obra", 45, ORANGE, "white")], size=9.5)
    s.text(20, 340, "KPI: utilización de planta (equilibrio ≈ 75–80%), beneficio por vehículo, I+D/ventas, días de stock en concesionario",
           size=10, color="muted", anchor="start")
    return s.render()


def mini_automotive():
    s = Svg(200, 110, "Reloj de arena: muchos proveedores arriba, pocos fabricantes en la cintura y muchos concesionarios y conductores abajo.")
    s.polygon([(14, 6), (186, 6), (112, 50), (112, 60), (186, 104), (14, 104), (88, 60), (88, 50)], fill="blue_s", stroke="blue")
    s.text(100, 15, "proveedores Tier 2 → Tier 1", size=9.5, bold=True)
    s.box(78, 45, 44, 20, "OEM", tone="solid_blue", size=9.5, bold=True, rx=4, pad=2)
    s.text(100, 97, "concesionarios → clientes", size=9.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ 7 farmacéutico
def fig_pharma():
    s = Svg(640, 364, "Farmacéutico: la cronología de un fármaco desde el descubrimiento (3 a 6 años), la fase preclínica (1 a 2) y tres fases clínicas "
                      "(6 a 8) hasta la aprobación, con unas 10.000 moléculas por cada fármaco aprobado; después, ventas bajo patente y una caída "
                      "cuando entran los genéricos. Flujos de caja anuales ilustrativos. Abajo: costes 75% fijos y 25% variables.")

    def X(yr):
        return 40 + yr * 20.5
    s.text(20, 16, "De la molécula a la caída de patente (cronología típica; flujos de caja ilustrativos)", size=11.5, bold=True, anchor="start")
    phases = [(0, 4.5, "Descubrimiento\n3–6 años", PURPLE), (4.5, 6, "Pre-\nclín.", PURPLE), (6, 7.5, "F. I", BLUE), (7.5, 9.5, "F. II", BLUE),
              (9.5, 12.5, "Fase III", BLUE), (12.5, 13.5, "", ORANGE), (13.5, 25, "ventas bajo patente ≈ 10–11 años", GREEN),
              (25, 28, "genéricos", "#c3ccd9")]
    for a, b, t, c in phases:
        s.rect(X(a), 40, X(b) - X(a), 26, fill=c, stroke="white", rx=0, sw=1)
        if t:
            s.text((X(a) + X(b)) / 2, 53, t, size=9 if "\n" in t else 9.5, color="fg" if c == "#c3ccd9" else "white", bold=True, valign="middle")
    for yr, t in [(2.25, "≈10.000 moléculas"), (5.25, "≈250"), (9.25, "≈5 en ensayos"), (13, "1 aprobado")]:
        s.text(X(yr), 34, t, size=9.5, bold=True, color="fg")
    s.line(X(0), 74, X(28), 74, color="muted")
    for yr in range(0, 28, 5):
        s.line(X(yr), 72, X(yr), 76, color="muted")
        s.text(X(yr), 87, "%d" % yr + (" años" if yr == 25 else ""), size=9, color="muted")

    zero, k = 200, 9.0
    cf = [-1, -1, -1, -1, -1, -1.5, -2, -2, -3, -3, -4.5, -4.5, -4.5, -3, 1, 4, 7, 9, 10, 10, 10, 10, 10, 10, 10, 2, 1.5, 1.5]
    for yr, v in enumerate(cf):
        c = RED if v < 0 else GREEN
        top = zero - v * k if v > 0 else zero
        s.rect(X(yr) + 3, top, 14.5, abs(v) * k, fill=c, stroke=c, rx=1, opacity=0.8)
    s.line(X(0), zero, X(28), zero, color="fg")
    s.text(X(0), 104, "flujo de caja anual", size=9.5, color="muted", anchor="start")
    s.text(X(21), 104, "ventas máximas bajo patente", size=10, color="green", bold=True)
    s.text(X(6.5), 258, "consumo de caja: I+D y ensayos clínicos", size=10, color="red", bold=True)
    s.line(X(25), 96, X(25), zero, color="red", dash="4 3")
    s.arrow(X(14) + 10, 222, X(14) + 10, zero + 1, color="green", sw=1.3)
    s.text(X(14) + 16, 224, "lanzamiento", size=10, color="green", bold=True, anchor="start")
    s.arrow(X(25) + 10, 210, X(25) + 10, zero + 1, color="red", sw=1.3)
    s.text(614, 222, "patente: ≈ 20 años desde la solicitud;", size=10, color="red", anchor="end")
    s.text(614, 236, "los genéricos captan ≈ 80% de las ventas", size=10, color="red", anchor="end", bold=True)

    hseg(s, 20, 278, 600, 22, [("Fijos 75%", 75, BLUE, "white"), ("Variables 25%", 25, ORANGE, "white")], size=10.5)
    s.text(24, 316, "I+D y ensayos clínicos; asuntos regulatorios; red de ventas y enlace médico", size=9.5, anchor="start")
    s.text(24, 329, "plantas con certificación GMP y control de calidad; gastos generales", size=9.5, anchor="start")
    for j, t in enumerate(["API y excipientes", "distribución, cadena de frío", "análisis de lotes"]):
        s.text(474, 316 + j * 13, t, size=9.5, anchor="start")
    s.text(24, 356, "KPI: I+D ≈ 15–20% de las ventas, cartera (pipeline) por fase, ventas máximas, años de exclusividad restantes",
           size=10, color="muted", anchor="start", bold=True)
    return s.render()


def mini_pharma():
    s = Svg(200, 110, "Embudo: unas 10.000 moléculas cribadas, 250 en ensayos preclínicos, 5 en ensayos clínicos y 1 fármaco aprobado.")
    bands = [(190, 150, "10.000 moléculas", "purple_s", "purple"), (150, 110, "250 preclínicas", "blue_s", "blue"),
             (110, 70, "5 en ensayos", "blue_s", "blue"), (70, 46, "1 fármaco", "green_s", "green")]
    y = 6
    for top, bot, t, f, st in bands:
        h = 22
        s.polygon([(100 - top / 2, y), (100 + top / 2, y), (100 + bot / 2, y + h), (100 - bot / 2, y + h)], fill=f, stroke=st)
        s.text(100, y + h / 2, t, size=9.5, bold=True, valign="middle")
        y += h + 3
    return s.render()


# ------------------------------------------------------------------ 8 distribución y restauración
def fig_retail():
    s = Svg(640, 350, "Distribución y restauración: las ventas por tienda son la afluencia por la conversión por el ticket medio. A dónde van 10 € de "
                      "ventas de un restaurante: comida 3,00, personal 3,00, alquiler 0,90, otros 2,10, margen de tienda 1,00. Abajo: tiendas propias, "
                      "franquicia y alta cocina.")
    s.text(20, 16, "Qué mueve las ventas por tienda", size=11.5, bold=True, anchor="start")
    s.box(20, 100, 104, 56, "Ventas por tienda", tone="solid_blue", size=11.5, bold=True)
    kids = [("Afluencia", "ubicación, marca, horario"), ("Conversión", "personal, stock en lineal, tiempo de cola"),
            ("Ticket medio", "cesta, venta sugerida, menús")]
    jx = 140
    s.line(124, 128, jx, 128, color="blue")
    s.line(jx, 52, jx, 204, color="blue")
    for (t, b), y in zip(kids, [26, 102, 178]):
        s.box(156, y, 160, 52, b, title=t, tone="blue", size=10, title_size=11)
        s.line(jx, y + 26, 156, y + 26, color="blue")
    for y in (90, 166):
        s.text(236, y, "×", size=14, bold=True, color="blue", valign="middle")
    s.text(72, 178, "× número de tiendas", size=10, color="muted")
    s.text(72, 192, "+ online y a domicilio", size=10, color="muted")
    s.arrow(317, 128, 361, 128, color="fg", label="10 €", lsize=10)

    s.text(362, 16, "Restaurante: a dónde van 10 € de ventas", size=11, bold=True, anchor="start")
    mids = vseg(s, 362, 28, 56, 220, [(30, ORANGE), (30, BLUE), (9, PURPLE), (21, "#9aa5b4"), (10, GREEN)])
    s.text(426, mids[0] + 4, "3,00 € comida y envases (30%)", size=10, anchor="start")
    s.text(426, mids[1] + 4, "3,00 € personal (30%)", size=10, anchor="start")
    s.text(426, 98, "coste primo = 60% de las ventas", size=10, color="red", bold=True, anchor="start")
    s.text(426, mids[2] + 4, "0,90 € alquiler (9%)", size=10, anchor="start")
    s.text(426, mids[3] - 2, "2,10 € energía, marketing, cánones,", size=10, anchor="start")
    s.text(426, mids[3] + 11, "apps de reparto, tarjetas (21%)", size=10, anchor="start")
    s.text(426, mids[4] + 4, "1,00 € margen de tienda (10%)", size=10, color="green", bold=True, anchor="start")

    models = [("Tiendas propias: Inditex, Starbucks", "se queda todo el margen de la tienda; asume el alquiler, el personal y el riesgo de stock", "blue"),
              ("Franquicia: McDonald's", "el franquiciador cobra alquiler + un canon sobre ventas; el franquiciado gestiona la tienda y su riesgo", "orange"),
              ("Alta cocina: El Bulli", "un laboratorio creativo con pocos cubiertos; buena parte de los ingresos venía de fuera (libros, colaboraciones)",
               "purple")]
    for i, (t, b, tone) in enumerate(models):
        s.box(20 + i * 203.5, 262, 193, 78, b, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


def mini_retail():
    s = Svg(200, 110, "Fórmula: la afluencia por la conversión por el ticket medio es igual a las ventas por tienda.")
    for i, t in enumerate(["afluencia", "conversión", "ticket"]):
        x = 4 + i * 70
        s.box(x, 14, 52, 28, t, tone="blue", size=9, rx=5, pad=1)
        if i:
            s.text(x - 9, 28, "×", size=12, bold=True, color="blue", valign="middle")
    s.arrow(100, 43, 100, 63, color="fg", sw=1.2)
    s.box(40, 64, 120, 26, "ventas por tienda", tone="solid_blue", size=10, bold=True, rx=5)
    s.text(100, 104, "× tiendas, + online", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9 medios
def fig_media():
    s = Svg(640, 322, "Tres modelos de medios. Prensa: los lectores pagan el precio de portada y los anunciantes pagan por la audiencia. Streaming: los "
                      "suscriptores pagan cada mes y el servicio paga un presupuesto de contenidos fijo. Plataforma de reparto: el cliente paga 27,50, "
                      "el restaurante recibe 17,50 y el repartidor 5,50. Cada uno con su estructura de costes y sus KPI típicos.")
    cols = [20, 230, 440]
    heads = [("Prensa: publicidad", "solid_dark"), ("Streaming: suscripción", "solid_blue"), ("Plataforma: comisión", "solid_orange")]
    for x, (t, tone) in zip(cols, heads):
        s.box(x, 10, 180, 24, t, tone=tone, size=10.5, bold=True)

    # prensa
    x = cols[0]
    s.box(x + 15, 50, 150, 28, "Periódico", tone="white", size=10.5, bold=True)
    s.box(x, 140, 76, 28, "Lectores", tone="grey", size=10)
    s.box(x + 104, 140, 76, 28, "Anunciantes", tone="grey", size=10, pad=4)
    s.arrow(x + 38, 139, x + 38, 79, color="fg", sw=1.3)
    s.text(x + 32, 104, "€ precio", size=9.5, anchor="end")
    s.text(x + 32, 116, "de portada", size=9.5, anchor="end")
    s.arrow(x + 142, 139, x + 142, 79, color="blue", sw=1.3)
    s.text(x + 148, 104, "€ anuncios:", size=9.5, anchor="start", color="blue", bold=True)
    s.text(x + 148, 116, "la mayor parte", size=9.5, anchor="start", color="blue", bold=True)
    s.arrow(x + 77, 154, x + 103, 154, color="muted", dash="3 2", sw=1.2)
    s.text(x + 90, 184, "la difusión fija las tarifas", size=9.5, color="muted")

    # streaming
    x = cols[1]
    s.box(x + 15, 50, 150, 28, "Servicio de streaming", tone="white", size=10.5, bold=True)
    s.box(x, 140, 76, 28, "Suscriptores", tone="grey", size=10, pad=4)
    s.box(x + 104, 140, 76, 28, "Estudios, deporte", tone="grey", size=10)
    s.arrow(x + 38, 139, x + 38, 79, color="blue", sw=1.3)
    s.text(x + 44, 104, "€ al", size=9.5, anchor="start", color="blue", bold=True)
    s.text(x + 44, 116, "mes", size=9.5, anchor="start", color="blue", bold=True)
    s.arrow(x + 142, 79, x + 142, 139, color="fg", sw=1.3)
    s.text(x + 148, 104, "€ contenidos", size=9.5, anchor="start")
    s.text(x + 148, 116, "(fijo)", size=9.5, anchor="start")
    s.arrow(x + 38, 169, x + 38, 186, color="red", dash="3 2", sw=1.2)
    s.text(x + 44, 183, "abandono (churn)", size=9.5, color="red", anchor="start", bold=True)

    # plataforma
    x = cols[2]
    s.box(x, 46, 76, 26, "Clientes", tone="grey", size=10, pad=4)
    s.box(x + 104, 46, 76, 26, "Restaurantes", tone="grey", size=10, pad=4)
    s.box(x + 10, 100, 160, 28, "La plataforma retiene 10 €", tone="solid_orange", size=10.5, bold=True)
    s.box(x + 52, 152, 76, 26, "Repartidores", tone="grey", size=10, pad=4)
    s.arrow(x + 38, 73, x + 38, 99, color="blue", sw=1.3)
    s.text(x + 32, 84, "paga", size=9.5, anchor="end", color="blue", bold=True)
    s.text(x + 32, 96, "27,50 €", size=9.5, anchor="end", color="blue", bold=True)
    s.arrow(x + 142, 99, x + 142, 73, color="fg", sw=1.3)
    s.text(x + 148, 84, "recibe", size=9.5, anchor="start")
    s.text(x + 148, 96, "17,50 €", size=9.5, anchor="start")
    s.arrow(x + 90, 129, x + 90, 151, color="fg", sw=1.3)
    s.text(x + 96, 144, "5,50 €", size=9.5, anchor="start")

    notes = [("perecedero: lo que no se vende", "no vale nada al día siguiente"),
             ("contenido fijo: su coste por", "suscriptor baja al crecer la base"),
             ("por pedido (ilustrativo): cesta de 25 €,", "comisión 30% + tarifa 2,50 € = 10 €")]
    bars = [("base de costes, %", [("35", 35, BLUE), ("30", 30, PURPLE), ("20", 20, ORANGE), ("15", 15, MUTED)]),
            ("% de los ingresos", [("55", 55, BLUE), ("10", 10, PURPLE), ("10", 10, ORANGE), ("5", 5, MUTED), ("20", 20, GREEN)]),
            ("% de los 10 € que retiene", [("55", 55, BLUE), ("15", 15, PURPLE), ("20", 20, ORANGE), ("10", 10, GREEN)])]
    legends = [("redacción 35; impresión, papel 30", "distribución 20; generales 15"),
               ("contenido 55; tecnología 10; marketing 10", "generales 5; margen operativo 20"),
               ("repartidores 55; pagos, soporte 15", "promociones 20; contribución 10")]
    kp = [("KPI: difusión, suscriptores digitales,", "CPM publicitario, devoluciones"),
          ("KPI: suscriptores, ARPU, abandono,", "gasto en contenidos / ingresos"),
          ("KPI: pedidos, comisión (take rate),", "contribución por pedido, CAC/LTV")]
    for i, x in enumerate(cols):
        s.text(x + 90, 202, notes[i][0], size=9.5, color="fg")
        s.text(x + 90, 214, notes[i][1], size=9.5, color="fg")
        s.text(x, 232, bars[i][0], size=9, color="muted", anchor="start")
        hseg(s, x, 237, 180, 18, [(a, v, c, "white") for a, v, c in bars[i][1]], size=9.5)
        s.text(x + 90, 270, legends[i][0], size=9.5, color="muted")
        s.text(x + 90, 282, legends[i][1], size=9.5, color="muted")
        s.text(x + 90, 302, kp[i][0], size=9.5, bold=True)
        s.text(x + 90, 314, kp[i][1], size=9.5, bold=True)
    return s.render()


def mini_media():
    s = Svg(200, 110, "Plataforma de dos lados: usuarios y vendedores a cada lado de la plataforma, efectos de red que los unen y una comisión en cada pedido.")
    s.box(1, 44, 52, 24, "usuarios", tone="blue", size=9.5, rx=5, pad=2)
    s.box(67, 42, 60, 28, "plataforma", tone="solid_orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(139, 44, 60, 24, "vendedores", tone="green", size=9.5, rx=5, pad=2)
    s.arrow(54, 56, 66, 56, color="blue", sw=1.2)
    s.arrow(128, 56, 138, 56, color="green", sw=1.2)
    s.path("M27,43 C27,16 169,16 169,43", color="purple", sw=1.2, dash="3 2", head="both")
    s.text(100, 16, "efectos de red", size=9, color="purple", bold=True)
    s.text(100, 88, "comisión en cada pedido", size=9.5, color="orange", bold=True)
    s.text(100, 102, "contenido: fijo, coste marginal cero", size=8.8, color="muted")
    return s.render()


# ------------------------------------------------------------------ 10 industrial
def fig_industrial():
    s = Svg(640, 372, "El sistema de valor de Termoibérica: proveedores de componentes, la planta de Paterna, distribuidores y 1.400 instaladores "
                      "certificados que eligen e instalan la marca para los propietarios; las ayudas de la UE tiran de la demanda, los rivales asiáticos "
                      "empujan los precios a la baja y la garantía y los recambios vuelven. Abajo: estructura de costes típica, componentes 55% de las "
                      "ventas y un 10% de margen.")
    s.box(20, 20, 176, 44, "compresores, intercambiadores (Asia, Europa)", title="Proveedores de componentes", tone="grey", size=9.5,
          title_size=10.5)
    s.box(250, 20, 140, 44, "stock, crédito, logística", title="Distribuidores profesionales", tone="grey", size=9.5, title_size=10.5)
    s.box(480, 20, 140, 44, "tiran de la demanda de bombas de calor", title="Ayudas UE a reformas", tone="green", size=9.5, title_size=10.5)
    s.box(20, 100, 140, 60, "montaje, calidad, I+D", title="Planta (Paterna)", tone="solid_blue", size=10, title_size=11)
    s.box(250, 94, 140, 72, "1.400 certificados; eligen e instalan la marca", title="Instaladores: el cliente real",
          tone="solid_orange", size=10, title_size=10.5)
    s.box(480, 100, 140, 60, "compra confort y una factura baja, rara vez una marca", title="Hogar o promotora", tone="white", size=10,
          title_size=10.5)
    s.box(250, 192, 140, 38, "Grupos asiáticos: precios ≈ 20% más bajos", tone="red", size=10)

    s.arrow(90, 65, 90, 99, color="fg", sw=1.3)
    s.text(96, 80, "componentes", size=9.5, anchor="start")
    s.text(96, 92, "≈ 55% de las ventas", size=9.5, anchor="start", bold=True)
    s.path("M161,110 L205,110 L205,42 L249,42", color="fg", sw=1.3, head="end")
    s.text(211, 80, "unidades", size=9.5, anchor="start")
    s.arrow(320, 65, 320, 93, color="fg", sw=1.3, label="unidades, crédito", lsize=9.5)
    s.arrow(161, 140, 249, 140, color="blue", sw=1.3, label="formación, puntos", lsize=9.5)
    s.arrow(391, 118, 479, 118, color="orange", sw=1.3, label="elige e instala", lsize=9.5)
    s.arrow(479, 148, 391, 148, color="green", sw=1.3, label="€ precio final", lsize=9.5, loff=(0, 13))
    s.arrow(550, 65, 550, 99, color="green", sw=1.3, label="demanda", lsize=9.5)
    s.arrow(320, 191, 320, 167, color="red", sw=1.3, dash="4 3", label="presión en precios", lsize=9.5)
    s.path("M550,161 C550,300 90,300 90,161", color="green", sw=1.4, head="end", dash="5 3")
    s.text(320, 284, "garantía, recambios, servicio: plazo de 2 semanas en Iberia y de 12 en Chile", size=10, color="green", bold=True)

    s.text(20, 302, "Adónde van 100 € de ventas (fabricante típico de bombas de calor; margen ≈ el 9,8% del caso)", size=10.5, bold=True,
           anchor="start")
    hseg(s, 20, 310, 600, 24, [("componentes y materiales 55%", 55, BLUE, "white"), ("personal 10", 10, PURPLE, "white"),
                               ("planta 8", 8, MUTED, "white"), ("5", 5, ORANGE, "white"), ("4", 4, "#8a5cc7", "white"),
                               ("ventas 8", 8, "#c06a2b", "white"), ("margen 10", 10, GREEN, "white")], size=9.5)
    s.text(20, 349, "planta = gastos generales, amortización; 5 = logística, garantía; 4 = I+D; ventas = ventas, marketing, instaladores",
           size=9.5, color="muted", anchor="start")
    s.text(20, 365, "KPI del caso: plazo 2 vs. 12 sem.; instaladores certificados 1.400 vs. 0–35; reclamaciones por 100 uds. 1,1 vs. 4,8",
           size=10, anchor="start")
    return s.render()


def mini_industrial():
    s = Svg(200, 110, "Fabricante, instalador, hogar: el instalador del medio elige la marca; el 92% de las ventas pasa por instaladores y distribuidores.")
    s.box(2, 44, 58, 28, "fabricante", tone="blue", size=9.5, rx=5, pad=2)
    s.box(72, 38, 58, 40, "instalador", tone="solid_orange", size=10, bold=True, rx=6, pad=2)
    s.box(146, 44, 52, 28, "hogar", tone="white", size=9.5, rx=5, pad=2)
    s.arrow(61, 58, 71, 58, color="fg", sw=1.2)
    s.arrow(131, 58, 145, 58, color="fg", sw=1.2)
    s.text(101, 28, "prescriptor: elige la marca", size=9.5, color="orange", bold=True)
    s.text(100, 96, "92% de las ventas por el canal", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 11 construcción y sector público
def fig_construction():
    s = Svg(640, 396, "Construcción e inmobiliario: los bancos prestan a la promotora, los compradores le pagan, el ayuntamiento concede las licencias y la "
                      "promotora paga un precio cerrado a la constructora (contratista principal) y unos honorarios a los arquitectos; la constructora "
                      "compra materiales y paga a los subcontratistas al final. A la derecha, el precio de una vivienda nueva: suelo 30%, construcción "
                      "45%, costes blandos 8%, financiación y comercialización 5%, margen de la promotora 12%. Abajo: el marco de los casos del sector "
                      "público.")
    s.box(20, 26, 90, 46, "deuda", title="Bancos", tone="grey", size=10, title_size=10.5)
    s.box(150, 26, 130, 46, "compra suelo, financia, vende o alquila", title="Promotora", tone="solid_blue", size=10, title_size=11)
    s.box(320, 26, 90, 46, "pagan precio o renta", title="Compradores", tone="grey", size=10, title_size=10.5)
    s.arrow(111, 49, 149, 49, color="muted", label="préstamos", lsize=9.5, loff=(0, -27))
    s.arrow(319, 49, 281, 49, color="green", label="€ precio, renta", lsize=9.5, loff=(0, -27))

    s.box(20, 118, 90, 46, "licencias, urbanismo", title="Ayuntamiento", tone="grey", size=9.5, title_size=10.5)
    s.box(150, 118, 130, 46, "precio cerrado; asume el riesgo de ejecución", title="Constructora", tone="orange", size=9.5, title_size=10.5)
    s.box(320, 118, 90, 46, "2–10% del coste", title="Arquitectos, ingenieros", tone="purple", size=9.5, title_size=10)
    s.path("M65,117 L65,95 L170,95 L170,73", color="muted", sw=1.3, head="end")
    s.text(112, 91, "licencias", size=9.5, color="muted")
    s.arrow(215, 73, 215, 117, color="orange", sw=1.3, label="precio cerrado", lsize=9.5, lpos=0.8, loff=(-6, 4), lanchor="end")
    s.path("M265,73 L265,88 L365,88 L365,117", color="purple", sw=1.3, head="end")
    s.text(318, 84, "honorarios", size=9.5, color="purple")

    s.box(20, 208, 90, 46, "cemento, maquinaria", title="Materiales", tone="grey", size=9.5, title_size=10)
    s.box(150, 208, 130, 46, "gremios, cobran al final", title="Subcontratistas", tone="grey", size=9.5, title_size=10.5)
    s.box(320, 208, 90, 46, "baja por la cadena", title="Riesgo", tone="red", size=9.5, title_size=10.5)
    s.path("M65,207 L65,186 L170,186 L170,165", color="muted", sw=1.3, head="end")
    s.text(112, 182, "suministros", size=9.5, color="muted")
    s.arrow(215, 165, 215, 207, color="orange", sw=1.3, label="gremios, cobran los últimos", lsize=9.5)

    s.text(630, 16, "Desglose del precio de una vivienda nueva", size=10.5, bold=True, anchor="end")
    mids = vseg(s, 444, 26, 48, 220, [(30, ORANGE), (45, BLUE), (8, PURPLE), (5, MUTED), (12, GREEN)])
    s.text(500, mids[0] + 4, "Suelo 30%", size=10, anchor="start", bold=True)
    s.text(500, mids[1] - 2, "Construcción 45%", size=10, anchor="start", bold=True)
    s.text(500, mids[1] + 11, "(la constructora solo", size=9.5, anchor="start", color="muted")
    s.text(500, mids[1] + 23, "gana un 3–5%)", size=9.5, anchor="start", color="muted")
    s.text(500, mids[2] + 3, "Costes blandos 8%", size=10, anchor="start")
    s.text(500, mids[3] + 5, "Financiación, ventas 5%", size=10, anchor="start")
    s.text(500, mids[4] + 4, "Promotora: margen 12%", size=10, anchor="start", bold=True, color="green")

    s.text(20, 284, "Caso del sector público: dinero escaso, resultados de política pública", size=11.5, bold=True, anchor="start")
    pub = [("Objetivo", "p. ej., reducir listas de espera, acceso, descarbonizar", "blue"),
           ("Restricción presupuestaria", "impuestos, fondos UE, tasas, deuda", "orange"),
           ("Prestación", "directa, licitación o CPP; pago por resultados", "grey"),
           ("Resultado por €", "días de espera, coste por paciente, utilización", "green")]
    for i, (t, b, tone) in enumerate(pub):
        s.box(20 + i * 158, 294, 124, 60, b, title=t, tone=tone, size=9.5, title_size=10.5)
    for i, lab in enumerate(["con", "vía", "da"]):
        x1 = 20 + i * 158 + 124
        s.arrow(x1 + 1, 324, x1 + 33, 324, color="fg", sw=1.3, label=lab, lsize=9.5)
    s.path("M556,355 C556,384 82,384 82,355", color="blue", sw=1.3, head="end", dash="4 3")
    s.text(320, 391, "compara con otras regiones y redefine el objetivo", size=9.5, color="blue")
    return s.render()


def mini_construction():
    s = Svg(200, 110, "Cascada: la promotora paga un precio fijo a la constructora, que paga a los subcontratistas al final; el riesgo baja por la cadena.")
    s.box(4, 6, 84, 24, "promotora", tone="solid_blue", size=9.5, bold=True, rx=5, pad=2)
    s.box(58, 43, 84, 24, "constructora", tone="orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(112, 80, 84, 24, "subcontratista", tone="grey", size=9.5, rx=5, pad=2)
    s.arrow(72, 31, 72, 42, color="fg", sw=1.2)
    s.text(66, 40, "precio fijo", size=9, anchor="end")
    s.arrow(126, 68, 126, 79, color="fg", sw=1.2)
    s.text(120, 77, "cobra al final", size=9, anchor="end")
    s.text(150, 22, "el riesgo baja", size=9, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ figura de la ficha resumen
def fig_fixed_shares():
    s = Svg(640, 244, "Costes fijos en porcentaje de la base de costes, punto medio de los rangos del autor: farmacéutico 75, aerolíneas 70, logística "
                      "intensiva en activos 70, gastos de gestión de las aseguradoras 62,5, automoción 55, banca minorista 52,5 y banca universal 45%.")
    s.text(20, 18, "Costes fijos en % de la base de costes (punto medio de los rangos del autor)", size=11.5, bold=True, anchor="start")
    data = [("Farmacéutico (70–80%)", 75, "red"), ("Aerolíneas (70%)", 70, "red"), ("Logística con activos (70%)", 70, "red"),
            ("Seguros, gastos de gestión (55–70%)", 62.5, "orange"), ("Automoción (50–60%)", 55, "orange"),
            ("Banca minorista (45–60%)", 52.5, "orange"), ("Banca universal (40–50%)", 45, "blue")]
    s.hbars(20, 32, 600, data, bar_h=18, gap=8, label_w=210, vmax=100, fmt=_es_p1_fmt, unit="%", size=10.5)
    s.text(20, 232, "Más peso fijo → más apalancamiento operativo (5.3.1): volumen, ocupación y utilización deciden el beneficio.",
           size=10.5, color="muted", anchor="start")
    return s.render()


SM_BIG = dict(
    title="El repaso del sector en 60 segundos, antes de las preguntas del caso",
    fig=fig_fixed_shares(),
    cap="Cuanto mayor es el peso de los costes fijos, más depende el caso del volumen y la utilización.",
    sm=[
        "<b>¿Cómo gana dinero?</b> Escribe la fórmula de ingresos: pasajeros × yield, préstamos × diferencial, primas − siniestros, pedidos × comisión, afluencia × conversión × ticket.",
        "<b>¿Fijo o variable?</b> Un 70% de costes fijos (aerolíneas, logística, farmacéutico) supone un apalancamiento operativo alto: la utilización decide el año.",
        "<b>El KPI clave</b>: factor de ocupación, utilización, NIM y ratio de eficiencia, ratio combinado, margen de refino, utilización de planta, cartera de desarrollo (pipeline), ventas por m², tasa de abandono (churn), comisión (take rate).",
        "<b>La fuerza dominante</b>: quién se lleva el margen (los proveedores en aerolíneas, el Estado como comprador en farmacia, los clientes en distribución, los instaladores en B2B).",
        "<b>La tendencia que cambia las reglas del juego</b>: descarbonización, plataformas, competencia asiática, tipos de interés, regulación.",
    ],
    rule="Fórmula de ingresos → estructura de costes → un KPI → fuerza dominante → tendencia.",
)


# ------------------------------------------------------------------ backup slides, chapters 1-5
# Each entry: step id -> ft (title of the main figure), side (notes beside it), figs (extra slides). Applied after CHAPTERS.
# @@BACKUP-A-START
from svg import wrap as _bka_wrap
import re


def _es_u11p2_n(v, d=0):
    """Número con formato español: coma decimal, punto de miles y signo menos tipográfico."""
    s = "%.*f" % (d, v)
    neg = s.startswith("-") and float(s) != 0
    ent, _, dec = s.lstrip("-").partition(".")
    ent = "{:,}".format(int(ent)).replace(",", ".")
    return ("−" if neg else "") + ent + ("," + dec if dec else "")


def _es_u11p2_g(v):
    """Como '{:g}', con coma decimal y punto de miles: 43,2; 1.500; 0,135."""
    r = round(float(v), 6)
    if r == int(r):
        return _es_u11p2_n(r, 0)
    return _es_u11p2_n(r, len(("%.6f" % abs(r)).rstrip("0").split(".")[1]))


def _es_u11p2_nb(t):
    """Espacio duro entre una cifra y su unidad (M€, €, $, cént.) para que el ajuste de línea no los separe."""
    return re.sub(r"(\d) (M€|M\$|€|\$|cént\.)", "\\1\u00a0\\2", t)


class _Es_u11p2_F:
    """Formato para hbars (llama a fmt.format(v)): número a la española con prefijo y sufijo."""
    def __init__(self, pre="", post=""):
        self.pre, self.post = pre, post

    def format(self, v):
        return self.pre + _es_u11p2_g(v) + self.post


def bka_stack(s, x, y, w, items, size=10, gap=7, pad=9):
    """Vertical stack of boxes [(title, text, tone)] as tall as their text: inputs, formula, result, meaning. Returns the bottom y."""
    for t, b, tone in items:
        b = _es_u11p2_nb(b)
        nt = len(_bka_wrap(t, w - 2 * pad, size + 0.5, True)) if t else 0
        lines = _bka_wrap(b, w - 2 * pad - 14, size)   # narrower than the box: bold runs and the real font are wider than the estimate
        h = nt * (size + 0.5) * 1.25 + len(lines) * size * 1.25 + (3 if t else 0) + 2 * pad
        s.box(x, y, w, h, "\n".join(lines), title=t, tone=tone, size=size, title_size=size + 0.5, align="start", pad=pad)
        y += h + gap
    if y - gap + 8 > s.h:          # grow the figure so the last box is never clipped
        s.h = y - gap + 8
    return y - gap


def bka_swatch(s, x, y, c, text, size=10, bold=False, color="fg"):
    """Small colour square and a label after it (y = text baseline)."""
    s.rect(x, y - 9, 10, 10, fill=c, stroke=c, rx=2)
    s.text(x + 15, y, text, size=size, anchor="start", bold=bold, color=color)


# ---------------- 1 airlines
def bka_air_rev():
    s = Svg(640, 262, "Un pasajero que vuela 1.000 km paga 80 euros con un yield de 8,0 céntimos: billete 66, ingresos complementarios 10, carga y "
                      "fidelización 4 (reparto ilustrativo). 200 asientos por un factor de ocupación del 86% son 172 pasajeros; por 80 euros, "
                      "13.760 euros por vuelo, un RASK de 6,88 céntimos.")
    s.text(20, 16, "Un pasajero que vuela 1.000 km paga 80 € (yield 8,0 cént. × 1.000 km); reparto ilustrativo", size=10.5, bold=True,
           anchor="start", color="muted")
    hseg(s, 20, 24, 600, 30, [("Billete 66 € (82,5%)", 66, BLUE, "white"), ("10 €", 10, PURPLE, "white"), ("4 €", 4, GREEN, "white")],
         size=11, total=80)
    bka_swatch(s, 20, 76, BLUE, "**Billete 66 €**: básico, prémium, business; la gestión de ingresos vende barato pronto y caro al final")
    bka_swatch(s, 20, 93, PURPLE, "**Complementarios 10 € (12,5%)**: maletas, asiento, comida, wifi; las low cost bajan la tarifa y ganan aquí")
    bka_swatch(s, 20, 110, GREEN, "**Carga, fidelización, comisiones 4 € (5%)**: carga en bodega, millas vendidas a emisores de tarjetas")

    items = [("**200** asientos", "grey"), ("**86%** de ocupación", "grey"), ("**172** pasajeros", "blue"), ("**80 €** cada uno", "blue"),
             ("**13.760 €**\npor vuelo", "solid_blue")]
    ops = ["×", "=", "×", "="]
    for i, (t, tone) in enumerate(items):
        x = 20 + i * 125
        s.box(x, 132, 100, 40, t, tone=tone, size=11)
        if i < 4:
            s.text(x + 112.5, 152, ops[i], size=15, bold=True, color="blue", valign="middle")
    s.box(20, 188, 600, 40, "RASK = ingresos / asiento-km = 13.760 / (200 × 1.000) = **6,88 cént.**:\n"
                            "la misma cifra que yield × factor de ocupación (8,0 × 0,86) de la figura principal", tone="white", size=10.5)
    s.text(20, 250, "El yield ya incluye los extras: vender más complementarios por pasajero sube el yield sin tocar la tarifa.",
           size=10, color="muted", anchor="start")
    return s.render()


def bka_air_cost():
    s = Svg(640, 318, "Coste de un vuelo de 1.000 km con 200 asientos: 13.200 euros, 9.240 fijos (70%) y 3.960 variables (30%), de ellos 3.300 de "
                      "combustible. Una vez programado el vuelo todo está comprometido, así que el beneficio por vuelo es 80 euros por pasajero menos "
                      "13.200: −1.200 con 150 pasajeros, cero con 165, +560 con 172 y +1.200 con 180.")
    s.text(20, 16, "Un vuelo de 1.000 km, 200 asientos: CASK 6,6 cént. × 200.000 asientos-km = 13.200 € (ilustrativo)", size=10.5, bold=True,
           anchor="start", color="muted")
    hseg(s, 20, 24, 600, 30, [("Fijos 9.240 € (70%)", 70, BLUE, "white"), ("combustible 3.300 €", 25, ORANGE, "white"),
                              ("", 5, "#c06a2b", "white")], size=11)
    for k, t in enumerate(["flota: arrendamiento o amortización", "pilotos, tripulación de cabina y personal de tierra",
                           "TI, seguros, slots de aeropuerto", "marketing y gastos generales"]):
        s.text(24, 72 + k * 14, t, size=10, anchor="start", color="blue")
    for k, (t, b) in enumerate([("combustible 3.300 € (25%)", True), ("otros 660 €: tasas de aeropuerto,", False),
                                ("mantenimiento, catering, CO₂,", False), ("comisiones", False)]):
        s.text(446, 72 + k * 14, t, size=10, anchor="start", color="orange", bold=b)
    s.text(446, 134, "= variables 3.960 € (30%)", size=10, anchor="start", color="orange", bold=True)
    s.line(20, 144, 620, 144, color="line")
    s.text(20, 160, "Programado el vuelo, los 13.200 € están comprometidos: beneficio = 80 € × pasajeros − 13.200 €", size=10.5, bold=True,
           anchor="start")
    rows = [("150 pasajeros (75%)", -1200), ("164 pasajeros (82%)", -80), ("165 pasajeros (82,5%)", 0),
            ("172 pasajeros (86%)", 560), ("180 pasajeros (90%)", 1200)]
    ax, k = 330, 150 / 1200.0
    for i, (lab, v) in enumerate(rows):
        y = 172 + i * 24
        s.text(20, y + 9, lab, size=10.5, anchor="start", valign="middle")
        if v < 0:
            s.rect(ax + v * k, y, -v * k, 18, fill=RED, stroke=RED, rx=2, opacity=0.85)
            s.text(ax + 6, y + 9, "−%s €" % _es_u11p2_n(-v), size=10.5, bold=True, color="red", anchor="start", valign="middle")
        elif v > 0:
            s.rect(ax, y, v * k, 18, fill=GREEN, stroke=GREEN, rx=2, opacity=0.85)
            s.text(ax + v * k + 6, y + 9, "+%s €" % _es_u11p2_n(v), size=10.5, bold=True, color="green", anchor="start", valign="middle")
        else:
            s.text(ax + 6, y + 9, "0 €: punto muerto", size=10.5, bold=True, anchor="start", valign="middle")
    s.line(ax, 168, ax, 292, color="fg", sw=1.2)
    s.text(20, 310, "Cada pasajero vale 80 € de beneficio: los 7 pasajeros entre 165 y 172 son todos los 560 €.", size=10.5,
           anchor="start", color="muted")
    return s.render()


def bka_air_be():
    s = Svg(640, 318, "Factor de ocupación de equilibrio antes y después de un shock del combustible, en una escala del 78 al 92% con el 86% real "
                      "marcado: 82,5% antes; 86,6% después de que el combustible suba un 20%, así que la aerolínea pierde dinero; de nuevo 82,5% "
                      "si el yield sube un 5% hasta 8,40 céntimos.")
    x0, x1 = 30, 350

    def X(v):
        return x0 + (v - 78) / 14.0 * (x1 - x0)
    rows = [("Hoy: CASK 6,6 cént., yield 8,0 cént.", 82.5, "margen +4,1%", "green"),
            ("Combustible +20%: CASK 6,93 cént., yield 8,0 cént.", 86.625, "margen −0,7%", "red"),
            ("Tarifas +5%: CASK 6,93 cént., yield 8,40 cént.", 82.5, "margen +4,1%", "green")]
    for i, (lab, be, m, mc) in enumerate(rows):
        y = 34 + i * 74
        s.text(x0, y - 8, lab, size=10.5, bold=True, anchor="start")
        s.rect(X(78), y, X(be) - X(78), 26, fill="red_s", stroke="red_s", rx=0)
        s.rect(X(be), y, X(92) - X(be), 26, fill="green_s", stroke="green_s", rx=0)
        s.line(X(be), y - 3, X(be), y + 29, color="fg", sw=1.6)
        s.text(X(78) + 6, y + 13, "pérdida", size=10, color="red", anchor="start", valign="middle")
        s.line(X(86), y - 2, X(86), y + 28, color="blue", sw=1.4, dash="4 3")
        s.text(X(be) + 5, y + 13, "PM %s%%" % _es_u11p2_g(round(be, 1)), size=10, bold=True, anchor="start", valign="middle")
        s.text(x1, y + 44, m + " al 86% de ocupación", size=10.5, bold=True, color=mc, anchor="end")
    s.line(x0, 262, x1, 262, color="muted")
    for v in range(78, 93, 2):
        s.line(X(v), 259, X(v), 265, color="muted")
        s.text(X(v), 277, "%d%%" % v, size=9.5, color="muted")
    s.text(X(86), 296, "factor de ocupación real 86%", size=10, bold=True, color="blue")
    bka_stack(s, 384, 12, 236, [
        ("Datos", "CASK 6,6 cént.; yield 8,0 cént.; factor de ocupación (FO) 86%; combustible = 25% del CASK; precio del combustible "
                  "+20% (ejemplo resuelto 1)", "grey"),
        ("Fórmula", "FO de equilibrio o punto muerto (PM) = CASK / yield; margen = (yield × FO − CASK) / (yield × FO)", "blue"),
        ("Resultado", "combustible 1,65 cént. + 0,33 cént. → CASK **6,93 cént.**; PM 6,93 / 8,0 = **86,6%**, por encima del 86% real: "
                      "margen 4,1% → **−0,7%**", "red"),
        ("Lectura", "una subida del 20% en una sola partida de coste se come el beneficio. Se corrige con tarifas y extras +5% "
                    "(8,40 cént.), cobertura del combustible o un FO del 90%", "orange"),
    ], size=10)
    return s.render()


# ---------------- 2 logistics
def bka_log_rev():
    s = Svg(640, 300, "Cómo ganan dinero los dos modelos logísticos. Izquierda: ingresos por servicio de un operador de paquetería ilustrativo, "
                      "paquetes B2C 45%, B2B 25%, urgente e internacional 15%, devoluciones, fulfilment y aduanas 15%. Derecha: un transitario vende "
                      "un contenedor puerta a puerta por 3.000 euros, compra flete marítimo por 2.200, transporte por carretera por 400 y aduanas "
                      "por 100, y se queda 300 (10%).")
    s.text(20, 16, "Operador con activos: ingresos por servicio", size=11, bold=True, anchor="start", color="blue")
    s.text(20, 31, "(ilustrativo)", size=10, anchor="start", color="muted")
    mids = vseg(s, 24, 42, 52, 200, [(45, BLUE), (25, "#5b7fdc"), (15, PURPLE), (15, MUTED)])
    labs = [("Paquetes B2C de e-commerce 45%", "taquillas, entrega a domicilio"), ("Paquetes B2B 25%", "tiendas, oficinas, palés"),
            ("Urgente, internacional 15%", "24 horas, aéreo"), ("Devoluciones, fulfilment, aduanas 15%", "")]
    for m, (a, b) in zip(mids, labs):
        s.text(86, m - (2 if b else -4), a, size=10.5, bold=True, anchor="start")
        if b:
            s.text(86, m + 11, b, size=10, color="muted", anchor="start")
    s.text(20, 264, "ingresos = paquetes × precio por paquete", size=10.5, bold=True, anchor="start", color="blue")
    s.text(20, 280, "beneficio = ocupación de furgonetas, hubs y aviones", size=10.5, anchor="start", color="blue")

    s.text(350, 16, "Transitario sin activos: un contenedor", size=11, bold=True, anchor="start", color="purple")
    s.text(350, 31, "(puerta a puerta, ilustrativo, €)", size=10, anchor="start", color="muted")
    base, k = 236, 0.058
    steps = [("precio al\ncargador", 0, 3000, BLUE, "3.000 €"), ("flete\nmarítimo", 800, 3000, ORANGE, "−2.200 €"),
             ("transporte\nterrestre", 400, 800, ORANGE, "−400 €"), ("aduanas,\ntrámites", 300, 400, ORANGE, "−100 €"),
             ("margen\nbruto", 0, 300, GREEN, "300 €")]
    for i, (lab, lo, hi, c, v) in enumerate(steps):
        x = 356 + i * 54
        s.rect(x, base - hi * k, 38, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 19, base - hi * k - 5, v, size=10, bold=True, color="green" if i == 4 else "fg")
        s.text(x + 19, base + 14, lab, size=9.5, color="muted")
        if i < 4:
            lvl = [3000, 800, 400, 300][i]
            s.line(x + 38, base - lvl * k, x + 54, base - lvl * k, color="line", dash="2 2")
    s.line(350, base, 620, base, color="muted")
    s.text(350, 280, "margen = precio − capacidad comprada: 10%", size=10.5, bold=True, anchor="start", color="purple")
    return s.render()


def bka_log_cost():
    s = Svg(640, 300, "Una ruta de furgoneta de reparto, ilustrativa: 300 euros al día a plena carga, 210 fijos (70%) y 60 céntimos variables por "
                      "paquete. Coste por paquete: 3,40 euros a media carga, 2,16 al 90% y 2,00 llena: la parte fija por paquete baja de 2,80 a 1,40.")
    s.text(20, 16, "Una furgoneta de última milla, 150 paquetes al día a plena carga: 300 € al día (ilustrativo)", size=10.5, bold=True,
           anchor="start", color="muted")
    hseg(s, 20, 24, 600, 28, [("Fijos 210 € al día (70%)", 70, BLUE, "white"), ("Variables 90 € (30%)", 30, ORANGE, "white")], size=11)
    for k, t in enumerate(["arrendamiento o amortización de la furgoneta, sueldo del conductor,",
                           "parte del almacén y de la clasificación, TI de seguimiento"]):
        s.text(24, 70 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["0,60 € por paquete: combustible o", "electricidad por parada, peajes,", "etiquetas y embalaje"]):
        s.text(446, 70 + k * 14, t, size=10, anchor="start", color="orange")
    s.text(20, 116, "Coste por paquete = 210 € / paquetes + 0,60 €", size=10.5, bold=True, anchor="start")
    base, k = 276, 36.0
    cols = [("media carga, 75", 2.80, "3,40 €", "1,70 × llena"), ("90% llena, 135", 1.556, "2,16 €", "1,08 × llena"),
            ("llena, 150", 1.40, "2,00 €", "1,00")]
    for i, (lab, fx, tot, idx) in enumerate(cols):
        x = 44 + i * 100
        s.rect(x, base - (fx + 0.6) * k, 50, 0.6 * k, fill=ORANGE, stroke="white", rx=0, sw=1, opacity=0.9)
        s.rect(x, base - fx * k, 50, fx * k, fill=BLUE, stroke="white", rx=0, sw=1, opacity=0.9)
        s.text(x + 25, base - (fx + 0.6) * k - 6, tot, size=11, bold=True)
        s.text(x + 25, base - fx * k / 2, "%s €" % _es_u11p2_n(fx, 2), size=10, color="white", bold=True, valign="middle")
        s.text(x + 25, base + 14, lab, size=9.5, color="muted")
        s.text(x + 25, base - (fx + 0.6) * k - 20, idx, size=9.5, color="orange" if i == 0 else "muted", bold=i == 0)
    s.line(30, base, 330, base, color="muted")
    bka_swatch(s, 360, 140, BLUE, "fijo por paquete: baja al llenar la furgoneta", size=10)
    bka_swatch(s, 360, 158, ORANGE, "variable 0,60 €: igual para cada paquete", size=10)
    s.box(360, 176, 260, 92, "A media carga cada paquete cuesta **1,6 veces** lo que cuesta al 90% (3,40 / 2,16). Con un 70% de costes "
                             "fijos, el sector vive de la densidad de rutas, la planificación de cargas y la entrega al primer intento.",
          tone="orange", size=10.5, align="start")
    return s.render()


def bka_log_be():
    s = Svg(640, 300, "Punto muerto de la ruta a 2,50 euros por paquete: 111 paquetes (74% de carga). Hoy 135 paquetes ganan 46,50 euros al día. "
                      "Tras una bajada de precio del 10%, el mismo beneficio exige 156 paquetes, más de los que caben en la furgoneta; con una "
                      "segunda furgoneta, 283 paquetes, 2,1 veces los de hoy.")
    s.text(20, 16, "Paquetes al día para ganar los 46,50 € de hoy", size=10.5, bold=True, anchor="start")
    x0, k = 150, 0.6
    rows = [("Hoy, a 2,50 €", "90% de una furgoneta", 135, BLUE), ("A 2,25 €: 1 furgoneta", "más de lo que cabe", 156, RED),
            ("A 2,25 €: 2 furgonetas", "94% de las dos", 283, ORANGE)]
    for i, (lab, sub, q, c) in enumerate(rows):
        y = 34 + i * 40
        s.text(x0 - 8, y + 7, lab, size=10.5, anchor="end", valign="middle", bold=True)
        s.text(x0 - 8, y + 20, sub, size=9.5, anchor="end", valign="middle", color="muted")
        s.rect(x0, y, q * k, 24, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x0 + 6, y + 12, "%d paquetes" % q, size=10.5, color="white", bold=True, anchor="start", valign="middle")
    for q, lab in [(150, "1 furgoneta"), (300, "2 furgonetas")]:
        s.line(x0 + q * k, 26, x0 + q * k, 150, color="fg", dash="4 3")
        s.text(x0 + q * k, 164, lab, size=9.5, color="muted", anchor="middle")
    s.line(x0, 176, x0 + 300 * k, 176, color="muted", sw=1)
    s.line(x0 + 111 * k, 172, x0 + 111 * k, 180, color="green", sw=1.6)
    s.text(x0 + 111 * k, 194, "punto muerto hoy: 111 paquetes", size=10, color="green", bold=True, anchor="middle")
    s.box(20, 210, 330, 78, "La trampa: los costes fijos suben a saltos. Una bajada\n"
                            "que exige más volumen del que cabe en la furgoneta obliga\n"
                            "a comprar otra y duplica el coste fijo antes del primer\npaquete extra.", tone="red", size=10.5,
          align="start", pad=10)
    bka_stack(s, 372, 12, 248, [
        ("Datos", "precio 2,50 € por paquete; variable 0,60 €; fijos 210 € al día; capacidad 150; hoy 135 paquetes", "grey"),
        ("Fórmula", "punto muerto = fijos / (precio − variable) = 210 / 1,90 = **111 paquetes** (74% de carga)", "blue"),
        ("Resultado", "hoy 135 × 1,90 − 210 = **46,50 € al día**. A 2,25 € el margen es 1,65: 256,50 / 1,65 = **156 paquetes** > 150",
         "red"),
        ("Lectura", "con dos furgonetas, (420 + 46,50) / 1,65 = 283 paquetes: el volumen debe más que duplicarse. Bajar el precio solo "
                    "con más entregas por hora de ruta", "orange"),
    ], size=10)
    return s.render()


# ---------------- 3 banking
def bka_bank_rev():
    s = Svg(640, 290, "Cómo ganan dinero los bancos. Margen de intereses del ejemplo resuelto 3: 40.000 millones de préstamos al 4,5% menos "
                      "36.000 millones de depósitos al 1% son 1.440 millones. Ingresos del banco minorista, 2.000 millones: margen de intereses "
                      "72%, comisiones 20%, seguros 4%, trading 4%. Banco universal (notas del autor): margen de intereses 30%, gestión de "
                      "patrimonios 40%, trading 25%, comisiones de banca de inversión 5%. Los neobancos y las redes de tarjetas viven de comisiones.")
    s.box(20, 8, 600, 44, "Margen de intereses (NII) = préstamos × tipo activo − depósitos × tipo pasivo\n"
                          "= 40.000 × 4,5% − 36.000 × 1,0% = 1.800 − 360 = **1.440 M€**", tone="white", size=10.5)
    s.text(20, 74, "Banco minorista (ejemplo resuelto 3): ingresos de 2.000 M€", size=10.5, bold=True, anchor="start", color="blue")
    hseg(s, 20, 82, 600, 28, [("margen de intereses 1.440 M€ (72%)", 1440, BLUE, "white"), ("comisiones 400 M€", 400, "#5b7fdc", "white"),
                              ("4%", 80, PURPLE, "white"), ("4%", 80, MUTED, "white")], size=10.5, total=2000)
    s.text(20, 126, "negocio de diferencial: crece con el crédito y con la brecha de tipos", size=10, color="muted", anchor="start")
    s.text(620, 126, "seguros 80 M€, trading 80 M€", size=10, color="muted", anchor="end")
    s.text(20, 152, "Banco universal (notas del autor): % de los ingresos", size=10.5, bold=True, anchor="start", color="purple")
    hseg(s, 20, 160, 600, 28, [("margen de intereses 30%", 30, BLUE, "white"), ("gestión de patrimonios 40%", 40, PURPLE, "white"),
                               ("trading 25%", 25, MUTED, "white"), ("5%", 5, ORANGE, "white")], size=10.5)
    s.text(20, 204, "negocio de comisiones y mercados: menos expuesto a los tipos, más a los mercados", size=10, color="muted",
           anchor="start")
    s.text(620, 204, "banca de inversión 5%", size=10, color="muted", anchor="end")
    s.box(20, 220, 290, 58, "sin oficinas; gana comisiones de intercambio, de divisas y de suscripción", title="Neobanco", tone="grey",
          size=10.5, title_size=10.5)
    s.box(330, 220, 290, 58, "no presta: gana el volumen de pagos\n× comisión (take rate)", title="Red de tarjetas", tone="orange",
          size=10.5, title_size=10.5)
    return s.render()


def bka_bank_cost():
    s = Svg(640, 296, "El ejemplo resuelto 3 como base de costes de 1.660 millones de euros: fijos 880 millones (personal 450, oficinas 180, TI 170, "
                      "cumplimiento normativo 80), variables 780 millones (intereses de los depósitos 360, pérdidas crediticias 300, procesamiento "
                      "y captación 120). Ratio de eficiencia 50%, coste del riesgo 0,75%.")
    s.text(20, 14, "Ejemplo resuelto 3 como base de costes: 1.660 M€ al año (reparto ilustrativo de los 1.000 M€ operativos)", size=10.5,
           bold=True, anchor="start", color="muted")
    k = 600 / 1660.0
    xf = 20 + 880 * k
    s.text((20 + xf) / 2, 34, "Fijos 880 M€ (53%)", size=10.5, bold=True, color="blue")
    s.text((xf + 620) / 2, 34, "Variables 780 M€ (47%)", size=10.5, bold=True, color="orange")
    for a, b, c in [(20, xf, BLUE), (xf, 620, ORANGE)]:
        s.line(a + 2, 40, b - 2, 40, color=c, sw=1)
        s.line(a + 2, 40, a + 2, 44, color=c, sw=1)
        s.line(b - 2, 40, b - 2, 44, color=c, sw=1)
    hseg(s, 20, 46, 600, 30, [("personal 450 M€", 450, BLUE, "white"), ("180 M€", 180, "#4f74d9", "white"), ("170 M€", 170, "#7593e3", "white"),
                              ("", 80, "#9ab0ec", "white"), ("depósitos 360 M€", 360, ORANGE, "white"), ("pérdidas 300 M€", 300, RED, "white"),
                              ("120", 120, "#c06a2b", "white")], size=10.5, total=1660)
    for j, t in enumerate(["personal 450 M€", "oficinas e inmuebles 180 M€", "TI 170 M€", "cumplimiento, seguridad 80 M€"]):
        s.text(24, 96 + j * 14, t, size=10, anchor="start", color="blue")
    for j, t in enumerate(["intereses de los depósitos 360 M€", "pérdidas crediticias 300 M€ (0,75% de los préstamos)",
                           "procesamiento, captación, ventajas de tarjetas 120 M€"]):
        s.text(344, 96 + j * 14, t, size=10, anchor="start", color="orange")
    s.box(20, 160, 290, 64, "ratio de eficiencia = costes operativos / ingresos = 1.000 / 2.000 = **50%** (cuanto más bajo, mejor)",
          title="Eficiencia", tone="blue", size=10.5, title_size=10.5)
    s.box(330, 160, 290, 64, "coste del riesgo = pérdidas crediticias / préstamos = 300 / 40.000 = **0,75%** al año", title="Riesgo",
          tone="red", size=10.5, title_size=10.5)
    s.box(20, 234, 600, 48, "Los 880 M€ de costes fijos se quedan aunque caigan los ingresos:\n"
                            "con los mismos costes, un 10% menos de ingresos (−200 M€) recorta un **29%** el beneficio de 700 M€.", tone="orange", size=10.5)
    return s.render()


def bka_bank_rate():
    s = Svg(640, 304, "Puente del beneficio tras una bajada de tipos, ejemplo resuelto 3: beneficio de 700 millones; tipos de los préstamos 0,7 puntos "
                      "más bajos sobre 40.000 millones, −280; tipos de los depósitos 0,3 puntos más bajos sobre 36.000 millones, +108; beneficio "
                      "final de 528 millones, un 25% menos.")
    base, k = 236, 0.25
    bars = [("beneficio\nhoy", 0, 700, GREEN, "700 M€"), ("préstamos\n−0,7 p.p.", 420, 700, RED, "−280 M€"),
            ("depósitos\n−0,3 p.p.", 420, 528, BLUE, "+108 M€"), ("beneficio\nfinal", 0, 528, GREEN, "528 M€")]
    for i, (lab, lo, hi, c, v) in enumerate(bars):
        x = 44 + i * 80
        s.rect(x, base - hi * k, 48, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 24, base - hi * k - 6, v, size=10.5, bold=True, color="red" if i == 1 else "fg")
        s.text(x + 24, base + 14, lab, size=9.5, color="muted")
        if i < 3:
            lvl = [700, 420, 528][i]
            s.line(x + 48, base - lvl * k, x + 80, base - lvl * k, color="line", dash="2 2")
    s.line(30, base, 350, base, color="muted")
    s.text(30, 16, "Beneficio antes de impuestos, M€", size=10.5, bold=True, anchor="start")
    s.text(30, 284, "NII 1.440 M€ → 1.268 M€; NIM (NII / préstamos) 3,6% → 3,17%", size=10, color="muted", anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Datos", "préstamos 40.000 M€ al 4,5%, depósitos 36.000 M€ al 1,0%; tras las bajadas, 3,8% y 0,7%; costes 1.000 M€, "
                  "pérdidas crediticias 300 M€", "grey"),
        ("Fórmula", "variación del margen de intereses = préstamos × variación del tipo activo − depósitos × variación del tipo pasivo",
         "blue"),
        ("Resultado", "−280 + 108 = **−172 M€** de margen de intereses: beneficio 700 M€ → **528 M€ (−25%)**; ratio de eficiencia "
                      "50% → 54,7%", "red"),
        ("Lectura", "el rendimiento de los préstamos cae más deprisa que el coste de los depósitos, que apenas puede bajar de cero: "
                    "crecer en comisiones, recortar costes o fusionarse (7.5.1)", "orange"),
    ], size=10)
    return s.render()


# ---------------- 4 insurance
def bka_ins_rev():
    s = Svg(640, 286, "Cómo gana dinero una aseguradora, ejemplo resuelto 2: ingresos de 836 millones, primas 800 (96%) e ingresos financieros 36 (4%); "
                      "beneficio de 76 millones, técnico 40 (53%) y financiero 36 (47%). El float de 1.200 millones equivale a 1,5 años de primas.")
    s.text(20, 14, "Ingresos: 836 M€", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 22, 600, 28, [("primas 800 M€ (96%)", 800, BLUE, "white"), ("", 36, GREEN, "white")], size=10.5, total=836)
    s.text(620, 66, "ingresos financieros 36 M€ (4%)", size=10, color="green", bold=True, anchor="end")
    s.text(20, 90, "Beneficio antes de impuestos: 76 M€", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 98, 600, 28, [("resultado técnico 40 M€ (53%)", 40, "#5b7fdc", "white"), ("financiero 36 M€ (47%)", 36, GREEN, "white")],
         size=10.5, total=76)
    s.text(20, 146, "Las inversiones son el 4% de los ingresos y el 47% del beneficio: la aseguradora gana dos veces.", size=10.5, bold=True,
           anchor="start", color="green")
    s.box(20, 160, 290, 74, "primas 800 M€ − siniestros 536 M€\n− gastos 224 M€ = **40 M€**,\nun ratio combinado del 95%",
          title="Resultado técnico", tone="blue", size=10.5, title_size=10.5)
    s.box(330, 160, 290, 74, "float 1.200 M€ × 3% = **36 M€**; el float son 1,5 años de primas retenidas hasta pagar los siniestros",
          title="Inversiones", tone="green", size=10.5, title_size=10.5)
    s.text(20, 254, "Float = primas cobradas y aún no pagadas como siniestros. Los ramos de cola corta (autos, hogar) dejan un float pequeño;",
           size=10, color="muted", anchor="start")
    s.text(20, 268, "los de cola larga (responsabilidad civil, vida), uno grande, y pueden vivir con un margen técnico más estrecho.", size=10,
           color="muted", anchor="start")
    return s.render()


def bka_ins_cost():
    s = Svg(640, 300, "Adónde van 800 millones de primas, ejemplo resuelto 2: siniestros 536 (67%), comisiones y reaseguro 80 (10%), gastos de "
                      "funcionamiento fijos 144 (18%), margen técnico 40 (5%). Los gastos de funcionamiento son fijos en un 64%; con los siniestros "
                      "incluidos, los costes son fijos en un 19% y variables en un 81%.")
    s.text(20, 14, "Adónde van 800 M€ de primas (ejemplo resuelto 2)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 22, 600, 30, [("siniestros 536 M€ (67%)", 536, RED, "white"), ("80 M€", 80, ORANGE, "white"),
                              ("fijos 144 M€ (18%)", 144, BLUE, "white"), ("", 40, GREEN, "white")], size=10.5, total=800)
    bka_swatch(s, 20, 72, RED, "**siniestros**: variables, se mueven con los riesgos suscritos")
    bka_swatch(s, 20, 88, ORANGE, "**comisiones, reaseguro 80 M€ (10%)**: variables, se mueven con las primas")
    bka_swatch(s, 20, 104, BLUE, "**personal, TI, peritos, centros de llamadas 144 M€ (18%)**: fijos")
    bka_swatch(s, 20, 120, GREEN, "**margen técnico 40 M€ (5%)**")
    rows = [("Gastos de funcionamiento 224 M€", [("fijos 144 M€ (64%)", 144, BLUE, "white"), ("variables 80 M€ (36%)", 80, ORANGE, "white")], 224),
            ("Todos los costes, con los siniestros, 760 M€", [("fijos 19%", 144, BLUE, "white"), ("variables 616 M€ (81%)", 616, ORANGE, "white")],
             760)]
    for j, (lab, parts, tot) in enumerate(rows):
        y = 144 + j * 44
        s.text(20, y + 8, lab, size=10.5, bold=True, anchor="start")
        hseg(s, 20, y + 14, 600, 22, parts, size=10.5, total=tot)
    s.box(20, 236, 600, 50, "La escala baja el ratio de gastos: con un 10% más de primas (880 M€) y los mismos 144 M€ fijos,\n"
                            "los gastos pasan del 28% al **26,4%** de las primas y el ratio combinado del 95% al **93,4%**.", tone="green", size=10.5)
    return s.render()


def bka_ins_cr():
    s = Svg(640, 320, "Una guerra de precios del 5%, ejemplo resuelto 2: las primas bajan de 800 a 760 millones con los mismos siniestros de 536 y "
                      "gastos de 224. El ratio combinado sube del 95% al 100%, el resultado técnico de 40 a cero y el beneficio antes de impuestos "
                      "de 76 a 36 millones.")
    base, k = 246, 0.25
    cols = [("Hoy", 800, 40, "95%", "beneficio 76 M€"), ("Primas −5%", 760, 0, "100%", "beneficio 36 M€ (−53%)")]
    for i, (lab, prem, mg, cr, pf) in enumerate(cols):
        x = 70 + i * 150
        y = base
        for v, c, t in [(536, RED, "siniestros\n536 M€"), (224, ORANGE, "gastos\n224 M€"), (mg, GREEN, "")]:
            if not v:
                continue
            s.rect(x, y - v * k, 80, v * k, fill=c, stroke="white", rx=0, sw=1, opacity=0.9)
            if t:
                s.text(x + 40, y - v * k / 2, t, size=10, color="white", bold=True, valign="middle")
            y -= v * k
        s.text(x + 40, base - prem * k - 22, "primas %d M€" % prem, size=10.5, bold=True)
        s.text(x + 40, base - prem * k - 8, "ratio combinado " + cr, size=10, bold=True, color="red" if i else "fg")
        s.text(x + 40, base + 16, lab, size=10.5, bold=True)
        s.text(x + 40, base + 32, pf, size=10.5, bold=True, color="red" if i else "green")
    s.line(50, base, 350, base, color="muted")
    s.text(158, base - 800 * k + 6, "40 M€", size=10, bold=True, color="green", anchor="start", valign="middle")
    s.text(30, 296, "Los ingresos financieros siguen en 36 M€ en ambos:", size=10, color="muted", anchor="start")
    s.text(30, 310, "solo se mueve el resultado técnico.", size=10, color="muted", anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Datos", "primas 800 M€; siniestros 536 M€; gastos 224 M€; float 1.200 M€ al 3%; un rival obliga a bajar las primas un 5%", "grey"),
        ("Fórmula", "ratio combinado = (siniestros + gastos) / primas; beneficio = resultado técnico + float × 3%", "blue"),
        ("Resultado", "(536 + 224) / 760 = **100%**: resultado técnico 40 M€ → 0 €, beneficio 76 M€ → **36 M€ (−53%)**", "red"),
        ("Lectura", "no seguir la guerra de precios en toda la cartera: tarificar por segmento de riesgo, recortar el ratio de gastos y "
                    "llevar el ratio combinado al cuadro de mando (10.7.1)", "orange"),
    ], size=10)
    return s.render()


# ---------------- 5 energy
def bka_en_rev():
    s = Svg(640, 330, "Un barril a lo largo de la cadena del petróleo con el crudo a 80 dólares, ilustrativo. El upstream vende a 80: extracción 25, "
                      "inversión recuperada 25, beneficio 30. El midstream cobra una tarifa de 5 dólares. El downstream vende productos por 105: "
                      "crudo entregado 85, otros costes 15, margen 5. De los 105 que paga el cliente, el upstream se queda 30 de beneficio y el "
                      "refinador 5.")
    heads = [("Upstream: crudo a 80 $", ORANGE), ("Midstream: tarifa de 5 $", BLUE), ("Downstream: productos 105 $", GREEN)]
    xs, k, base = [20, 225, 430], 1.35, 196
    bars = [[(25, "#c06a2b", "extracción 25 $"), (25, PURPLE, "inversión recuperada 25 $"), (30, GREEN, "beneficio 30 $")],
            [(5, BLUE, "tarifa de 5 $ por barril movido")],
            [(85, ORANGE, "crudo entregado 85 $"), (15, MUTED, "energía, opex, venta 15 $"), (5, GREEN, "margen 5 $")]]
    forms = ["80 $ − 50 $ de coste de ciclo completo = **30 $** por barril", "**5 $** × barriles transportados, a cualquier precio",
             "105 $ − 85 $ − 15 $ = **5 $** por barril"]
    for i, x in enumerate(xs):
        t, c = heads[i]
        s.rect(x, 8, 190, 24, fill=c, stroke=c, rx=5)
        s.text(x + 95, 20, t, size=10.5, color="white", bold=True, valign="middle")
        y = base
        for v, cc, lab in bars[i]:
            h = v * k
            s.rect(x + 6, y - h, 40, h, fill=cc, stroke="white", rx=0, sw=1, opacity=0.9)
            ly = y - h / 2 if h >= 12 else y - h - 9    # a thin bar gets its label just above it
            s.text(x + 52 if h >= 12 else x + 6, ly, lab, size=10, anchor="start", valign="middle", bold=cc == GREEN)
            y -= h
        s.line(x, base, x + 190, base, color="muted")
        s.box(x, 206, 190, 40, forms[i], tone="white", size=10.5)
    s.text(20, 272, "Quién se queda cada dólar de los 105 $ que paga el cliente por los productos de un barril", size=10.5, bold=True,
           anchor="start")
    hseg(s, 20, 280, 600, 26, [("costes upstream 50 $", 50, "#c06a2b", "white"), ("beneficio upstream 30 $", 30, GREEN, "white"),
                               ("5 $", 5, BLUE, "white"), ("refino 15 $", 15, MUTED, "white"), ("5 $", 5, "#5fa77f", "white")],
         size=10.5, total=105)
    s.text(20, 322, "Tarifa del midstream 5 $; margen del refino 5 $. A 80 $, el upstream gana por barril seis veces lo que el refino.",
           size=10, color="muted", anchor="start")
    return s.render()


def bka_en_cost():
    s = Svg(640, 262, "Estructura de costes por barril en cada segmento, ilustrativa. Upstream a 80 dólares: inversión recuperada 25 (hundida), "
                      "extracción 25, beneficio 30. Midstream, tarifa de 5: fijo 3, variable 0,5, margen 1,5. Downstream a 105: variable 91 "
                      "(crudo y energía), fijo 9, margen 5.")
    s.legend(20, 16, [("purple", "inversión (hundida)"), ("blue", "coste fijo"), ("orange", "coste variable o de caja"), ("green", "beneficio")])
    rows = [("Upstream, 80 $", [("inversión 25 $", 25, PURPLE, "white"), ("extracción 25 $", 25, ORANGE, "white"),
                                ("beneficio 30 $", 30, GREEN, "white")], 80, "fijo una vez construido el yacimiento: el beneficio oscila con el precio"),
            ("Midstream, 5 $", [("fijo 3 $", 3, BLUE, "white"), ("", 0.5, ORANGE, "white"), ("1,5 $", 1.5, GREEN, "white")], 5,
             "costes fijos y tarifa fija: estable, como un servicio regulado"),
            ("Downstream, 105 $", [("crudo, energía 91 $", 91, ORANGE, "white"), ("9 $", 9, BLUE, "white"), ("5 $", 5, GREEN, "white")], 105,
             "los costes siguen al crudo: beneficio = diferencial × volumen refinado")]
    for j, (lab, parts, tot, note) in enumerate(rows):
        y = 40 + j * 52
        s.text(20, y + 13, lab, size=10.5, bold=True, anchor="start", valign="middle")
        hseg(s, 130, y, 300, 26, parts, size=10.5, total=tot)
        s.text(130, y + 40, note, size=10, color="muted", anchor="start")
    s.text(440, 53, "31% hundido, 31% caja, 38% margen", size=10, anchor="start")
    s.text(440, 105, "60% fijo, 10% variable, 30% margen", size=10, anchor="start")
    s.text(440, 157, "87% variable, 9% fijo, 5% margen", size=10, anchor="start")
    s.box(20, 200, 600, 50, "Sensibilidad: 10 $ de cambio en el crudo mueven un tercio el beneficio upstream (30 $ → 40 $ o 20 $);\n"
                            "1 $ de cambio en el diferencial de refino mueve un **20%** el margen de 5 $ del refinador.", tone="orange", size=10.5)
    return s.render()


def bka_en_be():
    s = Svg(640, 306, "Beneficio por barril de un yacimiento ilustrativo frente al precio del crudo: el margen de caja es el precio menos un coste de "
                      "extracción de 25 dólares; el beneficio de ciclo completo, el precio menos 50. Puntos muertos en 25 y 50 dólares; a 80 dólares "
                      "gana 55 de caja y 30 de ciclo completo.")
    x0, x1, y0, y1 = 54, 350, 30, 236

    def X(p):
        return x0 + (p - 20) / 80.0 * (x1 - x0)

    def Y(v):
        return y1 - (v + 30) / 110.0 * (y1 - y0)
    s.rect(X(20), y0, X(25) - X(20), y1 - y0, fill="red_s", stroke="red_s", rx=0)
    s.rect(X(25), y0, X(50) - X(25), y1 - y0, fill="orange_s", stroke="orange_s", rx=0)
    s.rect(X(50), y0, X(100) - X(50), y1 - y0, fill="green_s", stroke="green_s", rx=0)
    s.line(x0, Y(0), x1, Y(0), color="fg", sw=1.2)
    s.line(x0, y0, x0, y1, color="muted")
    for v in (-25, 0, 25, 50, 75):
        s.line(x0 - 4, Y(v), x0, Y(v), color="muted")
        s.text(x0 - 6, Y(v) + 3.5, "%s $" % _es_u11p2_n(v), size=9.5, color="muted", anchor="end")
    for p in (20, 40, 60, 80, 100):
        s.text(X(p), y1 + 14, "%d $" % p, size=9.5, color="muted")
    s.text((x0 + x1) / 2, y1 + 30, "precio del crudo, $ por barril", size=10.5, bold=True)
    s.text(x0 + 4, y0 - 8, "beneficio por barril", size=10, color="muted", anchor="start")
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-5), X(100), Y(75)), color=GREEN, sw=2.2)
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-30), X(100), Y(50)), color=BLUE, sw=2.2)
    s.text(X(51) + 2, Y(70), "margen de caja = precio − 25 $", size=10, bold=True, color="green", anchor="start")
    s.text(X(99), Y(6), "ciclo completo = precio − 50 $", size=10, bold=True, color="blue", anchor="end")
    s.circle(X(25), Y(0), 4, tone="solid_dark")
    s.circle(X(50), Y(0), 4, tone="solid_dark")
    s.circle(X(80), Y(55), 4, tone="solid_green")
    s.circle(X(80), Y(30), 4, tone="solid_blue")
    s.text(X(80) + 7, Y(55) + 4, "+55 $", size=10, bold=True, color="green", anchor="start")
    s.text(X(80) + 7, Y(30) + 4, "+30 $", size=10, bold=True, color="blue", anchor="start")
    s.text(X(50) + 6, Y(0) + 14, "PM 50 $", size=10, bold=True, anchor="start")
    s.text(X(25) + 6, Y(0) + 14, "PM 25 $", size=10, bold=True, anchor="start")
    s.text((X(25) + X(50)) / 2, y1 - 22, "producir, pero\nsin invertir", size=9.5, color="orange", bold=True)
    s.text((X(50) + X(100)) / 2, y1 - 10, "invertir en nuevos yacimientos", size=9.5, color="green", bold=True)
    s.text(X(20) + 2, y1 + 44, "por debajo de 25 $: cerrar", size=9.5, color="red", bold=True, anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Datos", "coste de extracción 25 $ por barril; coste de ciclo completo 50 $ (extracción + inversión recuperada); "
                  "50.000 barriles al día (ilustrativo)", "grey"),
        ("Fórmula", "punto muerto de caja = coste de extracción; punto muerto de ciclo completo = extracción + inversión por barril", "blue"),
        ("Resultado", "a 80 $: 30 $ × 18,25 millones de barriles = **548 M$ al año**; a 40 $: +15 $ de caja pero **−10 $** por barril en "
                      "ciclo completo", "green"),
        ("Lectura", "entre 25 $ y 50 $, seguir bombeando pero no aprobar ningún yacimiento nuevo; juzgar los nuevos con el VAN a varios "
                    "precios (5.4.1)", "orange"),
    ], size=10)
    return s.render()


BACKUP_A = {
    "u11-airlines": dict(
        ft="Aerolínea: yield, CASK y factor de ocupación de equilibrio",
        side=["Se lee como un cociente: el ingreso por pasajero-km (yield) entre el coste por asiento-km (CASK) da la proporción de asientos "
              "que hay que vender.",
              "Es la misma lógica que el punto muerto (5.2.1): costes fijos entre margen unitario, contados aquí en asientos y no en unidades.",
              "Un 70% de costes fijos supone un apalancamiento operativo muy alto (5.3.1): 4 puntos de factor de ocupación separan el beneficio "
              "de la pérdida."],
        figs=[
            dict(t="Cómo gana dinero un vuelo: 80 € por pasajero, 13.760 € por vuelo", fig=bka_air_rev(),
                 cap="Ingresos de un vuelo ilustrativo de 1.000 km: los 80 € que paga cada pasajero, repartidos entre tarifa, extras y carga, "
                     "por 172 pasajeros. El RASK lo enlaza con la figura principal.",
                 side=["La fórmula de ingresos del árbol de rentabilidad (5.1.1): asientos × factor de ocupación × yield × distancia.",
                       "Los ingresos complementarios suben el yield sin tocar la tarifa que el cliente compara: los líderes en costes (6.1.1) "
                       "viven de ellos.",
                       "El reparto es ilustrativo; el yield de 8,0 céntimos y el factor de ocupación del 86% son los del capítulo."]),
            dict(t="Estructura de costes: los 13.200 € del vuelo, un 70% fijos", fig=bka_air_cost(),
                 cap="El coste del mismo vuelo repartido en fijo y variable, y su beneficio con cinco cifras de pasajeros: una vez programado "
                     "el vuelo, cada pasajero suma 80 € de beneficio.",
                 side=["Las barras se leen desde la línea de cero: el rojo es pérdida y el verde beneficio; 165 pasajeros (82,5%) es el punto "
                       "muerto.",
                       "Apalancamiento operativo (5.3.1): el beneficio se mueve 80 € por pasajero, así que un 1% menos de pasajeros recorta el "
                       "beneficio en torno a un 25%.",
                       "El combustible es la mayor partida variable: el 25% del CASK, el dato de partida del shock de la diapositiva siguiente."]),
            dict(t="El cálculo: factor de ocupación de equilibrio tras un shock del combustible", fig=bka_air_be(),
                 cap="El ejemplo resuelto 1 paso a paso: el factor de ocupación de equilibrio supera el 86% real cuando el combustible sube un "
                     "20%, y una subida del 5% del yield lo devuelve a su sitio.",
                 side=["Cada barra es la escala del factor de ocupación: rojo a la izquierda de la línea de equilibrio y verde a la derecha; la "
                       "línea discontinua es el 86% real.",
                       "Un shock PESTEL (3.2.1) leído a través de la estructura de costes: una sola partida de coste, +5% de CASK, y todo el "
                       "margen desaparece.",
                       "En la respuesta, dar la cifra y la palanca: tarifas, cobertura del combustible o factor de ocupación."]),
        ],
    ),
    "u11-logistics": dict(
        ft="El viaje de un paquete: dónde está el coste de la entrega",
        side=["La altura de cada barra es la parte de cada etapa en el coste de un paquete entregado; suman el 100%. La última milla (45%) es el "
              "tramo que hay que atacar.",
              "Un corte de la cadena de valor (4.2.1): encontrar la actividad con más coste y luego el factor que la mueve (paradas por hora de "
              "ruta).",
              "Los operadores con activos poseen las etapas y los transitarios las compran: una decisión de fabricar o comprar (7.2.1)."],
        figs=[
            dict(t="Cómo ganan dinero los dos modelos: precio por paquete o un diferencial", fig=bka_log_rev(),
                 cap="Izquierda: ingresos por servicio de un operador ilustrativo; gana precio × volumen y necesita los activos llenos. "
                     "Derecha: el contenedor de un transitario, cuyo margen es la diferencia entre el precio y la capacidad que compra.",
                 side=["La cascada se lee de izquierda a derecha: el precio al cargador, menos cada tramo de capacidad comprada, deja los 300 € "
                       "del transitario.",
                       "Dos posiciones en el sistema de valor: poseer la capacidad (escala, utilización) u organizarla (saber hacer, aduanas, "
                       "red).",
                       "Que los grandes cargadores lo hagan por sí mismos es la amenaza de sustitutivos del transitario (cinco fuerzas, 3.3.1)."]),
            dict(t="Estructura de costes: una furgoneta de reparto al 50%, 90% y 100% de carga", fig=bka_log_cost(),
                 cap="Una ruta de furgoneta ilustrativa con un 70% de costes fijos: los 0,60 € variables son iguales para cada paquete y la "
                     "parte fija por paquete se reduce a medida que se llena la furgoneta.",
                 side=["El azul es el coste fijo repartido entre los paquetes y el naranja el variable; la cifra de arriba es el total por "
                       "paquete.",
                       "Es el índice 1,70 frente a 1,08 del capítulo, en euros: 0,7 / utilización + 0,3.",
                       "El mismo mecanismo que las economías de escala del liderazgo en costes (6.2.1): llenar el activo, no solo comprarlo más "
                       "barato."]),
            dict(t="El cálculo: punto muerto de la furgoneta y una bajada de precio del 10%", fig=bka_log_be(),
                 cap="Paquetes de punto muerto de la ruta, y el volumen que exige una bajada de precio del 10% para mantener el beneficio "
                     "actual: más de lo que cabe en una furgoneta.",
                 side=["Las líneas discontinuas son la capacidad: la segunda barra supera el límite de la primera furgoneta, así que la tercera "
                       "necesita dos.",
                       "Punto muerto (5.2.1) con un escalón en los costes fijos: comprobar siempre la capacidad antes de cambiar precio por "
                       "volumen.",
                       "La misma prueba aparece en la plantilla de rentabilidad (12.3.1): el volumen necesario para quedarse igual tras una "
                       "bajada de precio."]),
        ],
    ),
    "u11-banking": dict(
        ft="Banca: el diferencial, 100 € de ingresos y las comisiones de tarjetas",
        side=["La cascada se lee de izquierda a derecha: los ingresos suman 100; después los costes (ratio de eficiencia del 50%) y las "
              "pérdidas crediticias (15) dejan 35.",
              "Los pagos son un negocio de comisiones, no de diferencial: volumen × comisión (take rate), la misma fórmula que las plataformas "
              "(8.2.1).",
              "Las fusiones bancarias son sobre todo sinergias de costes: cerrar oficinas que se solapan y unificar la TI (7.5.1, plantilla "
              "12.2.1)."],
        figs=[
            dict(t="Cómo gana dinero un banco: margen de intereses y mezcla de ingresos", fig=bka_bank_rev(),
                 cap="El margen de intereses del ejemplo resuelto 3, la mezcla de ingresos del banco minorista que resulta y la del banco "
                     "universal según las notas del autor. Neobancos y redes de tarjetas ganan comisiones, no diferencial.",
                 side=["Cada barra es el 100% de los ingresos de un banco: cuanto mayor es el bloque azul del margen de intereses, más depende "
                       "el beneficio de los tipos de interés.",
                       "El curso sitúa a BBVA como omnicanal y a PayPal como productor modular (modelos de negocio digitales, 8.1.1).",
                       "Las fintech separan una pieza rentable (pagos, divisas): la fuerza de los nuevos entrantes en la banca (3.3.1)."]),
            dict(t="Estructura de costes: 1.660 M€, un 53% fijos", fig=bka_bank_cost(),
                 cap="El ejemplo resuelto 3 visto como la base de costes del autor: los intereses de los depósitos y las pérdidas crediticias "
                     "cuentan como costes variables; oficinas, personal y TI, como fijos. El reparto ilustrativo mantiene los 1.000 M€ de costes "
                     "operativos.",
                 side=["Los segmentos azules son fijos y los naranjas y rojos variables; las llaves dan cada total, dentro del 45–60% de costes "
                       "fijos del autor.",
                       "Ratio de eficiencia y coste del riesgo son las dos cifras que hay que citar; el ROE (5.6.1) pone el resultado frente al "
                       "capital.",
                       "Los altos costes fijos explican los cierres de oficinas y las fusiones: la palanca de costes cuando el diferencial se "
                       "estrecha."]),
            dict(t="El cálculo: una bajada de tipos, el margen de intereses y el beneficio", fig=bka_bank_rate(),
                 cap="El ejemplo resuelto 3 (b) como puente: los préstamos más baratos cuestan 280 M€, los depósitos más baratos ahorran "
                     "108 M€ y el beneficio cae una cuarta parte.",
                 side=["El puente se lee de izquierda a derecha: el rojo baja el beneficio y el azul devuelve una parte; la última barra es el "
                       "nuevo beneficio.",
                       "El ciclo de los tipos de interés es la E de PESTEL (3.2.1): cuantificarlo con este puente, no con palabras.",
                       "Las respuestas encajan en las plantillas: comisiones (crecimiento, 12.4.1), costes (rentabilidad, 12.3.1), una fusión "
                       "(12.2.1)."]),
        ],
    ),
    "u11-insurance": dict(
        ft="Economía del seguro: el float y el ratio combinado",
        side=["Izquierda: las primas llegan primero y los siniestros salen después (cola corta o larga); entretanto, el float se invierte. "
              "Derecha: adónde van 100 €.",
              "Ratio combinado = siniestralidad + ratio de gastos = 67% + 28% = 95%: por debajo del 100%, la aseguradora también gana con el "
              "negocio técnico.",
              "El seguro es multidoméstico (9.2.1): normas y distribución locales, como muestra el caso de Mapfre en Latinoamérica."],
        figs=[
            dict(t="Cómo gana dinero una aseguradora: resultado técnico más el float", fig=bka_ins_rev(),
                 cap="El ejemplo resuelto 2 repartido de dos formas: casi todos los ingresos son primas, pero casi la mitad del beneficio "
                     "procede de invertir el float.",
                 side=["Comparar las dos barras: la porción verde de las inversiones es fina en los ingresos y ancha en el beneficio.",
                       "Dos motores de beneficio, como la posventa y la financiación en automoción (11.6.1): la línea de ingresos pequeña puede "
                       "sostener el beneficio.",
                       "Separarlos en la respuesta: el resultado técnico se juzga solo con el ratio combinado."]),
            dict(t="Estructura de costes: siniestros y gastos de funcionamiento fijos y variables", fig=bka_ins_cost(),
                 cap="Adónde van 800 M€ de primas, y la parte fija a dos niveles: el 64% de los gastos de funcionamiento, pero solo el 19% de "
                     "todos los costes una vez contados los siniestros.",
                 side=["La barra de arriba es la prima; las dos de abajo reagrupan los mismos costes en fijos y variables.",
                       "Poca parte fija con los siniestros incluidos: el apalancamiento operativo (5.3.1) está en los gastos de funcionamiento "
                       "y en el precio fijado por adelantado.",
                       "Economías de escala (6.2.1): crecer reparte los 144 M€ fijos y baja el ratio de gastos."]),
            dict(t="El cálculo: una guerra de precios del 5% y el ratio combinado", fig=bka_ins_cr(),
                 cap="Ejemplo resuelto 2 (c): los mismos siniestros y costes sobre un 5% menos de primas llevan el ratio combinado al 100% y "
                     "dejan el beneficio en menos de la mitad.",
                 side=["Cada columna es la prima; cuando encoge con los mismos siniestros y costes, el margen verde desaparece.",
                       "La rivalidad de las cinco fuerzas (3.3.1), cuantificada: autos y hogar se renuevan cada año y se comparan por precio.",
                       "Llevar el ratio combinado al cuadro de mando integral (10.7.1) como KPI financiero de cada país."]),
        ],
    ),
    "u11-energy": dict(
        ft="Petróleo y gas: tres segmentos, tres fórmulas de beneficio",
        side=["Cada columna es un negocio: su fórmula, cómo se mueve su beneficio a lo largo del ciclo de precios y sus KPI. Primero, nombrar "
              "el segmento.",
              "El refino es un negocio de margen: el crudo es el 85% de los costes, así que la diferencia entre el precio de los productos y "
              "el del crudo decide el beneficio.",
              "Visión de cartera (BCG, 4.5.1): el refino como vaca lechera que financia los dilemas renovables."],
        figs=[
            dict(t="Cómo gana dinero cada segmento: un barril a 80 $", fig=bka_en_rev(),
                 cap="Un barril ilustrativo a lo largo de la cadena: a qué precio lo vende cada segmento, sus costes y su beneficio, y quién "
                     "se queda cada dólar que paga el cliente final.",
                 side=["Las barras comparten escala: la franja del midstream es pequeña por barril, pero se gana en cada barril y a cualquier "
                       "precio.",
                       "Un reparto del beneficio (profit pool) a lo largo del sistema de valor (4.2.1): a 80 $, el upstream se queda la mayor "
                       "parte.",
                       "Las cifras son ilustrativas; los costes de extracción de 25 $ y de ciclo completo de 50 $ son los del ejemplo rápido "
                       "del capítulo."]),
            dict(t="Estructura de costes: fija en el upstream, variable en el downstream", fig=bka_en_cost(),
                 cap="Los costes del mismo barril reagrupados por segmento: inversión hundida en el upstream, oleoductos y tarifas fijas en el "
                     "midstream y costes variables ligados al crudo en el downstream.",
                 side=["Cada barra es el 100% de los ingresos por barril del segmento; el texto de la derecha da los porcentajes.",
                       "Unos costes fijos o hundidos altos suponen un apalancamiento operativo alto (5.3.1) sobre el precio, no sobre el "
                       "volumen, para quien acepta el precio del mercado.",
                       "Diversificar hacia renovables (7.3.1) añade flujos regulados, parecidos a una tarifa, que se asemejan al midstream."]),
            dict(t="El cálculo: precio del crudo de equilibrio de un yacimiento", fig=bka_en_be(),
                 cap="Beneficio por barril de un yacimiento ilustrativo frente al precio del crudo: el punto muerto de caja decide si se "
                     "bombea; el de ciclo completo, si se invierte.",
                 side=["Línea verde: margen de caja; línea azul: beneficio de ciclo completo. Donde cada una cruza el cero hay un precio de "
                       "equilibrio.",
                       "Los costes hundidos no deciden si seguir bombeando, solo si volver a invertir: VAN con escenarios de precio (5.4.1).",
                       "Un shock de precios PESTEL (3.2.1) ayuda al upstream, apenas toca al midstream y puede estrechar a los refinadores."]),
        ],
    ),
}
# @@BACKUP-A-END


# ------------------------------------------------------------------ backup slides, chapters 6-11
# @@BACKUP-B-START
from svg import wrap as _bkb_wrap


def bkb_stack(s, x, y, w, items, size=10, gap=7, pad=7):
    """Vertical stack of boxes [(title or None, text, tone)], each as tall as its text. Returns the bottom y."""
    for t, b, tone in items:
        nt = len(_bkb_wrap(t, w - 2 * pad, size + 0.5, True)) if t else 0
        lines = _bkb_wrap(_es_u11p2_nb(b), w - 2 * pad - 10, size)   # narrower than the box: Spanish runs long in the real font
        nb = len(lines)
        h = nt * (size + 0.5) * 1.25 + nb * size * 1.25 + (3 if t else 0) + 2 * pad
        s.box(x, y, w, h, "\n".join(lines), title=t, tone=tone, size=size, title_size=size + 0.5, align="start", pad=pad)
        y += h + gap
    if y - gap + 8 > s.h:          # grow the figure so the last box is never clipped
        s.h = y - gap + 8
    return y - gap


def bkb_bracket(s, x1, x2, y, text, color="fg", size=10.5):
    """Label over a span with a thin bracket under it."""
    s.text((x1 + x2) / 2, y - 6, text, size=size, bold=True, color=color)
    s.line(x1 + 1, y, x2 - 1, y, color=color, sw=1)
    s.line(x1 + 1, y, x1 + 1, y + 4, color=color, sw=1)
    s.line(x2 - 1, y, x2 - 1, y + 4, color=color, sw=1)


# ---------------- 6 automotive
def bkb_auto_life():
    s = Svg(640, 296, "Un coche a lo largo de su vida, ilustrativo: el coche nuevo vendido por 24.000 euros gana 960; la posventa aporta en diez años "
                      "4.800 de ingresos y 720 de beneficio; la financiación, en cuatro años, 3.200 y 480. Los coches nuevos son el 75% de los "
                      "ingresos pero el 44% del beneficio.")

    def X(yr):
        return 160 + yr * 28
    s.text(20, 18, "Fuente de ingresos", size=10.5, bold=True, anchor="start", color="muted")
    s.text(300, 18, "cuándo se gana (años tras la venta)", size=10.5, bold=True, color="muted")
    s.text(505, 18, "ingresos", size=10.5, bold=True, color="muted", anchor="end")
    s.text(620, 18, "beneficio (margen)", size=10.5, bold=True, color="muted", anchor="end")
    s.line(X(0), 42, X(10), 42, color="muted")
    for yr in range(0, 11, 2):
        s.line(X(yr), 39, X(yr), 45, color="muted")
        s.text(X(yr), 35, str(yr), size=9.5, color="muted")
    lanes = [("Coche nuevo", BLUE, 0, 0.6, "", "24.000 €", "960 € (4%)", "blue"),
             ("Posventa", GREEN, 1, 10, "piezas, taller, revisiones: ≈ 480 € al año", "4.800 €", "720 € (15%)", "green"),
             ("Financiera propia", PURPLE, 0, 4, "préstamo o leasing", "3.200 €", "480 € (15%)", "purple")]
    for i, (lab, c, a, b, inside, rv, pf, tc) in enumerate(lanes):
        y = 54 + i * 40
        s.text(20, y + 14, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(X(a), y, X(b) - X(a), 28, fill=c, stroke=c, rx=3, opacity=0.85)
        if inside:
            s.text((X(a) + X(b)) / 2, y + 14, inside, size=10, color="white", bold=True, valign="middle")
        s.text(505, y + 14, rv, size=11, bold=True, anchor="end", valign="middle")
        s.text(620, y + 14, pf, size=11, bold=True, anchor="end", valign="middle", color=tc)
    s.text(X(0.6) + 6, 68, "vendido al concesionario en el año 0", size=10, anchor="start", valign="middle")
    s.line(20, 176, 620, 176, color="line")
    s.text(20, 192, "Total en la vida del coche", size=10.5, bold=True, anchor="start")
    s.text(505, 192, "32.000 €", size=11, bold=True, anchor="end")
    s.text(620, 192, "2.160 € (6,75%)", size=11, bold=True, anchor="end", color="green")
    for j, (lab, parts) in enumerate([("Ingresos", [("coche nuevo 75%", 75, BLUE, "white"), ("15%", 15, GREEN, "white"),
                                                    ("10%", 10, PURPLE, "white")]),
                                      ("Beneficio", [("coche nuevo 44%", 44.4, BLUE, "white"), ("posventa 33%", 33.3, GREEN, "white"),
                                                     ("financiación 22%", 22.2, PURPLE, "white")])]):
        y = 206 + j * 32
        s.text(122, y + 12, lab, size=10.5, bold=True, anchor="end", valign="middle")
        hseg(s, 130, y, 490, 24, parts, size=10, total=99.9 if j else 100.0)
    s.text(20, 288, "Coche nuevo: 75% de los ingresos y solo 44% del beneficio; los coches ya vendidos ganan el resto en diez años.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_auto_costs():
    s = Svg(640, 300, "Costes de una planta de coches ilustrativa con 240.000 coches al año: fijos 3.240 millones de euros (58%) y variables 2.304 "
                      "millones (42%). Beneficio de 216 millones; con un 5% menos de coches cae a 43 millones, un 80% menos.")
    s.text(20, 16, "Costes con 240.000 coches al año (80% de una planta de 300.000), ilustrativo, M€", size=10.5, bold=True, anchor="start")
    fx = 3240 / 5544 * 600
    s.rect(20, 26, fx, 30, fill=BLUE, stroke="white", rx=0, sw=1)
    s.rect(20 + fx, 26, 600 - fx, 30, fill=ORANGE, stroke="white", rx=0, sw=1)
    s.text(20 + fx / 2, 41, "Fijos 3.240 M€ (58%)", size=11, color="white", bold=True, valign="middle")
    s.text(20 + fx + (600 - fx) / 2, 41, "Variables 2.304 M€ (42%)", size=11, color="white", bold=True, valign="middle")
    for k, t in enumerate(["plantas y maquinaria 1.100 M€", "I+D e ingeniería 1.000 M€", "personal y gastos generales 700 M€",
                           "marketing, seguros 440 M€"]):
        s.text(24, 74 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["piezas y materiales 7.400 € por coche", "mano de obra directa 1.400 € por coche",
                           "logística, garantía 800 € por coche", "= 9.600 € por coche × 240.000"]):
        s.text(20 + fx + 6, 74 + k * 14, t, size=10, anchor="start", color="orange", bold=k == 3)
    s.box(20, 132, 600, 44, "Ingresos 240.000 × 24.000 € = 5.760 M€ − variables 2.304 M€ = contribución **3.456 M€**\n"
                            "− fijos 3.240 M€ = beneficio **216 M€ (3,75%)**", tone="white", size=10.5)
    s.text(20, 194, "Apalancamiento operativo: la misma planta con un 5% menos de coches", size=10.5, bold=True, anchor="start")
    s.hbars(20, 204, 330, [("240.000 coches", 216, "green"), ("228.000 coches (−5%)", 43.2, "orange")], bar_h=22, gap=10,
            label_w=130, vmax=216, fmt=_Es_u11p2_F(post=" M€"), size=10.5)
    s.box(372, 198, 248, 76, "GAO = contribución / beneficio =\n3.456 / 216 = **16**: cada 1% de\nvolumen mueve el beneficio un 16%;\n"
                             "con un 5% menos de coches, **−80%**", tone="orange", size=10.5, align="start")
    s.text(20, 290, "Parte fija de los costes = 3.240 / 5.544 = 58%, dentro del rango del 50–60% del autor.", size=10.5, anchor="start",
           color="muted")
    return s.render()


def bkb_auto_be():
    s = Svg(640, 304, "Coste por coche frente a la utilización de una planta ilustrativa de 300.000 coches: precio 24.000 euros, coste variable 9.600, "
                      "costes fijos 3.240 millones. El coste por coche iguala el precio al 75%; al 60% cada coche pierde 3.600 y al 80% gana 900.")

    def X(u):
        return 70 + (u - 0.5) / 0.5 * 280

    def Y(v):
        return 250 - (v - 18000) / 14000 * 200
    s.line(70, 250, 354, 250, color="muted")
    s.line(70, 250, 70, 46, color="muted")
    for v in (20000, 24000, 28000, 32000):
        s.line(66, Y(v), 70, Y(v), color="muted")
        s.text(62, Y(v) + 3.5, "%s €" % _es_u11p2_n(v), size=9.5, color="muted", anchor="end")
    for u in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        s.line(X(u), 250, X(u), 254, color="muted")
        s.text(X(u), 266, "%d%%" % round(u * 100), size=9.5, color="muted")
    s.text(212, 284, "utilización de la planta (300.000 coches = 100%)", size=10.5, bold=True)
    s.text(74, 38, "€ por coche", size=10, color="muted", anchor="start")
    s.line(70, Y(24000), 350, Y(24000), color="fg", dash="5 3")
    s.text(350, Y(24000) - 6, "precio 24.000 €", size=10, bold=True, anchor="end")
    pts = ["%.1f,%.1f" % (X(u), Y(9600 + 3240e6 / (u * 300000))) for u in [0.5 + i * 0.025 for i in range(21)]]
    s.path("M" + " L".join(pts), color="blue", sw=2.2)
    s.text(X(0.56), Y(31500), "coste por coche = 9.600 € + 3.240 M€ / coches", size=10, color="blue", bold=True, anchor="start")
    s.line(X(0.75), Y(24000), X(0.75), 250, color="fg", dash="3 2")
    s.circle(X(0.75), Y(24000), 4, tone="solid_dark")
    s.text(X(0.75) - 4, 242, "punto muerto 75%", size=10, bold=True, anchor="end")
    s.circle(X(0.6), Y(27600), 4, tone="solid_red")
    s.text(X(0.6) + 8, Y(27600) - 6, "60%: −3.600 € por coche", size=10, bold=True, color="red", anchor="start")
    s.circle(X(0.8), Y(23100), 4, tone="solid_green")
    s.line(X(0.8) + 2, Y(23100) + 4, 266, 221, color="green", sw=0.8)
    s.text(262, 232, "80%: +900 € por coche", size=10, bold=True, color="green", anchor="start")
    bkb_stack(s, 384, 14, 236, [
        ("Datos", "capacidad 300.000 coches; precio 24.000 €; variable 9.600 € por coche; fijos 3.240 M€ al año", "grey"),
        ("Fórmula", "coches de punto muerto = fijos / (precio − variable) = 3.240 M€ / 14.400 € = **225.000**", "blue"),
        ("Resultado", "225.000 / 300.000 = **75% de utilización**; al 60% (180.000 coches) faltan 45.000 × 14.400 € = **−648 M€**", "red"),
        ("Lectura", "llenar la planta (un segundo modelo, exportaciones, fabricación para terceros) o quitar un turno; el margen por "
                    "coche sobre el papel lo esconde", "orange"),
    ], size=10)
    return s.render()


# ---------------- 7 pharma
def bkb_pharma_rev():
    s = Svg(640, 304, "Gran grupo farmacéutico ilustrativo con 20.000 millones de euros de ingresos: medicamentos con patente 16.000 millones (5.000 "
                      "con menos de 3 años de patente por delante, 7.000 con 3 a 7 y 4.000 con más), sin patente y sin receta 2.500, licencias "
                      "1.500. Cuando caducan las primeras patentes, los genéricos se llevan 4.000 millones, una quinta parte del grupo. Abajo: "
                      "quién paga cada fuente de ingresos.")
    bkb_bracket(s, 20, 500, 22, "Medicamentos de prescripción con patente: 16 mil M€ (80%)", color="blue")
    k = 30
    parts = [("5 mil M€", 5, RED), ("7 mil M€", 7, ORANGE), ("4 mil M€", 4, GREEN), ("2,5 mil M€", 2.5, MUTED), ("1,5", 1.5, PURPLE)]
    hseg(s, 20, 30, 600, 30, [(a, v, c, "white") for a, v, c in parts], size=10.5, total=20)
    for cx, t in [(95, "quedan < 3 años de patente"), (275, "quedan 3–7 años"), (440, "quedan > 7 años")]:
        s.text(cx, 76, t, size=10, color="muted")
    s.text(537, 76, "sin patente", size=9.5, color="muted")
    s.text(537, 88, "y OTC", size=9.5, color="muted")
    s.text(620, 76, "licencias", size=9.5, color="muted", anchor="end")
    s.text(620, 88, "y regalías", size=9.5, color="muted", anchor="end")
    s.text(20, 114, "Tres años después, si no se lanza nada nuevo: 16 mil M€ (−20%)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 122, 600, 30, [("1", 1, RED, "white"), ("7 mil M€", 7, ORANGE, "white"), ("4 mil M€", 4, GREEN, "white"),
                               ("2,5 mil M€", 2.5, MUTED, "white"), ("1,5", 1.5, PURPLE, "white")], size=10.5, total=20)
    s.rect(500, 122, 120, 30, fill="white", stroke="red", rx=0, dash="4 3")
    s.text(560, 137, "−4 mil M€", size=11, color="red", bold=True, valign="middle")
    s.text(20, 170, "Los genéricos capturan ≈ 80% de las ventas que caducan: 5 × 80% = 4 mil M€, un quinto del grupo en tres años.",
           size=10, color="red", anchor="start")
    s.text(20, 194, "Quién paga", size=10.5, bold=True, anchor="start")
    pay = [("Sistemas de salud", "y aseguradoras: medicamentos con receta, a precio negociado", "blue"),
           ("Pacientes", "copagos y medicamentos sin receta (OTC)", "grey"),
           ("Estados y ONG", "vacunas, compradas en grandes volúmenes", "grey"),
           ("Otras empresas", "licencias, regalías, fabricación por encargo", "purple")]
    for i, (t, b, tone) in enumerate(pay):
        s.box(20 + i * 152, 202, 144, 70, b, title=t, tone=tone, size=10, title_size=10.5)
    s.text(20, 290, "Para cerrar el hueco: lanzar desde la cartera (pipeline), licenciar (7.4.1) o comprar una biotech (7.5.1).",
           size=10.5, bold=True, anchor="start", color="green")
    return s.render()


def bkb_pharma_cost():
    s = Svg(640, 272, "Costes farmacéuticos ilustrativos por cada 100 euros de ventas: fijos 57 (I+D 18, red de ventas 20, plantas 11, administración "
                      "8), variables 19 (principios activos 12, distribución 5, análisis 2), beneficio operativo 24. Margen de contribución del 81%, "
                      "apalancamiento operativo de 3,4: una caída del 20% de las ventas reduce el beneficio a 7,8.")
    bkb_bracket(s, 20, 362, 22, "Fijos 57 (75% de los costes)", color="blue")
    bkb_bracket(s, 362, 476, 22, "Variables 19 (25%)", color="orange")
    bkb_bracket(s, 476, 620, 22, "Beneficio operativo 24", color="green")
    hseg(s, 20, 30, 600, 32, [("I+D 18", 18, BLUE, "white"), ("ventas 20", 20, BLUE, "white"), ("plantas 11", 11, BLUE, "white"),
                              ("admin. 8", 8, BLUE, "white"), ("API 12", 12, ORANGE, "white"), ("5", 5, ORANGE, "white"), ("2", 2, ORANGE, "white"),
                              ("beneficio 24", 24, GREEN, "white")], size=10)
    for k, t in enumerate(["I+D y ensayos clínicos 18 (típico: 15–20% de las ventas)", "red de ventas, acceso al mercado, médico 20",
                           "plantas GMP y control de calidad 11", "administración y asuntos regulatorios 8"]):
        s.text(20, 82 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["principios activos (API), excipientes 12", "distribución y cadena de frío 5", "análisis de lotes 2"]):
        s.text(330, 82 + k * 14, t, size=10, anchor="start", color="orange")
    s.text(20, 154, "Qué significa el reparto (por cada 100 € de ventas)", size=10.5, bold=True, anchor="start")
    for i, (t, b, tone) in enumerate([("Margen de contribución", "100 − 19 variables = **81**:\ncada euro extra de ventas\nes casi todo beneficio", "grey"),
                                      ("Apalancamiento operativo", "GAO = 81 / 24 = **3,4**: el beneficio se mueve 3,4 veces lo que las "
                                                                   "ventas (5.3.1)", "blue"),
                                      ("Ventas −20%", "contribución 81 → 64,8;\nbeneficio 24 → **7,8 (−67,5%)**\ncon los mismos costes fijos",
                                       "red")]):
        s.box(20 + i * 205, 164, 190, 78, b, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 260, "Lanzar es casi todo beneficio y perder la patente, casi todo pérdida: un negocio de escala sobre costes fijos.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_pharma_ev():
    s = Svg(640, 300, "Árbol de decisión de un fármaco en fase II que aún necesita 300 millones de euros: un 15% de probabilidad de aprobación, con un "
                      "valor de 2.500 millones, y un 85% de no obtener nada. Valor esperado +75 millones; probabilidad de equilibrio 12%; con un "
                      "10%, −50 millones.")
    s.box(20, 97, 120, 86, "necesita 300 M€ más (fases II y III)", title="Fármaco en fase II", tone="blue", size=10, title_size=10.5)
    s.arrow(141, 140, 211, 140, color="fg", sw=1.4, label="pagar 300 M€", lsize=10)
    s.circle(230, 140, 18, tone="white", sw=1.4)
    s.text(230, 140, "azar", size=9.5, color="muted", valign="middle")
    s.box(285, 46, 130, 64, "vale 2.500 M€ (VAN de las ventas)", title="Aprobado: 15%", tone="green", size=10, title_size=10.5)
    s.box(285, 170, 130, 64, "vale 0 €", title="Fracasa: 85%", tone="red", size=10, title_size=10.5)
    s.path("M230,122 L230,78 L284,78", color="green", sw=1.4, head="end")
    s.path("M230,158 L230,202 L284,202", color="red", sw=1.4, head="end")
    s.box(20, 246, 400, 46, "VE = 0,15 × 2.500 + 0,85 × 0 − 300 = **+75 M€**: merece la pena seguir", tone="solid_green", size=11)
    bkb_stack(s, 436, 12, 184, [
        ("Probabilidad de equilibrio", "300 / 2.500 = **12%**: por encima, seguir", "blue"),
        ("Con un 10% de probabilidad", "0,10 × 2.500 − 300 = **−50 M€**: parar o licenciarlo", "red"),
        ("Compartirlo con un socio", "mitad del coste, mitad del valor: 0,15 × 1.250 − 150 = **+37,5 M€**; peor caso −150 M€, no −300 M€",
         "orange"),
        ("Lectura", "valorar un fármaco en desarrollo por su probabilidad, nunca como si estuviera aprobado", "grey"),
    ], size=10)
    return s.render()


# ---------------- 8 retail
def bkb_retail_sales():
    s = Svg(640, 284, "Una tienda: 1.000 visitantes al día por un 20% de conversión son 200 compradores; por un ticket de 30 euros, 6.000 euros al día, "
                      "2,19 millones al año. Afluencia +5%, conversión +1 punto o ticket +5% suman cada una 300 euros al día.")
    row = [(20, 112, "Afluencia", "1.000 visitantes\nal día", "blue"), (158, 96, "Conversión", "compra el 20%", "blue"),
           (280, 90, "Clientes", "200 al día", "grey"), (396, 96, "Ticket", "30 € de media", "blue"), (518, 102, "Ventas", "6.000 € al día", "solid_blue")]
    for x, w, t, b, tone in row:
        s.box(x, 26, w, 62, b, title=t, tone=tone, size=10.5, title_size=11)
    for x, op in [(145, "×"), (267, "="), (383, "×"), (505, "=")]:
        s.text(x, 57, op, size=15, bold=True, color="blue", valign="middle")
    s.text(620, 106, "× 365 días = 2,19 M€ al año", size=10.5, anchor="end", color="muted")
    s.text(20, 130, "Tres formas de sumar 300 € al día (+5%)", size=11, bold=True, anchor="start")
    rows = [("Afluencia +5%", "1.050 × 20% × 30 € = **6.300 €**", "ubicación, marca, horario"),
            ("Conversión +1 punto", "1.000 × 21% × 30 € = **6.300 €**", "personal, reposición, colas"),
            ("Ticket +5%", "1.000 × 20% × 31,50 € = **6.300 €**", "venta cruzada, packs, carta")]
    for i, (a, b, c) in enumerate(rows):
        y = 140 + i * 40
        s.box(20, y, 150, 30, a, tone="orange", size=10.5, bold=True)
        s.text(186, y + 15, b, size=10.5, anchor="start", valign="middle")
        s.text(404, y + 15, "palanca: " + c, size=10, anchor="start", valign="middle", color="muted")
    s.text(20, 274, "+300 € al día ≈ 110.000 € al año: un punto de conversión vale como 50 visitantes más y suele costar menos.",
           size=10.5, anchor="start")
    return s.render()


def bkb_retail_cost():
    s = Svg(640, 282, "Adónde van 10 euros de ventas de un restaurante, separados en costes variables de 4,00 (comida 3,00, royalties y apps de "
                      "reparto 0,80, comisiones de tarjeta 0,20) y costes fijos de 5,00 (personal 3,00, alquiler 0,90, energía y marketing 0,80, "
                      "seguros y TI 0,30), margen de 1,00. Para un restaurante de 2 millones de euros el margen es de 200.000 euros; con un 10% "
                      "menos de ventas, de 80.000.")
    bkb_bracket(s, 20, 260, 22, "Variables 4,00 € (40%)", color="orange")
    bkb_bracket(s, 260, 560, 22, "Fijos 5,00 € (50%)", color="blue")
    bkb_bracket(s, 560, 620, 22, "Margen", color="green")
    hseg(s, 20, 30, 600, 30, [("comida 3,00", 30, ORANGE, "white"), ("0,80", 8, ORANGE, "white"), ("", 2, ORANGE, "white"),
                              ("personal 3,00", 30, BLUE, "white"), ("local 0,90", 9, BLUE, "white"), ("0,80", 8, BLUE, "white"),
                              ("", 3, BLUE, "white"), ("1,00", 10, GREEN, "white")], size=10)
    for k, t in enumerate(["comida y envases 3,00 €", "royalties, apps de reparto 0,80 €", "comisiones de tarjeta 0,20 €"]):
        s.text(20, 80 + k * 14, t, size=10, anchor="start", color="orange")
    for k, t in enumerate(["personal 3,00 €", "alquiler del local 0,90 €", "energía, marketing 0,80 €", "seguros, TI, mantenimiento 0,30 €"]):
        s.text(264, 80 + k * 14, t, size=10, anchor="start", color="blue")
    s.text(620, 80, "coste primo = comida 30%", size=10, anchor="end", color="red", bold=True)
    s.text(620, 94, "+ personal 30% = 60% de las ventas:", size=10, anchor="end", color="red", bold=True)
    s.text(620, 108, "mantenerlo por debajo del 60–65%", size=10, anchor="end", color="red", bold=True)
    s.text(20, 150, "Un restaurante que vende 2,0 M€ al año (ilustrativo), en miles de €", size=10.5, bold=True, anchor="start")
    for k, (t, b) in enumerate([("ventas", "2.000"), ("− variables 40%", "800"), ("= contribución 60%", "1.200"), ("− fijos", "1.000"),
                                ("= margen 10%", "200")]):
        y = 168 + k * 16
        s.text(24, y, t, size=10.5, anchor="start", bold=k in (2, 4), color="green" if k == 4 else "fg")
        s.text(220, y, b, size=10.5, anchor="end", bold=k in (2, 4), color="green" if k == 4 else "fg")
    s.hbars(250, 166, 370, [("ventas 2,0 M€", 200, "green"), ("ventas 1,8 M€ (−10%)", 80, "orange")], bar_h=20, gap=10, label_w=130,
            vmax=200, fmt=_Es_u11p2_F(post=".000 €"), size=10.5)
    s.text(250, 238, "GAO = 1.200 / 200 = 6: ventas −10% → margen −60% (5.3.1)", size=10.5, anchor="start", bold=True, color="orange")
    s.text(20, 268, "La mitad de los costes son fijos: un mes flojo golpea el margen seis veces más que las ventas.", size=10.5,
           anchor="start", color="muted")
    return s.render()


def bkb_retail_be():
    s = Svg(640, 300, "Gráfico de punto muerto del restaurante de 2 millones de euros: el coste total es 1,0 millones más el 40% de las ventas y corta "
                      "la línea de ventas en 1,67 millones; con 2,0 millones el margen es de 200.000 euros. Si las apps de reparto se llevan otro 6% "
                      "de las ventas, el punto muerto sube a 1,85 millones.")

    def X(v):
        return 70 + v / 2.4 * 260

    def Y(v):
        return 250 - v / 2.4 * 210
    s.line(70, 250, 336, 250, color="muted")
    s.line(70, 250, 70, 34, color="muted")
    for v in (0.6, 1.2, 1.8, 2.4):
        s.line(66, Y(v), 70, Y(v), color="muted")
        s.text(62, Y(v) + 3.5, _es_u11p2_n(v, 1), size=9.5, color="muted", anchor="end")
        s.line(X(v), 250, X(v), 254, color="muted")
        s.text(X(v), 266, _es_u11p2_n(v, 1), size=9.5, color="muted")
    s.text(200, 284, "ventas al año (M€)", size=10.5, bold=True)
    s.text(74, 28, "M€", size=10, color="muted", anchor="start")
    s.line(70, Y(1.0), 330, Y(1.0), color="blue", dash="4 3")
    s.text(76, Y(1.0) + 16, "fijos 1,0 M€", size=10, color="blue", anchor="start")
    s.line(70, Y(0), 330, Y(2.4), color="green", sw=2)
    s.line(70, Y(1.0), 330, Y(1.96), color="orange", sw=2)
    s.text(334, Y(2.4) + 4, "ventas", size=10, color="green", bold=True, anchor="start")
    s.text(334, Y(1.96) + 4, "coste total", size=10, color="orange", bold=True, anchor="start")
    be = 1.0 / 0.6
    s.line(X(be), Y(be), X(be), 250, color="fg", dash="3 2")
    s.circle(X(be), Y(be), 4, tone="solid_dark")
    s.text(X(be) + 8, Y(be) + 30, "punto muerto 1,67 M€", size=10, bold=True, anchor="start")
    s.line(X(2.0), Y(2.0) + 1, X(2.0), Y(1.8) - 1, color="green", sw=3)
    s.text(X(2.0) + 6, Y(1.8) + 16, "2,0 M€: +200.000 €", size=10, bold=True, color="green", anchor="start")
    bkb_stack(s, 400, 12, 220, [
        ("Margen de contribución", "1 − 40% variable = **60%** de cada euro de ventas", "grey"),
        ("Ventas de punto muerto", "fijos 1,0 M€ / 0,60 = **1,67 M€** al año, unos 460 tickets al día a 10 €", "blue"),
        ("Margen de seguridad", "(2,0 − 1,67) / 2,0 = **17%**: las ventas pueden caer un 17% antes de perder dinero", "green"),
        ("Si el 20% de las ventas pasa a apps al 30%", "variable 46%: punto muerto 1,0 / 0,54 = **1,85 M€**; margen de seguridad de solo "
                                                       "el 7%", "red"),
    ], size=10)
    return s.render()


# ---------------- 9 media
def bkb_media_rev():
    s = Svg(640, 282, "De dónde vienen los ingresos en cada modelo. Prensa, ilustrativo: publicidad 60%, ejemplares y suscripciones 35%, otros 5%. "
                      "Streaming, ilustrativo: suscripciones 90%, modalidad con anuncios 7%, licencias 3%. Plataforma de reparto, por pedido: "
                      "comisión de 7,50 euros (75%) y gastos de envío de 2,50 (25%).")
    rows = [("Prensa: los anunciantes pagan la mayor parte (mezcla ilustrativa)", "otros 5%",
             [("publicidad 60%", 60, BLUE), ("ejemplares y suscripciones 35%", 35, PURPLE), ("", 5, MUTED)],
             "El lector paga menos de lo que cuesta imprimir y repartir el ejemplar; el anunciante paga la audiencia."),
            ("Streaming: pagan los suscriptores (mezcla ilustrativa)", "anuncios 7%, licencias 3%",
             [("suscripciones 90%", 90, BLUE), ("7%", 7, ORANGE), ("", 3, MUTED)],
             "Suscriptores × ARPU: 20 millones × 10 € al mes × 12 = 2.400 M€ al año; el churn es la fuga (5.5.1)."),
            ("Plataforma de reparto: pagan los dos lados (por pedido, como en la figura principal)", "",
             [("comisión del restaurante 7,50 € (75%)", 75, ORANGE), ("cliente 2,50 € (25%)", 25, GREEN)],
             "30% de la cesta de 25 € más 2,50 € de envío: los 10 € que se queda la plataforma en cada pedido.")]
    for i, (t, extra, parts, note) in enumerate(rows):
        y = 8 + i * 92
        s.text(20, y + 12, t, size=11, bold=True, anchor="start")
        if extra:
            s.text(620, y + 12, extra, size=10, color="muted", anchor="end")
        hseg(s, 20, y + 20, 600, 28, [(a, v, c, "white") for a, v, c in parts], size=10.5)
        s.text(20, y + 66, note, size=10.5, anchor="start")
    return s.render()


def bkb_media_cost():
    s = Svg(640, 270, "Costes fijos frente a variables en los tres modelos. Prensa: mitad fijos, mitad variables. Streaming con 20 millones de "
                      "suscriptores: 87,5% fijos, punto muerto en 15,6 millones de suscriptores. Plataforma de reparto con 30 millones de pedidos: "
                      "10% fijos, 90% variables.")
    rows = [("Prensa, % de la base de costes", [("fijos 50%", 50, BLUE), ("variables 50%", 50, ORANGE)],
             ["fijos: redacción 35, gastos generales 15", "variables: papel e impresión 30, distribución 20"],
             "Cada ejemplar impreso de más pierde dinero: su precio de portada no cubre su coste variable, así que la publicidad debe pagar.",
             "red"),
            ("Streaming, 20 millones de suscriptores (ilustrativo)", [("fijos 87,5%", 87.5, BLUE), ("12,5%", 12.5, ORANGE)],
             ["fijos: contenidos 1.320, marketing 240, administración 120 (M€)", "variables: tecnología y pagos, 1 € por suscriptor al mes"],
             "Punto muerto = 1.680 M€ / (9 € × 12) = **15,6 millones de suscriptores**; a partir de ahí, la escala hace el beneficio.", "blue"),
            ("Plataforma de reparto, 30 millones de pedidos al año", [("10%", 10, BLUE), ("variables 90%", 90, ORANGE)],
             ["fijos: tecnología y sede central 30 M€", "variables: 9 € por pedido × 30 millones = 270 M€"],
             "Beneficio = pedidos × 1,00 € − 30 M€: punto muerto en 30 millones de pedidos; decide el margen por pedido.", "orange")]
    for i, (t, parts, det, imp, tone) in enumerate(rows):
        y = 8 + i * 88
        s.text(20, y + 12, t, size=10.5, bold=True, anchor="start")
        hseg(s, 20, y + 20, 340, 26, [(a, v, c, "white") for a, v, c in parts], size=10.5)
        for k, d in enumerate(det):
            s.text(20, y + 62 + k * 13, d, size=9.5, color="muted", anchor="start")
        s.box(384, y + 6, 236, 70, imp, tone=tone, size=10, align="start")
    return s.render()


def bkb_media_unit():
    s = Svg(640, 290, "Cascada de un pedido de reparto: la plataforma se queda 10 euros, paga 5,50 al repartidor, 1,50 en pagos y atención al cliente "
                      "y 2,00 en promociones, y le queda 1 euro de contribución. Punto muerto en 30 millones de pedidos; una subida del 20% del "
                      "coste del repartidor la deja en −0,10; agrupar 1,25 pedidos por viaje la lleva a 1,22.")
    s.text(20, 18, "Por pedido: 30% × cesta de 25 € + 2,50 € de envío = 10,00 €", size=10.5, bold=True, anchor="start")
    base, k = 236, 16
    bars = [("ingreso", 0, 10, BLUE, "10,00 €"), ("repartidor", 4.5, 10, RED, "−5,50"), ("pagos,\natención", 3.0, 4.5, RED, "−1,50"),
            ("promociones", 1.0, 3.0, RED, "−2,00"), ("contribución", 0, 1.0, GREEN, "1,00 €")]
    lv = [10, 4.5, 3.0, 1.0]
    for i, (lab, lo, hi, c, v) in enumerate(bars):
        x = 34 + i * 68
        s.rect(x, base - hi * k, 46, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 23, base - hi * k - 5, v, size=10.5, bold=True, color="green" if i == 4 else "fg")
        s.text(x + 23, base + 14, lab, size=10, color="muted")
        if i < 4:
            s.line(x + 46, base - lv[i] * k, x + 68, base - lv[i] * k, color="line", dash="2 2")
    s.line(24, base, 360, base, color="muted")
    bkb_stack(s, 390, 14, 230, [
        ("Volumen de punto muerto", "fijos 30 M€ / 1,00 € = **30 millones de pedidos al año**, unos 82.000 al día", "blue"),
        ("Ley Rider: repartidor +20%", "5,50 € × 1,2 = 6,60 €: contribución **−0,10 €**; ningún volumen llega al punto muerto", "red"),
        ("Agrupar 1,25 pedidos por viaje", "6,60 € / 1,25 = 5,28 €: contribución **+1,22 €**", "green"),
        ("Lectura", "comparar los costes con los 10 € que se queda la plataforma, nunca con los 27,50 € que paga el cliente", "grey"),
    ], size=10)
    return s.render()


# ---------------- 10 industrial
def bkb_ind_rev():
    s = Svg(640, 280, "Ventas y beneficio operativo de Termoibérica por país en 2026: España y Portugal 192,0 millones de euros con un margen del 10,1%, "
                      "México 12,4 con −8,5%, Chile 6,1 con −3,2%, Marruecos 2,5 con −21%. Total 213,0, de los que 21,0 en el exterior; beneficio "
                      "17,6, el 110% de él procedente de Iberia. El 92% de las ventas pasa por instaladores y distribuidores.")
    s.text(140, 16, "Ventas 2026 (M€)", size=10.5, bold=True, anchor="start", color="muted")
    s.text(400, 16, "Beneficio operativo 2026, M€ (margen)", size=10.5, bold=True, anchor="start", color="muted")
    rows = [("España y Portugal", 192.0, 19.39, "+19,4 (10,1%)"), ("México", 12.4, -1.054, "−1,05 (−8,5%)"),
            ("Chile", 6.1, -0.195, "−0,20 (−3,2%)"), ("Marruecos (JV, 50%)", 2.5, -0.525, "−0,53 (−21%)")]
    z = 480
    s.line(z, 24, z, 146, color="fg", sw=1)
    for i, (lab, sv, pv, pl) in enumerate(rows):
        y = 28 + i * 30
        s.text(130, y + 10, lab, size=10.5, anchor="end", valign="middle", bold=i == 0)
        s.rect(140, y, sv * 1.1, 20, fill=BLUE if i == 0 else ORANGE, stroke="none", rx=2, opacity=0.85)
        s.text(140 + sv * 1.1 + 5, y + 10, _es_u11p2_n(sv, 1), size=10.5, anchor="start", valign="middle", bold=True)
        if pv > 0:
            s.rect(z, y, pv * 6, 20, fill=GREEN, stroke="none", rx=2, opacity=0.85)
            s.text(z + pv * 3, y + 10, pl, size=10, color="white", bold=True, valign="middle")
        else:
            s.rect(z + pv * 6, y, -pv * 6, 20, fill=RED, stroke="none", rx=1, opacity=0.85)
            s.text(z + pv * 6 - 5, y + 10, pl, size=10, color="red", bold=True, valign="middle", anchor="end")
    s.line(20, 152, 620, 152, color="line")
    s.text(20, 170, "Total 213,0: exterior 21,0 = 9,9% (objetivo: 30% en 2027)", size=10.5, bold=True, anchor="start")
    s.text(400, 170, "17,6 (8,3%): Iberia gana el 110%", size=10.5, bold=True, anchor="start", color="orange")
    s.text(20, 198, "Ventas por canal", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 206, 600, 26, [("instaladores y distribuidores profesionales 92%", 92, ORANGE, "white"), ("8%", 8, MUTED, "white")], size=10.5)
    s.text(20, 252, "Los instaladores eligen la marca (B2B2C): son el cliente que hay que analizar en las cinco fuerzas y en el CMI.",
           size=10, anchor="start")
    s.text(20, 270, "La posventa (recambios, servicio en garantía, formación de instaladores) añade ingresos y fideliza al canal.",
           size=10, anchor="start", color="muted")
    return s.render()


def bkb_ind_cost():
    s = Svg(640, 296, "Fabricante de bombas de calor por cada 100 euros de ventas: variables 70 (componentes 55, mano de obra 10, logística y garantía "
                      "5), fijos 20 (planta 8, I+D 4, ventas 8), margen 10. Con 160 millones de euros de ventas: contribución 48 millones, fijos 32, "
                      "beneficio 16; punto muerto 26.667 unidades, margen de seguridad 33%, apalancamiento operativo 3.")
    bkb_bracket(s, 20, 440, 22, "Variables 70", color="orange")
    bkb_bracket(s, 440, 560, 22, "Fijos 20", color="blue")
    bkb_bracket(s, 560, 620, 22, "Margen 10", color="green")
    hseg(s, 20, 30, 600, 30, [("componentes y materiales 55", 55, ORANGE, "white"), ("MOD 10", 10, ORANGE, "white"), ("5", 5, ORANGE, "white"),
                              ("planta 8", 8, BLUE, "white"), ("4", 4, BLUE, "white"), ("ventas 8", 8, BLUE, "white"), ("10", 10, GREEN, "white")],
         size=10)
    s.text(20, 76, "MOD = mano de obra directa; 5 = logística y garantía; planta = gastos generales, amortización; 4 = I+D;",
           size=9.5, color="muted", anchor="start")
    s.text(20, 89, "ventas = ventas, marketing, programa de instaladores", size=9.5, color="muted", anchor="start")
    s.text(20, 106, "Con 160 M€ de ventas: 40.000 unidades × 4.000 € (el supuesto del ejemplo resuelto 5)", size=10.5, bold=True,
           anchor="start")
    s.flow([("Ventas", "160 M€"), ("− variables 70%", "112 M€ (2.800 € por unidad)"), ("= contribución", "48 M€ (1.200 € por unidad)"),
            ("− fijos", "32 M€: beneficio 16 M€ (10%)")], 20, 114, 600, 58, gap=22, tones=["grey", "orange", "blue", "green"], size=10)
    for i, (t, b, tone) in enumerate([("Punto muerto", "32 M€ / 1.200 € = **26.667 unidades**, dos tercios del volumen actual", "blue"),
                                      ("Margen de seguridad", "(40.000 − 26.667) / 40.000 = **33%**", "green"),
                                      ("Apalancamiento operativo", "GAO = 48 / 16 = **3**: volumen −10% → beneficio −30% (5.3.1)", "orange")]):
        s.box(20 + i * 205, 184, 190, 72, b, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 280, "Solo el 22% de los costes es fijo (aerolínea: 70%, 11.1.1): deciden el precio y las compras, no el volumen.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_ind_price():
    s = Svg(640, 300, "Igualar una bajada de precio del 20%: el precio baja de 4.000 a 3.200 euros con el mismo coste variable de 2.800, así que la "
                      "contribución por unidad baja de 1.200 a 400. Unidades necesarias: 40.000 hoy, 80.000 para llegar al punto muerto con el nuevo "
                      "precio y 120.000 para mantener los 48 millones de contribución.")
    base, k = 236, 0.048
    for i, (x, price, lab) in enumerate([(50, 4000, "hoy, 4.000 €"), (160, 3200, "precio −20%")]):
        cm = price - 2800
        s.rect(x, base - 2800 * k, 64, 2800 * k, fill=ORANGE, stroke="white", rx=0, sw=1)
        s.rect(x, base - price * k, 64, cm * k, fill=GREEN, stroke="white", rx=0, sw=1)
        s.text(x + 32, base - 1400 * k, "2.800 €", size=10.5, color="white", bold=True, valign="middle")
        s.text(x + 32, base - 2800 * k - cm * k / 2, "%s €" % _es_u11p2_n(cm), size=10.5, color="white", bold=True, valign="middle")
        s.text(x + 32, base - price * k - 6, "%s €" % _es_u11p2_n(price), size=10.5, bold=True)
        s.text(x + 32, base + 15, lab, size=10, color="muted")
    s.line(114, base - 2800 * k, 160, base - 2800 * k, color="muted", dash="3 2")
    s.line(40, base, 234, base, color="muted")
    s.text(20, 272, "naranja = coste variable (70% del precio actual)", size=10, color="orange", anchor="start")
    s.text(20, 286, "verde = contribución por unidad: −67%", size=10, color="green", anchor="start", bold=True)
    s.text(270, 18, "Unidades necesarias al año", size=10.5, bold=True, anchor="start")
    s.hbars(270, 26, 330, [("hoy", 40, "blue"), ("punto muerto a 3.200 €", 80, "orange"), ("misma contribución (48 M€)", 120, "red")],
            bar_h=20, gap=8, label_w=150, vmax=120, fmt=_Es_u11p2_F(post=".000"), size=10.5)
    bkb_stack(s, 270, 114, 350, [
        (None, "**Hoy**: 1.200 € × 40.000 − 32 M€ de fijos = **beneficio de 16 M€**", "grey"),
        (None, "**Mismo volumen a 3.200 €**: 400 € × 40.000 − 32 M€ = **pérdida de 16 M€**", "red"),
        (None, "**Para mantener 48 M€**: 48 M€ / 400 € = **120.000 unidades**, el triple que hoy", "orange"),
        (None, "**Lectura**: no igualar el precio; defender los 1.200 € con los instaladores, el servicio y el plazo de entrega (VRIO 4.3.1)",
         "green"),
    ], size=10, gap=6)
    return s.render()


# ---------------- 11 construction and public
def bkb_con_rev():
    s = Svg(640, 312, "Quién gana qué en una promoción ilustrativa de 30 millones de euros con 100 viviendas: el precio de la promotora se reparte en "
                      "suelo 9,0, construcción 13,5, costes indirectos 2,4, financiación y comercialización 1,5 y margen 3,6; los 13,5 de la "
                      "constructora se reparten en subcontratas 6,75, materiales 4,05, obra 1,49, gastos de estructura 0,68 y margen 0,54.")
    s.text(30, 16, "Promotora: 100 viviendas × 300.000 € = 30 M€", size=10.5, bold=True, anchor="start", color="blue")
    s.text(290, 16, "Constructora: su contrato de 13,5 M€", size=10.5, bold=True, anchor="start", color="orange")
    k1, top = 8.0, 30
    dev = [(9.0, ORANGE, "Suelo 9,0 M€ (30%)"), (13.5, BLUE, "Construcción 13,5 M€ (45%)"), (2.4, PURPLE, "Costes indirectos 2,4 M€ (8%)"),
           (1.5, MUTED, "Financiación, ventas 1,5 M€ (5%)"), (3.6, GREEN, "Margen 3,6 M€ (12%)")]
    mids = vseg(s, 30, top, 50, 240, [(v, c) for v, c, _ in dev], total=30.0)
    ly = mids
    for (v, c, t), m, yy in zip(dev, mids, ly):
        s.text(88, yy + 3.5, t, size=10, anchor="start", bold=v in (13.5, 3.6), color="green" if v == 3.6 else "fg")
    y1, y2 = top + 9.0 * k1, top + 22.5 * k1
    s.line(81, y1, 244, y1, color="muted", dash="3 2", sw=1)
    s.line(81, y2, 244, y2, color="muted", dash="3 2", sw=1)
    s.line(244, y1, 289, top, color="muted", dash="3 2", sw=1)
    s.line(244, y2, 289, top + 240, color="muted", dash="3 2", sw=1)
    gc = [(6.75, ORANGE, "Subcontratas 6,75 M€ (50%)"), (4.05, "#c06a2b", "Materiales 4,05 M€ (30%)"),
          (1.485, PURPLE, "Personal de obra, maquinaria 1,49 M€ (11%)"), (0.675, MUTED, "Gastos de estructura 0,68 M€ (5%)"),
          (0.54, GREEN, "Margen 0,54 M€ (4%)")]
    mids2 = vseg(s, 290, top, 50, 240, [(v, c) for v, c, _ in gc], total=13.5)
    ly2 = [mids2[0], mids2[1], 233, 249, 266]
    for (v, c, t), m, yy in zip(gc, mids2, ly2):
        s.text(348, yy + 3.5, t, size=10, anchor="start", bold=v in (0.54,), color="green" if v == 0.54 else "fg")
        if abs(yy - m) > 3:
            s.line(341, m, 345, yy, color="muted", sw=0.8)
    s.text(20, 288, "La promotora se queda 3,6 M€ (12% del precio); la constructora, 0,54 M€ (4% del suyo) y el riesgo de ejecución.",
           size=10, anchor="start", color="muted")
    s.text(20, 302, "Los honorarios de arquitectura (en torno al 5% de la construcción, 0,68 M€) están dentro de los costes indirectos.",
           size=10, anchor="start", color="muted")
    return s.render()


def bkb_con_risk():
    s = Svg(640, 270, "Quién asume el riesgo de coste. Promotora: los costes de 26,4 millones quedan cerrados antes de vender; si los precios caen un "
                      "10%, el margen baja de 3,6 a 0,6 millones. Constructora: precio cerrado de 13,5 millones; si los materiales suben un 10%, su "
                      "margen baja de 0,54 a 0,135 millones.")
    s.text(20, 16, "Promotora: costes cerrados, precio no", size=11, bold=True, anchor="start", color="blue")
    s.text(340, 16, "Constructora: precio cerrado, costes no", size=11, bold=True, anchor="start", color="orange")
    s.text(20, 32, "suelo, obra, costes indirectos: 83% del precio, comprometido", size=9.5, anchor="start", color="muted")
    s.text(340, 32, "el 91% de su precio es coste de obra (gremios, materiales)", size=9.5, anchor="start", color="muted")
    k1, k2 = 260 / 30.0, 280 / 13.5
    for j, (lab, cost, mar, ml) in enumerate([("Plan: vende por 30 M€", 26.4, 3.6, "3,6 M€"), ("Precios −10%: vende por 27 M€", 26.4, 0.6, "0,6 M€")]):
        y = 50 + j * 50
        s.text(20, y + 4, lab, size=10.5, anchor="start")
        s.rect(20, y + 10, cost * k1, 24, fill=BLUE, stroke="white", rx=0, sw=1)
        s.text(20 + cost * k1 / 2, y + 22, "costes 26,4 M€", size=10.5, color="white", bold=True, valign="middle")
        s.rect(20 + cost * k1, y + 10, mar * k1, 24, fill=GREEN, stroke="white", rx=0, sw=1)
        s.text(20 + (cost + mar) * k1 + 4, y + 22, ml, size=10.5, color="green", bold=True, anchor="start", valign="middle")
    for j, (lab, cost, mar, ml) in enumerate([("Plan: precio cerrado 13,5 M€", 12.96, 0.54, "margen 0,54 M€"),
                                              ("Materiales +10%: +0,405 M€", 13.365, 0.135, "margen 0,135 M€")]):
        y = 50 + j * 50
        s.text(340, y + 4, lab, size=10.5, anchor="start")
        s.text(620, y + 4, ml, size=10.5, anchor="end", color="green", bold=True)
        s.rect(340, y + 10, cost * k2, 24, fill=ORANGE, stroke="white", rx=0, sw=1)
        s.text(340 + cost * k2 / 2, y + 22, "costes %s M€" % _es_u11p2_g(cost), size=10.5, color="white", bold=True, valign="middle")
        s.rect(340 + cost * k2, y + 10, mar * k2, 24, fill=GREEN, stroke="white", rx=0, sw=1)
    s.text(20, 166, "Margen 3,6 → 0,6 M€ (−83%): del 12% del precio al 2,2%", size=10.5, bold=True, anchor="start", color="red")
    s.text(340, 166, "Margen 0,54 → 0,135 M€ (−75%): del 4% al 1%", size=10.5, bold=True, anchor="start", color="red")
    s.box(20, 182, 600, 58, "Las dos viven de una porción fina de un valor grande: la promotora apuesta por el precio de venta\n"
                            "y la constructora por su estimación de costes. Cada una empuja el riesgo cadena abajo,\n"
                            "y las subcontratas, que cobran las últimas, absorben los retrasos.", tone="grey", size=10.5)
    s.text(20, 258, "Los costes cerrados actúan como fijos (5.3.1): un pequeño cambio de precio o de coste se come casi todo un margen fino.",
           size=10, anchor="start", color="muted")
    return s.render()


def bkb_con_public():
    s = Svg(640, 296, "Atender 5.000 operaciones en lista de espera con un presupuesto de 9 millones de euros: 3.000 en los quirófanos propios del "
                      "servicio a 1.500 euros (4,5 millones) y después 2.000 en clínicas privadas a 2.000 (4,0 millones). Total 8,5 millones; los "
                      "0,5 millones restantes pagan 250 más.")

    def X(n):
        return 76 + n * 330 / 5250

    def Y(c):
        return 230 - c * 170 / 2500
    s.rect(X(0), Y(1500), X(3000) - X(0), Y(0) - Y(1500), fill="blue_s", stroke="blue", rx=0)
    s.rect(X(3000), Y(2000), X(5000) - X(3000), Y(0) - Y(2000), fill="orange_s", stroke="orange", rx=0)
    s.rect(X(5000), Y(2000), X(5250) - X(5000), Y(0) - Y(2000), fill="white", stroke="green", rx=0, dash="3 2")
    s.text((X(0) + X(3000)) / 2, 168, "Quirófanos propios, por la tarde", size=10, bold=True, color="blue")
    s.text((X(0) + X(3000)) / 2, 186, "3.000 × 1.500 € = 4,5 M€", size=10.5, bold=True)
    s.text((X(3000) + X(5000)) / 2, 148, "Clínicas privadas", size=10, bold=True, color="orange")
    s.text((X(3000) + X(5000)) / 2, 166, "2.000 × 2.000 €", size=10.5, bold=True)
    s.text((X(3000) + X(5000)) / 2, 182, "= 4,0 M€", size=10.5, bold=True)
    s.text(X(5250), Y(2000) - 9, "sobran 0,5 M€ = 250 más", size=10, bold=True, color="green", anchor="end")
    s.line(X(0), 230, X(5250) + 4, 230, color="muted")
    s.line(X(0), 230, X(0), 40, color="muted")
    for c in (500, 1000, 1500, 2000, 2500):
        s.line(X(0) - 4, Y(c), X(0), Y(c), color="muted")
        s.text(X(0) - 7, Y(c) + 3.5, "%s €" % _es_u11p2_n(c), size=9.5, color="muted", anchor="end")
    for n in range(0, 6000, 1000):
        s.line(X(n), 230, X(n), 234, color="muted")
        s.text(X(n), 246, _es_u11p2_n(n), size=9.5, color="muted")
    s.vtext(16, 135, "coste por operación", size=10, color="muted")
    s.text(X(2625), 264, "operaciones, primero la capacidad más barata", size=10.5, bold=True)
    s.text(X(2625), 286, "Total = 4,5 + 4,0 = 8,5 M€, dentro del presupuesto de 9 M€", size=10.5, bold=True, color="green")
    bkb_stack(s, 440, 14, 180, [
        ("Objetivo", "operar a los 5.000 pacientes este año, con esperas de menos de 90 días", "blue"),
        ("Restricción de financiación", "un presupuesto de 9 M€ para el año", "orange"),
        ("Ejecución", "primero los quirófanos propios (más baratos), después un concurso con pago por resultados", "grey"),
        ("Resultado por euro", "8,5 M€ / 5.000 = **1.700 €** por operación; sobran 0,5 M€", "green"),
    ], size=10)
    return s.render()


BACKUP_B = {
    "u11-automotive": dict(
        ft="Reloj de arena del automóvil y reparto del beneficio por cada 100 €",
        side=["El gráfico de la derecha se lee como áreas: anchura = parte de los ingresos, altura = margen. Coches nuevos 3,0 + posventa 2,25 "
              "+ financiación 1,5 = 6,75.",
              "Muchos proveedores, pocos fabricantes (OEM) y muchos concesionarios: la cintura del reloj tiene poder sobre los dos lados "
              "(cinco fuerzas, 3.3.1).",
              "El reparto del beneficio (profit pool) es el beneficio del sistema de valor por etapas: la misma lectura que la cadena de valor "
              "(4.2.1), un nivel más arriba."],
        figs=[
            dict(t="Cómo gana dinero un coche a lo largo de su vida", fig=bkb_auto_life(),
                 cap="Un coche visto desde el fabricante, ilustrativo pero con el reparto de ingresos 75/15/10 y los márgenes del 4/15/15% de "
                     "la figura principal: la venta es un momento; la financiación y la posventa ganan durante años.",
                 side=["Las dos barras de abajo son la clave: el 75% de los ingresos, el 44% del beneficio.",
                       "Un eléctrico necesita menos mantenimiento, lo que estrecha el carril verde: la trampa de este capítulo.",
                       "La misma idea que el valor del ciclo de vida del cliente en la economía unitaria (5.5.1): ganar durante toda la vida, "
                       "no en la venta."]),
            dict(t="Estructura de costes de una planta de coches: 58% fijos", fig=bkb_auto_costs(),
                 cap="Una planta ilustrativa al 80% de utilización: qué es fijo (plantas, I+D, personal) y qué se mueve con cada coche (piezas, "
                     "mano de obra, logística), y cómo una caída del 5% del volumen recorta el beneficio un 80%.",
                 side=["Los costes fijos se pagan sea cual sea el volumen; los variables llegan con cada coche fabricado.",
                       "GAO = contribución / beneficio = 16: el apalancamiento operativo de 5.3.1 en su versión más extrema.",
                       "Visión del árbol de rentabilidad (5.1.1): volumen × (precio − variable) − fijos."]),
            dict(t="El cálculo: utilización de punto muerto de la planta", fig=bkb_auto_be(),
                 cap="El coste por coche baja a medida que se llena la planta, porque los 3.240 M€ fijos se reparten entre más coches; iguala el "
                     "precio de 24.000 € al 75% de utilización (cifras ilustrativas, sobre la planta de 300.000 coches del capítulo).",
                 side=["Leer la curva frente a la línea del precio: a la izquierda del 75% cada coche pierde dinero; a la derecha, cada coche "
                       "gana.",
                       "Punto muerto (5.2.1) = fijos / contribución unitaria = 3.240 M€ / 14.400 € = 225.000 coches.",
                       "Una planta infrautilizada es una cuestión de reestructuración (7.6.1): un segundo modelo, fabricación para terceros o "
                       "cerrar un turno."]),
        ],
    ),
    "u11-pharma": dict(
        ft="Vida de un fármaco: calendario, tasa de fracaso y flujo de caja anual",
        side=["Las barras se leen como la caja de un fármaco: unos 13 años de pérdidas, una década de ventas máximas y luego la caída cuando "
              "caduca la patente.",
              "Cada fármaco tiene un ciclo de vida claro, por eso la matriz ADL encaja con una cartera farmacéutica (4.7.1).",
              "Valorar toda la curva con el VAN (5.4.1), ponderada por la probabilidad de superar cada fase."],
        figs=[
            dict(t="Cómo gana dinero un grupo farmacéutico, y su caída de patente (patent cliff)", fig=bkb_pharma_rev(),
                 cap="Un grupo ilustrativo de 20.000 M€: la mayoría de los ingresos vienen de medicamentos con patente, y una cuarta parte de "
                     "los ingresos tiene menos de tres años de exclusividad por delante. Abajo, quién paga cada fuente de ingresos.",
                 side=["Ordenar los ingresos por años de patente restantes: ese es el perfil de riesgo real del grupo.",
                       "Un hueco de 4.000 M€ en tres años es el detonante clásico para comprar una biotecnológica (7.5.1) o licenciar "
                       "productos de otros (7.4.1).",
                       "En Europa el principal pagador es un comprador único que fija los precios: gran poder de negociación de los clientes "
                       "(3.3.1)."]),
            dict(t="Estructura de costes por cada 100 € de ventas: 75% fijos", fig=bkb_pharma_cost(),
                 cap="Costes ilustrativos de un grupo farmacéutico innovador por cada 100 € de ventas, con el reparto 75/25 del autor: I+D, "
                     "red de ventas y plantas son fijos; principios activos, distribución y análisis se mueven con el volumen.",
                 side=["Los costes variables son solo 19 de cada 100: una vez aprobado un fármaco, casi cada euro extra de ventas es beneficio.",
                       "GAO = 81 / 24 = 3,4 (5.3.1): la caída de patente de la diapositiva anterior recorta el beneficio en dos tercios.",
                       "La misma lectura que la aerolínea (11.1.1): con costes fijos altos, el volumen, aquí los años de patente, decide el "
                       "año."]),
            dict(t="El cálculo: valor ajustado por riesgo de un fármaco en fase II", fig=bkb_pharma_ev(),
                 cap="El ejemplo del capítulo como árbol de decisión: pagar 300 M€ para terminar los ensayos a cambio de un 15% de probabilidad "
                     "de tener un fármaco que vale 2.500 M€. Valor esperado +75 M€; la decisión cambia por debajo del 12%.",
                 side=["Multiplicar el valor por la probabilidad de aprobación y restar el dinero que queda por gastar: ese es el valor esperado.",
                       "Los 2.500 M€ son a su vez un VAN (5.4.1) de las ventas bajo patente; el árbol añade el riesgo.",
                       "Licenciar reduce a la mitad el coste y el valor: una forma de compartir el riesgo mediante una alianza (7.4.1)."]),
        ],
    ),
    "u11-retail": dict(
        ft="Árbol de ventas de una tienda y adónde van 10 € de un restaurante",
        side=["El árbol se lee de izquierda a derecha: afluencia × conversión × ticket; cada rama es una palanca, como en el árbol de "
              "rentabilidad (5.1.1).",
              "El coste primo (comida + personal) se lleva el 60%: la primera línea que hay que mirar en la cuenta de resultados de cualquier "
              "restaurante, y después el alquiler.",
              "Tiendas propias, franquicia o alta cocina deciden quién se queda el euro de margen y quién asume el riesgo (modos de entrada, "
              "9.3.1)."],
        figs=[
            dict(t="Cómo hace sus ventas una tienda: el árbol con cifras", fig=bkb_retail_sales(),
                 cap="La tienda del capítulo: 1.000 visitantes, un 20% de conversión y un ticket de 30 € dan 6.000 € al día. Cada una de las "
                     "tres palancas, movida un 5%, suma los mismos 300 €.",
                 side=["Cada palanca mueve las ventas el mismo 5%: elegir la más barata de mover, no la más visible.",
                       "La afluencia depende de la ubicación y la marca; la conversión y el ticket, de lo que pasa dentro de la tienda (cadena "
                       "de valor, 4.2.1).",
                       "La misma multiplicación que el dimensionamiento de mercado de abajo arriba (bottom-up, 3.6.1): unidades × tasa × "
                       "precio."]),
            dict(t="Estructura de costes de un restaurante: 40% variables, 50% fijos", fig=bkb_retail_cost(),
                 cap="Los 10 € de la figura principal separados en lo que se mueve con las ventas y lo que no, y aplicados luego a un "
                     "restaurante ilustrativo que vende 2,0 M€ al año.",
                 side=["Los costes variables siguen a cada ticket (comida, royalties, comisiones de las apps); los fijos llegan cada mes "
                       "(personal, alquiler).",
                       "GAO = 6 (5.3.1): una caída del 10% de las ventas recorta el margen un 60%.",
                       "El franquiciado paga el royalty como coste variable; el franquiciador lo registra como ingreso (la trampa de este "
                       "capítulo)."]),
            dict(t="El cálculo: punto muerto y margen de seguridad del restaurante", fig=bkb_retail_be(),
                 cap="El coste total son 1,0 M€ de costes fijos más el 40% de las ventas; corta la línea de ventas en 1,67 M€. El restaurante "
                     "vende 2,0 M€, así que tiene un margen de seguridad del 17%; vender más a través de apps de reparto sube el punto muerto.",
                 side=["Punto muerto (5.2.1) = costes fijos / margen de contribución = 1,0 / 0,60 = 1,67 M€.",
                       "La distancia entre las dos líneas en 2,0 M€ es el margen de 200.000 €; a la izquierda del cruce, cada euro de ventas "
                       "pierde dinero.",
                       "Las apps de reparto añaden volumen pero suben la parte variable: comprobar el punto muerto antes de firmar "
                       "(plataformas, 8.2.1)."]),
        ],
    ),
    "u11-media": dict(
        ft="Quién paga en la prensa, el streaming y las plataformas de reparto",
        side=["Seguir las flechas del dinero: pagan los anunciantes, los suscriptores o los dos lados del pedido; las barras muestran lo que "
              "cada modelo tiene que cubrir.",
              "El streaming y las plataformas son los modelos de suscripción y de plataforma de 8.2.1; Netflix es el impulsor del ecosistema "
              "del curso (8.1.1).",
              "Las cifras de la plataforma son por pedido: comparar sus costes con los 10 € que se queda, nunca con los 27,50 € que paga el "
              "cliente."],
        figs=[
            dict(t="Cómo gana dinero cada modelo: la mezcla de ingresos", fig=bkb_media_rev(),
                 cap="Reparto de los ingresos de los tres modelos: la prensa que vive de la publicidad y el streaming que vive de las "
                     "suscripciones (mezclas ilustrativas), y los 10 € por pedido de la plataforma según la figura principal.",
                 side=["La prensa es un mercado de dos lados: se subvenciona a los lectores para que los anunciantes paguen por la audiencia.",
                       "Ingresos del streaming = suscriptores × ARPU; la tasa de abandono (churn) es la fuga que mide la economía unitaria "
                       "(5.5.1).",
                       "Una plataforma cobra a los dos lados: tres cuartas partes al restaurante y una cuarta parte al cliente."]),
            dict(t="Estructura de costes: fijos frente a variables en cada modelo", fig=bkb_media_cost(),
                 cap="Los mismos tres modelos según el comportamiento de sus costes: el streaming es casi todo fijo, la plataforma de reparto "
                     "casi todo variable y la prensa mitad y mitad. Las cifras del streaming y de la plataforma son ilustrativas, con los "
                     "porcentajes de la figura principal.",
                 side=["Mucha parte fija = un juego de escala (streaming); mucha parte variable = un juego de margen por unidad (plataforma).",
                       "Punto muerto del streaming (5.2.1) = 1.680 M€ / 108 € al año por suscriptor = 15,6 millones de suscriptores.",
                       "Una prensa en declive tiene costes que no puede recortar tan deprisa como se van sus lectores (ciclo de vida, 6.6.1)."]),
            dict(t="El cálculo: contribución por pedido y punto muerto", fig=bkb_media_unit(),
                 cap="El ejemplo resuelto 4 como cascada: la plataforma se queda 10 € por pedido y le queda 1 € tras el repartidor, los pagos y "
                     "las promociones. Una subida del 20% del coste del repartidor la vuelve negativa; agrupar pedidos la recupera.",
                 side=["Leer la cascada desde los 10 € que se queda la plataforma hasta el 1 € final: cada barra roja es un coste variable por "
                       "pedido.",
                       "Economía unitaria (5.5.1): si la contribución por pedido es negativa, más volumen solo pierde más dinero.",
                       "La Ley Rider española convierte esto también en una cuestión de talento (ciclo de RRHH, 8.5.1)."]),
        ],
    ),
    "u11-industrial": dict(
        ft="El sistema de valor de Termoibérica y su coste por cada 100 €",
        side=["Seguir las flechas: las unidades bajan hasta el instalador y el dinero vuelve; el bucle discontinuo son la garantía y los "
              "recambios.",
              "La red de instaladores es el recurso VRIO del caso (4.3.1): valioso, raro, difícil de imitar y bien organizado.",
              "Sistema de valor = las empresas alrededor de la compañía; dentro de la planta se usa la cadena de valor (4.2.1)."],
        figs=[
            dict(t="Cómo gana dinero Termoibérica: países y canal", fig=bkb_ind_rev(),
                 cap="El Anexo 1 del caso de clase dibujado como ventas y beneficio operativo por país en 2026, más el reparto por canal. "
                     "Iberia gana más que todo el grupo; los tres países nuevos pierden 1,8 M€.",
                 side=["El beneficio por país es un reparto del beneficio (profit pool): Iberia genera el 110% del beneficio del grupo y paga la "
                       "expansión.",
                       "Solo el 9,9% de las ventas viene del exterior, frente a un objetivo del 30%: la brecha que el caso pide explicar "
                       "(10.1.1).",
                       "El 92% pasa por instaladores y distribuidores: analizarlos como los clientes de las cinco fuerzas (3.3.1)."]),
            dict(t="Estructura de costes: 70% variables, 20% fijos, 10% margen", fig=bkb_ind_cost(),
                 cap="El coste por cada 100 € de la figura principal, reagrupado por comportamiento y aplicado luego a 160 M€ de ventas (las "
                     "40.000 unidades a 4.000 € del ejemplo resuelto 5): 48 M€ de contribución cubren 32 M€ de costes fijos.",
                 side=["Componentes, mano de obra y logística se mueven con cada unidad: 70 de cada 100 euros son variables.",
                       "Punto muerto (5.2.1) = 32 M€ / 1.200 € = 26.667 unidades; GAO = 3 (5.3.1), muy por debajo del de una aerolínea.",
                       "Con la mayoría de los costes variables, las compras de compresores son la mayor palanca de coste (actividad de apoyo "
                       "de la cadena de valor, 4.2.1)."]),
            dict(t="El cálculo: igualar una bajada de precio del 20%", fig=bkb_ind_price(),
                 cap="El ejemplo resuelto 5 paso a paso: un precio un 20% más bajo con el mismo coste variable de 2.800 € deja 400 € de "
                     "contribución por unidad, así que el volumen debe duplicarse para llegar al punto muerto y triplicarse para ganar lo mismo.",
                 side=["La bajada de precio cae entera sobre la porción verde: −20% de precio es −67% de contribución por unidad.",
                       "Por eso la respuesta del caso es la diferenciación, no el liderazgo en costes (estrategias genéricas, 6.1.1).",
                       "Usar las mismas tres líneas en cualquier pregunta de guerra de precios: contribución hoy, contribución tras la bajada "
                       "y unidades necesarias."]),
        ],
    ),
    "u11-construction": dict(
        ft="Contratos de obra, el precio de una vivienda nueva y el marco público",
        side=["Las flechas muestran quién paga a quién: el dinero baja desde la promotora, y las subcontratas, que cobran las últimas, cargan "
              "con el final del riesgo.",
              "Margen de la promotora: 12% del precio, frente al 3–5% de la constructora; el beneficio está en el suelo y la financiación.",
              "Los casos públicos cambian el beneficio por el resultado por euro: fijar objetivos SMART (2.2.1) y mapear los grupos de "
              "interés (2.3.1)."],
        figs=[
            dict(t="Cómo gana dinero cada actor en una promoción de viviendas", fig=bkb_con_rev(),
                 cap="Una promoción ilustrativa de 100 viviendas a 300.000 € con el reparto del precio de la figura principal, y la porción de "
                     "construcción abierta en el coste y el margen propios de la constructora.",
                 side=["Se lee de izquierda a derecha: los 13,5 M€ de coste de construcción de la promotora son todos los ingresos de la "
                       "constructora.",
                       "La misma promoción de 30 M€, porciones muy distintas: 3,6 M€ para la promotora y 0,54 M€ para la constructora.",
                       "Las entregas a cuenta de los compradores y un préstamo promotor financian la obra: comprobar la TIR y la relación "
                       "préstamo/coste (loan-to-cost) (5.4.1)."]),
            dict(t="Estructura de costes: quién asume el riesgo de coste", fig=bkb_con_risk(),
                 cap="Los costes de la promotora están comprometidos antes de vender, así que una caída del 10% de los precios se lleva la "
                     "mayor parte de su margen; el precio de la constructora es cerrado, así que una subida del 10% de los materiales le hace "
                     "lo mismo.",
                 side=["Los costes cerrados actúan como costes fijos: el margen de la promotora oscila con el precio de venta (5.3.1).",
                       "El fino 4% de la constructora no puede absorber un repunte de los materiales: importan las cláusulas de revisión de "
                       "precios y las coberturas.",
                       "Los tipos de interés y los precios de los materiales son los factores PESTEL que hay que vigilar (3.2.1)."]),
            dict(t="El cálculo: vaciar una lista de espera con un presupuesto", fig=bkb_con_public(),
                 cap="Ejemplo resuelto 6: comprar primero la capacidad más barata. Los quirófanos propios hacen 3.000 operaciones por 4,5 M€ y "
                     "las clínicas privadas las otras 2.000 por 4,0 M€; la lista se vacía con 8,5 M€, dentro del presupuesto de 9 M€.",
                 side=["Leer el área de cada bloque como su coste: anchura = operaciones, altura = coste por operación.",
                       "Las cuatro cajas de la derecha son el marco del caso público: objetivo, restricción de financiación, ejecución y "
                       "resultado por euro.",
                       "Controlarlo con los días de espera, el coste por operación y los reingresos, como en un cuadro de mando público "
                       "(10.7.1)."]),
        ],
    ),
}
# @@BACKUP-B-END


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Aerolíneas: llenar los últimos asientos",
        toc="Aerolíneas",
        lead="Una aerolínea gana su margen con los últimos asientos de cada vuelo: casi todo el coste está comprometido antes de vender el primer billete.",
        mini=mini_airlines(),
        gl="70% de costes fijos: ocupación de equilibrio 82,5%, real 86%; el beneficio son los últimos 3,5 asientos de cada 100.",
        steps=[dict(
            id="u11-airlines",
            title="Factor de ocupación, yield y CASK: la ecuación del beneficio de una aerolínea",
            kp="Una aerolínea vende asientos-kilómetro que caducan al despegar. Con cerca de un <b>70% de costes fijos</b> (flota, tripulaciones, "
               "sistemas, slots) y márgenes netos estrechos, del <b>3–5%</b>, el beneficio depende de dos cifras: el <b>factor de ocupación</b> "
               "(porcentaje de asientos vendidos) y el <b>ingreso por pasajero-km (yield)</b>, comparadas con el coste por asiento-km (<b>CASK</b>).",
            fig=fig_airlines(),
            cap="Las fuentes de ingresos (izquierda) y el reparto 70/30 de los costes (derecha) se encuentran en el factor de ocupación de equilibrio. "
                "Aerolínea ilustrativa de corto radio: de 100 asientos, 82,5 pagan los costes, 3,5 son el beneficio y 14 vuelan vacíos.",
            how=[
                "<p><b>Cómo gana dinero.</b> Los billetes en varias clases de tarifa (básica, turista superior, business) aportan la mayor parte de los "
                "ingresos; los ingresos complementarios (equipaje, elección de asiento, comida, wifi), la carga en bodega, los programas de fidelización "
                "(millas vendidas a los emisores de tarjetas) y las comisiones aportan el resto. Los costes son fijos en un 70%: arrendamiento o "
                "amortización de los aviones, tripulaciones, seguros, slots, sistemas y marketing; el 30% variable es combustible, tasas de aeropuerto y "
                "de aterrizaje, mantenimiento, catering, derechos de emisión de CO₂ y comisiones de venta. El factor de ocupación de equilibrio es "
                "CASK / yield: con un CASK de 6,6 céntimos y un yield de 8,0 céntimos, el avión debe ir lleno al 82,5%. Al 86%, el ingreso por "
                "asiento-km es 8,0 × 0,86 = 6,88 céntimos y el margen, (6,88 − 6,6) / 6,88 ≈ 4%.</p>",
                "<p><b>KPI y tendencias.</b> Factor de ocupación, yield, RASK y CASK (también el CASK sin combustible, para separar la eficiencia del "
                "precio del petróleo), factor de ocupación de equilibrio, utilización de los aviones (horas bloque al día), puntualidad e ingresos "
                "complementarios por pasajero. Tendencias: precios dinámicos y tarifas desagregadas; concentración mediante fusiones y las alianzas "
                "globales (Star Alliance, oneworld, SkyTeam); retrasos en la entrega de aviones que limitan la capacidad; y la descarbonización, con los "
                "derechos de emisión de la UE y la obligación ReFuelEU de usar combustible sostenible de aviación (SAF), que encarecen el coste por "
                "asiento.</p>",
                "<p><b>En el examen.</b> Los casos de aerolíneas preguntan si el sector es atractivo (cinco fuerzas, 3.3.1: pocas veces, porque los "
                "proveedores y la rivalidad se llevan el margen), cómo gana una aerolínea de bajo coste (liderazgo en costes, 6.1.1: un solo tipo de "
                "avión, alta utilización, aeropuertos secundarios, venta directa; o el reloj de Bowman, 6.4.1), si conviene fusionarse con un rival "
                "(sinergias, 7.5.1: red, slots, compras de flota y la autoridad de competencia) o qué le hace al beneficio un shock del combustible. "
                "Para esto último se usa el apalancamiento operativo (5.3.1): si el combustible es el 25% del CASK y sube un 20%, el CASK sube un 5%, "
                "hasta 6,93 céntimos, y el factor de ocupación de equilibrio pasa del 82,5% al 86,6%, por encima del 86% real. La aerolínea pierde "
                "dinero salvo que las tarifas suban cerca de un 5% (ejemplo resuelto 1).</p>",
            ],
            trap="No hay que juzgar una aerolínea solo por el crecimiento de sus ingresos o por su factor de ocupación: un avión lleno vendido con "
                 "yields bajos puede perder dinero. El factor de ocupación se compara siempre con el de equilibrio (CASK / yield).",
            more=ff([("Muy alta", "exceso de capacidad, asientos idénticos, comparadores de precios, barreras de salida altas (flota, slots, sindicatos)."),
                     ("Alta", "los viajeros de ocio comparan precios y cambian sin coste; las cuentas de empresa negocian."),
                     ("Muy alta", "dos fabricantes de aviones, pocos fabricantes de motores, aeropuertos con slots escasos, combustible a precios "
                      "mundiales, pilotos sindicados."),
                     ("Media", "flotas de más de 1.000 M€, licencias, slots y confianza en la marca; el leasing reduce la barrera de capital, y así "
                      "entraron las aerolíneas de bajo coste."),
                     ("Alta en corto radio", "tren de alta velocidad, coche y videollamadas; baja en largo radio.")], names=FF_ES),
            sm=["Beneficio por asiento-km = RASK − CASK; factor de ocupación de equilibrio = CASK / yield (6,6 / 8,0 = 82,5%).",
                "70% de costes fijos y márgenes netos del 3–5%: unos pocos puntos de ocupación o de combustible deciden el año.",
                "Cinco fuerzas: los proveedores (fabricantes de aviones, aeropuertos, combustible) y la rivalidad se llevan el margen; las de bajo "
                "coste ganan con el liderazgo en costes."],
            rule="En una aerolínea, el factor de ocupación se compara con el de equilibrio, nunca se lee solo.",
        )],
    ),
    dict(
        title="Logística: utilización y última milla",
        toc="Logística",
        lead="La logística vende capacidad (camiones, aviones, hubs, almacenes) que cuesta casi lo mismo llena que medio vacía; gana quien mejor la llena.",
        mini=mini_logistics(),
        gl="Costes fijos ≈ 70%: el beneficio es la utilización. La última milla se lleva cerca de la mitad del coste de entregar un paquete.",
        steps=[dict(
            id="u11-logistics",
            title="De la primera a la última milla: dónde está el coste de la entrega",
            kp="La logística es un sector de márgenes bajos que compite en costes. Los operadores con activos propios (integradores como DHL o FedEx, "
               "operadores postales como Correos) tienen flotas y centros de clasificación (hubs) con <b>cerca de un 70% de costes fijos</b>, así que "
               "su beneficio es la <b>utilización</b>; los transitarios sin activos (como DSV) compran esa capacidad y ganan un diferencial por "
               "organizar el flujo.",
            fig=fig_logistics(),
            cap="El recorrido de un paquete con el peso típico de cada etapa en el coste de la entrega (aproximado): la última milla es el tramo más "
                "caro. Debajo, los dos modelos de negocio y el reparto 70/30 de los costes de un operador con activos propios.",
            how=[
                "<p><b>Cómo gana dinero.</b> Los ingresos vienen del transporte (carretera, ferrocarril, aéreo, marítimo), el almacenaje, la preparación "
                "de pedidos de comercio electrónico, las devoluciones, el etiquetado y el embalaje, la intermediación y la transitaría, el despacho de "
                "aduanas y la logística contractual integrada (3PL). Los costes fijos rondan el 70%: flota (amortización, mantenimiento, renovación), "
                "hubs de clasificación y almacenes, sistemas de seguimiento y personal; los variables, cerca del 30%: combustible, electricidad, peajes "
                "y tasas aeroportuarias, embalaje. Con ese reparto, un camión medio lleno cuesta 1,6 veces más por paquete que uno lleno al 90% "
                "(0,7 / 0,5 + 0,3 = 1,70 frente a 0,7 / 0,9 + 0,3 = 1,08); por eso el sector vive de optimizar rutas, planificar cargas y concentrar "
                "volumen en sus hubs.</p>",
                "<p><b>KPI y tendencias.</b> Utilización (carga del camión, capacidad de hubs y almacenes), coste por paquete y por entrega, entregas por "
                "hora de ruta, tasa de entrega al primer intento, entregas a tiempo y completas (OTIF), tiempo de permanencia en los hubs y exactitud "
                "del inventario. Tendencias: volúmenes del comercio electrónico y devoluciones gratuitas; taquillas y puntos de recogida que convierten "
                "muchas puertas en una sola parada; furgonetas eléctricas para las zonas de bajas emisiones; robótica en los almacenes; relocalización "
                "cercana (nearshoring) que acorta las rutas; y sobresaltos en las rutas marítimas (los fletes de contenedores se dispararon en 2024, "
                "cuando los barcos evitaron el mar Rojo).</p>",
                "<p><b>En el examen.</b> La logística aparece dentro de otros casos: los centros logísticos de Inditex, que abastecen cada tienda dos "
                "veces por semana (cadena de valor, 4.2.1), Amazon montando su propia red de reparto en mercados emergentes (integración vertical y "
                "costes de transacción, 7.2.1; adaptación al pago contra reembolso y a las mensajerías locales, 9.2.1) o los repartidores de Glovo "
                "como última milla (8.5.1). Preguntas típicas: fabricar o comprar la logística (integrarla cuando la actividad es específica y crítica "
                "para la promesa al cliente, externalizarla a un 3PL cuando es un servicio indiferenciado), dónde poner un almacén (plantilla de "
                "operaciones, 12.6.1) o si una bajada de precio llena bastante capacidad para compensar (punto muerto, 5.2.1).</p>",
            ],
            trap="Un precio por paquete más bajo no siempre es una ganancia: si el volumen extra exige un hub nuevo o más furgonetas, los costes fijos "
                 "suben a saltos. Hay que comprobar la utilización antes y después de la decisión.",
            more=ff([("Alta", "transporte por carretera fragmentado, servicios vistos como indiferenciados, licitaciones por precio."),
                     ("Alta", "los grandes cargadores (distribuidores, marketplaces) licitan los contratos y pueden internalizar el servicio."),
                     ("Media", "combustible y fabricantes de camiones; la escasez de conductores da poder real a los trabajadores."),
                     ("Mixta", "barrera baja para una furgoneta o una mensajería local; muy alta para una red integrada (hubs, aviones, sistemas, "
                      "licencias de aduanas)."),
                     ("Media", "internalización por los grandes del comercio electrónico, click and collect, taquillas.")]),
            sm=["Operadores con activos: cerca del 70% de costes fijos, así que beneficio = utilización (camión medio lleno = 1,6× el coste por paquete).",
                "Última milla ≈ 40–50% del coste de la entrega: las taquillas, la densidad y el éxito al primer intento la atacan.",
                "Preguntas del caso: fabricar o comprar (7.2.1), diseño de la red (12.6.1), punto muerto de una bajada de precio (5.2.1)."],
            rule="En logística, lo primero es preguntar cómo de llenos van los activos.",
        )],
    ),
    dict(
        title="Banca y pagos: diferencial, costes y riesgo",
        toc="Banca y pagos",
        lead="Un banco toma prestado barato de los depositantes, presta más caro y se queda con el diferencial; las redes de pago cobran una pequeña "
             "comisión sobre volúmenes enormes.",
        mini=mini_banking(),
        gl="Banca minorista: margen de intereses 70%, comisiones 20%, seguros 5%, trading 5%; beneficio = diferencial − costes − pérdidas crediticias.",
        steps=[dict(
            id="u11-banking",
            title="Margen de intereses, ratio de eficiencia y la comisión de cada pago con tarjeta",
            kp="Un banco minorista gana sobre todo con el <b>margen de intereses</b> (NII): el diferencial entre lo que cobra por los préstamos y lo "
               "que paga por los depósitos, cerca del 70% de los ingresos según las notas del autor, más comisiones (20%), seguros (5%) y trading (5%). "
               "El beneficio es lo que queda tras los costes operativos (el <b>ratio de eficiencia</b>) y las pérdidas crediticias (el <b>coste del "
               "riesgo</b>), medido frente al capital que exigen los reguladores.",
            fig=fig_banking(),
            cap="Arriba: el diferencial entre el tipo de los depósitos y el de los préstamos se convierte en margen de intereses. Abajo a la izquierda: "
                "por cada 100 € de ingresos de un banco minorista típico. Abajo a la derecha: los pagos, donde bancos y redes se reparten la comisión "
                "que paga el comercio.",
            how=[
                "<p><b>Cómo gana dinero.</b> Los modelos difieren (notas del autor). Los <b>bancos minoristas y comerciales</b> (BBVA, Santander) se "
                "financian con depósitos baratos y conceden hipotecas, créditos al consumo y préstamos a empresas: margen de intereses 70%, comisiones "
                "20% (tarjetas, cuentas, cajeros, comisiones a comercios), seguros 5%, trading 5%; sus costes son fijos en un 45–60% (oficinas, "
                "plantilla, sistemas, cumplimiento normativo, seguridad) y el resto variables (intereses de los depósitos, procesamiento de "
                "operaciones, pérdidas crediticias, captación de clientes, ventajas de las tarjetas). Los <b>bancos universales</b> (JPMorgan, UBS) "
                "ganan menos con los intereses (cerca del 30%) y más con la gestión de patrimonios (40%), el trading (25–30%) y las comisiones de banca "
                "de inversión (5%). Los <b>neobancos</b> (Revolut) no tienen oficinas y viven de la tasa de intercambio, el cambio de divisas y las "
                "cuotas de suscripción. Las <b>redes de tarjetas</b> (Visa, Mastercard) no prestan nada: cobran una comisión por cada pago, que paga el "
                "comercio (en torno al 2% según las notas del autor; en la UE, la tasa de intercambio de las tarjetas de consumo está limitada al 0,2% "
                "en débito y al 0,3% en crédito). También prestan los distribuidores y los fabricantes de coches (El Corte Inglés, Carrefour, BMW), "
                "para vender más de su producto principal.</p>",
                "<p><b>KPI y tendencias.</b> Margen de intereses sobre activos (NIM), ratio de eficiencia (50% en la figura; cuanto más bajo, mejor), "
                "coste del riesgo y morosidad, rentabilidad sobre recursos propios frente al coste del capital propio, ratio de capital CET1, ratio de "
                "préstamos sobre depósitos, ventas digitales y coste de captación de clientes. Tendencias: el ciclo de tipos de interés (los tipos "
                "subieron deprisa en 2022–2023 y el margen de intereses se disparó; las bajadas lo vuelven a estrechar), cierre de oficinas y atención "
                "centrada en el móvil, pagos instantáneos y Bizum, fintechs y carteras digitales de las grandes tecnológicas que se quedan con la "
                "relación de pago, IA en la concesión de crédito y en la atención al cliente, y concentración nacional (CaixaBank y Bankia se "
                "fusionaron en 2021).</p>",
                "<p><b>En el examen.</b> Las preguntas de banca tratan de una fusión (sinergias en 7.5.1 y la plantilla de fusiones y adquisiciones "
                "en 12.2.1: sinergias de costes por cerrar oficinas duplicadas y unir sistemas, sinergias de ingresos por venta cruzada y escala, "
                "sinergias de balance por más depósitos y diversificación), de la amenaza digital (modelos de negocio digitales, 8.1.1: el curso sitúa "
                "a BBVA como omnicanal y a PayPal como productor modular) o de la entrada en un país nuevo (9.3.1). Se cuantifica con la cascada: "
                "40.000 M€ de préstamos al 4,5% y 36.000 M€ de depósitos al 1% dan 1.440 M€ de margen de intereses; si los tipos bajan y pasan al 3,8% "
                "y al 0,7%, el margen de intereses cae 172 M€, cerca de una cuarta parte del beneficio (ejemplo resuelto 3).</p>",
            ],
            trap="Los depósitos no son un coste de las ventas: son la materia prima del banco y su financiación más barata. Un banco cuyos préstamos "
                 "crecen más deprisa que sus depósitos debe financiarse en los mercados mayoristas a tipos más altos, y el diferencial se estrecha.",
            more=ff([("Alta", "en hipotecas y depósitos (comparadores, productos parecidos); menor en gestión de patrimonios y banca de empresas."),
                     ("Media", "un particular tiene poco poder por sí solo, pero cambiar de banco desde una app es fácil; las grandes empresas negocian "
                      "duro."),
                     ("Media", "los depositantes y el banco central fijan el coste de los fondos; los proveedores de core banking y de nube están "
                      "concentrados."),
                     ("Baja para un banco completo", "licencia, capital y confianza; las fintechs entran desagregando una pieza rentable (pagos, "
                      "divisas, crédito al consumo)."),
                     ("En aumento", "carteras digitales de las grandes tecnológicas, compra ahora y paga después, fondos de deuda privada.")]),
            sm=["Beneficio = margen de intereses (diferencial) + comisiones − costes operativos (ratio de eficiencia) − pérdidas crediticias (coste "
                "del riesgo).",
                "Mix de ingresos (autor): banco minorista, margen de intereses 70 / comisiones 20 / seguros 5 / trading 5; banco universal, margen de "
                "intereses 30 / patrimonios 40 / trading 25–30 / banca de inversión 5.",
                "Casos de fusión: sinergias de costes, de ingresos y de balance; casos digitales: modelos de negocio digitales (BBVA omnicanal, PayPal "
                "productor modular)."],
            rule="Un banco es un diferencial, una base de costes y una cartera de riesgos: hay que cuantificar los tres.",
        )],
    ),
    dict(
        title="Seguros: primero las primas, después los siniestros",
        toc="Seguros",
        lead="Una aseguradora cobra antes de prestar el servicio: fija el precio del riesgo con promedios, invierte el float y paga los siniestros "
             "meses o décadas después.",
        mini=mini_insurance(),
        gl="Ratio combinado = (siniestros + gastos) / primas: por debajo del 100%, la aseguradora gana con el negocio técnico y con el float.",
        steps=[dict(
            id="u11-insurance",
            title="Ratio combinado y float: cómo gana dos veces una aseguradora",
            kp="El seguro agrupa muchos riesgos individuales para que las pérdidas del conjunto sean previsibles. Los clientes pagan las <b>primas por "
               "adelantado</b>; la aseguradora invierte ese dinero (el <b>float</b>) hasta que tiene que pagar los siniestros. Gana dos veces: con el "
               "negocio técnico (la suscripción de riesgos), cuando el <b>ratio combinado</b> (siniestros más gastos sobre primas) se queda por debajo "
               "del 100%, y con los ingresos financieros.",
            fig=fig_insurance(),
            cap="Izquierda: el ciclo productivo invertido: las primas entran primero, los siniestros salen con el tiempo (cola corta, en uno o dos años; "
                "cola larga, durante décadas) y mientras tanto el float se invierte. Derecha: a dónde van 100 € de prima en una aseguradora de no vida "
                "típica: ratio combinado del 95%.",
            how=[
                "<p><b>Cómo gana dinero.</b> Las primas se calculan con tablas de riesgo y siniestralidades esperadas; los ingresos financieros vienen de "
                "bonos, inmuebles y titulizaciones hipotecarias; los ingresos por comisiones, de gastos de póliza, copagos y comisiones de reaseguro. "
                "En la figura, de 100 € de prima, 67 van a siniestros (siniestralidad del 67%), 18 a costes de funcionamiento fijos (plantilla, "
                "peritos, sistemas, centros de llamadas) y 10 a variables (comisiones de mediadores, suscripción, reaseguro): ratio combinado del 95%, "
                "beneficio técnico de 5 €, más unos 4 € de ingresos financieros. Dejando aparte los siniestros, la base de costes de funcionamiento es "
                "fija en un 18 / 28 = 64% y variable en un 36%, dentro de los rangos del autor (55–70% fijos, 30–45% variables). Por ley, las "
                "aseguradoras deben mantener un capital mínimo para cubrir los siniestros futuros (Solvencia II en la UE).</p>",
                "<p><b>KPI y tendencias.</b> Ratio combinado, siniestralidad y ratio de gastos, tasa de retención (o de anulación), margen del nuevo "
                "negocio en vida, ratio de solvencia, rentabilidad de las inversiones, coste de captación de clientes. Cada segmento se comporta de "
                "forma distinta: vida, daños y responsabilidad civil, salud, bancaseguros (vendidos en las oficinas bancarias), insurtech y reaseguro. "
                "Tendencias: los tipos de interés más altos elevaron los ingresos financieros desde 2022; el cambio climático aumenta los siniestros "
                "catastróficos y el precio del reaseguro; la inflación de los costes de reparación empuja al alza la siniestralidad de autos; "
                "telemática y precios según el uso; seguros integrados que se venden con otro producto; nuevas normas contables (NIIF 17).</p>",
                "<p><b>En el examen.</b> El caso del curso es Mapfre adaptando su estrategia a Latinoamérica. El seguro es un negocio "
                "<b>multidoméstico</b> de manual en la matriz de internacionalización (9.2.1): la regulación, las normas de capital, la distribución "
                "(agentes, corredores, bancos) y los productos son locales, así que la presión por la adaptación local es alta. Preguntas típicas: el "
                "modo de entrada (comprar una aseguradora local o crear una empresa mixta (joint venture) con un banco para la bancaseguros, 9.3.1); "
                "cómo implantar la estrategia en varios países (7S en 10.2.1, estructura en 10.3.1); y qué indicadores controlar (el ratio combinado "
                "como KPI financiero de un cuadro de mando integral (Balanced Scorecard), 10.7.1). Con números: una guerra de precios que recorta las "
                "primas un 5% con los mismos siniestros y costes lleva el ratio combinado del 95% al 100% (ejemplo resuelto 2).</p>",
            ],
            trap="Un ratio combinado por encima del 100% no siempre significa pérdidas: las aseguradoras de cola larga pueden vivir de los ingresos "
                 "financieros. Pero en el examen, un ratio combinado al alza es la primera señal de alarma, y los ingresos financieros no se cuentan "
                 "dentro del resultado técnico.",
            more=ff([("Alta", "en autos y hogar (comparadores, renovación anual); menor en riesgos empresariales complejos."),
                     ("Media", "los particulares cambian por precio en la renovación; las grandes empresas usan corredores y pueden autoasegurarse."),
                     ("Media-alta", "los reaseguradores aportan capital; quien controla la distribución (agentes, corredores, bancos) tiene al cliente; "
                      "los talleres y los hospitales fijan el coste de los siniestros."),
                     ("Media-baja", "normas de capital, licencias, datos y confianza en la marca; las insurtech entran en nichos, a menudo con el "
                      "respaldo de una aseguradora establecida."),
                     ("Baja-media", "autoseguro, sistemas públicos, garantías incluidas en los productos.")]),
            sm=["Ratio combinado = siniestralidad + ratio de gastos; por debajo del 100%, la aseguradora gana con el negocio técnico (67 + 28 = 95%).",
                "Las primas llegan primero: el float genera ingresos financieros hasta que se pagan los siniestros (cola corta o cola larga).",
                "Mapfre: el seguro es multidoméstico (regulación y distribución locales): adaptarse, y controlar con el ratio combinado."],
            rule="Una aseguradora se lee primero por su ratio combinado y después por sus ingresos financieros.",
        )],
    ),
    dict(
        title="Energía: del pozo al enchufe",
        toc="Energía",
        lead="El petróleo y el gas tienen tres negocios con tres fórmulas de beneficio distintas; la electricidad añade las redes reguladas, y la "
             "transición los transforma todos.",
        mini=mini_energy(),
        gl="Upstream apuesta al precio del crudo, midstream cobra una tarifa, downstream vive del margen de refino; crudo ≈ 85% del coste de refinar.",
        steps=[dict(
            id="u11-energy",
            title="Upstream, midstream, downstream: tres fórmulas de beneficio",
            kp="El petróleo y el gas se dividen en <b>upstream</b> (exploración y producción: alto riesgo, intensivo en capital, expuesto al precio "
               "del crudo), <b>midstream</b> (transporte: oleoductos, gasoductos y almacenamiento; infraestructura pagada con tarifas, con flujos de "
               "caja estables) y <b>downstream</b> (refino y venta: un negocio de margen que depende de la demanda). Cada uno gana de forma distinta, "
               "así que el mismo shock del precio del petróleo ayuda a uno y perjudica a otro.",
            fig=fig_energy(),
            cap="Los tres segmentos del petróleo y el gas con su fórmula de beneficio, cómo se comporta el beneficio a lo largo de un ciclo de precios "
                "y sus KPI; debajo, la estructura de costes típica de una refinería y la cadena eléctrica, de la generación a la comercialización.",
            how=[
                "<p><b>Cómo gana dinero.</b> El upstream vende crudo, gas natural y líquidos del gas; sus costes son las campañas sísmicas, la "
                "geología, los pozos secos, la perforación y terminación, las plataformas y la infraestructura submarina, los costes de extracción y, "
                "al final, el sellado de pozos y el desmantelamiento de plataformas. Su beneficio es aproximadamente (precio del crudo − coste de "
                "extracción) × barriles, menos la amortización de inversiones enormes, así que oscila con el precio. El midstream cobra tarifas de "
                "transporte, almacenamiento y procesamiento, a menudo con contratos largos take-or-pay (pago garantizado): gana por volumen, no por "
                "precio. El downstream compra crudo y vende gasolina, gasóleo, queroseno, biocombustibles, combustible sostenible de aviación y "
                "materias primas petroquímicas, además de carburante en estaciones de servicio propias o franquiciadas; el crudo supone cerca del 85% "
                "de los costes de un refinador (típico), así que el beneficio es el diferencial entre el precio de los productos y el del crudo por el "
                "volumen procesado. La electricidad tiene su propia cadena: generación vendida a precios de mercado, redes de transporte y "
                "distribución con una rentabilidad regulada, y comercialización con márgenes estrechos.</p>",
                "<p><b>KPI y tendencias.</b> Upstream: producción (barriles equivalentes de petróleo al día), coste de extracción por barril, precio "
                "del crudo de equilibrio, tasa de reposición de reservas. Midstream: volumen transportado, utilización, porcentaje de la capacidad "
                "contratada. Downstream: margen de refino por barril, utilización, volúmenes de venta minorista. Eléctricas: base de activos regulada "
                "y rentabilidad reconocida, factor de capacidad de las centrales, tasa de abandono de clientes. Tendencias: la transición energética "
                "(solar y eólica baratas; electrificación de la calefacción con bombas de calor y del transporte con coches eléctricos; hidrógeno; "
                "biocombustibles y SAF en las refinerías), el precio del carbono en el régimen de comercio de derechos de emisión de la UE, la "
                "volatilidad de precios desde la crisis del gas de 2022 y el crecimiento del GNL.</p>",
                "<p><b>En el examen.</b> Los casos de energía preguntan por la diversificación (¿debe una petrolera entrar en renovables? Ansoff, "
                "7.1.1; diversificación relacionada, 7.3.1); por la cartera (matriz BCG, 4.5.1: el refino como vaca lechera que financia los "
                "interrogantes renovables, como han intentado grupos españoles como Repsol); por la regulación y el precio del carbono (PESTEL, 3.2.1); "
                "por los criterios ASG (ESG) y la descarbonización (8.3.1, 8.4.1); y por las inversiones (VAN con escenarios de precio, 5.4.1). Una "
                "cifra rápida: un yacimiento con un coste de extracción de 25 $ y unos costes de ciclo completo de 50 $ por barril gana 30 $ por "
                "barril con el petróleo a 80 $; entre 25 $ y 50 $ cubre sus costes de caja, pero no su inversión. Un oleoducto con el mismo volumen "
                "cobra la misma tarifa en los dos casos.</p>",
            ],
            trap="No hay que tratar la energía como un solo sector: una subida del petróleo ayuda al upstream, puede perjudicar a los refinadores si el "
                 "coste del crudo sube más deprisa que el precio de los productos, y deja los oleoductos casi intactos. Primero se nombra el segmento; "
                 "después, la fuerza o la tendencia.",
            more=ff([("Media", "productos básicos vendidos a precios mundiales: las empresas son precio-aceptantes, así que compiten en coste, no en "
                      "precio."),
                     ("Baja-media", "millones de conductores sin poder individual, pero cambian de gasolinera por céntimos; las aerolíneas y la "
                      "industria negocian."),
                     ("Alta", "los gobiernos anfitriones y las petroleras nacionales son dueños del recurso; las plataformas de perforación y los "
                      "servicios petroleros están concentrados."),
                     ("Baja", "miles de millones de capital, licencias, tecnología y plazos de recuperación de décadas."),
                     ("En aumento", "coches eléctricos, bombas de calor, renovables y eficiencia: la amenaza a largo plazo para la demanda de "
                      "petróleo.")], title="Cinco fuerzas en resumen (petróleo y gas)"),
            sm=["Upstream = (precio − coste de extracción) × barriles; midstream = tarifa × volumen; downstream = margen de refino × volumen procesado.",
                "Crudo ≈ 85% de los costes de un refinador; las redes ganan una rentabilidad regulada sobre sus activos.",
                "Preguntas del caso: diversificar hacia renovables (Ansoff, 7.3.1), cartera (BCG), PESTEL y ASG, VAN con escenarios de precio."],
            rule="En energía, primero se nombra el segmento: precio, tarifa o margen.",
        )],
    ),
    dict(
        title="Automoción: escala, proveedores y el negocio de posventa",
        toc="Automoción",
        lead="Los fabricantes de coches necesitan miles de millones de inversión por modelo y volumen mundial para recuperarla, pero buena parte del "
             "beneficio llega después de la venta.",
        mini=mini_automotive(),
        gl="Fijos 50–60%; el coche nuevo aporta la mayoría de los ingresos y menos de la mitad del beneficio: posventa y financiación rinden más.",
        steps=[dict(
            id="u11-automotive",
            title="Del Tier 2 al conductor: el volumen paga la planta, la posventa paga las facturas",
            kp="Los fabricantes (OEM) diseñan, montan y ponen su marca a vehículos hechos con sistemas comprados a proveedores <b>Tier 1</b> (de primer "
               "nivel: frenos, asientos, electrónica), que a su vez compran componentes y materiales a los <b>Tier 2</b>. Las plantas, la I+D y los "
               "modelos son enormes inversiones fijas (50–60% de los costes según las notas del autor), así que el volumen y la utilización de las "
               "plantas mueven el beneficio, mientras que los recambios, las reparaciones y la financiación ganan márgenes muy superiores a los del "
               "propio coche.",
            fig=fig_automotive(),
            cap="Izquierda: el reloj de arena del sector: muchos proveedores, pocos fabricantes, muchos concesionarios y millones de conductores, con la "
                "posventa y la financiación volviendo al fabricante. Derecha: un reparto del beneficio (profit pool) ilustrativo: los vehículos nuevos "
                "son el 75% de los ingresos, pero menos de la mitad del beneficio. Abajo: el reparto entre fijos y variables según el autor.",
            how=[
                "<p><b>Cómo gana dinero.</b> Venta de vehículos (modelo base más opciones, en varios segmentos: urbanos, SUV, berlinas, deportivos, "
                "comerciales), posventa (recambios, reparaciones, mantenimiento) y servicios financieros (préstamos y leasing a través del banco del "
                "propio fabricante). Los concesionarios son franquiciados o propiedad del fabricante; tradicionalmente compran los coches al por mayor "
                "y asumen el riesgo del stock, y varias marcas europeas están pasando a un modelo de agencia en el que vende el fabricante y el "
                "concesionario cobra una comisión. Los costes fijos (plantas y maquinaria, a menudo dedicadas a un solo modelo, I+D, personal, seguros, "
                "marketing) son el 50–60%; los variables (materias primas, piezas Tier 1 y Tier 2, mano de obra directa, logística, comisiones de "
                "venta, garantías y llamadas a revisión), el 40–50%. En el reparto del beneficio ilustrativo, los coches nuevos ganan 75 × 4% = 3,0; la "
                "posventa, 15 × 15% = 2,25; y la financiación, 10 × 15% = 1,5 por cada 100 € de ingresos: solo el 44% del beneficio sale del 75% de "
                "las ventas.</p>",
                "<p><b>KPI y tendencias.</b> Unidades vendidas y cuota de mercado, utilización de las plantas (una planta suele necesitar trabajar a "
                "un 75–80% de su capacidad para alcanzar el punto muerto), margen operativo y beneficio por vehículo, I+D sobre ventas, coste de "
                "garantías, días de stock en los concesionarios y emisiones de CO₂ de la flota frente al límite de la UE. Tendencias: electrificación "
                "(las baterías son una parte grande del coste de un coche eléctrico, así que los fabricantes se integran hacia atrás en las celdas "
                "mediante empresas mixtas); fabricantes chinos de eléctricos que entran en Europa con costes más bajos, y aranceles compensatorios de "
                "la UE a los eléctricos chinos desde 2024; coches definidos por software; el modelo de agencia; y el papel de España como uno de los "
                "mayores productores de coches de Europa, con plantas y parques de proveedores que forman un clúster.</p>",
                "<p><b>En el examen.</b> Los casos de automoción preguntan si fabricar o comprar baterías y software (integración vertical y costes de "
                "transacción, 7.2.1; alianzas y empresas mixtas, 7.4.1), cómo se defiende una marca premium frente a entrantes chinos más baratos "
                "(estrategias genéricas, 6.1.1, y las cinco fuerzas), por qué una región compite en coches (Diamante de Porter, 3.4.1: proveedores, "
                "mano de obra cualificada, compradores exigentes, rivalidad) y qué hacer con una planta infrautilizada (punto muerto y apalancamiento "
                "operativo, 5.2.1 y 5.3.1; reestructuración, 7.6.1). Una planta construida para 300.000 coches al año, con el punto muerto al 75%, "
                "necesita 225.000; al 60% (180.000 coches) le faltan 45.000 coches para el punto muerto, por bueno que parezca sobre el papel el margen "
                "por coche.</p>",
            ],
            trap="No hay que juzgar a un fabricante solo por su margen en coches nuevos: los coches que ya circulan alimentan recambios, taller y "
                 "financiación durante diez años o más. Y un coche eléctrico necesita menos mantenimiento, lo que encoge esa bolsa.",
            more=ff([("Alta", "exceso de capacidad, barreras de salida altas (plantas, sindicatos, gobiernos), promociones de precio."),
                     ("Media", "los particulares comparan y negocian en el concesionario; las flotas y las empresas de alquiler compran en volumen."),
                     ("Media-alta", "megaproveedores Tier 1, chips (la escasez de 2021–2022 paró plantas) y celdas de batería."),
                     ("Baja, pero las barreras caen", "capital, redes de concesionarios y talleres, homologaciones de seguridad y de emisiones, "
                      "marca; los eléctricos necesitan menos piezas, lo que abrió la puerta a Tesla y a las marcas chinas."),
                     ("Media", "transporte público, coche compartido, VTC, bicicletas y teletrabajo en las ciudades.")]),
            sm=["Reloj de arena: muchos proveedores Tier 1 y Tier 2 → pocos fabricantes → concesionarios → conductores; fijos 50–60% de los costes "
                "(plantas, I+D).",
                "Reparto del beneficio: coches nuevos ≈ 75% de los ingresos, pero menos de la mitad del beneficio; posventa y financiación ganan "
                "márgenes de cerca del 15%.",
                "Preguntas del caso: fabricar o comprar baterías (7.2.1), empresas mixtas (7.4.1), Diamante (3.4.1), utilización de la planta y "
                "punto muerto."],
            rule="En automoción, hay que seguir la utilización de la planta y el beneficio después de la venta.",
        )],
    ),
    dict(
        title="Farmacéuticas: doce años para lanzar, diez para ganar",
        toc="Farmacéuticas",
        lead="Un fármaco tarda más de una década y muchos fracasos en llegar al mercado, y después gana durante los años de patente que le quedan "
             "antes de que lleguen los genéricos.",
        mini=mini_pharma(),
        gl="Unas 10.000 moléculas por cada fármaco aprobado; costes fijos 70–80%; la caída de patente se lleva la mayor parte de las ventas en un año.",
        steps=[dict(
            id="u11-pharma",
            title="De la molécula a la caída de patente: la vida de un fármaco",
            kp="La industria farmacéutica es una apuesta larga y arriesgada que financian unos pocos éxitos. El descubrimiento (3–6 años), la fase "
               "preclínica (1–2) y tres fases de ensayos clínicos (6–8) llegan antes de la aprobación de los reguladores (EMA, FDA); solo entonces "
               "el fármaco gana dinero, bajo <b>patente</b>, hasta que entran los <b>genéricos</b>. Los costes son <b>fijos en un 70–80%</b> (I+D, "
               "ensayos, cumplimiento normativo, red de ventas), así que cada fármaco aprobado debe pagar los muchos que fracasaron.",
            fig=fig_pharma(),
            cap="Arriba: el calendario de desarrollo con el descarte típico (unas 10.000 moléculas cribadas por cada fármaco aprobado). En medio: "
                "flujo de caja anual de un fármaco, ilustrativo: años de pérdidas, un pico bajo patente y la caída cuando expira. Abajo: el reparto de "
                "costes según el autor.",
            how=[
                "<p><b>Cómo gana dinero.</b> Medicamentos con receta pagados por aseguradoras, copagos de los pacientes o el Estado; medicamentos sin "
                "receta (OTC), con menos margen y más volumen; licencias y royalties; acuerdos de codesarrollo que reparten costes y beneficios; "
                "vacunas compradas por Estados y ONG; y fabricación por contrato para otras empresas (como hace la española ROVI). Los costes fijos "
                "(I+D y ensayos clínicos, cumplimiento normativo, la red de ventas con equipos de acceso al mercado y de enlace médico, plantas con "
                "certificación GMP (normas de correcta fabricación), gastos generales y de administración) son el 70–80%; los variables (principios "
                "activos y excipientes, comisiones de distribución, transporte en cadena de frío, análisis de lotes), solo el 20–30%, así que los "
                "márgenes brutos son muy altos una vez aprobado el fármaco. Las grandes farmacéuticas (medicamentos de marca con patente) y los "
                "fabricantes de genéricos (copias vendidas por precio tras la expiración) son dos grupos estratégicos distintos.</p>",
                "<p><b>KPI y tendencias.</b> I+D sobre ventas (normalmente un 15–20% en las grandes farmacéuticas), la cartera de desarrollo "
                "(pipeline) por fase y su valor ajustado por riesgo, probabilidad de éxito por fase, tiempo de llegada al mercado, ventas máximas, "
                "años de exclusividad restantes y margen bruto. Tendencias: los fármacos contra la obesidad y la diabetes (GLP-1) como nuevos "
                "superventas; los biológicos y sus copias (biosimilares); una ola de expiraciones de patentes a finales de la década de 2020 que empuja "
                "a comprar carteras de biotecnológicas; IA en el descubrimiento de fármacos; controles de precios por parte de los pagadores (los "
                "sistemas de salud europeos negocian como compradores únicos, y EE. UU. ya negocia el precio de algunos fármacos); y relocalización "
                "de la producción de principios activos para depender menos de Asia.</p>",
                "<p><b>En el examen.</b> Los casos farmacéuticos preguntan si seguir desarrollando un fármaco, licenciarlo o venderlo (VAN con "
                "probabilidades, 5.4.1; alianzas y licencias, 7.4.1), cómo llenar una cartera vacía antes de una caída de patente (patent cliff) "
                "(comprar una biotecnológica, 7.5.1), cómo gestionar una cartera de fármacos en distintas etapas (BCG y ADL, 4.5.1 y 4.7.1: la matriz "
                "ADL encaja porque cada fármaco tiene un ciclo de vida claro) y cómo tratar a los grupos de interés (pacientes, pagadores, reguladores, "
                "2.3.1). Con números: un fármaco en fase II tiene cerca de un 15% de probabilidades de llegar al mercado (típico); si todavía necesita "
                "300 M€ y valdría 2.500 M€ una vez aprobado, su valor esperado es 0,15 × 2.500 − 300 = 75 M€. Seguir adelante, o compartir el riesgo "
                "con un socio.</p>",
            ],
            trap="No hay que valorar un fármaco en desarrollo como si ya estuviera aprobado: se multiplica por la probabilidad de éxito de su fase. Y "
                 "una patente dura unos 20 años desde su solicitud, que se presenta pronto en el desarrollo, así que al lanzamiento solo quedan unos "
                 "diez años de ventas protegidas.",
            more=ff([("Baja-media", "con patente se compite en innovación, no en precio; feroz tras la expiración, cuando los genéricos compiten en "
                      "precio."),
                     ("Alta en Europa", "los sistemas nacionales de salud son compradores únicos que fijan precios y reembolsos; en EE. UU., las "
                      "aseguradoras y los gestores de prestaciones farmacéuticas."),
                     ("Media", "principios activos concentrados en China e India; organizaciones de investigación y de fabricación por contrato."),
                     ("Baja", "escala en I+D, aprobaciones y redes de ventas; las biotecnológicas emergentes entran por la ciencia y después se alían "
                      "o se venden."),
                     ("Media", "otras terapias para la misma enfermedad, genéricos y biosimilares tras la expiración, prevención.")]),
            sm=["Calendario: descubrimiento 3–6 años, preclínica 1–2, ensayos 6–8 (fase I seguridad, II eficacia, III escala), aprobación y después "
                "≈ 10 años de patente.",
                "Costes fijos 70–80%; un fármaco aprobado por cada ≈ 10.000 moléculas paga los fracasos; la caída de patente se lleva ≈ 80% de las "
                "ventas.",
                "Preguntas del caso: VAN ajustado por riesgo (5.4.1), licencias o fusiones y adquisiciones para la cartera (7.4.1, 7.5.1), ADL por "
                "ciclo de vida del fármaco."],
            rule="Un fármaco se valora por su probabilidad de éxito y por los años de patente que le quedan.",
        )],
    ),
    dict(
        title="Distribución, moda y restauración: afluencia, ticket y la cuenta de resultados de la tienda",
        toc="Distribución, moda y restauración",
        lead="Tiendas y restaurantes multiplican visitantes por conversión por ticket y se quedan con lo que sobra tras el producto, el personal y el "
             "alquiler: Inditex, McDonald's, Starbucks, Ikea, Amazon y El Bulli viven aquí.",
        mini=mini_retail(),
        gl="Ventas = afluencia × conversión × ticket; en un restaurante, comida y personal ≈ 60% de las ventas, alquiler ≈ 9%, el local se queda ≈ 10%.",
        steps=[dict(
            id="u11-retail",
            title="Ventas por tienda y a dónde va cada euro",
            kp="Los distribuidores y los restaurantes venden a través de puntos de venta físicos o digitales. Los ingresos por punto de venta son "
               "<b>afluencia × conversión × ticket medio</b>; en la estructura de costes dominan el producto (comida o mercancía), el personal y el "
               "alquiler. El modelo de negocio (tiendas propias, franquicia, marketplace) decide quién se queda el margen y quién asume el riesgo.",
            fig=fig_retail(),
            cap="Izquierda: el árbol de ventas de una tienda. Derecha: a dónde van normalmente 10 € de ventas de un restaurante (a nivel de local, "
                "antes de la sede central). Abajo: tres formas en que los casos del curso organizan el negocio.",
            how=[
                "<p><b>Cómo gana dinero.</b> Los restaurantes ingresan por el consumo en sala, la comida para llevar (app propia, mostrador o apps de "
                "terceros), los ingresos de franquicia (un royalty en porcentaje de las ventas, cuotas fijas y el alquiler del local) y la venta de "
                "productos en tienda. Los costes fijos son salarios, alquiler, marketing, seguros, suministros, sistemas e intereses; los variables, "
                "ingredientes, envases, gas, royalties, comisiones de las apps de reparto y comisiones de tarjeta. En la figura, la comida y el "
                "personal (el coste primo) se llevan el 60% de las ventas, el alquiler el 9% y otros costes el 21%, y queda un margen del 10% en el "
                "local. Los distribuidores de moda y de muebles añaden diseño, aprovisionamiento y logística: Inditex protege su margen produciendo "
                "buena parte cerca de sus mercados de origen en lotes pequeños y vendiendo más a precio completo; Ikea reduce costes con el diseño en "
                "paquete plano y con clientes que transportan y montan los muebles; Amazon combina su propia venta con un marketplace que cobra a "
                "otros vendedores comisiones y servicios logísticos.</p>",
                "<p><b>KPI y tendencias.</b> Ventas comparables (like-for-like, mismas tiendas), ventas por m², afluencia y conversión, ticket medio, "
                "margen bruto y rebajas, rotación de inventario, alquiler sobre ventas; en restauración, también el coste primo (mantenerlo por debajo "
                "del 60–65% de las ventas), ventas por asiento, rotación de mesas y peso del reparto a domicilio. Tendencias: omnicanalidad (click and "
                "collect, envío desde tienda, RFID para saber dónde está cada prenda); apps de reparto que traen volumen pero cobran comisiones altas; "
                "quioscos de autopedido; moda online ultrabarata de Asia (Shein, Temu) que presiona los precios; segunda mano y reparación (la recompra "
                "de Ikea, las normas de la UE sobre recogida textil); apps de fidelización que convierten a los clientes en datos.</p>",
                "<p><b>En el examen.</b> Son los casos del curso más frecuentes. McDonald's pone a prueba el entorno (PESTEL y cinco fuerzas, 3.2.1 y "
                "3.3.1: tendencias de salud, apps de reparto, rivalidad); Inditex, la cadena de valor y el VRIO (4.2.1 y 4.3.1: la rapidez y la "
                "proximidad como recursos difíciles de imitar); Starbucks, las estrategias genéricas (6.1.1: diferenciación por la experiencia de un "
                "«tercer lugar»); El Bulli, el propósito y la innovación (2.1.1, 2.5.1); Ikea, la economía circular (8.4.1); Amazon, la entrada "
                "internacional (9.2.1); y la franquicia aparece como modo de entrada (9.3.1). Una cifra típica: una tienda con 1.000 visitantes al día "
                "que convierte el 20% con un ticket de 30 € vende 6.000 € al día; un punto más de conversión vale 300 € al día, tanto como 50 "
                "visitantes más.</p>",
            ],
            trap="No hay que mezclar los ingresos del franquiciador con las ventas de la red: el franquiciador solo contabiliza royalties, cuotas y "
                 "alquileres, no las ventas de los restaurantes. Una cadena franquiciada parece más pequeña en ingresos, pero gana márgenes más altos "
                 "con menos capital.",
            more=ff([("Muy alta", "mercados fragmentados, bajos costes de cambio, promociones constantes."),
                     ("Alta", "transparencia de precios online y muchas alternativas en cada calle."),
                     ("Baja-media", "muchos productores textiles y de alimentos; los propietarios de los mejores locales y las plataformas de reparto "
                      "tienen más poder."),
                     ("Mixta", "barreras bajas para una tienda o un restaurante; altas para una marca, una red y una cadena de suministro a escala."),
                     ("Media", "cocinar en casa, kits de comida, ropa de segunda mano y de alquiler, marketplaces online.")]),
            sm=["Ventas por tienda = afluencia × conversión × ticket (× tiendas, + online).",
                "Restaurante: coste primo (comida + personal) ≈ 60% de las ventas, alquiler ≈ 9%, margen del local ≈ 10%; el franquiciador gana "
                "royalty + alquiler.",
                "Casos del curso: McDonald's (entorno), Inditex (cadena de valor, VRIO), Starbucks (diferenciación), Ikea (circular), Amazon "
                "(internacional)."],
            rule="En distribución, hay que descomponer las ventas en afluencia, conversión y ticket antes de proponer nada.",
        )],
    ),
    dict(
        title="Medios, plataformas y prensa: quién paga el contenido",
        toc="Medios, plataformas y prensa",
        lead="Los periódicos venden lectores a los anunciantes, el streaming reparte una factura fija de contenidos entre los suscriptores y las "
             "plataformas se quedan un porcentaje de cada pedido: Netflix, Disney y Glovo.",
        mini=mini_media(),
        gl="Prensa: pagan los anunciantes; streaming: contenido ≈ 55% de los ingresos, fijo; plataforma: comisión − coste del repartidor por pedido.",
        steps=[dict(
            id="u11-media",
            title="Tres formas de ganar con la atención: publicidad, suscripción y comisión",
            kp="Los medios tienen costes fijos altos (redacciones, contenidos, tecnología) y casi ningún coste por cada lector o espectador adicional, "
               "así que la <b>escala</b> decide el beneficio. Lo que cambia es <b>quién paga</b>: los anunciantes en la prensa, los suscriptores en el "
               "streaming y los dos lados del mercado en una plataforma, que cobra una <b>comisión (take rate)</b> en cada transacción.",
            fig=fig_media(),
            cap="Tres modelos lado a lado: las flechas del dinero, la estructura de costes típica (aproximada; como porcentaje de los costes, de los "
                "ingresos o de lo que la plataforma se queda por pedido) y los KPI principales. Las cifras de la plataforma son por pedido e "
                "ilustrativas.",
            how=[
                "<p><b>Cómo gana dinero.</b> <b>Prensa</b> (notas del autor): la difusión determina tanto el precio del espacio publicitario como la "
                "dilución de los costes fijos (redacción, rotativas, gastos generales); el precio de portada suele quedar por debajo del coste "
                "variable (papel, tinta, impresión, transporte, comisiones de venta) para ganar volumen, y la mayor parte de los ingresos viene de los "
                "anunciantes. El producto es perecedero: imprimir de más desperdicia papel, imprimir de menos pierde ventas. <b>Streaming</b> "
                "(Netflix, Disney+): suscriptores × cuota mensual (ARPU), con los contenidos como un gran coste fijo que baja por suscriptor a medida "
                "que crece la base; la tasa de abandono (churn) es la fuga. <b>Plataformas</b> (Glovo): en el ejemplo, una cesta de 25 € paga a la "
                "plataforma una comisión del 30% (7,50 €) más 2,50 € de gastos de envío; tras 5,50 € para el repartidor, 1,50 € de pagos y atención "
                "al cliente y 2 € de promociones, cada pedido deja 1 € de contribución para la tecnología y los costes de la sede central.</p>",
                "<p><b>KPI y tendencias.</b> Prensa: difusión, suscriptores digitales de pago, ingreso por usuario, rendimiento publicitario (precio "
                "por mil impresiones), ejemplares no vendidos. Streaming: suscriptores, ARPU, tasa de abandono, horas de visionado, gasto en contenidos "
                "sobre ingresos. Plataformas: pedidos, valor bruto de los pedidos (GMV), comisión (take rate), contribución por pedido, coste de "
                "captación de clientes (CAC) frente al valor del ciclo de vida del cliente (LTV), pedidos por hora de repartidor. Tendencias: la "
                "publicidad se fue a los buscadores y a las redes sociales; muros de pago y paquetes; planes con anuncios y el fin de las contraseñas "
                "compartidas en el streaming; el deporte en directo para retener suscriptores; resúmenes de IA que esquivan las webs de noticias; en "
                "el reparto, la Ley Rider española (2021) presume que los repartidores son asalariados, y Glovo anunció en 2024 que pasaría a sus "
                "repartidores en España a contratos laborales.</p>",
                "<p><b>En el examen.</b> Netflix es el caso del curso para los modelos de negocio digitales (8.1.1: un impulsor del ecosistema; "
                "8.2.1: suscripción y plataformas); Disney, para la estrategia corporativa (7.3.1: diversificación relacionada en la que los mismos "
                "personajes ganan dinero en películas, parques, productos y streaming; integración vertical y fusiones y adquisiciones, 7.2.1 y "
                "7.5.1); Glovo, para el talento (8.5.1: el modelo de los repartidores). Los casos de prensa preguntan por las estrategias para un "
                "sector en declive (ciclo de vida, 6.6.1) y por el paso a lo digital (Lean Startup, 2.5.1). En las plataformas hay que hacer siempre "
                "la economía unitaria (5.5.1): si una ley sube el coste del repartidor un 20%, de 5,50 € a 6,60 €, la contribución por pedido pasa de "
                "+1,00 € a −0,10 €, y la plataforma tiene que agrupar pedidos, subir las tarifas o recortar promociones (ejemplo resuelto 4).</p>",
            ],
            trap="No hay que leer el valor bruto de los pedidos (GMV) de una plataforma como si fueran sus ingresos: la plataforma solo se queda su "
                 "comisión (aquí, 10 € de los 27,50 € que paga el cliente), y sus costes se comparan con esa cifra, no con la cesta.",
            more="<p><b>Cinco fuerzas en resumen</b></p>"
                 '<div class="tbl"><table><thead><tr><th>Fuerza</th><th>Prensa</th><th>Streaming</th><th>Plataforma de reparto</th></tr></thead><tbody>'
                 "<tr><td>Rivalidad</td><td>Alta: noticias gratis en todas partes</td><td>Alta: muchos servicios luchan por las mismas horas</td><td>Alta en cada ciudad: promociones y subvenciones</td></tr>"
                 "<tr><td>Poder de los clientes</td><td>Alto: los anunciantes se fueron a los buscadores y a las redes sociales</td><td>Medio-alto: se cancela con un clic</td><td>Alto: los usuarios tienen varias apps</td></tr>"
                 "<tr><td>Poder de los proveedores</td><td>Medio: papel, impresión, periodistas estrella</td><td>Alto: estudios y ligas deportivas con derechos imprescindibles</td><td>Medio: grandes cadenas, repartidores protegidos por la ley laboral</td></tr>"
                 "<tr><td>Nuevos entrantes</td><td>Barreras bajas en internet</td><td>Amenaza baja: presupuestos de contenidos de miles de millones</td><td>Media: los efectos de red protegen al líder de cada ciudad</td></tr>"
                 "<tr><td>Sustitutivos</td><td>Alta: redes sociales, resúmenes de IA</td><td>Alta: plataformas de vídeo gratuitas, videojuegos</td><td>Media: recogida en el local, cocinar en casa, reparto propio</td></tr>"
                 "</tbody></table></div>",
            sm=["Prensa: los anunciantes pagan la mayor parte de los ingresos; la difusión fija la tarifa publicitaria; los ejemplares caducan en una "
                "noche.",
                "Streaming: suscriptores × ARPU − abandono; contenido ≈ 55% de los ingresos (típico), un coste fijo que la escala diluye.",
                "Plataforma: contribución por pedido = comisión − repartidor − pagos − promociones (10 € − 5,50 − 1,50 − 2 = 1 €)."],
            rule="En los medios, hay que preguntar quién paga y cómo se reparte el coste fijo.",
        )],
    ),
    dict(
        title="Fabricación industrial B2B: el cliente es el instalador",
        toc="Industrial B2B",
        lead="Termoibérica fabrica bombas de calor en Paterna y vende el 92% a través de instaladores y distribuidores, que eligen la marca por el "
             "cliente final.",
        mini=mini_industrial(),
        gl="Componentes ≈ 55% de las ventas, margen ≈ 10%; la red de instaladores es la barrera; plazo de entrega y servicio son los KPI.",
        steps=[dict(
            id="u11-industrial",
            title="La economía de Termoibérica: componentes, planta, instaladores y servicio",
            kp="Un fabricante industrial compra componentes, los monta en una planta y vende a través de canales profesionales (B2B2C): el cliente "
               "final apenas conoce la marca, y es el <b>instalador o distribuidor</b> quien decide qué se instala. Los componentes comprados son el "
               "mayor coste, así que el margen depende de las compras, la utilización de la planta y el precio; la ventaja duradera viene del "
               "<b>canal</b> y del <b>servicio</b>, no del aparato.",
            fig=fig_industrial(),
            cap="El sistema de valor de Termoibérica: proveedores, la planta de Paterna, los distribuidores y los 1.400 instaladores certificados que "
                "recomiendan e instalan los equipos, con las subvenciones tirando de la demanda y los rivales asiáticos empujando los precios a la "
                "baja. Abajo: una estructura de costes típica de un fabricante de bombas de calor, con un margen cercano al 9,8% del caso.",
            how=[
                "<p><b>Cómo gana dinero.</b> Termoibérica vende equipos a distribuidores e instaladores profesionales (92% de las ventas), que los "
                "revenden e instalan en viviendas y edificios pequeños; los recambios, el servicio de garantía y la formación añaden ingresos y "
                "fidelidad. Costes típicos del sector: componentes y materiales, cerca del 55% de las ventas (compresores e intercambiadores de calor "
                "comprados a proveedores asiáticos y europeos); mano de obra directa, 10%; gastos generales de planta y amortización, 8%; logística y "
                "garantías, 5%; I+D, 4%; ventas, marketing y el programa de instaladores, 8%; queda cerca de un 10% de margen operativo (9,8% en 2023 "
                "en el caso). La red de instaladores, formados, certificados y fidelizados con un programa de puntos, es lo que unos rivales un 20% "
                "más baratos no pueden copiar deprisa.</p>",
                "<p><b>KPI y tendencias.</b> Margen bruto y operativo, utilización de la planta y OEE, plazo de entrega y entregas a tiempo, "
                "reclamaciones en garantía por cada 100 equipos, instaladores certificados por mercado, peso de los ingresos de servicio y recambios, "
                "cartera de pedidos. Los anexos del caso los dan por país: plazo de entrega de 2 semanas en Iberia frente a 12 en Chile; 1.400 "
                "instaladores certificados frente a 35, 22 y 0 fuera; 1,1 reclamaciones en garantía por cada 100 equipos frente a 4,8 en México. "
                "Tendencias: electrificación de la calefacción con subvenciones europeas a la rehabilitación; nuevas normas sobre refrigerantes (el "
                "reglamento europeo de gases fluorados) que obligan a rediseñar; grupos asiáticos que entran con escala; equipos conectados y "
                "contratos de mantenimiento (servitización); relocalización cercana de las cadenas de suministro.</p>",
                "<p><b>En el examen.</b> Los casos industriales, como el caso de clase, preguntan por las cinco fuerzas del sector (3.3.1), la fuente "
                "de la ventaja (cadena de valor y VRIO, 4.2.1 y 4.3.1: la red de instaladores es valiosa, rara, costosa de imitar y está organizada), "
                "cómo competir con rivales asiáticos más baratos (6.1.1: diferenciarse, no igualar el precio), la estrategia internacional y los "
                "modos de entrada (9.2.1, 9.3.1), y la implantación y el control (7S, sistemas de control y CMI: 10.2.1, 10.6.1, 10.7.1). Por qué no "
                "igualar el precio: si un equipo se vende a 4.000 € con un 70% de coste variable, su contribución es de 1.200 €; con un precio un 20% "
                "más bajo cae a 400 €, así que el volumen tendría que triplicarse solo para quedarse igual (ejemplo resuelto 5).</p>",
            ],
            trap="En un sector B2B2C no hay que analizar al consumidor final como el comprador: en las cinco fuerzas y en la perspectiva de clientes "
                 "del CMI, los clientes cuyo poder y satisfacción se miden son los instaladores y los distribuidores.",
            more=ff([("En aumento", "grupos japoneses, coreanos y chinos que entran con precios cerca de un 20% más bajos; el líder ibérico ya tiene "
                      "el 23%."),
                     ("Media-alta", "los distribuidores están concentrados y negocian; los instaladores están fragmentados, pero deciden la marca."),
                     ("Alta", "los compresores vienen de unos pocos fabricantes mundiales, y los componentes son la mayor parte del coste."),
                     ("Media", "los grandes grupos asiáticos pueden entrar con escala; a los entrantes pequeños les faltan redes de instaladores, "
                      "certificaciones y servicio."),
                     ("Media", "calderas de gas (en declive por la regulación), aires acondicionados, redes de calor urbanas, aislamiento que reduce "
                      "la necesidad.")]),
            sm=["B2B2C: el instalador elige la marca; el 92% de las ventas de Termoibérica pasa por instaladores y distribuidores.",
                "Costes típicos: componentes ≈ 55% de las ventas, margen ≈ 10% (9,8% en el caso); igualar una bajada de precio del 20% exige "
                "triplicar el volumen.",
                "Herramientas del caso: cinco fuerzas, VRIO de la red de instaladores, diferenciación, matriz de internacionalización, 7S, CMI."],
            rule="En B2B, el canal se analiza como cliente y el margen se defiende con servicio, no con precio.",
        )],
    ),
    dict(
        title="Construcción, inmobiliario y sector público",
        toc="Construcción, inmobiliario, sector público",
        lead="En un proyecto de edificación, la promotora financia, la constructora asume el riesgo de ejecución y el ayuntamiento concede las "
             "licencias; en el sector público, el presupuesto es la restricción y el resultado es el objetivo.",
        mini=mini_construction(),
        gl="Suelo ≈ 30% y obra ≈ 45% del precio de una vivienda nueva; la constructora gana poco; el caso público busca resultado por euro.",
        steps=[dict(
            id="u11-construction",
            title="Quién asume el riesgo en un proyecto y cómo se plantea un caso público",
            kp="El inmobiliario y la construcción son una cadena de contratos: la <b>promotora</b> compra el suelo, financia el proyecto y vende o "
               "alquila el activo; la <b>constructora</b> (contratista principal) lo construye por un precio cerrado y asume el riesgo de ejecución; "
               "subcontratistas, arquitectos, ingenieros, proveedores de materiales y empresas de alquiler de maquinaria les dan servicio; las "
               "administraciones locales conceden las licencias. Los casos del sector público tratan de asignar un dinero público escaso para lograr "
               "resultados de política pública con una restricción presupuestaria.",
            fig=fig_construction(),
            cap="Izquierda: la red de contratos de un proyecto, con el dinero y el riesgo bajando hasta los subcontratistas, que cobran los últimos. "
                "Derecha: a dónde va normalmente el precio de venta de una vivienda nueva (aproximado). Abajo: el marco para los casos del sector "
                "público, del objetivo al resultado por euro.",
            how=[
                "<p><b>Cómo gana dinero.</b> Las promotoras ganan con la venta del activo (que puede tardar años en los grandes proyectos de "
                "oficinas), con los alquileres, con honorarios de gestión de promociones y, en vivienda, con las entregas a cuenta de los compradores, "
                "que financian parte de las obras; sus costes son el suelo, la constructora, la financiación, las licencias, los seguros, la "
                "comercialización y los salarios. Las constructoras cobran un precio cerrado pactado de antemano y pagan talento, seguros, materiales, "
                "alquiler de maquinaria y subcontratistas, oficios especializados que suelen cobrar al final (algunas también llevan contratos de "
                "mantenimiento). Los estudios de arquitectura e ingeniería cobran un 2–10% del coste del proyecto, según su tamaño, y son intensivos "
                "en mano de obra. Los fabricantes de cemento y ladrillo son intensivos en capital y a menudo monopolios locales, porque los materiales "
                "pesados no viajan lejos. En la figura, el suelo se lleva cerca del 30% del precio de una vivienda nueva; la construcción, el 45%; los "
                "costes indirectos, el 8%; la financiación y la comercialización, el 5%; y la promotora se queda cerca del 12%. El margen propio de la "
                "constructora es un escaso 3–5% de su precio.</p>",
                "<p><b>KPI y tendencias.</b> Promotora: TIR y margen sobre coste, preventas antes de empezar las obras, coste por m², plazo de "
                "obtención de licencias, préstamo sobre coste (loan-to-cost). Constructora: cartera de pedidos, margen, conversión en caja, "
                "reclamaciones y sobrecostes. Las condiciones macroeconómicas explican casi todo: en un auge gana todo el mundo; en una recesión, las "
                "promotoras con caja compran suelo barato; un ciclo de infraestructuras trae concentración y alianzas para los megaproyectos; un "
                "repunte de las materias primas cambia la elección entre hormigón y acero; y los grandes operadores soportan un fuerte apalancamiento "
                "financiero porque su fondo de maniobra es grande. Tendencias: escasez de vivienda y problemas de acceso en las ciudades españolas, "
                "construcción industrializada y modular, falta de mano de obra cualificada, normas de eficiencia energética de los edificios, fondos "
                "europeos de recuperación y construcción para alquilar (build-to-rent).</p>",
                "<p><b>En el examen.</b> Para una pregunta del sector público se usa el marco del autor: <b>mercado</b> (ciudadanos objetivo, "
                "proveedores, comparación con otras regiones), <b>capacidades</b> (infraestructura: acceso, capacidad punta, utilización; y personal), "
                "<b>incentivos y acciones</b>, y <b>financiación</b> (impuestos, tasas y copagos de los usuarios, fondos europeos y otras subvenciones, "
                "deuda pública, multas, donaciones), siempre con su restricción. La prestación puede ser directa, mediante licitaciones públicas con un "
                "presupuesto cerrado o pagos por resultados, o mediante una colaboración público-privada (CPP). Se añaden objetivos SMART (2.2.1) y el "
                "mapa de grupos de interés (2.3.1). Para un caso privado de construcción se usan el VAN y la TIR (5.4.1), el PESTEL para los tipos de "
                "interés y la política de vivienda (3.2.1) y las alianzas para los grandes proyectos (7.4.1). Ejemplo: un servicio de salud con 9 M€ "
                "para vaciar una lista de espera de 5.000 operaciones puede hacer 3.000 en sus propios quirófanos a 1.500 € cada una (4,5 M€) y "
                "comprar las otras 2.000 a clínicas privadas a 2.000 € (4,0 M€): lista resuelta con 0,5 M€ de sobra (ejemplo resuelto 6).</p>",
            ],
            trap="En un caso del sector público no hay que maximizar el beneficio ni los ingresos: el objetivo es un resultado de política pública "
                 "(días de espera, cobertura, emisiones) por euro de un presupuesto cerrado, y cada propuesta debe decir de dónde sale el dinero.",
            more=ff([("Alta", "licitaciones públicas decididas sobre todo por precio; un mercado fragmentado en las obras pequeñas."),
                     ("Alta", "las administraciones públicas y las grandes promotoras fijan las condiciones y a menudo pagan tarde."),
                     ("Media-alta", "monopolios locales del cemento, escasez de subcontratistas cualificados, alquiler de maquinaria."),
                     ("Mixta", "barreras bajas para obras pequeñas; altas para megaproyectos (avales, experiencia acreditada, capacidad de "
                      "financiación)."),
                     ("Media", "rehabilitación en lugar de obra nueva, construcción industrializada y modular.")],
                    title="Cinco fuerzas en resumen (constructora)"),
            sm=["La promotora financia y vende (suelo ≈ 30%, construcción ≈ 45%, margen ≈ 12% de una vivienda nueva); la constructora asume el riesgo "
                "de ejecución por un 3–5%.",
                "El ciclo macroeconómico mueve el sector: tipos de interés, auges y recesiones, repuntes de las materias primas; los grandes operan "
                "con mucho apalancamiento.",
                "Caso público: objetivo → restricción de financiación → prestación (directa, licitación, CPP) → resultado por euro."],
            rule="En construcción, hay que seguir quién asume el riesgo; en el sector público, la restricción presupuestaria.",
        )],
    ),
]

EXS = [
    ("Una aerolínea de corto radio tiene un CASK de 6,6 céntimos, un yield de 8,0 céntimos por pasajero-km y un factor de ocupación del 86%. El "
     "combustible es el 25% del CASK. (a) ¿Cuáles son el factor de ocupación de equilibrio y el margen? (b) ¿Qué pasa si el combustible sube un "
     "20%? (c) ¿Cuánto debe subir el yield para mantener el margen?",
     "<p>(a) Factor de ocupación de equilibrio = 6,6 / 8,0 = <b>82,5%</b>. RASK = 8,0 × 0,86 = 6,88 cént.; margen = (6,88 − 6,6) / 6,88 = "
     "<b>4,1%</b>.</p>"
     "<p>(b) Combustible = 6,6 × 25% = 1,65 cént.; +20% = +0,33 cént., así que CASK = <b>6,93 cént.</b> (+5%). Factor de ocupación de "
     "equilibrio = 6,93 / 8,0 = <b>86,6%</b>, por encima del 86% real: margen = (6,88 − 6,93) / 6,88 = <b>−0,7%</b>.</p>"
     "<p>(c) Para volver a ganar un 4,1%, el RASK debe ser 6,93 / (1 − 0,041) = 7,22 cént., así que yield = 7,22 / 0,86 = <b>8,40 cént.</b>, "
     "+5%. Palancas: tarifas e ingresos complementarios, cobertura del combustible o un factor de ocupación más alto. Una subida del 20% en una "
     "sola partida de coste se come todo el beneficio: eso es el apalancamiento operativo (5.3.1).</p>"),
    ("Una aseguradora cobra 800 M€ en primas. Los siniestros son 536 M€; las comisiones de mediadores y el reaseguro, 80 M€; y la plantilla, los "
     "sistemas y la administración, 144 M€. Gana un 3% sobre un float de 1.200 M€. (a) ¿Siniestralidad, ratio de gastos y ratio combinado? "
     "(b) ¿Beneficio antes de impuestos? (c) Un rival fuerza un recorte del 5% en las primas con los mismos siniestros y costes: ¿qué ocurre?",
     "<p>(a) Siniestralidad = 536 / 800 = <b>67%</b>; ratio de gastos = (80 + 144) / 800 = <b>28%</b>; ratio combinado = <b>95%</b>. Los "
     "costes de funcionamiento son fijos en un 144 / 224 = 64%.</p><p>(b) Resultado técnico = 800 − 536 − 224 = 40 M€; ingresos financieros = "
     "1.200 × 3% = 36 M€; beneficio = <b>76 M€</b> (9,5% de las primas).</p><p>(c) Primas de 760: ratio combinado = (536 + 224) / 760 = "
     "<b>100%</b>. El negocio técnico no gana nada y el beneficio cae a los 36 M€ de ingresos financieros (−53%). No hay que seguir la guerra de "
     "precios en toda la cartera: fijar precios por segmento de riesgo, recortar el ratio de gastos (distribución digital) y hacer del ratio "
     "combinado el indicador financiero clave.</p>"),
    ("Un banco minorista tiene 40.000 M€ en préstamos al 4,5% y 36.000 M€ en depósitos al 1,0%. Las comisiones aportan 400 M€, los seguros 80 M€ "
     "y el trading 80 M€. Los costes operativos son 1.000 M€ y las pérdidas crediticias, el 0,75% de los préstamos. (a) ¿Margen de intereses, mix "
     "de ingresos, ratio de eficiencia y beneficio antes de impuestos? (b) Tras las bajadas de tipos, los préstamos rinden un 3,8% y los depósitos "
     "cuestan un 0,7%: ¿cuál es el nuevo beneficio?",
     "<p>(a) Margen de intereses = 40.000 × 4,5% − 36.000 × 1,0% = 1.800 − 360 = <b>1.440 M€</b>. Ingresos = 1.440 + 400 + 80 + 80 = 2.000 M€: "
     "margen de intereses 72%, comisiones 20%, seguros 4%, trading 4%, cerca del 70/20/5/5 del autor. Ratio de eficiencia = 1.000 / 2.000 = "
     "<b>50%</b>. Pérdidas crediticias = 40.000 × 0,75% = 300 M€. Beneficio = 2.000 − 1.000 − 300 = <b>700 M€</b>.</p>"
     "<p>(b) Margen de intereses = 40.000 × 3,8% − 36.000 × 0,7% = 1.520 − 252 = 1.268 M€ (−172 M€). Beneficio = 700 − 172 = <b>528 M€</b> "
     "(−25%); el ratio de eficiencia sube a 1.000 / 1.828 = 54,7%. Respuestas: aumentar las comisiones (gestión de activos, seguros), recortar "
     "costes (oficinas, sistemas) o fusionarse para lograr sinergias de costes (7.5.1).</p>"),
    ("El pedido medio de una plataforma de reparto: cesta de 25 €, comisión del 30%, gastos de envío de 2,50 €. Por pedido paga 5,50 € al "
     "repartidor, 1,50 € en pagos y atención al cliente y 2,00 € en promociones. Sus costes fijos en el país son 30 M€ al año. (a) ¿Contribución "
     "por pedido y pedidos de punto muerto? (b) Una ley laboral sube el coste del repartidor un 20%. (c) ¿Y si la plataforma agrupa 1,25 pedidos "
     "por viaje?",
     "<p>(a) Ingreso por pedido = 25 × 30% + 2,50 = 10,00 €. Contribución = 10 − 5,50 − 1,50 − 2,00 = <b>1,00 €</b>. Punto muerto = 30 M€ / 1 € "
     "= <b>30 millones de pedidos al año</b> (unos 82.000 al día).</p><p>(b) Repartidor = 5,50 × 1,2 = 6,60 €; contribución = 10 − 6,60 − 1,50 "
     "− 2,00 = <b>−0,10 €</b>: cada pedido pierde dinero, y ningún volumen alcanza el punto muerto.</p><p>(c) Coste del repartidor por pedido = "
     "6,60 / 1,25 = 5,28 €; contribución = 10 − 5,28 − 1,50 − 2,00 = <b>1,22 €</b>. Agrupar pedidos, junto con menos promociones, restaura el "
     "modelo: la pregunta del talento (8.5.1) es también una pregunta de economía unitaria (5.5.1).</p>"),
    ("Supongamos que una bomba de calor de Termoibérica se vende a los instaladores a 4.000 €, que el coste variable es el 70% de ese precio y que "
     "la empresa vende 40.000 equipos al año. Los rivales asiáticos son un 20% más baratos. (a) ¿Cuál es la contribución hoy? (b) Si iguala el "
     "precio de los rivales, ¿cuántos equipos debe vender para obtener la misma contribución? (c) ¿Qué debería hacer en su lugar?",
     "<p>(a) Contribución por equipo = 4.000 × 30% = 1.200 €; total = 40.000 × 1.200 = <b>48 M€</b>.</p>"
     "<p>(b) Nuevo precio de 3.200 con el mismo coste variable de 2.800: contribución de 400 € por equipo. Equipos necesarios = 48 M€ / 400 € = "
     "<b>120.000</b>, el triple del volumen actual en un mercado en el que ya tiene el 23%. No es creíble.</p>"
     "<p>(c) No competir en precio. Diferenciarse con lo que los rivales no pueden copiar (la red de instaladores, la eficiencia para el clima "
     "local, el servicio y el plazo de entrega: VRIO, 4.3.1), proteger el margen de los instaladores con el programa de puntos y atacar el coste "
     "donde se pueda: las compras de compresores y una gama más sencilla solo donde el mercado la pida.</p>"),
    ("Un servicio regional de salud tiene 5.000 pacientes en lista de espera para operaciones de cadera y rodilla y un presupuesto de 9 M€ para el "
     "año. Sus propios quirófanos pueden hacer 3.000 operaciones adicionales en turnos de tarde a un coste marginal de 1.500 € cada una; las "
     "clínicas privadas cobran 2.000 € por operación con un contrato de pago por resultados. ¿Cómo debe vaciar la lista y con qué indicadores?",
     "<p>Primero, su propia capacidad, porque es más barata por operación: 3.000 × 1.500 = <b>4,5 M€</b>. Las otras 2.000 van a clínicas "
     "privadas: 2.000 × 2.000 = <b>4,0 M€</b>. Total, 8,5 M€, dentro de los 9 M€: la lista se vacía con <b>0,5 M€</b> de sobra (250 operaciones "
     "más a 2.000 €, o seguimiento posoperatorio).</p><p>Indicadores: días de espera (objetivo, por ejemplo, menos de 90), coste por operación, "
     "utilización de los quirófanos en el turno de tarde, y complicaciones y reingresos (el contrato de pago por resultados protege la calidad). "
     "El marco: objetivo → restricción de financiación → prestación (capacidad propia más una licitación) → resultado por euro.</p>"),
]

for _ch in CHAPTERS:
    for _st in _ch["steps"]:
        _st.update(BACKUP_A.get(_st["id"], {}))
        _st.update(BACKUP_B.get(_st["id"], {}))
