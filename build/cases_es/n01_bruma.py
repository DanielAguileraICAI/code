"""qz-n01 Bruma Café: un caso nuevo escrito para esta página con el formato del caso de clase (Termoibérica), con ocho preguntas
con el formato del examen final del curso pasado (Veritas). Todas las empresas, personas y cifras son ficticias.

    estrategia competitiva y crecimiento: cinco fuerzas, estrategias genéricas, Bowman, PESTEL, DAFO, punto muerto, océano azul, VRIO,
    cadena de valor, talento, MIT CISR, Lean Startup, integración vertical, Ansoff, plan estratégico e indicadores   (unidades 6, 3, 5, 4, 7, 8)
"""
from svg import Svg, text_width, C
from working import WORK, STEP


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


SRC = ("Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final "
       "del curso pasado.")


# ------------------------------------------------------------------ figura
def fig_canvas():
    """Lienzo estratégico con cuatro curvas de valor (Anexo 2) y la acción ERRC bajo cada factor."""
    s = Svg(640, 330, "Lienzo estratégico del mercado de cafeterías: curvas de valor de las cadenas de panadería-cafetería, los tostadores "
                      "de especialidad, Bruma hoy y el piloto Bruma Desk en ocho factores, con la acción ERRC bajo cada factor.")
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
    s.text(X(0) + 34, 320, "ERRC de Bruma Desk:", size=10.5, color="muted", anchor="middle")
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


# ================================================================== el enunciado
CONTEXT = [
    H("1. Bruma Café: de una esquina de Zaragoza a 120 cafeterías"),
    P("Bruma Café S.L. gestiona una cadena de cafeterías en ciudades españolas desde su sede de Zaragoza. Ramón Ibars, un barista oscense que "
      "había trabajado seis años en cafeterías de Londres, abrió la primera Bruma en 2011 en una esquina del barrio universitario, con un "
      "préstamo de 90.000 euros y sus ahorros. La idea era sencilla: buen café, comida horneada cada mañana y un sitio agradable donde sentarse, "
      "a un precio entre el bar de barrio y las cadenas internacionales. Los clientes la bautizaron pronto como «la cafetería donde te puedes "
      "quedar», y la fórmula viajó bien. En 2024 Bruma tenía 104 cafeterías en once ciudades, facturaba 65,5 millones de euros y su margen EBITDA "
      "por cafetería rozaba el 24 %."),
    P("La ventaja se apoyaba en tres patas. La primera, la ubicación: todas las cafeterías son propias, en calles comerciales, barrios "
      "universitarios y zonas de oficinas. La segunda, el producto: Bruma compra el café tostado a dos tostadores españoles, Tostadores Moncayo, "
      "de Zaragoza (60 % del volumen), y un tostador valenciano (40 %), con una mezcla de la casa desarrollada con Moncayo en 2012, y hornea pan, "
      "bollería y bocadillos en dos obradores centrales, en Zaragoza y Getafe, que sirven a todas las cafeterías antes de las siete de la mañana. "
      "La tercera, las personas: cada cafetería emplea a unas doce personas, muchas de ellas estudiantes a tiempo parcial, formadas durante dos "
      "semanas en la «escuela Bruma» de la sede, y sirve en mesa fuera de las horas punta. Creció por el boca a boca y, desde 2022, con una app de fidelización que usan 85.000 clientes al mes."),
    P("En 2023 un fondo de capital riesgo, Cierzo Capital, compró el 40 % de la empresa por 21 millones de euros; Ramón conservó el 45 % y un "
      "grupo de directivos, el resto. El fondo trajo a una nueva consejera delegada, Lucía Arnedo, de 44 años, antigua directora de operaciones de "
      "un grupo hotelero español, y Ramón pasó a ser presidente no ejecutivo y, como le gusta decir, «guardián del café». En diciembre de 2023 el "
      "consejo aprobó un plan ambicioso para 2024–2026: 125 cafeterías en 2026, un ticket medio más alto gracias a una nueva carta de brunch "
      "servida en mesa y un EBITDA del grupo de más de 16 millones de euros en 2026."),
    H("2. Una esquina muy concurrida"),
    P("En cinco años el mercado español de cafeterías cambió de forma. El gasto en café fuera de casa creció en torno a un 3 % anual en valor, "
      "pero se estancó en volumen, mientras no dejaba de crecer el número de locales que lo vendían. Cuatro grupos de competidores se reparten "
      "las calles donde opera Bruma."),
    P("<b>Cadenas de panadería-cafetería.</b> Nacidas de panificadoras industriales, abrieron más de 600 locales entre 2021 y 2026, con "
      "mostradores de autoservicio, una carta corta, un café con cruasán por menos de 2,50 euros y colas que avanzan en dos minutos. Compran "
      "a gran escala y muchas funcionan como franquicias, así que su coste por taza está muy por debajo del de "
      "Bruma. Su punto débil es el propio local: sillas duras, luz blanca y pocos clientes que se queden más de veinte minutos."),
    P("<b>Tostadores de especialidad.</b> Pequeñas cafeterías independientes, a menudo de baristas que tuestan su propio grano, que sirven "
      "café de origen único a 3,60 euros el café con leche. En Madrid, Valencia y Bilbao se han convertido en la referencia de calidad para los "
      "menores de 35 años, y desde 2024 uno de ellos ha abierto a menos de 300 metros de seis de las diez mejores cafeterías de Bruma. Venden "
      "poca comida y sus locales son pequeños."),
    P("<b>Cadenas internacionales.</b> Presentes en centros comerciales, estaciones y aeropuertos, con una marca fuerte y precios cercanos a "
      "3,90 euros el café con leche. Han crecido poco en las calles comerciales, pero en 2025 una de ellas empezó a cobrar por reservar sitio en "
      "dos locales emblemáticos de Madrid."),
    P("<b>El café en casa y en la oficina.</b> Las cápsulas sirven una taza por menos de 0,50 euros, las oficinas han instalado cafeteras de "
      "grano y los supermercados venden café frío en lata: ninguno vende un sitio donde sentarse, pero se llevan las visitas de «solo café» que "
      "antes llenaban la cola de la mañana."),
    T([
        ["Locales en España, 2026", "Unos 2.400", "120", "Unos 900, casi todos independientes", "Unos 350"],
        ["Precio del café con leche", "1,60 euros", "2,80 euros", "3,60 euros", "3,90 euros"],
        ["Qué compra el cliente", "Rapidez y precio", "Un poco de todo: café, comida, una mesa", "La calidad del café",
         "Marca, bebidas frías, un sitio en un lugar concurrido"],
        ["Posición de costes", "La más baja: escala, franquicias, autoservicio", "Media-alta: alquileres prime, servicio en mesa",
         "Alta por taza, costes fijos bajos", "Alta, compensada con marca y volumen"],
        ["Principal debilidad", "Un sitio incómodo para quedarse", "Ningún factor en el que sea la mejor", "Pequeños, poca comida, difíciles de escalar",
         "Pocos locales en calles comerciales"],
    ], ["", "Cadenas de panadería-cafetería", "Bruma", "Tostadores de especialidad", "Cadenas internacionales"]),
    P("Los costes se movieron contra todos a la vez. El precio del arábica verde casi se duplicó entre 2023 y 2025 tras dos malas cosechas en "
      "Brasil y Vietnam, y los dos tostadores de Bruma lo repercutieron en dos tandas: el precio medio que Bruma paga por un kilo de café tostado "
      "pasó de 9,80 euros en 2024 a 13,50 euros en 2026. Los propietarios de locales en calles prime subieron el alquiler en cada renovación, "
      "porque a menudo tres operadores pujan por el mismo local; abrir una cafetería cuesta unos 150.000 euros y lleva pocos meses, pero las "
      "buenas esquinas escasean. El salario mínimo subió y los buenos baristas se volvieron difíciles de encontrar."),
    P("Otros cambios fueron menos visibles. La ley de residuos aprobada en 2022 obliga a aceptar el vaso del cliente y a cobrar los de un solo "
      "uso. Las plataformas de reparto, que cobran una comisión del 30 %, llegaron al "
      "9 % de los ingresos de Bruma. Sobre todo, el trabajo híbrido se normalizó: en los distritos de oficinas donde están 40 de las cafeterías de "
      "Bruma, las empresas redujeron un tercio su espacio de oficinas, y miles de empleados y autónomos trabajan dos o tres días a la semana "
      "«desde donde sea», a menudo desde la mesa de una cafetería."),
    H("3. 2025 y 2026: los años en que se rompieron los números"),
    P("El primer año del plan fue bien: Bruma abrió doce cafeterías y lanzó la carta de brunch. En 2025 llegó el golpe de los costes, y la "
      "dirección reaccionó como la mayor parte del sector."),
    P("<b>Precios.</b> Para proteger el margen, Bruma subió precios dos veces, en marzo de 2025 y en enero de 2026: el café con leche pasó de "
      "2,60 a 2,80 euros y el ticket medio, de 4,50 a 4,80 euros."),
    P("<b>Servicio.</b> Para contener los costes de personal, en 2025 la empresa quitó una persona de la mayoría de los turnos. La espera en "
      "hora punta pasó de cuatro a siete minutos y en las cafeterías con más trabajo el servicio en mesa "
      "desapareció en la práctica. Los tickets por cafetería bajaron de 400 a 350 al día y el Net Promoter Score cayó de +38 a +21 (Anexo 1)."),
    P("<b>Personas.</b> La rotación de la plantilla subió del 28 % al 46 % en dos años. Sustituir y formar a un barista cuesta unos 2.400 euros. "
      "La escuela Bruma suprimió su curso de dos semanas y lo sustituyó por tres días de formación en la propia cafetería."),
    P("<b>Crecimiento.</b> Las aperturas se frenaron: Bruma cerró 2026 con 120 cafeterías en lugar de 125, y las ocho últimas se abrieron en "
      "ubicaciones secundarias, porque los mejores locales se los habían quedado los rivales."),
    P("<b>Digital.</b> La app la usan 85.000 personas al mes, pero solo identifica el 22 % de los tickets, frente al 30 % del plan, y nadie "
      "analiza sus datos."),
    P("En las entrevistas a clientes de octubre de 2026 se repetía una frase: «Bruma está bien, pero no es la más barata ni la mejor». El EBITDA del grupo cerró 2026 por debajo de una cuarta "
      "parte del plan, y el representante de Cierzo Capital en el consejo, Íñigo Salas, pidió «una estrategia, no otra lista de precios»."),
    P("<b>El piloto.</b> No todo fueron malas noticias. En septiembre de 2026 el director de operaciones, Sergio Lanuza, convenció a Lucía para "
      "probar una idea en seis cafeterías de los distritos de oficinas de Madrid y Zaragoza: Bruma Desk. Los socios pagan 39 euros al mes por "
      "café de filtro ilimitado, un sitio garantizado con enchufe, wifi fiable y cabinas telefónicas que se reservan, todo gestionado desde una "
      "nueva sección de la app. En esas cafeterías desaparecieron el servicio en mesa y el brunch, y una reforma de 60.000 euros por local añadió "
      "cabinas, enchufes y paneles acústicos. Sergio construyó la primera versión de la función de reservas en dos semanas con un desarrollador "
      "externo y cambió dos veces el precio antes de fijarlo en 39 euros. A los tres meses, las seis cafeterías tenían una media de 160 socios "
      "de pago cada una, y el 70 % de ellos no había comprado nunca en Bruma (Anexo 2)."),
    H("4. La decisión"),
    P("<b>Opción A, Bruma Express</b>, propuesta por la directora financiera, Carmen Royo: bajar un 20 % el ticket medio para pelear en precio "
      "con las cadenas de panadería, con autoservicio, una carta más corta y sin servicio en mesa, y recuperar el margen con volumen."),
    P("<b>Opción B, Bruma Origen</b>, propuesta por el director de producto, Álvaro Pueyo: subir de gama con café de origen único, una reforma de 90.000 euros por local y precios un 15 % más altos, para competir con los tostadores de "
      "especialidad. Prevé un coste de ventas del 33 % de los ingresos, 25.000 euros más de personal por cafetería y un 10 % menos de tickets."),
    P("<b>Opción C, Bruma Desk</b>, propuesta por Sergio Lanuza: extender el piloto a las 40 cafeterías de distritos de oficinas y vender "
      "suscripciones corporativas a empresas con trabajo híbrido. Las otras 80 cafeterías seguirían como están."),
    P("<b>La oferta de Moncayo.</b> Pilar Cebrián, de 66 años, dueña de Tostadores Moncayo, quiere jubilarse y ha ofrecido a Bruma el 100 % "
      "del tostador por 4,8 millones de euros. Moncayo tuesta 528 toneladas al año (228 para Bruma y 300 para otras cafeterías y hoteles) en una "
      "planta con capacidad para 700. El equipo de Sergio calcula que, si Bruma tostara allí todo su café, el coste completo sería de 11,20 euros "
      "el kilo frente a los 13,50 que paga hoy, y que Moncayo gana un EBITDA de 1,10 euros por cada kilo vendido a terceros; pero el 40 % de esos "
      "clientes, entre ellos cafeterías rivales, probablemente se iría si Bruma fuera la dueña. Mientras tanto, el tostador valenciano ha "
      "ofrecido un contrato de tres años por todo el café de Bruma a un precio fijo de 12,60 euros el kilo."),
    P("<b>Portugal y el supermercado.</b> Íñigo Salas propone abrir doce cafeterías en Lisboa y Oporto en 2027 y 2028, a unos 200.000 euros cada "
      "una, donde los alquileres prime son un 25 % más bajos que en Madrid. Álvaro Pueyo "
      "preferiría lanzar «Bruma en casa», la mezcla de la casa en grano y en cápsulas para supermercados. Bruma tiene 3 millones de euros de caja "
      "y su banco le prestaría 4 millones más; el fondo no pondrá más capital."),
    P("El consejo se reúne en Zaragoza el 17 de diciembre de 2026. Ramón Ibars defiende la opción B: «nacimos para "
      "servir buen café, no para ser una biblioteca». Carmen Royo responde que solo el volumen paga el alquiler. A Íñigo Salas le da igual qué "
      "opción gane mientras dé a Bruma «algo que nadie pueda copiar en un año» y los números que lo demuestren, y quiere Portugal sobre la mesa. "
      "Sergio Lanuza cree que las seis cafeterías Desk son la mejor noticia en dos años, pero admite que tres meses es poco tiempo. Lucía Arnedo "
      "tiene que presentar una propuesta en tres partes:"),
    "<ol><li>Una estrategia competitiva para 2027–2029: qué posición ocupará Bruma frente a las cadenas de panadería, los tostadores de "
    "especialidad y las cadenas internacionales, qué pasa con Bruma Desk y con las cafeterías fuera de los distritos de oficinas, y por qué esa "
    "posición va a durar.</li>"
    "<li>Un plan de crecimiento e inversión: cuáles de las propuestas (reformas Desk, comprar Moncayo o firmar el contrato de suministro, "
    "Portugal, Bruma en casa) financiará Bruma con los 7 millones de euros disponibles, y en qué orden.</li>"
    "<li>Los números y el control: el EBITDA que puede alcanzar el grupo en 2029, las hipótesis que lo sostienen y los indicadores con los que "
    "el consejo sabrá, trimestre a trimestre, si el plan funciona.</li></ol>",
    P("Lucía sabe que los 16 millones de euros del plan anterior ya no son creíbles y que el fondo la juzgará por los dos próximos años. Sabe "
      "también que una tercera subida de precios, u otro recorte en los turnos, solo empujaría a Bruma más hacia el medio."),
]

EXHIBITS = [
    dict(title="Anexo 1. La cafetería media de Bruma y el grupo: real 2024, plan 2026 y real 2026",
         html=T([
             ["Cafeterías (media abierta en el año)", "104", "125", "120"],
             ["Tickets por cafetería al día", "400", "400", "350"],
             ["Ticket medio (€)", "4,50", "5,00", "4,80"],
             ["Días de apertura al año", "350", "350", "350"],
             ["Ingresos por cafetería (miles de €)", "630", "700", "588"],
             ["Coste de ventas (% de los ingresos)", "27%", "28%", "31%"],
             ["Personal por cafetería (miles de €)", "185", "195", "190"],
             ["Alquiler por cafetería (miles de €)", "80", "84", "88"],
             ["Otros costes de la cafetería (miles de €)", "46", "47", "48"],
             ["Costes centrales del grupo (M€)", "5,5", "6,0", "6,0"],
             ["Precio del café con leche (€)", "2,60", "2,90", "2,80"],
             ["Espera media en hora punta (minutos)", "4", "4", "7"],
             ["Net Promoter Score", "+38", "+40", "+21"],
             ["Rotación de la plantilla en el año", "28%", "25%", "46%"],
             ["Tickets identificados con la app de Bruma", "18%", "30%", "22%"],
             ["Plataformas de reparto (% de los ingresos)", "6%", "8%", "9%"],
             ["Café tostado comprado (toneladas)", "360", "440", "380"],
             ["Precio medio del café tostado (€ el kilo)", "9,80", "10,50", "13,50"],
         ], ["", "Real 2024", "Plan 2026", "Real 2026"], num=(1, 2, 3)) +
         P("EBITDA de la cafetería = ingresos − coste de ventas − personal − alquiler − otros costes. EBITDA del grupo = cafeterías × EBITDA de "
           "la cafetería − costes centrales. Con la distribución y los equipos actuales, una cafetería puede atender como máximo unos 440 tickets "
           "al día.")),
    dict(title="Anexo 2. Cómo valoran los clientes las ofertas, y el piloto Bruma Desk",
         html=P("<b>Encuesta a 1.200 clientes de cafeterías, octubre de 2026</b> (1 = muy bajo, 5 = muy alto).") + T([
             ["Nivel de precio (5 = el más caro)", "1", "3", "4", "5", "3"],
             ["Calidad del café", "2", "3", "5", "3", "3"],
             ["Oferta de comida", "4", "4", "2", "4", "2"],
             ["Rapidez del servicio", "5", "3", "2", "3", "3"],
             ["Servicio en mesa", "1", "3", "2", "1", "1"],
             ["Comodidad para quedarse", "1", "3", "2", "3", "5"],
             ["Espacio para trabajar: enchufes, wifi, silencio", "1", "2", "1", "2", "5"],
             ["Cabinas telefónicas y reserva de sitio", "1", "1", "1", "1", "5"],
         ], ["Factor", "Cadenas de panadería-cafetería", "Bruma hoy", "Tostadores de especialidad", "Cadenas internacionales",
             "Bruma Desk (piloto)"], num=(1, 2, 3, 4, 5)) +
         P("<b>Piloto Bruma Desk</b>: seis cafeterías de distritos de oficinas, de septiembre a noviembre de 2026, cifras por cafetería, "
           "anualizadas.") + T([
             ["Socios de pago por cafetería (media a finales de noviembre)", "160"],
             ["Cuota (€ al mes)", "39"],
             ["Visitas por socio al mes", "14"],
             ["Coste del café de filtro ilimitado por visita (€)", "0,40"],
             ["Comida y bebida adicional comprada por visita (€; coste de ventas del 31%)", "2,50"],
             ["Tickets de clientes de paso perdidos porque los socios ocupan las mesas", "−5%"],
             ["Socios que se dieron de baja en noviembre (bajas mensuales)", "6%"],
             ["Reforma por cafetería: cabinas, enchufes, paneles acústicos (€)", "60.000"],
         ], ["Dato del piloto", "Valor"], num=(1,))),
    dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, noviembre de 2026)",
         html=T([
             ["Álvaro Pueyo, director de producto", "Al lado de cada una de nuestras mejores cafeterías abre un tostador de especialidad. Hacen "
              "mejor café que nosotros, y los clientes lo saben."],
             ["Encargada de turno, Valencia, cuatro años en Bruma", "Con una persona menos dejamos de servir mesas. Los nuevos se van antes de "
              "aprender a usar la máquina."],
             ["Encargado de una cafetería piloto Desk, Madrid", "Las mañanas están llenas de portátiles y la cola para llevar de las ocho es más "
              "corta. Algunos clientes de siempre se quejan de que no encuentran mesa."],
             ["Socio de Bruma Desk, consultor", "Pago 39 euros en lugar de 180 por un puesto de coworking. Vengo tres o cuatro días a la semana y "
              "como aquí."],
         ], ["Quién", "Qué dijo"])),
]


# ================================================================== las preguntas
Q1 = dict(
    pts=1.25, topic="Cinco fuerzas, estrategias genéricas y barreras de entrada",
    stem="Teniendo en cuenta el entorno competitivo en el que opera Bruma Café, en el año 2026: <b>1.1</b> Para evaluar la situación "
         "competitiva del sector de las cafeterías en las ciudades españolas, identifica el modelo más adecuado de los vistos en el curso, "
         "explícalo y aplícalo, concluyendo sobre el atractivo del sector para una cadena de precio medio como Bruma (35%). <b>1.2</b> "
         "Identifica la estrategia competitiva que siguió Bruma en sus inicios y la que sigue en 2026, con las estrategias genéricas de Porter y "
         "el reloj estratégico de Bowman, y apóyalo con evidencias del caso (35%). <b>1.3</b> Define qué barreras de entrada protegen el negocio "
         "de Bruma y cómo podría elevarlas (30%).",
    answer=H("Estructura") +
    P("Tres partes, con pesos 35/35/30: las cinco fuerzas de Porter con una conclusión sobre el atractivo; la estrategia genérica en el "
      "origen y en 2026, situada en el reloj de Bowman; las barreras y cómo elevarlas.") +
    H("1.1 El modelo: las cinco fuerzas de Porter") +
    P("Las cinco fuerzas explican el beneficio que permite un sector a largo plazo: cuanto más fuertes son, menos queda para las empresas. El "
      "sector es el de las <b>cafeterías del centro de las ciudades españolas</b>.") +
    WORK(STEP("Cómo se movieron los costes y los clientes", "Anexo 1, 2024 frente a 2026.",
              calc=["café tostado: 13,50 / 9,80 − 1 = 38%",
                    "alquiler por cafetería: 88 / 80 − 1 = 10%",
                    "tickets por cafetería: 350 / 400 − 1 = −12,5%"],
              r="Los proveedores subieron precios mientras los clientes se iban.")) +
    UL([
        "<b>Rivalidad: alta.</b> Cuatro grupos pelean por las mismas calles, las cadenas de panadería sumaron 600 locales, las ofertas se "
        "parecen y los precios se ven en las apps. El gasto está estancado en volumen: lo que gana una cafetería lo pierde otra.",
        "<b>Amenaza de entrada: media.</b> El dinero no es la barrera (unos 150.000 € y pocos meses por local); la barrera es la ubicación, "
        "porque tres operadores pujan por cada esquina prime.",
        "<b>Sustitutivos: alta para el café, baja para el sitio.</b> Cápsulas por menos de 0,50 €, cafeteras en la oficina y café en lata se "
        "llevan las visitas de «solo café»; ninguno ofrece un asiento.",
        "<b>Poder de los clientes: medio-alto.</b> Cada cliente compra poco, pero cambia sin coste: los tickets cayeron un 12,5% tras dos "
        "subidas de precio y el NPS bajó de +38 a +21.",
        "<b>Poder de los proveedores: alto.</b> Dos tostadores repercutieron una subida del 38%, los caseros un 10%, y faltan baristas.",
    ]) +
    RECO("Atractivo bajo o medio para una cadena de precio medio: la rivalidad, los sustitutivos y los proveedores la aprietan por tres lados, "
         "y el mercado está en madurez (volumen estancado). Las fuerzas aprietan menos a quien ofrece lo que las cápsulas y las panaderías no "
         "ofrecen: un sitio donde quedarse.") +
    H("1.2 Estrategia competitiva: de híbrida a atrapada en medio") +
    UL([
        "<b>En el origen: diferenciación a precio medio</b>, cerca de la posición híbrida (3) del reloj de Bowman: buen café, comida fresca, "
        "servicio en mesa y un sitio agradable, a un precio entre el bar y las cadenas internacionales. Funcionó: margen por cafetería de casi el "
        "24% en 2024 y crecimiento por el boca a boca.",
        "<b>En 2026: atrapada en medio.</b> No es líder en costes (su café con leche cuesta un 75% más que en las panaderías, rapidez 3 frente a "
        "5) ni está diferenciada (calidad del café 3 frente a 5 de los tostadores). Su curva de valor está en 3 en casi todo: «no es la más "
        "barata ni la mejor».",
        "<b>En el reloj se desliza hacia las posiciones de fracaso (6 a 8)</b>: más precio y menos valor percibido (espera de 4 a 7 minutos, NPS "
        "de +38 a +21).",
    ]) +
    WORK(STEP("Precio frente a valor", "El café con leche y el ticket medio, 2026.",
              calc=["frente a panaderías: 2,80 / 1,60 − 1 = 75%",
                    "frente a tostadores: 2,80 / 3,60 − 1 = −22%",
                    "ticket medio: 4,80 / 4,50 − 1 = 6,7%"])) +
    RECO("El problema de Bruma no es su nivel de precios sino la falta de posición: en 2026 cobra más por menos.") +
    H("1.3 Barreras de entrada y cómo elevarlas") +
    UL([
        "<b>Las que tiene</b>: 120 buenas ubicaciones, muchas firmadas antes de la subida de alquileres; una marca con clientes fieles (85.000 "
        "usuarios de la app); dos obradores que dan escala en comida fresca; una larga relación con Moncayo y su mezcla de la casa.",
        "<b>Por qué son débiles</b>: un local cuesta 150.000 €, el saber hacer se puede contratar y la marca ha perdido significado (NPS +21).",
        "<b>Cómo elevarlas</b>: un efecto red con Bruma Desk (una sola suscripción para 40 ubicaciones céntricas), los datos de clientes de la "
        "app, equipos formados que los rivales no pueden contratar de un día para otro y contratos largos en las mejores esquinas.",
    ]) +
    RECO("La ubicación y una red de socios son las barreras que vale la pena construir; el precio y el producto se copian en meses."),
)

Q2 = dict(
    pts=1.25, topic="PESTEL y DAFO",
    stem="Teniendo en cuenta el entorno en el que opera Bruma: <b>2.1</b> Aplica el modelo PESTEL al mercado de cafeterías de las ciudades "
         "españolas e identifica qué factores han cambiado más desde que se aprobó el plan 2024–2026 (50%). <b>2.2</b> Elabora un diagnóstico "
         "DAFO de Bruma a finales de 2026 y deduce de él dos opciones estratégicas, una ofensiva y una defensiva (50%).",
    answer=H("Estructura") +
    P("Una tabla PESTEL con el sentido de cada factor para Bruma; después un DAFO cuyas fortalezas y debilidades son internas y cuyas "
      "oportunidades y amenazas salen del PESTEL y de las cinco fuerzas; por último, las opciones que salen de cruzarlos.") +
    H("2.1 PESTEL") +
    P("El PESTEL analiza el macroentorno en seis grupos de factores. Solo cuentan los factores que afectan a Bruma, cada uno con su sentido.") +
    T([
        ["Político", "Decisiones del Gobierno sobre el salario mínimo; pocos factores políticos más en el caso", "Negativo, pequeño"],
        ["Económico", "El arábica verde casi se duplicó (café tostado de 9,80 a 13,50 € el kilo); alquileres +10%; salario mínimo más alto; "
         "clientes más sensibles al precio", "Muy negativo"],
        ["Social", "Trabajo híbrido: miles trabajan «desde donde sea»; los menores de 35 quieren café de especialidad; consumo estancado en "
         "volumen", "Mixto: amenaza y oportunidad"],
        ["Tecnológico", "Plataformas de reparto (9% de los ingresos, 30% de comisión); apps de fidelización y de reserva", "Mixto"],
        ["Ecológico", "Dos malas cosechas en Brasil y Vietnam; la presión sobre los vasos de un solo uso", "Negativo, creciente"],
        ["Legal", "Ley de residuos de 2022: aceptar el vaso del cliente y cobrar los de un solo uso; normas laborales sobre turnos",
         "Negativo, pequeño"],
    ], ["Factor", "Evidencia del caso", "Efecto en Bruma"]) +
    UL([
        "<b>Lo que más ha cambiado desde 2024</b>: el bloque económico (café, alquileres, salarios), que el plan no previó, y el bloque social "
        "(trabajo híbrido), que el plan ignoró pero que está detrás de la única buena noticia de 2026, Bruma Desk.",
    ]) +
    RECO("El entorno se ha vuelto contra una cafetería de precio medio que vende café, y a favor de una que vende un sitio donde trabajar.") +
    H("2.2 DAFO") +
    T([
        ["Interno", "120 ubicaciones céntricas, 40 en distritos de oficinas; dos obradores; una marca conocida y 85.000 usuarios de la app; un "
         "piloto que funciona (160 socios por cafetería)",
         "Sin posición («ni la más barata ni la mejor»); rotación del 46%; servicio lento (7 minutos); 22% de tickets identificados y datos "
         "sin usar; EBITDA del grupo de 3,6 M€"],
        ["Externo", "Trabajadores híbridos sin oficina; suscripciones corporativas; datos de clientes; un tostador en venta; Portugal con "
         "alquileres más bajos",
         "Panaderías en precio, tostadores en calidad; precio del café; alquileres; cápsulas; rivales que copian la reserva de sitio"],
    ], ["", "Positivo: fortalezas y oportunidades", "Negativo: debilidades y amenazas"]) +
    UL([
        "<b>Opción ofensiva (fortalezas y oportunidades)</b>: usar las 40 ubicaciones de oficinas y la app para convertir Bruma Desk en una "
        "red de socios para trabajadores híbridos, vendida a particulares y a empresas.",
        "<b>Opción defensiva (debilidades y amenazas)</b>: arreglar el servicio y la plantilla en las otras 80 cafeterías (refuerzo en hora "
        "punta, carta más corta, sin subir precios) y fijar el precio del café con un contrato largo, para que el golpe de costes deje de "
        "comerse el margen.",
    ]) +
    RECO("Las dos opciones son compatibles y forman el núcleo del plan de la P8: atacar donde Bruma puede ser la mejor y defender el resto."),
)

Q3 = dict(
    pts=1.25, topic="Economía de la cafetería, punto muerto y opciones A y B en números",
    stem="Con las cifras del Anexo 1 y las opciones descritas en el caso: <b>3.1</b> Calcula el EBITDA de la cafetería media y del grupo en "
         "2024, en el plan 2026 y en 2026, y explica la caída por sus causas (40%). <b>3.2</b> Calcula cuántos tickets al día necesita una "
         "cafetería para alcanzar el punto muerto en 2026, con y sin su parte de los costes centrales, y su margen de seguridad (20%). "
         "<b>3.3</b> Evalúa en números las opciones A y B: cuántos tickets al día necesita la opción A para mantener el EBITDA actual de la "
         "cafetería y qué EBITDA por cafetería daría la opción B. ¿Son viables? (40%).",
    answer=H("Estructura") +
    P("Una pequeña cuenta de resultados por cafetería para las tres columnas, la cifra del grupo y un puente de la caída; después el punto "
      "muerto; después cada opción frente al EBITDA actual de 79,7 mil € por cafetería.") +
    H("3.1 EBITDA de la cafetería y del grupo") +
    WORK(
        STEP("EBITDA de la cafetería", "Ingresos menos coste de ventas menos los costes fijos de una cafetería (personal, alquiler, otros).",
             f="EBITDA de la cafetería = ingresos − coste de ventas − costes fijos",
             calc=["2024: 630,0 − 630,0 × 27% − 311,0 = 148,9 mil €",
                   "plan: 700,0 − 700,0 × 28% − 326,0 = 178,0 mil €",
                   "2026: 588,0 − 588,0 × 31% − 326,0 = 79,7 mil €",
                   "margen 2026: 79,7 / 588 = 13,6%"]),
        STEP("EBITDA del grupo", "Cafeterías por EBITDA de la cafetería, menos los costes centrales.",
             calc=["2024: 104 × 148,9 − 5.500 = 9.986 mil €",
                   "plan: 125 × 178,0 − 6.000 = 16.250 mil €",
                   "2026: 120 × 79,7 − 6.000 = 3.564 mil €",
                   "frente al plan: 3.564 / 16.250 = 22%"]),
        STEP("Puente por cafetería, de 2024 a 2026", "Los ingresos perdidos solo cuestan su contribución (73% en 2024).",
             calc=["caída: 148,9 − 79,7 = 69,2 mil €",
                   "menos ingresos: (588 − 630) × 73% = −30,7 mil €",
                   "coste de ventas: −4% × 588 = −23,5 mil €",
                   "costes fijos: 311 − 326 = −15,0 mil €",
                   "comprobación: 148,9 − 30,7 − 23,5 − 15,0 = 79,7 mil €"],
             r="El volumen explica el 44% de la caída, el coste del café y la comida el 34% y los costes fijos el 22%."),
    ) +
    RECO("Las subidas de precio no compensaron los clientes perdidos: el volumen es la causa principal, y es la que la dirección puede mover.") +
    H("3.2 Punto muerto y margen de seguridad") +
    WORK(
        STEP("Punto muerto de la cafetería", "Costes fijos entre la contribución por ticket, y después por día.",
             f="punto muerto = costes fijos ÷ (ticket × (1 − % de coste de ventas))",
             calc=["contribución: 4,80 × (1 − 0,31) = 3,312 €",
                   "tickets al año: 326.000 / 3,312 = 98.430",
                   "por día: 98.430 / 350 = 281",
                   "margen de seguridad: (350 − 281) / 350 = 20%"]),
        STEP("Con su parte de los costes centrales", "Cada cafetería soporta 6.000 ÷ 120 = 50 mil € de sede.",
             calc=["tickets al año: (326.000 + 50.000) / 3,312 = 113.527",
                   "por día: 113.527 / 350 = 324",
                   "margen de seguridad: (350 − 324) / 350 = 7%"]),
    ) +
    RECO("Contando la sede, el grupo está solo un 7% por encima del punto muerto.") +
    H("3.3 Opciones A y B") +
    WORK(
        STEP("Opción A: tickets necesarios", "El ticket baja un 20%, pero lo que lleva cuesta lo mismo.",
             calc=["nuevo ticket: 4,80 × 0,8 = 3,84 €",
                   "contribución: 3,84 − 0,31 × 4,80 = 2,352 €",
                   "mantener EBITDA: (326.000 + 79.700) / 2,352 = 172.491",
                   "por día: 172.491 / 350 = 493",
                   "frente a hoy: 493 / 350 − 1 = 41%"],
             r="493 tickets al día, por encima de los 440 que puede atender una cafetería."),
        STEP("Opción B: EBITDA de la cafetería", "Ticket +15%, tickets −10%, coste de ventas del 33%, personal +25 mil €.",
             calc=["ticket: 4,80 × 1,15 = 5,52 €",
                   "tickets al día: 350 × 0,9 = 315",
                   "ingresos: 315 × 5,52 × 350 = 608.580 €",
                   "contribución: 608,58 × (1 − 0,33) = 407,7 mil €",
                   "EBITDA: 407,7 − (326 + 25) = 56,7 mil €",
                   "por ticket: 5,52 × 0,67 = 3,698 €",
                   "igualar hoy: (351.000 + 79.700) / 3,698 = 116.468",
                   "por día: 116.468 / 350 = 333"],
             r="B da 56,7 mil €, 23 mil € menos que hoy, antes de la reforma de 90 mil €; solo gana si los tickets caen menos de un 5%."),
    ) +
    UL([
        "<b>A no es viable</b>: necesita un 41% más de tickets en cafeterías ya cerca de su capacidad, y las panaderías seguirían siendo más "
        "baratas (café con leche a 2,24 frente a 1,60). Bruma no tiene la base de costes más baja.",
        "<b>B es arriesgada</b>: los tostadores ya ocupan la posición de calidad (5 frente a 3); Bruma llegaría tarde, como imitadora.",
    ]) +
    RECO("Rechazar A y no reposicionar toda la cadena con B. Bruma necesita una posición en la que pueda ser la mejor (P4)."),
)

Q4 = dict(
    pts=1.25, topic="Océano azul: lienzo estratégico, ERRC y recuperación de Bruma Desk",
    stem="Bruma Desk se presenta al consejo como una salida de la guerra de precios: <b>4.1</b> Explica el modelo de estrategia de océano "
         "azul y dibuja el lienzo estratégico del mercado con los datos del Anexo 2 (30%). <b>4.2</b> Construye la matriz ERRC de Bruma Desk y "
         "valora si es un océano azul o solo un segmento nuevo (30%). <b>4.3</b> Con los datos del piloto, calcula la contribución adicional "
         "neta por cafetería, el plazo de recuperación de la reforma y las dos cifras si solo se queda la mitad de los socios (40%).",
    answer=H("Estructura") +
    P("El modelo en pocas líneas, el lienzo dibujado y leído, la matriz ERRC con las pruebas de un buen océano azul, y la economía del piloto "
      "con un caso prudente.") +
    H("4.1 El modelo y el lienzo estratégico") +
    P("Una estrategia de océano azul crea un espacio de mercado sin competencia en lugar de pelear con los rivales en los factores en los que "
      "ya compite el sector. Busca a la vez diferenciación y bajo coste (innovación en valor): elimina lo que el cliente no valora y crea lo "
      "que nadie ofrece. El lienzo estratégico pone los factores de competencia en el eje horizontal y el nivel de oferta en el vertical: cada "
      "competidor es una curva de valor.") +
    FIG(fig_canvas(), "Lienzo estratégico a partir del Anexo 2 (las cadenas internacionales, no dibujadas, siguen una curva parecida a la de "
                      "Bruma con un precio más alto).") +
    UL([
        "Las panaderías ganan en precio y rapidez, los tostadores en calidad del café; Bruma hoy está en 3 en casi todo y no lidera nada.",
        "Bruma Desk se separa en los tres factores de la derecha, donde todos los rivales puntúan 1 o 2.",
    ]) +
    H("4.2 Matriz ERRC y veredicto") +
    T([["Servicio en mesa; la carta de brunch", "Oferta de comida (de 4 a 2); el foco en la rotación para llevar",
        "Comodidad para quedarse (de 3 a 5); espacio para trabajar (de 2 a 5)", "Cabinas y reserva de sitio en la app; una cuota mensual en "
        "lugar de pagar por taza"]], ["Eliminar", "Reducir", "Incrementar", "Crear"]) +
    UL([
        "<b>Foco y divergencia</b>: invierte en tres factores y recorta dos; su curva no se parece a la de ningún rival.",
        "<b>Demanda nueva</b>: el 70% de los socios nunca había comprado en Bruma; compite con un puesto de coworking de 180 €, no con un café "
        "de 1,60 €.",
        "<b>Un lema claro</b>: «tu oficina a la vuelta de la esquina por 39 euros al mes».",
        "<b>Límites</b>: una cadena internacional ya cobra por reservar sitio y los coworkings podrían reaccionar. Lo difícil de copiar son 40 "
        "ubicaciones céntricas con una sola suscripción.",
    ]) +
    RECO("Un océano azul dentro de un segmento (40 de 120 cafeterías), no para toda la cadena.") +
    H("4.3 Economía del piloto por cafetería") +
    WORK(
        STEP("Ingresos y costes de los socios", "Una cuota fija; cada visita cuesta el café de filtro y trae comida adicional.",
             calc=["cuotas: 160 × 39 × 12 = 74.880 €",
                   "visitas al año: 160 × 14 × 12 = 26.880",
                   "café de filtro: 26.880 × 0,40 = 10.752 €",
                   "margen de comida: 26.880 × 2,50 × (1 − 0,31) = 46.368 €"]),
        STEP("Tickets de paso perdidos", "El 5% de los tickets de paso, cada uno con 3,312 € de contribución.",
             calc=["tickets perdidos: 350 × 5% × 350 = 6.125",
                   "contribución perdida: 6.125 × 3,312 = 20.286 €"]),
        STEP("Contribución neta y recuperación", "Lo que aportan los socios menos lo que cuestan; la reforma entre esa cifra.",
             calc=["neto: 74.880 − 10.752 + 46.368 − 20.286 = 90.210 €",
                   "recuperación: 60.000 / 90.210 = 0,67 años",
                   "en meses: 0,67 × 12 = 8"]),
        STEP("Caso prudente: 80 socios", "El mismo método con la mitad de los socios; la pérdida de tickets de paso se mantiene.",
             calc=["cuotas: 80 × 39 × 12 = 37.440 €",
                   "café de filtro: 80 × 14 × 12 × 0,40 = 5.376 €",
                   "margen de comida: 80 × 14 × 12 × 2,50 × 0,69 = 23.184 €",
                   "neto: 37.440 − 5.376 + 23.184 − 20.286 = 34.962 €",
                   "recuperación: 60.000 / 34.962 = 1,7 años"]),
    ) +
    RECO("90 mil € al año por cafetería y recuperación en 8 meses; incluso con la mitad de los socios se recupera en 1,7 años. Hay que "
         "extenderlo por fases, porque tres meses en seis cafeterías elegidas pueden exagerar la demanda (6% de bajas al mes)."),
)

Q5 = dict(
    pts=1.25, topic="VRIO, cadena de valor y talento",
    stem="Mirando dentro de la empresa: <b>5.1</b> Describe la cadena de valor de Bruma e identifica las actividades en las que crea valor y "
         "aquellas en las que lo está perdiendo (35%). <b>5.2</b> Aplica el modelo VRIO a los principales recursos y capacidades de Bruma y "
         "concluye si tiene una ventaja competitiva sostenible (35%). <b>5.3</b> Los recortes de personal de 2025 elevaron la rotación al 46%. "
         "Estima el coste de esa rotación, compáralo con lo que ahorró el recorte y propón tres medidas de gestión de personas (30%).",
    answer=H("Estructura") +
    P("La cadena de valor de Porter actividad por actividad, una tabla VRIO con un veredicto por recurso, y después los números de la "
      "rotación y tres medidas.") +
    H("5.1 Cadena de valor") +
    P("La cadena de valor divide la empresa en actividades primarias (logística de entrada, operaciones, logística de salida, marketing y "
      "ventas, servicio) y de apoyo (infraestructura, personas, tecnología, aprovisionamiento) para ver dónde se crean el valor y el coste.") +
    UL([
        "<b>Crea valor</b>: la logística de entrada y los dos obradores (comida fresca en cada cafetería antes de las siete); la elección de "
        "ubicaciones (esquinas céntricas); la mezcla de la casa con Moncayo.",
        "<b>Pierde valor</b>: las operaciones en la cafetería (una persona menos, 7 minutos de espera, sin servicio en mesa); el servicio (NPS "
        "+21); la gestión de personas (46% de rotación, formación reducida a tres días); la tecnología (una app que identifica el 22% de los "
        "tickets y que nadie analiza); el aprovisionamiento (dos tostadores que repercutieron una subida del 38%, sin contrato largo).",
        "<b>Marketing y ventas</b>: el boca a boca funcionó mientras la experiencia era buena; el reparto aporta volumen pero cuesta un 30% de "
        "comisión.",
    ]) +
    RECO("El valor de Bruma se creaba en la cafetería, con su gente; los recortes de 2025 golpearon justo las actividades que la diferenciaban.") +
    H("5.2 VRIO") +
    T([
        ["120 ubicaciones céntricas, 40 en distritos de oficinas", "Sí", "Sí", "En parte: las mejores esquinas ya están ocupadas", "Sí",
         "Ventaja temporal"],
        ["Obradores centrales", "Sí", "No: las panaderías tienen más", "No", "Sí", "Paridad"],
        ["Mezcla de la casa con Moncayo", "Sí", "No", "No: los tostadores lo hacen mejor", "En parte", "Paridad"],
        ["Equipos formados y cultura de servicio", "Sí", "Lo era", "Sí, si se conservan", "No: 46% de rotación", "Ventaja perdida"],
        ["App con 85.000 usuarios y el sistema de reservas Desk", "Sí", "Sí", "En parte", "No: datos sin usar", "Ventaja sin explotar"],
        ["Una red de cafeterías de oficinas con una sola suscripción", "Sí", "Sí", "Sí, en un año", "En construcción",
         "Posible ventaja duradera"],
    ], ["Recurso o capacidad", "Valioso", "Raro", "Difícil de imitar", "Organizado", "Resultado"]) +
    RECO("Hoy no hay ventaja sostenible: las ubicaciones dan una temporal, y las personas y los datos están mal organizados. La red Desk, si "
         "Bruma se organiza en torno a ella, es la única candidata a una ventaja duradera.") +
    H("5.3 El coste de la rotación") +
    WORK(
        STEP("Bajas y su coste", "Unas 12 personas por cafetería; 2.400 € para sustituir y formar a cada una.",
             calc=["plantilla: 120 × 12 = 1.440",
                   "bajas al 46%: 1.440 × 46% = 662",
                   "coste: 662 × 2.400 = 1.588.800 €",
                   "al 28%: 1.440 × 28% × 2.400 = 967.680 €",
                   "coste adicional: 1.588.800 − 967.680 = 621.120 €"]),
        STEP("Lo que ahorró el recorte", "Coste de personal por cafetería frente al plan.",
             calc=["ahorro: (195 − 190) × 120 = 600 mil €"],
             r="El recorte ahorró 600 mil € y solo la rotación costó 621 mil € más, sin contar los tickets perdidos por el servicio lento."),
    ) +
    UL([
        "<b>Reforzar las horas punta</b>: una persona más en hora punta allí donde la espera supere los cinco minutos.",
        "<b>Recuperar la escuela Bruma</b>: el curso de dos semanas y una carrera profesional (barista, encargado de turno, encargado) con "
        "escalones salariales.",
        "<b>Medir y premiar la permanencia</b>: rotación y NPS en el bonus de los encargados, entrevistas de salida, más contratos a jornada "
        "completa.",
    ]) +
    RECO("Tratar a los equipos como la capacidad que son: recortarlos no ahorró nada y costó el servicio."),
)

Q6 = dict(
    pts=1.25, topic="Modelos de negocio digital del MIT CISR y Lean Startup",
    stem="Basándote en los modelos de digitalización vistos en el curso y en la situación de Bruma a finales de 2026: <b>6.1</b> Explica el "
         "marco de modelos de negocio digital del MIT CISR y sus cuatro modelos (20%). <b>6.2</b> Diagnostica la posición actual de Bruma en "
         "las dos dimensiones del modelo, con evidencias, e indica adónde podría llevarla Bruma Desk (40%). <b>6.3</b> Valora si el piloto "
         "Bruma Desk se hizo como un experimento Lean Startup y diseña el siguiente ciclo crear-medir-aprender, con sus métricas y su regla de "
         "decisión (40%).",
    answer=H("Estructura") +
    P("La matriz y sus cuatro modelos; Bruma situada en cada eje con números; después el piloto leído con Lean Startup y el siguiente ciclo.") +
    H("6.1 El marco del MIT CISR") +
    P("Dos dimensiones: el <b>conocimiento del cliente final</b> (parcial o completo) y el <b>diseño del negocio</b> (una cadena de valor que "
      "la empresa controla o un ecosistema que coordina). Cuatro modelos:") +
    UL([
        "<b>Proveedor</b> (cadena de valor, conocimiento parcial): vende a través de otros y compite en coste.",
        "<b>Omnicanal</b> (cadena de valor, conocimiento completo): es dueño de la relación con el cliente en canales físicos y digitales.",
        "<b>Productor modular</b> (ecosistema, conocimiento parcial): un producto que encaja en muchos ecosistemas.",
        "<b>Impulsor del ecosistema</b> (ecosistema, conocimiento completo): el destino para una necesidad del cliente, que selecciona a "
        "terceros.",
    ]) +
    H("6.2 Diagnóstico: una cadena de valor con conocimiento parcial") +
    WORK(
        STEP("Cuánto sabe Bruma", "Tickets identificados con la app.",
             calc=["tickets al año: 120 × 350 × 350 = 14.700.000",
                   "identificados: 14.700.000 × 22% = 3.234.000"]),
        STEP("Lo que cuesta el reparto", "Ingresos vendidos a través de las plataformas y comisión pagada.",
             calc=["ingresos de reparto: 70.560 × 9% = 6.350 mil €",
                   "comisión: 6.350 × 30% = 1.905 mil €"]),
    ) +
    UL([
        "<b>Diseño del negocio: cadena de valor.</b> Bruma controla sus cafeterías, obradores y suministro; no coordina socios.",
        "<b>Conocimiento del cliente: parcial.</b> El 78% de los tickets son anónimos, los datos no se analizan y, en el reparto, la "
        "plataforma es dueña del cliente y se queda 1,9 M€ al año.",
        "Bruma está entre <b>Proveedor</b> (en el reparto) y un <b>Omnicanal</b> a medio hacer.",
        "<b>Adónde la lleva Desk</b>: cada socio está identificado, reserva en la app y paga cada mes: conocimiento completo. Abierta a socios "
        "externos (empresas que compran suscripciones, salas de reuniones, proveedores de comida), podría ser un pequeño <b>Impulsor del "
        "ecosistema</b> del trabajo híbrido.",
    ]) +
    RECO("Primero un Omnicanal completo (la app en cada pago), después la plataforma Desk; el reparto sigue siendo un canal, no la relación.") +
    H("6.3 Lean Startup") +
    P("Lean Startup convierte una idea de negocio en hipótesis que se prueban con un producto mínimo viable en ciclos crear-medir-aprender, y "
      "decide con métricas accionables si perseverar o pivotar.") +
    UL([
        "<b>Lo que fue lean</b>: un producto mínimo viable en seis cafeterías, una función de reservas hecha en dos semanas, el precio cambiado "
        "dos veces (un pivote en precio).",
        "<b>Lo que no</b>: ninguna hipótesis escrita de antemano, seis cafeterías elegidas por la dirección, solo tres meses y las bajas "
        "medidas tarde.",
    ]) +
    WORK(STEP("La métrica que decide", "Contribución mensual por socio y su vida media con un 6% de bajas.",
              calc=["café: 14 × 0,40 = 5,60 €",
                    "margen de comida: 14 × 2,50 × (1 − 0,31) = 24,15 €",
                    "al mes: 39 − 5,60 + 24,15 = 57,55 €",
                    "vida media: 1 / 6% = 16,7 meses",
                    "valor por socio: 57,55 × 16,7 = 961 €"])) +
    UL([
        "<b>Siguiente ciclo (de enero a junio de 2027)</b>: 15 cafeterías más, elegidas al azar entre las 34; una hipótesis escrita, «al menos "
        "120 socios por cafetería a los seis meses con bajas iguales o inferiores al 5%»; suscripciones corporativas probadas en cinco de ellas.",
        "<b>Regla de decisión</b>: perseverar y extender a las 40 si se cumplen las dos; pivotar (precio, solo empresas, menos plazas) con 80 a "
        "120 socios; parar por debajo de 80.",
    ]) +
    RECO("Un producto mínimo viable prometedor hecho por intuición; el siguiente ciclo necesita una hipótesis, un grupo de control y una regla."),
)

Q7 = dict(
    pts=1.25, topic="Integración vertical y opciones de crecimiento de Ansoff",
    stem="Teniendo en cuenta las propuestas de crecimiento que tiene el consejo sobre la mesa: <b>7.1</b> Explica el modelo de integración "
         "vertical y sus grados, y sitúa a Bruma en el sistema de valor del café actual (30%). <b>7.2</b> Evalúa en números la compra de "
         "Tostadores Moncayo frente al contrato a precio fijo del tostador valenciano, da argumentos a favor y en contra, y haz una "
         "recomendación (40%). <b>7.3</b> Con la matriz de Ansoff, clasifica las opciones de crecimiento sobre la mesa (Bruma Desk, "
         "suscripciones corporativas, Portugal, Bruma en casa) e indica cuáles merecen prioridad con los 7 millones de euros disponibles (30%).",
    answer=H("Estructura") +
    P("El modelo y dónde está Bruma; los números de las dos opciones de suministro con una tabla de argumentos a favor y en contra; después "
      "la matriz de Ansoff y el orden de inversión.") +
    H("7.1 Integración vertical") +
    P("La integración vertical consiste en poseer etapas sucesivas del sistema de valor: hacia atrás, hacia los proveedores, o hacia "
      "delante, hacia los clientes. Sus grados van desde el mercado (comprar al contado), pasando por contratos a largo plazo y alianzas "
      "(cuasi integración), hasta la propiedad parcial o total.") +
    UL([
        "<b>Bruma hoy</b>: integrada en la comida (dos obradores) y en la venta (cafeterías propias, sin franquicias), pero compra el café "
        "tostado en el mercado a dos tostadores, sin contrato largo. El café verde es una materia prima mundial que nadie controla en la cadena.",
    ]) +
    H("7.2 Moncayo o el contrato") +
    WORK(
        STEP("Comprar Moncayo", "Bruma tuesta allí sus 380 toneladas; se queda el 60% de los clientes externos.",
             calc=["ahorro por kilo: 13,50 − 11,20 = 2,30 €",
                   "ahorro al año: 2,30 × 380.000 = 874.000 €",
                   "terceros que siguen: 300 × (1 − 40%) = 180 t",
                   "su EBITDA: 180.000 × 1,10 = 198.000 €",
                   "beneficio: 874.000 + 198.000 = 1.072.000 €",
                   "recuperación: 4.800.000 / 1.072.000 = 4,5 años"]),
        STEP("El contrato", "Todo el café a un precio fijo de 12,60 € el kilo durante tres años, sin inversión.",
             calc=["ahorro al año: (13,50 − 12,60) × 380.000 = 342.000 €"]),
        STEP("Lo que compra el dinero adicional", "La diferencia entre las dos frente al precio de Moncayo.",
             calc=["beneficio adicional: 1.072.000 − 342.000 = 730.000 €",
                   "recuperación del adicional: 4.800.000 / 730.000 = 6,6 años"]),
    ) +
    T([
        ["Ahorra 874 mil € al año en el café de Bruma", "Se lleva 4,8 de los 7 M€ disponibles, cuando las reformas Desk se recuperan en 8 meses"],
        ["Asegura el suministro y la mezcla de la casa", "No protege del café verde, la causa real de la subida"],
        ["Control de la calidad y la trazabilidad", "Los rivales dejan de comprar (40% de los terceros); un negocio nuevo que gestionar"],
    ], ["A favor de comprar Moncayo", "En contra"]) +
    RECO("Firmar el contrato a precio fijo: 342 mil € al año sin inversión y tres años de protección frente al café verde. Mantener con "
         "Moncayo un acuerdo preferente de suministro y de mezcla en lugar de comprarlo (cuasi integración).") +
    H("7.3 Ansoff") +
    T([
        ["Productos actuales", "Penetración de mercado: recuperar tickets en las 80 cafeterías", "Desarrollo de mercado: Portugal (12 "
         "cafeterías, 2,4 M€)"],
        ["Productos nuevos", "Desarrollo de producto: Bruma Desk para los clientes de oficina de hoy", "Diversificación: suscripciones "
         "corporativas para empresas; Bruma en casa en supermercados"],
    ], ["", "Mercados actuales", "Mercados nuevos"]) +
    WORK(STEP("El presupuesto", "Caja más la línea del banco, frente a todas las propuestas.",
              calc=["disponible: 3,0 + 4,0 = 7,0 M€",
                    "todas las propuestas: 2,04 + 4,8 + 2,4 = 9,24 M€"])) +
    UL([
        "<b>Primero</b>: penetración en las 80 cafeterías y Bruma Desk (34 reformas, 2,04 M€): usan lo que Bruma ya tiene y se recuperan antes.",
        "<b>Después</b>: las suscripciones corporativas, un paso relacionado que vende la misma red a empresas.",
        "<b>Más adelante</b>: Portugal, cuando el modelo vuelva a funcionar en casa (un piloto de cuatro cafeterías en 2028). Bruma en casa es "
        "una diversificación hacia un canal dominado por grandes marcas, con poca relación con la ventaja de Bruma.",
    ]) +
    RECO("Arreglar el núcleo y crecer donde el riesgo es menor; la diagonal de la matriz de Ansoff puede esperar."),
)

Q8 = dict(
    pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
    stem="Basándote en la situación descrita en el caso y en todo lo aprendido durante el curso: <b>8.1</b> ¿Cuál es tu recomendación "
         "estratégica final a Lucía Arnedo para el futuro de Bruma? Haz una propuesta cualitativa y cuantitativa del plan estratégico que la "
         "empresa debería seguir en el periodo 2027–2029 (80%). <b>8.2</b> Identifica los tres riesgos principales de tu plan y los "
         "indicadores, con sus metas, que el consejo debería seguir cada trimestre (20%).",
    answer=H("Estructura") +
    P("La recomendación en una frase; el diagnóstico que la sostiene; el plan en cuatro ejes; los números con sus hipótesis; después los "
      "riesgos y un cuadro de mando.") +
    H("8.1 Recomendación") +
    RECO("Dejar de ser un poco de todo: convertir Bruma en «el mejor sitio para quedarse», con Bruma Desk como océano azul en las 40 "
         "cafeterías de oficinas y una vuelta a la posición híbrida de 2024 en las otras 80, financiado dentro de los 7 M€ disponibles.") +
    P("<b>Diagnóstico</b>: un sector maduro y poco atractivo para una cafetería de precio medio (P1, P2); atrapada en medio y solo un 7% por "
      "encima del punto muerto (P3); A y B destruyen valor (P3); Desk es la única opción con curva de valor propia y recuperación en 8 meses "
      "(P4).") +
    UL([
        "<b>Posición</b>: Desk en las 40 cafeterías de oficinas; en las otras 80, refuerzo en hora punta, carta más corta y sin subir precios "
        "en 2027.",
        "<b>Personas</b>: vuelve la escuela Bruma, una carrera profesional y la permanencia en el bonus de los encargados (P5).",
        "<b>Digital</b>: la app en cada pago y después la plataforma Desk con suscripciones corporativas (P6).",
        "<b>Suministro y crecimiento</b>: el contrato de café a precio fijo en lugar de comprar Moncayo; Portugal como piloto de cuatro "
        "cafeterías en 2028 si se cumplen las metas (P7).",
    ]) +
    WORK(
        STEP("Desk en 40 cafeterías", "Una base prudente: 120 socios por cafetería, no los 160 del piloto.",
             calc=["cuotas: 120 × 39 × 12 = 56.160 €",
                   "café: 120 × 14 × 12 × 0,40 = 8.064 €",
                   "margen de comida: 120 × 14 × 12 × 2,50 × 0,69 = 34.776 €",
                   "neto: 56.160 − 8.064 + 34.776 − 20.286 = 62.586 €",
                   "40 cafeterías: 40 × 62,6 = 2.504 mil €"]),
        STEP("Las otras 80 cafeterías", "20 tickets al día recuperados; una persona más en hora punta (+5 mil € por cafetería).",
             calc=["por cafetería: 20 × 350 × 3,312 = 23.184 €",
                   "80 cafeterías: 80 × 23.184 = 1.854.720 €",
                   "personal adicional: 80 × 5 = 400 mil €"]),
        STEP("EBITDA del grupo en 2029", "El de hoy más Desk, tickets, personal y el contrato de café.",
             calc=["EBITDA: 3.564 + 2.504 + 1.855 − 400 + 342 = 7.865 mil €",
                   "inversión: 2.040 + 4 × 200 = 2.840 mil €"],
             r="Unos 7,9 M€ de EBITDA en 2029, más del doble que en 2026, con 2,8 M€ de inversión, muy por debajo de los 7 M€."),
    ) +
    P("<b>Fases</b>: 15 cafeterías Desk en el primer semestre de 2027, y las otras 19 solo si los socios superan los 120 por cafetería en junio.") +
    H("8.2 Riesgos e indicadores") +
    UL([
        "<b>Demanda de Desk inferior al piloto</b> (efecto novedad, 6% de bajas): con 80 socios el EBITDA sería de unos 6,8 M€; la extensión "
        "por fases limita la pérdida.",
        "<b>Imitación</b> por cadenas internacionales o coworkings: la rapidez y la red corporativa son la defensa.",
        "<b>Ejecución en las 80 cafeterías</b>: si el servicio y la plantilla no se recuperan, los tickets seguirán cayendo.",
    ]) +
    T([
        ["Financiera", "EBITDA del grupo", "3,6 M€", "≥ 5,5 M€ en 2027, unos 7,9 M€ en 2029"],
        ["Clientes", "Socios Desk por cafetería; bajas mensuales", "160 en el piloto; 6%", "≥ 120; ≤ 5%"],
        ["Clientes", "Tickets por cafetería al día, otras 80 cafeterías", "350", "≥ 370"],
        ["Procesos", "Espera en hora punta", "7 minutos", "≤ 4 minutos"],
        ["Aprendizaje", "Rotación de la plantilla; tickets identificados en la app", "46%; 22%", "≤ 30%; ≥ 50%"],
    ], ["Perspectiva", "Indicador", "2026", "Meta"]) +
    RECO("La respuesta al fondo: una cafetería se copia en un año; una red de 40 cafeterías de oficinas con una sola suscripción, y con "
         "equipos que se quedan, no."),
)


# ================================================================== el caso
BRUMA = dict(
    id="qz-n01", kind="new", order=1,
    title="Bruma Café: atrapada en medio",
    toc="Bruma Café",
    top=[6, 3, 5, 4, 7, 8],
    meta="Estrategia competitiva y crecimiento, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Cafeterías", type="Estrategia competitiva y crecimiento",
              brief="Una cadena española de 120 cafeterías está atrapada entre las panaderías baratas y los tostadores de especialidad, con el "
                    "EBITDA en una cuarta parte del plan y un piloto prometedor para trabajadores híbridos.",
              ask="¿Qué posición, qué plan de crecimiento y qué números debe llevar la consejera delegada al consejo?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Bruma Café, caso docente ficticio",
             title="Bruma Café: atrapada en medio", sub="Caso sobre estrategia competitiva y crecimiento"),
    source=SRC,
    context=CONTEXT,
    exhibits=EXHIBITS,
    questions=[Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8],
)


CASES = [BRUMA]
