"""Unidad 8: competir desde la tecnología, la sostenibilidad y el talento (módulos 6, 7 y 8: Netflix, Ikea, Glovo)."""
from svg import Svg, TONES

N = 8
TITLE = "Competir desde la tecnología, la sostenibilidad y el talento"
SHORT = "Tecnología, ASG, talento"


def _n(v, d=1):
    """Número con formato español: coma decimal y punto de miles."""
    s = "%.*f" % (d, v)
    neg = s.startswith("-")
    ent, _, dec = s.lstrip("-").partition(".")
    ent = "{:,}".format(int(ent)).replace(",", ".")
    return ("−" if neg else "") + ent + ("," + dec if dec else "")


class _F:
    """Formato para hbars/vbars (llaman a fmt.format(v))."""
    def __init__(self, d=1, pre="", post="", mult=1):
        self.d, self.pre, self.post, self.mult = d, pre, post, mult

    def format(self, v):
        return self.pre + _n(v * self.mult, self.d) + self.post


INTRO = [
    "Los módulos 6 a 8 del curso añaden tres <b>palancas</b> a las estrategias competitivas y corporativas de las Unidades 6 y 7: la "
    "<b>tecnología</b> (el caso Netflix), la <b>sostenibilidad</b> (Ikea) y el <b>talento</b> (Glovo). Ninguna es una estrategia por sí sola: "
    "cada una baja el coste, sube la disposición a pagar del cliente o abre nuevo crecimiento, y el examen pide decir cuál, con un número.",
    "En un caso aparecen como preguntas del tipo: ¿qué modelo de negocio digital sigue la empresa y hacia dónde debe moverse?, ¿qué temas de "
    "sostenibilidad son materiales y qué objetivos se derivan de ellos?, ¿cómo debe la empresa contratar, formar, evaluar y retribuir a su gente "
    "para que la estrategia se cumpla? Las herramientas son la matriz de modelos de negocio digitales del MIT CISR, la economía de plataformas y "
    "suscripciones, los criterios ASG (ESG) y la matriz de materialidad, la economía circular y la contabilidad del carbono, el ciclo de RRHH "
    "de la contratación a la jubilación, y la evaluación y la retribución.",
    "Termoibérica es el ejemplo que recorre la unidad: un proveedor que vende a través de instaladores, un fabricante de bombas de calor cuyo "
    "producto está en el centro de la transición energética y una empresa cuyo sistema de bonus empujó a sus directores de país en la dirección equivocada.",
]

KEYWORDS = [
    ("Modelo de negocio digital (DBM)", "matriz del MIT CISR que cruza el conocimiento del cliente final con el diseño del negocio (cadena de valor o ecosistema): proveedor, omnicanal, productor modular, impulsor del ecosistema."),
    ("Plataforma y ecosistema", "una plataforma pone en contacto a dos o más grupos y crece con los efectos de red; el ecosistema es la red coordinada de empresas, dispositivos y clientes que la rodea."),
    ("ASG (ESG)", "criterios ambientales, sociales y de gobernanza que usan inversores y reguladores para juzgar a una empresa más allá de sus resultados financieros."),
    ("ODS", "los 17 Objetivos de Desarrollo Sostenible de la ONU, adoptados en 2015 para 2030; una empresa elige los pocos a los que más contribuye."),
    ("Materialidad", "los temas de sostenibilidad que importan a la vez al negocio y a sus grupos de interés; entran en la estrategia, los objetivos y la memoria."),
    ("Economía circular", "mantener productos y materiales en uso mediante la reutilización, la reparación, la refabricación y el reciclaje, en lugar de extraer, fabricar y tirar."),
    ("Ciclo de RRHH (from hire to retire)", "todo el ciclo del empleado: planificación, reclutamiento, selección, inducción, formación, evaluación, retribución, carrera y salida."),
    ("Evaluación del desempeño", "juzgar cómo trabajan las personas frente a estándares de comportamiento o de resultados, para formarlas, pagarlas y promocionarlas."),
]

SM_BIG = dict(
    title="Tres palancas, una prueba",
    sm=[
        "<b>Tecnología</b>: sitúa a la empresa en la matriz DBM (conocimiento del cliente × diseño del negocio), nombra su ventaja digital y el movimiento que debe hacer (8.1.1).",
        "<b>Plataformas y suscripciones</b>: muestra el efecto de red y calcula la economía unitaria: contribución por pedido, LTV / CAC (8.2.1).",
        "<b>Sostenibilidad</b>: construye la matriz de materialidad con temas del caso y convierte los tres primeros en objetivos (8.3.1); cuenta las emisiones por alcance (8.4.1).",
        "<b>Talento</b>: recorre el ciclo de RRHH y comprueba que las cinco decisiones de RRHH encajan con la estrategia (8.5.1); corrige lo que premia el bonus (8.6.1).",
        "Cierra cada respuesta con el vínculo a la ventaja: menor coste, mayor disposición a pagar o nuevo crecimiento.",
    ],
    rule="Una palanca solo cuenta si mueve el coste, la disposición a pagar o el crecimiento: di cuál, con un número.",
)


def _soft(tone):
    return TONES[tone][0], TONES[tone][1]


# ------------------------------------------------------------------ 8.1 DBM
def fig_dbm():
    s = Svg(640, 386, "Matriz de modelos de negocio digitales del MIT CISR: conocimiento del cliente final (parcial o completo) frente al diseño del negocio "
                      "(cadena de valor o ecosistema). Cuatro cuadrantes: proveedor, omnicanal, productor modular e impulsor del ecosistema, con los "
                      "movimientos típicos entre ellos dibujados como flechas alrededor de la matriz.")
    X0, Y0, CW, CH, G = 84, 34, 236, 135, 6
    cells = [
        (0, 0, "Omnicanal", "blue",
         "Posee la relación con el cliente en canales físicos y digitales; agrupa productos según momentos vitales.",
         "experiencia de cliente", "Walmart, Carrefour, BBVA"),
        (1, 0, "Impulsor del ecosistema", "green",
         "El destino de todo un ámbito: suma ofertas complementarias e incluso rivales y cobra una renta por cada cruce.",
         "las tres", "Amazon, WeChat, Fidelity; Netflix (curso)"),
        (0, 1, "Proveedor", "orange",
         "Vende por la cadena de otro; gana como productor de bajo coste; arriesga poder y margen.",
         "contenido (el producto)", "Sony (TV en tiendas), Vanguard (brókeres)"),
        (1, 1, "Productor modular", "purple",
         "Producto plug-and-play que encaja en cualquier ecosistema mediante API; debe ser de los mejores e innovar siempre.",
         "plataforma", "PayPal, Amazon Web Services"),
    ]
    for c, r, title, tone, body, adv, ex in cells:
        x, y = X0 + c * (CW + G), Y0 + r * (CH + G)
        f, st = _soft(tone)
        s.rect(x, y, CW, CH, fill=f, stroke=st, rx=8)
        s.text(x + 12, y + 21, title, size=13, color=st, anchor="start", bold=True)
        s.box(x + 4, y + 27, CW - 8, 56, body, tone="none", size=10.5, align="start", valign="top", pad=8)
        s.pill(x + 12, y + CH - 47, "Ventaja digital: " + adv, tone=tone, size=10)
        s.text(x + 12, y + CH - 11, ex, size=10, color="muted", anchor="start", italic=True)
    xm1, xm2 = X0 + CW * 0.62, X0 + CW + G + CW * 0.38
    ym1, ym2 = Y0 + CH + G + CH * 0.5, Y0 + CH * 0.5
    s.arrow(xm1, 22, xm2, 22, color="green", label="abrir la plataforma a terceros, incluso rivales", lsize=10, loff=(0, -7), sw=1.6)
    s.arrow(xm1, 340, xm2, 340, color="purple", label="exponer el producto mediante API", lsize=10, loff=(0, 15), sw=1.6)
    s.arrow(54, ym1, 54, ym2, color="blue", sw=1.6)
    s.vtext(67, Y0 + CH + G / 2, "ir directo (D2C), captar datos del cliente", size=10, color="blue", bold=False)
    s.arrow(578, ym1, 578, ym2, color="green", sw=1.6)
    s.vtext(592, Y0 + CH + G / 2, "añadir la relación con el cliente", size=10, color="green", bold=False)
    s.vtext(14, Y0 + CH + G / 2, "Conocimiento del cliente final", size=11)
    s.vtext(34, Y0 + CH / 2, "Completo", size=10.5, color="muted", bold=False)
    s.vtext(34, Y0 + CH + G + CH / 2, "Parcial", size=10.5, color="muted", bold=False)
    s.text(X0 + CW / 2, 326, "Cadena de valor", size=10.5, color="muted")
    s.text(X0 + CW + G + CW / 2, 326, "Ecosistema", size=10.5, color="muted")
    s.text(X0 + CW + G / 2, 378, "Diseño del negocio: quién controla marca, precio, contratos, datos y PI", size=11, bold=True)
    return s.render()


def mini_dbm():
    s = Svg(200, 110, "Pequeña matriz de dos por dos con Netflix pasando de la columna de cadena de valor a la de ecosistema en la fila superior.")
    x0, y0, cw, ch, g, gx = 30, 6, 72, 40, 3, 22
    names = [["Omnicanal", "Impulsor"], ["Proveedor", "Modular"]]
    for r in range(2):
        for c in range(2):
            x, y = x0 + c * (cw + gx), y0 + r * (ch + g)
            s.rect(x, y, cw, ch, fill="grey", stroke="line", rx=4)
            s.text(x + 4, y + 12, names[r][c], size=9, color="muted", anchor="start")
    s.circle(92, 32, 4.5, tone="solid_orange")
    s.circle(134, 32, 4.5, tone="solid_green")
    # el movimiento cruza el hueco entre las dos columnas y se detiene 1 px antes de la celda derecha
    s.arrow(x0 + cw + 1, 32, x0 + cw + gx - 1, 32, color="orange", sw=1.4)
    s.text(85, 35.5, "Netflix '99", size=9, color="orange", bold=True, anchor="end")
    s.text(141, 35.5, "hoy", size=9, color="green", bold=True, anchor="start")
    s.vtext(16, 49, "datos del cliente", size=9, color="muted", bold=False)
    s.text(115, 104, "cadena de valor → ecosistema", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.2 plataformas
def fig_platform():
    s = Svg(640, 330, "Plataforma de reparto de tres lados: clientes, restaurantes y tiendas, y repartidores alrededor de la app. Las flechas continuas muestran "
                      "el dinero de un pedido ilustrativo; las flechas verdes discontinuas muestran los efectos de red. Derecha: la contribución por pedido.")
    # tres lados en una fila, repartidores bajo la plataforma
    s.box(14, 130, 90, 56, "pide y paga", tone="blue", title="Clientes", size=10.5)
    s.box(172, 124, 130, 68, "Plataforma: app, emparejamiento, pagos, datos", tone="solid_blue", size=11, bold=True)
    s.box(370, 124, 90, 68, "demanda extra", tone="orange", title="Restaurantes, tiendas", size=10.5)
    s.box(172, 244, 130, 52, "reparten; cobran por pedido", tone="grey", title="Repartidores", size=10.5)
    s.arrow(104, 166, 171, 166, color="blue", sw=1.6)
    s.text(138, 145, "cesta 25 €", size=10, color="blue", bold=True)
    s.text(138, 158, "+ envío 3 €", size=10, color="blue", bold=True)
    s.arrow(302, 166, 369, 166, color="orange", sw=1.6)
    s.text(336, 145, "paga 18,75 €", size=10, color="orange", bold=True)
    s.text(336, 158, "(−25%)", size=10, color="orange", bold=True)
    s.arrow(237, 192, 237, 243, color="fg", sw=1.6)
    s.text(245, 222, "4,50 € por entrega", size=10, color="fg", bold=True, anchor="start")
    # efectos de red
    s.path("M59,129 L59,84 L415,84 L415,123", color="green", dash="5 3", head="both", sw=1.5)
    s.text(237, 76, "efecto de red cruzado: cada lado atrae al otro", size=10.5, color="green", bold=True)
    s.path("M171,270 L59,270 L59,187", color="green", dash="5 3", head="end", sw=1.5)
    s.text(115, 240, "más pedidos,", size=10, color="green", italic=True)
    s.text(115, 253, "entrega más rápida", size=10, color="green", italic=True)
    s.text(237, 316, "plataforma de tres lados tipo Glovo; cifras ilustrativas", size=9.5, color="muted", italic=True)
    # panel de economía unitaria
    x = 470
    s.rect(x, 22, 160, 300, fill="grey", stroke="line", rx=8)
    s.text(x + 80, 42, "Un pedido", size=11.5, bold=True)
    rows = [("Cesta", "25,00 €", "fg"), ("Comisión 25%", "+ 6,25 €", "green"), ("Envío", "+ 3,00 €", "green"),
            ("Repartidor", "− 4,50 €", "red")]
    for i, (a, b, c) in enumerate(rows):
        y = 70 + i * 26
        s.text(x + 10, y, a, size=10.5, anchor="start", color="muted" if i == 0 else "fg")
        s.text(x + 150, y, b, size=10.5, anchor="end", bold=True, color=c)
    s.line(x + 10, 164, x + 150, 164, color="fg")
    s.text(x + 10, 182, "Contribución", size=11, anchor="start", bold=True)
    s.text(x + 150, 182, "4,75 €", size=12, anchor="end", bold=True, color="blue")
    s.text(x + 80, 200, "= 17% de los 28 € pagados", size=10, color="muted")
    s.box(x + 8, 214, 144, 98, "Quedan por pagar: promociones, cobros, tecnología y soporte. El beneficio sale de la **densidad**: pedidos por hora de repartidor y por km².",
          tone="white", size=10)
    return s.render()


def fig_d2c():
    s = Svg(640, 260, "Izquierda: una venta de 100 euros a través de un minorista deja a la marca 20 euros de margen; en venta directa deja 35 euros más los "
                      "datos del cliente. Derecha: valor de un suscriptor, LTV de 240 euros frente a un coste de captación de 60 euros.")
    s.text(160, 18, "La misma venta de 100 €", size=11.5, bold=True)
    sc = 2.7
    bars = [("A través de un minorista", [("minorista 50", 50, "grey"), ("coste 30", 30, "white"), ("20", 20, "green")], "margen de 20 €, sin datos"),
            ("Venta directa (D2C)", [("15", 15, "grey"), ("CAC 20", 20, "orange"), ("coste 30", 30, "white"), ("35", 35, "green")], "margen de 35 € + datos del cliente")]
    for i, (lab, segs, note) in enumerate(bars):
        y = 50 + i * 82
        s.text(20, y - 6, lab, size=11, anchor="start", bold=True)
        x = 20
        for t, v, tone in segs:
            f, st = _soft(tone)
            s.rect(x, y, v * sc, 30, fill=f if tone != "green" else "#1f7a4d", stroke=st, rx=3)
            s.text(x + v * sc / 2, y + 19, t, size=10, color="#ffffff" if tone == "green" else "fg", bold=tone == "green")
            x += v * sc
        s.text(20, y + 48, note, size=10.5, anchor="start", color="green" if i else "muted", bold=bool(i))
    s.text(20, 238, "15 = logística y cobros; CAC = marketing para captar la venta", size=9.5, anchor="start", color="muted")
    # cadena de la suscripción
    x0 = 316
    s.line(x0 - 8, 14, x0 - 8, 246, color="light")
    s.text(x0 + 155, 18, "Un suscriptor", size=11.5, bold=True)
    s.box(x0, 32, 92, 46, "12 € al mes", tone="blue", title="Cuota", size=10.5)
    s.box(x0 + 108, 32, 100, 46, "60% → 7,20 €", tone="blue", title="Margen bruto", size=10.5)
    s.box(x0 + 224, 32, 92, 46, "3% al mes", tone="orange", title="Abandono", size=10.5)
    s.arrow(x0 + 92, 55, x0 + 107, 55, color="muted")
    s.arrow(x0 + 208, 55, x0 + 223, 55, color="muted")
    s.text(x0 + 158, 96, "vida media = 1 / 0,03 = 33 meses", size=10, color="muted")
    s.box(x0, 112, 150, 54, "7,20 / 0,03 = **240 €**", tone="solid_blue", title="LTV", size=11.5)
    s.box(x0 + 166, 112, 150, 54, "60 € por cliente captado", tone="orange", title="CAC", size=11)
    s.box(x0, 184, 316, 58, "LTV / CAC = 240 / 60 = **4,0**: sano (por encima de 3). Si el abandono se duplica al 6%, LTV = 120 € y el ratio cae a 2.",
          tone="green", size=10.5)
    s.arrow(x0 + 75, 166, x0 + 75, 183, color="green")
    s.arrow(x0 + 241, 166, x0 + 241, 183, color="green")
    return s.render()


def mini_platform():
    s = Svg(200, 110, "Un centro con tres lados y una flecha circular de efecto de red.")
    nodes = [(46, 30, "clientes", 0, -10), (154, 30, "tiendas", 0, -10), (100, 96, "repartidores", 9, 3.5)]
    for x, y, t, dx, dy in nodes:
        s.line(x, y, 100, 52, color="blue", sw=1.3)
    s.circle(100, 52, 17, tone="solid_blue", text="App", size=9.5, bold=True)
    for x, y, t, dx, dy in nodes:
        s.circle(x, y, 5.5, tone="blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx else "middle")
    s.path("M129.5,57.2 A30,30 0 0 1 107.8,81", color="green", dash="3 2", head="end", sw=1.4)
    s.text(140, 78, "efecto", size=9, color="green", anchor="start", bold=True)
    s.text(140, 89, "de red", size=9, color="green", anchor="start", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.3 ASG y materialidad
TOPICS = [  # (impacto en el negocio, importancia para los grupos de interés, etiqueta, pilar, lado)
    (4.8, 4.6, "Eficiencia energética\ndel producto", "green", "end"),
    (4.5, 4.2, "Fugas de gas\nrefrigerante", "green", "end"),
    (3.9, 3.8, "Seguridad y\nformación de\ninstaladores", "orange", "start"),
    (2.4, 4.2, "Derechos laborales\nen proveedores\nasiáticos", "orange", "start"),
    (3.2, 3.3, "Fin de vida y reciclaje", "green", "end"),
    (3.0, 2.9, "Anticorrupción en el exterior", "purple", "end"),
    (3.8, 2.4, "Independencia\ndel consejo", "purple", "start"),
    (1.8, 2.2, "Emisiones de planta\n(alcance 1, 2)", "green", "start"),
    (2.4, 1.8, "Diversidad e\nigualdad salarial", "orange", "end"),
]


def fig_esg():
    s = Svg(640, 372, "Matriz de materialidad de Termoibérica con nueve temas puntuados de 1 a 5 según su impacto en el negocio y su importancia para los "
                      "grupos de interés. Tres temas quedan en la esquina material de arriba a la derecha: eficiencia energética del producto, gases "
                      "refrigerantes y formación y seguridad de los instaladores.")
    X0, Y0, W, H = 62, 22, 380, 296

    def px(v):
        return X0 + (v - 1) / 4 * W

    def py(v):
        return Y0 + H - (v - 1) / 4 * H
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    s.rect(px(3.5), Y0, X0 + W - px(3.5), py(3.5) - Y0, fill="green_s", stroke="green", rx=0, sw=1)
    s.line(px(3.5), Y0, px(3.5), Y0 + H, color="muted", dash="4 3")
    s.line(X0, py(3.5), X0 + W, py(3.5), color="muted", dash="4 3")
    s.text(X0 + W, Y0 - 7, "Temas materiales (sombreado)", size=10.5, color="green", anchor="end", bold=True)
    s.text(X0 + 6, Y0 + 15, "Gestionar e informar", size=10.5, color="muted", anchor="start", bold=True)
    s.text(X0 + 6, Y0 + H - 8, "Vigilar", size=10.5, color="muted", anchor="start", bold=True)
    s.text(X0 + W - 6, Y0 + H - 8, "Riesgo de negocio", size=10.5, color="muted", anchor="end", bold=True)
    for bx, sy, lab, tone, side in TOPICS:
        x, y = px(bx), py(sy)
        st = TONES[tone][1]
        s.circle(x, y, 6, fill=st, stroke="#ffffff", sw=1.5)
        s.text(x + (-10 if side == "end" else 10), y, lab, size=10, anchor=side, valign="middle")
    for v in (1, 2, 3, 4, 5):
        s.text(px(v), Y0 + H + 13, str(v), size=9.5, color="muted")
        s.text(X0 - 8, py(v) + 3, str(v), size=9.5, color="muted", anchor="end")
    s.text(X0 + W / 2, Y0 + H + 32, "Impacto en el negocio (ingresos, coste, riesgo) →", size=11, bold=True)
    s.vtext(22, Y0 + H / 2, "Importancia para los grupos de interés →", size=11)
    s.text(X0 + W / 2, Y0 + H + 47, "umbral de 3,5 en los dos ejes (discontinuo)", size=9.5, color="muted", italic=True)
    # panel derecho
    rx, rw = 458, 172
    s.text(rx + rw / 2, 30, "Arriba-derecha → meta y KPI", size=11.5, bold=True)
    plan = [("Eficiencia del producto", "KPI: SCOP medio (eficiencia estacional) de lo vendido; toda la gama en la clase más alta en 2028"),
            ("Gases refrigerantes", "KPI: % de equipos con refrigerante natural de bajo efecto invernadero; fugas por 1.000 instalaciones"),
            ("Seguridad y formación de instaladores", "KPI: instaladores certificados por país; accidentes por 1.000 instalaciones")]
    for i, (t, k) in enumerate(plan):
        s.box(rx, 40 + i * 88, rw, 82, k, tone="green", title="%d. %s" % (i + 1, t), size=10, title_size=10.5, align="start")
    s.legend(rx, 320, [("green", "A"), ("orange", "S"), ("purple", "G")], size=10.5, gap=18)
    s.text(rx, 342, "color = pilar ASG del tema", size=9.5, color="muted", anchor="start")
    return s.render()


def mini_esg():
    s = Svg(200, 110, "Los 17 ODS como pequeños cuadrados, con los objetivos 7, 12 y 13 destacados como aquellos en los que más influye un fabricante de bombas de calor.")
    hi = {7: "7", 12: "12", 13: "13"}
    for k in range(17):
        r, c = divmod(k, 6)
        x, y = 22 + c * 27, 8 + r * 27
        n = k + 1
        if n in hi:
            s.rect(x, y, 23, 23, fill="#1f7a4d", stroke="#1f7a4d", rx=3)
            s.text(x + 11.5, y + 15.5, hi[n], size=10, color="#ffffff", bold=True)
        else:
            s.rect(x, y, 23, 23, fill="grey", stroke="line", rx=3)
            s.text(x + 11.5, y + 15.5, str(n), size=9, color="muted")
    s.text(100, 103, "17 ODS: elige los pocos que mueves", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.4 economía circular y carbono
def fig_circular():
    s = Svg(640, 340, "Cadena lineal de las materias primas al desecho con tres bucles circulares: reutilizar y reparar en torno al uso, restaurar y "
                      "refabricar de vuelta a la fabricación, reciclar de vuelta a las materias primas; el diseño para rechazar, repensar y reducir "
                      "alimenta la fabricación. Derecha: un ejemplo resuelto de MIPS.")
    y, h = 176, 42
    chain = [(14, "Materias primas", "grey"), (164, "Fabricación", "grey"), (314, "Producto en uso", "solid_blue"), (464, "Desecho", "red")]
    for x, t, tone in chain:
        s.box(x, y, 110, h, t, tone=tone, size=11, bold=True)
    for x in (124, 274, 424):
        s.arrow(x, y + h / 2, x + 39, y + h / 2, color="muted", sw=1.6)
    s.text(294, y + h + 16, "economía lineal: extraer, fabricar, usar, tirar", size=10, color="muted", italic=True)
    # bucles (empiezan y acaban 1 px fuera de los recuadros)
    t = y - 1
    s.path("M346,%s C346,118 402,118 402,%s" % (t, t), color="green", sw=2.2, head="end")
    s.text(374, 99, "R3–R4", size=10, color="green", bold=True)
    s.text(374, 112, "reutilizar, reparar", size=10, color="green", bold=True)
    s.path("M330,%s C330,72 240,72 240,%s" % (t, t), color="green", sw=1.8, head="end")
    s.text(262, 66, "R5–R7 restaurar, refabricar,", size=10, color="green", bold=True, anchor="start")
    s.text(262, 79, "readaptar", size=10, color="green", bold=True, anchor="start")
    b = y + h + 1
    s.path("M519,%s C519,312 69,312 69,%s" % (b, b), color="orange", sw=1.6, head="end")
    s.text(294, 300, "R8 reciclar: el material vuelve a producción y se conserva el menor valor", size=10, color="orange", bold=True)
    s.arrow(556, b, 556, b + 30, color="red", sw=1.4)
    s.text(548, b + 44, "R9 recuperar", size=10, color="red", anchor="start", bold=True)
    s.text(548, b + 56, "energía", size=10, color="red", anchor="start")
    s.box(84, 22, 160, 52, "R0–R2: rechazar, repensar, reducir material", tone="purple", title="Diseño", size=10.5)
    s.arrow(200, 74, 200, t, color="purple", sw=1.6)
    s.text(534, 150, "bucle más corto = más valor conservado", size=10, color="muted", italic=True, anchor="middle")
    s.box(440, 18, 188, 112, "300 kg de material en la vida de\nuna lavadora / 2.000 lavados =\n**0,15 kg por lavado**. Reparar\nsuma 20 kg y duplica la vida:\n"
          "320 / 4.000 = **0,08 kg** (−47%).", tone="blue", title="MIPS: material por unidad de servicio", size=10, title_size=10.5,
          align="start")
    return s.render()


def fig_carbon():
    s = Svg(640, 300, "Cascada de carbono de un fabricante ilustrativo: base de 100 kilotoneladas (alcance 1: 12, alcance 2: 18, alcance 3: 70), "
                      "recortes de 18, 8 y 24 dejan un residual de 50, que se compensa para llegar a la neutralidad de carbono.")
    base, sc = 232, 1.9
    slot, x0, bw = 82, 30, 58

    def top(v):
        return base - v * sc
    cols = [
        ("Base", None, None),
        ("Electricidad\nrenovable", 100, 82),
        ("Flota eléctrica,\ncalor de planta", 82, 74),
        ("Proveedores y\nuso del producto", 74, 50),
        ("Residual", None, None),
        ("Compensación\no absorción", 50, 0),
        ("Neto", None, None),
    ]
    for i, (lab, hi, lo) in enumerate(cols):
        x = x0 + i * slot
        if i == 0:
            yy = base
            for v, t, c in [(12, "A1 12", "#6b3fb3"), (18, "A2 18", "#2f5bd3"), (70, "Alcance 3:\n70", "#576274")]:
                s.rect(x, yy - v * sc, bw, v * sc, fill=c, stroke=c, rx=2, opacity=0.85)
                s.text(x + bw / 2, yy - v * sc / 2 + 4, t, size=9.5, color="#ffffff", bold=True, valign="middle" if "\n" in t else "baseline")
                yy -= v * sc
            s.text(x + bw / 2, top(100) - 6, "100 kt", size=11, bold=True)
        elif i == 4:
            s.rect(x, top(50), bw, 50 * sc, fill="#b8460f", stroke="#b8460f", rx=2, opacity=0.85)
            s.text(x + bw / 2, top(50) - 6, "50 kt", size=11, bold=True)
        elif i == 6:
            s.line(x, base - 1, x + bw, base - 1, color="green", sw=3)
            s.text(x + bw / 2, base - 10, "0", size=12, bold=True, color="green")
        else:
            c = "#1f7a4d" if i < 5 else "#b03a3a"
            s.rect(x, top(hi), bw, (hi - lo) * sc, fill=c, stroke=c, rx=2, opacity=0.8)
            s.text(x + bw / 2, top(hi) - 6, "−%d" % (hi - lo), size=11, bold=True, color="green" if i < 5 else "red")
            s.line(x - (slot - bw), top(hi), x, top(hi), color="muted", dash="3 2")
        for j, ln in enumerate(lab.split("\n")):
            s.text(x + bw / 2, base + 15 + j * 12, ln, size=9.5, color="muted")
    s.line(x0 - 6, base, x0 + 6 * slot + bw + 6, base, color="muted")
    s.text(x0 + 1.5 * slot + bw / 2 + 40, 290, "primero recortar: −50%", size=10.5, color="green", bold=True)
    s.text(x0 + 5 * slot + bw / 2, 290, "neutro en carbono", size=10.5, color="green", bold=True)
    s.box(372, 22, 256, 74, "Los estándares de cero neto piden recortes de en torno al **90%** y compensar solo el residual. Aquí aún se compensa "
          "la mitad: neutro en carbono, no cero neto.", tone="orange", size=10, align="start")
    s.text(372, 112, "A1 combustible propio; A2 electricidad; A3 cadena de valor", size=9.5, color="muted", anchor="start")
    return s.render()


def mini_circular():
    s = Svg(200, 110, "Izquierda: una flecha recta de extraer, fabricar y tirar que acaba en una cruz. Derecha: una flecha en bucle cerrado.")
    s.arrow(10, 40, 80, 40, color="muted", sw=1.8)
    s.line(84, 34, 94, 46, color="red", sw=2)
    s.line(94, 34, 84, 46, color="red", sw=2)
    s.text(50, 62, "lineal", size=9.5, color="muted", bold=True)
    s.text(50, 76, "usar y tirar", size=9, color="muted")
    s.path("M150,18 A24,24 0 1 1 127,40", color="green", sw=2.4, head="end")
    s.text(150, 46, "R", size=12, color="green", bold=True)
    s.text(150, 80, "circular", size=9.5, color="green", bold=True)
    s.text(150, 92, "reutilizar, reparar,", size=9, color="green")
    s.text(150, 103, "reciclar", size=9, color="green")
    return s.render()


# ------------------------------------------------------------------ 8.5 ciclo de RRHH
def fig_hr():
    s = Svg(640, 372, "El ciclo de RRHH en tres franjas (atraer y seleccionar; desarrollar; retener) dentro del entorno externo, las cinco decisiones "
                      "estratégicas de RRHH a la derecha, un embudo de selección y el coste de un despido improcedente en España.")
    s.rect(6, 6, 628, 24, fill="grey", stroke="line", rx=6)
    s.text(320, 22, "Entorno externo: economía, tecnología (teletrabajo), sindicatos y ley laboral (despido, Ley Rider)", size=10.5, color="muted")
    bands = [(38, 110, "1. Atraer y\nseleccionar", "blue"), (154, 58, "2. Desarrollar", "green"), (218, 58, "3. Retener", "orange")]
    for y, h, lab, tone in bands:
        f, st = _soft(tone)
        s.rect(8, y, 470, h, fill=f, stroke=st, rx=6, sw=1)
        s.text(16, y + h / 2 - (6 if "\n" in lab else -4), lab, size=10.5, color=st, anchor="start", bold=True)
    # franja 1: la planificación se bifurca en reclutamiento (escasez) o despido (exceso), y después selección
    s.box(96, 62, 108, 60, "análisis, descripción y especificación del puesto", tone="white", title="Planificación", size=9.5, title_size=10.5)
    s.box(240, 42, 124, 48, "internet, referencias,\ncampus, headhunters", tone="white", title="Reclutamiento", size=9.5, title_size=10.5)
    s.box(240, 96, 124, 48, "desgaste, jubilación anticipada, ceses", tone="red", title="Despido", size=9.5, title_size=10.5)
    s.box(386, 62, 88, 60, "pruebas, muestras de trabajo, entrevistas", tone="white", title="Selección", size=9.5, title_size=10.5)
    s.line(204, 92, 222, 92, color="muted", sw=1.4)
    s.path("M222,92 L222,66 L239,66", color="blue", sw=1.4, head="end")
    s.path("M222,92 L222,120 L239,120", color="red", sw=1.4, head="end")
    s.text(218, 62, "escasez", size=9, color="blue", anchor="end")
    s.text(218, 132, "exceso", size=9, color="red", anchor="end")
    s.path("M364,66 L374,66 L374,92 L385,92", color="blue", sw=1.4, head="end")
    xs, bw = [96, 236, 376], 98
    row2 = [("Inducción", "el puesto y la empresa"), ("Formación", "en el puesto, rotación, mentoring, e-learning"),
            ("Directivos", "desarrollo formal o informal")]
    row3 = [("Rendimiento", "evaluación frente a estándares"), ("Retribución", "fija, variable, beneficios sociales"),
            ("Carrera", "promoción, después salida o jubilación")]
    for y, row in ((161, row2), (225, row3)):
        for i, (t, d) in enumerate(row):
            s.box(xs[i], y, bw + (18 if i == 1 else 0), 44, d, tone="white", title=t, size=9.5, title_size=10.5)
        s.arrow(xs[0] + bw, y + 22, xs[1] - 1, y + 22, color="muted")
        s.arrow(xs[1] + bw + 18, y + 22, xs[2] - 1, y + 22, color="muted")
    # embudo
    s.text(16, 292, "Embudo de selección (ilustrativo)", size=10.5, anchor="start", bold=True)
    fun = [("400", "candidatos"), ("80", "filtrados"), ("20", "entrevistados"), ("5", "ofertas"), ("4", "contratados")]
    prev = None
    for i, (n, t) in enumerate(fun):
        x = 16 + i * 92
        w = 80 - i * 9
        left = x + (80 - w) / 2
        s.rect(left, 300, w, 26, fill="#2f5bd3", stroke="#2f5bd3", rx=4, opacity=0.25 + 0.15 * i)
        s.text(x + 40, 318, n, size=11.5, bold=True)
        s.text(x + 40, 340, t, size=9.5, color="muted")
        if prev is not None:
            s.arrow(prev + 1, 313, left - 1, 313, color="muted", sw=1.2)
        prev = left + w
    s.text(16, 362, "rendimiento = 4 / 400 = 1%: buscar 100 candidatos por contratación", size=10, anchor="start", color="blue", bold=True)
    # cinco decisiones
    rx = 494
    s.text(rx + 70, 48, "Cinco decisiones clave", size=11, bold=True)
    dec = [("1 Selección, promoción", "hacer o comprar talento"), ("2 Evaluación", "proceso o resultados"),
           ("3 Incentivos", "puesto o rendimiento"), ("4 Desarrollo directivo", "construir o identificar"),
           ("5 Relaciones laborales", "sindicatos, participación")]
    for i, (t, d) in enumerate(dec):
        s.box(rx, 56 + i * 40, 140, 35, d, tone="blue", title=t, size=9.5, title_size=10)
    s.box(rx, 260, 140, 104, "Despido improcedente (España): 33 días por año, máx. 24 meses. 6 años con 36.000 €: 36.000 / 365 × 33 × 6 = **19.500 €**",
          tone="orange", size=9.5, align="start")
    return s.render()


def fig_selection():
    s = Svg(640, 236, "Resultados de la decisión de selección para 100 candidatos: 24 aceptaciones correctas, 56 rechazos correctos, 6 errores de aceptación y 14 errores de rechazo.")
    X0, Y0, cw, ch = 150, 40, 130, 72
    s.text(X0 + cw / 2, 30, "Aceptar", size=11.5, bold=True)
    s.text(X0 + cw + 6 + cw / 2, 30, "Rechazar", size=11.5, bold=True)
    s.text(X0 + cw + 3, 14, "Decisión de selección", size=10.5, color="muted")
    s.text(X0 - 10, Y0 + ch / 2 + 4, "Éxito posterior", size=10.5, anchor="end")
    s.text(X0 - 10, Y0 + ch + 6 + ch / 2 + 4, "Fracaso posterior", size=10.5, anchor="end")
    cells = [(0, 0, "Decisión correcta", "24", "green"), (1, 0, "Error de rechazo", "14", "orange"),
             (0, 1, "Error de aceptación", "6", "red"), (1, 1, "Decisión correcta", "56", "green")]
    for c, r, t, n, tone in cells:
        x, y = X0 + c * (cw + 6), Y0 + r * (ch + 6)
        f, st = _soft(tone)
        s.rect(x, y, cw, ch, fill=f, stroke=st, rx=6)
        s.text(x + cw / 2, y + 30, n, size=18, bold=True, color=st)
        s.text(x + cw / 2, y + 52, t, size=10.5)
    s.text(X0 + cw + 3, Y0 + 2 * ch + 28, "100 candidatos; rendimiento conocido un año después", size=10, color="muted")
    rx = 424
    s.box(rx, 30, 206, 56, "24 de 30 contratados tienen éxito\n= **80%**", tone="green", title="Tasa de acierto", size=10.5)
    s.box(rx, 92, 206, 56, "14 de 38 buenos candidatos\nperdidos = **37%**", tone="orange", title="Talento perdido", size=10.5)
    s.box(rx, 154, 206, 70, "Válida: predice el rendimiento en el puesto. Fiable: da el mismo resultado cada vez. Las muestras de trabajo reducen los dos errores.",
          tone="blue", size=10, align="start")
    return s.render()


def mini_hr():
    s = Svg(200, 110, "Un ciclo circular con cuatro paradas: contratar, desarrollar, retener, jubilar.")
    cx, cy, r = 100, 55, 34
    s.path("M%s,%s A%s,%s 0 1 1 %s,%s" % (cx, cy - r, r, r, cx - 1, cy - r), color="blue", sw=1.8)
    pts = [(cx, cy - r, "contratar", 0, -6), (cx + r, cy, "desarrollar", 8, 4), (cx, cy + r, "retener", 0, 16), (cx - r, cy, "jubilar", -8, 4)]
    for x, y, t, dx, dy in pts:
        s.circle(x, y, 5, tone="solid_blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx > 0 else ("end" if dx < 0 else "middle"), bold=True)
    s.text(cx, cy + 4, "estrategia", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.6 evaluación y retribución
def fig_perf():
    s = Svg(640, 350, "Siete métodos de evaluación situados según su tiempo y coste de aplicación frente a lo específica que es su evidencia, coloreados por "
                      "lo que juzgan; a la derecha, objetivos SMART frente a objetivos FAST.")
    X0, Y0, W, H = 58, 20, 346, 262

    def px(v):
        return X0 + (v - 0.5) / 4.5 * W

    def py(v):
        return Y0 + H - (v - 0.5) / 4.5 * H
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    pts = [(1.0, 1.2, "Ensayo escrito", "fácil; dice más de quien escribe", "grey", "start"),
           (1.5, 2.6, "Escala de calificación gráfica", "números, poca profundidad", "grey", "start"),
           (2.3, 3.5, "Comparación multipersonal", "ordena; riesgo legal", "grey", "start"),
           (3.0, 2.0, "Incidente crítico", "vívido, poco cuantificable", "blue", "start"),
           (4.1, 4.1, "BARS", "escala anclada en conductas reales", "blue", "end"),
           (3.4, 4.75, "APO (MBO)", "resultados frente a objetivos pactados", "green", "end"),
           (4.6, 3.15, "360°", "jefe, compañeros, colaboradores, clientes", "blue", "end")]
    for a, b, t, d, tone, side in pts:
        x, y = px(a), py(b)
        st = TONES[tone][1] if tone != "grey" else "#576274"
        s.circle(x, y, 6, fill=st, stroke="#ffffff", sw=1.5)
        dx = 10 if side == "start" else -10
        s.text(x + dx, y - 1, t, size=10.5, anchor=side, bold=True)
        s.text(x + dx, y + 12, d, size=9.5, anchor=side, color="muted")
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0 + W / 2, Y0 + H + 30, "Tiempo y coste de aplicación →", size=11, bold=True)
    s.arrow(X0 - 14, Y0 + H, X0 - 14, Y0, color="muted", sw=1.2)
    s.vtext(X0 - 26, Y0 + H / 2, "Evidencia: cuán específica y comparable", size=11)
    s.legend(X0, Y0 + H + 52, [("grey", "valoración global"), ("blue", "comportamiento"), ("green", "resultados")], size=10)
    # SMART frente a FAST
    rx = 430
    s.text(rx + 48, 30, "SMART", size=12, bold=True, color="blue")
    s.text(rx + 152, 30, "FAST", size=12, bold=True, color="green")
    smart = [("S", "Específico"), ("M", "Medible"), ("A", "Alcanzable"), ("R", "Realista"), ("T", "Temporal")]
    fast = [("F", "Discutidos a menudo"), ("A", "Ambiciosos"), ("S", "Específicos"), ("T", "Transparentes")]
    for i, (l, w) in enumerate(smart):
        y = 42 + i * 34
        s.rect(rx, y, 26, 26, fill="#2f5bd3", stroke="#2f5bd3", rx=4)
        s.text(rx + 13, y + 18, l, size=12, color="#ffffff", bold=True)
        s.text(rx + 32, y + 17, w, size=10.5, anchor="start")
    for i, (l, w) in enumerate(fast):
        y = 42 + i * 34
        s.rect(rx + 104, y, 26, 26, fill="#1f7a4d", stroke="#1f7a4d", rx=4)
        s.text(rx + 117, y + 18, l, size=12, color="#ffffff", bold=True)
        s.box(rx + 132, y - 2, 76, 30, w, tone="none", size=10, align="start", pad=3)
    s.box(rx, 222, 200, 90, "FAST mantiene vivos los objetivos durante el año: revisados a menudo, exigentes y visibles para todos. SMART comprueba cómo "
          "está redactado cada objetivo.", tone="grey", size=10, align="start")
    return s.render()


def fig_bonus():
    s = Svg(640, 270, "Bonus del director de país de Termoibérica en México: el esquema antiguo, con un 80 por ciento de unidades, paga el 96 por ciento del objetivo, 28.800 euros; "
                      "un esquema equilibrado paga el 40 por ciento, 12.100 euros.")
    s.text(20, 20, "Pesos del bonus", size=11.5, anchor="start", bold=True)
    sc = 2.6
    schemes = [("Antiguo", [("Unidades 80%", 80, "#b8460f"), ("otros 20%", 20, "#c3ccd9")]),
               ("Nuevo", [("Margen 30%", 30, "#1f7a4d"), ("Servicio 25%", 25, "#2f5bd3"), ("Instaladores 25%", 25, "#6b3fb3"), ("Unidades 20%", 20, "#b8460f")])]
    for i, (lab, segs) in enumerate(schemes):
        y = 34 + i * 44
        s.text(20, y + 20, lab, size=11, anchor="start", bold=True)
        x = 66
        for t, v, c in segs:
            s.rect(x, y, v * sc, 30, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
            name, pct = t.rsplit(" ", 1)
            col = "#ffffff" if c != "#c3ccd9" else "fg"
            s.text(x + v * sc / 2, y + 13, name, size=9, color=col, bold=True)
            s.text(x + v * sc / 2, y + 25, pct, size=9, color=col)
            x += v * sc
    # tabla de cumplimiento
    s.text(20, 146, "México, 2026 (cumplimiento ilustrativo)", size=11, anchor="start", bold=True)
    hdr = ["Indicador", "Cumplim.", "Antiguo", "Nuevo"]
    xs = [20, 174, 246, 300]
    for x, h in zip(xs, hdr):
        s.text(x, 166, h, size=10, anchor="start", color="muted", bold=True)
    rows = [("Unidades (descuentos 30%)", "95%", "76,0", "19,0"), ("Margen (−8,5% vs +5%)", "0%", "", "0,0"),
            ("Servicio: plazo 6 vs 4 sem.", "50%", "", "12,5"), ("Instaladores cert. 35 / 100", "35%", "", "8,75"),
            ("Otros (discrecional)", "100%", "20,0", "")]
    for i, r in enumerate(rows):
        y = 184 + i * 16
        for x, v in zip(xs, r):
            s.text(x, y, v, size=9.5, anchor="start")
    s.line(20, 262 - 2, 336, 262 - 2, color="line")
    # barras del bonus pagado
    bx = 380
    s.text(bx + 120, 20, "Bonus pagado (objetivo 30.000 €)", size=11.5, bold=True)
    s.vbars(bx, 30, 240, 210, [("Esquema antiguo", 28.8, "orange"), ("Esquema nuevo", 12.1, "green")], vmax=30, fmt=_F(0, post=" €", mult=1000), size=11)
    s.text(bx + 60, 262, "96% del objetivo", size=10, color="orange", bold=True)
    s.text(bx + 180, 262, "40% del objetivo", size=10, color="green", bold=True)
    return s.render()


def mini_perf():
    s = Svg(200, 110, "Barra apilada de la retribución: salario fijo, variable, beneficios sociales y salario emocional.")
    segs = [("fijo", 80, "#2f5bd3"), ("variable", 40, "#1f7a4d"), ("beneficios", 32, "#6b3fb3"), ("emocional", 28, "#b8460f")]
    x = 10
    mids = []
    for t, w, c in segs:
        s.rect(x, 26, w, 28, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
        mids.append(x + w / 2)
        x += w
    s.text(mids[0], 20, "fijo", size=9, color="muted")
    s.text(mids[2], 20, "beneficios", size=9, color="muted")
    s.text(mids[1], 66, "variable", size=9, color="muted")
    s.text(190, 66, "emocional", size=9, color="muted", anchor="end")
    s.text(100, 88, "objetivo → evaluación → pago", size=10, color="fg", bold=True)
    s.text(100, 103, "lo que pagas es lo que obtienes", size=9.5, color="orange", italic=True)
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo
_TONE_HEX = {"grey": "#c3ccd9", "blue": "#2f5bd3", "green": "#1f7a4d", "red": "#b03a3a", "orange": "#b8460f", "purple": "#6b3fb3"}


def _leader(s, x, y_axis, bx, w, y_box):
    """Guía discontinua de un punto del eje temporal a su recuadro: recta si el punto está bajo el recuadro, si no, en codo hasta su centro."""
    if bx + 6 < x < bx + w - 6:
        s.line(x, y_axis, x, y_box, color="muted", dash="2 2")
    else:
        ym = (y_axis + y_box) / 2
        s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (x, y_axis, x, ym, bx + w / 2, ym, bx + w / 2, y_box), color="muted", dash="2 2")


def fig_dbm_calc():
    s = Svg(640, 290, "App de registro de garantías de Termoibérica: 30.000 unidades registradas al año, el 20% de los propietarios compra un plan de "
                      "mantenimiento de 120 euros, 720.000 euros al año de ingresos recurrentes; en la matriz DBM la app mueve a la empresa de proveedor hacia omnicanal.")
    s.text(20, 18, "Termoibérica: una app de registro de garantías (cifras ilustrativas del texto)", size=11.5, bold=True, anchor="start")
    chain = [("Unidades registradas", "30.000 al año", "grey"), ("Propietarios con plan", "× 20% = 6.000", "blue"),
             ("Precio del plan", "× 120 € al año", "blue"), ("Ingresos recurrentes", "= **720.000 €** al año", "solid_green")]
    w, g = 134, 22
    for i, (t, d, tone) in enumerate(chain):
        x = 20 + i * (w + g)
        s.box(x, 30, w, 52, d, title=t, tone=tone, size=11, title_size=10.5)
        if i:
            s.arrow(x - g + 1, 56, x - 1, 56, color="muted", sw=1.4)
    s.text(20, 102, "más datos de cómo y dónde se usa cada unidad: el activo de una empresa omnicanal", size=10, color="blue",
           italic=True, anchor="start")
    # pequeña matriz con el movimiento
    cx, cw, ch = [70, 186], 110, 50
    ry = [126, 200]
    cells = [(0, 0, "Omnicanal", "con la app", "blue"), (1, 0, "Impulsor del ecosistema", "", "grey"),
             (0, 1, "Proveedor", "Termoibérica hoy", "orange"), (1, 1, "Productor modular", "", "grey")]
    for c, r, t, d, tone in cells:
        s.box(cx[c], ry[r], cw, ch, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.arrow(cx[0] + 55, ry[1] - 1, cx[0] + 55, ry[0] + ch + 1, color="blue", sw=1.6)
    s.text(cx[0] + 62, ry[1] - 8, "ir directo", size=9.5, color="blue", bold=True, anchor="start")
    s.vtext(52, 188, "conocimiento del cliente", size=9.5, color="muted", bold=False)
    s.text(cx[0] + cw / 2, 266, "cadena de valor", size=9.5, color="muted")
    s.text(cx[1] + cw / 2, 266, "ecosistema", size=9.5, color="muted")
    rx, rw = 322, 300
    s.box(rx, 122, rw, 46, "los instaladores y los marketplaces online ganan\npoder sobre el precio y el margen", title="Riesgo de seguir siendo proveedor",
          tone="red", size=10, title_size=10.5, align="start")
    s.box(rx, 174, rw, 46, "una API que conecte las bombas de calor con\nplataformas de hogar inteligente", title="La otra salida: productor modular",
          tone="purple", size=10, title_size=10.5, align="start")
    s.box(rx, 226, rw, 50, "cuadrante con evidencias, el movimiento y su valor:\n720.000 € al año más los datos", title="En la respuesta",
          tone="green", size=10, title_size=10.5, align="start")
    return s.render()


def fig_dbm_netflix():
    s = Svg(640, 266, "Netflix en una cronología: 1999, suscripción de DVD por correo; 2007, streaming; 2013, series propias; 2022 y 2023, un plan con "
                      "anuncios y el cobro por compartir cuenta; finales de 2024, más de 300 millones de suscripciones de pago.")
    Y = 132

    def px(yr):
        return 40 + (yr - 1997) * 20.4
    s.line(px(1997), Y, px(2025.5), Y, color="muted", sw=1.4)
    for yr in (2000, 2005, 2010, 2015, 2020, 2025):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=9.5, color="muted")
    ev = [(1999, 92, "up", "1999: DVD por correo", "una suscripción dueña de la relación con el cliente (experiencia)", "blue"),
          (2007, 250, "down", "2007: streaming", "el servicio en todas las pantallas (plataforma)", "blue"),
          (2013, 372, "up", "2013: series propias", "contenido que nadie más tiene (contenido)", "blue"),
          (2022.5, 506, "down", "2022 y 2023", "plan con anuncios y cobro por compartir cuenta: más ingresos por miembro", "orange"),
          (2024.9, 560, "up", "Finales de 2024", "más de 300 millones de suscripciones de pago", "green")]
    w, bh = 140, 62
    for yr, c, side, t, d, tone in ev:
        x = px(yr)
        bx = min(max(c - w / 2, 8), 632 - w)
        by = 26 if side == "up" else 172
        _leader(s, x, Y - 5 if side == "up" else Y + 5, bx, w, by + bh + 1 if side == "up" else by - 1)
        s.circle(x, Y, 4, tone="grey", fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone])
        s.box(bx, by, w, bh, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.text(20, 256, "Alrededor: fabricantes de dispositivos, operadoras y productoras. El curso sitúa a Netflix como impulsor del ecosistema.",
           size=10, color="muted", anchor="start", italic=True)
    return s.render()


def fig_platform_calc():
    s = Svg(640, 290, "Contribución de un pedido de reparto: comisión 8,00 más tarifa de envío 2,90, menos repartidor 5,00, promociones 1,50 y "
                      "comisiones de tarjeta 0,80, deja 3,60; unos costes fijos de 900.000 al mes necesitan 250.000 pedidos.")
    s.text(206, 18, "Un pedido con una cesta de 40 € (app ficticia, €)", size=11.5, bold=True)
    base, k = 236, 14.5
    bars = [("Comisión", "20% × 40", 0, 8.0, "green", "+8,00"), ("Envío", "tarifa", 8.0, 10.9, "green", "+2,90"),
            ("Repartidor", "pago", 5.9, 10.9, "red", "−5,00"), ("Promo-", "ciones", 4.4, 5.9, "red", "−1,50"),
            ("Tarjeta", "2% × 40", 3.6, 4.4, "red", "−0,80"), ("Contri-", "bución", 0, 3.6, "blue", "3,60")]
    level = None
    for i, (l1, l2, lo, hi, tone, txt) in enumerate(bars):
        x = 26 + i * 64
        s.rect(x, base - hi * k, 44, (hi - lo) * k, fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone], rx=2, opacity=0.85)
        s.text(x + 22, base - hi * k - 5, txt, size=10.5, bold=True, color="red" if tone == "red" else ("blue" if tone == "blue" else "fg"))
        s.text(x + 22, base + 14, l1, size=10, color="muted")
        s.text(x + 22, base + 26, l2, size=10, color="muted")
        if level is not None:
            s.line(x - 20, base - level * k, x, base - level * k, color="muted", dash="2 2")
        level = hi if tone == "green" else lo
    s.line(16, base, 402, base, color="muted")
    s.text(16, 282, "8 + 2,90 − 5 − 1,50 − 0,80 = 3,60 € por pedido", size=10.5, bold=True, color="blue", anchor="start")
    rx, rw = 428, 200
    s.text(rx + rw / 2, 18, "Punto muerto mensual", size=11.5, bold=True)
    s.box(rx, 30, rw, 44, "900.000 € al mes", title="Costes fijos", tone="grey", size=10.5, title_size=10.5)
    s.arrow(rx + rw / 2, 75, rx + rw / 2, 91, color="muted", sw=1.3)
    s.box(rx, 92, rw, 44, "÷ 3,60 € por pedido", title="Contribución", tone="blue", size=10.5, title_size=10.5)
    s.arrow(rx + rw / 2, 137, rx + rw / 2, 153, color="muted", sw=1.3)
    s.box(rx, 154, rw, 54, "**250.000** pedidos al mes, unos 8.300 al día", title="Volumen de punto muerto", tone="solid_blue", size=10.5,
          title_size=10.5)
    s.box(rx, 216, rw, 66, "Palancas: la densidad baja\nel coste de 5 € del repartidor;\nmenos promociones cuando la red\nya retiene a los clientes.",
          tone="green", size=10, align="start")
    return s.render()


def fig_platform_ltv():
    s = Svg(640, 290, "Suscripción de kits de comida: 21 euros de margen mensual; el LTV es 210 con un abandono del 10%, 270 con un 7,8% y 420 con un 5%, frente a un "
                      "CAC de 90 y la línea sana de 3 veces el CAC, 270.")
    s.text(246, 18, "LTV de un suscriptor con tres tasas de abandono (kit de comida ficticio, €)", size=11.5, bold=True)
    base, k = 236, 0.42
    for v, lab, txt in [(90, "CAC 90 €", "red"), (270, "3 × CAC = 270 €", "green")]:
        s.line(104, base - v * k, 398, base - v * k, color=txt, dash="5 3", sw=1.4)
        s.text(98, base - v * k + 4, lab, size=10, color=txt, bold=True, anchor="end")
    for i, (churn, sub, v, tone) in enumerate([("abandono 10%", "(hoy)", 210, "orange"), ("abandono 7,8%", "", 270, "blue"),
                                                ("abandono 5%", "", 420, "green")]):
        x = 122 + i * 96
        s.rect(x, base - v * k, 60, v * k, fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone], rx=2, opacity=0.85)
        s.text(x + 30, base - v * k + 16, "%d €" % v, size=11, bold=True, color="#ffffff")
        s.text(x + 30, base - v * k + 30, "%s × CAC" % _n(v / 90), size=9.5, color="#ffffff")
        s.text(x + 30, base + 15, churn, size=10, color="fg", bold=True)
        if sub:
            s.text(x + 30, base + 28, sub, size=10, color="muted")
    s.line(104, base, 398, base, color="muted")
    rx, rw = 424, 204
    s.box(rx, 30, rw, 44, "60 € × 35% = **21 €**", title="Margen mensual", tone="grey", size=10.5, title_size=10.5)
    s.box(rx, 80, rw, 56, "21 / 0,10 = **210 €**; 210 / 90 = **2,3**, por debajo de 3", title="LTV = margen / abandono", tone="orange", size=10.5,
          title_size=10.5)
    s.box(rx, 142, rw, 64, "abandono ≤ 21 / 270 = **7,8%**,\no CAC ≤ 210 / 3 = **70 €**", title="Para LTV / CAC = 3", tone="blue", size=10.5,
          title_size=10.5)
    s.box(rx, 212, rw, 64, "La retención es la palanca más barata: saltarse una semana y la variedad del menú atacan el abandono.", tone="green", size=10,
          align="start")
    return s.render()


def fig_esg_calc():
    s = Svg(640, 286, "Seis temas de una empresa de alimentación ficticia con sus puntuaciones de grupos de interés y de negocio frente a un umbral de 3,5: "
                      "los residuos de envases y el agua en las granjas son materiales; la sal y el azúcar y la renta de los agricultores son de gestionar "
                      "e informar; la energía de las plantas es un riesgo de negocio; la diversidad del consejo es de vigilar.")
    T1, T2, U = 196, 336, 20
    s.text(20, 22, "Tema (alimentaria ficticia)", size=10.5, bold=True, anchor="start", color="muted")
    s.text(T1 + 50, 22, "Grupos de interés", size=10.5, bold=True, color="muted")
    s.text(T2 + 50, 22, "Negocio", size=10.5, bold=True, color="muted")
    s.text(470, 22, "Veredicto", size=10.5, bold=True, anchor="start", color="muted")
    rows = [("Residuos de envases", 4.5, 4.2, "Material", "green"), ("Agua en las granjas", 3.8, 4.4, "Material", "green"),
            ("Sal y azúcar", 4.6, 3.2, "Gestionar e informar", "orange"), ("Renta de los agricultores", 4.0, 2.9, "Gestionar e informar", "orange"),
            ("Energía de las plantas", 3.0, 3.8, "Riesgo de negocio", "purple"), ("Diversidad del consejo", 2.8, 2.0, "Vigilar", "grey")]
    y0 = 40
    for i, (t, a, b, verdict, tone) in enumerate(rows):
        y = y0 + i * 34
        s.text(20, y + 11, t, size=10.5, anchor="start")
        for X, v in ((T1, a), (T2, b)):
            c = _TONE_HEX["green"] if v >= 3.5 else _TONE_HEX["grey"]
            s.line(X, y + 7, X + 5 * U, y + 7, color="light", sw=1)
            s.rect(X, y, v * U, 14, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + 5 * U + 6, y + 11, _n(v), size=10, bold=True, anchor="start", color="green" if v >= 3.5 else "muted")
        s.pill(470, y - 3, verdict, tone=tone, size=10)
    for X in (T1, T2):
        s.line(X + 3.5 * U, y0 - 6, X + 3.5 * U, y0 + 5 * 34 + 20, color="red", dash="3 2")
        s.text(X + 3.5 * U, y0 + 5 * 34 + 32, "3,5", size=9.5, color="red", bold=True)
    s.text(20, 262, "Material = las dos puntuaciones en 3,5 o más (barras verdes). Objetivos para los dos temas materiales:", size=10, anchor="start")
    s.text(20, 278, "envases 100% reciclables en 2028 (% de toneladas); −20% de litros de agua por kg de producto en 2030.", size=10,
           anchor="start", color="green", bold=True)
    return s.render()


def fig_esg_value():
    s = Svg(640, 280, "Cómo crea valor la sostenibilidad: ingresos, costes, talento, y riesgo y coste del capital, cada uno con un ejemplo; un bono "
                      "verde 0,2 puntos más barato sobre 50 millones ahorra 100.000 al año.")
    s.box(14, 106, 120, 64, "Valor desde la sostenibilidad", tone="solid_green", size=11.5, bold=True)
    l1 = [("Ingresos", "precio y volumen"), ("Costes", "por unidad de servicio"), ("Talento", "atraer y retener"), ("Riesgo y capital", "dinero más barato")]
    l2 = ["los clientes pagan por productos eficientes; subvenciones y nuevos mercados (bombas de calor en la transición energética)",
          "menos energía y material por unidad de servicio (MIPS, 8.4.1)",
          "más fácil contratar y retener a buenos profesionales, lo que abarata la contratación (8.5.1)",
          "un bono verde 0,2 puntos más barato sobre 50 M€ ahorra 0,002 × 50 M€ = **100.000 € al año**"]
    ys = [16 + i * 62 for i in range(4)]
    s.line(135, 138, 152, 138, color="muted")
    s.line(152, ys[0] + 25, 152, ys[-1] + 25, color="muted")
    for y, (t, d), d2 in zip(ys, l1, l2):
        s.line(152, y + 25, 169, y + 25, color="muted")
        s.box(170, y, 130, 50, d, title=t, tone="green", size=10, title_size=11)
        s.arrow(301, y + 25, 329, y + 25, color="muted", sw=1.3)
        s.box(330, y, 298, 50, d2, tone="white", size=10, align="start")
    s.text(14, 272, "Cada rama acaba en el árbol del beneficio (5.1.1): precio, volumen, coste o coste del capital.", size=10, color="muted",
           anchor="start", italic=True)
    return s.render()


def fig_circ_calc():
    s = Svg(640, 286, "Emisiones de un fabricante ficticio: alcance 1 de 20 a 10, alcance 2 de 30 a 15, alcance 3 de 150 a 105 kilotoneladas; "
                      "70 kt de recortes, el 35% del total; el alcance 3 es el 75%; compensar las 130 kt restantes a 15 euros cuesta 1,95 millones al año.")
    s.text(160, 18, "Emisiones por alcance, hoy y meta 2030 (kt CO2e)", size=11.5, bold=True)
    base, k = 236, 1.1
    groups = [("Alcance 1", "−50%", 20, 10), ("Alcance 2", "−50%", 30, 15), ("Alcance 3", "−30%", 150, 105)]
    for i, (lab, cut, a, b) in enumerate(groups):
        x = 44 + i * 92
        s.rect(x, base - a * k, 32, a * k, fill=_TONE_HEX["grey"], stroke=_TONE_HEX["grey"], rx=2)
        s.rect(x + 36, base - b * k, 32, b * k, fill=_TONE_HEX["green"], stroke=_TONE_HEX["green"], rx=2, opacity=0.85)
        s.text(x + 16, base - a * k - 5, str(a), size=10.5, bold=True)
        s.text(x + 52, base - b * k - 5, str(b), size=10.5, bold=True, color="green")
        s.text(x + 34, base + 15, lab, size=10.5, bold=True)
        s.text(x + 34, base + 28, cut, size=10, color="green", bold=True)
    s.line(30, base, 300, base, color="muted")
    s.legend(132, 44, [("grey", "hoy"), ("solid_green", "2030")], size=10)
    rx, rw = 326, 302
    s.box(rx, 30, rw, 62, "alcances 1 + 2: 50 × 50% = 25 kt; alcance 3: 150 × 30% = 45 kt; total **70 kt** de 200 = 35%",
          title="Recortes", tone="green", size=10, title_size=10.5, align="start")
    s.box(rx, 100, rw, 62, "alcance 3 = 150 / 200 = **75%** del total: el plan depende de los proveedores y del uso de los productos",
          title="Dónde están las toneladas", tone="blue", size=10, title_size=10.5, align="start")
    s.box(rx, 170, rw, 62, "130 kt restantes × 15 € la tonelada = **1,95 M€ al año**: débil, porque el cero neto exige antes recortes de un 90%",
          title="¿Neutro en carbono con compensaciones?", tone="orange", size=10, title_size=10.5, align="start")
    s.text(rx, 254, "15 € por tonelada compensada es un supuesto del ejemplo", size=9.5, color="muted", italic=True, anchor="start")
    return s.render()


def fig_circ_ikea():
    s = Svg(640, 306, "La escalera de las R, de R0 rechazar a R9 recuperar, agrupada en diseño, vida más larga y materiales y energía, con los movimientos de Ikea: "
                      "el embalaje plano reduce, la recompra es reutilización, las piezas de repuesto son reparación y los materiales reciclados son reciclaje.")
    s.text(320, 14, "Ikea en la escalera de las R (caso del curso)", size=11.5, bold=True)
    rungs = ["R0 Rechazar", "R1 Repensar", "R2 Reducir", "R3 Reutilizar", "R4 Reparar", "R5 Restaurar", "R6 Refabricar", "R7 Readaptar",
             "R8 Reciclar", "R9 Recuperar"]
    tone_of = lambda i: "purple" if i < 3 else ("green" if i < 8 else ("orange" if i == 8 else "red"))
    Y0, H, X, W = 26, 27, 236, 150
    for i, r in enumerate(rungs):
        s.box(X, Y0 + i * H, W, 23, r, tone=tone_of(i), size=10.5, bold=True)
    for i0, i1, lab, tone in [(0, 2, "diseño: usar menos", "purple"), (3, 7, "vida más larga del producto", "green"),
                              (8, 9, "materiales y energía", "orange")]:
        y0, y1 = Y0 + i0 * H + 2, Y0 + i1 * H + 21
        s.line(X - 12, y0, X - 12, y1, color=tone, sw=2)
        s.text(X - 20, (y0 + y1) / 2 + 4, lab, size=10, color=tone, bold=True, anchor="end")
    s.arrow(30, Y0 + 9 * H + 22, 30, Y0 + 1, color="muted", sw=1.4)
    s.vtext(18, Y0 + 4.5 * H + 11, "más valor del producto conservado", size=10, color="muted", bold=False)
    moves = [(2, "Embalaje plano: menos volumen"), (3, "Recompra: revende muebles usados"), (4, "Repuestos: los muebles siguen en uso"),
             (8, "Reciclado en productos nuevos")]
    for i, t in moves:
        y = Y0 + i * H
        s.box(430, y, 198, 23, t, tone="orange", size=10)
        s.arrow(429, y + 11.5, X + W + 1, y + 11.5, color="orange", sw=1.3)
    s.box(430, 168, 198, 60, "solo materiales renovables o reciclados, y clima positivo en 2030", title="Objetivos de Ikea", tone="grey",
          size=10, title_size=10.5, align="start")
    return s.render()


def fig_hr_calc():
    s = Svg(640, 290, "Suprimir 60 puestos en una planta ficticia: despido improcedente de 27.100 euros por persona, 1,63 millones; despido objetivo "
                      "procedente, 0,99 millones; desgaste natural de 54 personas en 18 meses más 6 jubilaciones anticipadas, unos 0,16 millones.")
    s.text(20, 18, "600 empleados, salario medio de 30.000 €, 10 años de antigüedad (ficticio)", size=11.5, bold=True, anchor="start")
    rows = [("Despido improcedente", "82,2 € al día (30.000 / 365) × 33 días × 10 años\n= **27.100 €** cada uno; × 60 personas = **1,63 M€**", "red"),
            ("Despido objetivo procedente", "82,2 € × 20 días × 10 años = **16.400 €** cada uno\n× 60 personas = **0,99 M€**", "orange"),
            ("Desgaste natural y jubilación anticipada", "600 × 6% × 1,5 años = **54** salidas; 6 más por jubilación\nanticipada, unos 6 × 27.000 € = **0,16 M€**",
             "green")]
    for i, (t, d, tone) in enumerate(rows):
        s.box(20, 30 + i * 66, 340, 58, d, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 246, "Topes no alcanzados: 33 × 10 = 330 días, menos de 24 meses;", size=10, color="muted", anchor="start")
    s.text(20, 260, "20 × 10 = 200 días, menos de 12 meses.", size=10, color="muted", anchor="start")
    rx = 384
    s.text(rx + 122, 40, "Coste de suprimir 60 puestos (M€)", size=11, bold=True)
    s.hbars(rx, 54, 244, [("Improcedente", 1.63, "red"), ("Procedente", 0.99, "orange"), ("Plan suave", 0.16, "green")],
            bar_h=20, gap=10, label_w=86, fmt=_F(2), size=10.5)
    s.box(rx, 156, 244, 80, "El plan suave es diez veces más barato y mejor para el clima laboral, pero más lento; los mejores suelen irse primero, "
          "así que conviene añadir bonus de retención.", tone="green", size=10, align="start")
    return s.render()


def fig_hr_glovo():
    s = Svg(640, 290, "Repartidor tipo Glovo como asalariado: 1.200 brutos al mes por 1,30 de Seguridad Social son 1.560; para igualar 4,50 por entrega "
                      "el repartidor debe hacer 347 pedidos al mes, unos 2,2 por hora. Derecha: el coste por pedido baja a medida que suben los pedidos por hora.")
    s.text(20, 18, "De repartidores pagados por entrega a asalariados (cifras ilustrativas)", size=11.5, bold=True, anchor="start")
    s.box(20, 32, 320, 50, "cobra **4,50 €** por entrega (8.2.1): un coste variable, nada si está parado", title="Repartidor autónomo", tone="orange",
          size=10, title_size=10.5, align="start")
    s.box(20, 90, 320, 50, "1.200 € brutos al mes × 1,30 de Seguridad Social\n= **1.560 €**: un coste fijo, se paga aunque esté parado", title="Repartidor asalariado", tone="blue",
          size=10, title_size=10.5, align="start")
    s.box(20, 148, 320, 64, "1.560 / 4,50 = **347** pedidos al mes; en 160 horas\npagadas son **2,2 pedidos por hora**",
          title="Pedidos necesarios para seguir a 4,50 € por pedido", tone="green", size=10, title_size=10.5, align="start")
    s.box(20, 220, 320, 50, "tarifas más altas, más densidad (pedidos por hora), automatización y mejores rutas", title="Cómo lo recupera la plataforma",
          tone="grey", size=10, title_size=10.5, align="start")
    X0, X1, base, k = 392, 614, 246, 16

    def px(o):
        return X0 + (o - 1) * (X1 - X0) / 2.5

    def py(v):
        return base - v * k
    s.text(503, 40, "Coste por pedido, repartidor asalariado (€)", size=10.5, bold=True)
    s.line(X0, base, X1, base, color="muted")
    s.line(X0, base, X0, py(10.4), color="muted")
    for v in (0, 5, 10):
        s.text(X0 - 6, py(v) + 3.5, str(v), size=9.5, color="muted", anchor="end")
    for o in (1, 2, 3):
        s.text(px(o), base + 14, str(o), size=9.5, color="muted")
    s.text(503, base + 30, "pedidos por hora pagada", size=10, color="muted")
    pts = [(1 + j * 0.1, 9.75 / (1 + j * 0.1)) for j in range(26)]
    s.path("M" + " L".join("%.1f,%.1f" % (px(o), py(c)) for o, c in pts), color="blue", sw=2)
    s.line(X0, py(4.5), X1, py(4.5), color="orange", dash="5 3", sw=1.3)
    s.text(X1, py(4.5) - 6, "4,50 € por entrega", size=10, color="orange", bold=True, anchor="end")
    oe = 9.75 / 4.5
    s.line(px(oe), py(4.5), px(oe), base, color="muted", dash="2 2")
    s.circle(px(oe), py(4.5), 4, tone="solid_blue")
    s.text(px(oe) + 6, base - 8, "2,2", size=10, bold=True, color="blue", anchor="start")
    s.text(px(1.1) + 8, py(9.75 / 1.1) + 4, "9,75 / pedidos por hora", size=9.5, color="blue", anchor="start")
    return s.render()


def fig_perf_chain():
    s = Svg(640, 236, "Un objetivo del director de país de Termoibérica en México seguido hasta el bonus: un objetivo FAST de certificar 100 instaladores, logrado al 35%, "
                      "con un peso del 25%, el 8,75% del bonus objetivo, 2.625 euros.")
    s.text(20, 18, "Director de México, 2026: un objetivo, de la meta a los euros (Termoibérica, ilustrativo)", size=11.5, bold=True,
           anchor="start")
    chain = [("Objetivo FAST", "certificar 100 instaladores en México antes de diciembre de 2027, revisado cada mes", "blue"),
             ("Evaluación (APO)", "35 certificados en 2026: 35 / 100 = **35%**", "blue"),
             ("Peso", "instaladores certificados: **25%** del bonus objetivo", "purple"),
             ("Puntos logrados", "0,25 × 35% = **8,75%** del objetivo", "purple"),
             ("Pago", "8,75% × 30.000 € = **2.625 €**", "solid_green")]
    w, g = 106, 18
    for i, (t, d, tone) in enumerate(chain):
        x = 20 + i * (w + g)
        s.box(x, 32, w, 100, d, title=t, tone=tone, size=10, title_size=10.5)
        if i:
            s.arrow(x - g + 1, 82, x - 1, 82, color="muted", sw=1.4)
    s.box(20, 146, 602, 48, "Los cuatro indicadores juntos: margen 0 + servicio 12,5 + instaladores 8,75 + unidades 19\n= **40,25%** del objetivo, "
          "12.100 € (diapositiva anterior).", tone="grey", size=10.5)
    s.text(20, 220, "Objetivo (2.2.1) → evaluación → peso → pago: si un eslabón es vago, el bonus no se puede calcular.", size=10,
           color="muted", anchor="start", italic=True)
    return s.render()


def fig_perf_match():
    s = Svg(640, 274, "Tres puestos y el método de evaluación que encaja con cada uno: un director de país con APO sobre resultados, un agente de call center con "
                      "BARS sobre comportamientos, un puesto de liderazgo con evaluación de 360 grados.")
    s.text(320, 18, "Ajustar el método a lo que controla el puesto", size=11.5, bold=True)
    cols = [("Director de país", "APO (MBO)", "resultados frente a objetivos pactados de antemano", "solid_green",
             "margen, nivel de servicio, instaladores certificados: los indicadores del bonus", "lleva tiempo"),
            ("Agente de call center", "BARS", "cada punto de la escala es una conducta real del puesto", "solid_blue",
             "p. ej., resuelve el problema del cliente en la primera llamada", "lento y difícil de construir"),
            ("Puesto de liderazgo", "360°", "feedback del jefe, compañeros, colaboradores y clientes", "solid_blue",
             "cómo lidera, decide y comunica la persona, visto desde todos los lados", "minucioso, pero lento")]
    for i, (job, m, md, tone, ev, minus) in enumerate(cols):
        x, w = 20 + i * 208, 184
        s.box(x, 30, w, 36, job, tone="grey", size=11, bold=True)
        s.arrow(x + w / 2, 67, x + w / 2, 87, color="muted", sw=1.3)
        s.box(x, 88, w, 58, md, title=m, tone=tone, size=10, title_size=11.5)
        s.arrow(x + w / 2, 147, x + w / 2, 167, color="muted", sw=1.3)
        s.box(x, 168, w, 58, ev, tone="white", size=10)
        s.text(x + w / 2, 244, "en contra: " + minus, size=10, color="red", italic=True)
    s.legend(20, 266, [("solid_green", "juzga resultados"), ("solid_blue", "juzga comportamientos")], size=10)
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="La matriz DBM: cuatro modelos de negocio digitales",
        lead="Dos preguntas sitúan a cualquier empresa en la matriz del MIT CISR: ¿cuánto conoce al cliente final? y ¿gestiona una cadena de valor o un ecosistema?",
        mini=mini_dbm(),
        gl="¿Conoce al cliente final? ¿Lleva una cadena u orquesta un ecosistema? Cuatro modelos; los impulsores ganan más, los proveedores menos.",
        steps=[dict(
            id="u8-dbm",
            title="Proveedor, omnicanal, productor modular, impulsor del ecosistema",
            kp="El marco de modelos de negocio digitales (marco DBM) del MIT CISR (Weill y Woerner) cruza el <b>conocimiento del cliente final</b> "
               "(parcial o completo) con el <b>diseño del negocio</b> (una cadena de valor integrada que controla la empresa o un ecosistema de socios). "
               "Da cuatro modelos: proveedor, omnicanal, productor modular e impulsor del ecosistema. En las encuestas del MIT los impulsores del "
               "ecosistema son los primeros en crecimiento de ingresos y margen, y los proveedores, los últimos. El examen pide situar a una empresa y "
               "decir hacia dónde debe moverse.",
            fig=fig_dbm(),
            ft="La matriz DBM: cuatro modelos de negocio digitales",
            side=["Arriba significa más conocimiento del cliente final; a la derecha, un ecosistema en lugar de una cadena de valor propia. Las flechas son los movimientos habituales.",
                  "Termoibérica vende el 92% a través de instaladores: conocimiento parcial y cadena de valor, así que abajo a la izquierda (proveedor)."],
            figs=[dict(t="El cálculo: lo que vale una app de garantías", fig=fig_dbm_calc(),
                       cap="El paso de proveedor hacia omnicanal de Termoibérica, con los números del texto.",
                       side=["Volumen × adopción × precio: la misma cadena que un dimensionamiento de mercado de abajo arriba (3.6.1).",
                             "El segundo premio son los datos de cada equipo instalado, el activo que acerca un proveedor a omnicanal."]),
                  dict(t="El camino de Netflix hasta impulsor del ecosistema", fig=fig_dbm_netflix(),
                       cap="El caso Netflix en una cronología: cada paso añadió una ventaja digital y más socios alrededor del servicio.",
                       side=["El DVD por correo ya era dueño de la relación con el cliente; el streaming y las series propias añadieron la plataforma y el contenido.",
                             "El plan con anuncios y el cobro por compartir cuenta suben el ingreso por miembro: la aritmética de suscripción de 8.2.1."])],
            cap="La matriz DBM. Cada cuadrante muestra cómo gana el modelo, su ventaja digital y ejemplos del curso; las flechas alrededor de la matriz son los movimientos habituales entre modelos.",
            how=[
                "<b>Situar a la empresa.</b> Haz dos preguntas y respóndelas con evidencias del caso. (1) ¿Sabe quién es el cliente final, qué ha comprado y "
                "qué quiere? Si vende a través de agentes, minoristas o instaladores, su conocimiento es parcial. (2) ¿Quién controla la marca, el precio, los "
                "contratos y los datos? Si la empresa gestiona su propia cadena, es una cadena de valor; si abre su oferta a terceros (incluso rivales) y se "
                "lleva una parte, es un ecosistema. Termoibérica vende el 92% a través de instaladores y distribuidores y los hogares apenas conocen la marca: "
                "conocimiento parcial y cadena de valor, así que es un <b>proveedor</b>, expuesto a perder poder a medida que lo ganan los instaladores y los marketplaces online.",
                "<b>Ventaja digital.</b> Cada modelo gana con un activo distinto: los proveedores con el <b>contenido</b> (el propio producto), los omnicanal "
                "con la <b>experiencia de cliente</b>, los productores modulares con la <b>plataforma</b> (los procesos, datos e infraestructura que se "
                "conectan con otros) y los impulsores del ecosistema con las tres. Netflix muestra el camino: una suscripción de DVD por correo que ya era "
                "dueña de la relación con el cliente (1999), streaming en todas las pantallas (2007), series propias desde 2013 y más de 300 millones de "
                "suscripciones de pago a finales de 2024, con fabricantes de dispositivos, operadoras de telecomunicaciones y productoras a su alrededor. El "
                "curso la sitúa como impulsor del ecosistema.",
                "<b>El movimiento, con un número.</b> Un proveedor tiene dos salidas: ir directo (hacia omnicanal) o abrir API (hacia productor modular). "
                "Para Termoibérica, una app de registro de garantías convierte a los clientes de los instaladores en clientes conocidos: si se registran 30.000 "
                "equipos al año y el 20% de los propietarios compra un plan de mantenimiento de 120 €, son 30.000 × 20% × 120 € = <b>720.000 €</b> de ingresos "
                "recurrentes al año, más datos de cómo se usa cada equipo. Conectar sus bombas de calor a plataformas de hogar inteligente mediante una API "
                "sería la vía modular.",
                "<b>En el examen</b>, «¿qué modelo de negocio digital sigue la empresa y cómo debe evolucionar?» pide el cuadrante con evidencias en los dos "
                "ejes, la ventaja digital en la que se apoya, el riesgo de quedarse ahí y un movimiento concreto con un objetivo. No saltes a «convertirse en "
                "impulsor del ecosistema»: solo una o dos empresas por ámbito lo consiguen, y exige las capacidades de los otros tres modelos.",
            ],
            trap="Estar online no convierte a una empresa en impulsor del ecosistema. Un minorista que solo vende sus propios productos en su propia app es "
                 "una cadena de valor (omnicanal); la prueba es si terceros, incluso rivales, venden a través de él y cobra una renta, como hace Amazon con "
                 "su marketplace.",
            more='<div class="tbl"><table><thead><tr><th>Modelo</th><th>Cómo gana dinero y compite</th><th>Riesgo principal</th><th>Ejemplos</th></tr></thead><tbody>'
                 "<tr><td>Proveedor</td><td>El mejor producto al mejor coste y buen acceso al intermediario; la ventaja es el contenido</td><td>Pierde poder y precio a medida que todo se digitaliza; concentración del sector</td><td>Sony, Vanguard, P&amp;G</td></tr>"
                 "<tr><td>Omnicanal</td><td>Cadena integrada dueña de la relación con el cliente que resuelve momentos vitales con paquetes; la ventaja es la experiencia</td><td>Seguir empujando productos en silos en lugar de integrar los canales</td><td>Walmart, BBVA, USAA</td></tr>"
                 "<tr><td>Productor modular</td><td>Producto plug-and-play que cualquier ecosistema conecta mediante API; la ventaja es la plataforma</td><td>Hipercompetitivo: solo ganan dinero los tres o cuatro primeros; ve solo parte de los datos del cliente</td><td>PayPal, Amazon Web Services</td></tr>"
                 "<tr><td>Impulsor del ecosistema</td><td>El destino de un ámbito: marca fuerte, plataforma multilateral, datos de cada interacción, rentas de los participantes</td><td>El más difícil de construir; exige todas las capacidades y una gobernanza sólida; hay sitio para uno o dos por ámbito</td><td>Amazon, WeChat, Fidelity, Netflix</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Lista de madurez digital</b> (diapositivas del curso): una estrategia de negocio guiada por lo digital; digitalizar el núcleo (oferta al "
                 "cliente y salida al mercado, operaciones, funciones de apoyo); nuevo crecimiento digital (productos nuevos, pilotos, programas de capital "
                 "riesgo e incubadoras); y los habilitadores (formas de trabajar y cultura, datos y tecnología, alianzas y ecosistemas). La advertencia del "
                 "curso: lo digital es cuestión de talento, no de tecnología. Casi cualquier tecnología se puede comprar; lo escaso son las personas capaces de usarla.</p>",
            sm=["Dos ejes: conocimiento del cliente final (parcial o completo) × diseño del negocio (cadena de valor o ecosistema).",
                "Proveedor (contenido), omnicanal (experiencia), productor modular (plataforma), impulsor del ecosistema (las tres); los impulsores ganan más, los proveedores menos.",
                "Respuesta = cuadrante con evidencias + ventaja digital + riesgo + un movimiento con un número."],
            rule="Sitúala en los dos ejes con evidencias y después nombra el movimiento.",
        )],
    ),
    dict(
        title="Plataformas, ecosistemas, D2C y suscripción",
        lead="Los modelos digitales ganan dinero de formas nuevas: emparejando lados de un mercado, vendiendo directo y cobrando cada mes. Cada uno tiene su aritmética.",
        mini=mini_platform(),
        gl="Las plataformas crecen por efectos de red; el D2C cambia el margen del minorista por datos y logística; la suscripción vive del abandono.",
        steps=[dict(
            id="u8-platforms",
            title="Cómo ganan dinero las plataformas, el D2C y las suscripciones",
            kp="Una <b>plataforma</b> crea valor emparejando grupos que se necesitan (clientes, restaurantes, repartidores) y cobrando una comisión; crece "
               "gracias a los <b>efectos de red</b>: cada nuevo usuario de un lado la hace más valiosa para el otro. El <b>ecosistema</b> es la red "
               "coordinada de empresas, dispositivos y clientes que organiza la plataforma. El <b>D2C</b> (venta directa al consumidor) elimina al "
               "intermediario para quedarse con su margen y con los datos del cliente. La <b>suscripción</b> convierte las ventas en ingresos recurrentes "
               "cuyo valor depende de la tasa de abandono (churn).",
            fig=fig_platform(),
            ft="Una plataforma de tres lados: dinero por pedido, efectos de red",
            side=["Las flechas continuas llevan el dinero de un pedido; las verdes discontinuas son los efectos de red que hacen crecer la plataforma.",
                  "La contribución por pedido es un margen unitario: la lógica del punto muerto de 5.2.1, contada en pedidos."],
            cap="Una plataforma de reparto de tres lados del tipo Glovo: el dinero de un pedido ilustrativo (flechas continuas) y los efectos de red que la hacen crecer (verde discontinuo).",
            how=[
                "<b>Plataformas.</b> Glovo, el caso de talento del curso, es una plataforma de tres lados fundada en Barcelona en 2015: los clientes piden, los "
                "restaurantes y tiendas asociados venden, los repartidores entregan, y la app los empareja y se lleva una parte. La economía es por pedido: en "
                "una cesta ilustrativa de 25 € con una comisión del 25%, una tarifa de envío de 3 € y 4,50 € pagados al repartidor, la plataforma se queda "
                "6,25 + 3 − 4,50 = <b>4,75 €</b> (el 17% de los 28 € pagados) antes de promociones, cobros, tecnología y soporte. El beneficio sale de la "
                "<b>densidad</b>: más pedidos por hora de repartidor y por kilómetro cuadrado.",
                "<b>Efectos de red y el problema del huevo y la gallina.</b> Más restaurantes atraen a más clientes, más clientes atraen a más restaurantes y "
                "mantienen ocupados a los repartidores, lo que hace la entrega más rápida. Por eso las plataformas subvencionan un lado al principio (envío "
                "gratis, comisiones bajas) y por eso los mercados tienden a acabar con uno o dos ganadores por ciudad. El marketplace de Amazon funciona con el "
                "mismo bucle: los vendedores externos ya suministran más de la mitad de las unidades vendidas en Amazon.",
                "<b>D2C.</b> Vender directo cambia el margen del minorista por los costes propios de logística, cobros y captación de clientes. En la segunda "
                "figura, una marca que se queda 20 € por cada venta de 100 € a través de un minorista se queda 35 € vendiendo directo, pero solo mientras la "
                "captación se mantenga cerca de 20 € por venta. El segundo premio son los datos de cada cliente, que es lo que acerca un proveedor a omnicanal (8.1.1).",
                "<b>Suscripción.</b> Netflix cobra una cuota mensual desde sus tiempos del DVD, y añadió un plan con anuncios (2022) y el cobro por compartir "
                "cuenta (2023) para subir el ingreso por miembro. La prueba del caso es LTV / CAC, con LTV = cuota mensual × margen bruto ÷ abandono mensual. "
                "Con 12 €, 60% y 3%: 7,20 / 0,03 = <b>240 €</b>; con un CAC de 60 € el ratio es 4, por encima del umbral habitual de 3. Si el abandono sube "
                "al 6%, el LTV se reduce a la mitad, 120 €, y el ratio cae a 2: hay que arreglar el modelo (ver 5.5.1).",
            ],
            fig2=fig_d2c(),
            ft2="Margen del D2C y lo que vale un suscriptor",
            side2=["Izquierda: compara los bloques verdes de margen. Vender directo deja 15 € más, pero la marca tiene que captar ella misma al cliente (CAC).",
                   "Derecha: LTV = cuota × margen / abandono, como en la economía unitaria (5.5.1); por encima de 3 veces el CAC es sano."],
            figs=[dict(t="El cálculo: contribución y punto muerto de una app de reparto", fig=fig_platform_calc(),
                       cap="Ejemplo resuelto de esta unidad: lo que deja un pedido y cuántos pedidos pagan los costes fijos.",
                       side=["La contribución por pedido es lo que queda tras todos los costes que se mueven con el pedido; de ella se pagan los costes fijos.",
                             "Punto muerto = costes fijos / contribución unitaria, como en 5.2.1: 900.000 / 3,60 = 250.000 pedidos al mes."]),
                  dict(t="El cálculo: ¿cuándo se amortiza una suscripción?", fig=fig_platform_ltv(),
                       cap="Ejemplo resuelto de esta unidad: el LTV de una suscripción de kits de comida con tres tasas de abandono frente a su coste de captación.",
                       side=["Reducir el abandono a la mitad duplica el LTV: la retención suele ser la palanca más barata.",
                             "La línea verde discontinua es la prueba: el LTV debe llegar a 3 × CAC = 270 €, lo que exige un abandono del 7,8% o menos."])],
            cap2="Izquierda: la misma venta de 100 € a través de un minorista y directa al consumidor. Derecha: lo que vale un suscriptor (LTV) frente a lo que cuesta captarlo (CAC).",
            trap="Una plataforma no es dueña de lo que vende. Si la empresa compra existencias y las revende, es un minorista (un modelo lineal); si venden "
                 "terceros y ella cobra una comisión, es una plataforma. Muchas empresas son las dos cosas (Amazon minorista y Amazon Marketplace) y los "
                 "márgenes de cada una son muy distintos.",
            sm=["Plataforma: empareja grupos, cobra una comisión, crece por efectos de red; calcula la contribución por pedido y subraya la densidad.",
                "El D2C se queda con el margen del minorista y con los datos, pero paga la logística y la captación.",
                "Suscripción: LTV = cuota × margen ÷ abandono; un LTV / CAC por encima de 3 es sano."],
            rule="Plataformas: contribución por pedido × densidad. Suscripciones: LTV / CAC, impulsado por el abandono.",
        )],
    ),
    dict(
        title="ASG, los ODS y la matriz de materialidad",
        lead="La sostenibilidad entra en la estrategia a través de una lista corta de temas materiales, no de una lista de buenas intenciones.",
        mini=mini_esg(),
        gl="ASG es cómo te juzgan los inversores; los ODS dicen dónde contribuyes; la materialidad elige los pocos temas que importan.",
        steps=[dict(
            id="u8-esg",
            title="De ASG y los ODS a los temas que importan",
            kp="<b>ASG</b> (ESG) agrupa los criterios que usan inversores y reguladores más allá de las cuentas: ambientales (clima, contaminación y "
               "residuos, recursos escasos), sociales (derechos humanos, condiciones de trabajo, salud y seguridad, igualdad, protección de datos) y de "
               "gobernanza (independencia del consejo, retribución de los directivos, prácticas contables, ética). Los <b>ODS</b> son los 17 objetivos de "
               "la ONU para 2030. La <b>matriz de materialidad</b> sitúa cada tema según su importancia para los grupos de interés y su impacto en el "
               "negocio; la esquina de arriba a la derecha es lo que la estrategia debe abordar.",
            fig=fig_esg(),
            ft="La matriz de materialidad de Termoibérica",
            side=["Cada punto es un tema puntuado de 1 a 5 en los dos ejes; solo la esquina sombreada (los dos en 3,5 o más) recibe un objetivo y un KPI.",
                  "El eje vertical sale del mapa de grupos de interés (2.3.1); el horizontal es el efecto del tema sobre ingresos, costes o riesgo."],
            figs=[dict(t="El cálculo: clasificar seis temas con un umbral de 3,5", fig=fig_esg_calc(),
                       cap="Ejemplo resuelto de esta unidad: las dos puntuaciones de cada tema frente al umbral y el veredicto que se deriva.",
                       side=["Un tema es material solo si las dos puntuaciones superan 3,5; con una sola alta queda en gestionar e informar o en riesgo de negocio.",
                             "Cada tema material recibe después un objetivo, un indicador y una fecha, como los objetivos SMART (2.2.1)."]),
                  dict(t="Cómo crea valor la sostenibilidad: cuatro palancas", fig=fig_esg_value(),
                       cap="Las palancas de valor del texto en forma de árbol, cada una con un ejemplo o un número.",
                       side=["Cada rama acaba en el árbol del beneficio (5.1.1): precio o volumen, coste o coste del capital.",
                             "Bono verde: 0,2 puntos menos de interés sobre 50 M€ = 0,002 × 50.000.000 = 100.000 € al año."])],
            cap="Matriz de materialidad de Termoibérica (puntuaciones ilustrativas de 1 a 5). Los tres temas de la esquina de arriba a la derecha se convierten en objetivos con indicadores; el resto se gestiona, se informa o se vigila.",
            how=[
                "<b>Construir la matriz.</b> Enumera de 10 a 20 temas a partir de los estándares de información del sector (GRI es el más usado) y de los "
                "competidores, y puntúa cada uno de 1 a 5 en dos ejes: importancia para los grupos de interés (encuestas a clientes, inversores, empleados, "
                "reguladores) e impacto en el negocio (ingresos, costes, riesgo). Sitúalos; un umbral, aquí 3,5 en los dos ejes, separa los temas materiales. "
                "DIA, CaixaBank e Inditex publican matrices de este tipo; el curso pregunta si sus planes de acción encajan de verdad con ellas.",
                "<b>Leerla para Termoibérica.</b> Un fabricante de bombas de calor vende un producto que reduce las emisiones de los hogares, así que la "
                "eficiencia energética del producto (4,8 negocio, 4,6 grupos de interés) es su tema material más fuerte y un argumento para crecer; le siguen "
                "los gases refrigerantes y la formación y seguridad de los instaladores. Los derechos laborales en proveedores asiáticos de componentes importan "
                "más a los grupos de interés (4,2) que al negocio actual (2,4): gestionar e informar. La independencia del consejo en una empresa familiar "
                "importa al negocio (3,8), pero aún no es una prioridad de los grupos de interés.",
                "<b>Por qué crea valor.</b> La sostenibilidad mueve las mismas palancas que cualquier estrategia: poder de precio y cuota de mercado (los "
                "clientes pagan por productos eficientes), ahorro de costes (menos energía y material), talento (más fácil de atraer y retener), subvenciones "
                "y nuevos mercados, y un menor coste del capital. Ejemplo: si un bono verde ahorra 0,2 puntos de interés sobre 50 M€, son 100.000 € al año.",
                "<b>En el examen</b>, «¿qué temas de sostenibilidad debe priorizar la empresa?» pide una matriz pequeña con 6 a 8 temas sacados del caso, una "
                "línea de evidencia para cada posición y los tres primeros convertidos en objetivos con un indicador y una fecha. Después responde a la "
                "pregunta del curso: ¿aborda de verdad el plan los temas de la esquina de arriba a la derecha?",
            ],
            trap="Una matriz en la que todos los temas son materiales, o en la que los de arriba a la derecha no tienen objetivo, presupuesto ni responsable, es "
                 "greenwashing. Y ASG no es filantropía: un tema es material porque afecta al modelo de negocio o a su licencia para operar, no porque sea una buena causa.",
            more='<div class="tbl"><table><thead><tr><th>Pilar</th><th>Temas típicos</th><th>Indicadores de ejemplo</th></tr></thead><tbody>'
                 "<tr><td>A: ambiental</td><td>Cambio climático, contaminación y residuos, agua, recursos escasos, biodiversidad</td><td>t CO2e por alcance, % de energía renovable, kg de residuos por unidad, % de material reciclado</td></tr>"
                 "<tr><td>S: social</td><td>Derechos humanos, condiciones de trabajo, salud y seguridad, igualdad de oportunidades, protección de datos, comunidades</td><td>Índice de accidentes, brecha salarial de género, horas de formación, auditorías a proveedores superadas</td></tr>"
                 "<tr><td>G: gobernanza</td><td>Independencia del consejo, retribución de los directivos, prácticas contables, ética y anticorrupción</td><td>% de consejeros independientes, retribución ligada a objetivos ASG, casos de cumplimiento</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Información.</b> Los estándares GRI son los más usados; el Informe Integrado (IR) une la información financiera y la no financiera. En la UE, "
                 "la Directiva de Información Corporativa sobre Sostenibilidad (CSRD) pide <i>doble materialidad</i>: el impacto de la empresa en las personas y "
                 "el planeta y el impacto financiero de la sostenibilidad en la empresa. En España, la Ley 11/2018 de información no financiera se aplica a las grandes empresas.</p>",
            sm=["ASG: A (clima, residuos, recursos), S (personas, seguridad, derechos), G (consejo, retribución, ética); ODS: elige los dos o tres objetivos que mueve el negocio.",
                "Matriz de materialidad: grupos de interés × impacto en el negocio, de 1 a 5; cada tema de arriba a la derecha recibe un objetivo, un indicador y un responsable.",
                "Vínculo con el valor: poder de precio, coste, talento, riesgo y coste del capital."],
            rule="Material = importa a los grupos de interés y al negocio; todo tema material necesita un objetivo.",
        )],
    ),
    dict(
        title="Economía circular y el camino a la neutralidad de carbono",
        lead="Dos preguntas prácticas: ¿cuánto tiempo podemos mantener en uso productos y materiales? y ¿cuántas toneladas de CO2 emitimos, recortamos y compensamos?",
        mini=mini_circular(),
        gl="Los bucles más cortos conservan más valor; neutro en carbono = emisiones por alcance, menos recortes, menos compensaciones del resto.",
        steps=[dict(
            id="u8-circular",
            title="Cerrar el bucle y contar el carbono",
            kp="La <b>economía circular</b> sustituye el extraer, fabricar, usar y tirar por bucles que mantienen en uso productos y materiales. La escalera "
               "de las R va de rechazar, repensar y reducir (diseño) a reutilizar, reparar, restaurar, refabricar y readaptar (vida más larga) y a reciclar y "
               "recuperar (materiales y energía). Ser <b>neutro en carbono</b> (carbon neutral) significa compensar las emisiones que quedan tras recortarlas; "
               "el <b>cero neto</b> (net zero) exige antes recortes profundos. Las herramientas de medición (MIPS, MFA, LCA, i-PAT) traducen las dos cosas a números.",
            fig=fig_circular(),
            ft="La escalera de las R: bucles que mantienen los productos en uso",
            side=["Las flechas grises son la cadena lineal; cada bucle verde devuelve el producto antes, y cuanto más corto el bucle, más valor se conserva.",
                  "El MIPS (arriba a la derecha) le pone un número: el material por lavado baja un 47% cuando las reparaciones duplican la vida de la lavadora."],
            cap="Cadena lineal (flechas grises) y bucles circulares: cuanto más corto el bucle, más valor del producto se conserva. Arriba a la derecha: el MIPS, resuelto.",
            how=[
                "<b>Movimientos circulares.</b> Ikea, el caso de sostenibilidad del curso, aspira a usar solo materiales renovables o reciclados y a ser clima "
                "positivo en 2030, y tiene un servicio de recompra que revende muebles Ikea usados. En términos de bucles: la recompra es reutilización, las "
                "piezas de repuesto son reparación, el embalaje plano reduce el volumen transportado y los materiales reciclados son reciclaje. La lógica de "
                "negocio: más tiempo de uso significa más valor del mismo material.",
                "<b>Medir.</b> El <b>MIPS</b> (material input per service unit) divide todo el material que usa un producto en su vida entre el servicio que "
                "presta: 300 kg para 2.000 lavados son 0,15 kg por lavado; con 20 kg de reparaciones que duplican su vida, 320 / 4.000 = 0,08 kg (−47%). El "
                "<b>MFA</b> (análisis de flujos de materiales) sigue los flujos y existencias de un material en un sistema como un balance de masas. El "
                "<b>LCA</b> (análisis del ciclo de vida, ISO 14040) suma los impactos desde la materia prima hasta el fin de vida. <b>i-PAT</b>: impacto = "
                "población × riqueza × tecnología; si la población crece un 10% y la riqueza un 20%, el impacto por unidad de tecnología debe bajar a "
                "1 / (1,1 × 1,2) = 0,76, un recorte del 24%, solo para quedarse igual.",
                "<b>El carbono por alcance.</b> El alcance 1 es el combustible que quema la empresa; el alcance 2, la electricidad que compra; el alcance 3, el "
                "resto de su cadena de valor (proveedores, transporte, uso de sus productos), normalmente el mayor. En la segunda figura, 100 kt bajan a un "
                "residual de 50 kt con electricidad renovable (−18), flota eléctrica y calor de planta (−8) y programas con proveedores y de eficiencia del "
                "producto (−24); compensar las 50 kt restantes hace a la empresa neutra en carbono. Los estándares de cero neto piden recortes de en torno al "
                "90% y compensar solo el residual, así que la compensación es la última palanca, no la primera. Las diapositivas del curso muestran que la "
                "mayoría de las empresas del IBEX ya tienen objetivos de reducción de emisiones.",
                "<b>En el examen</b>, «¿cómo puede competir la empresa desde la sostenibilidad?» pide movimientos circulares situados en la escalera de las R "
                "con su efecto en el coste o en la disposición a pagar, y un plan de emisiones por alcance con números. La <b>doble transición</b> (twin "
                "transition: digital y verde a la vez) es un argumento sólido: los sensores de mantenimiento predictivo alargan la vida del producto, la IA "
                "optimiza el consumo de energía y los marketplaces ponen en contacto a compradores y vendedores de segunda mano. Para Termoibérica, la "
                "monitorización remota de las bombas de calor instaladas hace las tres cosas.",
            ],
            fig2=fig_carbon(),
            ft2="Cascada de carbono: recortar por alcance y compensar el resto",
            side2=["Parte de la base por alcance, resta cada palanca y compensa solo lo que queda.",
                   "El alcance 3 son 70 de las 100 kt: proveedores y uso del producto. Para un fabricante de bombas de calor, la eficiencia del producto es la mayor palanca."],
            figs=[dict(t="El cálculo: objetivos de emisiones 2030 por alcance", fig=fig_circ_calc(),
                       cap="Ejemplo resuelto de esta unidad: recortes por alcance, el peso del alcance 3 y el coste de compensar el resto.",
                       side=["Cada objetivo en % se aplica a su propio bloque: el 30% del alcance 3 (45 kt) vale más que el 50% de los alcances 1 y 2 (25 kt).",
                             "Compensar las 130 kt restantes cuesta 1,95 M€ al año y sigue lejos del 90% de recortes que espera el cero neto."]),
                  dict(t="Ikea en la escalera de las R", fig=fig_circ_ikea(),
                       cap="El caso Ikea situado en la escalera: cada movimiento conserva más o menos valor del producto.",
                       side=["Los peldaños altos conservan más valor: la recompra (reutilización) conserva el producto entero; el reciclaje, solo el material.",
                             "Cada movimiento debe bajar el coste o subir la disposición a pagar (6.2.1): el embalaje plano reduce el coste de transporte por unidad."])],
            cap2="Cascada de carbono de un fabricante ilustrativo: la base por alcance, tres palancas de reducción, el residual y las compensaciones que lo hacen neutro en carbono.",
            trap="Reciclar no es la mejor opción circular: es el bucle más largo y el que menos valor conserva. Y una «neutralidad de carbono» comprada sobre todo "
                 "con compensaciones mientras se ignora el alcance 3 es débil; los examinadores premian los recortes por alcance primero.",
            more='<div class="tbl"><table><thead><tr><th>Herramienta</th><th>Pregunta que responde</th><th>Cómo</th></tr></thead><tbody>'
                 "<tr><td>MIPS</td><td>¿Cuánto material cuesta una unidad de servicio?</td><td>Material total usado en el ciclo de vida ÷ unidades de servicio (lavados, km, años)</td></tr>"
                 "<tr><td>MFA</td><td>¿Adónde va un material y dónde se acumula?</td><td>Balance de masas de flujos y existencias en un sistema (una planta, una ciudad, un país)</td></tr>"
                 "<tr><td>LCA</td><td>¿Cuál es el impacto total de un producto?</td><td>Inventario e impacto de cada etapa: materiales, fabricación, transporte, uso, fin de vida</td></tr>"
                 "<tr><td>i-PAT</td><td>¿Qué impulsa el impacto total?</td><td>I = P × A × T: población, riqueza (consumo por persona), tecnología (impacto por unidad)</td></tr>"
                 "</tbody></table></div>",
            sm=["Escalera de las R: rechazar, repensar, reducir → reutilizar, reparar, restaurar, refabricar, readaptar → reciclar, recuperar; bucle más corto = más valor conservado.",
                "Emisiones por alcance 1, 2 y 3; primero recortar y compensar solo el residual (cero neto ≈ 90% de recortes).",
                "Medir: MIPS (kg por unidad de servicio), MFA, LCA, i-PAT (I = P × A × T)."],
            rule="Recorta por alcance antes de compensar; mantén los productos en uso antes de reciclar.",
        )],
    ),
    dict(
        title="De la contratación a la jubilación: el ciclo de RRHH",
        lead="El talento solo es una ventaja si la contratación, la formación, la evaluación y la retribución funcionan como un único sistema al servicio de la estrategia.",
        mini=mini_hr(),
        gl="Planificar, reclutar o despedir, seleccionar, inducir, formar, evaluar, retribuir; cinco decisiones de RRHH alineadas con la estrategia.",
        steps=[dict(
            id="u8-hr-cycle",
            title="El ciclo de RRHH y las cinco decisiones estratégicas de RRHH",
            kp="La dirección de RRHH es un proceso con tres fines: <b>identificar y seleccionar</b> a personas competentes (planificación, reclutamiento o "
               "despido, selección), <b>dotarlas de capacidades actualizadas</b> (inducción, formación) y <b>retener a las mejores</b> (gestión del "
               "rendimiento, retribución y beneficios sociales, desarrollo de carrera). En el nivel estratégico se reduce a cinco decisiones: selección, "
               "promoción y colocación (hacer o comprar), evaluación, incentivos, desarrollo directivo y relaciones laborales. Deben ser coherentes entre sí "
               "y con la estrategia.",
            fig=fig_hr(),
            ft="De la contratación a la jubilación: el ciclo de RRHH",
            side=["Las tres franjas siguen al empleado: atraer y seleccionar, desarrollar, retener. Las cinco decisiones de la derecha fijan la política de cada una.",
                  "El rendimiento del 1% del embudo dice cuántos candidatos buscar por contratación; el recuadro naranja pone precio a una salida."],
            cap="El ciclo de RRHH en tres franjas dentro del entorno externo, las cinco decisiones estratégicas a la derecha, un embudo de selección y el coste de un despido en España.",
            how=[
                "<b>Hacer o comprar.</b> La primera decisión estratégica es si crear el talento dentro (contratar en el nivel de entrada, promocionar, desarrollar "
                "durante años) o comprarlo fuera (contratar a personas con experiencia). Una empresa que se diferencia por su saber hacer, como la ingeniería de "
                "Termoibérica, tiende a hacer; una plataforma que crece deprisa compra. Las otras cuatro decisiones se derivan: qué se evalúa (proceso o "
                "resultados, individual o de equipo), qué se paga (puesto o rendimiento, cooperación o competencia interna), cómo se desarrolla a los "
                "directivos (programas formales o informales) y cómo se trata con los sindicatos y la participación.",
                "<b>Reclutamiento y selección.</b> Cada fuente tiene su contrapartida: los portales de empleo llegan a mucha gente, pero traen muchos candidatos "
                "sin cualificar; las referencias de empleados traen buenos candidatos, pero poca diversidad; el reclutamiento universitario sirve para puestos de "
                "entrada; los headhunters conocen el sector, pero no se comprometen con ninguna empresa. Las herramientas de selección (formularios de "
                "solicitud, pruebas escritas, muestras de trabajo, entrevistas, investigación de antecedentes, exámenes médicos) deben ser <b>válidas</b> "
                "(predicen el rendimiento en el puesto) y <b>fiables</b> (miden lo mismo cada vez). Un embudo de 400 candidatos, 80 filtrados, 20 entrevistas, "
                "5 ofertas y 4 contrataciones es un rendimiento del 1%: planifica la búsqueda en consecuencia.",
                "<b>Cuando sobra gente.</b> El despido va desde la extinción del contrato y los ceses temporales hasta opciones más suaves: el desgaste (no "
                "cubrir las bajas), los traslados, la reducción de jornada, la jubilación anticipada y el trabajo compartido. En España un despido improcedente "
                "cuesta 33 días de salario por año trabajado, con un máximo de 24 meses (20 días y 12 meses en un despido objetivo procedente): seis años con "
                "36.000 € son 36.000 / 365 × 33 × 6 = <b>19.500 €</b>. Con un 8% de bajas naturales, una empresa de 500 personas que debe suprimir 40 puestos "
                "puede hacerlo en un año sin un solo despido.",
                "<b>En el examen: Glovo.</b> La economía gig es una decisión de relaciones laborales con un precio. Glovo construyó su modelo con repartidores "
                "autónomos; en 2020 el Tribunal Supremo declaró que un repartidor de Glovo era asalariado, la Ley Rider de 2021 estableció la presunción de "
                "laboralidad para las plataformas de reparto y en 2024 Glovo anunció que pasaría a sus repartidores en España a contratos laborales. Una buena "
                "respuesta pone precio al cambio (la cotización empresarial a la Seguridad Social en España añade en torno al 30% al salario bruto, así que "
                "1.200 € al mes cuestan unos 1.560 €) y pregunta cómo lo recupera la plataforma: tarifas, densidad, automatización.",
            ],
            fig2=fig_selection(),
            ft2="Resultados de la selección: dos aciertos, dos errores",
            side2=["Lee por columnas: de 30 aceptados, 24 tienen éxito (tasa de acierto del 80%); de 38 buenos candidatos, se rechazó a 14 (37% perdido).",
                   "Una herramienta válida y fiable, como una muestra de trabajo, reduce a la vez las dos celdas de error."],
            figs=[dict(t="El cálculo: suprimir 60 puestos, despido o desgaste", fig=fig_hr_calc(),
                       cap="Ejemplo resuelto de esta unidad: la indemnización según el tipo de despido frente a un plan basado en el desgaste y la jubilación anticipada.",
                       side=["Indemnización = salario diario × días por año × años, con tope (24 meses improcedente, 12 procedente): 82,2 × 33 × 10 = 27.100 €.",
                             "El desgaste cubre 54 de los 60 puestos sin coste, pero despacio: planifícalo como un proceso de cambio (10.4.1)."]),
                  dict(t="Glovo: el precio de pasar de autónomos a asalariados", fig=fig_hr_glovo(),
                       cap="Cifras ilustrativas: lo que cuesta por pedido un repartidor asalariado depende de los pedidos que entrega por hora.",
                       side=["El contrato laboral convierte un coste por entrega en un coste por hora: la densidad fija entonces el coste por pedido.",
                             "4,50 € por entrega es la referencia de la diapositiva de plataformas (8.2.1); el salario sale mejor por encima de 2,2 pedidos por hora."])],
            cap2="Resultados de una decisión de selección para 100 candidatos: dos aciertos y dos errores. Una herramienta válida reduce los dos errores.",
            trap="Reclutar no es seleccionar: el reclutamiento forma la bolsa de candidatos y la selección la criba. Y la política de talento es estrategia, no "
                 "administración: el curso subraya que la transformación digital fracasa más a menudo por falta de personas que por falta de tecnología.",
            more='<div class="tbl"><table><thead><tr><th>Fuente de reclutamiento</th><th>Ventaja</th><th>Desventaja</th></tr></thead><tbody>'
                 "<tr><td>Portales de empleo en internet</td><td>Llegan a mucha gente, respuesta rápida</td><td>Muchos candidatos sin cualificar</td></tr>"
                 "<tr><td>Referencias de empleados</td><td>Los candidatos conocen la empresa; referencias sólidas</td><td>Poca diversidad añadida</td></tr>"
                 "<tr><td>Web de la empresa</td><td>Amplia difusión; puede dirigirse a grupos concretos</td><td>Muchos candidatos sin cualificar</td></tr>"
                 "<tr><td>Reclutamiento universitario</td><td>Bolsa grande y centralizada</td><td>Solo puestos de entrada</td></tr>"
                 "<tr><td>Headhunters y agencias</td><td>Conocen las necesidades del sector</td><td>Poco compromiso con una empresa concreta</td></tr>"
                 "</tbody></table></div>"
                 '<div class="tbl"><table><thead><tr><th>Opción de despido</th><th>Qué supone</th></tr></thead><tbody>'
                 "<tr><td>Despido (firing)</td><td>Extinción involuntaria y permanente</td></tr>"
                 "<tr><td>Ceses temporales (layoffs)</td><td>Extinción involuntaria temporal, de días a años</td></tr>"
                 "<tr><td>Desgaste (attrition)</td><td>No cubrir los puestos que dejan las bajas voluntarias o las jubilaciones</td></tr>"
                 "<tr><td>Traslados</td><td>Mover personas en horizontal o hacia abajo; rara vez reduce costes, pero reequilibra oferta y demanda</td></tr>"
                 "<tr><td>Reducción de jornada</td><td>Menos horas, tiempo parcial o trabajo repartido</td></tr>"
                 "<tr><td>Jubilación anticipada</td><td>Incentivos para que el personal de más edad se jubile antes</td></tr>"
                 "<tr><td>Trabajo compartido</td><td>Varias personas comparten un puesto a tiempo completo</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Tendencias de RRHH en el curso:</b> teletrabajo y smart working gestionados por objetivos, employer branding (webs de opiniones como "
                 "Glassdoor), people analytics (con la ética de los datos de los empleados), aprendizaje continuo (lifelong learning), equipos diversos, "
                 "gamificación, comunicación interna transparente y en ambos sentidos, y criba automatizada.</p>",
            sm=["Ciclo: planificar → reclutar o despedir → seleccionar → inducir → formar → evaluar → retribuir → desarrollar → salida.",
                "Cinco decisiones estratégicas: hacer o comprar, evaluación, incentivos, desarrollo directivo, relaciones laborales; todas coherentes con la estrategia.",
                "Números: rendimiento del embudo, coste del despido (33 días por año, máx. 24 meses), cotización empresarial de en torno al 30%."],
            rule="Decide primero hacer o comprar; después orienta cada práctica de RRHH a la misma estrategia.",
        )],
    ),
    dict(
        title="Evaluación del desempeño y retribución",
        lead="Lo que se mide y se paga es lo que se obtiene: el método de evaluación y la fórmula del bonus son estrategia disfrazada.",
        mini=mini_perf(),
        gl="Siete métodos de evaluación, objetivos SMART o FAST, un mix retributivo; en Termoibérica el bonus premiaba el volumen sobre el margen.",
        steps=[dict(
            id="u8-performance",
            title="Métodos de evaluación, objetivos y diseño de incentivos",
            kp="La gestión del rendimiento fija los estándares con los que se juzga a las personas. El curso enumera siete métodos de evaluación: <b>ensayo "
               "escrito, incidente crítico, escala de calificación gráfica, BARS, comparación multipersonal, APO (MBO) y 360°</b>, cada uno con su equilibrio "
               "entre coste y profundidad. Los objetivos pueden ser <b>SMART</b> (específicos, medibles, alcanzables, realistas y temporales) o <b>FAST</b> "
               "(frecuentemente discutidos, ambiciosos, específicos y transparentes). La retribución combina salario fijo, variable, acciones y beneficios "
               "sociales, más el salario emocional que los empleados valoran hoy junto al dinero.",
            fig=fig_perf(),
            ft="Siete métodos de evaluación, y objetivos SMART frente a FAST",
            side=["Cuanto más alto el punto, más específica es la evidencia; cuanto más a la derecha, más cuesta aplicarlo; el color dice qué juzga el método.",
                  "SMART comprueba cómo está redactado un objetivo (2.2.1); FAST mantiene vivos los objetivos durante el año."],
            cap="Métodos de evaluación según lo que cuesta aplicarlos y lo específica que es su evidencia, coloreados por lo que juzgan; a la derecha, objetivos SMART frente a FAST.",
            how=[
                "<b>Elegir el método.</b> El ensayo escrito y la escala de calificación gráfica son baratos pero superficiales; el incidente crítico da ejemplos "
                "vívidos, pero es difícil de cuantificar; las <b>BARS</b> (escalas de calificación ancladas en el comportamiento) anclan cada punto de la escala "
                "en conductas reales del puesto, específicas pero lentas de construir; la <b>APO</b> (administración por objetivos) juzga los resultados frente a "
                "objetivos pactados de antemano; la evaluación de <b>360°</b> recoge feedback del jefe, los compañeros, los colaboradores y los clientes, "
                "minuciosa pero lenta; las comparaciones multipersonales ordenan a las personas entre sí, algo difícil con equipos grandes y arriesgado "
                "legalmente. Ajusta el método al puesto: APO para un director de país, BARS para un agente de call center, 360° para puestos de liderazgo.",
                "<b>Objetivos.</b> SMART es la prueba clásica de cómo se redacta un objetivo (ver 2.2.1). FAST añade lo que mantiene vivos los objetivos durante "
                "el año: discutidos a menudo, ambiciosos, específicos y transparentes para toda la organización. El objetivo de un director de país redactado "
                "en FAST: «certificar 100 instaladores en México antes de diciembre de 2027, revisado cada mes en el comité internacional y visible para todos "
                "los directores de país».",
                "<b>Retribución e incentivos.</b> El nivel salarial depende del tamaño y la rentabilidad de la empresa, del puesto y las capacidades que exige, "
                "del sector, la antigüedad y el rendimiento, la sindicación, la intensidad en mano de obra o en capital, la ubicación y la filosofía de la "
                "dirección. El pago basado en habilidades premia lo que las personas pueden demostrar; la retribución variable premia los resultados. Las "
                "prácticas laborales de alto rendimiento (equipos autodirigidos, decisiones descentralizadas, formación, horarios flexibles, comunicación "
                "abierta, pago por rendimiento) mejoran los resultados individuales y de la empresa.",
                "<b>En el examen: Termoibérica.</b> Los directores de país cobraban el 80% por unidades, así que México vendía con descuentos del 30% y el "
                "director de Chile fue penalizado por rechazar pedidos que no podía entregar. Con un bonus objetivo de 30.000 € y un cumplimiento ilustrativo "
                "del 95% del objetivo de unidades, el esquema antiguo paga 0,8 × 95% + 0,2 × 100% = 96%, <b>28.800 €</b>, mientras México pierde un 8,5% sobre "
                "ventas. Un esquema equilibrado (margen 30%, servicio 25%, instaladores certificados 25%, unidades 20%) paga 0 + 0,25 × 50% + 0,25 × 35% + "
                "0,2 × 95% = 40%, <b>12.100 €</b>. El bonus sigue ahora a la estrategia; vincúlalo al cuadro de mando integral (Balanced Scorecard, 10.7.1).",
            ],
            fig2=fig_bonus(),
            ft2="Termoibérica: el bonus de México, antiguo frente a equilibrado",
            side2=["Bonus = suma de peso × cumplimiento, por el objetivo de 30.000 €: el esquema antiguo pagaba el 96% por un volumen comprado con descuentos del 30%.",
                   "El esquema equilibrado paga por los inductores de la estrategia, como un cuadro de mando (10.7.1), no solo por el volumen."],
            figs=[dict(t="El cálculo: un objetivo FAST convertido en euros", fig=fig_perf_chain(),
                       cap="Un objetivo del director de país de México, seguido desde la meta hasta el bonus que paga.",
                       side=["La fijación de objetivos (2.2.1), la evaluación y la retribución forman una cadena: si el objetivo es vago, el bonus no se puede calcular.",
                             "La APO encaja con un director de país: resultados frente a objetivos pactados de antemano, revisados cada mes (FAST)."]),
                  dict(t="Ajustar el método de evaluación al puesto", fig=fig_perf_match(),
                       cap="Tres puestos, tres métodos: elige según lo que controla el puesto.",
                       side=["Resultados que controla la persona: APO. Comportamiento observable: BARS. Trabajo con mucha gente: 360°.",
                             "Los métodos basados en resultados alimentan directamente el bonus; los basados en el comportamiento, la formación y la promoción."])],
            cap2="Termoibérica: el bonus del director de país de México con el esquema antiguo (80% unidades) y con uno equilibrado. La fórmula antigua pagaba el 96% del objetivo por un volumen comprado con descuentos del 30%.",
            trap="No pagues solo por lo fácil de contar. Un bonus solo por volumen compra volumen (con descuentos); uno solo por el beneficio a corto plazo "
                 "recorta formación y servicio. Equilibra los resultados con los inductores que construyen el futuro, y mantén pocos pesos y claros.",
            more='<div class="tbl"><table><thead><tr><th>Método</th><th>Cómo funciona</th><th>+</th><th>−</th></tr></thead><tbody>'
                 "<tr><td>Ensayo escrito</td><td>El evaluador describe fortalezas, debilidades y potencial</td><td>Fácil de usar</td><td>Mide tanto la redacción del evaluador como al empleado</td></tr>"
                 "<tr><td>Incidente crítico</td><td>Se centra en los comportamientos que separan el trabajo eficaz del ineficaz</td><td>Ejemplos ricos, basados en el comportamiento</td><td>Lento; sin cuantificar</td></tr>"
                 "<tr><td>Escala de calificación gráfica</td><td>Puntuación sobre una lista de factores con una escala incremental</td><td>Cuantitativa, rápida</td><td>Poca profundidad sobre el comportamiento</td></tr>"
                 "<tr><td>BARS</td><td>Escala de calificación cuyos puntos son conductas reales del puesto</td><td>Comportamientos específicos y medibles</td><td>Lenta y difícil de construir</td></tr>"
                 "<tr><td>Comparación multipersonal</td><td>Ordena o compara a las personas entre sí</td><td>Distingue entre personas</td><td>Difícil con muchos empleados; problemas legales</td></tr>"
                 "<tr><td>APO (MBO)</td><td>Resultados frente a objetivos pactados con el jefe</td><td>Orientada a resultados</td><td>Lleva tiempo</td></tr>"
                 "<tr><td>360°</td><td>Feedback de todo el círculo que rodea al empleado</td><td>Minuciosa</td><td>Lleva tiempo</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Partidas de retribución</b> en el curso: salario fijo, salario variable o bonus, planes de acciones, premios específicos, coche, vivienda, "
                 "seguro médico y de vida, gasolina, comida, más el salario emocional: flexibilidad, formación, guardería, un buen ambiente de trabajo.</p>",
            sm=["Siete métodos: ensayo, incidente crítico, escala gráfica, BARS, comparación multipersonal, APO, 360°; coste frente a profundidad.",
                "Objetivos SMART (cómo se redactan) y FAST (frecuentemente discutidos, ambiciosos, específicos, transparentes).",
                "Retribución = fijo + variable + acciones + beneficios sociales + salario emocional; el bonus debe premiar los inductores de la estrategia, no solo el volumen."],
            rule="Obtienes lo que pagas: pondera el bonus según los inductores de la estrategia.",
        )],
    ),
]

EXS = [
    ("Brisamar Seguros (ficticia) vende seguros de hogar solo a través de 300 agentes independientes: 400.000 pólizas con una prima media de 320 €, "
     "con una comisión del 15% para el agente. El consejo quiere una app en la que los clientes gestionen su póliza y den partes de siniestros. ¿En qué "
     "modelo de negocio digital está, hacia dónde la movería la app y qué está en juego?",
     "<p><b>Hoy: proveedor</b> (conocimiento parcial del cliente final, cadena de valor gestionada a través de agentes), como las aseguradoras que venden "
     "por agentes independientes en el curso.</p><p><b>La app la mueve hacia omnicanal</b>: sería dueña de la relación y de los datos de siniestros. "
     "Primas = 400.000 × 320 € = 128 M€; comisiones = 15% = 19,2 M€. Si el 25% de las renovaciones pasa a la app con un coste de servicio del 5%, el "
     "ahorro es (15% − 5%) × 25% × 128 M€ = <b>3,2 M€ al año</b>.</p><p><b>Riesgo:</b> conflicto de canal con los agentes, que hoy venden el 100%. "
     "Mantenerlos para el asesoramiento y las ventas nuevas, y pagarles una comisión menor por las renovaciones online para que no luchen contra la app.</p>"),
    ("Una suscripción ficticia de kits de comida cobra 60 € al mes con un margen bruto del 35%, pierde el 10% de sus suscriptores cada mes y gasta 90 € "
     "en captar a cada nuevo suscriptor. ¿Es sano el modelo? ¿Qué tasa de abandono, o qué CAC, darían un LTV / CAC = 3?",
     "<p>LTV = 60 × 35% / 10% = 21 / 0,10 = <b>210 €</b>; LTV / CAC = 210 / 90 = <b>2,3</b>, por debajo de 3: cada nuevo suscriptor apenas se amortiza.</p>"
     "<p>Para un ratio de 3 con un CAC de 90 €, el LTV debe ser 270 €, así que abandono = 21 / 270 = <b>7,8%</b>. O, con el abandono sin cambios, el CAC "
     "debe bajar a 210 / 3 = <b>70 €</b>.</p><p>La retención es la palanca más barata: la opción de saltarse una semana y la variedad del menú atacan "
     "directamente el abandono.</p>"),
    ("Una app ficticia de reparto de supermercado tiene una cesta media de 40 €, cobra una comisión del 20% y una tarifa de envío de 2,90 €, paga a los "
     "repartidores 5 € por pedido, gasta 1,50 € por pedido en promociones y paga un 2% de la cesta en comisiones de tarjeta. ¿Cuál es la contribución "
     "por pedido y cuántos pedidos al mes cubren 900.000 € de costes fijos?",
     "<p>Contribución = 40 × 20% + 2,90 − 5 − 1,50 − 40 × 2% = 8 + 2,90 − 5 − 1,50 − 0,80 = <b>3,60 €</b> por pedido.</p>"
     "<p>Punto muerto = 900.000 / 3,60 = <b>250.000 pedidos al mes</b>, unos 8.300 al día. Las palancas son la densidad (más pedidos por hora de "
     "repartidor bajan los 5 €) y menos promociones cuando el efecto de red ya retiene a los clientes.</p>"),
    ("Una empresa de alimentación ficticia puntúa sus temas (grupos de interés, negocio) de 1 a 5: residuos de envases (4,5; 4,2), agua en las granjas "
     "(3,8; 4,4), sal y azúcar (4,6; 3,2), renta de los agricultores (4,0; 2,9), energía de las plantas (3,0; 3,8), diversidad del consejo (2,8; 2,0). "
     "Con un umbral de 3,5 en los dos ejes, ¿qué temas son materiales y qué debe hacer?",
     "<p><b>Materiales</b> (los dos ≥ 3,5): residuos de envases y agua en las granjas. Cada uno necesita un objetivo y un indicador, p. ej., envases 100% "
     "reciclables en 2028 (% de toneladas) y −20% de litros por kg de producto en 2030.</p><p><b>Preocupaciones de los grupos de interés</b> (grupos de "
     "interés alto, negocio más bajo): sal y azúcar y renta de los agricultores: gestionar e informar; la sal y el azúcar están cerca de la línea y "
     "podrían volverse materiales con impuestos sobre el azúcar. <b>Riesgo de negocio</b>: energía de las plantas (3,8 negocio): gestionarla como un "
     "coste. <b>Vigilar</b>: diversidad del consejo.</p>"),
    ("Un fabricante ficticio emite 20 kt de CO2e en el alcance 1, 30 kt en el alcance 2 y 150 kt en el alcance 3. Sus objetivos para 2030 son −50% en "
     "los alcances 1 y 2 y −30% en el alcance 3. ¿Cuántas toneladas debe recortar, qué parte del total es el alcance 3 y cuánto le costaría declararse "
     "neutro en carbono comprando compensaciones a un supuesto de 15 € por tonelada tras los recortes?",
     "<p>Recortes: alcances 1 + 2 = 50 kt × 50% = 25 kt; alcance 3 = 150 × 30% = 45 kt; total <b>70 kt</b> de 200 kt = 35%.</p>"
     "<p>El alcance 3 es 150 / 200 = <b>75%</b> del total: el plan depende de los proveedores y del uso de sus productos, no de sus propias plantas.</p>"
     "<p>Residual = 130 kt × 15 € = <b>1,95 M€ al año</b> en compensaciones: caro y débil, porque los estándares de cero neto esperan antes recortes "
     "de en torno al 90%.</p>"),
    ("Una planta ficticia de 600 empleados debe suprimir 60 puestos en 18 meses. Las bajas naturales son del 6% al año, el salario medio es de 30.000 € "
     "y la antigüedad media, de 10 años. Compara despidos improcedentes ahora con un plan basado en el desgaste natural y la jubilación anticipada.",
     "<p>Despido improcedente: 30.000 / 365 × 33 × 10 = 27.100 € por persona; 60 personas = <b>1,63 M€</b> (despido objetivo procedente: 20 días, "
     "16.400 € cada uno, 0,99 M€).</p><p>Desgaste: 600 × 6% × 1,5 años = <b>54 salidas</b> en 18 meses; las otras 6 pueden venir de jubilaciones "
     "anticipadas o bajas voluntarias, unos 6 × 27.000 € = 0,16 M€.</p><p>El plan suave es diez veces más barato y protege el clima laboral, pero es "
     "más lento, y quienes se van voluntariamente suelen ser los mejores: añade bonus de retención para los puestos clave.</p>"),
]
