"""Unidad 4: dentro de la empresa: DAFO, cadena de valor, VRIO, benchmarking y las matrices de cartera (M3, Inditex)."""
import math
from svg import Svg, C, wrap

N = 4
TITLE = "Dentro de la empresa: DAFO, cadena de valor, VRIO y carteras"
SHORT = "Análisis interno"

INTRO = [
    "La unidad 3 miraba fuera de la empresa; esta unidad mira dentro (análisis interno). En el examen responde a cuatro preguntas: "
    "«¿en qué es buena la empresa?», «¿dónde crea o pierde valor?», «¿qué no pueden copiar los rivales?» y, en un grupo con varios "
    "negocios, «¿adónde debe ir el dinero?». El caso del curso es <b>Inditex</b> (módulo 3): un grupo de moda multimarca cuya ventaja "
    "está en cómo encajan sus actividades, no en un activo concreto.",
    "La unidad sigue el orden de las diapositivas: el DAFO como puente entre lo externo y lo interno, la cadena de valor para encontrar "
    "el valor actividad por actividad, los recursos y capacidades sometidos a la prueba VRIO, el benchmarking frente a los mejores y las tres "
    "matrices de cartera: BCG, McKinsey/GE y Arthur D. Little.",
    "Cómo puntúa: un DAFO casi nunca es la respuesta completa; suma puntos cuando cada elemento lleva una cifra del caso y los cruces se "
    "convierten en opciones. El VRIO suma puntos cuando se analiza un recurso cada vez y se nombra el resultado. Una matriz suma puntos "
    "cuando se muestran las cifras que sitúan cada negocio y se dice adónde va la caja.",
]

KEYWORDS = [
    ("DAFO (SWOT)", "fortalezas y debilidades dentro, oportunidades y amenazas fuera; al cruzarlas salen cuatro tipos de estrategia."),
    ("Cadena de valor", "cinco actividades primarias y cuatro de apoyo; el margen es lo que pagan los compradores menos el coste de todas ellas."),
    ("Recursos y capacidades", "activos tangibles e intangibles, y la habilidad de combinarlos para obtener resultados."),
    ("VRIO / VRIN", "valioso, raro, difícil de imitar (y no sustituible) y organizado: la prueba de una ventaja sostenible."),
    ("Benchmarking", "medir un proceso frente al mejor, dentro o fuera del sector, para cerrar la brecha; no es copiar."),
    ("Cuota relativa de mercado", "nuestras ventas divididas entre las del mayor rival; por encima de 1, somos líderes."),
    ("Matriz de cartera", "un mapa de los negocios del grupo sobre un eje externo y otro interno, para decidir dónde invertir, mantener o salir."),
]

SM_BIG = dict(
    title="Qué herramienta interna responde a cada pregunta",
    sm=[
        "<b>«¿Cuál es nuestro punto de partida?»</b> → DAFO con una cifra del caso por elemento y después los cuatro cruces (4.1.1).",
        "<b>«¿Dónde creamos o perdemos valor?»</b> → cadena de valor, actividad por actividad, con costes e interrelaciones (4.2.1).",
        "<b>«¿Es sostenible la ventaja?»</b> → VRIO, un recurso cada vez, nombrando el resultado (4.3.1).",
        "<b>«¿A qué distancia estamos del mejor?»</b> → benchmarking, con la brecha en euros (4.4.1).",
        "<b>«¿Qué negocios reciben el dinero?»</b> → BCG para la caja, GE para una visión multicriterio, ADL para madurez y riesgo (4.5.1 a 4.7.1).",
    ],
    rule="Las herramientas internas explican por qué la empresa gana o pierde; las matrices deciden adónde va el dinero.",
)


# ------------------------------------------------------------------ helpers
def wedge(cx, cy, r, frac):
    """Trazado SVG de una porción de tarta que empieza a las 12 en punto, en sentido horario, de tamaño frac (0-1)."""
    a = 2 * math.pi * frac
    x2, y2 = cx + r * math.sin(a), cy - r * math.cos(a)
    large = 1 if frac > 0.5 else 0
    return "M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 %d 1 %.1f,%.1f Z" % (cx, cy, cx, cy - r, r, r, large, x2, y2)


def _d(v, dec):
    """Decimal con coma: 0.8, 2 -> '0,80'."""
    return ("%.*f" % (dec, v)).replace(".", ",")


def _g(v):
    """Como %g, con coma decimal: 3.5 -> '3,5'."""
    return ("%g" % v).replace(".", ",")


# ------------------------------------------------------------------ 4.1 DAFO
def fig_swot():
    s = Svg(640, 360, "DAFO cruzado de Inditex: fortalezas y debilidades en las filas, oportunidades y amenazas en las columnas, y las cuatro estrategias cruzadas en las celdas.")
    L, LW = 10, 170
    c1, c2, CW = 188, 414, 216
    hy, hh = 10, 82
    r1, r2, RH = 100, 220, 112
    s.box(L, hy, LW, hh, "cada celda usa su fila (dentro) para responder a su columna (fuera)", tone="none", size=10.5,
          title="DAFO cruzado", title_size=12)
    s.box(c1, hy, CW, hh, "crecimiento online, reventa y reparación, normas que premian una cadena de suministro trazable",
          tone="green", title="Oportunidades", size=10.5, title_size=11.5)
    s.box(c2, hy, CW, hh, "rivales online ultrarrápidos (Shein), normas de la UE sobre residuos textiles y diseño, costes de flete y algodón",
          tone="red", title="Amenazas", size=10.5, title_size=11.5)
    s.box(L, r1, LW, RH, "del diseño a la tienda en semanas, producción cerca de España, las mejores ubicaciones más online, caja neta",
          tone="blue", title="Fortalezas", size=10.5, title_size=11.5)
    s.box(L, r2, LW, RH, "dependencia de Zara, mayor coste laboral cerca de España, imagen de moda rápida frente a sostenibilidad",
          tone="orange", title="Debilidades", size=10.5, title_size=11.5)
    cells = [
        (c1, r1, "FO: ofensiva", "Usar la cadena rápida y controlada para escalar el online y la reventa (Zara Pre-Owned) con poco riesgo de stock.", "green"),
        (c2, r1, "FA: defensiva", "Responder a los rivales ultrarrápidos con velocidad, calidad y una cadena trazable que ellos no pueden mostrar.", "blue"),
        (c1, r2, "DO: reorientación", "Hacer crecer las otras marcas online y fuera de España para que el grupo dependa menos de Zara.", "orange"),
        (c2, r2, "DA: supervivencia", "Reducir residuos y aumentar las fibras recicladas antes de que las normas de la UE conviertan el problema de imagen en un coste.", "red"),
    ]
    for x, y, t, b, c in cells:
        s.rect(x, y, CW, RH, fill="white", stroke=c, sw=1.4)
        s.rect(x, y, 6, RH, fill=c, stroke=c, rx=3)
        s.box(x + 6, y, CW - 6, RH, b, tone="none", title=t, size=10.5, title_size=11, color="fg")
    s.text(320, 350, "Filas: lo que la empresa controla (dentro); columnas: lo que no controla (fuera)", size=10.5, color="muted", italic=True)
    return s.render()


def mini_swot():
    s = Svg(200, 110, "DAFO cruzado en pequeño: filas F y D, columnas O y A, y las cuatro posturas atacar, defender, reorientar y sobrevivir.")
    s.box(66, 4, 62, 20, "O", tone="green", size=10, bold=True, rx=5, pad=2)
    s.box(134, 4, 62, 20, "A", tone="red", size=10, bold=True, rx=5, pad=2)
    s.box(4, 30, 54, 36, "F", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(4, 70, 54, 36, "D", tone="orange", size=10, bold=True, rx=5, pad=2)
    for (x, y, t) in [(66, 30, "atacar"), (134, 30, "defender"), (66, 70, "reorientar"), (134, 70, "sobrevivir")]:
        s.box(x, y, 62, 36, t, tone="white", size=9.5, rx=5, pad=2)
    s.arrow(59, 48, 65, 48, color="fg", sw=1.1)
    s.arrow(97, 24, 97, 29, color="fg", sw=1.1)
    return s.render()


# ------------------------------------------------------------------ 4.2 cadena de valor
def fig_value_chain():
    s = Svg(640, 410, "Cadena de valor de Porter para Inditex: cuatro actividades de apoyo arriba, cinco actividades primarias como flechas debajo, el margen a la derecha y una interrelación de las tiendas a la producción.")
    X0, X1 = 10, 540
    sup = [
        ("Infraestructura de la empresa", "sede en Arteixo: planificación, finanzas y TI que enlaza tiendas"),
        ("Gestión de recursos humanos", "encargados de tienda que deciden pedidos; diseño propio"),
        ("Desarrollo tecnológico", "estudios de diseño, etiquetas RFID, plataforma online"),
        ("Aprovisionamiento", "compra central de tejidos; proveedores cerca de España"),
    ]
    s.text(X0, 18, "Actividades de apoyo", size=11, bold=True, color="blue", anchor="start")
    for i, (t, note) in enumerate(sup):
        y = 26 + i * 36
        s.rect(X0, y, X1 - X0, 32, fill="blue_s", stroke="blue", rx=4)
        s.text(X0 + 8, y + 20, t, size=10.5, bold=True, anchor="start")
        s.text(X0 + 190, y + 20, note, size=10, anchor="start")
    prim = [
        ("Logística interna", "tejidos y fornituras a fábricas propias y cercanas"),
        ("Operaciones", "lotes pequeños, buena parte fabricada cerca de España"),
        ("Logística externa", "centros logísticos en España; tiendas repuestas dos veces por semana"),
        ("Marketing y ventas", "tiendas en las mejores calles y online; poca publicidad"),
        ("Servicio", "devoluciones en tienda u online; información para diseño"),
    ]
    py, ph = 194, 120
    s.text(X0, py - 6, "Actividades primarias", size=11, bold=True, color="orange", anchor="start")
    w = (X1 - X0) / 5
    for i, (t, note) in enumerate(prim):
        x = X0 + i * w
        notch = 0 if i == 0 else 10
        pts = [(x, py), (x + w - 2, py), (x + w + 8, py + ph / 2), (x + w - 2, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        if i == 4:
            pts = [(x, py), (x + w, py), (x + w, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        s.polygon(pts, fill="orange_s", stroke="orange", sw=1.2)
        tx = x + w / 2 + 2
        lines = wrap(t, w - 26, 10.5, True)
        yy = py + 18
        for ln in lines:
            s.text(tx, yy, ln, size=10.5, bold=True)
            yy += 13
        yy += 5
        for ln in wrap(note, w - 28, 9.5):
            s.text(tx, yy, ln, size=9.5)
            yy += 12
    s.polygon([(546, 26), (590, 26), (632, 170), (590, py + ph), (546, py + ph)], fill="green_s", stroke="green", sw=1.4)
    s.text(584, 174, "Margen", size=12, bold=True, color="green")
    mx = X0 + 3 * w + w / 2 + 2
    ox = X0 + 1 * w + w / 2 + 2
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (mx, py + ph + 1, mx, py + ph + 16, ox, py + ph + 16, ox, py + ph + 1),
           color="blue", sw=1.5, dash="5 3", head="end")
    s.text((mx + ox) / 2, py + ph + 34, "interrelación: lo que se vende en tienda se diseña, se fabrica cerca y se envía en semanas", size=10.5, color="blue", bold=True)
    s.text(X0, 384, "Tu marco:", size=10.5, color="muted", anchor="start", bold=True)
    for i, t in enumerate(["Demanda", "Aprovisionamiento", "Producción (OEE)", "Distribución"]):
        bx = 92 + i * 136
        s.box(bx, 370, 116, 28, t, tone="grey", size=10.5)
        if i:
            s.arrow(bx - 19, 384, bx - 1, 384, color="muted", sw=1.3)
    return s.render()


def mini_value_chain():
    s = Svg(200, 110, "Cadena de valor en pequeño: una franja de apoyo arriba, cinco flechas primarias, una resaltada, y la punta del margen.")
    s.rect(6, 14, 142, 18, fill="blue_s", stroke="blue", rx=3)
    s.text(77, 27, "apoyo × 4", size=9.5, color="blue", bold=True)
    labs = ["Ent", "Ope", "Sal", "MyV", "Serv"]
    w = 28
    for i, t in enumerate(labs):
        x = 6 + i * w
        hl = i == 2
        f, st = ("orange", "orange") if hl else ("orange_s", "orange")
        pts = [(x, 38), (x + w - 3, 38), (x + w + 3, 56), (x + w - 3, 74), (x, 74), (x + (0 if i == 0 else 6), 56)]
        s.polygon(pts, fill=f, stroke=st, sw=1)
        s.text(x + w / 2 + 2, 60, t, size=9, color="white" if hl else "fg", bold=hl)
    s.polygon([(154, 14), (168, 14), (196, 44), (168, 74), (154, 74)], fill="green_s", stroke="green", sw=1.2)
    s.text(171, 48, "margen", size=9, color="green", bold=True)
    s.text(100, 96, "coste frente a valor, actividad a actividad", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ 4.3 VRIO
def fig_vrio():
    s = Svg(640, 404, "Escalera VRIO: cuatro preguntas en orden (valioso, raro, difícil de imitar, organización); cada «no» lleva a un resultado con un ejemplo de distribución de moda; cuatro «sí» dan una ventaja sostenible.")
    QX, QW = 20, 196
    OX, OW = 262, 178
    EX, EW = 454, 176
    s.box(QX, 20, QW, 34, "Recurso o capacidad", tone="grey", size=11.5, bold=True)
    s.text(OX + OW / 2, 44, "Resultado si «no»", size=11, color="muted", bold=True)
    s.text(EX + EW / 2, 44, "Ejemplo (distribución de moda)", size=11, color="muted", bold=True)
    qs = [
        ("¿Valioso?", "reduce costes o sube lo que paga el cliente"),
        ("¿Raro (singular)?", "pocos rivales lo tienen"),
        ("¿Difícil de imitar?", "y difícil de sustituir: la N de VRIN"),
        ("¿Organización?", "procesos e incentivos para explotarlo"),
    ]
    outs = [
        ("Desventaja competitiva", "un coste sin valor", "red"),
        ("Paridad competitiva", "necesaria para jugar, no para ganar", "grey"),
        ("Ventaja temporal", "hasta que los rivales la copian", "orange"),
        ("Ventaja no explotada", "valor que la empresa no captura", "purple"),
    ]
    exs = [
        "Un almacén central lleno de stock de rotación lenta",
        "Etiquetas RFID, tienda online: todas las grandes cadenas las tienen",
        "Un diseño de éxito: los rivales lo copian en semanas",
        "Datos de venta en tienda que nunca llegan a los diseñadores",
    ]
    prev = 54
    for i in range(4):
        y = 76 + i * 70
        s.arrow(QX + QW / 2, prev + 1, QX + QW / 2, y - 1, color="green", sw=1.4)
        if i:
            s.text(QX + QW / 2 - 6, y - 6, "sí", size=10, color="green", bold=True, anchor="end")
        s.box(QX, y, QW, 50, qs[i][1], title=qs[i][0], tone="blue", size=10, title_size=11)
        s.arrow(QX + QW + 1, y + 25, OX - 1, y + 25, color="red", sw=1.4)
        s.text((QX + QW + OX) / 2, y + 19, "no", size=10, color="red", bold=True)
        s.box(OX, y, OW, 50, outs[i][1], title=outs[i][0], tone=outs[i][2], size=10, title_size=11)
        s.line(OX + OW + 1, y + 25, EX - 1, y + 25, color="line", sw=1.1)
        s.box(EX, y, EW, 50, exs[i], tone="white", size=10.5)
        prev = y + 50
    s.arrow(QX + QW / 2, prev + 1, QX + QW / 2, 353, color="green", sw=1.4)
    s.text(QX + QW / 2 - 6, 348, "sí a las cuatro", size=10, color="green", bold=True, anchor="end")
    s.box(QX, 354, 610, 42, "**Ventaja sostenible.** El sistema de respuesta rápida de Inditex: diseño, producción cercana, "
          "centros logísticos y tiendas que piden dos veces por semana, coordinados durante décadas.", tone="green", size=10.5)
    return s.render()


def fig2_vrio():
    s = Svg(640, 262, "Los recursos tangibles e intangibles se combinan en una capacidad; cuatro fuentes de inimitabilidad hacen que la ventaja dure.")
    s.box(10, 20, 190, 106, "físicos (fábricas, tiendas), financieros (caja, capacidad de endeudamiento), tecnológicos (patentes), organizativos (planificación y control)",
          title="Recursos tangibles", tone="grey", size=10.5, title_size=11)
    s.box(10, 140, 190, 106, "humanos (saber hacer, confianza, trabajo en equipo), de innovación (ideas, capacidad de diseño), de reputación (marca, fiabilidad)",
          title="Recursos intangibles", tone="grey", size=10.5, title_size=11)
    s.box(250, 70, 150, 126, "la habilidad de combinar recursos: p. ej., llevar un diseño nuevo a todas las tiendas en pocas semanas",
          title="Capacidades", tone="solid_blue", size=10.5, title_size=11.5)
    s.arrow(201, 98, 249, 98, color="blue", sw=1.4)
    s.arrow(201, 170, 249, 170, color="blue", sw=1.4)
    s.text(225, 137, "combina", size=10, color="blue", bold=True)
    s.text(529, 16, "Fuentes de inimitabilidad", size=11, bold=True, color="green")
    srcs = [
        ("Singularidad física", "la mejor esquina de una calle comercial"),
        ("Dependencia de la trayectoria", "una red de proveedores construida durante décadas"),
        ("Ambigüedad causal", "los rivales no saben qué pieza hace que funcione"),
        ("Complejidad social", "confianza entre diseñadores, talleres y tiendas"),
    ]
    for i, (t, b) in enumerate(srcs):
        y = 26 + i * 58
        s.box(428, y, 202, 52, b, title=t, tone="green", size=10, title_size=10.5)
        s.path("M401,133 L414,133 L414,%d L427,%d" % (y + 26, y + 26), color="green", sw=1.2, head="end")
    return s.render()


def mini_vrio():
    s = Svg(200, 110, "Cuatro círculos V, R, I y O marcados en cadena que acaba en un círculo verde de ventaja sostenible.")
    labs = [("V", "valioso"), ("R", "raro"), ("I", "¿copia?"), ("O", "organizado")]
    for i, (l, d) in enumerate(labs):
        x = [18, 58, 98, 142][i]
        s.circle(x, 40, 14, tone="blue", text=l, size=11, bold=True)
        s.text(x, 68, d, size=9, color="muted")
        if i:
            s.arrow(x - 25, 40, x - 15, 40, color="fg", sw=1.1)
    s.arrow(157, 40, 166, 40, color="fg", sw=1.1)
    s.circle(182, 40, 15, tone="solid_green", text="✓", size=12, bold=True)
    s.text(100, 98, "el primer «no» da el resultado", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.4 benchmarking
def fig_benchmarking():
    s = Svg(640, 330, "Benchmarking: cinco pasos a la izquierda; a la derecha, una cadena ficticia frente a la mejor de su grupo en cuatro KPI, y la brecha de ventas a precio completo valorada en 48 millones de euros.")
    s.text(105, 18, "Cinco pasos", size=11.5, bold=True)
    steps = ["1. Elegir el proceso y su KPI", "2. Encontrar al mejor: rival, unidad propia u otro sector",
             "3. Medir la brecha, en € si es posible", "4. Entender cómo lo consigue", "5. Adaptar a la propia cadena, fijar objetivos, seguir"]
    for i, t in enumerate(steps):
        y = 28 + i * 58
        s.box(10, y, 190, 44, t, tone="blue" if i != 2 else "solid_blue", size=10.5)
        if i < 4:
            s.arrow(105, y + 45, 105, y + 57, color="fg", sw=1.3)
    s.path("M201,290 L216,290 L216,50 L201,50", color="muted", sw=1.2, dash="4 3", head="end")
    s.vtext(226, 170, "repetir", size=10, color="muted", bold=False)
    X = 246
    s.text(X, 18, "Moda Norte frente a la mejor cadena de su grupo (datos ficticios)", size=11, bold=True, anchor="start")
    kpis = [
        ("Plazo del diseño a la tienda (semanas, menos es mejor)", 20, 4, "16 semanas más lenta"),
        ("Ventas a precio completo (%)", 60, 80, "−20 puntos"),
        ("Rotaciones de stock al año", 3, 6, "la mitad de rápida"),
        ("Peso de la venta online (%)", 8, 25, "−17 puntos"),
    ]
    for i, (lab, us, best, gap) in enumerate(kpis):
        y = 32 + i * 50
        s.text(X, y + 9, lab, size=10.5, bold=True, anchor="start")
        m = max(us, best)
        for j, (v, c) in enumerate([(us, "orange"), (best, "blue")]):
            bw = 210 * v / m
            yy = y + 16 + j * 14
            s.rect(X, yy, bw, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + bw + 5, yy + 9.5, "%g" % v, size=10, anchor="start", bold=True)
        s.text(630, y + 33, gap, size=10.5, color="red", bold=True, anchor="end")
    s.legend(X, 240, [("orange", "Moda Norte"), ("blue", "la mejor de su grupo")], size=10)
    s.box(X, 254, 384, 64, "**Valorar la brecha.** 600 M€ de valor de catálogo: 600 × (0,6 + 0,4 × 0,6) = 504 M€ de ingresos; con un 80% a precio "
          "completo, 600 × (0,8 + 0,2 × 0,6) = 552 M€. La brecha es de **48 M€ al año**, casi todo margen.", tone="orange", size=10.5)
    return s.render()


def mini_benchmarking():
    s = Svg(200, 110, "Una regla con dos marcas, nosotros y el mejor, y la brecha entre ambas.")
    s.line(12, 58, 188, 58, color="muted", sw=1.4)
    for i in range(9):
        x = 12 + i * 22
        s.line(x, 54, x, 62, color="muted", sw=1)
    s.circle(56, 58, 7, tone="solid_orange")
    s.circle(166, 58, 7, tone="solid_blue")
    s.text(56, 44, "nosotros", size=10, color="orange", bold=True)
    s.text(166, 44, "el mejor", size=10, color="blue", bold=True)
    s.arrow(66, 26, 156, 26, color="red", head="both", sw=1.3)
    s.text(111, 20, "brecha en €", size=9.5, color="red", bold=True)
    s.text(100, 86, "medir → aprender → adaptar", size=10, color="fg", bold=True)
    s.text(100, 101, "no copiar", size=9.5, color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ 4.5 BCG
BCG = [  # nombre, ventas, crecimiento del mercado %, mayor rival (o segundo si lideramos), cuota relativa impresa, posición de la etiqueta
    ("Café", 120, 4, 60, "2,0", "r"),
    ("Vegetales", 45, 14, 30, "1,5", "l"),
    ("Energéticas", 20, 16, 60, "0,33", "t"),
    ("Té frío", 30, 11, 40, "0,75", "r"),
    ("Sopas", 15, 1, 50, "0,3", "l"),
]


def fig_bcg():
    s = Svg(640, 346, "Matriz BCG del grupo ficticio Grupo Alba: cinco negocios situados por cuota relativa de mercado (escala logarítmica) y crecimiento del mercado, círculos según ventas, y la caja que va de la vaca lechera a la estrella y a un dilema.")
    X0, Y0, Y1 = 80, 300, 40

    def bx(r):
        return X0 + (2 - math.log2(r)) * 80

    def by(g):
        return Y0 - g * 13

    # los tintes de los cuadrantes son zonas de fondo, dibujadas como trazados: las flechas de caja deben cruzarlos
    quads = [(X0, Y1, "blue_s"), (240, Y1, "orange_s"), (X0, 170, "green_s"), (240, 170, "red_s")]
    for x, y, f in quads:
        s.path("M%d,%d h160 v130 h-160 Z" % (x, y), color="white", fill=f, sw=2)
    s.text(86, 56, "Estrellas", size=10.5, bold=True, color="blue", anchor="start")
    s.text(394, 56, "Dilemas", size=10.5, bold=True, color="orange", anchor="end")
    s.text(86, 293, "Vacas lecheras", size=10.5, bold=True, color="green", anchor="start")
    s.text(394, 186, "Perros", size=10.5, bold=True, color="red", anchor="end")
    s.line(240, Y1, 240, Y0, color="muted", sw=1.2, dash="5 3")
    s.line(X0, 170, 400, 170, color="muted", sw=1.2, dash="5 3")
    s.line(X0, Y0, 400, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for r, t in [(4, "4"), (2, "2"), (1, "1"), (0.5, "0,5"), (0.25, "0,25")]:
        s.text(bx(r), Y0 + 14, t, size=10, color="muted")
    for g in (0, 5, 10, 15, 20):
        s.text(X0 - 6, by(g) + 4, "%d%%" % g, size=10, color="muted", anchor="end")
    s.text(240, Y0 + 32, "Cuota relativa de mercado (escala log.): alta ← 1 → baja", size=10.5, bold=True)
    s.vtext(30, 170, "Crecimiento del mercado (% anual)", size=10.5)
    pos = {}
    tones = {"Café": "green", "Vegetales": "blue", "Energéticas": "orange", "Té frío": "orange", "Sopas": "red"}
    for name, sales, g, rival, rs, side in BCG:
        cx, cy, rad = bx(sales / rival), by(g), 2.0 * math.sqrt(sales)
        pos[name] = (cx, cy, rad)
        tone = tones[name]
        s.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="0.8" stroke="%s" stroke-width="1"/>' % (cx, cy, rad, C[tone], C[tone]))
        lab = "%s %d M€" % (name, sales)
        if name == "Café":  # dos líneas, para que la etiqueta quede a la izquierda de la línea de corte de la cuota
            s.text(cx + rad + 5, cy - 2, "Café\n120 M€", size=10, anchor="start", bold=True)
        elif side == "r":
            s.text(cx + rad + 4, cy + 4, lab, size=10, anchor="start", bold=True)
        elif side == "l":
            s.text(cx - rad - 4, cy + 4, lab, size=10, anchor="end", bold=True)
        else:
            s.text(cx + rad, cy - rad - 6, lab, size=10, anchor="end", bold=True)
    cx, cy, rr = pos["Café"]
    px, py_, pr = pos["Vegetales"]
    ex, ey, er = pos["Energéticas"]
    # café -> vegetales: recta hacia arriba hasta la base de la estrella
    sx, sy = cx + 6, cy - math.sqrt(rr ** 2 - 36)
    tx, ty = px - 2, py_ + math.sqrt(pr ** 2 - 4) + 1
    s.arrow(sx, sy - 1, tx, ty, color="green", sw=1.6, dash="5 3")
    # café -> energéticas: arco por encima de la estrella, último tramo recto hacia el lado izquierdo del círculo
    ax, ay = cx + rr * 0.75, cy - rr * 0.66
    s.path("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f" % (ax, ay - 1, 262, 60, ex - er - 22, ey, ex - er - 1, ey),
           color="green", sw=1.6, dash="5 3", head="end")
    s.text(cx + 2, cy - 48, "caja", size=10, color="green", bold=True, anchor="end")
    # panel derecho
    RX = 424
    s.text(RX, 34, "Cómo se sitúa cada círculo", size=11.5, bold=True, anchor="start")
    s.text(RX, 52, "cuota relativa = ventas / mayor rival", size=10, anchor="start")
    s.text(RX, 66, "crecimiento = el del mercado, anual", size=10, anchor="start")
    s.text(RX, 80, "área del círculo = ventas propias", size=10, anchor="start")
    hy = 102
    for x, t, a in [(RX, "Negocio", "start"), (520, "Ventas", "middle"), (556, "Rival", "middle"), (592, "CR", "middle"), (624, "g", "middle")]:
        s.text(x, hy, t, size=10, bold=True, color="muted", anchor=a)
    s.line(RX, hy + 5, 636, hy + 5, color="line")
    for i, (name, sales, g, rival, rs, _) in enumerate(BCG):
        y = hy + 22 + i * 19
        s.text(RX, y, name, size=10, anchor="start")
        s.text(520, y, "%d" % sales, size=10)
        s.text(556, y, "%d" % rival, size=10)
        s.text(592, y, rs, size=10, bold=True)
        s.text(624, y, "%d%%" % g, size=10)
    s.text(RX, 222, "Si lideramos, rival = el segundo mayor.", size=9.5, color="muted", italic=True, anchor="start")
    s.box(RX, 236, 208, 74, "La caja del café financia las vegetales (estrella) y un dilema, las energéticas. El té frío no recibe dinero nuevo; sopas: cosechar o vender.",
          tone="green", size=10.5)
    return s.render()


def mini_bcg():
    s = Svg(200, 110, "Matriz BCG en pequeño: estrella, dilema, vaca lechera y perro, con una flecha de caja de la vaca al dilema.")
    q = [(34, 4, "★ Estrella", "blue"), (118, 4, "? Dilema", "orange"), (34, 54, "€ Vaca", "green"), (118, 54, "✕ Perro", "red")]
    for x, y, t, c in q:
        s.box(x, y, 74, 38, t, tone=c, size=10, bold=True, rx=5, pad=2)
    s.path("M98,53 L98,48 L150,48 L150,43", color="green", sw=1.4, dash="3 2", head="end")
    s.vtext(16, 48, "crecimiento", size=9.5, color="muted")
    s.text(113, 106, "← cuota relativa", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 4.6 McKinsey / GE
GE = [  # nombre, puntuación de posición competitiva, puntuación de atractivo, tamaño del mercado M€, nuestra cuota
    ("Café", 4.2, 2.9, 600, 0.20, "t"),
    ("Vegetales", 3.9, 4.1, 300, 0.15, "r"),
    ("Energéticas", 1.95, 3.85, 400, 0.05, "tr"),
    ("Té frío", 2.8, 2.2, 250, 0.12, "l"),
    ("Sopas", 2.1, 1.7, 150, 0.10, "r"),
]


def fig_ge():
    s = Svg(640, 366, "Matriz McKinsey/GE del Grupo Alba: nueve celdas coloreadas en tres zonas, círculos según el tamaño del mercado con una porción para nuestra cuota, y la puntuación ponderada de las bebidas energéticas.")
    X0, Y0, CWD, CHT = 80, 30, 100, 90
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    for r in range(3):
        for c in range(3):
            s.rect(X0 + c * CWD, Y0 + r * CHT, CWD, CHT, fill=zt[r + c], stroke="white", rx=0, sw=2)
    for i, t in enumerate(["Alto", "Medio", "Bajo"]):
        s.text(X0 - 6, Y0 + i * CHT + CHT / 2 + 4, t, size=10.5, color="muted", anchor="end")
    for i, t in enumerate(["Fuerte", "Media", "Débil"]):
        s.text(X0 + i * CWD + CWD / 2, Y0 + 3 * CHT + 16, t, size=10.5, color="muted")
    s.text(X0 + 150, Y0 + 3 * CHT + 36, "Posición competitiva", size=10.5, bold=True)
    s.vtext(22, Y0 + 135, "Atractivo de la industria", size=10.5)

    def gx(p):
        return X0 + (5 - p) / 4 * 300

    def gy(a):
        return Y0 + (5 - a) / 4 * 270

    for name, p, a, m, sh, side in GE:
        cx, cy, rad = gx(p), gy(a), 1.05 * math.sqrt(m)
        s.circle(cx, cy, rad, fill="white", stroke=C["blue"], sw=1.4)
        s.path(wedge(cx, cy, rad, sh), color="blue", fill="blue", sw=1)
        lab = name
        if side == "t":  # encima del círculo, dentro de su propia celda
            s.text(cx, cy - rad - 8, lab, size=10, bold=True)
        elif side == "tr":
            s.text(X0 + 2 * CWD + 4, cy - rad - 8, lab, size=10, anchor="start", bold=True)
        elif side == "r":
            s.text(cx + rad + 4, cy + 4, lab, size=10, anchor="start", bold=True)
        else:
            s.text(cx - rad - 4, cy + 4, lab, size=10, anchor="end", bold=True)
    s.legend(X0, 358, [("green", "invertir y crecer"), ("orange", "selectiva"), ("red", "cosechar o desinvertir")], size=10)
    # panel de puntuación
    RX = 404
    s.text(RX, 22, "Energéticas: peso × nota de 1 a 5", size=11, bold=True, anchor="start")
    s.text(RX, 42, "Atractivo de la industria", size=10.5, bold=True, color="blue", anchor="start")
    rows_a = [("Tamaño del mercado", "0,20 × 4", "0,80"), ("Crecimiento del mercado", "0,30 × 5", "1,50"), ("Márgenes", "0,20 × 4", "0,80"),
              ("Rivalidad (5 = suave)", "0,15 × 2", "0,30"), ("Barreras de entrada", "0,15 × 3", "0,45")]
    y = 58
    for f, w, v in rows_a:
        s.text(RX, y, f, size=10, anchor="start")
        s.text(580, y, w, size=10, anchor="end", color="muted")
        s.text(630, y, v, size=10, anchor="end")
        y += 15
    s.line(RX, y - 9, 630, y - 9, color="line")
    s.text(RX, y + 4, "Total 3,85 → alto", size=10.5, bold=True, color="blue", anchor="start")
    y += 30
    s.text(RX, y, "Posición competitiva", size=10.5, bold=True, color="orange", anchor="start")
    y += 16
    rows_p = [("Cuota relativa", "0,30 × 1", "0,30"), ("Marca", "0,25 × 2", "0,50"), ("Distribución", "0,25 × 3", "0,75"),
              ("Posición en costes", "0,20 × 2", "0,40")]
    for f, w, v in rows_p:
        s.text(RX, y, f, size=10, anchor="start")
        s.text(580, y, w, size=10, anchor="end", color="muted")
        s.text(630, y, v, size=10, anchor="end")
        y += 15
    s.line(RX, y - 9, 630, y - 9, color="line")
    s.text(RX, y + 4, "Total 1,95 → débil", size=10.5, bold=True, color="orange", anchor="start")
    s.box(RX, y + 16, 226, 44, "Alto × débil: invertir de forma selectiva (un socio, un nicho) o salir", tone="orange", size=10.5)
    s.text(RX, y + 76, "círculo = mercado; porción = nuestra cuota", size=9.5, color="muted", italic=True, anchor="start")
    return s.render()


def mini_ge():
    s = Svg(200, 110, "Matriz de tres por tres en pequeño, coloreada en verde, ámbar y rojo por diagonales, con las tres estrategias.")
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    zs = {0: "green", 1: "green", 2: "orange", 3: "red", 4: "red"}
    for r in range(3):
        for c in range(3):
            s.rect(28 + c * 30, 6 + r * 30, 28, 28, fill=zt[r + c], stroke=zs[r + c], rx=3, sw=1)
    s.vtext(16, 50, "atractivo", size=9, color="muted")
    s.text(72, 106, "posición", size=9, color="muted")
    for i, (c, t) in enumerate([("green", "invertir"), ("orange", "selectiva"), ("red", "cosechar")]):
        y = 22 + i * 30
        s.rect(122, y - 9, 11, 11, fill=c + "_s", stroke=c, rx=2)
        s.text(138, y, t, size=9.5, anchor="start", color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.7 ADL
ZONES = [  # filas: dominante, fuerte, favorable, débil, marginal; columnas: nuevo, crecimiento, madurez, declive
    [1, 1, 1, 1],
    [1, 1, 1, 2],
    [1, 1, 2, 2],
    [2, 2, 2, 3],
    [2, 3, 3, 3],
]


def fig_adl():
    s = Svg(640, 352, "Matriz de Arthur D. Little: madurez del sector en cuatro etapas frente a cinco posiciones competitivas, celdas coloreadas por zona, con los negocios del Grupo Alba situados y las estrategias de cada zona a la derecha.")
    X0, Y0, CW, CH = 120, 44, 80, 50
    fills = {1: "green_s", 2: "orange_s", 3: "red_s"}
    for r in range(5):
        for c in range(4):
            s.rect(X0 + c * CW, Y0 + r * CH, CW, CH, fill=fills[ZONES[r][c]], stroke="white", rx=0, sw=2)
    rows = ["Dominante", "Fuerte", "Favorable", "Débil", "Marginal"]
    for i, t in enumerate(rows):
        y = Y0 + i * CH + CH / 2
        s.text(X0 - 6, y + 4, t, size=10.5, anchor="end")
    cols = ["Nuevo", "Crecimiento", "Madurez", "Declive"]
    for i, t in enumerate(cols):
        x = X0 + i * CW + CW / 2
        s.text(x, Y0 + 5 * CH + 18, t, size=10.5)
    s.text(X0 + 160, Y0 + 5 * CH + 48, "Madurez del sector", size=10.5, bold=True)
    s.vtext(26, Y0 + 125, "Posición competitiva", size=10.5)
    s.arrow(X0 + 4 * CW, 26, X0, 26, color="green", sw=1.4)
    s.text(X0 + 160, 18, "el riesgo sectorial aumenta", size=10, color="green", bold=True)
    s.arrow(X0 + 4 * CW + 12, Y0, X0 + 4 * CW + 12, Y0 + 5 * CH, color="green", sw=1.4)
    s.vtext(X0 + 4 * CW + 24, Y0 + 125, "el riesgo competitivo aumenta", size=10, color="green")
    s.text(X0 + CW / 2, Y0 + CH / 2 + 4, "Zona I", size=11, bold=True, color="green")
    s.text(X0 + 2.5 * CW, Y0 + 3 * CH + CH / 2 + 4, "Zona II", size=11, bold=True, color="orange")
    s.text(X0 + 2.5 * CW, Y0 + 4 * CH + CH / 2 + 4, "Zona III", size=11, bold=True, color="red")
    biz = [("Café", 2, 1, 120, 22), ("Vegetales", 1, 1, 45, 12), ("Energéticas", 1, 3, 20, 12), ("Té frío", 2, 2, 30, 22), ("Sopas", 3, 4, 15, 22)]
    for name, c, r, sales, off in biz:  # desplazamiento menor en la columna 1: las etiquetas en español son más largas
        rad = 1.5 * math.sqrt(sales)
        cx = X0 + c * CW + off
        cy = Y0 + r * CH + CH / 2
        s.circle(cx, cy, rad, fill=C["blue"], stroke=C["blue"], sw=1)
        s.text(cx + rad + 3, cy + 4, name, size=10, anchor="start", bold=True)
    RX, RW = 480, 150
    zones = [("Zona I: desarrollo natural", "invertir para crecer con el mercado o mantener el liderazgo y generar caja", "green"),
             ("Zona II: desarrollo selectivo", "mejorar la posición, buscar un nicho o demostrar que el negocio es viable", "orange"),
             ("Zona III: retirada", "cosechar la caja, vender o cerrar", "red")]
    for i, (t, b, c) in enumerate(zones):
        s.box(RX, 40 + i * 86, RW, 76, b, title=t, tone=c, size=10, title_size=10.5)
    s.text(RX + RW / 2, 306, "área del círculo = ventas", size=9.5, color="muted", italic=True)
    return s.render()


def mini_adl():
    s = Svg(200, 110, "Curva del ciclo de vida del sector dividida en cuatro etapas, con tres puntos marcados zona I, II y III.")
    s.path("M8,84 C40,82 52,30 90,24 C122,20 140,26 160,40 C172,48 182,58 192,66", color="blue", sw=2)
    for x in (50, 100, 150):
        s.line(x, 14, x, 88, color="line", dash="3 3")
    for x, t in [(29, "nuevo"), (75, "crecimiento"), (125, "madurez"), (172, "declive")]:
        s.text(x, 102, t, size=9, color="muted")
    for x, y, t, tone in [(72, 40, "I", "solid_green"), (124, 26, "II", "solid_orange"), (176, 59, "III", "solid_red")]:
        s.circle(x, y, 9, tone=tone, text=t, size=9, bold=True)
    s.text(8, 12, "madurez × posición", size=9.5, color="fg", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ diapositivas de apoyo
def fig_swot_termo():
    """Apoyo de 4.1.1: el DAFO de Termoibérica con una cifra del caso por elemento y dos cruces."""
    s = Svg(640, 348, "DAFO de Termoibérica: fortalezas y debilidades a la izquierda, amenazas y oportunidades a la derecha, cada una con una cifra "
                      "del caso; en el centro el cruce FA (defender Iberia con servicio) y el cruce DO (corregir el servicio en Chile).")
    s.text(105, 18, "Dentro: lo que controla", size=10.5, bold=True, color="muted")
    s.text(320, 18, "Cruce = una estrategia", size=10.5, bold=True, color="muted")
    s.text(535, 18, "Fuera: lo que no controla", size=10.5, bold=True, color="muted")
    s.box(10, 30, 190, 120, "23% del mercado ibérico\n1.400 instaladores certificados\n9,8% de margen operativo, por encima de la media europea",
          title="Fortalezas", tone="blue", size=10, title_size=11)
    s.box(10, 170, 190, 120, "9,9% de las ventas fuera (plan: 18%)\nplazo de entrega de 12 semanas a Chile\ndecisiones centralizadas en Paterna",
          title="Debilidades", tone="orange", size=10, title_size=11)
    s.box(440, 30, 190, 120, "rivales asiáticos un 20% más baratos en Iberia\ny un 35% más baratos en México", title="Amenazas", tone="red",
          size=10, title_size=11)
    s.box(440, 170, 190, 120, "subvenciones de la UE a la rehabilitación\nnormas de eficiencia energética en Chile", title="Oportunidades",
          tone="green", size=10, title_size=11)
    s.box(236, 50, 168, 80, "defender Iberia con servicio e instalación certificada, no con precio", title="FA: defensiva", tone="white",
          size=10, title_size=11)
    s.box(236, 190, 168, 80, "repuestos en Santiago e instaladores locales certificados convierten las normas de Chile en ventas", title="DO: reorientación",
          tone="white", size=10, title_size=11)
    for y in (90, 230):
        s.arrow(201, y, 235, y, color="muted", sw=1.4)
        s.arrow(405, y, 439, y, color="muted", sw=1.4)
    s.box(10, 300, 620, 42, "**Los otros dos cruces.** FO: usar el modelo de instaladores para captar la demanda de rehabilitación subvencionada. "
                            "DA: en México, donde la presión en costes es extrema y el producto no encaja, reenfocar la gama o salir.",
          tone="grey", size=10.5)
    return s.render()


VC_COST = [("Logística interna", 40, 35), ("Operaciones", 150, 120), ("Logística externa", 60, 40), ("Marketing y ventas", 50, 50),
           ("Servicio", 10, 10), ("Actividades de apoyo", 40, 45)]


def fig_cost_gap():
    """Apoyo de 4.2.1: coste por mesa por actividad frente al rival de referencia, al mismo precio."""
    s = Svg(640, 332, "Coste por mesa por actividad de la cadena de valor de Mesa Viva y de su rival, ambos venden a 400 euros: Mesa Viva 350 frente a 300; "
                      "la brecha de 50 euros es 30 en operaciones, 20 en logística externa, 5 en logística interna y menos 5 en apoyo.")
    X, k, y0, rh = 140, 1.6, 40, 34
    s.text(10, 18, "Coste por mesa (€); ambas a 400 €", size=11, bold=True, anchor="start")
    s.legend(236, 18, [("orange", "Mesa Viva"), ("blue", "rival de referencia")], size=10)
    s.text(466, 18, "Brecha", size=10.5, bold=True, color="muted", anchor="end")
    for i, (act, us, rv) in enumerate(VC_COST):
        y = y0 + i * rh
        s.text(X - 8, y + 15, act, size=10.5, bold=True, anchor="end")
        for j, (v, c) in enumerate([(us, "orange"), (rv, "blue")]):
            yy = y + 2 + j * 13
            s.rect(X, yy, k * v, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + k * v + 5, yy + 9.5, "%d" % v, size=10, bold=True, anchor="start")
        g = us - rv
        s.text(466, y + 16, ("+%d €" % g) if g > 0 else ("−%d €" % -g if g < 0 else "0"), size=11, bold=True,
               color="red" if g > 0 else ("green" if g < 0 else "muted"), anchor="end")
    s.line(X, y0 - 4, X, y0 + 6 * rh - 6, color="muted", sw=1.2)
    s.box(484, 34, 146, 202, "operaciones 30 € (60%)\nlogística externa 20 € (40%)\nlogística interna 5 €\napoyo −5 €: el rival gasta un poco más aquí",
          title="Dónde está la brecha de 50 €", tone="orange", size=10.5, title_size=11)
    s.box(10, 248, 620, 74, "Mesa Viva: 40 + 150 + 60 + 50 + 10 + 40 = 350 € → margen 400 − 350 = **50 € (12,5%)**.\nRival: 35 + 120 + 40 + 50 + 10 "
                            "+ 45 = 300 € → margen **100 € (25%)**. Hay que corregir operaciones (OEE, distribución en planta) y logística externa "
                            "(muebles desmontados, rutas), no «costes en todas partes»: cerrar ambas brechas duplica el margen.", tone="green", size=10.5)
    return s.render()


VRIO_TERMO = [
    ("Planta de Paterna", "los rivales también tienen plantas", ["y", "n", "", ""], "Paridad competitiva", "grey"),
    ("Eficiencia de la bomba de calor", "grupos japoneses y chinos pueden igualarla en pocos ciclos de producto", ["y", "y", "n", ""], "Ventaja temporal", "orange"),
    ("1.400 instaladores certificados", "creada desde 1987: confianza y un programa de puntos", ["y", "y", "y", "y"], "Ventaja sostenible (en Iberia)", "green"),
    ("Climas del Norte (11 M€)", "una red de promotores, pero el producto y las decisiones no encajan", ["y", "y", "y", "n"], "Ventaja no explotada", "purple"),
]


def fig_vrio_termo():
    """Apoyo de 4.3.1: la escalera VRIO aplicada a cuatro recursos de Termoibérica."""
    s = Svg(640, 304, "Tabla VRIO de cuatro recursos de Termoibérica: la planta de Paterna da paridad, la eficiencia del producto una ventaja temporal, "
                      "los 1.400 instaladores una ventaja sostenible en Iberia y el distribuidor mexicano una ventaja no explotada.")
    cols = [("V", 255), ("R", 305), ("I", 355), ("O", 405)]
    s.text(10, 26, "Recurso (Termoibérica)", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in cols:
        s.text(x, 26, t, size=12, bold=True, color="blue")
    s.text(535, 26, "Resultado", size=10.5, bold=True, color="muted")
    for i, (r, d, marks, out, tone) in enumerate(VRIO_TERMO):
        y = 38 + i * 60
        s.box(10, y, 220, 52, d, title=r, tone="white", size=10, title_size=10.5, align="start")
        for (t, x), m in zip(cols, marks):
            if m == "y":
                s.circle(x, y + 26, 11, tone="solid_green", text="✓", size=11, bold=True)
            elif m == "n":
                s.circle(x, y + 26, 11, tone="solid_red", text="✕", size=11, bold=True)
            else:
                s.text(x, y + 30, "–", size=12, color="line")
        s.box(440, y + 6, 190, 40, out, tone=tone, size=10.5, bold=True)
    s.text(320, 292, "Para en la primera ✕: da el resultado. Fuera de Iberia la red casi no existe (35, 22 y 0 instaladores).",
           size=10.5, color="fg")
    return s.render()


def fig_fullprice_calc():
    """Apoyo de 4.4.1: ingresos de 600 de valor de catálogo con un 60%, 70% y 80% vendido a precio completo."""
    s = Svg(640, 340, "Barras apiladas de ingresos sobre 600 millones de euros de valor de catálogo: 504 millones con un 60% a precio completo, 528 con un 70% y 552 con "
                      "un 80%; la brecha con el mejor es de 48 millones al año y el objetivo del 70% vale 24 millones.")
    base, k, bw = 292, 0.45, 84
    s.line(30, base - 600 * k, 400, base - 600 * k, color="muted", sw=1.2, dash="5 3")
    s.text(400, base - 600 * k - 6, "valor de catálogo 600 M€", size=10, color="muted", anchor="end", italic=True)
    scen = [("hoy", "60% a precio completo", 0.6, None), ("objetivo", "70% a precio completo", 0.7, "+24"), ("el mejor del grupo", "80% a precio completo", 0.8, "+48")]
    for i, (t, sub, fp, gain) in enumerate(scen):
        x = 50 + i * 120
        full, mark = 600 * fp, 600 * (1 - fp) * 0.6
        s.rect(x, base - full * k, bw, full * k, fill="blue", stroke="blue", rx=2, opacity=0.85)
        s.rect(x, base - (full + mark) * k, bw, mark * k, fill="orange", stroke="orange", rx=2, opacity=0.85)
        s.text(x + bw / 2, base - full * k / 2, "%.0f" % full, size=10.5, bold=True, color="#ffffff", valign="middle")
        s.text(x + bw / 2, base - full * k - mark * k / 2, "%.0f" % mark, size=10.5, bold=True, color="#ffffff", valign="middle")
        s.text(x + bw / 2, base - (full + mark) * k - 6, "%.0f M€" % (full + mark) + (" (%s)" % gain if gain else ""), size=10.5,
               bold=True, color="green" if gain else "fg")
        s.text(x + bw / 2, base + 14, t, size=10.5, bold=True)
        s.text(x + bw / 2, base + 27, sub, size=10, color="muted")
    s.line(30, base, 400, base, color="muted")
    s.legend(30, 334, [("blue", "vendido a precio completo"), ("orange", "vendido con un 40% de descuento")], size=10)
    s.box(424, 40, 206, 132, "600 × (0,6 + 0,4 × 0,6) = **504**\n600 × (0,7 + 0,3 × 0,6) = **528**\n600 × (0,8 + 0,2 × 0,6) = **552**",
          title="Ingresos = catálogo × (cuota a precio completo + resto × 0,6)", tone="white", size=10.5, title_size=10.5)
    s.box(424, 184, 206, 116, "brecha con el mejor: 552 − 504 = **48\u00a0M€** al año. Objetivo del 70% en 2028: 528 − 504 = **24\u00a0M€** = 600 × 0,10 × 0,40",
          title="Lo que vale la brecha", tone="orange", size=10.5, title_size=11)
    return s.render()


BCG_TOOLS = [("Herramientas eléctricas", 200, 4, "200 / 150 = 1,33", "Vaca lechera", "green"),
             ("Robots de jardín", 30, 25, "30 / 20 = 1,5 (líder)", "Estrella", "blue"),
             ("Herramientas manuales", 60, 1, "60 / 180 = 0,33", "Perro", "red"),
             ("Sensores inteligentes", 10, 30, "10 / 40 = 0,25", "Dilema", "orange")]


def fig_bcg_tools():
    """Apoyo de 4.5.1: cuota relativa y casilla calculadas para cada negocio de un grupo de herramientas."""
    s = Svg(640, 300, "Tabla de cálculo de un grupo de herramientas: herramientas eléctricas con cuota relativa 1,33 y crecimiento del 4% (vaca lechera), robots de jardín 1,5 y 25% "
                      "(estrella), herramientas manuales 0,33 y 1% (perro), sensores inteligentes 0,25 y 30% (dilema); una pequeña matriz BCG muestra el resultado.")
    hy = 24
    for x, t, a in [(10, "Negocio", "start"), (152, "Ventas M€", "middle"), (214, "Crecimiento", "middle"), (256, "CR = ventas / mayor rival", "start"),
                    (392, "Casilla", "start")]:
        s.text(x, hy, t, size=10, bold=True, color="muted", anchor=a)
    s.line(10, hy + 6, 478, hy + 6, color="line")
    for i, (n, sales, g, rs, box, tone) in enumerate(BCG_TOOLS):
        y = 56 + i * 40
        s.text(10, y, n, size=10.5, bold=True, anchor="start")
        s.text(152, y, "%d" % sales, size=10.5)
        s.text(214, y, "%d%%" % g, size=10.5, bold=g > 10, color="fg")
        s.text(256, y, rs, size=10.5, anchor="start")
        s.pill(392, y - 13, box, tone=tone, size=10)
    s.text(10, 210, "Umbrales: crecimiento alto por encima del 10%; cuota relativa por encima de 1 = lideramos.", size=10, color="muted", italic=True, anchor="start")
    gx, gy, cw, ch = 492, 30, 68, 74
    cells = [("Estrella", "robots de jardín", "blue"), ("Dilema", "sensores inteligentes", "orange"), ("Vaca lechera", "herramientas eléctricas", "green"), ("Perro", "herramientas manuales", "red")]
    for j, (t, b, tone) in enumerate(cells):
        s.box(gx + (j % 2) * (cw + 4), gy + (j // 2) * (ch + 4), cw, ch, b, title=t, tone=tone, size=9.5, title_size=10, pad=4)
    s.vtext(gx - 10, gy + ch + 2, "crecimiento →", size=9.5, color="muted", bold=False)
    s.text(gx + cw + 2, gy + 2 * ch + 20, "alta ← cuota relativa → baja", size=9.5, color="muted")
    s.box(10, 226, 620, 66, "Las herramientas eléctricas son 200 / 300 = **67%** de las ventas: financian el grupo. La caja va primero a los robots de jardín, para mantener "
                            "el liderazgo mientras el mercado crece un 25%; después, a los sensores inteligentes solo si hay un camino creíble al liderazgo (un socio o una "
                            "adquisición); si no, salir. Herramientas manuales: cosechar o vender.", tone="green", size=10.5)
    return s.render()


GE_COFFEE = {"a": [("tamaño", 0.20, 4), ("crecimiento", 0.30, 2), ("márgenes", 0.20, 3), ("rivalidad", 0.15, 3), ("barreras", 0.15, 3)],
             "p": [("cuota relativa", 0.30, 5), ("marca", 0.25, 4), ("distribución", 0.25, 4), ("coste", 0.20, 3.5)]}


def fig_ge_coffee():
    """Apoyo de 4.6.1: atractivo y posición del café construidos factor a factor."""
    s = Svg(640, 300, "Dos barras apiladas en una escala de 1 a 5: el atractivo de la industria del café suma 2,9 (medio) y su posición competitiva "
                      "4,2 (fuerte); el veredicto GE es invertir de forma selectiva para mantener el liderazgo.")
    X, k = 150, 90
    rows = [("a", "Atractivo", 36, "blue", ["bajo", "medio", "alto"]), ("p", "Posición", 132, "orange", ["débil", "media", "fuerte"])]
    for key, name, y, tone, bands in rows:
        for b, (lo, hi) in zip(bands, [(0, 7 / 3), (7 / 3, 11 / 3), (11 / 3, 5)]):
            s.text(X + k * (lo + hi) / 2, y - 6, b, size=10, color="muted")
        s.rect(X, y, k * 5, 26, fill="grey", stroke="light", rx=3)
        for cut in (7 / 3, 11 / 3):
            s.line(X + k * cut, y - 4, X + k * cut, y + 30, color="muted", sw=1.1, dash="3 3")
        s.text(X - 10, y + 17, name, size=11, bold=True, color=tone, anchor="end")
        x, tot = X, 0
        for i, (f, w, sc) in enumerate(GE_COFFEE[key]):
            v = w * sc
            s.rect(x, y + 3, k * v, 20, fill=C[tone] if i % 2 == 0 else C[tone + "_s"], stroke=C[tone], rx=2, sw=1)
            s.text(x + k * v / 2, y + 13, _d(v, 2), size=9.5, bold=True, color="#ffffff" if i % 2 == 0 else C["fg"], valign="middle")
            x += k * v
            tot += v
        s.text(x + 6, y + 17, "= " + _d(tot, 1), size=11, bold=True, color=tone, anchor="start")
        s.text(10, y + 50, " + ".join("%s %s × %s" % (f, _d(w, 2), _g(sc)) for f, w, sc in GE_COFFEE[key]) + " = **%s**" % _d(tot, 1), size=10.5,
               anchor="start")
    s.box(10, 206, 306, 86, "atractivo medio (2,9) × posición fuerte (4,2): la zona verde junto a la esquina superior izquierda. Invertir "
                            "de forma selectiva para mantener el liderazgo y contener los costes.", title="Veredicto GE", tone="green", size=10.5, title_size=11)
    s.box(326, 206, 304, 86, "cuota relativa 2,0, crecimiento del mercado 4%. GE coincide en que el café es fuerte, pero un atractivo medio merece un "
                             "presupuesto de mantenimiento, no de crecimiento; su caja va a las bebidas vegetales.", title="La BCG decía: vaca lechera", tone="blue",
          size=10.5, title_size=11)
    return s.render()


def _lc_y(x):
    """Curva de ventas del sector para la diapositiva de apoyo del ciclo de vida (una campana con el máximo en la madurez)."""
    return 205 - 140 * math.exp(-((x - 380) / 150) ** 2)


def fig_adl_lifecycle():
    """Apoyo de 4.7.1: tres negocios de un grupo de equipos energéticos en el ciclo de vida, cada uno con su zona ADL."""
    s = Svg(640, 304, "Curva del ciclo de vida del sector en cuatro etapas con tres negocios: electrolizadores de hidrógeno en la etapa nueva con una posición "
                      "débil (zona II), bombas de calor en crecimiento con una posición favorable (zona I), calderas de gas en declive con una posición "
                      "fuerte (zona II, en el borde de la zona I).")
    for x in (175, 320, 465):
        s.line(x, 30, x, 212, color="line", dash="4 3")
    for x, t in [(102, "Nuevo"), (247, "Crecimiento"), (392, "Madurez"), (537, "Declive")]:
        s.text(x, 228, t, size=10.5, bold=True, color="muted")
    s.path("M" + " L".join("%.1f,%.1f" % (x, _lc_y(x)) for x in range(30, 612, 6)), color="blue", sw=2.2)
    s.text(392, 52, "ventas del sector", size=10, color="blue", italic=True)
    # cada etiqueta queda en el lado abierto de la curva, lejos de las divisiones de etapa
    dots = [(110, "1", "débil", 0, -36, "middle"), (262, "2", "favorable", -14, -19, "end"), (545, "3", "fuerte", 15, -23, "start")]
    for x, n, pos, dx, dy, anc in dots:
        y = _lc_y(x)
        s.circle(x, y, 10, tone="solid_dark", text=n, size=10, bold=True)
        s.text(x + dx, y + dy, "posición:\n" + pos, size=10, bold=True, color="fg", anchor=anc)
    cards = [("1. Electrolizadores de hidrógeno", "nuevo × débil → **zona II**: probarlo con un socio o un piloto y un plazo", "orange"),
             ("2. Bombas de calor", "crecimiento × favorable → **zona I**: invertir para crecer con el mercado y llegar a fuerte", "green"),
             ("3. Calderas de gas", "declive × fuerte → **zona II**, borde de la I: caja, solo mantenimiento, planificar la salida", "orange")]
    for i, (t, b, tone) in enumerate(cards):
        s.box(10 + i * 210, 238, 200, 60, b, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="El DAFO y el DAFO cruzado",
        lead="El DAFO resume el análisis en cuatro casillas; cruzar las casillas es lo que convierte una lista en opciones estratégicas.",
        mini=mini_swot(),
        gl="F y D están dentro, O y A fuera; al cruzarlas salen cuatro posturas: atacar, defender, reorientar, sobrevivir.",
        steps=[dict(
            id="u4-swot",
            title="De cuatro listas a cuatro estrategias: el DAFO cruzado de Inditex",
            kp="Un <b>DAFO</b> (SWOT) sitúa las <b>fortalezas</b> y <b>debilidades</b> internas de la empresa junto a las <b>oportunidades</b> y "
               "<b>amenazas</b> externas. Por sí solo es un diagnóstico. El <b>DAFO cruzado</b> cruza cada casilla interna con cada casilla externa y "
               "da cuatro tipos de estrategia: ofensiva (FO), defensiva (FA), de reorientación (DO) y de supervivencia (DA).",
            ft="DAFO cruzado de Inditex: cuatro estrategias cruzadas",
            side=["Las filas son lo interno (lo que la empresa controla) y las columnas lo externo; cada celda usa su fila para responder a su columna.",
                  "O y A salen del PESTEL (3.2.1) y de las cinco fuerzas (3.3.1); F y D, de la cadena de valor (4.2.1) y del VRIO (4.3.1)."],
            figs=[dict(t="El DAFO de Termoibérica: una cifra del caso por elemento", fig=fig_swot_termo(),
                       cap="Termoibérica, el caso de clase: cada elemento del DAFO con su cifra de los anexos y dos de los cuatro cruces "
                           "(ejemplo resuelto 4, más abajo).",
                       side=["Cada elemento lleva una cifra del caso; una línea del DAFO sin cifra no puntúa.",
                             "Las flechas muestran dos cruces: una fortaleza usada contra una amenaza (FA) y una debilidad corregida para aprovechar una oportunidad (DO).",
                             "Las debilidades fuera de España (plazo de entrega, sin instaladores) son lo que después corrigen las 7S (10.2.1) y el cuadro de mando integral (10.7.1)."])],
            fig=fig_swot(),
            cap="Un DAFO cruzado de Inditex construido con datos públicos. Las filas son lo interno (lo que la empresa controla) y las columnas lo "
                "externo (lo que no controla); cada celda es una estrategia que usa su fila para responder a su columna.",
            how=[
                "Se construye con el análisis ya hecho: las oportunidades y amenazas salen del PESTEL y de las cinco fuerzas (unidad 3); las fortalezas "
                "y debilidades, de la cadena de valor, del VRIO y de las cifras (esta unidad y la unidad 5). Una fortaleza solo cuenta si es <b>relativa "
                "a los rivales</b>: «buenos diseñadores» no es una fortaleza si todas las cadenas los tienen; «los diseños nuevos llegan a las tiendas en "
                "semanas, cuando la mayoría de los rivales necesita meses» sí lo es.",
                "Después se cruza. <b>FO</b> usa una fortaleza para aprovechar una oportunidad (la cadena rápida y controlada de Inditex le permite "
                "probar la reventa y el online con poco riesgo de stock); <b>FA</b> usa una fortaleza para frenar una amenaza; <b>DO</b> corrige una "
                "debilidad para que la empresa pueda aprovechar una oportunidad; <b>DA</b> limita el daño donde una debilidad se encuentra con una "
                "amenaza. Las diapositivas lo dicen en una línea: construir sobre las fortalezas, trabajar las debilidades, aprovechar las "
                "oportunidades y proteger a la empresa de las amenazas.",
                "En el examen, cada elemento con una cifra del caso y tres o cuatro elementos por casilla. Termoibérica: F = 23% del mercado ibérico "
                "y 1.400 instaladores certificados; D = solo un 9,9% de las ventas fuera y plazos de 12 semanas a Chile; O = subvenciones de la UE a la "
                "rehabilitación; A = rivales asiáticos un 20% más baratos. Un cruce (FA): usar la red de instaladores, que un importador no tiene, para "
                "defender Iberia con servicio y no con precio.",
                "Conviene conocer sus límites, porque el curso pregunta por ellos: es un buen punto de partida pero no un plan de acción; una fortaleza "
                "no tiene por qué dar ventaja (hay que probarla con el VRIO, 4.3.1); su visión del entorno es estrecha; es una foto fija de un blanco "
                "que se mueve; y empuja la estrategia en una sola dimensión.",
            ],
            trap="No hay que poner hechos externos en las casillas internas ni al revés: «el mercado crece un 12% al año» es una oportunidad, nunca una "
                 "fortaleza, aunque la empresa se beneficie; «tenemos un 23% de cuota» es una fortaleza, no una oportunidad.",
            more='<div class="tbl"><table><thead><tr><th>Cruce</th><th>Nombre en el curso</th><th>Lógica</th><th>Movimiento típico</th></tr></thead><tbody>'
                 "<tr><td>F × O</td><td>Ofensiva</td><td>Usar lo que hacemos bien donde el mercado se abre</td><td>Expandirse, lanzar, entrar en un segmento nuevo</td></tr>"
                 "<tr><td>F × A</td><td>Defensiva</td><td>Usar lo que hacemos bien para frenar una amenaza</td><td>Diferenciarse, fidelizar clientes, defender la cuota</td></tr>"
                 "<tr><td>D × O</td><td>Reorientación</td><td>Corregir una debilidad para poder aprovechar una oportunidad</td><td>Alianza, adquisición de una capacidad, formación</td></tr>"
                 "<tr><td>D × A</td><td>Supervivencia</td><td>Donde somos débiles y la amenaza golpea</td><td>Reducir la exposición, reestructurar, salir de un segmento</td></tr>"
                 "</tbody></table></div>",
            sm=["F y D son internas y relativas a los rivales; O y A son externas y salen del PESTEL y de las cinco fuerzas.",
                "Cruzarlas: FO ofensiva, FA defensiva, DO reorientación, DA supervivencia; cada elemento con una cifra del caso.",
                "Límites: no es un plan de acción, es estático, mira poco el entorno; una fortaleza aún necesita la prueba VRIO."],
            rule="Listar con cifras y después cruzar: un DAFO sin cruces es solo un diagnóstico.",
        )],
    ),
    dict(
        title="La cadena de valor de Porter",
        lead="Dividir la empresa en las actividades que crean valor y encontrar dónde se gana o se pierde el margen.",
        mini=mini_value_chain(),
        gl="Cinco actividades primarias y cuatro de apoyo; el margen es lo que pagan los compradores menos el coste de las nueve.",
        steps=[dict(
            id="u4-value-chain",
            title="Nueve actividades y sus interrelaciones: la cadena de respuesta rápida de Inditex",
            kp="La <b>cadena de valor</b> divide la empresa en <b>cinco actividades primarias</b> (logística interna, operaciones, logística externa, "
               "marketing y ventas, servicio) y <b>cuatro actividades de apoyo</b> (aprovisionamiento, desarrollo tecnológico, gestión de recursos "
               "humanos, infraestructura de la empresa). El valor es lo que los compradores están dispuestos a pagar; el <b>margen</b> es ese valor "
               "menos el coste de todas las actividades. La ventaja suele estar en las <b>interrelaciones</b> entre actividades, y con las cadenas de "
               "proveedores y clientes.",
            ft="Cadena de valor de Inditex: nueve actividades y la interrelación clave",
            side=["Las actividades de apoyo recorren toda la cadena por arriba; las primarias fluyen de izquierda a derecha hacia el margen.",
                  "La flecha discontinua es la interrelación de las ventas en tienda con la producción: la ventaja suele estar en los enlaces, no en las cajas (6.2.1).",
                  "Abajo: la misma cadena en los cuatro pasos de tu marco; el OEE mide el paso de producción (5.6.1)."],
            figs=[dict(t="El cálculo: la brecha de costes de Mesa Viva por actividad", fig=fig_cost_gap(),
                       cap="Mesa Viva, un fabricante de muebles ficticio (ejemplo resuelto 5, más abajo): coste por mesa por actividad frente a su rival de referencia.",
                       side=["Naranja = Mesa Viva, azul = el rival, actividad a actividad; la columna derecha es la brecha en € por mesa.",
                             "Mismo precio, así que toda la brecha de margen es coste: 50 € por mesa, el 60% en operaciones.",
                             "El coste por actividad es como un líder en costes encuentra sus fuentes (6.2.1); las cifras del rival son un benchmark (4.4.1)."])],
            fig=fig_value_chain(),
            cap="La cadena de valor de Porter aplicada a Inditex. La flecha discontinua es la interrelación clave: las ventas en tienda vuelven a diseño y "
                "la cadena fabrica y envía lo que se vende en pocas semanas. Abajo: la misma cadena en tu marco de consultoría.",
            how=[
                "Sirve para responder «¿dónde crea (o pierde) valor la empresa?». Se recorre actividad por actividad con dos preguntas: ¿cuánto cuesta "
                "frente a los rivales? y ¿sube lo que el cliente está dispuesto a pagar? Inditex es el ejemplo del curso: fabricar buena parte de las "
                "prendas cerca de España cuesta más por unidad que comprar en Asia, pero las series cortas y los envíos dos veces por semana hacen que "
                "se venda más a precio completo y que menos acabe en rebajas. El coste extra en operaciones compra margen en marketing y ventas.",
                "Las interrelaciones importan más que las cajas. Los encargados de tienda informan de lo que se vende, diseño reacciona, los talleres "
                "cercanos fabrican lotes pequeños y los centros logísticos de España envían a todas las tiendas. Cada actividad por separado se podría "
                "copiar; la coordinación de todas es lo que a los rivales les cuesta (ver el VRIO, 4.3.1). La cadena también sale de la empresa: la "
                "cadena del proveedor alimenta la tuya y la tuya alimenta la del cliente.",
                "Tu marco de consultoría tiene la misma cadena en cuatro pasos: demanda, aprovisionamiento, producción y distribución. Se usa la que "
                "mejor encaje con el caso, pero siempre con cifras: el peso del coste por actividad, el plazo de entrega, las rotaciones de stock o el "
                "OEE de una planta (5.6.1). Respuesta de ejemplo: «la cadena de Termoibérica es fuerte en Iberia (servicio con 1.400 instaladores) pero "
                "se rompe en la logística externa fuera de España: 12 semanas a Chile frente a 2 en casa, y sin repuestos en el país».",
            ],
            trap="No hay que mezclar los dos grupos. Formar al personal es RR. HH. (apoyo), no servicio; la gestión de equipajes en una aerolínea es una "
                 "actividad primaria (operaciones), mientras que la decisión de comprar o arrendar aviones es aprovisionamiento y el lobby es "
                 "infraestructura de la empresa. El test del curso pregunta exactamente esto.",
            more='<div class="tbl"><table><thead><tr><th>Actividad</th><th>Qué abarca</th><th>Pregunta para el caso</th></tr></thead><tbody>'
                 "<tr><td>Logística interna</td><td>Recibir, almacenar y mover los insumos; control de inventario</td><td>¿Llegan los insumos a tiempo y con qué coste de stock?</td></tr>"
                 "<tr><td>Operaciones</td><td>Convertir los insumos en producto: producción, montaje, pruebas, envasado</td><td>Coste por unidad, OEE, calidad, flexibilidad</td></tr>"
                 "<tr><td>Logística externa</td><td>Almacenar y entregar el producto; gestión de pedidos</td><td>Plazo de entrega, nivel de servicio, coste de entrega</td></tr>"
                 "<tr><td>Marketing y ventas</td><td>Publicidad, precios, fuerza de ventas, canales</td><td>¿Sube la disposición a pagar o el volumen?</td></tr>"
                 "<tr><td>Servicio</td><td>Instalación, reparación, formación, repuestos</td><td>Reclamaciones, repetición de compra, reputación</td></tr>"
                 "<tr><td>Aprovisionamiento</td><td>Cómo se compran los insumos; relación con proveedores</td><td>Coste de compra, dependencia de un solo proveedor</td></tr>"
                 "<tr><td>Desarrollo tecnológico</td><td>I+D, innovación de proceso y de producto, TI</td><td>Rapidez y calidad de la innovación</td></tr>"
                 "<tr><td>Recursos humanos</td><td>Selección, formación, retribución y retención</td><td>Rotación, competencias, incentivos alineados con la estrategia</td></tr>"
                 "<tr><td>Infraestructura de la empresa</td><td>Planificación, finanzas, TI, dirección, relación con los grupos de interés</td><td>¿Coordina el centro la cadena?</td></tr>"
                 "</tbody></table></div>",
            sm=["Cinco primarias (logística interna, operaciones, logística externa, marketing y ventas, servicio) y cuatro de apoyo (aprovisionamiento, tecnología, RR. HH., infraestructura).",
                "Para cada actividad: coste frente a los rivales y efecto en la disposición a pagar; la ventaja suele estar en las interrelaciones.",
                "Inditex: producción cercana + envíos dos veces por semana + información de tienda = menos rebajas, más ventas a precio completo."],
            rule="Margen = valor para el comprador menos el coste de las nueve actividades; buscar la interrelación que los rivales no pueden copiar.",
        )],
    ),
    dict(
        title="Recursos, capacidades y la prueba VRIO",
        lead="La visión basada en los recursos pregunta qué tiene la empresa que los rivales no pueden conseguir ni copiar; el VRIO es la prueba.",
        mini=mini_vrio(),
        gl="Valioso, raro, difícil de imitar, organización: el primer «no» dice cuánto dura la ventaja.",
        steps=[dict(
            id="u4-vrio",
            title="De los recursos a una ventaja sostenible",
            kp="La <b>visión basada en los recursos</b> (RBV) dice que la ventaja nace de los <b>recursos tangibles</b> (planta, caja, patentes, "
               "sistemas), de los <b>recursos intangibles</b> (saber hacer de las personas, innovación, marca y reputación) y de las <b>capacidades "
               "organizativas</b>: la habilidad de combinarlos. Un recurso da una ventaja <b>sostenible</b> solo si es <b>valioso, raro, difícil de "
               "imitar y no sustituible</b> (VRIN, en las diapositivas) y la empresa está <b>organizada</b> para explotarlo (la O de VRIO, en la hoja de estudio).",
            ft="La escalera VRIO: cuatro preguntas, cinco resultados",
            side=["Se baja por el eje verde mientras la respuesta es sí; el primer «no» en rojo da el resultado de la columna central.",
                  "Solo la caja inferior llega a una ventaja sostenible: el sistema de respuesta rápida de Inditex, una capacidad más que un activo.",
                  "La O (organización) es lo que comprueban las 7S: estructura, sistemas e incentivos (10.2.1)."],
            ft2="De los recursos a las capacidades, protegidas por la inimitabilidad",
            side2=["Izquierda: recursos tangibles e intangibles; la caja azul es la capacidad que los combina.",
                   "Derecha: las cuatro razones por las que los rivales no pueden copiarla; basta una para que la ventaja dure.",
                   "La ambigüedad causal es también la razón por la que copiar el resultado de un benchmark rara vez funciona (4.4.1)."],
            figs=[dict(t="El VRIO aplicado: cuatro recursos de Termoibérica", fig=fig_vrio_termo(),
                       cap="La prueba VRIO aplicada a cuatro recursos de Termoibérica del caso de clase (ejemplo resuelto 3, más abajo).",
                       side=["Cada fila se lee de izquierda a derecha y se para en la primera ✕: da el resultado de la última columna.",
                             "Solo la red de instaladores supera las cuatro, y solo en Iberia: 35, 22 y 0 instaladores fuera.",
                             "Una ventaja no explotada es un problema de implantación: estructura y decisiones, no recursos (10.3.1)."])],
            fig=fig_vrio(),
            cap="La escalera VRIO: las preguntas se hacen en orden y se para en el primer «no». Ejemplos de distribución de moda; la última fila es el sistema de respuesta rápida de Inditex.",
            fig2=fig2_vrio(),
            cap2="Los recursos se convierten en ventaja cuando la empresa los combina en una capacidad, y la ventaja dura cuando la protege una de las cuatro fuentes de inimitabilidad.",
            how=[
                "Se analiza <b>un recurso cada vez</b> y se nombra el resultado. No valioso: desventaja competitiva (un coste sin beneficio). Valioso "
                "pero común: paridad. Valioso y raro pero fácil de copiar: ventaja temporal. Valioso, raro y difícil de imitar: ventaja sostenible, "
                "siempre que la organización lo explote; si no lo hace, la ventaja queda sin explotar.",
                "Inditex: las etiquetas RFID y la tienda online son valiosas, pero todas las grandes cadenas las tienen (paridad). Su sistema de "
                "respuesta rápida (diseño, producción cercana, centros logísticos, tiendas que piden dos veces por semana) funciona desde hace décadas. "
                "Es valioso (más ventas a precio completo), raro y difícil de imitar por <b>dependencia de la trayectoria</b> (se construyó con el "
                "tiempo), <b>ambigüedad causal</b> (los rivales no saben qué pieza hace que funcione) y <b>complejidad social</b> (confianza entre "
                "diseñadores, talleres y encargados de tienda).",
                "En el examen funciona bien una tabla: recurso, V, R, I, O, resultado, evidencia. Termoibérica: la red de 1.400 instaladores "
                "certificados es V, R, I (dependencia de la trayectoria: creada desde 1987) y O (el programa de puntos), así que es una ventaja "
                "sostenible en Iberia; fuera hay 35, 22 y 0 instaladores, así que la ventaja no viaja. El distribuidor mexicano comprado por 11 M€ es "
                "valioso y raro, pero la empresa no está organizada para explotarlo (el catálogo no encaja en el mercado): una ventaja no explotada.",
            ],
            trap="Una capacidad no es un recurso. La pregunta del test del curso sobre Gillette, que combina varias tecnologías para liderar el mercado "
                 "de maquinillas, busca «capacidades organizativas», no recursos tangibles ni intangibles. Y «difícil de imitar» no es lo mismo que "
                 "«patentado»: las patentes caducan y se pueden sortear.",
            more='<div class="tbl"><table><thead><tr><th>¿Valioso?</th><th>¿Raro?</th><th>¿Difícil de imitar?</th><th>¿Sin sustitutos?</th><th>Implicación</th></tr></thead><tbody>'
                 "<tr><td>No</td><td>No</td><td>No</td><td>No</td><td>Desventaja competitiva</td></tr>"
                 "<tr><td>Sí</td><td>No</td><td>No</td><td>No</td><td>Paridad competitiva</td></tr>"
                 "<tr><td>Sí</td><td>Sí</td><td>No</td><td>No</td><td>Ventaja competitiva temporal</td></tr>"
                 "<tr><td>Sí</td><td>Sí</td><td>Sí</td><td>Sí</td><td>Ventaja competitiva sostenible</td></tr>"
                 "</tbody></table></div><p>La tabla del curso (adaptada de Barney, 1991) usa VRIN; la hoja de estudio añade la O: un recurso VRIN que "
                 "la organización no explota da una ventaja no explotada.</p>",
            sm=["Los recursos son tangibles o intangibles; las capacidades los combinan.",
                "VRIO en orden: no V = desventaja; solo V = paridad; V+R = temporal; V+R+I = sostenible (si hay organización).",
                "Inimitabilidad: singularidad física, dependencia de la trayectoria, ambigüedad causal, complejidad social."],
            rule="Un recurso cada vez; el primer «no» da el resultado.",
        )],
    ),
    dict(
        title="Benchmarking frente a los mejores",
        lead="Medir un proceso frente a quien mejor lo hace, dentro o fuera del sector, y convertir la brecha en un objetivo.",
        mini=mini_benchmarking(),
        gl="Elegir el KPI, encontrar al mejor, valorar la brecha en €, aprender cómo lo hace, adaptar; nunca solo copiar.",
        steps=[dict(
            id="u4-benchmarking",
            title="Medir la brecha y convertirla en dinero",
            kp="El <b>benchmarking</b> compara un proceso o un resultado de la empresa con un punto de referencia (el «bench mark»): el mejor rival, la "
               "mejor unidad del propio grupo o la mejor empresa de otro sector en la misma función. El objetivo es igualar o superar los puntos fuertes "
               "de los competidores. <b>No es imitación ni plagio</b>: se aprende cómo se consigue el resultado y se adapta a la propia cadena.",
            ft="Benchmarking: cinco pasos y una brecha valorada en euros",
            side=["Izquierda: los cinco pasos, con el paso 3 (medir la brecha) resaltado; la flecha discontinua indica que el ciclo se repite.",
                  "Derecha: cuatro KPI frente al mejor del grupo estratégico (3.5.1); cada brecha se convierte en un objetivo del cuadro de mando integral (10.7.1)."],
            figs=[dict(t="El cálculo: lo que vale la brecha de precio completo", fig=fig_fullprice_calc(),
                       cap="Moda Norte (ficticia): ingresos sobre 600 M€ de valor de catálogo con tres porcentajes de venta a precio completo; el objetivo del 70% "
                           "es la meta del cuadro de mando integral del texto.",
                       side=["Cada barra son los ingresos de 600 M€ de valor de catálogo: azul vendido a precio completo, naranja con un 40% de descuento.",
                             "Ingresos = 600 × (cuota a precio completo + resto × 0,6): cada 10 puntos de venta a precio completo valen 24 M€.",
                             "El plazo explica la brecha: el stock comprometido con 20 semanas de antelación falla más con la demanda (interrelaciones de la cadena, 4.2.1)."])],
            fig=fig_benchmarking(),
            cap="Izquierda: los cinco pasos. Derecha: Moda Norte, una cadena de moda ficticia de gama media, frente a la mejor cadena de su grupo "
                "estratégico (datos ficticios); la brecha de ventas a precio completo vale 48 M€ de ingresos al año.",
            how=[
                "Se elige un KPI que importe para la estrategia y que se pueda comparar: plazo de entrega, peso de las ventas a precio completo, coste "
                "por unidad, rotaciones de stock, reclamaciones por cada 100 unidades. Después se elige la referencia: un rival directo (benchmarking "
                "competitivo), la mejor planta o el mejor país del propio grupo (interno) o una empresa de otro sector que sea la mejor en esa función "
                "(funcional).",
                "La brecha se pone en dinero. Moda Norte tiene 600 M€ de valor de catálogo; vende el 60% a precio completo y el resto con un 40% de "
                "descuento, así que ingresos = 600 × (0,6 + 0,4 × 0,6) = 504 M€. Con el 80% de la referencia: 600 × (0,8 + 0,2 × 0,6) = 552 M€. La "
                "brecha de 20 puntos cuesta 48 M€ al año, casi todo margen. El plazo lo explica: una cadena que compromete su stock con 20 semanas de "
                "antelación se equivoca más a menudo que otra que necesita 4.",
                "Las diapositivas recogen cómo obtiene la empresa la información: pagándola, mediante una fusión o adquisición, mediante una alianza "
                "con intercambio mutuo, contratando a personas clave de la otra empresa o contratando asesores que la conozcan. En un caso, el "
                "benchmarking justifica un objetivo del cuadro de mando integral (unidad 10): «reducir el plazo de 20 a 8 semanas en 2028 y subir las "
                "ventas a precio completo al 70%», que vale 600 × 0,10 × 0,40 = 24 M€ al año.",
            ],
            trap="Hacer benchmarking no es copiar el producto ni la marca del líder: las diapositivas insisten en que no es imitación ni plagio. Copiar "
                 "un resultado sin el sistema que lo produce rara vez funciona (ambigüedad causal, 4.3.1).",
            sm=["Pasos: elegir el KPI → encontrar al mejor (rival, interno, otro sector) → medir la brecha → aprender cómo → adaptar y fijar objetivos.",
                "La brecha siempre en €: los 20 puntos de ventas a precio completo de Moda Norte = 48 M€ de ingresos al año.",
                "El benchmarking es aprendizaje, no imitación ni plagio."],
            rule="Un benchmark solo sirve cuando la brecha tiene una cifra y una fecha objetivo.",
        )],
    ),
    dict(
        title="La matriz BCG de crecimiento y cuota",
        lead="Situar cada negocio por crecimiento del mercado y cuota relativa para decidir de dónde sale la caja del grupo y adónde va.",
        mini=mini_bcg(),
        gl="Cortes: crecimiento del 10% y cuota relativa de 1; las vacas financian estrellas y dilemas elegidos; los perros se cosechan o venden.",
        steps=[dict(
            id="u4-bcg",
            title="Situar una cartera: cuota relativa, crecimiento y caja",
            kp="La <b>matriz BCG</b> (matriz crecimiento-cuota de mercado) sitúa cada negocio según el <b>crecimiento del mercado</b> (corte en torno "
               "al 10% anual) y la <b>cuota relativa de mercado</b> (nuestras ventas divididas entre las del mayor rival; corte en 1, en escala "
               "logarítmica). Cuatro casillas: <b>estrellas</b>, <b>dilemas</b>, <b>vacas lecheras</b> y <b>perros</b> (o pesos muertos). El tamaño "
               "del círculo muestra el peso de cada negocio en las ventas del grupo.",
            ft="Matriz BCG: los cinco negocios del Grupo Alba y la caja",
            side=["Área del círculo = ventas; posición = cuota relativa (escala log., alta a la izquierda) y crecimiento del mercado. Las discontinuas son los cortes 1 y 10%.",
                  "Las flechas verdes son caja: de la vaca a la estrella y a un dilema elegido.",
                  "Un negocio recorre las casillas a medida que su sector envejece (6.6.1): dilema, estrella, vaca, perro."],
            figs=[dict(t="El cálculo: situar un grupo de herramientas en la BCG", fig=fig_bcg_tools(),
                       cap="Un grupo de herramientas ficticio (ejemplo resuelto 1, más abajo): el cálculo que sitúa cada negocio y adónde va la caja.",
                       side=["Primero la cuota relativa (ventas propias / mayor rival, o / el segundo si lideramos); después se lee la casilla.",
                             "Las herramientas eléctricas son el 67% de las ventas: la vaca financia el grupo, así que su salud es lo que más importa.",
                             "Un dilema necesita un camino al liderazgo: desarrollarlo, aliarse o comprar (7.4.1)."])],
            fig=fig_bcg(),
            cap="Grupo Alba, un grupo ficticio de alimentación y bebidas: café, bebidas vegetales, bebidas energéticas, té frío y sopas. El área del "
                "círculo es proporcional a las ventas; las flechas verdes muestran la caja que la vaca libera hacia los negocios que la necesitan.",
            how=[
                "Primero se calcula y después se dibuja. Crecimiento = (ventas<sub>t+1</sub> − ventas<sub>t</sub>) / ventas<sub>t</sub> del "
                "<b>mercado</b>, no de la empresa. Cuota relativa = ventas propias / ventas del mayor rival; si somos líderes, se divide entre el "
                "segundo. Café: 120 / 60 = 2,0 (vendemos el doble que la siguiente marca) en un mercado que crece un 4%: vaca lechera. Bebidas "
                "energéticas: 20 / 60 = 0,33 en un mercado que crece un 16%: dilema.",
                "Después se lee la caja. Las vacas lecheras (cuota fuerte, mercado lento) generan más caja de la que necesitan; las estrellas más o "
                "menos se autofinancian; los dilemas consumen caja y el grupo debe elegir a cuáles apoyar; los perros ni generan ni absorben mucho y "
                "son candidatos a cosechar o vender. Grupo Alba: la caja del café impulsa las bebidas vegetales (una estrella) y apoya un dilema, las "
                "bebidas energéticas; el té frío (crecimiento del 11%, justo por encima de la línea) y las sopas (un perro) no reciben dinero nuevo.",
                "Hay que enlazarla con el ciclo de vida: un negocio suele entrar como dilema, se convierte en estrella en la etapa de crecimiento, en "
                "vaca en la madurez y en perro en el declive. El ejercicio del curso sobre Inditex en 2015 sitúa a Bershka como estrella, a Zara y "
                "Stradivarius como vacas lecheras, a Massimo Dutti, Oysho y Zara Home como dilemas, y a Uterqüe y Pull&amp;Bear como perros; el grupo "
                "integró después Uterqüe en Massimo Dutti, que es lo que la matriz sugiere para un perro.",
                "En el examen: la tabla (negocio, ventas, crecimiento del mercado, mayor rival, cuota relativa, casilla), el gráfico y, para acabar, "
                "la decisión de caja: qué negocio financia a cuál y cuál se vende. Hay que añadir los límites, porque las diapositivas los piden: solo "
                "dos variables, una cuota alta no garantiza beneficio, los cortes son arbitrarios y la foto es estática.",
            ],
            trap="La cuota relativa no es la cuota de mercado: una cuota del 15% es una cuota relativa de 1,5 si el siguiente rival tiene un 10%. Y el "
                 "eje del crecimiento es el crecimiento del mercado, no el de las ventas propias de la empresa.",
            more='<div class="tbl"><table><thead><tr><th>Casilla</th><th>Crecimiento del mercado</th><th>Cuota relativa</th><th>Caja</th><th>Estrategia</th></tr></thead><tbody>'
                 "<tr><td>Estrella</td><td>Alto (&gt;10%)</td><td>Alta (&gt;1)</td><td>Más o menos equilibrada</td><td>Invertir para mantener el liderazgo hasta que el mercado madure</td></tr>"
                 "<tr><td>Dilema (interrogante)</td><td>Alto</td><td>Baja (&lt;1)</td><td>Consume caja</td><td>Elegir: invertir para convertirlo en estrella, o salir</td></tr>"
                 "<tr><td>Vaca lechera</td><td>Bajo</td><td>Alta</td><td>Genera caja</td><td>Mantener, contener costes, liberar la caja hacia otros negocios</td></tr>"
                 "<tr><td>Perro</td><td>Bajo</td><td>Baja</td><td>Ni genera ni absorbe mucho</td><td>Cosechar, buscar un nicho rentable o vender</td></tr>"
                 "</tbody></table></div>",
            sm=["Crecimiento del mercado (corte 10%) × cuota relativa = ventas propias / mayor rival (corte 1, escala log.).",
                "Las vacas financian estrellas y dilemas elegidos; los perros se cosechan o se venden.",
                "Mostrar el cálculo por negocio y acabar con la decisión de caja."],
            rule="Cuota relativa = ventas propias / mayor rival; el crecimiento es el del mercado.",
        )],
    ),
    dict(
        title="La matriz McKinsey/GE",
        lead="Una matriz de nueve celdas que sustituye crecimiento y cuota por puntuaciones ponderadas de atractivo de la industria y posición competitiva.",
        mini=mini_ge(),
        gl="Nueve celdas, tres zonas: invertir y crecer, selectiva, cosechar o desinvertir; cada eje es una puntuación ponderada.",
        steps=[dict(
            id="u4-ge",
            title="Puntuaciones ponderadas, nueve celdas y tres zonas",
            kp="La <b>matriz McKinsey/GE</b> (pantalla de negocios) cruza el <b>atractivo de la industria</b> (tamaño, crecimiento, márgenes, "
               "rivalidad, costes de entrada, riesgo) con la <b>posición competitiva</b> (cuota relativa, marca, calidad, costes, distribución). Cada "
               "eje es una <b>puntuación ponderada</b> dividida en alto, medio y bajo, lo que da nueve celdas en tres zonas: invertir para crecer, "
               "inversión selectiva, cosechar o desinvertir. Los círculos muestran el tamaño de cada mercado y una porción muestra nuestra cuota en él.",
            ft="Matriz McKinsey/GE: el Grupo Alba con puntuaciones ponderadas",
            side=["Área del círculo = tamaño del mercado, porción oscura = nuestra cuota; celdas verdes invertir, ámbar seleccionar, rojas cosechar o desinvertir.",
                  "Derecha: las puntuaciones ponderadas que llevan las bebidas energéticas a la celda de atractivo alto y posición débil.",
                  "El atractivo reutiliza los factores de las cinco fuerzas (3.3.1) y el tamaño y el crecimiento del mercado (3.6.1)."],
            figs=[dict(t="El cálculo: las dos puntuaciones ponderadas del café", fig=fig_ge_coffee(),
                       cap="El negocio de café del Grupo Alba puntuado en los dos ejes de la GE (ejemplo resuelto 2, más abajo).",
                       side=["Cada barra suma peso × nota, factor a factor, en una escala de 1 a 5; las líneas discontinuas son los cortes entre tramos.",
                             "El café cae en atractivo medio (2,9) y posición fuerte (4,2): invertir de forma selectiva para mantener.",
                             "Comparar con la BCG (4.5.1): la misma cuota fuerte, pero la GE añade márgenes y rivalidad al lado del mercado."])],
            fig=fig_ge(),
            cap="Los negocios del Grupo Alba en la matriz GE: área del círculo = tamaño del mercado, porción oscura = nuestra cuota. Derecha: la "
                "puntuación que sitúa las bebidas energéticas en la celda de atractivo alto y posición débil.",
            how=[
                "Cada eje se construye en cuatro pasos: elegir de cuatro a seis factores, ponderarlos (los pesos suman 1), puntuar cada uno de 1 a 5 y "
                "sumar. Bebidas energéticas: atractivo = 0,20 × 4 + 0,30 × 5 + 0,20 × 4 + 0,15 × 2 + 0,15 × 3 = 3,85 (alto); posición = 0,30 × 1 + "
                "0,25 × 2 + 0,25 × 3 + 0,20 × 2 = 1,95 (débil). Un atractivo alto con una posición débil cae en la zona intermedia: invertir de forma "
                "selectiva para construir (un socio, un nicho) o salir.",
                "La GE es más rica que la BCG porque cada eje tiene varios criterios, y puede cambiar el veredicto. El té frío crece un 11% (un dilema "
                "en la BCG), pero los compradores de los supermercados aprietan sus márgenes y la rivalidad es intensa, así que su atractivo puntúa "
                "2,2, bajo. Con una posición media cae en la zona de cosecha. Crecimiento no es lo mismo que atractivo.",
                "El curso muestra las marcas de Inditex en 2010: Zara sola en la celda de atractivo alto y posición fuerte, la mayoría de las demás "
                "cadenas en torno al centro, y Oysho y Uterqüe en la fila inferior. Las diapositivas numeran las posiciones de 1 (muy fuerte: "
                "inversiones principales) a 2 (atractiva: inversión más selectiva), 3 (ligeramente favorable: acciones concretas de desarrollo) y 4 "
                "(débil: plan de salida a medio plazo y cosecha de la inversión pasada a corto plazo).",
                "En el examen hay que mostrar los factores, los pesos y las notas; el corrector quiere ver que la celda sale de criterios, no de una "
                "opinión. Después se dice qué significa cada zona para el presupuesto, como con la BCG.",
            ],
            trap="Las notas son subjetivas: dos analistas pueden situar el mismo negocio en celdas distintas. Hay que decir qué factores y pesos se han "
                 "usado, y mantener los ejes separados (el atractivo es externo, la posición es interna).",
            more='<div class="tbl"><table><thead><tr><th>Posición competitiva (interna)</th><th>Atractivo de la industria (externo)</th></tr></thead><tbody>'
                 "<tr><td>Cuota relativa de mercado, imagen de la empresa, calidad del producto</td><td>Margen, tasa de crecimiento, tamaño</td></tr>"
                 "<tr><td>Economías de escala, curva de experiencia, sistemas de producción</td><td>Riesgo, costes de entrada, situación de la competencia</td></tr>"
                 "<tr><td>Distribución, equipos de venta, servicio técnico, rapidez de entrega</td><td>Elasticidad de la demanda, frecuencia de compra, materias primas</td></tr>"
                 "<tr><td></td><td>Potencial de innovación, atractivo social</td></tr>"
                 "</tbody></table></div>",
            sm=["Atractivo (externo) × posición competitiva (interna), cada uno una puntuación ponderada de 1 a 5.",
                "Tres zonas: invertir y crecer, selectiva, cosechar o desinvertir; círculo = tamaño del mercado, porción = nuestra cuota.",
                "Más rica que la BCG: el crecimiento por sí solo no hace atractivo un mercado (té frío)."],
            rule="Pesos × notas en cada eje; la celda es un resultado, no una opinión.",
        )],
    ),
    dict(
        title="La matriz de Arthur D. Little",
        lead="Cruza la etapa del ciclo de vida del sector con cinco niveles de posición competitiva para leer el riesgo y la estrategia que cada negocio puede permitirse.",
        mini=mini_adl(),
        gl="Cuatro etapas de madurez × cinco posiciones; la zona I se desarrolla de forma natural, la II de forma selectiva, la III se retira.",
        steps=[dict(
            id="u4-adl",
            title="Madurez del sector, posición competitiva y riesgo",
            kp="La <b>matriz ADL</b> (matriz estratégica orgánica, Arthur D. Little) cruza la <b>madurez del sector</b> (nuevo o embrionario, "
               "crecimiento, madurez, declive) con la <b>posición competitiva</b> del negocio en cinco niveles (dominante, fuerte, favorable, débil, "
               "marginal). La madurez está inversamente relacionada con el <b>riesgo sectorial</b> y la posición con el <b>riesgo competitivo</b>. "
               "Las celdas caen en tres zonas: desarrollo natural, desarrollo selectivo y retirada.",
            ft="Matriz ADL: madurez del sector × posición competitiva",
            side=["Columnas = etapa del ciclo de vida del sector, filas = posición; el color de la celda da la zona y su estrategia a la derecha.",
                  "El riesgo sectorial es máximo en los sectores nuevos; el riesgo competitivo es máximo en las posiciones marginales.",
                  "Las etapas son las del ciclo de vida del sector (6.6.1)."],
            figs=[dict(t="La ADL aplicada: tres negocios en el ciclo de vida", fig=fig_adl_lifecycle(),
                       cap="Un grupo de equipos energéticos (ejemplo resuelto 6, más abajo): tres negocios en el ciclo de vida del sector, cada uno con su zona ADL.",
                       side=["Cada punto es un negocio en la etapa de su sector; su tarjeta da la posición, la zona y la estrategia.",
                             "Un grupo puede tener negocios en varias zonas: la caja de las calderas financia las bombas de calor y el piloto de electrolizadores.",
                             "Para un negocio en declive, la matriz del declive (6.6.1) elige entre cosechar y una retirada rápida."])],
            fig=fig_adl(),
            cap="Los negocios del Grupo Alba en la matriz ADL (área del círculo = ventas): café, bebidas vegetales, bebidas energéticas, té frío y sopas. "
                "El riesgo sectorial baja a medida que el sector madura; el riesgo competitivo baja a medida que mejora la posición.",
            how=[
                "Primero se sitúa el sector, con evidencia del ciclo de vida (unidad 6): tasa de crecimiento, número de rivales, grado de "
                "estandarización del producto, competencia en precios. Después se valora la posición en cinco niveles. Bebidas vegetales "
                "(crecimiento, fuerte) está en la zona I: invertir para crecer con el mercado. El café (madurez, fuerte) también es zona I: mantener el "
                "liderazgo y generar caja. Bebidas energéticas (crecimiento, débil) es zona II: desarrollo selectivo (un nicho o un socio) o demostrar "
                "que puede llegar a una posición favorable. Sopas (declive, marginal) es zona III: cosechar o salir.",
                "El riesgo se lee en los dos ejes: un sector nuevo es arriesgado porque las reglas aún pueden cambiar; una posición marginal es "
                "arriesgada porque cualquier movimiento de un rival hace daño. Un negocio con una posición débil en un sector nuevo carga con los dos "
                "riesgos: necesita una prueba clara con un plazo antes de que entre más dinero.",
                "La ADL comparte con la GE el eje de «posición», multicriterio y subjetivo, pero mide la madurez de forma más objetiva; el precio es "
                "que el atractivo del sector se reduce a una variable. Se usa cuando el caso habla de ciclos de vida (una tecnología nueva, un "
                "formato en declive): «las bebidas energéticas están en la etapa de crecimiento con una posición débil, zona II: invertir solo si la "
                "alianza sube nuestra cuota por encima del 10% en dos años; si no, salir».",
            ],
            trap="No hay que confundir el eje horizontal de la ADL con el crecimiento del mercado (BCG): es la etapa del ciclo de vida del sector. Y "
                 "un sector maduro tiene un riesgo sectorial <b>bajo</b>, no alto: las reglas se conocen y cambian despacio.",
            more='<div class="tbl"><table><thead><tr><th>Matriz</th><th>Eje externo</th><th>Eje interno</th><th>Mejor para</th><th>Principal límite</th></tr></thead><tbody>'
                 "<tr><td>BCG</td><td>Crecimiento del mercado</td><td>Cuota relativa de mercado</td><td>Flujos de caja entre negocios</td><td>Solo dos variables; cuota no es beneficio</td></tr>"
                 "<tr><td>McKinsey/GE</td><td>Atractivo de la industria (ponderado)</td><td>Posición competitiva (ponderada)</td><td>Priorizar la inversión con varios criterios</td><td>Pesos y notas subjetivos</td></tr>"
                 "<tr><td>ADL</td><td>Madurez del sector (4 etapas)</td><td>Posición competitiva (5 niveles)</td><td>Estrategia y riesgo según la etapa del ciclo de vida</td><td>Atractivo reducido a la madurez</td></tr>"
                 "</tbody></table></div><p>Las tres son sencillas, intuitivas y populares, pero solo orientativas: dos dimensiones, una foto estática, y "
                 "pueden llevar a decisiones erróneas si se leen de forma mecánica.</p>",
            sm=["Madurez del sector (4 etapas) × posición competitiva (5 niveles).",
                "Zona I desarrollo natural, zona II desarrollo selectivo, zona III retirada.",
                "La madurez baja el riesgo sectorial; una posición mejor baja el riesgo competitivo."],
            rule="Etapa del sector × fuerza de la posición = el riesgo que el negocio puede permitirse.",
        )],
    ),
]

EXS = [
    ("Un grupo de herramientas tiene cuatro negocios. Herramientas eléctricas: ventas de 200 M€, crecimiento del mercado del 4%, mayor rival 150 M€. "
     "Robots de jardín: 30 M€, crecimiento del mercado del 25%, somos líderes y el segundo vende 20 M€. Herramientas manuales: 60 M€, crecimiento del "
     "1%, líder 180 M€. Sensores inteligentes: 10 M€, crecimiento del 30%, líder 40 M€. Sitúalos en la BCG y di adónde debe ir la caja.",
     "<p>Cuotas relativas: herramientas eléctricas 200 / 150 = <b>1,33</b> (crecimiento del 4%) → <b>vaca lechera</b>; robots de jardín 30 / 20 = "
     "<b>1,5</b> (25%) → <b>estrella</b>; herramientas manuales 60 / 180 = <b>0,33</b> (1%) → <b>perro</b>; sensores inteligentes 10 / 40 = "
     "<b>0,25</b> (30%) → <b>dilema</b>.</p>"
     "<p>Las herramientas eléctricas son 200 / 300 = 67% de las ventas: financian el grupo. Su caja va primero a los robots de jardín, para mantener "
     "el liderazgo mientras el mercado crece, y después a los sensores inteligentes solo si hay un camino creíble al liderazgo (por ejemplo, un "
     "socio o una adquisición); si no, salir. Herramientas manuales: cosechar (inversión mínima) o vender.</p>"),
    ("El Grupo Alba puntúa su negocio de café. Atractivo: tamaño 0,20 × 4, crecimiento 0,30 × 2, márgenes 0,20 × 3, rivalidad 0,15 × 3, barreras "
     "de entrada 0,15 × 3. Posición: cuota relativa 0,30 × 5, marca 0,25 × 4, distribución 0,25 × 4, coste 0,20 × 3,5. ¿Dónde queda en la matriz "
     "GE y qué significa?",
     "<p>Atractivo = 0,8 + 0,6 + 0,6 + 0,45 + 0,45 = <b>2,9</b> (medio). Posición = 1,5 + 1,0 + 1,0 + 0,7 = <b>4,2</b> (fuerte).</p>"
     "<p>Atractivo medio × posición fuerte = la zona verde junto a la esquina superior izquierda: <b>invertir de forma selectiva para mantener y "
     "ampliar</b> el liderazgo, contener los costes y usar la caja que genera para las bebidas vegetales. La BCG lo llamaba vaca lechera; la GE "
     "coincide en que es fuerte, pero su atractivo medio indica que merece inversión de mantenimiento, no un presupuesto de crecimiento.</p>"),
    ("Aplica la prueba VRIO a cuatro recursos de Termoibérica: (a) la planta de Paterna; (b) la eficiencia de sus bombas de calor para el clima "
     "mediterráneo; (c) la red de 1.400 instaladores certificados; (d) Climas del Norte, el distribuidor mexicano que compró por 11 M€.",
     "<p>(a) Planta: valiosa, pero los rivales también tienen plantas → <b>paridad</b>.</p>"
     "<p>(b) Eficiencia del producto: valiosa y rara hoy en Iberia, pero los grupos japoneses y chinos pueden igualarla en pocos ciclos de "
     "producto → <b>ventaja temporal</b>.</p>"
     "<p>(c) Red de instaladores: valiosa (el 92% de las ventas pasa por instaladores y distribuidores), rara, difícil de imitar (dependencia de la "
     "trayectoria desde 1987 y complejidad social: confianza y un programa de puntos) y organizada → <b>ventaja sostenible</b> en Iberia. Fuera casi "
     "no existe (35, 22 y 0 instaladores).</p>"
     "<p>(d) Climas del Norte: valioso y raro (una red de promotores), pero la empresa no está organizada para explotarlo: un producto que no encaja "
     "y decisiones tomadas en Paterna → <b>ventaja no explotada</b>.</p>"),
    ("Construye un DAFO cruzado de Termoibérica con una estrategia por celda, usando los datos del caso.",
     "<p><b>F</b>: 23% de cuota en Iberia, 1.400 instaladores, margen del 9,8% por encima de la media europea. <b>D</b>: 9,9% de las ventas fuera "
     "(plan 18%), plazo de entrega de 12 semanas a Chile, decisiones centralizadas. <b>O</b>: subvenciones de la UE a la rehabilitación, normas de "
     "eficiencia energética en Chile. <b>A</b>: rivales asiáticos un 20% más baratos en Iberia y un 35% más baratos en México.</p>"
     "<p><b>FO</b>: usar el modelo de instaladores para captar la demanda de rehabilitación subvencionada en Iberia y los programas de eficiencia de "
     "Chile. <b>FA</b>: defender Iberia con servicio e instalación certificada, no con precio. <b>DO</b>: tener repuestos en Santiago y certificar "
     "instaladores locales para que la regulación chilena se convierta en una oportunidad. <b>DA</b>: donde la presión en costes es extrema y el "
     "producto no encaja (México), reducir la exposición: reenfocar la gama o salir.</p>"),
    ("Mesa Viva (ficticia) vende una mesa a 400 €. Coste por mesa por actividad: logística interna 40 €, operaciones 150 €, logística externa 60 €, "
     "marketing y ventas 50 €, servicio 10 €, actividades de apoyo 40 €. Su rival de referencia, al mismo precio: logística interna 35 €, operaciones "
     "120 €, logística externa 40 €, marketing y ventas 50 €, servicio 10 €, apoyo 45 €. ¿Dónde está la brecha y qué harías?",
     "<p>Coste de Mesa Viva = 40 + 150 + 60 + 50 + 10 + 40 = 350 € → margen 50 € (12,5%). Rival = 35 + 120 + 40 + 50 + 10 + 45 = 300 € → margen "
     "100 € (25%).</p>"
     "<p>Brecha de 50 €: operaciones 30 € (60%), logística externa 20 € (40%), logística interna 5 €, apoyo −5 €. La respuesta no es «recortar "
     "costes en todas partes»: hay que centrarse en operaciones (eficiencia de la planta, OEE, distribución en planta) y en logística externa "
     "(muebles desmontados, planificación de rutas). Cerrar ambas brechas duplica el margen hasta el 25%; gastar un poco más en apoyo, como hace "
     "el rival, puede ser parte de cómo lo consigue.</p>"),
    ("Sitúa tres negocios de un grupo de equipos energéticos en la matriz ADL y da a cada uno una estrategia: (a) electrolizadores de hidrógeno, "
     "sector nuevo, posición débil; (b) calderas de gas, sector en declive, posición fuerte; (c) bombas de calor, sector en crecimiento, posición "
     "favorable.",
     "<p>(a) Nuevo × débil → <b>zona II</b>: desarrollo selectivo; demostrar la viabilidad con un socio o un piloto y un plazo, porque carga con "
     "riesgo sectorial y competitivo a la vez.</p>"
     "<p>(b) Declive × fuerte → <b>zona II</b>, en el borde de la zona I: generar caja, invertir solo en mantenimiento y preparar la salida a medida "
     "que la regulación elimina las calderas.</p>"
     "<p>(c) Crecimiento × favorable → <b>zona I</b>: desarrollo natural; invertir para crecer con el mercado y subir a una posición fuerte, con "
     "la caja de las calderas.</p>"),
]
