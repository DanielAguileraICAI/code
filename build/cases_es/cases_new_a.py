"""Casos nuevos de estilo examen (lote A), escritos para esta página al estilo del caso de clase Termoibérica.
Todas las empresas, personas y cifras son ficticias.

    qz-n01 Bruma Café        estrategia competitiva: cinco fuerzas, estrategias genéricas, Bowman, océano azul   (unidades 6, 3)
    qz-n02 Nordvía Bikes     salir al exterior: ADDING, CAGE, matriz de internacionalización, modos de entrada, VAN   (unidades 9, 5)
    qz-n03 Grupo Cendal      cartera: BCG, McKinsey/GE, ADL, cadena de valor, VRIO, reestructuración   (unidades 4, 7)
    qz-n04 Olla Viva         startup: Lean Startup, economía unitaria, Business Model Canvas, grupos de interés   (unidades 2, 5)
    qz-n05 Brío Fitness      árbol de rentabilidad, punto muerto, apalancamiento operativo, liderazgo en costes, ciclo de vida   (unidades 5, 6)
"""
import math

from svg import Svg, text_width, C


# ------------------------------------------------------------------ html helpers
def T(rows, head, num=()):
    return ('<div class="tbl"><table><thead><tr>' +
            "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
            "</tr></thead><tbody>" +
            "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>"
                    for r in rows) +
            "</tbody></table></div>")


def P(s):
    return "<p>%s</p>" % s


def UL(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def H(s):
    return "<h4>%s</h4>" % s


def RECO(s):
    return '<p class="reco">%s</p>' % s


def FIG(svg, cap):
    return "<figure>%s<figcaption>%s</figcaption></figure>" % (svg, cap)


def VOICES(rows):
    return T(rows, ["Quién", "Qué dijo"])


SRC = "Caso nuevo escrito para esta página al estilo del caso de clase Termoibérica. Empresa, personas y datos ficticios."


# ------------------------------------------------------------------ figures
def fig_canvas():
    """Caso 1: lienzo estratégico con cuatro curvas de valor y la acción ERRC bajo cada factor."""
    s = Svg(640, 330, "Lienzo estratégico del mercado de cafeterías: curvas de valor de las cadenas de panadería-cafetería, los tostadores "
                      "de especialidad, Bruma hoy y la propuesta Bruma Desk en ocho factores, con la acción ERRC bajo cada factor.")
    factors = ["Nivel de\nprecio", "Calidad\ndel café", "Oferta de\ncomida", "Rapidez del\nservicio", "Servicio\nen mesa", "Comodidad\npara quedarse",
               "Espacio de\ntrabajo", "Cabinas y\nreservas"]
    # factors 72 apart (69 in English) so that the longer Spanish labels and the two "incrementar" tags keep a clear gap
    X = lambda i: 100 + i * 72
    Y = lambda v: 262 - (v - 1) * 46
    for v in range(1, 6):
        s.line(82, Y(v), 625, Y(v), color="light")
        s.text(74, Y(v) + 4, str(v), size=10.5, color="muted", anchor="end")
    s.vtext(34, Y(3), "Nivel de oferta (1 bajo, 5 alto)", size=10.5, color="muted", bold=False)
    for i, f in enumerate(factors):
        s.text(X(i), 282, f, size=10, color="muted")
    tags = [("", "fg"), ("", "fg"), ("reducir", "orange"), ("", "fg"), ("eliminar", "red"), ("incrementar", "green"), ("incrementar", "green"),
            ("crear", "blue")]
    for i, (t, c) in enumerate(tags):
        if t:
            s.text(X(i), 320, t, size=10.5, color=c, bold=True)
    s.text(X(0) + 34, 320, "ERRC de Bruma Desk:", size=10.5, color="muted", anchor="middle", italic=True)
    curves = [("Cadenas de panadería-cafetería", [1, 2, 4, 5, 1, 1, 1, 1], "#8a94a6", "5 3", 1.6),
              ("Tostadores de especialidad", [4, 5, 2, 2, 2, 2, 1, 1], C["blue"], False, 1.8),
              ("Bruma hoy", [3, 3, 4, 3, 3, 3, 2, 1], C["orange"], False, 2.2),
              ("Bruma Desk", [3, 3, 2, 3, 1, 5, 5, 5], C["green"], False, 3.0)]
    # the Spanish names are longer: the legend goes in two rows of two, in two aligned columns
    col2 = 86 + 25 + text_width(curves[0][0], 10.5) + 30
    for k, (name, vals, color, dash, sw) in enumerate(curves):
        dx = (k - 1.5) * 3
        pts = [(X(i) + dx, Y(v) + (k - 1.5) * 1.5) for i, v in enumerate(vals)]
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color=color, sw=sw, dash=dash)
        for (px, py) in pts:
            s.raw('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s" stroke="#ffffff" stroke-width="1"/>' % (px, py, color))
        lx, ly = (86 if k % 2 == 0 else col2), 20 + (k // 2) * 20
        s.line(lx, ly, lx + 20, ly, color=color, sw=sw + 0.4, dash=dash)
        s.text(lx + 25, ly + 4, name, size=10.5, color="fg", anchor="start", bold=(name == "Bruma Desk"))
    return s.render()


def fig_bcg():
    """Caso 3: matriz BCG de burbujas del Grupo Cendal."""
    s = Svg(640, 330, "Matriz BCG del Grupo Cendal: Mujer es una gran vaca lechera, Brezo una estrella, Cendal Re un pequeño dilema, "
                      "y Lino Casa y Cendal Kids son perros; la caja va de Mujer a Brezo y a Cendal Re.")
    X0, X1, Y0, Y1 = 92, 612, 22, 262
    LMAX, LMIN = math.log10(4), math.log10(0.2)
    X = lambda r: X0 + (LMAX - math.log10(r)) / (LMAX - LMIN) * (X1 - X0)
    Y = lambda g: Y1 - (g + 5) / 35.0 * (Y1 - Y0)
    xm, ym = X(1), Y(10)
    # quadrant tints are background areas (drawn as paths), not boxes: the cash arrows cross them on purpose
    for qx, qy, qw, qh, qc in [(X0, Y0, xm - X0, ym - Y0, "blue_s"), (xm, Y0, X1 - xm, ym - Y0, "orange_s"),
                               (X0, ym, xm - X0, Y1 - ym, "green_s"), (xm, ym, X1 - xm, Y1 - ym, "grey")]:
        s.path("M%.1f,%.1f h%.1f v%.1f h%.1f z" % (qx, qy, qw, qh, -qw), color="none", fill=qc, sw=0)
    s.line(xm, Y0, xm, Y1, color="muted", dash=True)
    s.line(X0, ym, X1, ym, color="muted", dash=True)
    s.rect(X0, Y0, X1 - X0, Y1 - Y0, fill="none", stroke="line", rx=0)
    s.text(X0 + 8, Y0 + 16, "Estrellas", size=11, color="blue", anchor="start", bold=True)
    s.text(xm + 8, Y0 + 16, "Dilemas", size=11, color="orange", anchor="start", bold=True)
    s.text(X0 + 8, Y1 - 8, "Vacas lecheras", size=11, color="green", anchor="start", bold=True)
    s.text(X1 - 8, ym + 16, "Perros", size=11, color="muted", anchor="end", bold=True)
    for r in (4, 2, 1, 0.5, 0.25):
        s.text(X(r), Y1 + 16, ("%g" % r).replace(".", ","), size=10.5, color="muted")
    s.text((X0 + X1) / 2, Y1 + 36, "Cuota de mercado relativa (cuota propia / la del mayor rival), escala logarítmica, líder a la izquierda",
           size=10.5, color="fg", bold=True)
    for g in (0, 10, 20, 30):
        s.text(X0 - 8, Y(g) + 4, "%d%%" % g, size=10.5, color="muted", anchor="end")
    s.vtext(38, (Y0 + Y1) / 2, "Crecimiento del mercado (% anual)", size=10.5, color="fg")
    units = [("Mujer", 1.4, 1, 320, "green"), ("Brezo", 1.2, 14, 85, "blue"), ("Cendal Re", 0.278, 25, 12, "orange"),
             ("Lino Casa", 0.4, 3, 45, "grey"), ("Kids", 0.25, -2, 60, "red")]
    pos = {}
    for name, rms, g, sales, tone in units:
        cx, cy, r = X(rms), Y(g), 6 * math.sqrt(sales / 10.0)
        pos[name] = (cx, cy, r)
        s.circle(cx, cy, r, tone=tone, sw=1.6)
    cx, cy, r = pos["Mujer"]
    s.text(cx, cy, "Mujer\n320 M€", size=10.5, bold=True, valign="middle")
    cx, cy, r = pos["Brezo"]
    s.text(cx, cy - r - 6, "Brezo 85 M€", size=10.5, bold=True)
    cx, cy, r = pos["Cendal Re"]
    s.text(cx, cy - r - 7, "Cendal Re 12 M€", size=10.5, bold=True)
    cx, cy, r = pos["Lino Casa"]
    s.text(cx, cy - r - 6, "Lino Casa 45 M€", size=10.5, bold=True)
    cx, cy, r = pos["Kids"]
    s.text(cx - r - 5, cy + 4, "Kids 60 M€", size=10.5, bold=True, anchor="end")
    mx, my, mr = pos["Mujer"]
    bx, by, br = pos["Brezo"]
    def towards(cx0, cy0, rad, px, py):
        """Point at distance rad from (cx0, cy0) in the direction of (px, py)."""
        d = math.hypot(px - cx0, py - cy0)
        return cx0 + (px - cx0) / d * rad, cy0 + (py - cy0) / d * rad
    sx, sy = towards(mx, my, mr + 1, bx, by)
    ex, ey = towards(bx, by, br + 1.5, sx, sy)
    s.arrow(sx, sy, ex, ey, color="green", sw=1.6)
    rx_, ry_, rr = pos["Cendal Re"]
    sx2, sy2 = mx + mr * 0.71, my - mr * 0.71
    ex2, ey2 = towards(rx_, ry_, rr + 1.5, sx2, sy2)
    s.arrow(sx2, sy2, ex2, ey2, color="green", sw=1.4, dash="5 3")
    s.text(430, 112, "caja, por etapas", size=10.5, bold=True, color="green", anchor="end")
    return s.render()


def fig_tree():
    """Caso 5: árbol de rentabilidad de Brío Fitness, de 2024 a 2026."""
    s = Svg(640, 316, "Árbol de rentabilidad de Brío Fitness de 2024 a 2026: el EBIT del grupo se divide en EBIT por gimnasio, número de "
                      "gimnasios y costes centrales; el EBIT por gimnasio, en ingresos, costes variables y costes fijos, hasta los socios, la "
                      "cuota y cada coste fijo.")

    def link(x1, y1, x2, y2):
        mx = (x1 + x2) / 2
        s.path("M%.1f,%.1f H%.1f V%.1f H%.1f" % (x1, y1, mx, y2, x2), color="line", sw=1.4)

    leaves = [("Socios por gimnasio", "3.400 → 3.200", "red"), ("Cuota + otros ingresos", "23,50 € → 23,00 € al mes", "red"),
              ("Coste variable por socio", "2,00 € → 2,50 € al mes", "red"), ("Alquiler", "180 mil € → 205 mil €", "red"),
              ("Personal", "160 mil € → 170 mil €", "red"), ("Energía", "90 mil € → 115 mil €", "red"),
              ("Mantenimiento y otros", "70 mil € → 75 mil €", "red"), ("Amortización", "120 mil € → 120 mil €", "grey")]
    LX, LW, LH = 470, 164, 32
    lc = []
    for i, (t, v, tone) in enumerate(leaves):
        y = 6 + i * 38
        s.box(LX, y, LW, LH, v, title=t, tone=tone, size=10, title_size=10, pad=6)
        lc.append(y + LH / 2)
    mids = [("Ingresos por gimnasio", "959 mil € → 883 mil €", "red", (lc[0] + lc[1]) / 2, [0, 1]),
            ("Costes variables por gimnasio", "82 mil € → 96 mil €", "red", lc[2], [2]),
            ("Costes fijos por gimnasio", "620 mil € → 685 mil €", "red", (lc[3] + lc[7]) / 2, [3, 4, 5, 6, 7])]
    # Spanish titles are longer: the middle boxes are a little wider than in English, and a box whose title wraps
    # onto two lines is taller (52) than one with a one-line title (40), so the gaps between boxes stay as in English
    MX, MW = 298, 144
    mc = []
    for t, v, tone, cy, kids in mids:
        MH = 52 if text_width(t, 10.5, True) > MW - 16 else 40
        s.box(MX, cy - MH / 2, MW, MH, v, title=t, tone=tone, size=10.5, title_size=10.5)
        for k in kids:
            link(MX + MW, cy, LX, lc[k])
        mc.append(cy)
    GX, GW = 150, 128
    gy = (mc[0] + mc[2]) / 2 - 12
    s.box(GX, gy - 25, GW, 50, "257 mil € → 102 mil €", title="EBIT por gimnasio", tone="red", size=10.5, title_size=10.5)
    for cy in mc:
        link(GX + GW, gy, MX, cy)
    s.box(GX, 196, GW, 40, "48 → 64", title="Gimnasios", tone="green", size=10.5, title_size=10.5)
    s.box(GX, 256, GW, 40, "4,0 M€ → 5,5 M€", title="Costes centrales", tone="red", size=10.5, title_size=10.5)
    ry = 200
    s.box(6, ry - 44, 120, 88, "8,3 M€ → 1,0 M€\n= gimnasios × EBIT\npor gimnasio −\ncostes centrales", title="EBIT del grupo", tone="solid_red",
          size=10, title_size=11)
    for cy in (gy, 216, 276):
        link(126, ry, GX, cy)
    return s.render()


# ================================================================== CASE 1: Bruma Café
BRUMA = dict(
    id="qz-n01", kind="new", order=1,
    title="Bruma Café: atrapada a mitad de camino",
    toc="Bruma Café",
    top=[6, 3],
    meta="Estrategia competitiva, 10 puntos, unas 3 horas",
    card=dict(sector="Cafeterías", type="Estrategia competitiva",
              brief="Una cadena española de 104 cafeterías queda atrapada entre las panaderías baratas y los cafés de especialidad, con los costes al alza y el EBITDA muy por debajo del plan.",
              ask="¿Más barata, más premium o un sitio para trabajar: qué estrategia da una ventaja duradera?"),
    source=SRC,
    context=[
        P("<b>1. De una cafetería a 120.</b> Bruma Café abrió su primera cafetería en 2011 en una esquina del barrio universitario de Zaragoza. Su "
          "fundador, Ramón Ibars, un antiguo barista que había trabajado en Londres, tenía una idea sencilla: buen café, bollería horneada cada mañana "
          "y un sitio acogedor donde sentarse, a un precio entre el bar de barrio y las cadenas internacionales. La fórmula viajó bien. En 2024 Bruma "
          "tenía 104 cafeterías en once ciudades españolas, una clientela fiel de estudiantes y oficinistas y un margen de EBITDA por cafetería superior "
          "al 23%. En 2023 un fondo de capital riesgo compró el 40% de la empresa, y Lucía Arnedo, antigua directora de operaciones de un grupo "
          "hotelero, pasó a ser consejera delegada (CEO)."),
        P("Todas las cafeterías son propias y las gestiona la empresa, en calles comerciales y zonas de oficinas. Bruma compra el café tostado a dos "
          "tostadores españoles, hornea en dos cocinas centrales y sirve en mesa fuera de las horas punta. El plan de 2024 era ambicioso: 125 "
          "cafeterías en 2026, un ticket medio más alto gracias a una nueva carta de brunch y un EBITDA del grupo de más de 16 M€."),
        P("<b>2. Una esquina abarrotada.</b> En cinco años el mercado español de cafeterías cambió de forma. Las cadenas de panadería-cafetería "
          "abrieron más de 600 locales, con café y cruasán por menos de 2,50 €, mostradores de autoservicio y colas rápidas. En el otro extremo, los "
          "tostadores de especialidad (pequeños, independientes, con cafés de origen único y baristas formados) cobraban 3,60 € por un café con leche "
          "y se convirtieron en la referencia de calidad entre los clientes más jóvenes. Las cadenas internacionales mantuvieron sus precios cerca de "
          "3,90 € y sus locales en centros comerciales y estaciones. Las cafeteras de cápsulas en casa y en la oficina servían una taza por menos de "
          "0,50 €, y los supermercados lanzaron café frío en lata. Abrir una cafetería cuesta unos 150.000 € y unos pocos meses, pero las buenas "
          "esquinas del centro de las ciudades escasean: a menudo tres operadores pujan por el mismo local."),
        P("Los costes se movieron en contra de todos. El precio del arábica verde casi se duplicó entre 2023 y 2025, y los dos tostadores lo "
          "repercutieron en dos subidas; los propietarios de locales en calles prime subieron el alquiler en cada renovación; el salario mínimo subió "
          "y los buenos baristas se volvieron difíciles de encontrar. Mientras tanto, los clientes comparan precios en las apps de reparto y cambian "
          "de cafetería sin pensárselo dos veces."),
        P("<b>3. 2026: el año en que se rompieron los números.</b> Bruma subió los precios dos veces para proteger su margen (el café con leche pasó "
          "de 2,60 € a 2,80 €), quitó una persona de la mayoría de los turnos para contener el coste de personal y frenó las aperturas, con lo que "
          "cerró el año con 120 cafeterías. Los tickets por cafetería bajaron de 400 a 350 al día, la espera en horas punta pasó de cuatro a siete "
          "minutos y el Net Promoter Score (NPS) cayó de +38 a +21 (Anexo 1). En las entrevistas con clientes se repetía una frase: «Bruma está bien, "
          "pero no es la más barata ni la mejor». El EBITDA del grupo cerró el año por debajo de una cuarta parte del plan, y el representante del "
          "fondo en el consejo pidió «una estrategia, no otra lista de precios»."),
        P("<b>4. Tres propuestas.</b> El equipo directivo ha llevado tres opciones al consejo:"),
        UL([
            "<b>A. Bruma Express</b> (propuesta del director financiero): bajar el ticket medio un 20% para competir en precio con las cadenas de "
            "panadería, con mostradores de autoservicio y una carta más corta, y recuperar el margen con volumen.",
            "<b>B. Bruma Origen</b> (propuesta del responsable de producto): subir de gama con café de origen único, baristas formados, una reforma "
            "de todas las cafeterías y precios un 15% más altos, para competir con los tostadores de especialidad.",
            "<b>C. Bruma Desk</b> (propuesta del director de operaciones): convertir las cafeterías de las zonas de oficinas en un lugar para trabajar "
            "fuera de la oficina. Los socios pagan 39 € al mes por café de filtro ilimitado, un asiento garantizado con enchufe, wifi fiable y cabinas "
            "telefónicas que se pueden reservar, todo gestionado desde una app; el servicio en mesa y la carta de brunch desaparecen en esas "
            "cafeterías. Seis cafeterías lo prueban desde septiembre (Anexo 3).",
        ]),
        P("<b>5. La decisión.</b> El consejo se reúne el 17 de diciembre de 2026. El fundador defiende la opción B («nacimos para servir buen café, "
          "no para ser una biblioteca»); el director financiero dice que solo el volumen paga el alquiler; el fondo quiere saber qué opción da a "
          "Bruma una ventaja duradera y cuánto cuesta. Lucía Arnedo tiene que presentar una estrategia competitiva para 2027–2029 con los números "
          "que la respaldan."),
    ],
    exhibits=[
        dict(title="Anexo 1. La cafetería media de Bruma y el grupo: real 2024, plan 2026 y real 2026",
             html=T([
                 ["Cafeterías (media abierta en el año)", "104", "125", "120"],
                 ["Tickets por cafetería y día", "400", "400", "350"],
                 ["Ticket medio (€)", "4,50", "5,00", "4,80"],
                 ["Días de apertura al año", "350", "350", "350"],
                 ["Ingresos por cafetería (miles de €)", "630", "700", "588"],
                 ["Coste de las ventas (% de los ingresos)", "27%", "28%", "31%"],
                 ["Personal por cafetería (miles de €)", "185", "195", "190"],
                 ["Alquiler por cafetería (miles de €)", "80", "84", "88"],
                 ["Otros costes de la cafetería: energía, mantenimiento, marketing local (miles de €)", "46", "47", "48"],
                 ["Costes centrales del grupo (M€)", "5,5", "6,0", "6,0"],
                 ["Precio de un café con leche (€)", "2,60", "2,90", "2,80"],
                 ["Espera media en horas punta (minutos)", "4", "4", "7"],
                 ["Net Promoter Score", "+38", "+40", "+21"],
             ], ["", "Real 2024", "Plan 2026", "Real 2026"], num=(1, 2, 3)) +
             P("<i>EBITDA de la cafetería = ingresos − coste de las ventas − personal − alquiler − otros costes de la cafetería. EBITDA del grupo = "
               "cafeterías × EBITDA por cafetería − costes centrales. Con la distribución y los equipos actuales, una cafetería puede atender como "
               "máximo unos 440 tickets al día.</i>")),
        dict(title="Anexo 2. Cómo ven los clientes las ofertas (encuesta a 1.200 clientes de cafeterías; 1 = muy bajo, 5 = muy alto)",
             html=T([
                 ["Nivel de precio (5 = el más caro)", "1", "3", "4", "5", "3"],
                 ["Calidad del café", "2", "3", "5", "3", "3"],
                 ["Oferta de comida", "4", "4", "2", "4", "2"],
                 ["Rapidez del servicio", "5", "3", "2", "3", "3"],
                 ["Servicio en mesa", "1", "3", "2", "1", "1"],
                 ["Comodidad para quedarse", "1", "3", "2", "3", "5"],
                 ["Espacio de trabajo: enchufes, wifi, silencio", "1", "2", "1", "2", "5"],
                 ["Cabinas telefónicas y reserva de asiento", "1", "1", "1", "1", "5"],
                 ["Precio de un café con leche (€)", "1,60", "2,80", "3,60", "3,90", "39 € al mes, café de filtro ilimitado"],
             ], ["Factor", "Cadenas de panadería-cafetería", "Bruma hoy", "Tostadores de especialidad", "Cadenas internacionales",
                 "Bruma Desk (cafeterías piloto)"],
                 num=(1, 2, 3, 4))),
        dict(title="Anexo 3. Piloto de Bruma Desk (seis cafeterías en zonas de oficinas, septiembre–noviembre de 2026, por cafetería, anualizado) "
                   "y voces",
             html=T([
                 ["Socios de pago por cafetería", "160"],
                 ["Cuota de socio (€ al mes)", "39"],
                 ["Visitas por socio al mes", "14"],
                 ["Coste del café de filtro ilimitado por visita (€)", "0,40"],
                 ["Comida y bebida extra comprada por visita (€; coste de las ventas 31%)", "2,50"],
                 ["Tickets de paso perdidos porque los socios ocupan los asientos", "−5%"],
                 ["Reforma por cafetería: cabinas, enchufes, paneles acústicos (€)", "60.000"],
                 ["Cafeterías de Bruma situadas en zonas de oficinas", "40 de 120"],
             ], ["Dato del piloto", "Valor"], num=(1,)) +
             VOICES([
                 ["Fundador", "«Nacimos para servir buen café. Si nos convertimos en una biblioteca, perdemos el alma.»"],
                 ["Director financiero", "«Al alquiler le da igual nuestra alma. Solo el volumen paga una esquina prime.»"],
                 ["Responsable de producto", "«Al lado de cada una de nuestras mejores cafeterías abre un tostador de especialidad. Hacen mejor café que "
                                             "nosotros, y los clientes lo saben.»"],
                 ["Responsable de una cafetería piloto", "«Las mañanas están llenas de portátiles y la cola para llevar de las ocho es más corta. Algunos "
                                                         "habituales se quejan de que no encuentran mesa.»"],
                 ["Socio de Bruma Desk, consultor", "«Pago 39 € en lugar de 180 € por un puesto en un coworking. Vengo tres o cuatro días a la semana y "
                                                    "como aquí.»"],
                 ["Representante del fondo en el consejo", "«Enséñame algo que nadie pueda copiar en un año.»"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Cinco fuerzas",
             stem="Aplica las cinco fuerzas de Porter a la industria de las cafeterías en las ciudades españolas. Para cada fuerza indica su "
                  "intensidad (alta, media o baja) y la evidencia del caso, y concluye sobre el atractivo de la industria para una cadena de precio "
                  "medio como Bruma.",
             answer=H("Estructura") + P("Una línea por fuerza: intensidad, el factor que la explica y la evidencia del caso. Después, una conclusión "
                                        "sobre el atractivo y lo que significa para Bruma.") +
             H("Análisis") + UL([
                 "<b>Rivalidad entre competidores: alta.</b> Muchos rivales con ofertas parecidas (cadenas de panadería-cafetería con más de 600 "
                 "locales nuevos, tostadores de especialidad, cadenas internacionales, bares), costes de cambio nulos y precios a la vista. Bruma "
                 "subió los precios dos veces y aun así perdió 50 tickets por cafetería y día (400 → 350, −12,5%).",
                 "<b>Amenaza de nuevos entrantes: media.</b> El dinero no es la barrera (unos 150.000 € y unos pocos meses por cafetería) y el "
                 "saber hacer se puede contratar; la barrera real es la ubicación, porque las esquinas prime escasean y tres operadores pujan por "
                 "cada una. Los tostadores de especialidad siguen abriendo al lado de las mejores cafeterías de Bruma.",
                 "<b>Amenaza de sustitutivos: alta para el café, baja para el lugar.</b> Las cápsulas en casa y en la oficina cuestan menos de "
                 "0,50 € la taza, frente a 2,80 € por un café con leche en Bruma, y los supermercados venden café frío en lata. Ninguno sustituye "
                 "un sitio cómodo donde sentarse o trabajar.",
                 "<b>Poder de negociación de los clientes: medio-alto.</b> Cada cliente compra poco, pero cambia sin coste y compara precios en las "
                 "apps. Los clientes castigaron enseguida el peor servicio: NPS +38 → +21 cuando la espera en hora punta pasó de 4 a 7 minutos.",
                 "<b>Poder de negociación de los proveedores: alto.</b> Propietarios de locales prime (alquiler por cafetería 80 → 88 mil €, "
                 "+10%), café (el arábica verde casi se duplicó; coste de las ventas del 27% al 31% de los ingresos, con solo dos tostadores) y "
                 "mano de obra (salario mínimo más alto, baristas escasos).",
             ]) +
             H("Conclusión") +
             RECO("Atractivo bajo a medio para una cadena de precio medio: la rivalidad, los sustitutivos y los proveedores aprietan el margen por "
                  "tres lados, y por eso el margen de EBITDA de la cafetería media cayó del 23,6% en 2024 al 13,6% en 2026 (P3). Bruma no puede "
                  "cambiar las fuerzas; tiene que elegir una posición donde presionen menos: o una posición de costes que difícilmente alcanzará con "
                  "alquileres prime, o un valor que las cadenas de panadería y las cápsulas no ofrecen, como un sitio donde quedarse y trabajar.")),
        dict(pts=1.0, topic="Estrategias genéricas y reloj de Bowman",
             stem="Con las estrategias competitivas genéricas de Porter y el reloj estratégico de Bowman, diagnostica la posición competitiva de "
                  "Bruma en 2024 y en 2026. ¿Dónde está en el reloj, y adónde la llevarían las opciones A y B?",
             answer=H("Estructura") + P("Primero el veredicto; después la evidencia en los dos ejes del reloj (precio y valor percibido) en 2024 y "
                                        "2026, y por último adónde llevarían a Bruma las opciones A y B.") +
             H("Análisis") + UL([
                 "<b>Estrategia genérica: atrapada a mitad de camino.</b> Bruma no es líder en costes (un café con leche en una cadena de panadería "
                 "cuesta 1,60 € frente a 2,80 €, y esas cadenas son más rápidas: rapidez 5 frente a 3 en el Anexo 2) ni está diferenciada (calidad "
                 "del café 3 frente a 5 de los tostadores de especialidad). Su curva de valor está en 3 o 4 en casi todos los factores: no hay nada "
                 "que haga mejor que nadie. Lo dicen los clientes: «no es la más barata ni la mejor».",
                 "<b>2024: cerca de la ruta híbrida (3)</b>: precio medio con buen valor percibido (NPS +38, 4 minutos de espera, servicio en "
                 "mesa). Funcionaba: margen de EBITDA por cafetería del 23,6%.",
                 "<b>2026: deslizándose hacia una ruta de fracaso.</b> El precio subió (café con leche +7,7%: 2,60 → 2,80; ticket medio +6,7%: "
                 "4,50 → 4,80) mientras el valor percibido bajaba (espera de 4 → 7 minutos, NPS +38 → +21, una persona menos por turno). Un precio "
                 "más alto por el mismo valor o menos es la ruta 6 o 7 del reloj, y los clientes se van: tickets −12,5%.",
                 "<b>La opción A</b> lleva a Bruma a las rutas 1–2 (precio bajo) frente a cadenas que ya tienen costes y precios más bajos: incluso "
                 "tras una rebaja del 20%, su café con leche costaría 2,80 × 0,8 = 2,24 €, todavía un 40% por encima de sus 1,60 €.",
                 "<b>La opción B</b> la lleva a las rutas 4–5 (diferenciación), donde los tostadores de especialidad ya puntúan 5 en calidad del "
                 "café: Bruma llegaría tarde, como imitadora y con una base de alquileres más alta.",
             ]) +
             H("Conclusión") +
             RECO("El problema de Bruma no es su nivel de precios sino la falta de una posición: en 2026 cobra más por menos. Ni A ni B le dan algo "
                  "en lo que pueda ser la mejor; la P5 pone a prueba una tercera vía.")),
        dict(pts=1.5, topic="Economía de la cafetería y punto muerto",
             stem="Con el Anexo 1, calcula el EBITDA de la cafetería media en 2024, en el plan 2026 y en 2026, y el EBITDA del grupo. Explica la "
                  "caída de 2024 a 2026 por sus causas (ingresos, coste de las ventas, costes fijos). Después calcula cuántos tickets al día necesita "
                  "una cafetería para alcanzar el punto muerto en 2026 y su margen de seguridad.",
             answer=H("Estructura") + P("Una pequeña cuenta de resultados por cafetería para las tres columnas, la cifra del grupo, un puente de 2024 "
                                        "a 2026 y el punto muerto.") +
             T([
                 ["Ingresos", "630,0", "700,0", "588,0"],
                 ["Coste de las ventas", "−170,1 (27%)", "−196,0 (28%)", "−182,3 (31%)"],
                 ["Personal + alquiler + otros (fijos)", "−311,0", "−326,0", "−326,0"],
                 ["<b>EBITDA de la cafetería</b>", "<b>148,9</b>", "<b>178,0</b>", "<b>79,7</b>"],
                 ["Margen de EBITDA de la cafetería", "23,6%", "25,4%", "13,6%"],
                 ["Ingresos del grupo (cafeterías × ingresos por cafetería, M€)", "65,5", "87,5", "70,6"],
                 ["EBITDA del grupo (cafeterías × EBITDA por cafetería − centrales, M€)", "104 × 148,9 − 5.500 = 10,0",
                  "125 × 178 − 6.000 = 16,25", "120 × 79,7 − 6.000 = 3,6"],
                 ["Margen de EBITDA del grupo", "15,2%", "18,6%", "5,1%"],
             ], ["Miles de € por cafetería", "2024", "Plan 2026", "2026"], num=(1, 2, 3)) +
             H("Análisis") + UL([
                 "Los ingresos del grupo crecieron un 7,7% (65,5 → 70,6), pero el EBITDA del grupo cayó casi dos tercios (10,0 → 3,6) y solo llegó "
                 "al 22% del plan (3,6 / 16,25).",
                 "<b>Puente por cafetería, 2024 → 2026 (−69,2 mil €):</b> (1) menos ingresos, 630 → 588, al margen de contribución de 2024 del 73%: "
                 "−42 × 0,73 = <b>−30,7 mil € (el 44% de la caída)</b>; (2) coste de las ventas 4 puntos más alto sobre los ingresos de 2026: "
                 "−0,04 × 588 = <b>−23,5 mil € (34%)</b>; (3) costes fijos 15 mil € más altos (alquiler +8, personal +5, otros +2): <b>−15,0 mil € "
                 "(22%)</b>. Comprobación: 148,9 − 30,7 − 23,5 − 15,0 = 79,7.",
                 "Los ingresos cayeron porque los tickets bajaron un 12,5% mientras el ticket medio subía un 6,7%: las subidas de precio no "
                 "compensaron los clientes perdidos.",
                 "<b>Punto muerto 2026:</b> contribución por ticket = 4,80 × (1 − 0,31) = 3,31 €; punto muerto = 326.000 / 3,312 = 98.430 tickets "
                 "al año = <b>281 al día</b>; margen de seguridad = (350 − 281) / 350 = <b>20%</b>. En 2024: 311.000 / (4,50 × 0,73) = 94.673 "
                 "tickets = 270 al día, margen de seguridad (400 − 270) / 400 = 32%.",
                 "Si se suma la parte de costes centrales de cada cafetería (6.000 / 120 = 50 mil €), el punto muerto es (326 + 50) / 3,312 = "
                 "113.527 tickets = 324 al día: el grupo está solo un (350 − 324) / 350 = 7% por encima del punto muerto.",
             ]) +
             H("Conclusión") +
             RECO("La caída es un apretón en tres frentes a la vez, y el mayor es el volumen (44%). Cualquier estrategia tiene que recuperar "
                  "clientes primero: recortar más personal o volver a subir precios empujaría a las cafeterías por debajo de un punto muerto que, a "
                  "nivel de grupo, está solo a un 7%.")),
        dict(pts=1.5, topic="Las opciones A y B en números",
             stem="Evalúa con números las opciones A (Bruma Express) y B (Bruma Origen). <ul><li>Para A: ¿cuántos tickets al día necesitaría una "
                  "cafetería para mantener su EBITDA de 2026 tras bajar el ticket medio un 20% (sin cambios en el coste de las ventas por ticket ni "
                  "en los costes fijos)? ¿Es viable?</li><li>Para B, la dirección espera un ticket medio un 15% más alto, un coste de las ventas del "
                  "33% de los ingresos, un coste de personal 25 mil € más alto por cafetería y un 10% menos de tickets. ¿Cuál sería el EBITDA de la "
                  "cafetería, y cuánto podrían caer los tickets antes de que B sea peor que la situación actual?</li></ul>"
                  "¿Qué riesgos de cada estrategia genérica se aplican aquí?",
             answer=H("Estructura") + P("Calcular cada opción frente al EBITDA actual de la cafetería, 79,7 mil €, comprobar si es viable y "
                                        "después nombrar los riesgos de la estrategia genérica que hay detrás de cada una.") +
             H("Opción A: Bruma Express (precio bajo)") + UL([
                 "Nuevo ticket medio 4,80 × 0,8 = 3,84 €; el coste de las ventas por ticket sigue en 0,31 × 4,80 = 1,49 €, así que la contribución "
                 "por ticket baja de 3,31 € a 3,84 − 1,49 = 2,35 € (−29%).",
                 "Tickets necesarios para mantener el EBITDA actual: (326 + 79,7) / 2,352 = 172.500 al año = <b>493 al día, +41%</b>. Solo para "
                 "llegar al punto muerto: 326.000 / 2,352 = 138.605 al año = 396 al día (+13%).",
                 "No es viable: con la distribución y los equipos actuales, una cafetería puede atender unos 440 tickets al día. Más volumen exige "
                 "más personal y más espacio, lo que sube los costes fijos que el cálculo mantiene constantes.",
                 "Riesgos del liderazgo en costes: Bruma no es el operador de menor coste (alquileres prime, servicio en mesa), los rivales con una "
                 "base de costes más baja pueden igualar cualquier rebaja y el precio es lo más fácil de imitar. Las cadenas de panadería seguirían "
                 "siendo más baratas (1,60 € frente a 2,24 € por un café con leche).",
             ]) +
             H("Opción B: Bruma Origen (diferenciación)") + UL([
                 "Ticket medio 4,80 × 1,15 = 5,52 €; tickets 350 × 0,9 = 315 al día; ingresos 315 × 5,52 × 350 = 608,6 mil €.",
                 "Contribución = 608,6 × (1 − 0,33) = 407,7 mil €; costes fijos 326 + 25 = 351 mil €; EBITDA de la cafetería = <b>56,7 mil € "
                 "(9,3%)</b>, 23 mil € peor que hoy, y eso antes de pagar la reforma.",
                 "Punto de indiferencia: contribución por ticket 5,52 × 0,67 = 3,70 €; tickets necesarios (351 + 79,7) / 3,698 = 116.461 al año = "
                 "<b>333 al día</b>. B solo supera la situación actual si los tickets caen menos de un 5% tras una subida de precio del 15%.",
                 "Riesgos de la diferenciación: una singularidad por la que el cliente no quiere pagar, una prima demasiado alta y la imitación. "
                 "Aquí los tostadores de especialidad ya ocupan esa posición (calidad del café 5 frente a 3) y abren al lado de las mejores "
                 "cafeterías de Bruma.",
             ]) +
             H("Recomendación") +
             RECO("Rechazar A: necesita 493 tickets al día en cafeterías que pueden atender 440. No adoptar B como reposicionamiento de toda la "
                  "cadena: baja el EBITDA salvo que el volumen se mantenga casi por completo. Quedarse de B solo con lo que es barato y visible (una "
                  "mezcla de la casa de más calidad) y buscar una posición en la que Bruma pueda ser la mejor (P5).")),
        dict(pts=2.0, topic="Océano azul: lienzo estratégico y ERRC",
             stem="Dibuja el lienzo estratégico con las curvas de valor del Anexo 2 y construye la matriz ERRC (eliminar, reducir, incrementar, "
                  "crear) de Bruma Desk. ¿Es un océano azul o solo otro segmento? Usa los datos del piloto del Anexo 3 para estimar la contribución "
                  "anual adicional por cafetería y el plazo de recuperación (payback) de la reforma.",
             answer=H("Estructura") + P("Dibujar el lienzo (factores en el eje horizontal, nivel de oferta en el vertical), leer las curvas, construir "
                                        "la matriz ERRC, comprobar los rasgos de una buena estrategia de océano azul y terminar con la economía "
                                        "del piloto.") +
             FIG(fig_canvas(), "Lienzo estratégico a partir del Anexo 2 (las cadenas internacionales, sin dibujar, siguen una curva parecida a la de "
                               "Bruma con un precio más alto). Bruma hoy no destaca en ningún factor; Bruma Desk se separa en los tres factores de "
                               "la derecha.") +
             H("Matriz ERRC de Bruma Desk") +
             T([["Servicio en mesa (3 → 1); la carta de brunch", "Oferta de comida (4 → 2); el foco en la rotación rápida para llevar",
                 "Comodidad para quedarse (3 → 5); espacio de trabajo: enchufes, wifi, silencio (2 → 5)",
                 "Cabinas telefónicas y reserva de asiento en una app (1 → 5); una cuota mensual en lugar de pagar por taza"]],
               ["Eliminar", "Reducir", "Incrementar", "Crear"]) +
             H("¿Es un océano azul?") + UL([
                 "<b>Foco</b>: invierte en tres factores y recorta otros, mientras que Bruma hoy se reparte con un 3 en todo.",
                 "<b>Divergencia</b>: su curva puntúa 5 donde todos los rivales puntúan 1–3 (comodidad, espacio de trabajo, cabinas y "
                 "reservas): no se parece a ninguno de los cuatro rivales.",
                 "<b>Un lema convincente</b>: «tu oficina a la vuelta de la esquina por 39 € al mes».",
                 "<b>Nueva demanda</b>: se dirige a los no clientes de las cafeterías (trabajadores en remoto e híbridos que trabajan en casa o pagan "
                 "180 € por un puesto en un coworking) y hace irrelevante la comparación de precios con las cadenas de panadería y las cápsulas: una "
                 "cápsula no sustituye un asiento con enchufe.",
                 "<b>Límites</b>: es un océano azul en un segmento (40 de las 120 cafeterías están en zonas de oficinas), y los espacios de "
                 "coworking o los vestíbulos de hotel podrían entrar. Lo difícil de copiar en un año es una red de 40 locales céntricos con una sola "
                 "cuota.",
             ]) +
             H("Economía del piloto por cafetería (anualizada, Anexo 3)") + UL([
                 "Ingresos por cuotas: 160 × 39 € × 12 = <b>+74.880 €</b>.",
                 "Visitas al año: 160 × 14 × 12 = 26.880. Café de filtro: 26.880 × 0,40 € = <b>−10.752 €</b>.",
                 "Comida y bebida extra: 26.880 × 2,50 € × (1 − 0,31) = <b>+46.368 €</b> de contribución.",
                 "Tickets de paso perdidos: 350 × 5% × 350 días = 6.125 tickets × 3,31 € = <b>−20.286 €</b>.",
                 "Contribución adicional neta: 74.880 − 10.752 + 46.368 − 20.286 = <b>90.210 € al año</b>. Plazo de recuperación de la reforma de "
                 "60.000 € = 60.000 / 90.210 = 0,67 años, unos <b>8 meses</b>. El EBITDA de la cafetería pasaría de 79,7 mil € a 169,9 mil €, el 24% "
                 "de unos ingresos de unos 700 mil € (588 + 74,9 + 67,2 − 29,4).",
             ]) +
             RECO("Bruma Desk es la única opción con una curva de valor distintiva y números positivos. Hay que extenderla a las cafeterías de zonas "
                  "de oficinas, pero leer el piloto con cuidado: tres meses en seis cafeterías elegidas pueden exagerar el número de socios (efecto "
                  "novedad). Incluso con la mitad de los socios, el plazo de recuperación sigue por debajo de dos años (P7).")),
        dict(pts=0.5, topic="Teoría: reloj de Bowman",
             stem="En el reloj estratégico de Bowman, una empresa que ofrece un valor añadido percibido alto a un precio bajo, y que solo puede "
                  "sostenerlo con una base de costes inferior a la de sus rivales, sigue:",
             opts=[("Una estrategia sin adornos (ruta 1)", False), ("Una estrategia híbrida (ruta 3)", True),
                   ("Una estrategia de diferenciación enfocada (ruta 5)", False), ("Una estrategia de precios de monopolio (ruta 6)", False)],
             why="La <b>híbrida (3)</b> combina un precio bajo con un valor percibido alto; necesita una ventaja en costes para pagar ese valor y es "
                 "una forma habitual de ganar cuota. La ruta 1 es precio bajo con valor bajo; la 5 es un precio alto por un valor alto en un "
                 "segmento; de la 6 a la 8 son rutas de fracaso, en las que el precio está por encima del valor entregado (Bruma en 2026 se "
                 "deslizaba hacia ellas)."),
        dict(pts=2.0, topic="Pregunta integradora: propuesta al consejo",
             stem="Asume el papel de la consejera delegada. Redacta la propuesta de una página para el consejo del 17 de diciembre: la estrategia "
                  "competitiva que eliges para 2027–2029 y por qué (con las herramientas anteriores), qué pasa con las 80 cafeterías que no están en "
                  "zonas de oficinas, tres acciones para los primeros seis meses, el impacto financiero que esperas y cuatro indicadores con "
                  "objetivos.",
             answer=H("Estructura") + P("Un memorando al consejo: la decisión en una frase, por qué (herramientas y números), el plan para cada tipo "
                                        "de cafetería, los primeros seis meses, el dinero y los indicadores.") +
             H("Propuesta") + UL([
                 "<b>Decisión.</b> Bruma deja de intentar ser un poco de todo. Su posición pasa a ser «el mejor sitio para quedarse»: Bruma Desk "
                 "(un movimiento de océano azul) en las 40 cafeterías de zonas de oficinas y, en las otras 80, la vuelta a la posición híbrida de "
                 "2024 (precio justo, buen servicio, comodidad). Ni guerra de precios (A) ni reposicionamiento premium de toda la cadena (B).",
                 "<b>Por qué.</b> Cinco fuerzas: la rivalidad, los sustitutivos y los proveedores aprietan a una cafetería de precio medio. Bowman: "
                 "en 2026 Bruma cobra más por menos, la zona de fracaso. A necesita 493 tickets al día en cafeterías que pueden atender 440; B baja "
                 "el EBITDA de la cafetería de 79,7 mil € a 56,7 mil €; Desk añade 90 mil € al año por cafetería con un plazo de recuperación de 8 "
                 "meses.",
                 "<b>Bruma Desk en 40 cafeterías.</b> Con los datos del piloto: 40 × 90,2 mil € = 3,6 M€ más de EBITDA al año, por 34 × 60 mil € = "
                 "2,0 M€ de reformas (seis cafeterías ya están hechas). Caso prudente con la mitad de socios (80): 37.440 − 5.376 + 23.184 − 20.286 "
                 "= 35,0 mil € por cafetería, plazo de recuperación de 1,7 años: sigue mereciendo la pena.",
                 "<b>Las otras 80 cafeterías.</b> Recuperar una persona en horas punta donde la espera supere los cinco minutos, simplificar la "
                 "carta, ninguna subida de precio en 2027 y una mezcla de la casa de más calidad. Cada 20 tickets diarios recuperados valen 20 × 350 × 3,31 € "
                 "= 23,2 mil € por cafetería, 1,9 M€ en las 80 cafeterías.",
                 "<b>Primeros seis meses.</b> (1) Desk en 15 cafeterías de oficinas más antes de junio de 2027, más una cuota corporativa vendida a "
                 "empresas con trabajo híbrido; (2) refuerzo de personal en horas punta y carta más corta en las demás cafeterías; (3) un contrato "
                 "de precio fijo a 12 meses con los dos tostadores, y ninguna apertura nueva fuera de las zonas de oficinas.",
                 "<b>Impacto financiero.</b> Un EBITDA del grupo de unos 9 M€ en 2028: 3,6 hoy + 3,6 de Desk + 1,9 de los tickets recuperados = "
                 "9,1 M€, cerca de los 10,0 M€ de 2024.",
             ]) +
             T([
                 ["Socios de Desk por cafetería (40 cafeterías)", "160 en el piloto", "≥ 120 de media"],
                 ["Tasa de abandono (churn) mensual de los socios de Desk", "sin medir", "≤ 5%"],
                 ["Tickets por cafetería y día, las otras 80 cafeterías", "350", "≥ 370"],
                 ["Espera en horas punta", "7 minutos", "≤ 4 minutos"],
                 ["Net Promoter Score", "+21", "≥ +35"],
                 ["EBITDA del grupo", "3,6 M€", "≥ 7 M€ en 2027, unos 9 M€ en 2028"],
             ], ["Indicador", "2026", "Objetivo a final de 2027"]) +
             RECO("Pedir al consejo los 2,0 M€ de reformas de Desk en dos tramos: 15 cafeterías ahora y las otras 19 en el segundo semestre de 2027 "
                  "si los socios por cafetería superan los 120 en junio. La respuesta al fondo: una cafetería se puede copiar en un año; una red de "
                  "40 cafeterías de oficinas con una sola cuota, no.")),
    ],
)


# ================================================================== CASE 2: Nordvía Bikes
NORDVIA = dict(
    id="qz-n02", kind="new", order=2,
    title="Nordvía Bikes: salir al exterior",
    toc="Nordvía Bikes",
    top=[9, 5],
    meta="Estrategia internacional, 10 puntos, unas 3 horas",
    card=dict(sector="Bicicletas eléctricas", type="Estrategia internacional",
              brief="Un fabricante vasco de bicicletas eléctricas con baterías propias ve estancarse el mercado ibérico. Su consejo quiere el 35% de los ingresos fuera en 2030.",
              ask="¿En qué países entrar, en qué orden y con qué modo de entrada?"),
    source=SRC,
    context=[
        P("<b>1. Bicicletas eléctricas vascas desde 2013.</b> Nordvía Bikes nació en Vitoria-Gasteiz en 2013 de la mano de Josu Arana, un "
          "ingeniero electrónico que había diseñado sistemas de baterías para la industria del automóvil. Su apuesta era que el punto débil de las "
          "bicicletas eléctricas era la batería, no el cuadro. Nordvía diseña sus propios packs de baterías y su software de gestión de la batería, "
          "compra los cuadros a dos fabricantes taiwaneses y los motores a un proveedor alemán, y lo monta todo en Vitoria. Sus packs duran más que "
          "la media del mercado y, desde 2020, ofrece una <b>garantía de cinco años en la batería</b>, frente a los dos años habituales en la "
          "industria. Ane Garmendia, antigua consultora de estrategia, es consejera delegada (CEO) desde 2022."),
        P("Nordvía vende bicicletas eléctricas urbanas y de trekking a un precio de venta al público de unos 2.500 € a través de 420 tiendas de "
          "bicicletas independientes en España y Portugal, que ganan un margen de alrededor del 40%, y de su propia web (15% de las unidades). En "
          "2026 vendió 64.000 bicicletas por 96 M€ con 280 empleados. Su planta puede montar 90.000 bicicletas al año. Sus propios técnicos llevan "
          "el servicio posventa que respalda la garantía de la batería y forman a las tiendas españolas en Vitoria dos veces al año."),
        P("<b>2. Un mercado doméstico que dejó de crecer.</b> Tras el auge de la pandemia, el mercado español de bicicletas eléctricas se "
          "estancó. Las tiendas se quedaron con demasiado stock en 2024 e hicieron grandes descuentos, las marcas asiáticas llegaron por internet "
          "con precios un 30% más bajos y se recortaron las ayudas regionales a la compra que habían tirado de la demanda. Nordvía mantuvo una "
          "cuota de alrededor del 19% del mercado español, pero su margen operativo cayó del 9,0% en 2024 al 5,2% en 2026, y el plan de 78.000 "
          "bicicletas de 2026 se incumplió en un 18% (Anexo 2). En junio de 2026 el consejo, en el que la familia del fundador tiene el 60% y un "
          "fondo de inversión regional el 40%, fijó un nuevo objetivo: <b>el 35% de los ingresos fuera de España y Portugal en 2030</b>."),
        P("<b>3. Tres mercados candidatos.</b> El equipo de estrategia ha preseleccionado tres países (Anexo 1)."),
        UL([
            "<b>Francia</b> es el gran mercado más cercano: 750.000 bicicletas eléctricas al año, con un crecimiento del 8% y ciudades que invierten "
            "mucho en carriles bici. Nordvía no tiene marca allí, pero las tiendas francesas funcionan de forma muy parecida a las españolas. Hay dos "
            "formas de entrar sobre la mesa: un distribuidor nacional exclusivo en Lyon que ya lleva once marcas y pide un margen del 25% más una "
            "flota de demostración, o una filial comercial propia que iría captando tiendas una a una (Anexo 2).",
            "<b>Alemania</b> es el mayor mercado de bicicletas eléctricas de Europa (2 millones de unidades al año) y el más exigente: los "
            "compradores recorren largas distancias, dominan las bicicletas de trekking y de carga, las tiendas son profesionales y fieles a unas "
            "pocas marcas alemanas fuertes, y los estándares de servicio son altos. El fundador de Hainbach Rad, una marca familiar de bicicletas "
            "eléctricas de trekking y de carga de Hesse con 160 tiendas, 22 M€ de ventas y un EBITDA de 1,4 M€, ha ofrecido vender el 100% de la "
            "empresa por 14 M€ porque no tiene sucesor.",
            "<b>México</b> es el mercado que más le gusta al fundador: el mismo idioma, una clase media creciente en Monterrey y Guadalajara y un "
            "mercado que crece un 15% al año desde una base pequeña. Pero las bicicletas eléctricas se venden a la mitad del precio europeo, hay "
            "pocos carriles bici, el robo es una gran preocupación y las bicicletas eléctricas terminadas importadas de la UE pagan un arancel del "
            "20% (el 5% las piezas). Grupo Ferraz, un ensamblador de motos de Monterrey, propone una licencia: montaría y vendería bicicletas Nordvía "
            "y pagaría un royalty del 6% sobre las ventas, con acceso al software de baterías de Nordvía.",
        ]),
        P("<b>4. Dinero y personas.</b> Nordvía tiene 9 M€ en caja, y su banco le prestaría hasta 15 M€ más. Aparte de la consejera delegada, "
          "nadie en el equipo directivo ha trabajado fuera, y nadie habla alemán."),
        P("<b>5. La decisión.</b> El consejo se reúne el 20 de enero de 2027. El fundador quiere empezar por México; el director del fondo prefiere "
          "comprar Hainbach y «hacerse con Alemania de un solo movimiento»; el director comercial advierte que Nordvía «conoce a las tiendas, pero "
          "solo a las españolas». La consejera delegada debe proponer en qué mercados entrar, en qué orden y con qué modo de entrada, y mostrar "
          "cómo llega el plan al objetivo del 35%."),
    ],
    exhibits=[
        dict(title="Anexo 1. Los tres mercados candidatos comparados con España, 2026",
             html=T([
                 ["Mercado de bicicletas eléctricas (miles de unidades al año)", "300", "750", "2.000", "120"],
                 ["Crecimiento esperado del mercado 2026–2030 (% anual)", "2%", "8%", "3%", "15%"],
                 ["Precio medio de venta al público de una bicicleta eléctrica (€)", "2.400", "2.600", "3.000", "1.300"],
                 ["PIB per cápita (miles de €)", "32", "41", "50", "12"],
                 ["Cuota de las tres mayores marcas", "38%", "35%", "45%", "30%"],
                 ["Tipo principal de bicicleta eléctrica vendida", "Urbana", "Urbana", "Trekking y carga", "Urbana, precio de entrada"],
                 ["Idioma", "Español", "Francés", "Alemán", "Español"],
                 ["Distancia desde Vitoria y plazo de entrega", "–", "900 km, 2 días en camión", "1.700 km, 3 días en camión",
                  "9.300 km, 5 semanas por mar"],
                 ["Arancel sobre bicicletas eléctricas terminadas desde España", "–", "0% (UE)", "0% (UE)", "20% (piezas 5%)"],
                 ["Normas de producto", "Norma UE", "Misma norma UE", "Misma norma UE; normas de servicio exigentes", "Certificación propia, 4–6 meses"],
                 ["Notoriedad de la marca Nordvía", "41%", "4%", "1%", "2%"],
             ], ["", "España (mercado doméstico)", "Francia", "Alemania", "México"], num=(1, 2, 3, 4))),
        dict(title="Anexo 2. Nordvía en cifras, y las dos formas de entrar en Francia",
             html=T([
                 ["Bicicletas vendidas (miles)", "70", "66", "78", "64"],
                 ["Ingresos (M€)", "101,5", "97,0", "117,0", "96,0"],
                 ["Precio medio a la tienda (€)", "1.450", "1.470", "1.500", "1.500"],
                 ["Margen operativo (EBIT)", "9,0%", "6,5%", "10,0%", "5,2%"],
                 ["Capacidad de la planta utilizada (de 90.000 bicicletas)", "78%", "73%", "87%", "71%"],
                 ["Ingresos fuera de España y Portugal", "2%", "3%", "4%", "3%"],
             ], ["", "2024", "2025", "Plan 2026", "Real 2026"], num=(1, 2, 3, 4)) +
             P("<b>Francia: flujos de caja para Nordvía (M€) y bicicletas vendidas, por año desde la entrada</b>") +
             T([
                 ["Distribuidor exclusivo: flujo de caja", "−0,2", "0,4", "0,6", "0,7", "0,8", "0,8"],
                 ["Distribuidor exclusivo: bicicletas vendidas", "–", "2.000", "3.500", "4.500", "5.500", "6.000"],
                 ["Filial comercial propia: flujo de caja", "−2,0", "−0,4", "0,6", "1,4", "2,0", "2,4"],
                 ["Filial comercial propia: bicicletas vendidas", "–", "1.000", "3.500", "6.500", "9.000", "11.000"],
                 ["Factor de descuento al 10%", "1,000", "0,909", "0,826", "0,751", "0,683", "0,621"],
             ], ["Año", "0", "1", "2", "3", "4", "5"], num=(1, 2, 3, 4, 5, 6)) +
             P("<i>Tasa de descuento del 10%. La filial formaría a las tiendas francesas en el servicio de baterías de Nordvía; el distribuidor "
               "vendería Nordvía junto a otras once marcas.</i>")),
        dict(title="Anexo 3. Voces (entrevistas de la consejera delegada, diciembre de 2026)",
             html=VOICES([
                 ["Fundador", "«En México hablan nuestro idioma y el mercado crece un 15%. Europa está llena de marcas.»"],
                 ["Director del fondo en el consejo", "«Hainbach nos da 160 tiendas alemanas mañana mismo. Construir eso nosotros lleva diez años.»"],
                 ["Director financiero", "«Tenemos 9 M€ en caja y un margen del 5%. Si Hainbach sale mal, los que estaremos en venta seremos nosotros.»"],
                 ["Director de ingeniería", "«Nuestro software de baterías es la joya de la corona. No lo quiero en un taller de motos de Monterrey.»"],
                 ["Director comercial", "«Sabemos ganarnos a una tienda española. No sé cómo ganarme a una alemana, y no perdonan una bicicleta que "
                                        "pasa tres semanas en el taller.»"],
                 ["Propietario de Hainbach Rad", "«Mis tiendas son fieles a mí y a Hainbach. Nunca han oído hablar de Nordvía.»"],
                 ["Distribuidor francés", "«Llevamos once marcas. Empujaremos la vuestra si el margen es del 25% y pagáis la flota de demostración.»"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Por qué salir fuera: ADDING",
             stem="¿Por qué debería Nordvía salir al exterior? Usa la ficha de valor ADDING (aumentar el volumen, disminuir costes, diferenciar, "
                  "mejorar el atractivo de la industria, normalizar el riesgo, generar conocimiento) y di, con evidencia y números del caso, qué "
                  "componentes son fuertes y cuáles débiles para Nordvía.",
             answer=H("Estructura") + P("Una línea por componente con su fuerza para Nordvía y la evidencia; después, lo que el perfil dice sobre "
                                        "adónde ir.") +
             H("Análisis") + T([
                 ["Aumentar el volumen (crecimiento)", "Fuerte", "España crece un 2% al año; la planta tiene 90.000 − 64.000 = 26.000 bicicletas "
                  "de capacidad ociosa (29%). Iberia es el 97% de 96 M€ = 93,1 M€; si se mantiene plana, un 35% fuera significa un total de "
                  "93,1 / 0,65 = 143 M€, es decir, unos 50 M€ fuera, unas 33.400 bicicletas a 1.500 €."],
                 ["Disminuir costes", "Medio", "Más volumen reparte los costes fijos de la planta y permite comprar celdas, cuadros y motores a "
                  "mejor precio; pero la distancia se come la ganancia lejos (México: 5 semanas por mar y un arancel del 20%)."],
                 ["Diferenciar (disposición a pagar)", "Fuerte en Europa, débil en México", "La garantía de cinco años en la batería (industria: "
                  "dos) vale más donde las bicicletas recorren más y cuestan más: de media, 3.000 € en Alemania y 2.600 € en Francia. Los mexicanos "
                  "pagan 1.300 € y compran por precio."],
                 ["Mejorar el atractivo de la industria", "Débil", "Nordvía sería en todas partes un recién llegado pequeño (las tres mayores "
                  "marcas tienen el 30–45%); no puede cambiar la estructura de ninguno de estos mercados."],
                 ["Normalizar el riesgo", "Medio a fuerte", "Hoy el 97% de los ingresos depende de un solo mercado, un solo canal de tiendas y "
                  "unas ayudas regionales que se recortaron. Francia y Alemania comparten el euro y las normas de la UE, así que no hay riesgo de "
                  "tipo de cambio; México añade el riesgo del peso."],
                 ["Generar conocimiento", "Fuerte en Alemania", "El mercado mayor y más exigente (trekking, carga, tiendas profesionales) funciona "
                  "como mercado de referencia: lo que Nordvía aprenda allí mejora su gama en todas partes."],
             ], ["Componente", "Para Nordvía", "Evidencia"]) +
             H("Conclusión") +
             RECO("Los argumentos para salir fuera son fuertes en volumen, diferenciación, riesgo y conocimiento, y los cuatro apuntan a Europa "
                  "(Francia y Alemania), no a México, donde solo resulta atractiva la tasa de crecimiento.")),
        dict(pts=2.0, topic="Distancia CAGE",
             stem="Aplica el marco de distancia CAGE (distancia cultural, administrativa, geográfica y económica) para comparar Francia, Alemania y "
                  "México desde el punto de vista de Nordvía. Valora cada distancia (baja, media o alta) con evidencia del Anexo 1, ordena los tres "
                  "países y explica la trampa del argumento del fundador a favor de México.",
             answer=H("Estructura") + P("Una tabla país por distancia con evidencia en cada celda, una clasificación y un párrafo breve sobre la "
                                        "trampa de México con números.") +
             H("Análisis") + T([
                 ["Cultural", "<b>Media</b>: otro idioma, pero un uso urbano de la bicicleta parecido y un modelo de tiendas como el español",
                  "<b>Media-alta</b>: otro idioma, otro uso (largas distancias, trekking, carga), tiendas exigentes y fieles",
                  "<b>Baja en idioma, alta en uso</b>: poca cultura ciclista y pocos carriles bici; preocupa el robo"],
                 ["Administrativa", "<b>Baja</b>: mercado único de la UE, misma norma de producto, sin arancel, euro",
                  "<b>Baja</b>: UE, misma norma, euro (normas de servicio exigentes)",
                  "<b>Alta</b>: arancel del 20% sobre bicicletas terminadas, certificación propia (4–6 meses), peso"],
                 ["Geográfica", "<b>Baja</b>: 900 km, 2 días en camión; el servicio puede apoyarse desde Vitoria",
                  "<b>Baja-media</b>: 1.700 km, 3 días en camión", "<b>Alta</b>: 9.300 km, 5 semanas por mar; los recambios y el servicio de "
                  "garantía desde España no son viables"],
                 ["Económica", "<b>Baja</b>: PIB per cápita de 41 mil € frente a 32 mil €; precio de venta al público de 2.600 €, cerca de los "
                               "2.500 € de Nordvía",
                  "<b>Baja-media</b>: más rico (50 mil €) y con precios más altos (3.000 €), pero la demanda es de trekking y carga, no de la gama "
                  "urbana de Nordvía",
                  "<b>Alta</b>: PIB per cápita de 12 mil € (el 37% del de España); precio medio de 1.300 €, alrededor de la mitad de los 2.500 € "
                  "de Nordvía"],
                 ["En conjunto", "<b>El más cercano</b>", "<b>Intermedio</b>", "<b>El más lejano</b>"],
             ], ["Distancia", "Francia", "Alemania", "México"]) +
             UL([
                 "<b>Clasificación</b>: Francia (baja en tres dimensiones), después Alemania (distancia administrativa y geográfica baja, pero "
                 "distancia cultural en cómo se usan y se venden las bicicletas) y México en último lugar (alta en distancia administrativa, "
                 "geográfica y económica).",
                 "<b>La trampa</b>: el fundador mira una sola dimensión (el idioma compartido) y una tasa de crecimiento. Compartir idioma solo "
                 "elimina una parte de la distancia cultural, y México está lejos en las otras tres. Su crecimiento del 15% es sobre una base "
                 "pequeña: 0,15 × 120.000 = 18.000 bicicletas más al año, frente a 0,08 × 750.000 = 60.000 en Francia y 0,03 × 2.000.000 = 60.000 "
                 "en Alemania. Y con el arancel del 20%, una bicicleta vendida a la tienda a 1.500 € llega a 1.800 € antes del flete y del margen de "
                 "la tienda, mientras que los mexicanos pagan de media 1.300 € en la tienda.",
             ]) +
             RECO("Entrar primero en Francia, preparar Alemania en segundo lugar y dejar México fuera del plan 2030.")),
        dict(pts=1.5, topic="Matriz de internacionalización",
             stem="Sitúa la industria de la bicicleta eléctrica y a Nordvía en la matriz de internacionalización (presión por reducir costes frente "
                  "a presión por adaptación local). ¿Cuál de las cuatro estrategias (internacional, multidoméstica, global, transnacional) debería "
                  "adoptar Nordvía en Europa? Indica qué estandarizarías y qué adaptarías.",
             answer=H("Estructura") + P("Valorar cada presión con evidencia, situar a Nordvía, elegir la estrategia y justificar por qué no las otras "
                                        "tres; después, una lista de qué estandarizar y qué adaptar.") +
             H("Análisis") + UL([
                 "<b>Presión por reducir costes: media-alta.</b> Las marcas asiáticas venden por internet un 30% más barato, las tiendas hicieron "
                 "grandes descuentos, el margen de Nordvía cayó del 9,0% al 5,2% y los componentes principales (celdas, cuadros, motores) son "
                 "productos estandarizados que se compran a escala mundial.",
                 "<b>Presión por adaptación local: baja-media en Europa, alta en México.</b> La UE tiene una única norma de producto y no hay "
                 "aranceles; lo que cambia es el uso (urbano en Francia y España, trekking y carga en Alemania) y lo que las tiendas esperan del "
                 "servicio. México necesita una bicicleta más barata, su propia certificación y medidas antirrobo.",
                 "<b>Estrategia: internacional ahora, camino de la transnacional.</b> En la entrada, explotar desde Vitoria las competencias "
                 "creadas en casa (pack de baterías, software, garantía de cinco años, modelo de servicio a las tiendas): una estrategia "
                 "internacional. Cuando entre Alemania, evolucionar a una transnacional: una plataforma y una batería fabricadas a escala en Vitoria, "
                 "con gamas locales y servicio local.",
                 "No multidoméstica: adaptarlo todo país por país destruiría la escala de una empresa de 96 M€. No global pura: la ventaja de Nordvía "
                 "no es el menor coste sino la batería y la garantía, que necesitan una red de servicio cerca del cliente.",
             ]) +
             T([
                 ["Pack de baterías y software, garantía de cinco años, marca", "Estandarizar (el núcleo de la ventaja)"],
                 ["Plataforma, cuadros, montaje en Vitoria, compras", "Estandarizar (escala)"],
                 ["Método de formación de las tiendas y estándares de servicio", "Estandarizar el método; formadores y técnicos locales"],
                 ["Gama", "Adaptar: urbana para Francia, trekking y carga para Alemania"],
                 ["Márgenes y condiciones de las tiendas, marketing, idioma de la app y los manuales", "Adaptar por país"],
                 ["Stock de recambios y plazo de reparación", "Adaptar: un stock local en cada país"],
             ], ["Elemento", "Estandarizar o adaptar"]) +
             RECO("Adoptar una estrategia internacional para la entrada en Francia y avanzar hacia un modelo transnacional regional para Europa; "
                  "mantener la batería, la garantía y la marca idénticas en todas partes.")),
        dict(pts=1.5, topic="Modos de entrada",
             stem="Para cada país, compara los modos de entrada que hay sobre la mesa (distribuidor exclusivo o filial propia en Francia, "
                  "adquisición de Hainbach en Alemania, licencia a Grupo Ferraz en México) en control, compromiso de recursos, velocidad y riesgo. "
                  "¿Cuál elegirías para cada país? Usa el precio de adquisición y las cifras de Hainbach.",
             answer=H("Estructura") + P("Una tabla comparativa y, después, una decisión por país con los números que la respaldan.") +
             T([
                 ["Distribuidor exclusivo (Francia)", "Bajo: once marcas, sin voz sobre el servicio", "Muy bajo (0,2 M€)", "Rápida",
                  "Poco dinero en riesgo, alto riesgo para la promesa de garantía"],
                 ["Filial comercial propia (Francia)", "Total", "Medio (necesidad máxima de caja −2,4 M€)", "Lenta: tiendas captadas una a una",
                  "Medio: todo el riesgo es de Nordvía"],
                 ["Adquisición de Hainbach (Alemania)", "Total", "Alto (14 M€)", "La más rápida: 160 tiendas desde el primer día",
                  "Alto: salida de la persona clave, integración, precio"],
                 ["Licencia a Grupo Ferraz (México)", "Bajo sobre la calidad y la tecnología", "Casi nulo", "Media",
                  "Pérdida del software de baterías, daño a la garantía"],
             ], ["Modo", "Control", "Compromiso", "Velocidad", "Riesgo"]) +
             H("Análisis") + UL([
                 "<b>El precio de Hainbach</b>: 14 M€ = 14 / 1,4 = 10 veces el EBITDA y 14 / 22 = 0,64 veces las ventas. Es más que la caja de "
                 "Nordvía (9 M€), el 58% de todo el dinero que puede reunir (14 / (9 + 15)) y 2,8 años de su propio beneficio operativo "
                 "(5,2% × 96 = 5,0 M€). Las tiendas son fieles a un propietario que se va, y Nordvía no tiene ningún directivo que hable alemán para "
                 "dirigirla.",
                 "<b>Francia</b>: la garantía y el servicio son la ventaja, y un distribuidor con once marcas no los va a construir; la filial "
                 "mantiene el control a un coste moderado (P5).",
                 "<b>México</b>: una licencia es barata y evita el arancel del 20% al montar en el país, pero entrega el software de baterías (el "
                 "recurso difícil de imitar) a un ensamblador de motos y pone la garantía de cinco años en manos de un socio sin red de servicio "
                 "para bicicletas.",
             ]) +
             H("Recomendación") +
             RECO("Francia: filial comercial propia. Alemania: ahora no una compra total, sino una operación por etapas: el 30% de Hainbach por "
                  "30% × 14 M€ = 4,2 M€, con el propietario dos años más, baterías Nordvía en las bicicletas Hainbach y una opción de compra del 70% "
                  "restante en 2029. México: sin licencia; volver a estudiarlo después de Europa, y nunca con acceso al software de baterías.")),
        dict(pts=1.5, topic="VAN y plazo de recuperación: Francia",
             stem="Calcula el valor actual neto (VAN) al 10% y el plazo de recuperación (payback) de las dos formas de entrar en Francia (Anexo 2). "
                  "¿Cuál es mejor en cada medida, y qué dejan fuera los números? ¿Qué pasaría si los flujos de caja del año 5 se repitieran en los "
                  "años 6 y 7 (factores de descuento 0,564 y 0,513)?",
             answer=H("Estructura") + P("Descontar cada flujo de caja, sumar, calcular el plazo de recuperación con la caja acumulada y, después, la "
                                        "sensibilidad y lo que los números no recogen.") +
             T([
                 ["Distribuidor: flujo de caja descontado", "−0,200", "0,364", "0,496", "0,526", "0,546", "0,497", "<b>2,23</b>"],
                 ["Distribuidor: caja acumulada", "−0,2", "0,2", "0,8", "1,5", "2,3", "3,1", ""],
                 ["Filial: flujo de caja descontado", "−2,000", "−0,364", "0,496", "1,051", "1,366", "1,490", "<b>2,04</b>"],
                 ["Filial: caja acumulada", "−2,0", "−2,4", "−1,8", "−0,4", "1,6", "4,0", ""],
             ], ["M€", "Año 0", "Año 1", "Año 2", "Año 3", "Año 4", "Año 5", "VAN"], num=(1, 2, 3, 4, 5, 6, 7)) +
             H("Análisis") + UL([
                 "<b>VAN a cinco años</b>: distribuidor 2,23 M€, filial 2,04 M€: el distribuidor gana por solo 0,19 M€.",
                 "<b>Plazo de recuperación</b>: distribuidor 0,2 / 0,4 = 0,5 años; filial 3 + 0,4 / 2,0 = <b>3,2 años</b>. El distribuidor es más "
                 "rápido y menos arriesgado.",
                 "<b>Años 6 y 7</b> al nivel del año 5: distribuidor 2,23 + 0,8 × (0,564 + 0,513) = 2,23 + 0,86 = <b>3,09 M€</b>; filial 2,04 + "
                 "2,4 × 1,077 = 2,04 + 2,58 = <b>4,62 M€</b>. En cuanto el horizonte pasa de cinco años, la filial vale más, porque en el año 5 "
                 "genera el triple de caja (2,4 frente a 0,8).",
                 "<b>Volumen</b>: en el año 5 la filial vende 11.000 bicicletas frente a 6.000, es decir, el 33% de las 33.400 bicicletas que "
                 "necesita el objetivo de 2030, frente al 18%.",
                 "<b>Lo que los números no recogen</b>: el control de las tiendas y del servicio que respalda la garantía, la marca construida en "
                 "Francia, la opción de llegar a Bélgica y Suiza desde Lyon y el incentivo del distribuidor (con once marcas, empuja la que más "
                 "pague).",
             ]) +
             RECO("Elegir la filial: la diferencia de VAN a cinco años es pequeña, se invierte con un horizonte más largo y la filial da el control "
                  "y el volumen que necesita la estrategia. Limitar el riesgo empezando en dos regiones y ligando la segunda ola de contratación al "
                  "objetivo del año 2 de 3.500 bicicletas.")),
        dict(pts=0.5, topic="Teoría: modos de entrada",
             stem="Una empresa que quiere el máximo control sobre su tecnología y la capacidad de coordinar su estrategia entre países, y que "
                  "acepta el mayor coste y riesgo, debería entrar en un mercado extranjero mediante:",
             opts=[("La exportación a través de un distribuidor independiente", False), ("Una licencia o una franquicia", False),
                   ("Una empresa mixta (joint venture) al 50% con un socio local", False), ("Una filial propia al 100%", True)],
             why="Una <b>filial propia al 100%</b> protege la tecnología, permite la coordinación global y aprovecha las economías de localización "
                 "y de experiencia, con el mayor coste y riesgo. La exportación es barata pero sufre costes de transporte, barreras comerciales y "
                 "dependencia de agentes locales; las licencias y franquicias cuestan poco pero dan poco control sobre la tecnología y la calidad; "
                 "una empresa mixta comparte coste, riesgo y conocimiento local, y también el control."),
        dict(pts=1.5, topic="Pregunta integradora: propuesta al consejo",
             stem="Asume el papel de la consejera delegada de Nordvía. Redacta la propuesta de una página para el consejo del 20 de enero: qué "
                  "mercados, en qué orden y con qué modo de entrada; si el plan alcanza el objetivo del 35% para 2030 (bicicletas necesarias fuera, "
                  "capacidad de la planta) o si hay que cambiar el objetivo; cómo lo financiarás; y cuatro indicadores que el consejo debería "
                  "seguir.",
             answer=H("Estructura") + P("Decisión, secuencia y modos; la aritmética de 2030; financiación; indicadores.") +
             H("Propuesta") + UL([
                 "<b>Secuencia y modos.</b> 2027: Francia mediante una filial comercial propia. 2027–2029: Alemania mediante una operación por "
                 "etapas con Hainbach (el 30% ahora, opción sobre el resto en 2029, el propietario se queda, baterías Nordvía en sus bicicletas de "
                 "trekking y de carga). México: no antes de 2030, y nunca con una licencia del software de baterías. Por qué: ADDING apunta a "
                 "Europa, CAGE pone a Francia la primera y a México la última, y el VAN de la filial francesa supera al del distribuidor a partir "
                 "del año 5.",
                 "<b>La aritmética de 2030.</b> El 35% exige unos 50 M€ fuera (33.400 bicicletas). El plan da: Francia año 4 = 9.000 bicicletas × "
                 "1.500 € = 13,5 M€; Hainbach consolidada desde 2029 = 22 M€; otras ventas por internet en la UE, el 3% de 96 M€ = 2,9 M€. Fuera = "
                 "38,4 M€, es decir, 38,4 / (93,1 + 38,4) = <b>29%</b>. Proponer un 30% para 2030 y un 35% para 2032, cuando Hainbach venda modelos "
                 "con baterías Nordvía.",
                 "<b>Capacidad.</b> Vitoria fabricaría 62.000 para Iberia + 9.000 para Francia + 2.000 por internet = 73.000 bicicletas (81% de "
                 "90.000); Hainbach sigue montando en Alemania. Fabricar en Vitoria las 33.400 bicicletas de fuera exigiría 95.400, por encima de la "
                 "capacidad: otra razón para mantener la planta de Hainbach.",
                 "<b>Financiación.</b> Francia necesita hasta 2,4 M€ (años 0–1) y el 30% de Hainbach, 4,2 M€: 6,6 M€ en 2027 de los 24 M€ "
                 "disponibles (9 M€ de caja + 15 M€ de deuda bancaria). El 70% restante (unos 9,8 M€ a la misma valoración) se paga en 2029 con "
                 "flujo de caja y deuda, solo si las tiendas alemanas se quedan.",
             ]) +
             T([
                 ["Bicicletas vendidas en Francia", "1.000 en 2027, 3.500 en 2028 (plan de la filial)"],
                 ["Tiendas francesas captadas y formadas en el servicio de baterías", "≥ 60 a final de 2027"],
                 ["Plazo de reparación en garantía fuera de Iberia", "≤ 5 días laborables"],
                 ["Tiendas de Hainbach que se mantienen", "≥ 90% de 160"],
                 ["Ingresos fuera de Iberia", "8% en 2028, 27% en 2029, 29% en 2030"],
                 ["Margen EBIT del grupo", "de vuelta a ≥ 7% en 2028"],
             ], ["Indicador", "Objetivo"]) +
             RECO("Pedir al consejo que apruebe ya Francia y la participación del 30% en Hainbach, que sustituya «35% en 2030» por «30% en 2030, "
                  "35% en 2032» y que revise la opción alemana en 2029 frente a los indicadores de retención de tiendas y de servicio.")),
    ],
)


# ================================================================== CASE 3: Grupo Cendal
CENDAL = dict(
    id="qz-n03", kind="new", order=3,
    title="Grupo Cendal: qué conservar y qué vender",
    toc="Grupo Cendal",
    top=[4, 7],
    meta="Análisis interno y cartera, 10 puntos, unas 3 horas",
    card=dict(sector="Moda y distribución", type="Análisis interno y cartera",
              brief="Los cinco negocios de un grupo de moda familiar de Sabadell piden 93 M€ de inversión, pero un bono que vence en 2028 deja poca caja para repartir.",
              ask="¿En qué negocios invertir, cuáles mantener para generar caja y cuáles vender o reestructurar?"),
    source=SRC,
    context=[
        P("<b>1. Una familia textil de Sabadell.</b> Grupo Cendal nació en 1968 como una fábrica de tejidos en Sabadell, la ciudad textil al norte de "
          "Barcelona. En los años noventa la segunda generación cerró la fábrica y convirtió la empresa en un minorista de moda: Cendal Mujer, moda "
          "femenina de precio medio diseñada en Sabadell y confeccionada en talleres cercanos. Hoy el grupo tiene cinco negocios, 522 M€ de ventas, "
          "4.100 empleados y 360 tiendas. La familia Roura posee el 70% y Lluerna Capital, un fondo de capital riesgo, el 30% desde 2021. Clara Roura, "
          "nieta del fundador, es consejera delegada (CEO) desde 2024."),
        P("<b>2. Cinco negocios.</b> <b>Cendal Mujer</b> (190 tiendas, 320 M€) es el corazón del grupo y el líder de su segmento en España. Su "
          "ventaja es la rapidez: una red de 35 talleres asociados en Portugal y Marruecos, la mayoría con más de quince años de relación con Cendal, "
          "permite al equipo de diseño de Sabadell poner una prenda nueva en tienda en cinco semanas, frente a unas veinte en los rivales que compran "
          "en Asia. Cendal paga a los talleres puntualmente y les da trabajo todo el año. Cada tienda se repone dos veces por semana desde el centro "
          "logístico del grupo en Sabadell, y el programa de fidelización Cendal Club tiene 3,1 millones de socios cuyas compras llegan al equipo de "
          "diseño cada lunes."),
        P("<b>Brezo</b> se creó en 2019 para ropa outdoor y athleisure (senderismo, running, yoga). Vende el 60% online y a través de 40 tiendas, usa "
          "los mismos talleres y el mismo club, y ha pasado de 58 a 85 M€ en dos años. <b>Cendal Re</b>, lanzado en 2024, es una plataforma de "
          "reventa: los clientes llevan prendas Cendal usadas a cualquier tienda Mujer a cambio de saldo, y la plataforma las limpia, las clasifica y "
          "las revende online. Perdió 2,2 M€ en 2026 con 12 M€ de ventas, pero ha triplicado su tamaño en dos años, y las nuevas normas españolas y "
          "europeas sobre residuos textiles empujan a las marcas a responsabilizarse de las prendas usadas."),
        P("<b>Lino Casa</b> (textil hogar: ropa de cama, toallas y cortinas; 60 tiendas) se compró en 2015 para diversificar. Compra producto "
          "terminado en Pakistán y la India con ciclos de seis meses, tiene su propia tarjeta de fidelización y solo comparte con el resto del grupo "
          "el centro logístico. <b>Cendal Kids</b> (moda infantil, 70 tiendas) es la marca más antigua después de Mujer y la favorita de la familia, "
          "pero el mercado infantil se reduce cada año con la caída de la natalidad, los operadores solo online venden los básicos más baratos y Kids "
          "lleva dos años perdiendo dinero."),
        P("<b>3. El problema de caja.</b> En 2028 vence un bono de 60 M€, y los bancos solo refinanciarán 40 M€. El flujo de caja libre antes de la "
          "inversión en crecimiento es de unos 25 M€ al año. Para 2027–2029 los cinco negocios han pedido 93 M€ de inversión (Anexo 1): Brezo quiere "
          "40 M€ para abrir 30 tiendas y entrar en Francia, Cendal Re 20 M€ para una planta de clasificación y su plataforma, Mujer 15 M€ para reformar "
          "tiendas, Kids 10 M€ y Lino Casa 8 M€. Un minorista de muebles ha ofrecido 30 M€ por el 100% de Lino Casa."),
        P("El equipo de Kids tiene su propio plan: cerrar las 40 tiendas más débiles de sus 70, que venden 22 M€ y pierden 3,0 M€ al año a nivel de "
          "tienda, con un coste extraordinario de 6 M€, y vender la colección en córners dentro de 120 tiendas Mujer y online, con una inversión de "
          "4 M€ en lugar de 10 M€."),
        P("<b>4. La decisión.</b> El consejo se reúne el 28 de enero de 2027. Lluerna Capital quiere «un grupo centrado» y propone vender Lino Casa y "
          "cerrar Kids. El hijo del fundador, que preside el consejo, dice que Kids «es donde empezó la familia» y que Cendal Re «quema caja para "
          "contentar a los reguladores». Quien dirige Brezo advierte que la marca perderá su ventana si espera un año. Clara Roura debe proponer en qué "
          "negocios invertir, cuáles mantener para generar caja y cuáles vender o reestructurar, y cómo financiarlo."),
    ],
    exhibits=[
        dict(title="Anexo 1. Grupo Cendal: unidades de negocio en 2026",
             html=T([
                 ["Cendal Mujer", "330", "320", "11%", "1%", "14%", "10%", "15"],
                 ["Brezo", "58", "85", "9%", "14%", "12%", "10%", "40"],
                 ["Cendal Re", "4", "12", "−18%", "25%", "5%", "18%", "20"],
                 ["Lino Casa", "47", "45", "4%", "3%", "6%", "15%", "8"],
                 ["Cendal Kids", "68", "60", "−3%", "−2%", "4%", "16%", "10"],
                 ["<b>Grupo</b>", "<b>507</b>", "<b>522</b>", "<b>7,8%</b>", "", "", "", "<b>93</b>"],
             ], ["Negocio", "Ventas 2024 (M€)", "Ventas 2026 (M€)", "Margen EBIT 2026", "Crecimiento del mercado 2027–29 (% anual)",
                 "Cuota de mercado de Cendal", "Cuota del mayor rival", "Inversión solicitada 2027–29 (M€)"], num=(1, 2, 3, 4, 5, 6, 7)) +
             P("<i>Cuotas de mercado en el segmento de cada negocio en España. Flujo de caja libre antes de la inversión en crecimiento: unos 25 M€ al "
               "año. Bono de 60 M€ con vencimiento en 2028, del que se refinanciarán 40 M€.</i>")),
        dict(title="Anexo 2. Puntuaciones del taller de dirección (1 = débil, 5 = fuerte) y recursos compartidos",
             html=T([
                 ["<b>Atractivo de la industria</b>", "", "", "", "", "", ""],
                 ["Tamaño y crecimiento del mercado", "40%", "2", "5", "5", "2", "1"],
                 ["Márgenes del sector", "30%", "3", "4", "2", "2", "2"],
                 ["Intensidad competitiva (5 = suave)", "30%", "3", "3", "2", "2", "2"],
                 ["<b>Posición competitiva</b>", "", "", "", "", "", ""],
                 ["Cuota relativa de mercado", "30%", "5", "4", "1", "2", "1"],
                 ["Marca y fidelidad de los clientes", "40%", "4", "3", "3", "2", "3"],
                 ["Posición en costes y en la cadena de suministro", "30%", "4", "3", "2", "2", "2"],
                 ["<b>Para la matriz ADL</b>", "", "", "", "", "", ""],
                 ["Etapa del ciclo de vida del sector", "", "Madurez", "Crecimiento", "Embrionaria", "Madurez", "Declive"],
                 ["Posición competitiva", "", "Fuerte", "Favorable", "Débil", "Débil", "Débil"],
             ], ["Factor", "Peso", "Mujer", "Brezo", "Cendal Re", "Lino Casa", "Kids"], num=(1, 2, 3, 4, 5, 6)) +
             P("<i>Puntuaciones ponderadas: 1,0–2,3 baja, 2,4–3,6 media, 3,7–5,0 alta.</i>") +
             T([
                 ["35 talleres asociados en Portugal y Marruecos (ciclo de 5 semanas)", "Sí", "Sí", "No", "No (Asia, 26 semanas)", "Sí"],
                 ["Estudio de diseño en Sabadell", "Sí", "Sí", "No", "No", "Sí"],
                 ["Centro logístico en Sabadell", "Sí", "Sí", "Sí", "Sí", "Sí"],
                 ["Cendal Club (3,1 millones de socios)", "Sí", "Sí", "Sí (saldo por las prendas entregadas)", "No (tarjeta propia)", "Sí"],
                 ["Tiendas", "190", "40", "Recogida en las tiendas Mujer", "60", "70"],
             ], ["Recurso compartido", "Mujer", "Brezo", "Cendal Re", "Lino Casa", "Kids"])),
        dict(title="Anexo 3. Voces (consejo y dirección, enero de 2027)",
             html=VOICES([
                 ["Presidente, hijo del fundador", "«Kids es donde empezó la familia. No se vende la tienda de la abuela por un mal año.»"],
                 ["Socio de Lluerna Capital", "«Cinco negocios, y uno de ellos gana más del 85% del beneficio. Un grupo centrado valdría más.»"],
                 ["Responsable de Brezo", "«Dos marcas outdoor ya han abierto en Francia. Si esperamos un año, la ventana se cierra.»"],
                 ["Responsable de Cendal Re", "«Cada prenda que recogemos trae a un cliente a una tienda Mujer: el 38% de quienes devuelven una prenda compra algo nuevo ese mismo día.»"],
                 ["Responsable de aprovisionamiento", "«Nuestros talleres son nuestro verdadero activo. Tardamos veinte años en construir esa red, y trabajan para nosotros porque pagamos puntualmente y les damos trabajo todo el año.»"],
                 ["Responsable de una tienda Lino Casa", "«No nos sentimos parte de Cendal. Nuestros proveedores, nuestra tarjeta y nuestros clientes son distintos.»"],
                 ["Director financiero", "«No podemos financiar 93 M€. Con el bono, tenemos unos 55 M€.»"],
             ])),
    ],
    questions=[
        dict(pts=2.0, topic="Matriz BCG",
             stem="Construye la matriz BCG (crecimiento-cuota) para los cinco negocios: calcula la cuota relativa de mercado de cada uno, sitúalo en la "
                  "matriz con su peso en las ventas del grupo y di qué recomienda la matriz para cada uno y cómo debería circular la caja entre ellos.",
             answer=H("Estructura") + P("Cuota relativa de mercado = cuota propia / cuota del mayor rival (corte en 1); crecimiento del mercado en el eje "
                                        "vertical (corte en el 10%); tamaño de la burbuja = ventas. Después, la lógica de cada cuadrante y los flujos de caja.") +
             T([
                 ["Cendal Mujer", "14 / 10 = 1,40", "1%", "Vaca lechera", "61%", "320 × 11% = 35,2"],
                 ["Brezo", "12 / 10 = 1,20", "14%", "Estrella", "16%", "85 × 9% = 7,7"],
                 ["Cendal Re", "5 / 18 = 0,28", "25%", "Dilema", "2%", "12 × −18% = −2,2"],
                 ["Lino Casa", "6 / 15 = 0,40", "3%", "Perro", "9%", "45 × 4% = 1,8"],
                 ["Cendal Kids", "4 / 16 = 0,25", "−2%", "Perro", "11%", "60 × −3% = −1,8"],
                 ["<b>Grupo</b>", "", "", "", "100% (522 M€)", "<b>40,7 (7,8%)</b>"],
             ], ["Negocio", "Cuota relativa", "Crecimiento del mercado", "Cuadrante", "Peso en ventas", "EBIT 2026 (M€)"], num=(1, 2, 4, 5)) +
             FIG(fig_bcg(), "Grupo Cendal en la matriz BCG (área de la burbuja proporcional a las ventas). La caja debería ir de la vaca lechera a la "
                            "estrella y, por etapas, al dilema.") +
             H("Análisis") + UL([
                 "<b>Mujer, vaca lechera</b>: líder en un mercado que crece un 1%; genera 35,2 / 40,7 = 87% del EBIT del grupo. La BCG dice: mantener la "
                 "posición con inversión de mantenimiento y usar su caja para financiar la estrella y los dilemas elegidos.",
                 "<b>Brezo, estrella</b>: líder en un mercado que crece un 14%, y crece más deprisa que su mercado (58 → 85, +47% en dos años, en torno "
                 "al 21% anual). Invertir para mantener el liderazgo; cuando el mercado se frene será la próxima vaca lechera.",
                 "<b>Cendal Re, dilema</b>: un mercado que crece un 25% donde Cendal tiene más o menos la cuarta parte de la cuota del líder (0,28). "
                 "Absorbe caja, y la BCG exige elegir: invertir con fuerza para llegar a líder, o salir.",
                 "<b>Lino Casa y Kids, perros</b>: cuota relativa baja en mercados que crecen un 3% y un −2%. La BCG sugiere cosechar o desinvertir; "
                 "Kids, además, pierde dinero.",
                 "<b>Equilibrio</b>: el 61% de las ventas depende de una sola vaca lechera en un mercado plano; el futuro (estrella más dilema) es solo "
                 "(85 + 12) / 522 = 19% de las ventas, y el 20% está en dos perros ((45 + 60) / 522).",
             ]) +
             RECO("La caja debería ir primero de Mujer a Brezo y, de forma selectiva, a Cendal Re; los dos perros no deberían recibir inversión de "
                  "crecimiento. Los 8 M€ y 10 M€ que piden Lino Casa y Kids son los primeros candidatos a recortar.")),
        dict(pts=1.5, topic="Matriz McKinsey/GE",
             stem="Calcula las puntuaciones ponderadas de atractivo de la industria y de posición competitiva a partir del Anexo 2, sitúa los cinco "
                  "negocios en la matriz McKinsey/GE de nueve casillas y compara el resultado con la BCG. ¿Dónde discrepan las dos matrices, y por qué?",
             answer=H("Estructura") + P("Puntuaciones ponderadas, la casilla y la zona de cada negocio, y después la comparación con la BCG.") +
             T([
                 ["Cendal Mujer", "0,4×2 + 0,3×3 + 0,3×3 = <b>2,6</b> (medio)", "0,3×5 + 0,4×4 + 0,3×4 = <b>4,3</b> (alta)", "Verde: invertir para mantener y crecer de forma selectiva"],
                 ["Brezo", "0,4×5 + 0,3×4 + 0,3×3 = <b>4,1</b> (alto)", "0,3×4 + 0,4×3 + 0,3×3 = <b>3,3</b> (media)", "Verde: invertir y crecer"],
                 ["Cendal Re", "0,4×5 + 0,3×2 + 0,3×2 = <b>3,2</b> (medio)", "0,3×1 + 0,4×3 + 0,3×2 = <b>2,1</b> (baja)", "Roja: cosechar o desinvertir"],
                 ["Lino Casa", "0,4×2 + 0,3×2 + 0,3×2 = <b>2,0</b> (bajo)", "0,3×2 + 0,4×2 + 0,3×2 = <b>2,0</b> (baja)", "Roja: desinvertir"],
                 ["Cendal Kids", "0,4×1 + 0,3×2 + 0,3×2 = <b>1,6</b> (bajo)", "0,3×1 + 0,4×3 + 0,3×2 = <b>2,1</b> (baja)", "Roja: cosechar o desinvertir"],
             ], ["Negocio", "Atractivo de la industria", "Posición competitiva", "Casilla y zona"]) +
             P("Zonas: verde (invertir) = atractivo alto con posición fuerte, atractivo alto con posición media y atractivo medio con posición fuerte; "
               "ámbar (selectiva) = la diagonal; roja (cosechar o desinvertir) = las tres casillas de abajo a la derecha.") +
             H("Comparación con la BCG") + UL([
                 "<b>Coinciden</b> en Brezo (invertir) y en Lino Casa y Kids (sin inversión de crecimiento).",
                 "<b>Mujer</b>: la BCG dice «ordeñarla»; la GE dice que una posición fuerte en un mercado de atractivo medio sigue mereciendo inversión "
                 "para defenderla. La reforma de 15 M€ está justificada: protege el 87% del beneficio del grupo.",
                 "<b>Cendal Re</b>: la BCG deja la elección abierta (dilema); la GE lo sitúa en la zona roja porque, como negocio independiente, su "
                 "mercado tiene márgenes estrechos y una competencia intensa, y Cendal es débil en él.",
                 "<b>Por qué difieren</b>: la BCG usa dos medidas simples (crecimiento y cuota relativa); la GE pondera varios factores, entre ellos "
                 "los márgenes, la intensidad competitiva y la marca. Ninguna de las dos ve los vínculos entre negocios: Cendal Re lleva clientes a las "
                 "tiendas Mujer (el 38% compra algo nuevo el mismo día) y prepara al grupo para las normas sobre residuos textiles.",
             ]) +
             RECO("Seguir las dos matrices donde coinciden. En Cendal Re discrepan porque su valor no es independiente: financiarlo por etapas, ligado a "
                  "hitos que midan ese vínculo (alcanzar el punto muerto y el porcentaje de quienes devuelven una prenda y compran algo nuevo).")),
        dict(pts=1.0, topic="Matriz ADL",
             stem="Sitúa los negocios en la matriz de Arthur D. Little (matriz ADL) con la etapa del ciclo de vida y la posición competitiva del "
                  "Anexo 2. ¿Qué estrategia sugiere para cada uno y qué añade a las visiones de la BCG y la GE?",
             answer=H("Estructura") + P("Etapa × posición para cada negocio, la estrategia natural de su zona y lo que añade la ADL: los dos "
                                        "tipos de riesgo.") +
             T([
                 ["Cendal Mujer", "Madurez", "Fuerte", "Desarrollo natural: mantener la posición, crecer con el mercado, reinvertir con moderación", "Sectorial bajo, competitivo bajo"],
                 ["Brezo", "Crecimiento", "Favorable", "Desarrollo selectivo: invertir para subir a una posición fuerte", "Sectorial medio, competitivo medio"],
                 ["Cendal Re", "Embrionaria", "Débil", "Demostrar la viabilidad: apuestas pequeñas y por etapas; retirarse si no encuentra un nicho", "Sectorial alto, competitivo alto"],
                 ["Lino Casa", "Madurez", "Débil", "Demostrar la viabilidad o retirada por fases", "Sectorial bajo, competitivo alto"],
                 ["Cendal Kids", "Declive", "Débil", "Retirarse, o quedarse solo con un nicho defendible", "Demanda en retroceso, competitivo alto"],
             ], ["Negocio", "Etapa", "Posición", "Estrategia sugerida", "Riesgo"]) +
             UL([
                 "<b>Lo que añade</b>: el ciclo de vida y una lectura explícita del riesgo. El riesgo sectorial baja a medida que el sector madura; el "
                 "riesgo competitivo baja a medida que mejora la posición. Cendal Re soporta los dos riesgos a la vez, lo que apoya una financiación por "
                 "etapas en lugar de los 20 M€ solicitados.",
                 "<b>Kids</b>: un sector en declive y una posición débil indican que el problema es estructural, no «un mal año» como dice el presidente. "
                 "Sin fuerza para liderar el sector, las opciones en el declive son un nicho o la cosecha, no la inversión de crecimiento.",
             ]) +
             RECO("La ADL confirma los papeles: Mujer y Brezo se desarrollan, Cendal Re demuestra su viabilidad por etapas, y Lino Casa y Kids avanzan "
                  "hacia la retirada o un pequeño nicho.")),
        dict(pts=1.5, topic="Cadena de valor y VRIO",
             stem="Usa la cadena de valor y el test VRIO (valioso, raro, inimitable, organizado) para identificar las fuentes de ventaja sostenible de "
                  "Cendal. Valora al menos tres recursos o capacidades del caso y muestra qué negocios los usan. ¿Qué implica para la cartera?",
             answer=H("Estructura") + P("Localizar dónde se crea valor a lo largo de la cadena, aplicar las cuatro preguntas VRIO a los recursos clave "
                                        "y después cruzar recursos y negocios.") +
             H("Cadena de valor") + UL([
                 "<b>Logística interna y operaciones</b>: estudio de diseño en Sabadell más 35 talleres de proximidad, con un ciclo de 5 semanas frente "
                 "a 20 en los rivales.",
                 "<b>Logística externa</b>: un único centro logístico que repone cada tienda dos veces por semana.",
                 "<b>Marketing y ventas</b>: las tiendas y el Cendal Club (3,1 millones de socios, datos para diseño cada lunes).",
                 "<b>Servicio</b>: recogida de prendas usadas en las tiendas Mujer (Cendal Re).",
                 "<b>Apoyo</b>: aprovisionamiento basado en relaciones largas (pagar puntualmente, trabajo todo el año) y tecnología (datos del club, "
                 "plataforma de reventa).",
             ]) +
             T([
                 ["Red de talleres y ciclo de 5 semanas", "Sí: colecciones más frescas, menos rebajas", "Sí: los rivales necesitan 20 semanas",
                  "Sí: más de 15 años de relaciones (dependencia de la trayectoria, complejidad social)", "Sí: estudio, centro logístico y datos del club funcionan juntos", "<b>Ventaja competitiva sostenible</b>"],
                 ["Cendal Club y sus datos semanales", "Sí", "En parte: otras cadenas tienen clubes", "En parte", "Sí en Mujer, Brezo, Kids y Re; no en Lino Casa",
                  "Ventaja competitiva temporal"],
                 ["Recogida en tienda y reventa", "Sí: tráfico y preparación para las normas", "Sí, hoy", "No: fácil de copiar en pocos años",
                  "En parte: aún pierde dinero", "Ventaja competitiva temporal"],
                 ["Centro logístico, red de tiendas", "Sí", "No", "No", "Sí", "Paridad competitiva"],
             ], ["Recurso", "Valioso", "Raro", "Difícil de imitar", "Organizado", "Resultado"]) +
             UL([
                 "Mujer, Brezo y Kids usan la ventaja sostenible (talleres y estudio) y el club; Cendal Re usa el club y las tiendas Mujer.",
                 "Lino Casa no usa ninguno salvo el centro logístico: compra en Asia con ciclos de 26 semanas y tiene su propia tarjeta. El grupo no le "
                 "aporta nada (no hay ventaja de parenting), y su responsable de tienda lo dice.",
             ]) +
             RECO("La ventaja corporativa de Cendal es la rapidez de la producción de proximidad más el club. Los negocios que los usan pertenecen a la "
                  "cartera; Lino Casa no, y vale más para otro propietario con tiendas de muebles y su propio aprovisionamiento en Asia.")),
        dict(pts=0.5, topic="Teoría: matriz BCG",
             stem="En la matriz BCG, un negocio con una cuota relativa de mercado de 0,4 en un mercado que crece un 18% al año es:",
             opts=[("Una estrella", False), ("Una vaca lechera", False), ("Un dilema", True), ("Un perro", False)],
             why="Cuota relativa = cuota propia / cuota del mayor rival; 0,4 está por debajo de 1 (no es el líder), y el 18% está por encima de la línea "
                 "de crecimiento del 10%. Crecimiento alto con cuota relativa baja es un <b>dilema</b> (interrogante): absorbe caja, y la empresa debe "
                 "elegir entre invertir para llegar a líder o salir."),
        dict(pts=1.5, topic="Reestructuración: Lino Casa y Cendal Kids",
             stem="Evalúa la oferta de 30 M€ por Lino Casa (¿qué múltiplo de su beneficio supone y quién es mejor propietario?) y el plan de "
                  "reestructuración de Kids (efecto sobre el EBIT de Kids y plazo de recuperación del coste de cierre). ¿Qué opción de reestructuración "
                  "(vender, cosechar, cerrar, reestructurar) recomiendas para cada uno, y cómo responde a las posturas del consejo?",
             answer=H("Estructura") + P("Las cifras de cada negocio, la opción elegida y después los grupos de interés del consejo.") +
             H("Lino Casa") + UL([
                 "EBIT = 45 × 4% = 1,8 M€. La oferta de 30 M€ equivale a 30 / 1,8 = <b>16,7 veces el EBIT</b> y a 30 / 45 = 0,67 veces las ventas, por "
                 "un negocio cuyas ventas caen (47 → 45, −4%). Si lo conserva, Cendal necesitaría casi 17 años del beneficio actual para ganar lo que el "
                 "comprador paga hoy.",
                 "Vender también ahorra la petición de inversión de 8 M€.",
                 "<b>Mejor propietario</b>: un minorista de muebles vende ropa de cama y cortinas junto a camas y sofás y comparte el aprovisionamiento "
                 "en Asia; Cendal solo comparte con Lino Casa un centro logístico.",
                 "<b>Opción: vender</b> (reestructuración de activos).",
             ]) +
             H("Cendal Kids") + UL([
                 "Cerrar las 40 tiendas más débiles elimina 22 M€ de ventas y 3,0 M€ de pérdida a nivel de tienda: el EBIT de Kids pasa de −1,8 a "
                 "<b>+1,2 M€</b> sobre 38 M€ de ventas (3,2%), antes de las ventas que se recuperen en los córners.",
                 "Coste extraordinario de 6 M€: plazo de recuperación 6 / 3,0 = <b>2 años</b>. La inversión baja de 10 a 4 M€, así que la caja necesaria "
                 "(6 + 4 = 10 M€) es igual a la petición original, pero convierte una pérdida en beneficio.",
                 "<b>Opción: reestructurar</b> (replegarse en una marca más pequeña y rentable). Vender no es realista (no hay comprador para una marca "
                 "con pérdidas en un mercado en declive), y Kids usa los talleres, el estudio y el club; los córners en 120 tiendas Mujer aprovechan el "
                 "tráfico de familias que ya existe.",
             ]) +
             H("El consejo") + UL([
                 "<b>Presidente</b>: Kids sigue, más pequeña y rentable; la marca de la familia sobrevive.",
                 "<b>Lluerna Capital</b>: foco, 30 M€ de caja a un múltiplo alto y fin de la pérdida de Kids.",
                 "<b>Empleados</b>: la plantilla de las 40 tiendas cerradas puede pasar a los córners y a las 30 tiendas nuevas de Brezo; el equipo de "
                 "Lino Casa se va con el negocio al comprador.",
             ]) +
             RECO("Vender Lino Casa por 30 M€; reestructurar Kids en córners dentro de la red Mujer y online, cerrando 40 tiendas.")),
        dict(pts=2.0, topic="Pregunta integradora: el plan de cartera",
             stem="Eres la consejera delegada. Escribe en una página el plan de cartera para el consejo del 28 de enero: el papel de cada negocio "
                  "(invertir, mantener para generar caja, reestructurar, vender), cómo repartes los 55 M€ más lo que se obtenga de las desinversiones "
                  "entre las peticiones de inversión, qué dices al presidente y a Lluerna Capital, y cuatro indicadores con objetivos para 2029.",
             answer=H("Estructura") + P("Papeles, dinero, efecto en el beneficio, mensajes al consejo e indicadores.") +
             T([
                 ["Cendal Mujer", "Vaca lechera: defender la posición y financiar el grupo", "15", "15"],
                 ["Brezo", "Estrella: invertir para crecer (30 tiendas, después Francia)", "40", "40"],
                 ["Cendal Re", "Dilema: apuesta por etapas", "20", "10 ahora + 10 si se cumplen los hitos"],
                 ["Lino Casa", "Vender por 30 M€", "8", "0"],
                 ["Cendal Kids", "Reestructurar: 30 tiendas, córners, online", "10", "4 + 6 de coste de cierre"],
                 ["<b>Total</b>", "", "<b>93</b>", "<b>75 comprometidos + 10 reservados</b>"],
             ], ["Negocio", "Papel", "Solicitado (M€)", "Propuesto (M€)"], num=(2,)) +
             H("Análisis") + UL([
                 "<b>Dinero</b>: disponible 3 × 25 − (60 − 40) = 55 M€, más 30 M€ de Lino Casa = 85 M€. Comprometido: 15 + 40 + 10 + 4 + 6 = 75 M€. Los "
                 "10 M€ restantes se reservan para el segundo tramo de Cendal Re.",
                 "<b>Beneficio</b>: EBIT 2026 pro forma = 40,7 − 1,8 (venta de Lino Casa) + 3,0 (cierre de tiendas Kids) = 41,9 M€ sobre "
                 "522 − 45 − 22 = 455 M€ de ventas: un margen del <b>9,2%</b> frente al 7,8%.",
                 "<b>Al presidente</b>: Kids se mantiene, pero la ADL muestra un declive estructural, no un mal año; la marca sobrevive porque se reduce.",
                 "<b>A Lluerna Capital</b>: el grupo se centra en los negocios que comparten los talleres y el club; Lino Casa se vende a 16,7 veces el "
                 "EBIT; Cendal Re solo recibe dinero contra hitos.",
             ]) +
             T([
                 ["Ventas y margen EBIT de Brezo", "≥ 130 M€ (85 × 1,15³ = 129) y ≥ 10%"],
                 ["Cendal Re", "EBIT ≥ 0 en 2028; ≥ 35% de quienes devuelven una prenda compran algo nuevo el mismo día (38% hoy)"],
                 ["Cendal Mujer", "Margen EBIT ≥ 11%; del diseño a la tienda ≤ 5 semanas"],
                 ["Cendal Kids", "Margen EBIT ≥ 3%"],
                 ["Margen EBIT del grupo", "≥ 9%"],
             ], ["Indicador", "Objetivo 2029"]) +
             RECO("Aprobar la venta de Lino Casa, la reestructuración de Kids, los 40 M€ completos para Brezo y 10 M€ para Cendal Re, con los segundos "
                  "10 M€ liberados solo si Cendal Re alcanza el punto muerto en 2028.")),
    ],
)


# ================================================================== CASO 4: Olla Viva
OLLA = dict(
    id="qz-n04", kind="new", order=4,
    title="Olla Viva: pivotar o perseverar",
    toc="Olla Viva",
    top=[2, 5],
    meta="Lean Startup y economía unitaria, 10 puntos, unas 3 horas",
    card=dict(sector="Comida a domicilio", type="Lean Startup y economía unitaria",
              brief="Una start-up madrileña de menús caseros en tarros dejó de crecer a domicilio, mientras un piloto con neveras en oficinas despega y la caja se agota.",
              ask="¿Perseverar con la suscripción, pivotar a oficinas o intentar las dos cosas?"),
    source=SRC,
    context=[
        P("<b>1. Dos ingenieros y una cocina prestada.</b> Irene Salvat y Pablo Mena, dos ingenieros industriales que habían compartido piso en "
          "Madrid, querían resolver un problema que tenían los dos: no tenían tiempo para cocinar ni ganas de vivir de comida a domicilio. En noviembre "
          "de 2024 publicaron un formulario sencillo en unos cuantos grupos de WhatsApp: un menú semanal de cinco comidas caseras y saludables por "
          "49 €, entregado el domingo en tarros de cristal retornables. Cocinaban los sábados en la cocina del restaurante de un familiar y repartían "
          "en el coche de Pablo. La primera semana pagaron 38 personas. En enero de 2025 fundaron Olla Viva, con la misión «comida casera y saludable "
          "para quien no tiene tiempo de cocinar»."),
        P("<b>2. Crecer en Instagram.</b> Durante 2025 alquilaron una cocina central en Getafe, contrataron a un jefe de cocina y a seis cocineros, "
          "firmaron un contrato de dos años con una cooperativa agraria de la vega del Tajo que les suministra el 60% de las verduras con volúmenes "
          "mínimos, y subcontrataron el reparto a domicilio a una cooperativa de nueve repartidores (riders). Captaron 300.000 € de familiares y "
          "amigos y 900.000 € de business angels. El crecimiento llegó por Instagram y por influencers gastronómicos: los seguidores pasaron de 3.000 "
          "a 48.000, la prensa habló de los tarros de cristal y los fundadores celebraban cada hito de comidas servidas."),
        P("Detrás de las celebraciones, la suscripción dejó de crecer. Desde finales de 2025 los suscriptores activos se mantuvieron en torno a 1.000, "
          "aunque el marketing de pago subía cada trimestre. Cada nuevo suscriptor costaba más, y cada mes cancelaban más (Anexo 1). El equipo siguió "
          "mejorando el producto (recetas nuevas, una app nueva, tarros más bonitos), pero cada cambio llevaba semanas y nadie medía si cambiaba algo. "
          "Las reseñas repetían la misma queja: el menú se repite, y la gente pausa o cancela."),
        P("<b>3. Un accidente en una oficina.</b> En marzo de 2026 la directora de Recursos Humanos de una empresa de software con 140 empleados y sin "
          "comedor preguntó si Olla Viva podía dar de comer a su plantilla. Los fundadores alquilaron una nevera inteligente, la llenaban cada mañana "
          "y dejaban que los empleados pagaran con la app: 6,50 € por comida, la mitad pagada por la empresa como beneficio social. A finales de "
          "septiembre se habían apuntado 14 empresas gracias al boca a boca y a un comercial, y solo una había cancelado. Cada centro consume unas 400 "
          "comidas al mes, y en torno al 8% de las comidas no se vende (Anexo 2)."),
        P("<b>4. Se acaba la caja.</b> A finales de noviembre de 2026 Olla Viva tiene 380.000 € en el banco y consume 95.000 € al mes, 28.000 € de "
          "ellos en marketing de pago para la suscripción a domicilio. Cierzo Ventures, un fondo de capital riesgo, ha ofrecido liderar una ronda de "
          "1,5 M€ si la empresa se centra en oficinas y tiene 40 centros funcionando en junio de 2027; la oferta caduca el 31 de enero. La cocina "
          "puede producir 30.000 comidas al mes y usa dos tercios de esa capacidad."),
        P("<b>5. La decisión.</b> Los fundadores se reúnen con sus inversores el 15 de diciembre de 2026. Los business angels invirtieron en una marca "
          "de consumo; los repartidores y los agricultores tienen contratos; el jefe de cocina no vino a llenar neveras; y una inspección sanitaria "
          "municipal anunció en octubre nuevas normas para las neveras sin personal (Anexo 3). Irene y Pablo deben decidir si perseveran con la "
          "suscripción a domicilio, pivotan a oficinas o intentan hacer las dos cosas, y presentar un plan que sus inversores y socios puedan apoyar."),
    ],
    exhibits=[
        dict(title="Anexo 1. Suscripción a domicilio (B2C): cifras trimestrales",
             html=T([
                 ["Seguidores en Instagram (miles)", "3", "8", "15", "24", "33", "41", "48"],
                 ["Comidas servidas, acumulado (miles)", "7", "30", "65", "109", "155", "201", "245"],
                 ["Marketing de pago (miles de €)", "13,0", "31,2", "45,6", "57,6", "66,0", "77,0", "84,0"],
                 ["Nuevos suscriptores", "260", "520", "570", "640", "660", "700", "700"],
                 ["Suscriptores activos al cierre del trimestre", "240", "620", "870", "1.010", "1.030", "1.020", "970"],
                 ["Abandono mensual (churn: porcentaje de suscriptores que cancelan cada mes)", "9%", "12%", "15%", "18%", "21%", "23%", "25%"],
             ], ["", "T1 25", "T2 25", "T3 25", "T4 25", "T1 26", "T2 26", "T3 26"], num=(1, 2, 3, 4, 5, 6, 7))),
        dict(title="Anexo 2. Economía unitaria: suscripción a domicilio frente al piloto en oficinas (abril–septiembre de 2026)",
             html=T([
                 ["Precio", "49 € por caja de 5 comidas", "6,50 € por comida (la empresa paga la mitad)"],
                 ["Volumen", "3,0 cajas por suscriptor al mes", "400 comidas por centro al mes"],
                 ["Ingresos por cliente al mes", "147 €", "2.600 € por centro"],
                 ["Comida, envases, mermas, reparto y costes de cobro", "35,60 € por caja", "1.600 € por centro al mes"],
                 ["Contribución por cliente al mes", "40,20 €", "1.000 € por centro"],
                 ["Coste de adquisición (CAC)", "Marketing de pago / nuevos suscriptores (Anexo 1)", "3.000 € por centro (tiempo comercial y un primer mes gratis)"],
                 ["Equipamiento", "Ninguno", "Nevera inteligente, 4.500 € por centro, propiedad de Olla Viva"],
                 ["Cancelaciones", "Abandono mensual del Anexo 1", "1 cancelación en 50 centros-mes observados"],
                 ["Clientes a 30 de septiembre de 2026", "970 suscriptores", "13 centros activos"],
             ], ["", "Suscripción a domicilio (B2C)", "Olla Viva Office (piloto B2B)"]) +
             P("<i>Valor del ciclo de vida del cliente (LTV) = contribución mensual / abandono mensual. Caja a finales de noviembre de 2026: 380.000 €; "
               "consumo mensual de caja 95.000 €, de los que 28.000 € son marketing de pago B2C.</i>")),
        dict(title="Anexo 3. Voces de los grupos de interés (noviembre de 2026)",
             html=VOICES([
                 ["Business angel principal (400.000 € en la ronda semilla)", "«Invertí en una marca de consumo con 48.000 seguidores, no en una empresa de máquinas expendedoras.»"],
                 ["Socio de Cierzo Ventures", "«Lideraremos 1,5 M€ si os centráis en oficinas: 40 centros en junio de 2027. Nuestra oferta caduca el 31 de enero.»"],
                 ["Cooperativa de repartidores (nueve riders)", "«Una furgoneta a las oficinas cada mañana significa un 70% menos de horas para nosotros. Tenemos contrato hasta junio de 2027.»"],
                 ["Cooperativa agraria del Tajo", "«Nuestro contrato tiene volúmenes mínimos hasta diciembre de 2027. Plantamos para vosotros.»"],
                 ["Jefe de cocina", "«Vine aquí a cocinar para familias, no a llenar neveras.»"],
                 ["Directora de RR. HH. de un cliente piloto", "«A los empleados les encanta, y nos cuesta menos que los tickets restaurante. Nuestro director financiero quiere las cifras cada trimestre.»"],
                 ["Suscriptor B2C (reseña online)", "«La comida es buenísima, pero el menú se repite cada dos semanas. He pausado tres veces.»"],
                 ["Inspector sanitario municipal", "«Desde enero, las neveras sin personal con platos preparados necesitan registro continuo de temperatura y etiquetado completo.»"],
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Lean Startup: MVP y métricas",
             stem="Valora cómo ha aplicado Olla Viva el método Lean Startup (construir, medir, aprender). ¿Fue la prueba de noviembre de 2024 un buen "
                  "producto mínimo viable (MVP)? ¿Qué hipótesis (de valor y de crecimiento) ha validado la empresa y cuáles no? ¿Cuáles de sus métricas "
                  "son de vanidad y cuáles son accionables?",
             answer=H("Estructura") + P("Juzgar el MVP, después cada hipótesis con sus evidencias, después las métricas, y terminar con lo que la "
                                        "empresa debería haber hecho de otra manera.") +
             H("Análisis") + UL([
                 "<b>El MVP fue bueno</b>: barato (un formulario en grupos de WhatsApp, una cocina prestada, un coche particular), rápido (una semana) y "
                 "pedía dinero real: pagaron 38 personas. Validó la <b>hipótesis de valor</b> para los primeros usuarios (early adopters): hay gente "
                 "dispuesta a pagar 49 € por cinco comidas saludables.",
                 "<b>La hipótesis de crecimiento falló</b>: la captación de pago no escala con rentabilidad. El CAC subió de 50 € a 120 € (×2,4), el "
                 "abandono del 9% al 25% mensual, y los suscriptores activos están estancados en torno a 1.000 desde el T4 de 2025 aunque el marketing "
                 "trimestral subió un 46% (57,6 → 84,0).",
                 "<b>Después del MVP el ciclo se rompió</b>: el equipo se puso a construir (recetas, app, tarros) sin hipótesis ni medición, y cada cambio "
                 "llevaba semanas. Construir, medir y aprender exige una hipótesis, un experimento y una métrica que decida.",
                 "<b>Métricas de vanidad</b>: seguidores en Instagram (3.000 → 48.000, ×16), comidas servidas acumuladas (245.000) y apariciones en "
                 "prensa: solo suben y no dicen al equipo qué hacer. <b>Métricas accionables</b>: CAC, abandono mensual, contribución por caja, LTV/CAC y "
                 "retención por cohorte.",
                 "<b>El piloto en oficinas es el método bien aplicado</b>: lo pidió un cliente, una nevera alquilada fue el MVP, y el equipo midió el "
                 "abandono y la contribución por centro.",
             ]) +
             RECO("Validado: el valor para los primeros usuarios (B2C) y el valor para las empresas (piloto B2B). No validado: el crecimiento rentable de "
                  "la suscripción a domicilio. Cada cambio futuro debería empezar con una hipótesis escrita y un umbral de aprobado o suspenso sobre una "
                  "métrica accionable.")),
        dict(pts=2.0, topic="Economía unitaria: CAC, LTV y abandono",
             stem="Para la suscripción a domicilio, calcula el CAC de cada trimestre, y el valor del ciclo de vida del cliente (LTV), la ratio LTV/CAC "
                  "y los meses necesarios para recuperar el CAC en el T1 de 2025 y en el T3 de 2026. Haz lo mismo para Olla Viva Office (cuenta la nevera "
                  "como parte del coste de adquisición). ¿Cuál sería la ratio LTV/CAC en oficinas si el abandono real fuera del 5% mensual? Concluye.",
             answer=H("Estructura") + P("CAC por trimestre; después LTV = contribución mensual / abandono mensual para cada modelo, la ratio frente a la "
                                        "referencia habitual de 3, la recuperación en meses y una sensibilidad sobre el abandono en oficinas.") +
             T([["CAC (€)", "13.000 / 260 = 50", "31.200 / 520 = 60", "45.600 / 570 = 80", "57.600 / 640 = 90", "66.000 / 660 = 100",
                 "77.000 / 700 = 110", "84.000 / 700 = 120"]],
               ["", "T1 25", "T2 25", "T3 25", "T4 25", "T1 26", "T2 26", "T3 26"]) +
             T([
                 ["Contribución mensual", "40,20 €", "40,20 €", "1.000 €", "1.000 €"],
                 ["Abandono mensual", "9%", "25%", "1 / 50 = 2%", "5% (prueba de estrés)"],
                 ["Vida esperada (1 / abandono)", "11,1 meses", "4 meses", "50 meses", "20 meses"],
                 ["LTV", "40,2 / 0,09 = 447 €", "40,2 / 0,25 = 161 €", "1.000 / 0,02 = 50.000 €", "1.000 / 0,05 = 20.000 €"],
                 ["Coste de adquisición", "50 €", "120 €", "3.000 + 4.500 = 7.500 €", "7.500 €"],
                 ["<b>LTV / CAC</b>", "<b>8,9</b>", "<b>1,3</b>", "<b>6,7</b>", "<b>2,7</b>"],
                 ["Meses para recuperar el CAC", "50 / 40,2 = 1,2", "120 / 40,2 = 3,0", "7.500 / 1.000 = 7,5", "7,5"],
             ], ["", "B2C T1 2025", "B2C T3 2026", "Oficinas (piloto)", "Oficinas con abandono del 5%"]) +
             H("Análisis") + UL([
                 "<b>B2C</b>: los primeros usuarios eran muy rentables (ratio de 8,9); los clientes generalistas captados con anuncios en Instagram no lo "
                 "son. En el T3 de 2026 un suscriptor deja 161 € de contribución por un CAC de 120 €: quedan 41 € para pagar la cocina, la plantilla y "
                 "a los fundadores. Una ratio de 1,3 está muy por debajo de 3: cada euro adicional de marketing apenas se paga a sí mismo.",
                 "<b>Oficinas</b>: un centro aporta tanto como 1.000 / 40,2 = 25 suscriptores, y recupera su coste de adquisición y la nevera en 7,5 meses.",
                 "<b>Muestra pequeña</b>: el abandono del 2% sale de una cancelación en 50 centros-mes, así que es frágil. Incluso con un 5% mensual la "
                 "ratio es de 2,7 y cada centro sigue sumando 20.000 − 7.500 = 12.500 € de valor.",
             ]) +
             RECO("Dejar la captación de pago de la suscripción a domicilio: ya no crea valor. El modelo de oficinas tiene una economía unitaria sólida "
                  "incluso con un abandono pesimista; la prioridad es medir su abandono real en más centros.")),
        dict(pts=1.5, topic="Lienzo de modelo de negocio (Business Model Canvas)",
             stem="Describe el lienzo de modelo de negocio (Business Model Canvas) de Olla Viva Office y muestra cuáles de los nueve bloques cambian "
                  "respecto a la suscripción a domicilio. ¿Qué bloque contiene la hipótesis más arriesgada?",
             answer=H("Estructura") + P("Los nueve bloques uno al lado del otro, marcando lo que cambia; después, la hipótesis más arriesgada y cómo "
                                        "ponerla a prueba.") +
             T([
                 ["Segmentos de clientes", "Familias con poco tiempo y jóvenes profesionales en Madrid", "Empresas de 50–300 empleados sin comedor (paga RR. HH.) y sus empleados (los usuarios)", "Cambia: dos clientes, quien paga ≠ quien usa"],
                 ["Propuesta de valor", "Comidas caseras y saludables para la semana, a domicilio", "Una comida caliente y saludable en la oficina por 3,25 €; para la empresa, un beneficio social más barato que los tickets restaurante", "Cambia"],
                 ["Canales", "Instagram, influencers, web", "Venta directa B2B, boca a boca entre directores de RR. HH., la propia nevera", "Cambia"],
                 ["Relación con clientes", "Suscripción de autoservicio en la app", "Gestión de cuentas e informes trimestrales al director financiero del cliente", "Cambia"],
                 ["Fuentes de ingresos", "49 € por caja, suscripción semanal", "6,50 € por comida, repartidos entre empresa y empleado", "Cambia"],
                 ["Recursos clave", "Cocina, recetas, jefe de cocina", "Lo mismo más neveras inteligentes, telemetría de temperatura y la app", "En parte"],
                 ["Actividades clave", "Cocinar; reparto a domicilio", "Cocinar; una ruta diaria de reposición; planificación del stock por nevera; control de mermas (8%)", "En parte"],
                 ["Socios clave", "Cooperativa agraria; cooperativa de repartidores", "Cooperativa agraria; logística en furgoneta; proveedor de neveras", "Cambia"],
                 ["Estructura de costes", "CAC de 120 € y reparto por caja", "CAC de 3.000 € y una nevera de 4.500 € por centro; reparto barato por comida; mermas", "Cambia"],
             ], ["Bloque", "Suscripción a domicilio", "Olla Viva Office", "Cambio"]) +
             H("Hipótesis más arriesgada") + UL([
                 "En los bloques de <b>relación con clientes y fuentes de ingresos</b>: que las empresas sigan pagando la mitad de cada comida y mantengan "
                 "la nevera (abandono del 2% a partir de una sola cancelación). Si se recorta un presupuesto de RR. HH., el centro desaparece.",
                 "Prueba: seguir cohortes de centros por mes de alta, y pedir a los nuevos clientes contratos de 12 meses para ver si los aceptan.",
             ]) +
             RECO("Cambian casi todos los bloques, pero la cocina, las recetas y los agricultores se mantienen: es la misma empresa sirviendo a otro "
                  "cliente, y eso es lo que lo convierte en un pivote y no en un negocio nuevo.")),
        dict(pts=0.5, topic="Teoría: el pivote",
             stem="En el método Lean Startup, un pivote es:",
             opts=[("Abandonar la visión de la empresa y empezar un negocio distinto", False),
                   ("Un cambio estructurado en un elemento del modelo de negocio (segmento de clientes, canal, modelo de ingresos…) para poner a prueba "
                    "una nueva hipótesis, manteniendo la visión", True),
                   ("Aumentar el gasto en marketing hasta que el producto alcance el encaje producto-mercado (product–market fit)", False),
                   ("Lanzar el producto completo una vez aprobado el plan de negocio", False)],
             why="Un <b>pivote</b> cambia el rumbo dentro de la misma visión general; no es un salto de una estrategia a otra sin relación. El paso de "
                 "Olla Viva de las familias a las oficinas es un pivote de segmento de clientes: la misma misión («comida casera y saludable para quien "
                 "no tiene tiempo de cocinar»), la misma cocina y las mismas recetas, con un cliente y un modelo de ingresos nuevos."),
        dict(pts=1.5, topic="Grupos de interés: poder, legitimidad, urgencia",
             stem="Identifica los principales grupos de interés (stakeholders) de Olla Viva en la decisión de pivotar y clasifícalos con el modelo de "
                  "Mitchell (poder, legitimidad, urgencia). ¿Quiénes son los grupos definitivos, y cómo deberían gestionar los fundadores cada grupo clave?",
             answer=H("Estructura") + P("Una tabla con los tres atributos, el tipo (latente: un atributo; expectante: dos; definitivo: tres) y una "
                                        "acción para cada uno.") +
             T([
                 ["Cierzo Ventures", "Sí: 1,5 M€ y una autonomía de caja de 4 meses", "Sí: futuro accionista", "Sí: la oferta caduca el 31 de enero", "<b>Definitivo</b>", "Negociar hitos alcanzables (40 centros, abandono, mermas); aceptar el foco"],
                 ["Business angels", "Sí: accionistas, deben aprobar la ronda", "Sí", "Baja", "Dominante", "Enseñarles la economía unitaria (LTV/CAC de 1,3 frente a 6,7) antes de la reunión"],
                 ["Inspector sanitario (ayuntamiento)", "Sí: puede cerrar las neveras", "Sí: la ley", "Sí: desde enero", "<b>Definitivo</b>", "Cumplir primero: telemetría y etiquetas en todas las neveras, como coste fijo por centro"],
                 ["Jefe de cocina y cocineros", "Sí: recetas y calidad", "Sí", "Media: puede marcharse", "Dominante, cerca de definitivo", "Implicar al jefe de cocina en un menú de oficina que rote cada 8 semanas"],
                 ["Cooperativa de repartidores", "Bajo: sustituibles, pueden alterar el B2C", "Sí: contrato hasta junio de 2027", "Sí: un 70% menos de horas", "Dependiente", "Respetar el contrato; ofrecer la ruta en furgoneta a dos repartidores"],
                 ["Cooperativa agraria", "Bajo", "Sí: contrato con volúmenes mínimos", "Media", "Dependiente", "Mostrar que 40 centros × 400 = 16.000 comidas al mes superan el volumen B2C actual de 970 × 15 = 14.550"],
                 ["Clientes piloto (directores de RR. HH.)", "Sí: pagan el nuevo modelo", "Sí", "Baja", "Dominante", "Informe trimestral con el coste por empleado frente a los tickets restaurante"],
                 ["Suscriptores B2C", "Bajo", "Sí", "Baja", "Discrecional (latente)", "Seguir sirviéndoles sin captación de pago; resolver la repetición del menú"],
             ], ["Grupo de interés", "Poder", "Legitimidad", "Urgencia", "Tipo", "Cómo gestionarlo"]) +
             RECO("Los dos grupos definitivos (el fondo y el inspector) marcan el calendario; a los dominantes (business angels, jefe de cocina, clientes) "
                  "hay que convencerlos con datos; a los dependientes (repartidores, agricultores) hay que protegerlos, porque el pivote es lo que más "
                  "cambia su trabajo.")),
        dict(pts=1.0, topic="Pivotar o perseverar: autonomía de caja (runway)",
             stem="¿Cuántos meses de autonomía de caja (runway) tiene hoy Olla Viva, y cuántos si deja el marketing de pago B2C? ¿Cuánto costaría "
                  "llegar a los 40 centros que pide el fondo? Decide: perseverar, pivotar o las dos cosas, y justifícalo con las cifras.",
             answer=H("Estructura") + P("Autonomía de caja, el coste del hito y después la decisión.") +
             H("Análisis") + UL([
                 "<b>Autonomía hoy</b>: 380 / 95 = <b>4,0 meses</b>: la caja se acaba en marzo de 2027, dos meses después de que caduque la oferta del fondo.",
                 "<b>Sin marketing de pago B2C</b>: consumo de 95 − 28 = 67.000 € al mes, autonomía de 380 / 67 = <b>5,7 meses</b> (algo menos en la "
                 "práctica, porque los suscriptores a domicilio siguen marchándose al 25% mensual y su contribución se reduce).",
                 "<b>Coste de 40 centros</b>: 27 centros más × (3.000 + 4.500) = <b>202.500 €</b>, más de la mitad de la caja actual. Una vez en marcha, "
                 "40 centros aportan 40 × 1.000 € = 40.000 € al mes.",
                 "<b>Con la ronda</b>: (380 + 1.500) / 67 = unos 28 meses de autonomía, suficiente para demostrar el modelo de oficinas.",
                 "<b>Decisión: pivotar</b> (pivote de segmento de clientes) a oficinas. No perseverar con la captación de pago B2C (LTV/CAC de 1,3), y no "
                 "hacer las dos cosas con el mismo esfuerzo: hay caja y tiempo de dirección para una sola apuesta. Mantener la suscripción a domicilio "
                 "como un negocio pequeño sin marketing de pago mientras la cocina se llena con el volumen de oficinas.",
             ]) +
             RECO("Pivotar a Olla Viva Office, aceptar el foco que pide el fondo y dejar en diciembre los 28.000 € mensuales de anuncios B2C.")),
        dict(pts=2.0, topic="Pregunta integradora: plan para los inversores",
             stem="Eres Irene Salvat, cofundadora y consejera delegada (CEO). Escribe en una página el plan que presentarás a tus inversores el 15 de "
                  "diciembre: la decisión, la misión y la propuesta de valor, el modelo de negocio en una frase, un plan a seis meses con tres "
                  "experimentos y sus umbrales de éxito, cómo gestionarás los cuatro grupos de interés más importantes y cinco métricas (con objetivos) "
                  "que reportarás cada mes.",
             answer=H("Estructura") + P("Decisión y motivo; misión y modelo; experimentos; grupos de interés; cuadro de mando.") +
             H("Plan") + UL([
                 "<b>Decisión.</b> Pivotar a oficinas; la suscripción a domicilio continúa sin captación de pago. Motivo: LTV/CAC de 1,3 a domicilio "
                 "frente a 6,7 en oficinas (2,7 incluso con un abandono del 5%), y 4 meses de autonomía de caja.",
                 "<b>Misión (sin cambios).</b> «Comida casera y saludable para quien no tiene tiempo de cocinar», ahora en el trabajo. <b>Propuesta de "
                 "valor</b>: una comida caliente y saludable en la oficina por 3,25 € para el empleado, más barata que los tickets restaurante para la empresa.",
                 "<b>Modelo de negocio en una frase.</b> Las empresas acogen una nevera inteligente que Olla Viva llena cada mañana desde su cocina "
                 "central; los empleados y la empresa comparten el precio de cada comida.",
                 "<b>Experimento 1, canal de captación</b>: comercial propio frente a una alianza con un proveedor de beneficios sociales para empleados. "
                 "Se aprueba si el CAC por centro es ≤ 2.500 €.",
                 "<b>Experimento 2, centros más pequeños</b>: neveras en oficinas de 40–80 empleados. Se aprueba si hay ≥ 250 comidas al mes y ≥ 600 € de "
                 "contribución mensual.",
                 "<b>Experimento 3, retención</b>: un menú rotativo de 8 semanas para las oficinas y para los suscriptores a domicilio que quedan. Se "
                 "aprueba si el abandono a domicilio baja del 15% y las mermas en oficinas del 6%.",
                 "<b>Grupos de interés.</b> Fondo: aceptar 40 centros en junio de 2027 con informes mensuales. Business angels: presentar la tabla de "
                 "economía unitaria y la autonomía de caja. Inspector: telemetría y etiquetas en todas las neveras antes de enero. Repartidores y "
                 "agricultores: respetar los dos contratos; dos repartidores pasan a la ruta en furgoneta; el volumen de oficinas (16.000 comidas al mes "
                 "con 40 centros) mantiene los volúmenes mínimos de los agricultores.",
             ]) +
             T([
                 ["Centros de oficina activos", "13", "40 en junio de 2027"],
                 ["Abandono mensual de centros", "2% (1 de 50 centros-mes)", "≤ 3%"],
                 ["Contribución por centro al mes", "1.000 €", "≥ 1.000 €"],
                 ["Coste de adquisición por centro (ventas + nevera)", "7.500 €", "≤ 7.000 €"],
                 ["Consumo mensual de caja y autonomía", "95.000 €; 4 meses", "≤ 70.000 €; ≥ 18 meses tras la ronda"],
             ], ["Métrica", "Hoy", "Objetivo"]) +
             RECO("Pedir a los business angels que aprueben la ronda en los términos del fondo; el pivote mantiene la misión, la cocina y los socios, y "
                  "sustituye a un cliente que cuesta más de lo que paga por otro que se paga solo en 7,5 meses.")),
    ],
)


# ================================================================== CASO 5: Brío Fitness
BRIO = dict(
    id="qz-n05", kind="new", order=5,
    title="Brío Fitness: la guerra de precios",
    toc="Brío Fitness",
    top=[5, 6],
    meta="Rentabilidad y estrategia de costes, 10 puntos, unas 3 horas",
    card=dict(sector="Gimnasios", type="Rentabilidad y estrategia de costes",
              brief="Una cadena de gimnasios low cost sufre la rebaja de cuotas del líder y la subida de la energía y los alquileres, con un covenant bancario en juego.",
              ask="¿Bajar la cuota, subir de nivel con Brío Plus o recortar costes con Brío Lean?"),
    source=SRC,
    context=[
        P("<b>1. Gimnasios sin adornos.</b> Brío Fitness abrió su primer gimnasio en Valencia en 2016. Sus fundadores, Andrés Vidal y Sonia Llorca, "
          "dos antiguos directivos de una cadena hotelera, copiaron el modelo low cost que se extendía por Europa: gimnasios de unos 1.700 m² con "
          "máquinas y peso libre, sin piscina ni spa, abiertos de 6:00 a medianoche todos los días, con las altas y las cuotas gestionadas en una app, "
          "acceso con código QR, dos o tres empleados por turno y sin permanencia. En 2024 Brío tenía 48 gimnasios; en 2026, 64 en catorce ciudades, "
          "la mayoría en bajos comerciales del centro y en antiguos cines, cerca de donde los socios viven y trabajan. (Todas las cuotas del caso son "
          "sin IVA.)"),
        P("En 2023 un fondo de capital riesgo compró el 55% de la empresa. El plan aprobado en 2024 apuntaba a 70 gimnasios en 2026 y 100 en 2028, "
          "financiados con deuda bancaria; el préstamo incluye un covenant (una condición financiera): la deuda neta debe mantenerse por debajo de "
          "<b>4,0 veces el EBITDA</b>."),
        P("<b>2. Un mercado que se ha llenado.</b> Durante una década los gimnasios low cost fueron el motor del fitness en España (Anexo 2). En 2025 "
          "y 2026 el motor se frenó: se abrían gimnasios low cost más deprisa de lo que llegaban nuevos socios, y los socios por gimnasio bajaron. "
          "Ritmo24, la mayor cadena, con 310 gimnasios de 2.500 m² en parques comerciales con aparcamiento gratuito, bajó su cuota anunciada de "
          "20,50 € a 16,50 € al mes en septiembre de 2026; Nexo Gym la siguió en dos ciudades. En el otro extremo, los estudios boutique (ciclo indoor, "
          "HIIT, yoga) se quedaron con los clientes dispuestos a pagar 65–100 € al mes por clases y comunidad, mientras que los polideportivos "
          "municipales y las apps de fitness se llevaron a otros."),
        P("Los costes subieron al mismo tiempo. La factura energética de Brío por gimnasio pasó de 90.000 € a 115.000 € al año, porque sus edificios "
          "del centro son antiguos y los gimnasios abren dieciocho horas al día; los alquileres del centro subieron en cada renovación, y las "
          "aperturas de 2026 llegaron con alquileres más altos que los de los gimnasios antiguos."),
        P("<b>3. Las cifras de 2026.</b> Brío abrió 16 gimnasios en dos años pero no cumplió su plan (64 frente a 70). Las promociones para llenar los "
          "gimnasios nuevos bajaron la cuota media, los socios por gimnasio cayeron a 3.200 y el abandono mensual subió al 4,5%. Los ingresos "
          "crecieron casi una cuarta parte, mientras que el beneficio operativo casi desapareció (Anexo 1). La deuda neta es de 33 M€."),
        P("<b>4. Tres opciones.</b> El equipo directivo ha preparado tres opciones para el consejo:"),
        UL([
            "<b>A. Responder en precio</b>: bajar la cuota anunciada de 23,00 € a 19,50 € y reducir las promociones, lo que recorta la cuota media en "
            "2,00 € (de 21,50 € a 19,50 €). Si Brío no responde, marketing calcula que los 40 gimnasios situados a menos de dos kilómetros de un "
            "Ritmo24 perderán el 6% de sus socios.",
            "<b>B. Brío Plus</b>: mantener la cuota básica y añadir un segundo nivel por 10 € más al mes con clases colectivas, una zona de "
            "recuperación y un pase de invitado. En un piloto en cuatro gimnasios desde junio, el 18% de los socios subió de nivel y los gimnasios "
            "ganaron 120 socios cada uno frente a gimnasios similares. Cada gimnasio necesita 60.000 € al año de monitores y una reforma de 80.000 €.",
            "<b>C. Brío Lean</b>: una rehabilitación energética (placas solares, bombas de calor e iluminación LED: 150.000 € por gimnasio, con un "
            "ahorro de 45.000 € al año), quioscos de recepción de autoservicio (20.000 € por gimnasio, con un ahorro de 30.000 € al año en personal) "
            "y solo 6 gimnasios nuevos en 2027 en lugar de 20, todos en parques comerciales con alquileres más bajos. Cada gimnasio nuevo cuesta 1,2 M€.",
        ]),
        P("<b>5. La decisión.</b> El consejo se reúne el 14 de enero de 2027. El fondo quiere seguir abriendo gimnasios («en el low cost, la escala es "
          "la única defensa»); el director financiero advierte sobre el covenant; Sonia Llorca, ahora directora de operaciones, dice «nunca seremos "
          "más baratos que Ritmo24, así que dejemos de fingir». Andrés Vidal debe proponer cómo compite Brío a partir de ahora, y presentar las cifras."),
    ],
    exhibits=[
        dict(title="Anexo 1. Brío Fitness: el gimnasio medio y el grupo",
             html=T([
                 ["Gimnasios (media abiertos en el año)", "48", "70", "64"],
                 ["Socios por gimnasio (media)", "3.400", "3.500", "3.200"],
                 ["Cuota media por socio al mes, después de promociones (€)", "22,00", "22,50", "21,50"],
                 ["Otros ingresos por socio al mes: entrenamiento personal, bebidas (€)", "1,50", "1,80", "1,50"],
                 ["Coste variable por socio al mes: comisiones de cobro, seguro, app (€)", "2,00", "2,00", "2,50"],
                 ["Alquiler por gimnasio (miles de € al año)", "180", "190", "205"],
                 ["Personal por gimnasio (miles de € al año)", "160", "165", "170"],
                 ["Energía por gimnasio (miles de € al año)", "90", "85", "115"],
                 ["Mantenimiento y otros por gimnasio (miles de € al año)", "70", "70", "75"],
                 ["Amortización de equipos y reforma por gimnasio (miles de € al año)", "120", "120", "120"],
                 ["Costes centrales (M€ al año)", "4,0", "5,0", "5,5"],
                 ["Abandono mensual de socios", "3,5%", "3,5%", "4,5%"],
                 ["Deuda neta al cierre del año (M€)", "18", "30", "33"],
             ], ["", "2024 real", "2026 plan", "2026 real"], num=(1, 2, 3)) +
             P("<i>EBIT por gimnasio = socios × (cuota + otros ingresos − coste variable) × 12 − costes fijos (alquiler, personal, energía, "
               "mantenimiento, amortización). EBIT del grupo = gimnasios × EBIT por gimnasio − costes centrales; EBITDA = EBIT + amortización. Covenant: "
               "deuda neta ≤ 4,0 × EBITDA. Un gimnasio admite como mucho unos 4.000 socios antes de que las horas punta se saturen.</i>")),
        dict(title="Anexo 2. El mercado español y los competidores",
             html=T([
                 ["Socios de gimnasios en España (millones)", "5,4", "5,6", "6,2", "6,4"],
                 ["Porcentaje de socios en gimnasios low cost", "22%", "30%", "36%", "38%"],
                 ["Gimnasios low cost en España", "420", "640", "820", "960"],
                 ["Cuota anunciada media de los gimnasios low cost (€ al mes)", "19,00", "19,80", "20,60", "18,90"],
             ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) +
             T([
                 ["Gimnasios en España", "64", "310", "95", "unos 600"],
                 ["Cuota anunciada (€ al mes)", "23,00", "16,50 (20,50 hasta agosto de 2026)", "21,00 (16,50 en dos ciudades)", "65–100"],
                 ["Ubicación típica", "Bajos comerciales del centro", "Parques comerciales", "Mixta", "Centro de la ciudad"],
                 ["Tamaño (m²)", "1.700", "2.500", "1.800", "250"],
                 ["Socios por gimnasio", "3.200", "4.100", "2.900", "350"],
                 ["Costes fijos por gimnasio, amortización incluida (miles de € al año)", "685", "690", "640", "n. d."],
                 ["Coste variable por socio al mes (€)", "2,50", "2,10", "2,40", "n. d."],
                 ["Clases incluidas", "No", "No", "Algunas", "El núcleo de la oferta"],
             ], ["2026", "Brío", "Ritmo24", "Nexo Gym", "Estudios boutique"], num=(1,))),
        dict(title="Anexo 3. Voces (consejo y dirección, enero de 2027)",
             html=VOICES([
                 ["Socio del fondo en el consejo", "«En el low cost, la escala es la única defensa. Si dejamos de abrir, Ritmo24 se queda con las ciudades.»"],
                 ["Director financiero", "«Estamos en 3,8 veces el EBITDA. Un mal trimestre y las reglas las pone el banco, no nosotros.»"],
                 ["Directora de operaciones (cofundadora)", "«Nunca seremos más baratos que Ritmo24, así que dejemos de fingir. Nuestros socios vienen porque estamos al lado de su casa o de su oficina.»"],
                 ["Responsable de un gimnasio piloto", "«Brío Plus ha traído de vuelta a gente que se había ido a un estudio de ciclo indoor. Las clases de las siete de la tarde se llenan.»"],
                 ["Encuesta a socios (2.000 respuestas)", "Principales motivos para apuntarse a Brío: ubicación (62%), precio (48%), horario (35%). Principal motivo para darse de baja: «siempre está lleno en hora punta» (31%)."],
             ])),
    ],
    questions=[
        dict(pts=2.0, topic="Árbol de rentabilidad",
             stem="Construye el árbol de rentabilidad de Brío y úsalo para explicar, con cifras, por qué cayó el EBIT del grupo entre 2024 y 2026 y por "
                  "qué está tan lejos del plan. ¿Qué ramas explican la mayor parte de la caída?",
             answer=H("Estructura") + P("Beneficio = ingresos − costes, desglosado hasta los inductores del Anexo 1: gimnasios, socios por gimnasio, "
                                        "cuota + otros ingresos por socio, coste variable por socio, cada coste fijo y los costes centrales. Después, "
                                        "cuantificar cada rama.") +
             FIG(fig_tree(), "Árbol de rentabilidad de Brío, 2024 → 2026. Todos los inductores salvo el número de gimnasios se movieron en contra de "
                             "la empresa.") +
             T([
                 ["Ingresos por gimnasio: socios × (cuota + otros ingresos) × 12", "3.400 × 23,50 × 12 = 958,8", "3.500 × 24,30 × 12 = 1.020,6", "3.200 × 23,00 × 12 = 883,2"],
                 ["Costes variables por gimnasio", "3.400 × 2,00 × 12 = 81,6", "3.500 × 2,00 × 12 = 84,0", "3.200 × 2,50 × 12 = 96,0"],
                 ["Costes fijos por gimnasio", "620", "630", "685"],
                 ["<b>EBIT por gimnasio</b>", "<b>257,2 (26,8%)</b>", "<b>306,6 (30,0%)</b>", "<b>102,2 (11,6%)</b>"],
                 ["Ingresos del grupo (M€)", "46,0", "71,4", "56,5"],
                 ["<b>EBIT del grupo (M€)</b>: gimnasios × EBIT por gimnasio − centrales", "<b>48 × 257,2 − 4.000 = 8,3 (18,1%)</b>",
                  "<b>70 × 306,6 − 5.000 = 16,5 (23,0%)</b>", "<b>64 × 102,2 − 5.500 = 1,0 (1,8%)</b>"],
             ], ["Miles de €", "2024", "2026 plan", "2026 real"], num=(1, 2, 3)) +
             H("Análisis") + UL([
                 "<b>Por gimnasio, 2024 → 2026: −155.000 €.</b> Socios −200 × (23,50 − 2,00) × 12 = <b>−51.600 € (33%)</b>; cuota −0,50 € × 3.200 × 12 "
                 "= <b>−19.200 € (12%)</b>; coste variable +0,50 € × 3.200 × 12 = <b>−19.200 € (12%)</b>; costes fijos +65.000 € (alquiler +25.000, "
                 "energía +25.000, personal +10.000, mantenimiento +5.000) = <b>−65.000 € (42%)</b>. Comprobación: 257.200 − 155.000 = 102.200 €.",
                 "<b>Grupo, 2024 → 2026</b>: 8,3 − 48 × 155,0 (−7,4 en los gimnasios antiguos) + 16 × 102,2 (+1,6 de los gimnasios nuevos) − 1,5 "
                 "(costes centrales) = 1,0 M€. Los ingresos crecieron un 23% (46,0 → 56,5), pero los gimnasios adicionales casi no añadieron beneficio.",
                 "<b>Frente al plan</b>: 16,5 − 6 × 306,6 (−1,8, seis gimnasios sin abrir) − 64 × (306,6 − 102,2) (−13,1, la brecha por gimnasio) − 0,5 "
                 "(centrales) = 1,0 M€. El problema no es el número de gimnasios sino la economía de cada gimnasio.",
             ]) +
             RECO("Los costes fijos (42%; solo el alquiler y la energía, el 32%) y los socios perdidos (33%) explican tres cuartas partes de la caída. "
                  "Abrir más gimnasios no lo arregla: el plan tiene que actuar sobre las ramas de costes y sobre la retención de socios.")),
        dict(pts=1.5, topic="Punto muerto y apalancamiento operativo",
             stem="Calcula el punto muerto en socios por gimnasio y el margen de seguridad en 2024 y 2026, y el grado de apalancamiento operativo "
                  "(GAO). ¿Qué ocurre con el EBIT del gimnasio, y con el del grupo, si los socios caen otro 5%?",
             answer=H("Estructura") + P("Contribución por socio, punto muerto, margen de seguridad, GAO = contribución / EBIT = 1 / margen de "
                                        "seguridad, y después la prueba del 5%.") +
             T([
                 ["Contribución por socio al año", "(22,00 + 1,50 − 2,00) × 12 = 258 €", "(21,50 + 1,50 − 2,50) × 12 = 246 €"],
                 ["Punto muerto en socios por gimnasio", "620.000 / 258 = 2.404", "685.000 / 246 = 2.785"],
                 ["Margen de seguridad", "(3.400 − 2.404) / 3.400 = 29,3%", "(3.200 − 2.785) / 3.200 = 13,0%"],
                 ["GAO = contribución / EBIT", "877,2 / 257,2 = 3,4", "787,2 / 102,2 = 7,7"],
             ], ["Por gimnasio", "2024", "2026"]) +
             H("Análisis") + UL([
                 "El punto muerto subió casi 400 socios (2.404 → 2.785) porque los costes fijos subieron y la contribución por socio bajó; mientras "
                 "tanto, los socios cayeron. El colchón se redujo del 29% al 13%.",
                 "<b>−5% de socios</b> (−160): el EBIT por gimnasio cae 160 × 246 = 39.400 €, es decir, 5% × 7,7 = <b>−38,5%</b>, hasta 62.800 € (en "
                 "2024 la misma caída habría costado solo 5% × 3,4 = 17%).",
                 "<b>Grupo</b>: 64 × 62,8 − 5.500 = <b>−1,5 M€</b>, una pérdida. EBITDA = −1,5 + 64 × 0,12 = 6,2 M€, y deuda neta / EBITDA = 33 / 6,2 = "
                 "5,3 veces: se incumple el covenant (4,0).",
                 "A nivel de grupo el apalancamiento es extremo: contribución del grupo 64 × 787,2 = 50,4 M€ frente a un EBIT de 1,0 M€, un GAO de unos "
                 "48. Si se incluye la parte de costes centrales de cada gimnasio (5.500 / 64 = 86.000 €), el punto muerto es (685 + 86) / 0,246 = 3.134 "
                 "socios, solo un 2% por debajo de los 3.200 actuales.",
             ]) +
             RECO("Brío está en el filo de la navaja: con costes fijos altos, cada socio perdido duele ocho veces más que en 2024. La prioridad es bajar "
                  "la base de costes fijos (el punto muerto) y proteger el número de socios, no arriesgar en precio.")),
        dict(pts=1.0, topic="Ciclo de vida de la industria",
             stem="¿En qué etapa del ciclo de vida de la industria está el segmento español de gimnasios low cost? Justifícalo con el Anexo 2 y di qué "
                  "estrategias sugiere el curso para esa etapa y cuáles encajan con Brío.",
             answer=H("Estructura") + P("Calcular el crecimiento por periodo, leer las señales (capacidad, precio, concentración), nombrar la etapa y "
                                        "las estrategias.") +
             T([
                 ["Socios low cost (millones): socios × porcentaje", "5,4 × 22% = 1,19", "5,6 × 30% = 1,68", "6,2 × 36% = 2,23", "6,4 × 38% = 2,43"],
                 ["Crecimiento anual en el periodo", "", "12% (2019–22)", "15% (2022–24)", "4% (2024–26)"],
                 ["Socios por gimnasio low cost", "2.829", "2.625", "2.722", "2.533"],
             ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) +
             H("Análisis") + UL([
                 "<b>El crecimiento se frena en seco</b>: del 12–15% anual al 4%.",
                 "<b>Exceso de capacidad</b>: en 2024–26 los gimnasios crecieron un 17% (820 → 960) y los socios solo un 9% (2,23 → 2,43), así que los "
                 "socios por gimnasio bajaron a 2.533.",
                 "<b>Competencia en precio</b>: la cuota anunciada media bajó de 20,60 € a 18,90 €, y el líder la recortó a 16,50 €.",
                 "<b>Concentración</b>: una cadena tiene 310 de los 960 gimnasios (32%) y usa su posición en costes para empujar los precios a la baja.",
                 "Etapa: el final del crecimiento y la entrada en la <b>madurez</b> (la fase de depuración o shake-out). Las estrategias del curso para la "
                 "madurez: operaciones eficientes y costes más bajos, diferenciación por calidad y servicio, segmentación (los segmentos más rentables) "
                 "y reorientar el negocio (adquisiciones, internacionalización).",
                 "Para Brío: la eficiencia (opción C) es imprescindible, la segmentación y el servicio encajan con sus ubicaciones céntricas (opción B), "
                 "y la carrera por abrir gimnasios es una estrategia de la etapa de crecimiento que ya no encaja.",
             ]) +
             RECO("Tratar el segmento como maduro: dejar de competir por crecer con aperturas y competir por el beneficio por gimnasio con eficiencia y "
                  "con un segmento donde Brío pueda ser el preferido.")),
        dict(pts=1.5, topic="Liderazgo en costes",
             stem="¿Es Brío el líder en costes del fitness low cost en España? Compara su coste por socio al mes con el de Ritmo24 y el de Nexo Gym, "
                  "explica de dónde sale la diferencia en la cadena de valor y di qué riesgos de una estrategia de liderazgo en costes afronta Brío si "
                  "lucha en precio.",
             answer=H("Estructura") + P("Coste por socio al mes = costes fijos / (socios × 12) + coste variable; comparar; explicar las fuentes; "
                                        "después, los riesgos.") +
             T([
                 ["Coste fijo por socio al mes", "685.000 / 38.400 = 17,84 €", "690.000 / 49.200 = 14,02 €", "640.000 / 34.800 = 18,39 €"],
                 ["+ coste variable", "2,50 €", "2,10 €", "2,40 €"],
                 ["<b>Coste por socio al mes</b>", "<b>20,34 €</b>", "<b>16,12 €</b>", "<b>20,79 €</b>"],
                 ["Cuota anunciada", "23,00 €", "16,50 €", "21,00 €"],
             ], ["", "Brío", "Ritmo24", "Nexo Gym"], num=(1, 2, 3)) +
             H("Análisis") + UL([
                 "<b>No: Ritmo24 es el líder en costes</b>, con un coste por socio un 21% más bajo que el de Brío (20,34 − 16,12 = 4,22 €).",
                 "<b>De dónde sale</b>: los costes fijos por gimnasio son casi iguales (690 frente a 685), pero Ritmo24 los reparte entre un 28% más de "
                 "socios (4.100 frente a 3.200) gracias a gimnasios más grandes (2.500 m²) en parques comerciales: escala por centro y espacio más barato "
                 "por socio. Brío paga por ubicaciones céntricas, edificios antiguos que gastan más energía y costes de cobro y de app más altos (2,50 € "
                 "frente a 2,10 €).",
                 "<b>La nueva cuota de Ritmo24, 16,50 €, está por debajo del coste de Brío, 20,34 €.</b> A 16,50 € la contribución por socio de Brío "
                 "sería (16,50 + 1,50 − 2,50) × 12 = 186 €, y el punto muerto 685.000 / 186 = 3.683 socios, por encima de los 3.200 que tiene.",
                 "<b>Riesgos de luchar en precio</b>: la ventaja en costes del líder hace imposible ganar una guerra de precios; los precios son fáciles "
                 "de imitar; y perseguir volumen empeoraría la saturación en hora punta, que ya es el principal motivo de baja (31%).",
             ]) +
             RECO("Brío no debería intentar ser el líder en costes: solo hay uno, y es Ritmo24. Debería ser eficiente (opción C) y competir en lo que "
                  "valoran los socios y Ritmo24 no puede copiar con facilidad: la ubicación cerca de casa y del trabajo, más una experiencia mejor "
                  "(opción B).")),
        dict(pts=0.5, topic="Teoría: apalancamiento operativo",
             stem="Un negocio tiene un margen de contribución de 600.000 € y un beneficio operativo (EBIT) de 150.000 €. ¿Qué afirmación es correcta?",
             opts=[("Su grado de apalancamiento operativo es 4: una caída del 10% del volumen recorta el EBIT en torno a un 40%", True),
                   ("Su grado de apalancamiento operativo es 0,25: el EBIT apenas reacciona al volumen", False),
                   ("Un mayor peso de los costes fijos reduciría su apalancamiento operativo", False),
                   ("El apalancamiento operativo es el mismo en cualquier nivel de actividad", False)],
             why="GAO = contribución / EBIT = 600 / 150 = <b>4</b>, así que una variación del 10% en el volumen mueve el EBIT en torno a un 40%. Es "
                 "igual a 1 / margen de seguridad (aquí, el 25%). Más costes fijos suben el GAO, y el GAO baja a medida que el volumen se aleja por "
                 "encima del punto muerto."),
        dict(pts=1.5, topic="Opciones A, B y C en cifras",
             stem="Evalúa las tres opciones por gimnasio y para el grupo: en A, el efecto de la rebaja de 2,00 € frente al coste de no responder; en B, "
                  "el EBIT adicional y el plazo de recuperación por gimnasio; en C, el ahorro, el plazo de recuperación y el nuevo punto muerto. "
                  "Comprueba cada una frente al covenant.",
             answer=H("Estructura") + P("Cada opción por gimnasio y después a nivel de grupo, con la prueba del covenant (deuda neta / EBITDA, con "
                                        "EBITDA = EBIT + 7,68 M€ de amortización para 64 gimnasios).") +
             H("A: responder en precio") + UL([
                 "La contribución por socio baja a 246 − 2,00 × 12 = 222 €. Con 3.200 socios: EBIT por gimnasio = 3.200 × 222 − 685.000 = <b>25.400 €</b>; "
                 "grupo = 64 × 25,4 − 5.500 = <b>−3,9 M€</b>; EBITDA 3,8 M€; 33 / 3,8 = <b>8,7 veces</b>: se incumple el covenant.",
                 "Coste de A: 64 × 3.200 × 2,00 € × 12 = <b>4,9 M€ al año</b>. Coste de no responder: el 6% de 3.200 = 192 socios × 246 € = 47.200 € en "
                 "cada uno de 40 gimnasios = <b>1,9 M€ al año</b>. No responder cuesta mucho menos.",
                 "Para mantener el EBIT actual por gimnasio después de la rebaja, Brío necesitaría 787.200 / 222 = 3.546 socios (+11%) en un mercado que "
                 "no crece.",
             ]) +
             H("B: Brío Plus (por gimnasio)") + UL([
                 "Subidas de nivel: 3.200 × 18% = 576 × 10 € × 12 = 69.100 €; socios adicionales: 120 × 246 € = 29.500 €; monitores −60.000 €. EBIT "
                 "adicional = <b>38.600 € al año</b>; plazo de recuperación de la reforma de 80.000 € = <b>2,1 años</b>.",
                 "Responde al principal motivo de baja (el gimnasio se percibe saturado y básico) y recupera a gente que se había ido a los estudios "
                 "boutique.",
             ]) +
             H("C: Brío Lean (por gimnasio)") + UL([
                 "Energía: 150.000 € para ahorrar 45.000 € al año, recuperación en 3,3 años; quioscos: 20.000 € para ahorrar 30.000 € al año, "
                 "recuperación en 8 meses. Ahorro de 75.000 € al año por 170.000 €.",
                 "Nuevos costes fijos 685 − 75 = 610.000 €; punto muerto 610.000 / 246 = <b>2.480 socios</b> (antes 2.785); margen de seguridad 22,5%; "
                 "EBIT por gimnasio 177.200 €; GAO 4,4 en lugar de 7,7.",
                 "Grupo: 64 × 75.000 € = <b>4,8 M€ al año</b> de ahorro por 64 × 170.000 € = 10,9 M€. Seis gimnasios nuevos cuestan 7,2 M€ en lugar de "
                 "los 24 M€ de veinte.",
             ]) +
             H("Prueba del covenant, en ritmo anual completo") +
             T([
                 ["No hacer nada en precio", "1,0 − 1,9 = −0,8", "6,8", "33", "4,8×: incumplido"],
                 ["A: responder en precio", "−3,9", "3,8", "33", "8,7×: incumplido"],
                 ["Sin respuesta en precio + C + B en 20 gimnasios", "1,0 − 1,9 + 4,8 + 0,8 = 4,7", "12,4", "33 + 10,9 + 1,6 = 45,5", "3,7×: cumplido"],
             ], ["Escenario", "EBIT del grupo (M€)", "EBITDA (M€)", "Deuda neta (M€)", "Deuda neta / EBITDA"], num=(1, 2, 3)) +
             RECO("Rechazar A: cuesta 4,9 M€ al año para evitar una pérdida de 1,9 M€ e incumple el covenant. C es necesaria en cualquier escenario, y B "
                  "se recupera en unos dos años allí donde se implante. Solo la combinación mantiene a Brío dentro del covenant.")),
        dict(pts=2.0, topic="Pregunta integradora: propuesta al consejo",
             stem="Eres el consejero delegado (CEO). Escribe en una página la propuesta para el consejo del 14 de enero: cómo competirá Brío desde 2027 (y por "
                  "qué no en precio), qué pasa con el plan de expansión, tres acciones para los seis primeros meses, el efecto en el EBIT y en el "
                  "covenant, y cuatro indicadores con objetivos.",
             answer=H("Estructura") + P("Posición, motivo, el plan, el dinero y los indicadores.") +
             H("Propuesta") + UL([
                 "<b>Posición.</b> Brío deja de jugar a líder en costes. Pasa a ser «el gimnasio de al lado, mejor hecho»: una posición híbrida (ruta 3 "
                 "de Bowman) basada en ubicaciones céntricas (el 62% de los socios se apunta por la ubicación), con una base de costes eficiente y un "
                 "nivel Plus opcional. Por qué no en precio: el coste por socio de Ritmo24 es de 16,12 € frente a 20,34 € en Brío, y responder cuesta "
                 "4,9 M€ al año e incumple el covenant.",
                 "<b>Por qué ahora.</b> El segmento low cost está entrando en la madurez (crecimiento del 4% anual, menos socios por gimnasio, rebajas de "
                 "precio, una cadena con el 32% de los gimnasios): el beneficio por gimnasio importa más que el número de gimnasios. El árbol de "
                 "rentabilidad muestra que los costes fijos y los socios perdidos explican tres cuartas partes de la caída.",
                 "<b>Expansión.</b> Ningún gimnasio nuevo en el primer semestre de 2027; hasta 6 en parques comerciales en el segundo semestre, solo si "
                 "la deuda neta / EBITDA está por debajo de 3,5 veces. Se retira el plan de 100 gimnasios en 2028.",
                 "<b>Seis primeros meses.</b> (1) Quioscos en los 64 gimnasios (recuperación en 8 meses) y la rehabilitación energética, empezando por "
                 "los 30 gimnasios con las facturas más altas; (2) Brío Plus en los 20 gimnasios más expuestos a Ritmo24 y a los estudios boutique, "
                 "ampliado si al menos el 15% de los socios sube de nivel; (3) ninguna rebaja de precio, sino una oferta de fidelización para los socios "
                 "con más de un año de antigüedad, y las condiciones del covenant pactadas con el banco sobre la base de este plan.",
                 "<b>Cifras (ritmo anual completo).</b> EBIT del grupo 1,0 − 1,9 (socios perdidos frente a Ritmo24) + 4,8 (C) + 20 × 0,0386 (B) = "
                 "4,7 M€; EBITDA 12,4 M€; deuda neta 45,5; ratio de 3,7 veces, dentro del covenant. El punto muerto por gimnasio baja de 2.785 a 2.480 socios.",
             ]) +
             T([
                 ["Socios por gimnasio", "3.200", "≥ 3.200 (sin pérdidas pese a Ritmo24)"],
                 ["Abandono mensual", "4,5%", "≤ 3,5%"],
                 ["Costes fijos por gimnasio", "685.000 €", "≤ 620.000 €"],
                 ["Tasa de paso a Plus en los 20 gimnasios", "18% en el piloto", "≥ 15%"],
                 ["Deuda neta / EBITDA", "3,8×", "≤ 3,5× antes de cualquier apertura"],
             ], ["Indicador", "2026", "Objetivo a finales de 2027"]) +
             RECO("Pedir al consejo que apruebe C completa, B en 20 gimnasios y la congelación de aperturas, y que se informe al banco antes de que "
                  "pregunte. La respuesta al fondo: en un mercado maduro, la escala por gimnasio (socios y coste) gana al número de gimnasios, y Ritmo24 "
                  "ya domina el juego de la escala.")),
    ],
)


CASES = [BRUMA, NORDVIA, CENDAL, OLLA, BRIO]
