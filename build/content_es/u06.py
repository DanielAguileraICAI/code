"""Unidad 6: cómo competir. Estrategias genéricas, fuentes en la cadena de valor, cinco fuerzas y riesgos, reloj de Bowman, océano azul, ciclo de vida."""
import math

from svg import Svg, C, text_width
import bilingual.u06 as B

N = 6
TITLE = "Cómo competir: costes, diferenciación y océano azul (M4, Starbucks)"
SHORT = "Estrategia competitiva"


def _e(v, dec=2, sign=False):
    """Importe en euros con formato español: 2.3 -> '2,30 €'; -0.1 -> '−0,10 €'."""
    t = ("%.*f" % (dec, abs(v))).replace(".", ",")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t + " €"


def _d(v, dec):
    """Decimal con coma y signo menos tipográfico."""
    return ("%.*f" % (dec, v)).replace(".", ",").replace("-", "−")


INTRO = [
    'La unidad 6 responde cómo gana el negocio a sus rivales: estrategias genéricas de Porter, fuentes de coste y singularidad en la cadena de valor, las cinco fuerzas como prueba, el reloj de Bowman, el lienzo del océano azul y el ciclo de vida del sector.',
    'El caso es Starbucks, un diferenciador amplio que vende una experiencia a precio premium.',
    'En el examen: nombra la estrategia, demuéstrala con precio y coste frente a los rivales, comprueba si dura y di qué cambia al madurar el sector.',
]

KEYWORDS = [
    ("Ventaja competitiva", "un rasgo que permite a la empresa obtener de forma persistente una rentabilidad mayor que sus rivales; debe importar a los clientes y durar."),
    ("Liderazgo en costes", "ser el productor de menor coste del sector, de modo que la empresa puede igualar los precios de los rivales y aun así ganar más."),
    ("Diferenciación", "ofrecer algo único y valioso por lo que los clientes pagan una prima mayor que el coste extra de ofrecerlo."),
    ("Segmentación o enfoque", "aplicar el bajo coste o la diferenciación a un segmento, nicho o región concretos en lugar de a todo el mercado."),
    ("Atrapado a mitad de camino", "ni ventaja en costes ni precio premium: la rentabilidad más baja del sector."),
    ("Reloj estratégico de Bowman", "ocho rutas definidas por el precio y el valor añadido percibido; tres de ellas suelen fracasar."),
    ("Océano azul", "un espacio de mercado nuevo creado mediante la innovación en valor: menor coste y más valor para el cliente a la vez, construido con ERRC."),
    ("Ciclo de vida de la industria", "emergente, crecimiento, madurez y declive; la estrategia adecuada cambia con la etapa."),
]

SM_BIG = dict(
    title="Cómo responder a «¿cómo debería competir?»",
    sm=[
        "<b>Nombrar</b> la estrategia genérica y demostrarla: precio frente a los rivales y coste frente a los rivales (6.1.1).",
        "<b>Localizar</b> la ventaja en la cadena de valor: qué actividades crean la diferencia de coste o la singularidad (6.2.1).",
        "<b>Ponerla a prueba</b> frente a las cinco fuerzas y sus riesgos típicos: ¿se puede copiar, erosionar o cobrar de más? (6.3.1)",
        "<b>Situar</b> a la empresa y a cada rival en el reloj de Bowman; las rutas 6, 7 y 8 pierden cuota (6.4.1).",
        "<b>Escapar</b> de una guerra de precios con un océano azul, lienzo más ERRC (6.5.1), y <b>ajustarse</b> a la etapa del ciclo de vida (6.6.1).",
    ],
    rule="Estrategia → fuente en la cadena de valor → defensa frente a las fuerzas → ¿durará?",
)


# ------------------------------------------------------------------ 6.1 estrategias genéricas
def fig_generic():
    s = Svg(640, 310, "Izquierda: matriz de las estrategias genéricas de Porter, fuente de la ventaja frente al ámbito competitivo. Derecha: precio, coste y margen por taza de la media del sector, un líder en costes, un diferenciador y una empresa atrapada a mitad de camino.")
    s.text(225, 18, "Estrategias competitivas genéricas de Porter", size=11.5, bold=True)
    s.matrix(100, 34, 250, 200, 2, 2,
             [["McDonald's, Primark, Ryanair: el menor coste del sector", "Apple, Crocs, Starbucks: algo único por lo que el cliente paga más"],
              ["Ikea: estilo a bajo precio para hogares jóvenes y atentos al precio", "Rolls-Royce: lujo para un segmento muy pequeño y muy rico"]],
             titles=[["Liderazgo en costes", "Diferenciación"], ["Enfoque en costes", "Enfoque en diferenciación"]],
             tones=[["blue", "purple"], ["blue", "purple"]], size=10,
             xticks=["Coste más bajo", "Singularidad"], yticks=["Amplio", "Reducido"],
             xlabel="Fuente de la ventaja", ylabel="Ámbito competitivo")
    # derecha: precio = coste + margen
    s.text(512, 18, "Dos vías a un margen mayor (€ por taza)", size=11.5, bold=True)
    s.text(512, 34, "barra = precio; gris = coste; arriba = margen", size=10, color="muted")
    bars = [("Media del\nsector", 2.50, 2.10, "green"), ("Líder en\ncostes", 2.30, 1.70, "green"),
            ("Diferen-\nciador", 3.50, 2.80, "green"), ("A mitad\nde camino", 2.50, 2.30, "red")]
    base, k = 236, 48
    for i, (lab, p, c, tone) in enumerate(bars):
        bx = 404 + i * 56
        ch, mh = c * k, (p - c) * k
        s.rect(bx, base - ch, 38, ch, fill="light", stroke="line", rx=2)
        col = C["red"] if tone == "red" else C["green"]
        s.rect(bx, base - ch - mh, 38, mh, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(bx + 19, base - ch - mh - 5, _e(p), size=10.5, bold=True)
        s.text(bx + 19, base - ch / 2, "coste\n" + _d(c, 2), size=10, color="muted", valign="middle")
        s.text(bx + 19, base + 13, lab, size=10, color="fg")
        m = p - c
        s.text(bx + 19, base + 44, _e(m), size=10.5, bold=True, color="red" if tone == "red" else "green")
        s.text(bx + 19, base + 57, "%d%%" % round(100 * m / p), size=10, color="muted")
    s.line(398, base, 626, base, color="muted")
    return s.render()


def mini_generic():
    s = Svg(200, 110, "La curva en U de Porter: la rentabilidad es alta en las empresas enfocadas y en los líderes en costes con mucha cuota, y mínima en el medio.")
    s.line(20, 92, 192, 92, color="muted")
    s.line(20, 92, 20, 8, color="muted")
    s.vtext(11, 50, "rentabilidad", size=9, color="muted", bold=False)
    s.path("M28,22 Q105,150 182,22", color="blue", sw=2)
    s.circle(28, 22, 3.5, tone="solid_blue")
    s.circle(182, 22, 3.5, tone="solid_blue")
    s.circle(105, 86, 4, tone="solid_red")
    s.text(34, 16, "enfoque", size=9.5, color="blue", bold=True, anchor="start")
    s.text(176, 16, "líder en costes", size=9.5, color="blue", bold=True, anchor="end")
    s.text(86, 104, "a mitad de camino", size=9.5, color="red", bold=True)
    s.text(192, 104, "cuota →", size=9, color="muted", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 6.2 fuentes en la cadena de valor
def mini_sources():
    s = Svg(200, 110, "Curva de experiencia: el coste unitario baja de 100 a 80, 64 y 51 cuando el volumen acumulado se duplica de 1.000 a 8.000 unidades.")
    s.line(24, 92, 192, 92, color="muted")
    s.line(24, 92, 24, 6, color="muted")
    pts = [(40, 100), (80, 80), (120, 64), (160, 51)]
    xy = [(x, 92 - c * 0.75) for x, c in pts]
    s.path("M40,17 C60,25 66,30 80,32 C100,36 104,42 120,44 C140,47 146,51 160,53.8", color="blue", sw=2)
    for (x, c), (_, y) in zip(pts, xy):
        s.circle(x, y, 3.2, tone="solid_blue")
        s.text(x, y - 6, "%d" % c, size=9, bold=True)
    for x, lab in zip([40, 80, 120, 160], ["1.000", "2.000", "4.000", "8.000"]):
        s.text(x, 103, lab, size=9, color="muted")
    s.text(192, 14, "−20% al duplicar", size=9.5, color="blue", bold=True, anchor="end")
    return s.render()


# ------------------------------------------------------------------ 6.3 cinco fuerzas y riesgos
def mini_risks():
    s = Svg(200, 110, "La ventaja en el centro, con flechas de rivales, entrantes, clientes, proveedores y sustitutivos frenadas por escudos verdes.")
    s.box(70, 39, 60, 36, "coste o\nsingularidad", tone="solid_blue", size=9, rx=6, pad=2)
    g = C["green"]
    # arriba: rivales
    s.text(100, 11, "rivales", size=9.5)
    s.arrow(100, 15, 100, 32, color="red", sw=1.2)
    s.line(88, 36, 112, 36, color=g, sw=3)
    # abajo: sustitutivos
    s.text(100, 107, "sustitutivos", size=9.5)
    s.arrow(100, 97, 100, 82, color="red", sw=1.2)
    s.line(88, 78, 112, 78, color=g, sw=3)
    # izquierda: entrantes, clientes
    for y, lab in [(48, "entrantes"), (66, "clientes")]:
        s.text(2, y + 3, lab, size=9.5, anchor="start")
        s.arrow(48, y, 62, y, color="red", sw=1.2)
        s.line(67, y - 7, 67, y + 7, color=g, sw=3)
    # derecha: proveedores
    s.text(196, 54, "provee-\ndores", size=9.5, anchor="end")
    s.arrow(152, 57, 137, 57, color="red", sw=1.2)
    s.line(133, 50, 133, 64, color=g, sw=3)
    return s.render()


# ------------------------------------------------------------------ 6.4 reloj de Bowman
def mini_bowman():
    s = Svg(200, 110, "Relación valor-precio: los puntos por encima de la diagonal en la que el valor iguala al precio ganan cuota; los de debajo la pierden.")
    s.polygon([(22, 96), (186, 12), (192, 12), (192, 96)], fill="red_s", stroke="none", sw=0)
    s.line(22, 96, 192, 96, color="muted")
    s.line(22, 96, 22, 6, color="muted")
    s.line(22, 96, 186, 12, color="fg", dash="4 3")
    s.vtext(12, 52, "valor", size=9, color="muted", bold=False)
    s.text(192, 107, "precio →", size=9, color="muted", anchor="end")
    s.text(30, 16, "mejor valor:", size=9.5, color="green", bold=True, anchor="start")
    s.text(30, 27, "gana cuota", size=9.5, color="green", bold=True, anchor="start")
    s.circle(112, 34, 4, tone="solid_green")
    s.text(188, 68, "peor valor:", size=9.5, color="red", bold=True, anchor="end")
    s.text(188, 79, "pierde cuota", size=9.5, color="red", bold=True, anchor="end")
    s.circle(120, 86, 4, tone="solid_red")
    return s.render()


# ------------------------------------------------------------------ 6.5 océano azul
WII = [("Precio", 4.5, 2, "orange"), ("Potencia\ngráfica (HD)", 5, 2, "orange"), ("Reproducción\nde películas", 4, 0, "red"),
       ("Juegos para\nexpertos", 5, 2.5, "orange"), ("Facilidad\nde uso", 2, 5, "green"), ("Control por\nmovimiento", 0.3, 5, "blue"),
       ("Juego familiar\ny en grupo", 1.5, 4.5, "green")]


def mini_blue():
    s = Svg(200, 110, "Matriz ERRC: eliminar y reducir bajan el coste; incrementar y crear añaden valor para el cliente.")
    cells = [(6, 6, "Eliminar", "red", "coste ↓"), (102, 6, "Incrementar", "green", "valor ↑"),
             (6, 58, "Reducir", "orange", "coste ↓"), (102, 58, "Crear", "blue", "valor ↑")]
    for x, y, t, tone, d in cells:
        s.box(x, y, 92, 46, d, title=t, tone=tone, size=9.5, title_size=10.5, rx=6, pad=3)
    return s.render()


# ------------------------------------------------------------------ 6.6 ciclo de vida
def mini_life():
    s = Svg(200, 110, "Ventas y beneficio a lo largo del ciclo de vida: el beneficio es negativo al principio, alcanza su máximo antes que las ventas y vuelve a ser negativo en el declive.")
    s.line(12, 80, 194, 80, color="muted", dash="3 3")
    for x in (54, 100, 150):
        s.line(x, 6, x, 94, color="light")
    s.path("M12,80 C40,79 60,50 100,26 C130,10 160,18 194,44", color="blue", sw=2)
    s.path("M12,80 C26,96 44,98 62,72 C78,46 92,36 108,40 C134,46 160,74 194,96", color="green", sw=2)
    s.text(46, 40, "ventas", size=9.5, color="blue", bold=True, anchor="end")
    s.text(196, 57, "beneficio", size=9.5, color="green", bold=True, anchor="end")
    for x, lab in [(33, "inicio"), (77, "crecim."), (125, "madurez"), (172, "declive")]:
        s.text(x, 106, lab, size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo (cálculos y el caso del curso)
def _calc(s, x, y, w, rows, rh=40, tone="blue", size=10.5, start=1):
    """Filas de cálculo numeradas: (título, fórmula con **resultado**). Lanza un error si una línea no cabe."""
    for i, (h, f) in enumerate(rows):
        yy = y + i * rh
        if i:
            s.line(x, yy - 6, x + w, yy - 6, color="light", sw=1)
        if tone == "purple":
            s.circle(x + 9, yy + 8, 9, tone="solid_blue", fill="purple", stroke="purple", text=str(start + i), size=10, bold=True)
        else:
            s.circle(x + 9, yy + 8, 9, tone="solid_" + tone, text=str(start + i), size=10, bold=True)
        s.text(x + 25, yy + 12, h, size=size, bold=True, color=tone, anchor="start")
        s.text(x + 25, yy + 28, f, size=size, anchor="start")
        for t in (h, f):
            if text_width(t, size, True) > w - 28:
                raise ValueError("calc row too wide: " + t)
    return y + len(rows) * rh


def calc_price_war():
    s = Svg(640, 296, "Margen por taza antes y después de un recorte de precio del 12 por ciento: el líder en costes baja de 0,60 a 0,32 euros, la cadena atrapada a mitad "
                      "de camino de 0,20 a menos 0,10, y el diferenciador mantiene 0,70 si sus clientes siguen fieles.")
    s.text(20, 20, "Margen por taza (€), antes y después del recorte", size=11, bold=True, anchor="start")
    base, k = 196, 190
    py = lambda v: base - v * k
    s.line(60, base, 330, base, color="muted")
    s.text(54, base + 4, "0", size=10, color="muted", anchor="end")
    groups = [(110, "A: líder\nen costes", 0.60, 2.30 * 0.88 - 1.70, "blue"),
              (200, "C: a mitad\nde camino", 0.20, 2.50 * 0.88 - 2.30, "red"),
              (290, "B: diferen-\nciador", 0.70, 0.70, "purple")]
    for x, lab, a, b, c in groups:
        for j, (v, f) in enumerate([(a, "light"), (b, c)]):
            bx = x - 30 + j * 32
            top, bot = min(py(v), base), max(py(v), base)
            s.rect(bx, top, 28, max(bot - top, 1), fill=C[f] if f == "light" else C[c], stroke=C["line"] if f == "light" else C[c], rx=2,
                   opacity=None if f == "light" else 0.85)
            ty = top - 5 if v >= 0 else bot + 13
            s.text(bx + 14, ty, _d(v, 2), size=10, bold=True, color="fg" if j == 0 else c)
        s.text(x, 248, lab, size=10, color="muted")
    s.legend(64, 288, [("grey", "antes")], size=10)
    s.text(130, 289, "en color: tras un recorte del 12% (B: si los clientes siguen fieles)", size=10, color="muted", anchor="start")
    _calc(s, 352, 26, 278, [
        ("A, líder en costes", "2,30 × 0,88 = 2,02; − 1,70 = **0,32 €** (16%)"),
        ("C, a mitad de camino", "2,50 × 0,88 = 2,20; − 2,30 = **−0,10 €**"),
        ("B, diferenciador", "clientes fieles: mantiene 3,50 € y **0,70 €**"),
        ("Si B tuviera que seguir", "3,50 × 0,88 = 3,08; − 2,80 = **0,28 €**"),
        ("Por tanto", "C debe elegir: **bajar coste o añadir valor**"),
    ], size=10.5)
    return s.render()


def calc_experience():
    s = Svg(640, 286, "Una curva de experiencia del 80 por ciento: el coste unitario baja de 120 euros con 10.000 unidades a 96, 76,80 y 61,44 euros con 20.000, 40.000 "
                      "y 80.000 unidades; el rival, con 40.000 unidades, es un 36 por ciento más barato.")
    xs = [84 + i * 76 for i in range(4)]
    py = lambda c: 240 - (c - 50) * 2.2
    for c in (60, 90, 120):
        s.line(64, py(c), 330, py(c), color="light", sw=1)
        s.text(58, py(c) + 4, "%d" % c, size=10, color="muted", anchor="end")
    s.line(64, 240, 330, 240, color="muted")
    s.line(64, 56, 64, 240, color="muted")
    s.vtext(22, 148, "coste unitario (€)", size=10.5)
    costs = [120 * 0.8 ** i for i in range(4)]
    pts = [(x, py(c)) for x, c in zip(xs, costs)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    for i, ((x, y), c) in enumerate(zip(pts, costs)):
        s.circle(x, y, 4.5, tone="solid_orange" if i in (0, 3) else ("solid_red" if i == 2 else "solid_blue"))
        s.text(x, 256, ["10.000", "20.000", "40.000", "80.000"][i], size=10, color="muted")
    s.text(pts[0][0] + 9, pts[0][1] - 6, "nosotros hoy: 120 €", size=10, bold=True, color="orange", anchor="start")
    s.text(pts[1][0] + 9, pts[1][1] - 6, "96 €", size=10, bold=True, color="blue", anchor="start")
    s.text(pts[2][0] + 9, pts[2][1] - 10, "rival hoy: 76,80 €", size=10, bold=True, color="red", anchor="start")
    s.text(pts[3][0] - 8, pts[3][1] + 20, "llegamos a 61,44 € con 80.000", size=10, bold=True, color="orange", anchor="end")
    s.text(197, 276, "Unidades acumuladas (cada paso duplica)", size=10.5, bold=True)
    s.text(322, 70, "−20% por duplicación", size=10, bold=True, color="blue", anchor="end")
    _calc(s, 352, 26, 278, [
        ("Cada duplicación", "coste unitario × 0,8 en una curva del 80%"),
        ("Rival en 40.000: dos duplicaciones", "120 × 0,8 × 0,8 = **76,80 €** (−36%)"),
        ("Nuestro objetivo, 61,44 €", "120 × 0,8³: tres duplicaciones = **80.000**"),
        ("Para entonces", "el rival habrá bajado más por la curva"),
        ("Por tanto", "no ganamos en coste: **diferenciar o enfocar**"),
    ], size=10.5)
    return s.render()


def calc_road_maps():
    s = Svg(640, 272, "Cosechar o vender en un fabricante ficticio de mapas de carreteras impresos: cosechar da 4, 3, 2 y 1,5 millones de euros en cuatro años, "
                      "que valen 8,6 millones hoy al 10 por ciento, menos que una oferta de 9 millones.")
    xs = [220 + t * 62 for t in range(4)]
    s.text(20, 26, "Año", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in enumerate(xs):
        s.text(x, 26, "%d" % (t + 1), size=10.5, bold=True, color="muted")
    rows = [("Caja de la cosecha (M€)", ["4,0", "3,0", "2,0", "1 + 0,5"], "fg", False),
            ("Factor al 10%", [_d(1 / 1.1 ** (t + 1), 3) for t in range(4)], "fg", False),
            ("Valor hoy (M€)", [_d(c / 1.1 ** (t + 1), 2) for t, c in enumerate([4, 3, 2, 1.5])], "green", True)]
    for i, (lab, vals, c, b) in enumerate(rows):
        y = 52 + i * 26
        s.line(14, y - 17, 440, y - 17, color="light", sw=1)
        s.text(20, y, lab, size=10.5, bold=True, anchor="start")
        for x, v in zip(xs, vals):
            s.text(x, y, v, size=10.5, color=c, bold=b)
    s.line(14, 117, 440, 117, color="light", sw=1)
    _calc(s, 20, 134, 420, [
        ("Diagnóstico", "declive estructural, desfavorable, sin fortalezas: **desinversión rápida**"),
        ("Descontar la cosecha", "3,64 + 2,48 + 1,50 + 1,02 = **8,6 M€** (activos vendidos en el año 4)"),
        ("Comparar", "8,6 M€ < 9,0 M€ de oferta: **vender ya**, mientras un consolidador paga"),
    ], size=10.5, tone="green")
    s.text(552, 26, "M€ de hoy", size=10.5, bold=True, color="muted")
    base, k = 232, 20
    y = base
    for t, v in enumerate([4 / 1.1, 3 / 1.1 ** 2, 2 / 1.1 ** 3, 1.5 / 1.1 ** 4]):
        h = v * k
        s.rect(482, y - h, 56, h, fill="green" if t % 2 == 0 else "green_s", stroke="green", rx=0, opacity=0.85 if t % 2 == 0 else None)
        s.text(510, y - h / 2 + 4, _d(v, 2), size=10, bold=True, color="white" if t % 2 == 0 else "green")
        y -= h
    s.text(510, y - 6, "8,6", size=11, bold=True, color="green")
    s.rect(562, base - 9 * k, 56, 9 * k, fill="blue", stroke="blue", rx=0, opacity=0.85)
    s.text(590, base - 9 * k - 6, "9,0", size=11, bold=True, color="blue")
    s.line(472, base, 628, base, color="muted")
    s.text(510, base + 14, "cosechar", size=10, color="muted")
    s.text(590, base + 14, "oferta", size=10, color="muted")
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="Costes, diferenciación o enfoque: las estrategias genéricas de Porter",
        lead="Un negocio solo gana por encima de la media de dos formas: con un coste menor o con un precio mayor por algo único; en todo el mercado o en un nicho.",
        mini=mini_generic(),
        gl="Dos fuentes (bajo coste, singularidad) × dos ámbitos (amplio, reducido); sin ninguna, la empresa queda a mitad de camino.",
        steps=[dict(
            id="u6-generic",
            title="Dos formas de ganar más que el sector",
            kp="Una empresa tiene <b>ventaja competitiva</b> cuando obtiene de forma sostenida una rentabilidad mayor que la de sus rivales. Porter "
               "muestra que solo hay dos formas de conseguirla, un coste más bajo o un precio más alto por algo único, y que cada una puede buscarse "
               "en todo el mercado o en un nicho. Elegir entre estas <b>estrategias competitivas genéricas</b> es el núcleo de la estrategia competitiva.",
            fig=B.fig_frame("es"),
            ft="El marco: dos fuentes de ventaja × dos ámbitos",
            side=["La matriz cruza la fuente de la ventaja con cuánto mercado atiende la empresa; las barras muestran que ambas vías actúan sobre margen = precio − coste unitario."],
            cap="Las estrategias genéricas de Porter y las dos palancas del margen sobre las que actúan, sin cifras: el caso de abajo les pone números.",
            pts=[
                ("Por qué solo hay dos palancas", "El margen de cada unidad es su precio menos su coste unitario, así que una empresa solo puede ganar "
                 "más que sus rivales con un coste más bajo o cobrando un precio más alto. Todo lo demás en esta unidad sirve para construir una de esas "
                 "dos diferencias (la cadena de valor, 6.2.1) o para protegerla (las cinco fuerzas, 6.3.1). Además, la diferencia debe durar: una ventaja "
                 "que los rivales copian en un año es una salida adelantada, no una ventaja."),
                ("Liderazgo en costes", "El líder en costes busca ser el productor de menor coste de todo el sector y cobrar un precio cercano a la media, "
                 "de modo que su diferencia de coste se convierte en más margen, y en una guerra de precios puede bajar más que nadie y seguir ganando "
                 "dinero. El coste bajo sale de la escala, de la curva de experiencia y de procesos sin nada que el cliente medio no valore, y por eso esta "
                 "estrategia persigue cuota y productos estándar. Su límite es el producto: el cliente tiene que seguir viéndolo comparable, o el líder "
                 "tendrá que hacer descuentos hasta perder su ventaja de coste."),
                ("Diferenciación", "El diferenciador ofrece algo que los clientes de todo el mercado valoran y no encuentran en otro sitio, y cobra un "
                 "sobreprecio por ello. La singularidad siempre cuesta algo, mejores insumos, servicio, marca, así que la prueba no es que el precio sea alto "
                 "sino que el sobreprecio supere el coste extra de ser único. Como los clientes fieles tienen menos alternativas reales, la diferenciación "
                 "también suaviza la rivalidad y el poder del cliente: así protege el margen."),
                ("Enfoque en costes y enfoque en diferenciación", "El enfoque aplica una de las dos lógicas a un solo segmento, nicho o región que los rivales generalistas atienden mal, porque "
                 "su oferta está pensada para el cliente medio. No es una tercera fuente de beneficio: dentro del nicho la empresa sigue necesitando un "
                 "coste más bajo (enfoque en costes) o una singularidad por la que valga la pena pagar (enfoque en diferenciación). Su fuerza es el ajuste "
                 "con un segmento y su debilidad, el tamaño: si el nicho se reduce o un rival generalista se adapta a él, la ventaja desaparece."),
                ("Atrapado a mitad de camino", "La empresa que intenta ser barata y especial a la vez sin liderar ninguna de las dos acaba con un precio "
                 "medio y un coste por encima de la media: el menor margen del sector y ninguna defensa cuando bajan los precios. La curva en U de Porter "
                 "(el dibujo pequeño de este capítulo) muestra una rentabilidad alta en los dos extremos y la más baja en medio. La salida es elegir, bajar "
                 "el coste al nivel del líder o invertir en una singularidad que el cliente pague, y el curso insiste en hacerlo."),
            ],
            how=["Para usar el marco en un caso, nombra la estrategia y demuéstrala con las dos comparaciones en las que se apoya: el precio de la empresa "
                 "frente al de sus rivales y su coste unitario frente al de ellos. Después localiza en la cadena de valor dónde se construye la diferencia "
                 "(6.2.1) y comprueba si resiste las cinco fuerzas (6.3.1)."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks vende el café como una experiencia: la cafetería como “tercer lugar” entre la casa y el trabajo, granos de arábica que tuesta "
                "ella misma, bebidas preparadas al momento por baristas formados, tiendas propias en zonas de paso y una app de fidelización. Sus rivales "
                "ocupan las otras casillas de la matriz de Porter: McDonald's llevó el espresso a precios de comida rápida con McCafé, los supermercados "
                "venden cápsulas para casa y los tostadores de especialidad atienden a los entendidos. El caso gira en torno a una pregunta: ¿seguirán los "
                "clientes pagando el sobreprecio? Starbucks respondió a McCafé sin bajar sus precios: vendió una segunda marca más barata, Seattle's Best, a "
                "través de Burger King y Subway, y en 2008 cerró sus tiendas de EE. UU. una tarde para volver a formar a sus baristas. Los euros por taza de "
                "las diapositivas son ilustrativos, elegidos para que se vea cada punto de la teoría."]),
            figs=[
                dict(case=True, t="Estrategias genéricas: Starbucks es el diferenciador amplio del café", fig=B.ex_tree("es"),
                     cap="Dos preguntas, la fuente de la ventaja y después el ámbito, sitúan a cada competidor del mercado del café; posiciones leídas del caso, no cuotas de mercado.",
                     side=["Starbucks responde singularidad y todo el mercado. Las cadenas intermedias no responden ninguna de las dos: no tienen ventaja de coste ni sobreprecio en que apoyarse."]),
                dict(case=True, t="Dos palancas: McCafé gana con su coste y Starbucks con su precio", fig=B.ex_gaps("es"),
                     cap="Precio y coste unitario de cada competidor medidos desde los 2,50 € y 2,10 € de la cafetería media (euros ilustrativos); la barra sólida es la palanca que paga.",
                     side=["El margen extra de McCafé sale de su coste, 0,40 € bajo la media; el de Starbucks, de su precio, 1,00 € sobre ella. La cadena intermedia solo añade coste."]),
                dict(case=True, t="Liderazgo en costes: McCafé cobra menos que la media y gana más", fig=B.ex_cost("es"),
                     cap="De dónde sale la ventaja de coste de McCafé, 0,40 € por taza (reparto ilustrativo).",
                     side=["Cada ahorro es un inductor de coste de la cadena de valor (6.2.1). Un coste un 19% inferior a la media paga un precio un 8% inferior y aún deja más margen."]),
                dict(case=True, t="Diferenciación: 1,20 € de sobreprecio frente a 1,10 € de singularidad", fig=B.ex_premium("es"),
                     cap="Una taza en McCafé y en Starbucks: el coste extra de cada fuente de singularidad frente al sobreprecio (ilustrativo).",
                     side=["El sobreprecio frente al líder en costes debe superar el coste extra de ser único. El colchón es fino: Starbucks defiende la experiencia, no el precio."]),
                dict(case=True, t="A mitad de camino: un recorte del 12% solo hunde a la cadena intermedia", fig=B.ex_price_war("es"),
                     cap="Márgenes por taza cuando McCafé y las cápsulas de supermercado fuerzan un recorte del 12% (el ejemplo resuelto 1 de esta unidad usa las mismas cifras).",
                     side=["El coste del líder y los clientes fieles del diferenciador absorben el recorte; la cadena intermedia no tiene ninguno (poder del cliente, 3.3.1)."]),
            ],
            trap="El enfoque no es una tercera forma de ganar dinero, y un precio alto no es diferenciación: si el cliente no percibe el valor extra, la "
                 "empresa está en la ruta 6 del reloj de Bowman (6.4.1), cobrando más por lo mismo.",
            sm=["<b>Margen = precio − coste</b>: el líder en costes gana por el coste y el diferenciador por el precio; a mitad de camino no se gana por ninguno.",
                "Demuestra la estrategia con dos comparaciones: precio frente a los rivales y coste frente a los rivales. Starbucks = diferenciación amplia."],
            rule="Elige coste o diferenciación, amplio o reducido, y demuéstralo con precio y coste frente a los rivales.",
        )],
    ),
    dict(
        title="De dónde sale la ventaja: la cadena de valor, actividad a actividad",
        lead="El bajo coste y la singularidad se construyen en actividades concretas de la cadena de valor; la tecnología digital añade nuevas palancas a ambos.",
        mini=mini_sources(),
        gl="Cada actividad puede bajar el coste (escala, experiencia, ubicación) o añadir singularidad (insumos, calidad, imagen, servicio).",
        steps=[dict(
            id="u6-sources",
            title="Inductores de coste e inductores de singularidad a lo largo de la cadena de valor",
            kp="Una estrategia genérica dice dónde quiere situarse la empresa; la <b>cadena de valor</b> (4.2.1) muestra dónde se construye de verdad "
               "la ventaja. Cada actividad puede gestionarse para <b>bajar su coste</b> o para <b>añadir una singularidad</b> por la que el cliente "
               "paga, y la diferencia de coste o el sobreprecio de la empresa es la suma de esas decisiones, actividad a actividad. Demostrar una "
               "ventaja en un caso es señalar las actividades que la crean.",
            fig=B.fig_chain("es"),
            ft="Inductores de coste y de singularidad en cada actividad de la cadena",
            side=["Cada columna es una actividad primaria: encima, cómo baja su coste un líder en costes; debajo, cómo la hace única un "
                  "diferenciador. La empresa elige columna a columna."],
            cap="La cadena de valor de Porter con los dos tipos de inductor en cada actividad primaria y en las de apoyo, dibujada sin ninguna empresa.",
            pts=[
                ("La cadena localiza la ventaja", "La estrategia genérica (6.1.1) nombra la diferencia que busca la empresa, un coste más bajo o un "
                 "precio más alto; la cadena de valor (4.2.1) muestra dónde se construye esa diferencia. Cada una de las cinco actividades primarias y "
                 "de las cuatro de apoyo tiene un coste y puede añadir algo que el cliente valora, y el margen es lo que paga el cliente menos el coste "
                 "de todas ellas. Una diferencia de coste o un sobreprecio es, por tanto, la suma de muchas diferencias pequeñas, actividad a actividad, "
                 "y así es como se demuestra una ventaja en lugar de afirmarla. También explica por qué una ventaja bien construida es difícil de "
                 "copiar: el rival tiene que igualar un sistema de actividades que encajan entre sí, no un truco aislado (VRIO, 4.3.1)."),
                ("Inductores de coste", "Un inductor de coste es un factor estructural que fija el coste de una actividad: la escala, que reparte los "
                 "costes fijos y compra en mejores condiciones; la utilización de la capacidad; la ubicación, cerca de insumos baratos o en una red "
                 "densa; el diseño del producto y del proceso, con menos piezas, pasos y opciones; y una estructura ligera. El líder en costes gestiona "
                 "cada actividad con estos inductores, y por eso acepta una oferta más estrecha y estándar: cada opción que elimina es un coste que deja "
                 "de soportar. Un inductor solo crea ventaja si los rivales no pueden alcanzarlo con la misma facilidad; un poder de compra que tiene "
                 "cualquier rival grande es paridad, no liderazgo."),
                ("La curva de experiencia", "El inductor de coste más fuerte en muchos sectores es el aprendizaje: trabajadores, procesos y "
                 "proveedores mejoran con la producción acumulada. En una curva del 80%, cada duplicación del volumen acumulado baja el coste unitario "
                 "un 20%, de modo que 100 € con 1.000 unidades pasan a 80 € con 2.000, 64 € con 4.000 y 51 € con 8.000. La empresa con más volumen "
                 "acumulado tiene el coste más bajo; por eso los líderes en costes persiguen la cuota y por eso la matriz BCG (4.5.1) usa la cuota "
                 "relativa como aproximación del coste relativo. La curva deja de proteger cuando cambia la tecnología, porque el proceso nuevo empieza "
                 "su propia curva y la experiencia antigua vale poco, y cuando la carrera por el volumen vuelve a la empresa demasiado rígida para "
                 "seguir a la demanda."),
                ("Inductores de singularidad", "Un inductor de singularidad es lo que hace que una actividad valga más para el cliente: mejores "
                 "insumos, menos defectos, funciones que el rival no tiene, imagen, la ubicación adecuada, un servicio más rápido o más personal. Junto "
                 "con la eficiencia, el lado del coste, forman los cuatro pilares de la ventaja: eficiencia, calidad, innovación y respuesta al cliente. Un "
                 "diferenciador gasta en los inductores que el cliente ve y está dispuesto a pagar, y la prueba es la de 6.1.1: el sobreprecio que "
                 "consiguen debe superar lo que cuestan. La singularidad construida en varias actividades que se refuerzan entre sí dura más que una "
                 "sola función, que un rival puede copiar en una temporada."),
                ("Interrelaciones y renuncias", "Las actividades están interrelacionadas: una decisión en una cambia el coste o el valor de otra, y "
                 "una misma actividad puede gestionarse para el bajo coste o para la singularidad, pero rara vez para las dos cosas. Por eso un "
                 "diferenciador sigue controlando el coste, pero solo en las actividades que el cliente no nota, y por eso un líder en costes no puede "
                 "bajar la calidad por debajo de lo que el cliente acepta como comparable. El movimiento peligroso es un ahorro en una actividad "
                 "visible: baja el coste unitario, pero quita parte de lo que justificaba el sobreprecio. Hay que evaluarlo como una subida de precio, "
                 "frente a la parte de los clientes que la empresa puede permitirse perder (punto muerto, 5.2.1)."),
                ("Palancas digitales", "La tecnología digital añade palancas a las tres estrategias. En coste, reduce los costes de transacción, con "
                 "pedidos y pagos que no necesitan personal, y elimina intermediarios. En diferenciación, permite la personalización masiva y ofertas "
                 "personales basadas en los datos del cliente. En enfoque, permite a una empresa pequeña llegar online a un nicho disperso y responderle "
                 "deprisa. Como cualquier rival puede comprar las mismas herramientas, una palanca digital rara vez crea ventaja por sí sola: la crea "
                 "cuando refuerza las actividades en las que ya se apoya la estrategia, y puede erosionarla cuando su rapidez desplaza la experiencia "
                 "por la que pagaba el cliente."),
            ],
            how=["En la respuesta a un caso no hay que recitar las nueve actividades. Se parte de la estrategia nombrada en 6.1.1 y se toman las tres "
                 "o cuatro actividades en las que el caso da evidencia: se dice si la empresa baja ahí el coste o añade singularidad, con el hecho que "
                 "lo demuestra. Después se busca una interrelación, un ahorro que toca lo que el cliente ve, y se pone a prueba con cifras."],
            case=dict(name="Starbucks", ctx=[
                "El sobreprecio de Starbucks no es una sola característica, sino una cadena de decisiones. Compra solo café arábica con sus propias "
                "normas de compra ética, lo tuesta en sus propias plantas, hace que baristas formados preparen cada bebida al momento, gestiona ella "
                "misma la mayoría de sus tiendas de EE. UU. en lugar de franquiciarlas e, históricamente, ha gastado poco en publicidad: la marca la "
                "llevan las tiendas, los vasos y, más tarde, su app Rewards. Todo eso cuesta dinero, así que el resto de la cadena tiene que "
                "gestionarse para el coste. En febrero de 2007 Howard Schultz avisó en un memorando interno de que algunas medidas de eficiencia, como "
                "las cafeteras automáticas que tapaban al barista y las bolsas selladas que dejaban la tienda sin aroma a café, estaban convirtiendo la "
                "experiencia en un producto básico; un año después, de vuelta como consejero delegado, cerró las tiendas de EE. UU. tres horas para "
                "volver a formar a los baristas. Los euros por taza son ilustrativos y los mismos que en 6.1.1."]),
            figs=[
                dict(t="El cálculo: la curva de experiencia del 80%", fig=calc_experience(),
                     cap="Nuestra empresa con 10.000 unidades y un rival con 40.000 en la misma curva del 80% (ejemplo resuelto 3): cada duplicación de la producción baja el coste unitario un 20%.",
                     side=["Cada paso a la derecha duplica la producción acumulada y baja el coste un 20%; el rival, con cuatro veces nuestro "
                           "volumen, ya es un 36% más barato."]),
                dict(case=True, t="Inductores de singularidad: Starbucks gasta donde mira el cliente",
                     fig=B.ex_sight("es"),
                     cap="Las actividades de Starbucks divididas por lo que ve el cliente: el coste extra por taza sobre la taza básica de McCafé encima de "
                         "la línea, los ahorros debajo (euros ilustrativos).",
                     side=["Los 1,10 € de singularidad están en el café, la tienda y el barista, que el cliente ve en cada visita; compras, tueste, "
                           "entregas y publicidad van al coste."]),
                dict(case=True, t="Interrelaciones: las cafeteras ahorran coste pero tapan al barista", fig=B.ex_linkage("es"),
                     cap="Un cambio en operaciones con dos efectos opuestos, según el memorando de Howard Schultz de 2007; el cálculo es ilustrativo.",
                     side=["Un ahorro que el cliente ve se evalúa como una subida de precio: con un margen de 0,80 € en lugar de 0,70 €, perder más "
                           "de una taza de cada ocho deja menos beneficio."]),
            ],
            trap="No hay que recitar la cadena de valor en general: cada actividad se liga a la estrategia con un hecho del caso. Y un ahorro no es "
                 "siempre una buena noticia para un diferenciador: un recorte que el cliente ve es un recorte del sobreprecio, del mismo modo que un "
                 "líder en costes no puede bajar la calidad por debajo de lo que el cliente acepta.",
            sm=["Inductores de coste: escala, curva de experiencia (−20% por duplicación en una curva del 80%), ubicación, diseño sencillo, estructura "
                "ligera. De singularidad: insumos, calidad, innovación, imagen, servicio.",
                "Starbucks: 1,10 € de coste extra por taza en café, tiendas y baristas; un ahorro que el cliente ve (cafeteras automáticas, 2007) se "
                "evalúa como una subida de precio."],
            rule="Cada ventaja que se afirme debe apuntar a una actividad de la cadena de valor y a un hecho del caso.",
        )],
    ),
    dict(
        title="¿Protege la ventaja el margen? Cada estrategia frente a las cinco fuerzas",
        lead="Una buena estrategia genérica protege el margen de las cinco fuerzas; cada una también fracasa de formas típicas.",
        mini=mini_risks(),
        gl="El bajo coste y la singularidad protegen el margen de las cinco fuerzas, hasta que se copian o se erosionan.",
        steps=[dict(
            id="u6-risks",
            title="Cómo se defiende cada estrategia genérica y cómo fracasa",
            kp="Una estrategia genérica solo es una ventaja si protege el margen de las <b>cinco fuerzas</b> de Porter (3.3.1): rivales, entrantes, "
               "clientes, proveedores y sustitutivos intentan quedarse con una parte. El liderazgo en costes se defiende con el <b>precio</b>, la "
               "diferenciación con la <b>fidelidad</b> y el enfoque con su ajuste a un segmento. Ponerla a prueba fuerza a fuerza, y nombrar cómo suele "
               "fracasar (sus desventajas), es la forma de juzgar si la ventaja durará.",
            fig=B.fig_shields("es"),
            ft="Cada estrategia genérica frente a las cinco fuerzas, y cómo fracasa",
            side=["Cada fila muestra cómo se defiende cada estrategia de una fuerza; la fila roja, cómo suele fracasar cada una, casi siempre por la "
                  "fuerza de la que peor se defiende."],
            cap="Cómo defienden el margen el liderazgo en costes, la diferenciación y el enfoque frente a cada fuerza (celdas blancas), y sus riesgos "
                "típicos (fila roja).",
            pts=[
                ("Liderazgo en costes: defensa por precio", "El líder en costes puede fijar su precio en un nivel en el que los rivales dejan "
                 "de ganar dinero y él sigue teniendo margen, así que una guerra de precios hace daño primero a los demás. Los clientes solo pueden "
                 "bajar su precio hasta el coste del siguiente rival más eficiente, lo que deja intacta su ventaja; la escala y la experiencia son una "
                 "barrera de coste que los entrantes deben superar antes de ganar nada; y un coste bajo deja margen para absorber una subida de los "
                 "insumos. Los sustitutivos atraen menos porque su precio ya es bajo. Todas estas defensas duran exactamente lo que dure la diferencia de coste."),
                ("Diferenciación: defensa por fidelidad", "Los clientes que valoran algo único tienen menos alternativas reales y comparan "
                 "menos los precios, lo que suaviza a la vez la rivalidad y el poder del cliente. La fidelidad a la marca es una barrera que los "
                 "entrantes tienen que pagar para superar, y el margen más alto deja espacio para absorber una subida de un proveedor o para "
                 "trasladarla al precio. La defensa vive en la percepción del cliente: solo aguanta mientras el cliente ve la diferencia, y por eso un "
                 "diferenciador atacado defiende la experiencia en lugar de bajar el precio."),
                ("Enfoque: defensa por ajuste", "Una empresa enfocada atiende a un segmento mejor que los rivales generalistas porque toda su "
                 "cadena de valor está pensada para ese cliente. Dentro del nicho toma prestada una de las dos defensas, un coste más bajo o una "
                 "singularidad que el segmento paga, y su conocimiento especializado disuade a los entrantes. Su punto débil es el tamaño: con poco "
                 "volumen compra peor a los proveedores, así que el margen tiene que salir del ajuste, no de la escala."),
                ("Riesgos del liderazgo en costes", "La ventaja en costes fracasa de formas típicas: los rivales copian el proceso o alcanzan la misma "
                 "escala; se encarece el insumo del que depende, como la energía o la mano de obra de un país; una tecnología nueva empieza otra curva "
                 "de experiencia y deja sin valor la anterior; y la obsesión por el volumen y los productos estándar vuelve a la empresa demasiado "
                 "rígida para ver que el cliente ya quiere otra cosa. Una ventaja basada en un único insumo barato es la más frágil de todas."),
                ("Riesgos de la diferenciación", "La singularidad fracasa cuando el cliente deja de valorarla o recibe más de la que quiere, cuando el "
                 "sobreprecio crece más que la diferencia que percibe (una recesión lo hace de golpe), cuando los rivales copian lo visible a un precio "
                 "menor, y cuando las extensiones de línea o el crecimiento rápido diluyen la marca. La imitación y los sustitutivos suelen romper "
                 "primero la defensa, porque dan al cliente casi todo el valor por menos dinero. Entonces falla la prueba de 6.1.1: el sobreprecio cae "
                 "por debajo del coste extra de la singularidad y el diferenciador gana menos por unidad que el líder en costes."),
                ("Riesgos del enfoque", "Una empresa enfocada pierde cuando su ventaja en coste se erosiona porque el segmento es demasiado pequeño para "
                 "dar escala, cuando los rivales generalistas adaptan su oferta al nicho, cuando nuevos entrantes enfocados lo dividen aún más o cuando "
                 "el propio nicho se reduce. Su defensa es más estrecha que la de una estrategia amplia y hay que renovarla a medida que cambia el segmento."),
            ],
            how=["En un caso, se toma la estrategia nombrada en 6.1.1 y se escribe una frase por fuerza: ¿la contiene la estrategia, y con qué hecho? "
                 "Después se nombra el riesgo principal, la fuerza con más probabilidades de romper la defensa, y se le pone una cifra: cuánto margen "
                 "se pierde si esa fuerza aprieta."],
            case=dict(name="Starbucks", ctx=[
                "Todas las fuerzas han puesto a prueba la diferenciación de Starbucks. Los rivales copiaron el producto central: Dunkin' añadió bebidas "
                "de espresso en los años 2000 y McDonald's extendió las bebidas de espresso de McCafé por todo EE. UU. en 2008 y 2009, a precios más "
                "bajos. Los sustitutivos crecieron en casa con las máquinas de cápsulas, y Starbucks respondió vendiendo su propio café para casa: el "
                "soluble VIA desde 2009 y las cápsulas K-Cup desde 2011. La recesión de 2008 hizo además que el sobreprecio pareciera excesivo, justo "
                "cuando el crecimiento rápido había estirado la marca. Los entrantes, los clientes y los proveedores, en cambio, rara vez la han "
                "apretado: la marca y la red de tiendas son difíciles de igualar, millones de clientes individuales tienen poco poder y el margen "
                "absorbe las subidas del precio del arábica. Los euros por taza son ilustrativos y los mismos que en 6.1.1."]),
            figs=[
                dict(case=True, t="Diferenciación: defensa por fidelidad; rivales y sustitutivos la atraviesan",
                     fig=B.ex_pressure("es"),
                     cap="Las cinco fuerzas presionando el sobreprecio de Starbucks, cada una con un hecho del caso: la fidelidad detiene a tres en el anillo.",
                     side=["Rivales y sustitutivos pasaron porque daban casi todo el valor por menos: la imitación y los sustitutivos, los dos "
                           "riesgos que un diferenciador debe vigilar."]),
                dict(case=True, t="Riesgos de la diferenciación: con menos de 1,10 €, McCafé gana más por taza",
                     fig=B.ex_imitation("es"),
                     cap="El margen por taza de Starbucks frente al sobreprecio que puede cobrar sobre McCafé, con las cifras por taza de 6.1.1 (ilustrativas).",
                     side=["Cada 10 céntimos de sobreprecio perdidos son una séptima parte del margen de Starbucks. Por eso respondió a McCafé "
                           "formando de nuevo a sus baristas, no bajando el precio."]),
            ],
            trap="No hay que decir que una estrategia es buena en general: es buena frente a fuerzas concretas, y el riesgo que hay que nombrar es la "
                 "fuerza con más probabilidades de romperla. Una ventaja en costes basada en un único insumo barato, o un sobreprecio que descansa en "
                 "rasgos que los rivales pueden copiar, es frágil.",
            sm=["El <b>coste</b> se defiende con el precio (aguanta guerras de precios, resiste a los clientes, la escala frena la entrada); la "
                "<b>diferenciación</b>, con la fidelidad (menos alternativas, margen de maniobra); el <b>enfoque</b>, con el ajuste.",
                "Riesgos: imitación, insumos más caros, experiencia obsoleta (coste); sobreprecio excesivo, copias, marca diluida (diferenciación); "
                "nicho demasiado pequeño (enfoque). Starbucks: un sobreprecio de menos de 1,10 € sobre McCafé ya no compensa."],
            rule="Poner a prueba la estrategia fuerza a fuerza y nombrar su riesgo principal con un hecho del caso.",
        )],
    ),
    dict(
        title="El reloj de Bowman: precio frente a valor percibido",
        lead="El cliente compara dos cosas, el precio y el valor percibido; el reloj estratégico las convierte en ocho rutas, tres de las cuales fracasan.",
        mini=mini_bowman(),
        gl="Ocho rutas según precio y valor percibido: funcionan las de precio, la híbrida y la diferenciación; subir el precio sin valor fracasa.",
        steps=[dict(
            id="u6-bowman",
            title="Ocho rutas en el reloj estratégico",
            kp="El reloj estratégico de Bowman mira la estrategia competitiva con los ojos del cliente. El cliente compara dos cosas, el "
               "<b>precio</b> que paga y el <b>valor añadido</b> que percibe, frente a la media del mercado, y las ocho direcciones en las que una "
               "empresa puede moverse desde esa media son ocho rutas: de precio, híbrida, de diferenciación y tres que suelen fracasar. Donde la "
               "matriz de Porter (6.1.1) parte del coste de la empresa, el reloj parte de la percepción del cliente.",
            fig=B.fig_clock("es"),
            ft="El reloj de Bowman: ocho rutas según precio y valor percibido",
            side=["Cada ruta es una dirección desde la media del mercado: arriba, más valor percibido; a la derecha, más precio. Las rutas "
                  "6, 7 y 8 cobran más o dan menos sin compensarlo."],
            cap="El reloj estratégico: el precio en el eje horizontal y el valor añadido percibido en el vertical; el cuarto sombreado reúne las "
                "rutas que suelen fracasar.",
            pts=[
                ("Dos ejes, juzgados por el cliente", "El reloj mide el precio y el valor añadido percibido en relación con la media del mercado, tal "
                 "como los ve el cliente. El valor percibido es lo que el cliente cree que recibe, calidad, imagen, servicio, comodidad, y puede ser "
                 "distinto de la calidad real o del coste de ofrecerlo. Una ruta es una dirección de movimiento desde la media, y una posición solo dura "
                 "mientras los rivales no se mueven: cuando se mueven, la media se mueve con ellos."),
                ("Rutas de precio (1 y 2)", "La ruta 1, sin adornos, ofrece un producto básico al precio más bajo a los clientes que deciden solo por "
                 "precio; la ruta 2 ofrece más o menos el mismo valor percibido que los rivales a un precio menor. Las dos necesitan una estructura de "
                 "costes que pague el precio bajo, así que se apoyan en el liderazgo en costes (6.1.1): una empresa en la ruta 2 sin el coste más bajo "
                 "empieza una guerra de precios que no puede ganar, porque los rivales pueden seguirla y nada en el valor retiene al cliente."),
                ("La ruta híbrida (3)", "La ruta 3 ofrece más valor percibido a menor precio, la combinación contra la que advertía Porter. Funciona "
                 "cuando el modelo de negocio da las dos cosas a la vez, de modo que el coste bajo y el valor extra salen de las mismas decisiones: por "
                 "ejemplo, el cliente hace parte del trabajo, o la escala se concentra en las pocas cosas que el cliente más valora. Es la ruta de los "
                 "aspirantes que más deprisa ganan cuota y la más difícil de contestar para los establecidos."),
                ("Rutas de diferenciación (4 y 5)", "La ruta 4 ofrece más valor percibido a un precio igual o mayor al mercado amplio; la ruta 5 "
                 "ofrece mucho más valor a un segmento con un sobreprecio claro, el enfoque en diferenciación de 6.1.1. Las dos funcionan solo mientras "
                 "la diferencia de valor que percibe el cliente sea al menos tan grande como la diferencia de precio. La empresa tiene que renovar lo "
                 "que la hace distinta: si los rivales lo copian, o ella misma lo diluye, se desliza hacia la ruta 6 sin tocar su precio."),
                ("Rutas de fracaso (6, 7 y 8)", "La ruta 6 sube el precio sin más valor, y solo funciona si los rivales también suben; la ruta 7 sube "
                 "el precio y baja el valor, algo que solo aguanta un monopolio; la ruta 8 recorta el valor al mismo precio y pierde cuota en cuanto el "
                 "cliente lo nota. Las empresas rara vez eligen estas rutas: caen en ellas cuando su valor percibido se queda atrás, por imitación, por "
                 "una marca diluida o por descuidar la calidad, y por eso el reloj se lee a lo largo del tiempo, no una sola vez."),
                ("Relación valor-precio", "Para situar a las empresas con cifras se construyen índices con la media del mercado en 100, tanto para el "
                 "precio como para el valor percibido, y se divide el valor entre el precio. Por encima de 1, el cliente recibe más de lo que paga y la "
                 "empresa debería ganar cuota; por debajo de 1, está en la zona de fracaso o cerca de ella. El cociente une el reloj con la prueba de "
                 "Porter: el índice de precio de un diferenciador puede estar muy por encima de 100 siempre que su índice de valor esté aún más arriba."),
            ],
            how=["En un caso, se sitúa a la empresa y a dos o tres rivales en el reloj con índices construidos con datos del caso (listas de precios, "
                 "valoraciones, reseñas, evolución de la cuota), se calcula la relación valor-precio de cada uno y se dice hacia dónde se desliza cada "
                 "cual. Una empresa que pierde cuota sin cambiar su precio suele deslizarse hacia la ruta 6 o la 8: el remedio es recuperar el valor "
                 "percibido o bajar el precio."],
            case=dict(name="Starbucks", ctx=[
                "Visto desde el cliente, el mercado del café se reparte por todo el reloj. Las cápsulas de supermercado dan la taza más barata en casa, "
                "McDonald's vende bebidas de espresso con la marca McCafé a precios de comida rápida, las cadenas intermedias cobran más o menos el "
                "precio medio por una experiencia corriente, Starbucks cobra un sobreprecio claro por su experiencia y los tostadores de especialidad "
                "cobran aún más por café de origen único. En 2007 y 2008 la posición de la propia Starbucks se movió: Howard Schultz avisó de que la "
                "experiencia se estaba diluyendo, McCafé estrechó la diferencia a un precio menor y, con la recesión, cayeron las ventas comparables "
                "de Starbucks en EE. UU. Los precios salen de 6.1.1, con los 2,50 € de la cafetería media como 100; las notas de valor percibido son "
                "ilustrativas."]),
            figs=[
                dict(case=True, t="Precio y valor: Starbucks da más de lo que cobra, la intermedia menos",
                     fig=B.ex_dumbbell("es"),
                     cap="Índice de precio e índice de valor percibido de cada competidor, con la cafetería media en 100; precios de las tazas del primer "
                         "capítulo, notas de valor ilustrativas.",
                     side=["Si el punto de valor queda a la derecha del de precio, el cliente recibe más de lo que paga. La cadena intermedia cobra el "
                           "precio medio por menos: ruta 8."]),
                dict(case=True, t="Rutas de fracaso: la relación valor-precio de Starbucks cayó de 1,07 a 0,93", fig=B.ex_vfm("es"),
                     cap="Índices de precio y de valor percibido con la cafetería media en 100; precios de 6.1.1, notas de valor ilustrativas (el "
                         "ejemplo resuelto 4 usa el mismo método).",
                     side=["El índice de precio no se movió; el de valor, sí: un diferenciador puede caer en la zona de fracaso sin tocar su precio, y "
                           "el remedio es reconstruir el valor."]),
            ],
            trap="Bowman usa el valor <b>percibido</b>, no la calidad real ni el coste: un producto mejor hecho está en la ruta 8 si el cliente no lo "
                 "nota. Y la ruta 1 es una estrategia válida para clientes sensibles al precio, no un fracaso; las rutas de fracaso son la 6, la 7 y la 8.",
            sm=["Dos ejes, tal como los ve el cliente: precio y valor percibido. Rutas 1–2, precio; 3, híbrida; 4–5, diferenciación; 6, 7 y 8 fracasan.",
                "Relación valor-precio = índice de valor / índice de precio (mercado = 100). Starbucks 150 / 140 = 1,07 en la ruta 4; diluida a 130, "
                "0,93, deriva hacia la 6."],
            rule="Lo que cuenta es el precio en relación con el valor percibido, tal como lo ve el cliente.",
        )],
    ),
    dict(
        title="Océano azul: salir de la guerra de precios con un lienzo estratégico y ERRC",
        lead="En lugar de ganar a los rivales en sus propios factores, un océano azul redibuja los factores: elimina y reduce unos, incrementa y crea otros.",
        mini=mini_blue(),
        gl="ERRC: eliminar y reducir lo que cuesta pero aporta poco valor; incrementar y crear lo que el cliente valora y nadie ofrece.",
        steps=[dict(
            id="u6-blue-ocean",
            title="El lienzo estratégico y las cuatro acciones (ERRC)",
            kp="Un <b>océano rojo</b> es un mercado existente en el que los rivales pelean por los mismos clientes con los mismos factores, así que lo "
               "que gana uno lo pierde otro. Un <b>océano azul</b> (Kim y Mauborgne) es un espacio de mercado nuevo creado mediante la <b>innovación en "
               "valor</b>: un coste menor y más valor para el cliente a la vez, lo que deja a la competencia irrelevante durante un tiempo. Las "
               "herramientas son el <b>lienzo estratégico</b> y las <b>cuatro acciones</b>: eliminar, reducir, incrementar, crear (ERRC).",
            fig=B.fig_canvas("es"),
            ft="El lienzo estratégico y las cuatro acciones (ERRC)",
            side=["La curva roja es la del sector, donde los rivales se parecen; la nueva deja lo que el cliente valora poco y añade lo que nadie "
                  "ofrece. ERRC enumera esos movimientos."],
            cap="Un lienzo esquemático, con notas de 0 a 5 en los factores en los que compite un sector, y las cuatro acciones que convierten la "
                "curva del sector en una nueva.",
            pts=[
                ("Océano rojo e innovación en valor", "En un océano rojo los factores de competencia están dados, así que cada empresa elige entre más "
                 "valor a un coste mayor o menos coste con menos valor, la elección de Porter en 6.1.1, y cada punto de cuota que gana es una pérdida "
                 "de un rival. La innovación en valor rompe esa disyuntiva cambiando los propios factores: al abandonar lo que el cliente valora poco, "
                 "la empresa ahorra lo suficiente para pagar lo que valora mucho. El objetivo no es ganar a los rivales en su curva, sino dibujar otra "
                 "que atraiga demanda nueva y haga irrelevante la comparación con ellos durante un tiempo."),
                ("El lienzo estratégico", "El lienzo pone en su eje horizontal los factores en los que compite el sector, precio incluido, y puntúa la "
                 "oferta de cada competidor en cada factor; al unir las notas sale la curva de valor de cada uno. Cuando las curvas de los principales "
                 "rivales tienen la misma forma, el sector es un océano rojo que compite en grado, no en tipo. Una curva nueva sólida tiene foco, "
                 "porque no invierte en todos los factores, divergencia, porque su forma es distinta de la de los rivales, y un eslogan que la resume "
                 "en pocas palabras."),
                ("Eliminar y reducir", "Estas dos acciones bajan la estructura de costes. Eliminar pregunta qué factores que el sector da por sentados "
                 "deben desaparecer del todo; reducir, cuáles deben quedar muy por debajo del estándar del sector. Apuntan a factores que los rivales "
                 "sobreofrecen porque se copian unos a otros, no porque el cliente los valore. Sin estas dos acciones, la curva nueva es solo una "
                 "diferenciación que cuesta más, dentro del mismo océano rojo."),
                ("Incrementar y crear", "Estas dos acciones suben el valor para el cliente. Incrementar pregunta qué factores deben quedar muy por "
                 "encima del estándar del sector; crear, qué factores no ha ofrecido nunca el sector. Apuntan a lo que los clientes, y sobre todo los "
                 "no clientes, más valorarían y nadie les da, y son lo que atrae demanda nueva al mercado. Sin ellas, la curva nueva es solo una copia "
                 "más barata de la antigua, una guerra de precios con otro nombre."),
                ("No clientes e imitación", "La demanda nueva sale de los no clientes: los que están a punto de dejar el sector, los que lo rechazan y "
                 "los que nunca lo han considerado. Atenderlos es lo que vuelve azul el océano, porque la empresa crece sin quitar cuota a los rivales. "
                 "La ventaja es temporal: en cuanto la curva nueva demuestra que es rentable, los rivales la copian y el agua se vuelve roja, así que la "
                 "empresa tiene que defenderla con las herramientas de 6.3.1 o volver a dibujarla."),
            ],
            how=["En un caso, se dibuja un lienzo pequeño con la empresa y dos rivales en cinco a ocho factores, se rellena la matriz ERRC con "
                 "elementos del caso y se demuestra la innovación en valor con cifras: el coste por unidad debe bajar mientras sube el valor para el "
                 "cliente objetivo. Se nombra a los no clientes que atrae la curva nueva y se estima cuánto tardarán los rivales en copiarla."],
            case=dict(name="Starbucks y Luckin en China", ctx=[
                "Starbucks entró en China en 1999 y se convirtió en la principal cadena de café del país vendiendo la misma experiencia que en EE. UU., "
                "la cafetería como «tercer lugar», a precios muy por encima de otras bebidas. Luckin Coffee, fundada en 2017, no intentó ganarle en esa "
                "curva. Tomaba los pedidos solo a través de su app, abrió tiendas pequeñas de recogida y cocinas de reparto en lugar de grandes "
                "cafeterías, usó cupones en la app para vender muy por debajo de los precios de Starbucks y lanzó bebidas de sabores nuevos a gran "
                "ritmo. En 2019 ya tenía más tiendas en China que Starbucks, y en 2023 sus ventas allí superaron a las de Starbucks. El camino no fue "
                "fácil: en 2020 reconoció que parte de las ventas que había comunicado eran inventadas y fue excluida de cotización en el Nasdaq. Las "
                "notas del lienzo y los euros por taza son ilustrativos; la taza de Starbucks es la de 6.1.1."]),
            figs=[
                dict(case=True, t="Lienzo estratégico: Luckin se separa donde Starbucks más invierte",
                     fig=B.ex_divergence("es"),
                     cap="El lienzo leído como diferencias: la nota ilustrativa de Luckin menos la de Starbucks en cada factor, ordenadas, con la nota de Starbucks a la izquierda.",
                     side=["Los mayores recortes están donde Starbucks puntúa más alto, asientos, tiendas grandes y baristas; las ganancias, donde "
                           "hacía poco: la app, la recogida y el reparto."]),
                dict(case=True, t="ERRC: quitar la cafetería paga la app, con un coste por taza un 25% menor",
                     fig=B.ex_bridge("es"),
                     cap="Las cuatro acciones de Luckin como un puente del coste por taza desde los 2,80 € de Starbucks (ilustrativo, a partir del reparto del coste por taza de Starbucks).",
                     side=["La prueba está en el coste: bajar el precio con cupones por debajo del coste es una guerra de precios, "
                           "no innovación en valor; Luckin perdió dinero en sus primeros años."]),
            ],
            trap="Un océano azul no es simple diferenciación: si solo se incrementa y se crea, el coste sube y la empresa es un diferenciador en el "
                 "mismo océano rojo; si solo se baja el precio, es una guerra de precios. Y los océanos azules se copian: en 2023 nuevas cadenas "
                 "basadas en app que copiaban el modelo de Luckin habían empezado su propia guerra de precios, y el agua volvió a teñirse de rojo.",
            sm=["Lienzo estratégico: factores × notas, una curva de valor por competidor; curvas parecidas = océano rojo. Una curva nueva necesita "
                "foco, divergencia y un eslogan.",
                "ERRC: eliminar + reducir bajan el coste, incrementar + crear añaden valor; la innovación en valor necesita ambas. Luckin frente a "
                "Starbucks en China: sin asientos, solo app, coste por taza −25%."],
            rule="Océano azul = una curva de valor nueva en la que el coste baja y el valor para el cliente sube a la vez.",
        )],
    ),
    dict(
        title="El ciclo de vida de la industria y qué hacer en el declive",
        lead="La estrategia adecuada depende de la etapa del sector; el declive exige su propia decisión: liderar, nicho, cosechar o salir.",
        mini=mini_life(),
        gl="Emergente: darle forma. Crecimiento: construir marca. Madurez: coste o reorientar. Declive: liderazgo, nicho, cosecha o desinversión.",
        steps=[dict(
            id="u6-life-cycle",
            title="Cuatro etapas, cuatro estrategias y la matriz del declive",
            kp="Los sectores pasan por cuatro etapas, <b>emergente</b>, <b>crecimiento</b>, <b>madurez</b> y <b>declive</b>, y lo que hace ganar "
               "cambia con la etapa: los factores clave de éxito, la estrategia genérica, las actividades que crean valor y los objetivos financieros. "
               "En el declive, la elección entre liderar, quedarse con un nicho, cosechar o salir depende de dos cosas: lo favorable que sea el "
               "declive del sector y si la empresa tiene fortalezas para quedarse.",
            fig=B.fig_cycle("es"),
            ft="El ciclo de vida de la industria: cuatro etapas, cuatro estrategias",
            side=["La curva son las ventas de todo un sector; lo que hace ganar cambia de una etapa a otra. El declive tiene su propia decisión, la "
                  "matriz de la segunda figura."],
            cap="Ventas de un sector a lo largo de las etapas emergente, crecimiento, madurez y declive, con los rasgos y la estrategia que encajan en cada una.",
            fig2=B.fig_decline_fw("es"),
            ft2="Estrategias en el declive: estructura del sector × fortalezas",
            side2=["Las filas miden lo benigno que es el declive; las columnas, si la empresa puede ganar lo que queda. A la derecha, las "
                   "señales de un declive favorable o desfavorable."],
            cap2="La matriz del declive y las señales que hacen un declive favorable o desfavorable; cosechar o vender se decide con valores actuales.",
            pts=[
                ("Emergente", "El sector es nuevo: los costes de arranque son altos, la demanda es lenta, la tecnología y los estándares son inciertos, "
                 "y también lo es la forma que tomará el propio sector. La empresa tiene tres decisiones: dar forma al sector a su favor (estándares, "
                 "precios, la manera de vender el producto); elegir cuándo entrar, como pionera, que gana imagen, aprendizaje y los mejores insumos y "
                 "canales pero paga por educar al cliente, o como seguidora, que aprende de los errores del pionero; y gestionar el riesgo con finanzas "
                 "estrictas y flexibilidad."),
                ("Crecimiento", "Las ventas crecen deprisa y atraen a rivales, pero hay sitio para todos, así que las empresas compiten por ganar "
                 "clientes nuevos más que por quitárselos unas a otras. Es la etapa de construir una oferta de marca y diferenciada, de estimular la "
                 "demanda de la marca propia y de financiar la capacidad y la cadena de valor que siguen a la demanda. La cuota que se gana ahora es "
                 "barata y se convierte después en ventaja en costes a través de la curva de experiencia (6.2.1)."),
                ("Madurez", "El crecimiento se frena al ritmo de la economía; la capacidad supera a la demanda, los productos y procesos se "
                 "estandarizan, los clientes son expertos y sensibles al precio, y llegan rivales internacionales. Ahora solo se crece quitando cuota a "
                 "los rivales, así que el beneficio depende de una ventaja sólida, menor coste, mejor servicio o el segmento más rentable, o de cambiar "
                 "de terreno: salir al exterior, productos nuevos, comprar rivales o diversificar (Ansoff, 7.1.1). La madurez es la etapa más larga, y "
                 "la matriz ADL (4.7.1) la lee junto con la posición competitiva de la empresa."),
                ("Declive", "La demanda cae para siempre, por sustitutivos, nuevas necesidades o la demografía, y el sector se llena de exceso de "
                 "capacidad, guerras de precios y concentración; una recesión, que termina, no es declive. La matriz de la segunda figura cruza la "
                 "estructura del declive con las fortalezas de la empresa. Un declive favorable, lento y previsible, con bolsas de demanda estable y "
                 "barreras de salida bajas, permite a una empresa fuerte liderar lo que queda o quedarse con un nicho; uno desfavorable, rápido e "
                 "incierto, con rivales atrapados por activos específicos, pide una desinversión rápida, temprana, mientras los compradores aún pagan."),
                ("Cosechar o vender", "Cosechar es reducir la inversión al mínimo y sacar la caja mientras el negocio se encoge; vender es aceptar hoy "
                 "el precio de un comprador. La elección es una comparación de valores actuales (5.4.1): se descuenta la caja que aún dará la cosecha, "
                 "se suma lo que valgan los activos al final y se compara el total con la oferta. Cuanto más rápido es el declive, menos vale la "
                 "cosecha, y cosechar puede acelerar el propio declive, porque el cliente nota la falta de inversión."),
            ],
            how=["En un caso, primero se nombra la etapa del sector con evidencia (tasa de crecimiento, número de rivales, presión en precios, "
                 "sustitutivos) y después se comprueba que la estrategia encaja con ella. Si el sector, o uno de los formatos de la empresa, está en "
                 "declive, se sitúa en la matriz del declive y se confirma la celda con cifras: el valor actual de cosechar frente al precio de vender ya."],
            case=dict(name="Starbucks", ctx=[
                "La historia de Starbucks recorre el ciclo de vida del sector de las cafeterías que ayudó a crear. Abrió en 1971 en Seattle como "
                "vendedora de café en grano; Howard Schultz, inspirado por los bares de espresso de Milán, la compró en 1987 y la convirtió en una "
                "cadena de cafeterías, que salió a bolsa en 1992. Llegó a unas 15.000 tiendas en 2007 y abrió fuera de Norteamérica desde 1996. En "
                "EE. UU. el mercado maduró después: en 2008 Starbucks cerró unas 600 tiendas con malos resultados y buscó crecer en China, en el café "
                "para casa y en su app. Uno de sus formatos sí entró en declive: compró la cadena de tiendas de té Teavana en 2012 por 620 millones de "
                "dólares y, como la afluencia a los centros comerciales seguía cayendo, decidió en 2017 cerrar todas las tiendas Teavana, aunque "
                "conservó la marca para los tés que vende en sus cafeterías y en supermercados."]),
            figs=[
                dict(t="El cálculo: mapas de carreteras, ¿cosechar o vender ya?", fig=calc_road_maps(),
                     cap="Un fabricante ficticio de mapas de carreteras impresos que pierde un 25% de ventas al año frente a las apps de navegación, con una oferta de 9 M€ sobre la mesa (ejemplo resuelto 6).",
                     side=["Primero se sitúa a la empresa en la matriz y después las cifras confirman la celda: 8,6\u00a0M€ de caja de cosecha descontada "
                           "son menos que la oferta de 9\u00a0M€."]),
                dict(case=True, t="Crecimiento y madurez: Starbucks construyó la marca y se reorientó en 2008",
                     fig=B.ex_timeline("es"),
                     cap="Los movimientos de Starbucks de 1971 a 2017, agrupados por la etapa del sector de las cafeterías en EE. UU., con el movimiento que encajaba en cada una.",
                     side=["Cada etapa pedía un movimiento distinto: crear la categoría, crecer más deprisa que los rivales y, después, defender el "
                           "sobreprecio y buscar crecimiento fuera."]),
                dict(case=True, t="Declive: desinversión rápida en las tiendas de Teavana, el té se queda",
                     fig=B.ex_fork("es"),
                     cap="Teavana dividida en sus tiendas de centros comerciales y su marca de té, cada parte evaluada en los dos ejes de la matriz del declive con la evidencia del caso.",
                     side=["Un formato que pierde clientes para siempre, sin ventaja propia, se cierra pronto; lo que encaja en las cafeterías se queda. "
                           "La matriz juzga cada negocio, no la empresa."]),
            ],
            trap="La madurez no es declive, y una recesión tampoco: el declive es una caída permanente de la demanda causada por sustitutivos, nuevas "
                 "necesidades o la demografía. El bache de Starbucks en 2008 fue un mercado maduro en recesión, no un sector en declive; el declive "
                 "real fue el de las tiendas de Teavana en los centros comerciales.",
            sm=["Emergente: dar forma al sector, momento de entrada, gestión del riesgo. Crecimiento: marca y capacidad. Madurez: coste, servicio, "
                "segmento, o reorientarse (exterior, productos nuevos, adquisiciones).",
                "Matriz del declive: favorable + fortalezas → liderazgo o nicho; desfavorable + sin fortalezas → desinversión rápida (tiendas Teavana). "
                "Cosechar o vender = VA de la caja que queda frente a la oferta."],
            rule="Primero se nombra la etapa; en el declive, se compara el VA de cosechar con el precio de vender ya.",
        )],
    ),
]

EXS = [
    ("Tres cadenas de cafeterías venden un café estándar. A: precio 2,30 €, coste unitario 1,70 €. B: precio 3,50 €, coste 2,80 €. C: precio 2,50 €, "
     "coste 2,30 €. (a) ¿Qué estrategia genérica sigue cada una? (b) Una cadena de supermercados abre rincones de café y el precio de un café "
     "estándar baja un 12%. ¿Quién sufre más?",
     "<p>(a) A es el <b>líder en costes</b>: margen 0,60 / 2,30 = 26%. B es un <b>diferenciador</b>: 0,70 / 3,50 = 20%, conseguido con el precio. "
     "C está <b>atrapada a mitad de camino</b>: 0,20 / 2,50 = 8%.</p>"
     "<p>(b) Si A y C deben bajar precios un 12%: A pasa a 2,30 × 0,88 = 2,02 € y conserva 0,32 € por taza (16%); C pasa a 2,50 × 0,88 = 2,20 €, "
     "por debajo de su coste de 2,30 €: pierde 0,10 € por taza. B sufre menos si sus clientes no ven un café de supermercado como equivalente: la "
     "fidelidad protege sus 3,50 €.</p>"
     "<p>C tiene que elegir: bajar el coste para convertirse en líder en costes, o añadir valor para justificar una prima. Quedarse a mitad de "
     "camino es la peor posición en una guerra de precios.</p>"),
    ("Una cafetería vende 1.000 cafés al día a 2,00 € con un coste unitario de 1,20 €. Se plantea un café mejor, baristas formados y una tienda más "
     "agradable, que añaden 0,60 € por taza, y subir el precio a 3,20 €. Espera perder un 15% de su volumen. ¿Compensa la diferenciación?",
     "<p>Hoy: (2,00 − 1,20) × 1.000 = <b>800 € al día</b>.</p>"
     "<p>Después: coste unitario 1,20 + 0,60 = 1,80 €; margen 3,20 − 1,80 = 1,40 € × 850 tazas = <b>1.190 € al día</b>, +49%. La prima (1,20 €) es "
     "el doble del coste extra (0,60 €).</p><p>Volumen de equilibrio: 800 / 1,40 = 571 tazas, así que sigue compensando aunque el volumen caiga "
     "hasta un 43%. El riesgo que hay que comprobar es el de 6.3.1: ¿percibe el cliente el valor extra (ruta 4 de Bowman) o solo un precio más "
     "alto (ruta 6)?</p>"),
    ("Nuestra empresa ha fabricado hasta ahora 10.000 unidades y su coste unitario es de 120 €. Un rival ha fabricado 40.000 unidades. Ambas siguen "
     "la misma curva de experiencia del 80%. (a) ¿Cuál es el coste unitario del rival? (b) ¿Qué producción acumulada necesitamos para llegar a "
     "61,44 €? (c) ¿Qué significa esto para nuestra estrategia?",
     "<p>(a) 40.000 son dos duplicaciones de 10.000: 120 × 0,8 × 0,8 = <b>76,80 €</b>. El rival es un 36% más barato por unidad.</p>"
     "<p>(b) 61,44 = 120 × 0,8³, tres duplicaciones: <b>80.000 unidades</b>, y para entonces el rival habrá bajado más por la curva.</p>"
     "<p>(c) No podemos ganar en coste al líder en volumen. Deberíamos diferenciarnos (prestaciones, servicio) o enfocarnos en un segmento en el "
     "que nuestro menor volumen no importe, y evitar una guerra de precios.</p>"),
    ("Índices de precio y de valor percibido (media del mercado = 100): Alfa 80 / 80, Beta 92 / 108, Gamma 120 / 125, Delta 112 / 98. Sitúa a cada "
     "uno en el reloj de Bowman y di quién está en riesgo.",
     "<p><b>Alfa</b>: precio bajo, valor bajo → ruta 1 (sin adornos); viable si su coste es el más bajo. <b>Beta</b>: menor precio y más valor → "
     "ruta 3 (híbrida), la mejor relación valor-precio; ganará cuota. <b>Gamma</b>: más precio y más valor → ruta 4–5 (diferenciación), viable "
     "mientras la diferencia de valor justifique la diferencia de precio. <b>Delta</b>: más precio y algo menos de valor → ruta 6–7, la zona de fracaso.</p>"
     "<p>Valor / precio: Beta 108 / 92 = 1,17; Gamma 125 / 120 = 1,04; Alfa 1,00; Delta 98 / 112 = 0,88. Delta perderá cuota frente a Beta salvo "
     "que baje su precio o suba su valor percibido.</p>"),
    ("Una cadena hotelera ficticia vende habitaciones a 70 € la noche con un coste de 48 € por noche ocupada y una ocupación del 70%, como sus "
     "rivales. Construye una matriz ERRC con: restaurante y salón (9 € por noche), habitaciones más pequeñas y mobiliario más sencillo (ahorra "
     "6 €), mejores camas e insonorización (+3 €), registro por app y salida tardía (+1 €). Si la nueva fórmula se vende a 59 € y llena el 85% de "
     "las habitaciones, ¿es una innovación en valor?",
     "<p><b>Eliminar</b> restaurante y salón (−9 €); <b>reducir</b> el tamaño de la habitación y el mobiliario (−6 €); <b>incrementar</b> la "
     "calidad de la cama y el silencio (+3 €); <b>crear</b> el registro por app y la salida tardía (+1 €).</p>"
     "<p>Coste por noche = 48 − 9 − 6 + 3 + 1 = <b>37 €</b>. Margen 59 − 37 = 22 € (37%) frente a 70 − 48 = 22 € (31%) antes. Por habitación "
     "disponible: 22 × 0,70 = 15,4 € antes, 22 × 0,85 = 18,7 € después, <b>+21%</b>.</p>"
     "<p>Sí: un precio más bajo, más de lo que este huésped valora (dormir bien) y un coste menor a la vez. La curva se separa de la de los "
     "rivales (sin restaurante, más calidad de descanso), así que es una curva de valor nueva, no solo un descuento.</p>"),
    ("Un fabricante ficticio de mapas de carreteras impresos ve caer sus ventas un 25% al año a medida que se extienden las apps de navegación. Es "
     "el número 2 de 3, sin un nicho especial. Un rival que está concentrando el sector ofrece 9 M€. Cosechar daría 4, 3, 2 y 1 M€ en cuatro "
     "años, más 0,5 M€ por la venta de los activos al final. Con una tasa de descuento del 10%, ¿qué debería hacer?",
     "<p><b>Diagnóstico</b>: el declive es estructural (un sustitutivo), la estructura es desfavorable (guerra de precios, concentración) y la "
     "empresa no tiene fortalezas para quedarse: la celda de <b>desinversión rápida</b>.</p>"
     "<p><b>Cifras</b>: VA de cosechar = 4 / 1,1 + 3 / 1,1² + 2 / 1,1³ + (1 + 0,5) / 1,1⁴ = 3,64 + 2,48 + 1,50 + 1,02 = <b>8,6 M€</b> &lt; 9 M€.</p>"
     "<p><b>Recomendación</b>: vender ya, mientras un consolidador todavía paga por la cuota de mercado; cada año de espera baja el precio.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u6-generic': 'Una ventaja competitiva es una rentabilidad persistentemente mayor que la de los rivales. Porter halla dos vías, menor coste o mayor precio por algo único, cada una en todo el mercado o en un nicho: las estrategias genéricas.',
    'u6-sources': 'La cadena de valor muestra dónde se construye la ventaja: cada actividad puede bajar el coste o añadir singularidad que el comprador paga, y la brecha de coste o el premium es su suma. Una ventaja se demuestra señalando las actividades que la crean.',
    'u6-risks': 'Una estrategia genérica es ventaja solo si protege el margen frente a las cinco fuerzas: el liderazgo en costes se defiende con el precio, la diferenciación con la lealtad y el enfoque con el ajuste a un segmento. Se prueba fuerza a fuerza y se nombra cómo suele fallar.',
    'u6-bowman': 'El reloj de Bowman mira la estrategia con los ojos del comprador: precio pagado frente a valor añadido percibido, respecto a la media del mercado. Sus ocho rutas son basadas en precio, híbrida, diferenciación y tres que suelen fracasar.',
    'u6-blue-ocean': 'Un océano rojo es un mercado existente donde los rivales luchan por los mismos factores; uno azul es espacio nuevo creado por innovación en valor, menor coste y mayor valor para el comprador a la vez. Las herramientas son el lienzo estratégico y ERIC: eliminar, reducir, incrementar y crear.',
    'u6-life-cycle': 'Los sectores pasan por emergente, crecimiento, madurez y declive, y los factores clave, la estrategia y los objetivos financieros cambian con la etapa. En el declive se elige entre liderar, nicho, cosechar y salir según lo favorable que sea el declive y si la empresa puede seguir fuerte.',
}
