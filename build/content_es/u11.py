"""Unidad 11: industrias, qué mueve cada sector (de la hoja Industrias del autor más los sectores de los casos del curso)."""
from svg import Svg, text_width
import bilingual.u11 as B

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
    'La unidad 11 enseña cómo gana dinero cada sector, para leer los anexos con la cifra adecuada: factor de ocupación en aerolíneas, ratio combinado en seguros, utilización en plantas, precio frente a volumen en fabricantes industriales.',
    'Once sectores, de las aerolíneas a la construcción, cada uno primero como teoría sin empresa y después aplicado a los casos del curso.',
    'En el examen: nombra primero la fórmula de beneficio del sector y calcula después su KPI con los anexos.',
]

KEYWORDS = [
    ("Estructura de costes", "cómo se reparte el coste total entre fijo y variable; decide cuánto reacciona el beneficio al volumen."),
    ("Apalancamiento operativo", "con costes fijos altos, un pequeño cambio de volumen mueve mucho el beneficio (ver 5.3.1)."),
    ("Punto muerto (umbral de rentabilidad)", "el volumen, factor de ocupación o utilización con el que los ingresos cubren justo todos los costes."),
    ("Economía unitaria", "ingreso y coste de una unidad: un asiento, un paquete, un pedido, una póliza."),
    ("Indicador clave de rendimiento (KPI)", "la cifra que mejor sigue el motor del beneficio del sector: factor de ocupación, ratio combinado, comisión…"),
    ("Reparto del beneficio", "cómo se reparte el beneficio total de un sector entre los eslabones de su cadena de valor o sus líneas de producto."),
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


def mini_automotive():
    s = Svg(200, 110, "Reloj de arena: muchos proveedores arriba, pocos fabricantes en la cintura y muchos concesionarios y conductores abajo.")
    s.polygon([(14, 6), (186, 6), (112, 50), (112, 60), (186, 104), (14, 104), (88, 60), (88, 50)], fill="blue_s", stroke="blue")
    s.text(100, 15, "proveedores Tier 2 → Tier 1", size=9.5, bold=True)
    s.box(78, 45, 44, 20, "OEM", tone="solid_blue", size=9.5, bold=True, rx=4, pad=2)
    s.text(100, 97, "concesionarios → clientes", size=9.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ 7 farmacéutico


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
    s.text(x + 44, 183, "abandono", size=9.5, color="red", anchor="start", bold=True)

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
          ("KPI: pedidos, comisión,", "contribución por pedido, CAC/LTV")]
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
    s.box(1, 44, 46, 24, "usuarios", tone="blue", size=9.5, rx=5, pad=2)
    s.box(66, 42, 56, 28, "plataforma", tone="solid_orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(141, 44, 58, 24, "vendedores", tone="green", size=9.5, rx=5, pad=2)
    s.arrow(49, 56, 64, 56, color="blue", sw=1.2)
    s.arrow(124, 56, 139, 56, color="green", sw=1.2)
    s.path("M24,43 C24,16 170,16 170,43", color="purple", sw=1.2, dash="3 2", head="both")
    s.text(100, 16, "efectos de red", size=9, color="purple", bold=True)
    s.text(100, 88, "comisión en cada pedido", size=9.5, color="orange", bold=True)
    s.text(100, 102, "contenido: fijo, coste marginal cero", size=8.8, color="muted")
    return s.render()


# ------------------------------------------------------------------ 10 industrial


def mini_industrial():
    s = Svg(200, 110, "Fabricante, instalador, hogar: el instalador del medio elige la marca; el 92% de las ventas pasa por instaladores y distribuidores.")
    s.box(2, 44, 52, 28, "fabricante", tone="blue", size=9.5, rx=5, pad=2)
    s.box(74, 38, 58, 40, "instalador", tone="solid_orange", size=10, bold=True, rx=6, pad=2)
    s.box(152, 44, 46, 28, "hogar", tone="white", size=9.5, rx=5, pad=2)
    s.arrow(56, 58, 72, 58, color="fg", sw=1.2)
    s.arrow(134, 58, 150, 58, color="fg", sw=1.2)
    s.text(103, 28, "prescriptor: elige la marca", size=9.5, color="orange", bold=True)
    s.text(100, 96, "92% de las ventas por el canal", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 11 construcción y sector público


def mini_construction():
    s = Svg(200, 110, "Cascada: la promotora paga un precio fijo a la constructora, que paga a los subcontratistas al final; el riesgo baja por la cadena.")
    s.box(4, 4, 84, 20, "promotora", tone="solid_blue", size=9.5, bold=True, rx=5, pad=2)
    s.box(58, 44, 84, 20, "constructora", tone="orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(112, 84, 84, 20, "subcontratista", tone="grey", size=9.5, rx=5, pad=2)
    s.arrow(72, 26, 72, 42, color="fg", sw=1.2)
    s.text(66, 37, "precio fijo", size=9, anchor="end")
    s.arrow(126, 66, 126, 82, color="fg", sw=1.2)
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
        "<b>El KPI clave</b>: factor de ocupación, utilización, NIM y ratio de eficiencia, ratio combinado, margen de refino, utilización de planta, cartera de desarrollo, ventas por m², tasa de abandono, comisión.",
        "<b>La fuerza dominante</b>: quién se lleva el margen (los proveedores en aerolíneas, el Estado como comprador en farmacia, los clientes en distribución, los instaladores en B2B).",
        "<b>La tendencia que cambia las reglas del juego</b>: descarbonización, plataformas, competencia asiática, tipos de interés, regulación.",
    ],
    rule="Fórmula de ingresos → estructura de costes → un KPI → fuerza dominante → tendencia.",
)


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
            kp="Una aerolínea vende asientos en vuelos que salen llenos o no, y casi todo su coste queda comprometido al fijar la programación. El "
               "beneficio depende, por tanto, de cuántos asientos vende, el <b>factor de ocupación</b>, y a qué precio medio, el <b>ingreso por "
               "pasajero-km</b>, frente a lo que cuesta volar cada asiento, el <b>CASK</b> (coste por asiento-km). Su cociente, el <b>factor "
               "de ocupación de equilibrio</b>, es la cifra que dice si una aerolínea gana dinero.",
            rule="En una aerolínea, el factor de ocupación se compara con el de equilibrio, nunca se lee solo.",
            fig=fig_airlines(),
            ft="La economía de una aerolínea: yield, CASK y ocupación de equilibrio",
            side=["El yield (izquierda) y el CASK (derecha) se encuentran en un cociente: CASK / yield es la parte de los asientos que hay que vender "
                  "antes de ganar nada."],
            cap="La ecuación del beneficio de una aerolínea ilustrativa de corto radio con las cifras típicas del sector: de 100 asientos, 82,5 pagan "
                "los costes, 3,5 dan el beneficio y 14 vuelan vacíos.",
            pts=[
                ("Un asiento perecedero", "El producto es el asiento-kilómetro, un asiento volado un kilómetro, y no se puede almacenar: un asiento que "
                 "despega vacío es un ingreso perdido para siempre, mientras que el vuelo cuesta casi lo mismo lleno que medio vacío. Por eso las "
                 "aerolíneas gestionan ingresos en lugar de fijar un precio. La gestión de ingresos vende el mismo asiento barato "
                 "meses antes y caro en los últimos días, para llenar el avión a la tarifa media más alta posible. Todo negocio que vende capacidad "
                 "perecedera, de los hoteles a los trenes y las redes de reparto (11.2.1), funciona con la misma lógica."),
                ("Ingresos: yield y extras", "El ingreso es asientos × factor de ocupación × yield × distancia. El yield mezcla clases "
                 "de tarifa, del asiento más barato a business, con ingresos complementarios: equipaje, elección de asiento, embarque prioritario y "
                 "comida, más la carga en bodega y las millas vendidas a los emisores de tarjetas. Desagregar la tarifa permite a la aerolínea mostrar "
                 "un precio bajo en los comparadores, donde el cliente compara, y recuperar yield con extras que compra después, uno a uno. El ingreso "
                 "por asiento-km (RASK) es yield × factor de ocupación, y es la cifra que se enfrenta al CASK."),
                ("Costes: 70% comprometido antes de volar", "Cerca del 70% de los costes es fijo en cuanto se fija la programación: "
                 "arrendamiento o amortización de los aviones, tripulaciones, slots, sistemas, seguros y marketing. El 30% variable es combustible, "
                 "tasas de aeropuerto y de navegación, mantenimiento por hora de vuelo, catering, derechos de emisión de CO₂ y comisiones. Un reparto "
                 "así supone un apalancamiento operativo muy alto (5.3.1): un pasajero más en un vuelo programado es casi beneficio puro, y uno menos, "
                 "casi pérdida pura. El combustible, la mayor partida variable, se compra a precios mundiales, por lo que las aerolíneas lo cubren con "
                 "meses de antelación para ganar tiempo cuando el petróleo se dispara (PESTEL, 3.2.1)."),
                ("El factor de ocupación de equilibrio", "El CASK dividido por el yield es la parte de los asientos que hay que vender para cubrir todos "
                 "los costes, la forma que toma el punto muerto (5.2.1) en una aerolínea. Una aerolínea típica de corto radio con un CASK de 6,6 "
                 "céntimos y un yield de 8,0 céntimos necesita el 82,5% de sus asientos y vende el 86%, un colchón de 3,5 puntos: por eso los márgenes "
                 "netos son solo del 3–5% y unos pocos puntos de ocupación o de combustible deciden el año. Una ocupación alta no prueba nada por sí "
                 "sola, porque un avión lleno vendido con yields bajos puede perder dinero; la ocupación real se lee siempre frente a la de equilibrio."),
                ("Por qué el sector gana poco", "Las cinco fuerzas (3.3.1) explican los márgenes estrechos. Los proveedores son fuertes: dos fabricantes "
                 "de aviones, pocos fabricantes de motores, aeropuertos con slots escasos, combustible a precios mundiales y pilotos sindicados. La "
                 "rivalidad es intensa porque los asientos son idénticos, la capacidad llega en grandes saltos y las barreras de salida son altas, "
                 "mientras que el viajero de ocio compara tarifas y cambia sin coste, y el tren de alta velocidad sustituye al avión en las rutas cortas. "
                 "Una aerolínea gana por encima de la media solo con una diferencia estructural de costes, el modelo de bajo coste del liderazgo en "
                 "costes (6.1.1), o con posiciones que los rivales no pueden copiar, como los slots en aeropuertos saturados."),
            ],
            how=["En un caso de aerolínea, escribe primero la ecuación del beneficio: el factor de ocupación frente al de equilibrio, y después el "
                 "yield y el CASK por separado. Explica cada cambio por la partida que mueve (un shock del combustible sube el CASK, una guerra de "
                 "precios baja el yield), cuantifícalo con CASK / yield como en el ejemplo resuelto 1 y solo entonces nombra la estrategia: liderazgo "
                 "en costes (6.1.1) o una fusión por slots y red (7.5.1)."],
            case=dict(name="Ryanair", ctx=[
                "Ryanair es la mayor aerolínea de Europa por pasajeros, con unos 200 millones al año, y el ejemplo más claro del modelo de bajo coste. "
                "Desde principios de los años noventa vuela una flota construida casi entera sobre el Boeing 737, con una sola clase y tantos asientos "
                "como admite el avión. Hace las escalas en unos 25 minutos, vuela a aeropuertos secundarios y regionales que cobran menos y vende casi "
                "todos sus billetes en su propia web y su app. La tarifa es baja y todo lo demás se paga aparte: equipaje, embarque prioritario, asiento "
                "reservado, comida a bordo. En años normales su factor de ocupación supera el 90%, muy por encima del sector, y cubre la mayor parte de "
                "su combustible con un año o más de antelación. El caso gira en torno a una pregunta: cómo consigue una aerolínea márgenes varias veces "
                "superiores al 3–5% del sector. Los euros por asiento y por pasajero de las diapositivas están redondeados y son ilustrativos, del "
                "orden de magnitud de sus últimos resultados anuales."]),
            figs=[
                dict(case=True, t="Costes: Ryanair vuela cada asiento un 40% más barato que una de red", fig=B.air_cost("es"),
                     cap="El coste de un asiento en un vuelo de corto radio, una aerolínea de red frente a Ryanair, y las cuatro actividades en las "
                         "que se construye la diferencia (euros ilustrativos).",
                     side=["El combustible cuesta casi lo mismo por asiento a las dos; toda la diferencia está en actividades gestionadas para bajar "
                           "el coste: liderazgo en costes."]),
                dict(case=True, t="Ingresos: los extras suman un tercio a lo que paga el pasajero de Ryanair", fig=B.air_yield("es"),
                     cap="Ingreso medio por pasajero de Ryanair dividido en tarifa e ingresos complementarios (redondeado, ilustrativo).",
                     side=["La tarifa baja gana la comparación en los buscadores; los extras comprados después suben el yield sin tocar el precio "
                           "que el cliente compara."]),
                dict(case=True, t="Ocupación de equilibrio: Ryanair aguanta el combustible hasta +30%", fig=B.air_be("es"),
                     cap="Ocupación de equilibrio según sube el precio del combustible, para la aerolínea típica del marco y para Ryanair, frente a "
                         "la ocupación que vende cada una (ilustrativo).",
                     side=["Un bajo coste por asiento da un colchón de 12 puntos: el combustible tendría que subir un 30% para que Ryanair dejara "
                           "de ganar, frente al 17% de la típica."]),
            ],
            trap="No hay que juzgar una aerolínea solo por su factor de ocupación o por el crecimiento de sus ingresos: un avión lleno vendido con "
                 "yields bajos puede perder dinero. El factor de ocupación se compara siempre con el de equilibrio (CASK / yield).",
            sm=["Ocupación de equilibrio = CASK / yield (6,6 / 8,0 = 82,5%); un 70% de costes fijos deja a la aerolínea típica márgenes del 3–5%.",
                "Solo una diferencia estructural de costes paga más: Ryanair está en equilibrio cerca del 81% y vende cerca del 93%."],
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
            kp="La logística vende capacidad, camiones, aviones, hubs, almacenes y rutas de reparto, que cuesta casi lo mismo llena que medio vacía. "
               "Los operadores con activos propios tienen esa capacidad, con <b>cerca de un 70% de costes fijos</b>, así que su beneficio es la "
               "<b>utilización</b>; los transitarios sin activos se la compran y ganan un diferencial por organizar el flujo. En el recorrido de un "
               "paquete, el tramo más caro es la <b>última milla</b>, y la economía de todo el sector depende de lo llena y lo densa que funcione su red.",
            rule="En logística, lo primero es preguntar cómo de llenos van los activos.",
            fig=fig_logistics(),
            ft="El recorrido de un paquete: dónde está el coste de la entrega",
            side=["Las barras son la parte de cada etapa en el coste de un paquete entregado; debajo, las dos formas de ganar con ellas: tener la "
                  "capacidad u organizarla."],
            cap="Las cinco etapas del recorrido de un paquete con su parte típica del coste de la entrega (aproximada) y los dos modelos de negocio "
                "que ganan con ellas, dibujados sin ninguna empresa.",
            pts=[
                ("Vender capacidad", "Una empresa logística vende el movimiento y el almacenaje de mercancías: transporte por carretera, ferrocarril, "
                 "avión y barco, almacenaje, preparación de pedidos de comercio electrónico y devoluciones, despacho de aduanas y contratos completos "
                 "gestionados para un cargador (3PL). El ingreso es un precio por paquete, palé, contenedor o contrato por el volumen, pero el coste lo "
                 "fija la capacidad, que cuesta casi lo mismo llena que vacía. Como el asiento de una aerolínea (11.1.1), un hueco vacío en un camión o "
                 "en un hub se pierde para siempre, así que el negocio depende menos del precio que de llenar lo que ya está pagado."),
                ("Tener los activos u organizarlos", "Los operadores con activos propios, integradores, operadores postales y navieras, tienen flotas, "
                 "hubs y sistemas, y ganan precio × volumen con una red que solo es rentable cuando va llena. Los transitarios y brókers sin activos "
                 "casi no tienen nada: compran esa capacidad, añaden saber hacer en rutas y aduanas y ganan el diferencial entre lo que paga el cargador "
                 "y lo que cuesta la capacidad. Para un cargador, la misma decisión es fabricar o comprar (7.2.1): hacer la logística él mismo cuando la "
                 "actividad es específica de su promesa, crítica y bastante grande para llenar los activos, y comprarla a un tercero cuando es un "
                 "servicio indiferenciado."),
                ("Costes: la utilización es el beneficio", "Cerca del 70% de los costes de un operador con activos propios es fijo: "
                 "flota, hubs de clasificación, almacenes, sistemas de seguimiento y la mayor parte del personal; el 30% variable es combustible o "
                 "electricidad, peajes y embalaje. El coste por paquete es, por tanto, coste fijo / volumen + coste variable: un camión medio lleno "
                 "cuesta 0,7 / 0,5 + 0,3 = 1,70 por paquete frente a 1,08 al 90%, cerca de 1,6 veces más. Es apalancamiento operativo (5.3.1), y por eso "
                 "el sector vive de optimizar rutas, planificar cargas y concentrar volumen en sus hubs. La capacidad, además, crece a saltos: el "
                 "volumen que exige un hub nuevo o más furgonetas hace saltar los costes fijos, así que una bajada de precio para llenar capacidad se "
                 "comprueba con el punto muerto (5.2.1) a los dos lados del salto."),
                ("La última milla", "Llevar el paquete hasta la puerta se lleva cerca del 40–50% de su coste, porque cada parada sirve a una sola "
                 "dirección, el repartidor pierde tiempo entre puertas y un primer intento fallido obliga a un segundo viaje. Su coste por paquete baja "
                 "con la densidad, los paquetes que una ruta entrega por hora: más volumen por calle, pedidos agrupados, y taquillas y puntos de recogida "
                 "que convierten muchas puertas en una sola parada. Los KPI son las entregas por hora de ruta, la tasa de entrega al primer intento y el "
                 "coste por entrega; las tendencias, los volúmenes del comercio electrónico con devoluciones gratuitas, las furgonetas eléctricas para "
                 "las zonas de bajas emisiones y el coste creciente de los conductores."),
                ("Por qué los márgenes son estrechos", "Las cinco fuerzas (3.3.1) mantienen la logística como un sector de márgenes bajos. La rivalidad "
                 "es alta en el transporte por carretera, muy fragmentado, y en servicios que los cargadores ven como indiferenciados y compran por "
                 "licitación; los grandes cargadores tienen mucho poder, porque pueden cambiar de operador o internalizar el trabajo; los proveedores "
                 "pesan por el combustible y, cada vez más, por la escasez de conductores. Entrar es fácil con una furgoneta y muy difícil con una red "
                 "integrada de hubs, aviones, sistemas y licencias de aduanas, que es donde la escala protege a los líderes. Los sobresaltos se "
                 "propagan deprisa: un repunte del combustible o una ruta marítima cerrada (PESTEL, 3.2.1) mueven a la vez el coste de toda la red."),
            ],
            how=["En una pregunta de logística, averigua primero cómo de llenos van los activos y qué etapa concentra el coste, casi siempre la última "
                 "milla. Después decide fabricar o comprar con los costes de transacción (7.2.1), comprueba cualquier cambio de precio por volumen con "
                 "el punto muerto y el salto de los costes fijos (5.2.1) y usa la plantilla de operaciones (12.6.1) cuando la pregunta sea dónde poner "
                 "un almacén."],
            case=dict(name="la red de reparto de Amazon", ctx=[
                "Amazon empezó como un comercio en línea que entregaba sus paquetes a empresas de mensajería y al servicio postal. En la década de 2010, "
                "después de que esas empresas no pudieran con sus picos de volumen, empezó a construir su propia red: centros de distribución que "
                "almacenan, preparan y embalan, centros de clasificación, estaciones de reparto, remolques y aviones de carga propios (Amazon Air) y, "
                "desde 2018, un programa de empresas colaboradoras de reparto (Delivery Service Partners), pequeñas empresas independientes que conducen "
                "furgonetas con la marca de Amazon en rutas de Amazon. Añadió taquillas y puntos de recogida, encargó 100.000 furgonetas eléctricas a "
                "Rivian en 2019 y en 2023 dividió su red de Estados Unidos en regiones, para que más pedidos salgan de edificios cercanos, recorran menos "
                "kilómetros y se manipulen menos veces. Además vende esa red a los vendedores de su marketplace, que le pagan por almacenar y entregar "
                "sus productos (Fulfillment by Amazon). El caso gira en torno a dos preguntas de este capítulo: qué etapas del recorrido tener en propiedad "
                "y cómo abaratar la última milla. Los euros de las diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="Tener los activos: Amazon se quedó las etapas de su reparto, 2014–2023",
                     fig=B.lg_make("es"),
                     cap="Los pasos de Amazon hacia su propia red de reparto, año a año, y las etapas del recorrido de un paquete que hace tras cada "
                         "uno (los pesos del coste son los típicos del marco).",
                     side=["Amazon integró las etapas que fijan su promesa de entrega y que su volumen llena; mantiene flexibles a los conductores "
                           "con empresas colaboradoras y compra los picos."]),
                dict(case=True, t="La última milla: la densidad baja el coste de Amazon de 2,80 € a 1,30 €",
                     fig=B.lg_density("es"),
                     cap="Una ruta de reparto que cuesta 300 € al día más 0,30 € por paquete, con 120, 200 o 300 paquetes (ilustrativo).",
                     side=["La ruta del día es un coste fijo, así que el coste por paquete es cuestión de utilización: la red regional, el volumen por "
                           "calle y las taquillas llenan la ruta."]),
            ],
            trap="Un precio por paquete más bajo no siempre es una ganancia: si el volumen extra exige un hub nuevo o más furgonetas, los costes fijos "
                 "suben a saltos. Hay que comprobar la utilización antes y después de la decisión.",
            sm=["Logística con activos propios: cerca del 70% de costes fijos, así que beneficio = utilización (un camión medio lleno cuesta 1,6 veces "
                "más por paquete).",
                "La última milla es cerca del 45% del coste de la entrega y la decide la densidad; Amazon controla las etapas que fijan su promesa y "
                "las llena."],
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
            title="Diferencial, costes y riesgo: cómo gana su beneficio un banco",
            kp="Un banco toma prestado de los depositantes y presta a familias y empresas. Su ingreso principal es el <b>margen de intereses</b> "
               "(NII), el diferencial entre el tipo que cobra por los préstamos y el que paga por los depósitos, más las comisiones por servicios y "
               "pagos. El beneficio es lo que queda tras los costes operativos, medidos con el <b>ratio de eficiencia</b>, y tras los préstamos que "
               "nunca se devuelven, el <b>coste del riesgo</b>, y se juzga frente al capital que exigen los reguladores.",
            rule="Un banco es un diferencial, una base de costes y una cartera de riesgos: hay que cuantificar los tres.",
            fig=B.bk_frame("es"),
            ft="La economía de un banco: diferencial, 100 € de ingresos y tarjetas",
            side=["La cascada se lee de izquierda a derecha: los ingresos suben hasta 100 y los costes (ratio de eficiencia del 50%) y las "
                  "pérdidas crediticias los bajan a 35."],
            cap="Arriba: el diferencial entre el tipo de los depósitos y el de los préstamos se convierte en margen de intereses. Abajo a la izquierda: "
                "100 € de ingresos de un banco minorista típico, hasta el beneficio. Abajo a la derecha: los pagos, un negocio de comisiones que se "
                "reparten los bancos y las redes de tarjetas.",
            pts=[
                ("El diferencial: el margen de intereses", "Los depósitos son la materia prima del banco y su financiación más barata. El margen de "
                 "intereses es préstamos × tipo de los préstamos − depósitos × tipo de los depósitos, y su relación con los activos, el NIM, es el primer "
                 "KPI. En un banco minorista típico supone cerca del 70% de los ingresos, así que el beneficio sigue el ciclo de tipos de interés: cuando "
                 "los bancos centrales suben los tipos, los préstamos, muchos de ellos a tipo variable, se revisan antes que los depósitos y el margen "
                 "de intereses se dispara; cuando los bajan, el diferencial vuelve a estrecharse. Prestar más de lo que el banco capta en depósitos le "
                 "obliga a financiarse en los mercados mayoristas a tipos más altos; por eso la ratio de préstamos sobre depósitos importa tanto como "
                 "el crecimiento del crédito."),
                ("Comisiones y pagos", "El resto de los ingresos son comisiones: tarjetas, cuentas, transferencias, gestión de activos y seguros "
                 "vendidos en las oficinas. Las comisiones no dependen de los tipos, así que amortiguan el ciclo, y los bancos universales obtienen de "
                 "ellas la mayor parte de sus ingresos con la gestión de patrimonios, el trading y la banca de inversión. Los pagos son un negocio "
                 "propio: las redes de tarjetas no prestan nada y cobran una pequeña comisión por cada operación, volumen × comisión, la "
                 "misma fórmula que una plataforma (8.2.1), que comparten con los bancos del comercio y del titular de la tarjeta (en la UE, la tasa de "
                 "intercambio de las tarjetas de consumo está limitada al 0,2% en débito y al 0,3% en crédito)."),
                ("El ratio de eficiencia", "Los costes operativos sobre los ingresos, el ratio de eficiencia, miden la eficiencia: cerca del 50% en un "
                 "banco minorista típico, y cuanto más bajo, mejor. Entre el 45% y el 60% de los costes de un banco es fijo, oficinas, plantilla, "
                 "sistemas, cumplimiento normativo y seguridad, así que el ratio mejora deprisa con la escala y con canales que cuestan menos por "
                 "cliente, y empeora en cuanto caen los ingresos. Ese apalancamiento operativo (5.3.1) explica las dos palancas de costes del sector: "
                 "cerrar oficinas a medida que los clientes pasan a la app, y las fusiones, cuyas sinergias principales son cerrar oficinas duplicadas "
                 "y unir los sistemas (7.5.1)."),
                ("El coste del riesgo y el capital", "Algunos préstamos nunca se devuelven, y las provisiones que se dotan para ellos, el coste del "
                 "riesgo, son un coste como cualquier otro, medido como porcentaje de los préstamos. Un diferencial más amplio suele pagar prestatarios "
                 "más arriesgados, así que el margen de intereses y las pérdidas crediticias se leen juntos: un mercado con márgenes altos y mucha "
                 "morosidad puede ganar menos que uno con márgenes estrechos y préstamos seguros. Como un banco presta muchas veces sus fondos propios, "
                 "los reguladores exigen un capital mínimo (la ratio CET1), y el resultado se juzga por la rentabilidad sobre recursos propios frente "
                 "al coste de esos recursos (5.6.1), no solo por el beneficio."),
                ("Las fuerzas sobre un banco", "La rivalidad es alta en hipotecas y depósitos, productos que el cliente compara por precio y puede "
                 "cambiar desde una app; es menor en la gestión de patrimonios y la banca de empresas. A un banco completo lo protegen de la entrada la "
                 "licencia, el capital y la confianza que necesita, pero las fintechs entran desagregando una pieza rentable, los pagos, el cambio de "
                 "divisas o el crédito al consumo, mientras que las carteras digitales de las grandes tecnológicas y el «compra ahora, paga después» se "
                 "quedan con la relación de pago. El banco central fija el coste del dinero para todos (PESTEL, 3.2.1), así que una bajada de tipos "
                 "aprieta a la vez a todos los bancos y los empuja hacia las comisiones, los costes o las fusiones."),
            ],
            how=["En un caso de banca, construye el beneficio por partes: el margen de intereses a partir de préstamos, depósitos y sus tipos, más las "
                 "comisiones, menos los costes operativos (ratio de eficiencia) y las pérdidas crediticias (coste del riesgo). Cuantifica cualquier "
                 "shock con esa cascada, como hace el ejemplo resuelto 3 con una bajada de tipos, y solo entonces elige la palanca: comisiones "
                 "(plantilla de crecimiento, 12.4.1), costes (rentabilidad, 12.3.1) o una fusión por sinergias de costes (7.5.1, plantilla 12.2.1)."],
            case=dict(name="BBVA", ctx=[
                "BBVA es el segundo banco español por activos y uno de los bancos españoles más internacionales. BBVA México, el mayor banco de México, "
                "es su principal fuente de beneficio, y además tiene Garanti BBVA en Turquía y bancos en varios países de Sudamérica. Fue uno de los "
                "primeros grandes bancos europeos en apostar por la banca digital, y hoy la mayor parte de sus ventas minoristas llega por la app y la "
                "web, lo que mantiene su ratio de eficiencia en torno al 40%, muy por debajo del de un banco minorista típico (aproximado). En 2023 y "
                "2024 obtuvo beneficios récord, porque las subidas de tipos del Banco Central Europeo ampliaron el diferencial de los préstamos en "
                "España, muchos de ellos ligados al euríbor; las bajadas que empezaron en 2024 vuelven a estrecharlo. El caso gira en torno a cómo el "
                "mismo banco gana de forma tan distinta en España y en México. Las cifras de las diapositivas están redondeadas o son ilustrativas: "
                "pesos aproximados de sus últimos resultados, la cartera del ejemplo resuelto 3 para la bajada de tipos y cifras por préstamo que solo "
                "muestran la dirección de los datos públicos."]),
            figs=[
                dict(case=True, t="El diferencial: las bajadas del BCE restan un cuarto del beneficio",
                     fig=B.bk_rates("es"),
                     cap="El ejemplo resuelto 3 como cartera española ilustrativa: los préstamos pasan del 4,5% al 3,8% y los depósitos del 1,0% al "
                         "0,7%, con los mismos costes y pérdidas crediticias.",
                     side=["Los préstamos bajan más que los depósitos, cuyo tipo ya era bajo: el diferencial que disparó los beneficios en España en "
                           "2023–2024 se estrecha al bajar los tipos."]),
                dict(case=True, t="Ratio de eficiencia: BBVA gasta unos 40 de cada 100 € de ingresos, no 50",
                     fig=B.bk_hundred("es"),
                     cap="El ratio de eficiencia de BBVA frente al del banco minorista típico, y las tres cosas que lo mantienen bajo (aproximado, "
                         "redondeado de sus últimos resultados).",
                     side=["El ratio baja si bajan los costes o suben los ingresos: la app recorta lo primero y México sube lo segundo; diez puntos "
                           "menos son 10 € más de beneficio por cada 100 €."]),
                dict(case=True, t="Coste del riesgo: el gran diferencial de México paga diez veces más impagos",
                     fig=B.bk_mexico("es"),
                     cap="Lo que rinden 100 € de préstamos en un año en España y en México, y qué pagan los intereses (ilustrativo; la dirección sigue "
                         "los datos públicos de BBVA).",
                     side=["El margen de intereses es 2,7 veces mayor en México, pero el beneficio solo 1,5 veces: un diferencial amplio es sobre todo "
                           "el precio de prestatarios más arriesgados."]),
            ],
            trap="Los depósitos no son un coste de las ventas: son la materia prima del banco y su financiación más barata. Y un diferencial amplio no "
                 "hace mejor a un banco por sí solo: se lee junto al coste del riesgo que paga.",
            sm=["Beneficio de un banco = margen de intereses (diferencial) + comisiones − costes operativos (ratio de eficiencia) − pérdidas "
                "crediticias (coste del riesgo), frente al capital.",
                "Los tipos mueven el margen de intereses y lo digital baja los costes: el ratio de eficiencia de BBVA ronda el 40% frente al 50% "
                "típico, y su diferencial en México paga su riesgo."],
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
               "adelantado</b> y la aseguradora paga los siniestros meses o décadas después, invirtiendo mientras tanto el dinero: el <b>float</b>. "
               "Gana dos veces: con el negocio técnico, cuando el <b>ratio combinado</b> (siniestros más gastos sobre primas) se queda por debajo del "
               "100%, y con los ingresos financieros del float.",
            rule="Una aseguradora se lee primero por su ratio combinado y después por sus ingresos financieros.",
            fig=fig_insurance(),
            ft="La economía de una aseguradora: el float y el ratio combinado",
            side=["Las primas entran primero y los siniestros salen después, en un año o en décadas, mientras el float se invierte. De 100 € de prima, "
                  "95 pagan siniestros y costes."],
            cap="Izquierda: el ciclo productivo invertido del seguro. Derecha: a dónde van 100 € de prima en una aseguradora de no vida típica, con un "
                "ratio combinado del 95%, más los ingresos financieros del float.",
            pts=[
                ("Cobra primero, paga después", "Una aseguradora vende una promesa: cobra hoy la prima y paga un siniestro solo si ocurre el hecho "
                 "asegurado, y cuando ocurre. Agrupar miles de riesgos parecidos hace previsible el total de los siniestros aunque cada uno no lo sea: es "
                 "la ley de los grandes números sobre la que descansa el negocio. Esto invierte el ciclo productivo de la mayoría de los sectores, donde "
                 "los costes llegan antes que los ingresos: aquí el ingreso llega primero y el coste solo se conoce después, en uno o dos años en los "
                 "ramos de cola corta como autos y hogar, y durante décadas en los de cola larga como la responsabilidad civil o vida."),
                ("Precio del riesgo: la siniestralidad", "La prima se fija con el coste esperado de los siniestros, estimado con tablas de riesgo y "
                 "siniestralidades pasadas, más los costes y un margen. La siniestralidad, siniestros sobre primas, es el núcleo del negocio, y falla de "
                 "formas previsibles: una inflación de los costes de reparación o médicos que el precio anterior no preveía, catástrofes que el cambio "
                 "climático hace más frecuentes y la selección adversa, cuando los peores riesgos son los compradores más interesados. El reaseguro "
                 "traslada parte de los grandes riesgos a otras aseguradoras, a un precio que sube después de los años malos."),
                ("Costes de funcionamiento y distribución", "Los costes de funcionamiento sobre las primas forman el ratio de gastos. Entre el 55% y el "
                 "70% son fijos, plantilla, peritos, sistemas y centros de llamadas, así que la escala baja el ratio; la parte variable es sobre todo la "
                 "comisión de quien vende la póliza. La distribución decide quién tiene al cliente: agentes exclusivos y oficinas propias, corredores, "
                 "oficinas bancarias (bancaseguros) o venta directa en línea, cada uno con un coste distinto y un control distinto de las renovaciones. "
                 "Como las normas, los canales y el coste de los siniestros cambian de un país a otro, el seguro es un negocio multidoméstico de manual "
                 "(9.2.1), en el que se suele entrar comprando una aseguradora local o aliándose con un banco (9.3.1)."),
                ("El ratio combinado y el float", "El ratio combinado suma la siniestralidad y el ratio de gastos: por debajo del 100%, la aseguradora "
                 "gana con el negocio técnico; por encima, los siniestros y los costes superan a las primas. Además, el float genera ingresos "
                 "financieros hasta que se pagan los siniestros; por eso las aseguradoras de cola larga pueden vivir con un ratio combinado algo "
                 "superior al 100% y por eso los tipos de interés más altos elevan sus beneficios. Los dos resultados se separan, porque el negocio "
                 "técnico se juzga solo por el ratio combinado. Los reguladores exigen capital para cubrir los siniestros futuros (Solvencia II en la "
                 "UE), y la rentabilidad se juzga frente a él."),
                ("El peligro de las guerras de precios", "La rivalidad es alta en autos y hogar, ramos que se renuevan cada año y que el "
                 "cliente compara en los comparadores; es menor en los riesgos empresariales complejos. Como los siniestros se conocen después, una "
                 "aseguradora que baja precios parece rentable durante un año y lo paga cuando llegan los siniestros. El poder también está en quien "
                 "controla la distribución, agentes, corredores y bancos, y en los talleres y hospitales que fijan el coste de los siniestros, mientras "
                 "que entrar exige capital, licencias y confianza, así que las insurtech suelen entrar en un nicho con el respaldo de una aseguradora "
                 "establecida. Por eso el ratio combinado es el primer KPI financiero del cuadro de mando integral de una "
                 "aseguradora (10.7.1)."),
            ],
            how=["En un caso de seguros, separa el resultado en sus dos motores: el negocio técnico, que se juzga por el ratio combinado "
                 "(siniestralidad + ratio de gastos), y los ingresos financieros del float. Cuantifica cualquier shock primero sobre el ratio combinado, "
                 "como hace el ejemplo resuelto 2 con una guerra de precios; en una pregunta internacional, trata el seguro como multidoméstico (9.2.1) "
                 "y elige el modo de entrada y los controles país por país (9.3.1, 10.7.1)."],
            case=dict(name="Mapfre", ctx=[
                "Mapfre es la mayor aseguradora de España y líder en seguros de autos y de hogar, y es el caso del curso para la estrategia en "
                "Latinoamérica (módulo 10). En España vende a través de su propia red de oficinas y agentes y de alianzas con bancos (bancaseguros), y "
                "en línea a través de Verti, su aseguradora directa; MAPFRE RE es su filial de reaseguro. Latinoamérica, con Brasil y México entre sus "
                "mayores mercados, aporta una parte importante de sus primas, y cada país tiene su propio supervisor, sus normas de capital, sus "
                "canales de distribución y su coste de los siniestros. En 2022–2023 la inflación de los costes de reparación disparó los siniestros de "
                "autos en todas las aseguradoras españolas, que subieron sus precios, mientras los tipos de interés más altos elevaban sus ingresos "
                "financieros. El caso gira en torno a cómo mantiene una aseguradora el ratio combinado por debajo del 100% en mercados muy distintos. "
                "Las diapositivas usan las cifras del ejemplo resuelto 2 como cartera de no vida ilustrativa de Mapfre en un país."]),
            figs=[
                dict(case=True, t="Precio del riesgo: la inflación lleva al 100% hasta que suben las primas",
                     fig=B.ins_ratio("es"),
                     cap="La cartera del ejemplo resuelto 2 como cartera ilustrativa de Mapfre, trimestre a trimestre: los siniestros suben un 8% en "
                         "un año, las primas solo se revisan al renovar y después suben un 6%.",
                     side=["Los siniestros suben primero y las primas al renovar: en ese retraso la siniestralidad se come los 5 puntos de margen, "
                           "como en el seguro de autos en 2022–2023."]),
                dict(case=True, t="El float: el 4% de los ingresos de la cartera pero el 47% de su beneficio",
                     fig=B.ins_float("es"),
                     cap="Los ingresos y el beneficio de la misma cartera ilustrativa, separados en negocio técnico e ingresos financieros de un float "
                         "de 1.200 M€ que rinde un 3%.",
                     side=["Hay que separar los dos motores: los tipos más altos elevaron los ingresos del float desde 2022, pero no hacen aceptable "
                           "una pérdida técnica."]),
                dict(case=True, t="Guerra de precios: primas −5% llevan el ratio combinado del 95% al 100%",
                     fig=B.ins_war("es"),
                     cap="El ejemplo resuelto 2 (c): un rival obliga a bajar las primas un 5% con los mismos siniestros y costes (ilustrativo).",
                     side=["Autos y hogar se renuevan cada año y se comparan por precio; la respuesta es tarifar por riesgo y bajar el ratio de gastos, "
                           "no seguir el recorte."]),
            ],
            trap="Un ratio combinado por encima del 100% no siempre significa pérdidas: las aseguradoras de cola larga pueden vivir de los ingresos "
                 "financieros. Pero en el examen, un ratio combinado al alza es la primera señal de alarma, y los ingresos financieros no se cuentan "
                 "dentro del resultado técnico.",
            sm=["Ratio combinado = siniestralidad + ratio de gastos (67 + 28 = 95%): por debajo del 100%, la aseguradora gana con el negocio técnico, "
                "más los ingresos del float.",
                "El seguro es multidoméstico: Mapfre se adapta país por país y controla cada uno con su ratio combinado."],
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
            kp="El petróleo y el gas no son un negocio sino tres, cada uno con su fórmula de beneficio. El <b>upstream</b> (exploración y producción) "
               "encuentra y extrae el crudo y gana su precio menos sus costes, el <b>midstream</b> (transporte) lo mueve y lo almacena a cambio de una "
               "tarifa, y el <b>downstream</b> (refino y venta) lo refina y lo vende con un margen sobre el crudo que compra; la electricidad tiene su "
               "propia cadena de generación, redes reguladas y comercialización. Todo análisis empieza por el segmento, porque el mismo shock de precio "
               "ayuda a uno y perjudica a otro.",
            rule="En energía, primero se nombra el segmento: precio, tarifa o margen.",
            fig=B.nrg_frame("es"),
            ft="Petróleo y gas: tres segmentos, tres fórmulas de beneficio",
            side=["Cada columna es un negocio con su fórmula y su propia reacción a un ciclo de precios; debajo, los costes de una refinería y la "
                  "cadena eléctrica."],
            cap="Los tres segmentos del petróleo y el gas con su fórmula de beneficio, cómo se mueve el beneficio a lo largo de un ciclo de precios y "
                "sus KPI; debajo, la estructura de costes típica de una refinería y la cadena eléctrica, de la generación a la comercialización. La "
                "transición energética los transforma todos.",
            pts=[
                ("Tres negocios, tres fórmulas", "El upstream gana (precio del crudo − coste de extracción) × barriles, menos la amortización de la "
                 "inversión que encontró y desarrolló el yacimiento; el midstream gana una tarifa × el volumen que transporta o almacena; el downstream "
                 "gana el margen de refino, el diferencial de los productos sobre el crudo, × los barriles que procesa, más el margen del carburante "
                 "en sus estaciones de servicio. Las fórmulas explican por qué un mismo shock del petróleo tiene efectos opuestos: sube al instante el "
                 "beneficio del upstream, apenas toca un oleoducto y puede estrechar el de un refinador cuyo crudo sube más deprisa que sus productos. "
                 "Un grupo integrado tiene varios segmentos que se compensan en parte, y esa es una de las razones para integrarse verticalmente "
                 "(7.2.1)."),
                ("Upstream: una apuesta al precio", "El upstream es precio-aceptante: el crudo y el gas se venden a precios mundiales, así que sus únicas "
                 "palancas son el coste y el volumen. Casi todo su dinero se gasta antes del primer barril, en sísmica, pozos secos, perforación y "
                 "plataformas, y esa inversión es un coste hundido. De ahí salen dos precios de equilibrio. El de caja, el coste de extracción, es el "
                 "precio por debajo del cual conviene cerrar el pozo; el de ciclo completo, extracción más inversión por barril, es el precio por "
                 "debajo del cual no debe aprobarse ningún yacimiento nuevo. Entre los dos, el yacimiento sigue bombeando pero no recupera nada de su "
                 "capital. Los yacimientos nuevos se juzgan con el VAN en varios escenarios de precio (5.4.1), y la tasa de reposición de reservas "
                 "dice si la empresa vive de su pasado."),
                ("Midstream y redes: se cobra la capacidad", "Oleoductos, gasoductos, terminales de almacenamiento y redes eléctricas son "
                 "infraestructuras con costes fijos muy altos, vidas largas y la economía de un monopolio natural, así que se pagan con tarifas: una "
                 "rentabilidad regulada sobre la base de activos o contratos largos take-or-pay que pagan se use o no la capacidad. Ganan por volumen y "
                 "por las reglas, no por el precio de la materia prima, lo que les da flujos de caja estables y poco riesgo. Su exposición es política "
                 "y legal (PESTEL, 3.2.1): un regulador que recorta la rentabilidad reconocida recorta su beneficio directamente."),
                ("Downstream: el margen de refino", "El crudo supone cerca del 85% de los costes de un refinador, así que ingresos y costes se mueven "
                 "con el precio del petróleo y el negocio vive del diferencial entre ambos. Ese margen de refino lo fija la oferta y la demanda de "
                 "productos, gasóleo, gasolina y queroseno, no el precio del crudo: se hunde cuando cae la demanda y se dispara cuando faltan productos. "
                 "Casi todos los demás costes son fijos, de modo que cada dólar más de margen por barril va casi entero al beneficio a lo largo de "
                 "cientos de miles de barriles al día: apalancamiento operativo (5.3.1) sobre el margen y no sobre el volumen. La utilización y la "
                 "complejidad, la capacidad de convertir crudo más barato en productos más valiosos, deciden qué refinerías ganan más."),
                ("Fuerzas y transición", "Los productores son precio-aceptantes en un mercado de materias primas, así que compiten en coste y no en "
                 "precio; los dueños del recurso, gobiernos anfitriones y petroleras nacionales, tienen un fuerte poder como proveedores, y miles de "
                 "millones de capital con plazos de recuperación de décadas frenan a los entrantes. La amenaza a largo plazo son los sustitutivos "
                 "(3.3.1): las renovables, el coche eléctrico y las bombas de calor recortan la demanda de petróleo, y el precio del carbono en la UE "
                 "encarece cada barril que se quema. Por eso los casos de energía son casos de cartera: el refino y el upstream como vacas lecheras que "
                 "financian dilemas renovables (BCG, 4.5.1), la diversificación relacionada hacia la electricidad (7.3.1) y la presión ASG sobre todo "
                 "el grupo (8.3.1)."),
            ],
            how=["En un caso de energía, nombra primero el segmento y escribe su fórmula: precio, tarifa o margen. Después mueve la variable que da el "
                 "caso (un shock del crudo, un vaivén del margen de refino, un recorte de la rentabilidad regulada), cuantifícala con el equilibrio del "
                 "segmento o con margen × volumen procesado y solo entonces habla de la cartera y de la transición (BCG, 4.5.1; diversificación, "
                 "7.3.1; ASG, 8.3.1)."],
            case=dict(name="Repsol", ctx=[
                "Repsol es el mayor grupo de petróleo y gas de España, y un grupo integrado. Produce petróleo y gas en varios países, opera cinco "
                "refinerías en España (Cartagena, A Coruña, Bilbao a través de Petronor, Puertollano y Tarragona) con cerca de 0,9 millones de "
                "barriles al día de capacidad y vende carburante a través de una de las mayores redes de estaciones de servicio del país. En 2019 fue "
                "la primera petrolera en comprometerse a cero emisiones netas en 2050, y desde entonces ha hecho crecer su generación renovable, su "
                "comercialización de electricidad y gas y sus combustibles renovables, que empezó a producir a partir de residuos en Cartagena. En "
                "2022 vendió el 25% de su negocio de upstream al fondo estadounidense EIG, y ese mismo año los márgenes de refino se dispararon cuando "
                "la invasión de Ucrania dejó a Europa sin gasóleo suficiente; España respondió con un gravamen temporal sobre las empresas energéticas. "
                "El caso gira en torno a cómo paga su transición un grupo con tres fórmulas de beneficio. Los dólares por barril de las diapositivas "
                "son ilustrativos, salvo los márgenes de refino, que son aproximados."]),
            figs=[
                dict(case=True, t="Tres fórmulas: el barril deja 30 $ en upstream, 8 $ en refino, 3 $ en venta",
                     fig=B.nrg_barrel("es"),
                     cap="Un barril por la cadena de Repsol con el crudo a 80 $: lo que cada segmento paga, gasta y se queda (dólares por barril, "
                         "ilustrativo).",
                     side=["Por barril el upstream gana más, pero es el único expuesto al precio del crudo; el refino gana un diferencial y las "
                           "estaciones céntimos por litro con volumen."]),
                dict(case=True, t="Downstream: el margen de refino de Repsol saltó de 2 $ a 15 $ en 2022",
                     fig=B.nrg_margin("es"),
                     cap="Indicador de margen de refino de Repsol en España (aproximado) y lo que vale cada dólar de margen en sus refinerías (cuenta "
                         "ilustrativa).",
                     side=["El precio del crudo se traslada; el margen lo fija la escasez de productos, y con 0,9 M de barriles al día cada dólar vale "
                           "unos 300 M$ al año."]),
                dict(case=True, t="Upstream: bombear compensa sobre 25 $; invertir, solo sobre 50 $",
                     fig=B.nrg_field("es"),
                     cap="Beneficio por barril de un yacimiento ilustrativo según el precio del crudo: el equilibrio de caja decide si se bombea, el de "
                         "ciclo completo si se invierte.",
                     side=["La inversión hundida solo decide si se vuelve a invertir, no si se sigue bombeando; vender el 25% del upstream a EIG "
                           "repartió ese riesgo de capital."]),
            ],
            trap="No hay que tratar la energía como un solo sector: una subida del petróleo ayuda al upstream, puede estrechar el margen de los "
                 "refinadores y deja los oleoductos casi intactos. Primero se nombra el segmento; después, la fuerza o la tendencia.",
            sm=["Upstream = (precio − coste de extracción) × barriles; midstream = tarifa × volumen; downstream = margen de refino × volumen procesado.",
                "Repsol: 0,9 M de barriles al día, así que 1 $ de margen de refino ≈ 300 M$ al año; un yacimiento bombea sobre su coste de caja e "
                "invierte sobre el de ciclo completo."],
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
            kp="Un fabricante (OEM) diseña, monta y pone su marca a vehículos hechos sobre todo con sistemas comprados a proveedores <b>Tier 1</b> "
               "(de primer nivel), que a su vez compran piezas y materiales a los <b>Tier 2</b>. Las plantas, la I+D y cada modelo nuevo son enormes "
               "inversiones fijas, el 50–60% de los costes, así que <b>el volumen y la utilización de las plantas</b> deciden si el margen de cada "
               "coche se convierte en beneficio, mientras que los recambios, el taller y la financiación ganan mucho más por euro que el propio coche.",
            rule="En automoción, hay que seguir la utilización de la planta y el beneficio después de la venta.",
            fig=B.au_frame("es"),
            ft="El reloj de arena del automóvil y el beneficio por cada 100 €",
            side=["A la izquierda, quién vende a quién y qué vuelve; a la derecha, dónde está el beneficio: el coche nuevo aporta el 75% de los "
                  "ingresos y menos de la mitad del beneficio."],
            cap="El reloj de arena del sector, un reparto del beneficio ilustrativo por cada 100 € de ingresos y el reparto típico entre "
                "costes fijos y variables, sin ninguna empresa.",
            pts=[
                ("Un sector en reloj de arena", "Muchos proveedores Tier 2 de acero, química y chips venden a menos proveedores Tier 1 de sistemas "
                 "completos, frenos, asientos y electrónica, que venden a un puñado de fabricantes; debajo están muchos concesionarios y millones de "
                 "conductores y flotas. El fabricante se queda el diseño, el montaje final y la marca, y compra la mayor parte del valor del coche, así "
                 "que su poder de compra y su relación con los proveedores pesan mucho en su posición de costes. El poder en la cadena se desplaza: la "
                 "escasez de chips de 2021–2022 paró plantas y mostró la fuerza de un proveedor concentrado (cinco fuerzas, 3.3.1), y la batería da a "
                 "los fabricantes de celdas la misma palanca."),
                ("El volumen paga planta y plataforma", "Desarrollar un modelo, equipar una planta y cumplir las normas de seguridad y emisiones "
                 "cuesta miles de millones antes de la primera venta, así que el 50–60% de los costes es fijo y el coste por coche cae con fuerza con "
                 "el volumen: economías de escala (6.2.1) en estado puro. Los fabricantes persiguen esa escala compartiendo plataformas, suelos, ejes, "
                 "motores y electrónica comunes entre modelos y marcas, para repartir una sola factura de desarrollo entre millones de coches; por eso "
                 "también el sector se concentra y se alía (7.4.1, 7.5.1). El precio de la escala es la rigidez: una plataforma o una planta pensada "
                 "para una tecnología cuesta mucho reconvertirla a la siguiente."),
                ("La utilización de planta fija el margen", "Una planta de coches suele alcanzar el punto muerto hacia el 75–80% de su capacidad. "
                 "Por debajo, sus costes fijos se reparten entre demasiados pocos coches, y cada coche que falta para el punto muerto cuesta toda su "
                 "contribución: el apalancamiento operativo (5.3.1) funciona en los dos sentidos. Las barreras de salida son altas, porque las plantas "
                 "emplean a miles de personas, sindicatos y gobiernos se resisten a los cierres y la maquinaria es específica, así que la capacidad "
                 "sobrevive a la demanda y el sector arrastra un exceso de capacidad crónico. Las respuestas son las del punto muerto (5.2.1) y la "
                 "reestructuración (7.6.1): ganar volumen, compartir la planta con otros modelos o socios, o recortar capacidad para que la demanda que "
                 "queda la llene."),
                ("El beneficio después de la venta", "Cada coche vendido abre diez años o más de recambios, reparaciones y mantenimiento, y a menudo un "
                 "préstamo o un leasing a través del banco del propio fabricante. Estas fuentes ganan márgenes de cerca del 15%, frente a unos pocos "
                 "puntos en el coche nuevo, así que en el reparto ilustrativo el coche nuevo aporta el 75% de los ingresos pero menos de la mitad del "
                 "beneficio. Los concesionarios, franquiciados o pagados con una comisión en el nuevo modelo de agencia, son dueños de la relación que "
                 "alimenta esa bolsa. El coche eléctrico necesita menos mantenimiento, lo que la encoge, mientras que el software conectado abre otra "
                 "de actualizaciones y suscripciones."),
                ("Fuerzas y giro eléctrico", "La rivalidad es alta, con exceso de capacidad, promociones y barreras de salida altas, y los compradores "
                 "comparan y negocian en el concesionario o compran por flotas. La electrificación baja la barrera de entrada, porque un coche "
                 "eléctrico tiene menos piezas y ningún motor de combustión que dominar, y los entrantes con baterías más baratas presionan el precio. "
                 "La batería, una parte grande del coste de un eléctrico, se convierte en una decisión de fabricar o comprar (integración vertical, "
                 "7.2.1) que a menudo se resuelve con empresas mixtas (7.4.1). Por qué una región gana en coches es una pregunta del "
                 "Diamante (3.4.1): parques de proveedores, mano de obra cualificada, compradores exigentes y rivalidad alrededor de las plantas."),
            ],
            how=["En un caso de automoción, empieza por la planta y la plataforma: la utilización frente al punto muerto y el volumen entre el que se "
                 "reparte el desarrollo. Después mira lo que pasa tras la venta, el reparto del beneficio de recambios, taller y financiación, y solo "
                 "entonces la estrategia: fabricar o comprar baterías (7.2.1), alianzas (7.4.1), reestructurar una planta infrautilizada (7.6.1) o el "
                 "clúster regional (3.4.1)."],
            case=dict(name="Grupo Volkswagen", ctx=[
                "El grupo Volkswagen es el mayor fabricante de coches de Europa, con marcas que van de Skoda, SEAT y Cupra a Volkswagen, Audi y "
                "Porsche. Desde 2012 hace la mayoría de sus compactos y berlinas medias sobre una plataforma común, la MQB, de modo que un Volkswagen "
                "Golf, un Audi A3, un SEAT León y un Skoda Octavia comparten el suelo y buena parte de lo que va debajo; la planta de SEAT en Martorell, "
                "cerca de Barcelona, fabrica sobre ella el León y el Cupra Formentor. Volkswagen Financial Services financia y alquila una parte grande "
                "de los coches que vende el grupo. El giro eléctrico ha puesto a prueba su escala: en China, donde fue durante años líder del mercado, "
                "ha perdido terreno frente a marcas eléctricas locales más baratas; fabrica sus propias celdas de batería a través de PowerCo, con una "
                "planta en Sagunto (Valencia); y en diciembre de 2024 acordó con sus sindicatos alemanes recortar unos 35.000 empleos hasta 2030 y "
                "reducir la capacidad de sus plantas en Alemania. El caso gira en torno a cómo se ajusta un fabricante cuyo beneficio descansa en el "
                "volumen cuando el volumen cae. Los euros de las diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="El volumen paga: Volkswagen reparte una plataforma entre cuatro marcas", fig=B.au_platform("es"),
                     cap="Cuatro compactos del grupo Volkswagen sobre la plataforma MQB y una factura ilustrativa de la plataforma por coche con tres "
                         "volúmenes.",
                     side=["Compartir la plataforma convierte el volumen de varias marcas en uno solo: economías de escala que una sola marca "
                           "de ese tamaño no alcanzaría."]),
                dict(case=True, t="Utilización: una planta al 60% pierde dinero; Volkswagen recorta capacidad",
                     fig=B.au_plant("es"),
                     cap="Una planta ilustrativa antes y después de cerrar una línea: los mismos 180.000 coches dan pérdidas por debajo del punto "
                         "muerto y beneficio por encima.",
                     side=["Recortar capacidad baja los costes fijos y el punto muerto, y la demanda que queda llena la planta: la reestructuración "
                           "leída con el punto muerto."]),
            ],
            trap="No hay que juzgar a un fabricante solo por su margen en coches nuevos: los coches que ya circulan alimentan recambios, taller y "
                 "financiación durante diez años o más. Y un coche eléctrico necesita menos mantenimiento, lo que encoge esa bolsa.",
            sm=["Fijos 50–60% de los costes: las plataformas reparten el desarrollo entre el volumen; las plantas llegan al punto muerto hacia el "
                "75–80% de utilización.",
                "Coche nuevo ≈ 75% de los ingresos y menos de la mitad del beneficio. Volkswagen: una plataforma para la escala, recortes de "
                "capacidad para la utilización."],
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
            kp="La industria farmacéutica es una apuesta larga y arriesgada que pagan unos pocos éxitos. Un fármaco pasa diez años o más entre el "
               "descubrimiento, la fase preclínica y tres fases de ensayos clínicos antes de que lo aprueben los reguladores, y solo entonces gana "
               "dinero, bajo <b>patente</b>, hasta que entran los <b>genéricos</b>. Con un <b>70–80% de costes fijos</b>, sobre todo I+D, ensayos y "
               "red de ventas, cada fármaco aprobado debe pagar los muchos que fracasaron, y una empresa vale lo que su <b>cartera de desarrollo "
               "</b> y los años de patente que le quedan.",
            rule="Un fármaco se valora por su probabilidad de éxito y por los años de patente que le quedan.",
            fig=B.ph_frame("es"),
            ft="La vida de un fármaco: calendario, descarte y flujo de caja anual",
            side=["Se lee de izquierda a derecha: años de consumo de caja mientras caen moléculas, unos diez años de ventas bajo patente y la caída "
                  "cuando entran los genéricos."],
            cap="El calendario típico de un fármaco con el descarte en cada etapa, sus flujos de caja anuales ilustrativos y el reparto del sector "
                "entre costes fijos y variables.",
            pts=[
                ("Una cartera larga y arriesgada", "De unas 10.000 moléculas cribadas, unos cientos llegan a las pruebas preclínicas, unas cinco entran "
                 "en ensayos clínicos y una se aprueba. La fase I prueba la seguridad, la fase II la eficacia y la fase III el efecto en miles de "
                 "pacientes, y cada fase tiene su propia probabilidad de éxito, la más baja en la fase II. Todo eso se paga antes de ingresar nada, así "
                 "que una empresa necesita una cartera de proyectos en etapas distintas, y la matriz ADL (4.7.1) le encaja bien, porque cada fármaco "
                 "tiene un ciclo de vida claro."),
                ("Costes fijos y márgenes brutos muy altos", "La I+D y los ensayos, los asuntos regulatorios, la red de ventas y las plantas "
                 "certificadas hacen que el 70–80% de los costes sea fijo, mientras que el coste variable de una dosis, el principio activo, el envase "
                 "y la distribución, es pequeño. Una vez aprobado, el fármaco tiene un margen bruto muy alto y cada venta adicional es casi "
                 "contribución pura: el apalancamiento operativo de 5.3.1 en su forma más extrema. La misma estructura explica por qué las grandes "
                 "farmacéuticas gastan el 15–20% de sus ventas en I+D y por qué unos pocos superventas sostienen toda la empresa."),
                ("La vida de la patente y la caída", "Una patente dura unos 20 años desde su solicitud, pero se solicita pronto en el desarrollo, así "
                 "que un fármaco suele llegar al mercado con unos diez años de protección por delante. Cuando expira, las copias genéricas vendidas "
                 "por precio se llevan la mayor parte de las ventas en un año: la caída de patente. Los fabricantes de marca y los de "
                 "genéricos son por eso dos grupos estratégicos con modelos opuestos, innovación frente a coste. Una empresa cuyas ventas descansan en "
                 "pocos fármacos cerca de expirar tiene un hueco de ingresos que debe llenar antes de la caída, con lanzamientos, licencias o "
                 "adquisiciones."),
                ("La cartera: VAN ajustado por riesgo", "Un fármaco en desarrollo no vale sus ventas si se aprobara: vale esas ventas por su "
                 "probabilidad de éxito, menos el coste que queda por gastar. Un fármaco en fase II con un 15% de probabilidad, 300 M€ por gastar y un "
                 "valor de 2.500 M€ si se aprueba vale 0,15 × 2.500 − 300 = 75 M€ (VAN, 5.4.1). La misma lógica decide los acuerdos: licenciar o "
                 "codesarrollar reparte el riesgo y el beneficio con un socio (alianzas, 7.4.1), y comprar una biotecnológica compra sus "
                 "probabilidades a un precio (fusiones y adquisiciones, 7.5.1) que solo merece la pena pagar si las ventas ajustadas por riesgo lo "
                 "justifican."),
                ("Quién fija el precio", "Bajo patente, la rivalidad es de innovación y no de precio, y entrar es difícil: la escala en I+D, las "
                 "aprobaciones y las redes de ventas protegen a los que ya están, mientras que las biotecnológicas emergentes entran por la ciencia y "
                 "después se alían o se venden. La fuerza más fuerte es el comprador: en Europa los sistemas nacionales de salud actúan como compradores "
                 "únicos que fijan precios y reembolsos, y en Estados Unidos las aseguradoras y los gestores de prestaciones negocian con dureza. Los "
                 "proveedores de principios activos están concentrados en Asia, y los sustitutivos son otras terapias y, tras la expiración, los "
                 "genéricos. Pacientes, pagadores y reguladores hacen de la gestión de los grupos de interés (2.3.1) parte de la estrategia."),
            ],
            how=["En un caso farmacéutico, sitúa cada fármaco en su vida: su fase y su probabilidad de éxito, o los años de patente que le quedan. "
                 "Valora las decisiones sobre la cartera con un VAN ajustado por riesgo (5.4.1), comprueba si una caída de patente abre un hueco de "
                 "ingresos y solo entonces elige cómo llenarlo: desarrollar, licenciar o aliarse (7.4.1), o comprar (7.5.1)."],
            case=dict(name="Pfizer", ctx=[
                "Pfizer es una de las mayores farmacéuticas del mundo, y su historia reciente muestra todas las etapas de la vida de un fármaco. "
                "Lipitor, el medicamento contra el colesterol que lanzó en 1997, llegó a ser el fármaco más vendido del mundo, con unas ventas de unos "
                "13.000 M$ al año en su mejor momento; su exclusividad en EE. UU. terminó a finales de 2011 y los genéricos se llevaron la mayor parte "
                "de sus ventas en un año. En 2020 Pfizer desarrolló una vacuna contra la COVID con la biotecnológica alemana BioNTech en menos de un "
                "año, repartiendo costes y beneficios, y con la vacuna y su píldora Paxlovid sus ingresos llegaron a unos 100.000 M$ en 2022 antes de "
                "caer a unos 58.000 M$ en 2023 al desaparecer la demanda. Con varios fármacos grandes que pierden la exclusividad antes de 2030, compró "
                "la biotecnológica oncológica Seagen por unos 43.000 M$ en 2023. El caso gira en torno a cómo mantiene sus ingresos una empresa que "
                "vive de las patentes cuando estas expiran. Las cifras de las diapositivas son aproximadas."]),
            figs=[
                dict(case=True, t="Caída de patente: Lipitor perdió el 60% de sus ventas con los genéricos", fig=B.ph_lipitor("es"),
                     cap="Ventas mundiales de Lipitor antes y después del fin de su exclusividad en EE. UU. en noviembre de 2011 (aproximadas).",
                     side=["Catorce años de exclusividad hicieron el fármaco más vendido del mundo; un año de genéricos se llevó la mayor parte: la "
                           "caída del marco, con ventas reales."]),
                dict(case=True, t="Repartir el riesgo: con BioNTech, Pfizer llegó a 100.000 M$ y luego cayó",
                     fig=B.ph_covid("es"),
                     cap="Ingresos de Pfizer por año, divididos entre sus productos COVID y todo lo demás (aproximados).",
                     side=["Repartir riesgo y beneficio con BioNTech llevó un fármaco al mercado en menos de un año; un producto de pandemia da un pico, "
                           "no un negocio duradero."]),
                dict(case=True, t="El hueco de ingresos: Pfizer compró Seagen para cubrir ventas sin patente", fig=B.ph_gap("es"),
                     cap="Ventas en juego hasta 2030 frente a las ventas ajustadas por riesgo que se esperaba que aportara Seagen (aproximadas).",
                     side=["Las ventas ajustadas por riesgo son ventas × probabilidad de éxito: comprar una cartera compra esas probabilidades "
                           "hoy y no dentro de diez años."]),
            ],
            trap="No hay que valorar un fármaco en desarrollo como si ya estuviera aprobado: se multiplica por la probabilidad de éxito de su fase. Y "
                 "una patente dura unos 20 años desde su solicitud, así que al lanzamiento solo quedan unos diez años de ventas protegidas.",
            sm=["Unas 10.000 moléculas por cada fármaco aprobado; costes fijos del 70–80%; unos diez años de patente y después los genéricos se "
                "llevan ≈ 80% de las ventas.",
                "Pfizer: la caída de Lipitor (−60% en un año), un pico compartido con BioNTech y Seagen comprada para llenar el hueco de la "
                "exclusividad."],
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
            kp="Tiendas, supermercados y restaurantes venden a través de puntos de venta cuyas ventas siguen una fórmula, <b>afluencia × conversión "
               "× ticket medio</b>, y cuyos costes dominan tres partidas: el producto, el personal y el alquiler. Lo que queda de cada euro es poco, "
               "así que el beneficio sale de vender más por tienda y de rotar rápido el stock. El modelo de negocio, <b>tiendas propias, franquicia o "
               "marketplace</b>, decide después quién se queda ese margen y quién asume el riesgo.",
            rule="En distribución, hay que descomponer las ventas en afluencia, conversión y ticket antes de proponer nada.",
            fig=B.rt_frame("es"),
            ft="La economía de una tienda: el árbol de ventas y a dónde van 100 €",
            side=["El árbol dice de dónde salen las ventas de una tienda, las barras cuánto queda de cada euro en cada formato y las cajas de abajo "
                  "quién se queda ese margen."],
            cap="El árbol de ventas de una tienda; a dónde van normalmente 100 € de ventas en un supermercado, una tienda de moda y un restaurante "
                "(aproximado); y las tres formas de organizar el negocio.",
            pts=[
                ("El árbol de ventas", "Las ventas por tienda son afluencia × conversión × ticket medio, y las de la cadena, esa cifra × el número de "
                 "tiendas, más el canal online. La descomposición importa porque cada rama tiene sus propios motores: la afluencia depende de la "
                 "ubicación, la marca y el horario; la conversión, del personal, del stock en el lineal y de las colas; y el ticket, de la cesta, la "
                 "venta cruzada y los packs. Es el lado de los ingresos del árbol de rentabilidad (5.1.1). El crecimiento se lee además en dos partes: "
                 "las ventas comparables en las mismas tiendas, la señal de un concepto sano, y las ventas de tiendas nuevas, que "
                 "pueden esconder un concepto en declive."),
                ("A dónde va cada euro", "El producto es el mayor coste, y su peso define el formato. Un supermercado vende mercancía que cuesta cerca "
                 "de tres cuartas partes del precio; una cadena de moda que diseña sus colecciones conserva un margen bruto superior a la mitad; un "
                 "restaurante gasta cerca de un 30% en comida y otro 30% en personal, el coste primo, que debe quedar por debajo del 60–65% de las "
                 "ventas. El personal y el alquiler son en buena parte fijos en cada tienda, así que, una vez abierta, su margen se mueve con sus "
                 "ventas: el apalancamiento operativo (5.3.1) a escala de tienda. Una tienda se paga cuando su contribución cubre su alquiler y su "
                 "personal (punto muerto, 5.2.1), la prueba para abrirla o cerrarla."),
                ("Margen × rotación: los KPI", "Un margen fino no es un mal negocio si el stock rota rápido. El beneficio que se gana sobre el stock es "
                 "el margen de cada euro por el número de veces que ese stock se vende en un año, de modo que un supermercado que se queda unos "
                 "céntimos por euro puede ganar sobre su capital tanto como una cadena de moda que se queda doce. De ahí salen los KPI: ventas "
                 "comparables, ventas por m², margen bruto y rebajas, rotación del stock, mermas en el fresco y alquiler sobre ventas. Y como el cliente "
                 "paga en caja mientras que el proveedor cobra semanas después, un distribuidor que rota rápido trabaja con capital circulante "
                 "negativo: sus proveedores financian los lineales."),
                ("Tienda propia, franquicia o marketplace", "Con tiendas propias, la cadena se queda todo el margen de la "
                 "tienda y asume el alquiler, el personal y el stock. La franquicia lo reparte: el franquiciado invierte en la tienda y la gestiona, y "
                 "el franquiciador cobra un royalty sobre las ventas más alquiler o cuotas, un ingreso menor pero más estable con mucho menos capital; "
                 "por eso la franquicia es también un modo de entrada en el exterior (9.3.1). Un marketplace vende productos de otros a cambio de una "
                 "comisión y tarifas logísticas, sin stock propio: el modelo de plataforma de 8.2.1. La elección decide quién asume el riesgo y "
                 "esconde la trampa del capítulo: los ingresos del franquiciador no son las ventas de la red."),
                ("Márgenes finos y las salidas", "Las cinco fuerzas (3.3.1) aprietan a todos los formatos. La rivalidad es "
                 "intensa en mercados fragmentados con promociones constantes, el cliente compara precios en cada calle y en internet sin coste de "
                 "cambio, y no dejan de llegar sustitutivos: la tienda online, cocinar en casa, la ropa de segunda mano. Los propietarios de los mejores "
                 "locales y las apps de reparto tienen un poder de proveedor real. Un distribuidor gana por encima de la media con una diferencia de "
                 "costes construida en toda su cadena de valor (4.2.1), con compras, logística y tiendas gestionadas para el coste, o con una "
                 "diferenciación por la que el cliente paga (6.1.1), como la moda rápida o la experiencia de un lugar; las dos deben apoyarse en "
                 "recursos que los rivales no puedan copiar deprisa (VRIO, 4.3.1)."),
            ],
            how=["En un caso de distribución o restauración, empieza por el árbol de ventas y di qué rama se movió (afluencia, conversión o ticket) y "
                 "si el crecimiento es comparable o de tiendas nuevas. Después sitúa la estructura de costes del formato, comprueba el punto muerto de "
                 "la tienda y su rotación, y di quién se queda el margen, tiendas propias, franquicia o marketplace, antes de proponer una estrategia."],
            case=dict(name="Mercadona", ctx=[
                "Mercadona es la mayor cadena de supermercados de España, con unas 1.600 tiendas en España, una red en Portugal desde 2019 y cerca de "
                "una cuarta parte de las ventas de alimentación del país. En 1993 abandonó las promociones por una política de precios siempre bajos, "
                "«Siempre Precios Bajos», y llena buena parte de sus lineales con marcas propias, como Hacendado, Deliplus y Bosque Verde, fabricadas "
                "por proveedores a largo plazo a los que llama «totaler». Tiene un surtido más corto que sus rivales, emplea a más de 100.000 personas "
                "con contrato indefinido y sirve los pedidos online desde almacenes dedicados, las «colmenas». Con unas ventas cercanas a los 40.000 "
                "millones de euros al año, mantiene un margen neto de solo unos pocos puntos. El caso gira en torno a cómo un distribuidor que se queda "
                "unos céntimos de cada euro construye un beneficio tan grande y estable. Las cifras por tienda, por cada 100 € y por rotación de las "
                "diapositivas están redondeadas y son ilustrativas."]),
            figs=[
                dict(case=True, t="Árbol de ventas: en Mercadona casi todo visitante compra; crece con visitas", fig=B.rt_tree("es"),
                     cap="Una tienda de moda y una de Mercadona ilustrativas, de las visitas a los compradores y a las ventas del día, y lo que vale "
                         "un punto más de conversión en cada una.",
                     side=["En un supermercado la conversión roza el 100%: las palancas son la visita semanal y la cesta; una tienda de moda, que "
                           "convierte cerca del 20%, trabaja la conversión."]),
                dict(case=True, t="Margen × rotación: 3,50 € rotados 20 veces ganan a 12 € rotados 4 veces",
                     fig=B.rt_euro("es"),
                     cap="El beneficio anual sobre 100 € de stock es margen × rotaciones, el área de cada rectángulo: Mercadona frente a una cadena "
                         "de moda típica (ilustrativo).",
                     side=["Un margen fino ganado veinte veces al año sobre el mismo stock supera a uno grueso ganado cuatro; el cliente paga antes de "
                           "que cobre el proveedor."]),
                dict(case=True, t="Diferencia de costes: precios bajos y marcas propias abaratan Mercadona",
                     fig=B.rt_edlp("es"),
                     cap="Tres decisiones de Mercadona y los costes que cada una elimina de su cadena de valor (el mecanismo, sin cifras).",
                     side=["Cada decisión quita un coste que el cliente no valora; el ahorro paga precios bajos que traen de vuelta la compra semanal: "
                           "el árbol de ventas de la diapositiva 1."]),
            ],
            trap="No hay que mezclar los ingresos del franquiciador con las ventas de la red: el franquiciador solo contabiliza royalties, cuotas y "
                 "alquileres. Y no hay que leer un margen fino como un mal negocio sin mirar antes lo rápido que rota el stock.",
            sm=["Ventas por tienda = afluencia × conversión × ticket; un restaurante se queda ≈ 10% de las ventas tras el coste primo (≈ 60%) y el "
                "alquiler (≈ 9%).",
                "Beneficio sobre el stock = margen × rotación: Mercadona se queda ≈ 3,50 € por cada 100 €, pero rota el stock ≈ 20 veces al año "
                "(ilustrativo)."],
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
            kp="Los medios pagan un coste fijo alto para crear contenido o construir una plataforma y casi nada por atender a un lector, espectador "
               "o pedido más, así que la <b>escala</b> decide el beneficio. Lo que cambia de un modelo a otro es <b>quién paga</b>: los anunciantes "
               "en la prensa, los suscriptores en el streaming y los dos lados del mercado en una plataforma, que se queda una <b>comisión</b> en cada transacción.",
            rule="En los medios, hay que preguntar quién paga y cómo se reparte el coste fijo.",
            fig=fig_media(),
            ft="La economía de los medios: quién paga y cómo se reparte el coste fijo",
            side=["Cada columna es un modelo: las flechas dicen quién paga a quién, la barra cómo se reparten sus costes y la última línea los KPI que "
                  "lo deciden."],
            cap="Prensa, streaming y una plataforma de reparto lado a lado: los flujos de dinero, una estructura de costes típica (aproximada) y los "
                "KPI principales; las cifras de la plataforma son por pedido e ilustrativas.",
            pts=[
                ("Un coste fijo repartido en la audiencia", "Una redacción, una película o el software de una plataforma cuestan lo mismo si los "
                 "usan diez mil personas o diez millones, y atender a una más no cuesta casi nada. El coste medio baja, por tanto, con cada nuevo "
                 "lector, suscriptor o pedido, y el mayor puede gastar más en contenido y aun así cobrar menos por cabeza: economías de escala que "
                 "empujan estos mercados hacia unos pocos líderes, y por eso importa la cuota relativa (BCG, 4.5.1). La otra cara es el apalancamiento "
                 "operativo (5.3.1): cuando la audiencia se encoge, el coste fijo se queda y las pérdidas crecen deprisa."),
                ("Quién paga: tres modelos de ingresos", "La prensa vende lectores a los anunciantes: la difusión fija el precio del espacio, el precio "
                 "de portada suele quedar por debajo del coste variable para ganar volumen y el ejemplar caduca en una noche. El streaming cobra a los "
                 "suscriptores una cuota mensual, así que el ingreso es suscriptores × ARPU, y un suscriptor se va con un clic. Una plataforma cobra a "
                 "los dos lados, una comisión al vendedor y una tarifa al comprador, y solo se queda su comisión sobre el valor bruto que "
                 "pasa por ella (8.2.1). Muchas empresas mezclan hoy los modelos, añadiendo publicidad a la suscripción o suscripciones a las noticias, "
                 "porque un segundo pagador baja el precio que ve el primero."),
                ("Los KPI que deciden", "En la suscripción, la ecuación es suscriptores × ARPU menos la tasa de abandono: la parte que se va cada "
                 "mes es la fuga que deben rellenar el contenido nuevo y los nuevos suscriptores, y el coste de captar un suscriptor debe quedar por "
                 "debajo de su valor del ciclo de vida (5.5.1). El gasto en contenido sobre los ingresos muestra cuánto se ha diluido el coste fijo. En "
                 "la prensa, las cifras son la difusión de pago, los suscriptores digitales y el rendimiento publicitario; en una plataforma, pedidos, "
                 "valor bruto de los pedidos (GMV), comisión y contribución por pedido, la economía unitaria que dice si el crecimiento gana o quema "
                 "dinero (ejemplo resuelto 4)."),
                ("Fuerzas y amenazas", "Las cinco fuerzas (3.3.1) explican por qué pocos medios ganan bien. Los rivales luchan por las mismas horas de "
                 "atención, los clientes cancelan o cambian de app sin coste y los proveedores con contenido imprescindible, estudios y ligas "
                 "deportivas, se quedan buena parte del valor; los sustitutivos gratuitos, redes sociales, plataformas de vídeo y videojuegos, ponen "
                 "techo al precio. Entrar es barato para una web y muy caro para un catálogo global de contenidos o para una red de reparto ciudad a "
                 "ciudad protegida por efectos de red. La tecnología redibuja el sector una y otra vez, y por eso los casos de prensa tratan de la "
                 "estrategia en declive (ciclo de vida, 6.6.1) y los de streaming de los modelos de negocio digitales (8.1.1)."),
            ],
            how=["En un caso de medios, di primero quién paga y escribe la fórmula de ingresos: audiencia × rendimiento publicitario, suscriptores × "
                 "ARPU o pedidos × comisión. Después enfrenta el coste fijo a la escala sobre la que se reparte y juzga el crecimiento por su economía "
                 "unitaria (5.5.1): abandono frente a coste de captación en una suscripción, contribución por pedido en una plataforma."],
            case=dict(name="Netflix", ctx=[
                "Netflix, el caso del curso para los modelos de negocio digitales (M6), nació en 1997 para alquilar DVD por correo, pasó al streaming en "
                "2007 y estrenó su primera gran serie propia, House of Cards, en 2013. Hoy emite en casi todos los países y tenía más de 300 millones "
                "de suscripciones de pago a finales de 2024. Gasta unos 17.000 millones de dólares al año en contenido, de éxitos globales a "
                "producciones locales como la española La casa de papel, y ha añadido un plan con anuncios (noviembre de 2022), un cargo por las "
                "cuentas compartidas fuera del hogar (desde 2023) y eventos en directo. Desde 2025 dejó de publicar su número de suscriptores y pidió "
                "que se la juzgue por ingresos y margen operativo. El caso gira en torno a un modelo de costes fijos: qué le pasa al beneficio cuando "
                "una factura de contenidos que deja de crecer se reparte entre cada vez más suscriptores. Las cifras de las diapositivas están "
                "redondeadas a partir de sus informes anuales y son aproximadas."]),
            figs=[
                dict(case=True, t="Un coste fijo: el contenido de Netflix pasó del 70% al 45% de los ingresos", fig=B.md_scale("es"),
                     cap="Ingresos y gasto en contenido de Netflix en 2019, 2021 y 2024, y lo que suponen por suscriptor (aproximado, redondeado de "
                         "sus informes anuales).",
                     side=["El gasto en contenido dejó de crecer mientras seguían llegando suscriptores: el contenido por suscriptor bajó un tercio y el "
                           "margen operativo se duplicó. Es la escala."]),
                dict(case=True, t="Quién paga: Netflix suma anunciantes a suscriptores × ARPU",
                     fig=B.md_rev("es"),
                     cap="Los ingresos de Netflix como suscriptores × ARPU, con las palancas que movió en cada rama y la fuga que combate "
                         "(aproximado).",
                     side=["Las cuentas compartidas y el plan con anuncios suman suscriptores; precio y publicidad suben el ARPU; el abandono es la "
                           "fuga que rellenan series y directos."]),
            ],
            trap="No hay que leer el valor bruto de los pedidos (GMV) de una plataforma como si fueran sus ingresos: solo se queda su comisión. Y no "
                 "hay que leer el crecimiento de suscriptores como beneficio: con una factura de contenidos fija, lo que importa es el coste por "
                 "suscriptor y el abandono.",
            sm=["Quién paga decide el modelo: anunciantes (prensa), suscriptores × ARPU − abandono (streaming), comisión por pedido (plataforma).",
                "El contenido es un coste fijo: el de Netflix bajó de ≈ 70% a ≈ 45% de los ingresos al crecer los suscriptores, y su margen se duplicó."],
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
            title="Componentes, planta, canal y servicio: la economía de un fabricante industrial",
            kp="Un fabricante industrial compra componentes, los monta en una planta y vende a través de profesionales: los distribuidores tienen el "
               "stock y los instaladores recomiendan, instalan y mantienen los equipos, así que el cliente final rara vez elige la marca (una cadena "
               "<b>B2B2C</b>). Los componentes comprados son el mayor coste y casi todo el coste es variable, por lo que una bajada de precio se come "
               "el margen muy deprisa. La ventaja duradera viene del <b>canal</b> y del <b>servicio</b> que hay detrás del producto, no del aparato.",
            rule="En B2B, el canal se analiza como cliente y el margen se defiende con servicio, no con precio.",
            fig=B.ind_frame("es"),
            ft="Industrial B2B2C: el sistema de valor y a dónde van 100 € de ventas",
            side=["La marca se elige dos eslabones antes del cliente final: el cliente real de la planta es el instalador; la barra muestra por qué "
                  "duele bajar el precio."],
            cap="El sistema de valor de un fabricante industrial que vende a través de profesionales y su estructura de costes típica por cada 100 € "
                "de ventas, sin ninguna empresa: el caso de abajo la rellena.",
            pts=[
                ("Quién compra: el canal elige la marca", "En una cadena B2B2C el cliente final compra confort, seguridad o una factura más baja y "
                 "confía en un profesional para elegir el equipo. Los distribuidores tienen el stock y dan crédito; los instaladores recomiendan la "
                 "marca, la instalan y responden por ella cuando falla, así que su confianza decide qué se vende. Esto cambia cómo se aplica cada "
                 "herramienta del curso: en las cinco fuerzas (3.3.1) el poder del cliente se mide en los distribuidores y los instaladores, en la "
                 "perspectiva de clientes del cuadro de mando integral (10.7.1) el indicador es su satisfacción, y el presupuesto de marketing va a "
                 "formación y programas de fidelización de profesionales, no a publicidad para el consumidor."),
                ("Ingresos: equipos, luego base instalada", "El ingreso empieza con los equipos vendidos a distribuidores e instaladores a un "
                 "precio que debe dejar margen a cada uno de ellos, de modo que el precio del fabricante se fija hacia atrás, desde el precio instalado "
                 "que acepta el cliente final. Los recambios, la garantía y el servicio de pago, los contratos de mantenimiento y la formación llegan "
                 "durante toda la vida de cada equipo y dejan más margen que el propio equipo. Vender servicio sobre la base instalada, lo que suele "
                 "llamarse servitización, hace los ingresos más estables y ata al instalador a la marca, porque sigue recomendando al fabricante que "
                 "mejor le atiende."),
                ("Costes: un comprador de componentes", "Los componentes y materiales comprados se llevan cerca del 55% de las ventas, la "
                 "mano de obra directa cerca del 10% y la logística y las garantías cerca del 5%, así que alrededor del 70% del coste se mueve con cada "
                 "equipo; los gastos generales de planta, la I+D y el programa comercial y de instaladores suman cerca de un 20% de coste fijo y dejan un "
                 "margen próximo al 10%. Con tanto coste variable, el apalancamiento operativo (5.3.1) es moderado, pero el precio se convierte en una "
                 "palanca peligrosa: cada euro de descuento sale directamente de una contribución de cerca del 30%. Una bajada de precio del 20% deja "
                 "un tercio de la contribución por equipo, así que el volumen tendría que triplicarse solo para quedarse igual (punto muerto, 5.2.1; "
                 "ejemplo resuelto 5). Las compras, la utilización de la planta y una gama ajustada son las palancas de coste."),
                ("KPI: plazo, calidad y la red", "Como la ventaja está en el canal, los indicadores que deciden son los que nota el "
                 "instalador: plazo de entrega y entregas a tiempo, reclamaciones en garantía por cada 100 equipos, recambios disponibles, el número de "
                 "instaladores certificados y su fidelidad, junto con el OEE de la planta y el peso de los ingresos de servicio. Una red de instaladores "
                 "formados, certificados y fieles es valiosa, rara, lenta de imitar y está organizada en torno a la empresa, así que supera la prueba "
                 "VRIO (4.3.1) donde el producto solo no la superaría. Estos indicadores pertenecen al sistema de control (10.6.1): medir una filial "
                 "solo por equipos vendidos premia los descuentos y descuida la red que crea el margen."),
                ("Las fuerzas que aprietan el margen", "Los proveedores son fuertes, porque los compresores y otros componentes clave vienen de unos "
                 "pocos fabricantes mundiales y son la mayor parte del coste. Los distribuidores están concentrados y negocian, mientras que los "
                 "instaladores están fragmentados pero deciden la marca. Grandes grupos de países con costes más bajos entran con escala y precios muy "
                 "por debajo de los fabricantes locales, y la regulación mueve la demanda en los dos sentidos: las subvenciones a los equipos "
                 "eficientes tiran de ella, y las nuevas normas sobre refrigerantes y eficiencia obligan a rediseñar. La respuesta del curso es la "
                 "diferenciación (6.1.1) en lo que los rivales no pueden copiar deprisa, la red y el servicio, en lugar de igualar su precio; fuera, "
                 "esa misma ventaja hay que reconstruirla mercado a mercado (9.2.1, 9.3.1), porque el canal no viaja con el producto."),
            ],
            how=["En un caso industrial, dibuja el sistema de valor y di quién elige la marca. Después contrasta cualquier movimiento de precio con la "
                 "estructura de costes (contribución por equipo antes y después, como en el ejemplo resuelto 5), muestra con los KPI del canal dónde "
                 "está la ventaja y concluye con la estrategia que protege el margen (diferenciación, 6.1.1) y los indicadores que la controlarán "
                 "(10.6.1, 10.7.1)."],
            case=dict(name="Termoibérica", ctx=[
                "Termoibérica es el caso de clase del profesor, una empresa ficticia creada para el curso. Fabrica bombas de calor aerotérmicas y "
                "equipos de ventilación en Paterna (Valencia) y en 2023 vendió 184 M€ con 920 empleados y un margen operativo del 9,8%, por encima de "
                "la media del sector europeo. Su ventaja es un producto fiable diseñado para el clima mediterráneo y una red de 1.400 instaladores en "
                "España y Portugal a los que forma, certifica y fideliza con un programa de puntos: el 92% de sus ventas pasa por estos instaladores y "
                "por distribuidores profesionales, y el cliente final apenas conoce la marca. Los compresores y los intercambiadores de calor se "
                "compran a proveedores asiáticos y europeos. Con el 23% del mercado ibérico y grupos japoneses y chinos entrando con precios cerca de "
                "un 20% más bajos, el consejo decidió crecer en México, Chile y Marruecos, y dos años después las tres operaciones perdían dinero. El "
                "caso gira en torno a si una ventaja construida en el canal puede llevarse a otros países. El precio y los costes por equipo de la "
                "segunda diapositiva son los supuestos del ejemplo resuelto 5, no cifras del caso."]),
            figs=[
                dict(case=True, t="Quién compra: instaladores y distribuidores traen el 92% de las ventas",
                     fig=B.ind_chain("es"),
                     cap="Quién elige la marca en Termoibérica: la parte de las ventas que pasa por profesionales y lo que hace que sus 1.400 "
                         "instaladores la recomienden (el caso de clase, 2023).",
                     side=["Eligen la marca los 1.400 instaladores, no los hogares; su circuito de formación, puntos y servicio es lo que unos rivales "
                           "un 20% más baratos no copian deprisa."]),
                dict(case=True, t="Costes: igualar una bajada del 20% exigiría triplicar el volumen",
                     fig=B.ind_price("es"),
                     cap="Contribución por bomba de calor hoy y con un precio un 20% más bajo, y los equipos necesarios para ganar los mismos 48 M€ "
                         "(supuestos del ejemplo resuelto 5).",
                     side=["Con un 70% de coste variable, un descuento del 20% recorta dos tercios de la contribución; triplicar el volumen en un "
                           "mercado en el que ya tiene el 23% no es creíble."]),
                dict(case=True, t="KPI: instaladores y plazo siguen el margen de Termoibérica por mercado",
                     fig=B.ind_kpi("es"),
                     cap="Cuatro indicadores del anexo 1 del caso para 2026, por mercado: los indicadores de la red y del servicio se mueven con el "
                         "margen.",
                     side=["El producto es el mismo en todas partes; lo que no viajó fue el canal: pocos instaladores certificados, plazos largos y más "
                           "reclamaciones en garantía fuera."]),
            ],
            trap="En un sector B2B2C no hay que analizar al consumidor final como el comprador: en las cinco fuerzas y en la perspectiva de clientes "
                 "del cuadro de mando integral, los clientes cuyo poder y satisfacción se miden son los instaladores y los distribuidores.",
            sm=["B2B2C: el instalador elige la marca; componentes ≈ 55% de las ventas, coste variable ≈ 70%, margen ≈ 10%.",
                "Bajar el precio un 20% exige triplicar el volumen: el margen se defiende con canal y servicio (Termoibérica: 92% de las ventas vía "
                "instaladores)."],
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
            kp="La construcción y el inmobiliario son una cadena de contratos. La <b>promotora</b> compra el suelo, financia el proyecto y vende o "
               "alquila el activo; la <b>constructora</b> (contratista principal) lo construye por un precio cerrado y asume el riesgo de ejecución; "
               "subcontratistas, proyectistas y proveedores les dan servicio, y el ayuntamiento concede las licencias. Quien asume un riesgo debe "
               "cobrar por él, así que todo caso pregunta dónde está el riesgo y dónde está el margen. Los casos del sector público añaden otro "
               "objetivo: el mejor <b>resultado por euro</b> de un presupuesto cerrado.",
            rule="En construcción, hay que seguir quién asume el riesgo; en el sector público, la restricción presupuestaria.",
            fig=B.con_frame("es"),
            ft="La red de contratos, el precio de una vivienda y el marco público",
            side=["El dinero baja por la red de contratos y el riesgo con él: la constructora y los subcontratistas, que cobran los últimos, asumen "
                  "la ejecución por los márgenes más finos."],
            cap="Izquierda: los contratos de un proyecto de edificación; derecha: a dónde va normalmente el precio de una vivienda nueva (aproximado); "
                "abajo: el marco para los casos del sector público. No aparece ninguna empresa: el caso de abajo rellena el marco.",
            pts=[
                ("Una cadena de contratos", "Un proyecto de edificación une a empresas que asumen cada una una parte de la obra y una parte del riesgo. "
                 "La promotora asume el riesgo de mercado, porque compra el suelo años antes de conocer el precio de venta. La constructora asume el "
                 "riesgo de ejecución con un precio cerrado; los subcontratistas de cada oficio asumen el suyo y suelen cobrar los últimos; arquitectos "
                 "e ingenieros venden horas y responden del proyecto; los bancos prestan con la garantía de las preventas y del activo; el ayuntamiento "
                 "marca los tiempos con las licencias. Leer un caso es situar a cada empresa en esta red y preguntar quién absorbe un retraso, un "
                 "sobrecoste o una caída de precios, porque el margen de cada una debe corresponder al riesgo que asume."),
                ("A dónde va el dinero", "En una vivienda nueva, el suelo se lleva cerca del 30% del precio; la construcción, cerca del 45%; los costes "
                 "indirectos como el proyecto, las licencias y los seguros, cerca del 8%; la financiación y la comercialización, cerca del 5%; y la "
                 "promotora se queda cerca del 12%. El margen propio de la constructora es un escaso 3–5% de su precio, los arquitectos cobran un 2–10% "
                 "del coste del proyecto, y los fabricantes de cemento y ladrillo son a menudo monopolios locales porque los materiales pesados no "
                 "viajan lejos. La promotora gana más porque asume el riesgo del suelo y del mercado, y su resultado se juzga sobre el capital que "
                 "inmoviliza, con la TIR y el margen sobre coste (5.4.1), mientras las entregas a cuenta y las preventas financian parte de la obra."),
                ("Precio cerrado: el margen de la obra", "La constructora pacta un precio antes de conocer su coste final, así que cada "
                 "sobrecoste en materiales, mano de obra, retrasos o errores de proyecto sale de un margen de pocos puntos. Sus fuerzas (3.3.1) son "
                 "duras: licitaciones públicas decididas sobre todo por precio, clientes poderosos que pagan tarde, proveedores locales de cemento y "
                 "subcontratistas cualificados escasos. Vive del volumen, de una cartera de pedidos grande y de la caja: los anticipos de los clientes "
                 "financian la obra, por eso las grandes constructoras operan con mucho apalancamiento financiero y una caída de los pedidos nuevos se "
                 "convierte pronto en un problema de caja. Los imprevistos en la oferta, las cláusulas de revisión de precios y las uniones temporales "
                 "para los grandes proyectos (7.4.1) son las formas de repartir el riesgo."),
                ("Concesiones y ciclo", "Algunas constructoras suben por la cadena. En una concesión, una forma de colaboración público-privada (CPP), la "
                 "empresa financia y construye un activo como una autopista de peaje y después cobra sus ingresos durante décadas. Su valor es el VAN "
                 "de esos flujos de caja (5.4.1), grande y estable si el tráfico crece, lo que hace las concesiones mucho más rentables que construir, "
                 "pero expuestas al riesgo de tráfico, de tipos de interés y regulatorio. Todo el sector se mueve con el ciclo macroeconómico (PESTEL, "
                 "3.2.1): los tipos de interés fijan el coste de cada hipoteca y de cada préstamo promotor, los auges hacen ganar a todos, las "
                 "recesiones dejan a las promotoras con caja comprar suelo barato, y un salto en el precio de los materiales puede borrar los contratos "
                 "a precio cerrado firmados antes."),
                ("El marco del sector público", "Cuando el cliente es una administración pública, el objetivo no es el beneficio sino un resultado de "
                 "política pública, como los días de espera, la cobertura o las emisiones, por euro de un presupuesto cerrado. El marco del curso parte "
                 "del mercado (ciudadanos objetivo, proveedores, comparación con otras regiones), las capacidades (la infraestructura, su capacidad punta "
                 "y su utilización, y el personal), los incentivos y acciones, y la financiación con su restricción (impuestos, tasas de los usuarios, "
                 "fondos europeos, deuda). La prestación puede ser directa, mediante una licitación con presupuesto cerrado o pagos por resultados, o "
                 "mediante una colaboración público-privada. Los objetivos deben ser SMART (2.2.1), el mapa de grupos de interés (2.3.1) muestra quién "
                 "tiene que estar de acuerdo, y el ejemplo resuelto 6 aplica el marco entero a una lista de espera."),
            ],
            how=["En un caso de construcción, dibuja la red de contratos y di quién asume cada riesgo antes de juzgar ningún margen: la promotora el "
                 "del suelo y las ventas (TIR, 5.4.1), la constructora el de su precio cerrado (margen, cartera de pedidos, caja), la concesionaria el "
                 "del tráfico. En un caso público, escribe objetivo → restricción de financiación → prestación → resultado por euro, y haz que cada "
                 "propuesta diga de dónde sale el dinero."],
            case=dict(name="Ferrovial", ctx=[
                "Ferrovial es un grupo de infraestructuras de origen español que construye y gestiona autopistas, aeropuertos y otras infraestructuras "
                "en Europa y Norteamérica. Su negocio de construcción, que incluye Budimex en Polonia y Webber en Texas, aporta la mayor parte de los "
                "ingresos del grupo con márgenes de pocos puntos. La mayor parte de su valor está en concesiones de autopistas de peaje que financió, "
                "construyó y explota durante décadas: la 407 ETR, una autopista de peaje electrónico al norte de Toronto arrendada por 99 años desde "
                "1999, en la que tiene una participación de más del 40%, y carriles de peaje dinámico en Texas, Virginia y Carolina del Norte cuyas "
                "tarifas suben con la congestión. En 2024 vendió la mayor parte de su participación en el aeropuerto de Heathrow, en 2023 trasladó su "
                "sede social a los Países Bajos y en 2024 empezó a cotizar en Nueva York, cerca de donde están la mayoría de sus autopistas. El caso "
                "gira en torno a dónde está el beneficio en la cadena de la construcción: en quien construye y asume el riesgo de ejecución por un "
                "margen escaso, o en el dueño del activo que cobra sus flujos de caja durante décadas. Los repartos, márgenes y flujos de las "
                "diapositivas son aproximados o ilustrativos."]),
            figs=[
                dict(case=True, t="A dónde va el dinero: más de la mitad del beneficio sale de los peajes",
                     fig=B.con_pool("es"),
                     cap="Ferrovial por cada 100 € de ingresos: lo que vende cada negocio y lo que gana (reparto ilustrativo con márgenes aproximados, del "
                         "orden de sus últimas cuentas).",
                     side=["Construir asume el riesgo de ejecución por un 3–4%; ser dueño de la autopista asume el de tráfico y gana la mayor parte del "
                           "beneficio: ahí puso Ferrovial su capital."]),
                dict(case=True, t="Precio cerrado: un sobrecoste del 4% se come el margen de construcción", fig=B.con_fixed("es"),
                     cap="Un contrato ilustrativo de 100 M€ a precio cerrado con un margen de construcción como el de Ferrovial: el margen según "
                         "presupuesto y con sobrecostes del 2% y del 4%.",
                     side=["Con un margen del 3,5% no hay sitio para errores: por eso la constructora presupuesta imprevistos, negocia cláusulas de "
                           "revisión y comparte las grandes obras."]),
                dict(case=True, t="Concesiones: como la 407 ETR, construir una vez y cobrar peajes décadas", fig=B.con_toll("es"),
                     cap="Flujos de caja ilustrativos de una concesión de autopista: cuatro años de inversión y después peajes crecientes, valorados con "
                         "la TIR y el VAN.",
                     side=["El valor depende de décadas de tráfico: un 20% menos de tráfico convierte un VAN de +15 M€ en −5 M€, el riesgo por el que se "
                           "paga a la concesionaria."]),
            ],
            trap="En un caso del sector público no hay que maximizar el beneficio ni los ingresos: el objetivo es un resultado de política pública "
                 "(días de espera, cobertura, emisiones) por euro de un presupuesto cerrado, y cada propuesta debe decir de dónde sale el dinero.",
            sm=["Vivienda nueva: suelo ≈ 30%, construcción ≈ 45%, promotora ≈ 12%; la constructora asume el riesgo de ejecución por un 3–5%.",
                "Ferrovial: el beneficio está en las concesiones, no en construir. Caso público: objetivo → financiación → prestación → resultado por "
                "euro."],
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


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u11-airlines': 'Un asiento cuesta casi lo mismo lleno que vacío. El beneficio depende del factor de ocupación y del yield (ingreso por pasajero-km) frente al CASK (coste por asiento-km); su cociente, el factor de ocupación de equilibrio, dice si la aerolínea gana dinero.',
    'u11-logistics': 'La logística vende capacidad que cuesta casi igual llena que a medias. Los transportistas con activos tienen cerca del 70% de costes fijos, así que su beneficio es utilización; los operadores sin activos ganan un diferencial. La última milla es el tramo más caro.',
    'u11-banking': 'Un banco gana margen de intereses (tipo de los préstamos menos tipo de los depósitos) más comisiones. El beneficio es lo que queda tras los costes operativos (ratio de eficiencia) y los préstamos impagados (coste del riesgo), frente al capital exigido.',
    'u11-insurance': 'Una aseguradora agrupa riesgos e invierte las primas (el float) hasta pagar los siniestros. Gana dos veces: en suscripción, cuando el ratio combinado (siniestros más gastos sobre primas) es inferior al 100%, y con los ingresos financieros del float.',
    'u11-energy': 'Petróleo y gas son tres negocios: upstream gana el precio del crudo menos costes, midstream una tarifa y downstream un margen de refino; la electricidad tiene generación, redes reguladas y comercialización. Se nombra primero el segmento, porque un mismo shock de precio ayuda a uno y daña a otro.',
    'u11-automotive': 'Un fabricante (OEM) ensambla sistemas comprados a proveedores Tier 1, que compran a Tier 2. Plantas, I+D y modelos son el 50 a 60% de los costes, así que volumen y utilización deciden el beneficio, mientras recambios, servicio y financiación ganan más por euro que el coche.',
    'u11-pharma': 'Un fármaco necesita diez o más años de descubrimiento y tres fases clínicas antes de aprobarse, y luego gana bajo patente hasta la entrada de genéricos. Con 70 a 80% de costes fijos, cada éxito paga muchos fracasos, y la empresa vale lo que su cartera y los años de patente que le quedan.',
    'u11-retail': 'Ventas del punto de venta = afluencia × conversión × ticket medio, y los costes son sobre todo producto, personal y alquiler, con márgenes finos. El beneficio sale de vender más por tienda y rotar rápido el stock; el modelo (propio, franquicia, marketplace) decide quién se queda el margen.',
    'u11-media': 'Los medios pagan un gran coste fijo por crear contenido o una plataforma y casi nada por cada usuario más, así que la escala decide el beneficio. Los modelos se distinguen por quién paga: anunciantes, suscriptores o los dos lados de una plataforma que cobra una comisión.',
    'u11-industrial': 'Un fabricante industrial compra componentes, los ensambla y vende por distribuidores e instaladores, así que el cliente final rara vez elige la marca (B2B2C). Los componentes son el mayor coste y casi todo es variable, por lo que una rebaja devora el margen; la ventaja duradera es el canal y el servicio.',
    'u11-construction': 'La construcción es una cadena de contratos: el promotor financia y vende, el constructor edifica a precio cerrado y asume el riesgo de ejecución, y otros les sirven. Quien asume un riesgo debe cobrarlo. Los casos públicos buscan el mejor resultado por euro de un presupuesto fijo.',
}
