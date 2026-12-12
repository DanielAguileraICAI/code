"""Unidad 2: propósito y punto de partida: misión, grupos de interés y lean startup (módulo 1, El Bulli)."""
from svg import Svg, C, TONES

N = 2
TITLE = "Propósito y punto de partida: misión, grupos de interés y Lean Startup"
SHORT = "Propósito y grupos de interés"

INTRO = [
    "El módulo 1 abre el proceso estratégico por arriba: para qué existe la empresa (misión, visión, valores y propósito), qué quiere "
    "conseguir (objetivos) y ante quién debe responder (grupos de interés). También trata cómo nacen y se ponen a prueba los negocios "
    "nuevos: el método Lean Startup, la innovación y el lienzo de modelo de negocio (Business Model Canvas). El caso de clase es "
    "<b>El Bulli</b>, el restaurante elegido cinco veces el mejor del mundo que, aun así, cerró como restaurante en 2011.",
    "Las preguntas de El Bulli enmarcan toda la asignatura: <i>¿dónde estamos?</i> (por qué es el mejor, cuáles son sus retos), "
    "<i>¿adónde queremos ir?</i> (en qué podría convertirse) y <i>¿cómo llegamos?</i> Esta unidad responde a la segunda pregunta y fija "
    "la vara de medir para el resto: toda estrategia que recomiendes después debe servir a la misión, respetar a los grupos de interés "
    "clave y cumplir los objetivos.",
    "En el examen te da la pregunta de arranque de muchos casos («¿Está bien formulada la misión?», «¿Son SMART los objetivos?», «¿Quiénes "
    "son los grupos de interés clave y cómo deben gestionarse?») y el vocabulario de los casos de startups (producto mínimo viable (MVP), "
    "pivotar, Lean Canvas).",
]

KEYWORDS = [
    ("Misión", "por qué existe hoy la empresa: qué hace, para quién y sobre qué ventaja."),
    ("Visión", "la imagen inspiradora del futuro que la empresa quiere alcanzar; a largo plazo y amplia."),
    ("Valores", "los pocos principios innegociables que guían el comportamiento y dan forma a la cultura."),
    ("Propósito", "la contribución más allá del beneficio que da sentido a la organización."),
    ("Objetivos SMART y OKR", "metas específicas, medibles, alcanzables, relevantes y con plazo (temporales); "
     "un OKR une un objetivo cualitativo con 2–5 resultados clave medibles."),
    ("Grupos de interés (stakeholders)", "colectivos con fines propios que afectan a la empresa o se ven afectados por ella; se ordenan por poder, legitimidad y urgencia."),
    ("Creación de valor", "disposición a pagar menos coste; para los accionistas, beneficio por encima del coste del capital empleado."),
    ("Producto mínimo viable (MVP)", "el producto más barato que genera aprendizaje validado; el centro del ciclo crear–medir–aprender."),
]

SM_BIG = dict(
    title="El punto de partida de un caso: cuatro comprobaciones",
    sm=[
        "<b>Misión</b>: ¿dice qué, para quién y sobre qué ventaja? ¿Lo que hace la empresa en el caso la sirve?",
        "<b>Objetivos</b>: pasa la prueba SMART y <b>calcula</b> la A con las cifras del caso.",
        "<b>Grupos de interés</b>: clasifícalos por poder, legitimidad y urgencia; di quién es definitivo y una acción para cada grupo.",
        "<b>Negocio nuevo</b>: hipótesis más arriesgada → MVP que la pone a prueba → métrica → umbral de pivotar o perseverar fijado de antemano.",
    ],
    rule="La misión marca el rumbo, los objetivos lo hacen medible y los grupos de interés ponen los límites.",
)

OK_C, BAD_C = C["green"], C["red"]


# ------------------------------------------------------------------ 2.1 mission, vision, values
def fig_mvv():
    s = Svg(640, 322, "Jerarquía de objetivos: propósito y visión, misión, valores y objetivos, de lo general y a largo plazo a lo específico y "
                      "a corto plazo, con las declaraciones públicas de IKEA y la prueba que debe superar cada nivel.")
    s.text(115, 18, "Nivel y su pregunta", size=11, color="muted", bold=True)
    s.text(325, 18, "IKEA, declaraciones públicas", size=11, color="orange", bold=True)
    s.text(540, 18, "Prueba en el examen", size=11, color="muted", bold=True)
    rows = [
        ("Propósito y visión", "¿Por qué importamos? ¿Dónde queremos estar?",
         "«Crear un mejor día a día para la mayoría de las personas»",
         "Inspira, a largo plazo, sentido más allá del beneficio"),
        ("Misión", "¿Qué hacemos, para quién y cómo ganamos?",
         "Una amplia gama de productos para el hogar, funcionales y bien diseñados, a precios tan bajos que la mayoría pueda comprarlos",
         "Nombra qué, para quién y la base de la ventaja"),
        ("Valores", "¿Cómo nos comportamos?",
         "Unión, conciencia de costes, sencillez, renovar y mejorar, liderar con el ejemplo… (8 valores)",
         "Pocos, innegociables, visibles en decisiones reales"),
        ("Objetivos estratégicos", "¿Qué mediremos y para cuándo?",
         "Pasar «precios tan bajos» a cifras: índice de precios frente a rivales, coste por producto (ilustrativo)",
         "SMART y ligados a la misión (2.2.1)"),
    ]
    tones = ["solid_blue", "solid_blue", "purple", "green"]
    for i, (lvl, q, ex, test) in enumerate(rows):
        y = 30 + i * 70
        s.box(40, y, 150, 60, q, title=lvl, tone=tones[i], size=10.5, title_size=11.5)
        s.box(206, y, 238, 60, ex, tone="orange", size=10.5)
        s.box(460, y, 162, 60, test, tone="white", size=10.5)
        s.arrow(191, y + 30, 204, y + 30, color="muted", sw=1.2)
        s.arrow(445, y + 30, 458, y + 30, color="muted", sw=1.2)
    s.line(22, 34, 22, 296, color="blue", sw=1.6)
    s.path("M16,44 L22,32 L28,44", color="blue", sw=1.6)
    s.path("M16,286 L22,298 L28,286", color="blue", sw=1.6)
    s.vtext(12, 165, "específico, corto plazo  ↔  general, largo plazo", size=10, color="blue")
    s.text(331, 314, "Cada nivel concreta el de arriba; los valores hacen repetible la misión.", size=10.5, color="muted", italic=True)
    return s.render()


def mini_mvv():
    s = Svg(200, 110, "Pirámide pequeña de cuatro capas: la visión arriba y después la misión, los valores y los objetivos en la base.")
    labels = [("Visión", "solid_blue"), ("Misión", "blue"), ("Valores", "purple"), ("Objetivos", "green")]
    cx, top, lh = 100, 6, 24.5

    def hw(y):
        return 22 + 68 * (y - top) / (4 * lh)
    for i, (t, tone) in enumerate(labels):
        y1, y2 = top + i * lh + 1, top + (i + 1) * lh - 1
        f, st, tc = {"solid_blue": (C["blue"], C["blue"], "#fff"), "blue": (C["blue_s"], C["blue"], C["fg"]),
                     "purple": (C["purple_s"], C["purple"], C["fg"]), "green": (C["green_s"], C["green"], C["fg"])}[tone]
        s.polygon([(cx - hw(y1), y1), (cx + hw(y1), y1), (cx + hw(y2), y2), (cx - hw(y2), y2)], fill=f, stroke=st)
        s.text(cx, (y1 + y2) / 2, t, size=9.5, color=tc, bold=True, valign="middle")
    return s.render()


# ------------------------------------------------------------------ 2.2 objectives
def fig_objectives():
    s = Svg(640, 340, "Izquierda: prueba SMART del objetivo de Termoibérica del 30 por ciento de la facturación fuera en 2027; falla en la A "
                      "(alcanzable) y se reformula. Derecha: un OKR para México con tres resultados clave puntuados 0,8, 0,5 y 0,9, media 0,73.")
    s.text(165, 16, "Prueba SMART de un objetivo del caso", size=11.5, bold=True)
    s.box(20, 26, 290, 32, "«30% de las ventas fuera de Iberia en 2027»", tone="orange", size=11.5, bold=True)
    checks = [("S", "Específico", "facturación fuera de España y Portugal", True),
              ("M", "Medible", "un porcentaje de la facturación", True),
              ("A", "Alcanzable", "exige 84 M€ fuera frente a 21 M€ hoy", False),
              ("R", "Relevante", "sirve a la meta de crecer fuera", True),
              ("T", "Temporal", "plazo: final de 2027", True)]
    for i, (l, name, note, ok) in enumerate(checks):
        y = 64 + i * 38
        if not ok:
            s.rect(20, y, 290, 34, fill="red_s", stroke="red", rx=6)
        s.circle(38, y + 17, 12, tone="solid_blue" if ok else "solid_red", text=l, size=12, bold=True)
        s.text(58, y + 14, name, size=11, bold=True, anchor="start")
        s.text(58, y + 28, note, size=10.5, color="muted", anchor="start")
        s.text(294, y + 23, "✓" if ok else "✗", size=16, color=OK_C if ok else BAD_C, bold=True)
    s.arrow(165, 255, 165, 268, color="fg", sw=1.4)
    s.box(20, 270, 290, 58, "Reformulación: **15% de la facturación fuera a finales de 2028**: 199,8 × 0,15 / 0,85 = 35 M€, en torno a "
                            "+30% al año, llevando primero México al punto muerto", tone="green", size=10.5)

    rx = 336
    s.text(478, 16, "OKR de México, puntuado a fin de trimestre", size=11.5, bold=True)
    s.box(rx, 26, 284, 46, "Ganar la confianza del instalador mexicano", title="Objetivo: cualitativo, inspirador", tone="solid_blue", size=11.5, title_size=10.5)
    krs = [("KR1  Instaladores certificados 35 → 200", "alcanzado 167:  132 / 165", 0.8),
           ("KR2  Reclamaciones por 100 uds. 4,8 → 2,0", "alcanzado 3,4:  1,4 / 2,8", 0.5),
           ("KR3  Plazo de entrega 6 → 2 semanas", "alcanzado 2,4 semanas:  3,6 / 4", 0.9)]
    for i, (t, r, sc) in enumerate(krs):
        y = 84 + i * 60
        s.rect(rx + 16, y, 268, 52, fill="white", stroke="line", rx=6)
        s.line(rx + 6, 72, rx + 6, y + 26, color="blue", sw=1.3)
        s.arrow(rx + 6, y + 26, rx + 15, y + 26, color="blue", sw=1.3)
        s.text(rx + 24, y + 16, t, size=10.5, bold=True, anchor="start")
        s.rect(rx + 24, y + 23, 190, 11, fill="grey", stroke="light", rx=3)
        col = OK_C if sc >= 0.7 else C["orange"]
        s.rect(rx + 24, y + 23, 190 * sc, 11, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(rx + 222, y + 33, ("%.1f" % sc).replace(".", ","), size=12, bold=True, anchor="start", color=col)
        s.text(rx + 24, y + 46, r, size=10, color="muted", anchor="start")
    s.box(rx, 268, 284, 60, "Puntuación del KR = (alcanzado − inicio) / (meta − inicio). Media (0,8 + 0,5 + 0,9) / 3 = **0,73**: buena "
                            "exigencia; sacar 1,0 cada trimestre indica metas demasiado fáciles", tone="blue", size=10.5)
    return s.render()


def mini_objectives():
    s = Svg(200, 110, "Las cinco letras SMART comprobadas una a una, con la A fallando; debajo, una barra de resultado clave de un OKR puntuada 0,7.")
    for i, l in enumerate("SMART"):
        x = 8 + i * 38
        bad = l == "A"
        s.box(x, 6, 32, 30, l, tone="solid_red" if bad else "solid_blue", size=13, bold=True, rx=6, pad=2)
        s.text(x + 16, 54, "✗" if bad else "✓", size=13, bold=True, color="red" if bad else "green")
    s.text(8, 80, "OKR", size=9.5, bold=True, color="blue", anchor="start")
    s.rect(36, 71, 120, 11, fill="grey", stroke="light", rx=3)
    s.rect(36, 71, 84, 11, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.text(162, 80, "0,7", size=10, bold=True, color="green", anchor="start")
    s.text(100, 102, "revisa cada letra, puntúa cada KR", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 2.3 stakeholders
def _venn_circle(s, cx, cy, r, color):
    s.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C[color], C[color]))


def fig_stakeholders():
    s = Svg(640, 332, "Diagrama de Venn de poder, legitimidad y urgencia con siete clases numeradas, y la lista de clases con un ejemplo de "
                      "El Bulli para cada una: definitivo, dominante, peligroso, dependiente, durmiente, discrecional y exigente.")
    P, L, U, r = (140, 128), (240, 128), (190, 213), 80
    _venn_circle(s, *P, r, "blue")
    _venn_circle(s, *L, r, "green")
    _venn_circle(s, *U, r, "orange")
    s.text(92, 36, "Poder", size=11.5, bold=True, color="blue")
    s.text(268, 36, "Legitimidad", size=11.5, bold=True, color="green")
    s.text(190, 310, "Urgencia", size=11.5, bold=True, color="orange")
    marks = [(1, 100, 115, "grey"), (2, 280, 115, "grey"), (3, 190, 266, "grey"), (4, 190, 98, "orange"),
             (5, 154, 190, "orange"), (6, 226, 190, "orange"), (7, 190, 152, "solid_green")]
    for n, x, y, tone in marks:
        s.circle(x, y, 11, tone=tone, text=str(n), size=11, bold=True)
    s.text(20, 326, "8 = ninguno de los tres: no es grupo de interés", size=10, color="muted", anchor="start")

    rx = 360
    groups = [
        ("Definitivo (crucial): los tres", "green", [(7, "solid_green", "Definitivo", "los socios-chefs: deciden qué es elBulli")]),
        ("Expectantes: dos atributos", "orange", [
            (4, "orange", "Dominante (P + L)", "críticos y guías: llenan o vacían las reservas"),
            (5, "orange", "Peligroso (P + U)", "raro aquí; p. ej., activistas que bloquean obras"),
            (6, "orange", "Dependiente (L + U)", "equipo de cocina y becarios: empleo y aprendizaje")]),
        ("Latentes: un atributo", "muted", [
            (1, "grey", "Durmiente (P)", "imitadores de todo el mundo: copian los platos"),
            (2, "grey", "Discrecional (L)", "comensales: ~2 M de peticiones para 8.000 plazas"),
            (3, "grey", "Exigente (U)", "un aspirante a comensal que llama cada día")]),
    ]
    y = 16
    for head, hc, items in groups:
        s.text(rx, y + 4, head, size=11, bold=True, color=hc, anchor="start")
        y += 12
        for n, tone, name, ex in items:
            s.circle(rx + 10, y + 14, 9, tone=tone, text=str(n), size=10, bold=True)
            s.text(rx + 26, y + 11, name, size=10.5, bold=True, anchor="start")
            s.text(rx + 26, y + 25, ex, size=10, color="muted", anchor="start")
            y += 34
        y += 8
    return s.render()


def fig_power_interest():
    s = Svg(640, 300, "Matriz poder-interés con los grupos de interés de El Bulli situados según puntuaciones de 1 a 5, la acción de cada "
                      "cuadrante y una flecha que muestra cómo el equipo de cocina gana poder si se organiza.")
    x0, y0, w, h = 62, 14, 280, 236
    hw_, hh = w / 2, h / 2
    quads = [(0, 0, "Satisfacer", "blue"), (1, 0, "Gestionar\nde cerca", "green"), (0, 1, "Vigilar", "grey"), (1, 1, "Informar", "orange")]
    for cx, cy, t, tone in quads:
        f, st, _ = {"blue": (C["blue_s"], C["blue"], 0), "green": (C["green_s"], C["green"], 0), "grey": (C["grey"], C["line"], 0),
                    "orange": (C["orange_s"], C["orange"], 0)}[tone]
        s.rect(x0 + cx * hw_, y0 + cy * hh, hw_ - 2, hh - 2, fill=f, stroke=st, rx=6)
        s.text(x0 + cx * hw_ + 8, y0 + cy * hh + 16, t, size=10.5, bold=True, anchor="start", color=st if tone != "grey" else "muted")
    s.arrow(x0, y0 + h + 14, x0 + w, y0 + h + 14, color="muted", sw=1.2)
    s.text(x0 + w / 2, y0 + h + 30, "Interés en la empresa (1–5)", size=11, bold=True)
    s.arrow(x0 - 16, y0 + h, x0 - 16, y0, color="muted", sw=1.2)
    s.vtext(x0 - 26, y0 + h / 2, "Poder sobre la empresa (1–5)", size=11)
    pts = [("A", "Socios-chefs", 5, 5), ("B", "Críticos y guías", 4, 2.2), ("C", "Empresas clientes", 4.6, 1.2),
           ("D", "Equipo de cocina", 1.8, 4.6), ("E", "Comensales", 1.6, 3.6), ("F", "Comunidad local", 1.2, 1.8), ("G", "Imitadores", 2.2, 1.4)]

    def pos(pw, it):
        return x0 + (it - 0.5) / 5 * w, y0 + h - (pw - 0.5) / 5 * h
    dx, dy = pos(1.8, 4.6)
    # where D would land if it organises: just inside "Manage closely"; the arrow stops 1 px short of that quadrant
    gy = y0 + hh - 2 - 15
    s.raw('<circle cx="%s" cy="%s" r="10" fill="#ffffff" stroke="%s" stroke-width="1.4" stroke-dasharray="3 2"/>' % (dx, gy, C["red"]))
    s.text(dx, gy + 4, "D", size=10.5, bold=True, color="red")
    s.arrow(dx, dy - 11, dx, y0 + hh - 0.5, color="red", dash="4 3", sw=1.4)
    s.text(dx - 8, dy - 22, "si se organiza", size=10, color="red", anchor="end")
    for k, name, pw, it in pts:
        x, y = pos(pw, it)
        s.circle(x, y, 10, tone="solid_dark", text=k, size=10.5, bold=True)
    rx = 372
    s.text(rx, 22, "Grupo de interés", size=10.5, bold=True, color="muted", anchor="start")
    s.text(rx + 126, 22, "P", size=10.5, bold=True, color="muted")
    s.text(rx + 144, 22, "I", size=10.5, bold=True, color="muted")
    s.text(rx + 158, 22, "Acción", size=10.5, bold=True, color="muted", anchor="start")
    acts = {"A": "gestionar de cerca", "B": "satisfacer", "C": "satisfacer", "D": "informar", "E": "informar",
            "F": "vigilar", "G": "vigilar"}
    for i, (k, name, pw, it) in enumerate(pts):
        y = 32 + i * 30
        s.rect(rx - 4, y, 256, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        s.circle(rx + 8, y + 13, 8, tone="solid_dark", text=k, size=9.5, bold=True)
        s.text(rx + 22, y + 17, name, size=10, anchor="start")
        s.text(rx + 126, y + 17, "%g" % round(pw), size=10.5, bold=True)
        s.text(rx + 144, y + 17, "%g" % round(it), size=10.5, bold=True)
        s.text(rx + 158, y + 17, acts[k], size=10, anchor="start", color="muted")
    s.box(rx - 4, 248, 256, 44, "Puntúa cada grupo de 1 a 5 en los dos ejes; el cuadrante da la acción", tone="blue", size=10.5)
    return s.render()


def mini_stakeholders():
    s = Svg(200, 110, "Tres círculos pequeños que se solapan, poder, legitimidad y urgencia; donde se cruzan los tres, el grupo de interés es definitivo.")
    _venn_circle(s, 62, 42, 28, "blue")
    _venn_circle(s, 98, 42, 28, "green")
    _venn_circle(s, 80, 72, 28, "orange")
    s.text(48, 38, "P", size=10.5, bold=True, color="blue")
    s.text(112, 38, "L", size=10.5, bold=True, color="green")
    s.text(80, 92, "U", size=10.5, bold=True, color="orange")
    s.circle(80, 52, 7, tone="solid_green")
    s.arrow(87, 52, 132, 52, color="green", sw=1.2)
    s.text(136, 48, "los tres:", size=9.5, anchor="start", color="green", bold=True)
    s.text(136, 60, "definitivo", size=9.5, anchor="start", color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.4 value
def fig_value():
    s = Svg(640, 318, "Izquierda: barra de valor de un café premium: disposición a pagar 4,0, precio 3,0, coste 1,8 y mínimo del proveedor "
                      "1,2 euros; el cliente se queda 1,0, la empresa 1,2 y el proveedor 0,6. Derecha: 12 millones de beneficio frente a un "
                      "coste del capital de 13,5 millones dan un beneficio económico de menos 1,5 millones.")
    s.text(160, 16, "Barra de valor: un café premium (ilustrativo)", size=11.5, bold=True)

    def y(v):
        return 296 - 62 * v
    bx, bw = 158, 54
    segs = [(4.0, 3.0, "blue"), (3.0, 1.8, "green"), (1.8, 1.2, "orange")]
    for top, bot, c in segs:
        s.rect(bx, y(top), bw, y(bot) - y(top), fill=c + "_s", stroke=c, rx=0)
    s.rect(bx, y(1.2), bw, y(0) - y(1.2), fill="grey", stroke="line", rx=0)
    for v, lab in [(4.0, "Disposición a pagar"), (3.0, "Precio"), (1.8, "Coste de la empresa"), (1.2, "Mínimo del proveedor")]:
        s.line(bx - 6, y(v), bx + bw, y(v), color="fg", sw=1.2)
        s.text(bx - 10, y(v) + 4, ("%s  %.1f €" % (lab, v)).replace(".", ","), size=10.5, anchor="end")
    s.text(bx + bw / 2, y(0.6) + 4, "coste\npropio del\nproveedor", size=9.5, color="muted", valign="middle")
    for top, bot, c, lab in [(4.0, 3.0, "blue", "cliente: 1,0 €"), (3.0, 1.8, "green", "empresa: 1,2 €"), (1.8, 1.2, "orange", "proveedor: 0,6 €")]:
        s.text(bx + bw + 8, (y(top) + y(bot)) / 2 + 4, lab, size=10, color=c, bold=True, anchor="start")
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d" % (bx + bw + 112, y(4.0), bx + bw + 118, y(4.0), bx + bw + 118, y(1.2), bx + bw + 112, y(1.2)), color="fg", sw=1.3)
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 - 4, "valor", size=10.5, bold=True, anchor="start")
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 + 10, "creado", size=10.5, bold=True, anchor="start")
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 + 26, "2,8 €", size=12, bold=True, anchor="start", color="blue")

    rx = 400
    s.line(rx - 14, 26, rx - 14, 300, color="light")
    s.text(510, 16, "Valor para el accionista", size=11.5, bold=True)
    base = 236
    sc = 11.5

    def bar(x, v, c, lab, val):
        s.rect(x, base - v * sc, 52, v * sc, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 26, base - v * sc - 6, val, size=11, bold=True)
        s.text(x + 26, base + 14, lab, size=10, color="muted")
    bar(rx, 12, C["green"], "beneficio neto", "12 M€")
    bar(rx + 88, 13.5, C["red"], "coste del capital", "13,5 M€")
    s.text(rx + 114, base + 27, "9% × 150 M€", size=10, color="muted")
    s.line(rx - 4, base, rx + 220, base, color="muted")
    s.line(rx + 52, base - 12 * sc, rx + 154, base - 12 * sc, color="fg", dash="3 3")
    s.arrow(rx + 150, base - 13.5 * sc - 1, rx + 150, base - 12 * sc + 1, color="red", sw=1.3, head="both")
    s.text(rx + 156, base - 12.75 * sc + 4, "hueco −1,5 M€", size=11, bold=True, color="red", anchor="start")
    s.box(rx - 4, 268, 230, 46, "Beneficio económico = 12 − 0,09 × 150 = **−1,5 M€**: rentable sobre el papel, pero destruye valor", tone="red", size=10.5)
    return s.render()


def fig_fit():
    s = Svg(640, 322, "Ajuste empresa-sector en El Bulli: los clientes, competidores y proveedores del sector a la izquierda, y los fines, "
                      "recursos y estructura de la empresa a la derecha, unidos por flechas de ajuste; la economía no encajaba y llevó al cambio de 2011.")
    s.box(20, 10, 214, 30, "El sector: alta cocina", tone="solid_dark", size=11.5, bold=True)
    s.box(406, 10, 214, 30, "La empresa: elBulli", tone="solid_blue", size=11.5, bold=True)
    ind = [("Clientes", "gastrónomos que viajan por una comida única; unos 2 M de peticiones para 8.000 plazas"),
           ("Competidores", "un puñado de restaurantes de vanguardia que persiguen las mismas guías y críticos"),
           ("Proveedores", "producto local y pescado de primera; ningún proveedor puede tenerlo como rehén")]
    firm = [("Fines y valores", "la creatividad primero; el menú cambia cada temporada"),
            ("Recursos y capacidades", "el equipo creativo, un taller en Barcelona, la reputación del chef"),
            ("Estructura y sistemas", "abre unos seis meses al año; el resto se dedica a crear")]
    verdict = ["demanda desbordada", "lidera la innovación", "calidad asegurada"]
    for i in range(3):
        y = 50 + i * 70
        s.box(20, y, 214, 62, ind[i][1], title=ind[i][0], tone="grey", size=10.5, title_size=11)
        s.box(406, y, 214, 62, firm[i][1], title=firm[i][0], tone="blue", size=10.5, title_size=11)
        s.arrow(238, y + 36, 402, y + 36, color="green", sw=1.5, head="both")
        s.text(320, y + 28, "✓ " + verdict[i], size=10, color="green", bold=True)
    s.text(320, 264, "✗ la economía: costes por encima de lo que ingresaban los menús", size=10.5, color="red", bold=True)
    s.box(20, 271, 600, 44, "Desajuste: el restaurante no se pagaba solo y vivía de libros, conferencias y consultoría. 2011: cierra como "
                            "restaurante y se convierte en una fundación de creatividad, un nuevo ajuste entre fines y estructura.", tone="red", size=10.5)
    return s.render()


def mini_value():
    s = Svg(200, 110, "Dos piezas de puzle, sector y empresa, que encajan.")
    s.polygon([(10, 22), (90, 22), (90, 42), (104, 42), (104, 66), (90, 66), (90, 86), (10, 86)], fill=C["grey"], stroke=C["muted"])
    s.polygon([(96, 22), (190, 22), (190, 86), (96, 86), (96, 70), (110, 70), (110, 38), (96, 38)], fill=C["blue_s"], stroke=C["blue"])
    s.text(50, 58, "Sector", size=10.5, bold=True)
    s.text(152, 58, "Empresa", size=10.5, bold=True, color="blue")
    s.text(100, 104, "el valor exige encaje", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.5 lean startup
def fig_lean():
    s = Svg(640, 330, "Izquierda: el ciclo crear-medir-aprender a través de ideas, MVP y datos. Derecha: un test A/B con un 2,9 y un 4,1 por "
                      "ciento de conversión frente a un umbral del 5 por ciento, que lleva a pivotar.")
    # six stations on a rectangle; each arrow leaves one box and enters the next, 1 px short of its border
    cx, cy = 165, 170
    L_, R_, T_, B_ = 72, 258, 62, 278          # centre lines of the left/right columns and top/bottom rows
    bw, bh = 104, 38
    nodes = [(cx, T_, "Ideas", "hipótesis", "white"), (R_, 116, "Crear", "el MVP", "solid_blue"),
             (R_, 224, "Producto", "MVP: web de prueba", "white"), (cx, B_, "Medir", "test A/B", "solid_blue"),
             (L_, 224, "Datos", "% de conversión", "white"), (L_, 116, "Aprender", "pivotar o perseverar", "solid_blue")]
    for x, y, t, sub, tone in nodes:
        s.box(x - bw / 2, y - bh / 2, bw, bh, sub, title=t, tone=tone, size=9.5, title_size=11, pad=4)
    h2, w2 = bh / 2, bw / 2
    legs = [
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx + w2 + 1, T_, R_ - 8, T_, R_, T_, R_, T_ + 8, R_, 116 - h2 - 1),
        "M%s,%s L%s,%s" % (R_, 116 + h2 + 1, R_, 224 - h2 - 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (R_, 224 + h2 + 1, R_, B_ - 8, R_, B_, R_ - 8, B_, cx + w2 + 1, B_),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx - w2 - 1, B_, L_ + 8, B_, L_, B_, L_, B_ - 8, L_, 224 + h2 + 1),
        "M%s,%s L%s,%s" % (L_, 224 - h2 - 1, L_, 116 + h2 + 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (L_, 116 - h2 - 1, L_, T_ + 8, L_, T_, L_ + 8, T_, cx - w2 - 1, T_),
    ]
    for d in legs:
        s.path(d, color="blue", sw=2, head="end")
    s.text(cx, cy - 6, "Objetivo: acortar el", size=10.5, color="muted", italic=True)
    s.text(cx, cy + 9, "tiempo de cada vuelta", size=10.5, color="muted", italic=True)

    rx = 352
    s.box(rx, 12, 270, 40, "Hipótesis: ≥ **5%** de los visitantes reserva un plan de bowls de 12,5 €", tone="blue", size=10.5)
    s.text(rx, 72, "Test A/B: A = botón verde, B = naranja", size=10.5, bold=True, anchor="start")
    x0, px = rx + 78, 30
    for i, (lab, n, pct) in enumerate([("A", 58, 2.9), ("B", 82, 4.1)]):
        y = 82 + i * 28
        s.text(x0 - 8, y + 13, "%s: %d / 2.000" % (lab, n), size=10, anchor="end")
        s.rect(x0, y, pct * px, 18, fill=C["orange"], stroke=C["orange"], rx=3, opacity=0.85)
        s.text(x0 + pct * px - 5, y + 13, ("%.1f%%" % pct).replace(".", ","), size=10, bold=True, anchor="end", color="#ffffff")
    tx_ = x0 + 5 * px
    s.line(tx_, 76, tx_, 136, color="red", dash="4 3", sw=1.4)
    s.text(tx_, 148, "umbral 5%", size=10, color="red")
    dcx, dcy = 420, 196
    s.polygon([(dcx - 58, dcy), (dcx, dcy - 30), (dcx + 58, dcy), (dcx, dcy + 30)], fill=C["grey"], stroke=C["fg"])
    s.text(dcx, dcy + 4, "¿B: 4,1% ≥ 5%?", size=10, bold=True)
    s.arrow(dcx + 58, dcy, dcx + 82, dcy, color="green", sw=1.4, label="sí", lsize=10, loff=(0, -5))
    s.box(dcx + 84, dcy - 22, 118, 44, "Perseverar: escalar el canal", tone="green", size=10.5)
    s.arrow(dcx, dcy + 30, dcx, dcy + 48, color="orange", sw=1.4, label="no", lsize=10, loff=(6, 4), lanchor="start")
    s.box(rx, dcy + 50, 270, 62, "**Pivotar**: mantener la visión y cambiar un bloque, p. ej., vender a empresas como beneficio para "
                                  "empleados; después, repetir el ciclo", tone="orange", size=10.5)
    return s.render()


def fig_innovation():
    s = Svg(640, 300, "Cuadro de tipos de innovación: producto, proceso y gestión, incremental o radical, con un ejemplo en cada celda, y una "
                      "flecha que muestra la innovación de producto al principio y la de proceso al final del ciclo de vida del sector.")
    x0, y0, cw, ch = 132, 34, 240, 60
    s.text(x0 + cw / 2, 22, "Incremental (sostenida)", size=11.5, bold=True, color="blue")
    s.text(x0 + cw + 8 + cw / 2, 22, "Radical (disruptiva)", size=11.5, bold=True, color="orange")
    rows = [("Producto", "nuevos diseños, nuevas prestaciones",
             "Nuevos sabores y coberturas para el yogur helado", "El streaming sustituye al alquiler de DVD (Netflix, desde 2007)"),
            ("Proceso", "cómo se fabrica o se entrega",
             "Kaizen: pequeños recortes de desperdicio y de tiempo de ciclo en una línea", "Robots que llevan las estanterías al preparador (Amazon compró Kiva en 2012)"),
            ("Gestión", "cómo se dirige la empresa",
             "Revisiones trimestrales de OKR en lugar de un único plan anual", "El sistema de producción de Toyota: just-in-time y kanban")]
    for i, (lab, sub, inc, rad) in enumerate(rows):
        y = y0 + i * (ch + 8)
        s.box(14, y, 110, ch, sub, title=lab, tone="solid_dark", size=10, title_size=11.5)
        s.box(x0, y, cw, ch, inc, tone="blue", size=10.5)
        s.box(x0 + cw + 8, y, cw, ch, rad, tone="orange", size=10.5)
    ya = y0 + 3 * (ch + 8) + 22
    s.arrow(x0, ya, x0 + 2 * cw + 8, ya, color="fg", sw=1.5)
    s.text(x0 + cw + 4, ya - 8, "Ciclo de vida del sector", size=10.5, bold=True)
    s.text(x0, ya + 18, "al inicio: innovación de producto", size=10.5, color="blue", anchor="start")
    s.text(x0 + 2 * cw + 8, ya + 18, "al final: innovación de proceso (coste)", size=10.5, color="orange", anchor="end")
    s.text(14, ya + 4, "¿Cuándo?", size=11, bold=True, anchor="start", color="muted")
    return s.render()


def mini_lean():
    s = Svg(200, 110, "Tres círculos, crear, medir y aprender, unidos en un ciclo alrededor del MVP.")
    c = [(100, 24, "Crear"), (154, 82, "Medir"), (46, 82, "Aprender")]
    for x, y, t in c:
        s.circle(x, y, 23, tone="solid_blue", text=t, size=9, bold=True)
    s.arrow(121, 30, 148, 58, color="blue", sw=1.3, curve=-8)
    s.arrow(132, 88, 72, 88, color="blue", sw=1.3, curve=-8)
    s.arrow(52, 60, 79, 30, color="blue", sw=1.3, curve=-8)
    s.text(100, 66, "MVP", size=10.5, bold=True, color="orange")
    return s.render()


# ------------------------------------------------------------------ 2.6 canvas
def _canvas(s, x, y, w, h, blocks, gap=4):
    """blocks: dict key -> (title, text, tone). Standard 9-block layout."""
    top_h = h * 0.72
    cw = (w - 4 * gap) / 5
    col = lambda i: x + i * (cw + gap)
    half = (top_h - gap) / 2
    lay = {
        "kp": (col(0), y, cw, top_h), "ka": (col(1), y, cw, half), "kr": (col(1), y + half + gap, cw, half),
        "vp": (col(2), y, cw, top_h), "cr": (col(3), y, cw, half), "ch": (col(3), y + half + gap, cw, half),
        "cs": (col(4), y, cw, top_h),
        "cost": (x, y + top_h + gap, (w - gap) / 2, h - top_h - gap),
        "rev": (x + (w - gap) / 2 + gap, y + top_h + gap, (w - gap) / 2, h - top_h - gap),
    }
    for k, (bx, by, bw, bh) in lay.items():
        t, txt, tone = blocks[k]
        s.box(bx, by, bw, bh, txt, title=t, tone=tone, size=9.8, title_size=10.5, align="start", valign="top", pad=6)
    return lay


def fig_bmc():
    s = Svg(640, 372, "Lienzo de modelo de negocio de McDonald's con información pública: socios, actividades, recursos, propuesta de valor, "
                      "relación con clientes, canales, segmentos, costes e ingresos; los franquiciados pagan alquiler y cánones.")
    s.text(20, 16, "← eficiencia: cómo funciona el sistema", size=10.5, color="muted", bold=True, anchor="start")
    s.text(620, 16, "valor: quién paga y por qué →", size=10.5, color="muted", bold=True, anchor="end")
    blocks = {
        "kp": ("Socios clave", "**Franquiciados** (cerca del 95% de los restaurantes); proveedores de carne, patata y pan; Coca-Cola; apps de reparto", "white"),
        "ka": ("Actividades clave", "Gestionar un sistema estándar único; elegir ubicaciones; marketing; cadena de suministro", "white"),
        "kr": ("Recursos clave", "Marca; terrenos y locales; el manual de operaciones; Hamburger University", "white"),
        "vp": ("Propuesta de valor", "Comida rápida y barata que sabe igual en todas partes; comodidad: autoservicio en coche, app, reparto, horario "
               "amplio; un capricho familiar (Happy Meal)", "blue"),
        "cr": ("Relación con clientes", "Autoservicio; quioscos digitales; app con puntos de fidelización", "white"),
        "ch": ("Canales", "Restaurantes y autoservicio en coche; app propia; plataformas de reparto", "white"),
        "cs": ("Segmentos de clientes", "Familias con niños; jóvenes; trabajadores en tránsito y viajeros; clientes que miran el precio", "white"),
        "cost": ("Estructura de costes", "Comida, envases y personal en los restaurantes propios; inmuebles; publicidad; apoyo a los franquiciados", "grey"),
        "rev": ("Fuentes de ingresos", "Ventas en los restaurantes propios **+ de los franquiciados: alquiler, cánones (royalties, un % de sus ventas) y cuotas de entrada**", "green"),
    }
    lay = _canvas(s, 20, 26, 600, 300, blocks)
    kx, ky, kw, kh = lay["kp"]
    rx, ry, rw, rh = lay["rev"]
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d L%d,%d" % (kx, ky + 30, kx - 10, ky + 30, kx - 10, ry + rh + 12, rx + 60, ry + rh + 12,
                                                   rx + 60, ry + rh + 2), color="green", sw=1.5, head="end", dash="5 3")
    s.text(320, ry + rh + 32, "franquiciados: un socio clave que además es un cliente que paga (alquiler + cánones)", size=10.5, color="green", bold=True)
    return s.render()


def fig_lean_canvas():
    s = Svg(640, 344, "Lean Canvas de una startup ficticia de reparto de bowls; cuatro bloques naranjas sustituyen a los socios, las actividades, "
                      "los recursos y la relación con clientes del lienzo de modelo de negocio; las cifras son hipótesis.")
    blocks = {
        "kp": ("Problema", "1 comer sano lleva tiempo; 2 los menús a domicilio son grasientos; 3 las ensaladas llegan pochas. Hoy: un táper de casa", "orange"),
        "ka": ("Solución", "Bowls montados en 2 min; envase isotérmico de dos partes; plan semanal", "orange"),
        "kr": ("Métricas clave", "Repetición en el mes 2 ≥ 40%; coste de adquisición de cliente (CAC) ≤ 15 €", "orange"),
        "vp": ("Propuesta única de valor", "Un bowl fresco y caliente en tu mesa en 25 minutos por 12,5 €", "blue"),
        "cr": ("Ventaja injusta", "Acuerdos exclusivos con 3 parques empresariales (8.000 empleados)", "orange"),
        "ch": ("Canales", "Planes de beneficios para empleados; app propia; agregadores al principio", "white"),
        "cs": ("Segmentos de clientes", "Oficinistas de 25–45 años en 3 distritos; primeros usuarios (early adopters): socios de gimnasios", "white"),
        "cost": ("Estructura de costes", "Comida 32%, envases 6%, reparto 25% del ticket; alquiler de la cocina 6.000 € al mes", "grey"),
        "rev": ("Fuentes de ingresos", "Ticket de 12,5 €, 2 pedidos al mes; contribución 12,5 × 0,37 = **4,6 € por pedido**", "green"),
    }
    _canvas(s, 20, 10, 600, 280, blocks)
    s.legend(20, 316, [("orange", "sustituye a un bloque del lienzo de modelo de negocio: problema ← socios clave, solución ← actividades,\n"
                                  "métricas ← recursos, ventaja injusta ← relación con clientes")], size=10)
    return s.render()


def mini_bmc():
    s = Svg(200, 110, "Esquema del lienzo de nueve bloques con la propuesta de valor destacada en el centro.")
    x, y, w = 6, 6, 188
    cw, g = (w - 4 * 3) / 5, 3
    top = 66
    labs = [("Soc.", None), ("Act.", "Rec."), ("PV", None), ("Rel.", "Can."), ("Seg.", None)]
    for i, (a, b) in enumerate(labs):
        bx = x + i * (cw + g)
        if b:
            s.box(bx, y, cw, (top - g) / 2, a, tone="white", size=9, bold=True, rx=3, pad=2)
            s.box(bx, y + (top + g) / 2, cw, (top - g) / 2, b, tone="white", size=9, bold=True, rx=3, pad=2)
        else:
            s.box(bx, y, cw, top, a, tone="solid_blue" if a == "PV" else "white", size=9.5, bold=True, rx=3, pad=2)
    s.box(x, y + top + g, (w - g) / 2, 28, "Costes", tone="grey", size=9.5, bold=True, rx=3, pad=2)
    s.box(x + (w + g) / 2, y + top + g, (w - g) / 2, 28, "Ingresos", tone="green", size=9.5, bold=True, rx=3, pad=2)
    return s.render()


# ------------------------------------------------------------------ backup slides
class _F:
    """Formato con coma decimal para vbars (llama a fmt.format(v))."""
    def __init__(self, d=1):
        self.d = d

    def format(self, v):
        return ("%.*f" % (self.d, v)).replace(".", ",")


def _step(s, x, y, w, h, n, text, tone="white", ntone="solid_blue", size=10.5):
    """Un paso de cálculo numerado: una caja con un disco numerado a la izquierda y el texto ajustado."""
    f, st, _ = TONES[tone]
    s.rect(x, y, w, h, fill=f, stroke=st, rx=7)
    s.circle(x + 17, y + h / 2, 10, tone=ntone, text=n, size=10.5, bold=True)
    s.box(x + 30, y, w - 32, h, text, tone="none", size=size, align="start", pad=4)


def _chips(s, x, y, attrs, r=8, gap=24, size=10):
    """Discos P, L, U: rellenos si el grupo tiene el atributo, pálidos si no."""
    for j, (l, on) in enumerate(zip("PLU", attrs)):
        s.circle(x + j * gap, y, r, tone=("solid_blue", "solid_green", "solid_orange")[j] if on else "dashed", text=l, size=size, bold=True)


def fig_mission_elbulli():
    s = Svg(640, 284, "La misión de El Bulli construida con sus tres elementos (qué hace, para quién, sobre qué ventaja), unidos en un borrador "
                      "de declaración; debajo, el valor «la creatividad primero» y la decisión que explica.")
    cols = [("Qué hace", "una cocina creativa que inventa técnicas y las sirve como menú degustación"),
            ("Para quién", "gastrónomos que viajan en busca de una experiencia única"),
            ("Sobre qué ventaja", "innovación constante (espumas, esferificación) y la reputación del chef")]
    for i, (t, b) in enumerate(cols):
        x = 20 + i * 207
        s.box(x, 12, 186, 70, b, title=t, tone="blue", size=10.5, title_size=11.5)
        s.arrow(x + 93, 83, x + 93, 105, color="blue", sw=1.4)
    s.box(20, 106, 600, 52, "Borrador de misión, escrito a partir del caso: «Inventamos nuevas técnicas de cocina y las servimos\n"
                            "como menú degustación a gastrónomos que viajan en busca de una experiencia única, apoyándonos\n"
                            "en la innovación constante y en la reputación de nuestro chef».",
          tone="solid_blue", size=11)
    s.text(20, 184, "Los valores hacen repetible la misión", size=11, bold=True, color="purple", anchor="start")
    s.box(20, 194, 170, 54, "la creatividad va antes que los clientes", title="Valor", tone="purple", size=10.5, title_size=11)
    s.arrow(191, 221, 219, 221, color="muted", sw=1.3)
    s.box(220, 194, 220, 54, "abre unos seis meses al año; el resto del año se dedica a crear", title="Decisión que explica", tone="grey",
          size=10.5, title_size=11)
    s.arrow(441, 221, 469, 221, color="muted", sw=1.3)
    s.box(470, 194, 150, 54, "el calendario sirve a la ventaja de la misión", title="✓ Coherente", tone="green", size=10.5, title_size=11)
    s.text(320, 272, "La pregunta «¿primero la creatividad o los clientes?» la responden los valores, no la misión.",
           size=10.5, color="muted", italic=True)
    return s.render()


def fig_mission_assess():
    s = Svg(640, 322, "Evaluación en tres pasos de la misión de un grupo de alimentación ficticio: no dice qué, para quién ni sobre qué ventaja, "
                      "no es coherente con los datos del caso y se reformula con un objetivo SMART asociado.")
    s.box(20, 10, 600, 36, "«Nuestra misión es ser la mejor empresa de alimentación del mundo mediante la excelencia y la innovación».", tone="orange",
          size=11.5, bold=True)
    s.text(20, 64, "Datos del caso: platos preparados refrigerados en supermercados españoles, el 70% con marca del distribuidor",
           size=10.5, color="muted", anchor="start")
    for y, h, a, b in [(76, 64, "Paso 1", "tres elementos"), (150, 44, "Paso 2", "coherencia"), (204, 110, "Paso 3", "reformular")]:
        s.text(20, y + h / 2 - 2, a, size=11, bold=True, anchor="start")
        s.text(20, y + h / 2 + 12, b, size=10, color="muted", anchor="start")
    cells = [("¿Qué? ✗", "«alimentación» no es lo que hace: platos preparados refrigerados"),
             ("¿Para quién? ✗", "no nombra al cliente; sirve a dos: distribuidores y hogares"),
             ("¿Ventaja? ✗", "«excelencia e innovación» podría ser de cualquiera")]
    for i, (t, b) in enumerate(cells):
        s.box(110 + i * 173, 76, 164, 64, b, title=t, tone="red", size=10, title_size=11)
    s.box(110, 150, 510, 44, "«La mejor del mundo», en quien vende el 70% con marcas ajenas, es una visión, y poco creíble",
          title="Coherencia con el caso ✗", tone="red", size=10.5, title_size=11)
    s.box(110, 204, 510, 70, "«Elaboramos platos preparados frescos y saludables para hogares españoles con poco tiempo, y somos el socio más "
                             "fiable de los distribuidores que los venden, con recetas que cambian cada temporada y entrega en menos de 24 horas».",
          title="Misión reformulada: qué, para quién, ventaja", tone="green", size=10.5, title_size=11)
    s.box(110, 282, 510, 32, "Y después un objetivo SMART que la mida: entregas a tiempo ≥ 98,5% en 2027", tone="blue", size=10.5)
    return s.render()


def fig_target_calc():
    s = Svg(640, 314, "Comprobación paso a paso del objetivo del 30 por ciento de la facturación fuera en 2027: exige 83,9 millones de euros "
                      "fuera, cuatro veces los 21,0 actuales; la reformulación del 15 por ciento en 2028 exige 35,3 millones, en torno a un "
                      "30 por ciento de crecimiento anual.")
    s.box(20, 8, 370, 46, "Datos: Iberia vende 192 M€ y crece un 2% al año; el exterior vende hoy 21,0 M€; objetivo: 30% de la facturación "
                          "fuera de Iberia en 2027", tone="grey", size=10.5)
    steps = [("1", "Iberia en 2027 = 192 × 1,02 = **195,8 M€**", "white", "solid_blue"),
             ("2", "Iberia debe ser el 70% del total: 195,8 / 0,7 = **279,8 M€**", "white", "solid_blue"),
             ("3", "Exterior = 279,8 − 195,8 = **83,9 M€**, es decir, 83,9 / 21,0 = **×4,0** en un año", "red", "solid_red"),
             ("4", "Reformulado, 15% en 2028: Iberia = 192 × 1,02² = 199,8 M€; exterior = 199,8 × 0,15 / 0,85 = **35,3 M€**", "green", "solid_green"),
             ("5", "Crecimiento necesario: (35,3 / 21,0)^½ − 1 = **+30% al año**: exigente pero posible", "green", "solid_green")]
    for i, (n, t, tone, nt) in enumerate(steps):
        _step(s, 20, 62 + i * 50, 370, 44, n, t, tone=tone, ntone=nt)
    s.text(515, 22, "Ventas necesarias fuera (M€)", size=11.5, bold=True)
    s.vbars(410, 34, 210, 250, [("hoy", 21.0, "grey"), ("2028 al 15%", 35.3, "green"), ("2027 al 30%", 83.9, "red")],
            fmt=_F(1), size=10.5)
    s.text(515, 304, "×4,0 en un año: falla la A", size=10.5, bold=True, color="red")
    return s.render()


def fig_okr_cascade():
    s = Svg(640, 322, "Cuatro niveles, del objetivo estratégico a la tarea, con ejemplos de Termoibérica: un objetivo SMART, un objetivo de OKR, "
                      "sus resultados clave y una iniciativa, con la forma de comprobar cada nivel; debajo, los KPI y el cuadro de mando integral.")
    s.text(105, 16, "Nivel y horizonte", size=11, color="muted", bold=True)
    s.text(336, 16, "Ejemplo de Termoibérica", size=11, color="orange", bold=True)
    s.text(551, 16, "Cómo se comprueba", size=11, color="muted", bold=True)
    rows = [("Objetivo estratégico", "SMART, varios años", "15% de la facturación fuera a finales de 2028", "prueba SMART; se revisa cada año", "solid_blue"),
            ("Objetivo del OKR", "cualitativo, un trimestre", "Ganar la confianza del instalador mexicano", "no se puntúa: da la dirección", "blue"),
            ("Resultados clave", "de 2 a 5 resultados medibles", "200 instaladores certificados; reclamaciones 4,8 → 2,0 por 100 equipos; plazo de entrega 6 → 2 semanas",
             "se puntúan de 0 a 1: (alcanzado − inicio) / (meta − inicio)", "green"),
            ("Iniciativas", "tareas, unas semanas", "Organizar un curso de certificación en Monterrey", "hecha o no: una actividad, no un resultado", "grey")]
    for i, (lvl, hz, ex, chk, tone) in enumerate(rows):
        y = 26 + i * 64
        s.box(20, y, 170, 50, hz, title=lvl, tone=tone, size=10, title_size=11.5)
        s.box(206, y, 260, 50, ex, tone="orange", size=10.5)
        s.box(482, y, 138, 50, chk, tone="white", size=10)
        s.arrow(191, y + 25, 205, y + 25, color="muted", sw=1.2)
        s.arrow(467, y + 25, 481, y + 25, color="muted", sw=1.2)
        if i < 3:
            s.arrow(105, y + 51, 105, y + 63, color="fg", sw=1.3)
    s.box(20, 282, 600, 34, "Un **KPI** (reclamaciones por 100 equipos, cada mes) se vigila siempre, tenga o no objetivo; "
                            "el cuadro de mando integral reúne los KPI (10.7.1)", tone="blue", size=10.5)
    return s.render()


def fig_closure():
    s = Svg(640, 324, "Cierre ficticio de una planta: seis grupos de interés con su poder, legitimidad y urgencia, la clase que resulta y "
                      "una acción para cada uno: dos grupos definitivos, tres expectantes y uno latente.")
    s.text(20, 16, "Cierre ficticio de una planta textil: 300 empleos en un pueblo de 12.000 habitantes", size=11.5, bold=True, anchor="start")
    s.text(28, 36, "Grupo", size=10.5, bold=True, color="muted", anchor="start")
    s.text(220, 36, "Atributos", size=10.5, bold=True, color="muted")
    s.text(310, 36, "Clase", size=10.5, bold=True, color="muted")
    s.text(372, 36, "Una acción", size=10.5, bold=True, color="muted", anchor="start")
    rows = [("Trabajadores y sindicatos", (1, 1, 1), "Definitivo", "green", "negociar pronto: indemnizaciones, recolocación, un plan de recualificación"),
            ("Accionistas de control", (1, 1, 1), "Definitivo", "green", "presentar el cierre con su coste y el riesgo reputacional"),
            ("Gobierno regional", (1, 1, 0), "Dominante", "orange", "ofrecer un plan para reindustrializar el emplazamiento"),
            ("Pueblo y comercio local", (0, 1, 1), "Dependiente", "orange", "mantenerlos informados; financiar una oficina local de empleo"),
            ("Activistas en la puerta", (1, 0, 1), "Peligroso", "orange", "seguridad, y diálogo a través de los sindicatos"),
            ("Clientes", (0, 1, 0), "Discrecional", "grey", "asegurar el suministro desde la otra planta")]
    for i, (g, attrs, cls, tone, act) in enumerate(rows):
        y = 44 + i * 44
        s.rect(20, y, 600, 38, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(28, y + 23, g, size=10.5, bold=True, anchor="start")
        _chips(s, 196, y + 19, attrs)
        s.box(264, y + 7, 92, 24, cls, tone=tone, size=10.5, bold=True, rx=12, pad=2)
        s.box(364, y, 252, 38, act, tone="none", size=10.5, align="start", pad=6)
    s.text(20, 316, "P poder, L legitimidad, U urgencia. Verde: definitivo (los tres); naranja: expectante (dos); gris: latente (uno).",
           size=10, color="muted", anchor="start")
    return s.render()


def fig_salience_moves():
    s = Svg(640, 282, "Tres fases del cierre de una planta para el mismo grupo de trabajadores: discrecional mientras la planta funciona, "
                      "dependiente cuando se anuncia el cierre y definitivo cuando van a la huelga; la acción cambia en cada fase.")
    s.text(20, 30, "El modelo de Mitchell es dinámico:", size=11.5, bold=True, anchor="start")
    s.text(20, 46, "un grupo gana o pierde atributos,", size=10.5, color="muted", anchor="start")
    s.text(20, 61, "y su clase cambia con ellos", size=10.5, color="muted", anchor="start")
    stages = [("1. Planta en marcha", (0, 1, 0), "Discrecional (latente)", "grey", "mantenerlos informados"),
              ("2. Cierre anunciado", (0, 1, 1), "Dependiente (expectante)", "orange", "hablar pronto: calendario y un plan para cada trabajador"),
              ("3. Huelga, planta ocupada", (1, 1, 1), "Definitivo (crucial)", "green", "negociar: indemnizaciones, recolocación, recualificación")]
    w, h = 180, 116
    for i, (t, attrs, cls, tone, act) in enumerate(stages):
        x, y = 20 + i * 210, 140 - i * 50
        f, st, _ = TONES[tone]
        s.rect(x, y, w, h, fill=f, stroke=st, rx=7)
        s.text(x + 10, y + 20, t, size=11, bold=True, anchor="start", color=st if tone != "grey" else "fg")
        _chips(s, x + 20, y + 40, attrs)
        s.text(x + 10, y + 70, cls, size=10.5, bold=True, anchor="start")
        s.box(x, y + 76, w, 38, act, tone="none", size=10.5, align="start", pad=10, valign="top", color=C["muted"])
        if i:
            s.arrow(x - 29, y + 83, x - 1, y + 83, color="fg", sw=1.4)
    s.text(320, 276, "Redibuja el mapa en cada fase de un cierre, una fusión o una huelga: un grupo cambia de clase en semanas.",
           size=10.5, color="muted", italic=True)
    return s.render()


def fig_divisions():
    s = Svg(640, 304, "Dos divisiones ficticias frente a un coste del capital del 8 por ciento: A gana un 15 por ciento sobre 40 millones y crea "
                      "2,8 millones de beneficio económico; B gana un 7,5 por ciento sobre 120 millones y destruye 0,6 millones pese a un beneficio mayor.")
    cols = [("División A", [("Datos", "beneficio neto 6 M€; capital 40 M€"), ("Rentabilidad del capital", "6 / 40 = **15%**, por encima del 8%"),
                            ("Coste del capital", "8% × 40 = 3,2 M€"), ("Beneficio económico", "6 − 3,2 = **+2,8 M€**: crea valor")], "green"),
            ("División B", [("Datos", "beneficio neto 9 M€; capital 120 M€"), ("Rentabilidad del capital", "9 / 120 = **7,5%**, por debajo del 8%"),
                            ("Coste del capital", "8% × 120 = 9,6 M€"), ("Beneficio económico", "9 − 9,6 = **−0,6 M€**: destruye valor")], "red")]
    for i, (name, rows, tone) in enumerate(cols):
        x = 20 + i * 196
        s.box(x, 8, 180, 28, name, tone="solid_dark", size=11.5, bold=True)
        for j, (t, b) in enumerate(rows):
            s.box(x, 44 + j * 52, 180, 46, b, title=t, tone=tone if j == 3 else "white", size=10.5, title_size=10.5)
    s.text(520, 22, "Beneficio y beneficio económico (M€)", size=11, bold=True)
    z, k = 196, 13
    bars = [(434, 6.0, C["blue"], "6,0"), (474, 2.8, C["green"], "+2,8"), (534, 9.0, C["blue"], "9,0"), (574, -0.6, C["red"], "−0,6")]
    for x, v, c, lab in bars:
        top = z - v * k if v > 0 else z
        s.rect(x, top, 34, abs(v) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 17, top - 5 if v > 0 else z + abs(v) * k + 13, lab, size=10.5, bold=True)
    s.line(420, z, 620, z, color="muted")
    s.text(471, 232, "A", size=11.5, bold=True)
    s.text(571, 232, "B", size=11.5, bold=True)
    s.legend(424, 252, [("solid_blue", "beneficio"), ("solid_green", "beneficio económico")], size=10)
    s.box(20, 264, 600, 34, "B gana más pero destruye valor; los próximos 20 M€ van a A si puede rentar por encima del 8%, y B necesita antes "
                            "un plan para subir su rentabilidad", tone="orange", size=10.5)
    return s.render()


def fig_value_split():
    s = Svg(640, 318, "Cuatro barras de valor de un café ilustrativo: caso base; los clientes fuertes bajan el precio; los proveedores fuertes "
                      "suben el coste; la diferenciación eleva la disposición a pagar. La empresa se queda 1,2, 0,8, 0,8 y 1,6 euros.")
    cases = [("Caso base", "", 4.0, 3.0, 1.8), ("Clientes fuertes", "precio 3,0 → 2,6", 4.0, 2.6, 1.8),
             ("Proveedores fuertes", "coste 1,8 → 2,2", 4.0, 3.0, 2.2), ("Diferenciación", "DAP 4,0 → 4,8, precio 3,4", 4.8, 3.4, 1.8)]
    floor = 1.2

    def y(v):
        return 252 - 50 * (v - 1.0)
    for i, (t, sub, wtp, p, c) in enumerate(cases):
        cx, bw = 90 + i * 150, 56
        bx = cx - bw / 2
        s.text(cx, 16, t, size=11.5, bold=True)
        if sub:
            s.text(cx, 32, sub, size=10, color="muted")
        for top, bot, col in [(wtp, p, "blue"), (p, c, "green"), (c, floor, "orange")]:
            s.rect(bx, y(top), bw, y(bot) - y(top), fill=col + "_s", stroke=col, rx=0)
            s.text(cx, (y(top) + y(bot)) / 2 + 4, ("%.1f" % (top - bot)).replace(".", ","), size=10.5, bold=True, color=col)
        s.rect(bx, y(floor), bw, y(1.0) - y(floor), fill="grey", stroke="line", rx=0)
        s.text(cx, 272, ("empresa: %.1f €" % (p - c)).replace(".", ","), size=10.5, bold=True, color="green")
        s.text(cx, 287, ("valor creado %.1f €" % (wtp - floor)).replace(".", ","), size=10, color="muted")
    s.legend(20, 310, [("blue", "cliente (DAP − precio)"), ("green", "empresa (precio − coste)"),
                       ("orange", "proveedor (coste − su mínimo)")], size=10)
    return s.render()


def fig_padel():
    s = Svg(640, 300, "Una app de pádel ficticia lanza dos MVP: los jugadores convierten un 3,0 por ciento frente a un umbral del 4 por ciento (el "
                      "75 por ciento del umbral) y los clubes un 30 por ciento frente al 20 por ciento (el 150 por ciento); el segmento pivota a "
                      "los clubes, que valen 70.600 euros al año.")
    s.box(20, 8, 290, 60, "1.500 visitantes → 45 registros; umbral fijado antes del test: 4%", title="MVP 1. Jugadores: una web de prueba",
          tone="white", size=10.5, title_size=11)
    s.box(330, 8, 290, 60, "30 clubes contactados → 9 firman una carta de intención a 49 € al mes; umbral: 20%",
          title="MVP 2. Clubes: cartas de intención", tone="white", size=10.5, title_size=11)
    s.text(20, 94, "Resultado como porcentaje de su umbral", size=11, bold=True, anchor="start")
    x0, k = 200, 160
    t100 = x0 + k
    for i, (lab, calc, v, c) in enumerate([("Jugadores", "3,0% de 4%", 0.75, C["red"]), ("Clubes", "30% de 20%", 1.5, C["green"])]):
        yy = 106 + i * 34
        s.text(x0 - 8, yy + 14, "%s: %s" % (lab, calc), size=10.5, bold=True, anchor="end")
        s.rect(x0, yy, v * k, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x0 + v * k - 6, yy + 14, "%d%%" % round(v * 100), size=10.5, bold=True, anchor="end", color="#ffffff")
    s.line(t100, 100, t100, 168, color="fg", dash="4 3", sw=1.4)
    s.text(t100, 184, "umbral = 100%", size=10, color="fg")
    s.box(20, 198, 380, 94, "mantener la visión (llenar pistas de pádel con menos fricción), vender a los clubes como herramienta de reservas y "
                            "que los jugadores lleguen a través de sus clubes; después, repetir el ciclo", title="Pivotar el segmento de clientes",
          tone="orange", size=10.5, title_size=11)
    s.box(416, 198, 204, 94, "400 clubes × 30% × 49 € × 12 = **70.600 € al año** si se mantiene el 30%", title="Tamaño del premio", tone="green",
          size=10.5, title_size=11)
    return s.render()


def fig_funding():
    s = Svg(640, 266, "Tres fases de una startup según la asignatura: quién suele financiar cada una y qué debe demostrar la startup para pasar "
                      "a la siguiente; de izquierda a derecha baja la incertidumbre y suben los importes captados.")
    stages = [("Idea y primeras pruebas", "fundadores, amigos y familia; micromecenazgo (crowdfunding)", "que el problema es real: entrevistas con clientes y un primer MVP"),
              ("Presemilla, semilla y fase inicial", "inversores ángel (business angels), aceleradoras e incubadoras, ayudas públicas, bancos",
               "que los clientes pagan: el MVP supera el umbral fijado antes del test"),
              ("Crecimiento, escala y salida", "capital riesgo, banca comercial y después una venta o una salida a bolsa",
               "que el modelo se repite y escala, con una economía unitaria que aguanta")]
    w = 180
    for i, (t, who, proof) in enumerate(stages):
        x = 20 + i * 210
        s.box(x, 12, w, 36, t, tone="solid_blue", size=11, bold=True)
        s.box(x, 58, w, 72, who, title="Quién la financia", tone="white", size=10.5, title_size=10.5)
        s.box(x, 140, w, 78, proof, title="Qué debe demostrar", tone="green", size=10.5, title_size=10.5)
        if i:
            s.arrow(x - 29, 30, x - 1, 30, color="fg", sw=1.4)
    s.arrow(20, 236, 620, 236, color="muted", sw=1.3, label="baja la incertidumbre; sube el importe captado", loff=(0, 20), lsize=10.5)
    return s.render()


def fig_bowl_calc():
    s = Svg(640, 304, "Cascada de un pedido de 12,5 euros de una startup ficticia de bowls: comida 4,00, envase 0,75 y reparto 3,125 dejan una "
                      "contribución de 4,625; el coste de adquisición de cliente se recupera en 1,6 meses y la cocina alcanza el punto muerto con "
                      "1.298 pedidos al mes.")
    s.text(185, 16, "Un pedido, ticket de 12,5 € (ficticio)", size=11.5, bold=True)
    base, k = 250, 15

    def y(v):
        return base - k * v
    steps = [("ticket", "100%", 12.5, 0.0, C["blue"], "12,50"), ("comida", "32%", 12.5, 8.5, C["orange"], "−4,00"),
             ("envase", "6%", 8.5, 7.75, C["orange"], "−0,75"), ("reparto", "25%", 7.75, 4.625, C["orange"], "−3,125"),
             ("contribución", "37%", 4.625, 0.0, C["green"], "4,625")]
    for i, (lab, pct, hi, lo, c, val) in enumerate(steps):
        x = 30 + i * 66
        s.rect(x, y(hi), 46, y(lo) - y(hi), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 23, y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 23, base + 15, lab, size=10, color="muted")
        s.text(x + 23, base + 28, pct, size=10, color="muted")
        if i < 4:
            nxt = steps[i + 1][2]
            s.line(x + 46, y(nxt), x + 66, y(nxt), color="muted", dash="3 3")
    s.line(24, base, 356, base, color="muted")
    s.box(380, 10, 240, 62, "12,5 × (1 − 0,32 − 0,06 − 0,25) = 12,5 × 0,37 = **4,625 €**, unos 4,6 €", title="Contribución por pedido",
          tone="blue", size=10.5, title_size=11)
    s.box(380, 80, 240, 62, "CAC 15 € / (2 pedidos al mes × 4,625 €) = 15 / 9,25 = **1,6 meses**", title="Plazo de recuperación del CAC",
          tone="white", size=10.5, title_size=11)
    s.box(380, 150, 240, 78, "6.000 € de alquiler / 4,625 € = **1.298 pedidos al mes**, unos 650 clientes que piden dos veces",
          title="Punto muerto de la cocina", tone="white", size=10.5, title_size=11)
    s.box(380, 236, 240, 60, "Vigila primero la tasa de repetición: la recuperación solo se cumple si los clientes siguen pidiendo", tone="orange", size=10.5)
    return s.render()


def fig_elbulli_canvas():
    s = Svg(640, 300, "El lienzo de modelo de negocio de El Bulli antes y después de 2011: la propuesta de valor, los segmentos, los ingresos, las "
                      "actividades y los costes cambian cuando el restaurante pasa a ser una fundación; los recursos clave y el valor de la creatividad se mantienen.")
    s.text(80, 16, "Bloque", size=11, bold=True, color="muted")
    s.text(263, 16, "Restaurante, hasta 2011", size=11, bold=True, color="muted")
    s.text(511, 16, "Fundación, desde 2011", size=11, bold=True, color="orange")
    rows = [("Propuesta de valor", "un menú degustación único, unos seis meses al año", "conocimiento creativo: investigación, archivos, ideas compartidas"),
            ("Segmentos de clientes", "gastrónomos que viajan por una comida", "chefs, investigadores, empresas y público"),
            ("Fuentes de ingresos", "menús que no cubrían costes, más libros, conferencias y consultoría",
             "patrocinios, alianzas, libros y exposiciones"),
            ("Actividades clave", "crear y cocinar el menú de una temporada", "investigar, catalogar y compartir la creatividad"),
            ("Estructura de costes", "costes del servicio del restaurante", "costes de investigación y de contenidos"),
            ("Recursos clave", "sin cambios: el equipo creativo y la reputación", None),
            ("Valores", "sin cambios: la creatividad primero", None)]
    for i, (b, before, after) in enumerate(rows):
        y = 26 + i * 38
        s.box(20, y, 120, 34, b, tone="solid_orange" if after else "grey", size=10.5, bold=True, pad=4)
        if after:
            s.box(148, y, 230, 34, before, tone="white", size=10)
            s.arrow(379, y + 17, 401, y + 17, color="orange", sw=1.4)
            s.box(402, y, 218, 34, after, tone="orange", size=10)
        else:
            s.box(148, y, 472, 34, before, tone="grey", size=10.5)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Misión, visión, valores y propósito",
        lead="La jerarquía de objetivos va de lo inspirador y a largo plazo a lo específico y medible; cada nivel concreta el de arriba.",
        mini=mini_mvv(),
        gl="Visión = adónde; misión = qué, para quién, cómo; valores = cómo nos comportamos; objetivos = qué medimos.",
        steps=[dict(
            id="u2-mvv",
            title="La jerarquía de objetivos, con las declaraciones de IKEA",
            kp="Una empresa expresa su dirección como una <b>jerarquía de objetivos</b>: la <b>visión</b> es el futuro que quiere, la <b>misión</b> "
               "dice qué hace, para quién y sobre qué ventaja, los <b>valores</b> dicen cómo se comporta y los <b>objetivos estratégicos</b> dicen "
               "qué medirá y para cuándo. El <b>propósito</b> es por qué importa más allá del beneficio; muchas empresas lo integran en la visión.",
            fig=fig_mvv(),
            ft="Jerarquía de objetivos: las declaraciones de IKEA, nivel a nivel",
            side=["Se lee de arriba abajo: cada nivel concreta el de arriba, desde el propósito hasta cifras con fecha.",
                  "La fila de abajo es donde esta unidad enlaza con la prueba SMART (2.2.1) y, más adelante, con el cuadro de mando integral (10.7.1).",
                  "Los valores se revisan de nuevo en las 7S como valores compartidos (10.2.1): un valor que ninguna decisión refleja es decoración."],
            cap="De arriba abajo las declaraciones son más específicas, más medibles y de más corto plazo. En medio: las declaraciones públicas "
                "de IKEA; a la derecha: la prueba que debe superar cada nivel en una respuesta de examen.",
            figs=[
                dict(t="La misión de El Bulli, construida con sus tres elementos", fig=fig_mission_elbulli(),
                     cap="Qué hace, para quién y sobre qué ventaja, unidos en un borrador de declaración; el valor «la creatividad primero» "
                         "explica por qué el restaurante solo abría medio año.",
                     side=["Entran tres cajas y sale una frase: si alguna caja está vacía, la misión no supera la prueba.",
                           "La caja de la ventaja contiene los recursos VRIO de la unidad 4 (4.3.1): el equipo creativo y la reputación del chef.",
                           "La creatividad primero es también lo que El Bulli conservó en su reajuste de 2011 (2.4.1)."]),
                dict(t="Evaluar una misión débil en tres pasos", fig=fig_mission_assess(),
                     cap="La declaración de un grupo de alimentación ficticio no cumple ninguno de los tres elementos ni la prueba de coherencia; "
                         "la reformulación nombra qué, para quién y la ventaja, y añade un objetivo SMART.",
                     side=["El paso 1 revisa las palabras, el 2 las contrasta con los datos del caso y el 3 reformula: el orden de una respuesta que puntúa (1.5.1).",
                           "«La mejor del mundo» es una visión, no una misión; el dato del 70% con marca del distribuidor la hace poco creíble.",
                           "Termina con un objetivo medible, para que la misión enlace con la prueba SMART (2.2.1)."]),
            ],
            how=[
                "Lee las declaraciones como una cadena. La visión dice dónde quiere estar la empresa (IKEA: un mejor día a día para la mayoría de "
                "las personas); la misión dice cómo llega allí con su negocio (una amplia gama de muebles funcionales y bien diseñados a precios que "
                "la mayoría puede pagar); los valores hacen repetible la misión (la conciencia de costes es lo que hace posibles los precios bajos); "
                "los objetivos la convierten en cifras. Una buena misión nombra <b>qué</b>, <b>para quién</b> y <b>la base de la ventaja</b>. Una "
                "declaración que podría ser de cualquier empresa («ser los mejores», «excelencia e innovación») no supera la prueba.",
                "En el examen el detonante es «Valora la misión» o «Propón una misión y una visión para…». Responde en tres pasos: (1) comprueba los "
                "tres elementos y si la declaración se dirige a los grupos de interés clave; (2) comprueba la coherencia con lo que la empresa hace "
                "realmente en el caso; (3) reformúlala. Para El Bulli: <i>qué</i>, una cocina creativa que inventa técnicas y las sirve como menú "
                "degustación; <i>para quién</i>, gastrónomos que viajan en busca de una experiencia única; <i>ventaja</i>, innovación constante "
                "(espumas, esferificación) y la reputación del chef. La pregunta de las diapositivas, «¿deben ir primero la creatividad o los "
                "clientes?», es una pregunta de valores: El Bulli eligió la creatividad, abriendo solo unos seis meses al año y dedicando el resto a crear.",
                "Comprueba la coherencia con números. Si una empresa promete «precios tan bajos que la mayoría pueda pagarlos» pero sus precios están "
                "un 20% por encima de la media del mercado, la misión no guía la estrategia. Si incluye la sostenibilidad entre sus valores y ninguno "
                "de sus 10 objetivos la mide, el valor es decoración. Los valores importan porque la cultura decide cómo actúa la gente cuando no hay "
                "regla que aplicar («la cultura se desayuna a la estrategia», la frase que suele atribuirse a Peter Drucker); por eso las 7S (10.2.1) "
                "revisan los valores compartidos.",
            ],
            trap="No confundas visión y misión: la visión es el destino (futuro, inspirador); la misión es la razón de ser de hoy (qué, para quién, "
                 "cómo). La misión tampoco es inamovible: puede y debe cambiar cuando cambian las condiciones competitivas.",
            more='<div class="tbl"><table><thead><tr><th>Declaración (pública)</th><th>Empresa</th><th>Qué es</th><th>Veredicto</th></tr></thead><tbody>'
                 "<tr><td>«Acelerar la transición del mundo hacia la energía sostenible»</td><td>Tesla</td><td>Misión con forma de propósito</td><td>Inspira y deja clara la causa; no dice nada de cómo gana</td></tr>"
                 "<tr><td>«Llevar inspiración e innovación a todos los atletas del mundo» (si tienes un cuerpo, eres un atleta)</td><td>Nike</td><td>Misión</td><td>Define de forma muy amplia a quién sirve y qué aporta (innovación)</td></tr>"
                 "<tr><td>«Crear un mejor día a día para la mayoría de las personas»</td><td>IKEA</td><td>Visión</td><td>Segmento (la mayoría) y promesa claros; la idea de negocio añade el cómo (precios bajos)</td></tr>"
                 "<tr><td>«El lugar más feliz de la Tierra»</td><td>Disneyland</td><td>Visión y eslogan</td><td>Imagen potente de la experiencia; no es operativa</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Visión</b> = destino futuro; <b>misión</b> = qué, para quién, sobre qué ventaja; <b>valores</b> = cómo nos comportamos; "
                "<b>objetivos</b> = cifras y fechas.",
                "Evalúa una misión en tres pasos: los tres elementos, el encaje con los grupos de interés y la coherencia con lo que la empresa hace en el caso; después, reformúlala."],
            rule="La visión inspira, la misión define, los valores guían y los objetivos miden.",
        )],
    ),
    dict(
        title="Objetivos SMART y OKR",
        lead="Los objetivos hacen operativa la misión; SMART es el control de calidad, y los OKR son el formato que muchas empresas usan para gestionarlos trimestre a trimestre.",
        mini=mini_objectives(),
        gl="SMART comprueba una meta; un OKR une un objetivo inspirador con 2–5 resultados clave puntuados de 0 a 1.",
        steps=[dict(
            id="u2-objectives",
            title="De un deseo a una meta: prueba SMART y un OKR",
            kp="Los <b>objetivos estratégicos</b> cuantifican la misión: qué, cuánto y para cuándo. Pueden ser financieros o no, deben ser exigentes "
               "y son la referencia para recompensas e incentivos. Un buen objetivo es <b>SMART</b>: específico, medible, alcanzable, relevante y "
               "con plazo (temporal). Los <b>OKR</b> (objetivos y resultados clave) unen un objetivo cualitativo con entre dos y cinco resultados "
               "clave medibles, que se puntúan al final de cada periodo.",
            fig=fig_objectives(),
            ft="Prueba SMART de una meta del caso y un OKR puntuado",
            side=["Izquierda: recorre las letras de arriba abajo y haz las cuentas de la A; la fila roja es la que falla.",
                  "Derecha: cada barra es (alcanzado − inicio) / (meta − inicio); la media de 0,73 indica una buena exigencia.",
                  "Los resultados clave son resultados, como los indicadores del CMI de 10.7.1; las tareas no van aquí."],
            cap="Izquierda: la meta de Termoibérica para 2027 falla la A de SMART en cuanto se hacen las cuentas, así que se reformula. Derecha: "
                "un OKR para México; cada resultado clave se puntúa como el avance sobre la distancia prevista.",
            figs=[
                dict(t="El cálculo: ¿es alcanzable el 30% fuera en 2027?", fig=fig_target_calc(),
                     cap="Datos, tres pasos y la reformulación: la meta de 2027 exige cuadruplicar en un año las ventas actuales fuera; el 15% "
                         "en 2028 exige en torno a +30% al año.",
                     side=["Los pasos 1 a 3 son la aritmética de pesos de los anexos (1.4.1): el peso de Iberia fija el total.",
                           "Barra roja: la meta tal como está escrita; verde: la reformulación. Alcanzable significa exigente pero posible, no fácil.",
                           "Vincula la reformulación a que México alcance antes el punto muerto: los márgenes por país están en 1.4.1."]),
                dict(t="Del objetivo estratégico a la tarea: cuatro niveles", fig=fig_okr_cascade(),
                     cap="Un objetivo SMART plurianual, un OKR trimestral, sus resultados clave y las iniciativas que los mueven, con la forma "
                         "de comprobar cada nivel.",
                     side=["Se lee hacia abajo: cada nivel concreta el de arriba, como la jerarquía de objetivos de 2.1.1.",
                           "Solo los resultados clave se puntúan de 0 a 1; las iniciativas simplemente se hacen o no.",
                           "Los KPI se vigilan siempre; el cuadro de mando integral (10.7.1) los enlaza en un mapa estratégico."]),
            ],
            how=[
                "Pasa las cinco letras a cualquier meta que te dé el caso y haz las cuentas de la A. Termoibérica quiere el 30% de la facturación "
                "fuera de Iberia en 2027. Con Iberia en 192 M€ y creciendo un 2%, el total debe ser 195,8 / 0,7 = 280 M€, es decir, 84 M€ fuera "
                "frente a 21 M€ hoy: cuatro veces más en un año, con las tres filiales en pérdidas. La meta es específica, medible, relevante y "
                "tiene fecha, pero no es alcanzable, y una meta en la que nadie cree deja de guiar el comportamiento.",
                "Reformúlala para que pase la prueba: el 15% de la facturación fuera a finales de 2028 supone Iberia en 192 × 1,02² = 199,8 M€ y "
                "199,8 × 0,15 / 0,85 = 35 M€ fuera, en torno a +30% al año: ambicioso pero posible si México alcanza antes el punto muerto. Añade los "
                "indicadores que la impulsan (margen por país, instaladores certificados) para que el objetivo conecte con la implantación y con el "
                "cuadro de mando integral (10.7.1).",
                "Un OKR separa la parte inspiradora de la parte medible. Objetivo: «Ganar la confianza del instalador mexicano». Resultados clave: "
                "instaladores certificados de 35 a 200, reclamaciones por 100 equipos de 4,8 a 2,0, plazo de entrega de 6 a 2 semanas. Cada resultado "
                "clave se puntúa como (alcanzado − inicio) / (meta − inicio): 132 / 165 = 0,8, 1,4 / 2,8 = 0,5 y 3,6 / 4 = 0,9, media 0,73. En torno "
                "a 0,6–0,7 indica que las metas eran exigentes en su justa medida; 1,0 cada trimestre indica que eran demasiado fáciles. Las "
                "diapositivas de la asignatura también contrastan SMART con las metas FAST: frecuentemente comentadas, ambiciosas, específicas y transparentes.",
            ],
            trap="Un resultado clave es un resultado, no una tarea: «lanzar un programa de formación» es una actividad; «200 instaladores "
                 "certificados» es un resultado. Y alcanzable no significa fácil: los objetivos deben exigir, pero las cuentas deben mostrar que son posibles.",
            more='<div class="tbl"><table><thead><tr><th>Término</th><th>Qué es</th><th>Ejemplo</th></tr></thead><tbody>'
                 "<tr><td>Objetivo (OKR)</td><td>Dirección cualitativa e inspiradora para el periodo</td><td>Ganar la confianza del instalador mexicano</td></tr>"
                 "<tr><td>Resultado clave</td><td>Resultado medible que demuestra que se cumple el objetivo</td><td>200 instaladores certificados en diciembre</td></tr>"
                 "<tr><td>KPI</td><td>Indicador que se vigila de forma continua, con o sin meta</td><td>Reclamaciones por 100 equipos, cada mes</td></tr>"
                 "<tr><td>Iniciativa o tarea</td><td>Trabajo que se hace para mover un resultado clave</td><td>Organizar un curso de certificación en Monterrey</td></tr>"
                 "<tr><td>Objetivo estratégico (SMART)</td><td>Meta plurianual que se deriva de la misión</td><td>15% de la facturación fuera a finales de 2028</td></tr>"
                 "</tbody></table></div>",
            sm=["Pasa SMART a cada meta del caso y <b>calcula</b> la A: el 30% fuera en 2027 exige 84 M€ frente a 21 M€ hoy, así que no es alcanzable.",
                "OKR = un objetivo cualitativo + 2–5 resultados clave medibles; puntuación = (alcanzado − inicio) / (meta − inicio); 0,6–0,7 es una buena exigencia."],
            rule="Sin cifra y sin fecha no hay objetivo; comprueba las cuentas antes de llamarlo alcanzable.",
        )],
    ),
    dict(
        title="El mapa de grupos de interés: poder, legitimidad y urgencia",
        lead="Los grupos de interés persiguen sus propios fines; cuando esos fines chocan, el conflicto se resuelve a favor de quien tiene más poder.",
        mini=mini_stakeholders(),
        gl="Poder + legitimidad + urgencia = grupo de interés definitivo; después, gestiona cada grupo según su poder y su interés.",
        steps=[dict(
            id="u2-stakeholders",
            title="Los tres atributos de Mitchell y la matriz poder-interés, aplicados a El Bulli",
            kp="Los grupos de interés (stakeholders) son colectivos con fines propios que condicionan lo que hace la empresa: accionistas, directivos "
               "y trabajadores dentro; clientes, proveedores, bancos, el Estado, la comunidad local y la sociedad fuera. Mitchell, Agle y Wood los "
               "ordenan por tres atributos: el <b>poder</b> para imponer su voluntad, la <b>legitimidad</b> de su reclamación y la <b>urgencia</b> "
               "de su demanda. Con los tres, un grupo es <b>definitivo</b> (crucial); con dos, <b>expectante</b>; con uno, <b>latente</b>.",
            fig=fig_stakeholders(),
            ft="Poder, legitimidad y urgencia: siete clases en El Bulli",
            side=["Cada círculo es un atributo y cada número una clase; cuantos más círculos ocupa un grupo, más atención recibe.",
                  "El 7, en el centro, es definitivo: en El Bulli, los socios-chefs. Las clases 1 a 3 tienen un atributo y suelen poder esperar.",
                  "Las clases cambian cuando aparece la urgencia o el poder: mira el ejemplo del cierre dos diapositivas más adelante."],
            cap="Las siete clases que salen de los tres atributos, con un ejemplo de El Bulli para cada una: 1–3 latentes, 4–6 expectantes, 7 "
                "definitivo; fuera de los círculos no hay grupo de interés.",
            fig2=fig_power_interest(),
            ft2="Matriz poder-interés: los grupos de El Bulli y sus acciones",
            side2=["Lee el cuadrante y después la acción: mucho poder y mucho interés significa gestionar de cerca.",
                   "La D discontinua es un grupo en movimiento: un equipo de cocina que se organiza gana poder y exige una gestión más cercana.",
                   "La misma lógica que el poder de negociación de clientes y proveedores en las cinco fuerzas (3.3.1): el poder decide quién se sale con la suya."],
            cap2="La matriz poder-interés convierte el mapa en acciones; las puntuaciones de 1 a 5 sitúan cada grupo. Los grupos se mueven: un "
                 "equipo de cocina que se organiza gana poder.",
            figs=[
                dict(t="Cierre de una planta: seis grupos clasificados, una acción cada uno", fig=fig_closure(),
                     cap="Planta textil ficticia con 300 empleos en un pueblo de 12.000 habitantes: los atributos de cada grupo, su clase y "
                         "una acción concreta, como espera la respuesta de examen.",
                     side=["Cuenta las letras rellenas: tres = definitivo (verde), dos = expectante (naranja), una = latente (gris).",
                           "Dos grupos son definitivos a la vez; aun así, la respuesta da a cada uno su propia acción.",
                           "Los trabajadores solo tienen poder cuando pueden ir a la huelga u ocupar la planta: la clase depende del momento."]),
                dict(t="Cambios de relevancia: los trabajadores durante un cierre", fig=fig_salience_moves(),
                     cap="El mismo grupo sube de discrecional a dependiente y a definitivo a medida que aparecen la urgencia y después el "
                         "poder; la acción cambia en cada paso.",
                     side=["Se lee de izquierda a derecha: cada paso añade un atributo y sube al grupo una clase.",
                           "Es la resistencia al cambio (10.4.1): habla pronto, antes de que la urgencia se convierta en poder.",
                           "Redibuja el mapa en cada fase; la acción de la matriz poder-interés cambia con la clase."]),
            ],
            how=[
                "El método de la asignatura tiene tres pasos: (1) identificar los grupos y lo que quiere cada uno; (2) valorar la importancia de "
                "cada grupo con el poder, la legitimidad y la urgencia; (3) sacar las implicaciones para la gestión y el gobierno. Los intereses "
                "chocan (los accionistas quieren dividendos, los trabajadores salarios, la comunidad empleo y un entorno limpio, los directivos "
                "crecimiento y prestigio) y las diapositivas son claras: el conflicto se resuelve a favor del grupo con más poder.",
                "El Bulli muestra por qué importan las clases. Los socios-chefs tienen los tres atributos y lo deciden todo (definitivos). Los "
                "comensales tienen una reclamación legítima pero poco poder: con unos 2 millones de peticiones para unas 8.000 plazas por temporada, "
                "cualquiera de ellos es sustituible (discrecionales). Los críticos y las guías tienen poder sobre la reputación y un papel legítimo "
                "(dominantes). El equipo de cocina, en buena parte becarios, depende del restaurante para el empleo y el aprendizaje: legitimidad y "
                "urgencia sin poder (dependientes).",
                "Después, convierte el mapa en acciones con la matriz poder-interés (Mendelow): puntúa cada grupo de 1 a 5 en poder y en interés. "
                "Mucho poder y mucho interés: gestionar de cerca (los socios). Mucho poder y poco interés: mantener satisfechos (las empresas que "
                "compran libros y consultoría, que subvencionaban el restaurante). Poco poder y mucho interés: mantener informados (equipo de cocina, "
                "comensales). Poco y poco: vigilar. En el examen, da a cada grupo su clase, su interés principal y una acción concreta, y señala la "
                "dinámica: un grupo dependiente que gana poder (un sindicato, una campaña viral) pasa a ser definitivo de la noche a la mañana.",
            ],
            trap="El poder por sí solo no convierte a un grupo en prioritario, y el grupo definitivo no siempre son los accionistas. El modelo es "
                 "dinámico: la urgencia aparece y desaparece (una huelga, el cierre de una planta), así que un grupo latente puede volverse definitivo en semanas.",
            more='<div class="tbl"><table><thead><tr><th>#</th><th>Clase</th><th>Atributos</th><th>Grupo en la asignatura</th><th>Ejemplo típico</th></tr></thead><tbody>'
                 "<tr><td>1</td><td>Durmiente</td><td>Poder</td><td>Latente</td><td>Una gran empresa que podría entrar en el mercado</td></tr>"
                 "<tr><td>2</td><td>Discrecional</td><td>Legitimidad</td><td>Latente</td><td>Una ONG a la que apoya la empresa</td></tr>"
                 "<tr><td>3</td><td>Exigente</td><td>Urgencia</td><td>Latente</td><td>Un manifestante aislado sin legitimidad</td></tr>"
                 "<tr><td>4</td><td>Dominante</td><td>Poder + legitimidad</td><td>Expectante</td><td>Bancos principales, reguladores, grandes clientes</td></tr>"
                 "<tr><td>5</td><td>Peligroso</td><td>Poder + urgencia</td><td>Expectante</td><td>Activistas que bloquean una planta, una huelga salvaje</td></tr>"
                 "<tr><td>6</td><td>Dependiente</td><td>Legitimidad + urgencia</td><td>Expectante</td><td>Vecinos afectados por un cierre</td></tr>"
                 "<tr><td>7</td><td>Definitivo</td><td>Los tres</td><td>Crucial</td><td>Accionistas de control; sindicatos durante un cierre</td></tr>"
                 "<tr><td>8</td><td>No es grupo de interés</td><td>Ninguno</td><td>Ninguno</td><td>Sin reclamación sobre la empresa</td></tr>"
                 "</tbody></table></div>",
            sm=["Enumera los grupos y sus intereses y después clasifícalos: <b>poder + legitimidad + urgencia = definitivo</b> (crucial); dos "
                "atributos = expectante; uno = latente.",
                "Conviértelo en acciones con poder × interés: gestionar de cerca, mantener satisfechos, mantener informados, vigilar; señala quién podría cambiar de clase."],
            rule="Los conflictos los resuelve el poder: averigua quién lo tiene y quién podría ganarlo.",
        )],
    ),
    dict(
        title="Creación de valor y encaje empresa-sector",
        lead="Una empresa crea valor cuando sus clientes pagarían más de lo que cuesta atenderlos, y solo crea valor para el accionista cuando el beneficio supera el coste del capital.",
        mini=mini_value(),
        gl="Valor creado = disposición a pagar − coste; beneficio económico = beneficio − coste del capital; la empresa debe encajar en su sector.",
        steps=[dict(
            id="u2-value",
            title="¿Quién se queda el valor y encaja la empresa en su sector?",
            kp="La asignatura define el fin de la empresa como la <b>creación de valor</b> para el accionista: maximizar a largo plazo el valor de "
               "mercado de los fondos propios. En un caso importan dos matices. El valor se crea primero para el cliente (disposición a pagar por "
               "encima del precio) y después se reparte entre cliente, empresa y proveedores. Y el <b>beneficio contable no es beneficio económico</b>: "
               "el beneficio económico descuenta el coste del capital empleado. La estrategia funciona cuando la empresa encaja en su sector: el "
               "<b>encaje estratégico</b> empresa-sector.",
            fig=fig_value(),
            ft="Barra de valor y beneficio económico: quién se queda qué",
            side=["Izquierda: la barra va de la disposición a pagar al mínimo del proveedor; el precio y el coste la cortan en tres tramos.",
                  "Derecha: el beneficio crea valor solo si supera el coste del capital, coste del capital × capital.",
                  "El ROI y el ROE (5.6.1) usan el mismo beneficio; el beneficio económico además cobra el capital que hay detrás."],
            cap="Izquierda: la barra de valor de un café premium; de los 2,8 € creados, el cliente se queda 1,0 €, la empresa 1,2 € y el proveedor "
                "0,6 €. Derecha: una empresa con 12 M€ de beneficio que aun así destruye valor.",
            fig2=fig_fit(),
            ft2="Encaje empresa-sector: El Bulli antes de 2011",
            side2=["El sector a la izquierda y la empresa a la derecha; cada flecha es una prueba de encaje. Verde encaja; rojo es el desajuste.",
                   "El lado del sector son las cinco fuerzas (3.3.1); el de la empresa, los recursos y capacidades (4.3.1).",
                   "El desajuste era económico: el restaurante vivía de libros, conferencias y consultoría."],
            cap2="El encaje de El Bulli: la empresa respondía a lo que querían sus clientes muy por encima de su capacidad, pero la economía del "
                 "restaurante no cuadraba, lo que llevó al cambio de 2011.",
            figs=[
                dict(t="El cálculo: ¿qué división crea valor?", fig=fig_divisions(),
                     cap="Dos divisiones ficticias frente a un coste del capital del 8%: B gana más, pero rinde menos de lo que cuesta su capital.",
                     side=["La rentabilidad del capital frente al coste del capital da el signo; el coste del capital en euros da el tamaño.",
                           "En preguntas de cartera: la matriz BCG (4.5.1) muestra las necesidades de caja; el beneficio económico, el valor.",
                           "La misma prueba que el VAN (5.4.1): una inversión crea valor solo si rinde más que el coste del capital."]),
                dict(t="Las fuerzas y la estrategia mueven la barra de valor", fig=fig_value_split(),
                     cap="Café ilustrativo: clientes o proveedores fuertes cambian el reparto sin cambiar el valor creado; la diferenciación "
                         "hace más alta la barra.",
                     side=["Compara los tramos verdes: es lo que se queda la empresa por cada café.",
                           "El poder de negociación de clientes y proveedores (3.3.1) quita valor a la empresa; no lo destruye.",
                           "La diferenciación sube la disposición a pagar y el liderazgo en costes baja el coste (6.1.1): ambos ensanchan el tramo verde."]),
            ],
            how=[
                "La barra de valor (cifras ilustrativas): un cliente pagaría hasta 4,0 € por el café, el precio es 3,0 €, el coste 1,8 € y el "
                "proveedor vendería sus insumos hasta por solo 1,2 €. Valor creado = 4,0 − 1,2 = 2,8 €; el cliente captura 4,0 − 3,0 = 1,0 €, la "
                "empresa 3,0 − 1,8 = 1,2 € y el proveedor 1,8 − 1,2 = 0,6 €. La diferenciación sube la disposición a pagar, el liderazgo en costes "
                "baja el coste (unidad 6) y las cinco fuerzas deciden cómo se reparten los tramos (3.3.1).",
                "Para el accionista, compara el beneficio con el coste del capital. Una empresa con 12 M€ de beneficio operativo después de impuestos "
                "y 150 M€ de capital a un coste del capital del 9% tiene un beneficio económico de 12 − 0,09 × 150 = −1,5 M€: rentable sobre el papel, "
                "pero los accionistas podrían ganar más en otra parte con el mismo riesgo. Por eso las diapositivas separan el beneficio contable del "
                "económico, y los intereses de los accionistas de los de los directivos: los directivos pueden perseguir tamaño, ventas o prestigio que no crean valor.",
                "El encaje cierra el análisis: los fines y valores, los recursos y capacidades y la estructura y sistemas de la empresa deben "
                "corresponder a los clientes, competidores y proveedores del sector. El Bulli encajaba perfectamente con sus clientes (una demanda muy "
                "por encima de sus 8.000 plazas), y abrir solo medio año era coherente con poner la creatividad primero. Pero el restaurante no se "
                "pagaba solo y dependía de libros, conferencias y consultoría; en 2011 cerró como restaurante y se convirtió en una fundación dedicada "
                "a la creatividad, un nuevo ajuste entre fines y estructura. En el examen, nombra el desajuste con una cifra y di qué lado tiene que moverse.",
            ],
            trap="Beneficio no es creación de valor: un beneficio contable positivo puede esconder destrucción de valor si no cubre el coste del capital. "
                 "Y el valor para el accionista es una meta a largo plazo: recortar I+D o formación para inflar el beneficio de este año suele destruirlo.",
            more='<div class="tbl"><table><thead><tr><th>Medida</th><th>Fórmula</th><th>Ejemplo</th></tr></thead><tbody>'
                 "<tr><td>Valor creado</td><td>Disposición a pagar − mínimo del proveedor</td><td>4,0 − 1,2 = 2,8 €</td></tr>"
                 "<tr><td>Parte del cliente</td><td>Disposición a pagar − precio</td><td>4,0 − 3,0 = 1,0 €</td></tr>"
                 "<tr><td>Parte de la empresa (margen)</td><td>Precio − coste</td><td>3,0 − 1,8 = 1,2 €</td></tr>"
                 "<tr><td>Beneficio económico</td><td>Beneficio después de impuestos − coste del capital × capital</td><td>12 − 9% × 150 = −1,5 M€</td></tr>"
                 "<tr><td>Rentabilidad del capital frente a su coste</td><td>Beneficio después de impuestos / capital frente al coste del capital</td><td>12 / 150 = 8% &lt; 9%: destruye valor</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Valor creado = disposición a pagar − coste del proveedor</b>; el precio lo reparte entre cliente y empresa, y el coste de los insumos entre empresa y proveedor.",
                "<b>Beneficio económico = beneficio después de impuestos − coste del capital × capital</b>: 12 M€ − 9% × 150 M€ = −1,5 M€ destruye valor.",
                "Comprueba el <b>encaje empresa-sector</b>: fines, recursos y estructura frente a clientes, competidores y proveedores."],
            rule="Una empresa solo crea valor si gana más que el coste del capital que emplea.",
        )],
    ),
    dict(
        title="Lean Startup: crear, medir, aprender",
        lead="Una startup busca un modelo de negocio en condiciones de incertidumbre extrema; el Lean Startup sustituye el largo plan de negocio por experimentos rápidos y baratos.",
        mini=mini_lean(),
        gl="Hipótesis → MVP → medir → aprender → pivotar o perseverar; la innovación es de producto, de proceso o de gestión.",
        steps=[dict(
            id="u2-lean",
            title="El ciclo crear-medir-aprender, un test A/B y la decisión de pivotar",
            kp="Una <b>startup</b> es una organización temporal que busca un modelo de negocio repetible y escalable (Blank), una institución humana "
               "que crea productos en condiciones de incertidumbre extrema (Ries). El método <b>Lean Startup</b> convierte las ideas en hipótesis y "
               "las pone a prueba en el ciclo <b>crear-medir-aprender</b> (build–measure–learn) con un <b>producto mínimo viable</b> (MVP): el "
               "menor esfuerzo que da el mayor aprendizaje validado. Después, los datos deciden si <b>perseverar</b> o <b>pivotar</b>.",
            fig=fig_lean(),
            ft="Ciclo crear-medir-aprender y un test A/B",
            side=["Izquierda: recorre el ciclo en el sentido de las agujas del reloj; las cajas azules son acciones y las blancas lo que produce cada acción.",
                  "Derecha: el umbral se fija antes del test; las dos versiones se quedan por debajo del 5%, así que toca pivotar.",
                  "Pivotar cambia un bloque del lienzo (2.6.1), no la visión."],
            cap="Izquierda: el ciclo, de la idea al MVP, a los datos y al aprendizaje. Derecha: un test A/B en una web de prueba comprueba la "
                "hipótesis más arriesgada; el resultado frente a un umbral fijado de antemano decide entre pivotar y perseverar.",
            fig2=fig_innovation(),
            ft2="Tipos de innovación: qué cambia y cuánto",
            side2=["Las filas dicen qué cambia y las columnas cuánto; cada celda tiene un ejemplo conocido.",
                   "A lo largo del ciclo de vida del sector (6.6.1) primero llega la innovación de producto y después la de proceso.",
                   "La innovación de proceso es un inductor de costes (6.2.1): así mantienen su ventaja los líderes en costes."],
            cap2="Tipos de innovación según qué cambia (producto, proceso, gestión) y cuánto (incremental o radical). A lo largo del ciclo de vida "
                 "del sector, el peso pasa de la innovación de producto a la de proceso.",
            figs=[
                dict(t="El cálculo: dos MVP, un pivote", fig=fig_padel(),
                     cap="Una app ficticia de reservas de pádel pone a prueba a jugadores y clubes frente a umbrales fijados de antemano; solo "
                         "los clubes los superan, así que pivota el segmento de clientes.",
                     side=["Cada barra es el resultado dividido entre su propio umbral: pasada la línea discontinua, la hipótesis se cumple.",
                           "El pivote mantiene la visión y cambia un bloque, el segmento de clientes del lienzo (2.6.1).",
                           "El siguiente ciclo pone a prueba la tasa de abandono (churn): ¿siguen pagando los clubes a los tres meses? (5.5.1)"]),
                dict(t="Financiar una startup: quién paga en cada fase", fig=fig_funding(),
                     cap="Las tres fases de la asignatura: quién suele financiar cada una y qué debe demostrar la startup para pasar a la siguiente.",
                     side=["Se lee de izquierda a derecha: baja la incertidumbre y crecen los importes; cada fase exige pruebas de la anterior.",
                           "«Se repite y escala» es la definición de Blank: la startup ha encontrado su modelo de negocio.",
                           "Para los inversores, la prueba es la economía unitaria: CAC, valor del ciclo de vida del cliente (LTV) y abandono (5.5.1)."]),
            ],
            how=[
                "Parte de la hipótesis más arriesgada, no del producto: «al menos el 5% de los oficinistas que visiten nuestra web reservará un plan "
                "de bowls de 12,5 €». Construye el MVP más barato que la ponga a prueba (una web de prueba con un botón de reserva), mide con métricas "
                "accionables (conversión, tasa de repetición, coste por cliente) en lugar de métricas de vanidad (descargas, «me gusta») y aprende. "
                "Las diapositivas añaden dos hábitos: entrevistar a clientes reales sin hablar de tu producto y seguir los KPI desde el primer día.",
                "Test resuelto: la versión A (botón verde) consigue 58 reservas de 2.000 visitantes = 2,9%; la versión B (botón naranja), 82 de "
                "2.000 = 4,1%. B gana el test A/B (como en el ejemplo de las diapositivas, el naranja convirtió más), pero las dos se quedan por "
                "debajo del umbral del 5%. Eso pide <b>pivotar</b>: mantener la visión (comida sana y rápida para gente ocupada) y cambiar un bloque "
                "del modelo, por ejemplo vender a empresas como beneficio para empleados en lugar de a particulares, y repetir el ciclo. Pivotar "
                "cambia el enfoque dentro de la misma visión; no es saltar a una estrategia distinta.",
                "La innovación es la segunda mitad del módulo. Según lo que cambia, es innovación de <b>producto</b> (nuevos diseños, habitual al "
                "principio de la vida de un sector), de <b>proceso</b> (mejor uso de los materiales, ciclos más cortos, habitual al final y en las "
                "estrategias de costes) o de <b>gestión</b>; según su grado, es <b>incremental</b> (pequeñas mejoras) o <b>radical</b>, también "
                "llamada disruptiva desde Christensen (cambia las prácticas de todo un sector). Y a «¿qué necesita una startup para tener éxito?», "
                "las diapositivas responden: una oportunidad viable, los recursos para aprovecharla y un equipo fundador comprometido y cualificado.",
            ],
            trap="Un MVP no es una versión barata del producto final: es un experimento construido para responder a una pregunta. Fija el umbral de "
                 "pivote <i>antes</i> del test; si lo eliges después de ver los datos, cualquier resultado parece un éxito.",
            more='<div class="tbl"><table><thead><tr><th>Orientación emprendedora</th><th>Qué significa</th><th>Señal en un caso</th></tr></thead><tbody>'
                 "<tr><td>Autonomía</td><td>Los equipos pueden llevar una idea hasta el final</td><td>Una unidad lanza un producto sin esperar a la central</td></tr>"
                 "<tr><td>Capacidad de innovación</td><td>La experimentación, la creatividad y la tecnología aportan valor</td><td>Peso de las ventas de productos con menos de 3 años</td></tr>"
                 "<tr><td>Proactividad</td><td>Se adelanta a la demanda del mercado</td><td>Primero en entrar en un canal nuevo</td></tr>"
                 "<tr><td>Agresividad competitiva</td><td>Esfuerzo intenso por superar a los rivales</td><td>Guerra de precios, publicidad comparativa</td></tr>"
                 "<tr><td>Asunción de riesgos</td><td>Asume riesgos realistas sin certeza plena</td><td>Invierte antes de que la demanda esté probada</td></tr>"
                 "</tbody></table></div>"
                 '<div class="tbl"><table><thead><tr><th>Fase</th><th>Financiación típica</th></tr></thead><tbody>'
                 "<tr><td>Idea y primeras pruebas</td><td>Fundadores, amigos y familia; micromecenazgo (crowdfunding)</td></tr>"
                 "<tr><td>Presemilla, semilla y fase inicial</td><td>Inversores ángel (business angels), aceleradoras e incubadoras, ayudas públicas, bancos</td></tr>"
                 "<tr><td>Crecimiento, escala y salida</td><td>Capital riesgo, banca comercial, una venta o una salida a bolsa</td></tr>"
                 "</tbody></table></div>",
            sm=["Hipótesis → <b>MVP</b> → medir (métricas accionables) → aprender → <b>pivotar o perseverar</b>, con el umbral fijado antes del test.",
                "Test A/B: 58 / 2.000 = 2,9% y 82 / 2.000 = 4,1%, ambos por debajo del 5% → pivotar un bloque y mantener la visión.",
                "Innovación: de producto, de proceso o de gestión; incremental o radical; la de producto al principio del ciclo de vida y la de proceso al final."],
            rule="Pon a prueba primero la hipótesis más arriesgada, con el experimento más barato que pueda demostrar que es falsa.",
        )],
    ),
    dict(
        title="Lienzo de modelo de negocio y Lean Canvas",
        lead="Nueve bloques describen cómo una empresa crea, entrega y captura valor; el Lean Canvas cambia cuatro de ellos para una startup que todavía está buscando.",
        mini=mini_bmc(),
        gl="Lienzo: valor a la derecha y eficiencia a la izquierda; el Lean Canvas incorpora problema, solución, métricas y ventaja injusta.",
        steps=[dict(
            id="u2-bmc",
            title="McDonald's en el lienzo, y una startup en el Lean Canvas",
            kp="El <b>lienzo de modelo de negocio</b> (Business Model Canvas, Osterwalder) describe un negocio en nueve bloques: segmentos de clientes, "
               "propuesta de valor, canales, relación con clientes y fuentes de ingresos (el lado del valor), y actividades clave, recursos clave, "
               "socios clave y estructura de costes (el lado de la eficiencia). El <b>Lean Canvas</b> (Maurya) mantiene cinco bloques y, para una "
               "startup, incorpora <b>problema</b>, <b>solución</b>, <b>métricas clave</b> y <b>ventaja injusta</b>.",
            fig=fig_bmc(),
            ft="McDonald's en el lienzo de modelo de negocio",
            side=["Mitad derecha: quién paga y por qué. Mitad izquierda: qué hace falta y cuánto cuesta. La propuesta de valor está en el centro.",
                  "La línea verde discontinua: los franquiciados son un socio clave y además pagan alquiler y cánones.",
                  "La cadena de valor (4.2.1) detalla el bloque de actividades; el árbol de rentabilidad (5.1.1) detalla ingresos y costes."],
            cap="El modelo de negocio de McDonald's con información pública. La mitad derecha explica por qué vienen los clientes y quién paga; la "
                "izquierda, cómo funciona el sistema y cuánto cuesta. La franquicia une las dos: los franquiciados pagan alquiler y cánones.",
            fig2=fig_lean_canvas(),
            ft2="Lean Canvas de una startup de reparto de bowls",
            side2=["Los bloques naranjas son los cuatro que sustituyen a bloques del lienzo; cada uno contiene una hipótesis con una cifra.",
                   "La métrica clave, la repetición en el mes 2, es lo primero que mide el ciclo del MVP (2.5.1)."],
            cap2="Lean Canvas de una startup ficticia. Los cuatro bloques naranjas sustituyen a socios, actividades, recursos y relación con "
                 "clientes; cada cifra es una hipótesis que hay que probar con el MVP (2.5.1).",
            figs=[
                dict(t="El cálculo: contribución, recuperación y punto muerto", fig=fig_bowl_calc(),
                     cap="Startup ficticia de bowls: qué queda de un pedido de 12,5 €, en cuánto tiempo se recupera el coste de captar un "
                         "cliente y cuántos pedidos cubren el alquiler de la cocina.",
                     side=["Cascada: parte del ticket y resta cada coste variable; lo que queda es la contribución.",
                           "Punto muerto = costes fijos / contribución unitaria, la fórmula de 5.2.1.",
                           "La recuperación del CAC es economía unitaria (5.5.1): solo se cumple si los clientes siguen pidiendo."]),
                dict(t="El lienzo de El Bulli antes y después de 2011", fig=fig_elbulli_canvas(),
                     cap="Cinco bloques cambian cuando el restaurante se convierte en una fundación de creatividad; se mantienen los recursos "
                         "clave y el valor de la creatividad primero.",
                     side=["Los bloques naranjas cambian y los grises se mantienen: en una comparación, escribe solo los bloques que difieren.",
                           "El cambio es un nuevo ajuste entre fines y estructura (2.4.1): los menús nunca cubrieron los costes.",
                           "Lo que se mantiene es el núcleo VRIO (4.3.1): el equipo creativo y la reputación."]),
            ],
            how=[
                "Rellena el lienzo de derecha a izquierda: quién es el cliente, qué tarea le resuelve la oferta, cómo le llega y quién paga cuánto; "
                "después, qué hace falta para entregarla (actividades, recursos, socios) y cuánto cuesta. McDonald's muestra por qué el lienzo es "
                "mejor que una lista de datos: cerca del 95% de sus más de 40.000 restaurantes los gestionan franquiciados, así que buena parte de "
                "sus ingresos no son ventas de hamburguesas sino alquileres y cánones que pagan los franquiciados, muchos de ellos en locales que "
                "controla McDonald's. El franquiciado es a la vez socio clave y cliente que paga a la marca.",
                "Úsalo en el examen cuando la pregunta diga «describe el modelo de negocio», «compara dos modelos de negocio» o «qué cambia si…». "
                "Escribe los bloques que difieren, no los nueve: una cadena de hamburguesas gourmet se diferencia de McDonald's en la propuesta de "
                "valor (fresco, hecho al momento, precio más alto), las actividades clave (cocinar por encargo) y los canales (menos locales, en el "
                "centro de las ciudades), y esas tres diferencias explican su ticket más alto y su servicio más lento.",
                "Para una startup, el Lean Canvas convierte cada bloque en una hipótesis con una cifra. Para la startup ficticia de bowls: un ticket "
                "de 12,5 €, con la comida al 32%, el envase al 6% y el reparto al 25% del precio, deja 12,5 × (1 − 0,63) = 4,6 € por pedido. Si "
                "captar un cliente cuesta 15 € y el cliente pide dos veces al mes, ese coste se recupera en 15 / (2 × 4,6) = 1,6 meses. La métrica "
                "clave dice qué cifra vigilar primero: aquí, la tasa de repetición en el segundo mes (la unidad 5 trata la economía unitaria).",
            ],
            trap="La propuesta de valor no es el producto («bowls»), sino la tarea que resuelve a un segmento concreto («una comida fresca en tu "
                 "mesa en 25 minutos»). Y el lienzo es una foto fija: en un caso, muestra qué bloque cambia la estrategia y cómo mueve eso los ingresos o los costes.",
            more='<div class="tbl"><table><thead><tr><th>Bloque del lienzo</th><th>Pregunta que responde</th><th>Lean Canvas</th></tr></thead><tbody>'
                 "<tr><td>Segmentos de clientes</td><td>¿Para quién creamos valor?</td><td>Igual, más los primeros usuarios (early adopters)</td></tr>"
                 "<tr><td>Propuesta de valor</td><td>¿Qué problema resolvemos, qué necesidad cubrimos?</td><td>Propuesta única de valor</td></tr>"
                 "<tr><td>Canales</td><td>¿Cómo llegamos a ellos y les entregamos la oferta?</td><td>Igual</td></tr>"
                 "<tr><td>Relación con clientes</td><td>¿Qué relación espera cada segmento?</td><td>Ventaja injusta</td></tr>"
                 "<tr><td>Fuentes de ingresos</td><td>¿Por qué pagan, cómo y cuánto?</td><td>Igual</td></tr>"
                 "<tr><td>Recursos clave</td><td>¿Qué activos necesita el modelo?</td><td>Métricas clave</td></tr>"
                 "<tr><td>Actividades clave</td><td>¿Qué debemos hacer bien?</td><td>Solución</td></tr>"
                 "<tr><td>Socios clave</td><td>¿Quién suministra o hace parte del trabajo?</td><td>Problema (los tres principales, con las alternativas de hoy)</td></tr>"
                 "<tr><td>Estructura de costes</td><td>¿Cuáles son los costes principales, fijos y variables?</td><td>Igual</td></tr>"
                 "</tbody></table></div>",
            sm=["Rellena el <b>lienzo</b> de derecha a izquierda: segmentos, propuesta de valor, canales, relación, ingresos; después actividades, recursos, socios, costes.",
                "McDonald's: cerca del 95% en franquicia, así que el alquiler y los cánones son una fuente de ingresos clave; el franquiciado es socio y cliente a la vez.",
                "<b>Lean Canvas</b>: problema, solución, métricas clave y ventaja injusta; cada bloque es una hipótesis con una cifra (4,6 € por pedido)."],
            rule="Describe el modelo de negocio bloque a bloque; en una comparación, escribe solo los bloques que difieren.",
        )],
    ),
]

EXS = [
    ("Un grupo de alimentación ficticio declara: «Nuestra misión es ser la mejor empresa de alimentación del mundo mediante la excelencia y la "
     "innovación». Fabrica platos preparados refrigerados que se venden en supermercados españoles, el 70% con la marca propia del distribuidor. "
     "Valora la misión y reformúlala.",
     "<p><b>Valoración.</b> No cumple los tres elementos: <i>qué</i> («alimentación» no es lo que hace: platos preparados refrigerados), "
     "<i>para quién</i> (no nombra al cliente; en realidad sirve a dos, los distribuidores y el consumidor final) y <i>ventaja</i> («excelencia "
     "e innovación» podría ser de cualquiera). «Ser la mejor del mundo» es una visión, y poco creíble para una empresa que vende el 70% con "
     "marcas ajenas.</p>"
     "<p><b>Reformulación.</b> Misión: «Elaboramos platos preparados frescos y saludables para hogares españoles con poco tiempo, y somos el socio "
     "más fiable de los distribuidores que los venden, con recetas que cambian cada temporada y entrega en menos de 24 horas». Visión: «Que una "
     "comida casera y saludable sea la opción más fácil un día laborable». Después, añade un objetivo SMART que la mida (p. ej., entregas a "
     "tiempo ≥ 98,5% en 2027).</p>"),
    ("Una instaladora solar ficticia vendió 4 M€ en Portugal en 2026, un 2% de cuota en un mercado que crece un 10% al año. El objetivo del "
     "consejo es «crecer mucho en Portugal». Conviértelo en un objetivo SMART para 2028 y en un OKR para el próximo trimestre.",
     "<p>Mercado 2026 = 4 / 0,02 = 200 M€; 2028 = 200 × 1,1² = 242 M€. Solo con mantener el 2% de cuota se venden 242 × 0,02 = 4,8 M€; con un 3% "
     "de cuota, <b>7,3 M€</b>.</p><p><b>SMART:</b> «Alcanzar 7,3 M€ de ventas en Portugal (3% de cuota) en diciembre de 2028, con un margen "
     "operativo de al menos el 8%». Específico (Portugal, ventas), medible (€, cuota), alcanzable (ventas +35% al año: un 10% del mercado y en "
     "torno a un 22% anual de ganancia de cuota), relevante (crecimiento fuera) y con plazo (2028).</p>"
     "<p><b>OKR:</b> Objetivo «Ser la instaladora que recomiendan los hogares de Lisboa». KR1: de 40 a 70 instalaciones al mes; KR2: de 2 a 4 "
     "electricistas asociados; KR3: valoración de clientes de 4,1 a 4,6. Si al cierre del trimestre llega a 61, 3 y 4,4: puntuaciones 21/30 = 0,7, "
     "1/2 = 0,5, 0,3/0,5 = 0,6, media <b>0,6</b>.</p>"),
    ("Una empresa textil ficticia va a cerrar una planta con 300 trabajadores en un pueblo de 12.000 habitantes. Clasifica a los grupos de "
     "interés por poder, legitimidad y urgencia y propón una acción para los clave.",
     "<ul><li><b>Trabajadores y sindicatos</b>: legitimidad y urgencia, y poder cuando pueden ir a la huelga u ocupar la planta: <b>definitivos</b>. "
     "Acción: negociar pronto (indemnizaciones, recolocación, un plan de recualificación).</li><li><b>Accionistas de control</b>: poder y "
     "legitimidad, y urgencia si la planta pierde dinero: <b>definitivos</b>. Acción: presentar el cierre con su coste y el riesgo reputacional.</li>"
     "<li><b>Gobierno regional</b>: poder (licencias, ayudas) y legitimidad: <b>dominante</b>. Acción: ofrecer un plan para reindustrializar el "
     "emplazamiento.</li><li><b>Pueblo y comercio local</b>: legitimidad y urgencia, poco poder: <b>dependientes</b>. Acción: mantenerlos "
     "informados y financiar una oficina local de empleo.</li><li><b>Activistas que bloquean la puerta</b> sin reclamación directa: poder y "
     "urgencia: <b>peligrosos</b>. Acción: seguridad, y diálogo a través de los sindicatos.</li>"
     "<li><b>Clientes</b>: legitimidad, sin urgencia si el suministro está garantizado: <b>discrecionales</b>. Acción: asegurar el suministro desde "
     "la otra planta.</li></ul>"),
    ("Un grupo ficticio tiene dos divisiones. División A: beneficio después de impuestos de 6 M€ con 40 M€ de capital. División B: 9 M€ con "
     "120 M€. El coste del capital es del 8%. ¿Qué división crea valor? ¿Cuál debe recibir los próximos 20 M€ de inversión?",
     "<p>Rentabilidad del capital: A = 6 / 40 = <b>15%</b>; B = 9 / 120 = <b>7,5%</b>.</p><p>Beneficio económico: A = 6 − 0,08 × 40 = "
     "<b>+2,8 M€</b>; B = 9 − 0,08 × 120 = <b>−0,6 M€</b>.</p><p>B tiene más beneficio contable pero destruye valor, porque rinde menos del 8% "
     "que exigen los accionistas. Los próximos 20 M€ deben ir a A si pueden invertirse con una rentabilidad superior al 8%; B necesita un plan "
     "para subir su rentabilidad (reducir capital o mejorar el margen) antes de recibir más dinero.</p>"),
    ("Una app ficticia de reserva de pistas de pádel lanza dos MVP. Jugadores: una web de prueba con 1.500 visitantes y 45 registros (umbral "
     "fijado de antemano: 4%). Clubes: 30 clubes contactados, 9 firman una carta de intención para pagar 49 € al mes (umbral: 20%). ¿Qué deben "
     "hacer los fundadores?",
     "<p>Jugadores: 45 / 1.500 = <b>3,0%</b> &lt; 4%: falla la hipótesis de que los jugadores se registrarán por su cuenta. Clubes: 9 / 30 = "
     "<b>30%</b> &gt; 20%: se cumple la hipótesis de que los clubes pagarán.</p><p><b>Pivotar</b> el segmento de clientes: mantener la visión "
     "(llenar pistas de pádel con menos fricción) pero vender a los clubes como herramienta de reservas y que los jugadores lleguen a través de "
     "sus clubes. Ingresos potenciales si el 30% se mantiene en los 400 clubes de la región: 400 × 0,3 × 49 × 12 = <b>70.600 € al año</b>; el "
     "siguiente ciclo debe comprobar si los clubes siguen pagando a los tres meses (tasa de abandono o churn).</p>"),
    ("En 2011 El Bulli dejó de servir cenas y se convirtió en una fundación dedicada a la creatividad. ¿Qué bloques de su lienzo de modelo de "
     "negocio cambian?",
     "<p><b>Propuesta de valor</b>: de un menú degustación único a conocimiento creativo (investigación, archivos, ideas compartidas con el mundo "
     "culinario). <b>Segmentos de clientes</b>: de los comensales a chefs, investigadores, empresas y público. <b>Fuentes de ingresos</b>: de los "
     "menús (que no cubrían costes) a patrocinios, alianzas, libros y exposiciones. <b>Actividades clave</b>: de cocinar el menú de una temporada "
     "a investigar, catalogar y comunicar la creatividad. <b>Estructura de costes</b>: sin costes de servicio del restaurante; en su lugar, costes "
     "de investigación y de contenidos.</p><p>Sin cambios: los recursos clave (el equipo creativo y la reputación) y el valor de la creatividad "
     "primero. El cambio es un nuevo ajuste entre fines y estructura (2.4.1).</p>"),
]
