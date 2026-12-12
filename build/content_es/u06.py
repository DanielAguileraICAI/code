"""Unidad 6: cómo competir. Estrategias genéricas, fuentes en la cadena de valor, cinco fuerzas y riesgos, reloj de Bowman, océano azul, ciclo de vida."""
import math

from svg import Svg, C, text_width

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
    "La unidad 6 responde a la pregunta competitiva del caso: <b>¿cómo gana este negocio a sus rivales?</b> El curso lo llama estrategia "
    "competitiva. Las herramientas son las estrategias genéricas de Porter (liderazgo en costes, diferenciación y segmentación o enfoque), la "
    "cadena de valor para encontrar de dónde salen el bajo coste o la singularidad, las cinco fuerzas para comprobar si la ventaja protege el "
    "margen, el reloj estratégico de Bowman, el lienzo del océano azul y el ciclo de vida de la industria.",
    "El caso del curso es <b>Starbucks</b> (módulo 4): un diferenciador amplio que vende una experiencia, la cafetería como «tercer lugar» "
    "entre la casa y el trabajo, a un precio premium. Pone a prueba toda la unidad: de dónde sale la prima en la cadena de valor, qué pasa "
    "cuando rivales más baratos copian las bebidas de espresso y qué cambia cuando el mercado madura.",
    "En el examen esta unidad responde a preguntas como «¿qué estrategia competitiva sigue la empresa?», «¿es sostenible su ventaja?», "
    "«propón una salida a la guerra de precios» o «el sector está en declive: ¿qué debería hacer?». Siempre hay que nombrar la estrategia, "
    "demostrarla con el precio y el coste frente a los rivales y concluir si durará.",
]

KEYWORDS = [
    ("Ventaja competitiva", "un rasgo que permite a la empresa obtener de forma persistente una rentabilidad mayor que sus rivales; debe importar a los clientes y durar."),
    ("Liderazgo en costes", "ser el productor de menor coste del sector, de modo que la empresa puede igualar los precios de los rivales y aun así ganar más."),
    ("Diferenciación", "ofrecer algo único y valioso por lo que los clientes pagan una prima mayor que el coste extra de ofrecerlo."),
    ("Segmentación o enfoque", "aplicar el bajo coste o la diferenciación a un segmento, nicho o región concretos en lugar de a todo el mercado."),
    ("Atrapado a mitad de camino (stuck in the middle)", "ni ventaja en costes ni precio premium: la rentabilidad más baja del sector."),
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


def _pts(points):
    return " ".join(("M" if i == 0 else "L") + "%.1f,%.1f" % p for i, p in enumerate(points))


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
def fig_sources():
    s = Svg(640, 362, "Actividades primarias de la cadena de valor como flechas; encima de cada una, cómo un líder en costes baja el coste; debajo, cómo un diferenciador añade singularidad; después, lo que hace Starbucks en cada actividad; las actividades de apoyo, abajo.")
    acts = ["Logística\ninterna", "Operaciones", "Logística\nexterna", "Marketing\ny ventas", "Servicio\nposventa"]
    cost = ["Proveedores estables trasladan ahorros; componentes baratos",
            "Escala y curva de experiencia; nueva tecnología de proceso",
            "Rutas planificadas por ordenador; envíos a granel",
            "Campañas amplias con medios a escala; venta online sin intermediarios",
            "Mantenimiento preventivo que evita repetir reparaciones"]
    diff = ["Mejores materiales elevan la calidad del producto final",
            "Pocos defectos; funciones innovadoras que superan a los rivales",
            "Distribución cuidadosa sin daños; entrega rápida",
            "Anuncios de impacto crean imagen; información técnica clara",
            "Repuestos de calidad; posventa experta"]
    sbux = ["solo arábica de alta calidad, normas de compra ética",
            "tuesta su propio café; bebidas hechas al momento",
            "tiendas propias en ubicaciones privilegiadas",
            "la tienda es el anuncio; app Rewards",
            "baristas formados; bebidas personalizadas"]
    for i in range(5):
        x, w = 20 + i * 120, 116
        s.box(x, 22, w, 62, cost[i], tone="blue", size=10)
        s.arrow(x + w / 2, 85, x + w / 2, 99, color="blue", sw=1.2)
        y, h = 102, 40
        pts = [(x, y), (x + w - 10, y), (x + w + 2, y + h / 2), (x + w - 10, y + h), (x, y + h)]
        if i:
            pts.append((x + 12, y + h / 2))
        s.polygon(pts, fill="fg", stroke="fg")
        s.text(x + w / 2 + 3, y + h / 2, acts[i], size=10.5, color="white", bold=True, valign="middle")
        s.arrow(x + w / 2, 143, x + w / 2, 157, color="purple", sw=1.2)
        s.box(x, 159, w, 62, diff[i], tone="purple", size=10)
        s.box(x, 229, w, 46, sbux[i], tone="orange", size=10)
    s.box(20, 285, 296, 50, "estructura plana, sistemas sencillos, poca rotación de plantilla, formación que evita desperdicios",
          title="Actividades de apoyo que bajan el coste", tone="blue", size=10, title_size=10.5)
    s.box(324, 285, 296, 50, "I+D, incentivos a la calidad, formación, una base de datos de clientes, una marca empleadora fuerte",
          title="Actividades de apoyo que añaden singularidad", tone="purple", size=10, title_size=10.5)
    s.legend(20, 354, [("blue", "baja el coste (liderazgo en costes)"), ("purple", "añade singularidad (diferenciación)"),
                       ("orange", "lo que hace Starbucks")])
    return s.render()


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
def fig_risks():
    s = Svg(640, 358, "Cuadro: cómo protegen el liderazgo en costes, la diferenciación y el enfoque frente a cada una de las cinco fuerzas, con los riesgos principales de cada estrategia en la fila inferior.")
    heads = [("Liderazgo en costes", "blue"), ("Diferenciación", "purple"), ("Enfoque", "green")]
    xs = [136, 300, 464]
    for (h, tone), x in zip(heads, xs):
        s.box(x, 6, 158, 30, h, tone=tone, bold=True, size=11.5)
    rows = [
        ("Rivalidad", ["Aguanta guerras de precios que hunden a los rivales", "Clientes fieles, menos atentos al precio rival", "Sirve a su nicho mejor que los rivales generalistas"]),
        ("Nuevos entrantes", ["Escala y experiencia son una barrera de coste", "La fidelidad a la marca frena la entrada", "El saber del nicho, en coste o singularidad, disuade"]),
        ("Poder de los clientes", ["Solo bajan el precio hasta el coste del siguiente rival", "Sin oferta equivalente, el cliente tiene menos poder", "Una oferta especializada deja pocas alternativas"]),
        ("Poder de los proveedores", ["El bajo coste deja margen para absorber subidas", "Los márgenes altos absorben o trasladan subidas", "Los márgenes ayudan, pero poco volumen compra peor"]),
        ("Sustitutivos", ["El precio bajo resta atractivo al cambio", "La fidelidad resta atractivo a los sustitutivos", "Los nichos estrechos están menos expuestos"]),
    ]
    for i, (force, cells) in enumerate(rows):
        y = 42 + i * 44
        s.box(20, y, 110, 40, force, tone="grey", bold=True, size=10.5)
        for x, c in zip(xs, cells):
            s.box(x, y, 158, 40, c, tone="white", size=10)
    risks = ["Suben los insumos de los que depende; fácil de copiar; una tecnología nueva inutiliza su experiencia; demasiado rígido para ver cambios en la demanda",
             "Singularidad que el cliente no valora; exceso de ella; prima demasiado alta; copias e imitaciones; marca diluida por extensiones de línea",
             "La ventaja en coste se erosiona en un segmento pequeño; entrantes y rivales generalistas imitan; nicho demasiado estrecho para seguir pagando"]
    s.box(20, 266, 110, 84, "Riesgos principales", tone="solid_red", bold=True, size=11)
    for x, r in zip(xs, risks):
        s.box(x, 266, 158, 84, r, tone="red", size=10)
    return s.render()


def mini_risks():
    s = Svg(200, 110, "La ventaja en el centro, con flechas de rivales, entrantes, clientes, proveedores y sustitutivos frenadas por escudos verdes.")
    s.box(70, 34, 60, 46, "coste o\nsingularidad", tone="solid_blue", size=9, rx=6, pad=2)
    g = C["green"]
    # arriba: rivales
    s.text(100, 11, "rivales", size=9.5)
    s.arrow(100, 15, 100, 27, color="red", sw=1.2)
    s.line(88, 30, 112, 30, color=g, sw=3)
    # abajo: sustitutivos
    s.text(100, 106, "sustitutivos", size=9.5)
    s.arrow(100, 96, 100, 87, color="red", sw=1.2)
    s.line(88, 84, 112, 84, color=g, sw=3)
    # izquierda: entrantes, clientes
    for y, lab in [(46, "entrantes"), (68, "clientes")]:
        s.text(4, y + 3, lab, size=9.5, anchor="start")
        s.arrow(48, y, 60, y, color="red", sw=1.2)
        s.line(65, y - 7, 65, y + 7, color=g, sw=3)
    # derecha: proveedores
    s.text(196, 54, "provee-\ndores", size=9.5, anchor="end")
    s.arrow(150, 57, 140, 57, color="red", sw=1.2)
    s.line(135, 50, 135, 64, color=g, sw=3)
    return s.render()


# ------------------------------------------------------------------ 6.4 reloj de Bowman
def fig_bowman():
    s = Svg(640, 330, "Reloj estratégico de Bowman: ocho rutas numeradas salen de la media del mercado, en el centro, con el precio creciendo hacia la derecha "
                      "y el valor añadido percibido hacia arriba; las rutas 6 a 8 quedan en el cuarto sombreado de fracaso probable. La lista de la derecha "
                      "nombra cada ruta con un ejemplo.")
    cx, cy, R = 190, 162, 90
    s.path("M%d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z" % (cx, cy, cx + R, cy, R, R, cx, cy + R), color="red_s", fill="red_s", sw=0.5)
    s.path("M%d,%d A%d,%d 0 1 1 %d,%d A%d,%d 0 1 1 %d,%d" % (cx - R, cy, R, R, cx + R, cy, R, R, cx - R, cy), color="line", sw=1, dash="4 3")
    s.text(cx + 70, cy + 25, "fracaso\nprobable", size=9.5, color="red", italic=True, bold=True)
    s.arrow(30, 300, 352, 300, color="muted", sw=1.2)
    s.arrow(30, 300, 30, 30, color="muted", sw=1.2)
    s.text(352, 316, "precio", size=10.5, color="fg", bold=True, anchor="end")
    s.vtext(18, 165, "valor añadido percibido", size=10.5)
    s.line(cx, 296, cx, 304, color="muted")
    s.line(26, cy, 34, cy, color="muted")
    s.text(cx, 316, "media del mercado", size=10, color="muted")
    s.circle(cx, cy, 4, tone="solid_dark")
    routes = [
        (1, 225, "blue", "Sin adornos", "end"), (2, 180, "blue", "Precio bajo", "top"), (3, 135, "green", "Híbrida", "end"),
        (4, 90, "purple", "Diferenciación", "top"), (5, 45, "purple", "Diferenciación\nfocalizada", "start"),
        (6, 0, "red", "Más precio,\nmismo valor", "start"), (7, -45, "red", "Más precio,\nmenos valor", "start"),
        (8, -90, "red", "Menos valor, mismo precio", "bottom"),
    ]
    for n, ang, tone, lab, pos in routes:
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        x, y = cx + R * ca, cy - R * sa
        s.arrow(cx + 6 * ca, cy - 6 * sa, cx + (R - 13) * ca, cy - (R - 13) * sa, color=tone, sw=1.5)
        s.circle(x, y, 12, tone="solid_" + tone if tone != "purple" else "purple", text=str(n), size=11, bold=True)
        col_ = {"blue": "blue", "green": "green", "purple": "purple", "red": "red"}[tone]
        if pos == "top":
            s.text(x, y - 20, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=col_)
        elif pos == "bottom":
            s.text(x, y + 26, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=col_)
        else:
            s.text(x + (16 if pos == "start" else -16), y, lab, size=10.5, anchor=pos, valign="middle", bold=True, color=col_)
    # lista de la derecha
    s.text(512, 18, "Ocho rutas, dos criterios", size=11.5, bold=True)
    rows = [("Sin adornos", "el precio más bajo por una oferta básica: Ryanair", "blue"),
            ("Precio bajo", "valor estándar a menor precio: marcas propias", "blue"),
            ("Híbrida", "más valor a menor precio: Ikea", "green"),
            ("Diferenciación", "más valor a un precio igual o mayor: Starbucks", "purple"),
            ("Diferenciación focalizada", "mucho más valor con una prima: Rolls-Royce", "purple"),
            ("Más precio, mismo valor", "solo funciona si los rivales también suben", "red"),
            ("Más precio, menos valor", "solo es posible con un monopolio", "red"),
            ("Menos valor, mismo precio", "pierde cuota deprisa", "red")]
    for i, (t, d, tone) in enumerate(rows):
        y = 28 + i * 37
        s.circle(378, y + 15, 10, tone="solid_" + tone if tone != "purple" else "purple", text=str(i + 1), size=10, bold=True)
        s.box(394, y, 236, 31, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=7)
    return s.render()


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


def fig_blue():
    s = Svg(640, 382, "Lienzo estratégico: las consolas rivales puntúan alto en precio, gráficos, reproducción de películas y juegos para expertos; la Wii puntúa bajo ahí y alto en facilidad de uso, control por movimiento y juego en familia. Debajo, la matriz ERRC con las cuatro acciones de la Wii.")
    s.text(345, 18, "Lienzo estratégico: Nintendo Wii (2006) frente a sus rivales, notas ilustrativas de 0 a 5", size=11.5, bold=True)
    x0, x1, y0, k = 70, 620, 216, 32
    for lv in range(6):
        y = y0 - lv * k
        s.line(x0, y, x1, y, color="light" if lv else "muted", sw=1 if lv else 1.2)
        s.text(x0 - 8, y + 4, str(lv), size=10, color="muted", anchor="end")
    s.vtext(30, 136, "nivel de la oferta", size=10.5, color="muted")
    step = (x1 - x0) / len(WII)
    rivals, wii = [], []
    for i, (lab, r, w, tone) in enumerate(WII):
        x = x0 + (i + 0.5) * step
        rivals.append((x, y0 - r * k))
        wii.append((x, y0 - w * k))
        s.text(x, y0 + 16, lab, size=10, bold=True, color=tone)
    s.path(_pts(rivals), color="red", sw=2, dash="6 4")
    s.path(_pts(wii), color="blue", sw=2.6)
    for (x, y) in rivals:
        s.circle(x, y, 4, tone="white", stroke="red", sw=1.6)
    for (x, y) in wii:
        s.circle(x, y, 4.5, tone="solid_blue")
    s.line(80, 38, 104, 38, color="red", sw=2, dash="6 4")
    s.text(110, 42, "PlayStation 3 y Xbox 360 (océano rojo)", size=10.5, color="red", anchor="start", bold=True)
    s.line(380, 38, 404, 38, color="blue", sw=2.6)
    s.text(410, 42, "Wii (innovación en valor)", size=10.5, color="blue", anchor="start", bold=True)
    errc = [("Eliminar", "red", "la reproducción de películas (DVD, Blu-ray) y el disco duro"),
            ("Reducir", "orange", "potencia gráfica (sin HD), profundidad para expertos y precio: unos 250 $ frente a 300–600 $"),
            ("Incrementar", "green", "la facilidad de uso; el juego para toda la familia y en grupo"),
            ("Crear", "blue", "el mando por movimiento; juegos para quien nunca había jugado (Wii Sports)")]
    for i, (t, tone, d) in enumerate(errc):
        s.box(20 + i * 152, 262, 146, 84, d, title=t, tone=tone, size=10, title_size=11.5)
    s.text(320, 370, "Eliminar + reducir = coste ↓; incrementar + crear = valor ↑; las dos cosas a la vez = innovación en valor",
           size=10.5, color="fg", bold=True)
    return s.render()


def mini_blue():
    s = Svg(200, 110, "Matriz ERRC: eliminar y reducir bajan el coste; incrementar y crear añaden valor para el cliente.")
    cells = [(6, 6, "Eliminar", "red", "coste ↓"), (102, 6, "Incrementar", "green", "valor ↑"),
             (6, 58, "Reducir", "orange", "coste ↓"), (102, 58, "Crear", "blue", "valor ↑")]
    for x, y, t, tone, d in cells:
        s.box(x, y, 92, 46, d, title=t, tone=tone, size=9.5, title_size=10.5, rx=6, pad=3)
    return s.render()


# ------------------------------------------------------------------ 6.6 ciclo de vida
def fig_life():
    s = Svg(640, 388, "Curva de ventas del sector a lo largo de cuatro etapas, emergente, crecimiento, madurez y declive; debajo de cada etapa, sus rasgos, su estrategia y un ejemplo.")
    xs = [20, 169, 318, 467, 610]
    s.path("M20,150 L20,146 C90,144 130,138 166,126 C226,100 270,62 315,55 C365,45 420,42 464,55 C515,70 565,96 610,118 L610,150 Z",
           color="blue_s", fill="blue_s", sw=0.5)
    s.path("M20,146 C90,144 130,138 166,126 C226,100 270,62 315,55 C365,45 420,42 464,55 C515,70 565,96 610,118",
           color="blue", sw=2.4)
    s.line(20, 150, 616, 150, color="muted")
    for x in (166, 315, 464):
        s.line(x, 14, x, 150, color="line", dash="4 3")
    names = ["Emergente", "Crecimiento", "Madurez", "Declive"]
    for i, nm in enumerate(names):
        s.text((xs[i] + xs[i + 1] - 6) / 2 + 3, 24, nm, size=12, bold=True)
    s.text(28, 128, "ventas del\nsector", size=10, color="blue", anchor="start", italic=True)
    s.text(616, 164, "tiempo →", size=10, color="muted", anchor="end")
    feats = ["costes de arranque altos, demanda lenta, incertidumbre tecnológica y estratégica, riesgo alto",
             "las ventas crecen deprisa; llegan nuevos rivales; el momento de construir marca",
             "exceso de capacidad, pocos productos nuevos, rivales internacionales, distribuidores fuertes, clientes sensibles al precio",
             "ventas y beneficios caen para siempre: sustitutivos, nuevas necesidades, demografía; guerras de precios, concentración"]
    strat = ["fijar los estándares del sector; elegir cuándo entrar (pionero o seguidor); finanzas estrictas, flexibilidad",
             "productos de marca y diferenciados; estimular la demanda de la marca propia; financiar la cadena de valor",
             "ganar en coste, servicio o un segmento rentable, o reorientarse: diversificar, comprar rivales, salir al exterior",
             "liderazgo, nicho, cosecha o retirada rápida, con la matriz del declive (segunda figura)"]
    ex = ["Netflix en streaming, 2007", "series de Netflix, 2013", "consolas: Wii, Switch", "DVD por correo, carretes"]
    for i in range(4):
        x = xs[i]
        s.box(x, 174, 143, 80, feats[i], tone="grey", size=10)
        s.box(x, 262, 143, 92, strat[i], title="Estrategia", tone="blue", size=10, title_size=10.5)
        s.box(x, 362, 143, 22, ex[i], tone="orange", size=10)
    return s.render()


def fig_decline():
    s = Svg(640, 282, "Matriz del declive: estructura del sector (declive favorable o desfavorable) frente a las fortalezas de la empresa para quedarse; a la derecha, una comparación resuelta entre cosechar y vender ya.")
    s.text(290, 22, "Estrategias en el declive", size=11.5, bold=True)
    s.matrix(130, 34, 300, 180, 2, 2,
             [["invertir para dominar lo que queda, o quedarse con el mejor segmento", "obtener la caja, o vender mientras aún se paga"],
              ["defender un segmento protegido, o exprimirlo", "vender pronto, antes de que el declive sea evidente"]],
             titles=[["Liderazgo o nicho", "Cosecha o desinversión rápida"], ["Nicho o cosecha", "Desinversión rápida"]],
             tones=[["green", "orange"], ["orange", "red"]], size=10,
             xticks=["Con fortalezas para quedarse", "Sin fortalezas para quedarse"], yticks=["Declive\nfavorable", "Declive\ndesfavorable"],
             xlabel="Posición competitiva de la empresa")
    s.vtext(26, 124, "Estructura del sector", size=11, color="fg")
    s.arrow(40, 214, 40, 34, color="muted", sw=1.2)
    # derecha: cosechar o vender
    rx = 458
    s.text(rx + 82, 22, "¿Cosechar o vender ya? (M€, 10%)", size=11, bold=True)
    items = [("Cosechar: caja 6, 5, 4, 3", 14.6, "green", "VA 5,5 + 4,1 + 3,0 + 2,0"),
             ("Vender ya: oferta", 14.0, "blue", "caja hoy"),
             ("Declive más rápido: 6, 4, 2, 0", 10.3, "red", "VA 5,5 + 3,3 + 1,5")]
    for i, (lab, v, tone, sub) in enumerate(items):
        y = 44 + i * 56
        s.text(rx, y, lab, size=10, bold=True, anchor="start")
        col = C[tone]
        s.rect(rx, y + 6, v * 8, 16, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(rx + v * 8 + 5, y + 18, _d(v, 1), size=10.5, bold=True, anchor="start")
        s.text(rx, y + 36, sub, size=9.5, color="muted", anchor="start")
    s.box(rx, 214, 166, 50, "14,6 > 14,0: cosechar, pero solo si el declive es lento; si se acelera, vender ya",
          tone="grey", size=10)
    return s.render()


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


def calc_premium():
    s = Svg(640, 262, "Una cafetería añade 0,60 euros de coste por taza con mejor café, baristas y tienda, y sube el precio de 2,00 a 3,20 euros; "
                      "con un 15 por ciento menos de tazas, el beneficio diario sube de 800 a 1.190 euros.")
    s.text(150, 20, "Una taza (€)", size=11, bold=True)
    base, k = 220, 52
    bars = [(48, "hoy\n1.000 tazas", [(1.20, "coste 1,20", "light", "line"), (0.80, "margen 0,80", "green", "green")]),
            (178, "diferenciada\n850 tazas", [(1.20, "coste 1,20", "light", "line"), (0.60, "extra 0,60", "orange_s", "orange"),
                                             (1.40, "margen 1,40", "green", "green")])]
    for x, lab, segs in bars:
        y = base
        for v, t, f, st in segs:
            h = v * k
            s.rect(x, y - h, 56, h, fill=f, stroke=st, rx=0, opacity=0.85 if f == "green" else None)
            s.text(x + 63, y - h / 2 + 4, t, size=10, bold=True, anchor="start", color="green" if f == "green" else "fg")
            y -= h
        s.text(x + 28, y - 6, _e(sum(v for v, *_ in segs)), size=10.5, bold=True)
        s.text(x + 28, base + 14, lab, size=10, color="muted")
    _calc(s, 352, 26, 278, [
        ("Hoy", "(2,00 − 1,20) × 1.000 = **800 € al día**"),
        ("Mejor café, baristas y tienda", "coste 1,20 + 0,60 = 1,80; margen **1,40 €**"),
        ("Con un 15% menos de tazas", "1,40 × 850 = **1.190 € al día** (+49%)"),
        ("¿Cuánto volumen puede perder?", "800 / 1,40 = 571 tazas: hasta un **−43%**"),
        ("Después, comprobar la percepción", "ruta 4, no ruta 6, del reloj de Bowman"),
    ], size=10.5, tone="purple")
    return s.render()


def calc_squeeze():
    s = Svg(640, 292, "Clientes con poder bajan el precio de una taza de 2,50 a 2,20 euros: la empresa atrapada a mitad de camino, con un coste de 2,30, pierde 0,10; "
                      "la empresa media mantiene 0,10 y el líder en costes, 0,50.")
    py = lambda v: 240 - (v - 1.5) * 150
    s.text(20, 20, "Precio y coste unitario por taza (€)", size=11, bold=True, anchor="start")
    s.line(84, py(2.50), 304, py(2.50), color="muted", sw=1.4, dash="5 3")
    s.text(78, py(2.50) + 4, "antes\n2,50 €", size=10, bold=True, color="muted", anchor="end")
    s.line(84, py(2.20), 304, py(2.20), color="red", sw=1.8)
    s.text(78, py(2.20) + 4, "después\n2,20 €", size=10, bold=True, color="red", anchor="end")
    s.arrow(318, py(2.50) + 2, 318, py(2.20) - 2, color="red", sw=1.6)
    s.line(84, 240, 304, 240, color="muted")
    for x, lab, c, was in [(124, "atrapada", 2.30, 0.20), (204, "media", 2.10, 0.40), (284, "líder", 1.70, 0.80)]:
        s.rect(x - 22, py(c), 44, 240 - py(c), fill="light", stroke="line", rx=0)
        m = 2.20 - c
        top, bot = min(py(c), py(2.20)), max(py(c), py(2.20))
        tone = "green" if m > 0 else "red"
        s.rect(x - 22, top, 44, bot - top, fill=tone, stroke=tone, rx=0, opacity=0.85)
        s.text(x, py(2.20) - 25, _e(m, 2, True), size=10.5, bold=True, color=tone)
        s.text(x, 254, lab, size=10, bold=True)
        s.text(x, 267, "coste " + _e(c), size=10, color="muted")
        s.text(x, 280, "antes " + _e(was, 2, True), size=10, color="muted")
    _calc(s, 352, 26, 278, [
        ("Los clientes presionan el precio", "2,50 € → **2,20 €** (−12%)"),
        ("Empresa media, coste 2,10 €", "0,40 € → **0,10 €** por taza"),
        ("A mitad de camino, coste 2,30 €", "0,20 € → **−0,10 €**: pierde dinero"),
        ("Líder en costes, coste 1,70 €", "0,80 € → **0,50 €**: sigue siendo rentable"),
        ("Diferenciador, café +0,20 €", "0,70 € → **0,50 €**, o lo traslada"),
    ], size=10.5)
    return s.render()


def fig_sbux_forces():
    s = Svg(640, 318, "Starbucks en el centro con las cinco fuerzas alrededor: nuevos entrantes, proveedores y clientes contenidos por la marca, el margen y la "
                      "fidelidad; la rivalidad y los sustitutivos presionan la prima.")
    s.legend(14, 22, [("green", "contenida")], size=10)
    s.legend(14, 40, [("orange", "bajo presión")], size=10)
    s.box(230, 106, 180, 76, "un precio premium por la experiencia: el tercer lugar", title="Starbucks", tone="solid_blue", size=10.5, title_size=12)
    boxes = [
        (200, 8, 240, 62, "Rivalidad", "orange", "el McCafé de McDonald's y otras cadenas copiaron las bebidas de espresso a precios más bajos"),
        (14, 100, 186, 88, "Proveedores", "green", "arábica premium; el margen alto absorbe o traslada las subidas del precio del café"),
        (440, 100, 186, 88, "Clientes", "green", "fidelidad y la app Rewards: pocas alternativas equivalentes, poca presión sobre el precio"),
        (40, 222, 250, 62, "Nuevos entrantes", "green", "la marca y las tiendas propias en ubicaciones privilegiadas son una barrera"),
        (350, 222, 250, 62, "Sustitutivos", "orange", "café en casa o cápsulas: solo la experiencia defiende la prima"),
    ]
    for x, y, w, h, t, tone, d in boxes:
        s.box(x, y, w, h, d, title=t, tone=tone, size=10, title_size=11)
    s.arrow(320, 71, 320, 105, color="orange", sw=1.5)
    s.arrow(201, 144, 229, 144, color="green", sw=1.5)
    s.arrow(439, 144, 411, 144, color="green", sw=1.5)
    s.arrow(260, 221, 260, 183, color="green", sw=1.5)
    s.arrow(380, 221, 380, 183, color="orange", sw=1.5)
    s.text(320, 306, "2008: cerró sus tiendas de EE. UU. tres horas para volver a formar a los baristas y defender la fuente de la prima",
           size=10.5, bold=True, color="blue")
    return s.render()


def calc_value_for_money():
    s = Svg(640, 292, "Cuatro rivales situados por índice de precio e índice de valor percibido, media del mercado 100: Beta 1,17, Gamma 1,04 y Alfa 1,00 quedan sobre "
                      "la diagonal en la que el valor iguala al precio o por encima; Delta, con 0,88, queda por debajo y pierde cuota.")
    X0, X1, Y0, Y1 = 64, 330, 250, 50
    px = lambda v: X0 + (v - 70) / 60 * (X1 - X0)
    py = lambda v: Y0 - (v - 70) / 60 * (Y0 - Y1)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X1, Y0, X1, Y1), color="red_s", fill="red_s", sw=0)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X0, Y1, X1, Y1), color="green_s", fill="green_s", sw=0)
    s.line(X0, Y0, X1, Y1, color="fg", sw=1.2, dash="5 3")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for v in (70, 100, 130):
        s.text(px(v), Y0 + 14, "%d" % v, size=10, color="muted")
        s.text(X0 - 6, py(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 284, "Índice de precio (mercado = 100)", size=10.5, bold=True)
    s.vtext(22, (Y0 + Y1) / 2, "índice de valor percibido", size=10.5)
    s.text(X0 + 6, 92, "mejor valor: gana cuota", size=10, bold=True, color="green", anchor="start")
    s.text(X1 - 4, 204, "peor valor: pierde cuota", size=10, bold=True, color="red", anchor="end")
    s.circle(px(100), py(100), 3.5, tone="solid_dark")
    s.text(px(100) + 7, py(100) + 15, "mercado", size=9.5, color="muted", anchor="start")
    pts = [("Alfa: 1,00", 80, 80, "blue", 8, 16, "start"), ("Beta: 1,17", 92, 108, "green", -9, 4, "end"),
           ("Gamma: 1,04", 120, 125, "purple", -9, 4, "end"), ("Delta: 0,88", 112, 98, "red", 9, 4, "start")]
    for lab, p, v, c, dx, dy, anc in pts:
        x, y = px(p), py(v)
        s.circle(x, y, 5, tone="solid_" + c if c != "purple" else "purple")
        s.text(x + dx, y + dy, lab, size=10, bold=True, color=c, anchor=anc)
    _calc(s, 352, 26, 278, [
        ("Relación valor-precio", "índice de valor percibido / índice de precio"),
        ("Beta: 108 / 92", "= **1,17**: híbrida (ruta 3), gana cuota"),
        ("Gamma: 125 / 120", "= **1,04**: una diferenciación que compensa"),
        ("Alfa: 80 / 80", "= **1,00**: sin adornos, necesita el menor coste"),
        ("Delta: 98 / 112", "= **0,88**: zona de fracaso (6 a 7), pierde cuota"),
    ], size=10.5)
    s.box(352, 236, 278, 40, "Delta debe bajar su precio o subir el valor percibido", tone="red", size=10.5)
    return s.render()


def calc_gym_errc():
    s = Svg(640, 262, "Coste por socio al mes de un gimnasio ficticio: 45 euros, menos 18 por eliminar la piscina y las clases, menos 12 por reducir personal "
                      "y recepción, más 4 por el acceso 24 horas con app, da 19; a 29 euros el margen es del 34 por ciento, frente al 25 por ciento a 60 euros.")
    s.text(176, 20, "Coste por socio al mes (€)", size=11, bold=True)
    base, k, X, step, bw = 212, 3.3, 36, 68, 42
    items = [("coste\nanterior", 45, "tot", "grey"), ("eliminar\npiscina y\nclases", -18, "d", "red"), ("reducir\npersonal y\nrecepción", -12, "d", "orange"),
             ("crear\napp 24 h", 4, "d", "blue"), ("coste\nnuevo", 19, "tot", "green")]
    level = 0
    for i, (lab, v, kind, c) in enumerate(items):
        bx = X + i * step
        a, b = (0, v) if kind == "tot" else (level, level + v)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        fill = C["muted"] if c == "grey" else C[c]
        s.rect(bx, top, bw, bot - top, fill=fill, stroke=fill, rx=2, opacity=0.85)
        s.text(bx + bw / 2, top - 5, ("%d" % v) if kind == "tot" else ("%+d" % v).replace("-", "−"), size=10.5, bold=True,
               color="fg" if kind == "tot" else c)
        s.text(bx + bw / 2, base + 14, lab, size=9.5, color="muted")
        if i < len(items) - 1:
            s.line(bx + bw, base - level * k, bx + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(X - 6, base, X + 4 * step + bw + 6, base, color="muted")
    s.text(500, 20, "Precio, coste y margen al mes (€)", size=11, bold=True)
    K = 3.3
    for i, (lab, p, c) in enumerate([("antes\n60 €", 60, 45), ("ahora\n29 €", 29, 19)]):
        y = 32 + i * 36
        s.text(372, y + 13, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(414, y, c * K, 26, fill="light", stroke="line", rx=2)
        s.text(414 + c * K / 2, y + 17, "coste %d" % c, size=10, bold=True)
        s.rect(414 + c * K, y, (p - c) * K, 26, fill="green", stroke="green", rx=2, opacity=0.85)
        s.text(414 + c * K + (p - c) * K / 2, y + 17, "%d" % (p - c), size=10, bold=True, color="white")
    _calc(s, 372, 116, 258, [
        ("Nuevo coste", "45 − 18 − 12 + 4 = **19 €**"),
        ("Margen", "15 / 60 = 25% antes; 10 / 29 = **34%**"),
        ("Nueva demanda", "a 29 €: quien nunca fue al gimnasio"),
    ], size=10.5, tone="green")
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
            kp="Una empresa tiene una <b>ventaja competitiva</b> cuando obtiene de forma persistente una rentabilidad mayor que sus rivales. Las "
               "estrategias competitivas genéricas de Porter son las formas de conseguirla: <b>liderazgo en costes</b>, <b>diferenciación</b> y "
               "<b>segmentación o enfoque</b>, que aplica cualquiera de las dos primeras a un segmento reducido. El curso insiste en elegir: una "
               "empresa debe definirse por el coste o por la diferenciación.",
            fig=fig_generic(),
            ft="Las estrategias genéricas de Porter y el margen por taza",
            side=["Izquierda: dos fuentes de ventaja × dos ámbitos. Derecha: la misma idea en euros, margen = precio − coste unitario.",
                  "El líder en costes gana con la parte gris de la barra (el coste); el diferenciador, con su altura (el precio).",
                  "Quien queda a mitad de camino gana menos: ni ventaja en costes ni prima. En el reloj de Bowman se desliza hacia la ruta 6 (6.4.1)."],
            figs=[dict(t="El cálculo: un recorte de precio del 12% golpea a tres cadenas", fig=calc_price_war(),
                       cap="Las tres cadenas de la figura principal cuando los rincones de café de un supermercado obligan a bajar el precio un 12% (ejemplo resuelto 1).",
                       side=["Se aplica el mismo recorte en % a cada precio y se recalcula el margen: solo la cadena a mitad de camino queda por debajo de cero.",
                             "El diferenciador mantiene su precio solo si los clientes no ven nada equivalente: hay que comprobarlo con el poder de los clientes (3.3.1).",
                             "Cálculo completo en los ejemplos resueltos de esta unidad (6.7.1), caso 1."])],
            cap="Izquierda: las estrategias genéricas con los ejemplos del curso. Derecha: margen = precio − coste unitario; el líder en costes gana "
                "por el coste, el diferenciador por el precio y la empresa a mitad de camino por ninguno de los dos (cifras ilustrativas por taza).",
            how=[
                "Margen = precio − coste unitario, así que solo hay dos palancas. En la figura, la media del sector vende una taza a 2,50 € con un "
                "coste de 2,10 € (margen 0,40 / 2,50 = 16%). El líder en costes fija un precio algo menor, 2,30 €, pero su coste es de 1,70 €: 26%. "
                "El diferenciador cobra 3,50 € por una experiencia que cuesta 2,80 €: 20%, conseguido con el precio, no con el coste. La empresa a "
                "mitad de camino cobra el precio medio con un coste cercano a él: 8%.",
                "La ventaja nace de los recursos y capacidades (unidad 4) convertidos en cuatro bloques genéricos: la <b>eficiencia</b> y la "
                "<b>calidad</b> bajan el coste; la <b>innovación</b> y la <b>capacidad de respuesta al cliente</b> crean diferenciación. Para que "
                "cuente, el rasgo debe estar ligado a un factor clave de éxito del sector, ser lo bastante grande para importar y ser sostenible en el tiempo.",
                "En el caso, hay que nombrar la estrategia y demostrarla con dos comparaciones: precio frente a los rivales y coste frente a los "
                "rivales. Starbucks es un <b>diferenciador amplio</b>: su café cuesta bastante más que en un bar o en una cadena de comida rápida, y "
                "se gana esa prima con el producto, la tienda y el servicio. El curso pone a McDonald's y Primark como líderes en costes, a Apple y "
                "Crocs como diferenciadores, y a Ikea y Rolls-Royce como empresas enfocadas (bajo coste y lujo en un segmento).",
            ],
            trap="El enfoque no es una tercera forma de ganar dinero: dentro del nicho sigue haciendo falta un coste menor o la singularidad. Y un "
                 "precio alto por sí solo no es diferenciación: si el cliente no percibe el valor extra, la empresa está en la ruta 6 de Bowman "
                 "(6.4.1), no diferenciándose.",
            more='<div class="tbl"><table><thead><tr><th>Estrategia</th><th>Cómo gana más</th><th>Qué necesita</th><th>Ejemplos del curso</th></tr></thead><tbody>'
                 "<tr><td>Liderazgo en costes</td><td>Precio igual o algo menor, coste mucho menor</td><td>Escala, experiencia, eficiencia de procesos, control estricto del coste en toda la cadena de valor</td><td>McDonald's, Primark</td></tr>"
                 "<tr><td>Diferenciación</td><td>Precio premium por encima del coste extra de la singularidad</td><td>Marca, tecnología, innovación, prestaciones, servicio, red de distribuidores</td><td>Apple, Crocs, Starbucks</td></tr>"
                 "<tr><td>Enfoque (en costes o en diferenciación)</td><td>Sirve a un segmento mejor que los rivales generalistas</td><td>Una gama de productos reducida, un nicho de clientes o una región; coste o singularidad dentro de él</td><td>Ikea, Rolls-Royce</td></tr>"
                 "<tr><td>A mitad de camino</td><td>Ninguna</td><td>Una elección: bajar el coste o justificar una prima</td><td>Empresas que copian ambas sin liderar ninguna</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Margen = precio − coste</b>: los líderes en costes ganan por el coste, los diferenciadores por el precio; a mitad de camino no se gana por ninguno.",
                "La estrategia se demuestra con dos comparaciones: precio frente a los rivales y coste frente a los rivales. Starbucks = diferenciación amplia."],
            rule="Elegir coste o diferenciación, amplio o reducido, y demostrarlo con el precio y el coste frente a los rivales.",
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
            kp="Cada actividad de la cadena de valor (unidad 4) se puede gestionar para <b>bajar el coste</b> o para <b>añadir singularidad</b>. Un "
               "líder en costes gestiona toda la cadena para tener un coste bajo (escala, curva de experiencia, ubicaciones baratas, diseños "
               "sencillos); un diferenciador gasta donde el cliente lo nota (mejores insumos, menos defectos, imagen, servicio) y controla el coste "
               "en todo lo demás.",
            fig=fig_sources(),
            ft="Inductores de coste y de singularidad en cada actividad",
            side=["Cada columna se lee hacia abajo: cómo gestiona la actividad un líder en costes (azul), cómo la gestiona un diferenciador (morado) y qué hace Starbucks.",
                  "La cadena de valor en sí, con sus actividades primarias y de apoyo, está en 4.2.1.",
                  "Un diferenciador sigue controlando el coste en las actividades que el cliente no ve."],
            figs=[dict(t="El cálculo: la curva de experiencia del 80%", fig=calc_experience(),
                       cap="Nuestra empresa con 10.000 unidades y un rival con 40.000 en la misma curva del 80% (ejemplo resuelto 3): cada duplicación de la producción baja el coste unitario un 20%.",
                       side=["Cada paso a la derecha duplica la producción acumulada; cada paso hacia abajo es un −20% del coste unitario en una curva del 80%.",
                             "El volumen es el inductor de coste: la ventaja del líder crece mientras mantenga la mayor cuota.",
                             "La misma lógica que la matriz BCG (4.5.1), donde la cuota relativa sustituye al coste relativo."]),
                  dict(t="El cálculo: ¿se paga sola la prima?", fig=calc_premium(),
                       cap="Una cafetería gasta 0,60 € más por taza en café, baristas y tienda, y cobra 1,20 € más (ejemplo resuelto 2).",
                       side=["La prima debe superar el coste extra de la singularidad: aquí, 1,20 € frente a 0,60 € por taza.",
                             "El volumen de equilibrio es el colchón: el beneficio se mantiene aunque se pierda el 43% de las tazas (punto muerto, 5.2.1).",
                             "Después hay que comprobar la percepción: si el cliente solo ve un precio más alto, la cafetería está en la ruta 6 de Bowman (6.4.1)."])],
            cap="En cada actividad primaria: cómo baja el coste un líder en costes (azul, arriba), cómo añade singularidad un diferenciador "
                "(morado) y qué hace Starbucks (naranja). Las actividades de apoyo alimentan las dos estrategias.",
            how=[
                "La figura se lee de arriba abajo: en cada actividad primaria, el recuadro azul es cómo recorta el coste un líder en costes y el "
                "morado, cómo añade valor un diferenciador. Las actividades de apoyo también cuentan: una estructura plana y unos sistemas de "
                "información sencillos recortan los gastos generales; la I+D, los incentivos a la calidad y la formación alimentan la singularidad.",
                "El inductor de coste más fuerte en la industria es la <b>curva de experiencia</b> (efecto experiencia, figura pequeña): con una "
                "curva del 80%, cada duplicación del volumen acumulado baja el coste unitario un 20%. Si el coste es de 100 € con 1.000 unidades, es "
                "de 80 € con 2.000, 64 € con 4.000 y 51 € con 8.000. La empresa con más volumen tiene el coste más bajo; por eso los líderes en costes "
                "persiguen la cuota, y por eso pasarse es un riesgo (crecer por crecer en cuota, productos estándar rígidos, ceguera ante los cambios en la demanda).",
                "La tecnología digital añade palancas a las tres estrategias. Coste: menores costes de transacción (sin papel, sin visitas "
                "comerciales) y desintermediación (sin intermediarios, sin tienda física). Diferenciación: personalización masiva y clientes que "
                "participan en el diseño. Enfoque: una empresa pequeña puede llegar online a un nicho disperso y reaccionar rápido a través de las redes sociales.",
                "En el caso, «¿de dónde sale la ventaja?» se responde actividad a actividad con evidencia del caso. Starbucks: solo café arábica "
                "(logística interna), tueste propio y bebidas hechas al momento (operaciones), tiendas propias en zonas concurridas (logística "
                "externa), la tienda y la app Rewards como marketing, y baristas formados (servicio). Después hay que comprobar que la prima se "
                "paga: si un café mejor y los baristas añaden 0,60 € por taza y el precio sube 1,20 €, la estrategia solo funciona si el volumen no "
                "cae demasiado (ejemplo resuelto 2).",
            ],
            trap="No hay que recitar la cadena de valor en general: cada actividad se liga a la estrategia con un hecho del caso. Un diferenciador "
                 "sigue teniendo que controlar el coste en las actividades que el cliente no ve, y un líder en costes no puede bajar la calidad por "
                 "debajo de lo que el cliente acepta.",
            more='<div class="tbl"><table><thead><tr><th>Estrategia genérica</th><th>Palanca digital</th><th>Ejemplo de la lógica</th></tr></thead><tbody>'
                 "<tr><td>Liderazgo en costes</td><td>Menores costes de transacción; desintermediación; menores costes de búsqueda</td><td>Vender online sin tiendas ni visitas comerciales</td></tr>"
                 "<tr><td>Diferenciación</td><td>Personalización masiva; clientes que codiseñan; paridad de costes con una experiencia única</td><td>Configurar online el propio producto</td></tr>"
                 "<tr><td>Enfoque</td><td>Llegar a un nicho disperso; redes sociales para escuchar y responder rápido al cliente</td><td>Una marca pequeña que vende en todo el mundo a una comunidad</td></tr>"
                 "</tbody></table></div>",
            sm=["Inductores de coste: escala, curva de experiencia (−20% por duplicación en una curva del 80%), ubicación, diseño sencillo, estructura ligera, desintermediación.",
                "Inductores de singularidad: mejores insumos, pocos defectos, innovación, imagen, servicio, personalización masiva. Starbucks: arábica, tueste propio, tiendas, baristas, app."],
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
            kp="La prueba de una estrategia genérica es si protege el margen de las <b>cinco fuerzas</b> de Porter (unidad 3). El liderazgo en "
               "costes protege con el <b>precio</b>: sobrevive a las guerras de precios y resiste a clientes con poder. La diferenciación protege con "
               "la <b>fidelidad</b>: menos alternativas reales, más barreras de entrada, margen de maniobra. El enfoque toma prestada cualquiera de "
               "las dos defensas dentro de su nicho. Cada una tiene además sus propios riesgos (desventajas).",
            fig=fig_risks(),
            ft="Cada estrategia genérica frente a las cinco fuerzas",
            side=["Cada fila se lee de lado a lado: cómo se defiende cada estrategia de una fuerza. La fila roja es cómo suele fracasar cada estrategia.",
                  "Las fuerzas y lo que impulsa cada una están en 3.3.1.",
                  "En el examen: una frase por fuerza y después el riesgo principal con un hecho del caso."],
            figs=[dict(t="El cálculo: los clientes aprietan el precio de una taza", fig=calc_squeeze(),
                       cap="Los clientes bajan el precio de 2,50 € a 2,20 €: en verde, el margen que queda; en rojo, una pérdida. Las cifras de coste son ilustrativas.",
                       side=["Los clientes solo pueden bajar el precio hasta lo que aguantan los rivales más eficientes; el líder en costes sigue a flote.",
                             "La empresa a mitad de camino es la primera en perder dinero cuando aprieta cualquier fuerza.",
                             "El margen del diferenciador absorbe un golpe de los proveedores, o los clientes fieles aceptan que se traslade al precio."]),
                  dict(t="Starbucks frente a las cinco fuerzas", fig=fig_sbux_forces(),
                       cap="El caso del curso del módulo 4: la experiencia contiene a entrantes, proveedores y clientes; la imitación y los sustitutivos presionan la prima.",
                       side=["Verde: fuerzas que la diferenciación contiene. Naranja: fuerzas que presionan la prima.",
                             "Los puntos débiles, la imitación y los sustitutivos, son justo los riesgos de la diferenciación de la fila roja del cuadro principal.",
                             "El mismo método que las cinco fuerzas del caso McDonald's (3.3.1), aplicado a la estrategia de una empresa."])],
            cap="Cómo se defiende cada estrategia genérica de cada fuerza (celdas blancas) y cómo suele fracasar cada una (fila roja).",
            how=[
                "Se trabaja fuerza a fuerza con cifras. Supongamos que clientes con poder bajan el precio de una taza de 2,50 € a 2,20 €. La "
                "empresa media (coste 2,10 €) conserva 0,10 €; el líder en costes (coste 1,70 €) conserva 0,50 € y sigue ganando dinero cuando los "
                "rivales no pueden. Los clientes solo pueden bajar el precio hasta el coste del siguiente rival más eficiente, y eso protege al líder.",
                "Un diferenciador con un margen de 0,70 € puede absorber una subida de 0,20 € en el precio del café en grano y seguir ganando "
                "0,50 €, o trasladarla, porque sus clientes fieles no tienen una alternativa equivalente. La fidelidad también es una barrera de "
                "entrada y debilita a los sustitutivos.",
                "La fila inferior es donde fracasan las estrategias. Liderazgo en costes: depender de un insumo o de una actividad, imitación fácil, "
                "una tecnología que deja sin valor la experiencia acumulada, rigidez por la estandarización. Diferenciación: una singularidad que el "
                "cliente no valora, un exceso de ella, una prima demasiado alta, copias e imitaciones, una marca diluida por extensiones de línea, o "
                "una distancia entre cómo ven la diferencia compradores y vendedores. Enfoque: la ventaja en coste se erosiona en un segmento "
                "pequeño, los rivales imitan o el nicho es demasiado estrecho.",
                "En el examen, después de nombrar la estrategia, se pone a prueba con una frase por fuerza y se termina con el riesgo principal. "
                "Starbucks muestra las dos caras: su experiencia crea fidelidad y una prima, pero las cadenas de comida rápida copiaron las bebidas "
                "de espresso a precios más bajos (el McCafé de McDonald's), y en 2008 Starbucks cerró sus tiendas de EE. UU. durante tres horas para "
                "volver a formar a los baristas, defendiendo la experiencia que justifica la prima.",
            ],
            trap="No hay que decir que una estrategia es buena en general: es buena frente a fuerzas concretas. Y una ventaja en costes basada en un "
                 "único insumo barato (energía, mano de obra en un país) es frágil: si ese insumo sube, la ventaja desaparece.",
            sm=["El <b>coste</b> se defiende con el precio: sobrevive a guerras de precios, resiste a los clientes, la escala es barrera de entrada. La "
                "<b>diferenciación</b>, con la fidelidad: menos alternativas, margen de maniobra.",
                "Riesgos: imitación, insumos más caros, experiencia obsoleta (coste); prima demasiado alta, singularidad no valorada, marca diluida (diferenciación); nicho demasiado pequeño (enfoque)."],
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
            kp="El reloj estratégico de Bowman sitúa cada estrategia según el <b>precio</b> que paga el cliente y el <b>valor añadido</b> que "
               "percibe. Las rutas 1 y 2 se basan en el precio, la ruta 3 (híbrida) da más valor por menos, las rutas 4 y 5 son de diferenciación, "
               "y las rutas 6, 7 y 8, un precio más alto o un valor más bajo sin nada a cambio, suelen fracasar.",
            fig=fig_bowman(),
            ft="El reloj de Bowman: ocho rutas según precio y valor",
            side=["Las flechas salen del centro, la media del mercado: hacia arriba, más valor percibido; hacia la derecha, un precio más alto.",
                  "Las rutas 1 a 5 pueden funcionar; el cuarto sombreado (6, 7, 8) cobra más o da menos sin nada a cambio.",
                  "La matriz de Porter (6.1.1) parte del coste de la empresa; el reloj mira con los ojos del cliente."],
            figs=[dict(t="El cálculo: la relación valor-precio de cuatro rivales", fig=calc_value_for_money(),
                       cap="Cuatro rivales situados con índices de precio y de valor percibido, mercado = 100 (ejemplo resuelto 4); el cociente dice quién gana cuota.",
                       side=["Se divide el índice de valor percibido entre el índice de precio: por encima de 1, el cliente recibe más de lo que paga.",
                             "Los puntos por encima de la diagonal discontinua ganan cuota; los de debajo la pierden.",
                             "Cálculo completo en el ejemplo resuelto 4 (6.7.1)."])],
            cap="El reloj: el precio en el eje horizontal y el valor añadido percibido en el vertical; el cuarto sombreado reúne las rutas que "
                "suelen fracasar. Derecha: cada ruta con un ejemplo.",
            how=[
                "El reloj mira la matriz de Porter desde el lado del cliente: lo que importa no es el coste propio, sino el precio en relación con "
                "el valor percibido. Con índices en los que la media del mercado es 100 en ambos, una empresa híbrida con precio 90 y valor 110 "
                "ofrece claramente más valor (cociente 1,22); una empresa con precio 115 y valor 100 (ruta 6) pierde cuota salvo que los rivales "
                "también suban precios (cociente 0,87).",
                "La ruta híbrida es la combinación contra la que advertía Porter, pero funciona cuando el bajo coste nace de la escala o de un "
                "modelo de negocio inteligente: Ikea ofrece diseño a bajo precio porque los clientes eligen, transportan y montan los muebles ellos mismos.",
                "En el examen, se sitúa a la empresa y a sus rivales en el reloj con datos del caso (índice de precio, valoraciones de calidad, "
                "reseñas, tendencia de la cuota) y se argumenta el movimiento. Una marca premium que pierde cuota frente a copias más baratas se "
                "desliza de la ruta 4 hacia la 6 si su valor percibido no acompaña. Starbucks está en la ruta 4: un precio más alto justificado por "
                "un producto y una experiencia que se perciben mejores.",
            ],
            trap="Bowman usa el valor <b>percibido</b>, no la calidad real ni el coste: un producto puede estar mejor hecho y seguir en la ruta 8 si "
                 "el cliente no lo nota. Y la ruta 1 (sin adornos) es una estrategia válida para clientes sensibles al precio, no un fracaso.",
            sm=["Dos ejes: precio y valor añadido percibido. Rutas 1–2, precio; 3, híbrida; 4–5, diferenciación; 6, 7 y 8 fracasan.",
                "Se sitúa a la empresa y a cada rival con índices (mercado = 100) y se dice hacia dónde se desliza."],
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
            kp="Un océano rojo es un mercado existente en el que las empresas pelean por la cuota con los mismos factores. Un <b>océano azul</b> "
               "(Kim y Mauborgne) crea demanda nueva mediante la <b>innovación en valor</b>: menor coste y más valor para el cliente a la vez. Las "
               "herramientas son el <b>lienzo estratégico</b> (la curva de valor de cada competidor en los factores en los que compite el sector) y "
               "las <b>cuatro acciones</b>: eliminar, reducir, incrementar, crear (ERRC).",
            fig=fig_blue(),
            ft="Lienzo estratégico y ERRC: la Nintendo Wii",
            side=["Dos curvas de valor: los rivales (rojo, discontinua) invierten en los mismos factores; la Wii (azul) se separa.",
                  "ERRC convierte el lienzo en acciones: lo que se elimina y se reduce paga lo que se incrementa y se crea.",
                  "Una curva nueva dirigida a los no clientes es también un modelo de negocio nuevo: hay que trasladarla al lienzo de 2.6.1."],
            figs=[dict(t="El cálculo: la nueva curva de valor del gimnasio", fig=calc_gym_errc(),
                       cap="Un gimnasio ficticio redibujado con ERRC: el coste por socio baja de 45 € a 19 €, así que un precio de 29 € deja más margen que el de 60 €.",
                       side=["Las barras de eliminar y reducir pagan lo que se crea: el coste baja mientras sube el valor para el cliente objetivo.",
                             "El margen en % sube incluso a la mitad de precio: eso es innovación en valor, no un descuento.",
                             "La versión hotelera del mismo cálculo es el ejemplo resuelto 5 (6.7.1)."])],
            cap="La curva de valor de la Wii se separa de la de sus rivales: baja donde ellos invierten (precio, potencia, reproducción de películas) "
                "y sube donde nadie ofrecía nada (facilidad de uso, movimiento, juego en familia). Las puntuaciones son ilustrativas.",
            how=[
                "Se dibuja el lienzo: se ponen en el eje horizontal los factores en los que compite el sector, se puntúa a cada competidor de 0 a 5 y "
                "se unen los puntos. Cuando todas las curvas de valor se parecen, el sector es un océano rojo. Una buena curva nueva tiene "
                "<b>foco</b> (no invierte en todos los factores), <b>divergencia</b> (su forma es distinta de la de los rivales) y un eslogan claro.",
                "La Wii de Nintendo (2006), un ejemplo del curso, muestra la lógica. Sony y Microsoft competían en potencia gráfica y funciones para "
                "jugadores expertos. La Wii eliminó la reproducción de películas y el disco duro, redujo la potencia gráfica y el precio (unos 250 $ "
                "frente a 300–600 $ de sus rivales), incrementó la facilidad de uso y el juego en familia, y creó el control por movimiento. Atrajo a "
                "gente que nunca había jugado y vendió más de 100 millones de consolas.",
                "La innovación en valor tiene que verse en las cifras: lo que se elimina y se reduce paga lo que se incrementa y se crea. En un "
                "gimnasio ficticio, eliminar la piscina y las clases ahorra 18 € por socio al mes, reducir personal y recepción ahorra 12 €, y el "
                "acceso 24 horas con app (crear) cuesta 4 €: el coste por socio baja de 45 € a 45 − 18 − 12 + 4 = 19 €. A 29 € en lugar de 60 €, el "
                "margen es de 10 € por socio (34%, frente a 15 / 60 = 25% antes) y el precio bajo atrae a gente que nunca se había apuntado a un gimnasio.",
                "En el examen, una pregunta de océano azul pide proponer una curva nueva: dibujar un lienzo pequeño con la empresa y dos rivales, "
                "rellenar la matriz ERRC con elementos del caso, comprobar que el coste baja y nombrar a los nuevos clientes. Se buscan entre tres "
                "niveles de no clientes: los que están a punto de dejar el sector, los que lo rechazan y los que nunca lo han considerado. Starbucks "
                "se cita a menudo por convertir un producto básico, el café, en una experiencia, el tercer lugar, por la que la gente paga más.",
            ],
            trap="Un océano azul no es simple diferenciación: si solo se incrementa y se crea, el coste sube y la empresa es un diferenciador en el "
                 "mismo océano rojo. Y los océanos azules se copian: en 2010 Sony y Microsoft lanzaron sus propios mandos por movimiento, y el agua "
                 "volvió a teñirse de rojo.",
            more='<div class="tbl"><table><thead><tr><th>Acción</th><th>Pregunta</th><th>Efecto</th></tr></thead><tbody>'
                 "<tr><td>Eliminar</td><td>¿Qué factores que el sector da por sentados deben desaparecer?</td><td>Coste ↓</td></tr>"
                 "<tr><td>Reducir</td><td>¿Qué factores deben quedar muy por debajo del estándar del sector?</td><td>Coste ↓</td></tr>"
                 "<tr><td>Incrementar</td><td>¿Qué factores deben quedar muy por encima del estándar del sector?</td><td>Valor ↑</td></tr>"
                 "<tr><td>Crear</td><td>¿Qué factores no ha ofrecido nunca el sector?</td><td>Valor ↑, demanda nueva</td></tr>"
                 "</tbody></table></div>",
            sm=["Lienzo estratégico: factores × puntuación de cada competidor; curvas que se parecen = océano rojo.",
                "ERRC: eliminar + reducir bajan el coste, incrementar + crear añaden valor; la innovación en valor necesita ambas. Wii: sin películas, menos potencia, 250 $, control por movimiento, familias."],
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
            kp="Los sectores pasan por cuatro etapas del ciclo de vida de la industria: <b>emergente</b>, <b>crecimiento</b>, <b>madurez</b> y "
               "<b>declive</b>. Las estrategias genéricas, las actividades que crean valor y los objetivos cambian con la etapa. En el declive, la "
               "elección depende de dos cosas: lo favorable que sea el declive del sector y si la empresa tiene fortalezas para quedarse.",
            fig=fig_life(),
            ft="Las cuatro etapas del ciclo de vida de la industria",
            side=["La curva son las ventas del sector; las líneas discontinuas marcan las etapas. Debajo de cada una: sus rasgos, la estrategia y un ejemplo.",
                  "En la madurez solo se crece quitando cuota a los rivales: coste, servicio o un segmento rentable, o diversificar (7.3.1).",
                  "Netflix aparece dos veces: el streaming cuando emergía y el DVD por correo en declive."],
            cap="Ventas del sector a lo largo del tiempo, con los rasgos y la estrategia que encajan en cada etapa.",
            fig2=fig_decline(),
            ft2="Estrategias en el declive, y cosechar frente a vender",
            side2=["Izquierda: estructura del sector × fortalezas de la empresa para quedarse da cuatro estrategias de declive.",
                   "Derecha: cosechar o vender es una comparación de VAN (5.4.1): el valor actual de la caja que queda frente a la oferta."],
            figs=[dict(t="El cálculo: mapas de carreteras, ¿cosechar o vender ya?", fig=calc_road_maps(),
                       cap="Un fabricante ficticio de mapas de carreteras impresos que pierde un 25% de ventas al año frente a las apps de navegación, con una oferta de 9 M€ sobre la mesa (ejemplo resuelto 6).",
                       side=["Primero se sitúa a la empresa en la matriz; después las cifras confirman la celda.",
                             "Se descuenta la caja de cada año al 10%, se añade la venta de activos del último año y se compara con la oferta.",
                             "Cálculo completo en el ejemplo resuelto 6 (6.7.1)."])],
            cap2="Izquierda: la matriz del declive. Derecha: cosechar vale algo más que una oferta de 14 M€ si el declive es lento, y mucho menos si se acelera.",
            how=[
                "Los sectores emergentes conviven con la incertidumbre: costes de arranque altos, demanda lenta y riesgo alto. Tres decisiones: "
                "dar forma al sector (estándares, precios) a favor propio; elegir cuándo entrar, ya que el pionero gana imagen, aprendizaje, fidelidad "
                "y los mejores insumos y canales, pero paga por crear la tecnología y educar al cliente y puede ver su inversión obsoleta; y gestionar "
                "el riesgo (aprender de los primeros usuarios, finanzas estrictas, flexibilidad).",
                "En el crecimiento hay que construir un producto de marca y diferenciado y la capacidad para seguir a la demanda. En la madurez solo "
                "se crece quitando cuota a los rivales: construir una ventaja sólida (menor coste, servicio, el segmento más rentable) o cambiar de "
                "terreno: diversificar (unidad 7), comprar rivales o salir al exterior para alargar el ciclo. Nintendo renovó un mercado de consolas "
                "maduro con la Wii y la Switch; LEGO salió de su crisis de principios de los 2000 con líneas con licencia (Star Wars, Harry Potter, "
                "Marvel), videojuegos y películas.",
                "En el declive se usa la matriz (segunda figura). Netflix cosechó su negocio de DVD por correo, gestionándolo con poca inversión hasta "
                "2023 mientras construía el streaming. Fujifilm llevó su química de película fotográfica a la salud y los materiales avanzados, "
                "mientras que Kodak se quedó demasiado tiempo en la película y se declaró en quiebra en 2012. IBM vendió su negocio de PC a Lenovo en "
                "2005, una salida temprana de un mercado convertido en producto básico cuando aún se pagaba un buen precio.",
                "Cosechar o vender es un cálculo: si cosechar da 6, 5, 4 y 3 M€ en cuatro años, al 10% su valor actual es 5,5 + 4,1 + 3,0 + 2,0 = "
                "14,6 M€, algo mejor que una oferta de 14 M€ hoy. Si el declive se acelera (6, 4, 2, 0), baja a 10,3 M€ y gana vender ya. Por eso el "
                "curso dice que una retirada rápida debe ser temprana: los compradores pagan antes de que el declive sea evidente.",
            ],
            trap="La madurez no es declive, y una recesión tampoco: el declive es una caída permanente de la demanda causada por sustitutivos, "
                 "nuevas necesidades o la demografía. Y cosechar puede acelerar el declive del negocio e incluso del sector entero.",
            more='<div class="tbl"><table><thead><tr><th>Estrategia de declive</th><th>Qué significa</th><th>Encaja cuando</th><th>Riesgo</th></tr></thead><tbody>'
                 "<tr><td>Liderazgo</td><td>Lograr una posición dominante (a menudo comprando capacidad a los rivales) y controlar cómo evoluciona el sector</td><td>Declive favorable, empresa con fortalezas</td><td>Pagar por una capacidad que sigue encogiendo</td></tr>"
                 "<tr><td>Nicho (segmentación)</td><td>Quedarse con el segmento más atractivo y con futuro</td><td>Un segmento con demanda estable que valora a la empresa</td><td>El nicho también entra en declive</td></tr>"
                 "<tr><td>Cosecha</td><td>Maximizar el flujo de caja y minimizar la inversión</td><td>Clientes fieles, declive lento</td><td>Difícil de gestionar; acelera el declive</td></tr>"
                 "<tr><td>Retirada rápida</td><td>Vender el negocio al principio del declive para maximizar el precio</td><td>Sin fortalezas, declive desfavorable</td><td>Encontrar comprador; detectar pronto el declive</td></tr>"
                 "</tbody></table></div>",
            sm=["Emergente: dar forma al sector, momento de entrada, gestión del riesgo. Crecimiento: marca y capacidad. Madurez: coste, servicio, "
                "segmento, o reorientarse (diversificar, adquirir, salir al exterior).",
                "Matriz del declive: favorable + fortalezas → liderazgo o nicho; desfavorable + sin fortalezas → desinversión rápida. Cosechar o vender = VA de la caja que queda frente a la oferta."],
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
