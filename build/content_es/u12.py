"""Unidad 12: plantillas de caso, una estructura por tipo de caso (la hoja «Casos Consultoría» del autor y el megamarco,
combinadas con las herramientas de CODE)."""
import re
from svg import Svg as _Svg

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
    "Esta unidad convierte tus marcos de casos de consultoría (la hoja «Casos Consultoría» y el megamarco) en una plantilla por tipo "
    "de caso, con la herramienta de CODE en cada rama. El examen nunca dice «este es un caso de fusiones y adquisiciones (M&amp;A)»; "
    "lo dice el dilema del consejo: «¿compramos el distribuidor?», «¿por qué caen los márgenes?», «el plan no da resultados». Reconoce "
    "el tipo, dibuja el árbol y llena cada rama con una herramienta y una cifra.",
    "Todas las plantillas tienen las mismas partes: un <b>árbol de problemas</b> cuyas ramas no se solapan y juntas cubren la pregunta "
    "(MECE), la <b>herramienta de la asignatura</b> que responde a cada rama, las <b>cifras que hay que calcular</b> con los anexos, las "
    "<b>preguntas típicas de examen</b> y un breve ejemplo resuelto. Termoibérica mezcla tres: entrada en mercados (México, Chile, "
    "Marruecos), fusiones y adquisiciones (la compra de Climas del Norte por 11 M€) y un plan que no da resultados (12.8).",
    "Usa los árboles como esqueleto, no como guion: dos o tres ramas respondidas con cifras del caso y una conclusión puntúan más que "
    "seis ramas nombradas sin datos.",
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
def tree_fig(root, branches, label, rh=56, gap=7, hl=None):
    """Árbol de problemas: pregunta raíz → ramas → herramienta de la asignatura → cifras que calcular."""
    n = len(branches)
    top = 30
    tot = n * rh + (n - 1) * gap
    s = Svg(640, top + tot + 8, label)
    s.text(230, 18, "Rama: qué averiguar", size=10.5, bold=True, color="muted")
    s.text(402, 18, "Herramienta (apartado)", size=10.5, bold=True, color="blue")
    s.text(560, 18, "Cifras que calcular", size=10.5, bold=True, color="orange")
    mid = top + tot / 2
    s.box(6, mid - 58, 112, 116, root, tone="solid_blue", size=11.5, bold=True)
    first, last = top + rh / 2, top + (n - 1) * (rh + gap) + rh / 2
    s.line(118, mid, 130, mid, color="muted", sw=1.3)
    s.line(130, first, 130, last, color="muted", sw=1.3)
    for i, (name, sub, tool, num) in enumerate(branches):
        y = top + i * (rh + gap)
        cy = y + rh / 2
        s.arrow(130, cy, 142, cy, color="muted", sw=1.3)
        s.box(144, y, 172, rh, sub, title=name, tone="orange" if hl == i else "grey", size=10, title_size=10.5)
        s.arrow(317, cy, 334, cy, color="blue", sw=1.3)
        s.box(336, y, 132, rh, tool, tone="blue", size=10)
        s.arrow(469, cy, 484, cy, color="orange", sw=1.3)
        s.box(486, y, 148, rh, num, tone="orange", size=10)
    return s.render()


def col_label(s, x, y, t, size=10, color="muted"):
    s.text(x, y, t, size=size, color=color)


# ------------------------------------------------------------------ 12.1 entrada en un mercado
def fig_entry_tree():
    return tree_fig("¿Debe X entrar en el mercado Y, y cómo?", [
        ("Mercado", "tamaño, crecimiento, segmentos, regulación", "PESTEL (3.2), tamaño de mercado (3.6), ciclo de vida (6.6)", "€ de mercado = unidades × precio; % de crecimiento anual"),
        ("Competencia", "quién lidera, cómo reaccionará, sustitutivos", "cinco fuerzas (3.3), grupos estratégicos (3.5)", "cuota de los 3 primeros; nuestro precio frente a los rivales en %"),
        ("Nuestro encaje", "canales, producto, socios, saber hacer", "VRIO (4.3), distancia CAGE (9.4)", "brechas de capacidades; distancia por país"),
        ("Economía", "inversión, margen, tiempo hasta el beneficio", "punto muerto (5.2), VAN y plazo de recuperación (5.4)", "cuota de equilibrio = fijos / (margen unitario × unidades del mercado)"),
        ("Modo de entrada", "crear, comprar, aliarse o licenciar", "modos de entrada (9.3), crear, aliarse o comprar (7.4)", "control frente a compromiso; precio de comprar frente a tiempo ganado"),
        ("Riesgos", "país, barreras, reacción de los rivales", "PESTEL, DAFO (4.1)", "plazo de recuperación si la cuota es la mitad del plan"),
    ], "Árbol de problemas de entrada en un mercado: mercado, competencia, encaje, economía, modo de entrada y riesgos, cada uno con su "
       "herramienta de la asignatura y las cifras que calcular.",
        hl=3)


def fig_entry_numbers():
    s = Svg(640, 304, "Ejemplo resuelto: dimensionamiento top-down de un mercado de 360 millones de euros; cuotas previstas del 2, 5 y 8 por "
                      "ciento frente a una cuota de equilibrio del 10 por ciento con filial propia y del 4,2 por ciento con un distribuidor.")
    s.text(150, 18, "1. Dimensionar el mercado (top-down)", size=11.5, bold=True)
    rows = [("30 M de hogares", 280, "grey"), ("× 40% en el clima objetivo = 12 M", 256, "grey"),
            ("× 3% compra una al año = 360.000 unidades", 232, "blue"), ("× 1.000 € = **360 M€ al año**", 208, "solid_blue")]
    for i, (t, w, tone) in enumerate(rows):
        s.box(150 - w / 2, 28 + i * 42, w, 34, t, tone=tone, size=10.5)
    s.box(10, 204, 280, 92, "Unidades de equilibrio = costes fijos / contribución unitaria. Filial propia: 5,4 M€ / 150 € = 36.000 = "
                            "**10,0%** de 360.000. Distribuidor: 1,5 M€ / 100 € = 15.000 = **4,2%**.", title="2. Cuota de equilibrio",
          tone="white", size=10.5)
    s.text(486, 18, "3. Cuota alcanzable frente a necesaria", size=11.5, bold=True)
    base, k = 226, 15.0
    s.line(340, base, 520, base, color="muted")
    for i, v in enumerate([2, 5, 8]):
        x = 352 + i * 58
        h = v * k
        s.rect(x, base - h, 40, h, fill="blue", stroke="blue", rx=3, opacity=0.85)
        s.text(x + 20, base - h - 5, "%d%%" % v, size=10.5, bold=True)
        s.text(x + 20, base + 14, "año %d" % (i + 1), size=10, color="muted")
    y10, y42 = base - 10 * k, base - 4.17 * k
    s.line(340, y10, 520, y10, color="red", dash="5 3", sw=1.6)
    s.text(526, y10 - 2, "filial propia", size=10, color="red", anchor="start", bold=True)
    s.text(526, y10 + 11, "equilibrio 10,0%", size=10, color="red", anchor="start")
    s.line(340, y42, 520, y42, color="green", dash="5 3", sw=1.6)
    s.text(526, y42 - 2, "distribuidor", size=10, color="green", anchor="start", bold=True)
    s.text(526, y42 + 11, "equilibrio 4,2%", size=10, color="green", anchor="start")
    s.box(340, 248, 292, 48, "Propia, año 3: (28.800 − 36.000) × 150 € = **−1,1 M€**. Distribuidor, año 2: 18.000 × 100 € − 1,5 M€ = "
                             "**+0,3 M€**.", tone="green", size=10)
    return s.render()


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


# ------------------------------------------------------------------ 12.2 fusiones y adquisiciones
def fig_ma_tree():
    return tree_fig("¿Debe X comprar Y, y a qué precio?", [
        ("Motivo", "por qué comprar: crecimiento, capacidades, poder de mercado", "Ansoff (7.1), crear, aliarse o comprar (7.4)", "tiempo y coste de lograrlo de forma orgánica"),
        ("Valor independiente", "el mercado de la empresa objetivo y sus propios resultados", "cinco fuerzas (3.3), BCG/GE (4.5), árbol de rentabilidad (5.1)", "EBITDA × múltiplo del sector; tendencia del margen"),
        ("Sinergias", "costes: personal, TI, centros, escala; ingresos: venta cruzada, nuevos mercados", "solapamiento de cadenas de valor (4.2), sinergias (7.5)", "VA = sinergia anual después de impuestos / tasa de descuento"),
        ("Precio y financiación", "precio justo, prima, otros usos de la caja", "VAN (5.4), prima y defensas (7.5)", "precio máximo = independiente + VA sinergias − integración"),
        ("Riesgos de integración", "cultura, personas, clientes, rivales, autoridad de competencia", "7S (10.2), Lewin (10.4), cinco fuerzas", "parte de las sinergias necesaria para cubrir la prima"),
    ], "Árbol de problemas de fusiones y adquisiciones: motivo, valor independiente, sinergias, precio y financiación, riesgos de "
       "integración, cada uno con su herramienta de la asignatura y sus cifras.", hl=3)


def fig_ma_numbers():
    s = Svg(640, 300, "Ejemplo resuelto en cascada: valor independiente 100, más 40 de sinergias de costes y 20 de sinergias de ingresos, "
                      "menos 12 de costes de integración, da un valor máximo de 148; el precio pagado es 130, así que el comprador crea 18.")
    s.text(220, 18, "Puente de valor, M€", size=11.5, bold=True)
    base, k = 250, 1.3

    def Y(v):
        return base - v * k
    cols = [("valor\nindependiente", 0, 100, "grey", "100"), ("sinergias\nde costes", 100, 140, "green", "+40"),
            ("sinergias\nde ingresos", 140, 160, "green", "+20"), ("costes de\nintegración", 148, 160, "red", "−12"),
            ("valor\nmáximo", 0, 148, "blue", "148"), ("precio\npagado", 0, 130, "orange", "130")]
    for i, (lab, lo, hi, tone, val) in enumerate(cols):
        x = 36 + i * 64
        c = {"grey": "#8a95a8", "green": "#1f7a4d", "red": "#b03a3a", "blue": "#2f5bd3", "orange": "#b8460f"}[tone]
        s.rect(x, Y(hi), 48, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 24, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 24, base + 14, lab, size=10, color="muted")
        if 0 < i < 5:
            s.line(x - 16, Y(lo if tone != "red" else hi), x, Y(lo if tone != "red" else hi), color="muted", dash="2 2")
    s.line(30, base, 412, base, color="muted")
    s.line(340, Y(148), 420, Y(148), color="blue", dash="3 3")
    s.arrow(414, Y(148), 414, Y(130), color="green", head="both", sw=1.5)
    s.text(420, Y(140) - 2, "18 M€", size=10.5, color="green", anchor="start", bold=True)
    s.text(420, Y(140) + 11, "creados", size=10, color="green", anchor="start")
    s.box(470, 24, 164, 268, "Sinergias de costes: 4 M€ al año después de impuestos / 10% = **40 M€**\n\nSinergias de ingresos: 2 M€ / "
                             "10% = **20 M€**\n\nIntegración, una sola vez: **−12 M€**\n\nPrecio máximo = 100 + 40 + 20 − 12 = "
                             "**148 M€**\n\nOferta de 130 M€ (prima del 30%): **18 M€** para el comprador\n\nSolo la mitad de las "
                             "sinergias de ingresos: **8 M€**", title="El cálculo",
          tone="white", size=10, align="start", valign="top")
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


# ------------------------------------------------------------------ 12.3 rentabilidad
def fig_profit_tree():
    return tree_fig("Los beneficios caen: ¿por qué y cómo arreglarlo?", [
        ("¿Nosotros o el sector?", "¿sufren también los rivales?", "cinco fuerzas (3.3), benchmarking (4.4), ciclo de vida (6.6)", "nuestro margen frente al del sector; tendencia de la cuota"),
        ("Ingresos", "clientes × frecuencia × gasto por compra", "árbol de rentabilidad (5.1), penetración de Ansoff (7.1)", "cambio de cada factor y su efecto en €"),
        ("Costes variables", "materiales, envases, reparto, comisiones, energía", "cadena de valor (4.2), inductores de coste (6.2)", "coste unitario; cada coste en % de las ventas"),
        ("Costes fijos", "alquiler, personal, amortización, gastos generales", "punto muerto (5.2), GAO (5.3)", "volumen de equilibrio; GAO = contribución / beneficio"),
        ("Posicionamiento", "qué palancas encajan con cómo competimos", "estrategias genéricas (6.1), Bowman (6.4)", "volumen que necesita una bajada de precio para quedar igual"),
        ("Inorgánico", "fusionarse o comprar para ganar escala", "sinergias de M&A (7.5)", "sinergias de costes en % de la brecha de beneficio"),
    ], "Árbol de problemas de rentabilidad: sector o empresa, ingresos, costes variables, costes fijos, posicionamiento y opciones "
       "inorgánicas.", hl=1)


def fig_profit_numbers():
    s = Svg(640, 300, "Ejemplo resuelto: árbol de rentabilidad con valores del año 1 y del año 2; caen las visitas por cliente y el gasto por "
                      "visita; puente de beneficio de 3,0 a 1,0 millones de euros.")
    s.text(196, 16, "Árbol de rentabilidad, M€ (año 1 → año 2)", size=11.5, bold=True)
    leaves = [("Clientes", "100.000 → 100.000", "grey"), ("Visitas por cliente", "10 → 9", "red"), ("Gasto por visita", "20 € → 19 €", "red"),
              ("Coste variable por visita", "11 € → 11 €", "grey"), ("Costes fijos", "6,0 M€ → 6,2 M€", "orange")]
    ys = [28, 74, 120, 192, 238]
    for (t, v, tone), y in zip(leaves, ys):
        s.box(250, y, 140, 40, v, title=t, tone=tone, size=10, title_size=10)
    s.box(122, 70, 104, 50, "20,0 → 17,1", title="Ingresos", tone="red", size=10.5)
    s.box(122, 211, 104, 50, "17,0 → 16,1", title="Costes", tone="grey", size=10.5)
    s.box(6, 138, 92, 54, "3,0 → 1,0", title="Beneficio", tone="solid_red", size=11)
    for (a, kids) in [((226, 95), [48, 94, 140]), ((226, 236), [212, 258]), ((98, 165), [95, 236])]:
        jx = a[0] + 12
        s.line(a[0], a[1], jx, a[1], color="muted")
        s.line(jx, min(kids), jx, max(kids), color="muted")
        for ky in kids:
            s.line(jx, ky, (250 if a[0] == 226 else 122), ky, color="muted")
    s.text(8, 292, "ingresos = 100.000 × 9 × 19 €; variables = 900.000 visitas × 11 €", size=10, color="muted", anchor="start")
    # puente
    s.text(522, 16, "Puente de beneficio, M€", size=11.5, bold=True)
    base, k = 220, 46.0

    def Y(v):
        return base - v * k
    steps = [("año 1", 3.0, 0.0, "blue", "3,0"), ("visitas", 3.0, 2.1, "red", "−0,9"), ("gasto", 2.1, 1.2, "red", "−0,9"),
             ("fijos", 1.2, 1.0, "red", "−0,2"), ("año 2", 1.0, 0.0, "blue", "1,0")]
    for i, (lab, hi, lo, tone, val) in enumerate(steps):
        x = 418 + i * 44
        c = "#2f5bd3" if tone == "blue" else "#b03a3a"
        s.rect(x, Y(hi), 32, max((hi - lo) * k, 2), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 16, base + 14, lab, size=10, color="muted")
    s.line(410, base, 632, base, color="muted")
    s.box(410, 244, 222, 40, "1,8 de los 2,0 perdidos es comercial: menos visitas, menos gasto", tone="orange", size=10)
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


# ------------------------------------------------------------------ 12.4 crecimiento
def fig_growth_tree():
    return tree_fig("¿Cómo crecemos de A € a B €?", [
        ("Brecha de crecimiento", "objetivo frente a adonde nos lleva la inercia", "objetivos SMART (2.2)", "brecha = objetivo − base × (1\u00a0+\u00a0g)ⁿ"),
        ("Dónde crecer", "mismos o nuevos productos, mismos o nuevos mercados", "Ansoff (7.1), tamaño de mercado (3.6)", "tamaño y crecimiento de cada opción"),
        ("Qué negocios", "dónde poner el dinero", "BCG (4.5), McKinsey/GE (4.6)", "cuota relativa; crecimiento del mercado"),
        ("Cómo", "orgánico, alianza o adquisición; integrar o diversificar", "métodos (7.4), integración (7.2), modos de entrada (9.3)", "coste, tiempo hasta los ingresos, control"),
        ("¿Podemos hacerlo?", "capacidades, encaje con el centro (parenting), financiación", "VRIO (4.3), diversificación y parenting (7.3)", "inversión (capex) y VAN por iniciativa"),
        ("Riesgos y secuencia", "qué primero, qué pasa si falla", "DAFO (4.1)", "€ ponderados por probabilidad = € × probabilidad"),
    ], "Árbol de problemas de crecimiento: brecha de crecimiento, dónde crecer, qué negocios, cómo, viabilidad y riesgos, con "
       "herramientas y cifras.", hl=0)


def fig_growth_numbers():
    s = Svg(640, 330, "Ejemplo resuelto: cascada de la brecha de crecimiento desde 200 millones de euros en 2026; la inercia añade 32, la "
                      "penetración 20, los nuevos productos 25 y los nuevos mercados 21 ponderados por riesgo, hasta 298 frente a un "
                      "objetivo de 300.")
    s.text(290, 18, "Cerrar una brecha de crecimiento, M€ (2026 → 2031)", size=11.5, bold=True)
    base, k = 246, 1.2

    def Y(v):
        return base - (v - 150) * k
    cols = [("2026", 150, 200, "#8a95a8", "200"), ("inercia\n3% al año", 200, 232, "#c3ccd9", "+32"),
            ("penetración", 232, 252, "#2f5bd3", "+20"), ("desarrollo\nde productos", 252, 277, "#2f5bd3", "+25"),
            ("des. mercados\n30 × 70%", 277, 298, "#b8460f", "+21"), ("plan 2031", 150, 298, "#1f7a4d", "298")]
    for i, (lab, lo, hi, c, val) in enumerate(cols):
        x = 40 + i * 84
        s.rect(x, Y(hi), 56, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.9)
        s.text(x + 28, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 28, base + 14, lab, size=10, color="muted")
        if 0 < i < 5:
            s.line(x - 28, Y(lo), x, Y(lo), color="muted", dash="2 2")
    s.line(30, base, 530, base, color="muted")
    s.text(30, base - 4, "≈", size=12, color="muted", anchor="end")
    s.line(30, Y(300), 590, Y(300), color="red", dash="5 3", sw=1.5)
    s.text(632, Y(300) - 4, "objetivo 300 M€", size=10.5, color="red", anchor="end", bold=True)
    s.text(586, Y(232) + 4, "brecha 68 M€", size=10.5, color="orange", anchor="middle", bold=True)
    s.arrow(586, Y(232) - 8, 586, Y(300) + 3, color="orange", sw=1.3)
    s.box(30, 284, 602, 40, "Brecha = 300 − 200 × 1,03⁵ = 300 − 232 = **68 M€**. Opciones: 20 + 25 + 30 × 70% = **66 M€**: faltan "
                            "2 M€, así que hay que añadir una opción pequeña o aceptar 298 M€. El eje empieza en 150 M€.",
          tone="white", size=10.5)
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


# ------------------------------------------------------------------ 12.5 modelos de negocio
def fig_bm_tree():
    return tree_fig("¿Modelo A o modelo B?", [
        ("Lógica de ingresos", "quién paga, con qué frecuencia, cuánto y durante cuánto tiempo", "lienzo BMC (2.6), modelos de negocio digitales (8.1)", "ingresos por cliente y año"),
        ("Lógica de costes", "captación, plataforma, fijo frente a variable", "economía unitaria (5.5), GAO (5.3)", "CAC; contribución por cliente; coste fijo"),
        ("Valor del ciclo de vida", "retención y compras repetidas", "economía unitaria (5.5)", "LTV = contribución anual / abandono; LTV/CAC; recuperación"),
        ("Escala y riesgo", "tamaño de equilibrio, modelo de los rivales, riesgo de plataforma", "cinco fuerzas (3.3), plataformas (8.2)", "clientes de equilibrio = fijos / contribución"),
        ("Encaje estratégico", "¿encaja con cómo competimos y con lo que hacemos bien?", "estrategias genéricas (6.1), VRIO (4.3)", "capacidades que crear y su coste"),
    ], "Árbol de comparación de modelos de negocio: lógica de ingresos, lógica de costes, valor del ciclo de vida, escala y riesgo, "
       "encaje estratégico.", hl=2)


def fig_bm_numbers():
    s = Svg(640, 300, "Ejemplo resuelto: valor del ciclo de vida y coste de captación por cliente para una venta única (180 y 60), una "
                      "suscripción (576 y 150) y la suscripción con un 40 por ciento de abandono (360 y 150).")
    s.text(186, 18, "Por cliente: LTV frente a CAC (€)", size=11.5, bold=True)
    s.legend(110, 40, [("solid_blue", "LTV"), ("solid_orange", "CAC")], size=10)
    base, k = 236, 0.28
    groups = [("A: venta única", 180, 60, "3,0×"), ("B: suscripción", 576, 150, "3,8×"), ("B, abandono 40%", 360, 150, "2,4×")]
    for i, (lab, ltv, cac, r) in enumerate(groups):
        x = 36 + i * 108
        for j, (v, c) in enumerate([(ltv, "#2f5bd3"), (cac, "#b8460f")]):
            s.rect(x + j * 42, base - v * k, 36, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
            s.text(x + j * 42 + 18, base - v * k - 5, "%d" % v, size=10.5, bold=True)
        s.text(x + 39, base + 14, lab, size=10, color="muted")
        s.pill(x + 39, base + 22, "LTV/CAC " + r, tone="green" if r != "2,4×" else "red", size=10, anchor="middle")
    s.line(28, base, 356, base, color="muted")
    s.box(372, 30, 262, 262, "**A**: 600 € × 30% = 180 €, una vez; CAC 60 € → LTV/CAC = 3,0; la caja vuelve con la venta.\n\n"
                             "**B**: 20 € × 12 × 60% = 144 € al año; abandono del 25% → LTV = 144 / 0,25 = 576 €; CAC 150 € → 3,8; "
                             "recuperación en 150 / 12 = 12,5 meses.\n\n**Punto muerto de B**: plataforma de 3 M€ / 144 € = 20.833 "
                             "suscriptores.\n\n**Estrés**: abandono del 40% → LTV = 144 / 0,4 = 360 € → 2,4.", title="El cálculo",
          tone="white", size=10, align="start", valign="top", pad=12)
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


# ------------------------------------------------------------------ 12.6 operaciones
def fig_ops_tree():
    return tree_fig("¿Cómo reducimos costes o servimos mejor?", [
        ("Demanda y pedidos", "clientes, volumen de pedidos, picos", "árbol de rentabilidad (5.1), tamaño de mercado (3.6)", "unidades por periodo; pico frente a media"),
        ("Aprovisionamiento", "proveedores: cuántos y dónde; precio, calidad, disponibilidad", "poder de los proveedores (3.3), fabricar o comprar (7.2)", "peso de cada insumo en el coste de las ventas; ahorro al renegociar"),
        ("Producción", "capacidad, eficiencia, envasado", "cadena de valor (4.2), inductores de coste (6.2)", "OEE = disponibilidad × rendimiento × calidad"),
        ("Distribución", "transporte propio o externalizado; almacenaje; última milla", "costes de transacción (7.2), cadena de valor (4.2)", "coste por entrega; días de stock; % de daños"),
        ("Nivel de servicio", "plazo de entrega, defectos, reclamaciones", "procesos del CMI (10.7)", "plazo de entrega; reclamaciones por cada 100; tasa de servicio"),
    ], "Árbol de la cadena de suministro y las operaciones: demanda, aprovisionamiento, producción, distribución y nivel de servicio, con "
       "herramientas y cifras.", hl=2)


def fig_ops_numbers():
    s = Svg(640, 270, "Ejemplo resuelto: cascada del OEE de 8.000 horas planificadas a 6.800 horas en marcha (disponibilidad del 85 por "
                      "ciento), 5.440 horas efectivas (rendimiento del 80 por ciento) y 5.168 horas buenas (calidad del 95 por ciento): "
                      "OEE del 64,6 por ciento.")
    s.text(250, 18, "Adónde van las horas planificadas (cascada del OEE)", size=11.5, bold=True)
    x0, W = 122, 260
    rows = [("Tiempo planificado", 8000, None, "100%"), ("Disponibilidad 85%", 6800, "−1.200 h paradas, cambios de formato", "85%"),
            ("Rendimiento 80%", 5440, "−1.360 h ciclos lentos", "68%"), ("Calidad 95%", 5168, "−272 h desechos, reprocesos", "64,6%")]
    prev = 8000
    for i, (lab, v, loss, pct) in enumerate(rows):
        y = 32 + i * 50
        w = W * v / 8000
        s.text(x0 - 8, y + 16, lab, size=10.5, anchor="end", bold=True)
        s.rect(x0, y, w, 30, fill="#2f5bd3" if i < 3 else "#1f7a4d", stroke="none", rx=3, opacity=0.88)
        s.text(x0 + 8, y + 19, "%s h; %s" % (_n(v), pct), size=10.5, color="white", anchor="start", bold=True)
        if loss:
            lw = W * (prev - v) / 8000
            s.rect(x0 + w, y, lw, 30, fill="red_s", stroke="red", rx=2, dash="3 2")
            s.text(x0 + W + 8, y + 19, loss, size=10, color="red", anchor="start")
        prev = v
    s.box(122, 232, 510, 32, "OEE = 0,85 × 0,80 × 0,95 = **64,6%**. Rendimiento al 90% → 72,7%: **+12,5%** de producción buena, sin "
                             "línea nueva.", tone="green", size=10.5)
    return s.render()


def mini_ops():
    s = Svg(200, 110, "Cadena de suministro de cuatro pasos (compra, fábrica, almacén, entrega) con un OEE del 65 por ciento bajo la "
                      "fábrica.")
    steps = [("compra", "grey"), ("fábrica", "blue"), ("almacén", "grey"), ("entrega", "grey")]
    for i, (t, tone) in enumerate(steps):
        x = 4 + i * 49
        s.box(x, 30, 42, 26, t, tone=tone, size=9, rx=5, pad=2, bold=i == 1)
        if i:
            s.arrow(x - 6, 43, x - 1, 43, color="fg", sw=1.1)
    s.text(74, 74, "OEE 65%", size=10, color="orange", bold=True)
    s.text(74, 88, "D × R × C", size=9, color="muted")
    s.text(100, 16, "coste; tiempo; calidad por paso", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 12.7 lanzamiento
def fig_launch_tree():
    return tree_fig("¿Debemos lanzar X, y cómo?", [
        ("Problema y cliente", "quién tiene el problema; cuánto paga hoy por resolverlo", "propuesta de valor, Lean Canvas (2.6)", "% de entrevistas con el problema; DAP"),
        ("Tamaño de mercado", "TAM, SAM, SOM", "tamaño de mercado (3.6)", "SOM en € en el año 3"),
        ("Producto y ventaja", "funciones, sustitutivos, por qué nosotros", "ERRC del océano azul (6.5), estrategias genéricas (6.1)", "precio frente a sustitutivos; € que ahorra el cliente"),
        ("Economía unitaria", "CAC, LTV, punto muerto, caja", "economía unitaria (5.5), punto muerto (5.2)", "clientes de equilibrio; meses de caja"),
        ("Salida al mercado", "primer segmento, canal, socios", "canales del lienzo BMC (2.6), modos de entrada (9.3)", "CAC por canal"),
        ("Validar", "MVP, métrica, regla para pivotar", "Lean Startup (2.5)", "umbral para perseverar, iterar o pivotar"),
    ], "Árbol de problemas de lanzamiento: problema y cliente, tamaño de mercado, ventaja del producto, economía unitaria, salida al "
       "mercado y validación.", hl=5)


def fig_launch_numbers():
    s = Svg(640, 296, "Ejemplo resuelto: TAM de 720 millones de euros, SAM de 288 y SOM de 5,8 en el año 3, con un punto muerto de 8.000 "
                      "comercios; ciclo crear-medir-aprender con umbrales para perseverar, iterar o pivotar.")
    s.text(160, 18, "Dimensionarlo: TAM → SAM → SOM", size=11.5, bold=True)
    s.rect(8, 28, 304, 232, fill="grey", stroke="line", rx=10)
    s.text(18, 46, "TAM: 1,2 M comercios × 600 € al año = 720 M€", size=10.5, anchor="start", bold=True)
    s.rect(24, 62, 272, 182, fill="blue_s", stroke="blue", rx=10)
    s.text(34, 80, "SAM: 40% con datáfono y venta online", size=10.5, anchor="start", bold=True, color="blue")
    s.text(34, 94, "= 480.000 comercios = 288 M€", size=10.5, anchor="start", color="blue")
    s.rect(40, 110, 240, 120, fill="green_s", stroke="green", rx=10)
    s.text(52, 130, "SOM, año 3: 2% del SAM", size=10.5, anchor="start", bold=True, color="green")
    s.text(52, 145, "= 9.600 comercios = 5,8 M€", size=10.5, anchor="start", color="green")
    s.text(52, 172, "Punto muerto: 2,4 M€ fijos / 300 €", size=10.5, anchor="start", color="red", bold=True)
    s.text(52, 187, "de contribución = 8.000 comercios", size=10.5, anchor="start", color="red")
    s.text(52, 210, "El SOM lo supera en 1.600 (un 20%)", size=10.5, anchor="start", color="fg")
    s.text(160, 282, "Planifica con el SOM, nunca con el TAM", size=10.5, color="muted", italic=True)
    s.text(478, 18, "Probarlo: crear → medir → aprender", size=11.5, bold=True)
    s.box(330, 32, 140, 62, "MVP para 200 comercios piloto, 3 meses", title="Crear", tone="blue", size=10)
    s.box(492, 112, 140, 62, "prueba gratuita → conversión a pago; abandono mensual", title="Medir", tone="blue", size=10)
    s.box(330, 192, 140, 74, "≥8% perseverar\n4–8% iterar\n<4% pivotar", title="Aprender", tone="orange", size=10)
    s.arrow(471, 63, 540, 110, color="fg", sw=1.5, curve=-14)
    s.arrow(540, 176, 472, 226, color="fg", sw=1.5, curve=-14)
    s.arrow(400, 190, 400, 96, color="fg", sw=1.5)
    s.text(406, 147, "siguiente ciclo", size=10, color="muted", anchor="start")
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


# ------------------------------------------------------------------ 12.8 reconducción
def fig_turn_tree():
    return tree_fig("El plan no da resultados: ¿por qué y qué hacemos ahora?", [
        ("¿Dónde está la brecha?", "real frente a plan por unidad, producto, país", "leer los anexos (1.4), formulación × implantación (10.1)", "cumplimiento en %, margen por unidad, peso sobre el total"),
        ("¿Estrategia errónea?", "¿encaja la estrategia con el mercado?", "cinco fuerzas (3.3), matriz de internacionalización (9.2)", "diferencia de precio frente a los rivales; pruebas de demanda"),
        ("¿Ejecución errónea?", "estructura, sistemas, personas, estilo", "7S (10.2), estructura (10.3), liderazgo (10.5)", "plazo de entrega, rotación, reclamaciones, retrasos en las decisiones"),
        ("Solución", "cambiar la estrategia, la organización, el modo, o salir", "Lewin (10.4), modos de entrada (9.3), abandono (7.6)", "un nuevo objetivo creíble; coste de salir frente a quedarse"),
        ("Control", "cómo sabrá el consejo que funciona", "sistemas de control (10.6), CMI (10.7)", "de 5 a 8 KPI con metas; una regla de salida"),
    ], "Árbol de problemas de reconducción: dónde está la brecha, estrategia errónea, ejecución errónea, solución y control, con "
       "herramientas y cifras.", hl=2)


def fig_turn_numbers():
    s = Svg(640, 334, "Termoibérica como reconducción: cuatro etapas (diagnóstico, causa, solución y control) con las cifras del caso; "
                      "debajo, una decisión por país: arreglar México, arreglar Chile, renegociar o salir de Marruecos.")
    stages = [
        ("1. ¿Dónde está la brecha?", "exterior 21 M€ frente a 42 M€ de plan (50%); México 52%, Chile 68%, Marruecos 28%; margen exterior −8,4%", "resultado: brecha localizada"),
        ("2. ¿Por qué? (7S)", "estrategia nunca elegida; bonus por unidades; líder a tiempo parcial; 57 instaladores fuera frente a 1.400 en casa", "resultado: causas de fondo"),
        ("3. Solución", "transnacional: una plataforma, gamas locales; división internacional; plan de Lewin; empresa mixta renegociada", "resultado: decisiones"),
        ("4. Control (CMI)", "KPI adelantados (instaladores, plazo de entrega, reclamaciones) + margen; regla de salida por país", "resultado: cómo lo sabremos"),
    ]
    for i, (t, d, o) in enumerate(stages):
        x = 6 + i * 158
        s.box(x, 10, 146, 140, d, title=t, tone="solid_blue" if i == 0 else "blue", size=10.5)
        s.text(x + 73, 168, o, size=10, color="blue", italic=True)
        if i:
            s.arrow(x - 11, 80, x - 1, 80, color="fg", sw=1.6)
    s.text(320, 196, "Decisión por país: arreglar, cambiar el modo o salir", size=11.5, bold=True)
    ctry = [("México: arreglar el producto", "52% del plan, −8,5%: producto equivocado. Gama de frío en la plataforma; estudiar el montaje regional; seguir si el margen es ≥0 en 2028", "orange"),
            ("Chile: arreglar el servicio", "68% del plan, −3,2%: el producto encaja, el servicio falla. Repuestos en Santiago, academia de instaladores; plazo de entrega ≤4 semanas", "green"),
            ("Marruecos: renegociar o salir", "28% del plan, −21%: conflicto con el socio. Equipo básico con la marca del socio y un royalty, o salir y exportar", "red")]
    for i, (t, d, tone) in enumerate(ctry):
        x = 6 + i * 212
        s.box(x, 206, 204, 122, d, title=t, tone=tone, size=10.5)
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


# ------------------------------------------------------------------ diapositivas de apoyo (cálculos resueltos)
BLUE_C, GREEN_C, ORANGE_C, RED_C, GREY_C = "#2f5bd3", "#1f7a4d", "#b8460f", "#b03a3a", "#8a95a8"


def fig_entry_modes():
    s = Svg(640, 300, "Beneficio por año de cada modo de entrada con cuotas del 2, 5 y 8 por ciento de un mercado de 360.000 unidades: la "
                      "filial propia pierde 4,32, 2,70 y 1,08 millones de euros; el distribuidor pierde 0,78 y después gana 0,30 y 1,38.")
    s.box(8, 8, 196, 40, "unidades = cuota × 360.000 al año", tone="grey", size=10.5)
    s.box(222, 8, 196, 40, "**Filial propia**: unidades × 150 € − 5,4 M€", tone="blue", size=10.5)
    s.box(436, 8, 196, 40, "**Distribuidor**: unidades × 100 € − 1,5 M€", tone="green", size=10.5)
    s.legend(40, 76, [("solid_blue", "filial propia"), ("solid_green", "distribuidor")], size=10)
    y0, k = 124, 22.0
    data = [("año 1 (2%)", "7.200 unidades", -4.32, -0.78), ("año 2 (5%)", "18.000 unidades", -2.70, 0.30),
            ("año 3 (8%)", "28.800 unidades", -1.08, 1.38)]
    for i, (yr, un, a, b) in enumerate(data):
        cx = 40 + 113 * i + 56
        for j, (v, c) in enumerate([(a, BLUE_C), (b, GREEN_C)]):
            x = cx - 37 + j * 40
            h = abs(v) * k
            top = y0 - h if v > 0 else y0
            s.rect(x, top, 34, max(h, 1.5), fill=c, stroke=c, rx=2, opacity=0.88)
            s.text(x + 17, (top - 5) if v > 0 else (y0 + h + 13), _n(v, 2, sign=True), size=10, bold=True)
        s.text(cx, 250, yr, size=10, bold=True)
        s.text(cx, 263, un, size=10, color="muted")
    s.line(36, y0, 384, y0, color="muted")
    s.text(40, 288, "Punto muerto: propia 36.000 unidades (10,0%), distribuidor 15.000 (4,2%)", size=10, color="muted", anchor="start")
    s.box(400, 62, 232, 200, "Propia: 7.200 × 150 − 5,4 M = **−4,32**; después −2,70 y −1,08: **−8,1** en tres años.\n\n"
                             "Distribuidor: 7.200 × 100 − 1,5 M = **−0,78**; después +0,30 y +1,38: **+0,9**.\n\n"
                             "La propia supera al distribuidor solo por encima de (5,4 − 1,5) M€ / (150 € − 100 €) = **78.000 unidades, "
                             "un 21,7% de cuota**: el control tiene un precio.", title="Tres años, M€", tone="white", size=10,
          align="start", valign="top")
    return s.render()


def fig_entry_shop():
    s = Svg(640, 264, "Punto muerto de una tienda de panadería-cafetería en Portugal: 6 euros por 60 por ciento son 3,60 de contribución "
                      "por ticket; 300.000 de costes fijos entre 3,60 son 83.333 tickets al año, 232 al día, el 89 por ciento de los 260 "
                      "que vende una tienda española madura.")
    steps = [("Contribución por ticket", "6 € × 60% = **3,60 €**"), ("Tickets al año", "300.000 € / 3,60 € = **83.333**"),
             ("Tickets al día", "83.333 / 360 días = 231,5, así que **232**"), ("Frente a España", "232 / 260 = **89%** de una tienda madura")]
    for i, (t, b) in enumerate(steps):
        x = 8 + i * 162
        s.box(x, 12, 138, 62, b, title=t, tone="orange" if i == 3 else "blue", size=10.5, title_size=10.5)
        if i:
            s.arrow(x - 23, 43, x - 1, 43, color="fg", sw=1.4)
    X = lambda v: 40 + v * 560 / 300.0
    s.rect(X(0), 112, X(232) - X(0), 28, fill="red_s", stroke="red", rx=0)
    s.rect(X(232), 112, X(300) - X(232), 28, fill="green_s", stroke="green", rx=0)
    s.text((X(0) + X(232)) / 2, 126, "por debajo de 232 tickets al día la tienda pierde dinero", size=10.5, color="red", bold=True,
           valign="middle")
    s.text((X(260) + X(300)) / 2, 126, "beneficio", size=10.5, color="green", bold=True, valign="middle")
    s.line(X(232), 98, X(232), 146, color="fg", sw=1.6)
    s.line(X(260), 98, X(260), 146, color="green", sw=1.6, dash="4 2")
    s.text(X(232) - 4, 106, "punto muerto 232", size=10.5, anchor="end", bold=True)
    s.text(X(260) + 4, 106, "España madura: 260", size=10.5, anchor="start", bold=True, color="green")
    for v in (0, 100, 200, 300):
        s.text(X(v), 158, "%d" % v, size=10, color="muted")
    s.text(X(100) + 50, 158, "tickets al día por tienda", size=10, color="muted", anchor="start")
    s.text((X(232) + X(260)) / 2, 174, "28 tickets de margen (11%)", size=10, color="orange", bold=True)
    s.box(8, 192, 624, 64, "Ajustado: una marca que nadie conoce en Portugal debe llegar al 89% de una tienda española madura desde el "
                           "primer día. Abrir primero 5 tiendas en Lisboa, o franquiciar (el socio asume los 300.000 €), y decidir si se "
                           "sigue según los tickets diarios a los seis meses.",
          title="Qué significa", tone="green", size=10.5)
    return s.render()


def fig_ma_premium():
    s = Svg(640, 290, "Prueba de la prima: el valor independiente es 20 por 8, 160 millones de euros, así que un precio de 200 millones lleva "
                      "una prima de 40; unas sinergias de 5 millones al año valen 37,5 después de impuestos y 31,5 netas de integración; "
                      "la prima las supera en 8,5.")
    s.text(108, 16, "Lo que pide el vendedor", size=11, bold=True, color="orange")
    s.text(324, 16, "Lo que crea la operación", size=11, bold=True, color="green")
    s.box(8, 26, 200, 54, "EBITDA 20 M€ × 8 = **160 M€**", title="Valor independiente", tone="grey", size=10.5)
    s.box(8, 100, 200, 54, "200 M€ − 160 M€ = **40 M€** (25%)", title="Prima pedida", tone="orange", size=10.5)
    s.arrow(108, 81, 108, 99, color="fg", sw=1.4)
    s.box(224, 26, 200, 54, "5 M€ × (1 − 25% de impuestos) = **3,75 M€** al año", title="Sinergias tras impuestos", tone="grey",
          size=10.5)
    s.box(224, 100, 200, 54, "3,75 / 10% = 37,5 M€; − 6 M€ de integración = **31,5 M€**", title="Valor actual, neto", tone="green",
          size=10.5)
    s.arrow(324, 81, 324, 99, color="fg", sw=1.4)
    base, k = 154, 3.0
    for x, v, c, lab in [(452, 40, RED_C, "prima"), (530, 31.5, GREEN_C, "sinergias netas")]:
        s.rect(x, base - v * k, 52, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
        s.text(x + 26, base - v * k + 16, "%s M€" % _g(v), size=10.5, color="white", bold=True)
        s.text(x + 26, base + 14, lab, size=10, color="muted")
    s.line(444, base, 596, base, color="muted")
    s.line(505, base - 120, 614, base - 120, color="red", dash="3 2")
    s.line(583, base - 94.5, 614, base - 94.5, color="red", dash="3 2")
    s.arrow(608, base - 119, 608, base - 95.5, color="red", head="both", sw=1.3)
    s.text(602, base - 103, "8,5 M€", size=10.5, color="red", anchor="end", bold=True)
    s.box(8, 180, 308, 102, "Prima de 40 M€ > sinergias netas de 31,5 M€: a 200 M€ el comprador entrega al vendedor **8,5 M€ más** de "
                           "lo que crea la operación. La prima consume 40 / 31,5 = **127%** de las sinergias netas (por encima del 100% "
                           "se destruye valor).",
          title="Veredicto", tone="red", size=10.5)
    s.box(324, 180, 308, 102, "Precio máximo = 160 + 31,5 = **191,5 M€**: negociar por debajo o retirarse. En el puente de valor la prima "
                             "consumía 30 / 48 = 62,5% de las sinergias netas y el comprador se quedaba 18 M€.", title="Regla",
          tone="green", size=10.5)
    return s.render()


def fig_price_cut():
    s = Svg(640, 290, "Comprobación de una bajada de precio: a 20 euros por visita con 11 de coste variable la contribución es 9; tras una "
                      "bajada del 10 por ciento es 7, así que las visitas deben subir un 28,6 por ciento para mantener la misma "
                      "contribución; con un margen del 45 por ciento, bajadas del 5, 10, 20 y 30 por ciento necesitan un 12,5, 28,6, 80 "
                      "y 200 por ciento más de volumen.")
    s.box(8, 10, 290, 54, "variable 11 € → contribución de **9 €** por visita (45%)", title="Antes: 20 € por visita", tone="blue",
          size=10.5)
    s.box(8, 84, 290, 54, "variable 11 € → contribución de **7 €** por visita", title="Tras una bajada del 10%: 18 € por visita",
          tone="orange", size=10.5)
    s.box(8, 158, 290, 62, "1,0 M de visitas × 9 € = 9,0 M€ hoy; 9,0 M€ / 7 € = 1,29 M de visitas: 9 / 7 − 1 = **+28,6%**",
          title="Visitas necesarias para quedar igual", tone="red", size=10.5)
    s.arrow(153, 65, 153, 83, color="fg", sw=1.4)
    s.arrow(153, 139, 153, 157, color="fg", sw=1.4)
    s.text(320, 24, "Visitas extra según la bajada de precio (margen 45%)", size=10.5, bold=True, anchor="start")
    s.hbars(320, 40, 312, [("bajada 5%", 12.5, "orange"), ("bajada 10%", 28.6, "red"), ("bajada 20%", 80, "red"),
                           ("bajada 30%", 200, "red")],
            bar_h=18, gap=9, label_w=70, vmax=200, fmt=_F(pre="+", g=True), unit="%", size=10.5)
    s.text(320, 160, "volumen necesario = m / (m − bajada) − 1, con m = 45%", size=10.5, color="blue", anchor="start", bold=True)
    s.text(320, 178, "bajada del 10%: 0,45 / 0,35 − 1 = 28,6%", size=10.5, color="muted", anchor="start")
    s.box(8, 236, 624, 46, "Antes de recomendar una bajada de precio, pregúntate si las visitas pueden subir de verdad un 29%; si los "
                           "rivales igualan la bajada, no subirán y el margen simplemente desaparece.", tone="white", size=10.5)
    return s.render()


def fig_dol_check():
    s = Svg(640, 252, "Exposición a una caída de las ventas: unos ingresos de 50 millones de euros se dividen en costes variables 30, fijos "
                      "15 y beneficio 5; una caída del volumen del 10 por ciento deja 27, 15 y 3. GAO de 4, ingresos de equilibrio de 37,5 "
                      "millones, margen de seguridad del 25 por ciento.")
    x0, k = 120, 6.4
    rows = [("Hoy", 30, 15, 5, "ingresos 50 M€"), ("Volumen −10%", 27, 15, 3, "ingresos 45 M€")]
    for i, (lab, v, f, p, tot) in enumerate(rows):
        y = 16 + i * 46
        s.text(x0 - 8, y + 15, lab, size=10.5, anchor="end", bold=True, valign="middle")
        s.rect(x0, y, v * k, 30, fill=ORANGE_C, stroke="white", rx=0, opacity=0.88)
        s.rect(x0 + v * k, y, f * k, 30, fill=BLUE_C, stroke="white", rx=0, opacity=0.88)
        s.rect(x0 + (v + f) * k, y, p * k, 30, fill=GREEN_C, stroke="white", rx=0, opacity=0.88)
        s.text(x0 + v * k / 2, y + 15, "variables %s M€" % _g(v), size=10.5, color="white", bold=True, valign="middle")
        s.text(x0 + (v + f / 2) * k, y + 15, "fijos 15 M€", size=10.5, color="white", bold=True, valign="middle")
        s.text(x0 + (v + f + p) * k + 6, y + 15, "beneficio %s M€; %s" % (_g(p), tot), size=10.5, color="green", bold=True,
               anchor="start", valign="middle")
    cards = [("GAO", "contribución / beneficio = 20 / 5 = **4**: volumen −10% → beneficio **−40%** (de 5 M€ a 3 M€)", "blue"),
             ("Ingresos de equilibrio", "fijos / margen de contribución = 15 / 40% = **37,5 M€**", "grey"),
             ("Margen de seguridad", "(50 − 37,5) / 50 = **25%**, que es 1 / GAO: una caída del 25% elimina el beneficio", "orange")]
    for i, (t, b, tone) in enumerate(cards):
        s.box(8 + i * 210, 118, 204, 78, b, title=t, tone=tone, size=10.5)
    s.box(8, 206, 624, 38, "Palanca antes de cualquier bajada de precio: convertir costes fijos en variables (externalización, "
                           "retribución variable) para bajar el GAO.",
          tone="green", size=10.5)
    return s.render()


def fig_growth_ansoff():
    s = Svg(640, 300, "Crecimiento de 80 a 120 millones de euros en cuatro años: la inercia al 4 por ciento llega a 93,6, una brecha de "
                      "26,4; penetración 8 al 90 por ciento, desarrollo de productos 10 al 70 por ciento y desarrollo de mercados 20 al "
                      "60 por ciento suman 26,2, a 0,2 del objetivo.")
    cells = [["país nuevo: 20 M€ × 60% = **12,0 M€**", "no hace falta para cerrar esta brecha; la celda más arriesgada"],
             ["más ventas a los clientes actuales: 8 M€ × 90% = **7,2 M€**", "nueva línea de producto: 10 M€ × 70% = **7,0 M€**"]]
    titles = [["Desarrollo de mercados", "Diversificación"], ["Penetración", "Desarrollo de productos"]]
    s.matrix(110, 10, 290, 186, 2, 2, cells, xticks=["productos actuales", "productos nuevos"], yticks=["mercados\nnuevos", "mercados\nactuales"],
             tones=[["orange", "dashed"], ["blue", "blue"]], titles=titles, size=10.5)
    x0, k = 110, 290 / 40.0
    segs = [(80, 93.6, "#c3ccd9", "fg", "inercia +13,6"), (93.6, 100.8, BLUE_C, "white", "+7,2"),
            (100.8, 107.8, BLUE_C, "white", "+7,0"), (107.8, 119.8, ORANGE_C, "white", "+12,0")]
    for a, b, c, tc, lab in segs:
        s.rect(x0 + (a - 80) * k, 244, (b - a) * k, 24, fill=c, stroke="white", rx=0, sw=1)
        s.text(x0 + ((a + b) / 2 - 80) * k, 256, lab, size=10, color=tc, bold=True, valign="middle")
    s.text(x0 - 6, 256, "80 M€ hoy", size=10.5, anchor="end", bold=True, valign="middle")
    s.line(x0 + 290, 232, x0 + 290, 276, color="red", sw=1.6, dash="4 2")
    s.text(x0 + 286, 240, "objetivo 120 M€", size=10.5, anchor="end", bold=True, color="red")
    s.text(x0 + 286, 290, "se llega a 119,8 M€: faltan 0,2 M€", size=10.5, anchor="end", bold=True, color="red")
    s.box(430, 10, 202, 214, "Inercia: 80 × 1,04⁴ = **93,6 M€**\n\nBrecha: 120 − 93,6 = **26,4 M€**\n\nOpciones ponderadas: 7,2 + 12,0 "
                             "+ 7,0 = **26,2 M€**\n\nFaltan **0,2 M€**: sin margen de error\n\nEl país nuevo es 12 / 26,2 = **46%** de "
                             "las opciones: su modo de entrada y su cuota de equilibrio deciden el plan", title="Las cuentas",
          tone="white", size=10.5, align="start", valign="top")
    return s.render()


def fig_bm_gym():
    s = Svg(640, 300, "Cadena de gimnasios: una cuota mensual da 20 euros de contribución al mes durante 25 meses, LTV de 500 frente a un "
                      "CAC de 120 (4,2); un bono de 10 sesiones da 54 por bono por 2,5 bonos, LTV de 135 frente a un CAC de 30 (4,5); con "
                      "un 6 por ciento de abandono el LTV de la cuota cae a 333 (2,8).")
    cols = [("Cuota mensual", "blue", ["40 € al mes × 50% = **20 €** de contribución al mes", "permanencia 1 / 4% de abandono = **25 meses**",
                                       "LTV = 25 × 20 € = **500 €**; CAC 120 €", "LTV/CAC = **4,2**; recuperación 120 / 20 = **6 meses**"]),
            ("Bono de 10 sesiones", "green", ["90 € × 60% = **54 €** por bono", "1 bono + 1,5 más = **2,5 bonos**",
                                              "LTV = 2,5 × 54 € = **135 €**; CAC 30 €", "LTV/CAC = **4,5**; se recupera **al instante**"])]
    for j, (t, tone, rows) in enumerate(cols):
        x = 8 + j * 220
        s.text(x + 104, 16, t, size=11, bold=True, color=tone)
        for i, b in enumerate(rows):
            s.box(x, 26 + i * 50, 208, 42, b, tone=tone if i == 3 else "white", size=10.5)
    s.legend(470, 16, [("solid_blue", "LTV"), ("solid_orange", "CAC")], size=10)
    base, k = 226, 0.3
    groups = [("socio", "abandono 4%", 500, 120, "4,2×", "green"), ("socio", "abandono 6%", 333, 120, "2,8×", "red"),
              ("bono", "", 135, 30, "4,5×", "green")]
    for i, (a, b, ltv, cac, ratio, tone) in enumerate(groups):
        cx = 474 + i * 70
        for j, (v, c) in enumerate([(ltv, BLUE_C), (cac, ORANGE_C)]):
            x = cx - 24 + j * 25
            s.rect(x, base - v * k, 22, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
            s.text(x + 11, base - v * k - 4, "%d" % v, size=10, bold=True)
        s.text(cx, base + 13, a, size=10, color="muted")
        if b:
            s.text(cx, base + 25, b, size=10, color="muted")
        s.pill(cx, base + 32, ratio, tone=tone, size=10, anchor="middle")
    s.line(446, base, 636, base, color="muted")
    s.box(8, 232, 428, 60, "Ratios parecidas, pero un socio vale 500 / 135 = **3,7×** lo que un cliente de bono. Elegir la cuota si la "
                           "cadena puede financiar 6 meses de recuperación y mantener bajo el abandono.", title="Qué significa",
          tone="orange", size=10.5)
    return s.render()


def fig_ops_line():
    s = Svg(640, 306, "OEE antes y después: disponibilidad del 85, rendimiento del 85 y calidad del 96 por ciento dan un 69,4 por ciento; "
                      "reducir las paradas a 480 horas y los desechos al 2 por ciento da 92, 85 y 98 por ciento, un 76,6 por ciento: "
                      "4.598 horas buenas frente a las 4.578 necesarias para un 10 por ciento más de demanda.")
    rows = [("Hoy", [("Disponibilidad", "6.000 h − 900 h de paradas: **85%**", "white"), ("Rendimiento", "**85%** de la velocidad nominal", "white"),
                     ("Calidad", "4% de desechos: **96%**", "white"), ("OEE", "0,85 × 0,85 × 0,96 = **69,4%**", "orange")]),
            ("Tras mejorar el mantenimiento y la calidad, misma línea", [("Disponibilidad", "paradas reducidas a 480 h: **92%**", "green"),
                                                                         ("Rendimiento", "**85%**, sin cambios", "white"),
                                                                         ("Calidad", "2% de desechos: **98%**", "green"),
                                                                         ("OEE", "0,92 × 0,85 × 0,98 = **76,6%**", "green")])]
    xs = [(8, 150), (182, 120), (326, 120), (470, 162)]
    for r, (lab, cells) in enumerate(rows):
        y = 26 + r * 82
        s.text(8, y - 8, lab, size=11, bold=True, anchor="start", color="green" if r else "fg")
        for (x, w), (t, b, tone) in zip(xs, cells):
            s.box(x, y, w, 54, b, title=t, tone=tone, size=10.5, title_size=10.5)
        for xo, op in [(170, "×"), (314, "×"), (458, "=")]:
            s.text(xo, y + 27, op, size=14, bold=True, color="muted", valign="middle")
    s.text(8, 196, "Horas buenas al año (6.000 h planificadas × OEE)", size=10.5, bold=True, anchor="start")
    s.hbars(8, 206, 624, [("hoy", 4162, "orange"), ("necesarias, demanda +10%", 4578, "grey"), ("tras la mejora", 4598, "green")],
            bar_h=16, gap=7, label_w=170, vmax=4598, fmt=_F(0), unit=" h", size=10.5)
    s.text(8, 284, "4.598 / 4.162 = +10,5% de producción buena: cubre el +10% de demanda.\nMejorar el mantenimiento y la calidad "
                   "antes de comprar una segunda línea.",
           size=10.5, color="green", bold=True, anchor="start")
    return s.render()


def fig_launch_be():
    s = Svg(640, 290, "Gráfico de punto muerto de la startup de software para comercios: ingresos de 600 euros por comercio, coste de 2,4 "
                      "millones fijos más 300 por comercio; las líneas se cruzan en 8.000 comercios y 4,8 millones; el SOM del año 3, de "
                      "9.600 comercios, gana 0,48 millones.")
    X = lambda n: 60 + n * 340 / 12000.0
    Y = lambda v: 250 - v * 220 / 7.2
    s.line(60, 250, 404, 250, color="muted")
    s.line(60, 250, 60, 26, color="muted")
    for v, t in [(0, "0 €"), (2.4, "2,4 M€"), (4.8, "4,8 M€"), (7.2, "7,2 M€")]:
        s.text(54, Y(v) + 4, t, size=10, color="muted", anchor="end")
    for n, t in [(0, "0"), (4000, "4.000"), (8000, "8.000"), (12000, "12.000")]:
        s.text(X(n), 264, t, size=10, color="muted")
    s.text(X(9600), 278, "SOM 9.600", size=10, color="green", bold=True)
    s.text(60, 282, "comercios que pagan →", size=10, color="muted", anchor="start")
    s.line(X(0), Y(2.4), X(12000), Y(2.4), color="muted", dash="4 3")
    s.line(X(0), Y(2.4), X(12000), Y(6.0), color="red", sw=2)
    s.line(X(0), Y(0), X(12000), Y(7.2), color="blue", sw=2)
    s.line(X(9600), 250, X(9600), Y(5.76), color="green", dash="3 2")
    s.line(X(9600), Y(5.76), X(9600), Y(5.28), color="green", sw=4)
    s.circle(X(8000), Y(4.8), 4, tone="solid_dark")
    s.text(X(8000) - 8, Y(4.8) - 6, "punto muerto: 8.000 comercios, 4,8 M€", size=10, bold=True, anchor="end")
    for i, (c, dash, t) in enumerate([("blue", False, "ingresos = 600 € × comercios"), ("red", False, "coste = 2,4 M€ + 300 € × comercios"),
                                      ("muted", "4 3", "costes fijos 2,4 M€")]):
        y = 40 + i * 16
        s.line(70, y - 4, 90, y - 4, color=c, sw=2 if not dash else 1.2, dash=dash)
        s.text(96, y, t, size=10, anchor="start", color=c if c != "muted" else "muted")
    s.box(424, 10, 208, 272, "Precio de 600 € al año y contribución de 300 €, así que el coste variable es de 300 € por comercio\n\n"
                             "Punto muerto = 2,4 M€ / 300 € = **8.000 comercios** (4,8 M€)\n\nSOM del año 3 = 2% de 480.000 = "
                             "**9.600**: 9.600 × 300 € − 2,4 M€ = **+0,48 M€** (barra verde)\n\nCon el 1,5% del SAM = 7.200 comercios: "
                             "**−0,24 M€**\n\nLa cuota del 2% es la hipótesis más arriesgada: el MVP debe ponerla a prueba",
          title="El cálculo", tone="white", size=10.5, align="start", valign="top")
    return s.render()


def fig_turn_gap():
    s = Svg(640, 300, "Termoibérica 2026, real frente a plan: México 12,4 de 24 (52 por ciento, margen de menos 8,5), Chile 6,1 de 9 (68, "
                      "menos 3,2), Marruecos 2,5 de 9 (28, menos 21); beneficio por unidad: Iberia 19,4, exterior menos 1,78, grupo 17,6 "
                      "sobre 213, un 8,3 por ciento.")
    s.legend(30, 22, [("dashed", "plan 2026"), ("solid_orange", "real 2026")], size=10)
    base, k = 168, 4.8
    data = [("México", 24, 12.4, "52%", "−8,5%"), ("Chile", 9, 6.1, "68%", "−3,2%"), ("Marruecos", 9, 2.5, "28%", "−21%")]
    for i, (c, plan, act, att, mg) in enumerate(data):
        gx = 30 + i * 110
        s.rect(gx + 14, base - plan * k, 38, plan * k, fill="white", stroke="muted", rx=2, dash="4 3")
        s.text(gx + 33, base - plan * k - 5, _g(plan), size=10, color="muted", bold=True)
        s.rect(gx + 56, base - act * k, 38, act * k, fill=ORANGE_C if i < 2 else RED_C, stroke="none", rx=2, opacity=0.9)
        s.text(gx + 75, base - act * k - 5, _g(act), size=10, bold=True)
        s.text(gx + 54, base + 14, c, size=10.5, bold=True)
        s.text(gx + 54, base + 28, "%s del plan" % att, size=10, color="orange" if i < 2 else "red", bold=True)
        s.text(gx + 54, base + 42, "margen %s" % mg, size=10, color="red")
    s.line(26, base, 362, base, color="muted")
    s.rect(380, 10, 252, 206, fill="white", stroke="line", rx=7)
    s.text(392, 30, "Beneficio operativo por unidad, M€", size=10.5, bold=True, anchor="start")
    lines = [("Iberia 192 × 10,1%", "+19,4", "green"), ("México 12,4 × −8,5%", "−1,05", "red"), ("Chile 6,1 × −3,2%", "−0,20", "red"),
             ("Marruecos 2,5 × −21%", "−0,53", "red")]
    for i, (a, b, c) in enumerate(lines):
        y = 52 + i * 20
        s.text(392, y, a, size=10.5, anchor="start")
        s.text(620, y, b, size=10.5, anchor="end", bold=True, color=c)
    s.line(392, 128, 620, 128, color="line")
    s.text(392, 146, "Exterior: −1,78 sobre 21 M€", size=10.5, anchor="start")
    s.text(620, 146, "−8,4%", size=10.5, anchor="end", bold=True, color="red")
    s.text(392, 168, "Grupo: 17,6 sobre 213 M€", size=10.5, anchor="start")
    s.text(620, 168, "8,3%", size=10.5, anchor="end", bold=True)
    s.text(392, 190, "2023, antes del plan: 184 M€", size=10.5, anchor="start", color="muted")
    s.text(620, 190, "9,8%", size=10.5, anchor="end", bold=True, color="muted")
    s.box(8, 226, 624, 66, "El exterior vende 21 / 42 = **50%** del plan y pierde 1,8 M€; su peso en las ventas es 21 / 213 = **9,9%** "
                           "frente al 18% previsto, mientras Iberia cumple el plan (101%). Todos los países están por debajo del plan y en "
                           "pérdidas: Marruecos tiene la peor ratio, México la mayor pérdida en euros.", title="La brecha, localizada",
          tone="orange", size=10.5)
    return s.render()


# ------------------------------------------------------------------ tabla
def qtable(rows):
    body = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ('<div class="tbl"><table><thead><tr><th>Pregunta típica de examen</th><th>Qué debe contener la respuesta</th></tr></thead><tbody>%s'
            "</tbody></table></div>" % body)


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="Entrada en un mercado",
        lead="¿Debe la empresa entrar en un país o segmento nuevo, y cómo? La cifra decisiva es la cuota necesaria para llegar al punto muerto.",
        mini=mini_entry(),
        gl="Mercado, competencia, encaje, economía, modo, riesgos: entra donde la cuota que puedes ganar supera la cuota de equilibrio.",
        steps=[dict(
            id="u12-market-entry",
            title="Plantilla: ¿debe X entrar en el mercado Y, y cómo?",
            kp="Un caso de entrada en un mercado pregunta si entrar y cómo. El árbol tiene seis ramas: el mercado, la competencia, nuestro "
               "encaje, la economía, el modo de entrada y los riesgos. La cifra que suele decidir es la <b>cuota de equilibrio</b>: la cuota "
               "de mercado necesaria para cubrir los costes fijos de estar allí, comparada con la cuota que la empresa puede ganar de forma "
               "creíble.",
            fig=fig_entry_tree(),
            cap="El árbol de entrada en un mercado: cada rama con la herramienta de la asignatura que la responde y la cifra que calcular. "
                "La rama económica (resaltada) suele decidir el caso.",
            fig2=fig_entry_numbers(),
            cap2="Ejemplo resuelto: dimensionar el mercado de arriba abajo, calcular la cuota de equilibrio de cada modo de entrada y "
                 "compararla con la cuota que el plan puede ganar.",
            ft='Árbol de problemas de entrada: seis ramas, herramientas y cifras',
            side=[
                'Lee cada fila de izquierda a derecha: la rama, la herramienta de la asignatura que la responde (apartado) y la cifra que calcular con los anexos.',
                'La rama económica es el punto muerto (5.2.1) convertido en cuota: costes fijos / (margen unitario × unidades del mercado).',
                'El encaje usa VRIO (4.3.1) y la distancia CAGE (9.4.1); la rama del modo usa los modos de entrada de 9.3.1.',
            ],
            ft2='Ejemplo resuelto: tamaño del mercado y cuota de equilibrio por modo',
            side2=[
                'Dimensionamiento top-down como en 3.6.1: hogares × peso en el clima × tasa de compra × precio = 360 M€ al año.',
                'Línea roja: la cuota que necesita una filial propia (10%); verde: un distribuidor (4,2%). Barras: la cuota que el plan puede ganar.',
                'Menos costes fijos bajan la cuota de equilibrio: la misma lógica que el apalancamiento operativo (5.3.1).',
            ],
            figs=[
                dict(t='Beneficio por año: filial propia frente a distribuidor', fig=fig_entry_modes(),
                     cap='Las mismas cuotas de mercado pasan por los dos modos de entrada año a año, con la cuota a partir de la cual '
                         'compensa tener filial propia.',
                     side=[
                         'Cada barra es unidades × margen unitario − costes fijos, con las cuotas de la diapositiva anterior (2%, 5%, 8%).',
                         'El control propio cuesta aquí 8,1 M€ en tres años; primero un distribuidor y una filial propia por encima del 21,7% es una secuencia habitual (9.3.1).',
                         'Termoibérica usó tres modos a la vez: una adquisición en México, una filial propia en Chile y una empresa mixta al 50% en Marruecos (12.8.1).',
                     ]),
                dict(t='Punto muerto por tienda: la prueba de Portugal, 232 tickets al día', fig=fig_entry_shop(),
                     cap='Ejemplo resuelto 1 de esta unidad: tickets diarios de equilibrio de una tienda nueva frente a lo que vende una '
                         'tienda madura del mercado de origen.',
                     side=[
                         'La misma fórmula que en 5.2.1, por tienda y por día: costes fijos / contribución por ticket / días de apertura.',
                         'Compara el punto muerto con una referencia probada (las tiendas españolas), no con la esperanza: un 89% deja poco margen.',
                         'La franquicia traslada al socio los 300.000 € de costes fijos: la disyuntiva entre modos de entrada de 9.3.1 en una cifra.',
                     ]),
            ],
            how=[
                "Dibuja el árbol antes de leer los anexos en detalle y asigna una herramienta de la asignatura a cada rama: PESTEL y tamaño "
                "de mercado para el mercado; las cinco fuerzas para la competencia; VRIO y la distancia CAGE para el encaje de la empresa; el "
                "punto muerto y el VAN para la economía; los modos de entrada de la unidad 9 (exportación, licencia, franquicia, empresa "
                "mixta (joint venture), adquisición, filial propia) para el cómo; un DAFO breve para los riesgos. Responde las ramas que "
                "alimentan los anexos y salta las que no tienen datos.",
                "Ejemplo resuelto (segunda figura): 30 millones de hogares, un 40% en el clima objetivo y un 3% que compra una unidad cada "
                "año: 360.000 unidades × 1.000 € = 360 M€ al año. Una filial propia cuesta 5,4 M€ al año y gana 150 € por unidad, así que "
                "llega al punto muerto con 5,4 M / 150 = 36.000 unidades = 10,0% de cuota. El plan alcanza el 8% en el año 3: todavía una "
                "pérdida de (28.800 − 36.000) × 150 € = −1,1 M€. Con un distribuidor el coste fijo baja a 1,5 M€ y el margen unitario a "
                "100 €: punto muerto en 15.000 unidades = 4,2%, rentable desde el año 2 (18.000 × 100 € − 1,5 M€ = +0,3 M€). Las cifras "
                "eligen el modo de entrada.",
                "Preguntas típicas de examen: «¿Es atractivo el país Y?» (PESTEL, cinco fuerzas, tamaño y crecimiento), «¿Qué modo de "
                "entrada?» (control, compromiso de recursos, velocidad y riesgo de cada modo, ver 9.3), «¿Se ejecutó bien la entrada?» "
                "(Termoibérica: una adquisición en México, una filial propia en Chile, una empresa mixta al 50% en Marruecos). Una referencia "
                "pública: Walmart salió de Alemania en 2006 tras años de pérdidas frente a fuertes cadenas de descuento locales, con un modelo "
                "que no encajaba con los hábitos del país; el tamaño por sí solo no gana fuera.",
            ],
            trap="No respondas «sí, el mercado es grande». Un mercado grande con rivales locales fuertes y una cuota de equilibrio alta es una "
                 "mala entrada; uno pequeño donde la empresa puede ganar un 20% puede ser bueno. Compara siempre la cuota que necesitas con "
                 "la que puedes ganar.",
            more=qtable([
                ("¿Es atractivo el mercado Y?", "Tamaño y crecimiento con cifras, factores PESTEL como oportunidades o amenazas, las cinco fuerzas con un veredicto"),
                ("¿Debe entrar la empresa?", "Cuota de equilibrio frente a una cuota creíble en el año 3, plazo de recuperación (payback) y brechas de capacidades (VRIO, CAGE)"),
                ("¿Qué modo de entrada?", "Cada modo según control, recursos comprometidos, velocidad y riesgo; el que respaldan las cifras y las capacidades"),
                ("¿Fue acertado el modo de entrada? (Termoibérica)", "Por país: qué aportó el modo (velocidad, control, activos locales) y qué salió mal; una alternativa con su motivo"),
            ]),
            sm=["Mercado (PESTEL, tamaño) → competencia (cinco fuerzas) → encaje (VRIO, CAGE) → economía (cuota de equilibrio, VAN) → modo (9.3) → riesgos.",
                "Cuota de equilibrio = costes fijos / (contribución unitaria × unidades del mercado); compárala con una cuota creíble en el año 3.",
                "Menos costes fijos (distribuidor, socio) bajan la cuota de equilibrio: las cifras eligen el modo."],
            rule="Entra solo donde la cuota que puedes ganar supera la que necesitas.",
        )],
    ),
    dict(
        title="Fusiones y adquisiciones: comprar una empresa",
        lead="¿Debe la empresa comprar, y cuánto puede pagar? La respuesta es un puente de valor y un plan de integración.",
        mini=mini_ma(),
        gl="Precio máximo = valor independiente + VA de las sinergias − costes de integración; la integración decide si llegan las sinergias.",
        steps=[dict(
            id="u12-ma",
            title="Plantilla: ¿debe X comprar Y, y a qué precio?",
            kp="Un caso de adquisición pregunta si comprar y a qué precio. El árbol: el motivo estratégico, el valor independiente "
               "(standalone) de la empresa objetivo, las sinergias, el precio y la financiación, y los riesgos de integración. La ecuación "
               "central: <b>precio máximo = valor independiente + valor actual de las sinergias − costes de integración</b>; la prima pagada "
               "debe quedar por debajo de las sinergias netas.",
            fig=fig_ma_tree(),
            cap="El árbol de fusiones y adquisiciones con la herramienta y la cifra de cada rama; el precio y la financiación (resaltada) es "
                "donde se juntan las cifras.",
            fig2=fig_ma_numbers(),
            cap2="Ejemplo resuelto: el puente de valor desde el valor independiente hasta el precio máximo, frente al precio pagado.",
            ft='Árbol de problemas de M&A: motivo, valor, sinergias, precio, riesgos',
            side=[
                'El precio y la financiación (resaltada) es donde se juntan las ramas: el valor independiente más las sinergias netas fija el techo.',
                'Primero el motivo: comprar debe ser mejor que crear o aliarse (7.4.1); los tipos de sinergia son los de 7.5.1.',
                'Los riesgos de integración se responden con las 7S (10.2.1) y Lewin (10.4.1): ahí fracasan la mayoría de las operaciones.',
            ],
            ft2='Ejemplo resuelto: puente de valor de 100 M€ a un techo de 148 M€',
            side2=[
                'Lee las barras de izquierda a derecha: valor independiente, más el VA de cada sinergia, menos los costes de integración, que se pagan una vez.',
                'VA de una sinergia = importe anual después de impuestos / tasa de descuento, una renta perpetua como en el VAN de 5.4.1.',
                "La diferencia entre el valor máximo (148) y el precio (130) es lo que se quedan los accionistas del comprador: 18 M€.",
            ],
            figs=[
                dict(t='Prueba de la prima: ¿son demasiado 200 M€ por la empresa objetivo?', fig=fig_ma_premium(),
                     cap='Ejemplo resuelto 2 de esta unidad: la prima pedida frente a las sinergias netas, y el precio máximo que resulta.',
                     side=[
                         "El valor independiente sale de un múltiplo del EBITDA, como en la segunda rama del árbol; la prima es el precio por encima de él.",
                         'Si la prima consume más del 100% de las sinergias netas, el vendedor se lleva todo el valor y más.',
                         'La misma prueba que el puente de sinergias de 7.5.1: el precio debe quedar por debajo del valor independiente más las sinergias netas.',
                     ]),
            ],
            how=[
                "Empieza por el porqué: ¿es mejor comprar que crear o aliarse (7.4)? Comprar es rápido y da control, pero es caro y difícil "
                "de integrar. Después valora la empresa objetivo por sí sola: su mercado (cinco fuerzas, crecimiento), su posición (cuota, "
                "BCG o GE) y sus beneficios (árbol de rentabilidad, EBITDA × un múltiplo del sector). Después enumera las sinergias por tipo, "
                "como en tu marco: de costes (personal, TI, centros, escala de compras), de ingresos (vender las dos gamas en las dos redes, "
                "países nuevos) y otras (reputación, estabilidad, diversificación).",
                "Ejemplo resuelto (segunda figura): valor independiente de 100 M€. Unas sinergias de costes de 4 M€ al año después de "
                "impuestos con una tasa de descuento del 10% valen 4 / 0,10 = 40 M€; unas sinergias de ingresos de 2 M€ al año, 20 M€; unos "
                "costes de integración de 12 M€. Precio máximo = 100 + 40 + 20 − 12 = 148 M€. Una oferta con una prima del 30% (130 M€) deja "
                "18 M€ a los accionistas del comprador; si solo llega la mitad de las sinergias de ingresos, 8 M€. Las sinergias de ingresos "
                "son las menos seguras, así que hay que ponderarlas a la baja.",
                "Preguntas típicas de examen: «¿Debe X comprar Y?», «¿Qué sinergias hay?», «¿Cuáles son los riesgos?», «¿Cómo la "
                "integrarías?». La integración es donde fracasan la mayoría de las operaciones: usa las 7S (dos culturas, dos sistemas, quién "
                "manda) y Lewin. Termoibérica compró Climas del Norte por 11 M€ por velocidad y por su red de promotores, y después le dio un "
                "producto que esos promotores no querían: un motivo sólido y una mala integración. Las compras de Pixar (2006), Marvel (2009) "
                "y Lucasfilm (2012) por parte de Disney son la referencia del curso para comprar capacidades y contenidos en vez de crearlos.",
            ],
            trap="Si pagas una prima igual a todas las sinergias, todo el valor va a los accionistas del vendedor. Y no cuentes las sinergias "
                 "de ingresos al 100%: dependen de los clientes, de los rivales y de una integración sin problemas.",
            more=qtable([
                ("¿Debe la empresa comprar Y?", "Motivo frente a crear o aliarse; valor independiente; sinergias netas frente a la prima; veredicto con un precio máximo"),
                ("¿Qué sinergias hay?", "De costes, de ingresos y otras, cada una con una cifra en € o al menos un orden de magnitud, y su probabilidad"),
                ("¿Cuáles son los riesgos?", "Pagar de más, financiación, integración (cultura, personas, sistemas), reacción de clientes y rivales, autoridades de competencia"),
                ("¿Cómo la integrarías?", "Quién lidera, qué se fusiona y qué se mantiene separado, 7S de la empresa combinada, plan de Lewin con fechas"),
            ]),
            sm=["Motivo (crear, aliarse o comprar) → valor independiente → sinergias (costes, ingresos, otras) → precio → riesgos de integración.",
                "Precio máximo = independiente + VA de las sinergias − integración; VA = sinergia anual después de impuestos / tasa de descuento.",
                "La integración (7S, Lewin) decide si llegan las sinergias."],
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
            kp="Un caso de rentabilidad pregunta por qué caen los beneficios y cómo subirlos. Primero comprueba si sufre todo el sector o "
               "solo la empresa; después divide el beneficio en ingresos (clientes × frecuencia × gasto) y costes (fijos y variables) hasta "
               "encontrar el factor que se movió. Solo entonces propón palancas, y solo las que encajan con la estrategia competitiva de la "
               "empresa.",
            fig=fig_profit_tree(),
            cap="El árbol de rentabilidad de tu marco, con la herramienta de la asignatura y la cifra de cada rama. Los ingresos (resaltados) "
                "son donde la mayoría de los casos de examen esconden la causa.",
            fig2=fig_profit_numbers(),
            cap2="Ejemplo resuelto: el árbol de rentabilidad con los valores del año 1 y del año 2 (izquierda) y el puente de beneficio factor "
                 "a factor (derecha).",
            ft='Árbol de problemas de rentabilidad: el nodo que se movió',
            side=[
                'Primera rama, ¿nosotros o el sector? El benchmarking (4.4.1) y las cinco fuerzas (3.3.1) dicen si los rivales también sufren.',
                'Los ingresos (resaltados) se dividen como en el árbol de rentabilidad de 5.1.1: clientes × frecuencia × gasto por compra.',
                'Las palancas van al final y deben encajar con la estrategia genérica (6.1.1): quien se diferencia rara vez empieza bajando precios.',
            ],
            ft2='Ejemplo resuelto: árbol y puente de beneficio, de 3,0 a 1,0 M€',
            side2=[
                'Las hojas rojas se movieron: visitas por cliente y gasto por visita. Las grises no cambiaron, así que no son la causa.',
                'El puente valora cada factor: −0,9 visitas, −0,9 gasto, −0,2 fijos. 1,8 de los 2,0 perdidos es comercial.',
                "El mismo desglose que el árbol de rentabilidad de Café Brisa en 5.1.1.",
            ],
            figs=[
                dict(t='Comprobar una bajada de precio: el volumen para quedar igual', fig=fig_price_cut(),
                     cap='Una bajada del 10% en el ejemplo resuelto y después el volumen extra que necesita cualquier bajada cuando el '
                         'margen de contribución es del 45%.',
                     side=[
                         'La contribución perdida por visita debe recuperarse en volumen: necesario = m / (m − bajada) − 1.',
                         "La filial mexicana de Termoibérica compró volumen con descuentos del 30% y acabó con un margen del −8,5% (12.8.1).",
                         "La reacción de los rivales lo decide: con una rivalidad fuerte (3.3.1), una bajada igualada no trae ningún volumen extra.",
                     ]),
                dict(t='Comprobar la exposición: GAO de 4 y margen de seguridad del 25%', fig=fig_dol_check(),
                     cap='Ejemplo resuelto 3 de esta unidad: cómo una caída del volumen del 10% se convierte en una caída del beneficio '
                         'del 40%, y cuánto pueden caer las ventas antes de entrar en pérdidas.',
                     side=[
                         'GAO (grado de apalancamiento operativo) = contribución / beneficio (5.3.1): con estos costes fijos, cada 1% de volumen mueve el beneficio un 4%.',
                         'Margen de seguridad = (ventas − ventas de equilibrio) / ventas = 1 / GAO; ventas de equilibrio como en 5.2.1.',
                         'Los sectores con un 70% de costes fijos, más o menos, conviven con un GAO alto: aerolíneas (11.1.1) y logística (11.2.1).',
                     ]),
            ],
            how=[
                "Paso uno, ¿nosotros o el sector?: compara el margen de la empresa con el de sus rivales (benchmarking, cinco fuerzas, ciclo "
                "de vida). Si caen todos, la causa es externa (nuevos entrantes, sustitutivos, una guerra de precios) y la respuesta es "
                "estratégica; si solo cae la empresa, la causa es interna. Paso dos, el árbol de rentabilidad (5.1): ingresos = clientes × "
                "compras por cliente × gasto por compra; costes = fijos + variable unitario × unidades. Compara cada nodo en el tiempo o "
                "frente a un rival.",
                "Ejemplo resuelto (segunda figura): los clientes se mantienen en 100.000, las visitas por cliente bajan de 10 a 9 y el gasto "
                "por visita de 20 € a 19 €; el coste variable sigue en 11 € por visita y los costes fijos suben de 6,0 M€ a 6,2 M€. El "
                "beneficio cae de 3,0 M€ a 1,0 M€: −0,9 por menos visitas (100.000 visitas × 9 € de contribución perdida), −0,9 por menor "
                "gasto (900.000 visitas × 1 €) y −0,2 por los costes fijos. El problema es comercial; recortar costes trataría el nodo "
                "equivocado.",
                "Las palancas deben encajar con la estrategia (6.1, 6.4): quien se diferencia sube la frecuencia y el gasto (fidelización, "
                "packs, venta cruzada, versiones premium) antes de bajar precios; un líder en costes ataca los costes unitarios (compras, "
                "escala, procesos). Comprueba cualquier bajada de precio: una bajada del 10% lleva la contribución por visita de 9 € a 7 €, "
                "así que las visitas deben subir 9 / 7 − 1 = 29% solo para quedar igual. La filial mexicana de Termoibérica es la "
                "advertencia: el volumen comprado con descuentos del 30% acabó en un margen del −8,5%. Preguntas típicas de examen: «¿Por "
                "qué ha caído el margen?», «Propón tres medidas», «¿Es buena idea bajar el precio?».",
            ],
            trap="No saltes a «recortar costes». Encuentra primero el factor que se movió y vigila el denominador: un margen en % que cae "
                 "puede venir de costes más altos o de precios más bajos, y necesitan remedios opuestos.",
            more=qtable([
                ("¿Por qué han caído los beneficios?", "Comprobación sector frente a empresa; árbol de rentabilidad con cifras; un puente del beneficio del año pasado al de este año"),
                ("Propón medidas para mejorar la rentabilidad", "Dos o tres palancas sobre el nodo que se movió, cada una con su efecto en € y su encaje con la estrategia"),
                ("¿Es buena idea bajar el precio?", "Volumen necesario = contribución antigua / contribución nueva − 1; elasticidad; reacción de los rivales (cinco fuerzas)"),
                ("¿Está la empresa demasiado expuesta a una caída de las ventas?", "GAO = contribución / beneficio; volumen de equilibrio y margen de seguridad"),
            ]),
            sm=["¿Nosotros o el sector? (benchmarking, cinco fuerzas) → árbol de ingresos → costes variables → costes fijos → palancas que encajan con la estrategia.",
                "Puente del cambio de beneficio factor a factor: volumen, precio o gasto, coste variable, coste fijo.",
                "Una bajada de precio del 10% con un margen de contribución del 45% necesita un +29% de volumen solo para quedar igual."],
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
            kp="Un caso de crecimiento pregunta cómo pasar de los ingresos de hoy a un objetivo. Mide la <b>brecha de crecimiento</b> entre "
               "el objetivo y adonde lleva la inercia, y después llénala con opciones de la matriz de Ansoff (penetración, desarrollo de "
               "productos, desarrollo de mercados, diversificación), cada una dimensionada, ponderada por riesgo y con un método (orgánico, "
               "alianza o adquisición).",
            fig=fig_growth_tree(),
            cap="El árbol de crecimiento con la herramienta y la cifra de cada rama; la brecha de crecimiento (resaltada) enmarca todo lo demás.",
            fig2=fig_growth_numbers(),
            cap2="Ejemplo resuelto: la inercia y tres opciones de Ansoff llenan una brecha de 68 M€ hasta un objetivo de 300 M€.",
            ft='Árbol de crecimiento: la brecha, dónde, qué negocios, cómo, riesgos',
            side=[
                'La brecha de crecimiento (resaltada) enmarca el caso: el objetivo menos adonde llevan los ingresos solo con la inercia.',
                'Dónde crecer usa Ansoff (7.1.1); qué negocios reciben el dinero, la BCG (4.5.1) y la McKinsey/GE (4.6.1).',
                'Cómo: orgánico, alianza o adquisición (7.4.1); para países nuevos, los modos de entrada de 9.3.1.',
            ],
            ft2='Ejemplo resuelto: cerrar una brecha de 68 M€ hasta 300 M€',
            side2=[
                'Las barras grises son la inercia (3% al año durante cinco años); las de color son opciones de Ansoff ponderadas por riesgo.',
                'El desarrollo de mercados cuenta 30 M€ × 70% = 21 M€: pondera cada opción por su probabilidad antes de sumar.',
                'Faltan 2 M€: añade una opción pequeña o acepta 298 M€. Un objetivo que ningún conjunto de opciones alcanza no es SMART (2.2.1).',
            ],
            figs=[
                dict(t='Opciones de Ansoff dimensionadas y ponderadas: de 80 a 120 M€', fig=fig_growth_ansoff(),
                     cap='Ejemplo resuelto 4 de esta unidad: cada opción en la matriz de Ansoff con su valor ponderado por riesgo, y la '
                         'barra de hoy al objetivo.',
                     side=[
                         'Cada celda: euros si sale bien × probabilidad. El riesgo sube de la penetración (abajo a la izquierda) a la diversificación (7.1.1).',
                         'La diversificación queda vacía: solo se va allí con un vínculo de capacidades (7.3.1) cuando las celdas más seguras no llenan la brecha.',
                         'El país nuevo aporta el 46% de las opciones: aplícale la plantilla de entrada en un mercado (12.1.1).',
                     ]),
            ],
            how=[
                "Primero la brecha: con unos ingresos de 200 M€, una inercia del 3% al año y un objetivo de 300 M€ en cinco años, la inercia "
                "da 200 × 1,03⁵ = 232 M€ y la brecha es de 68 M€. Después enumera opciones en la matriz de Ansoff (7.1), de menos a más "
                "arriesgada: penetración (más de lo mismo a los mismos clientes), desarrollo de productos, desarrollo de mercados (países o "
                "segmentos nuevos, unidad 9) y diversificación (7.3). Dimensiona cada una con el tamaño de mercado (3.6) y una cuota creíble.",
                "Pondera cada opción por su probabilidad y súmalas hasta cerrar la brecha (segunda figura): penetración 20 M€, productos "
                "nuevos 25 M€, mercados nuevos 30 M€ × 70% = 21 M€, en total 66 M€ frente a una brecha de 68 M€. Después elige el método "
                "(7.4): orgánico cuando la empresa tiene las capacidades y el tiempo, una alianza cuando necesita los activos de un socio y "
                "quiere compartir el riesgo, una adquisición cuando la velocidad importa y existe una empresa objetivo. Comprueba el encaje "
                "con la cartera (BCG, GE), las capacidades (VRIO) y la financiación (VAN por iniciativa).",
                "Preguntas típicas de examen: «¿Qué opciones de crecimiento tiene la empresa?» (Ansoff con ejemplos del caso), «¿Orgánico o "
                "adquisición?», «¿Qué negocios deben recibir la inversión?» (cartera). Referencias públicas: Amazon empezó vendiendo libros "
                "por internet en 1995 y después añadió categorías (desarrollo de productos), países (desarrollo de mercados) y servicios en la "
                "nube con AWS (diversificación); Inditex creció sobre todo por desarrollo de mercados, llevando la misma fórmula de Zara de un "
                "país a otro.",
            ],
            trap="No recites las cuatro celdas de Ansoff como teoría: cada opción necesita un tamaño en euros, una probabilidad, un método y "
                 "un motivo por el que la empresa puede ganarla. La diversificación es la celda más arriesgada: justifica el vínculo con las "
                 "capacidades actuales.",
            more=qtable([
                ("¿Qué opciones de crecimiento tiene la empresa?", "Ansoff con un ejemplo del caso por celda, cada uno dimensionado en € y ordenado por riesgo"),
                ("¿Orgánico, alianza o adquisición?", "Control, velocidad, coste y riesgo de cada método para la opción elegida; las capacidades que le faltan a la empresa"),
                ("¿Qué negocios deben financiarse?", "Posición BCG o GE de cada unidad, con cifras; invertir, mantener, cosechar o desinvertir"),
                ("¿Es realista el objetivo de crecimiento?", "Brecha frente a inercia; opciones ponderadas por riesgo; qué tiene que cumplirse en cada una"),
            ]),
            sm=["Brecha = objetivo − base × (1 + g)ⁿ; llénala con opciones de Ansoff, cada una dimensionada y ponderada por riesgo.",
                "Después el método: orgánico, alianza o adquisición (control, velocidad, coste, riesgo).",
                "Comprueba el encaje: cartera (BCG, GE), capacidades (VRIO), financiación (VAN)."],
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
            kp="Un caso de modelo de negocio compara dos formas de ganar dinero (venta de un producto o suscripción, stock propio o "
               "marketplace, tiendas propias o franquicias). Compáralos por la lógica de ingresos, la lógica de costes, el valor del ciclo de "
               "vida frente al coste de captación, la escalabilidad y el riesgo, y el encaje con la estrategia. Las ratios clave: "
               "<b>LTV/CAC</b>, el plazo de recuperación en meses y los clientes de equilibrio.",
            fig=fig_bm_tree(),
            cap="El árbol de modelos de negocio con la herramienta y la cifra de cada rama; el valor del ciclo de vida (resaltado) suele decidirlo.",
            fig2=fig_bm_numbers(),
            cap2="Ejemplo resuelto: una venta única frente a una suscripción, por cliente, con una prueba de estrés del abandono.",
            ft='Árbol de modelos de negocio: ingresos, costes, LTV, escala, encaje',
            side=[
                'Describe cada modelo con el lienzo (2.6.1) o los modelos del MIT CISR (8.1.1) antes de ponerle cifras.',
                'El valor del ciclo de vida (resaltado) suele decidirlo: LTV = contribución anual / abandono, como en 5.5.1.',
                'Escala y riesgo: clientes de equilibrio = costes fijos / contribución por cliente (5.2.1).',
            ],
            ft2='Ejemplo resuelto: LTV frente a CAC, venta única o suscripción',
            side2=[
                'Barras azules: lo que vale un cliente durante su vida; naranjas: lo que cuesta ganar uno. La ratio está en la etiqueta.',
                'La suscripción con un 40% de abandono: el LTV baja de 576 € a 360 € y la ratio a 2,4. El abandono es la hipótesis que hay que estresar.',
                'La economía de las suscripciones y las plataformas está en 8.2.1; Netflix y Adobe son las referencias públicas.',
            ],
            figs=[
                dict(t='¿Cuota o bono? Una cadena de gimnasios, por cliente', fig=fig_bm_gym(),
                     cap='Ejemplo resuelto 6 de esta unidad: los dos modelos calculados por cliente, con una prueba de estrés del '
                         'abandono para la cuota.',
                     side=[
                         'Columnas: el cálculo paso a paso. Barras: LTV frente a CAC en cada caso, con la ratio debajo.',
                         'Una ratio cercana a 4 es sana en los dos (a partir de 3, más o menos, 5.5.1); después deciden el valor por cliente y el calendario de caja.',
                         'Con un 6% de abandono mensual un socio se queda 16,7 meses, no 25: la retención es el KPI del cuadro de mando integral (Balanced Scorecard, 10.7.1).',
                     ]),
            ],
            how=[
                "Describe cada modelo en el lienzo de modelo de negocio (2.6) o, si es digital, con los modelos del MIT CISR (8.1): quién "
                "paga, por qué, con qué frecuencia y por qué canal. Después pon cifras a un cliente de cada modelo: ingresos al año, margen de "
                "contribución, coste de adquisición de cliente (CAC) y cuánto tiempo se queda el cliente (abandono).",
                "Ejemplo resuelto (segunda figura): el modelo A vende un aparato de 600 € con un margen del 30%: 180 € por cliente, una sola "
                "vez, con un CAC de 60 € (LTV/CAC = 3,0, caja en la venta). El modelo B cobra 20 € al mes con un margen del 60%: 144 € al "
                "año; con un abandono anual del 25%, un cliente se queda cuatro años, así que LTV = 144 / 0,25 = 576 € con un CAC de 150 € "
                "(3,8), pero el CAC se recupera solo al cabo de 150 / 12 = 12,5 meses. Con una plataforma de 3 M€, B llega al punto muerto con "
                "3 M / 144 = 20.833 suscriptores; si el abandono sube al 40%, el LTV cae a 360 € y la ratio a 2,4. B crea más valor por "
                "cliente, pero necesita caja y es muy sensible al abandono.",
                "Preguntas típicas de examen: «Compara los dos modelos», «¿Cuál debe adoptar la empresa?», «¿Qué riesgos tiene pasar a B?». "
                "Añade la visión competitiva: qué modelo usan los rivales y cómo reaccionarán (cinco fuerzas, plataformas 8.2). Referencias "
                "públicas: Netflix pasó del envío de DVD por correo a las suscripciones de streaming, y Adobe pasó su Creative Suite de "
                "licencias a la suscripción Creative Cloud en 2013.",
            ],
            trap="No compares el ingreso por venta: una suscripción parece pequeña al mes y grande a lo largo de toda la relación. Compara el "
                 "valor de un cliente (LTV) con lo que cuesta ganarlo (CAC), y la caja necesaria mientras crece la base.",
            more=qtable([
                ("Compara los dos modelos de negocio", "Descripción de cada uno con el lienzo o la DBM; economía por cliente; LTV/CAC y plazo de recuperación lado a lado"),
                ("¿Qué modelo debe adoptar la empresa?", "El de mejor LTV/CAC que la empresa pueda financiar y ejecutar; la hipótesis clave y su prueba de estrés"),
                ("¿Qué riesgos tiene el nuevo modelo?", "Abandono, necesidades de caja, canibalización del modelo antiguo, reacción de los rivales, dependencia de plataformas"),
            ]),
            sm=["Por cliente: ingresos al año, contribución, CAC, abandono → LTV = contribución anual / abandono.",
                "Compara LTV/CAC (a partir de 3, más o menos, es sano), plazo de recuperación en meses y clientes de equilibrio = fijos / contribución.",
                "Estresa la hipótesis clave (el abandono) y añade cómo reaccionarán los rivales."],
            rule="Compara modelos por cliente: LTV frente a CAC, y después caja y riesgo.",
        )],
    ),
    dict(
        title="Cadena de suministro y operaciones (OEE)",
        lead="Problemas de coste o de servicio a lo largo de la cadena: sigue el flujo de los pedidos a la entrega y busca primero la "
             "capacidad oculta.",
        mini=mini_ops(),
        gl="Pedidos → aprovisionamiento → producción → distribución; OEE = disponibilidad × rendimiento × calidad muestra la capacidad oculta.",
        steps=[dict(
            id="u12-operations",
            title="Plantilla: ¿cómo reducimos costes o servimos mejor?",
            kp="Un caso de operaciones pregunta cómo reducir costes o mejorar el servicio a lo largo de la cadena de suministro: demanda, "
               "aprovisionamiento, producción y distribución. En producción la cifra clave es el <b>OEE</b> (eficiencia global del equipo) "
               "= disponibilidad × rendimiento × calidad: la parte del tiempo planificado que produce unidades buenas.",
            fig=fig_ops_tree(),
            cap="El árbol de la cadena de suministro de tu marco con la herramienta y la cifra de cada rama; la producción (resaltada) "
                "contiene el OEE.",
            fig2=fig_ops_numbers(),
            cap2="Ejemplo resuelto: cómo 8.000 horas planificadas se quedan en 5.168 horas buenas, y cuánto vale un mejor rendimiento.",
            ft='Árbol de operaciones: demanda, compras, producción, distribución',
            side=[
                'Sigue el flujo físico, como en la cadena de valor (4.2.1): en cada etapa pregunta coste por unidad, tiempo y calidad.',
                'La producción (resaltada) contiene el OEE; el aprovisionamiento usa el poder de los proveedores (3.3.1); fabricar o comprar, los costes de transacción (7.2.1).',
                'El nivel de servicio alimenta la perspectiva de procesos internos de un cuadro de mando integral (10.7.1).',
            ],
            ft2='Ejemplo resuelto: cascada del OEE hasta 5.168 horas buenas',
            side2=[
                'Cada fila quita una pérdida: paradas (disponibilidad), ciclos lentos (rendimiento), desechos (calidad). En verde, las horas buenas.',
                'OEE = 0,85 × 0,80 × 0,95 = 64,6%; se suele citar un 85% como nivel de clase mundial, así que aquí hay capacidad oculta.',
                'El OEE también aparece con los KPI de planta de 5.6.1.',
            ],
            figs=[
                dict(t='¿Segunda línea o mejor OEE? Antes y después', fig=fig_ops_line(),
                     cap='Ejemplo resuelto 5 de esta unidad: el OEE de una línea antes y después de corregir paradas y desechos, frente '
                         'a un 10% más de demanda.',
                     side=[
                         'Fila de arriba, hoy; fila de abajo, tras la mejora: solo cambian la disponibilidad y la calidad; las celdas verdes son las palancas.',
                         'Horas buenas = horas planificadas × OEE: 4.162 hoy y 4.598 después, más que las 4.578 que necesita una demanda un 10% mayor.',
                         'Capacidad oculta antes que inversión: una segunda línea pasa a la prueba del VAN (5.4.1) solo si el OEE no puede cerrar la brecha.',
                     ]),
            ],
            how=[
                "Sigue el flujo, como en la cadena de valor (4.2): pedidos (cuántos, cuánto varían), aprovisionamiento (cuántos proveedores "
                "y dónde; precio, calidad, disponibilidad; el poder de los proveedores de las cinco fuerzas), producción (capacidad, "
                "eficiencia, envasado) y distribución (transporte propio o externalizado, coste de almacenaje, daños, última milla). En cada "
                "etapa pregunta coste por unidad, tiempo y calidad. Las decisiones de fabricar o comprar usan los costes de transacción (7.2).",
                "Ejemplo resuelto (segunda figura): una línea planificada para 8.000 horas funciona 6.800 (disponibilidad del 85%), al 80% de "
                "su velocidad nominal (rendimiento) y con un 5% de desechos (calidad del 95%): OEE = 0,85 × 0,80 × 0,95 = 64,6%. Subir el "
                "rendimiento al 90% da un 72,7%, un 12,5% más de producción buena sin una línea nueva. Se suele citar un OEE de clase mundial "
                "en torno al 85%: la diferencia muestra cuánta capacidad hay oculta en la planta antes de cualquier inversión.",
                "Preguntas típicas de examen: «¿Cómo puede la empresa reducir sus costes operativos?», «¿Debe externalizar la logística?», "
                "«¿Por qué llegan tarde las entregas?». Une la respuesta a la estrategia competitiva: un líder en costes empuja el OEE y la "
                "escala de compras; quien se diferencia paga por velocidad y fiabilidad. El problema chileno de Termoibérica es de "
                "distribución: de 10 a 14 semanas desde Paterna y sin repuestos en el país. Inditex es la referencia pública de velocidad: "
                "buena parte de su producción se fabrica cerca de España y las tiendas reciben género nuevo dos veces por semana.",
            ],
            trap="No conviertas directamente la capacidad ociosa en ingresos: una planta con un OEE del 65% puede fabricar más, pero venderlo "
                 "puede exigir precios más bajos. Y no recortes el stock a ciegas: en un negocio de servicio, los repuestos en el país son lo "
                 "que retiene a los clientes (Termoibérica, Chile).",
            more=qtable([
                ("¿Cómo se pueden reducir los costes operativos?", "Coste por etapa de la cadena; OEE antes que inversión; compras (poder de los proveedores, renegociación); cada palanca en €"),
                ("¿Fabricar o comprar (externalizar la logística)?", "Costes de transacción: especificidad de los activos, incertidumbre, frecuencia; coste por entrega propio frente a externalizado; control perdido"),
                ("¿Por qué es malo el servicio?", "Plazo de entrega y reclamaciones por etapa; dónde está el retraso; política de stock y repuestos; indicadores de procesos del CMI"),
            ]),
            sm=["Pedidos → aprovisionamiento → producción → distribución; en cada etapa: coste por unidad, tiempo, calidad.",
                "OEE = disponibilidad × rendimiento × calidad; 0,85 × 0,80 × 0,95 = 64,6%.",
                "Fabricar o comprar con los costes de transacción; poder de los proveedores con las cinco fuerzas."],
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
            kp="Un caso de lanzamiento pregunta si un producto nuevo o una startup tiene sentido y cómo probarlo de forma barata. El árbol: "
               "el problema y el cliente, el tamaño del mercado (TAM, SAM, SOM), la ventaja del producto, la economía unitaria, la salida "
               "al mercado y el plan de validación. La respuesta de Lean Startup es poner a prueba la hipótesis más arriesgada con un "
               "<b>MVP</b> (producto mínimo viable) y un umbral que diga perseverar o pivotar.",
            fig=fig_launch_tree(),
            cap="El árbol de lanzamiento con la herramienta y la cifra de cada rama; la validación (resaltada) es lo que añade el módulo de "
                "Lean Startup de la asignatura.",
            fig2=fig_launch_numbers(),
            cap2="Ejemplo resuelto: dimensionar la oportunidad en tres capas frente al punto muerto (izquierda) y probarla con un MVP y "
                 "umbrales fijados de antemano (derecha).",
            ft='Árbol de lanzamiento: problema, tamaño, ventaja, economía, prueba',
            side=[
                'La validación (resaltada) es el paso de Lean Startup (2.5.1): un MVP y un umbral fijado antes de la prueba.',
                'El tamaño de mercado en tres capas, TAM, SAM y SOM, con los métodos de dimensionamiento de 3.6.1.',
                'La ventaja del producto frente a los sustitutivos: el lienzo estratégico y el ERRC del océano azul (6.5.1).',
            ],
            ft2='Ejemplo resuelto: TAM, SAM, SOM y los umbrales del MVP',
            side2=[
                'Cajas anidadas: el TAM, después la parte que el modelo puede atender (SAM) y luego la cuota que puede ganar en el año 3 (SOM).',
                'Comercios de equilibrio = costes fijos / contribución por comercio (5.2.1): 8.000, por debajo del SOM de 9.600.',
                'Derecha: crear, medir, aprender con umbrales fijos: perseverar con un 8% o más, iterar entre el 4% y el 8%, pivotar por debajo del 4%.',
            ],
            figs=[
                dict(t='Gráfico de punto muerto: 8.000 comercios frente a un SOM de 9.600', fig=fig_launch_be(),
                     cap="Las líneas de ingresos y costes de la startup: dónde se cruzan, y qué ganan el SOM del año 3 y una cuota menor.",
                     side=[
                         'Azul: ingresos; rojo: coste total (2,4 M€ fijos más 300 € por comercio). A la derecha de 8.000 comercios, la distancia entre ambas es beneficio.',
                         'Solo 1.600 comercios de margen: con el 1,5% del SAM en vez del 2%, la startup pierde 0,24 M€ al año.',
                         'El mismo gráfico que en 5.2.1; la hipótesis de cuota es lo que el MVP y sus umbrales (2.5.1) deben demostrar.',
                     ]),
            ],
            how=[
                "Empieza por el problema del cliente y la propuesta de valor (Lean Canvas, 2.6): quién tiene el problema, cómo lo resuelve "
                "hoy, cuánto pagaría. Dimensiona el mercado en tres capas: TAM (todos los que podrían comprar), SAM (los que el modelo y el "
                "canal pueden alcanzar) y SOM (la cuota que la empresa puede ganar en tres años). Sitúa el producto frente a los sustitutivos "
                "con el lienzo estratégico y el ERRC (6.5).",
                "Ejemplo resuelto (segunda figura): 1,2 millones de pequeños comercios × 600 € al año = 720 M€ de TAM; el 40% tiene datáfono "
                "y vende online: SAM de 288 M€; el 2% del SAM en el año 3 = 9.600 comercios = 5,8 M€ de SOM. Con 2,4 M€ de costes fijos y "
                "300 € de contribución por comercio al año, el punto muerto está en 8.000 comercios: el SOM lo supera en un 20%. El MVP: 200 "
                "comercios piloto durante tres meses; perseverar si al menos el 8% de las pruebas gratuitas pasa a pago, iterar entre el 4% y "
                "el 8%, pivotar por debajo del 4%.",
                "Preguntas típicas de examen: «¿Es viable el modelo de negocio?», «¿Cómo lo validarías antes de invertir?» (crear, medir, "
                "aprender; MVP; 2.5), «¿Qué tipo de innovación es?». Un MVP público clásico: Zappos probó la demanda de zapatos por internet "
                "publicando fotos de zapatos de tiendas locales y comprando un par solo cuando llegaba un pedido. El Bulli, el caso del curso "
                "del módulo 1, es la lección contraria: una innovación de primer nivel mundial que el restaurante, por sí solo, no conseguía "
                "pagar.",
            ],
            trap="El TAM no es tu mercado. Basa el plan en el SOM, muestra por qué esa cuota es creíble (canal, CAC) y di qué resultado del "
                 "MVP te haría parar: una prueba sin umbral de salida no es una prueba.",
            more=qtable([
                ("¿Es viable el negocio?", "Pruebas del problema y de la disposición a pagar (DAP); SOM frente a clientes de equilibrio; LTV/CAC; meses de caja"),
                ("¿Cómo lo validarías?", "La hipótesis más arriesgada, el MVP que la pone a prueba, la métrica y los umbrales para perseverar, iterar o pivotar"),
                ("¿Cómo debe llegar a los clientes?", "Primer segmento, canal y CAC por canal; socios (socios clave del lienzo)"),
            ]),
            sm=["Problema → TAM/SAM/SOM → ventaja frente a sustitutivos → economía unitaria → canal → MVP con un umbral.",
                "Clientes de equilibrio = costes fijos / contribución por cliente; compáralos con el SOM.",
                "Perseverar, iterar o pivotar según una cifra fijada antes de la prueba."],
            rule="Dimensiona el SOM, no el TAM, y pon a prueba primero la hipótesis más arriesgada.",
        )],
    ),
    dict(
        title="Un plan que no da resultados",
        lead="El tipo de caso de Termoibérica: diagnostica la brecha, averigua si falló la estrategia o la ejecución, corrige ambas y "
             "después mide.",
        mini=mini_turn(),
        gl="Real frente a plan → estrategia o ejecución (7S) → corrección de la estrategia y plan de cambio → cuadro de mando con regla de salida.",
        steps=[dict(
            id="u12-turnaround",
            title="Plantilla: el plan no da resultados, ¿por qué y qué hacemos ahora?",
            kp="El tipo de caso de Termoibérica: un plan aprobado hace años no da resultados. La plantilla tiene cuatro pasos: "
               "<b>diagnosticar</b> la brecha (real frente a plan por unidad), encontrar la <b>causa</b> (estrategia errónea, ejecución "
               "errónea o ambas, con las 7S), <b>corregirla</b> (una decisión estratégica y un plan de implantación) y <b>controlarla</b> (un "
               "cuadro de mando con metas y una regla de salida por unidad).",
            fig=fig_turn_tree(),
            cap="El árbol de reconducción (turnaround) con la herramienta y la cifra de cada rama; la ejecución (resaltada) es donde el caso "
                "Termoibérica pone la mayoría de sus puntos.",
            fig2=fig_turn_numbers(),
            cap2="Termoibérica pasada por la plantilla: cuatro etapas con las cifras del caso y una decisión para cada país.",
            ft='Árbol de reconducción: brecha, estrategia o ejecución, solución',
            side=[
                'La ejecución (resaltada) es donde Termoibérica pone más puntos: las 7S (10.2.1) encuentran los eslabones débiles.',
                'El encaje de la estrategia se comprueba con las cinco fuerzas (3.3.1) y la matriz de internacionalización (9.2.1).',
                'El control cierra el ciclo: sistemas de control (10.6.1) y un cuadro de mando integral con una regla de salida (10.7.1).',
            ],
            ft2='Termoibérica en la plantilla: brecha, 7S, solución, control',
            side2=[
                'Arriba: las cuatro etapas con las cifras del caso. Abajo: una decisión por país, porque cada uno falló de forma distinta.',
                'La matriz de 10.1.1 sitúa el caso: una estrategia que no encajaba, mal ejecutada.',
                'El abandono y el cambio de modo vienen de 7.6.1 y 9.3.1; el plan de cambio sigue a Lewin (10.4.1).',
            ],
            figs=[
                dict(t="La brecha de Termoibérica, unidad a unidad: plan, real, beneficio", fig=fig_turn_gap(),
                     cap='El paso de diagnóstico con las cifras del caso: cumplimiento y margen por país, y el beneficio que cada unidad '
                         'suma o resta.',
                     side=[
                         'Barras discontinuas: plan; macizas: real. Cumplimiento = real / plan, el primer cálculo de 1.4.1.',
                         "Beneficio por unidad = ventas × margen: los tres países restan 1,8 M€ a los 19,4 M€ de Iberia.",
                         'El exterior pesa un 9,9% de las ventas frente al 18% previsto y al objetivo del 30% para 2027 (1.4.1, 10.7.1).',
                     ]),
            ],
            how=[
                "Diagnostica con tres cálculos (1.4): cumplimiento = real / plan por unidad (México 12,4 / 24 = 52%, Chile 68%, Marruecos "
                "28%, Iberia 101%), margen por unidad (−8,5%, −3,2%, −21%; −8,4% para los tres juntos) y peso sobre el total (exterior 21 / "
                "213 = 9,9% frente al 18% previsto). Añade las señales no financieras: plazo de entrega, reclamaciones, rotación de personal, "
                "instaladores certificados. Después sitúa el caso en la matriz formulación × implantación (10.1).",
                "Causa: contrasta la estrategia con el mercado y la ejecución con las 7S. La estrategia <b>internacional</b> de facto de "
                "Termoibérica (replicar España desde Paterna, sin adaptación) se encontró con una presión alta por costes y por adaptación "
                "local en México y Marruecos y media en Chile (9.2); la ejecución falló en estructura, sistemas y habilidades (10.2). "
                "Solución: una estrategia <b>transnacional</b> explícita (plataforma, marca, calidad y programa de instaladores comunes; gama, "
                "montaje y servicio adaptados a cada país), una división internacional con un responsable a tiempo completo, un plan de Lewin "
                "y una decisión por país: arreglar, cambiar el modo o salir.",
                "Control: un cuadro de mando integral con indicadores adelantados (instaladores, plazo de entrega, reclamaciones) y "
                "financieros (margen, descuento), un nuevo objetivo que los indicadores adelantados puedan sostener (por ejemplo, 28 M€ en el "
                "exterior en 2027 y 35 M€ en 2028, ver 10.7) y una regla de salida por país. Preguntas típicas de examen: «¿Por qué falla el "
                "plan?», «Aplica las 7S», «Diseña un CMI», «¿Qué debe proponer el consejero delegado al consejo?». La última es la pregunta "
                "integradora: una página con la estrategia, tres decisiones inmediatas, el nuevo objetivo y cinco KPI.",
            ],
            trap="No saltes a «cerrar los países con pérdidas» o «cambiar a las personas». Separa primero la estrategia de la ejecución: una "
                 "unidad que encaja con la estrategia pero está mal gestionada (Chile) merece una corrección, mientras que otra cuyo montaje "
                 "no funciona (la empresa mixta marroquí tal como se diseñó) puede necesitar un modo nuevo o la salida.",
            more=qtable([
                ("¿Por qué falla el plan?", "Real frente a plan por unidad; cuadrante de la matriz con evidencia en los dos ejes; las dos o tres causas de fondo"),
                ("Aplica las 7S", "Una línea por cada S con evidencia del caso y lo que debería ser; el eslabón más débil con su motivo"),
                ("Diseña un sistema de control / CMI", "Cuatro perspectivas, objetivos con indicadores y metas, mapa de causa y efecto, el incentivo que corrige"),
                ("Pregunta integradora: la propuesta del consejero delegado", "La estrategia en una frase; tres decisiones con fechas; un nuevo objetivo con sus cuentas; cinco KPI"),
            ]),
            sm=["Diagnosticar (real / plan, margen, peso, señales) → causa (estrategia frente a ejecución; 7S) → corrección (estrategia + Lewin + decisión por unidad) → control (CMI, regla de salida).",
                "Termoibérica: 52% / 68% / 28% del plan; margen del −8,4% en el exterior; una estrategia internacional donde hacía falta una transnacional.",
                "Termina con un nuevo objetivo creíble ligado a indicadores adelantados."],
            rule="Diagnostica, encuentra la causa, corrige y después mide: en ese orden.",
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
]
