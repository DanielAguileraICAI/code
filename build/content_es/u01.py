"""Unidad 1: el caso de examen, mapa y método. (Unidad modelo: las demás siguen esta estructura.)"""
from svg import Svg, C, TONES

N = 1
TITLE = "El caso de examen: mapa y método"
SHORT = "Mapa del caso"

INTRO = [
    "El examen final de CODE es un <b>caso práctico</b>: una empresa (a menudo ficticia, como Termoibérica), anexos con cifras y "
    "varias preguntas que piden aplicar las herramientas de la asignatura al caso, más alguna pregunta de teoría. Vale el 40% de la nota "
    "final y hay que sacar al menos un 5 sobre 10.",
    "Esta unidad es el mapa. Muestra dónde encaja cada herramienta en el proceso estratégico, cómo se traduce tu marco de consultoría "
    "(mercado, competencia, clientes, empresa, rentabilidad, salida al mercado y riesgos) a las herramientas de CODE, cómo leer los anexos "
    "y cómo escribir una respuesta que puntúe: conclusión, argumentos apoyados en cifras del caso y recomendación.",
    "Las unidades 2 a 10 siguen los diez módulos de la asignatura y sus casos (El Bulli, McDonald's, Inditex, Starbucks, Disney, Netflix, "
    "Ikea, Glovo, Amazon y Mapfre). La unidad 5 añade los números que la asignatura da por sabidos, la unidad 11 resume qué mueve cada "
    "sector y la unidad 12 da una plantilla para cada tipo de caso.",
]

KEYWORDS = [
    ("Estrategia", "las decisiones que llevan a la empresa de donde está a donde quiere estar, con una ventaja sobre sus rivales que perdure."),
    ("Análisis estratégico", "diagnóstico del entorno (externo) y de la propia empresa (interno); termina en un DAFO."),
    ("Formulación", "elegir la estrategia: corporativa (qué negocios y países), competitiva (cómo ganar en cada uno) y funcional."),
    ("Implantación", "llevar la estrategia a la práctica: estructura, personas, sistemas, cultura, liderazgo y control."),
    ("Ventaja competitiva", "lo que permite a una empresa ganar más que la media del sector, año tras año."),
    ("Recomendación", "la respuesta concreta al caso: qué hacer, cómo, cuándo y qué indicador mostrará que funciona."),
]

SM_BIG = dict(
    title="Antes de escribir: los diez primeros minutos del examen",
    sm=[
        "<b>Lee primero las preguntas</b> y después el caso: así solo subrayas lo que vas a usar.",
        "<b>Calcula</b> con los anexos: real frente a plan, peso de cada parte en el total, márgenes y ratios (1.4.1).",
        "<b>Sitúa cada pregunta</b>: fase (análisis, formulación, implantación) y nivel (corporativo, competitivo, funcional).",
        "<b>Una herramienta por pregunta</b>, aplicada con datos del caso, y una conclusión al final de cada respuesta.",
        "<b>Reparte el tiempo según los puntos</b>: una pregunta de 2 puntos merece el doble de tiempo que una de 1.",
    ],
    rule="Pregunta → fase y nivel → herramienta → datos del caso → conclusión.",
)


# ------------------------------------------------------------------ figures
def fig_process():
    s = Svg(640, 342, "Proceso estratégico: misión y objetivos arriba; análisis, formulación e implantación con sus herramientas; el control vuelve al análisis.")
    s.box(20, 12, 600, 34, "**Misión; visión; valores; objetivos**  (unidad 2): marcan el rumbo de todo lo que hay debajo", tone="blue", size=12)
    cols = [
        (20, "1. Análisis", "¿Dónde estamos?", "solid_blue",
         [("Externo", "PESTEL, cinco fuerzas, Diamante, grupos estratégicos"), ("Interno", "cadena de valor, VRIO, carteras BCG, GE y ADL"), ("Síntesis", "DAFO")], "Unidades 3, 4 y 5"),
        (225, "2. Formulación", "¿Adónde vamos y cómo?", "solid_orange",
         [("Corporativa", "Ansoff, integración, diversificación, M&A"), ("Competitiva", "costes, diferenciación, Bowman, océano azul"), ("Palancas", "digital, ASG, talento, internacional")], "Unidades 6, 7, 8 y 9"),
        (430, "3. Implantación", "¿Cómo lo hacemos realidad?", "solid_green",
         [("Organización", "estructura y las 7S"), ("Personas", "cambio (Lewin) y liderazgo"), ("Control", "CMI y centros de responsabilidad")], "Unidad 10"),
    ]
    for x, head, q, tone, rows, units in cols:
        s.arrow(x + 95, 46, x + 95, 64, color="blue", sw=1.3)
        s.box(x, 66, 190, 40, q, tone=tone, title=head, size=11)
        for i, (t, b) in enumerate(rows):
            s.box(x, 114 + i * 52, 190, 48, b, title=t, tone="white", size=11, title_size=11)
        s.text(x + 95, 288, units, size=10.5, color="muted", italic=True)
    s.arrow(212, 190, 223, 190, color="fg", sw=1.6)
    s.arrow(417, 190, 428, 190, color="fg", sw=1.6)
    s.arrow(525, 296, 115, 296, color="red", curve=-22, label="control: ¿se cumplen los objetivos? Si no, vuelta al análisis",
            lsize=10.5, loff=(0, 26), dash="5 3")
    return s.render()


def mini_process():
    s = Svg(200, 110, "Tres cajas: análisis, formulación e implantación, con una flecha de control que vuelve al inicio.")
    for i, (t, tone) in enumerate([("Análisis", "blue"), ("Formulación", "orange"), ("Implantación", "green")]):
        s.box(3 + i * 67, 20, 59, 32, t, tone=tone, size=9, rx=6, pad=2)
        if i:
            s.arrow(3 + i * 67 - 8, 36, 3 + i * 67 - 1, 36, color="fg", sw=1.2)
    s.arrow(164, 58, 34, 58, color="red", curve=-16, dash="4 3", sw=1.2)
    s.text(100, 98, "el control cierra el ciclo", size=9.5, color="red")
    return s.render()


def fig_levels():
    s = Svg(640, 270, "Tres niveles de estrategia apilados: corporativo, competitivo y funcional, con la pregunta que responde cada uno y el ejemplo de Termoibérica.")
    s.text(105, 18, "Nivel", size=11, color="muted", bold=True)
    s.text(305, 18, "La pregunta que responde", size=11, color="muted", bold=True)
    s.text(520, 18, "Ejemplo: Termoibérica", size=11, color="muted", bold=True)
    rows = [
        ("Corporativo", "solid_blue", "¿En qué negocios y países está la empresa?",
         "Salir de Iberia: México, Chile y Marruecos (30% de la facturación fuera en 2027)"),
        ("Competitivo\n(de negocio)", "solid_orange", "¿Cómo gana en cada negocio frente a sus rivales?",
         "Diferenciación: un equipo fiable y eficiente más una red de 1.400 instaladores certificados"),
        ("Funcional", "solid_green", "¿Cómo la apoya cada área (operaciones, marketing, RR. HH., finanzas)?",
         "Formar y certificar instaladores, stock de repuestos, ERP e incentivos de los directores de país"),
    ]
    for i, (lvl, tone, q, ex) in enumerate(rows):
        y = 30 + i * 80
        s.box(20 + i * 12, y, 170 - i * 24, 58, lvl, tone=tone, size=13, bold=True)
        s.box(210, y, 190, 58, q, tone="white", size=11.5)
        s.box(415, y, 205, 58, ex, tone="grey", size=11)
        s.arrow(190 - i * 12, y + 29, 208, y + 29, color="muted", sw=1.2)
        if i < 2:
            s.arrow(105, y + 60, 105, y + 78, color="fg", sw=1.4, label="enmarca", loff=(8, 4), lsize=10, lanchor="start")
    return s.render()


def mini_levels():
    s = Svg(200, 110, "Tres bandas apiladas: corporativo (dónde), competitivo (cómo ganar), funcional (cómo apoya cada área).")
    for i, (t, q, tone) in enumerate([("Corporativo", "¿dónde?", "solid_blue"), ("Competitivo", "¿cómo ganar?", "solid_orange"), ("Funcional", "¿cómo apoyar?", "solid_green")]):
        y = 8 + i * 33
        s.box(10 + i * 10, y, 90 - i * 20, 27, t, tone=tone, size=9.5, bold=True, rx=5)
        s.text(110, y + 17, q, size=9.5, color="fg", anchor="start")
    return s.render()


TREE = [
    ("Mercado", "tamaño, crecimiento, tendencias", "PESTEL, ciclo de vida, tamaño de mercado", "3, 6"),
    ("Competencia", "quién y con qué fuerza aprieta", "cinco fuerzas, grupos estratégicos", "3"),
    ("Clientes", "segmentos y necesidades", "propuesta de valor, BMC, lienzo del océano azul", "2, 6"),
    ("Empresa", "capacidades y activos", "cadena de valor, VRIO, benchmarking", "4"),
    ("Producto y cartera", "qué negocios importan más", "BCG, McKinsey/GE, ADL", "4"),
    ("Rentabilidad", "ingresos y costes", "árbol de rentabilidad, punto muerto, VAN", "5"),
    ("Salida al mercado y crecimiento", "dónde y cómo crecer", "Ansoff, integración, M&A, alianzas, modos de entrada", "7, 9"),
    ("Riesgos y ejecución", "qué puede salir mal", "DAFO, 7S, Lewin, CMI, control", "4, 10"),
]


def fig_tree():
    s = Svg(640, 400, "Dos columnas: las ramas del marco de consultoría a la izquierda y la herramienta de CODE que responde a la misma pregunta a la derecha.")
    s.text(130, 18, "Rama de tu marco del caso", size=11.5, color="muted", bold=True)
    s.text(440, 18, "Herramienta de CODE", size=11.5, color="blue", bold=True)
    s.text(605, 18, "Unidad", size=10.5, color="muted", bold=True)
    for i, (f, d, tool, u) in enumerate(TREE):
        y = 30 + i * 45
        s.box(20, y, 220, 38, d, title=f, tone="grey", size=10.5, title_size=11.5)
        s.box(300, y, 280, 38, tool, tone="blue", size=11.5, bold=True)
        s.arrow(242, y + 19, 298, y + 19, color="blue", sw=1.4)
        s.text(605, y + 23, u, size=11, color="fg", bold=True)
    return s.render()


def mini_tree():
    s = Svg(200, 110, "Cuatro ramas grises a la izquierda unidas con flechas a cuatro herramientas azules a la derecha.")
    pairs = [("Mercado", "PESTEL"), ("Competencia", "Cinco fuerzas"), ("Empresa", "VRIO"), ("Ejecución", "7S, CMI")]
    for i, (a, b) in enumerate(pairs):
        y = 6 + i * 26
        s.box(4, y, 78, 20, a, tone="grey", size=9.5, rx=5)
        s.box(116, y, 80, 20, b, tone="blue", size=9.5, bold=True, rx=5)
        s.arrow(84, y + 10, 114, y + 10, color="blue", sw=1.2)
    return s.render()


COUNTRIES = [("España y\nPortugal", 192.0, 190.0), ("México", 12.4, 24.0), ("Chile", 6.1, 9.0), ("Marruecos", 2.5, 9.0)]


def fig_exhibits():
    s = Svg(640, 320, "Izquierda: cumplimiento del plan 2026 por país (real sobre plan): 101, 52, 68 y 28 por ciento. Derecha: señales no financieras por país.")
    s.text(160, 18, "Ventas 2026 / plan 2026", size=11.5, bold=True)
    x0, base, top = 30, 250, 40
    hmax = base - top
    y100 = base - hmax * 100 / 110
    for i, (p, real, plan) in enumerate(COUNTRIES):
        pct = 100 * real / plan
        c = "#1f7a4d" if pct >= 100 else ("#b8460f" if pct >= 50 else "#b03a3a")
        bx = x0 + 10 + i * 72
        bh = hmax * pct / 110
        s.rect(bx, base - bh, 48, bh, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(bx + 24, base - bh - 6, "%d%%" % round(pct), size=12, bold=True)
        s.text(bx + 24, base + 14, p, size=10.5, color="muted")
        s.text(bx + 24, base + (40 if "\n" in p else 28), ("%g / %d" % (real, plan)).replace(".", ","), size=10, color="muted")
    s.line(x0, base, x0 + 296, base, color="muted")
    s.line(x0, y100, x0 + 296, y100, color="fg", dash="5 3")
    s.text(x0 + 298, y100 + 4, "plan", size=10, color="fg", anchor="start")
    rx = 352
    s.text(rx + 134, 18, "Señales que lo explican", size=11.5, bold=True)
    for j, h in enumerate(["Ib.", "Méx.", "Chile", "Mar."]):
        s.text(rx + 140 + j * 38, 40, h, size=10.5, color="muted", bold=True)
    rows = [
        ("Margen operativo", ["10,1%", "−8,5%", "−3,2%", "−21%"], [0, 1, 1, 1]),
        ("Plazo de entrega (sem.)", ["2", "6", "12", "5"], [0, 1, 1, 1]),
        ("Instaladores certif.", ["1.400", "35", "22", "0"], [0, 1, 1, 1]),
        ("Reclamaciones por 100", ["1,1", "4,8", "2,6", "n/d"], [0, 1, 1, 0]),
        ("Rotación de personal", ["4%", "31%", "18%", "n/d"], [0, 1, 1, 0]),
    ]
    for i, (lab, vals, bad) in enumerate(rows):
        y = 52 + i * 34
        s.rect(rx, y, 268, 28, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        s.text(rx + 6, y + 18, lab, size=10.5, anchor="start")
        for j, v in enumerate(vals):
            s.text(rx + 140 + j * 38, y + 18, v, size=10.5, bold=bool(bad[j]), color="red" if bad[j] else "fg")
    s.box(rx, 228, 268, 52, "Fuera de Iberia: 21,0 M€ de 213,0 M€ = **9,9%**, frente al 18% del plan 2026 y el 30% fijado para 2027",
          tone="orange", size=10.5)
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


def fig_answer():
    s = Svg(640, 300, "Pirámide de la respuesta: conclusión arriba, tres argumentos en medio y datos del caso abajo; a la derecha, cada argumento en tres pasos: herramienta, dato e implicación.")
    s.box(110, 14, 200, 46, "Conclusión: la respuesta en una frase", tone="solid_blue", size=12, bold=True)
    for i in range(3):
        x = 20 + i * 130
        s.line(210, 60, x + 60, 92, color="blue")
        s.box(x, 92, 120, 50, "Argumento %d\n(una herramienta)" % (i + 1), tone="blue", size=11)
        s.line(x + 60, 142, x + 60, 170, color="muted")
        s.box(x + 5, 170, 110, 44, "datos del caso, transformados", tone="grey", size=10.5)
    s.box(20, 232, 380, 50, "Recomendación: qué, cómo, cuándo y con qué indicador", tone="solid_green", size=12, bold=True)
    rx = 430
    s.text(rx + 95, 18, "Cada argumento, en tres pasos", size=11.5, bold=True)
    steps = [("Herramienta", "lo que dice el modelo", "blue"), ("Aplicación", "con una cifra del caso, mejor si está calculada", "grey"), ("Implicación", "«por tanto…»: qué supone para la decisión", "orange")]
    for i, (t, d, tone) in enumerate(steps):
        y = 32 + i * 78
        s.box(rx, y, 190, 58, d, title=t, tone=tone, size=11)
        if i < 2:
            s.arrow(rx + 95, y + 59, rx + 95, y + 76, color="fg", sw=1.4)
    s.arrow(402, 257, 428, 257, color="muted", sw=1.2)
    s.text(rx + 95, 268, "MECE: los argumentos no se solapan", size=10.5, color="muted", italic=True)
    s.text(rx + 95, 284, "y juntos responden a la pregunta", size=10.5, color="muted", italic=True)
    return s.render()


def mini_answer():
    s = Svg(200, 110, "Pirámide pequeña: conclusión arriba, tres argumentos y los datos debajo.")
    s.box(70, 6, 60, 22, "Conclusión", tone="solid_blue", size=9, bold=True, rx=5)
    for i in range(3):
        x = 14 + i * 60
        s.line(100, 28, x + 26, 42, color="blue")
        s.box(x, 42, 52, 22, "Argumento", tone="blue", size=9, rx=5)
        s.box(x + 4, 74, 44, 18, "datos", tone="grey", size=9, rx=4)
        s.line(x + 26, 64, x + 26, 74, color="muted")
    s.text(100, 105, "qué; cómo; cuándo; KPI", size=9, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ backup slides
def _step(s, x, y, w, h, n, text, tone="white", ntone="solid_blue", size=10.5):
    """Un paso de cálculo numerado: una caja con un disco numerado a la izquierda y el texto ajustado."""
    f, st, _ = TONES[tone]
    s.rect(x, y, w, h, fill=f, stroke=st, rx=7)
    s.circle(x + 17, y + h / 2, 10, tone=ntone, text=n, size=10.5, bold=True)
    s.box(x + 30, y, w - 32, h, text, tone="none", size=size, align="start", pad=4)


def fig_termo_process():
    s = Svg(640, 232, "El plan de Termoibérica en las cuatro fases: un análisis de 2022 sólido, un objetivo del 30 por ciento de la facturación "
                      "fuera en 2027, una implantación copiada de España y un control de 2026 que muestra un 9,9 por ciento fuera frente al 18 "
                      "por ciento previsto, lo que devuelve a la empresa al análisis.")
    ph = [("1. Análisis, 2022", "23% de cuota en el mercado ibérico; rivales asiáticos un 20% más baratos", "blue", "✓ diagnóstico sólido", "green"),
          ("2. Formulación", "salir a México, Chile y Marruecos: 30% de la facturación fuera de Iberia en 2027", "orange", "! objetivo excesivo", "orange"),
          ("3. Implantación", "estructura, sistemas e incentivos copiados de España; decisiones tomadas en Paterna", "red", "✗ donde se rompió", "red"),
          ("4. Control, 2026", "el exterior es el 9,9% de las ventas frente al 18% previsto; las tres filiales pierden dinero", "grey", "→ vuelta al análisis", "blue")]
    w, gap = 132, 24
    for i, (t, b, tone, verdict, vt) in enumerate(ph):
        x = 20 + i * (w + gap)
        s.pill(x + w / 2, 10, verdict, tone=vt, size=10.5, anchor="middle")
        s.box(x, 40, w, 110, b, title=t, tone=tone, size=10.5, title_size=11, valign="top")
        if i:
            s.arrow(x - gap + 1, 95, x - 1, 95, color="fg", sw=1.4)
    xa, xc = 20 + w / 2, 20 + 3 * (w + gap) + w / 2
    s.path("M%s,151 L%s,180 L%s,180 L%s,151" % (xc, xc, xa, xa), color="red", sw=1.5, dash="5 3", head="end")
    s.text(320, 200, "control: 9,9% frente a 18% → diagnosticar el porqué con las 7S (10.2.1) y corregir", size=10.5, color="red")
    s.text(320, 222, "El diagnóstico era correcto; el plan falló en la implantación (10.1.1).", size=10.5, color="muted", italic=True)
    return s.render()


def fig_inditex_levels():
    s = Svg(640, 280, "Inditex en tres niveles: el grupo decide qué marcas y países; Zara compite en diferenciación y Lefties en precios bajos; "
                      "las funciones de cada marca se ajustan a su forma de competir.")
    for t, tone, y, h in [("Corporativo", "solid_blue", 14, 50), ("Competitivo", "solid_orange", 96, 74), ("Funcional", "solid_green", 204, 62)]:
        s.box(20, y, 110, h, t, tone=tone, size=12, bold=True)
    s.box(150, 14, 470, 50, "Grupo Inditex: qué marcas y formatos, en qué países y qué comparten", tone="blue", size=11.5)
    biz = [(150, "Zara", "Diferenciación: la última moda en tienda en pocas semanas, gracias a una cadena de respuesta rápida",
            "diseño, aprovisionamiento y logística orientados a la rapidez (4.2.1)"),
           (395, "Lefties", "Liderazgo en costes: precios bajos para compradores sensibles al precio",
            "aprovisionamiento, tiendas y marketing orientados al bajo coste")]
    s.line(385, 64, 385, 80, color="muted", sw=1.3)
    s.line(262.5, 80, 507.5, 80, color="muted", sw=1.3)
    for x, n, comp, fn in biz:
        s.line(x + 112.5, 80, x + 112.5, 96, color="muted", sw=1.3)
        s.box(x, 96, 225, 74, comp, title=n, tone="orange", size=10.5, title_size=11.5)
        s.line(x + 112.5, 170, x + 112.5, 204, color="muted", sw=1.3)
        s.box(x, 204, 225, 62, fn, title=n + ": funciones", tone="green", size=10.5, title_size=11)
    return s.render()


def fig_question_triage():
    s = Svg(640, 292, "Cinco preguntas del caso Termoibérica ordenadas por nivel: comprar el distribuidor y cerrar Marruecos son corporativas; "
                      "competir frente a los fabricantes asiáticos y en Chile son competitivas; el bonus de los directores de país es funcional.")
    qs = ["¿Debe Termoibérica comprar su distribuidor?", "¿Debe cerrar Marruecos?",
          "¿Cómo compite frente a los fabricantes asiáticos?", "¿Cómo debe competir en Chile frente a marcas conocidas?",
          "¿Qué indicadores deben guiar el bonus de los directores de país?"]
    lv = [(14, 90, "Corporativo", "qué negocios y países: Ansoff, integración y salida (unidad 7), modo de entrada (unidad 9)", "solid_blue", "blue"),
          (114, 90, "Competitivo", "cómo gana este negocio: costes, diferenciación, Bowman, océano azul (unidad 6)", "solid_orange", "orange"),
          (214, 48, "Funcional", "cómo lo apoya cada área: incentivos, control, CMI (unidad 10)", "solid_green", "green")]
    for y, h, t, b, tone, _ in lv:
        s.box(410, y, 210, h, b, title=t, tone=tone, size=10.5, title_size=11.5)
    for i, q in enumerate(qs):
        y = 14 + i * 50
        s.box(20, y, 300, 40, q, tone="white", size=10.5)
        c = lv[0 if i < 2 else (1 if i < 4 else 2)][5]
        s.arrow(321, y + 20, 409, y + 20, color=c, sw=1.4)
    s.text(320, 284, "Primero el nivel: te dice qué unidad y qué herramienta abrir.", size=10.5, color="muted", italic=True)
    return s.render()


def fig_mexico_tree():
    s = Svg(640, 294, "La pregunta de Termoibérica sobre México a través de seis ramas del marco del caso: mercado, competencia, clientes, empresa, "
                      "rentabilidad y ejecución, cada una con su evidencia del caso y la herramienta del curso que la convierte en argumento.")
    rows = [("Mercado", "red eléctrica de 127 V, certificación NOM, demanda de refrigeración", "PESTEL\n3.2.1"),
            ("Competencia", "rivales asiáticos un 20% más baratos; México exige costes más bajos", "Cinco fuerzas\n3.3.1"),
            ("Clientes", "un único catálogo europeo: caro y sobredimensionado para México", "Matriz intern.\n9.2.1"),
            ("Empresa", "35 instaladores certificados frente a 1.400 en Iberia", "VRIO\n4.3.1"),
            ("Rentabilidad", "12,4 M€ vendidos, 52% del plan; margen −8,5% = −1,05 M€", "Árbol de rentab.\n5.1.1"),
            ("Ejecución", "rotación de personal del 31%; 4,8 reclamaciones por 100 equipos", "7S\n10.2.1")]
    top, rh, gap = 14, 38, 8
    mids = [top + i * (rh + gap) + rh / 2 for i in range(len(rows))]
    mid = (mids[0] + mids[-1]) / 2
    s.box(20, mid - 32, 116, 64, "México: ¿arreglar o salir?", tone="solid_orange", size=12, bold=True)
    s.line(136, mid, 151, mid, color="muted", sw=1.3)
    s.line(151, mids[0], 151, mids[-1], color="muted", sw=1.3)
    for i, (b, ev, tool) in enumerate(rows):
        y = top + i * (rh + gap)
        s.line(151, mids[i], 166, mids[i], color="muted", sw=1.3)
        s.box(166, y, 104, rh, b, tone="grey", size=11, bold=True)
        s.box(280, y, 210, rh, ev, tone="orange", size=10)
        s.arrow(491, mids[i], 505, mids[i], color="blue", sw=1.3)
        s.box(506, y, 114, rh, tool, tone="blue", size=10.5, bold=True)
    return s.render()


def fig_share_calc():
    s = Svg(640, 300, "Cinco pasos desde el anexo: las ventas en el exterior son 21,0 millones, el 9,9 por ciento de 213; una cuota del 30 por ciento "
                      "con Iberia en 192 millones exige 82,3 millones fuera, 3,9 veces lo actual; las barras apiladas comparan 2026 con el objetivo.")
    steps = [("1", "Exterior 2026 = 12,4 + 6,1 + 2,5 = **21,0 M€**", "white", "solid_blue"),
             ("2", "Peso del exterior = 21,0 / 213,0 = **9,9%**, frente al 18% del plan", "white", "solid_blue"),
             ("3", "Con un 30% fuera, Iberia es el 70%: total = 192 / 0,7 = **274,3 M€**", "white", "solid_blue"),
             ("4", "Exterior necesario = 274,3 − 192 = **82,3 M€**", "white", "solid_blue"),
             ("5", "82,3 / 21,0 = **×3,9** las ventas actuales en el exterior: inalcanzable en 2027", "red", "solid_red")]
    for i, (n, t, tone, nt) in enumerate(steps):
        _step(s, 20, 14 + i * 52, 370, 44, n, t, tone=tone, ntone=nt)
    s.text(515, 18, "Ventas, M€", size=11.5, bold=True)
    base, k = 268, 0.72
    for x, ab, lab, share, c in [(440, 21.0, "2026 real", "9,9%", C["orange"]), (540, 82.3, "objetivo 30%", "30%", C["red"])]:
        hi = 192 * k
        s.rect(x, base - hi, 60, hi, fill=C["blue"], stroke=C["blue"], rx=0, opacity=0.85)
        s.text(x + 30, base - hi / 2 - 4, "Iberia", size=10.5, bold=True, color="#ffffff")
        s.text(x + 30, base - hi / 2 + 11, "192", size=10.5, bold=True, color="#ffffff")
        ha = ab * k
        s.rect(x, base - hi - ha, 60, ha, fill=c, stroke=c, rx=0, opacity=0.85)
        s.text(x + 30, base - hi - ha - 20, ("exterior %.1f" % ab).replace(".", ","), size=10.5, bold=True, color=c)
        s.text(x + 30, base - hi - ha - 6, share, size=10.5, color=c)
        s.text(x + 30, base + 16, lab, size=10.5, color="muted")
    s.line(430, base, 610, base, color="muted")
    return s.render()


def fig_profit_country():
    s = Svg(640, 290, "Beneficio operativo por país en 2026: Iberia, con 192 millones al 10,1 por ciento, gana 19,4 millones; México, Chile y "
                      "Marruecos pierden 1,05, 0,20 y 0,53 millones; el grupo gana 17,6 millones, el 8,3 por ciento de las ventas.")
    s.text(28, 18, "País", size=10.5, bold=True, color="muted", anchor="start")
    s.text(180, 18, "Ventas M€", size=10.5, bold=True, color="muted", anchor="end")
    s.text(330, 18, "Margen operativo", size=10.5, bold=True, color="muted")
    s.text(450, 18, "Ventas × margen", size=10.5, bold=True, color="muted", anchor="start")
    s.text(612, 18, "Beneficio M€", size=10.5, bold=True, color="muted", anchor="end")
    rows = [("España y Portugal", 192.0, 10.1, "+19,4"), ("México", 12.4, -8.5, "−1,05"), ("Chile", 6.1, -3.2, "−0,20"),
            ("Marruecos", 2.5, -21.0, "−0,53")]
    z, k = 355, 4.5
    for i, (c, sales, m, p) in enumerate(rows):
        y = 28 + i * 42
        s.rect(20, y, 600, 36, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(28, y + 23, c, size=10.5, bold=True, anchor="start")
        s.text(180, y + 23, ("%g" % sales).replace(".", ","), size=10.5, anchor="end")
        col = C["green"] if m > 0 else C["red"]
        bx = z if m > 0 else z + m * k
        s.rect(bx, y + 10, abs(m) * k, 16, fill=col, stroke=col, rx=2, opacity=0.85)
        lab = ("%+.1f%%" % m).replace("-", "−").replace(".", ",")
        if m > 0:
            s.text(z + m * k + 5, y + 23, lab, size=10.5, bold=True, anchor="start", color=col)
        else:
            s.text(z + m * k - 5, y + 23, lab, size=10.5, bold=True, anchor="end", color=col)
        s.text(450, y + 23, ("%g × %g%%" % (sales, m)).replace("-", "−").replace(".", ","), size=10.5, anchor="start", color="muted")
        s.text(612, y + 23, p, size=11, bold=True, anchor="end", color=col)
    s.line(z, 26, z, 194, color="fg", dash="3 3")
    s.box(20, 204, 600, 34, "Exterior: −1,05 − 0,20 − 0,53 = **−1,78 M€** sobre 21,0 M€ de ventas: todas las filiales pierden dinero", tone="red", size=10.5)
    s.box(20, 246, 600, 38, "Grupo: 19,4 − 1,8 = **17,6 M€** sobre 213 M€ = **8,3%**, frente al 10,1% de Iberia sola:\n"
                            "salir fuera cuesta 1,8 puntos de margen", tone="blue", size=10.5)
    return s.render()


def fig_answer_built():
    s = Svg(640, 312, "Una respuesta completa a la pregunta de Termoibérica: una conclusión en una frase, tres argumentos de la matriz de "
                      "internacionalización con su evidencia e implicación, y una recomendación con qué, cómo, cuándo y un KPI.")
    s.box(100, 8, 440, 50, "Conclusión: Termoibérica ha seguido una estrategia internacional, el modelo de Paterna copiado en mercados que "
                           "necesitaban adaptación y costes más bajos", tone="solid_blue", size=11)
    args = [("Presión de adaptación alta", "red eléctrica de 127 V, certificación NOM, demanda de refrigeración",
             "por eso un único catálogo europeo vende el 52% del plan en México"),
            ("Presión de costes alta", "México y Marruecos necesitan costes más bajos; todo se sigue fabricando en Paterna",
             "por eso tampoco es una estrategia global"),
            ("Todo se decide en Paterna", "un equipo solo de frío tardó siete meses y fue rechazado",
             "por eso las filiales no pueden adaptarse")]
    for i, (t, ev, so) in enumerate(args):
        x = 20 + i * 205
        s.line(320, 58, x + 95, 82, color="blue", sw=1.2)
        s.box(x, 82, 190, 76, ev, title=t, tone="blue", size=10.5, title_size=11)
        s.arrow(x + 95, 159, x + 95, 171, color="fg", sw=1.3)
        s.box(x, 172, 190, 44, so, tone="orange", size=10.5)
    s.box(20, 232, 600, 72, "**Recomendación:** pasar a una estrategia transnacional: una plataforma común de componentes en Paterna, una gama "
                            "solo de frío para México en 2027 y stock de repuestos en Santiago en seis meses. KPI: plazo de entrega en Chile "
                            "inferior a 4 semanas a finales de 2027.", tone="green", size=10.5, pad=16)
    return s.render()


def fig_answer_rewrite():
    s = Svg(640, 322, "La misma afirmación escrita dos veces y comprobada con cinco criterios: a la frase débil le faltan conclusión, herramienta, "
                      "evidencia, cifra e implicación; la respuesta sólida tiene las cinco.")
    s.box(140, 8, 170, 66, "«La estrategia de Termoibérica es internacional porque exporta.»", title="Débil", tone="red", size=10.5,
          title_size=11)
    s.box(320, 8, 300, 66, "«En la práctica Termoibérica ha seguido una estrategia internacional: replicó el modelo de Paterna…»",
          title="Sólida", tone="green", size=10.5, title_size=11)
    crit = [("Conclusión", "una etiqueta, no una postura", "una postura que el corrector puede comprobar"),
            ("Herramienta", "no nombra ninguna", "matriz de internacionalización (9.2.1)"),
            ("Evidencia", "«exporta»", "mismo catálogo, manual y programa de puntos; decisiones en Paterna"),
            ("Cifra", "ninguna", "México vende el 52% del plan, Marruecos el 28%"),
            ("Implicación", "ninguna", "ahorra costes de adaptación, pero el producto no encaja y los costes siguen altos")]
    for i, (c, weak, strong) in enumerate(crit):
        y = 84 + i * 46
        s.box(20, y, 110, 40, c, tone="solid_dark", size=11, bold=True)
        for x, w, ok, t in [(140, 170, False, weak), (320, 300, True, strong)]:
            s.rect(x, y, w, 40, fill="white", stroke="line", rx=6)
            s.text(x + 14, y + 25, "✓" if ok else "✗", size=14, bold=True, color="green" if ok else "red")
            s.box(x + 26, y, w - 30, 40, t, tone="none", size=10.5, align="start", pad=6)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="El proceso estratégico: análisis, formulación, implantación",
        lead="Cada herramienta de la asignatura vive en una de tres fases; situar la pregunta en su fase te dice qué herramienta usar.",
        mini=mini_process(),
        gl="Análisis (¿dónde estamos?) → formulación (¿adónde vamos y cómo?) → implantación (¿cómo, y con qué control?).",
        steps=[dict(
            id="u1-process",
            title="Del análisis a la implantación: dónde vive cada herramienta",
            kp="La dirección estratégica es un proceso en tres fases: <b>análisis</b> (¿dónde estamos?), <b>formulación</b> (¿adónde vamos y cómo?) e "
               "<b>implantación</b> (¿cómo lo hacemos realidad y lo mantenemos en rumbo?). La misión, la visión y los objetivos están por encima; el "
               "control está por debajo y devuelve información al inicio.",
            fig=fig_process(),
            ft="El proceso estratégico: tres fases y sus herramientas",
            side=["Se lee de izquierda a derecha: análisis, formulación, implantación; la misión y los objetivos están arriba (unidad 2, 2.1.1).",
                  "El DAFO (4.1.1) cierra el análisis y abre las opciones de la formulación.",
                  "El bucle rojo es el control: el cuadro de mando integral (10.7.1) dice si hay que volver al análisis."],
            figs=[
                dict(t="Termoibérica a lo largo del proceso: dónde se rompió", fig=fig_termo_process(),
                     cap="El caso de clase fase a fase: un diagnóstico sólido, un objetivo demasiado alto y una implantación copiada de "
                         "España; el control lo devuelve al análisis.",
                     side=["Mira las etiquetas de arriba: la fase roja es donde, según el caso, falló el plan.",
                           "Una buena formulación con una mala implantación es un cuadrante de la matriz formulación × implantación (10.1.1).",
                           "El objetivo no cumple la A de SMART en cuanto se hacen las cuentas (2.2.1)."]),
            ],
            cap="Las tres fases con las herramientas de la asignatura en cada una. El control cierra el ciclo: si los indicadores fallan, se vuelve al análisis.",
            how=[
                "En el examen cada pregunta vive en una fase. «¿Qué tendencias afectan a la empresa?» es análisis externo; «¿qué estrategia debe seguir?» "
                "es formulación; «¿por qué no funciona el plan?» es implantación. Situar la pregunta te dice qué herramienta usar y qué no hace falta repetir.",
                "El <b>DAFO</b> es el puente: resume el análisis (oportunidades y amenazas fuera, fortalezas y debilidades dentro) y sus cruces dan "
                "las opciones de la formulación. Una estrategia bien formulada puede fracasar por una mala implantación; la unidad 10 lo muestra con "
                "la matriz formulación × implantación.",
                "Termoibérica es un ejemplo de manual: el análisis de 2022 (un 23% de cuota en el mercado ibérico y rivales asiáticos un 20% más "
                "baratos) llevó a una formulación (30% de la facturación fuera en 2027) que falló en la implantación: estructura, sistemas e "
                "incentivos copiados de España.",
            ],
            trap="No recomiendes una estrategia sin decir antes por qué (análisis), ni la dejes sin decir cómo se implanta y cómo se mide. "
                 "Una respuesta que describe la herramienta sin aplicarla al caso puntúa como una definición.",
            more='<div class="tbl"><table><thead><tr><th>Fase</th><th>Pregunta típica del caso</th><th>Herramientas</th><th>Unidad</th></tr></thead><tbody>'
                 "<tr><td>Punto de partida</td><td>¿Qué quiere ser la empresa? ¿Ante quién responde?</td><td>Misión, visión, valores, objetivos SMART y OKR, grupos de interés</td><td>2</td></tr>"
                 "<tr><td>Análisis externo</td><td>¿Qué tendencias le afectan? ¿Es atractivo el sector?</td><td>PESTEL, cinco fuerzas, Diamante, grupos estratégicos, ciclo de vida</td><td>3, 6</td></tr>"
                 "<tr><td>Análisis interno</td><td>¿En qué es buena? ¿Qué negocios importan?</td><td>Cadena de valor, VRIO, benchmarking, BCG, GE, ADL, los números</td><td>4, 5</td></tr>"
                 "<tr><td>Formulación competitiva</td><td>¿Cómo debe competir?</td><td>Estrategias genéricas, Bowman, océano azul</td><td>6</td></tr>"
                 "<tr><td>Formulación corporativa</td><td>¿Dónde crecer? ¿Desarrollo propio, alianza o compra?</td><td>Ansoff, integración vertical, diversificación, fusiones y adquisiciones (M&amp;A), alianzas</td><td>7</td></tr>"
                 "<tr><td>Palancas</td><td>¿Qué cambian la tecnología, la sostenibilidad o el talento?</td><td>Modelos de negocio digitales, ASG, materialidad, ciclo de RR. HH.</td><td>8</td></tr>"
                 "<tr><td>Internacional</td><td>¿Qué estrategia internacional? ¿Cómo entrar?</td><td>Matriz de internacionalización, modos de entrada, CAGE, ADDING</td><td>9</td></tr>"
                 "<tr><td>Implantación y control</td><td>¿Por qué no funciona? ¿Cómo se mide?</td><td>7S, estructura, Lewin, liderazgo, CMI, control</td><td>10</td></tr>"
                 "</tbody></table></div>",
            sm=["Análisis → formulación → implantación, con la misión y los objetivos arriba y el control cerrando el ciclo.",
                "El <b>DAFO</b> resume el análisis y abre las opciones; el <b>CMI</b> y los sistemas de control muestran si la implantación funciona."],
            rule="Sitúa cada pregunta en su fase antes de elegir la herramienta.",
        )],
    ),
    dict(
        title="Los tres niveles de la estrategia",
        lead="La estrategia corporativa, la competitiva y la funcional responden a preguntas distintas; confundirlas es el error más común del examen.",
        mini=mini_levels(),
        gl="Corporativa = dónde está la empresa; competitiva = cómo gana cada negocio; funcional = cómo lo apoya cada área.",
        steps=[dict(
            id="u1-levels",
            title="Corporativa, competitiva y funcional: tres preguntas distintas",
            kp="La estrategia <b>corporativa</b> decide en qué negocios y mercados está la empresa; la estrategia <b>competitiva</b> (de negocio) "
               "decide cómo gana en cada uno; la estrategia <b>funcional</b> decide cómo cada área (operaciones, marketing, RR. HH., finanzas) "
               "apoya esa forma de competir.",
            fig=fig_levels(),
            ft="Tres niveles de estrategia: Termoibérica en cada uno",
            side=["Cada banda responde a su propia pregunta; las flechas muestran que cada nivel enmarca al de debajo.",
                  "Herramientas corporativas: Ansoff y fusiones y adquisiciones (7.1.1, 7.5.1). Competitivas: estrategias genéricas (6.1.1). Funcionales: control (10.6.1)."],
            figs=[
                dict(t="Un grupo, dos estrategias competitivas: Inditex", fig=fig_inditex_levels(),
                     cap="Un nivel corporativo y una estrategia competitiva por negocio: Zara compite en moda y rapidez, Lefties en precios "
                         "bajos; las funciones de cada una siguen su forma de competir.",
                     side=["Se lee de arriba abajo: el grupo decide la cartera; cada marca decide cómo gana.",
                           "Elegir y financiar las marcas es una cuestión de cartera: matrices BCG y GE (4.5.1, 4.6.1).",
                           "La cadena de respuesta rápida de Zara se analiza con la cadena de valor en 4.2.1."]),
                dict(t="Ordenar las preguntas del caso por nivel", fig=fig_question_triage(),
                     cap="Cinco preguntas de Termoibérica situadas en su nivel; el nivel te dice qué unidad y qué herramienta abrir.",
                     side=["Fíjate en el verbo: comprar, cerrar, entrar → corporativa; competir, ganar → competitiva; bonus, indicadores → funcional.",
                           "Una respuesta corporativa nombra el país, el modo de entrada y el encaje con el grupo (9.3.1, 7.4.1).",
                           "Las preguntas funcionales suelen ser de implantación: 7S y control (10.2.1, 10.6.1)."]),
            ],
            cap="Los tres niveles con su pregunta y el ejemplo de Termoibérica. Cada nivel enmarca al de debajo; si el nivel inferior no acompaña, el superior fracasa.",
            how=[
                "La misma empresa decide en los tres niveles a la vez. Disney decide entrar en el streaming (corporativa), cómo competir allí con su "
                "propio catálogo (competitiva) y cómo producir y distribuir los contenidos (funcional).",
                "En el caso, identifica a qué nivel apunta la pregunta: «¿debe comprar su distribuidor?» es corporativa (integración vertical, unidad 7); "
                "«¿cómo compite frente a los fabricantes asiáticos?» es competitiva (unidad 6); «¿qué indicadores deben guiar el bonus de los directores "
                "de país?» es funcional y de implantación (unidad 10).",
                "Error típico: contestar una pregunta corporativa con una respuesta competitiva. Si te preguntan si entrar en México, "
                "«diferenciación» no basta: hay que argumentar el país, el modo de entrada y cómo encaja con el resto del grupo.",
            ],
            trap="La estrategia competitiva se define para cada unidad de negocio, no para el grupo: un grupo diversificado puede llevar un negocio con "
                 "liderazgo en costes y otro con diferenciación (Inditex: Zara frente a Lefties).",
            sm=["<b>Corporativa</b>: en qué negocios y países (Ansoff, integración, diversificación, internacionalización).",
                "<b>Competitiva</b>: cómo gana cada negocio (costes, diferenciación, enfoque, océano azul).",
                "<b>Funcional</b>: cómo lo apoya cada área; aquí viven los sistemas, los incentivos y los indicadores."],
            rule="Corporativa = dónde; competitiva = cómo ganar; funcional = cómo apoya cada área.",
        )],
    ),
    dict(
        title="Tu marco de consultoría, traducido a CODE",
        lead="Las ramas de tu árbol de factores son las mismas que las de la asignatura; el examen quiere el nombre de la herramienta y su lógica.",
        mini=mini_tree(),
        gl="Cada rama de tu marco (mercado, competencia, empresa…) tiene su herramienta de la asignatura: nómbrala y aplícala.",
        steps=[dict(
            id="u1-tree",
            title="Del árbol de factores a las herramientas de la asignatura",
            kp="Un caso de consultoría empieza con un árbol de factores: mercado, competencia, clientes, empresa, producto, rentabilidad, salida al "
               "mercado y riesgos. CODE pide lo mismo con nombre de autor: cada rama tiene su herramienta de la asignatura, y nombrarla bien es parte de la nota.",
            fig=fig_tree(),
            ft="Ramas del marco de consultoría y sus herramientas de CODE",
            side=["Cada fila es una rama de tu marco; la caja azul es la herramienta de la asignatura que el corrector quiere ver nombrada.",
                  "La columna de la derecha dice dónde estudiar la herramienta; la unidad 12 (12.1.1 a 12.8.1) tiene una plantilla por tipo de caso."],
            figs=[
                dict(t="El marco aplicado: Termoibérica en México", fig=fig_mexico_tree(),
                     cap="Una pregunta, seis ramas: la evidencia del caso para cada rama y la herramienta de la asignatura que la convierte en argumento.",
                     side=["Lee cada fila de izquierda a derecha: rama, evidencia del caso, herramienta. La evidencia es lo que hace puntuar el argumento.",
                           "Rentabilidad: 12,4 × (−8,5%) = −1,05 M€, el mismo cálculo que los anexos de 1.4.1.",
                           "Empresa y ejecución apuntan a la implantación: las 7S (10.2.1) son el siguiente paso natural."]),
            ],
            cap="Izquierda: las ramas de tu marco del caso. Derecha: la herramienta de CODE que responde a la misma pregunta y la unidad que la explica.",
            how=[
                "Tu marco divide el problema en ramas que no se solapan (MECE). En CODE las ramas son las mismas, pero el corrector espera la "
                "herramienta y su lógica: no «la competencia es fuerte», sino «la rivalidad es alta porque hay exceso de capacidad y el producto se "
                "percibe como idéntico» (cinco fuerzas).",
                "Lo que la asignatura añade a tu marco: propósito y grupos de interés (U2), PESTEL y el Diamante (U3), cadena de valor, VRIO y matrices "
                "de cartera (U4), estrategias genéricas, Bowman y océano azul (U6), Ansoff, costes de transacción y diversificación (U7), modelos "
                "digitales, ASG y talento (U8), la matriz de internacionalización, CAGE y ADDING (U9), y las 7S, Lewin, el CMI y el control (U10).",
                "Lo que tu marco añade a la asignatura: números. Ingresos = clientes × frecuencia × precio, costes fijos y variables, punto muerto, VAN "
                "y tamaño de mercado convierten una opinión en un argumento. La unidad 5 los reúne; la unidad 11 trae qué mueve cada sector.",
                'La pestaña <a href="#cheat-frame">Marco</a> pone ambos en un único mapa con zoom: cada rama del marco de entrevista y cada '
                "herramienta de la asignatura, más los sectores y los tipos de caso. Cada nodo de herramienta muestra su dibujo y abre el paso que la explica.",
            ],
            trap="No metas todas las herramientas en todas las respuestas. Elige la que responde a la pregunta, aplícala con datos del caso y concluye: "
                 "una lista de herramientas sin conclusión puntúa como una definición.",
            more='<div class="tbl"><table><thead><tr><th>Si la pregunta dice…</th><th>Usa</th></tr></thead><tbody>'
                 "<tr><td>«tendencias», «entorno», «factores externos»</td><td>PESTEL con el impacto de cada factor (oportunidad o amenaza) y el perfil estratégico</td></tr>"
                 "<tr><td>«atractivo del sector», «rentabilidad del sector»</td><td>Las cinco fuerzas de Porter, cada fuerza con su porqué</td></tr>"
                 "<tr><td>«por qué este país o región compite tan bien»</td><td>El Diamante de Porter y los clústeres</td></tr>"
                 "<tr><td>«fuentes de ventaja», «qué hace bien»</td><td>Cadena de valor y VRIO</td></tr>"
                 "<tr><td>«cartera», «en qué negocios invertir o desinvertir»</td><td>BCG, McKinsey/GE, ADL</td></tr>"
                 "<tr><td>«posición competitiva», «cómo competir»</td><td>Estrategias genéricas, reloj de Bowman, océano azul</td></tr>"
                 "<tr><td>«crecer», «nuevos productos o mercados»</td><td>Ansoff; después el modo: desarrollo interno, alianza o adquisición</td></tr>"
                 "<tr><td>«comprar al proveedor o al distribuidor»</td><td>Integración vertical y costes de transacción</td></tr>"
                 "<tr><td>«estrategia internacional», «estandarizar o adaptar»</td><td>Matriz de internacionalización, CAGE, modos de entrada</td></tr>"
                 "<tr><td>«por qué falla la implantación»</td><td>7S de McKinsey, estructura, Lewin, liderazgo</td></tr>"
                 "<tr><td>«indicadores», «cómo sabrá el consejo que va por buen camino»</td><td>Cuadro de mando integral (Balanced Scorecard) y mapa estratégico</td></tr>"
                 "<tr><td>«¿es rentable?», «¿merece la pena la inversión?»</td><td>Árbol de rentabilidad, punto muerto, VAN y plazo de recuperación (payback)</td></tr>"
                 "</tbody></table></div>",
            sm=["Mercado → PESTEL y ciclo de vida; competencia → cinco fuerzas; clientes → propuesta de valor y océano azul.",
                "Empresa → cadena de valor y VRIO; cartera → BCG y GE; rentabilidad → árbol de rentabilidad y punto muerto; crecimiento → Ansoff y modos de entrada; ejecución → 7S y CMI."],
            rule="Rama del marco → herramienta de la asignatura → datos del caso → conclusión.",
        )],
    ),
    dict(
        title="Leer los anexos: de la tabla al diagnóstico",
        lead="Los anexos tienen las cifras que debes usar; tres cálculos rápidos convierten la tabla en un diagnóstico.",
        mini=mini_exhibits(),
        gl="Real / plan, peso en el total y señales no financieras: en Termoibérica el problema está fuera, no en España.",
        steps=[dict(
            id="u1-exhibits",
            title="Real frente a plan: dónde está el problema de Termoibérica",
            kp="Antes de escribir, calcula tres cosas con los anexos: la <b>desviación</b> frente al plan, el <b>peso</b> de cada parte en el total "
               "y las <b>señales no financieras</b> (plazo de entrega, rotación, reclamaciones) que explican la desviación.",
            fig=fig_exhibits(),
            ft="Termoibérica 2026: cumplimiento del plan y señales de alarma",
            side=["Izquierda: real / plan por país, con la línea discontinua en el 100%. Derecha: las señales en rojo explican los huecos.",
                  "Usa las señales como evidencia en las 7S (10.2.1) y como indicadores en el cuadro de mando integral (10.7.1)."],
            figs=[
                dict(t="El cálculo: peso del exterior y el hueco de 2027", fig=fig_share_calc(),
                     cap="Del anexo al diagnóstico en cinco pasos: las ventas en el exterior son el 9,9% del total, y llegar al 30% exigiría "
                         "82,3 M€ fuera, casi cuatro veces lo actual.",
                     side=["El paso 3 usa el peso de Iberia: si el exterior debe ser el 30%, Iberia es el 70%, así que el total es Iberia / 0,7.",
                           "Con Iberia creciendo un 2% la necesidad es de 83,9 M€ (2.2.1); en ambos casos, unas cuatro veces las ventas actuales fuera.",
                           "En las barras, el tramo de arriba debe casi cuadruplicarse mientras Iberia se queda igual."]),
                dict(t="Beneficio operativo por país, 2026", fig=fig_profit_country(),
                     cap="Ventas × margen operativo por país: Iberia gana 19,4 M€, las tres filiales pierden 1,8 M€ entre todas y el "
                         "margen del grupo cae al 8,3%.",
                     side=["Las barras muestran el margen; las columnas de la derecha lo pasan a euros con ventas × margen.",
                           "Salir fuera cuesta 1,8 puntos de margen del grupo y aporta el 9,9% de las ventas.",
                           "El mismo desglose que el árbol de rentabilidad (5.1.1): encuentra la rama que pierde el dinero."]),
            ],
            cap="El anexo 1 del caso Termoibérica convertido en diagnóstico: cumplimiento del plan por país (izquierda) y las señales que lo explican (derecha).",
            how=[
                "Cumplimiento = real / plan: México 12,4 / 24 = 52%, Chile 6,1 / 9 = 68%, Marruecos 2,5 / 9 = 28%; España y Portugal 192 / 190 = 101%. "
                "El mercado doméstico no es el problema: lo es el exterior.",
                "Peso internacional: (12,4 + 6,1 + 2,5) / 213 = 9,9% de las ventas, frente al 18% previsto para 2026. Para llegar al 30% con Iberia en "
                "192 M€, las ventas fuera tendrían que ser 192 × 0,3 / 0,7 = 82 M€: casi cuatro veces las actuales. Por eso el objetivo ya no es alcanzable.",
                "Las señales explican el porqué: México tiene la mayor rotación de personal (31%) y más reclamaciones (4,8 por cada 100 equipos), Chile "
                "el peor plazo de entrega (12 semanas) y Marruecos ningún instalador certificado. Son síntomas de implantación, no de mercado: los usarás "
                "en las 7S y en el CMI.",
            ],
            trap="No copies la tabla en tu respuesta: transforma los datos (porcentajes, diferencias, ratios) y di qué significan. «México vende 12,4» "
                 "no es análisis; «México vende la mitad del plan y pierde un 8,5% sobre ventas» sí lo es.",
            sm=["<b>Real / plan</b>: México 52%, Chile 68%, Marruecos 28%, Iberia 101%.",
                "<b>Peso</b>: exterior = 21 / 213 = 9,9% (plan 18%); el 30% exigiría 82 M€ fuera.",
                "<b>Señales</b>: plazo de entrega, instaladores, reclamaciones y rotación explican la desviación."],
            rule="Tres cálculos antes de escribir: real / plan, peso en el total y señales no financieras.",
        )],
    ),
    dict(
        title="Escribir la respuesta: conclusión, argumentos y recomendación",
        lead="La forma de la respuesta puntúa tanto como el contenido: primero la conclusión, argumentos con datos y una recomendación concreta.",
        mini=mini_answer(),
        gl="Primero la conclusión; cada argumento = herramienta + dato + implicación; termina con qué, cómo, cuándo y un KPI.",
        steps=[dict(
            id="u1-answer",
            title="La pirámide de la respuesta",
            kp="Una buena respuesta a un caso empieza por la conclusión, la apoya con dos o tres argumentos que no se solapan y respalda cada "
               "argumento con una herramienta y una cifra del caso. Termina con una recomendación concreta: qué, cómo, cuándo y con qué indicador.",
            fig=fig_answer(),
            ft="La pirámide de la respuesta, y cada argumento en tres pasos",
            side=["Izquierda: se escribe de arriba abajo, primero la conclusión; los argumentos no se solapan y cada uno se apoya en datos del caso.",
                  "Derecha: cada argumento tiene tres pasos: la herramienta, una cifra del caso y el «por tanto…» para la decisión.",
                  "La recomendación necesita un KPI con objetivo: tómalo del cuadro de mando integral (10.7.1)."],
            figs=[
                dict(t="Una respuesta completa, construida: la estrategia internacional de Termoibérica", fig=fig_answer_built(),
                     cap="La pirámide rellena: una conclusión, tres argumentos de la matriz de internacionalización, cada uno con su "
                         "evidencia y su «por tanto…», y una recomendación con fecha.",
                     side=["Cada columna es un argumento: el azul lleva la afirmación y su evidencia; el naranja, lo que supone para la decisión.",
                           "La herramienta es la matriz de internacionalización (9.2.1): presión por reducir costes frente a presión por adaptación local.",
                           "El KPI, plazo de entrega en Chile inferior a 4 semanas, es el tipo de indicador que sigue el CMI (10.7.1)."]),
                dict(t="De una frase débil a una respuesta que puntúa", fig=fig_answer_rewrite(),
                     cap="La misma afirmación escrita dos veces y comprobada con cinco criterios: la versión sólida añade la herramienta, la "
                         "evidencia, una cifra y la implicación.",
                     side=["Lee fila a fila: cada criterio que falta en la respuesta débil cuesta puntos.",
                           "La respuesta sólida completa es el ejemplo resuelto 5 de esta unidad (1.6.1).",
                           "«Exporta» describe una actividad; «estrategia internacional» es un cuadrante de la matriz (9.2.1) y necesita evidencia."]),
            ],
            cap="Izquierda: la pirámide (conclusión arriba, argumentos que no se solapan, datos abajo, recomendación al final). Derecha: cada argumento se escribe en tres pasos.",
            how=[
                "La respuesta en una frase va primero: «En la práctica Termoibérica ha seguido una estrategia internacional: ha replicado el modelo "
                "español de Paterna (mismo catálogo, procesos y decisiones) en mercados que pedían adaptación local y costes más bajos». El corrector "
                "sabe desde la primera línea qué defiendes.",
                "Cada argumento sigue herramienta → dato → implicación: «La presión por adaptación local en México es alta (red eléctrica de 127 V, "
                "certificación NOM, demanda de refrigeración); con un único catálogo europeo el producto llega caro y sobredimensionado, por eso vende "
                "el 52% del plan».",
                "La recomendación dice qué, cómo, cuándo y cómo se mide: «Pasar a una estrategia transnacional: una plataforma común de componentes en "
                "Paterna, una gama solo de frío para México en 2027 y stock de repuestos en Santiago en seis meses; indicador: plazo de entrega en "
                "Chile inferior a 4 semanas a finales de 2027».",
            ],
            trap="Responde a lo que se pregunta, en el orden en que se pregunta: si la pregunta tiene tres partes (explicar, situar, justificar con "
                 "tres evidencias), escribe tres bloques y da exactamente tres evidencias.",
            sm=["Conclusión en la primera frase; dos o tres argumentos que no se solapan.",
                "Cada argumento: herramienta → cifra del caso → «por tanto…».",
                "Recomendación con qué, cómo, cuándo y un indicador con objetivo."],
            rule="Primero la conclusión; termina siempre con qué, cómo, cuándo y un KPI.",
        )],
    ),
]

EXS = [
    ("Termoibérica vendió 184 M€ en 2023 con un margen operativo del 9,8%. En 2026 Iberia vende 192 M€ al 10,1%, México 12,4 M€ al −8,5%, "
     "Chile 6,1 M€ al −3,2% y Marruecos 2,5 M€ al −21%. ¿Cuál es el beneficio operativo en 2023 y en 2026, y cuánto margen resta el negocio internacional?",
     "<p>2023: 184 × 9,8% = <b>18,0 M€</b>.</p><p>2026: Iberia 192 × 10,1% = 19,4 M€; México 12,4 × (−8,5%) = −1,05 M€; Chile 6,1 × (−3,2%) = −0,20 M€; "
     "Marruecos 2,5 × (−21%) = −0,53 M€. Exterior = −1,78 M€. Grupo = 19,4 − 1,8 = <b>17,6 M€</b> sobre 213 M€ = <b>8,3%</b>.</p>"
     "<p>Sin el negocio internacional el margen sería el 10,1% de Iberia: salir fuera resta casi 2 puntos de margen y aporta menos del 10% de las ventas.</p>"),
    ("¿A qué nivel de la estrategia pertenece cada pregunta? (a) ¿Debe Termoibérica cerrar Marruecos? (b) ¿Cómo debe competir en Chile frente a "
     "marcas conocidas? (c) ¿Cómo debe calcularse el bonus de los directores de país?",
     "<p>(a) <b>Corporativo</b>: decide en qué mercados está el grupo (salida o reestructuración, unidad 7; modo de entrada, unidad 9).</p>"
     "<p>(b) <b>Competitivo</b>: cómo gana ese negocio (diferenciación por eficiencia y servicio, unidad 6).</p>"
     "<p>(c) <b>Funcional y de implantación</b>: el sistema de control e incentivos (unidad 10).</p>"),
    ("Nombra la herramienta para cada pregunta: (a) ¿Es atractivo el sector español de las bombas de calor? (b) ¿Por qué Termoibérica supera a "
     "sus rivales en España? (c) ¿Qué tipo de empresa internacional quiere ser? (d) ¿Qué indicadores debe seguir el consejo?",
     "<p>(a) <b>Cinco fuerzas</b>, con el PESTEL para las ayudas europeas a la rehabilitación que tiran de la demanda.</p>"
     "<p>(b) <b>Cadena de valor y VRIO</b>: la red de 1.400 instaladores formados y fieles es valiosa, escasa, difícil de imitar (construida a lo "
     "largo de décadas) y está organizada mediante un programa de puntos.</p><p>(c) La <b>matriz de internacionalización</b> (presión por reducir "
     "costes frente a presión por adaptación local).</p>"
     "<p>(d) Un <b>cuadro de mando integral</b> con su mapa estratégico.</p>"),
    ("Si Iberia crece un 2% en 2027, ¿cuánto tendría que vender Termoibérica en el exterior para que el 30% de la facturación venga de fuera de "
     "Iberia? ¿Es creíble?",
     "<p>Iberia 2027 = 192 × 1,02 = 195,8 M€. Si el exterior es el 30% del total, Iberia es el 70%: total = 195,8 / 0,7 = 279,8 M€ y exterior = "
     "<b>83,9 M€</b>.</p><p>Hoy vende 21 M€ fuera: tendría que cuadruplicarlo en un año con las tres filiales en pérdidas. No es creíble; "
     "conviene fijar un objetivo nuevo, más bajo y ligado a indicadores de implantación (instaladores certificados, plazo de entrega, margen por país).</p>"),
    ("Reescribe esta respuesta para que puntúe: «La estrategia de Termoibérica es internacional porque exporta».",
     "<p><b>Conclusión:</b> en la práctica Termoibérica ha seguido una estrategia <b>internacional</b> (el cuadrante de la asignatura con baja "
     "adaptación y poca atención al coste): ha replicado el modelo español de Paterna en tres mercados que pedían una adaptación local media o alta y, "
     "en México y Marruecos, costes más bajos.</p><p><b>Evidencia:</b> (1) exporta el mismo catálogo desde Paterna a tres climas distintos; "
     "(2) usa el mismo manual traducido y el mismo programa de puntos; (3) las decisiones de producto, precio y calidad se toman en Paterna sin "
     "voz de las filiales: la petición de un equipo solo de frío tardó siete meses y fue rechazada.</p><p><b>Implicación:</b> ahorra costes de "
     "adaptación, pero el producto no encaja y no compite en costes (México vende el 52% del plan y Marruecos el 28%). No es una estrategia global: "
     "una estrategia global habría buscado escala y ubicaciones de bajo coste, y todo se sigue fabricando en Paterna.</p>"),
]
