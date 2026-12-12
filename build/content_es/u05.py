"""Unidad 5: las cifras detrás de una respuesta de estrategia (de los marcos de consultoría del autor): árbol de rentabilidad, punto muerto,
GAO, VAN, economía unitaria y los KPI de los anexos. Cada cifra de este módulo se comprobó con un pequeño script."""
import math
from svg import Svg, C, text_width


def _m(v, dec=0, sign=False):
    """Número con formato español y signo menos tipográfico: -2250 -> '−2.250'; 0.84, 2 -> '0,84'."""
    t = ("{:,.%df}" % dec).format(abs(v)).replace(",", " ").replace(".", ",").replace(" ", ".")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t


def _d(v, dec):
    """Decimal con coma: 0.909, 3 -> '0,909'."""
    return ("%.*f" % (dec, v)).replace(".", ",")


def _calc(s, x, y, w, rows, rh=40, tone="blue", size=10.5, start=1):
    """Filas de cálculo numeradas: (título, fórmula con **resultado**). Lanza un error si una línea no cabe."""
    for i, (h, f) in enumerate(rows):
        yy = y + i * rh
        if i:
            s.line(x, yy - 6, x + w, yy - 6, color="light", sw=1)
        s.circle(x + 9, yy + 8, 9, tone="solid_" + tone, text=str(start + i), size=10, bold=True)
        s.text(x + 25, yy + 12, h, size=size, bold=True, color=tone, anchor="start")
        s.text(x + 25, yy + 28, f, size=size, anchor="start")
        for t in (h, f):
            if text_width(t, size, True) > w - 28:
                raise ValueError("calc row too wide: " + t)
    return y + len(rows) * rh


def _bridge(s, x, base, k, items, step=48, bw=32, size=10, dec=0):
    """Cascada: items = (etiqueta, valor, 'tot' | 'delta'). Totales en azul, subidas en verde, bajadas en rojo."""
    level = 0
    for i, (lab, v, kind) in enumerate(items):
        bx = x + i * step
        if kind == "tot":
            a, b, c, txt = 0, v, "blue", _m(v, dec)
        else:
            a, b, c, txt = level, level + v, ("green" if v > 0 else "red"), _m(v, dec, True)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        s.rect(bx, top, bw, max(bot - top, 1), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, top - 5, txt, size=size, bold=True, color="fg" if kind == "tot" else c)
        s.text(bx + bw / 2, base + 14, lab, size=size - 0.5, color="muted")
        if i < len(items) - 1:
            s.line(bx + bw, base - level * k, bx + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(x - 6, base, x + (len(items) - 1) * step + bw + 6, base, color="muted")

N = 5
TITLE = "Las cifras: árbol de rentabilidad, punto muerto y VAN"
SHORT = "Las cifras"

INTRO = [
    "El curso usa cifras sin enseñarlas: un caso da una cuenta de resultados, una estructura de costes o una inversión, y espera que se "
    "conviertan en un argumento. Esta unidad reúne las herramientas de finanzas y de entrevistas de casos de tu marco de consultoría (la rama "
    "«Rentabilidad»: ingresos = clientes × frecuencia × gasto por cliente, costes fijos frente a variables, el grado de apalancamiento "
    "operativo, la cadena de valor con el OEE) y muestra cómo cada una alimenta una respuesta de estrategia.",
    "Seis herramientas: el árbol de rentabilidad para encontrar dónde se pierde beneficio; el punto muerto para juzgar una estructura de "
    "costes, una tienda nueva o una bajada de precio; el apalancamiento operativo (GAO) para leer el riesgo; el plazo de recuperación "
    "(payback), el VAN y la TIR para decidir una inversión; la economía unitaria (CAC, LTV, abandono) para negocios de suscripción y "
    "plataformas; y los márgenes y rentabilidades (EBITDA, ROE, ROI, más el OEE en una planta) de los que están llenos los anexos.",
    "Regla para el examen: cada cifra acaba en un «por tanto…». «El punto muerto es de 133.333 visitas» es aritmética; «el punto muerto es "
    "de 365 visitas al día y la tienda espera 450, por tanto puede perder un 19% de su tráfico antes de perder dinero» es estrategia.",
]

KEYWORDS = [
    ("Margen de contribución", "precio menos coste variable por unidad: lo que cada venta adicional aporta para cubrir los costes fijos."),
    ("Punto muerto (umbral de rentabilidad)", "el volumen con el que los ingresos igualan el coste total: costes fijos / contribución unitaria."),
    ("Grado de apalancamiento operativo (GAO)", "contribución / EBIT: la variación en % del EBIT por cada 1% de variación de las ventas."),
    ("VAN", "valor actual de los flujos de caja futuros al coste de capital, menos la inversión; si es positivo, crea valor."),
    ("TIR", "la tasa de descuento con la que el VAN es cero; se compara con el coste de capital."),
    ("LTV / CAC", "el margen que aporta un cliente durante su vida frente a lo que costó captarlo; objetivo, por encima de 3."),
    ("EBITDA", "resultado de explotación antes de amortizaciones; una medida aproximada de la generación de caja operativa."),
    ("ROE (rentabilidad financiera)", "beneficio neto / fondos propios; DuPont lo descompone en margen neto × rotación de activos × apalancamiento."),
]

SM_BIG = dict(
    title="Las fórmulas que hay que tener listas en el examen",
    sm=[
        "<b>Ingresos</b> = clientes × frecuencia de compra × ticket medio; <b>beneficio</b> = ingresos − costes fijos − costes variables.",
        "<b>Punto muerto en unidades</b> = costes fijos / (precio − coste variable); en ingresos = costes fijos / ratio de contribución; "
        "<b>margen de seguridad</b> = (previsto − punto muerto) / previsto.",
        "<b>GAO</b> = contribución / EBIT = %ΔEBIT / %Δventas; el EBIT se vuelve negativo si las ventas caen más de 1 / GAO.",
        "<b>VAN</b> = Σ FC<sub>t</sub> / (1 + r)<sup>t</sup> − I<sub>0</sub>; <b>TIR</b>: la r que hace VAN = 0; <b>plazo de recuperación</b>: "
        "años hasta que la caja acumulada se vuelve positiva.",
        "<b>LTV</b> = margen mensual por cliente / abandono mensual; <b>LTV / CAC</b> por encima de 3; <b>recuperación del CAC</b> = CAC / margen mensual.",
        "<b>ROE</b> = margen neto × rotación de activos × activos / fondos propios; <b>OEE</b> = disponibilidad × rendimiento × calidad.",
    ],
    rule="Cada cifra acaba en «por tanto…»: lo que significa para la decisión.",
)


# ------------------------------------------------------------------ 5.1 árbol de rentabilidad
def fig_profit_tree():
    s = Svg(640, 334, "Árbol de rentabilidad de Café Brisa, de 2025 a 2026: el beneficio se divide en ingresos y costes; los ingresos en clientes, visitas por cliente y ticket; "
                      "los costes en variables y fijos. Solo se movieron las visitas por cliente. A la derecha, las palancas de cada hoja.")
    s.text(387, 16, "2025 → 2026", size=11, color="muted", bold=True)
    s.text(559, 16, "Palancas (tu marco)", size=11, color="muted", bold=True)
    # nodos
    s.box(10, 147, 116, 60, "3,6 M€ → 2,0 M€\n= ingresos − costes", title="Beneficio", tone="orange", size=10.5, title_size=12)
    s.box(148, 71, 140, 66, "29,3 M€ → 27,0 M€\n= clientes × visitas × ticket", title="Ingresos", tone="orange", size=10, title_size=11.5)
    s.box(148, 221, 140, 58, "25,7 M€ → 25,0 M€\n= variables + fijos", title="Costes", tone="grey", size=10, title_size=11.5)
    leaves = [
        (54, "Clientes", "250.000 → 250.000", "white", "nuevos segmentos, canales, más tiendas, tasa de conversión"),
        (104, "Visitas por cliente", "26 → 24 al año (−8%)", "red", "programa de fidelización, suscripción, productos de temporada"),
        (154, "Ticket medio", "4,50 € → 4,50 €", "white", "venta cruzada, venta adicional, packs, gama premium"),
        (224, "Costes variables", "1,35 € por visita\n8,8 M€ → 8,1 M€", "white", "compras, mermas, envases, comisiones de tarjeta"),
        (276, "Costes fijos", "alquiler, personal\n16,9 M€ → 16,9 M€", "white", "alquiler, plantilla ajustada al tráfico, servicios compartidos"),
    ]
    for mid, t, b, tone, lev in leaves:
        s.box(312, mid - 22, 150, 44, b, title=t, tone=tone, size=10, title_size=10.5)
        hot = tone == "red"
        s.arrow(463, mid, 485, mid, color="orange" if hot else "muted", sw=1.3)
        s.box(486, mid - 22, 146, 44, lev, tone="none", size=10, align="start", pad=2, color=C["orange"] if hot else C["muted"])
    # conectores
    s.line(126, 177, 137, 177, color="muted")
    s.line(137, 104, 137, 250, color="muted")
    s.line(137, 104, 148, 104, color="muted")
    s.line(137, 250, 148, 250, color="muted")
    s.line(288, 104, 300, 104, color="muted")
    s.line(300, 54, 300, 154, color="muted")
    for m in (54, 104, 154):
        s.line(300, m, 312, m, color="muted")
    s.line(288, 250, 300, 250, color="muted")
    s.line(300, 224, 300, 276, color="muted")
    for m in (224, 276):
        s.line(300, m, 312, m, color="muted")
    s.text(320, 322, "0,5 M de visitas menos × 3,15 € de contribución (4,50 € − 1,35 €) = −1,6 M€: toda la caída del beneficio",
           size=10.5, color="orange", bold=True)
    return s.render()


def mini_profit_tree():
    s = Svg(200, 110, "El beneficio se divide en ingresos (clientes por visitas por ticket) y costes (fijos más variables).")
    s.box(68, 4, 64, 20, "Beneficio", tone="solid_dark", size=10, bold=True, rx=5, pad=2)
    s.line(100, 24, 58, 36, color="muted")
    s.line(100, 24, 158, 36, color="muted")
    s.box(10, 36, 96, 20, "Ingresos", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(124, 36, 70, 20, "Costes", tone="grey", size=10, bold=True, rx=5, pad=2)
    for x, t in [(2, "clien."), (42, "visit."), (82, "ticket")]:
        s.box(x, 66, 30, 20, t, tone="white", size=9, rx=4, pad=1)
    s.text(37, 80, "×", size=10, bold=True)
    s.text(77, 80, "×", size=10, bold=True)
    s.box(122, 66, 32, 20, "fijos", tone="white", size=9, rx=4, pad=1)
    s.text(159, 80, "+", size=10, bold=True)
    s.box(164, 66, 32, 20, "var.", tone="white", size=9, rx=4, pad=1)
    s.line(57, 56, 57, 65, color="muted")
    s.line(159, 56, 159, 62, color="muted")
    s.text(100, 104, "sigue la rama que se movió", size=9.5, color="orange", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.2 punto muerto
def fig_breakeven():
    s = Svg(640, 352, "Gráfico del punto muerto de una tienda nueva: costes fijos de 420.000 euros, rectas de ingresos y de coste total que se cruzan en 365 visitas al día "
                      "(600.000 euros), zona de beneficio a la derecha y las 450 visitas al día previstas con 97.000 euros de beneficio.")
    X0, X1, Y0, Y1 = 70, 410, 290, 40
    qx = lambda q: X0 + q * (X1 - X0) / 600
    vy = lambda v: Y0 - v * (Y0 - Y1) / 1000
    rev = lambda q: q * 365 * 4.5 / 1000
    tc = lambda q: 420 + q * 365 * 1.35 / 1000
    be = 420000 / 3.15 / 365
    # zonas
    s.polygon([(qx(0), vy(0)), (qx(0), vy(420)), (qx(be), vy(rev(be)))], fill="red_s", stroke="none", sw=0)
    s.polygon([(qx(be), vy(rev(be))), (qx(600), vy(rev(600))), (qx(600), vy(tc(600)))], fill="green_s", stroke="none", sw=0)
    # rejilla y ejes
    for v in (250, 500, 750, 1000):
        s.line(X0, vy(v), X1, vy(v), color="light", sw=1)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for q in (0, 150, 300, 450, 600):
        s.text(qx(q), Y0 + 14, "%d" % q, size=10, color="muted")
    for v, t in [(0, "0"), (250, "250"), (500, "500"), (750, "750"), (1000, "1.000")]:
        s.text(X0 - 6, vy(v) + 4, t, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 346, "Visitas al día", size=10.5, bold=True)
    s.vtext(24, 165, "miles de € al año", size=10.5)
    # rectas
    s.line(qx(0), vy(420), qx(600), vy(420), color="blue", sw=1.4, dash="6 4")
    s.line(qx(0), vy(tc(0)), qx(600), vy(tc(600)), color="red", sw=2)
    s.line(qx(0), vy(0), qx(600), vy(rev(600)), color="green", sw=2)
    s.text(X1 - 4, vy(rev(600)) - 8, "Ingresos: 4,50 € por visita", size=10.5, color="green", bold=True, anchor="end")
    s.text(X1 - 4, vy(tc(600)) + 28, "Coste total", size=10.5, color="red", bold=True, anchor="end")
    s.text(X1 - 4, vy(420) + 16, "Fijos\n420.000 €", size=10.5, color="blue", bold=True, anchor="end")
    s.text(qx(70), vy(300) + 4, "pérdida", size=10.5, color="red", bold=True)
    # punto muerto
    bx, by_ = qx(be), vy(rev(be))
    s.circle(bx, by_, 5, tone="solid_dark")
    s.text(bx - 10, by_ - 26, "Punto muerto", size=10.5, bold=True, anchor="end")
    s.text(bx - 10, by_ - 13, "365 al día; 600.000 €", size=10.5, anchor="end")
    # volumen previsto
    ex = qx(450)
    s.line(ex, Y0, ex, vy(rev(450)), color="fg", sw=1, dash="3 3")
    s.arrow(ex, vy(tc(450)) - 1, ex, vy(rev(450)) + 1, color="green", head="both", sw=1.6)
    s.text(ex + 6, vy(rev(450)) + 10, "97.000 €", size=10.5, color="green", bold=True, anchor="start")
    # margen de seguridad
    s.arrow(bx, Y0 + 24, ex, Y0 + 24, color="fg", head="both", sw=1.2)
    s.text((bx + ex) / 2, Y0 + 38, "margen de seguridad 19%", size=10, bold=True)
    # panel derecho
    RX, RW = 432, 198
    s.box(RX, 34, RW, 48, "4,50 € − 1,35 € = **3,15 €** por visita (70% del ticket)", title="Contribución", tone="blue", size=10.5, title_size=11)
    s.box(RX, 92, RW, 62, "420.000 € / 3,15 € = 133.333 visitas al año = **365 al día**", title="Punto muerto en volumen", tone="blue", size=10.5, title_size=11)
    s.box(RX, 164, RW, 48, "420.000 € / 0,70 = **600.000 €**", title="Punto muerto en ingresos", tone="blue", size=10.5, title_size=11)
    s.box(RX, 222, RW, 76, "(164.250 − 133.333) × 3,15 € = **97.000 €** de beneficio; margen de seguridad (450 − 365) / 450 = **19%**",
          title="Previsto: 450 visitas al día", tone="green", size=10.5, title_size=11)
    return s.render()


def mini_breakeven():
    s = Svg(200, 110, "El ticket de una visita, 4,50 euros, dividido en 1,35 de coste variable y 3,15 de contribución; 420.000 euros de costes fijos entre 3,15 dan 133.000 visitas.")
    s.text(100, 12, "una visita = 4,50 €", size=9.5, bold=True)
    s.rect(10, 18, 54, 24, fill="red_s", stroke="red", rx=3)
    s.text(37, 34, "var. 1,35", size=9, color="red", bold=True)
    s.rect(64, 18, 126, 24, fill="green_s", stroke="green", rx=3)
    s.text(127, 34, "contribución 3,15 €", size=9, color="green", bold=True)
    s.text(100, 66, "420.000 € fijos ÷ 3,15 €", size=10)
    s.text(100, 86, "= 133.000 visitas", size=10.5, bold=True)
    s.text(100, 102, "punto muerto: 365 al día", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 5.3 apalancamiento operativo
def fig_dol():
    s = Svg(640, 322, "Dos empresas con ventas de 100 y EBIT de 10: A tiene costes fijos de 60 y GAO 7, B tiene costes fijos de 20 y GAO 3; "
                      "un gráfico muestra el EBIT cuando las ventas varían de menos 20 a más 20 por ciento.")
    s.text(140, 18, "Estructura de costes (ventas = 100)", size=11.5, bold=True)
    base = 250
    for x, name, vc, fc, dol in [(50, "A: fijos altos", 30, 60, "GAO = 70 / 10 = 7"), (170, "B: variables altos", 70, 20, "GAO = 30 / 10 = 3")]:
        y = base
        for v, lab, f, st in [(vc, "variable %d" % vc, "orange_s", "orange"), (fc, "fijo %d" % fc, "blue_s", "blue"), (10, "EBIT 10", "green", "green")]:
            h = v * 2
            s.rect(x, y - h, 70, h, fill=f, stroke=st, rx=0, sw=1.2)
            s.text(x + 35, y - h / 2 + 4, lab, size=10, bold=True, color="white" if f == "green" else "fg")
            y -= h
        s.text(x + 35, base + 16, name, size=10.5, color="muted")
        s.text(x + 35, base + 32, dol, size=10.5, bold=True)
    # gráfico
    X0, X1, Y0, Y1 = 320, 620, 270, 56
    sx = lambda p: X0 + (p + 20) / 40 * (X1 - X0)
    ey = lambda e: Y0 - (e + 6) / 32 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 18, "GAO = contribución / EBIT = %ΔEBIT / %Δventas", size=11.5, bold=True)
    for x, c, t in [(X0 + 40, "blue", "A: GAO 7"), (X0 + 170, "orange", "B: GAO 3")]:
        s.line(x, 37, x + 22, 37, color=c, sw=2.4)
        s.text(x + 28, 41, t, size=10.5, color=c, bold=True, anchor="start")
    for e in (0, 10, 20):
        s.line(X0, ey(e), X1, ey(e), color="light" if e else "muted", sw=1, dash=False if e else "4 3")
        s.text(X0 - 6, ey(e) + 4, "%d" % e, size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for p in (-20, -10, 0, 10, 20):
        s.text(sx(p), Y0 + 14, ("%+d%%" % p) if p else "0", size=10, color="muted")
    s.text((X0 + X1) / 2, Y0 + 32, "Variación de las ventas", size=10.5, bold=True)
    s.vtext(292, 163, "EBIT (M€)", size=10.5)
    ea = lambda p: 10 + 70 * p / 100
    eb = lambda p: 10 + 30 * p / 100
    s.line(sx(-20), ey(ea(-20)), sx(20), ey(ea(20)), color="blue", sw=2.2)
    s.line(sx(-20), ey(eb(-20)), sx(20), ey(eb(20)), color="orange", sw=2.2)
    for p in (-10, 10):
        s.circle(sx(p), ey(ea(p)), 3.5, tone="solid_blue")
        s.circle(sx(p), ey(eb(p)), 3.5, tone="solid_orange")
    s.text(478, 200, "ventas +10%: A +70%, B +30%", size=10, anchor="start", bold=True)
    s.text(478, 215, "ventas −10%: A −70%, B −30%", size=10, anchor="start", bold=True)
    zx = sx(-100 / 7)
    s.circle(zx, ey(0), 4, tone="solid_red")
    s.text(zx + 9, ey(0) + 16, "el EBIT de A llega a 0 tras caer un 14%;", size=10, color="red", bold=True, anchor="start")
    s.text(zx + 9, ey(0) + 29, "el de B, solo tras caer un 33%", size=10, color="red", bold=True, anchor="start")
    return s.render()


def mini_dol():
    s = Svg(200, 110, "Una palanca con el punto de apoyo cerca del extremo izquierdo: un pequeño empujón en las ventas mueve mucho el EBIT en el extremo largo.")
    x1, y1, x2, y2 = 14, 76, 188, 36
    fx = 50
    fy = y1 + (y2 - y1) * (fx - x1) / (x2 - x1)
    s.line(x1, y1, x2, y2, color="fg", sw=3)
    s.polygon([(fx - 9, fy + 16), (fx + 9, fy + 16), (fx, fy + 1)], fill="blue", stroke="blue")
    s.arrow(22, 50, 22, 68, color="orange", sw=2)
    s.text(8, 44, "ventas −1%", size=9.5, color="orange", bold=True, anchor="start")
    s.arrow(180, 30, 180, 4, color="red", sw=2.4)
    s.text(172, 22, "EBIT ±7%", size=9.5, color="red", bold=True, anchor="end")
    s.text(fx, fy + 28, "costes fijos", size=9, color="blue", bold=True)
    s.text(140, 92, "palanca larga =", size=9.5, color="fg")
    s.text(140, 105, "GAO alto", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.4 plazo de recuperación, VAN, TIR
CF = [-10, 3, 3.5, 4, 4, 4]


def npv(r):
    return sum(c / (1 + r) ** t for t, c in enumerate(CF))


def fig_npv():
    s = Svg(640, 330, "Izquierda: flujos de caja de una inversión de 10 millones de euros, su valor actual al 10 por ciento y la caja acumulada que cruza el cero a los 2,9 años. "
                      "Derecha: el VAN frente a la tasa de descuento, 3,8 millones al 10 por ciento y cero en una TIR de en torno al 23 por ciento.")
    Z, K = 170, 12

    def cy(v):
        return Z - v * K

    xs = [78 + i * 50 for i in range(6)]
    s.line(52, Z, 352, Z, color="muted")
    for v in (-10, -5, 5, 10):
        s.text(46, cy(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    s.text(46, Z + 4, "0", size=10, color="muted", anchor="end")
    s.vtext(16, 170, "M€", size=10.5)
    s.text(46, 317, "hoy:", size=9.5, color="blue", anchor="end")
    for i, c in enumerate(CF):
        pv = c / 1.1 ** i
        x = xs[i]
        if i == 0:
            s.rect(x - 12, Z, 24, -c * K, fill="red", stroke="red", rx=2, opacity=0.85)
            s.text(x, Z + 16, "−10", size=10, bold=True, color="white")
        else:
            s.rect(x - 19, cy(c), 18, c * K, fill="blue", stroke="blue", rx=2, opacity=0.85)
            s.rect(x + 1, cy(pv), 18, pv * K, fill="blue_s", stroke="blue", rx=2, dash="3 2")
            s.text(x - 10, cy(c) + 12, _d(c, 1), size=9, bold=True, color="white")
        s.text(x, 302, "año %d" % i, size=10, color="muted")
        s.text(x, 317, "−10" if i == 0 else _d(pv, 2), size=9.5, color="blue")
    cum, pts = 0, []
    for i, c in enumerate(CF):
        cum += c
        pts.append((xs[i] + 25, cy(cum)))
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="white", sw=6)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="orange", sw=2)
    for x, y in pts:
        s.circle(x, y, 3.2, tone="solid_orange")
    s.text(pts[5][0] - 8, pts[5][1] - 4, "acumulado +8,5", size=10, color="orange", bold=True, anchor="end")
    pbx = xs[2] + 25 + 0.875 * 50
    s.circle(pbx, Z, 4.5, tone="solid_dark")
    s.arrow(pbx + 40, Z + 46, pbx + 5, Z + 5, color="fg", sw=1.2)
    s.text(pbx + 42, Z + 60, "recuperación\nen 2,9 años", size=10.5, bold=True, anchor="start")
    s.legend(56, 22, [("solid_blue", "flujo de caja"), ("blue", "valor hoy al 10%"), ("orange", "acumulado")], size=10)
    # perfil del VAN
    X0, X1, Y0, Y1 = 412, 622, 290, 50
    rx = lambda r: X0 + r / 0.30 * (X1 - X0)
    ny = lambda v: Y0 - (v + 3) / 12 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 22, "VAN frente a la tasa de descuento", size=11.5, bold=True)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.line(X0, ny(0), X1, ny(0), color="muted", dash="4 3")
    for v in (0, 4, 8):
        s.text(X0 - 6, ny(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    for r in (0, 0.1, 0.2, 0.3):
        s.text(rx(r), Y0 + 14, "%d%%" % round(r * 100), size=10, color="muted")
    s.text((X0 + X1) / 2, 322, "Tasa de descuento", size=10.5, bold=True)
    pts = [(rx(k / 100), ny(npv(k / 100))) for k in range(0, 31)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    p10 = (rx(0.10), ny(npv(0.10)))
    s.circle(p10[0], p10[1], 4.5, tone="solid_green")
    s.text(p10[0] + 8, p10[1] - 8, "VAN 3,8 M€ al 10%", size=10.5, color="green", bold=True, anchor="start")
    s.line(p10[0], p10[1] + 5, p10[0], ny(0), color="green", sw=1, dash="3 3")
    irr = 0.2332
    s.circle(rx(irr), ny(0), 4.5, tone="solid_red")
    s.text(rx(irr) - 4, ny(0) + 20, "TIR ≈ 23%", size=10.5, color="red", bold=True, anchor="middle")
    return s.render()


def mini_npv():
    s = Svg(200, 110, "Cinco monedas que encogen a lo largo de cinco años: un euro futuro vale menos hoy con una tasa de descuento del 10 por ciento.")
    vals = [1 / 1.1 ** t for t in range(5)]
    x = 20
    for t, v in enumerate(vals):
        r = 17 * v
        s.circle(x, 52, r, tone="blue" if t else "solid_blue", text=_d(v, 2), size=9, bold=True)
        s.text(x, 86, "hoy" if t == 0 else "año %d" % t, size=9, color="muted")
        x += 2 * r + 9 if t < 4 else 0
    s.text(100, 14, "1 € futuro vale menos hoy", size=9.5, bold=True)
    s.text(100, 104, "÷ (1 + 10%) cada año", size=9.5, color="blue", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.5 economía unitaria
def fig_unit_economics():
    s = Svg(640, 316, "Izquierda: una cohorte de 1.000 suscriptores que decrece un 5 por ciento al mes; el área bajo la curva son 20 meses de vida media. "
                      "Derecha: el margen mensual por la vida da un LTV de 360 euros frente a un CAC de 120.")
    X0, X1, Y0, Y1 = 60, 330, 270, 60
    tx = lambda t: X0 + t * (X1 - X0) / 36
    ny = lambda n: Y0 - n * (Y0 - Y1) / 1000
    pts = [(tx(t), ny(1000 * 0.95 ** t)) for t in range(37)]
    s.polygon(pts + [(tx(36), Y0), (tx(0), Y0)], fill="blue_s", stroke="none", sw=0)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for t in (0, 12, 24, 36):
        s.text(tx(t), Y0 + 14, "%d" % t, size=10, color="muted")
    for n, lab in [(0, "0"), (500, "500"), (1000, "1.000")]:
        s.text(X0 - 6, ny(n) + 4, lab, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 302, "Meses desde el alta", size=10.5, bold=True)
    s.vtext(20, 165, "Clientes todavía activos", size=10.5)
    s.text((X0 + X1) / 2, 30, "Cohorte de 1.000 clientes, abandono del 5% mensual", size=11, bold=True)
    for t, lab, dy in [(12, "quedan 540 al cabo de un año", -10), (24, "292 al cabo\nde dos años", -22)]:
        x, y = tx(t), ny(1000 * 0.95 ** t)
        s.circle(x, y, 3.5, tone="solid_blue")
        s.text(x + 5, y + dy, lab, size=10, bold=True, anchor="start")
    s.text(72, 236, "área bajo la curva = vida media", size=10, color="blue", bold=True, anchor="start")
    s.text(72, 251, "= 1 / 5% = 20 meses", size=10, color="blue", bold=True, anchor="start")
    # panel derecho
    s.box(372, 22, 124, 48, "30 € × 60% = **18 €**", title="Margen mensual", tone="blue", size=10.5, title_size=11)
    s.box(506, 22, 124, 48, "1 / 5% = **20 meses**", title="Vida media", tone="blue", size=10.5, title_size=11)
    s.arrow(440, 71, 440, 93, color="blue", sw=1.4)
    s.arrow(562, 71, 562, 93, color="blue", sw=1.4)
    s.text(501, 87, "×", size=13, bold=True, color="blue")
    s.box(410, 94, 182, 44, "18 € × 20 = **360 €**", title="Valor del cliente (LTV)", tone="green", size=10.5, title_size=11)
    for i, (lab, v, c) in enumerate([("CAC", 120, "red"), ("LTV", 360, "green")]):
        y = 154 + i * 26
        s.text(410, y + 13, lab, size=10.5, bold=True, anchor="end")
        s.rect(416, y, v * 0.5, 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(416 + v * 0.5 + 5, y + 13, "%d €" % v, size=10.5, bold=True, anchor="start")
    s.text(372, 222, "LTV / CAC = 360 / 120 = **3,0**", size=10.5, anchor="start")
    s.text(372, 240, "CAC recuperado en 120 / 18 = **6,7 meses**", size=10.5, anchor="start")
    s.box(372, 252, 258, 46, "Si el abandono baja al 4%: vida de 25 meses, LTV 450 €, LTV / CAC = **3,75**", tone="green", size=10.5)
    return s.render()


def mini_unit_economics():
    s = Svg(200, 110, "Un cubo que pierde agua: la captación mete clientes con un coste y las bajas los dejan escapar por el fondo.")
    s.polygon([(62, 30), (138, 30), (128, 92), (72, 92)], fill="white", stroke="fg", sw=1.6)
    s.polygon([(66, 52), (134, 52), (128, 92), (72, 92)], fill="blue_s", stroke="none", sw=0)
    s.arrow(30, 8, 86, 29, color="green", sw=1.6, curve=-12)
    s.text(4, 18, "CAC", size=10, color="green", bold=True, anchor="start")
    s.arrow(118, 93, 150, 106, color="red", sw=1.6)
    s.text(154, 100, "bajas", size=10, color="red", bold=True, anchor="start")
    s.text(100, 76, "LTV", size=10, color="blue", bold=True)
    s.text(168, 40, "LTV / CAC", size=9.5, bold=True)
    s.text(168, 54, "> 3", size=10, bold=True, color="green")
    return s.render()


# ------------------------------------------------------------------ 5.6 KPI
WF = [  # etiqueta, inicio, fin, tipo
    ("Ventas", 0, 500, "tot"), ("Coste de\nventas", 500, 200, "neg"), ("Margen\nbruto", 0, 200, "tot"), ("Gastos\nop.", 200, 75, "neg"),
    ("EBITDA", 0, 75, "tot"), ("Amort.", 75, 50, "neg"), ("EBIT", 0, 50, "tot"), ("Int. +\nimpuestos", 50, 30, "neg"), ("Beneficio\nneto", 0, 30, "tot"),
]


def fig_kpis():
    s = Svg(640, 340, "Cascada de la cuenta de resultados de 500 de ingresos a 30 de beneficio neto, con los márgenes bruto, EBITDA, EBIT y neto; árbol DuPont de un ROE del 15 por ciento.")
    base, k, X0, step, bw = 268, 0.44, 40, 42, 30
    y = lambda v: base - v * k
    s.text(215, 18, "Cuenta de resultados de un fabricante ficticio (M€)", size=11.5, bold=True)
    margins = {"Margen\nbruto": "40%", "EBITDA": "15%", "EBIT": "10%", "Beneficio\nneto": "6%"}
    for i, (lab, a, b, kind) in enumerate(WF):
        x = X0 + i * step
        top, bot = y(max(a, b)), y(min(a, b))
        f, st = ("blue", "blue") if kind == "tot" else ("red_s", "red")
        s.rect(x, top, bw, bot - top, fill=f, stroke=st, rx=2, opacity=0.85 if kind == "tot" else None)
        val = ("%d" % b) if kind == "tot" else ("−%d" % (a - b))
        s.text(x + bw / 2, top - 5, val, size=10, bold=True, color="fg" if kind == "tot" else "red")
        s.text(x + bw / 2, base + 14, lab, size=9.5, color="muted")
        if i < len(WF) - 1:
            lvl = b
            s.line(x + bw, y(lvl), x + step, y(lvl), color="muted", sw=1, dash="2 2")
        if lab in margins:
            s.text(x + bw / 2, 320, margins[lab], size=10.5, bold=True, color="green")
    s.line(X0 - 4, base, X0 + 8 * step + bw + 4, base, color="muted")
    s.text(X0 + bw / 2, 320, "margen", size=10, color="green", italic=True)
    s.text(215, 336, "cada subtotal / ventas", size=9.5, color="muted", italic=True)
    # DuPont
    s.box(455, 28, 150, 46, "30 / 200 de fondos propios", title="ROE 15%", tone="solid_blue", size=10, title_size=12)
    subs = [(430, "Margen neto", "6%\n30 / 500"), (501, "Rotación de activos", "1,25×\n500 / 400"), (572, "Apalan-\ncamiento", "2,0×\n400 / 200")]
    for x, t, b in subs:
        s.line(530, 74, x + 29, 108, color="muted")
        s.box(x, 108, 58, 74, b, title=t, tone="blue", size=10, title_size=10, pad=3)
    s.text(494.5, 150, "×", size=13, bold=True)
    s.text(565.5, 150, "×", size=13, bold=True)
    s.box(430, 194, 200, 36, "ROA (rentabilidad económica) =\n30 / 400 = **7,5%**", tone="grey", size=10)
    s.box(430, 238, 200, 44, "ROI de un proyecto =\n(ganancia − coste) / coste =\n(13 M€ − 10 M€) / 10 M€ = **30%**", tone="grey", size=10)
    s.box(430, 290, 200, 40, "A 8 × EBITDA vale 8 × 75 = **600 M€**", tone="grey", size=10)
    return s.render()


def fig2_kpis():
    s = Svg(640, 240, "OEE de una línea de producción: tiempo planificado y después las pérdidas de disponibilidad, rendimiento y calidad, que dejan un 73,4 por ciento de producción buena.")
    s.text(320, 18, "Una línea de producción: adónde va la producción teórica", size=11.5, bold=True)
    BX, BW = 168, 320
    rows = [
        ("Tiempo planificado", 1.0, 0, "grey", "100%", ""),
        ("En marcha", 0.90, 0.10, "blue", "× 90% disponibilidad", "averías, cambios de formato"),
        ("A velocidad nominal", 0.765, 0.135, "blue", "× 85% rendimiento", "ciclos lentos, microparadas"),
        ("Unidades buenas", 0.7344, 0.0306, "green", "73,4% = OEE", "desechos y reprocesos"),
    ]
    for i, (lab, keep, loss, c, inside, why) in enumerate(rows):
        y = 32 + i * 40
        s.text(BX - 8, y + 19, lab, size=10.5, bold=True, anchor="end")
        if c == "grey":
            s.rect(BX, y, BW, 28, fill="light", stroke="line", rx=3)
            s.text(BX + BW / 2, y + 18, inside, size=10.5, bold=True)
            continue
        s.rect(BX, y, BW * keep, 28, fill=c, stroke=c, rx=3, opacity=0.85)
        s.rect(BX + BW * keep, y, BW * loss, 28, fill="red_s", stroke="red", rx=0, dash="3 2")
        s.text(BX + 10, y + 18, inside, size=10.5, bold=True, color="white", anchor="start")
        s.text(BX + BW + 10, y + 12, "−%s puntos" % ("%.1f" % (loss * 100)).replace(".0", "").replace(".", ","), size=10, bold=True, color="red", anchor="start")
        s.text(BX + BW + 10, y + 25, why, size=10, color="muted", anchor="start")
    s.text(320, 206, "OEE = 0,90 × 0,85 × 0,96 = 73,4%: una línea de 1 millón de unidades nominales al año da 734.000 buenas.", size=10.5)
    s.text(320, 224, "Con un OEE del 80% daría 800.000 (+66.000, +9%) sin nuevo capex.", size=10.5, bold=True, color="green")
    return s.render()


def mini_kpis():
    s = Svg(200, 110, "DuPont como tres círculos: margen por rotación de activos por apalancamiento es igual al ROE.")
    items = [(26, "margen", "6%"), (82, "rota-\nción", "1,25×"), (138, "apa-\nlanca-\nmiento", "2,0×")]
    for x, t, v in items:
        s.circle(x, 44, 21, tone="blue", text=t, size=9, bold=True)
        s.text(x, 84, v, size=10, bold=True, color="blue")
    s.text(54, 48, "×", size=12, bold=True)
    s.text(110, 48, "×", size=12, bold=True)
    s.text(176, 40, "=", size=12, bold=True)
    s.text(178, 58, "ROE", size=10, bold=True, color="green")
    s.text(178, 84, "15%", size=10, bold=True, color="green")
    s.text(100, 104, "¿qué palanca movió la rentabilidad?", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo (cálculos)
def calc_profit_tree():
    s = Svg(640, 268, "El beneficio de Café Brisa calculado línea a línea en miles de euros para 2025 y 2026, y un puente de 3.575 a 2.000: "
                      "2.250 de ingresos perdidos menos 675 de coste variable ahorrado.")
    cols = [(272, "2025"), (338, "2026"), (404, "variación")]
    s.text(20, 26, "miles de €", size=10.5, color="muted", bold=True, anchor="start")
    for x, t in cols:
        s.text(x, 26, t, size=10.5, color="muted", bold=True, anchor="end")
    rows = [
        ("Visitas (miles)", "250.000 clientes × 26, después × 24", 6500, 6000),
        ("Ingresos", "visitas × ticket de 4,50 €", 29250, 27000),
        ("Costes variables", "visitas × 1,35 €", -8775, -8100),
        ("Costes fijos", "alquiler, personal, estructura", -16900, -16900),
        ("Beneficio", "ingresos − variables − fijos", 3575, 2000),
    ]
    for i, (lab, f, a, b) in enumerate(rows):
        y0 = 34 + i * 34
        last = i == len(rows) - 1
        if last:
            s.rect(14, y0 + 1, 398, 32, fill="orange_s", stroke="orange", rx=4)
        elif i:
            s.line(14, y0, 412, y0, color="light", sw=1)
        s.text(20, y0 + 15, lab, size=10.5, bold=True, anchor="start", color="orange" if last else "fg")
        s.text(20, y0 + 28, f, size=9.5, color="muted", anchor="start")
        d = b - a
        for (x, _), v in zip(cols, (a, b, d)):
            s.text(x, y0 + 21, _m(v, 0, x == 404) if v else "0", size=10.5, anchor="end", bold=last or x == 404,
                   color=("red" if v < 0 else "green") if x == 404 and v else "fg")
    s.text(20, 222, "Comprobación: −500.000 visitas × 3,15 € = −1.575 mil €, toda la caída", size=10.5, bold=True, color="orange", anchor="start")
    s.text(20, 242, "Palanca: +1 visita por cliente al año = 250.000 × 3,15 € = +788 mil €", size=10.5, bold=True, color="green", anchor="start")
    s.text(536, 26, "Puente de beneficio (miles de €)", size=10.5, color="muted", bold=True)
    _bridge(s, 448, 220, 150 / 3575, [("2025", 3575, "tot"), ("ingresos", -2250, "delta"), ("coste var.", 675, "delta"), ("2026", 2000, "tot")],
            step=48, bw=34)
    return s.render()


def calc_gym_bridge():
    s = Svg(640, 268, "Una cadena de gimnasios ficticia: los socios bajaron de 40.000 a 38.000 y los costes fijos subieron 0,4 millones; "
                      "el puente lleva el beneficio de 4,0 a 2,76 millones de euros.")
    s.text(20, 22, "Qué hojas se movieron, 2025 → 2026", size=11, bold=True, anchor="start")
    leaves = [("Socios", "40.000 → 38.000", "red", "−2.000 × (40 € − 5 €) × 12 = **−0,84 M€**"),
              ("Cuota", "40 € → 40 € al mes", "white", "sin efecto"),
              ("Coste variable", "5 € → 5 € por socio al mes", "white", "sin efecto"),
              ("Costes fijos", "12,8 M€ → 13,2 M€", "red", "+0,40 M€ de coste = **−0,40 M€**")]
    for i, (t, b, tone, eff) in enumerate(leaves):
        y = 34 + i * 48
        s.box(20, y, 158, 40, b, title=t, tone=tone, size=10, title_size=10.5)
        s.text(190, y + 24, eff, size=10.5, anchor="start", color="fg" if tone == "red" else "muted")
    s.text(544, 22, "Puente de beneficio (M€)", size=10.5, color="muted", bold=True)
    _bridge(s, 456, 206, 150 / 4.0, [("2025", 4.0, "tot"), ("socios", -0.84, "delta"), ("fijos", -0.40, "delta"), ("2026", 2.76, "tot")],
            step=48, bw=34, dec=2)
    s.text(320, 250, "Caída de 1,24 M€ = socios 68% + fijos 32%: recuperar socios y luego congelar los fijos",
           size=10.5, bold=True, color="orange")
    return s.render()


def calc_price_cut():
    s = Svg(640, 292, "Una bajada de precio del 10% en la tienda nueva: la contribución cae de 3,15 a 2,70 euros por visita, el punto muerto sube de 365 a 426 "
                      "visitas al día y mantener los 97.000 euros de beneficio exige 525 visitas al día en lugar de 450.")
    s.text(20, 20, "Una visita: lo que queda para cubrir los costes fijos", size=11, bold=True, anchor="start")
    K, X = 52, 96
    for i, (lab, p) in enumerate([("Hoy\n4,50 €", 4.50), ("−10%\n4,05 €", 4.05)]):
        y = 30 + i * 34
        s.text(20, y + 12, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(X, y, 1.35 * K, 26, fill="red_s", stroke="red", rx=3)
        s.text(X + 1.35 * K / 2, y + 17, "var. 1,35 €", size=10, bold=True, color="red")
        cw = (p - 1.35) * K
        s.rect(X + 1.35 * K, y, cw, 26, fill="green", stroke="green", rx=3, opacity=0.85)
        s.text(X + 1.35 * K + cw / 2, y + 17, "contribución %s €" % _d(p - 1.35, 2), size=10, bold=True, color="white")
    s.text(20, 120, "Visitas al día necesarias", size=11, bold=True, anchor="start")
    k = 0.42
    for g, (lab, a, b) in enumerate([("Punto\nmuerto", 365, 426), ("Mantener\n97.000 €", 450, 525)]):
        y = 130 + g * 46
        s.text(20, y + 17, lab, size=10.5, bold=True, anchor="start", valign="middle")
        for j, (v, c) in enumerate([(a, "line"), (b, "orange")]):
            yy = y + j * 18
            s.rect(X, yy, v * k, 15, fill=C["light"] if j == 0 else C["orange"], stroke=C["line"] if j == 0 else C["orange"], rx=2,
                   opacity=None if j == 0 else 0.85)
            s.text(X + v * k + 5, yy + 12, "%d" % v, size=10, bold=True, anchor="start", color="fg" if j == 0 else "orange")
    s.legend(X, 236, [("grey", "a 4,50 €"), ("solid_orange", "a 4,05 €")], size=10)
    _calc(s, 372, 28, 258, [
        ("Nueva contribución", "4,05 € − 1,35 € = **2,70 €** (antes 3,15)"),
        ("Nuevo punto muerto", "420.000 / 2,70 = 155.556 = **426 al día**"),
        ("Beneficio a defender", "164.250 × 3,15 − 420.000 = **97.000 €**"),
        ("Visitas para mantenerlo", "(420.000 + 97.000) / 2,70 = **525 al día**"),
        ("La regla", "3,15 / 2,70 − 1 = **+17%** de tráfico"),
    ], tone="orange", size=10.5)
    s.text(320, 278, "Bajar el precio un 10% exige un 17% más de visitas solo para mantener el beneficio", size=10.5, bold=True, color="orange")
    return s.render()


def calc_subsidiary():
    s = Svg(640, 300, "Beneficio frente a volumen de una filial nueva: una planta propia con 3 millones de costes fijos alcanza el punto muerto en 5.000 unidades, el "
                      "montaje por contrato con 1 millón lo alcanza en 2.500; las rectas se cruzan en 10.000 unidades.")
    X0, X1, Y0, Y1 = 60, 330, 250, 58
    qx = lambda q: X0 + q / 12000 * (X1 - X0)
    py = lambda v: Y0 - (v + 3.5) / 8 * (Y0 - Y1)
    s.line(X0 + 70, 22, X0 + 92, 22, color="blue", sw=2.4)
    s.text(X0 + 98, 26, "planta propia: 3 M€ fijos, 600 €/ud.", size=10, color="blue", bold=True, anchor="start")
    s.line(X0 + 70, 40, X0 + 92, 40, color="orange", sw=2.4)
    s.text(X0 + 98, 44, "contrato: 1 M€ fijos, 400 €/ud.", size=10, color="orange", bold=True, anchor="start")
    for v in (-3, 0, 3):
        s.line(X0, py(v), X1, py(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(X0 - 6, py(v) + 4, ("%+d" % v) if v else "0", size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.vtext(24, (Y0 + Y1) / 2, "beneficio (M€ al año)", size=10.5)
    s.line(qx(0), py(-3), qx(12000), py(4.2), color="blue", sw=2.2)
    s.line(qx(0), py(-1), qx(12000), py(3.8), color="orange", sw=2.2)
    for q, lab, sh in [(2500, "2.500", "12,5%"), (5000, "5.000", "25%"), (10000, "10.000", "50%")]:
        v = 0 if q < 10000 else 3
        s.line(qx(q), py(v) + 5, qx(q), Y0, color="fg", sw=1, dash="3 3")
        s.circle(qx(q), py(v), 4.5, tone="solid_dark" if q < 10000 else "solid_green")
        s.text(qx(q), Y0 + 14, lab, size=10, bold=True)
        s.text(qx(q), Y0 + 27, sh, size=9.5, color="muted")
    s.text(X0 - 6, Y0 + 27, "cuota", size=9.5, color="muted", anchor="end")
    s.text(qx(10000) - 8, py(3) - 12, "mismo beneficio: 3 M€", size=10, bold=True, color="green", anchor="end")
    s.text((X0 + X1) / 2, 294, "Unidades al año (mercado local: 20.000)", size=10.5, bold=True)
    _calc(s, 356, 26, 274, [
        ("Planta propia", "3 M€ / 600 € = **5.000 unidades**: 25% de cuota"),
        ("Montaje por contrato", "1 M€ / 400 € = **2.500 unidades**: 12,5%"),
        ("Dónde se cruzan las rectas", "600Q − 3 M = 400Q − 1 M → **Q = 10.000**"),
        ("Decisión", "contrato primero; planta propia desde **10.000**"),
    ], size=10.5)
    s.box(356, 196, 274, 62, "Los 200 € por unidad del montador convierten 2 M€ de coste fijo en coste variable: un GAO más bajo (5.3.1) mientras el volumen es incierto.",
          tone="grey", size=10)
    return s.render()


def calc_hotel():
    s = Svg(640, 284, "Cuenta de resultados de un hotel antes y después de una caída de las ventas del 12 por ciento: contribución 40, EBIT 8 y GAO 5; tras la caída el EBIT es de 3,2 millones, "
                      "un 60 por ciento menos.")
    s.text(150, 20, "Cuenta de resultados del hotel (M€)", size=11, bold=True)
    base, k = 236, 3.9
    for x, sales, var, lab in [(46, 50, 10, "antes\nventas 50"), (186, 44, 8.8, "ventas −12%\nventas 44")]:
        y = base
        ebit = sales - var - 32
        for v, t, f, st in [(var, "variable " + ("%g" % var).replace(".", ","), "orange_s", "orange"), (32, "fijo 32", "blue_s", "blue"),
                            (ebit, "EBIT " + ("%g" % ebit).replace(".", ","), "green", "green")]:
            h = v * k
            s.rect(x, y - h, 62, h, fill=f, stroke=st, rx=0, opacity=0.85 if f == "green" else None)
            s.text(x + 70, y - h / 2 + 4, t, size=10, bold=True, anchor="start", color="green" if f == "green" else "fg")
            y -= h
        s.text(x + 31, base + 14, lab, size=10, color="muted")
    _calc(s, 350, 26, 280, [
        ("Contribución y EBIT", "50 − 10 = 40; 40 − 32 = **8 M€** de EBIT"),
        ("Apalancamiento operativo", "GAO = 40 / 8 = **5**"),
        ("Las ventas caen un 12%", "el EBIT varía 5 × −12% = **−60%**"),
        ("Comprobación con la cuenta", "44 − 8,8 − 32 = **3,2 M€** (8 × 0,4)"),
        ("Colchón", "el EBIT llega a 0 si caen 1 / 5 = **20%**"),
    ], tone="blue")
    s.box(350, 230, 280, 40, "Por tanto: proteger el volumen y convertir parte de los costes fijos en variables", tone="green", size=10.5)
    return s.render()


def calc_dol_curve():
    s = Svg(640, 284, "GAO de la empresa A (costes variables del 30 por ciento de las ventas, costes fijos de 60) según sus ventas: 21 con ventas de 90, 7 con 100, 3,5 con 120 "
                      "y 2,3 con 150; se dispara cerca del punto muerto, en 85,7.")
    X0, X1, Y0, Y1 = 60, 340, 240, 40
    sx = lambda S: X0 + (S - 80) / 80 * (X1 - X0)
    dy = lambda d: Y0 - d / 24 * (Y0 - Y1)
    dol = lambda S: 0.7 * S / (0.7 * S - 60)
    for d in (0, 6, 12, 18, 24):
        s.line(X0, dy(d), X1, dy(d), color="light" if d else "muted", sw=1)
        s.text(X0 - 6, dy(d) + 4, "%d" % d, size=10, color="muted", anchor="end")
    s.line(X0, Y1, X0, Y0, color="muted")
    for S in (80, 100, 120, 140, 160):
        s.text(sx(S), Y0 + 14, "%d" % S, size=10, color="muted")
    s.text((X0 + X1) / 2, 274, "Ventas (M€)", size=10.5, bold=True)
    s.vtext(24, (Y0 + Y1) / 2, "GAO", size=10.5)
    be = 60 / 0.7
    s.line(sx(be), Y1, sx(be), Y0, color="red", sw=1.2, dash="4 3")
    s.text(sx(be) + 5, Y0 - 8, "punto muerto 85,7", size=10, color="red", bold=True, anchor="start")
    pts = [(sx(S / 10), dy(dol(S / 10))) for S in range(895, 1601, 5)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    for S, dx, ddy, anc in [(90, 8, 4, "start"), (100, 8, -6, "start"), (120, 6, -10, "start"), (150, 0, -12, "middle")]:
        x, y = sx(S), dy(dol(S))
        s.circle(x, y, 4, tone="solid_blue")
        s.text(x + dx, y + ddy, "%d: GAO %s" % (S, ("%.1f" % dol(S)).replace(".0", "").replace(".", ",")), size=10, bold=True, anchor=anc, color="blue")
    s.text(360, 22, "Empresa A: variables 30% de ventas, fijos 60", size=10.5, bold=True, anchor="start")
    hx = [(404, "Ventas"), (474, "Contrib."), (534, "EBIT"), (600, "GAO")]
    for x, t in hx:
        s.text(x, 46, t, size=10, color="muted", bold=True, anchor="end")
    for i, S in enumerate((90, 100, 120, 150)):
        y = 70 + i * 24
        if S == 100:
            s.rect(360, y - 16, 252, 22, fill="blue_s", stroke="blue", rx=4)
        c = 0.7 * S
        for (x, _), v in zip(hx, ("%d" % S, "%g" % c, "%g" % (c - 60), _d(dol(S), 1))):
            s.text(x, y, v, size=10.5, anchor="end", bold=x == 600)
    s.box(360, 172, 252, 76, "Misma empresa, mismos costes: cerca del punto muerto un 1% de variación de las ventas mueve el EBIT un 21%; muy por encima, "
                            "un 2,3%. Hay que decir siempre con qué nivel de ventas se calculó el GAO.", tone="grey", size=10)
    return s.render()


def calc_npv():
    s = Svg(640, 276, "VAN del proyecto de 10 millones de euros calculado a mano: flujos de caja, factores de descuento al 10 por ciento y valores de hoy; "
                      "después el VAN al 20 y al 25 por ciento y la TIR obtenida por interpolación.")
    xs = [200 + t * 82 for t in range(6)]
    s.text(20, 26, "Año", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in enumerate(xs):
        s.text(x, 26, "%d" % t, size=10.5, bold=True, color="muted")
    rows = [("Flujo de caja (M€)", ["−10", "3,0", "3,5", "4,0", "4,0", "4,0"], "fg", False),
            ("Factor 1 / 1,10 por año", [_d(1 / 1.1 ** t, 3) for t in range(6)], "muted", False),
            ("Valor hoy (M€)", [_m(c / 1.1 ** t, 2) for t, c in enumerate(CF)], "blue", True)]
    for i, (lab, vals, c, b) in enumerate(rows):
        y = 52 + i * 26
        s.line(14, y - 17, 626, y - 17, color="light", sw=1)
        s.text(20, y, lab, size=10.5, bold=True, anchor="start", color=c if c != "muted" else "fg")
        for x, v in zip(xs, vals):
            s.text(x, y, v, size=10.5, color=c, bold=b)
    s.line(14, 117, 626, 117, color="light", sw=1)
    _calc(s, 20, 134, 290, [
        ("Sumar los valores de hoy", "2,73 + 2,89 + 3,01 + 2,73 + 2,48 = **13,84**"),
        ("VAN al 10%", "13,84 − 10 = **+3,84 M€**: crea valor"),
        ("Plazo de recuperación", "−7; −3,5; +0,5 → 2 + 3,5 / 4 = **2,9 años**"),
    ], tone="blue", size=10.5)
    _calc(s, 336, 134, 294, [
        ("Probar tasas más altas", "VAN al 20% = **+0,78**; al 25% = **−0,36**"),
        ("Interpolar la TIR", "20% + 5% × 0,78 / 1,14 = **23,4%**"),
        ("Decidir", "TIR ≈ 23% (exacta 23,3%) > 10%: **aceptar**"),
    ], tone="green", size=10.5, start=4)
    return s.render()


def calc_payback_vs_npv():
    s = Svg(640, 272, "Caja acumulada de dos proyectos de 5 millones de euros: A se recupera en 1,7 años pero tiene un VAN de 0,2 millones; B se recupera en "
                      "2,7 años con un VAN de 3,7 millones.")
    xs = [64 + t * 52 for t in range(6)]
    cy = lambda v: 150 - v * 12
    A, B = [-5, -2, 1], [-5, -4, -2, 1, 4, 7]
    for v in (-5, 0, 5):
        s.line(48, cy(v), 330, cy(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(42, cy(v) + 4, ("%+d" % v) if v else "0", size=10, color="muted", anchor="end")
    s.vtext(18, 150, "caja acumulada (M€)", size=10.5)
    for t, x in enumerate(xs):
        s.text(x, 240, "año %d" % t, size=10, color="muted")
    for vals, c in [(B, "blue"), (A, "orange")]:
        pts = [(xs[t], cy(v)) for t, v in enumerate(vals)]
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color=c, sw=2.2)
        for x, y in pts:
            s.circle(x, y, 3.2, tone="solid_" + c)
    pa, pb = xs[1] + 52 * 2 / 3, xs[2] + 52 * 2 / 3
    s.circle(pa, cy(0), 4.5, tone="solid_dark")
    s.circle(pb, cy(0), 4.5, tone="solid_dark")
    s.text(pa - 6, cy(0) - 18, "A: se recupera\nen 1,7 años", size=10, bold=True, color="orange", anchor="end")
    s.text(pb + 8, cy(0) + 20, "B: se recupera en 2,7 años", size=10, bold=True, color="blue", anchor="start")
    s.text(xs[5] - 8, cy(7) - 2, "+7", size=10, bold=True, color="blue", anchor="end")
    s.text(xs[2], cy(1) - 9, "+1", size=10, bold=True, color="orange")
    s.legend(56, 22, [("solid_orange", "A: 3, 3"), ("solid_blue", "B: 1, 2, 3, 3, 3")], size=10)
    _calc(s, 356, 24, 274, [
        ("Plazo de recuperación", "A: 1 + 2 / 3 = **1,7**; B: 2 + 2 / 3 = **2,7 años**"),
        ("VAN de A al 10%", "2,73 + 2,48 − 5 = **0,2 M€**"),
        ("VAN de B al 10%", "0,91 + 1,65 + 2,25 + 2,05 + 1,86 − 5 = **3,7 M€**"),
        ("Decisión", "elegir **B**: unas 18 veces el valor de A"),
    ], tone="blue", size=10)
    for i, (lab, v, c) in enumerate([("A", 0.21, "orange"), ("B", 3.73, "blue")]):
        y = 200 + i * 26
        s.text(370, y + 13, lab, size=10.5, bold=True, anchor="end", color=c)
        s.rect(378, y, max(v * 44, 2), 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(378 + v * 44 + 5, y + 13, "VAN %s M€" % _d(v, 1), size=10, bold=True, anchor="start")
    return s.render()


def calc_ltv_levers():
    s = Svg(640, 300, "Ratio LTV / CAC de la suscripción de kits de comida con cuatro cambios: base 3,0; abandono que baja al 4 por ciento 3,75; precio un 10 por ciento más alto 3,5; "
                      "CAC que baja a 100 euros 3,6; y crecimiento comprado con descuentos 1,3.")
    s.text(20, 22, "Base: 30 € × 60% = 18 € de margen al mes; abandono 5%; CAC 120 €", size=10.5, bold=True, anchor="start")
    X, K = 384, 55
    s.text(X, 44, "LTV / CAC", size=10, color="muted", bold=True, anchor="start")
    rows = [("Base", "LTV = 18 / 0,05 = 360 €; 360 / 120", 18 / 0.05 / 120, "blue", "3,0"),
            ("Bajar el abandono del 5% al 4%", "LTV = 18 / 0,04 = 450 €; 450 / 120", 18 / 0.04 / 120, "green", "3,75"),
            ("Subir el precio un 10%", "margen 33 − 12 = 21 €; LTV 420 €; 420 / 120", 21 / 0.05 / 120, "green", "3,5"),
            ("Bajar el CAC a 100 €", "el LTV sigue en 360 €; 360 / 100", 18 / 0.05 / 100, "green", "3,6"),
            ("Crecer a base de descuentos", "CAC 200 €, abandono 7%: LTV 257 €; 257 / 200", 18 / 0.07 / 200, "red", "1,3")]
    for i, (lab, f, v, c, vt) in enumerate(rows):
        y = 54 + i * 44
        if i:
            s.line(14, y - 4, 626, y - 4, color="light", sw=1)
        s.text(20, y + 14, lab, size=10.5, bold=True, anchor="start", color=c)
        s.text(20, y + 30, f, size=10.5, anchor="start")
        s.rect(X, y + 8, v * K, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(X + v * K + 5, y + 22, vt, size=10.5, bold=True, anchor="start")
    tx = X + 3 * K
    s.line(tx, 50, tx, 272, color="fg", sw=1, dash="4 3")
    s.text(tx, 44, "umbral: 3", size=10, bold=True)
    s.text(320, 290, "Un punto menos de abandono supera a subir el precio un 10% y a un CAC un 17% más barato", size=10.5, bold=True, color="green")
    return s.render()


def calc_dupont_two():
    s = Svg(640, 272, "Dos minoristas con el mismo ROE del 15 por ciento: A con un margen del 4 por ciento, rotación de activos de 2,5 y apalancamiento de 1,5; B con un margen del 10 por ciento, "
                      "rotación de 0,75 y apalancamiento de 2,0.")
    panels = [(20, "Minorista A", [("Margen neto", "4%"), ("Rotación de activos", "2,5×"), ("Apalan-\ncamiento", "1,5×")], "4% × 2,5 × 1,5",
               "Margen estrecho, activos que rotan rápido, poca deuda: un modelo de liderazgo en costes (6.1.1)", "blue"),
              (336, "Minorista B", [("Margen neto", "10%"), ("Rotación de activos", "0,75×"), ("Apalan-\ncamiento", "2,0×")], "10% × 0,75 × 2,0",
               "Margen alto, activos que rotan despacio, más deuda: diferenciado, intensivo en activos, más arriesgado", "orange")]
    for px, name, facs, f, read, tone in panels:
        cx = px + 142
        s.text(cx, 20, name, size=11.5, bold=True)
        s.box(cx - 75, 30, 150, 44, f, title="ROE 15%", tone="solid_blue", size=10.5, title_size=12)
        for j, (t, v) in enumerate(facs):
            bx = px + j * 101
            s.line(cx, 74, bx + 41, 104, color="muted")
            s.box(bx, 104, 82, 58, v, title=t, tone="blue", size=12, title_size=10, pad=4, bold=True)
            if j:
                s.text(bx - 9.5, 138, "×", size=13, bold=True)
        s.box(px, 178, 284, 52, read, tone=tone, size=10.5)
    s.text(320, 258, "Mismo ROE, estrategias y riesgos distintos: DuPont muestra qué palanca sostiene la rentabilidad", size=10.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="El árbol de rentabilidad",
        lead="Dividir el beneficio en ingresos y costes, y los ingresos en clientes, frecuencia y ticket, hasta que una hoja explique el cambio.",
        mini=mini_profit_tree(),
        gl="Beneficio = clientes × frecuencia × ticket − costes fijos − variables; hay que seguir la rama que se movió.",
        steps=[dict(
            id="u5-profit-tree",
            title="¿Adónde fue el beneficio? Bajando por el árbol de Café Brisa",
            kp="El <b>árbol de rentabilidad</b> divide el beneficio en <b>ingresos</b> y <b>costes</b>; los ingresos en <b>número de clientes × "
               "frecuencia de compra × gasto por compra</b>; los costes en <b>fijos</b> (alquiler, sueldos, seguros, amortización) y <b>variables</b> "
               "(materiales, envases, distribución, comisiones, energía). Cada nodo se compara con el año anterior, el plan o un rival, y se sigue la "
               "rama que se movió hasta que un solo factor explique el cambio.",
            fig=fig_profit_tree(),
            ft="El árbol de rentabilidad de Café Brisa: una hoja explica la caída",
            side=["Se lee de izquierda a derecha: el beneficio se divide en ingresos y costes, y después en hojas. Solo se movió la hoja roja, así que la búsqueda acaba ahí.",
                  "Las palancas de cada hoja, a la derecha, se convierten en la recomendación; la plantilla de un caso de rentabilidad está en 12.3.1.",
                  "Menos clientes apunta a las cinco fuerzas (3.3.1); costes más altos, a la cadena de valor (4.2.1)."],
            figs=[dict(t="El cálculo: el beneficio de Café Brisa, línea a línea", fig=calc_profit_tree(),
                       cap="Café Brisa en miles de €: visitas, ingresos, costes variables y fijos de los dos años; el puente compensa los ingresos perdidos "
                           "con el coste variable ahorrado.",
                       side=["Se trabaja en una sola unidad (miles de €) con una columna por año; la columna de variación muestra qué línea se movió.",
                             "Ingresos perdidos menos coste variable ahorrado = visitas perdidas × contribución: la lógica del punto muerto de 5.2.1.",
                             "Se acaba con la palanca valorada en euros: una visita más por cliente al año recupera la mitad de la pérdida."]),
                  dict(t="Se movieron dos hojas: el puente de beneficio de los gimnasios", fig=calc_gym_bridge(),
                       cap="Una cadena de gimnasios ficticia: menos socios y costes fijos más altos, cada efecto valorado por separado, suman la caída de 1,24 M€.",
                       side=["Cuando se mueven dos hojas, se valora cada una y se da su peso en la caída: socios 68%, costes fijos 32%.",
                             "La pérdida de socios es un problema de clientes: hay que buscar un rival nuevo o un sustitutivo con las cinco fuerzas (3.3.1).",
                             "Cálculo completo en los ejemplos resueltos de esta unidad (5.7.1), caso 1."])],
            cap="Café Brisa, una cadena ficticia de 40 cafeterías, 2025 → 2026. El beneficio cayó 1,6 M€; clientes, ticket y costes fijos no se movieron, "
                "las visitas por cliente sí. Derecha: las palancas que tu marco recoge para cada hoja.",
            how=[
                "Se empieza por «el beneficio cayó»: ¿son los ingresos o los costes? Los ingresos de Café Brisa cayeron de 29,3 M€ (250.000 × 26 × 4,50 €) "
                "a 27,0 M€ (250.000 × 24 × 4,50 €), mientras que los costes solo bajaron de 25,7 M€ a 25,0 M€, así que el problema son los ingresos. "
                "Dentro de los ingresos, clientes y ticket están planos; las visitas por cliente cayeron de 26 a 24 al año. Son 0,5 millones de visitas "
                "perdidas, cada una con una contribución de 4,50 € − 1,35 € = 3,15 €: 0,5 M × 3,15 € = 1,6 M€, toda la caída (3,6 M€ → 2,0 M€).",
                "Después se pregunta por qué se movió la hoja y se toman las palancas de tu marco. La frecuencia depende de la fidelidad y el hábito: un "
                "programa de fidelización que terminó, un rival que abrió al lado, un formato que ya no encaja. Palancas: un programa de fidelización o "
                "de suscripción, productos de temporada, una oferta de mañana y de tarde. Cada hoja tiene las suyas: clientes (nuevos segmentos, canales, "
                "más tiendas, conversión), ticket (venta cruzada, venta adicional, packs, premium), coste variable (compras, mermas, envases), coste fijo "
                "(alquiler, plantilla ajustada al tráfico).",
                "En el examen, el árbol es la estructura de una respuesta de rentabilidad (la unidad 12 tiene la plantilla): decir qué rama se movió, "
                "con cifras; explicar por qué con evidencia del caso; recomendar la palanca con su valor. «Recuperar una visita por cliente al año añade "
                "250.000 × 3,15 € = 0,8 M€ de beneficio: la mitad de lo perdido.» También apunta a la herramienta del curso: menos clientes lleva a las "
                "cinco fuerzas (un rival nuevo); costes fijos más altos, a la cadena de valor (4.2.1).",
            ],
            trap="El árbol debe ser MECE (mutuamente excluyente y colectivamente exhaustivo): precio y ticket no son ramas separadas si el ticket ya "
                 "incluye el precio, y «marketing» es una palanca, no un factor. Mezclar niveles cuenta dos veces el mismo efecto.",
            more='<div class="tbl"><table><thead><tr><th>Hoja</th><th>Causa típica en un caso</th><th>Palanca</th><th>Herramienta del curso</th></tr></thead><tbody>'
                 "<tr><td>Clientes</td><td>Rival nuevo, sustitutivo, canal perdido</td><td>Nuevos segmentos, canales, tiendas, conversión</td><td>Cinco fuerzas, Ansoff</td></tr>"
                 "<tr><td>Frecuencia</td><td>Pérdida de fidelidad, estacionalidad, cambio de hábitos</td><td>Programa de fidelización, suscripción, gama de temporada</td><td>Propuesta de valor, lienzo del modelo de negocio</td></tr>"
                 "<tr><td>Ticket</td><td>Presión en precios, mezcla que se desplaza a productos baratos</td><td>Venta adicional, venta cruzada, packs, premium</td><td>Estrategias genéricas, Bowman</td></tr>"
                 "<tr><td>Coste variable</td><td>Precio de los insumos, mermas, logística</td><td>Compras, lean, envases, rutas</td><td>Cadena de valor, poder de los proveedores</td></tr>"
                 "<tr><td>Coste fijo</td><td>Capacidad nueva, gastos de estructura, alquiler</td><td>Renegociar, compartir servicios, cerrar o subarrendar</td><td>Cadena de valor, reestructuración</td></tr>"
                 "</tbody></table></div>",
            sm=["Beneficio = clientes × frecuencia × ticket − fijos − variables; cada nodo se compara con el año anterior o el plan.",
                "Café Brisa: visitas 26 → 24 × 250.000 clientes × 3,15 € de contribución = −1,6 M€.",
                "Se acaba con la palanca y su valor en euros."],
            rule="Seguir la rama que se movió, hasta un solo factor, y poner precio a la solución.",
        )],
    ),
    dict(
        title="Costes fijos y variables, punto muerto",
        lead="Contribución por unidad, costes fijos y el volumen que los cubre: la primera prueba de cualquier plan, tienda o cambio de precio.",
        mini=mini_breakeven(),
        gl="Punto muerto = costes fijos / (precio − coste variable); se compara con el volumen previsto: eso es el margen de seguridad.",
        steps=[dict(
            id="u5-breakeven",
            title="El punto muerto de una tienda nueva",
            kp="Los costes son <b>fijos</b> (no cambian con el volumen a corto plazo) o <b>variables</b> (suben con cada unidad). Cada unidad vendida "
               "aporta un <b>margen de contribución</b> = precio − coste variable, que primero cubre los costes fijos y después se convierte en "
               "beneficio. El <b>punto muerto</b> (umbral de rentabilidad) es el volumen con el que los ingresos igualan el coste total: costes fijos ÷ "
               "contribución unitaria. El <b>margen de seguridad</b> es cuánto queda el volumen previsto por encima de él.",
            fig=fig_breakeven(),
            ft="Gráfico del punto muerto: donde los ingresos alcanzan al coste total",
            side=["Los ingresos (verde) empiezan en cero; el coste total (rojo), en los costes fijos. Se cruzan en el punto muerto: 365 visitas al día.",
                  "A la derecha del cruce cada visita añade 3,15 € de beneficio; la distancia hasta las 450 previstas es el margen de seguridad.",
                  "La misma lógica de la contribución explica por qué las guerras de precios hacen daño en sectores con costes fijos altos (3.3.1, 5.3.1)."],
            figs=[dict(t="El cálculo: qué le hace al punto muerto bajar el precio un 10%", fig=calc_price_cut(),
                       cap="La tienda nueva a 4,05 € en lugar de 4,50 €: el coste variable se mantiene, la contribución se reduce y todos los objetivos de volumen suben un 17%.",
                       side=["Una bajada de precio reduce la contribución, así que todos los objetivos de volumen suben en la misma proporción: 3,15 / 2,70 = 1,17.",
                             "Se usa cuando un caso propone igualar el descuento de un rival: hay que preguntar si el tráfico puede crecer de verdad un 17%.",
                             "Es la aritmética detrás de la trampa del liderazgo en costes y de las rutas de precio de Bowman (6.3.1, 6.4.1)."]),
                  dict(t="El cálculo: ¿planta propia o montaje por contrato?", fig=calc_subsidiary(),
                       cap="Una filial nueva en un mercado de 20.000 unidades (cifras ilustrativas): el montaje por contrato alcanza el punto muerto con la mitad "
                           "de volumen; la planta propia solo gana por encima de 10.000 unidades.",
                       side=["Dos estructuras de costes, dos puntos muertos: el montaje por contrato necesita la mitad del volumen que la planta propia.",
                             "El punto muerto se compara con el mercado: una cuota del 25% partiendo de cero es mucho pedir para un nuevo entrante.",
                             "Enlaza con los modos de entrada (9.3.1) y con fabricar o comprar (7.2.1): los costes fijos son una apuesta por el volumen."])],
            cap="Una tienda nueva de Café Brisa: 420.000 € de costes fijos al año, un ticket de 4,50 € y 1,35 € de coste variable por visita. Ingresos y "
                "coste total se cruzan en 365 visitas al día (600.000 € al año); con las 450 previstas la tienda gana 97.000 €.",
            how=[
                "Se calcula en tres líneas. Contribución = 4,50 − 1,35 = 3,15 € por visita (70% del ticket). Punto muerto = 420.000 / 3,15 = 133.333 "
                "visitas al año, 365 al día. Punto muerto en ingresos = 420.000 / 0,70 = 600.000 €. Un tráfico previsto de 450 al día = 164.250 visitas, "
                "así que beneficio = (164.250 − 133.333) × 3,15 = 97.000 € y margen de seguridad = (450 − 365) / 450 = 19%.",
                "Sirve para probar un movimiento de precio. Una bajada del 10% a 4,05 € reduce la contribución a 2,70 € y sube el punto muerto a "
                "420.000 / 2,70 = 155.556 visitas (426 al día, +17%). La bajada solo compensa si el tráfico sube más de 3,15 / 2,70 − 1 = 17%. Es la "
                "cifra detrás de «las guerras de precios destruyen margen» en las cinco fuerzas y detrás de la trampa del liderazgo en costes (unidad 6).",
                "En un caso, el punto muerto responde a «¿es realista el plan?»: se compara el volumen de punto muerto con el mercado o con el plan. "
                "Ejemplo: una filial nueva con 3 M€ de costes fijos cuyas unidades aportan 600 € cada una debe vender 3.000.000 / 600 = 5.000 unidades al "
                "año para cubrir costes; si todo el mercado local son 20.000 unidades, necesita un 25% de cuota en un mercado donde parte de cero. Por "
                "tanto, debe cambiar el modo de entrada (unidad 9) o la base de costes: un distribuidor o el montaje por contrato convierten costes "
                "fijos en variables.",
            ],
            trap="Los costes fijos solo son fijos dentro de un rango y de un periodo: un segundo turno, una tienda nueva o una planta nueva son un escalón "
                 "en los costes fijos. Y la amortización se deja fuera cuando se calcula un punto muerto de caja.",
            sm=["Contribución = precio − coste variable; punto muerto = costes fijos / contribución; en ingresos, costes fijos / ratio de contribución.",
                "Margen de seguridad = (previsto − punto muerto) / previsto: Café Brisa, 19%.",
                "Una bajada de precio exige que el volumen crezca contribución antigua / contribución nueva − 1 solo para quedarse igual (+17% con una bajada del 10%)."],
            rule="Punto muerto = fijos / (precio − variable), siempre frente al volumen realista.",
        )],
    ),
    dict(
        title="Apalancamiento operativo",
        lead="La mezcla de costes fijos y variables decide con qué violencia reacciona el beneficio cuando se mueven las ventas.",
        mini=mini_dol(),
        gl="GAO = contribución / EBIT: con un GAO de 7, una caída del 10% de las ventas recorta el EBIT un 70%.",
        steps=[dict(
            id="u5-dol",
            title="Mismas ventas, mismo beneficio, distinto riesgo",
            kp="El <b>grado de apalancamiento operativo</b> (GAO; DOL en inglés) = <b>margen de contribución / EBIT</b> = variación en % del EBIT / "
               "variación en % de las ventas. Un negocio con costes fijos altos y variables bajos (aerolínea, hotel, acero, telecomunicaciones, "
               "software) tiene un GAO alto: el beneficio se dispara cuando suben las ventas y se hunde cuando bajan. Su inverso, EBIT / contribución, "
               "es cuánto pueden caer las ventas antes de que el EBIT llegue a cero.",
            fig=fig_dol(),
            ft="Dos estructuras de costes, mismo beneficio, distinto riesgo",
            side=["Izquierda: mismas ventas y EBIT, distinta mezcla de costes. Derecha: la recta azul, más inclinada, es la empresa con más fijos, GAO 7.",
                  "El punto rojo marca dónde el EBIT llega a cero: tras una caída de 1 / GAO, un 14% en A y un 33% en B.",
                  "Los sectores con GAO alto (aerolíneas, 11.1.1) empujan el volumen con la gestión de ingresos y temen las recesiones."],
            figs=[dict(t="El cálculo: una caída de las ventas del 12% en un hotel", fig=calc_hotel(),
                       cap="Un hotel con 50 M€ de ventas y 32 M€ de costes fijos (ejemplo resuelto 3): un GAO de 5 convierte una caída de las ventas del 12% en una caída del EBIT del 60%.",
                       side=["Se calcula el GAO con la cuenta de resultados, se aplica a la variación de las ventas y se comprueba con la nueva cuenta: ambas dan 3,2 M€.",
                             "1 / GAO es el colchón: este hotel puede perder un 20% de sus ventas antes de que el EBIT sea negativo.",
                             "La recomendación sale de la cifra: proteger el volumen, hacer variables los costes (externalización, plantilla flexible)."]),
                  dict(t="El GAO cambia con la distancia al punto muerto", fig=calc_dol_curve(),
                       cap="La empresa A de la figura principal con cuatro niveles de ventas: la misma estructura de costes da un GAO de 21 justo por encima del punto muerto y de 2,3 muy por encima.",
                       side=["El GAO es un punto de esta curva, no una constante: se dispara cerca del punto muerto y baja hacia 1 muy por encima.",
                             "Justo por encima del punto muerto (ventas de 90) cada 1% de las ventas mueve el EBIT un 21%: la posición más frágil.",
                             "El mismo mensaje que el margen de seguridad (5.2.1): cuanto más cerca del punto muerto, más riesgo."])],
            cap="Dos empresas con 100 M€ de ventas y 10 M€ de EBIT. A (más costes fijos) tiene un GAO de 7; B (más costes variables), un GAO de 3. Derecha: "
                "el EBIT cuando las ventas varían ±20%; el EBIT de A llega a cero tras una caída de las ventas del 14%, el de B solo tras una del 33%.",
            how=[
                "Se calcula con una cuenta de resultados dividida en costes fijos y variables. A: ventas 100, variables 30, fijos 60 → contribución 70, "
                "EBIT 10, GAO = 70 / 10 = 7. B: variables 70, fijos 20 → contribución 30, EBIT 10, GAO = 3. Ventas +10% → EBIT de A +70% (hasta 17), de B "
                "+30% (hasta 13). Ventas −10% → el EBIT de A baja a 3 y el de B a 7. A pierde dinero si las ventas caen más de 1 / 7 = 14%; B aguanta una "
                "caída de 1 / 3 = 33%.",
                "Se lee como estrategia. Un GAO alto premia el volumen: llenar el avión, el hotel, la planta; por eso tienen sentido la gestión de "
                "ingresos (yield management), los programas de fidelización y la fijación agresiva del precio del último asiento. También explica las "
                "guerras de precios en sectores con costes fijos altos y capacidad ociosa (la rivalidad de las cinco fuerzas). Tu ficha sectorial sitúa "
                "a las aerolíneas en torno a un 70% de costes fijos: un «apalancamiento operativo muy alto» es a la vez una barrera de entrada y su "
                "punto débil en una recesión.",
                "Se usa en recomendaciones sobre la estructura de costes. Convertir costes fijos en variables (externalizar, franquiciar, arrendar, "
                "pagar parte de la fuerza de ventas a comisión) baja el GAO y el riesgo a cambio de un potencial de subida menor. Respuesta de "
                "ejemplo: «las filiales de Termoibérica pierden dinero con volúmenes pequeños; antes de añadir costes fijos (su propia planta en "
                "México) debería mantener los costes variables (montaje por contrato) hasta que el volumen quede con holgura por encima del punto muerto».",
            ],
            trap="El GAO no es una propiedad fija de la empresa: depende de lo cerca que esté del punto muerto. Cerca del punto muerto el EBIT es "
                 "minúsculo y el GAO se dispara; la misma empresa muy por encima del punto muerto tiene un GAO bajo. Hay que decir siempre con qué "
                 "nivel de ventas se calculó.",
            sm=["GAO = contribución / EBIT = %ΔEBIT / %Δventas.",
                "Costes fijos altos → GAO alto → estrategia de volumen, guerras de precios, grandes pérdidas en una recesión; el EBIT llega a cero tras una caída de 1 / GAO.",
                "Para bajar el riesgo, convertir costes fijos en variables (externalización, franquicia, arrendamiento)."],
            rule="GAO = contribución / EBIT; un GAO alto significa llenar la capacidad y temer la recesión.",
        )],
    ),
    dict(
        title="Plazo de recuperación, VAN y TIR",
        lead="Tres formas de juzgar una inversión: lo rápido que vuelve el dinero, cuánto valor crea y qué rentabilidad obtiene.",
        mini=mini_npv(),
        gl="Un VAN positivo al coste de capital crea valor; la TIR es la tasa que hace cero el VAN; el payback mide riesgo, no valor.",
        steps=[dict(
            id="u5-npv",
            title="Juzgar una inversión de 10 M€",
            kp="El <b>plazo de recuperación</b> (payback) es el tiempo hasta que los flujos de caja acumulados devuelven la inversión. El <b>VAN</b> "
               "(valor actual neto) descuenta el flujo de caja de cada año al coste de capital r: VAN = Σ FC<sub>t</sub> / (1 + r)<sup>t</sup> − "
               "I<sub>0</sub>; un VAN positivo crea valor. La <b>TIR</b> (tasa interna de rentabilidad) es la tasa de descuento que hace cero el VAN; "
               "el proyecto se acepta si la TIR supera el coste de capital.",
            fig=fig_npv(),
            ft="Plazo de recuperación, VAN y TIR de una inversión de 10 M€",
            side=["Izquierda: las barras oscuras son la caja y las claras su valor hoy al 10%; la línea naranja es la caja acumulada, que cruza el cero a los 2,9 años.",
                  "Derecha: el VAN baja al subir la tasa de descuento; donde cruza el cero está la TIR, en torno al 23%.",
                  "Un país más arriesgado implica una tasa más alta (CAGE, 9.4.1): al 14% el VAN sigue siendo de 2,5 M€."],
            figs=[dict(t="El cálculo: el VAN a mano y la TIR por tanteo", fig=calc_npv(),
                       cap="El mismo proyecto de 10 M€ resuelto como en el examen: factores de descuento, valores de hoy, VAN, plazo de recuperación y la TIR, que está entre el 20% y el 25%.",
                       side=["Se descuenta cada año con 1 / 1,1 elevado a t, se suman los valores y se resta la inversión: eso es el VAN.",
                             "La TIR a mano: se busca una tasa con VAN positivo y otra con VAN negativo, y se interpola entre ellas.",
                             "El plazo de recuperación usa la caja tal como llega; el VAN y la TIR usan el valor temporal del dinero."]),
                  dict(t="Menor plazo de recuperación, menos valor: proyectos A y B", fig=calc_payback_vs_npv(),
                       cap="Dos proyectos de 5 M€ (ejemplo resuelto 4): A se recupera antes pero se acaba en el año 2; B se recupera más tarde y crea unas 18 veces más valor.",
                       side=["A es más rápido pero termina en el año 2; B sigue pagando. El plazo de recuperación ignora todo lo que llega después.",
                             "Se elige por VAN; el plazo de recuperación solo se cita como señal de riesgo (falta de caja, un mercado muy incierto).",
                             "Una prima en una fusión o adquisición se juzga igual: el VAN de las sinergias frente al precio (7.5.1)."])],
            cap="Una inversión de 10 M€ con flujos de caja de 3 M€, 3,5 M€ y después 4 M€ al año, cinco años en total. Izquierda: cada flujo de caja, su "
                "valor hoy al 10% y la caja acumulada (recuperación en 2,9 años). Derecha: el VAN frente a la tasa de descuento: 3,8 M€ al 10%, cero en una TIR de en torno al 23%.",
            how=[
                "Plazo de recuperación: la caja acumulada es −7; −3,5 y +0,5 al cabo de uno, dos y tres años, así que el plazo = 2 + 3,5 / 4 = 2,9 años. "
                "VAN al 10%: 3 / 1,1 + 3,5 / 1,1² + 4 / 1,1³ + 4 / 1,1⁴ + 4 / 1,1⁵ = 2,73 + 2,89 + 3,01 + 2,73 + 2,48 = 13,84, así que VAN = 13,84 − 10 = "
                "3,8 M€. TIR ≈ 23%, muy por encima del coste de capital del 10%.",
                "La tasa de descuento recoge el riesgo. El mismo proyecto en un país más arriesgado, descontado al 14%, sigue teniendo un VAN de 2,5 M€. "
                "Al 10%, los flujos de caja pueden caer un 3,84 / 13,84 = 28% antes de que el VAN sea negativo: esa sensibilidad es lo que un consejo "
                "quiere oír, junto con el supuesto del que depende («necesita un 25% de cuota en el año 2»).",
                "En el examen, el VAN responde a «¿merece la pena la inversión?», y hay que añadir lo que las cifras no recogen: las opciones que abre "
                "(una primera planta en una región), los riesgos que añade (un socio, una integración como la compra de Climas del Norte por 11 M€ de "
                "Termoibérica) y qué pasa si no se invierte (los rivales se quedan el mercado). El plazo de recuperación es útil para la rapidez y el "
                "riesgo en mercados inciertos, pero ignora todo lo que llega después del año de recuperación y el valor temporal del dinero.",
            ],
            trap="No hay que elegir el proyecto con el plazo de recuperación más corto cuando los VAN son distintos: un proyecto que se recupera en 1,7 "
                 "años con un VAN de 0,2 M€ pierde frente a otro que se recupera en 2,7 años con un VAN de 3,7 M€ (ver los ejemplos resueltos). Y se "
                 "descuentan flujos de caja, no beneficios contables.",
            more='<div class="tbl"><table><thead><tr><th>Año</th><th class="num">0</th><th class="num">1</th><th class="num">2</th><th class="num">3</th>'
                 '<th class="num">4</th><th class="num">5</th></tr></thead><tbody>'
                 '<tr><td>Flujo de caja (M€)</td><td class="num">−10</td><td class="num">3,0</td><td class="num">3,5</td><td class="num">4,0</td><td class="num">4,0</td><td class="num">4,0</td></tr>'
                 '<tr><td>Factor de descuento al 10%</td><td class="num">1,000</td><td class="num">0,909</td><td class="num">0,826</td><td class="num">0,751</td><td class="num">0,683</td><td class="num">0,621</td></tr>'
                 '<tr><td>Valor hoy (M€)</td><td class="num">−10</td><td class="num">2,73</td><td class="num">2,89</td><td class="num">3,01</td><td class="num">2,73</td><td class="num">2,48</td></tr>'
                 '<tr><td>Caja acumulada (M€)</td><td class="num">−10</td><td class="num">−7,0</td><td class="num">−3,5</td><td class="num">0,5</td><td class="num">4,5</td><td class="num">8,5</td></tr>'
                 "</tbody></table></div>",
            sm=["Plazo de recuperación = años hasta que la caja acumulada es positiva (2,9 años); ignora el valor temporal del dinero y los años posteriores.",
                "VAN = Σ FC / (1 + r)<sup>t</sup> − inversión: 3,8 M€ al 10%, 2,5 M€ al 14%; si es positivo, crea valor.",
                "TIR ≈ 23% frente a un coste de capital del 10%; hay que añadir las opciones estratégicas y los riesgos que las cifras no recogen."],
            rule="Decide un VAN positivo a la tasa de descuento adecuada; el plazo de recuperación y la TIR añaden rapidez y rentabilidad.",
        )],
    ),
    dict(
        title="Economía unitaria: CAC, LTV y abandono",
        lead="En los negocios de suscripción, plataforma y online el beneficio se decide cliente a cliente: lo que cuesta captar uno y lo que aporta antes de irse.",
        mini=mini_unit_economics(),
        gl="LTV = margen mensual / abandono; LTV / CAC por encima de 3 y el CAC recuperado en menos de un año son los listones habituales.",
        steps=[dict(
            id="u5-unit-economics",
            title="Una caja por suscripción: ¿el crecimiento crea valor?",
            kp="El <b>coste de adquisición de cliente (CAC)</b> = gasto de marketing y ventas / clientes nuevos captados. La <b>tasa de abandono</b> "
               "(churn) = porcentaje de clientes que se pierden en cada periodo; la vida media es 1 / abandono. El <b>valor del ciclo de vida del "
               "cliente (LTV)</b> = margen por cliente y periodo × vida media = margen mensual / abandono mensual. El crecimiento solo crea valor si "
               "el <b>LTV / CAC</b> está claramente por encima de 1 (el listón habitual es 3) y el CAC se recupera deprisa.",
            fig=fig_unit_economics(),
            ft="Una cohorte de suscriptores y la prueba LTV / CAC",
            side=["Izquierda: una cohorte que pierde un 5% al mes; el área sombreada es la vida media, 1 / abandono = 20 meses.",
                  "Derecha: margen mensual × vida = LTV; se compara con el CAC y el objetivo es un ratio por encima de 3 y una recuperación en menos de un año.",
                  "Los modelos de suscripción como el de Netflix están en 8.2.1; la retención es su principal palanca."],
            figs=[dict(t="El cálculo: ¿qué palanca sube más el LTV / CAC?", fig=calc_ltv_levers(),
                       cap="La suscripción de kits de comida cambiando un dato cada vez; la línea discontinua es el listón habitual de 3.",
                       side=["Se cambia un dato cada vez y se recalcula el ratio: la barra más larga es la palanca que hay que recomendar.",
                             "El abandono está en el denominador del LTV, así que un punto menos de abandono añade un 25% al valor de un cliente.",
                             "El crecimiento a base de descuentos sube a la vez el CAC y el abandono: el ratio cae a 1,3, por debajo del listón."])],
            cap="Una suscripción ficticia de kits de comida: 30 € al mes, 60% de margen bruto, 5% de abandono mensual y 120 € para captar un cliente. "
                "Izquierda: una cohorte de 1.000 baja a 540 al cabo de un año; el área bajo la curva son 20 meses de vida media. Derecha: LTV de 360 € frente a un CAC de 120 €.",
            how=[
                "Cálculo: margen mensual = 30 × 60% = 18 €. Vida media = 1 / 5% = 20 meses. LTV = 18 × 20 = 360 €. LTV / CAC = 360 / 120 = 3,0. "
                "Recuperación del CAC = 120 / 18 = 6,7 meses: el negocio gana dinero con cada cliente, pero solo a partir del séptimo mes.",
                "Después se busca la palanca con más efecto. Bajar el abandono del 5% al 4% alarga la vida a 25 meses y sube el LTV a 450 € (+25%). "
                "Subir el precio un 10% sin más abandono sube el margen mensual a 33 − 12 = 21 € (el coste variable de 12 € se mantiene) y el LTV a "
                "420 € (+17%). Bajar el CAC a 100 € sube el ratio a 3,6 pero deja el LTV igual. El abandono suele ser la palanca más barata: la "
                "bienvenida del cliente (onboarding), la opción de pausar, un producto mejor.",
                "En un caso, la economía unitaria enlaza con los modelos de negocio digitales del curso (unidad 8): Netflix vive de las suscripciones, "
                "así que la retención decide cuánto vale cada suscriptor; una plataforma de reparto como Glovo vive del margen por pedido después de "
                "pagar al repartidor. Respuesta de ejemplo: «el crecimiento comprado con descuentos sube el CAC y trae clientes que se van deprisa: con "
                "un CAC de 200 € y un abandono del 7%, LTV = 18 / 0,07 = 257 € y LTV / CAC = 1,3, así que cada cliente nuevo apenas se paga a sí mismo; "
                "hay que frenar el marketing y arreglar primero la retención».",
            ],
            trap="En el LTV va el margen, no los ingresos: 30 € × 20 meses = 600 € sobrevalora en dos tercios lo que vale un cliente. Y el CAC debe "
                 "incluir todo el gasto de captación (descuentos, personal de ventas, campañas de descarga de la app), no solo la publicidad.",
            sm=["CAC = gasto de captación / clientes nuevos; vida = 1 / abandono; LTV = margen mensual / abandono.",
                "Kits de comida: LTV 360 €, CAC 120 €, ratio 3,0, recuperación en 6,7 meses; bajar el abandono del 5% al 4% sube el LTV un 25%.",
                "Por debajo de un ratio de 3, hay que arreglar la retención o el coste de captación antes de escalar el marketing."],
            rule="LTV = margen mensual / abandono; crecer solo mientras el LTV / CAC siga por encima de 3.",
        )],
    ),
    dict(
        title="Márgenes, rentabilidades y los KPI de los anexos",
        lead="Leer la cuenta de resultados de los ingresos al beneficio neto, las rentabilidades que dicen si el capital se usa bien y el OEE en la planta.",
        mini=mini_kpis(),
        gl="Bruto → EBITDA → EBIT → margen neto; ROE = margen neto × rotación de activos × apalancamiento; OEE = D × R × C.",
        steps=[dict(
            id="u5-kpis",
            title="De la cuenta de resultados al ROE, y el OEE en la planta",
            kp="La cuenta de resultados se estrecha desde los ingresos hasta el <b>margen bruto</b> (después del coste de las ventas), el <b>EBITDA</b> "
               "(después de los gastos operativos, antes de amortizaciones), el <b>EBIT</b> (resultado de explotación) y el <b>beneficio neto</b>; cada "
               "uno sobre los ingresos es un margen. Las rentabilidades comparan el beneficio con el capital: <b>ROA</b> (rentabilidad económica) = "
               "beneficio / activos, <b>ROE</b> (rentabilidad financiera) = beneficio neto / fondos propios, y el <b>ROI</b> de un proyecto = (ganancia "
               "− coste) / coste. En operaciones, el <b>OEE</b> (eficiencia global de los equipos) = disponibilidad × rendimiento × calidad.",
            fig=fig_kpis(),
            ft="De los ingresos al beneficio neto, y el ROE descompuesto con DuPont",
            side=["Izquierda: cada barra azul es un subtotal y el % verde de debajo es ese subtotal sobre los ingresos; las barras rojas son los costes que se restan.",
                  "Derecha: DuPont descompone el ROE en margen × rotación de activos × apalancamiento; el ROA deja fuera el apalancamiento.",
                  "Cada escalón de margen se compara con un rival (benchmarking, 4.4.1) para encontrar dónde se abre la brecha."],
            cap="Un fabricante ficticio con 500 M€ de ventas: la cuenta de resultados en cascada con cada margen, y un ROE del 15% descompuesto con DuPont en margen neto, "
                "rotación de activos y apalancamiento.",
            fig2=fig2_kpis(),
            ft2="OEE: adónde va la producción de una línea",
            side2=["Cada barra se queda con lo que sobrevive a una pérdida: disponibilidad, después rendimiento, después calidad. El OEE es su producto.",
                   "Capacidad oculta: subir el OEE del 73% al 80% añade un 9% de producción sin una línea nueva (12.6.1)."],
            figs=[dict(t="Mismo ROE, dos modelos de negocio: DuPont lado a lado", fig=calc_dupont_two(),
                       cap="Dos minoristas con un ROE del 15% (ejemplo resuelto 6): uno lo consigue con la rotación de activos y el otro con margen y deuda.",
                       side=["Mismo ROE: hay que leer los tres factores. A lo consigue con rotación; B, con margen y más deuda.",
                             "La rentabilidad apoyada en la rotación encaja con el liderazgo en costes; la apoyada en el margen, con la diferenciación (6.1.1).",
                             "Más apalancamiento sube a la vez el ROE y el riesgo: hay que decirlo al comparar los dos."])],
            cap2="OEE de una línea de producción: 90% de disponibilidad × 85% de rendimiento × 96% de calidad = un 73,4% de la producción teórica sale "
                 "como unidades buenas. Cada pérdida es una palanca que conviene accionar antes de comprar capacidad nueva.",
            how=[
                "Los márgenes se leen como una escalera: un margen bruto del 40% (200 / 500) refleja el precio y el coste de producción; el margen EBITDA "
                "del 15% (75 / 500) añade los gastos generales y comerciales; el margen EBIT del 10% llega después de 25 M€ de amortización; el margen neto "
                "del 6%, después de intereses e impuestos. Comparar cada escalón con un rival muestra dónde está la brecha: el mismo margen bruto con un "
                "margen EBITDA más bajo apunta a los gastos generales, no a la fábrica.",
                "El ROE dice si el capital de los accionistas se usa bien, y DuPont dice por qué: ROE = margen neto × rotación de activos × "
                "apalancamiento = 6% × (500 / 400) × (400 / 200) = 6% × 1,25 × 2,0 = 15%. Una empresa sube el ROE ganando más por cada euro de ventas "
                "(diferenciación), rotando más deprisa sus activos (poco stock, un modelo ligero en activos) o endeudándose más (más riesgo). ROA = "
                "30 / 400 = 7,5%.",
                "El OEE es el KPI de producción de la cadena de valor de tu marco: disponibilidad (tiempo en marcha / tiempo planificado) × rendimiento "
                "(velocidad real / velocidad nominal) × calidad (unidades buenas / unidades fabricadas). Con 0,90 × 0,85 × 0,96 = 73,4%, una línea de "
                "1 millón de unidades nominales al año fabrica 734.000 buenas; al 80% fabricaría 800.000, +66.000 unidades (+9%) sin inversión. Cuando "
                "un caso dice que la planta está «a plena capacidad», esa es la primera respuesta, antes de construir una línea nueva (unidad 12).",
                "El EBITDA es popular porque se aproxima a la generación de caja operativa y permite comparar empresas con distinta amortización y "
                "deuda; también es la base de los múltiplos de valoración (a 8 × EBITDA esta empresa vale 8 × 75 = 600 M€). Pero ignora la inversión "
                "(capex): un negocio intensivo en activos con un EBITDA alto puede seguir quemando caja.",
            ],
            trap="No hay que comparar el ROE de una empresa con poca deuda con el de otra muy endeudada sin DuPont: el apalancamiento por sí solo puede "
                 "duplicar el ROE. Y los márgenes son porcentajes de los ingresos, mientras que las rentabilidades son porcentajes del capital: no se mezclan.",
            more='<div class="tbl"><table><thead><tr><th>KPI</th><th>Fórmula</th><th>Ejemplo</th><th>Qué dice</th></tr></thead><tbody>'
                 "<tr><td>Margen bruto</td><td>(ingresos − coste de las ventas) / ingresos</td><td>200 / 500 = 40%</td><td>Poder de fijación de precios y coste de producción</td></tr>"
                 "<tr><td>Margen EBITDA</td><td>EBITDA / ingresos</td><td>75 / 500 = 15%</td><td>Rentabilidad operativa antes de amortizaciones</td></tr>"
                 "<tr><td>Margen EBIT</td><td>EBIT / ingresos</td><td>50 / 500 = 10%</td><td>Resultado de explotación después de amortizaciones</td></tr>"
                 "<tr><td>Margen neto</td><td>beneficio neto / ingresos</td><td>30 / 500 = 6%</td><td>Lo que queda para los accionistas</td></tr>"
                 "<tr><td>ROA</td><td>beneficio neto / activos</td><td>30 / 400 = 7,5%</td><td>Lo bien que se usan todos los activos</td></tr>"
                 "<tr><td>ROE</td><td>beneficio neto / fondos propios</td><td>30 / 200 = 15%</td><td>Rentabilidad del dinero de los accionistas</td></tr>"
                 "<tr><td>ROI</td><td>(ganancia − coste) / coste</td><td>(13 − 10) / 10 = 30%</td><td>Rentabilidad de un proyecto o una campaña</td></tr>"
                 "<tr><td>OEE</td><td>disponibilidad × rendimiento × calidad</td><td>0,90 × 0,85 × 0,96 = 73,4%</td><td>Capacidad oculta en una planta</td></tr>"
                 "</tbody></table></div>",
            sm=["Márgenes: bruto 40% → EBITDA 15% → EBIT 10% → neto 6%; cada escalón se compara con un rival para encontrar la brecha.",
                "ROE 15% = margen neto del 6% × rotación de activos de 1,25 × apalancamiento de 2,0 (DuPont).",
                "OEE = 0,90 × 0,85 × 0,96 = 73,4%; llegar al 80% da un +9% de producción sin inversión."],
            rule="Margen = beneficio / ingresos; rentabilidad = beneficio / capital; DuPont dice qué palanca movió el ROE.",
        )],
    ),
]

EXS = [
    ("Una cadena de gimnasios (ficticia) ganó 4,0 M€ en 2025 y 2,6 M€ en 2026. Los socios bajaron de 40.000 a 38.000; la cuota se mantuvo en 40 € al "
     "mes; el coste variable es de 5 € por socio al mes; los costes fijos subieron de 12,8 M€ a 13,2 M€. ¿Adónde fue el beneficio?",
     "<p>2025: ingresos 40.000 × 40 × 12 = 19,2 M€; variables 40.000 × 5 × 12 = 2,4 M€; beneficio = 19,2 − 2,4 − 12,8 = <b>4,0 M€</b>.</p>"
     "<p>2026: ingresos 38.000 × 480 = 18,24 M€; variables 2,28 M€; beneficio = 18,24 − 2,28 − 13,2 = <b>2,76 M€</b>. Caída: 1,24 M€.</p>"
     "<p>Socios: −2.000 × (40 − 5) × 12 = <b>−0,84 M€</b> (68% de la caída). Costes fijos: <b>−0,4 M€</b> (32%). La cuota y el coste unitario no se movieron.</p>"
     "<p>Por tanto, el problema principal es el abandono o la captación (¿por qué se fueron 2.000 socios? ¿un rival low cost cerca? cinco fuerzas), "
     "y el segundo es el aumento progresivo de los costes. Recomendación: un plan de retención con el objetivo de volver a 40.000 socios y una "
     "congelación de los costes fijos.</p>"),
    ("Un producto se vende a 80 € con un coste variable de 50 €; los costes fijos son de 1,2 M€ al año y la empresa espera vender 50.000 unidades. (a) Punto "
     "muerto y margen de seguridad. (b) Un rival baja precios; tu director comercial quiere una bajada del 10%. ¿Cuántas unidades hay que vender para mantener el mismo beneficio?",
     "<p>(a) Contribución = 80 − 50 = 30 €. Punto muerto = 1.200.000 / 30 = <b>40.000 unidades</b>. Margen de seguridad = (50.000 − 40.000) / 50.000 = "
     "<b>20%</b>. Beneficio = 10.000 × 30 = 300.000 €.</p>"
     "<p>(b) A 72 € la contribución es de 22 €. El punto muerto sube a 1.200.000 / 22 = 54.545 unidades. Para mantener 300.000 € de beneficio: "
     "(1.200.000 + 300.000) / 22 = <b>68.182 unidades, +36%</b>.</p>"
     "<p>Una bajada del 10% exige un 36% más de volumen. Salvo que la demanda sea muy elástica al precio, no hay que seguir la bajada: hay que "
     "defenderse con diferenciación o servicio (unidad 6).</p>"),
    ("Un hotel tiene unas ventas de 50 M€, costes variables de 10 M€ y costes fijos de 32 M€. Se espera que el turismo caiga un 12% el año que viene. "
     "¿Qué pasa con el EBIT y qué recomendarías?",
     "<p>Contribución = 50 − 10 = 40 M€; EBIT = 40 − 32 = 8 M€; <b>GAO = 40 / 8 = 5</b>.</p>"
     "<p>Ventas −12% → EBIT −5 × 12% = <b>−60%</b>. Comprobación: ventas 44, variables 8,8, fijos 32 → EBIT de 3,2 M€. El EBIT llega a cero si las "
     "ventas caen 1 / 5 = 20%.</p>"
     "<p>Recomendación: proteger el volumen (contratos con empresas y grupos, una gestión de ingresos que llene habitaciones a un precio más bajo "
     "siempre que cubra el coste variable) y convertir parte de los costes fijos en variables (lavandería externalizada, plantilla flexible) antes "
     "de la caída.</p>"),
    ("Dos proyectos cuestan 5 M€ cada uno. A devuelve 3 M€ en cada uno de los años 1 y 2. B devuelve 1 M€, 2 M€ y después 3 M€ al año en los años 3 "
     "a 5. El coste de capital es del 10%. Compara el plazo de recuperación y el VAN, y elige.",
     "<p>Plazo de recuperación: A = 1 + 2 / 3 = <b>1,7 años</b>; B: acumulado −4, −2 y +1, así que 2 + 2 / 3 = <b>2,7 años</b>.</p>"
     "<p>VAN de A = 3 / 1,1 + 3 / 1,21 − 5 = 2,73 + 2,48 − 5 = <b>0,2 M€</b>. VAN de B = 0,91 + 1,65 + 2,25 + 2,05 + 1,86 − 5 = <b>3,7 M€</b>.</p>"
     "<p>Se elige <b>B</b>: crea mucho más valor. A solo gana si la empresa anda escasa de caja o el mercado es tan incierto que la caja posterior "
     "al año 2 es improbable; hay que decirlo de forma explícita si el caso lo sugiere.</p>"),
    ("Una app para aprender idiomas cobra 12 € al mes; el coste variable es de 3 € al mes (comisiones de pago, servidores, derechos de contenido); el "
     "abandono mensual es del 8% y el CAC es de 90 €. ¿Debería duplicar su presupuesto de marketing?",
     "<p>Margen mensual = 12 − 3 = 9 €. Vida = 1 / 8% = 12,5 meses. LTV = 9 / 0,08 = <b>112,5 €</b>. LTV / CAC = 112,5 / 90 = <b>1,25</b>; "
     "recuperación del CAC = 90 / 9 = 10 meses.</p>"
     "<p>Todavía no: cada cliente apenas devuelve lo que cuesta. Primero hay que arreglar la retención: con un 5% de abandono, LTV = 9 / 0,05 = "
     "180 € (ratio 2,0); con una captación más barata mediante recomendaciones (CAC de 60 €) el ratio llega a 180 / 60 = <b>3,0</b>. Después, "
     "escalar el marketing.</p>"),
    ("Dos minoristas tienen un ROE del 15%. A: margen neto del 4%, rotación de activos de 2,5, activos / fondos propios de 1,5. B: margen neto del 10%, "
     "rotación de activos de 0,75, activos / fondos propios de 2,0. ¿Son negocios igual de buenos?",
     "<p>A: 4% × 2,5 × 1,5 = <b>15%</b>. B: 10% × 0,75 × 2,0 = <b>15%</b>.</p>"
     "<p>Mismo ROE, estrategias distintas. A gana márgenes estrechos con activos que rotan deprisa y poca deuda: un modelo de liderazgo en costes "
     "(precios bajos, volumen alto). B gana márgenes altos con activos que rotan despacio y usa más deuda: un modelo diferenciado e intensivo en "
     "activos, con más riesgo financiero. La pregunta para el caso es qué modelo premia el mercado y qué riesgo puede asumir la empresa; el ROE por "
     "sí solo no lo dice.</p>"),
]
