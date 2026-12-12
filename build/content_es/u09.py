"""Unidad 9: salir al exterior, estrategia internacional (módulo 9: Amazon en mercados emergentes; caso de clase Termoibérica)."""
from svg import Svg, TONES, text_width

N = 9
TITLE = "Salir al exterior: estrategia internacional"
SHORT = "Estrategia internacional"

INTRO = [
    "El módulo 9 del curso (caso: Amazon en los mercados emergentes) y el caso de clase Termoibérica tratan la misma decisión: por qué "
    "salir al exterior, adónde, con qué estrategia internacional y cómo entrar. En el examen suele llevar las preguntas de más peso: "
    "explicar la matriz de internacionalización y situar a la empresa, comparar modos de entrada, juzgar si un país merece la pena.",
    "Las herramientas encajan en secuencia. Los motivos y los riesgos dicen por qué (9.1); la matriz de presión por reducir costes frente "
    "a adaptación local dice qué estrategia (9.2); los modos de entrada dicen cómo (9.3); CAGE mide lo lejos que está de verdad cada país "
    "(9.4); ADDING comprueba si salir fuera crea valor (9.5); la visión regional y los tests RATs y CATs dicen si las capacidades viajan (9.6).",
    "El marco de entrada en mercados añade las cifras: tamaño y crecimiento del mercado, competidores y su reacción, barreras y riesgo país, "
    "recursos de la empresa y la economía de la decisión (inversión inicial, plazo de recuperación, cuota esperada), y termina en la forma "
    "de salir al mercado: crecimiento orgánico, alianza o empresa mixta, adquisición, o licencia y franquicia. Termoibérica es el ejemplo "
    "que recorre la unidad: México (adquisición), Chile (filial propia) y Marruecos (empresa mixta al 50%).",
]

KEYWORDS = [
    ("Multinacional", "empresa que opera en dos o más países y los gestiona para maximizar el beneficio del grupo en su conjunto."),
    ("Presión por reducir costes", "la fuerza con que la competencia en precio empuja hacia productos estándar, escala y localizaciones baratas; el eje vertical de la matriz."),
    ("Presión por adaptación local", "cuánto exigen clientes, normas, canales y gobiernos una oferta distinta en cada país; el eje horizontal."),
    ("Industria global / multidoméstica", "global cuando la posición de una empresa en un país depende de su posición en otros; multidoméstica cuando cada país compite por separado."),
    ("Modo de entrada", "cómo entra la empresa en un país: exportación, licencia o franquicia, alianza o empresa mixta, filial 100%."),
    ("Deslocalización y externalización (offshoring y outsourcing)", "llevar una actividad a otro país, y contratarla con otra empresa; las dos pueden combinarse."),
    ("CAGE", "distancia cultural, administrativa, geográfica y económica entre dos países."),
    ("ADDING", "seis formas en que salir al exterior puede crear valor: aumentar el volumen, disminuir costes, diferenciar, mejorar el atractivo de la industria, normalizar el riesgo, generar conocimiento."),
]

SM_BIG = dict(
    title="La pregunta internacional en cinco pasos",
    sm=[
        "<b>Por qué</b>: motivos con una cifra (cuota nacional, diferencia de precio, concentración) y los riesgos de cada país con su solución (9.1.1); ADDING comprueba el valor (9.5.1).",
        "<b>Adónde</b>: tamaño y crecimiento del mercado, descontados por la distancia CAGE (9.4.1); región a región antes de ir a lo global (9.6.1).",
        "<b>Qué estrategia</b>: situar la industria y cada país en presión por costes × adaptación local; nombrar la estrategia, qué estandarizar y qué adaptar (9.2.1).",
        "<b>Cómo entrar</b>: exportación, licencia o franquicia, empresa mixta o filial propia, comparadas en control, compromiso, velocidad y riesgo, más el plazo de recuperación (9.3.1).",
        "<b>Con qué</b>: ¿son las capacidades relevantes, apropiables y transferibles (RATs)? ¿Qué aportan los socios y las adquisiciones (CATs)? (9.6.1)",
    ],
    rule="Por qué → adónde → qué estrategia → cómo entrar → con qué capacidades.",
)


def _tone(t):
    return TONES[t][0], TONES[t][1]


def _c(fmt, v):
    """Número con coma decimal (formato español)."""
    return (fmt % v).replace(".", ",")


# ------------------------------------------------------------------ 9.1 motives and risks
def fig_motives():
    s = Svg(640, 332, "Motivos de Termoibérica para salir al exterior a la izquierda y las cuatro familias de riesgo internacional con su "
                      "solución a la derecha, que alimentan el plan de 2022 en el centro; abajo, un choque de divisa en México calculado.")
    s.text(104, 16, "Por qué salir fuera", size=11.5, bold=True, color="green")
    s.text(536, 16, "Riesgos y cómo se corrigen", size=11.5, bold=True, color="red")
    motives = [("Mercado nacional saturado", "23% de Iberia; el crecimiento depende de subvenciones"),
               ("Presión de precios local", "grupos japoneses y chinos un 20% más baratos"),
               ("Riesgo de concentración", "Iberia = 192 / 213 = 90% de las ventas de 2026"),
               ("Localización y aprendizaje", "montaje local sin aranceles; aprender de refrigeración")]
    risks = [("Político", "disturbios, normas arbitrarias → diversificar, socios locales"),
             ("Económico", "falsificaciones, piratería → proteger la PI y el canal"),
             ("Divisa", "peso y dírham frente al euro → costes en moneda local"),
             ("Gestión", "cultura, idioma, renta → directivos locales")]
    for i, (t, d) in enumerate(motives):
        y = 26 + i * 52
        s.box(14, y, 180, 46, d, tone="green", title=t, size=10, title_size=10.5)
        s.line(194, y + 23, 210, y + 23, color="green", sw=1.4)
    for i, (t, d) in enumerate(risks):
        y = 26 + i * 52
        s.box(446, y, 180, 46, d, tone="red", title=t, size=10, title_size=10.5)
        s.line(446, y + 23, 430, y + 23, color="red", sw=1.4)
    s.line(210, 49, 210, 205, color="green", sw=1.4)
    s.line(430, 49, 430, 205, color="red", sw=1.4)
    s.box(244, 92, 152, 70, "Plan 2022: 30% de los ingresos fuera de Iberia en 2027", tone="solid_blue", size=11, bold=True)
    s.arrow(210, 127, 243, 127, color="green", sw=1.6)
    s.arrow(430, 127, 397, 127, color="red", sw=1.6)
    s.text(320, 182, "los motivos empujan,", size=10, color="muted", italic=True)
    s.text(320, 196, "los riesgos amenazan:", size=10, color="muted", italic=True)
    s.text(320, 214, "ir donde los riesgos sean gestionables", size=10, color="muted", italic=True)
    # currency worked example
    s.line(14, 236, 626, 236, color="light")
    s.text(14, 252, "Riesgo de divisa, calculado: México", size=11, anchor="start", bold=True)
    s.box(14, 262, 140, 58, "México vende **250 M MXN** al año", tone="grey", size=10.5)
    s.box(196, 258, 196, 28, "a 20 MXN/€ = **12,5 M€**", tone="green", size=10.5)
    s.box(196, 296, 196, 28, "euro +15%: 23 MXN/€ = **10,9 M€**", tone="red", size=10.5)
    s.line(154, 291, 174, 291, color="muted", sw=1.4)
    s.path("M174,291 L174,272 L195,272", color="muted", head="end")
    s.path("M174,291 L174,310 L195,310", color="muted", head="end")
    s.box(430, 258, 196, 66, "**−13%** en euros con los mismos clientes. Solución: montar o comprar en pesos (cobertura natural).", tone="orange", size=10.5)
    s.arrow(392, 272, 429, 272, color="green")
    s.arrow(392, 310, 429, 310, color="red")
    return s.render()


def fig_offshore():
    s = Svg(640, 282, "Cascada de la deslocalización: una pieza que cuesta 100 euros en casa se ofrece a 70 fuera, pero el transporte y los "
                      "aranceles (+8), la coordinación (+5), el inventario extra (+3), la calidad y la protección de la PI (+4) y la subida "
                      "salarial (+5) la llevan a 95.")
    base, sc, slot, x0, bw = 236, 1.9, 75, 26, 50

    def y(v):
        return base - v * sc
    cols = [("Coste\nnacional", 0, 100, "#576274", "100 €"), ("Oferta\nexterior", 0, 70, "#2f5bd3", "70 €"),
            ("Transporte,\naranceles", 70, 78, "#b03a3a", "+8"), ("Coordinación,\nviajes", 78, 83, "#b03a3a", "+5"),
            ("Stock extra\n(plazo largo)", 83, 86, "#b03a3a", "+3"), ("Calidad,\nprotección PI", 86, 90, "#b03a3a", "+4"),
            ("Subida salarial\n(2 años)", 90, 95, "#b03a3a", "+5"), ("Coste\nreal", 0, 95, "#b8460f", "95 €")]
    for i, (lab, lo, hi, c, val) in enumerate(cols):
        x = x0 + i * slot
        s.rect(x, y(hi), bw, (hi - lo) * sc, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + bw / 2, y(hi) - 6, val, size=11, bold=True, color="red" if val.startswith("+") else "fg")
        if 1 <= i <= 6:
            s.line(x + bw, y(hi), x + slot, y(hi), color="muted", dash="3 2")
        for j, ln in enumerate(lab.split("\n")):
            s.text(x + bw / 2, base + 15 + j * 12, ln, size=9.5, color="muted")
    s.line(x0 - 6, base, x0 + 7 * slot + bw + 6, base, color="muted")
    s.text(232, 22, "Ahorro visible: 100 → 70 = 30%.", size=11, color="blue", bold=True, anchor="start")
    s.text(232, 38, "Ahorro real con costes ocultos: 100 → 95 = 5%.", size=11, color="orange", bold=True, anchor="start")
    return s.render()


def mini_motives():
    s = Svg(200, 110, "Una balanza con los motivos en el platillo izquierdo, más pesado, y los riesgos en el derecho.")
    s.polygon([(100, 50), (88, 96), (112, 96)], fill="light", stroke="muted")
    s.line(30, 58, 170, 42, color="fg", sw=2.2)
    s.line(30, 58, 30, 70, color="muted")
    s.line(170, 42, 170, 54, color="muted")
    s.path("M8,70 Q30,86 52,70 Z", color="green", fill="green_s", sw=1.4)
    s.path("M148,54 Q170,70 192,54 Z", color="red", fill="red_s", sw=1.4)
    s.text(30, 100, "motivos", size=10, color="green", bold=True)
    s.text(170, 84, "riesgos", size=10, color="red", bold=True)
    s.text(6, 22, "escala, coste,", size=9, color="green", anchor="start")
    s.text(6, 33, "reparto del riesgo", size=9, color="green", anchor="start")
    s.text(196, 12, "políticos,", size=9, color="red", anchor="end")
    s.text(196, 23, "divisa, cultura", size=9, color="red", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 9.2 matrix
def fig_matrix():
    s = Svg(640, 366, "Matriz de internacionalización: presión por reducir costes frente a presión por adaptación local, con los cuadrantes "
                      "de estandarización global, transnacional, internacional y multidoméstica. México y Marruecos están altos en las dos "
                      "presiones y Chile en medio; la estrategia internacional de facto de Termoibérica pasa a transnacional en 2027.")
    X0, Y0, W, H = 92, 24, 316, 300
    # neutral quadrants are drawn as a frame of lines; only the two quadrants the move connects are filled
    s.line(X0, Y0, X0 + W, Y0, color="line", sw=1)
    s.line(X0 + W, Y0, X0 + W, Y0 + H, color="line", sw=1)
    s.line(X0, Y0 + H, X0 + W, Y0 + H, color="line", sw=1)
    s.line(X0, Y0, X0, Y0 + H, color="line", sw=1)
    s.line(X0 + W / 2, Y0, X0 + W / 2, Y0 + H, color="line", sw=1)
    s.line(X0, Y0 + H / 2, X0 + W, Y0 + H / 2, color="line", sw=1)
    for c, r, f, st in [(1, 0, "green_s", "green"), (0, 1, "orange_s", "orange")]:
        s.rect(X0 + c * W / 2, Y0 + r * H / 2, W / 2, H / 2, fill=f, stroke=st, rx=0, sw=1)
    s.text(X0 + 8, Y0 + 18, "Estandarización global", size=11, anchor="start", bold=True)
    s.text(X0 + 8, Y0 + 32, "farmacia, chips, Lenovo", size=9.5, anchor="start", color="muted")
    s.text(X0 + W / 2 + 8, Y0 + 18, "Transnacional", size=11, anchor="start", bold=True, color="green")
    s.text(X0 + W / 2 + 8, Y0 + 32, "ABB, P&G", size=9.5, anchor="start", color="muted")
    s.text(X0 + 8, Y0 + H - 22, "Internacional", size=11, anchor="start", bold=True, color="orange")
    s.text(X0 + 8, Y0 + H - 8, "Ikea, Rolex, Starbucks", size=9.5, anchor="start", color="muted")
    s.text(X0 + W - 8, Y0 + H - 22, "Multidoméstica", size=11, anchor="end", bold=True)
    s.text(X0 + W - 8, Y0 + H - 8, "Nestlé, Unilever, Philips", size=9.5, anchor="end", color="muted")

    def pt(local, cost):
        return X0 + local / 5 * W, Y0 + H - cost / 5 * H
    for name, lv, cv in [("México", 4.1, 4.6), ("Marruecos", 3.7, 3.9), ("Chile", 2.5, 2.5)]:
        x, y = pt(lv, cv)
        s.circle(x, y, 6.5, fill="#17202e", stroke="#ffffff", sw=1.5)
        if name == "Chile":
            s.text(x + 10, y - 8, name, size=10.5, anchor="start", bold=True)
        else:
            s.text(x + 10, y + 4, name, size=10.5, anchor="start", bold=True)
    s.pill(171, 237, "Termoibérica 2024–26", tone="orange", size=10, anchor="middle")
    s.pill(X0 + W / 2 + 4, 119, "2027: transnacional", tone="solid_green", size=10)
    # the move ends 1 px short of the transnational quadrant; the pill sits just inside it
    s.path("M171,236 L171,128.5 L%s,128.5" % (X0 + W / 2 - 1), color="green", sw=1.8, head="end")
    s.text(178, 204, "réplica de\nEspaña", size=9.5, anchor="start", color="orange", italic=True)
    # axes
    s.arrow(40, Y0 + H, 40, Y0, color="muted", sw=1.2)
    s.vtext(26, Y0 + H / 2, "Presión por reducir costes", size=11)
    s.text(X0 - 6, Y0 + 10, "alta", size=10, anchor="end", color="muted")
    s.text(X0 - 6, Y0 + H - 2, "baja", size=10, anchor="end", color="muted")
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0, Y0 + H + 30, "baja", size=10, anchor="start", color="muted")
    s.text(X0 + W, Y0 + H + 30, "alta", size=10, anchor="end", color="muted")
    s.text(X0 + W / 2, Y0 + H + 32, "Presión por adaptación local", size=11, bold=True)
    # evidence panel
    rx, rw = 426, 204
    s.text(rx + rw / 2, 18, "Evidencia del caso", size=11.5, bold=True)
    s.box(rx, 28, rw, 76, "Coste: rivales asiáticos un 35% más baratos, con fábrica en la región. Adaptar: red de 127 V / 60 Hz, "
          "certificado NOM, demanda de frío.", tone="white", title="México: 52% del plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 110, rw, 70, "Coste: aranceles altos al producto acabado. Adaptar: el socio quiere una gama económica; compradores "
          "sensibles al precio.", tone="white", title="Marruecos: 28% del plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 186, rw, 56, "Medio en ambas: normas de eficiencia estrictas, producto apto para inviernos fríos; fallos de servicio.",
          tone="white", title="Chile: 68% del plan", size=9.5, title_size=10.5, align="start")
    s.box(rx, 248, rw, 90, "Estandarizar la plataforma de componentes, la marca, la calidad y el programa de instaladores; adaptar gama, "
          "montaje y servicio país por país.", tone="green", title="Recomendación desde 2027", size=10, title_size=10.5, align="start")
    return s.render()


def fig_industries():
    s = Svg(640, 292, "Industrias globales frente a multidomésticas: estructura de la oferta frente a accesibilidad del mercado. Aviones, "
                      "construcción naval y automóviles son globales; despachos de abogados, asesoría fiscal, restaurantes y alimentación "
                      "envasada son multidomésticas; las bombas de calor quedan en medio.")
    X0, Y0, W, H = 70, 18, 360, 222
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    # the two zones are unstroked triangles: drawn as paths so the label check uses the real diagonal, not a bounding box
    s.path("M%s,%s L%s,%s L%s,%s Z" % (X0, Y0 + H, X0, Y0 + H * 0.3, X0 + W * 0.62, Y0 + H), color="none", fill="orange_s", sw=0)
    s.path("M%s,%s L%s,%s L%s,%s Z" % (X0 + W, Y0, X0 + W * 0.38, Y0, X0 + W, Y0 + H * 0.7), color="none", fill="blue_s", sw=0)

    def pt(a, b):
        return X0 + a / 5 * W, Y0 + H - b / 5 * H
    pts = [("Aviones", 4.6, 4.7, "end"), ("Construcción naval", 4.0, 4.2, "end"), ("Automóviles", 3.6, 3.7, "end"),
           ("Bombas de calor (el caso)", 2.6, 3.0, "end"), ("Despachos de abogados", 0.8, 2.0, "start"),
           ("Alimentación envasada", 1.6, 1.4, "start"), ("Asesoría fiscal", 0.5, 1.0, "start"), ("Restaurantes", 1.1, 0.6, "start")]
    for name, a, b, side in pts:
        x, y = pt(a, b)
        c = "#2f5bd3" if a + b > 6 else ("#b8460f" if a + b < 4 else "#17202e")
        s.circle(x, y, 5.5, fill=c, stroke="#ffffff", sw=1.4)
        s.text(x + (9 if side == "start" else -9), y + 4, name, size=10, anchor=side, bold=name.startswith("Bombas"))
    s.arrow(X0, Y0 + H + 12, X0 + W, Y0 + H + 12, color="muted", sw=1.2)
    s.text(X0, Y0 + H + 26, "difícil", size=10, anchor="start", color="muted")
    s.text(X0 + W, Y0 + H + 26, "fácil", size=10, anchor="end", color="muted")
    s.text(X0 + W / 2, Y0 + H + 42, "B. Accesibilidad del mercado (barreras, demanda similar)", size=10.5, bold=True)
    s.arrow(52, Y0 + H, 52, Y0, color="muted", sw=1.2)
    s.vtext(38, Y0 + H / 2, "A. Estructura de la oferta: nacional → global", size=10.5)
    rx = 452
    s.box(rx, 18, 178, 92, "Pocos rivales grandes y oferta mundial concentrada en pocos países: cuanto más de ambas, más global.",
          tone="blue", title="A. Estructura de la oferta", size=10, align="start")
    s.box(rx, 118, 178, 92, "Barreras bajas para entrar en cada país y gustos parecidos entre países: cuanto más de ambas, más global.",
          tone="blue", title="B. Accesibilidad del mercado", size=10, align="start")
    s.legend(rx, 232, [("blue", "industria global")], size=10)
    s.text(rx, 248, "→ estrategia global o transnacional", size=9.5, anchor="start", color="muted")
    s.legend(rx, 268, [("orange", "industria multidoméstica")], size=10)
    s.text(rx, 284, "→ estrategia multidoméstica", size=9.5, anchor="start", color="muted")
    return s.render()


def mini_matrix():
    s = Svg(200, 110, "Dos flechas cruzadas para la presión por costes y la adaptación local, con los nombres de las cuatro estrategias en los "
                      "cuadrantes y una flecha curva de internacional a transnacional.")
    s.arrow(100, 104, 100, 6, color="muted", sw=1.3)
    s.arrow(24, 56, 192, 56, color="muted", sw=1.3)
    s.text(106, 14, "coste", size=9, color="muted", anchor="start")
    s.text(190, 68, "adaptación", size=9, color="muted", anchor="end")
    for x, y, t, c in [(58, 34, "Global", "fg"), (146, 34, "Transnac.", "green"), (58, 86, "Internacional", "orange"), (146, 92, "Multidom.", "fg")]:
        s.text(x, y, t, size=9.5, color=c, bold=True)
    s.path("M62,76 Q66,44 118,30", color="green", sw=1.6, head="end", dash="4 2")
    return s.render()


# ------------------------------------------------------------------ 9.3 entry modes
def fig_entry():
    s = Svg(640, 372, "Los modos de entrada como una escalera de propiedad y control frente a inversión y riesgo: exportación, licencia, "
                      "franquicia, alianza estratégica, empresa mixta, filial propia greenfield y adquisición, con las tres entradas de "
                      "Termoibérica destacadas.")
    steps = [("Exportación", "vinos Martín Códax", "grey"), ("Licencia", "patentes, marcas", "grey"),
             ("Franquicia", "McDonald's", "grey"), ("Alianza estratégica", "McDonald's + Coca-Cola", "grey"),
             ("Empresa mixta", "Marruecos 50/50 (caso)", "orange")]
    for i, (t, ex, tone) in enumerate(steps):
        x, y = 34 + i * 86, 296 - i * 46
        s.box(x, y, 132 if i == 4 else 124, 40, ex, tone=tone, title=t, size=9.5, title_size=10.5)
    s.box(464, 66, 166, 40, "Chile (caso)", tone="orange", title="Filial propia: greenfield", size=9.5, title_size=10.5)
    s.box(464, 20, 166, 40, "México (caso)", tone="orange", title="Filial propia: adquisición", size=9.5, title_size=10.5)
    s.box(196, 20, 222, 40, "Compró el 100% de un distribuidor (11 M€): rápido, pero el producto no encajaba.", tone="white", size=9.5, align="start")
    s.arrow(418, 40, 463, 40, color="orange", sw=1.4)
    s.box(196, 66, 222, 40, "Creada desde cero: control total, lenta; entregas a 12 semanas y sin repuestos.", tone="white", size=9.5, align="start")
    s.arrow(418, 86, 463, 86, color="orange", sw=1.4)
    s.box(430, 176, 200, 52, "El socio aporta planta, permisos y red; el control compartido se rompió por la marca y la calidad.", tone="white", size=9.5, align="start")
    s.arrow(470, 175, 470, 153, color="orange", sw=1.4)
    s.box(430, 246, 200, 50, "Velocidad: la adquisición es lo más rápido y greenfield lo más lento; con socios, en medio.", tone="grey", size=9.5, align="start")
    s.arrow(10, 340, 10, 20, color="muted", sw=1.2)
    s.vtext(27, 180, "Inversión y riesgo", size=11)
    s.arrow(34, 350, 630, 350, color="muted", sw=1.2)
    s.text(332, 366, "Propiedad y control →", size=11, bold=True)
    return s.render()


def fig_entry_compare():
    s = Svg(640, 244, "Las tres entradas de Termoibérica valoradas en control, compromiso, velocidad, riesgo y conocimiento local, con un "
                      "veredicto para cada una: México, mantener y adaptar la gama; Chile, arreglar el servicio; Marruecos, renegociar la "
                      "empresa mixta.")
    cols = ["Control", "Compromiso", "Velocidad", "Riesgo", "Saber local"]
    x0, cw, gap = 146, 62, 4
    for k, c in enumerate(cols):
        s.text(x0 + k * (cw + gap) + cw / 2, 30, c, size=10, bold=True, color="muted")
    s.text(556, 30, "Veredicto", size=10, bold=True, color="muted")
    rows = [("México", "adquisición, 11 M€", ["Alto", "Alto", "Alta", "Alto", "Alto"], "orange",
             "Modo correcto, producto equivocado: mantener y añadir una gama solo frío."),
            ("Chile", "filial propia", ["Alto", "Medio", "Baja", "Medio", "Bajo"], "green",
             "Modo correcto; arreglar el servicio: stock local de repuestos y director local."),
            ("Marruecos", "empresa mixta 50/50", ["Bajo", "Medio", "Media", "Medio", "Alto"], "red",
             "Renegociar: licenciar al socio una marca económica, o comprarle su parte.")]
    tone_of = {"Alto": "solid_blue", "Alta": "solid_blue", "Medio": "blue", "Media": "blue", "Bajo": "white", "Baja": "white"}
    for i, (c, m, rates, vt, verdict) in enumerate(rows):
        y = 42 + i * 64
        s.box(14, y, 126, 56, m, tone="grey", title=c, size=10, title_size=11.5)
        for k, r in enumerate(rates):
            s.box(x0 + k * (cw + gap), y, cw, 56, r, tone=tone_of[r], size=10.5, bold=r in ("Alto", "Alta"))
        s.box(482, y, 148, 56, verdict, tone=vt, size=9.5, align="start")
    s.text(14, 238, "Control, compromiso y riesgo suben juntos; velocidad y saber local deciden entre modos de control similar.",
           size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


def mini_entry():
    s = Svg(200, 110, "Cuatro barras crecientes: exportación, licencia, empresa mixta y filial propia; más control significa más riesgo.")
    for i, (t, h) in enumerate([("exportar", 16), ("licencia", 32), ("mixta", 50), ("propia", 70)]):
        x = 18 + i * 44
        s.rect(x, 88 - h, 34, h, fill="#2f5bd3", stroke="#2f5bd3", rx=3, opacity=0.35 + 0.18 * i)
        s.text(x + 17, 101, t, size=9, color="fg")
    s.text(10, 14, "más control = más", size=9.5, color="muted", anchor="start")
    s.text(10, 26, "dinero y riesgo", size=9.5, color="muted", anchor="start")
    s.line(8, 88, 192, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.4 CAGE
def fig_cage():
    s = Svg(640, 352, "Distancia CAGE de España a México, Chile y Marruecos en las dimensiones cultural, administrativa, geográfica y "
                      "económica, coloreada baja, media o alta, con evidencia del caso; a la derecha, las industrias a las que más "
                      "perjudica cada distancia.")
    cols = ["España → México", "España → Chile", "España → Marruecos"]
    cx = [124, 246, 368]
    for x, c in zip(cx, cols):
        s.text(x + 58, 28, c, size=10.5, bold=True)
    s.text(561, 28, "Más perjudicadas", size=10.5, bold=True, color="muted")
    rows = [
        ("C", "Cultural", [("Baja", "idioma común; se compra por precio y plazo"), ("Baja", "idioma común; instaladores con otras marcas"),
                           ("Alta", "árabe y francés; socio familiar con otras normas")],
         "idioma e identidad: TV, alimentación, vino"),
        ("A", "Administrativa", [("Media", "el certificado NOM tardó nueve meses"), ("Baja", "normas de eficiencia estrictas, equipos homologados"),
                                 ("Media", "aranceles altos al producto acabado, bajos a piezas")],
         "lo que el Estado ve estratégico: energía, telecomunicaciones, aeroespacial"),
        ("G", "Geográfica", [("Alta", "más de 9.000 km, seis horas de desfase, clima cálido"), ("Alta", "más de 10.000 km, entregas a 12 semanas"),
                             ("Baja", "a dos horas de vuelo desde Valencia")],
         "poco valor por kg, frágil, con servicio: cemento, vidrio"),
        ("E", "Económica", [("Media", "red de 127 V / 60 Hz; sin subvenciones"), ("Baja", "la renta más alta de los tres"),
                            ("Alta", "rentas más bajas, compradores sensibles al precio")],
         "demanda según renta o coste laboral: coches, textil"),
    ]
    tone = {"Baja": "green", "Media": "orange", "Alta": "red"}
    for i, (l, name, cells, hurt) in enumerate(rows):
        y = 40 + i * 64
        s.box(14, y, 104, 58, name, tone="solid_blue", title=l, size=10, title_size=16)
        for x, (lv, ev) in zip(cx, cells):
            s.box(x, y, 116, 58, ev, tone=tone[lv], title=lv, size=9.5, title_size=10)
        s.box(492, y, 138, 58, hurt, tone="white", size=9.5, align="start")
    s.box(14, 304, 616, 40, "Distancia geográfica en euros: el plazo de Chile es de 12 semanas frente a 2 en España, así que 10 semanas extra × "
          "6,1 M€ / 52 = **1,2 M€** de stock inmovilizado en tránsito, antes de las ventas perdidas por falta de repuestos.",
          tone="grey", size=10.5, align="start")
    return s.render()


def mini_cage():
    s = Svg(200, 110, "Cuatro barras de España a Marruecos: cultural alta, administrativa media, geográfica baja, económica alta.")
    s.text(100, 14, "España → Marruecos", size=9.5, bold=True)
    for i, (l, h, c) in enumerate([("C", 60, "#b03a3a"), ("A", 36, "#b8460f"), ("G", 14, "#1f7a4d"), ("E", 54, "#b03a3a")]):
        x = 30 + i * 38
        s.rect(x, 88 - h, 28, h, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 14, 102, l, size=10.5, bold=True)
    s.line(22, 88, 178, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.5 ADDING
def fig_adding():
    s = Svg(640, 356, "Ficha ADDING: cada palanca mueve un término de la ecuación de valor; Ikea, el ejemplo del curso, puntúa alto en "
                      "aumentar volumen, disminuir costes y diferenciar; Termoibérica en 2026 puntúa bajo en casi todas las letras salvo "
                      "generar conocimiento.")
    terms = [("Valor =", None), ("Volumen", "#2f5bd3"), ("× (", None), ("DAP", "#1f7a4d"), ("−", None), ("Coste", "#b8460f"), (")", None),
             ("± riesgo", "#b03a3a"), ("+ conocimiento", "#6b3fb3")]
    x = 72
    for t, c in terms:
        if c:
            w = text_width(t, 12, True) + 18
            s.rect(x, 14, w, 26, fill=c, stroke=c, rx=13)
            s.text(x + w / 2, 31.5, t, size=12, color="#ffffff", bold=True)
        else:
            w = len(t) * 7 + 8
            s.text(x + w / 2, 31.5, t, size=13, bold=True)
        x += w + 6
    s.text(320, 58, "Valor creado fuera: cada letra mueve un término (DAP: disposición a pagar)", size=10, color="muted", italic=True)
    hx = [14, 176, 262, 446]
    for x, h in zip(hx, ["Palanca", "Mueve", "Ikea (curso)", "Termoibérica 2026"]):
        s.text(x, 82, h, size=10.5, anchor="start", bold=True, color="muted")
    rows = [("A", "Aumentar volumen", "Volumen", "#2f5bd3", 4, "el modelo gana márgenes superiores", 2, "+21 M€ (+11%), pero pierde 1,8 M€"),
            ("D", "Disminuir costes", "Coste", "#b8460f", 5, "escala en diseño, compras, logística", 1, "sin compras comunes; adaptar cuesta"),
            ("D", "Diferenciar", "DAP", "#1f7a4d", 4, "lo “sueco” vende fuera", 2, "red de instaladores no transferida"),
            ("I", "Mejorar la industria", "Margen", "#17202e", 1, "industria fragmentada, cambia poco", 1, "pequeño frente a grupos asiáticos"),
            ("N", "Normalizar riesgo", "Riesgo", "#b03a3a", 2, "algo, no es clave", 1, "Iberia aún es el 90% de las ventas"),
            ("G", "Generar conocimiento", "Conocimiento", "#6b3fb3", 2, "algo; podría ser más", 3, "aprende de frío en México")]
    for i, (l, name, mv, c, ik, ikt, tb, tbt) in enumerate(rows):
        y = 90 + i * 43
        s.rect(10, y, 620, 38, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(24, y + 26, l, size=18, bold=True, color=c)
        s.text(44, y + 23, name, size=10.5, anchor="start", bold=True)
        s.pill(176, y + 9, mv, tone="white", size=10, h=20)
        for k in range(5):
            s.circle(270 + k * 13, y + 12, 4.5, fill=c if k < ik else "white", stroke=c, sw=1.2)
        s.text(262, y + 31, ikt, size=9.5, anchor="start", color="muted")
        for k in range(5):
            s.circle(454 + k * 13, y + 12, 4.5, fill=c if k < tb else "white", stroke=c, sw=1.2)
        s.text(446, y + 31, tbt, size=9.5, anchor="start", color="fg")
    return s.render()


def mini_adding():
    s = Svg(200, 110, "Seis fichas con las letras A D D I N G; bajo la A, un aviso de que volumen no es valor.")
    for k, l in enumerate("ADDING"):
        x = 10 + k * 31
        s.rect(x, 22, 27, 34, fill="#2f5bd3" if k else "#b8460f", stroke="#2f5bd3" if k else "#b8460f", rx=4, opacity=0.9)
        s.text(x + 13.5, 45, l, size=14, color="#ffffff", bold=True)
    s.text(23, 74, "volumen ≠ valor", size=9.5, color="orange", bold=True, anchor="start")
    s.text(100, 96, "seis formas de crear valor fuera", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.6 regional, RATs and CATs
def fig_rats():
    s = Svg(640, 344, "Test RATs para tres capacidades que Termoibérica lleva fuera y test CATs para dos capacidades que obtuvo fuera, con "
                      "sí, parcial o no en cada criterio y la acción que pide cada resultado.")
    cx = [242, 312, 382]
    cw = 66

    def head(y, title, cols, arrow_txt):
        s.rect(10, y, 620, 28, fill="#2f5bd3", stroke="#2f5bd3", rx=5)
        s.text(18, y + 18, title, size=11, color="#ffffff", bold=True, anchor="start")
        for x, c in zip(cx, cols):
            s.text(x + cw / 2, y + 18, c, size=9.5, color="#ffffff", bold=True)
        s.text(542, y + 18, arrow_txt, size=10, color="#ffffff", bold=True)

    def row(y, cap, sub, marks, action, atone):
        s.box(14, y, 222, 40, sub, tone="none", title=cap, size=9.5, title_size=10.5, align="start")
        mk = {"sí": "green", "no": "red", "parcial": "orange"}
        for x, m in zip(cx, marks):
            s.pill(x + cw / 2, y + 11, m, tone=mk[m], size=10, anchor="middle")
        s.box(454, y + 2, 176, 36, action, tone=atone, size=9.5, align="start")
        s.line(14, y + 44, 630, y + 44, color="light")

    head(10, "RATs: lo que lleva fuera", ["¿Relevante?", "¿Apropiable?", "¿Transferible?"], "Iberia → exterior")
    row(44, "Ingeniería de calefacción", "relevante en Chile; no en México (pide frío)", ["parcial", "sí", "sí"],
        "Transferir a Chile; diseñar un equipo de frío para México", "blue")
    row(92, "Red de instaladores (1.400)", "formados y fieles durante décadas", ["sí", "sí", "no"],
        "Reconstruir en local: hoy 35, 22 y 0 certificados fuera", "orange")
    row(140, "Marca y estándar de calidad", "el socio quiere una marca económica", ["sí", "parcial", "sí"],
        "Proteger: segunda marca para la gama económica", "blue")
    head(194, "CATs: lo que obtuvo fuera", ["¿Complem.?", "¿Apropiable?", "¿Transferible?"], "exterior → grupo")
    row(228, "Red de promotoras (México)", "comprada con Climas del Norte", ["sí", "parcial", "no"],
        "Asegurar: retener al equipo (31% de rotación) y al dueño", "orange")
    row(276, "Planta y permisos (Marruecos)", "son del socio de la empresa mixta", ["sí", "no", "parcial"],
        "Renegociar la empresa mixta o licenciar la gama económica", "red")
    s.text(14, 336, "No transferible → reconstruir en local; no apropiable → el beneficio se va a socios o imitadores; no relevante → adaptar.",
           size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


def fig_regional():
    s = Svg(640, 300, "Los mercados de Termoibérica en tres bandas de distancia desde Iberia: Marruecos y Francia, cerca; Italia y Alemania, "
                      "en el mismo bloque; México y Chile, en otra región; a la derecha, los bloques comerciales y los argumentos para "
                      "construir una región cada vez.")
    bands = [(14, 92, "green", "Cerca", "a 2 o 3 horas"), (112, 92, "blue", "Mismo bloque", "mercado único UE"),
             (210, 108, "orange", "Otra región", "idioma común, lejos")]
    for x, w, tone, t, sub in bands:
        f, st = _tone(tone)
        s.rect(x, 14, w, 212, fill=f, stroke=st, rx=6, sw=1)
        s.text(x + w / 2, 32, t, size=11, bold=True, color=tone)
        s.text(x + w / 2, 46, sub, size=9, color="muted")
    s.box(20, 58, 80, 70, "empresa mixta; 2,5 M€ en 2026", tone="solid_orange", title="Marruecos", size=9.5, title_size=10.5)
    s.box(20, 138, 80, 48, "sin entrar", tone="white", title="Francia", size=9.5, title_size=10.5)
    s.box(118, 58, 80, 84, "sin entrar; sin aranceles, mismas normas", tone="white", title="Italia, Alemania", size=9.5, title_size=10.5)
    s.box(216, 58, 96, 70, "adquisición; a más de 9.000 km; 12,4 M€", tone="solid_orange", title="México", size=9.5, title_size=10.5)
    s.box(216, 138, 96, 70, "filial; a más de 10.000 km; 6,1 M€", tone="solid_orange", title="Chile", size=9.5, title_size=10.5)
    s.arrow(14, 246, 318, 246, color="muted", sw=1.4)
    s.text(166, 264, "más distancia: más coste de servir y gestionar", size=9.5, color="muted", italic=True)
    s.text(14, 284, "relleno = mercados en los que entró desde Iberia", size=9.5, color="muted", anchor="start")
    rx = 336
    s.box(rx, 14, 294, 82, "Los bloques comerciales reducen aranceles y armonizan normas dentro de una región: el mercado único de la UE, el "
          "T-MEC (México, EE. UU., Canadá), Mercosur, la ASEAN y la Alianza del Pacífico (Chile, Colombia, México, Perú).", tone="blue",
          title="La distancia sigue importando", size=10, align="start")
    s.box(rx, 104, 294, 66, "Tres mercados lejanos a la vez en 2024, dirigidos a tiempo parcial desde Paterna: gestión desbordada, sin "
          "escala regional.", tone="orange", title="Termoibérica", size=10, align="start")
    s.box(rx, 178, 294, 108, "Una región cada vez: consolidar Marruecos como base de montaje cercana para Iberia y el norte de África; hacer "
          "de México el centro para Norteamérica cuando exista una gama de frío; mantener Chile como cabeza de puente basada en el servicio.",
          tone="green", title="Primero, escala regional", size=10, align="start")
    return s.render()


def mini_regional():
    s = Svg(200, 110, "Tres regiones como círculos; la mayoría de los puntos, las ventas de la empresa, están en la región de origen.")
    s.circle(60, 48, 34, fill="blue_s", stroke="blue")
    s.circle(150, 32, 23, fill="white", stroke="line")
    s.circle(152, 84, 18, fill="white", stroke="line")
    for x, y in [(46, 36), (62, 28), (74, 44), (52, 56), (66, 64), (40, 50), (78, 30)]:
        s.circle(x, y, 3, tone="solid_blue")
    s.circle(150, 44, 3, tone="solid_blue")
    s.text(60, 100, "región de origen", size=9.5, color="blue", bold=True)
    s.text(150, 32, "América", size=8.5, color="muted")
    s.text(152, 87, "Asia", size=8.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ backup slides (figs)
def fig_target30():
    """9.1: how far the 2022 target was, worked from Exhibit 1."""
    s = Svg(640, 304, "El objetivo del 30% calculado: con Iberia en 192 millones de euros, el 30% fuera exige 82,3 millones de euros de "
                      "ventas exteriores, 3,9 veces los 21 millones vendidos en 2026; barras apiladas comparan el real de 2026, el plan de "
                      "2026 y el objetivo del 30%.")
    s.box(14, 12, 190, 92, "Iberia **192 M€**; exterior **21,0 M€** (México 12,4, Chile 6,1, Marruecos 2,5); peso exterior 21 / 213 = **9,9%**",
          tone="grey", title="Datos (Anexo 1, 2026)", size=10, align="start", pad=12)
    s.arrow(204, 58, 227, 58, color="muted", sw=1.4)
    s.box(228, 12, 190, 92, "peso exterior = X / (Iberia + X) = 30%, así que X = 0,30 × 192 / 0,70",
          tone="blue", title="Fórmula (Iberia constante)", size=10, align="start", pad=12)
    s.arrow(418, 58, 441, 58, color="muted", sw=1.4)
    s.box(442, 12, 184, 92, "X = **82,3 M€** fuera en 2027: 3,9 × los 21 M€ de 2026, o +61 M€ en un año",
          tone="orange", title="Resultado", size=10, align="start", pad=12)
    s.text(14, 128, "Reparto de los ingresos del grupo (M€)", size=10.5, anchor="start", bold=True, color="muted")
    sc, x0 = 1.5, 124
    bars = [("2026 real", 192, 21.0, "21", "fuera 9,9%", "blue"),
            ("2026 plan", 190, 42.0, "42", "fuera 18,1%", "blue"),
            ("2027 al 30%", 192, 82.3, "82,3", "fuera 30%", "orange")]
    for i, (lab, ib, ab, abt, share, c) in enumerate(bars):
        y = 138 + i * 32
        s.text(x0 - 8, y + 11, lab, size=10.5, anchor="end", valign="middle")
        s.rect(x0, y, ib * sc, 22, fill="#576274", stroke="#576274", rx=2, opacity=0.8)
        s.text(x0 + ib * sc / 2, y + 11, "Iberia %g" % ib, size=10, color="#ffffff", bold=True, valign="middle")
        col = "#2f5bd3" if c == "blue" else "#b8460f"
        s.rect(x0 + ib * sc, y, ab * sc, 22, fill=col, stroke=col, rx=2, opacity=0.9)
        s.text(x0 + ib * sc + ab * sc / 2, y + 11, abt, size=10, color="#ffffff", bold=True, valign="middle")
        s.text(x0 + (ib + ab) * sc + 8, y + 11, share, size=10.5, anchor="start", valign="middle", bold=True,
               color="orange" if c == "orange" else "fg")
    s.box(14, 244, 612, 52, "**Qué significa**: el motivo era sólido (90% de las ventas en una región), pero el objetivo pedía casi\n"
                            "cuatro veces las ventas exteriores en un solo año. Un objetivo creíble sale de lo que la ejecución puede\n"
                            "dar: 28 M€ en 2027, 28 / (192 + 28) = 12,7% del grupo.", tone="green", size=10, align="start", pad=16)
    return s.render()


def fig_split():
    """9.2: the transnational split, activity by activity."""
    s = Svg(640, 334, "Estrategia transnacional para Termoibérica, actividad a actividad de la cadena de valor: plataforma, marca, calidad "
                      "mínima y programa de instaladores se estandarizan en la sede; las compras quedan en medio; montaje, gama, precio, "
                      "canal y servicio se adaptan en cada país.")
    TX0, TX1 = 204, 412
    s.text(14, 20, "Actividad (cadena de valor)", size=10.5, anchor="start", bold=True, color="muted")
    s.text(TX0, 20, "Estandarizar (sede)", size=10.5, anchor="start", bold=True, color="blue")
    s.text(TX1, 20, "Adaptar (país)", size=10.5, anchor="end", bold=True, color="orange")
    s.text(428, 20, "Termoibérica desde 2027", size=10.5, anchor="start", bold=True, color="muted")
    rows = [("Plataforma (tecnología)", 0.06, "una plataforma: compresor, intercambiador, control"),
            ("Marca, calidad mínima", 0.12, "una marca y un estándar mínimo en todas partes"),
            ("Programa de instaladores", 0.24, "un diseño; certificación local (hoy 57)"),
            ("Compra de componentes", 0.5, "piezas comunes compradas en central; proveedores regionales para México"),
            ("Montaje", 0.74, "Paterna, y montaje local en Marruecos para evitar aranceles"),
            ("Servicio y repuestos", 0.82, "repuestos en Santiago: plazo 12 → 4 sem."),
            ("Gama de producto", 0.88, "equipo solo frío para México; gama económica en Marruecos"),
            ("Precio y canal", 0.94, "promotoras en México, instaladores en Chile, hogares en Marruecos")]
    for i, (act, p, ev) in enumerate(rows):
        y = 30 + i * 34
        s.rect(10, y, 620, 30, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(18, y + 15, act, size=10.5, anchor="start", bold=True, valign="middle")
        s.line(TX0, y + 15, TX1, y + 15, color="line", sw=1.4)
        s.line(TX0, y + 10, TX0, y + 20, color="line", sw=1.2)
        s.line(TX1, y + 10, TX1, y + 20, color="line", sw=1.2)
        s.line((TX0 + TX1) / 2, y + 12, (TX0 + TX1) / 2, y + 18, color="line", sw=1)
        cx = TX0 + p * (TX1 - TX0)
        fill = "#2f5bd3" if p < 0.4 else ("#b8460f" if p > 0.6 else "#6b3fb3")
        s.circle(cx, y + 15, 6.5, fill=fill, stroke="#ffffff", sw=1.5)
        txt = ev if text_width(ev, 9.5) < 194 else _wrap2(ev, 194, 9.5)
        s.text(428, y + 15, txt, size=9.5, anchor="start", valign="middle", color="fg", lh=1.15)
    s.text(320, 322, "Transnacional no es el término medio: son los dos extremos a la vez, elegidos actividad a actividad.",
           size=10.5, color="green", bold=True)
    return s.render()


def _wrap2(t, width, size):
    """Split a short note into at most two lines that fit width."""
    words, a = t.split(" "), ""
    for k, w in enumerate(words):
        cand = (a + " " + w).strip()
        if text_width(cand, size) > width:
            return a + "\n" + " ".join(words[k:])
        a = cand
    return a


def fig_payback():
    """9.3: Mexico's acquisition, payback worked."""
    s = Svg(640, 272, "Beneficio acumulado de México tras pagar 11 millones de euros: con el plan (24 millones de euros de ventas al 8%) se "
                      "recupera en 5,7 años; con el margen de 2026, del −8,5% sobre 12,4 millones, no se recupera nunca.")
    X0, X1, Y0, Y1 = 62, 392, 14, 240
    per = (X1 - X0) / 8

    def Y(v):
        return 60 - v * 9
    s.line(X0, Y1, X1, Y1, color="light", sw=1)
    s.line(X0, Y0, X0, Y1, color="muted", sw=1.2)
    s.line(X0, Y(0), X1, Y(0), color="muted", sw=1.2)
    for v, t in [(5, "+5 M€"), (0, "0"), (-11, "−11 M€"), (-20, "−20 M€")]:
        s.line(X0 - 4, Y(v), X0, Y(v), color="muted", sw=1)
        s.text(X0 - 7, Y(v), t, size=10, anchor="end", valign="middle", color="muted")
    for k in range(9):
        s.text(X0 + k * per, 253, str(k), size=10, color="muted")
    s.text((X0 + X1) / 2, 268, "años desde la compra", size=10, color="muted")
    s.line(X0, Y(-11), X1, Y(-11 + 1.92 * 8), color="green", sw=2.2)
    s.line(X0, Y(-11), X1, Y(-11 - 1.054 * 8), color="red", sw=2.2)
    pb = 11 / 1.92
    px = X0 + pb * per
    s.line(px, Y(0), px, Y1, color="green", sw=1, dash="3 3")
    s.circle(px, Y(0), 4.5, fill="#1f7a4d", stroke="#ffffff", sw=1.2)
    s.text(px - 8, Y(0) - 9, "payback: 5,7 años", size=10.5, anchor="end", bold=True, color="green")
    s.circle(X0, Y(-11), 4.5, fill="#17202e", stroke="#ffffff", sw=1.2)
    s.text(70, 28, "plan: 24 M€ al 8%", size=10, anchor="start", color="green", bold=True)
    s.text(70, 41, "= +1,92 M€ al año", size=10, anchor="start", color="green")
    s.text(70, 212, "2026: 12,4 M€ al −8,5%", size=10, anchor="start", color="red", bold=True)
    s.text(70, 225, "= −1,05 M€ al año: nunca", size=10, anchor="start", color="red")
    s.box(410, 12, 220, 76, "= inversión / beneficio anual\n= 11 / (24 × 8%) = 11 / 1,92\n= **5,7 años**",
          tone="blue", title="Plazo de recuperación (5.4.1)", size=10, align="start", pad=12)
    s.box(410, 96, 220, 66, "11 / 5 = 2,2 M€ al año: 27,5 M€ de ventas al 8%, o un margen del 9,2% sobre 24 M€",
          tone="grey", title="Para recuperar en 5 años", size=10, align="start", pad=12)
    s.box(410, 170, 220, 90, "los 11 M€ (39% del presupuesto de 28 M€) solo se recuperan con margen: una gama de frío que encaje y un "
                             "tope a los descuentos, no más volumen", tone="orange", title="Qué significa", size=10, align="start", pad=12)
    return s.render()


def fig_transit():
    """9.4: geographic distance turned into working capital."""
    s = Svg(640, 282, "Stock inmovilizado por plazos de entrega largos: las ventas semanales por las semanas extra frente a las dos de Iberia "
                      "dan 0,95 millones de euros en México, 1,17 millones en Chile y 0,14 millones en Marruecos, 2,27 millones en total; "
                      "un stock en Santiago libera 0,94 millones.")
    s.text(320, 18, "Stock en tránsito = ventas semanales × semanas extra de plazo (Iberia: 2 semanas)", size=11, bold=True)
    cols = [(22, "País", "start"), (150, "Ventas M€", "middle"), (232, "Semanal (÷ 52)", "middle"),
            (312, "Plazo", "middle"), (382, "Semanas extra", "middle"), (428, "Inmovilizado (M€)", "start")]
    for x, t, a in cols:
        s.text(x, 44, t, size=10, bold=True, color="muted", anchor=a)
    rows = [("México", 12.4, 6, "orange"), ("Chile", 6.1, 12, "red"), ("Marruecos", 2.5, 5, "orange")]
    for i, (c, sales, lt, tone) in enumerate(rows):
        y = 54 + i * 40
        s.rect(10, y, 620, 34, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        cy = y + 17
        s.text(22, cy, c, size=11, anchor="start", bold=True, valign="middle")
        s.text(150, cy, _c("%.1f", sales), size=10.5, valign="middle")
        s.text(232, cy, _c("%.2f", sales / 52), size=10.5, valign="middle")
        s.text(312, cy, "%d semanas" % lt, size=10.5, valign="middle")
        s.text(382, cy, "%d − 2 = %d" % (lt, lt - 2), size=10.5, valign="middle")
        v = sales / 52 * (lt - 2)
        f, st = _tone(tone)
        s.rect(428, y + 8, v * 110, 18, fill=st, stroke=st, rx=3, opacity=0.85)
        s.text(428 + v * 110 + 6, cy, _c("%.2f", v) + " M€", size=10.5, anchor="start", valign="middle", bold=True)
    s.text(22, 186, "Total fuera: 2,27 M€ inmovilizados, un 11% de los 21 M€ vendidos fuera, antes de las ventas perdidas sin repuestos.",
           size=10.5, anchor="start", bold=True)
    s.box(10, 200, 620, 72, "Con repuestos y equipos en stock en Santiago, el plazo de Chile baja de 12 a 4 semanas (objetivo del\n"
                            "cuadro de mando): 2 semanas extra en vez de 10, así que 6,1 / 52 × 2 = **0,23 M€** inmovilizados.\n"
                            "El stock local libera **0,94 M€** y recupera pedidos rechazados por retrasos en la entrega.",
          tone="green", title="La solución, calculada: Chile", size=10, align="start", pad=12)
    return s.render()


def fig_volume_value():
    """9.5: A for volume against value, from Exhibit 1."""
    s = Svg(640, 292, "Beneficio operativo fuera en 2026: México menos 1,05, Chile menos 0,20 y Marruecos menos 0,53 millones de euros, menos "
                      "1,77 en total, frente a más 2,12 millones si los mismos 21 millones de euros ganaran el margen del 10,1% de Iberia.")
    s.text(320, 18, "Valor = volumen × (DAP − coste): el término del margen decide el signo", size=11.5, bold=True)
    ZX, sc = 388, 70
    rows = [("México", "12,4 × −8,5%", -1.054, "red", False),
            ("Chile", "6,1 × −3,2%", -0.195, "red", False),
            ("Marruecos", "2,5 × −21,0%", -0.525, "red", False),
            ("Exterior, 2026", "21,0 × −8,4%", -1.774, "solid_red", True),
            ("Los mismos 21 M€ al margen de Iberia", "21,0 × 10,1%", 2.121, "green", True)]
    s.line(ZX, 32, ZX, 206, color="muted", sw=1.2)
    s.text(ZX, 216, "0", size=10, color="muted")
    for i, (lab, form, v, tone, b) in enumerate(rows):
        y = 34 + i * 34
        if i == 4:
            s.line(14, y - 5, 626, y - 5, color="light")
        s.text(14, y + 10, lab, size=10.5, anchor="start", bold=True, valign="middle")
        s.text(14 + text_width(lab, 10.5, True) + 8, y + 10, form, size=10, anchor="start", valign="middle", color="muted")
        f, st, _ = TONES[tone]
        w = abs(v) * sc
        s.rect(ZX - w if v < 0 else ZX, y, w, 20, fill=st, stroke=st, rx=3, opacity=0.85)
        lab_v = ("−%s M€" % _c("%.2f", abs(v))) if v < 0 else ("+%s M€" % _c("%.2f", v))
        if v < 0:
            s.text(ZX - w - 6, y + 10, lab_v, size=10.5, anchor="end", valign="middle", bold=True, color="red")
        else:
            s.text(ZX + w + 6, y + 10, lab_v, size=10.5, anchor="start", valign="middle", bold=True, color="green")
    s.box(14, 226, 300, 58, "+21 M€ de ventas = +11% sobre los 192 M€ de Iberia: la letra A puntúa en volumen.",
          tone="blue", title="A: volumen", size=10, align="start", pad=12)
    s.box(326, 226, 300, 58, "−1,77 M€ al año en vez de +2,12 M€: 3,9 M€ al año de valor perdido. Primero el margen, luego el volumen.",
          tone="red", title="Valor: margen", size=10, align="start", pad=12)
    return s.render()


def fig_installers():
    """9.6: rebuilding a capability that fails 'transferable'."""
    s = Svg(640, 304, "Instaladores necesarios fuera para el plan de 2026 si un instalador fuera vende la mitad que en Iberia: México 350 "
                      "frente a 35 hoy, Chile 131 frente a 22, Marruecos 131 frente a 0; 612 frente a 57 en total.")
    s.box(14, 12, 190, 70, "192 M€ con 1.400 instaladores = **137.000 €** de ventas por instalador", tone="grey", title="Iberia hoy", size=10, align="start", pad=12)
    s.arrow(204, 47, 227, 47, color="muted", sw=1.4)
    s.box(228, 12, 190, 70, "fuera, un instalador vende la mitad: **69.000 €** (ilustrativo)", tone="orange", title="Supuesto", size=10, align="start", pad=12)
    s.arrow(418, 47, 441, 47, color="muted", sw=1.4)
    s.box(442, 12, 184, 70, "= ventas previstas en 2026 / 69.000 € por instalador", tone="blue", title="Instaladores necesarios", size=10, align="start", pad=12)
    sc, x0 = 0.86, 150
    rows = [("México", "plan 24 M€", 350, 35), ("Chile", "plan 9 M€", 131, 22), ("Marruecos", "plan 9 M€", 131, 0)]
    for i, (c, pl, need, now) in enumerate(rows):
        y = 100 + i * 46
        s.text(14, y + 13, c, size=11, anchor="start", bold=True, valign="middle")
        s.text(14, y + 28, pl, size=10, anchor="start", valign="middle", color="muted")
        s.rect(x0, y + 2, need * sc, 15, fill="blue_s", stroke="blue", rx=3)
        s.text(x0 + need * sc + 6, y + 9.5, "%d necesarios" % need, size=10.5, anchor="start", valign="middle", bold=True, color="blue")
        if now:
            s.rect(x0, y + 21, now * sc, 15, fill="#b8460f", stroke="#b8460f", rx=3, opacity=0.9)
        else:
            s.line(x0, y + 21, x0, y + 36, color="orange", sw=2)
        s.text(x0 + max(now * sc, 1) + 6, y + 28.5, "%d certificados hoy" % now, size=10.5, anchor="start", valign="middle", color="orange")
    s.text(14, 248, "Total: 612 necesarios para el plan de 42 M€ frente a 57 hoy, unas 11 veces más.", size=10.5, anchor="start", bold=True)
    s.box(14, 258, 612, 40, "Falla en “transferible” → reconstruirla: una academia de instaladores por país, con tiempo y dinero "
                            "presupuestados; el cuadro de mando pide 300 en 2027.", tone="green", size=10, align="start", pad=12)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Por qué salir al exterior y qué puede fallar",
        lead="Una buena respuesta da el motivo con una cifra y los riesgos país por país, cada uno con la forma de gestionarlo.",
        mini=mini_motives(),
        gl="Motivos: localización, escala, reparto del riesgo, innovación inversa. Riesgos: políticos, económicos, de divisa, de gestión.",
        steps=[dict(
            id="u9-motives",
            title="Motivos, riesgos y costes ocultos de la deslocalización",
            kp="Una empresa sale al exterior para <b>optimizar dónde se sitúa cada actividad de la cadena de valor</b> (por desempeño, "
               "coste o riesgo), para crecer más allá de un mercado nacional saturado y repartir sus costes fijos, y para aprender: la "
               "<b>innovación inversa</b> diseña productos en mercados emergentes y los trae de vuelta a casa. Los riesgos son "
               "<b>políticos</b> (disturbios, decisiones arbitrarias, expropiación), <b>económicos</b> (piratería y falsificaciones), "
               "<b>de divisa</b> y <b>de gestión</b> (cultura, idioma, renta, distribución). La deslocalización ahorra en salarios, pero "
               "tiene costes ocultos.",
            fig=fig_motives(),
            ft="Motivos y riesgos de salir fuera, con un choque de divisa",
            cap="Los motivos de Termoibérica (izquierda) y las cuatro familias de riesgo con su solución (derecha), que alimentan el plan "
                "de 2022; abajo, un choque de divisa en México calculado.",
            side=["Lectura horizontal: cada motivo lleva una cifra del caso y cada riesgo su solución; el plan de 2022, en el centro, es lo que ambos alimentan.",
                  "El recuadro de divisa es el patrón de examen: ventas locales ÷ tipo de cambio, antes y después del choque, y después la cobertura.",
                  "La concentración (90% de las ventas en Iberia) es la misma idea que la N de ADDING, normalizar el riesgo (9.5.1)."],
            how=[
                "<b>Motivos con cifras.</b> Termoibérica tenía el 23% del mercado ibérico, los grupos japoneses y chinos entraban un 20% más "
                "baratos y el 90% de sus ventas de 2026 seguía viniendo de España y Portugal (192 / 213): crecimiento, escala y reparto del "
                "riesgo apuntaban fuera. Los ejemplos de localización del curso: laboratorios de investigación donde está el talento (Microsoft "
                "tiene laboratorios fuera, como Cambridge en el Reino Unido y Bangalore), producción donde es barata (las fábricas "
                "subcontratadas de Nike) o cerca del cliente (la planta de Volkswagen en Chattanooga, Tennessee). Innovación inversa: Deere "
                "diseñó tractores más sencillos en Pune (India) para agricultores indios y después los vendió en otros mercados.",
                "<b>Riesgos y cómo se gestionan.</b> El riesgo político se gestiona diversificando mercados, creando coaliciones con los "
                "grupos de interés locales y sentando en el consejo a personas influyentes del país; la salida de Renault de Rusia en 2022, "
                "cediendo su participación en AvtoVAZ por un precio simbólico, muestra lo que está en juego. El riesgo económico y el de "
                "divisa se reducen cuando la cadena de valor se reparte (externalización, deslocalización) y los costes se igualan con los "
                "ingresos en la misma moneda. Las calificaciones de riesgo país (Coface, Euromoney) y el Índice de Percepción de la "
                "Corrupción de Transparency International (0 muy corrupto, 100 muy limpio) ponen cifra al riesgo; los mapas culturales "
                "ayudan con el riesgo de gestión.",
                "<b>La divisa, calculada.</b> Si México vende 250 M MXN a 20 pesos por euro, son 12,5 M€. Si el euro sube a 23 pesos (+15%), "
                "las mismas ventas valen 250 / 23 = <b>10,9 M€</b>, una caída del 13% sin perder un solo cliente. Montar o comprar "
                "componentes en pesos compensaría una parte: una cobertura natural.",
                "<b>La deslocalización y sus costes ocultos.</b> Llevar la producción a un país de salarios bajos ahorra en salarios, "
                "prestaciones, energía, regulación e impuestos, pero añade transporte y aranceles, coordinación, inventario extra por plazos "
                "más largos, protección de la calidad y de la propiedad intelectual, una respuesta más lenta al mercado e inflación salarial. "
                "En la segunda figura, una pieza que cuesta 100 € en casa se ofrece a 70 € fuera, pero en realidad cuesta <b>95 €</b>: un "
                "ahorro del 5%, no del 30%. En el examen, hay que descontar los costes ocultos antes de recomendar la deslocalización.",
            ],
            fig2=fig_offshore(),
            cap2="Deslocalizar una pieza ilustrativa: el ahorro visible del 30% se queda en el 5% al sumar los costes ocultos.",
            ft2="Deslocalización: un ahorro del 30% que se queda en el 5%",
            side2=["De izquierda a derecha: la oferta exterior y, encima, cada coste oculto apilado hasta llegar al coste real.",
                   "La misma disciplina que el árbol de beneficios (5.1.1): descontar cada línea de coste antes de anunciar el ahorro.",
                   "Deslocalizar lleva la actividad a otro país; externalizar la cede a otra empresa (fabricar o comprar, 7.2.1)."],
            figs=[dict(
                t="El objetivo del 30%, calculado: 82 M€ fuera, no 21 M€",
                fig=fig_target30(),
                cap="Lo lejos que estaba el objetivo de 2022: con Iberia estable en 192 M€, el 30% de los ingresos fuera exige 82,3 M€ de "
                    "ventas exteriores, casi cuatro veces los 21 M€ vendidos en 2026.",
                side=["Despejar X: las ventas exteriores que hacen X / (192 + X) igual al 30%. Iberia se mantiene en su nivel de 2026.",
                      "El motivo era correcto; el ritmo, no: un objetivo necesita un camino creíble, como piden los objetivos SMART (2.2.1).",
                      "El objetivo que lo sustituye está en el cuadro de mando (10.7.1): 28 M€ fuera en 2027."],
            )],
            trap="Externalización y deslocalización son decisiones distintas: externalizar cede la actividad a otra empresa (puede quedarse "
                 "en el mismo país); deslocalizar la lleva a otro país (puede seguir dentro de la empresa). Y “para crecer” no es, por sí "
                 "solo, un motivo que acepte un consejo: hay que decir qué hace la salida al exterior con el coste, el riesgo o el aprendizaje.",
            more='<div class="tbl"><table><thead><tr><th>Pregunta</th><th>Qué mirar (diapositivas del curso)</th></tr></thead><tbody>'
                 "<tr><td>¿Adónde ir?</td><td>Características de la localización (instituciones, clústeres, dotación de recursos naturales), "
                 "encaje con la empresa (distancia, capacidades, modelo de negocio), incentivos públicos y su poder de negociación, y el efecto "
                 "competitivo (competencia por insumos y clientes)</td></tr>"
                 "<tr><td>¿Cuándo ir?</td><td>Cuatro relojes: el de la empresa (recursos ociosos, experiencia), el de la localización (madurez, "
                 "condiciones cambiantes, presencia extranjera), el de los incentivos (su generosidad cae con el tiempo) y el de los "
                 "competidores (ventajas de entrar pronto frente al coste de esperar)</td></tr>"
                 "<tr><td>¿Qué puede fallar?</td><td>Político (disturbios, decisiones arbitrarias), económico (piratería, falsificaciones), "
                 "divisa, gestión (cultura, idioma, renta, canales); para cada uno, una medida de mitigación</td></tr>"
                 "<tr><td>Costes ocultos de la deslocalización</td><td>Mayores costes indirectos, coordinación, inventario extra por plazos "
                 "más largos, respuesta más lenta al mercado, protección de la propiedad intelectual, inflación salarial</td></tr>"
                 "</tbody></table></div>",
            sm=["Motivos: optimizar la localización (desempeño, coste, riesgo), escala y crecimiento, innovación inversa; dar la cifra (cuota nacional, diferencia de precio, concentración).",
                "Riesgos: políticos, económicos, de divisa, de gestión; para cada uno, su solución.",
                "Deslocalización: descontar los costes ocultos (transporte, coordinación, inventario, PI, inflación salarial) antes de anunciar el ahorro."],
            rule="Motivo con una cifra, riesgos con su solución y deslocalización neta de costes ocultos.",
        )],
    ),
    dict(
        title="La matriz de internacionalización: cuatro estrategias",
        lead="Dos presiones tiran en direcciones opuestas; dónde se sitúan la industria y cada país decide qué estrategia internacional encaja.",
        mini=mini_matrix(),
        gl="Presión por costes × adaptación local: global, multidoméstica, transnacional, internacional. Termoibérica: internacional → transnacional.",
        steps=[dict(
            id="u9-matrix",
            title="Presión por reducir costes frente a adaptación local",
            kp="Toda empresa en el exterior se enfrenta a dos presiones opuestas: <b>reducir costes</b> (productos estándar, escala, "
               "localizaciones baratas) y <b>adaptarse a los mercados locales</b> (gustos, normas, canales, gobiernos). Al cruzarlas salen "
               "cuatro estrategias: <b>internacional</b> (ambas bajas: explotar fuera el saber hacer y las competencias esenciales de la "
               "empresa matriz, de forma centralizada), <b>estandarización global</b> (coste alto, adaptación baja), <b>multidoméstica</b> "
               "(adaptación alta, coste bajo) y <b>transnacional</b> (ambas altas: unas actividades centralizadas y otras locales, con "
               "aprendizaje en los dos sentidos).",
            fig=fig_matrix(),
            ft="La matriz de internacionalización: cuatro estrategias",
            cap="La matriz con los tres mercados de Termoibérica situados según el caso (México y Marruecos altos en las dos presiones, "
                "Chile medio en ambas), su estrategia de facto en 2024–26 y el movimiento propuesto para 2027.",
            side=["Cada punto es un país situado con evidencia del caso; el panel de la derecha da esa evidencia país por país.",
                  "Los ejes son presiones del mercado; el cuadrante que se elige es la estrategia. La flecha verde es el movimiento propuesto para 2027.",
                  "Cada cuadrante tiene una estructura que le encaja (10.3.1): la transnacional necesita una matriz con derechos de decisión claros."],
            how=[
                "<b>Las cuatro estrategias.</b> <b>Estandarización global</b>: producto estándar, decisiones en el centro, escala y las "
                "localizaciones más baratas (farmacia, semiconductores, aviones, Caterpillar); fuerte en coste y en calidad uniforme, débil "
                "al adaptarse, dependiente de pocas plantas y expuesta a aranceles y transporte. <b>Multidoméstica</b>: decisiones en cada "
                "país, productos diseñados en local (Nestlé, Unilever); se adapta bien y detecta nichos locales, pero pierde escala, comparte "
                "mal el conocimiento y puede sobreadaptarse. <b>Transnacional</b>: cada actividad donde mejor funciona, unas centrales y otras "
                "locales, con conocimiento que fluye en los dos sentidos (ABB, P&amp;G); escala y adaptación a la vez, pero difícil de "
                "coordinar. <b>Internacional</b>: las competencias de la empresa matriz exportadas con pocos cambios (el curso cita Ikea, "
                "Kellogg y Pfizer; Starbucks y Rolex en su gráfico); barata de gestionar, débil para adaptarse y para aprender en local.",
                "<b>Leer las presiones.</b> La presión por costes es alta cuando los productos son commodities, los rivales tienen plantas "
                "de bajo coste y los aranceles o el transporte pesan; la presión por adaptación es alta cuando difieren las necesidades, las "
                "normas técnicas, los canales o los gobiernos de acogida. Levitt defendía que los mercados convergen y que gana el producto "
                "global; la respuesta del curso es que una talla única rara vez sirve para todos, como muestra el café en lata Georgia de "
                "Coca-Cola para Japón. La industria marca el punto de partida (segunda figura): las industrias globales (aviones, "
                "construcción naval, automóviles) tienen pocos rivales grandes y mercados abiertos y parecidos; las multidomésticas "
                "(alimentación, restaurantes, asesoría fiscal, despachos de abogados) tienen rivales locales y mercados cerrados o distintos.",
                "<b>Termoibérica, 2024–26.</b> Su estrategia de facto fue <b>internacional</b>: replicó el modelo español (el mismo catálogo "
                "exportado desde Paterna, el mismo manual traducido y el mismo programa de puntos para instaladores, y todas las decisiones "
                "de producto, precio y calidad tomadas en Paterna) sin buscar economías de escala ni de localización, así que no era "
                "realmente global aunque el producto fuera estándar. Los mercados pedían más: México, alto en coste (rivales asiáticos un 35% "
                "más baratos con plantas regionales) y en adaptación (127 V y 60 Hz, certificación NOM, demanda de refrigeración); Marruecos, "
                "alto y alto (aranceles al producto acabado, un socio que pide una gama económica); Chile, medio y medio. Resultado: 52%, 28% "
                "y 68% del plan.",
                "<b>En el examen.</b> Recomendar la <b>transnacional</b> y decir qué se estandariza y qué se adapta, país por país: "
                "estandarizar la plataforma de componentes, la marca, los estándares de calidad y el programa de instaladores (escala y "
                "reputación); adaptar la gama (un equipo solo frío para México), el montaje y las compras (montaje local en Marruecos, "
                "compras regionales para México) y el servicio (stock de repuestos en Santiago). Ese reparto es lo que puntúa la pregunta, "
                "no solo el nombre del cuadrante.",
            ],
            fig2=fig_industries(),
            cap2="¿Industria global o multidoméstica? Deciden la estructura de la oferta y la accesibilidad de los mercados; las bombas de "
                 "calor quedan en medio.",
            ft2="Industria global o multidoméstica: dónde caen las bombas de calor",
            side2=["Dos preguntas sitúan una industria: ¿cuán concentrada está la oferta mundial (A) y cuán abiertos y parecidos son los mercados (B)?",
                   "Las industrias globales parten cerca de lo alto de la matriz (presión por costes); las multidomésticas, cerca de la adaptación local.",
                   "La estructura de la oferta es una lectura de las cinco fuerzas (3.3.1): pocos rivales grandes y oferta concentrada."],
            figs=[dict(
                t="La transnacional en la práctica: estandarizar o adaptar, por actividad",
                fig=fig_split(),
                cap="La recomendación transnacional para Termoibérica desglosada por actividad de la cadena de valor: qué estandariza la "
                    "sede central, qué adapta cada país y la evidencia del caso para cada elección.",
                side=["Cada fila es una actividad de la cadena de valor (4.2.1); el punto muestra dónde se decide: en la sede (izquierda) o en cada país (derecha).",
                      "Este reparto es lo que puntúa la pregunta de examen: nombrar el cuadrante sin él da pocos puntos.",
                      "El mismo reparto se convierte en derechos de decisión en 10.5.1: la sede para plataforma y marca, los países para gama y precio."],
            )],
            trap="Un producto estándar no hace global una estrategia: la estandarización global necesita economías de escala y de "
                 "localización (la planta más barata, compras globales). Exportar sin cambios el modelo de casa, decidido en la sede central, "
                 "es una estrategia internacional. Y los ejes son presiones del mercado, no decisiones: la estrategia es la decisión.",
            more='<div class="tbl"><table><thead><tr><th>Estrategia</th><th>Presiones (coste / local)</th><th>Fortalezas</th><th>Limitaciones</th><th>Ejemplos</th></tr></thead><tbody>'
                 "<tr><td>Internacional</td><td>Baja / baja</td><td>Difunde el conocimiento y las competencias esenciales de la matriz; bajo coste de adaptación</td><td>Poca adaptación local; se pierden ideas e innovaciones locales</td><td>Ikea, Kellogg, Starbucks, Rolex</td></tr>"
                 "<tr><td>Estandarización global</td><td>Alta / baja</td><td>Integración entre negocios; economías de escala y menor coste; calidad uniforme en todo el mundo</td><td>Poca adaptación local; dependencia de pocas plantas; aranceles y transporte</td><td>Farmacia, semiconductores, Caterpillar, Lenovo</td></tr>"
                 "<tr><td>Multidoméstica</td><td>Baja / alta</td><td>Adapta productos y servicios; detecta nichos locales atractivos</td><td>Pocas economías de escala; conocimiento difícil de transferir; riesgo de sobreadaptación</td><td>Nestlé, Unilever, Philips</td></tr>"
                 "<tr><td>Transnacional</td><td>Alta / alta</td><td>Escala y adaptación; cada actividad en su mejor localización; flujos de conocimiento</td><td>Difícil elegir localizaciones y mantener el flujo de conocimiento</td><td>ABB, P&amp;G, Bertelsmann</td></tr>"
                 "</tbody></table></div>",
            sm=["Ejes: presión por reducir costes × presión por adaptación local; son presiones del mercado, leídas a partir de la evidencia del caso.",
                "Internacional (baja, baja), estandarización global (coste alta), multidoméstica (adaptación alta), transnacional (ambas altas), cada una con sus fortalezas y límites.",
                "Termoibérica: internacional en la práctica → transnacional: plataforma, marca, calidad y programa de instaladores estándar; gama, montaje y servicio adaptados."],
            rule="Situar las presiones con evidencia y decir qué se estandariza y qué se adapta.",
        )],
    ),
    dict(
        title="Modos de entrada: de la exportación a la filial 100%",
        lead="Más control cuesta más dinero y más riesgo; el modo adecuado depende de qué hay que proteger, con qué rapidez y con el "
             "conocimiento de quién.",
        mini=mini_entry(),
        gl="Exportación → licencia o franquicia → alianza o empresa mixta → filial propia: más control, más compromiso, más riesgo.",
        steps=[dict(
            id="u9-entry",
            title="Exportación, licencia, empresa mixta o filial propia",
            kp="El curso da cuatro <b>modos de entrada</b> en orden creciente de propiedad, control, inversión y riesgo: <b>exportación</b>, "
               "<b>acuerdos contractuales</b> (licencias y franquicias), <b>alianzas estratégicas y empresas mixtas</b> (joint ventures) y "
               "<b>filiales 100%</b>, creadas desde cero (greenfield) o compradas. Las empresas suelen subir la escalera país por país a "
               "medida que aprenden.",
            fig=fig_entry(),
            ft="Modos de entrada: una escalera de control, coste y riesgo",
            cap="Los modos de entrada como una escalera de propiedad y control frente a inversión y riesgo, con las tres entradas de "
                "Termoibérica destacadas.",
            side=["Lectura escalera arriba: cada peldaño añade propiedad y control y, con ellos, inversión y riesgo.",
                  "Los recuadros naranjas son el caso: México compró, Chile construyó, Marruecos compartió. Las notas blancas dicen qué dio cada modo.",
                  "Es la elección de crear, aliarse o comprar de la Unidad 7 (7.4.1) aplicada a un país."],
            how=[
                "<b>Ventajas e inconvenientes.</b> La <b>exportación</b> mantiene en casa las economías de localización y de experiencia, "
                "pero paga transporte y barreras comerciales y depende de agentes locales (Bodegas Martín Códax). Las <b>licencias y "
                "franquicias</b> cuestan poco y arriesgan poco, pero renuncian a la coordinación global, a las economías de localización y al "
                "control de la tecnología (las franquicias de McDonald's). Las <b>empresas mixtas y alianzas</b> aportan el conocimiento "
                "local del socio, coste y riesgo compartidos y cobertura política, pero debilitan el control de la tecnología y de la calidad "
                "y dificultan la coordinación (McDonald's y Coca-Cola son socios desde 1955). <b>Una filial propia</b> protege la tecnología "
                "y permite la coordinación global, con el mayor coste y riesgo.",
                "<b>Cómo elegir.</b> Preguntarse qué hay que proteger (tecnología, marca, calidad → más control), con qué rapidez hay que "
                "llegar (comprar es lo más rápido), cuánto conocimiento local falta (un socio), qué permite la ley y qué efecto tienen los "
                "aranceles. Amazon en los mercados emergentes muestra el abanico: en la India, las empresas de comercio electrónico de "
                "propiedad extranjera solo pueden operar un marketplace, no vender stock propio, así que creó un marketplace de vendedores "
                "locales; en Oriente Medio compró Souq.com en 2017 y lo relanzó como Amazon.ae; en China compró Joyo.com en 2004, pero cerró "
                "su marketplace local en 2019, superada por Alibaba y JD.com.",
                "<b>Termoibérica.</b> México: comprar Climas del Norte por 11 M€ dio velocidad y la red de promotoras, pero el producto no "
                "encajaba y el antiguo dueño siguió como director. Chile: una filial propia creada desde cero dio control, lentamente, con "
                "entregas a 12 semanas y sin repuestos. Marruecos: una empresa mixta al 50% para montar en local y sortear los altos aranceles "
                "al producto acabado, con la planta, los permisos y la red del socio, pero con un choque sobre marca y calidad; como dijo el "
                "socio, una empresa mixta no es una franquicia.",
                "<b>La economía en la respuesta.</b> Añadir las cifras de entrada al mercado: inversión inicial, plazo de recuperación "
                "(payback) y cuota esperada. Los 11 M€ de México solo se recuperan cuando cambie el margen: con el −8,5% actual sobre "
                "12,4 M€ pierde 1,05 M€ al año; al 8% sobre los 24 M€ del plan ganaría 1,92 M€ y se recuperaría en 11 / 1,92 = <b>5,7 "
                "años</b>. Después, juzgar cada modo (segunda figura): México, modo correcto pero producto equivocado; Chile, modo correcto, "
                "hay que arreglar la logística; Marruecos, renegociar (licenciar al socio una segunda marca económica y mantener la marca "
                "Termoibérica en la gama alta) o comprar la parte del socio.",
            ],
            fig2=fig_entry_compare(),
            cap2="Las tres entradas de Termoibérica comparadas con los criterios que pide el caso (control, compromiso, velocidad, riesgo) "
                 "más el conocimiento local, con un veredicto para cada una.",
            ft2="Las tres entradas de Termoibérica, valoradas y juzgadas",
            side2=["Valorar cada entrada con los criterios que nombra la pregunta y dar un veredicto por país, no uno para los tres.",
                   "Una celda oscura significa alto. Control, compromiso y riesgo suben juntos; la velocidad y el saber local separan los modos.",
                   "El veredicto de Marruecos (licenciar una marca económica o comprar la parte del socio) es una decisión de reestructuración, como en 7.6.1."],
            figs=[dict(
                t="La adquisición de 11 M€ en México: plazo de recuperación calculado",
                fig=fig_payback(),
                cap="Beneficio acumulado de la adquisición mexicana: con el plan se recupera en 5,7 años; con el margen de 2026, nunca. "
                    "El beneficio anual se mantiene constante para simplificar.",
                side=["Plazo de recuperación = inversión / beneficio anual (5.4.1). La línea verde es el plan; la roja, 2026 tal como está.",
                      "El precio pagado es un coste hundido; ahora la decisión depende del margen que lo recuperaría: 2,2 M€ al año para recuperarlo en 5 años.",
                      "El margen depende del producto y de los descuentos: de ahí una gama de frío y un tope a los descuentos (10.6.1)."],
            )],
            trap="Una empresa que sale al exterior por primera vez suele empezar por la exportación, que es barata y mantiene el control, "
                 "no por una filial ni por una empresa mixta (pregunta clásica de test). Y en una empresa mixta los estándares no se pueden "
                 "imponer de forma unilateral: el control se comparte por contrato, que es justo lo que se rompió en Marruecos.",
            more='<div class="tbl"><table><thead><tr><th>Modo</th><th>Ventajas</th><th>Inconvenientes</th><th>Cuándo usarlo</th></tr></thead><tbody>'
                 "<tr><td>Exportación</td><td>Economías de localización y de experiencia en casa; poco compromiso</td><td>Costes de transporte, barreras comerciales, dependencia de agentes locales</td><td>Primer paso; productos ligeros y de alto valor; aranceles bajos</td></tr>"
                 "<tr><td>Licencia o franquicia</td><td>Bajo coste y riesgo; despliegue rápido con capital local</td><td>Sin coordinación global; sin economías de localización; poco control de la tecnología</td><td>Marca o saber hacer fáciles de codificar; muchos mercados pequeños</td></tr>"
                 "<tr><td>Alianza o empresa mixta</td><td>Conocimiento local del socio; coste y riesgo compartidos; cobertura política</td><td>Control compartido de la tecnología y la calidad; coordinación más difícil; conflictos con el socio</td><td>Escasean el saber hacer local o los permisos; la ley exige un socio local</td></tr>"
                 "<tr><td>Filial propia (greenfield o adquisición)</td><td>Protege la tecnología; coordinación global; economías de localización y de experiencia</td><td>El mayor coste y riesgo; las adquisiciones añaden riesgo de integración</td><td>Tecnología o marca clave que proteger; mercado grande y estable</td></tr>"
                 "</tbody></table></div>",
            sm=["Escalera: exportación → licencia o franquicia → alianza o empresa mixta → filial propia (greenfield o adquisición): más control, compromiso y riesgo.",
                "Elegir según qué hay que proteger, la velocidad, el conocimiento local necesario, los límites legales y los aranceles; añadir inversión y plazo de recuperación.",
                "Termoibérica: adquisición en México (rápida, producto inadecuado), filial en Chile (control, servicio lento), empresa mixta en Marruecos (montaje local, conflicto de control)."],
            rule="Comparar los modos en control, compromiso, velocidad y riesgo, y añadir el plazo de recuperación.",
        )],
    ),
    dict(
        title="CAGE: ¿a qué distancia está el nuevo país?",
        lead="La distancia entre dos países es cultural, administrativa, geográfica y económica; un mapa solo muestra una de las cuatro.",
        mini=mini_cage(),
        gl="Distancia cultural, administrativa, geográfica y económica entre dos países; cuál pesa más depende de la industria.",
        steps=[dict(
            id="u9-cage",
            title="Las cuatro distancias de CAGE",
            kp="El marco <b>CAGE</b> mide la distancia entre el país de origen y el de destino en cuatro dimensiones: <b>cultural</b> "
               "(idioma, religión, normas sociales, confianza), <b>administrativa y política</b> (bloques comerciales, moneda, lazos "
               "coloniales, instituciones jurídicas, hostilidad), <b>geográfica</b> (distancia física, fronteras, transporte, clima, husos "
               "horarios) y <b>económica</b> (renta, coste y calidad de los recursos, infraestructuras). Un mercado grande pero lejano en la "
               "dimensión que importa para la industria puede valer menos que uno pequeño y cercano.",
            fig=fig_cage(),
            ft="CAGE: la distancia de España a México, Chile y Marruecos",
            cap="La distancia de España a los tres mercados de Termoibérica en cada dimensión CAGE, con evidencia del caso; la columna de "
                "la derecha muestra a qué industrias perjudica más cada distancia.",
            side=["Lectura horizontal: cada celda es una distancia para un par de países, baja, media o alta, con evidencia del caso.",
                  "La columna de la derecha dice a qué industrias perjudica cada distancia; las bombas de calor sufren sobre todo en A y G.",
                  "La distancia condiciona el modo de entrada (9.3.1): estar lejos en cultura o en normas pide un socio local."],
            figs=[dict(
                t="La distancia geográfica en euros: stock inmovilizado en tránsito",
                fig=fig_transit(),
                cap="Los plazos del Anexo 1 convertidos en capital circulante: 2,27 M€ inmovilizados fuera, 1,17 M€ de ellos en Chile, y lo "
                    "que libera un stock local en Santiago.",
                side=["Las semanas extra se miden frente al plazo de 2 semanas de Iberia (Anexo 1); ventas semanales = ventas anuales / 52.",
                      "El stock inmovilizado es capital circulante: caja que la empresa no puede usar en otra cosa, un coste de la distancia.",
                      "La solución usa el objetivo de plazo de 4 semanas para Chile del cuadro de mando (10.7.1)."],
            )],
            how=[
                "<b>Qué distancia importa.</b> La distancia cultural perjudica a los productos con mucho contenido lingüístico o de "
                "identidad nacional (televisión, alimentación, vino); la administrativa, a lo que los gobiernos consideran estratégico "
                "(electricidad, aeroespacial, telecomunicaciones); la geográfica, a los bienes con poco valor por peso, frágiles o "
                "perecederos y a los servicios que necesitan cercanía; la económica, a los productos cuya demanda depende de la renta "
                "(automóviles) o en los que deciden las diferencias de coste (textil). Las bombas de calor son voluminosas, necesitan "
                "certificación y requieren instaladores y repuestos cerca: para Termoibérica pesan sobre todo la distancia administrativa "
                "y la geográfica.",
                "<b>Termoibérica.</b> México y Chile están cerca culturalmente (idioma común), pero lejos geográficamente (más de 9.000 km y "
                "seis horas de diferencia horaria con Monterrey) y son costosos administrativamente (nueve meses para el certificado NOM en "
                "México). Marruecos está a dos horas de avión, pero lejos cultural y económicamente (otras normas de negocio, rentas más "
                "bajas, aranceles al producto acabado). Cada país está cerca en unas dimensiones y lejos en otras: no hay un único mercado "
                "más cercano, solo el más cercano para esta industria.",
                "<b>Una cifra para la distancia.</b> El plazo de 12 semanas de Chile frente a 2 semanas en España supone unas 10 semanas "
                "extra de stock en tránsito o en almacenes: sobre 6,1 M€ de ventas son 6,1 × 10 / 52 = <b>1,2 M€</b> de capital circulante "
                "inmovilizado, antes de contar las ventas perdidas por falta de repuestos. Un stock local en Santiago convierte la distancia "
                "geográfica en un coste gestionable.",
                "<b>En el examen: Amazon en los mercados emergentes.</b> CAGE explica por qué el mismo modelo viaja de forma distinta. En la "
                "India, la distancia administrativa (comercio electrónico extranjero limitado al marketplace), la económica (pago contra "
                "reembolso, rentas más bajas, logística más débil) y la cultural (muchos idiomas; Amazon añadió el hindi y otras lenguas "
                "indias) obligaron a adaptarse; en China ganaron rivales locales sin distancia alguna. Puntuar cada dimensión con evidencia "
                "y decir cuáles debe superar la estrategia y cómo.",
            ],
            trap="CAGE mide la distancia entre dos países, no lo atractivo que es un país: Marruecos está cerca de España geográficamente y "
                 "lejos culturalmente; México, al revés. Hay que nombrar siempre el par (de España a México).",
            more='<div class="tbl"><table><thead><tr><th>Dimensión</th><th>La distancia aumenta con…</th><th>Industrias más afectadas</th></tr></thead><tbody>'
                 "<tr><td>Cultural</td><td>Idiomas, etnias, religiones y normas sociales distintos; redes sociales débiles; falta de confianza</td><td>Mucho contenido lingüístico (televisión), identidad nacional (alimentación), sellos de calidad del país (vino)</td></tr>"
                 "<tr><td>Administrativa</td><td>Sin bloque comercial, moneda ni lazos políticos comunes; sin lazos coloniales; hostilidad; instituciones jurídicas y financieras débiles</td><td>Bienes que el Estado trata como básicos (electricidad), campeones nacionales (aeroespacial), seguridad nacional (telecomunicaciones)</td></tr>"
                 "<tr><td>Geográfica</td><td>Lejanía física, sin frontera común, malas conexiones de transporte y comunicación, climas y husos horarios distintos</td><td>Poco valor por peso (cemento), frágil o perecedero (vidrio, carne), intensivo en comunicación (servicios financieros)</td></tr>"
                 "<tr><td>Económica</td><td>Rentas distintas; distinto coste y calidad de los recursos naturales, financieros y humanos; información distinta</td><td>Demanda que varía con la renta (automóviles), diferencias de coste laboral y de otros costes (textil)</td></tr>"
                 "</tbody></table></div>",
            sm=["CAGE: distancia cultural, administrativa, geográfica y económica entre un par de países.",
                "Qué dimensión pesa depende de la industria: en bombas de calor, la administrativa (certificación) y la geográfica (servicio, logística).",
                "Poner cifra a la distancia: semanas extra de plazo × ventas = capital circulante; meses de certificación; puntos de arancel."],
            rule="Puntuar las cuatro distancias del par y decir cuáles importan en esta industria.",
        )],
    ),
    dict(
        title="ADDING: ¿crea valor salir al exterior?",
        lead="Vender más fuera no es lo mismo que crear valor; la ficha ADDING revisa las seis formas en que un movimiento internacional "
             "puede ser rentable.",
        mini=mini_adding(),
        gl="Aumentar volumen, Disminuir costes, Diferenciar, mejorar la Industria, Normalizar el riesgo, Generar conocimiento.",
        steps=[dict(
            id="u9-adding",
            title="La ficha de valor ADDING",
            kp="<b>ADDING</b> enumera seis fuentes de valor de la salida al exterior: <b>A</b>umentar el volumen (adding volume: más "
               "unidades sobre las que repartir el modelo de negocio; la diapositiva del curso lo llama añadir valor), <b>D</b>isminuir "
               "costes (escala en desarrollo, compras, distribución y gastos generales), <b>D</b>iferenciar (mayor disposición a pagar, "
               "DAP), mejorar el atractivo de la <b>I</b>ndustria (más poder de negociación, menos rivalidad), <b>N</b>ormalizar el riesgo "
               "(repartirlo entre mercados) y <b>G</b>enerar conocimiento (aprendizaje que vuelve a casa).",
            fig=fig_adding(),
            ft="La ficha ADDING: Ikea frente a Termoibérica",
            cap="Cada palanca ADDING mueve un término de la ecuación de valor. Puntuación de 1 a 5: Ikea (el ejemplo del curso) frente a "
                "Termoibérica en 2026.",
            side=["Cada fila es una letra: el término de la ecuación de valor que mueve y una puntuación de 1 a 5 con su evidencia.",
                  "Comparar las columnas: Ikea es fuerte en A y en las dos D; Termoibérica solo puntúa en G.",
                  "La letra clave apunta a un cuadrante de 9.2.1: la D de coste tira hacia lo global; la D de DAP, hacia lo local."],
            figs=[dict(
                t="Aumentar volumen no es aumentar valor: la aritmética de 2026",
                fig=fig_volume_value(),
                cap="Ventas por margen operativo de cada país en 2026: 21 M€ de volumen extra produjeron una pérdida de 1,77 M€, frente a "
                    "2,12 M€ de beneficio al margen de Iberia.",
                side=["Cada barra es ventas × margen operativo del Anexo 1; las barras a la izquierda del cero pierden dinero.",
                      "La barra verde son los mismos 21 M€ al margen del 10,1% de Iberia: lo que valdría el volumen con un margen sano.",
                      "El término del margen funciona como el margen unitario del punto muerto (5.2.1): más volumen con margen negativo solo suma pérdidas."],
            )],
            how=[
                "<b>La lógica.</b> Valor creado = volumen × (disposición a pagar − coste), ajustado por el riesgo y por lo que aprende la "
                "empresa. Cada letra mueve un término: la A, el volumen; la primera D, el coste; la segunda D, la disposición a pagar; la I, "
                "el margen a través de la estructura de la industria; la N, el riesgo, y la G, el futuro. Un movimiento que solo añade "
                "volumen con margen negativo destruye valor.",
                "<b>Ikea en el curso.</b> Su modelo obtiene márgenes superiores a los normales allí donde va (A fuerte); la escala reduce sus "
                "costes de desarrollo de producto, compras y distribución (D fuerte); lo “sueco” es un plus fuera de Suecia (buena "
                "diferenciación); la industria del mueble está fragmentada, así que salir fuera apenas la cambia (I débil); el reparto del "
                "riesgo y el aprendizaje ayudan algo (N y G modestas).",
                "<b>Termoibérica en 2026.</b> A: +21 M€, un 11% más de volumen (21 / 192), pero los tres países pierden 1,8 M€ (−1,05 − "
                "0,20 − 0,53). D de coste: nada todavía, sin compras comunes y con adaptaciones que añaden coste. D de diferenciación: la "
                "eficiencia viaja, pero la red de instaladores, su ventaja real, no se ha transferido (35, 22 y 0 instaladores "
                "certificados). I: un actor pequeño fuera frente a grupos asiáticos. N: sigue con el 90% de las ventas en Iberia. G: la "
                "letra más prometedora, porque la demanda de frío de México podría alimentar una nueva gama para el sur de España. La ficha "
                "explica por qué el plan todavía no crea valor.",
                "<b>En el examen.</b> Si se pregunta si la internacionalización crea valor, ir letra por letra con evidencia del caso y una "
                "cifra por letra cuando se pueda, y decir sobre qué dos letras debe construirse la estrategia. También enlaza con la matriz "
                "(9.2.1): si la letra clave es disminuir costes, tender a lo global; si es diferenciar con encaje local, a lo multidoméstico; "
                "si el conocimiento debe fluir en los dos sentidos, a lo transnacional.",
            ],
            trap="Aumentar volumen no es aumentar valor: Termoibérica sumó un 11% de ventas fuera y perdió 1,8 M€ al hacerlo. Y no hay que "
                 "puntuar alto las seis letras: una ficha creíble tiene dos o tres letras fuertes y lo dice.",
            sm=["A volumen, D costes, D diferenciación (disposición a pagar), I atractivo de la industria, N riesgo, G conocimiento.",
                "Valor = volumen × (DAP − coste), ajustado por riesgo y aprendizaje; crecer con margen negativo destruye valor.",
                "Termoibérica 2026: +11% de volumen pero −1,8 M€; hoy solo la G parece prometedora."],
            rule="Puntuar cada letra con evidencia; el valor necesita margen, no solo volumen.",
        )],
    ),
    dict(
        title="¿Regional o global? RATs, CATs y quedarse cerca",
        lead="La distancia sigue importando: la mayoría de las empresas gana región a región, y solo las capacidades que viajan "
             "justifican ir lejos.",
        mini=mini_regional(),
        gl="Primero lo regional; llevar fuera lo relevante, apropiable y transferible; comprar lo complementario.",
        steps=[dict(
            id="u9-regional",
            title="Regional frente a global, y si las capacidades viajan",
            kp="Hacerse global deprisa rara vez es sensato: la distancia sigue importando, y los bloques comerciales (la UE, el T-MEC, "
               "Mercosur, la ASEAN) reducen aranceles y armonizan normas dentro de una región, así que la mayoría de las grandes empresas "
               "hace la mayor parte de sus ventas en su región de origen. Antes de ir lejos, hay que poner a prueba las capacidades: ¿son "
               "<b>Relevantes, Apropiables y Transferibles</b> (RATs) en el nuevo mercado? Y lo que se obtiene fuera a través de un socio o "
               "de una adquisición: ¿es <b>Complementario, Apropiable y Transferible</b> (CATs)?",
            fig=fig_rats(),
            ft="RATs y CATs: qué capacidades viajan",
            cap="Test RATs para lo que Termoibérica lleva fuera y test CATs para lo que obtuvo con su adquisición mexicana y su socio "
                "marroquí, con la acción que pide cada resultado.",
            side=["Arriba, lo que Termoibérica lleva fuera (RATs); abajo, lo que obtuvo fuera (CATs). Cada etiqueta es un test.",
                  "Un “no” no mata la capacidad: la columna de la derecha dice qué hacer con ella.",
                  "RATs es el VRIO (4.3.1) preguntado otra vez para un nuevo país: ¿sigue siendo valioso allí el recurso y puede viajar?"],
            how=[
                "<b>Lo regional antes que lo global.</b> Compartir idioma, cultura, sistema jurídico e infraestructuras, y las zonas de "
                "libre comercio, hacen que el siguiente país de la región sea más barato de atender que uno lejano. Las empresas "
                "verdaderamente globales, con ventas equilibradas en Europa, América y Asia, son una pequeña minoría. eBay, el ejemplo del "
                "curso, creció en Europa y Latinoamérica mediante empresas mixtas y adquisiciones, pero tuvo problemas en Asia por su escaso "
                "conocimiento local y un estilo de gestión centralizado.",
                "<b>RATs.</b> Una capacidad solo viaja si es relevante para los clientes locales, si la empresa puede quedarse con los "
                "beneficios que genera (apropiable: que no se escapen a socios ni se copien) y si se puede trasladar sin perder su valor "
                "(transferible). La ingeniería de calefacción de Termoibérica es relevante en Chile, pero no en México, que quiere frío; su "
                "red de instaladores, 1.400 instaladores formados y fieles en Iberia, es relevante en todas partes pero no transferible: "
                "fuera tiene 35, 22 y 0 instaladores certificados. Esa capacidad hay que reconstruirla país por país, lo que lleva años y "
                "dinero.",
                "<b>CATs.</b> Cuando la capacidad viene de fuera, hay que preguntarse si complementa las propias, si se puede apropiar y si "
                "se puede trasladar al resto del grupo. La red de promotoras de Climas del Norte complementaba a Termoibérica, pero depende "
                "del antiguo dueño y de un equipo con un 31% de rotación; la planta y los permisos de Benali también la complementan, pero "
                "pertenecen a un socio que puede marcharse.",
                "<b>En el examen.</b> Si se pregunta qué mercados priorizar o si ir más lejos, construir el argumento regional con la "
                "distancia y los bloques comerciales (segunda figura) y después pasar los tests RATs y CATs a las dos o tres capacidades que "
                "hacen ganar a la empresa en casa. Para Termoibérica: consolidar antes de añadir países; Marruecos, a dos horas de Paterna, "
                "es la base natural de montaje cercano si se arregla la alianza; México puede ser el centro para Norteamérica (T-MEC) cuando "
                "exista una gama de frío.",
            ],
            fig2=fig_regional(),
            cap2="Los mercados de Termoibérica según su distancia a Iberia, los bloques comerciales que los rodean y los argumentos para "
                 "construir una región cada vez.",
            ft2="Primero lo regional: los mercados de Termoibérica por distancia",
            side2=["Las tres bandas son la distancia a Iberia; los recuadros rellenos son los mercados en los que ha entrado.",
                   "Termoibérica se saltó las bandas cercanas y fue primero lejos, lo contrario del patrón regional.",
                   "Aquí la distancia es sobre todo geográfica y administrativa, las dos dimensiones CAGE que importan en bombas de calor (9.4.1)."],
            figs=[dict(
                t="Reconstruir la red de instaladores: cuántos hacen falta",
                fig=fig_installers(),
                cap="La capacidad que falla en “transferible”, en cifras: instaladores necesarios para el plan de 2026 si un instalador "
                    "fuera vende la mitad que en Iberia (un supuesto ilustrativo), frente a los certificados hoy.",
                side=["La productividad en Iberia (192 M€ / 1.400 instaladores) es la referencia; fuera se supone la mitad.",
                      "México también vende a promotoras, así que sus 350 son un máximo; Marruecos parte de cero.",
                      "El cuadro de mando (10.7.1) lo convierte en un indicador adelantado: 300 instaladores certificados en 2027."],
            )],
            trap="No hay que pasar los tests a todas las capacidades: hay que elegir las que sostienen la ventaja en casa. Una capacidad que "
                 "falla en “transferible” no es inútil fuera; hay que reconstruirla en local, y el plan debe presupuestar el tiempo y el "
                 "dinero para hacerlo.",
            sm=["Primero lo regional: la distancia y los bloques comerciales abaratan atender la región de origen; las empresas verdaderamente globales son raras.",
                "RATs para lo que se lleva fuera (relevante, apropiable, transferible); CATs para lo que se obtiene fuera (complementario, apropiable, transferible).",
                "Termoibérica: la red de instaladores es relevante pero no transferible, así que hay que reconstruirla en cada país."],
            rule="Llevar fuera solo lo que pasa el test RATs; presupuestar la reconstrucción de lo que no lo pasa.",
        )],
    ),
]

EXS = [
    ("Cantábrica Conservas (ficticia) vende conservas de pescado en México por 180 M MXN al año, a 21 pesos por euro; todos sus costes "
     "son en euros (7,2 M€). ¿Qué pasa con su beneficio si el euro sube a 24 pesos y cómo podría protegerse?",
     "<p>Hoy: 180 / 21 = 8,57 M€ de ventas; beneficio = 8,57 − 7,2 = <b>1,37 M€</b>.</p><p>A 24 pesos: 180 / 24 = 7,50 M€; beneficio = "
     "7,50 − 7,2 = <b>0,30 M€</b>, una caída del 78% con los mismos clientes y volúmenes.</p><p>Protección: seguros de cambio (contratos a "
     "plazo) para los próximos 12 meses; una cobertura natural, llevando parte de los costes a pesos (envases locales, un distribuidor local "
     "pagado en pesos); precios revisados en pesos cuando se mueve la divisa.</p>"),
    ("Lumen Óptica (ficticia) fabrica una carcasa de lente por 40 € en España. Un proveedor asiático la ofrece a 26 €, la mitad mano de "
     "obra. El flete y los aranceles añaden 4 €, el inventario extra por un plazo 8 semanas más largo 1,20 €, las auditorías de calidad y la "
     "protección de la PI 1,50 € y la coordinación 1,00 €. Los salarios locales suben un 12% al año. ¿Compensa deslocalizar a tres años?",
     "<p>Año 1: 26 + 4 + 1,20 + 1,50 + 1,00 = <b>33,70 €</b>, un ahorro de 6,30 € (16%), no el 35% que sugiere la oferta (14 / 40).</p>"
     "<p>Año 3: mano de obra 13 × 1,12² = 16,31 €, así que la oferta pasa a 29,31 € y el total a <b>37,01 €</b>: el ahorro cae a 2,99 € (7%).</p>"
     "<p>Conclusión: un ahorro escaso y menguante que añade una respuesta más lenta y riesgo para la PI. Mirar antes la producción cercana "
     "(nearshoring) o la automatización en España.</p>"),
    ("Hidrovalle (ficticia) fabrica bombas de agua industriales (70% de las ventas: productos estándar, rivales alemanes y chinos, "
     "compradores que comparan por precio) y una gama de jardín para consumidores (30%: gustos, enchufes y canales minoristas distintos en "
     "cada país). ¿Qué estrategia internacional encaja en cada negocio?",
     "<p><b>Bombas industriales</b>: presión por costes alta, adaptación local baja → <b>estandarización global</b>: una gama, dos plantas "
     "dimensionadas para la escala, compras globales, decisiones centrales.</p><p><b>Gama de jardín</b>: adaptación alta, presión por costes "
     "media → <b>multidoméstica</b>, o transnacional si se pueden compartir motores y electrónica: módulos comunes de la planta central y "
     "diseño, envase y canales locales.</p><p>La estrategia se elige por negocio, no para todo el grupo: las dos pueden convivir.</p>"),
    ("Alba Moda (ficticia) quiere entrar en Colombia, con unas ventas esperadas de 10 M€ el tercer año y un margen operativo del 12% en "
     "tiendas propias. Opciones: (a) franquicia, con un canon del 6% sobre ventas y sin inversión; (b) una empresa mixta al 50% con un "
     "minorista local, 3 M€ de inversión por su mitad; (c) una filial propia, 8 M€. Compara el beneficio anual del tercer año y el plazo de "
     "recuperación.",
     "<p>(a) Franquicia: 6% × 10 M€ = <b>0,6 M€</b> al año sin capital en riesgo.</p><p>(b) Empresa mixta: 50% × 12% × 10 M€ = "
     "<b>0,6 M€</b>; plazo de recuperación 3 / 0,6 = 5 años.</p><p>(c) Filial propia: 12% × 10 M€ = <b>1,2 M€</b>; plazo de recuperación "
     "8 / 1,2 = 6,7 años.</p><p>La franquicia gana lo mismo que la empresa mixta sin poner capital, pero cede el control de la marca y de "
     "la experiencia en tienda; la filial duplica el beneficio con el mayor riesgo. Para una marca de moda encaja una ruta por etapas: "
     "empresa mixta o franquicia para aprender el mercado, con una opción de compra del control el cuarto o el quinto año.</p>"),
    ("Un supermercado online español (ficticio) duda entre Portugal y México. Usa CAGE para compararlos en este negocio.",
     "<p><b>Cultural</b>: México, más cerca en idioma; Portugal, cerca en hábitos; más o menos empate. <b>Administrativa</b>: Portugal "
     "comparte el mercado único de la UE y el euro; México tiene sus propias normas y su moneda. <b>Geográfica</b>: Lisboa está a unos "
     "500 km de Madrid frente a unos 9.000 km de Ciudad de México, algo decisivo para productos perecederos y para gestionar una red de "
     "reparto. <b>Económica</b>: rentas e infraestructuras parecidas con Portugal; diferencias mayores con México.</p><p>Para un "
     "supermercado online dominan la distancia geográfica y la administrativa: <b>primero Portugal</b>, aunque México sea un mercado mayor.</p>"),
    ("Respuesta única (pregunta del curso): una empresa nacional que sale al exterior por primera vez normalmente (a) crea una filial en el "
     "extranjero para mantener sus estándares de casa; (b) empieza con licencias o franquicias; (c) empieza con una exportación controlada y "
     "de bajo riesgo; (d) forma una empresa mixta con un productor extranjero conocido.",
     "<p><b>(c)</b>. La exportación requiere poca inversión, mantiene la producción y el control en casa y enseña a la empresa cómo es el "
     "mercado antes de comprometer más. Las filiales y las empresas mixtas llegan después, a medida que crecen el conocimiento y el volumen; "
     "las licencias ceden desde el principio el control de la tecnología.</p>"),
]
