"""Unidad 10: hacer que ocurra, implantación y control (M10, Mapfre en Latinoamérica).
Ejemplo de toda la unidad: el caso de clase Termoibérica (plan internacional 2022-2027)."""
from svg import Svg, TONES

N = 10
TITLE = "Hacer que ocurra: implantación y control"
SHORT = "Implantación y control"

INTRO = [
    "Una estrategia vale lo que da su ejecución. Esta unidad trata la <b>implantación estratégica</b>, el módulo 10 del curso: cómo "
    "distinguir una mala estrategia de una estrategia mal ejecutada, cómo alinear la organización (las 7S de McKinsey), cómo la "
    "estructura, la gestión del cambio y el liderazgo hacen real una estrategia, y cómo los sistemas de planificación y control y el "
    "cuadro de mando integral muestran si funciona.",
    "Es la unidad con más peso en el examen. En el caso de clase Termoibérica, las 7S (2 puntos), el cuadro de mando integral (1,5), el "
    "liderazgo y el gobierno (1) y los sistemas de control (0,5) suman 5 de los 10 puntos, más parte de la pregunta integradora. "
    "Termoibérica es el ejemplo de todos los pasos: el plan de 2022 de lograr el 30% de los ingresos fuera de Iberia en 2027 llegó al 10% "
    "en 2026, con tres filiales en pérdidas, un bonus por unidades vendidas que empujó descuentos del 30% en México y un consejo que no "
    "sabía si el proyecto iba por buen camino.",
    "El caso del curso para el módulo es <b>Mapfre en Latinoamérica</b>: una aseguradora española que tuvo que adaptar su estrategia, su "
    "organización y sus controles a países muy distintos. Las preguntas son las mismas que en Termoibérica: qué decide la sede central y "
    "qué decide cada país, cómo se mide cada unidad y qué indicadores le dicen al consejo que la estrategia funciona.",
]

KEYWORDS = [
    ("Implantación", "decisiones y actividades que llevan a la práctica una estrategia formulada, con recursos y tiempo limitados."),
    ("Ajuste estratégico y organizativo", "la estrategia encaja con el entorno; la organización (estructura, sistemas, personas) encaja con la estrategia."),
    ("Las 7S de McKinsey", "estrategia, estructura, sistemas, estilo, personal, habilidades y valores compartidos: siete elementos que deben estar alineados."),
    ("Descongelación, cambio, recongelación", "las tres fases de Lewin del cambio organizativo."),
    ("Centro de responsabilidad", "unidad gestionada según lo que controla su responsable: costes, ingresos, beneficio, inversión o gasto discrecional."),
    ("Indicador clave de desempeño (KPI)", "objetivo medible que dice si una unidad cumple; también orienta la conducta, para bien o para mal."),
    ("Cuadro de mando integral (Balanced Scorecard)", "objetivos, indicadores, metas y acciones en cuatro perspectivas: financiera, clientes, procesos, aprendizaje."),
    ("Mapa estratégico", "los objetivos del cuadro de mando unidos por flechas de causa y efecto, desde el aprendizaje hasta los resultados financieros."),
]

SM_BIG = dict(
    title="Preguntas de implantación en el caso: el orden de la respuesta",
    sm=[
        "<b>Diagnosticar</b>: real frente a plan por unidad y después situar el caso en la matriz formulación × implantación con evidencia en los dos ejes (10.1).",
        "<b>Alinear</b>: una línea por cada S de las 7S con evidencia del caso y lo que debería ser; nombrar el eslabón más débil (10.2).",
        "<b>Organizar y gobernar</b>: la estructura que necesita la estrategia, quién la lidera, quién depende de quién, qué deciden la sede y los países (10.3, 10.5).",
        "<b>Cambiar</b>: Lewin con acciones fechadas; cada resistencia nombrada con la táctica que le encaja (10.4).",
        "<b>Medir</b>: el centro de responsabilidad y el incentivo adecuados y después un cuadro de mando integral con metas y un mapa estratégico (10.6, 10.7).",
    ],
    rule="Diagnosticar → alinear las 7S → organizar y gobernar → cambiar → medir.",
)


# ------------------------------------------------------------------ 10.1 matrix
def fig_matrix():
    s = Svg(640, 348, "Izquierda: matriz de dos por dos de la estrategia formulada (apropiada o no) frente a la estrategia implantada "
                      "(excelente o deficiente): éxito, rescate o ruina, problema, fracaso. Termoibérica está en fracaso; el fundador lo "
                      "lee como problema. Derecha: ajuste estratégico entre entorno y estrategia, ajuste organizativo entre estrategia y "
                      "organización.")
    s.text(245, 18, "Formulación × implantación", size=11.5, bold=True)
    x, y, w, h = 100, 32, 290, 236
    cells = [["se cumplen los objetivos de crecimiento, valor o beneficio", "la ejecución gana tiempo para corregirla, o acelera la caída"],
             ["una buena estrategia parece mala; riesgo de abandonarla", "difícil de diagnosticar: cada problema oculta al otro"]]
    titles = [["Éxito", "Rescate o ruina"], ["Problema", "Fracaso"]]
    tones = [["green", "orange"], ["orange", "red"]]
    s.matrix(x, y, w, h, 2, 2, cells, titles=titles, tones=tones, size=10.5,
             xticks=["Apropiada", "Inapropiada"], yticks=["Excelente", "Deficiente"],
             xlabel="Estrategia formulada", ylabel="Estrategia implantada")
    # Termoibérica dots in the bottom row
    # the arrow stays in the Trouble cell and stops 1 px short of the dot just across the border
    s.circle(214, 252, 6, fill="white", stroke="orange", sw=1.8)
    s.text(204, 256, "visión del fundador", size=10, color="orange", anchor="end")
    s.arrow(221, 252, 248, 252, color="orange", dash="3 3", sw=1.3)
    s.circle(255, 252, 6, fill="orange", stroke="orange")
    s.text(265, 256, "Termoibérica 2026", size=10, color="orange", anchor="start", bold=True)
    # right panel: the two fits
    s.text(523, 18, "Dos ajustes", size=11.5, bold=True)
    s.box(425, 30, 196, 44, "mercado, rivales, regulación", title="Contexto externo", tone="grey", size=10.5)
    s.box(462, 120, 122, 40, "Estrategia y objetivos", tone="solid_blue", size=11, bold=True)
    s.box(425, 206, 196, 48, "estructura, sistemas, personas, cultura", title="Organización", tone="grey", size=10.5)
    s.arrow(523, 76, 523, 118, color="blue", head="both", sw=1.5, label="ajuste\nestratégico",
            loff=(-10, -2), lanchor="end", lsize=10)
    s.arrow(523, 162, 523, 204, color="green", head="both", sw=1.5, label="ajuste\norganizativo",
            loff=(-10, -2), lanchor="end", lsize=10)
    s.box(415, 266, 217, 78, "ajuste estratégico roto en México (calefacción para un mercado de frío); el organizativo, en los "
                             "tres (sistemas españoles, líder a tiempo parcial)", title="Termoibérica", tone="orange", size=10)
    return s.render()


def mini_matrix():
    s = Svg(200, 110, "Dos ecuaciones: buen plan por mala ejecución es igual a problema; plan débil por gran ejecución es igual a rescate o ruina.")
    rows = [("buen plan", "blue", "mala ejecución", "orange", "problema", "orange"),
            ("plan débil", "orange", "gran ejecución", "green", "rescate o ruina", "red")]
    for i, (a, ta, b, tb, c, tc) in enumerate(rows):
        y = 8 + i * 46
        s.box(4, y, 50, 34, a, tone=ta, size=9, rx=5, pad=3)
        s.text(62, y + 21, "×", size=12, color="fg", bold=True)
        s.box(70, y, 60, 34, b, tone=tb, size=9, rx=5, pad=3)
        s.text(138, y + 21, "=", size=12, color="fg", bold=True)
        s.box(146, y, 50, 34, c, tone="solid_" + tc, size=9, rx=5, pad=3, bold=True)
    s.text(100, 105, "cada eje con su propia evidencia", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 10.2 7S
def fig_7s():
    s = Svg(640, 386, "Las 7S de McKinsey como un hexágono alrededor de los valores compartidos, cada S con el desajuste de Termoibérica en "
                      "una nota; los sistemas son el eslabón más débil.")
    cx, cy = 320, 196
    dx, dy = 112, 104
    pos = {
        "Estructura": (cx - 56, cy - dy), "Estrategia": (cx + 56, cy - dy), "Sistemas": (cx + dx, cy),
        "Estilo": (cx + 56, cy + dy), "Personal": (cx - 56, cy + dy), "Habilidades": (cx - dx, cy),
    }
    order = ["Estructura", "Estrategia", "Sistemas", "Estilo", "Personal", "Habilidades"]
    for i, k in enumerate(order):
        a, b = pos[k], pos[order[(i + 1) % 6]]
        s.line(a[0], a[1], b[0], b[1], color="line", sw=1.4)
        s.line(a[0], a[1], cx, cy, color="line", sw=1.4)
    s.line(pos["Estrategia"][0], pos["Estrategia"][1], pos["Personal"][0], pos["Personal"][1], color="light", sw=1)
    s.line(pos["Estructura"][0], pos["Estructura"][1], pos["Estilo"][0], pos["Estilo"][1], color="light", sw=1)
    s.line(pos["Habilidades"][0], pos["Habilidades"][1], pos["Sistemas"][0], pos["Sistemas"][1], color="light", sw=1)
    hard = {"Estructura", "Estrategia", "Sistemas"}
    for k, (px, py) in pos.items():
        tone = "solid_red" if k == "Sistemas" else ("blue" if k in hard else "purple")
        s.circle(px, py, 33, tone=tone, text=k, size=10.5, bold=True, sw=1.6)
    s.circle(cx, cy, 40, tone="purple", text="Valores compartidos", size=10.5, bold=True, sw=1.6)
    # callouts
    R, L, W = 480, 6, 154
    calls = [
        ("Estrategia", (R, 12, W, 96), "nunca eligió qué estandarizar y qué adaptar: una estrategia internacional (“copiar España”) por defecto", (pos["Estrategia"][0] + 33, pos["Estrategia"][1] - 8), (R, 60)),
        ("Sistemas: eslabón más débil", (R, 140, W, 116), "ERP e informe de ventas copiados de España; 80% del bonus por unidades → descuentos del 30% en "
                                                        "México; el consejo solo ve ventas y margen", (pos["Sistemas"][0] + 33, cy), (R, cy)),
        ("Estilo", (R, 268, W, 76), "cultura de ingeniería centralizada: 7 meses para decir “no” a un equipo solo frío", (pos["Estilo"][0] + 33, pos["Estilo"][1] + 4), (R, 304)),
        ("Estructura", (L, 22, W, 80), "la dirige a tiempo parcial el director comercial de Iberia; las filiales no tienen voz en Paterna", (pos["Estructura"][0] - 33, pos["Estructura"][1] - 8), (L + W, 60)),
        ("Habilidades", (L, 140, W, 112), "35 + 22 + 0 instaladores certificados fuera frente a 1.400 en casa; nadie en Paterna conoce la NOM ni las normas chilenas",
         (pos["Habilidades"][0] - 33, cy), (L + W, cy)),
        ("Personal", (L, 268, W, 76), "tres directores de país sin nada en común; ninguno ha trabajado en la fábrica", (pos["Personal"][0] - 33, pos["Personal"][1] + 4), (L + W, 304)),
    ]
    for t, (bx, by, bw, bh), txt, a, b in calls:
        s.line(a[0], a[1], b[0], b[1], color="red", dash="3 3", sw=1.2)
        s.box(bx, by, bw, bh, txt, title=t, tone="red", size=10, sw=2.2 if t.startswith("Sistemas") else 1.2)
    s.line(cx, cy - 40, cx, 52, color="red", dash="3 3", sw=1.2)
    s.box(226, 4, 188, 48, "el “producto perfecto” se convierte en rigidez", title="Valores compartidos", tone="red", size=10)
    s.legend(196, 378, [("blue", "S duras"), ("purple", "S blandas"), ("solid_red", "eslabón más débil")], size=10)
    return s.render()


def mini_7s():
    s = Svg(200, 110, "Tres S duras a la izquierda y cuatro S blandas a la derecha, todas unidas entre sí; los sistemas en rojo.")
    left = [("Estrategia", "blue"), ("Estructura", "blue"), ("Sistemas", "solid_red")]
    right = ["Estilo", "Personal", "Habilidades", "Valores compartidos"]
    for i in range(3):
        for j in range(4):
            s.line(78, 18 + i * 34, 100, 14 + j * 26, color="line", sw=0.9)
    for i, (t, tone) in enumerate(left):
        s.box(4, 7 + i * 34, 74, 22, t, tone=tone, size=9.5, rx=5, pad=2, bold=True)
    for j, t in enumerate(right):
        s.box(100, 4 + j * 26, 96, 20, t, tone="purple", size=9.5, rx=5, pad=2)
    return s.render()


# ------------------------------------------------------------------ 10.3 structure
def fig_structure():
    s = Svg(640, 352, "La estructura sigue a la estrategia: una empresa simple crece hasta una funcional; la integración vertical, la "
                      "diversificación relacionada, la diversificación no relacionada y la expansión internacional llevan cada una a su "
                      "estructura. Termoibérica sigue siendo funcional.")
    s.text(296, 18, "Estrategia", size=11, bold=True, color="orange")
    s.text(459, 18, "Estructura resultante", size=11, bold=True, color="blue")
    s.text(587, 18, "Ejemplo", size=11, bold=True, color="muted")
    s.box(6, 150, 56, 46, "Simple", tone="grey", size=11, bold=True)
    s.box(106, 150, 90, 46, "Funcional", tone="blue", size=11, bold=True)
    s.arrow(63, 173, 104, 173, color="fg", sw=1.4, label="crece", lsize=10, loff=(0, -7))
    rows = [
        ("Integración vertical", "Funcional centralizada", "una empresa, funciones dirigidas desde la sede", "petróleo, acero: una cadena de valor"),
        ("Diversificación relacionada", "Multidivisional (forma M)", "divisiones por producto o mercado", "DuPont y GM, años 20 (Chandler)"),
        ("Diversificación no relacionada", "Holding", "empresas independientes, control financiero", "conglomerados"),
        ("Expansión internacional", "División internacional", "luego producto global, por país o matriz", "Termoibérica hoy: funcional + un proyecto a tiempo parcial"),
    ]
    for i, (st, tit, txt, ex) in enumerate(rows):
        y = 34 + i * 68
        s.arrow(197, 173, 224, y + 29, color="orange", sw=1.3)
        s.box(226, y, 140, 58, st, tone="orange", size=11, bold=True)
        s.arrow(367, y + 29, 390, y + 29, color="blue", sw=1.4)
        s.box(392, y, 136, 58, txt, title=tit, tone="blue", size=10, title_size=10.5)
        s.box(536, y, 98, 58, ex, tone="orange" if i == 3 else "grey", size=10)
    s.box(6, 232, 190, 96, "estudiada en estrategias de crecimiento; el cambio de estructura es lento y desigual; una nueva estructura por "
                           "sí sola no mejora los resultados", title="Límites de la regla", tone="white", size=10)
    s.box(226, 310, 408, 38, "**Termoibérica 2027**: división internacional con director a tiempo completo que reporta al CEO; "
                             "después, una matriz ligera (plataforma × país)", tone="green", size=10.5)
    return s.render()


def mini_structure():
    s = Svg(200, 110, "Una etiqueta de estrategia con una flecha hacia un pequeño organigrama: la estructura sigue a la estrategia.")
    s.box(4, 34, 72, 28, "estrategia", tone="solid_orange", size=10, bold=True, rx=14)
    s.arrow(78, 48, 94, 48, color="fg", sw=1.4)
    s.box(124, 8, 48, 20, "CEO", tone="blue", size=9, rx=4, pad=2)
    s.line(148, 28, 148, 40, color="muted")
    s.line(114, 40, 182, 40, color="muted")
    for k in range(3):
        xx = 99 + k * 34
        s.line(xx + 15, 40, xx + 15, 50, color="muted")
        s.box(xx, 50, 30, 22, ["Méx", "Chi", "Mar"][k], tone="grey", size=9, rx=4, pad=2)
    s.text(100, 98, "la estructura sigue a la estrategia", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 10.4 change
def fig_change():
    s = Svg(640, 342, "Las tres fases de Lewin con las acciones de Termoibérica; la resistencia individual, de grupo y organizativa "
                      "frenando; cinco tácticas que reducen la resistencia.")
    s.text(320, 16, "Detonante: peores resultados y grupos de interés descontentos → agente: la alta dirección (cambios formales e informales)",
           size=10.5, color="muted", italic=True)
    phases = [
        ("1. Descongelación", "hacer sentir la necesidad: 21 M€ frente a 42 M€ del plan, dimite el director de Chile, el socio amenaza con salir"),
        ("2. Cambio", "división internacional, gama de frío para México, stock de repuestos en Santiago, nuevos KPI (2027)"),
        ("3. Recongelación", "consolidarlo: bonus por margen y servicio, CMI trimestral, rotación por Paterna (2028)"),
    ]
    xs = [14, 226, 438]
    for i, (t, d) in enumerate(phases):
        s.box(xs[i], 28, 188, 84, d, title=t, tone="blue", size=10.5)
        if i:
            s.arrow(xs[i] - 23, 70, xs[i] - 2, 70, color="blue", sw=1.8)
    res = [
        ("Resistencia individual", "hábitos, miedo, pérdida de derechos: “40 ingenieros, sin tiempo para rediseñar a 127 V”"),
        ("Resistencia de grupo", "los comités de Paterna pierden su poder sobre producto y precio"),
        ("Resistencia organizativa", "rutinas y cultura: “mejor no vender que vender algo que no sea 100%”"),
    ]
    for i, (t, d) in enumerate(res):
        s.box(xs[i], 156, 188, 66, d, title=t, tone="red", size=10)
        s.arrow(xs[i] + 94, 155, xs[i] + 94, 115, color="red", sw=1.6, label="frena" if i == 0 else None,
                lsize=10, loff=(6, 4), lanchor="start")
    tactics = ["Información y comunicación", "Participación y compromiso", "Negociación e incentivos",
               "Difusión rápida del cambio", "Apoyo de personas clave"]
    for k, t in enumerate(tactics):
        x = 14 + k * 123
        s.box(x, 262, 116, 44, t, tone="green", size=10)
        s.line(x + 58, 262, x + 58, 248, color="green", sw=1.4)
    s.line(72, 248, 564, 248, color="green", sw=1.4)
    for i in range(3):
        s.arrow(xs[i] + 94, 248, xs[i] + 94, 225, color="green", sw=1.6)
    s.text(14, 330, "Tácticas: una por resistencia. Ingeniería: un equipo de adaptación dedicado, pagado con el presupuesto internacional "
                    "(negociación).", size=10, color="green", anchor="start")
    return s.render()


def mini_change():
    s = Svg(200, 110, "Un bloque de hielo se funde en agua y vuelve a congelarse con otra forma: descongelar, cambiar, recongelar.")
    s.rect(8, 26, 44, 44, fill="blue_s", stroke="blue", rx=4, sw=1.4)
    s.path("M78,58 q8,-10 16,0 t16,0 t16,0", color="blue", sw=2)
    s.path("M78,68 q8,-10 16,0 t16,0 t16,0", color="blue", sw=2)
    s.rect(150, 14, 40, 56, fill="green_s", stroke="green", rx=4, sw=1.4)
    s.arrow(55, 48, 72, 48, color="fg", sw=1.3)
    s.arrow(129, 48, 146, 48, color="fg", sw=1.3)
    s.text(32, 88, "descongelar", size=9.5, color="blue", bold=True)
    s.text(102, 88, "cambiar", size=9.5, color="blue", bold=True)
    s.text(168, 88, "recongelar", size=9.5, color="green", bold=True)
    s.text(100, 104, "la resistencia frena en cada fase", size=9, color="red")
    return s.render()


# ------------------------------------------------------------------ 10.5 leadership
def fig_leadership():
    s = Svg(640, 338, "Gobierno internacional de Termoibérica: cómo se dirigió de 2024 a 2026 a la izquierda y la propuesta para 2027 a la "
                      "derecha, con un director internacional a tiempo completo, derechos de decisión repartidos y un cuadro de mando "
                      "trimestral para el consejo.")
    s.line(320, 8, 320, 330, color="line", dash="4 4")
    # left: actual
    s.text(160, 18, "2024–2026: cómo se dirigió", size=11.5, bold=True, color="red")
    s.box(70, 28, 180, 36, "Consejo: familia Soler + 2 independientes", tone="grey", size=10)
    s.line(160, 64, 160, 76, color="muted")
    s.box(110, 76, 100, 26, "CEO", tone="grey", size=10.5, bold=True)
    s.line(160, 102, 160, 114, color="muted")
    s.box(50, 114, 220, 44, "lleva lo internacional a tiempo parcial: “10% del negocio, 50% de mi tiempo”", title="Director comercial de Iberia",
          tone="orange", size=10)
    s.line(160, 158, 160, 172, color="muted")
    s.line(57, 172, 263, 172, color="muted")
    cl = [("México", "exdueño"), ("Chile", "expatriado"), ("Marruecos", "elegido por el socio")]
    for k, (c, p) in enumerate(cl):
        x = 10 + k * 103
        s.line(x + 47, 172, x + 47, 184, color="muted")
        s.box(x, 184, 94, 48, p, title=c, tone="grey", size=10)
    s.box(10, 248, 300, 42, "Los comités de Paterna deciden producto, precio y calidad; las filiales no tienen voz", tone="red", size=10)
    s.arrow(160, 247, 160, 235, color="red", sw=1.4)
    s.text(160, 308, "El consejo ve dos páginas: solo ventas y margen", size=10, color="red")
    s.text(160, 324, "Nadie sabe cuántos instaladores hay certificados fuera", size=10, color="red")
    # right: proposal
    s.text(480, 18, "2027: gobierno propuesto", size=11.5, bold=True, color="green")
    s.box(380, 28, 200, 36, "Consejo: CMI trimestral, regla de salida por país", tone="green", size=10)
    s.line(480, 64, 480, 76, color="muted")
    s.box(430, 76, 100, 26, "CEO", tone="grey", size=10.5, bold=True)
    s.line(480, 102, 480, 114, color="muted")
    s.box(370, 114, 220, 44, "a tiempo completo; reporta al CEO; puesto en el comité de producto", title="Director internacional",
          tone="solid_green", size=10)
    s.line(480, 158, 480, 172, color="muted")
    s.line(377, 172, 583, 172, color="muted")
    cr = [("México", "centro de beneficios"), ("Chile", "centro de beneficios"), ("Marruecos", "consejo conjunto")]
    for k, (c, p) in enumerate(cr):
        x = 330 + k * 103
        s.line(x + 47, 172, x + 47, 184, color="muted")
        s.box(x, 184, 94, 48, p, title=c, tone="green", size=10)
    s.box(330, 244, 146, 86, "plataforma, marca, calidad mínima, programa de instaladores", title="Decide la sede", tone="blue", size=10)
    s.box(484, 244, 146, 86, "gama sobre la plataforma, precio, canal, contratación local", title="Decide cada país", tone="green", size=10)
    return s.render()


def fig_styles():
    s = Svg(640, 312, "Izquierda: estilo de liderazgo según la dirección estratégica: el crecimiento necesita un emprendedor, la cosecha un "
                      "profesional, la estabilidad un conservador y la supervivencia un visionario. Derecha: fuentes de poder "
                      "organizativas y personales.")
    s.text(200, 18, "El estilo sigue a la dirección estratégica", size=11.5, bold=True)
    rows = [
        ("Crecimiento", "Emprendedor", "innovador, intuitivo, optimista, asume riesgos"),
        ("Cosecha o crecimiento estable", "Profesional", "trabaja en equipo, estable, prudente, acepta cambios pequeños"),
        ("Estabilidad", "Conservador", "dominante, calculador, eficiente, fiel a sus prioridades"),
        ("Supervivencia", "Visionario", "fuerte, analítico, exigente, asume riesgos, flexible con los recursos"),
    ]
    for i, (d, st, tr) in enumerate(rows):
        y = 30 + i * 60
        hi = i == 3
        s.box(8, y, 118, 52, d, tone="solid_orange" if hi else "orange", size=10.5, bold=True)
        s.arrow(127, y + 26, 148, y + 26, color="fg", sw=1.3)
        s.box(150, y, 242, 52, tr, title=st, tone="solid_blue" if hi else "blue", size=10)
    s.text(8, 286, "Termoibérica fuera ha pasado del crecimiento a la supervivencia:", size=10.5, color="orange", anchor="start", bold=True)
    s.text(8, 302, "necesita un visionario con empuje de emprendedor, no un conservador leal.", size=10.5, color="orange", anchor="start", bold=True)
    s.text(522, 18, "Fuentes de poder", size=11.5, bold=True)
    s.text(522, 40, "Del puesto (organizativas)", size=10.5, color="blue", bold=True)
    for k, t in enumerate(["Legítimo", "De recompensa", "Coercitivo", "De información"]):
        s.box(414 + (k % 2) * 110, 48 + (k // 2) * 34, 104, 28, t, tone="blue", size=10.5)
    s.text(522, 136, "De la persona (personales)", size=10.5, color="purple", bold=True)
    for k, t in enumerate(["Experto", "Referente"]):
        s.box(414 + k * 110, 144, 104, 28, t, tone="purple", size=10.5)
    s.box(414, 186, 214, 94, "el nuevo director internacional necesita poder **experto** (ha dirigido filiales en América) y "
                             "poder **legítimo** (reporta al CEO, gestiona el presupuesto internacional)", tone="green", size=10)
    return s.render()


def mini_leadership():
    s = Svg(200, 110, "Dos círculos que se solapan: la gestión afronta la complejidad, el liderazgo afronta el cambio; una empresa necesita los dos.")
    s.raw('<circle cx="76" cy="50" r="40" fill="#2f5bd3" fill-opacity="0.12" stroke="#2f5bd3" stroke-width="1.4"/>')
    s.raw('<circle cx="124" cy="50" r="40" fill="#b8460f" fill-opacity="0.12" stroke="#b8460f" stroke-width="1.4"/>')
    s.text(58, 54, "gestionar", size=10, color="blue", bold=True)
    s.text(146, 54, "liderar", size=10, color="orange", bold=True)
    s.text(100, 54, "ambos", size=9.5, color="fg", bold=True)
    s.text(52, 101, "complejidad", size=9.5, color="blue")
    s.text(150, 101, "cambio", size=9.5, color="orange")
    return s.render()


# ------------------------------------------------------------------ 10.6 control
def fig_control():
    s = Svg(640, 346, "Cinco centros de responsabilidad, del gasto discrecional al centro de inversión: qué controla cada responsable "
                      "(costes, ingresos, capital), por qué se mide cada uno y qué unidad de Termoibérica encaja en cada tipo.")
    s.text(88, 18, "Centro de responsabilidad", size=10.5, bold=True, color="blue")
    for j, t in enumerate(["costes", "ingresos", "capital"]):
        s.text(206 + j * 48, 18, t, size=10.5, bold=True, color="muted")
    s.text(412, 18, "Se mide por", size=10.5, bold=True, color="muted")
    s.text(560, 18, "Unidad de Termoibérica", size=10.5, bold=True, color="orange")
    rows = [
        ("Centro de gasto discrecional", [0.5, 0, 0], "crecimiento del presupuesto anual", "RR. HH., jurídico e informática en Paterna", "grey"),
        ("Centro de costes", [1, 0, 0], "coste por unidad, defectos, eficiencia", "la planta de Paterna", "grey"),
        ("Centro de ingresos", [0, 1, 0], "volumen o valor de ventas", "filiales como se dirigieron en 2024–26 (unidades)", "orange"),
        ("Centro de beneficios", [1, 1, 0], "margen operativo", "cada país desde 2027", "green"),
        ("Centro de inversión", [1, 1, 1], "ROI = beneficio / capital empleado", "división internacional (incl. la compra de 11 M€)", "grey"),
    ]
    for i, (t, ctl, meas, ex, tone) in enumerate(rows):
        y = 30 + i * 58
        s.box(8, y, 160, 50, "", title=t, tone="blue", size=10, title_size=10.5)
        for j, v in enumerate(ctl):
            cx = 206 + j * 48
            if v == 1:
                s.circle(cx, y + 25, 11, tone="solid_green")
            elif v == 0.5:
                s.circle(cx, y + 25, 11, tone="green", sw=1.4)
                s.text(cx, y + 29, "½", size=10, color="green", bold=True)
            else:
                s.circle(cx, y + 25, 11, tone="white")
        s.box(348, y, 130, 50, meas, tone="grey", size=10)
        s.box(486, y, 148, 50, ex, tone=tone, size=10)
    s.arrow(187, 36, 187, 316, color="muted", sw=1.2)
    s.vtext(177, 176, "más autonomía", size=10, color="muted", bold=False)
    s.text(320, 338, "Medir a cada responsable por lo que de verdad controla y por lo que necesita la estrategia.", size=10.5, color="fg", bold=True)
    return s.render()


def fig_incentive():
    s = Svg(640, 322, "El bonus por volumen de unidades en Termoibérica: descuentos en México que pierden dinero en cada unidad extra, un "
                      "director chileno penalizado por rechazar pedidos que no podía entregar; tres trampas de los objetivos; y el diseño "
                      "corregido.")
    s.text(320, 18, "Lo que se mide es lo que se obtiene: el bonus por unidades", size=11.5, bold=True)
    s.box(8, 32, 150, 156, "unidades vendidas = **80%** del bonus de cada director de país; el objetivo se fija en unidades, no en margen", title="KPI", tone="orange", size=10.5)
    lanes = [
        (32, "México", "descuentos del 30% para llegar a la cifra", "precio 70 frente a coste variable 75 (ilustrativo): cada unidad extra pierde dinero; margen −8,5%"),
        (118, "Chile", "rechaza pedidos que no puede entregar en 12 semanas", "último del ranking, pierde el bonus, dimite en octubre de 2026"),
    ]
    for y, c, beh, res in lanes:
        s.arrow(159, 110, 190, y + 35, color="orange", sw=1.4)
        s.box(192, y, 196, 70, beh, title=c, tone="orange", size=10.5)
        s.arrow(389, y + 35, 412, y + 35, color="red", sw=1.6)
        s.box(414, y, 218, 70, res, title="Resultado", tone="red", size=10.5)
    pits = [("Medida equivocada", "se cuentan unidades; se ignoran margen y servicio"),
            ("Nivel equivocado", "42 M€ fuera previstos para 2026; 21 M€ logrados"),
            ("Competencia interna", "un ranking de directores de país; nadie comparte")]
    for k, (t, d) in enumerate(pits):
        s.box(8 + k * 210, 200, 202, 54, d, title=t, tone="grey", size=10)
    s.box(8, 266, 624, 50, "**Solución**: cada país como centro de beneficios; bonus = 40% margen operativo + 30% servicio\n(plazo, "
                           "reclamaciones) + 30% instaladores certificados; tope del 10% a los descuentos", tone="green", size=10.5)
    return s.render()


def mini_control():
    s = Svg(200, 110, "Bucle de control: planificar, medir, comparar, corregir y vuelta a planificar.")
    nodes = [(100, 14, "planificar"), (168, 52, "medir"), (100, 90, "comparar"), (32, 52, "corregir")]
    for (x, y, t) in nodes:
        s.box(x - 30, y - 11, 60, 22, t, tone="blue" if t != "corregir" else "orange", size=9.5, rx=11, pad=2, bold=True)
    s.arrow(132, 16, 160, 38, color="muted", sw=1.2)
    s.arrow(160, 66, 132, 86, color="muted", sw=1.2)
    s.arrow(68, 86, 40, 66, color="muted", sw=1.2)
    s.arrow(40, 38, 68, 16, color="muted", sw=1.2)
    s.text(100, 56, "¿desviación?", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 10.7 BSC
def fig_bsc():
    s = Svg(640, 396, "Mapa estratégico del negocio internacional de Termoibérica: objetivos de aprendizaje y crecimiento, de procesos "
                      "internos, de clientes y financieros, cada uno con un indicador y una meta para 2027, unidos por flechas de causa y "
                      "efecto de abajo arriba.")
    s.text(372, 16, "Mapa estratégico: Termoibérica internacional, metas para 2027", size=11.5, bold=True)
    bands = [("Financiera", "green"), ("Clientes", "orange"),
             ("Procesos\ninternos", "blue"), ("Aprendizaje y\ncrecimiento", "purple")]
    BY = [26, 112, 198, 284]
    for k, ((t, tone), y) in enumerate(zip(bands, BY)):
        # perspectives separated by rules, not filled bands, so the cause-and-effect arrows cross no box
        s.box(8, y, 104, 80, t, tone=tone, size=10.5, bold=True)
        if k:
            s.line(118, y - 3, 632, y - 3, color="line", sw=1, dash="4 3")
    SX = [126, 299, 472]
    W, H = 154, 50

    def obj(slot, band, title, kpi, w=W):
        x, y = SX[slot], BY[band] + 15
        s.box(x, y, w, H, kpi, title=title, tone="white", size=10, title_size=10.5)
        return x, y

    obj(0, 0, "Disciplina de precios", "descuento medio 30% → ≤10%")
    obj(1, 0, "Crecimiento rentable fuera", "ventas 21 M€ → 28 M€; margen −8,4% → ≥0", w=327)
    obj(0, 1, "Clientes que repiten", "pedidos repetidos ≥60%")
    obj(2, 1, "Menos averías", "reclamaciones/100 México 4,8 → 2,0")
    obj(0, 2, "Instaladores locales", "57 → 300 certificados fuera")
    obj(1, 2, "Una plataforma, gama local", "equipo de frío, México, T3")
    obj(2, 2, "Repuestos en local", "plazo Chile 12 → 4 sem.")
    obj(0, 3, "Equipos de país", "rotación México 31% → 15%")
    obj(2, 3, "Incentivos alineados", "bonus por margen + servicio")

    def up(x1, b1, x2, b2):
        s.arrow(x1, BY[b1] + 15, x2, BY[b2] + 15 + H + 1, color="fg", sw=1.4)

    up(203, 3, 203, 2)          # teams -> installers
    up(268, 3, 330, 2)          # teams -> range
    up(549, 3, 549, 2)          # incentives -> spares
    up(203, 2, 203, 1)          # installers -> customers buy again
    up(330, 2, 268, 1)          # range -> customers buy again
    up(549, 2, 549, 1)          # spares -> fewer failures
    up(203, 1, 203, 0)          # buy again -> price discipline
    up(268, 1, 340, 0)          # buy again -> growth
    up(549, 1, 549, 0)          # fewer failures -> growth
    s.arrow(281, 66, 298, 66, color="fg", sw=1.4)   # price discipline -> growth
    s.text(320, 386, "De abajo arriba: si esto mejora, aquello mejora. Indicadores adelantados abajo, resultados financieros arriba.",
           size=10.5, color="muted", italic=True)
    return s.render()


def mini_bsc():
    s = Svg(200, 110, "Cuatro capas apiladas, aprendizaje, procesos, clientes y dinero, con una flecha que sube a través de ellas.")
    layers = [("€ resultados", "green"), ("clientes", "orange"), ("procesos", "blue"), ("aprendizaje", "purple")]
    for i, (t, tone) in enumerate(layers):
        y = 4 + i * 22
        s.box(40, y, 120, 18, t, tone=tone, size=9.5, rx=4, pad=2, bold=True)
    s.arrow(22, 90, 22, 6, color="fg", sw=1.6)
    s.arrow(178, 90, 178, 6, color="fg", sw=1.6)
    s.text(100, 106, "causa → efecto, de abajo arriba", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ backup slides (figs)
def fig_by_unit():
    """10.1: actual vs plan per unit (Exhibit 1), and the cell each unit falls in."""
    s = Svg(640, 304, "Ventas frente al plan en 2026 por unidad, con el margen operativo y la celda de la matriz formulación por "
                      "implantación: Iberia 101% éxito, México 52% fracaso, Chile 68% problema, Marruecos 28% fracaso, exterior 50% fracaso.")
    s.text(18, 18, "Unidad", size=10.5, anchor="start", bold=True, color="muted")
    s.text(120, 18, "Ventas frente al plan, 2026", size=10.5, anchor="start", bold=True, color="muted")
    s.text(392, 18, "Margen", size=10.5, bold=True, color="muted")
    s.text(432, 18, "Celda en la matriz", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("Iberia", "192,0 / 190,0", 101, "+10,1%", "Éxito", "green", "producto, red y servicio encajan"),
            ("México", "12,4 / 24,0", 52, "−8,5%", "Fracaso", "red", "producto equivocado, descuentos del 30%"),
            ("Chile", "6,1 / 9,0", 68, "−3,2%", "Problema", "orange", "producto válido; entregas a 12 semanas"),
            ("Marruecos", "2,5 / 9,0", 28, "−21,0%", "Fracaso", "red", "choque de marca; 0 instaladores"),
            ("Exterior", "21,0 / 42,0", 50, "−8,4%", "Fracaso", "solid_red", "débil en ambos ejes, no solo personas")]
    bar = {"green": "#1f7a4d", "orange": "#b8460f", "red": "#b03a3a", "solid_red": "#b03a3a"}
    for i, (u, sp, pct, m, cell, tone, ev) in enumerate(rows):
        y = 28 + i * 48
        s.rect(10, y, 620, 42, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        if i == 4:
            s.line(10, y - 3, 630, y - 3, color="muted", sw=1)
        s.text(18, y + 17, u, size=11, anchor="start", bold=True)
        s.text(18, y + 32, sp, size=9.5, anchor="start", color="muted")
        s.rect(120, y + 12, pct * 2, 18, fill=bar[tone], stroke=bar[tone], rx=3, opacity=0.85)
        s.text(120 + pct * 2 + 6, y + 21, "%d%%" % pct, size=10.5, anchor="start", valign="middle", bold=True)
        s.text(392, y + 21, m, size=10.5, valign="middle", bold=True, color="green" if m.startswith("+") else "red")
        s.pill(432, y + 4, cell, tone=tone, size=10)
        s.text(432, y + 35, ev, size=9.5, anchor="start", color="fg")
    s.line(320, 24, 320, 270, color="muted", sw=1, dash="3 3")
    s.text(320, 284, "100% del plan", size=9.5, color="muted")
    s.text(18, 298, "Chile: arreglar la ejecución. México y Marruecos: decidir primero la estrategia y después ejecutar.", size=10.5, anchor="start",
           bold=True, color="orange")
    return s.render()


def fig_7s_priority():
    """10.2: which S to change first."""
    s = Svg(640, 332, "Las siete S situadas según el tiempo que tardan en cambiar y su peso en la brecha de Termoibérica: estrategia, "
                      "sistemas y estructura son rápidas y decisivas; las habilidades son decisivas pero lentas; estilo, personal y valores "
                      "compartidos vienen después. Derecha: el orden del plan.")
    CX0, CX1, CY0, CY1 = 80, 420, 40, 270
    s.text(CX0, 30, "rápidas y decisivas: primero", size=10, anchor="start", bold=True, color="green")
    s.text(CX1, 30, "decisivas y lentas: empezar ya", size=10, anchor="end", bold=True, color="orange")
    s.line((CX0 + CX1) / 2, CY0, (CX0 + CX1) / 2, CY1, color="light", sw=1, dash="4 3")
    s.line(CX0, (CY0 + CY1) / 2, CX1, (CY0 + CY1) / 2, color="light", sw=1, dash="4 3")
    s.text(CX0 + 6, CY1 - 6, "rápidas, menos peso", size=9.5, anchor="start", color="muted")
    s.text(CX1 - 6, CY1 - 6, "lentas, menos peso: sin soltarlas", size=9.5, anchor="end", color="muted")
    s.arrow(66, CY1, 66, CY0, color="muted", sw=1.2)
    s.vtext(52, (CY0 + CY1) / 2, "peso en la brecha", size=10.5)
    s.arrow(CX0, 282, CX1, 282, color="muted", sw=1.2)
    s.text(CX0, 297, "meses", size=10, anchor="start", color="muted")
    s.text(CX1, 297, "años", size=10, anchor="end", color="muted")
    s.text((CX0 + CX1) / 2, 297, "tiempo para cambiar", size=10.5, bold=True)

    def P(x, y):
        return CX0 + x * (CX1 - CX0), CY1 - y * (CY1 - CY0)
    pts = [("Estrategia", 0.08, 0.95, "#2f5bd3", "r"), ("Sistemas", 0.22, 0.86, "#b03a3a", "r"), ("Estructura", 0.30, 0.72, "#2f5bd3", "r"),
           ("Personal", 0.45, 0.58, "#6b3fb3", "l"), ("Habilidades", 0.80, 0.82, "#6b3fb3", "r"), ("Estilo", 0.70, 0.35, "#6b3fb3", "r"),
           ("Valores compartidos", 0.92, 0.45, "#6b3fb3", "l")]
    for name, x, y, c, side in pts:
        px, py = P(x, y)
        s.circle(px, py, 7, fill=c, stroke="#ffffff", sw=1.5)
        if side == "r":
            s.text(px + 11, py + 4, name, size=10.5, anchor="start", bold=True)
        else:
            s.text(px - 11, py + 4, name, size=10.5, anchor="end", bold=True)
    lx = CX0
    for c, t in [("#2f5bd3", "S duras"), ("#6b3fb3", "S blandas"), ("#b03a3a", "eslabón más débil (sistemas)")]:
        s.circle(lx + 6, 318, 6, fill=c, stroke=c)
        s.text(lx + 17, 322, t, size=10, anchor="start", color="muted")
        lx += 17 + len(t) * 5.6 + 18
    s.text(535, 18, "Orden del plan", size=11, bold=True)
    steps = [("1. Estrategia", "dic. 2026: el consejo elige la transnacional, qué estandarizar y qué adaptar", "blue"),
             ("2. Sistemas y estructura", "1.er sem. 2027: centros de beneficios, bonus por margen y servicio, división internacional", "blue"),
             ("3. Personal", "2027: directores de país elegidos para el puesto y formados en Paterna", "purple"),
             ("4. Habilidades, estilo, valores", "2027–29: academias de instaladores, respuestas en semanas, calidad mínima", "purple")]
    for k, (t, d, tone) in enumerate(steps):
        s.box(440, 28 + k * 74, 190, 70, d, tone=tone, title=t, size=10, title_size=10.5, align="start", pad=10)
    return s.render()


def fig_intl_structures():
    """10.3: the structure each international strategy calls for (axes of 9.2)."""
    s = Svg(640, 346, "Las cuatro estrategias internacionales según la presión por costes y la adaptación local, cada una con la estructura "
                      "que le encaja: divisiones mundiales de producto, matriz, división internacional y filiales por país; Termoibérica "
                      "pasa de la división internacional a una matriz ligera.")
    X0, Y0, W, H, g = 100, 26, 528, 258, 4
    qw, qh = (W - g) / 2, (H - g) / 2

    def node(x, y, w, t, tone="white"):
        s.box(x, y, w, 18, t, tone=tone, size=9, rx=4, pad=2)

    def conn(px, py, kids_x, ky):
        """Org-chart connector from a parent's bottom centre to children's top centres."""
        mid = (py + ky) / 2
        s.line(px, py, px, mid, color="muted", sw=1)
        s.line(min(kids_x + [px]), mid, max(kids_x + [px]), mid, color="muted", sw=1)
        for kx in kids_x:
            s.line(kx, mid, kx, ky, color="muted", sw=1)

    quads = [(0, 0, "grey", "line", "Estandarización global", "divisiones mundiales de producto", "fg"),
             (1, 0, "green_s", "green", "Transnacional", "matriz: producto × país", "green"),
             (0, 1, "orange_s", "orange", "Internacional", "división internacional", "orange"),
             (1, 1, "grey", "line", "Multidoméstica", "filiales por país", "fg")]
    for c, r, f, st, t, sub, tc in quads:
        qx, qy = X0 + c * (qw + g), Y0 + r * (qh + g)
        s.rect(qx, qy, qw, qh, fill=f, stroke=st, rx=6, sw=1)
        s.text(qx + 10, qy + 17, t, size=11, anchor="start", bold=True, color=tc)
        s.text(qx + 10, qy + 31, sub, size=9.5, anchor="start", color="muted")
        cx = qx + qw / 2
        if t.startswith("Estandarización"):
            node(cx - 25, qy + 40, 50, "Sede", "blue")
            xs = [qx + 24 + k * 75 for k in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for k, x in enumerate(xs):
                node(x, qy + 76, 64, "Producto " + "ABC"[k])
            s.text(cx, qy + 112, "cada división de producto atiende a todos los países", size=9, color="muted")
        elif t == "Transnacional":
            node(cx - 25, qy + 40, 50, "Sede", "blue")
            conn(cx, qy + 58, [qx + 66, qx + 196], qy + 70)
            node(qx + 18, qy + 70, 96, "Líneas de producto")
            node(qx + 152, qy + 70, 88, "Países")
            s.line(qx + 66, qy + 88, qx + 66, qy + 100, color="muted", sw=1)
            s.line(qx + 196, qy + 88, qx + 196, qy + 100, color="muted", sw=1)
            s.line(qx + 66, qy + 100, qx + 196, qy + 100, color="muted", sw=1)
            s.line(cx, qy + 100, cx, qy + 104, color="muted", sw=1)
            node(cx - 70, qy + 104, 140, "directivos con dos jefes", "green")
            s.pill(qx + qw - 8, qy + 7, "Termoibérica, paso 2", tone="solid_green", size=9, anchor="end", pad=7)
        elif t == "Internacional":
            node(cx - 25, qy + 40, 50, "Sede", "blue")
            conn(cx, qy + 58, [qx + 70, qx + 190], qy + 70)
            node(qx + 22, qy + 70, 96, "Nacional (Iberia)")
            node(qx + 133, qy + 70, 114, "División internacional", "orange")
            conn(qx + 190, qy + 88, [qx + 150, qx + 190, qx + 230], qy + 100)
            for k, cc in enumerate(["MX", "CL", "MA"]):
                node(qx + 135 + k * 40, qy + 100, 30, cc)
            s.pill(qx + qw - 8, qy + 7, "Termoibérica, paso 1", tone="solid_orange", size=9, anchor="end", pad=7)
        else:
            node(cx - 30, qy + 40, 60, "Sede ligera", "blue")
            xs = [qx + 24 + k * 75 for k in range(3)]
            conn(cx, qy + 58, [x + 32 for x in xs], qy + 76)
            for k, x in enumerate(xs):
                node(x, qy + 76, 64, "País %d" % (k + 1))
            s.text(cx, qy + 112, "cada país: gama, precio y planta propios", size=9, color="muted")
    s.arrow(84, Y0 + H, 84, Y0, color="muted", sw=1.2)
    s.vtext(70, Y0 + H / 2, "Presión por reducir costes", size=10.5)
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0 + W / 2, Y0 + H + 30, "Presión por adaptación local", size=10.5, bold=True)
    s.text(X0 + W / 2, Y0 + H + 50, "Termoibérica: división internacional en 2027; matriz ligera cuando crezcan los volúmenes.",
           size=10, color="orange", bold=True)
    return s.render()


def fig_calendar():
    """10.4: Lewin's phases on a calendar, with the resisters."""
    s = Svg(640, 292, "El plan de cambio de Termoibérica desde la reunión del consejo del 18 de diciembre de 2026 hasta 2028: "
                      "descongelación, cambio y recongelación con un hito por trimestre, y cuatro resistencias con la fecha y la táctica "
                      "de cada una.")
    X0, cw = 14, 102
    cols = ["dic. 2026", "T1 2027", "T2 2027", "T3 2027", "T4 2027", "2028"]
    s.box(X0, 8, 136, 26, "1. Descongelación", tone="blue", size=10.5, bold=True)
    s.box(X0 + 138, 8, 372, 26, "2. Cambio (2027)", tone="blue", size=10.5, bold=True)
    s.box(X0 + 512, 8, 100, 26, "3. Recongelación", tone="green", size=10.5, bold=True, pad=4)
    s.line(X0, 58, X0 + 6 * cw, 58, color="muted", sw=1.4)
    for k, c in enumerate(cols):
        x = X0 + k * cw
        s.line(x, 54, x, 62, color="muted", sw=1.2)
        s.text(x + cw / 2, 48, c, size=10, bold=True, color="muted")
    s.line(X0 + 6 * cw, 54, X0 + 6 * cw, 62, color="muted", sw=1.2)
    miles = [("18 de diciembre", "el consejo aprueba el plan; responder al socio marroquí antes de fin de año"),
             ("Enero", "brecha mostrada en Paterna; director internacional a tiempo completo"),
             ("2.º trimestre", "centros de beneficios y nuevo bonus; stock de repuestos en Santiago"),
             ("3.er trimestre", "equipo solo frío para México sobre la plataforma"),
             ("4.º trimestre", "primer cuadro de mando trimestral al consejo; revisión de la regla de salida"),
             ("2028", "bonus pagado por margen y servicio; rotación por Paterna")]
    for k, (t, d) in enumerate(miles):
        x = X0 + k * cw
        s.circle(x + cw / 2, 58, 3.5, fill="#2f5bd3", stroke="#2f5bd3")
        s.line(x + cw / 2, 62, x + cw / 2, 70, color="muted", sw=1)
        s.box(x + 3, 70, cw - 6, 90, d, tone="white" if k < 5 else "green", title=t, size=9.5, title_size=10, align="start", pad=6,
              valign="top")
    s.text(X0, 182, "Quién se resiste, cuándo y la táctica que encaja", size=10.5, anchor="start", bold=True, color="muted")
    res = [("Socio marroquí, dic. 2026", "grupo con poder real: equipo económico de marca propia, hecho en la planta conjunta → negociación"),
           ("Director de ingeniería, T1", "individual: cuatro ingenieros dedicados, pagados con el presupuesto internacional → incentivos"),
           ("Comités de Paterna, T1–T2", "grupo: el director internacional entra en el comité de producto → participación"),
           ("Cultura de calidad, 2027–28", "organizativa: mantener la calidad mínima y añadir “suficiente en local” → comunicación")]
    for k, (t, d) in enumerate(res):
        s.box(X0 + k * 154, 190, 148, 94, d, tone="red", title=t, size=9.5, title_size=10, align="start", pad=7, valign="top")
    return s.render()


def fig_rights():
    """10.5: decision rights after 2027."""
    s = Svg(640, 330, "Derechos de decisión desde 2027: la sede central decide plataforma, marca, calidad mínima y programa de "
                      "instaladores; cada director de país decide gama, precios dentro de un tope de descuento, canal y contratación; el "
                      "director internacional fija los objetivos; el consejo decide la entrada y la salida.")
    cols = [("B", "Consejo", "grey"), ("HO", "Sede central (CEO, comités)", "blue"), ("ID", "Director internacional", "green"),
            ("CH", "Director de país", "orange")]
    CX = [334, 416, 498, 580]
    s.text(18, 34, "Decisión", size=10.5, anchor="start", bold=True, color="muted")
    for (k, t, tone), cx in zip(cols, CX):
        s.box(cx - 39, 8, 78, 42, t, tone=tone, size=9.5, bold=True, pad=3)
    rows = [("Plataforma y componentes", {"HO": 2, "ID": 1}, "blue"),
            ("Marca y calidad mínima", {"HO": 2, "ID": 1, "CH": 1}, "blue"),
            ("Programa de instaladores: diseño", {"HO": 2, "ID": 1}, "blue"),
            ("Gama sobre la plataforma (equipo de frío)", {"CH": 2, "ID": 1, "HO": 1}, "orange"),
            ("Precios, con un tope de descuento del 10%", {"CH": 2, "ID": 1}, "orange"),
            ("Canal y contratación local", {"CH": 2, "ID": 1}, "orange"),
            ("Objetivos y presupuesto por país", {"ID": 2, "CH": 1, "HO": 1}, "green"),
            ("Modo de entrada y salida (regla de salida)", {"B": 2, "ID": 1, "HO": 1}, "grey")]
    for i, (d, marks, tag) in enumerate(rows):
        y = 58 + i * 30
        s.rect(10, y, 620, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        f, st, _ = TONES[tag]
        s.rect(10, y, 6, 26, fill=st, stroke=st, rx=2)
        s.text(24, y + 13, d, size=10.5, anchor="start", valign="middle")
        for (k, _, _), cx in zip(cols, CX):
            v = marks.get(k)
            if v == 2:
                s.circle(cx, y + 13, 7, fill="#2f5bd3", stroke="#2f5bd3")
            elif v == 1:
                s.circle(cx, y + 13, 6, fill="#ffffff", stroke="#2f5bd3", sw=1.5)
    s.circle(24, 312, 7, fill="#2f5bd3", stroke="#2f5bd3")
    s.text(36, 316, "decide", size=10.5, anchor="start")
    s.circle(104, 312, 6, fill="#ffffff", stroke="#2f5bd3", sw=1.5)
    s.text(116, 316, "es consultado", size=10.5, anchor="start")
    s.text(626, 316, "La sede decide lo que da escala; los países, lo que ven los clientes.", size=10, anchor="end",
           color="green", bold=True)
    return s.render()


def fig_bonus_calc():
    """10.6: the unit bonus worked with the illustrative unit of the worked example."""
    s = Svg(640, 320, "Dos opciones para una filial mexicana ilustrativa: 1.500 unidades a precio de tarifa ganan 150.000 euros pero no "
                      "llegan al objetivo de unidades; 2.000 unidades con un 30% de descuento pierden 800.000 euros y cobran el bonus completo.")
    s.text(320, 18, "Unidad ilustrativa: precio 2.000 €, coste variable 1.500 €, fijos 600.000 € al año, objetivo 2.000 unidades",
           size=10, color="muted")
    cols = [(14, "(a) 1.500 unidades a precio de tarifa", "green",
             ["Margen unitario: 2.000 − 1.500 = **500 €**", "Contribución: 1.500 × 500 € = 750.000 €", "Beneficio: 750.000 − 600.000 = **+150.000 €**"],
             "objetivo de unidades al 75% → bonus recortado", "orange"),
            (330, "(b) 2.000 unidades con un 30% de descuento", "red",
             ["Precio 2.000 × 0,7 = 1.400 €; margen unitario **−100 €**", "Contribución: 2.000 × −100 € = −200.000 €", "Beneficio: −200.000 − 600.000 = **−800.000 €**"],
             "objetivo de unidades al 100% → bonus completo", "green")]
    for x, head, tone, steps, bonus, btone in cols:
        cx = x + 148
        s.box(x, 30, 296, 32, head, tone="solid_" + tone, size=11, bold=True)
        ys = [74, 118, 162]
        s.arrow(cx, 62, cx, 73, color="muted", sw=1.3)
        for k, (t, y) in enumerate(zip(steps, ys)):
            s.box(x, y, 296, 32, t, tone="white", size=10.5)
            s.arrow(cx, y + 32, cx, y + 43, color="muted", sw=1.3)
        s.box(x, 206, 296, 36, "**Bonus**: " + bonus, tone=btone, size=10.5)
    s.box(14, 256, 612, 56, "El bonus paga más por (b), que gana **950.000 € menos** (+150.000 frente a −800.000). El país fija sus precios, "
                            "así que es un centro de beneficios: hay que medirlo por margen y servicio y poner un tope a los descuentos.",
          tone="red", size=10.5, align="start", pad=14)
    return s.render()


def fig_baselines():
    """10.7: the baseline and the gap of each scorecard indicator."""
    s = Svg(640, 326, "Cada indicador del cuadro de mando calculado: valor de 2026 según el Anexo 1, la meta de 2027 y el cambio que exige, "
                      "desde las ventas exteriores y el margen ponderado hasta las reclamaciones, el plazo de entrega, los instaladores y la "
                      "rotación de personal.")
    s.text(22, 18, "Indicador", size=10.5, anchor="start", bold=True, color="muted")
    s.text(226, 18, "Valor 2026, calculado", size=10.5, anchor="start", bold=True, color="muted")
    s.text(468, 18, "Meta 2027", size=10.5, bold=True, color="muted")
    s.text(526, 18, "Cambio necesario", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("green", "Ventas exteriores", "12,4 + 6,1 + 2,5 = 21,0 M€", "28 M€", "+33%"),
            ("green", "Margen operativo exterior", "−1,77 / 21,0 = −8,4% (pérdidas / ventas)", "≥ 0%", "+1,77 M€ al año"),
            ("green", "Peso en los ingresos del grupo", "21,0 / 213,0 = 9,9%", "12,7%", "+2,8 puntos"),
            ("green", "Descuento medio, México", "30%", "≤ 10%", "−20 puntos"),
            ("orange", "Reclamaciones/100 uds., México", "4,8 (Iberia 1,1)", "2,0", "−58%"),
            ("blue", "Plazo de entrega, Chile", "12 semanas (Iberia 2)", "4 semanas", "−67%"),
            ("purple", "Instaladores certificados fuera", "35 + 22 + 0 = 57", "300", "× 5,3"),
            ("purple", "Rotación de personal, México", "31% (Iberia 4%)", "15%", "−16 puntos")]
    for i, (tag, ind, base, tgt, chg) in enumerate(rows):
        y = 28 + i * 32
        s.rect(10, y, 620, 28, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        f, st, _ = TONES[tag]
        s.rect(10, y, 6, 28, fill=st, stroke=st, rx=2)
        s.text(22, y + 14, ind, size=10.5, anchor="start", valign="middle", bold=True)
        s.text(226, y + 14, base, size=10.5, anchor="start", valign="middle")
        s.text(468, y + 14, tgt, size=10.5, valign="middle", bold=True, color="green")
        s.text(526, y + 14, chg, size=10.5, anchor="start", valign="middle")
    lx = 14
    for tag, t in [("green", "financiera"), ("orange", "clientes"), ("blue", "procesos"), ("purple", "aprendizaje y crecimiento")]:
        st = TONES[tag][1]
        s.rect(lx, 291, 6, 12, fill=st, stroke=st, rx=2)
        s.text(lx + 12, 301, t, size=10, anchor="start", color="muted")
        lx += 12 + len(t) * 5.6 + 18
    s.text(14, 320, "Margen ponderado por ventas: la media simple de −8,5%, −3,2% y −21,0% daría −10,9%. Peso: 28 / (192 + 28), Iberia constante.",
           size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="¿Mala estrategia o mala ejecución? La matriz formulación × implantación",
        lead="Antes de arreglar nada, hay que decidir si falló la estrategia, la ejecución o las dos.",
        mini=mini_matrix(),
        gl="Buen plan × mala ejecución = problema; plan débil × gran ejecución = rescate o ruina; ambos malos = fracaso.",
        steps=[dict(
            id="u10-matrix",
            title="Cuatro resultados y dos ajustes",
            kp="La formulación y la implantación se juzgan por separado. Una estrategia sólida mal ejecutada es un <b>problema</b>; una "
               "estrategia débil bien ejecutada es <b>rescate o ruina</b>; si las dos fallan, es un <b>fracaso</b>. El éxito necesita dos "
               "ajustes: el <b>ajuste estratégico</b> (estrategia ↔ entorno) y el <b>ajuste organizativo</b> (estrategia ↔ estructura, "
               "sistemas y personas).",
            fig=fig_matrix(),
            ft="Formulación × implantación: cuatro resultados, dos ajustes",
            side=["Juzgar las columnas (¿era correcta la estrategia?) y las filas (¿se ejecutó bien?) con evidencias distintas.",
                  "La flecha discontinua es la lectura errónea del fundador: él ve un problema; la evidencia dice fracaso.",
                  "El ajuste estratégico es el trabajo de las Unidades 3 y 9; el organizativo se comprueba con las 7S (10.2.1)."],
            figs=[dict(
                t="Real frente a plan por unidad: cada país en su celda",
                fig=fig_by_unit(),
                cap="Ventas frente al plan y margen operativo en 2026 de cada unidad (Anexo 1), y la celda de la matriz en la que la "
                    "sitúa la evidencia.",
                side=["Las barras son real / plan de 2026 (Anexo 1); la línea discontinua es el 100% del plan.",
                      "Cada país tiene su propia celda: Chile es un problema (el producto encaja, el servicio falla); México y Marruecos, un fracaso.",
                      "Es el primer paso de la plantilla de reconducción (12.8.1): la brecha por unidad, antes que las causas."],
            )],
            cap="Izquierda: los cuatro resultados de formulación × implantación, con Termoibérica situada en ellos. Derecha: los dos "
                "ajustes que necesita una estrategia y dónde los rompe Termoibérica.",
            how=[
                "La matriz sirve para abrir cualquier pregunta del tipo “¿por qué está fallando el plan?”. Hay que preguntar dos cosas por "
                "separado: ¿era la estrategia adecuada para el mercado (ajuste estratégico)? ¿Se construyó la organización para ejecutarla "
                "(ajuste organizativo)? En el <b>problema</b>, el peligro es que la dirección concluya que la estrategia era mala y la "
                "abandone. En <b>rescate o ruina</b>, una buena ejecución gana tiempo para corregir una estrategia débil, o la hace "
                "fracasar más deprisa. En el <b>fracaso</b>, la causa es difícil de diagnosticar porque cada problema oculta al otro.",
                "Termoibérica en 2026: vendió 21,0 M€ fuera frente a un plan de 24 + 9 + 9 = 42,0 M€ (50%), y las tres filiales perdieron "
                "dinero. El fundador lo lee como un problema (“un problema de personas, no de estrategia”); la evidencia dice fracaso. La "
                "estrategia nunca se hizo explícita (“replicar España”) y no encajaba en México, que compra equipos de frío por precio y "
                "plazo de entrega, mientras que la ejecución fue mala en todas partes: plazos de 12 semanas en Chile, 0 instaladores "
                "certificados en Marruecos. Una buena respuesta nombra el cuadrante y da una evidencia para cada eje.",
                "La implantación falla por razones previsibles; el curso enumera seis: lleva más tiempo del previsto; las tareas clave no se "
                "definen ni se coordinan; el personal carece de habilidades y formación; hay acontecimientos fuera del control de la empresa; "
                "los jefes de departamento ejercen un liderazgo débil, y el sistema de información no sigue el avance. Termoibérica muestra "
                "al menos cinco: la certificación NOM llevó nueve meses, nadie trabajó en el proyecto a tiempo completo, los directores de "
                "país nunca vieron la fábrica, el líder estaba a tiempo parcial y el consejo recibía un informe de dos páginas. Entrar en "
                "tres países a la vez en 2024 lo empeoró: las actividades simultáneas suponen más complejidad y riesgo que un despliegue "
                "por etapas.",
            ],
            trap="No hay que concluir que “la estrategia ha fallado” solo por los resultados: unos malos resultados encajan igual de bien "
                 "con una mala estrategia que con una mala ejecución. Hay que aportar evidencia en los dos ejes antes de situar el caso. Y "
                 "recordar que la formulación la hacen unos pocos altos directivos, mientras que la implantación implica a toda la "
                 "organización y exige habilidades de gestión y de liderazgo, no solo análisis.",
            more='<div class="tbl"><table><thead><tr><th>Factor de fracaso (curso)</th><th>Evidencia en Termoibérica</th></tr></thead><tbody>'
                 "<tr><td>Lleva más tiempo del previsto</td><td>La certificación NOM para México llevó nueve meses; ventas al 50% del plan tras dos años</td></tr>"
                 "<tr><td>Tareas clave sin definir, mala coordinación</td><td>Nadie a tiempo completo; decisiones de producto en comités de Paterna sin voz de las filiales</td></tr>"
                 "<tr><td>Habilidades y formación insuficientes</td><td>Los directores de país nunca trabajaron en la fábrica; 57 instaladores certificados fuera frente a 1.400 en casa</td></tr>"
                 "<tr><td>Entorno incontrolable</td><td>Sin subvenciones públicas a las bombas de calor en México; rivales asiáticos regionales un 35% más baratos</td></tr>"
                 "<tr><td>Liderazgo débil de los jefes de departamento</td><td>Director comercial a tiempo parcial; ingeniería ve las peticiones de las filiales como una molestia</td></tr>"
                 "<tr><td>El sistema de información no lo sigue</td><td>El consejo solo recibe ventas y margen; nadie sabe cuántos instaladores hay certificados fuera</td></tr>"
                 "</tbody></table></div>",
            sm=["Situar el caso: <b>éxito</b>, <b>problema</b> (buena estrategia, mala ejecución), <b>rescate o ruina</b> o <b>fracaso</b>, con una evidencia por eje.",
                "Dos ajustes: <b>estratégico</b> (estrategia ↔ mercado) y <b>organizativo</b> (estrategia ↔ estructura, sistemas, personas).",
                "Termoibérica: una estrategia implícita de “copiar España” más una mala ejecución = fracaso, no solo un problema de personas."],
            rule="Juzgar la estrategia y su ejecución por separado, con evidencia para cada una.",
        )],
    ),
    dict(
        title="Las 7S de McKinsey: siete piezas que deben tirar en la misma dirección",
        lead="La herramienta que el examen pide más a menudo en las preguntas de implantación: una línea por S, con evidencia del caso, "
             "y un veredicto.",
        mini=mini_7s(),
        gl="S duras (estrategia, estructura, sistemas) y blandas (estilo, personal, habilidades, valores compartidos) deben encajar con la estrategia.",
        steps=[dict(
            id="u10-7s",
            title="El proyecto internacional de Termoibérica, S a S",
            kp="Las 7S de McKinsey enumeran siete elementos que deben estar alineados para que una estrategia funcione: tres <b>duros</b> "
               "(estrategia, estructura, sistemas) y cuatro <b>blandos</b> (estilo, personal, habilidades y, en el centro, valores "
               "compartidos). Están interconectados: un cambio en uno obliga a cambiar los demás, y una estrategia fracasa si cualquiera de "
               "ellos tira en la dirección equivocada.",
            fig=fig_7s(),
            ft="Las 7S en Termoibérica: todas las S desalineadas",
            side=["S duras en azul (sistemas en rojo), S blandas en morado alrededor de los valores compartidos; cada nota es una línea de la respuesta de examen.",
                  "Sistemas está en rojo: un bonus del 80% por unidades premia los descuentos, lo contrario de la estrategia (10.6.1).",
                  "Personal y habilidades son cuestiones de RR. HH.: selección, formación y retención están en el ciclo de RR. HH. (8.5.1)."],
            figs=[dict(
                t="Qué S arreglar primero: tiempo de cambio frente a peso",
                fig=fig_7s_priority(),
                cap="Las siete S situadas según lo rápido que puede cambiar cada una y cuánto explica de la brecha de Termoibérica (un "
                    "juicio a partir del caso), y el orden del plan que se deriva.",
                side=["Cada punto es una S, situada por velocidad de cambio y peso en la brecha: un juicio que hay que argumentar con evidencia del caso.",
                      "Primero, arriba a la izquierda: estrategia, sistemas y estructura cambian en meses y explican la mayor parte de la brecha.",
                      "Las habilidades (instaladores) pesan mucho pero tardan años: hay que empezar ya, en la fase de cambio de Lewin (10.4.1)."],
            )],
            cap="Las 7S aplicadas al proyecto internacional de Termoibérica, 2024–2026: todas las S están desalineadas con lo que necesitan "
                "los tres mercados; los sistemas (incentivos e información) aparecen como el eslabón más débil.",
            how=[
                "Cómo responder una pregunta de 7S: una viñeta corta por S, siempre en el mismo orden, cada una con <b>qué falla</b>, la "
                "<b>evidencia del caso</b> (una cifra o una cita) y <b>lo que debería ser</b>; después, nombrar el eslabón más débil y decir "
                "por qué. Las definiciones en una línea: estrategia (el plan para ganar), estructura (quién depende de quién y dónde se "
                "toman las decisiones), sistemas (procesos, informática, presupuestos, KPI e incentivos), estilo (cómo se comportan y deciden "
                "los altos directivos), personal (quiénes son las personas y cómo se seleccionan y desarrollan), habilidades (en qué es "
                "buena la organización en su conjunto) y valores compartidos (las creencias centrales).",
                "Termoibérica, S a S. <b>Estrategia</b>: nunca decidió qué estandarizar y qué adaptar. <b>Estructura</b>: lo internacional "
                "cuelga del director comercial de Iberia (“10% del negocio, 50% de mi tiempo”). <b>Sistemas</b>: ERP e informe de ventas "
                "copiados de España; 80% del bonus por unidades vendidas. <b>Estilo</b>: centralizado; la petición de un equipo solo frío "
                "tardó siete meses y recibió un no. <b>Personal</b>: tres directores de país con perfiles distintos, ninguno formado en "
                "Paterna; rotación de personal del 31% en México. <b>Habilidades</b>: 35 instaladores certificados en México, 22 en Chile y "
                "0 en Marruecos frente a 1.400 en casa. <b>Valores compartidos</b>: el “producto perfecto” se convierte en rigidez (“mejor "
                "no vender que vender algo que no sea 100% Termoibérica”).",
                "¿Cuál es el eslabón más débil? Cualquier S puntúa si se argumenta. Una respuesta sólida elige los <b>sistemas</b>: el "
                "incentivo premia activamente conductas contrarias a la estrategia (descuentos del 30% en México; el director de Chile, "
                "penalizado por rechazar pedidos que no podía entregar) y es lo más rápido de arreglar. Una respuesta igual de válida elige "
                "la <b>estrategia</b> como causa raíz: sin decidir qué estandarizar y qué adaptar, no se puede alinear ninguna estructura "
                "ni ningún sistema. Las S duras cambian en meses; las blandas tardan años, así que el plan empieza por las duras y sigue "
                "trabajando en las blandas.",
            ],
            trap="Las 7S no son siete definiciones. Cada S debe juzgarse frente a la estrategia (alineada o no) con evidencia del caso, y la "
                 "respuesta debe terminar con un veredicto: qué S rompe la cadena y qué cambiar primero. No hay que confundir el "
                 "<b>personal</b> (las personas: perfiles, selección, número) con las <b>habilidades</b> (las capacidades de la organización "
                 "en su conjunto).",
            more='<div class="tbl"><table><thead><tr><th>S</th><th>Qué falla en Termoibérica</th><th>Lo que debería ser</th></tr></thead><tbody>'
                 "<tr><td>Estrategia</td><td>“Copiar España” implícito; tres países a la vez</td><td>Elección transnacional explícita: una plataforma, gamas locales</td></tr>"
                 "<tr><td>Estructura</td><td>Proyecto a tiempo parcial bajo la dirección comercial de Iberia</td><td>División internacional, con un director a tiempo completo que reporta al CEO</td></tr>"
                 "<tr><td>Sistemas</td><td>80% del bonus por unidades; informe de dos páginas al consejo</td><td>Centros de beneficios; bonus por margen, servicio e instaladores; CMI</td></tr>"
                 "<tr><td>Estilo</td><td>Centralizado; siete meses para decir que no</td><td>Derechos de decisión por país; respuesta en semanas</td></tr>"
                 "<tr><td>Personal</td><td>Tres perfiles sin relación; rotación del 31% en México</td><td>Directores de país seleccionados para el puesto y formados en Paterna</td></tr>"
                 "<tr><td>Habilidades</td><td>57 instaladores certificados fuera; sin conocimiento de la normativa local</td><td>Academia de instaladores por país; experto en normativa en la sede</td></tr>"
                 "<tr><td>Valores compartidos</td><td>“100% Termoibérica o nada”</td><td>Mantener la calidad y añadir “suficiente para el cliente local”</td></tr>"
                 "</tbody></table></div>",
            sm=["S duras: <b>estrategia, estructura, sistemas</b>; S blandas: <b>estilo, personal, habilidades, valores compartidos</b> (en el centro).",
                "Una línea por S: qué falla + evidencia del caso + lo que debería ser; después, nombrar el eslabón más débil.",
                "Termoibérica: los sistemas (80% del bonus por unidades → descuentos del 30%) o la estrategia (nunca elegida) son el eslabón más débil."],
            rule="Cada S juzgada frente a la estrategia, con evidencia; terminar con el eslabón más débil.",
        )],
    ),
    dict(
        title="La estructura sigue a la estrategia",
        lead="Cada vía de crecimiento necesita su propia estructura; una estructura heredada de la estrategia anterior bloquea en "
             "silencio la nueva.",
        mini=mini_structure(),
        gl="Crecer → funcional; integrar → centralizada; diversificar → divisiones u holding; salir fuera → división internacional y luego global.",
        steps=[dict(
            id="u10-structure",
            title="De la empresa funcional a las divisiones, los holdings y las estructuras internacionales",
            kp="La regla de Chandler: <b>la estructura sigue a la estrategia</b>. Cuando una empresa crece, se integra, se diversifica o "
               "sale al exterior, necesita una nueva estructura: funcional, divisional, holding, internacional o global. El cambio llega "
               "con retraso, y una nueva estructura no mejora los resultados por sí sola.",
            fig=fig_structure(),
            ft="La estructura sigue a la estrategia: una por vía de crecimiento",
            side=["Cada fila se lee de izquierda a derecha: la estrategia de crecimiento, la estructura que pide y un ejemplo.",
                  "La celda naranja es Termoibérica hoy; la barra verde, la recomendación para 2027.",
                  "Las vías de crecimiento son las de la Unidad 7 (7.2.1 integración, 7.3.1 diversificación); la estructura es cómo las gestiona la empresa matriz."],
            figs=[dict(
                t="Cada estrategia internacional y la estructura que necesita",
                fig=fig_intl_structures(),
                cap="Las cuatro estrategias internacionales de 9.2.1 con el organigrama que encaja con cada una, y el camino en dos pasos "
                    "de Termoibérica.",
                side=["Mismos ejes que la matriz de internacionalización (9.2.1); cada cuadrante muestra el organigrama que le encaja.",
                      "Termoibérica avanza en dos pasos: una división internacional en 2027 y una matriz ligera a medida que crezcan los volúmenes.",
                      "Una matriz da a los directivos dos jefes: solo conviene cuando importan a la vez el producto y el país."],
            )],
            cap="Cada estrategia de crecimiento pide su estructura (según Chandler). Termoibérica sigue siendo una empresa funcional con "
                "lo internacional añadido a las ventas en España.",
            how=[
                "Primero se lee la estrategia y después se pregunta si la estructura encaja. El crecimiento en tamaño lleva de una empresa "
                "simple (decide el fundador) a una estructura funcional (producción, ventas, finanzas). La integración vertical mantiene una "
                "estructura funcional centralizada. La diversificación relacionada pide divisiones por producto o mercado: la forma "
                "multidivisional o forma M que adoptaron DuPont y General Motors en los años veinte, los ejemplos clásicos de Chandler. La "
                "diversificación no relacionada lleva a un holding. La expansión internacional empieza con una división internacional y "
                "después pasa a una estructura global por producto, a una estructura por país o región o a una matriz.",
                "En la respuesta a un caso, hay que enlazar la estructura con la estrategia internacional de la Unidad 9 (9.2): una "
                "estrategia internacional (el modelo de la matriz replicado desde la sede) encaja con una división internacional; una "
                "estrategia global, con divisiones mundiales de producto dirigidas desde la sede; una multidoméstica, con filiales por país "
                "con amplia autonomía; una transnacional necesita una matriz (producto × país) con derechos de decisión claros. El seguro se "
                "regula país por país y se vende por canales locales, así que una aseguradora como Mapfre dirige Latinoamérica con equipos "
                "de dirección regionales y de país bajo estándares comunes del grupo: la estructura sigue a una estrategia de adaptación local.",
                "Termoibérica es una empresa funcional (Paterna fabrica, España vende) que siguió, en la práctica, una estrategia "
                "internacional: añadió tres filiales que dependían, a tiempo parcial, del director comercial de Iberia. Las cifras que "
                "muestran el desajuste: lo internacional es el 10% de las ventas, pero se lleva el 50% del tiempo del director comercial, y "
                "una petición de producto tardó 7 meses en responderse. Recomendación: una división internacional con un director a tiempo "
                "completo que reporte al consejero delegado (CEO), un puesto en el comité de producto y derechos de decisión claros "
                "(plataforma en la sede, gama y precio en cada país), que evolucione hacia una matriz ligera a medida que crezcan los "
                "volúmenes: la estructura de la estrategia transnacional recomendada desde 2027.",
            ],
            trap="No hay que recomendar una matriz por reflejo: da a las personas dos jefes y ralentiza las decisiones, y solo compensa "
                 "cuando de verdad importan el producto y el país. Hay que recordar también los límites de la regla: se estudió en "
                 "estrategias de crecimiento, la transición es lenta y desigual, y cambiar solo la estructura rara vez arregla una "
                 "estrategia (sistemas, personas y estilo deben acompañar).",
            more='<div class="tbl"><table><thead><tr><th>Estructura</th><th>Fortalezas</th><th>Debilidades</th><th>Encaja con</th></tr></thead><tbody>'
                 "<tr><td>Funcional</td><td>Especialización, economías de escala, control</td><td>Lenta entre funciones; cúpula sobrecargada</td><td>Un negocio, un país</td></tr>"
                 "<tr><td>Multidivisional</td><td>Foco por producto o mercado; responsabilidades claras</td><td>Funciones duplicadas; las unidades compiten</td><td>Diversificación relacionada</td></tr>"
                 "<tr><td>Holding</td><td>Sede de bajo coste; fácil comprar y vender unidades</td><td>Pocas sinergias; solo visión financiera</td><td>Diversificación no relacionada</td></tr>"
                 "<tr><td>Matricial</td><td>Equilibra el conocimiento de producto y de país</td><td>Dos jefes; conflicto, decisiones lentas</td><td>Estrategia transnacional</td></tr>"
                 "<tr><td>División internacional</td><td>Un lugar para el negocio exterior mientras es pequeño</td><td>Aislada de las decisiones de producto</td><td>Primeras fases de la expansión internacional</td></tr>"
                 "<tr><td>Por proyectos</td><td>Rápida, transversal, temporal</td><td>Difícil conservar lo aprendido tras el proyecto</td><td>Lanzamientos, grandes contratos</td></tr>"
                 "</tbody></table></div>",
            sm=["La estructura sigue a la estrategia: tamaño → funcional; integración vertical → funcional centralizada; diversificación relacionada → divisiones; no relacionada → holding; internacional → división internacional y después global, por país o matricial.",
                "Encajar con la estrategia internacional: global ↔ divisiones de producto; multidoméstica ↔ unidades por país; transnacional ↔ matriz.",
                "Termoibérica: división internacional con un director a tiempo completo que reporte al CEO."],
            rule="Primero la estrategia, después la estructura que la ejecuta.",
        )],
    ),
    dict(
        title="El cambio: Lewin y la resistencia",
        lead="Una nueva estrategia necesita cambio organizativo, y el cambio encuentra resistencia; la respuesta nombra las dos cosas y "
             "las planifica.",
        mini=mini_change(),
        gl="Descongelar con cifras, cambiar con las personas, recongelar con incentivos; nombrar cada resistencia y su táctica.",
        steps=[dict(
            id="u10-change",
            title="Descongelar, cambiar, recongelar: el plan de cambio de Termoibérica",
            kp="Una nueva estrategia suele necesitar <b>cambio organizativo</b>. El modelo de Lewin tiene tres fases: <b>descongelación</b> "
               "(hacer sentir la necesidad de cambiar), <b>cambio</b> (pasar a la nueva estructura, los nuevos sistemas y la nueva "
               "conducta) y <b>recongelación</b> (consolidar la nueva forma de trabajar). La resistencia es inevitable, a nivel individual, "
               "de grupo u organizativo, y se gestiona con cinco tácticas.",
            fig=fig_change(),
            ft="Las tres fases de Lewin, las resistencias y las tácticas",
            side=["Arriba, las tres fases con las acciones de Termoibérica; en medio, quién se resiste; abajo, las cinco tácticas.",
                  "Cada resistencia necesita su propia táctica; una sola táctica para todos es una respuesta de examen débil.",
                  "Quienes se resisten son grupos de interés: hay que ordenarlos por poder, legitimidad y urgencia, como en 2.3.1."],
            figs=[dict(
                t="El plan de cambio en un calendario: de diciembre de 2026 a 2028",
                fig=fig_calendar(),
                cap="Las fases de Lewin sobre un calendario desde la reunión del consejo del 18 de diciembre de 2026, con un hito por "
                    "trimestre y la fecha y la táctica de cada resistencia.",
                side=["Se lee de izquierda a derecha desde la reunión del consejo del 18 de diciembre de 2026; las bandas de arriba son las tres fases de Lewin.",
                      "El plazo de fin de año del socio marroquí lo convierte en la primera resistencia que hay que gestionar.",
                      "En la recongelación, el nuevo bonus y el cuadro de mando trimestral (10.6.1, 10.7.1) consolidan el cambio."],
            )],
            cap="Las tres fases de Lewin con las acciones de Termoibérica, los tres tipos de resistencia que frenan y las cinco tácticas "
                "que las reducen.",
            how=[
                "El proceso tiene un detonante y un agente. Los síntomas de que hace falta un cambio son peores resultados y grupos de "
                "interés descontentos: en Termoibérica, las ventas internacionales llegaron al 50% del plan, el director de Chile dimitió "
                "en octubre de 2026 y el socio marroquí amenazó con salir de la empresa mixta. El agente es la alta dirección, que cambia lo "
                "formal (estructura, procesos, sistemas, política de RR. HH.) y también debe mover lo informal (conducta de personas y "
                "grupos, cultura). El cambio puede ser gradual (estrategias emergentes) o amplio (estrategias deliberadas); Termoibérica "
                "necesita uno amplio.",
                "El plan de Lewin, con fechas. <b>Descongelación</b> (de diciembre de 2026 a enero de 2027): mostrar al consejo y a "
                "Paterna la brecha (21 M€ vendidos frente a 42 M€ previstos, un margen operativo del −8,4% fuera) y el coste de no hacer "
                "nada. <b>Cambio</b> (2027): división internacional, gama de frío sobre la plataforma común para México, stock de "
                "repuestos en Santiago, nuevos KPI. <b>Recongelación</b> (desde 2028): bonus por margen y servicio, un cuadro de mando "
                "trimestral al consejo y que cada director de país pase tiempo en Paterna.",
                "Nombrar las resistencias y asignar una táctica a cada una. <b>Individual</b> (hábitos, miedo a lo desconocido, pérdida de "
                "derechos adquiridos): el director de ingeniería, con 40 ingenieros y una nueva gama europea que lanzar. <b>De grupo</b> "
                "(intereses del grupo, pérdida de poder): los comités de Paterna, que pierden derechos de decisión. <b>Organizativa</b> "
                "(estructura actual, rutinas, cultura): la cultura de calidad del “100% Termoibérica”. Las cinco tácticas: información y "
                "comunicación, participación y compromiso, negociación e incentivos, difusión rápida del cambio y apoyo de personas clave. "
                "Para ingeniería, un equipo dedicado de, por ejemplo, cuatro ingenieros pagados con el presupuesto internacional "
                "(negociación); para el fundador, el patrocinio de la academia de instaladores en el exterior (apoyo de una persona clave).",
            ],
            trap="No hay que saltarse la descongelación: anunciar una nueva estructura a personas que no ven el problema crea resistencia, "
                 "no cambio. Y sin recongelación (incentivos, KPI, formación) la organización vuelve a sus viejos hábitos en pocos meses.",
            more='<div class="tbl"><table><thead><tr><th>Resistencia</th><th>Causas típicas</th><th>Táctica que encaja</th></tr></thead><tbody>'
                 "<tr><td>Individual</td><td>Personalidad, percepciones, hábitos, miedo a lo desconocido, pérdida de derechos adquiridos</td><td>Información y comunicación; formación; participación</td></tr>"
                 "<tr><td>De grupo</td><td>Defensa de los intereses del grupo, pérdida de poder, resistencia a la autoridad</td><td>Negociación e incentivos; apoyo de personas clave</td></tr>"
                 "<tr><td>Organizativa</td><td>Estructura actual, rutinas de gestión, cultura</td><td>Difusión rápida; nuevos sistemas e incentivos que recongelen el cambio</td></tr>"
                 "</tbody></table></div>",
            sm=["Descongelación (urgencia con cifras) → cambio (estructura, sistemas, personas) → recongelación (incentivos, KPI, rutinas).",
                "Resistencia: individual, de grupo, organizativa; tácticas: información, participación, negociación e incentivos, difusión rápida, apoyo de personas clave.",
                "Nombrar cada resistencia con evidencia del caso y dar la táctica que le encaja."],
            rule="Descongelar con cifras, cambiar con las personas, recongelar con incentivos.",
        )],
    ),
    dict(
        title="Liderazgo y gobierno",
        lead="Quién impulsa la estrategia, con qué poder y qué estilo, y quién decide qué entre la sede central y los países.",
        mini=mini_leadership(),
        gl="La gestión afronta la complejidad; el liderazgo, el cambio; el gobierno nombra roles, líneas de dependencia y derechos de decisión.",
        steps=[dict(
            id="u10-leadership",
            title="Quién lidera, quién depende de quién, quién decide qué",
            kp="El <b>liderazgo</b> es la capacidad de mover la organización hacia la estrategia. La gestión afronta la complejidad "
               "mediante la autoridad formal; el liderazgo afronta el cambio mediante la influencia; una empresa necesita los dos. Una "
               "respuesta sobre liderazgo usa las actividades del líder (marcar la dirección, diseñar la organización, crear una cultura "
               "de excelencia y ética, gestionar la presión política), el estilo que necesita la estrategia, las fuentes de poder y un "
               "<b>gobierno</b> claro.",
            fig=fig_leadership(),
            ft="Gobierno: cómo se dirigió en 2024–26 y propuesta para 2027",
            side=["Comparar los dos organigramas: el mismo CEO, pero un director a tiempo completo, centros de beneficios y un consejo que ve un cuadro de mando.",
                  "Los dos recuadros de abajo a la derecha son los derechos de decisión: la sede para la escala, los países para el cliente.",
                  "La regla de salida por país del consejo es la elección de arreglar o salir de la reestructuración (7.6.1)."],
            cap="El gobierno internacional de Termoibérica tal como se dirigió en 2024–2026 (izquierda) y una propuesta para 2027 "
                "(derecha): un director internacional a tiempo completo, derechos de decisión repartidos y un cuadro de mando integral "
                "trimestral para el consejo.",
            fig2=fig_styles(),
            ft2="El estilo de liderazgo y las fuentes de poder",
            side2=["Izquierda: casar la dirección estratégica con el perfil del líder. Derecha: de dónde sale el poder de un líder.",
                   "Termoibérica fuera está en supervivencia: un perfil visionario con poder experto y legítimo.",
                   "Elegir y desarrollar a ese líder es una decisión de personal del ciclo de RR. HH. (8.5.1)."],
            figs=[dict(
                t="Derechos de decisión: quién decide qué, desde 2027",
                fig=fig_rights(),
                cap="La propuesta de gobierno como una tabla de derechos de decisión: quién decide y a quién se consulta en cada "
                    "decisión, desde la plataforma hasta la regla de salida.",
                side=["Cada fila es una decisión; el punto relleno decide y el hueco es consultado. La marca de color de la izquierda agrupa las filas.",
                      "La sede se queda lo que da escala (plataforma, marca, calidad mínima); los países deciden lo que ven los clientes.",
                      "Es el reparto transnacional de 9.2.1 escrito como derechos de decisión."],
            )],
            cap2="Izquierda: el estilo de liderazgo que pide cada dirección estratégica. Derecha: las fuentes de poder que puede usar un "
                 "líder. El negocio internacional de Termoibérica necesita un perfil visionario con poder experto.",
            how=[
                "Diagnosticar a cada actor según las actividades del líder. <b>CEO</b>: aprobó un plan sin una estrategia internacional "
                "explícita y solo vio los problemas al viajar (falló al marcar la dirección). <b>Director comercial</b>: lideró el "
                "proyecto a tiempo parcial, así que nadie diseñó la organización para él. <b>Directores de país</b>: un exdueño que vende "
                "bien, un expatriado sin experiencia internacional y la persona elegida por el socio; ninguno conocía la fábrica. "
                "<b>Consejo</b>: recibía dos páginas de ventas y margen, así que no podía saber si la empresa estaba construyendo algo "
                "duradero.",
                "Proponer un gobierno con roles, líneas de dependencia y derechos de decisión: un director internacional a tiempo completo, "
                "que reporte al CEO y tenga un puesto en el comité de producto; los directores de país dependen de ese director; la sede "
                "decide la plataforma, la marca, la calidad mínima y el diseño del programa de instaladores; cada país decide su gama sobre "
                "la plataforma, sus precios, sus canales y la contratación local; el consejo revisa cada trimestre un cuadro de mando "
                "integral con una regla de salida por país (10.7). Marruecos necesita su propio gobierno dentro de la empresa mixta: un "
                "consejo conjunto con un plan de negocio acordado.",
                "Justificar el perfil con las herramientas del curso. El estilo sigue a la dirección estratégica: <b>emprendedor</b> para "
                "el crecimiento, <b>profesional</b> para la cosecha o el crecimiento estable, <b>conservador</b> para la estabilidad, "
                "<b>visionario</b> para la supervivencia. La vuelta del cofundador de Apple en 1997, con la empresa en crisis, y su "
                "drástico recorte de la gama de productos son el ejemplo clásico de visionario en una situación de supervivencia. El poder "
                "sale del puesto (legítimo, de recompensa, coercitivo, de información) o de la persona (experto, referente). La "
                "inteligencia emocional (autoconciencia, autorregulación, motivación, empatía, habilidad social) importa sobre todo con un "
                "socio de la empresa mixta que ya se ha levantado de una reunión.",
            ],
            trap="“El problema son las personas” (la visión del fundador) es media respuesta: en las 7S, el personal es una S de siete. "
                 "Nuevos directores de país con la misma estructura, los mismos incentivos y los mismos derechos de decisión caerían en la "
                 "misma trampa. Y el liderazgo no es solo el CEO: el caso pregunta por el CEO, el líder del proyecto, los directores de "
                 "país y el consejo.",
            more='<div class="tbl"><table><thead><tr><th>Concepto</th><th>Qué decir en el caso</th></tr></thead><tbody>'
                 "<tr><td>Gestión frente a liderazgo</td><td>Mucha gestión sin liderazgo da una burocracia asfixiante; mucho liderazgo sin gestión da seguidores acríticos</td></tr>"
                 "<tr><td>Marcar la dirección</td><td>Analizar el entorno y los grupos de interés y convertirlo en una visión que la gente entienda</td></tr>"
                 "<tr><td>Diseñar la organización</td><td>Estructuras, equipos, sistemas e incentivos que hagan realidad la visión; comprobar el ajuste</td></tr>"
                 "<tr><td>Cultura de excelencia y ética</td><td>Liderar con el ejemplo, códigos de conducta, recompensas a la conducta correcta</td></tr>"
                 "<tr><td>Presión política</td><td>Conocer la estructura de poder, negociar, crear consenso, ganar apoyos clave</td></tr>"
                 "<tr><td>Inteligencia emocional</td><td>Autoconciencia, autorregulación, motivación, empatía, habilidad social</td></tr>"
                 "<tr><td>Organización que aprende</td><td>Da poder al personal de todos los niveles, comparte la información interna, reúne información externa (benchmarking, clientes), cuestiona el statu quo y aprende de los errores</td></tr>"
                 "</tbody></table></div>",
            sm=["Actividades del líder: marcar la dirección, diseñar la organización, cultura de excelencia y ética, gestionar la presión política.",
                "El estilo sigue a la estrategia: emprendedor (crecimiento), profesional (cosecha), conservador (estabilidad), visionario (supervivencia); poder del puesto (legítimo, de recompensa, coercitivo, de información) o de la persona (experto, referente).",
                "Respuesta de gobierno: quién lidera, a quién reporta, qué deciden la sede y cada país, cómo controla el consejo."],
            rule="Nombrar al líder, su línea de dependencia y los derechos de decisión.",
        )],
    ),
    dict(
        title="Sistemas de planificación y control, centros de responsabilidad",
        lead="Un sistema de control dice a los directivos qué importa; si se mide lo que no es, entregarán lo que no es.",
        mini=mini_control(),
        gl="Cada unidad es un centro de costes, ingresos, beneficios, inversión o gasto discrecional; su KPI debe encajar con lo que controla.",
        steps=[dict(
            id="u10-control",
            title="Qué controla cada directivo y qué se mide",
            kp="Los <b>sistemas de planificación y control</b> fijan objetivos, asignan recursos y comparan los resultados con el plan para "
               "corregir desviaciones. Cada unidad se gestiona como un <b>centro de responsabilidad</b> que corresponde a lo que controla "
               "su responsable: costes, ingresos, beneficio, inversión o gasto discrecional. Un KPI mal elegido empuja a las personas a "
               "actuar contra la estrategia.",
            fig=fig_control(),
            ft="Cinco centros de responsabilidad y dónde encaja cada unidad",
            side=["Lectura horizontal: el tipo de centro, qué controla su responsable (punto relleno), por qué se mide y la unidad del caso.",
                  "Hacia abajo, el responsable controla más, así que la medida se amplía del coste al beneficio y al ROI (5.6.1).",
                  "La fila naranja es la trampa: filiales que fijaban precios pero se medían como centros de ingresos."],
            cap="Cinco centros de responsabilidad, qué controla cada responsable y por qué se mide, y dónde encaja cada unidad de Termoibérica.",
            fig2=fig_incentive(),
            ft2="El bonus por unidades: lo que se mide es lo que se obtiene",
            side2=["Seguir las flechas: el KPI guía la conducta de cada director de país, y la conducta guía el resultado.",
                   "Los tres recuadros grises son las trampas de los objetivos del curso; la barra verde, el diseño corregido.",
                   "El diseño de la retribución también está en 8.6.1: premiar lo que necesita la estrategia, no lo que es fácil de contar."],
            figs=[dict(
                t="El bonus por unidades, calculado: precio de tarifa o un 30% de descuento",
                fig=fig_bonus_calc(),
                cap="La misma filial ilustrativa que el ejemplo resuelto de la unidad: vender menos unidades a precio de tarifa gana "
                    "dinero, llegar al objetivo de unidades con un 30% de descuento lo pierde, y el bonus premia lo segundo.",
                side=["Margen unitario = precio − coste variable (5.2.1); con un 30% de descuento se vuelve negativo, así que cada unidad extra pierde 100 €.",
                      "El bonus lee unidades; la cuenta de resultados, margen: la diferencia entre las dos opciones es de 950.000 €.",
                      "Los costes fijos son los mismos en las dos opciones, así que la diferencia sale solo del margen unitario."],
            )],
            cap2="Cómo el bonus por volumen de unidades jugó contra la estrategia en Termoibérica, las tres trampas de los objetivos que "
                 "muestra y el diseño corregido. Las cifras de costes son ilustrativas.",
            how=[
                "Conocer el vocabulario. Tipos de control: <b>supervisión directa</b> (unas pocas personas controlan las decisiones), "
                "<b>sistemas culturales</b> (selección, socialización y recompensas que hacen que las personas se controlen a sí mismas), "
                "<b>objetivos de desempeño</b> o KPI (la unidad elige cómo, pero debe cumplir las cifras) y <b>mercados internos</b> (las "
                "unidades se compran y venden entre sí). Dos estilos de planificación: <b>planificación estratégica</b> (el centro asigna "
                "los recursos y controla cómo se ejecuta la estrategia) y <b>control financiero</b> (cada unidad redacta su propio plan y "
                "responde estrictamente de sus resultados financieros, con bonus altos y poca protección). Dos niveles: <b>control de la "
                "implantación</b> (a posteriori: ¿se está ejecutando según el plan?) y <b>control estratégico</b> (por adelantado: ¿sigue "
                "siendo válida la estrategia?).",
                "Elegir el centro según lo que el responsable controla de verdad. Un director de planta controla costes, no precios: centro "
                "de costes (coste por unidad, defectos). Una unidad de ventas que no fija ni precios ni costes: centro de ingresos. Una "
                "filial de país que fija precios y gestiona sus propios costes: centro de beneficios (margen operativo). Una división que "
                "además decide inversiones: centro de inversión, medido por el ROI = beneficio / capital empleado; por ejemplo, 2,4 M€ de "
                "beneficio sobre 30 M€ de capital es un ROI del 8%, que hay que comparar con el coste del capital. Las unidades de apoyo "
                "(RR. HH., jurídico, informática) son centros de gasto discrecional, controlados por el crecimiento de su presupuesto anual.",
                "La trampa de Termoibérica: las filiales se gestionaban como centros de ingresos (objetivos en unidades, 80% del bonus por "
                "volumen) aunque fijaban precios, así que en realidad eran centros de beneficios medidos por lo que no era. México hizo "
                "descuentos del 30% para llegar a la cifra: si el coste variable es el 75% del precio de tarifa (una cifra ilustrativa), "
                "cada unidad extra se vende a 70 lo que cuesta 75 y pierde dinero; el margen de México es del −8,5%. El director de Chile "
                "rechazó pedidos que no podía entregar en 12 semanas y quedó el último del ranking. El curso nombra tres trampas de los "
                "objetivos: medidas inadecuadas (fáciles de contar, no lo que importa), niveles inadecuados (demasiado altos o demasiado "
                "fáciles) y competencia interna excesiva (no hay motivo para compartir). Solución: centros de beneficios por país, con "
                "retribución por margen, servicio e instaladores certificados.",
            ],
            trap="Un KPI fácil de medir (unidades, llamadas, cuentas abiertas) no es necesariamente el que importa. La banca minorista de "
                 "Wells Fargo es el caso real clásico: unos objetivos agresivos de venta cruzada llevaron a la plantilla a abrir millones "
                 "de cuentas que los clientes no habían pedido, un escándalo que estalló en 2016. Hay que preguntarse siempre qué conducta "
                 "premiará el indicador.",
            more='<div class="tbl"><table><thead><tr><th></th><th>Planificación estratégica</th><th>Control financiero</th></tr></thead><tbody>'
                 "<tr><td>Quién redacta el plan</td><td>El centro, con fuerte influencia central</td><td>Cada unidad de negocio, negociado con el centro</td></tr>"
                 "<tr><td>Recursos</td><td>Los asigna el centro</td><td>Se ganan con los resultados de la unidad</td></tr>"
                 "<tr><td>Control</td><td>Cómo se ejecuta la estrategia; responsabilidad bastante laxa</td><td>Solo resultados financieros; responsabilidad estricta</td></tr>"
                 "<tr><td>Directivos</td><td>Menos autonomía, más apoyo</td><td>Mucha autonomía, bonus altos, despido por malos resultados</td></tr>"
                 "<tr><td>Encaja con</td><td>Negocios relacionados que comparten recursos</td><td>Una cartera de negocios no relacionados</td></tr>"
                 "</tbody></table></div>",
            sm=["Centros: de costes, de ingresos, de beneficios, de inversión (ROI), de gasto discrecional; medir a cada responsable por lo que controla.",
                "Trampas de los objetivos: medidas inadecuadas, niveles inadecuados, competencia interna. Control de la implantación (a posteriori) frente a control estratégico (por adelantado).",
                "Termoibérica: 80% del bonus por unidades → descuentos del 30% en México y un Chile penalizado; solución: centros de beneficios con retribución por margen + servicio + instaladores."],
            rule="Medir a cada responsable por lo que controla y por lo que necesita la estrategia.",
        )],
    ),
    dict(
        title="El cuadro de mando integral y el mapa estratégico",
        lead="Cuatro perspectivas, pocos objetivos con metas y las flechas de causa y efecto que lo convierten en una estrategia.",
        mini=mini_bsc(),
        gl="Aprendizaje → procesos → clientes → financiera: objetivos con indicador, meta y acción, unidos por causa y efecto.",
        steps=[dict(
            id="u10-bsc",
            title="Un cuadro de mando y un mapa estratégico para el negocio internacional de Termoibérica",
            kp="El <b>cuadro de mando integral</b> (Balanced Scorecard, de Kaplan y Norton) traduce la estrategia en objetivos, "
               "indicadores, metas y acciones en cuatro perspectivas: <b>financiera</b>, <b>clientes</b>, <b>procesos internos</b> y "
               "<b>aprendizaje y crecimiento</b>. El <b>mapa estratégico</b> une los objetivos con flechas de causa y efecto, desde las "
               "personas y los sistemas, abajo, hasta los resultados financieros, arriba.",
            fig=fig_bsc(),
            ft="Mapa estratégico: Termoibérica internacional, 2027",
            side=["De abajo arriba: cada flecha dice “si esto mejora, aquello mejora”.",
                  "Cada recuadro lleva un indicador y una meta para 2027, como un objetivo SMART (2.2.1).",
                  "Los indicadores adelantados de abajo son lo que le faltaba al viejo informe de dos páginas (10.6.1)."],
            figs=[dict(
                t="Valores de partida y brechas: cada indicador calculado",
                fig=fig_baselines(),
                cap="Cada indicador del mapa estratégico con su valor de 2026 calculado a partir del Anexo 1, la meta de 2027 y el cambio "
                    "que exige.",
                side=["Cada fila calcula un indicador: su valor de 2026 según el Anexo 1, la meta y el cambio que exige.",
                      "El margen exterior se pondera por ventas; una media simple de los tres márgenes exageraría la pérdida.",
                      "La meta de peso (12,7%) sustituye al 30% del plan de 2022, que exigía 82 M€ fuera (9.1.1)."],
            )],
            cap="Un mapa estratégico para el negocio internacional de Termoibérica: cada recuadro es un objetivo con su indicador, el "
                "valor actual y la meta de 2027; las flechas se leen “si esto mejora, aquello mejora”.",
            how=[
                "Se construye desde abajo: qué deben aprender las personas y los sistemas (aprendizaje y crecimiento) → en qué procesos hay "
                "que destacar (internos) → qué deben ver los clientes (clientes) → qué resultados se derivan (financiera). Para cada "
                "objetivo, uno o dos indicadores, una meta numérica con fecha y la acción que la moverá: las cuatro columnas del curso "
                "(objetivo, indicador, meta, acción). Indicadores típicos: financieros (crecimiento de ingresos, margen, ROA, ROE, "
                "productividad), de clientes (cuota, captación, retención, satisfacción, rentabilidad por cliente), de procesos (plazo de "
                "entrega, defectos, peso de las ventas de productos nuevos, tiempo de desarrollo) y de aprendizaje (satisfacción y "
                "retención del personal, formación, sugerencias aplicadas, información disponible).",
                "Termoibérica, internacional, 2027. Aprendizaje: instaladores certificados fuera de 57 a 300 (hoy 35 + 22 + 0), rotación "
                "de personal en México del 31% al 15%. Procesos: plazo de entrega en Chile de 12 a 4 semanas con un stock local de "
                "repuestos; una gama solo frío para México en el tercer trimestre. Clientes: reclamaciones en garantía en México de 4,8 a "
                "2,0 por cada 100 unidades; pedidos repetidos de los instaladores. Financiera: descuento medio del 30% al 10% o menos; "
                "margen operativo exterior del −8,4% al 0% o más; ventas de 21 M€ a 28 M€. El margen exterior es (12,4 × −8,5% + 6,1 × "
                "−3,2% + 2,5 × −21%) / 21,0 = −1,77 / 21,0 = −8,4%.",
                "Decir qué corrige. El control actual mira las unidades y un informe de dos páginas de ventas y margen: premia los "
                "descuentos y oculta los inductores. El cuadro de mando añade indicadores <b>adelantados</b> (instaladores, plazo de "
                "entrega, reclamaciones) que se mueven antes que los financieros, así que el consejo puede ver si la empresa está "
                "construyendo algo duradero, cosa que el consejero independiente no podía. Hay que ligar a él el bonus (por ejemplo, 40% "
                "margen, 30% servicio y reclamaciones, 30% instaladores certificados) y fijar una regla de salida por país, por ejemplo: "
                "cambiar el modo de entrada o salir si el margen sigue por debajo del −5% tras ocho trimestres.",
            ],
            trap="Un cuadro de mando no es una lista de KPI en cuatro cajas. Sin metas, fechas y relaciones de causa y efecto es un panel "
                 "de indicadores, no una estrategia. Hay que mantenerlo corto (uno o dos objetivos y dos indicadores por perspectiva) y "
                 "que al menos la mitad de los indicadores sean adelantados y no financieros.",
            more='<div class="tbl"><table><thead><tr><th>Perspectiva</th><th>Objetivo</th><th>Indicadores</th><th>Meta 2027</th><th>Acción</th></tr></thead><tbody>'
                 "<tr><td>Financiera</td><td>Crecimiento rentable fuera</td><td>Ventas internacionales; margen operativo exterior</td><td>28 M€; ≥0%</td><td>Precio mínimo, mix hacia la gama adaptada</td></tr>"
                 "<tr><td>Clientes</td><td>Producto fiable, servicio rápido</td><td>Reclamaciones por 100 unidades; pedidos repetidos</td><td>México ≤2,0; ≥60%</td><td>Certificación de instaladores, acuerdos de nivel de servicio</td></tr>"
                 "<tr><td>Procesos internos</td><td>Servir rápido con un producto que encaje</td><td>Plazo de entrega; gama adaptada lanzada</td><td>Chile ≤4 semanas; T3 2027</td><td>Stock de repuestos en Santiago; equipo de frío sobre la plataforma</td></tr>"
                 "<tr><td>Aprendizaje y crecimiento</td><td>Equipos y redes cualificados</td><td>Instaladores certificados fuera; rotación de personal</td><td>300; México ≤15%</td><td>Academia de instaladores; directores de país formados en Paterna</td></tr>"
                 "</tbody></table></div>",
            sm=["Cuatro perspectivas: financiera, clientes, procesos internos, aprendizaje y crecimiento; cada objetivo con indicador, meta y acción.",
                "Mapa estratégico: aprendizaje → procesos → clientes → financiera, con flechas de causa y efecto.",
                "Termoibérica: instaladores 57 → 300, plazo en Chile 12 → 4 semanas, reclamaciones 4,8 → 2,0, descuento 30% → ≤10%, margen exterior −8,4% → ≥0."],
            rule="Objetivos unidos de abajo arriba por causa y efecto, cada uno con una meta y una fecha.",
        )],
    ),
]

EXS = [
    ("La filial mexicana de Termoibérica tiene un objetivo de 2.000 unidades y el 80% del bonus de su director depende de él. Precio de "
     "tarifa 2.000 €, coste variable 1.500 € por unidad, costes fijos de la filial 600.000 € al año (cifras ilustrativas). Compara (a) "
     "vender 1.500 unidades a precio de tarifa con (b) vender 2.000 unidades con un 30% de descuento. ¿Qué premia el incentivo y qué "
     "necesita la estrategia?",
     "<p>(a) 1.500 × (2.000 − 1.500) = 750.000 € de contribución − 600.000 € = <b>+150.000 €</b>.</p>"
     "<p>(b) Precio 2.000 × 0,7 = 1.400 €, por debajo del coste variable de 1.500 €: 2.000 × (−100) = −200.000 € − 600.000 € = "
     "<b>−800.000 €</b>.</p>"
     "<p>El bonus paga más por (b), que pierde 950.000 € más que (a). El incentivo premia el volumen; la estrategia necesita una posición "
     "rentable y duradera. Hay que gestionar la filial como un <b>centro de beneficios</b>, retribuir por margen y servicio y poner un tope "
     "a los descuentos.</p>"),
    ("Clasifica cada unidad como centro de responsabilidad y da un KPI: (a) la planta de Paterna; (b) el departamento de RR. HH.; (c) la "
     "filial chilena desde 2027, que fija sus propios precios; (d) una nueva división internacional que decide sus propias inversiones; "
     "(e) una oficina de ventas que vende a precios de tarifa fijados por la sede.",
     "<p>(a) <b>Centro de costes</b>: coste por unidad y defectos por cada 100 unidades. (b) <b>Centro de gasto discrecional</b>: "
     "crecimiento de su presupuesto frente al plan. (c) <b>Centro de beneficios</b>: margen operativo (más el plazo de entrega, para que no "
     "recorte el servicio para ahorrar costes). (d) <b>Centro de inversión</b>: ROI = beneficio / capital empleado, p. ej., 2,4 M€ / "
     "30 M€ = 8%. (e) <b>Centro de ingresos</b>: ventas frente al objetivo, algo justo aquí porque no puede tocar los precios.</p>"),
    ("Sitúa cada situación en la matriz formulación × implantación y di qué debería hacer la dirección: (a) un minorista elige una región "
     "de rápido crecimiento, pero abre sus tiendas tarde y con poco personal, y vende al 60% del plan; (b) un fabricante ejecuta a la "
     "perfección un plan para expandir un producto cuyo mercado cae un 8% al año; (c) Termoibérica en 2026.",
     "<p>(a) <b>Problema</b>: buena estrategia, mala ejecución. Arreglar la ejecución (personal, calendario de aperturas) antes de tocar "
     "la estrategia; el riesgo es abandonar un buen plan.</p><p>(b) <b>Rescate o ruina</b>: ejecución excelente de una estrategia débil. "
     "Aprovechar el tiempo que gana para reposicionarse (cosecha, ver Unidad 6) antes de que la ejecución acelere la caída.</p><p>(c) "
     "<b>Fracaso</b>: una estrategia implícita de “copiar España” que no encajaba en México, más una mala ejecución en todas partes (50% "
     "del plan, tres pérdidas). Hay que trabajar los dos ejes: primero una estrategia explícita y después las 7S.</p>"),
    ("El socio marroquí amenaza con salir de la empresa mixta si no se aprueba un equipo básico de bajo coste antes de fin de año. ¿Qué "
     "táctica de cambio usarías y qué oferta concreta harías?",
     "<p>Es una resistencia de grupo de un socio con poder real (planta, permisos, red), así que la táctica es la <b>negociación e "
     "incentivos</b>, apoyada en la <b>participación</b>. Oferta: el socio lanza el equipo básico con su <b>marca propia</b>, montado en "
     "la planta de la empresa mixta con componentes de Termoibérica y un canon; la marca Termoibérica se queda en la gama alta para "
     "promotoras y hoteles; un consejo conjunto aprueba un plan de negocio común. Así se mantienen los 2,5 M€ de ventas y el montaje local "
     "que evita aranceles, y se protege la marca.</p>"
     "<p>Si no es posible un acuerdo, salir mediante la cláusula y atender Marruecos desde España o a través de un distribuidor, manteniendo "
     "la marca intacta.</p>"),
    ("Fija un nuevo objetivo de ventas internacionales para 2028 y contrástalo con un indicador adelantado. Supón que Iberia crece un 2% "
     "al año y que un instalador certificado fuera vende la mitad que uno en Iberia.",
     "<p>Iberia 2028 = 192 × 1,02² = <b>199,8 M€</b>. Un objetivo de 35 M€ fuera da 35 / (199,8 + 35) = <b>14,9%</b> de los ingresos y "
     "exige (35 / 21)<sup>1/2</sup> − 1 = 29% de crecimiento anual desde los 21 M€ actuales.</p>"
     "<p>Contraste adelantado: en Iberia, 192 M€ / 1.400 instaladores = 137.000 € por instalador. Fuera, la mitad = 69.000 €, así que "
     "35 M€ necesitan unos 35 / 0,069 ≈ <b>510 instaladores certificados</b>, frente a 57 hoy. Por tanto, el cuadro de mando debe apuntar "
     "a ~300 en 2027 y ~500 en 2028; si los instaladores se retrasan, el objetivo de ventas no es creíble.</p>"),
    ("Una aseguradora española tiene filiales en varios países latinoamericanos, cada una regulada localmente, y algunas venden a través "
     "de un banco socio (la situación del caso del módulo, Mapfre). ¿Qué centro de responsabilidad, qué estilo de planificación y qué "
     "cuatro indicadores del cuadro de mando propondrías para cada país?",
     "<p><b>Centro</b>: cada país es un <b>centro de inversión</b> (las aseguradoras deben mantener capital en cada país), medido por la "
     "rentabilidad de ese capital, con el ratio combinado como núcleo operativo.</p><p><b>Estilo</b>: más cerca de la planificación "
     "estratégica en los mercados grandes que comparten marca, informática y productos; más cerca del control financiero en los países "
     "pequeños e independientes.</p>"
     "<p><b>Cuadro de mando</b>: financiera: ratio combinado = (siniestros + gastos) / primas, p. ej., (68 + 28) / 100 = 96%; por debajo "
     "del 100% hay beneficio técnico; clientes: retención de pólizas; procesos: días para pagar un siniestro; aprendizaje: peso de las "
     "ventas hechas por personal formado del banco socio. Como el canal bancario es de un socio, hay que añadir KPI compartidos al acuerdo "
     "de alianza.</p>"),
]
