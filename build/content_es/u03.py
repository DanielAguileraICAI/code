"""Unidad 3: el entorno: PESTEL, cinco fuerzas y el Diamante (módulo 2, McDonald's)."""
import math
from svg import Svg, C, text_width
import bilingual.u03 as B

N = 3
TITLE = "El entorno: PESTEL, cinco fuerzas y el Diamante"
SHORT = "Entorno externo"

INTRO = [
    'La unidad 3 lee el entorno que la empresa no controla: PESTEL y perfil estratégico, Diamante de Porter, cinco fuerzas, grupos estratégicos y tamaño de mercado.',
    'En el examen responde: qué factores externos importan, si el sector es atractivo y cómo se sitúa la empresa frente a sus rivales. Puntúa cada factor, apóyalo con una cifra del caso y cierra con la implicación.',
    "Su resultado son las oportunidades y amenazas del DAFO. El caso es McDonald's.",
]

KEYWORDS = [
    ("Entorno general", "factores macro que afectan a todas las empresas y que ninguna controla: PESTEL."),
    ("Entorno específico o competitivo", "el sector: rivales, clientes, proveedores, competidores potenciales y sustitutos."),
    ("Perfil estratégico del entorno", "cada variable clave del PESTEL puntuada de muy negativa a muy positiva; los puntos dibujan el perfil."),
    ("Cinco fuerzas de Porter", "nuevos entrantes, proveedores, clientes, sustitutos y rivalidad: juntas fijan cuánto beneficio puede obtener un sector."),
    ("Barreras de entrada", "lo que encarece la entrada: escala, capital, marca, costes de cambio, acceso a los canales, regulación."),
    ("Diamante de Porter", "cuatro determinantes que explican por qué un país o una región es competitivo en un sector."),
    ("Clúster (distrito industrial)", "empresas e instituciones de una misma actividad y un mismo lugar que se hacen unas a otras más productivas e innovadoras."),
    ("Grupo estratégico", "empresas de un sector con estrategias parecidas, separadas de otros grupos por barreras de movilidad."),
]

SM_BIG = dict(
    title="El análisis externo en la respuesta a un caso: cinco pasos",
    sm=[
        "<b>Delimita el perímetro</b>: sector, segmento y geografía (comida rápida de hamburguesas en España, no «alimentación»).",
        "<b>PESTEL</b>: los 5–6 factores que mueven los resultados de esta empresa, cada uno con signo (O o A), fuerza y evidencia.",
        "<b>Cinco fuerzas</b>: cada fuerza valorada con su causa y su tendencia; concluye sobre el atractivo del sector.",
        "<b>Tamaño y crecimiento</b>: una cifra top-down comprobada bottom-up; después TAM, SAM y SOM.",
        "<b>Por tanto</b>: factores clave de éxito y lo que debe hacer la empresa; son las O y A del DAFO.",
    ],
    rule="Cada factor necesita evidencia, un signo y un «por tanto…».",
)


def _ellipse(s, cx, cy, rx, ry, fill, stroke, sw=1.5, dash=None):
    s.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        cx, cy, rx, ry, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))


# ------------------------------------------------------------------ 3.1
def mini_environments():
    s = Svg(200, 110, "Tres anillos concéntricos: la empresa, el entorno específico que se lee con las cinco fuerzas y el entorno general que se lee con el PESTEL.")
    s.circle(62, 55, 50, tone="blue")
    s.circle(62, 55, 37, tone="orange")
    s.circle(62, 55, 23, tone="solid_dark")
    s.text(62, 58, "empresa", size=9, color="#ffffff", bold=True)
    s.line(104, 28, 132, 22, color="blue")
    s.text(135, 20, "general", size=9.5, color="blue", bold=True, anchor="start")
    s.text(135, 32, "PESTEL", size=9.5, color="blue", anchor="start")
    s.line(94, 73, 132, 78, color="orange")
    s.text(135, 76, "específico", size=9.5, color="orange", bold=True, anchor="start")
    s.text(135, 88, "cinco fuerzas", size=9.5, color="orange", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 3.2
def mini_pestel():
    s = Svg(200, 110, "Seis fichas con las letras P, E, S, T, E, L, cada una con una flecha hacia arriba si es una oportunidad o hacia abajo si es una amenaza.")
    marks = [("P", -1), ("E", 1), ("S", -1), ("T", 1), ("E", -1), ("L", 0)]
    for i, (l, d) in enumerate(marks):
        x = 8 + i * 32
        s.box(x, 18, 26, 30, l, tone="solid_blue", size=12, bold=True, rx=5, pad=2)
        if d > 0:
            s.arrow(x + 13, 82, x + 13, 58, color="green", sw=2)
        elif d < 0:
            s.arrow(x + 13, 58, x + 13, 82, color="red", sw=2)
        else:
            s.line(x + 5, 70, x + 21, 70, color="muted", sw=2)
    s.text(100, 104, "↑ oportunidad   ↓ amenaza", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 3.3
def mini_five_forces():
    s = Svg(200, 110, "Gráfico de radar con las notas de las cinco fuerzas: entrantes 3, clientes 3, sustitutos 4, rivalidad 4, proveedores 2.")
    cx, cy, R = 100, 58, 38
    axes = [("Entrantes", 3, -90), ("Clientes", 3, -18), ("Sustit.", 4, 54), ("Rivalidad", 4, 126), ("Proveed.", 2, 198)]
    for lvl in (1, 2, 3, 4, 5):
        pts = [(cx + R * lvl / 5 * math.cos(math.radians(a)), cy + R * lvl / 5 * math.sin(math.radians(a))) for _, _, a in axes]
        s.polygon(pts, fill="white", stroke=C["light"], sw=1)
    for name, v, a in axes:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line(cx, cy, cx + R * ca, cy + R * sa, color="light", sw=1)
        lx, ly = cx + (R + 8) * ca, cy + (R + 8) * sa
        anchor = "middle" if abs(ca) < 0.3 else ("start" if ca > 0 else "end")
        s.text(lx, ly + (3 if abs(sa) < 0.9 else (-1 if sa < 0 else 8)), "%s %d" % (name, v), size=9, anchor=anchor, bold=True)
    pts = [(cx + R * v / 5 * math.cos(math.radians(a)), cy + R * v / 5 * math.sin(math.radians(a))) for _, v, a in axes]
    s.polygon(pts, fill=C["red_s"], stroke=C["red"], sw=1.6, opacity=0.8)
    return s.render()


# ------------------------------------------------------------------ 3.4
def mini_diamond():
    s = Svg(200, 110, "Un rombo con cuatro vértices: factores, demanda, sectores relacionados y rivalidad.")
    top, right, bot, left = (100, 22), (146, 57), (100, 92), (54, 57)
    s.polygon([top, right, bot, left], fill=C["blue_s"], stroke=C["blue"], sw=1.6)
    for x, y in (top, right, bot, left):
        s.circle(x, y, 5, tone="solid_blue")
    s.text(100, 13, "rivalidad", size=9.5, bold=True)
    s.text(100, 106, "sectores relacionados", size=9.5, bold=True)
    s.text(45, 61, "factores", size=9.5, bold=True, anchor="end")
    s.text(155, 61, "demanda", size=9.5, bold=True, anchor="start")
    s.text(100, 61, "lugar", size=9.5, color="blue", italic=True)
    return s.render()


# ------------------------------------------------------------------ 3.5
def mini_groups():
    s = Svg(200, 110, "Dos grupos de empresas separados por un muro; una flecha que sale de un grupo se detiene en el muro: una barrera de movilidad.")
    _ellipse(s, 46, 56, 38, 30, C["blue_s"], C["blue"])
    _ellipse(s, 156, 56, 38, 30, C["orange_s"], C["orange"])
    for x, y in ((34, 48), (54, 44), (44, 68), (60, 62)):
        s.circle(x, y, 4, tone="solid_blue")
    for x, y in ((146, 50), (166, 46), (158, 68)):
        s.circle(x, y, 4, tone="solid_orange")
    for i in range(5):
        s.rect(96, 18 + i * 15, 10, 13, fill=C["muted"], stroke=C["muted"], rx=1)
    s.arrow(68, 56, 92, 56, color="red", sw=1.6)
    s.text(100, 104, "barrera de movilidad", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 3.6
def mini_sizing():
    s = Svg(200, 110, "Dos flechas se encuentran en una cifra: top-down 60 desde arriba y bottom-up 63 desde abajo dan unos 60 millones.")
    s.arrow(70, 6, 70, 38, color="blue", sw=2)
    s.text(80, 22, "top-down 60 M€", size=9.5, color="blue", bold=True, anchor="start")
    s.box(24, 40, 92, 28, "≈ 60 M€", tone="solid_green", size=11, bold=True, rx=6, pad=2)
    s.arrow(70, 104, 70, 70, color="orange", sw=2)
    s.text(80, 92, "bottom-up 63 M€", size=9.5, color="orange", bold=True, anchor="start")
    s.text(124, 52, "diferencia\ndel 5% ✓", size=9.5, color="green", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="Entorno general y entorno específico",
        lead="El entorno tiene dos capas: las fuerzas macro que afectan a todas las empresas y el sector en el que la empresa compite. Leer las dos es la tarea de una empresa atenta al entorno.",
        mini=mini_environments(),
        gl="General = tendencias PESTEL que nadie controla; específico = el sector y sus cinco fuerzas; observar, controlar y vigilar a los rivales.",
        steps=[dict(
            id="u3-environments",
            title="Dos capas de entorno y cómo las vigila una empresa",
            kp="El <b>entorno general</b> es el sistema socioeconómico que rodea a todas las empresas: fuerzas políticas, económicas, "
               "socioculturales, tecnológicas, ecológicas y legales que ninguna empresa controla y pocas pueden prever. El <b>entorno específico "
               "(o competitivo)</b> es el sector en el que la empresa compite: rivales, clientes, proveedores, competidores potenciales y "
               "sustitutos. Una empresa atenta al entorno vigila los dos con la <b>observación del entorno</b>, el <b>control del "
               "entorno</b> y la <b>inteligencia competitiva</b>, y convierte lo que ve en previsiones y escenarios.",
            fig=B.fig_env_frame("es"),
            ft="El marco: dos capas alrededor de la empresa y tres formas de vigilar",
            side=["Del centro hacia fuera: la empresa y sus rivales, el sector (cinco fuerzas) y la capa macro (PESTEL); a la "
                  "derecha, tres entradas que dan previsiones."],
            cap="Las dos capas del entorno, cada una con su herramienta, y las tres formas en que una empresa las vigila, sin ninguna empresa: el "
                "caso de abajo las rellena.",
            pts=[
                ("Entorno general", "La capa exterior reúne las fuerzas macro que afectan a la vez a todas las empresas de un país o región: la "
                 "política y la regulación, el ciclo económico, la demografía y los valores, la tecnología, el clima y los recursos, y las leyes. "
                 "Ninguna empresa puede cambiarlas, así que la pregunta nunca es si una tendencia es buena o mala en general, sino cómo mueve la "
                 "demanda y los costes de este sector. El curso analiza esta capa con el PESTEL y el perfil estratégico, y con el Diamante "
                 "de Porter cuando la pregunta es por qué un lugar es competitivo. Una tendencia va aquí solo si golpearía igual a todos los "
                 "rivales."),
                ("Entorno específico", "La capa interior es el sector: las empresas que venden lo mismo a los mismos clientes, y los proveedores, "
                 "clientes, competidores potenciales y sustitutos con los que tratan. Aquí la empresa tiene cierto margen, porque puede negociar, "
                 "diferenciarse o levantar barreras, y las fuerzas presionan de forma distinta a cada rival. Las cinco fuerzas miden cuánto "
                 "beneficio deja esta capa, los grupos estratégicos muestran quiénes son los rivales más cercanos y el tamaño de mercado "
                 " da su volumen y su crecimiento."),
                ("Delimitar la frontera", "Antes de cualquier análisis hay que fijar el sector, el segmento y la geografía, porque la frontera decide "
                 "qué cae en cada capa. Si el sector se define demasiado amplio («alimentación»), toda tendencia parece relevante; si se define "
                 "demasiado estrecho («hamburguesas vendidas en el autoservicio en coche»), los sustitutos reales parecen ajenos. Una prueba útil: un "
                 "rival vende el mismo producto a los mismos clientes, un sustituto cumple la misma función desde otro sector y una tendencia del "
                 "entorno general afecta a los dos. Más allá de las dos capas queda el entorno no relevante, que el análisis puede dejar fuera."),
                ("Observación y control del entorno", "La observación vigila a lo ancho para captar señales débiles antes de que aparezcan en las "
                 "cifras; el control sigue después las tendencias ya detectadas. El curso distingue las <b>tendencias duras</b>, hechos medibles "
                 "que ya están ocurriendo (el envejecimiento de la población, una ley ya aprobada), de las <b>tendencias blandas</b>, sucesos "
                 "probables que pueden no ocurrir (un impuesto en debate, una tecnología aún en pruebas). Las duras llevan una previsión con cifra; "
                 "las blandas, un escenario y una respuesta preparada. En los dos casos una tendencia solo cuenta cuando la cadena llega a la "
                 "empresa: tendencia, efecto en el sector, efecto en la empresa, evidencia."),
                ("Inteligencia competitiva", "La inteligencia competitiva recoge e interpreta información sobre los rivales para anticipar sus "
                 "movimientos y acortar el tiempo de respuesta. Trabaja solo con fuentes públicas: informes anuales, ofertas de empleo, precios, "
                 "licencias, patentes, redes sociales. Su resultado se suma a las previsiones y escenarios como oportunidades y amenazas del DAFO, "
                 "y el análisis de la competencia de Porter lee a fondo al rival más cercano."),
            ],
            how=["En el examen, responde cualquier pregunta sobre «el entorno» o los «factores externos» con estas dos capas y nombra la herramienta "
                 "de cada una. Delimita la frontera en la primera línea, coloca cada hecho en su capa y escribe cada tendencia como una cadena que "
                 "termina en las cifras de la propia empresa."],
            case=dict(name="McDonald's en EE. UU., 2015", ctx=[
                "McDonald's, la mayor cadena de restaurantes del mundo, vivió entre 2012 y 2015 su peor etapa en décadas: las ventas cayeron, el "
                "beneficio neto bajó cerca de un 15% en 2014 y ese año las ventas comparables cayeron por primera vez desde 2002. "
                "Las causas venían de las dos capas. En el entorno general, un dólar fuerte reducía el valor del 70% de los ingresos que obtenía "
                "fuera, una sequía disparaba el precio del vacuno y los clientes, sobre todo los millennials, querían comida fresca y de confianza. "
                "En el sector, cadenas de fast casual como Chipotle y Panera y de hamburguesa gourmet como Shake Shack se llevaban a quienes estaban "
                "dispuestos a pagar algo más, mientras Burger King y Wendy's se disputaban el resto. En 2015 un nuevo consejero delegado tenía que "
                "decidir a cuál de estos cambios responder primero."]),
            figs=[
                dict(case=True, t="Dos capas: la caída de McDonald's en 2014 vino de las dos", fig=B.ex_env_layers("es"),
                     cap="Los resultados de McDonald's en 2014 con las presiones que los explican, ordenadas por capa; todos los hechos salen del caso.",
                     side=["¿Afecta igual a todo restaurante de EE. UU.? Es general y McDonald's solo puede adaptarse. Un rival, "
                           "sustitutivo o cliente concreto es el sector: ahí sí actúa."]),
                dict(case=True, t="Entorno general: subir de gama es tendencia dura; 15 $ la hora, blanda", fig=B.ex_env_chain("es"),
                     cap="Dos cadenas de impacto del caso, de izquierda a derecha, del entorno general a McDonald's.",
                     side=["La tendencia dura tiene cifra en cada paso, así que se puntúa en el perfil; la disputa salarial puede llegar o no, así que lleva "
                           "un escenario y una respuesta lista."]),
            ],
            trap="No metas a los rivales ni a los clientes en el PESTEL: son el entorno específico (cinco fuerzas). Y no toda tendencia importa: "
                 "quédate con las cinco o seis que cambian los resultados de esta empresa, cada una con evidencia.",
            sm=["Entorno <b>general</b>: tendencias macro que ninguna empresa controla (PESTEL, Diamante); <b>específico</b>: el sector, sus cinco "
                "fuerzas y sus grupos estratégicos.",
                "Delimita primero la frontera y escribe cada tendencia como tendencia → sector → empresa → evidencia: las duras llevan previsión, "
                "las blandas un escenario."],
            rule="Primero delimita la frontera: qué sector, qué segmento, qué geografía.",
        )],
    ),
    dict(
        title="El PESTEL y el perfil estratégico del entorno",
        lead="El PESTEL enumera los factores macro; el perfil estratégico puntúa cada uno de muy negativo a muy positivo, y así la lista se convierte en un diagnóstico.",
        mini=mini_pestel(),
        gl="Puntúa cada factor PESTEL de muy negativo a muy positivo y une los puntos: el perfil muestra las amenazas y las oportunidades.",
        steps=[dict(
            id="u3-pestel",
            title="Puntuar el entorno: PESTEL y perfil estratégico",
            kp="El <b>PESTEL</b> repasa seis dimensiones del entorno general: política, económica, sociocultural, tecnológica, ecológica y legal. El "
               "curso convierte la lista en el <b>perfil estratégico del entorno</b>: fijar el ámbito, elegir las variables clave de cada dimensión "
               "y puntuar cada una para la empresa en cinco niveles, de muy negativo (MN) a muy positivo (MP), pasando por indiferente (I). Al unir "
               "las puntuaciones se dibuja el perfil, y sus extremos son las oportunidades y amenazas que importan.",
            fig=B.fig_pestel_frame("es"),
            ft="El marco: seis dimensiones puntuadas en cinco niveles",
            side=["Cada fila es una variable clave puntuada de −2 a +2 para una empresa; unir los puntos dibuja el perfil. Los cuatro pasos de "
                  "abajo convierten una lista en un diagnóstico."],
            cap="El perfil estratégico como plantilla con una forma de ejemplo; las variables y las puntuaciones salen del caso.",
            pts=[
                ("Seis dimensiones", "La política abarca la regulación, la estabilidad y la política comercial; la económica, el crecimiento, la "
                 "inflación y los tipos de interés y de cambio; la sociocultural, la demografía, los hábitos y los valores; la tecnológica, las "
                 "nuevas tecnologías y la automatización; la ecológica, el clima, los recursos y las emisiones; la legal, el derecho laboral, de "
                 "consumo y de la competencia. El curso nombra también factores demográficos y globales, que encajan en la sociocultural y la "
                 "económica. Las seis letras son una lista de control para no olvidar nada, no una tabla que haya que llenar: una dimensión sin nada "
                 "relevante se queda vacía."),
                ("Ámbito y variables clave", "Fija primero la geografía y el horizonte temporal, porque la misma tendencia puede ayudar en un mercado "
                 "y perjudicar en otro. Después elige una o dos variables por dimensión que muevan los ingresos o los costes de este sector. "
                 "«Inflación» es genérico; «la inflación lleva a los hogares hacia comidas más baratas» es una variable clave para una cadena de "
                 "restaurantes. Bastan de cinco a ocho variables."),
                ("Puntuar de MN a MP", "Cada variable se puntúa para la empresa del caso: muy negativa (MN, −2), negativa (N, −1), indiferente (I, 0), "
                 "positiva (P, +1) o muy positiva (MP, +2). La puntuación une sentido e intensidad: un −2 amenaza el modelo de negocio, un −1 sube un "
                 "coste o recorta la demanda. Cada puntuación necesita un hecho como evidencia; si no, es una opinión. La misma tendencia puede "
                 "recibir notas opuestas para dos rivales, y por eso el perfil se construye para una empresa."),
                ("Leer el perfil", "La suma da un veredicto aproximado sobre lo favorable que es el entorno, pero importa más la forma: un neto cercano "
                 "a cero puede esconder una amenaza fuerte y una oportunidad fuerte que se anulan. Da el total de oportunidades y el de amenazas "
                 "además del neto, y nombra los extremos. La estrategia debe aprovechar la oportunidad más fuerte y neutralizar la amenaza más fuerte."),
                ("Del perfil al DAFO", "Las variables puntuadas pasan a ser las oportunidades (notas positivas) y las amenazas (notas negativas) del "
                 "DAFO, ordenadas por puntuación. Las fortalezas y debilidades salen del interior de la empresa, y cruzarlas con "
                 "una amenaza u oportunidad extrema da las primeras opciones estratégicas."),
            ],
            how=["En el examen, escribe cada factor como tendencia → efecto en la empresa → puntuación, con un hecho del caso; después ordénalos y di "
                 "a cuáles dos debe responder la estrategia. Puntúa para la empresa del caso, nunca para el sector en general."],
            case=dict(name="McDonald's en EE. UU., 2015", ctx=[
                "En 2015 los estadounidenses comían fuera más que nunca: en abril de ese año su gasto en restaurantes superó por primera vez a su "
                "gasto en supermercados. Pero el crecimiento no iba adonde McDonald's era fuerte. La preocupación por la obesidad y la demanda de "
                "comida fresca y transparente llevaban a los jóvenes hacia cadenas como Chipotle y Panera, y una ley sanitaria obligaba a las grandes "
                "cadenas a mostrar las calorías en la carta. Una sequía había reducido la cabaña bovina de EE. UU. a su mínimo desde 1951 y había "
                "disparado el precio del vacuno. Fuera, donde McDonald's obtenía cerca del 70% de sus ingresos, un dólar fuerte reducía los "
                "resultados, y Rusia cerró algunos de sus restaurantes en plena disputa por las sanciones. Del otro lado, el móvil abría un canal "
                "nuevo: apps para pedir, pago con el móvil y tabletas para pedir en el restaurante. Las puntuaciones de abajo son el juicio de un "
                "analista sobre estos hechos."]),
            figs=[
                dict(case=True, t="Puntuar: cinco de los ocho hechos de McDonald's quedan bajo cero", fig=B.ex_pestel_profile("es"),
                     cap="El entorno de McDonald's en EE. UU. en 2015: ocho hechos del caso en los cinco niveles, de muy positivo (MP) a muy "
                         "negativo (MN).",
                     side=["El lado de las amenazas está lleno: cinco hechos bajo cero frente a dos por encima. Los extremos, lo digital (+2) y la "
                           "salud (−2), marcan la agenda."]),
                dict(case=True, t="Leer el perfil: un neto de −3 hecho de +3 en oportunidades y −6 en amenazas", fig=B.ex_pestel_sum("es"),
                     cap="Las ocho puntuaciones agrupadas por dimensión, con los totales de oportunidades y de amenazas.",
                     side=["Da los dos totales, no solo el neto: el perfil es hostil, pero una oportunidad fuerte (+2, lo digital) da a McDonald's "
                           "algo que aprovechar."]),
                dict(case=True, t="Puntuar para la empresa: −2 para McDonald's y +4 para Chipotle", fig=B.ex_pestel_whom("es"),
                     cap="Tres tendencias del caso puntuadas para McDonald's y para Chipotle en la misma escala.",
                     side=["La comida fresca es la peor amenaza de McDonald's y la mejor oportunidad de Chipotle. Un factor solo es oportunidad o amenaza "
                           "para una empresa concreta."]),
            ],
            trap="Un factor no es amenaza ni oportunidad en sí mismo: depende de la empresa. Di siempre para quién y por qué, y no puntúes sin un "
                 "hecho detrás de la nota.",
            sm=["Fija el ámbito, elige una o dos variables clave por dimensión y puntúa cada una de MN (−2) a MP (+2) para la empresa, con evidencia.",
                "Lee la forma, no solo la suma: McDonald's en 2015 da −3, con lo digital (+2) que aprovechar y la salud (−2) a la que responder; "
                "los extremos encabezan el DAFO."],
            rule="Una tendencia solo es una oportunidad o una amenaza para una empresa concreta: di para quién y por qué.",
        )],
    ),
    dict(
        title="Las cinco fuerzas de Porter y lo que mueve cada una",
        lead="Las cinco fuerzas deciden cuánto del valor que crea un sector se queda en sus empresas; cada fuerza tiene causas que se pueden comprobar en el caso.",
        mini=mini_five_forces(),
        gl="Entrantes, proveedores, clientes, sustitutos y rivalidad: valora cada una por sus causas; cuanto más fuertes, menos beneficio.",
        steps=[dict(
            id="u3-five-forces",
            title="Cuánto beneficio deja el sector: las cinco fuerzas y sus causas",
            kp="Las <b>cinco fuerzas de Porter</b> explican por qué unos sectores ganan más que otros: la <b>amenaza de nuevos entrantes</b>, el "
               "<b>poder de negociación de los proveedores</b> y el <b>de los clientes</b>, la <b>amenaza de productos sustitutivos</b> y la "
               "<b>rivalidad entre los competidores actuales</b>. Cada fuerza se lleva parte del valor que crea el sector, con precios más bajos "
               "o costes más altos, así que cuanto más fuertes son las fuerzas, menos beneficio queda para las empresas.",
            fig=B.fig_ff_frame("es"),
            ft="El marco: cinco fuerzas alrededor de la rivalidad, con sus causas",
            side=["Cada caja dice cuándo es fuerte su fuerza; las flechas, cómo resta beneficio: más capacidad, techo al precio, costes más altos o "
                  "precios más bajos."],
            cap="Las cinco fuerzas de Porter con las causas que hacen fuerte a cada una, sin ningún sector; las cuatro esquinas son los pasos del "
                "análisis.",
            pts=[
                ("Amenaza de nuevos entrantes", "Los entrantes traen capacidad nueva y ganas de ganar cuota, así que los establecidos tienen que "
                 "mantener precios bajos o gastar para defenderse, entre o no alguien de verdad. La amenaza depende de las <b>barreras de entrada</b>: "
                 "economías de escala, diferenciación y marca, necesidades de capital, costes de cambio, acceso a canales y locales, ventajas de "
                 "coste independientes de la escala como las mejores ubicaciones, la regulación y la reacción que el recién llegado espera de los "
                 "establecidos. Las barreras altas protegen el beneficio hasta que un formato nuevo las rodea."),
                ("Poder de los proveedores", "Los proveedores se quedan con beneficio subiendo precios o bajando calidad. Son fuertes cuando unos "
                 "pocos dominan, su insumo es crítico o único, cambiar de proveedor sale caro, el sector no es un cliente importante para ellos o "
                 "pueden integrarse hacia delante y competir. Comprueba cada causa con evidencia en vez de suponer. Una subida del insumo causada "
                 "por un golpe macro, una sequía o un impuesto, no es poder del proveedor: afecta a todos los compradores del insumo y va en el "
                 "PESTEL."),
                ("Poder de los clientes", "Los clientes se quedan con beneficio bajando precios o pidiendo más. Son fuertes cuando son pocos o compran "
                 "en volumen, el producto es estándar, cambiar no cuesta nada, la compra pesa en su presupuesto, están bien informados o podrían "
                 "fabricar el producto ellos mismos. Identifica bien al cliente: para un fabricante de alimentos es la cadena de supermercados, no "
                 "el comprador final. Muchos clientes pequeños son débiles uno a uno, pero fuertes juntos cuando cambiar es gratis y los precios "
                 "están a la vista."),
                ("Amenaza de sustitutivos", "Un sustitutivo viene de otro sector y cumple la misma función para el cliente: una videollamada en vez "
                 "de un viaje de negocios, un plato preparado del súper en vez de un restaurante. Los sustitutivos ponen techo al precio que puede "
                 "cobrar el sector, y cuanto mejor es su relación calidad-precio y más barato el cambio, más bajo es el techo. Es fácil pasarlos por "
                 "alto porque no parecen rivales, y por eso hay que definir antes el sector."),
                ("Rivalidad entre competidores", "La rivalidad se come el beneficio con guerras de precios, promociones, publicidad y lanzamientos. "
                 "Es intensa con muchos rivales o rivales parecidos, crecimiento lento, costes fijos altos, poca diferenciación o pocos costes de "
                 "cambio, capacidad que se añade en grandes saltos y barreras de salida altas. La concentración ayuda a leerla: el <b>CR4</b> suma "
                 "las cuotas de las cuatro mayores y el <b>IHH</b> (HHI) suma los cuadrados de todas las cuotas, así que las grandes pesan más; una "
                 "fusión añade 2 × s1 × s2 al IHH. La concentración no basta: un mercado concentrado que crece poco puede competir con dureza."),
                ("De las fuerzas al beneficio", "Puntúa cada fuerza de 1 (débil, buena para el beneficio) a 5 (fuerte) con su causa principal y su "
                 "tendencia, y concluye sobre el sector: la media da un atractivo aproximado y la fuerza más intensa muestra por dónde se escapa el "
                 "beneficio. Termina con los <b>factores clave de éxito</b>, lo que una empresa debe dominar para ganar dinero pese a las fuerzas. "
                 "El modelo valora el sector, no a una empresa; las estrategias genéricas son formas de defenderse de cada fuerza."),
            ],
            how=["En el examen, define el sector en una línea; después da a cada fuerza una nota, la causa con un hecho del caso y la tendencia, y "
                 "cierra con la media, los factores clave de éxito y lo que implican para la empresa."],
            case=dict(name="McDonald's en EE. UU., 2015", ctx=[
                "El caso describe un mercado de comida rápida en EE. UU. presionado por varios lados. Las cadenas de hamburguesa gourmet como Five "
                "Guys y Shake Shack crecieron diez veces más que la comida rápida tradicional entre 2008 y 2013, y el fast casual creció un 10,5% en "
                "2014 frente al 6,1% de la comida rápida. Burger King, fusionado con Tim Hortons en 2014, atacaba con promociones; Wendy's, con "
                "comida fresca preparada al momento, y Taco Bell, con lanzamientos constantes, se disputaban a los mismos clientes. En el lado de "
                "la oferta, McDonald's compra vacuno, pollo y patata a una escala que ningún rival iguala, pero una sequía disparó el precio del "
                "vacuno. Aquí el sector son las cadenas tradicionales de comida rápida de EE. UU.: el fast casual cuenta como sustitutivo y la "
                "hamburguesa gourmet como entrante. Las notas de las fuerzas son el juicio de un analista sobre estos hechos."]),
            figs=[
                dict(case=True, t="Cinco fuerzas puntuadas: tres son altas y la media queda en 3,4", fig=B.ex_ff_case("es"),
                     cap="Las cinco fuerzas de la restauración rápida en EE. UU. en 2015, ordenadas por nota y con su causa en el caso; la línea "
                         "discontinua es la media.",
                     side=["Clientes, sustitutivos y rivalidad sacan un 4 y llevan la media a 3,4; solo los proveedores son débiles, porque McDonald's "
                           "compra a escala."]),
                dict(case=True, t="Poder de los proveedores, causa a causa: débil, aunque el vacuno se dispare", fig=B.ex_ff_suppliers("es"),
                     cap="Las cuatro causas del poder de los proveedores comprobadas con hechos del caso.",
                     side=["Todas las causas salen bajas: poder de los proveedores 2 sobre 5. La subida del vacuno es real pero macro: la sequía encarece a "
                           "todos los compradores y va en el PESTEL."]),
                dict(case=True, t="Sustitutivos: el fast casual pone techo al precio de la comida rápida", fig=B.ex_ff_subs("es"),
                     cap="Crecimiento, visitas de jóvenes y satisfacción del cliente, fast casual frente a comida rápida (cifras del caso).",
                     side=["El fast casual cumple la misma función, una comida rápida, con comida mejor valorada (Chipotle 83, McDonald's 67) a "
                           "precios apenas mayores: un sustitutivo fuerte."]),
                dict(case=True, t="Rivalidad: un mercado concentrado (CR4 77%) que aun así compite con dureza", fig=B.ex_ff_rivalry("es"),
                     cap="Cuotas de las cadenas de hamburguesas en EE. UU.: McDonald's cerca de la mitad y más del triple que Wendy's o Burger "
                         "King, como dice el caso; las cuotas menores son ilustrativas.",
                     side=["La concentración sola predice calma, pero el crecimiento lento, el cambio gratis y un líder que pierde visitas traen "
                           "promociones. Una fusión ajena no mueve el IHH."]),
            ],
            trap="No mezcles las capas: un golpe macro que afecta a todas las empresas (una sequía, un impuesto) va en el PESTEL, no en el poder de "
                 "los proveedores o de los clientes. Y las fuerzas valoran el sector, no a la empresa: «McDonald's es fuerte» no es una fuerza.",
            sm=["Puntúa cada fuerza de 1 a 5 con su causa y su evidencia: entrantes (barreras), proveedores y clientes (concentración, cambio, "
                "integración), sustitutivos (calidad-precio), rivalidad (crecimiento, costes fijos, diferenciación).",
                "Comida rápida en EE. UU., 2015: 3, 2, 4, 4, 4 → media 3,4, atractivo medio-bajo; el beneficio va a la escala, la rapidez y una "
                "comida de confianza."],
            rule="Cada fuerza necesita una intensidad, una causa con evidencia y un «por tanto…».",
        )],
    ),
    dict(
        title="El Diamante de Porter y los clústeres",
        lead="¿Por qué las empresas de algunos países o regiones ganan en un sector? El Diamante responde con cuatro determinantes que se refuerzan entre sí; los clústeres son el lugar donde se juntan.",
        mini=mini_diamond(),
        gl="Factores, demanda, sectores relacionados y rivalidad, más el gobierno y el azar, explican por qué un lugar genera ganadores.",
        steps=[dict(
            id="u3-diamond",
            title="Por qué un lugar genera líderes: el Diamante de Porter y los clústeres",
            kp="El <b>Diamante de Porter</b> explica por qué las empresas de ciertos países o regiones lideran un sector en todo el mundo. Cuatro "
               "determinantes se refuerzan entre sí: las <b>condiciones de los factores</b>, las <b>condiciones de la demanda</b>, los <b>sectores "
               "relacionados y de apoyo</b>, y la <b>estrategia, estructura y rivalidad de las empresas</b>; el gobierno y el azar actúan sobre los "
               "cuatro desde fuera. Donde los cuatro se juntan en un lugar forman un <b>distrito industrial</b> o clúster: empresas, proveedores e "
               "instituciones de una actividad que se hacen unas a otras más productivas e innovadoras.",
            fig=B.fig_diamond_frame("es"),
            ft="El marco: cuatro determinantes, gobierno y azar, clústeres",
            side=["Los cuatro vértices se alimentan entre sí y uno débil arrastra al resto; gobierno y azar actúan desde fuera. A la derecha, lo "
                  "que gana una empresa en un clúster."],
            cap="El Diamante de Porter como plantilla, sin ningún lugar: el caso de abajo rellena cada vértice.",
            pts=[
                ("Condiciones de los factores", "Los factores son los insumos que ofrece un lugar: trabajo, suelo, capital, infraestructuras y "
                 "conocimiento. Porter separa los factores básicos, heredados y fáciles de encontrar en otra parte (mano de obra barata, materias "
                 "primas), de los avanzados y especializados que se construyen invirtiendo: trabajadores formados en un oficio, institutos de "
                 "investigación, infraestructuras específicas. Solo los segundos dan una ventaja duradera, porque los rivales no pueden copiarlos "
                 "deprisa. La falta de factores básicos puede incluso ayudar, porque obliga a las empresas a innovar para sortearla."),
                ("Condiciones de la demanda", "Un mercado nacional exigente y bien informado empuja a las empresas a mejorar antes que sus rivales "
                 "extranjeros, y si los compradores nacionales anticipan lo que querrá el resto del mundo, las empresas locales llegan fuera con el "
                 "producto adecuado. Importa más la calidad de la demanda que su tamaño: unos compradores sofisticados que se quejan pronto valen "
                 "más que muchos fáciles de contentar."),
                ("Sectores relacionados y de apoyo", "Tener cerca proveedores competitivos y sectores complementarios da acceso rápido a los "
                 "insumos, trabajo conjunto en técnicas nuevas y un flujo constante de ideas entre empresas. La prueba es si los proveedores son "
                 "competitivos a escala internacional: si exportan, llevan primero a sus clientes locales una calidad y una tecnología de nivel "
                 "mundial."),
                ("Estrategia, estructura y rivalidad", "La forma de crear, organizar y dirigir empresas cambia de un lugar a otro, y un lugar gana en "
                 "los sectores en los que su manera habitual de dirigir empresas encaja con lo que el sector necesita. Una rivalidad local fuerte es "
                 "el vértice más potente: rivales a pocos kilómetros no pueden culpar a los costes ni al gobierno, así que se empujan en coste, "
                 "calidad y diseño, y los que sobreviven están listos para competir fuera."),
                ("Gobierno y azar", "El gobierno no es un quinto determinante: actúa sobre los cuatro con la educación y la investigación, las normas, "
                 "las infraestructuras y el apoyo a la exportación, y también puede debilitarlos. El azar recoge sucesos que nadie controla, como "
                 "guerras, crisis, cambios bruscos en el precio de los insumos o inventos, que abren o cierran ventanas; un diamante fuerte permite "
                 "a un lugar aprovechar un golpe en vez de sufrirlo."),
                ("Clústeres", "Un clúster o distrito industrial es la concentración geográfica de empresas, proveedores e instituciones de una "
                 "actividad: el lugar donde los cuatro determinantes se alimentan entre sí. Compensa de tres formas (la lista del curso): más "
                 "<b>productividad</b>, porque proveedores especializados, trabajadores, información e infraestructuras están cerca; más "
                 "<b>innovación</b>, porque los centros de investigación y los rivales de al lado obligan a innovar sin parar; y la creación de "
                 "<b>nuevas empresas</b>, porque proveedores, bancos y conocimiento abaratan empezar. Elegir dónde instalarse fuera pondera los "
                 "mismos clústeres."),
            ],
            how=["En el examen, usa el Diamante para «¿por qué este país o región es competitivo?» y para las preguntas de ubicación. Recorre los "
                 "cuatro vértices con evidencia, muestra cómo se alimentan entre sí, añade el gobierno y el azar, y concluye sobre el vértice más "
                 "débil, que es donde una empresa o un gobierno deben actuar primero."],
            case=dict(name="Baldosa cerámica de Castellón", ctx=[
                "España es uno de los grandes productores y exportadores mundiales de baldosas cerámicas, y casi todo el sector está en una sola "
                "provincia, Castellón, en la costa mediterránea, donde municipios como Onda, l'Alcora y Vila-real reúnen decenas de fabricantes de "
                "baldosas, la mayoría empresas familiares. A su alrededor crecieron fabricantes de fritas, esmaltes y colores líderes en el mundo, "
                "los recubrimientos que dan a la baldosa su acabado, junto con proveedores de maquinaria y el Instituto de Tecnología Cerámica "
                "(ITC), un centro de investigación ligado a la Universitat Jaume I. El clúster ha superado dos golpes: la crisis inmobiliaria de "
                "2008, que vació el mercado nacional y empujó a exportar, y el alza del gas de 2022, un coste clave de los hornos cerámicos. Ninguna "
                "empresa sola explica este éxito, y por eso el Diamante se aplica al lugar. Las notas de la última diapositiva son el juicio de un "
                "analista."]),
            figs=[
                dict(case=True, t="Los cuatro vértices en un lugar: el clúster de Castellón en un mapa", fig=B.ex_diamond_case("es"),
                     cap="Un mapa esquemático del clúster de la baldosa cerámica de Castellón (no a escala): dónde está cada vértice del Diamante y "
                         "la evidencia de su ventaja.",
                     side=["Todos los vértices caben en pocos municipios: ninguna empresa sola creó el oficio, los esmaltes ni el instituto, así que "
                           "la ventaja es del lugar."]),
                dict(case=True, t="Rivalidad: en Castellón arranca un ciclo de proveedores y oficio", fig=B.ex_diamond_loop("es"),
                     cap="Cómo cada determinante alimenta al siguiente en Castellón, en el sentido de las agujas del reloj desde la rivalidad.",
                     side=["El ciclo explica por qué duran los clústeres: la rivalidad pide mejores esmaltes, la investigación de los proveedores llega a "
                           "todos y el éxito fuera atrae empresas."]),
                dict(case=True, t="Puntuar el Diamante: Castellón frente a un lugar de salarios bajos", fig=B.ex_diamond_score("es"),
                     cap="Cada vértice puntuado de 1 a 5 para dos ubicaciones (juicio de un analista).",
                     side=["La mano de obra barata solo mejora un factor básico. Castellón gana en tres vértices que ese lugar no tiene; el más débil, la "
                           "demanda nacional, explica que exporte."]),
            ],
            trap="El Diamante trata de lo competitivo que es un lugar en un sector, no de una empresa ni del beneficio de un sector (eso son las "
                 "cinco fuerzas). Los factores básicos baratos y abundantes, como los salarios bajos, no son la ventaja de la que habla Porter.",
            sm=["Cuatro determinantes que se alimentan entre sí: <b>factores</b> avanzados, <b>demanda</b> exigente, <b>sectores relacionados</b> "
                "competitivos y <b>rivalidad</b> local fuerte; el gobierno y el azar actúan sobre ellos.",
                "Los clústeres, como el de la baldosa de Castellón, elevan la productividad, la innovación y la creación de empresas: la ventaja es "
                "del lugar, no de una empresa."],
            rule="El Diamante explica por qué un lugar genera ganadores; las cinco fuerzas, por qué un sector gana dinero.",
        )],
    ),
    dict(
        title="Grupos estratégicos e inteligencia competitiva",
        lead="Dentro de un sector las empresas se agrupan según estrategias parecidas: los verdaderos rivales están en el propio grupo, y la inteligencia competitiva dice qué harán después.",
        mini=mini_groups(),
        gl="Sitúa a los rivales en dos dimensiones estratégicas; la rivalidad es máxima dentro de un grupo y las barreras de movilidad lo protegen.",
        steps=[dict(
            id="u3-groups",
            title="Grupos estratégicos, barreras de movilidad y cómo leer a un rival",
            kp="Un <b>grupo estratégico</b> es un conjunto de empresas de un sector que siguen estrategias parecidas en las dimensiones clave: precio, "
               "gama, ámbito, canal, servicio. El <b>mapa de grupos estratégicos</b> sitúa a las empresas en dos de esas dimensiones. Los grupos "
               "están separados por <b>barreras de movilidad</b>, que protegen el beneficio de un grupo igual que las barreras de entrada protegen "
               "un sector. Los rivales más cercanos están dentro del grupo, y el <b>análisis de la competencia</b> junto con la <b>inteligencia "
               "competitiva</b> anticipa lo que harán.",
            fig=B.fig_groups_frame("es"),
            ft="El marco: mapa de grupos, barreras de movilidad, análisis del rival",
            side=["A la izquierda, grupos de empresas con estrategias parecidas separados por barreras; a la derecha, los cuatro componentes que "
                  "dan el perfil de respuesta de un rival."],
            cap="Un mapa de grupos estratégicos y el análisis de la competencia de Porter como plantillas, sin ningún sector.",
            pts=[
                ("Grupos estratégicos", "Las empresas de un mismo sector no compiten todas igual entre sí. Las que toman las mismas decisiones "
                 "estratégicas atienden a los mismos clientes con las mismas armas, así que la rivalidad es máxima dentro de un grupo y menor entre "
                 "grupos. El mapa muestra los rivales reales de cada empresa, los directos de su grupo y los indirectos cercanos, y qué grupos sufren "
                 "más cada una de las cinco fuerzas."),
                ("Mapa de grupos estratégicos", "Las dos dimensiones deben ser decisiones estratégicas que separen a las empresas, y no deben moverse juntas. El "
                 "precio y la calidad suelen subir juntos, así que todas las empresas caen en una diagonal y no aparece ningún grupo; el precio y la "
                 "gama, o el precio y el ámbito geográfico, son independientes y separan a las empresas. Los buenos ejes salen de las decisiones "
                 "genéricas: coste o diferenciación, ámbito amplio o estrecho. Dibuja cada grupo como una burbuja, de tamaño según sus "
                 "ventas si hay datos."),
                ("Barreras de movilidad", "Una barrera de movilidad es todo lo que encarece pasar de un grupo a otro: la marca y la "
                 "credibilidad, la forma de organizar las operaciones, los activos específicos, los canales, la escala. Explica por qué los grupos "
                 "rentables no se invaden de golpe y por qué un movimiento exige recursos nuevos (compruébalos con el VRIO). Los espacios "
                 "vacíos del mapa son oportunidades que nadie ha visto o posiciones que nadie quiere: comprueba la demanda antes de ir allí."),
                ("Análisis de la competencia", "Porter lee a un rival con cuatro componentes: sus <b>objetivos futuros</b> (qué le mueve, según sus "
                 "dueños y directivos), su <b>estrategia actual</b> (cómo compite hoy), sus <b>supuestos</b> (lo que cree de sí mismo y del sector, "
                 "a menudo deducido) y sus <b>capacidades</b> (fortalezas y debilidades). Juntos dan su <b>perfil de respuesta</b>: si está satisfecho "
                 "con su posición, qué hará después, dónde es vulnerable y qué le provocaría más."),
                ("Inteligencia competitiva", "La inteligencia competitiva mantiene el análisis al día: recoger señales públicas (resultados, ofertas "
                 "de empleo, precios, lanzamientos, declaraciones), interpretarlas con los cuatro componentes, anticipar el movimiento y actuar antes. "
                 "Por definición es legal y ética: solo fuentes públicas, sin hacerse pasar por otro ni obtener datos confidenciales. El movimiento "
                 "probable de un rival es una tendencia blanda para el control del entorno y una amenaza para el DAFO."),
            ],
            how=["En el examen, el detonante es «¿Cómo está posicionada la empresa frente a sus competidores?», que pregunta el caso McDonald's. "
                 "Dibuja el mapa con dos ejes independientes, sitúa a la empresa con evidencia, nombra a sus rivales directos, muestra el movimiento "
                 "que la tienta y la barrera que se lo impide, y después lee a su rival más cercano con los cuatro componentes."],
            case=dict(name="McDonald's en EE. UU., 2015", ctx=[
                "McDonald's llevaba años intentando atender a todo tipo de cliente: en 2014 su carta en EE. UU. tenía 121 productos, frente a 33 en "
                "1990, y la cocina se había vuelto lenta. Su autoservicio en coche tardaba unos 189 segundos, casi un minuto más que Wendy's, y quedó "
                "última entre las grandes cadenas en el índice de satisfacción del cliente de 2015. También intentó retener a quienes se iban a la "
                "hamburguesa gourmet: una hamburguesa Angus a 4–5 $, retirada en 2013 tras cuatro años porque el cliente no pagaba eso junto al "
                "Dollar Menu, y en 2015 una hamburguesa Build Your Own que se pedía en tabletas y tardaba 7–8 minutos en prepararse. Su rival más "
                "cercano, Burger King, controlado por el fondo 3G Capital y fusionado con Tim Hortons en 2014, competía con una carta sencilla, "
                "ofertas por tiempo limitado y promociones agresivas."]),
            figs=[
                dict(case=True, t="Mapa de grupos estratégicos: McDonald's, atrapado en un grupo saturado", fig=B.ex_groups_map("es"),
                     cap="Grupos estratégicos de la restauración en EE. UU. en 2015 según el precio por comida y la amplitud de la carta "
                         "(posiciones deducidas del caso).",
                     side=["McDonald's lucha con Burger King, Wendy's y Taco Bell dentro de su grupo, y el crecimiento está al otro lado de la barrera, "
                           "donde fracasaron sus intentos gourmet."]),
                dict(case=True, t="Barreras de movilidad: por qué McDonald's no pudo pasar a lo gourmet", fig=B.ex_groups_barrier("es"),
                     cap="Las tres barreras entre el grupo de McDonald's y el de la hamburguesa gourmet, cada una con una cifra del caso.",
                     side=["Cada barrera es un recurso que a McDonald's le falta: credibilidad en la comida, una cocina que prepare al momento y ventas en "
                           "sala en vez de en el autoservicio."]),
                dict(case=True, t="Análisis de la competencia: Burger King, listo para una guerra de precios", fig=B.ex_groups_bk("es"),
                     cap="Las señales públicas de Burger King entre 2010 y 2015, cada una leída como uno de los cuatro componentes de Porter; sus "
                         "supuestos son deducidos.",
                     side=["Las señales públicas apuntan a un aspirante ágil y con caja que responderá al instante a cualquier bajada de precio: McDonald's "
                           "debe competir donde Burger King es débil."]),
            ],
            trap="No uses dos ejes que se mueven juntos (precio y calidad): todas las empresas caen en la diagonal y el mapa no muestra nada. Y la "
                 "inteligencia competitiva es legal y ética: fuentes públicas, sin hacerse pasar por otro ni tomar datos confidenciales.",
            sm=["Sitúa a los rivales en dos dimensiones estratégicas independientes: la rivalidad es máxima dentro de un grupo y las barreras de "
                "movilidad protegen cada grupo.",
                "Lee al rival más cercano con objetivos, estrategia, supuestos y capacidades, y mantenlo al día con señales públicas, con ética."],
            rule="Los verdaderos rivales comparten tu grupo; vigila lo que anuncian antes de que se muevan.",
        )],
    ),
    dict(
        title="Tamaño de mercado: top-down y bottom-up",
        lead="Antes de decir que un mercado es atractivo, hay que ponerle una cifra: dos estimaciones independientes que coinciden valen más que una cifra de aspecto preciso.",
        mini=mini_sizing(),
        gl="Top-down desde la demanda, bottom-up desde la oferta; triangula y después acota de TAM a SAM y a SOM.",
        steps=[dict(
            id="u3-sizing",
            title="Dimensionar un mercado por dos vías y acotarlo a lo que se puede ganar",
            kp="El <b>tamaño de mercado</b> estima cuánto gastan los clientes de un mercado al año. El <b>top-down</b> parte de la "
               "demanda: la población, acotada por la parte que está en el segmento y la que compra, por compras al año y precio. El "
               "<b>bottom-up</b> parte de la oferta: el número de puntos de venta por el volumen de cada uno y el precio. Dos estimaciones "
               "independientes que coinciden hacen creíble la cifra. Después el mercado se acota del <b>TAM</b> (total) al <b>SAM</b> (lo que la "
               "oferta de la empresa puede atender) y al <b>SOM</b> (lo que puede ganar o mantener), y se proyecta con su tasa de crecimiento.",
            fig=B.fig_sizing_frame("es"),
            ft="El marco: top-down y bottom-up, y después TAM, SAM y SOM",
            side=["Dos cadenas, la demanda a la izquierda y la oferta a la derecha, se encuentran en la caja verde; las barras de abajo acotan el "
                  "mercado a lo que la empresa puede ganar."],
            cap="El tamaño de mercado como plantilla sin cifras: el caso de abajo pone un número en cada caja.",
            pts=[
                ("Top-down", "El top-down trabaja desde la demanda: parte de una población que se pueda encontrar (habitantes, hogares, empresas), "
                 "acótala con la parte que está en el segmento y la que compra, y multiplica por las compras al año y el precio medio. Es rápido y "
                 "usa datos públicos, pero cada porcentaje es una suposición y los errores se multiplican a lo largo de la cadena, así que di de "
                 "dónde sale cada cifra."),
                ("Bottom-up", "El bottom-up trabaja desde la oferta: cuenta los puntos de venta o las empresas que atienden el mercado y multiplica "
                 "por el volumen que vende cada uno y por el precio. Los datos de tiendas, capacidad o ventas por local suelen estar en el caso o se "
                 "estiman con facilidad. Mide lo que se vende hoy, no lo que comprarían los clientes, así que se le escapa la demanda que nadie "
                 "atiende todavía."),
                ("Triangulación", "Como los dos métodos comparten pocos supuestos, una diferencia inferior al 20–30% entre ellos hace creíble la "
                 "cifra; toma un número redondo entre ambos. Una diferencia mayor indica que un supuesto está mal, a menudo la frecuencia de compra o "
                 "la parte que compra: encuéntralo antes de seguir. Una tercera comprobación, como las ventas del líder divididas entre su cuota de "
                 "mercado, ayuda cuando hay datos."),
                ("TAM, SAM y SOM", "El <b>TAM</b> (mercado total direccionable) es todo el gasto en la necesidad; el <b>SAM</b> (mercado disponible "
                 "atendible) es la parte que los productos, canales y geografía de la empresa pueden atender; el <b>SOM</b> (mercado obtenible) es la "
                 "cuota que puede ganar de forma realista o, si ya está establecida, mantener. Una empresa nueva planifica con su SOM, no con el TAM. "
                 "Una empresa establecida que ya tiene gran parte de su SAM solo puede crecer ampliando el SAM: productos, ocasiones o lugares nuevos."),
                ("Tasa de crecimiento (TCAC)", "Un mercado es atractivo por su tamaño y por su crecimiento. Proyéctalo con tamaño × (1 + g)ⁿ, y calcula la tasa de "
                 "crecimiento anual compuesta (TCAC) a partir de dos cifras: (final / inicial)^(1/años) − 1. Mira también dentro del total: la media "
                 "puede esconder un segmento que crece deprisa y otro que se encoge, y el crecimiento de la empresa puede quedarse por detrás del "
                 "mercado."),
            ],
            how=["En el examen, el tamaño de mercado aparece en preguntas de entrada y de crecimiento. Escribe cada supuesto con su fuente en el caso, "
                 "muestra la cadena de multiplicaciones, compruébala con el otro método y redondea el resultado; después acótalo a SAM y SOM y di "
                 "qué significa la cifra para la empresa."],
            case=dict(name="McDonald's en EE. UU., 2015", ctx=[
                "El caso da cifras suficientes para dimensionar el negocio de McDonald's en EE. UU. sin sus cuentas. El estadounidense típico come "
                "fuera cinco veces por semana, y entre el 11 y el 12% de esas comidas se hacen en McDonald's. Un McDonald's típico de las afueras "
                "atiende a unas 1.500 personas al día y vende unos 1,7 M$ al año, y la cadena tiene 14.300 restaurantes en EE. UU. Un estudio de "
                "mercado citado en el caso situaba las ventas de la restauración rápida en EE. UU. en 183.000 M$ en 2012 y preveía 224.000 M$ para "
                "2017. El caso también muestra adónde va el crecimiento: el fast casual creció un 10,5% en 2014 frente al 6,1% de la comida rápida, "
                "mientras las ventas comparables de McDonald's caían por primera vez desde 2002. La población adulta está redondeada y el precio por "
                "visita se deduce del caso, así que los resultados son estimaciones hechas con las cifras del caso, no las ventas publicadas de "
                "McDonald's."]),
            figs=[
                dict(case=True, t="Triangulación: 23.200 M$ top-down y 24.300 M$ bottom-up, a un 5%", fig=B.ex_size_twoways("es"),
                     cap="Tres estimaciones de las ventas de McDonald's en EE. UU. en una escala, con las cifras del propio caso; los dos métodos "
                         "solo comparten el precio por visita.",
                     side=["Quedar a un 5% hace creíbles unos 24.000 M$. Contar a los 320 M de habitantes en vez de a los adultos abre un 22%: "
                           "señal de un supuesto erróneo."]),
                dict(case=True, t="TAM, SAM y SOM: McDonald's tiene la mitad de su SAM, así que debe ampliarlo", fig=B.ex_size_tam("es"),
                     cap="Ventas de la restauración rápida en EE. UU., de las cadenas de hamburguesas y de McDonald's como áreas anidadas a "
                         "escala (estimaciones con las cifras del caso), con los movimientos que amplían el SAM.",
                     side=["El SOM de una empresa establecida es lo que puede mantener. Con medio mercado de hamburguesas ganado, debe crecer con ocasiones "
                           "nuevas: desayuno todo el día, café, pollo."]),
                dict(case=True, t="Tasa de crecimiento: el mercado crece un 4,1% anual, pero va al fast casual", fig=B.ex_size_growth("es"),
                     cap="Ventas de la restauración rápida en EE. UU.: 2012 y la previsión de 2017 salen del caso (Mintel); los años intermedios se "
                         "calculan a la misma tasa.",
                     side=["Un mercado que crece no consuela si el crecimiento va a otra parte: el fast casual crece un 10,5% mientras caen las "
                           "ventas comparables de McDonald's."]),
            ],
            trap="No confundas el mercado con tus ventas: el TAM es lo que gastan todos los clientes y el SOM es tu cuota realista. Y una sola cifra "
                 "top-down construida con porcentajes supuestos es frágil; la comprobación bottom-up es lo que la hace defendible.",
            sm=["<b>Top-down</b> (población × porcentajes × frecuencia × precio) y <b>bottom-up</b> (puntos de venta × volumen × precio); una "
                "diferencia inferior al 20–30% hace creíble la cifra.",
                "<b>TAM → SAM → SOM</b> y después el crecimiento con la TCAC: McDonald's, unos 24.000 M$, tiene la mitad de su SAM en un mercado "
                "que crece un 4,1% al año."],
            rule="Dimensiónalo dos veces, desde la demanda y desde la oferta, y enuncia cada supuesto.",
        )],
    ),
]

EXS = [
    ("Quieres abrir una pizzería en un municipio de 40.000 habitantes. Ya hay 9 pizzerías, dos de ellas cadenas nacionales de reparto; un "
     "supermercado vende pizzas congeladas a 3 €; la harina, el queso y el tomate llegan de mayoristas que atienden a toda la región. Evalúa las cinco fuerzas.",
     "<ul><li><b>Nuevos entrantes: 4/5 (alta).</b> Una pizzería necesita poco capital, ninguna licencia aparte de los permisos habituales y "
     "ninguna tecnología propia; las únicas barreras son la reputación en el municipio y una buena ubicación.</li><li><b>Proveedores: 2/5 (baja).</b> "
     "Insumos básicos de varios mayoristas; cambiar es fácil.</li><li><b>Clientes: 3/5 (media).</b> Los comensales no negocian, pero cambian "
     "sin coste y comparan en las apps; la comisión de las apps es un segundo apretón del lado de los clientes.</li><li><b>Sustitutos: 4/5 "
     "(alta).</b> Pizza congelada a 3 €, hamburguesas, kebabs, cocina en casa.</li><li><b>Rivalidad: 4/5 (alta).</b> 9 rivales para 40.000 "
     "habitantes (uno por cada 4.400), dos con marca nacional y publicidad; un mercado maduro.</li></ul><p>Media (4 + 2 + 3 + 4 + 4) / 5 = "
     "<b>3,4</b>: un sector poco atractivo para una pizzería estándar. Solo conviene entrar con una diferencia clara (una ocasión o una calidad "
     "que las cadenas no cubren) y una estructura de costes que aguante las promociones de precio.</p>"),
    ("Un operador ficticio de patinetes eléctricos compartidos en Madrid se enfrenta a lo siguiente: (a) el ayuntamiento limita la flota a 3 "
     "operadores con licencia; (b) sube el precio de la electricidad; (c) los jóvenes urbanos evitan tener coche; (d) las baterías duplican su "
     "autonomía; (e) se amplían las zonas de bajas emisiones; (f) una nueva norma exige un seguro para cada trayecto. Construye el perfil "
     "estratégico y concluye.",
     "<p>(a) Político: si la empresa obtiene una de las 3 licencias, el límite frena a los rivales: <b>P, +1</b> (si la pierde, MN). (b) "
     "Económico: la carga sale más cara: <b>N, −1</b>. (c) Sociocultural: más demanda de movilidad compartida: <b>MP, +2</b>. (d) Tecnológico: "
     "menos cambios de batería, menor coste operativo: <b>P, +1</b>. (e) Ecológico: los coches salen del centro: <b>P, +1</b>. (f) Legal: coste "
     "extra por trayecto: <b>N, −1</b>.</p>"
     "<p>Suma = 1 − 1 + 2 + 1 + 1 − 1 = <b>+3</b>: un entorno favorable, condicionado a la licencia. La estrategia debe asegurar primero la "
     "licencia (el factor que pasa de +1 a −2) y trasladar al precio por minuto el coste del seguro y de la electricidad.</p>"),
    ("Un sector tiene estas cuotas de mercado: A 30%, B 25%, C 20%, D 10% y 15 pequeñas empresas con un 1% cada una. Calcula el CR4 y el HHI. "
     "¿Qué dicen sobre la rivalidad? ¿Qué ocurre si D compra C?",
     "<p>CR4 = 30 + 25 + 20 + 10 = <b>85%</b>. HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = <b>2.040</b>.</p>"
     "<p>Un sector concentrado: cuatro empresas se vigilan entre sí, así que la rivalidad tiende a ir por la marca y el servicio más que por "
     "el precio, pero una guerra de precios dañaría a todas.</p><p>Si D compra C, la nueva empresa tiene un 30%: HHI = 900 + 625 + 900 + 15 = "
     "<b>2.440</b>, 400 puntos más. La rivalidad baja (dos líderes del 30%) y la autoridad de competencia probablemente examinaría la operación "
     "con lupa.</p>"),
    ("Una empresa ficticia quiere instalar cargadores domésticos para coches eléctricos en una región con 1,2 M de hogares. El 55% tiene garaje "
     "o vivienda unifamiliar; el 8% de ellos comprará un coche eléctrico en los próximos tres años; el 70% de los compradores instala un cargador "
     "doméstico a 1.100 €. Comprobación bottom-up: 60 instaladores, cada uno con 5 instalaciones a la semana, 46 semanas al año. Dimensiona el mercado.",
     "<p><b>Top-down</b>: 1,2 M × 0,55 = 660.000 hogares × 0,08 = 52.800 compradores × 0,70 = 36.960 cargadores en tres años = 12.320 al año "
     "× 1.100 € = <b>13,6 M€ al año</b>.</p><p><b>Bottom-up</b>: 60 × 5 × 46 = 13.800 instalaciones al año × 1.100 € = <b>15,2 M€ al año</b>.</p>"
     "<p>Diferencia = 15,2 / 13,6 − 1 = 12%: creíble; se toman unos <b>14 M€ al año</b>. La cifra bottom-up mide la capacidad de los "
     "instaladores, así que debería ser la más alta. Si la empresa puede atender las dos ciudades principales (60% de los hogares), SAM ≈ "
     "8,4 M€; una cuota del 10% en el año 3 da un SOM de unos 0,8 M€.</p>"),
    ("Nombra la herramienta para cada pregunta: (a) ¿Por qué tantos de los principales fabricantes de baldosas del mundo están en Castellón? "
     "(b) ¿Es atractivo el sector español de las aerolíneas de bajo coste? (c) ¿Qué tendencias macro amenazan a un fabricante de furgonetas "
     "diésel? (d) ¿Quiénes son los rivales más cercanos de una cadena de hamburguesas gourmet?",
     "<p>(a) El <b>Diamante de Porter</b> y el clúster: factores, demanda, sectores relacionados y rivalidad en un mismo lugar.</p><p>(b) Las "
     "<b>cinco fuerzas</b>: rivalidad, poder de los clientes (comparación de precios), poder de los proveedores (fabricantes de aviones, "
     "aeropuertos) y sustitutos (la alta velocidad ferroviaria).</p>"
     "<p>(c) El <b>PESTEL</b> y el perfil estratégico: zonas de bajas emisiones, normas de CO₂ de la UE, furgonetas eléctricas, precios del "
     "combustible.</p><p>(d) Los <b>grupos estratégicos</b>: un mapa de precio frente a ámbito; sus rivales directos son las otras cadenas de "
     "hamburguesa gourmet, mientras que la comida rápida global es un grupo adyacente.</p>"),
    ("Caso McDonald's, pregunta 1: ¿qué tendencias del entorno externo de McDonald's tienen más impacto en su capacidad de mantener su ventaja "
     "competitiva? Esboza la respuesta.",
     "<p><b>Primero la conclusión</b>: las dos tendencias que más importan son el giro hacia una alimentación más sana (la amenaza más fuerte) "
     "y el pedido digital y a domicilio (la oportunidad más fuerte); los costes laborales y los nuevos rivales agudizan ambas.</p><ul><li><b>"
     "Sociocultural, MN</b>: la conciencia de salud y dieta erosiona la oferta principal; la marca es el símbolo del problema. Implicación: "
     "cambios en el menú y transparencia sobre los ingredientes.</li>"
     "<li><b>Tecnológico, MP</b>: las apps, los quioscos y las plataformas de reparto premian a quien tiene más locales y más datos. Implicación: "
     "usar la red para ganar rapidez y personalización.</li><li><b>Económico y legal, N</b>: las subidas del salario mínimo golpean un modelo "
     "intensivo en mano de obra. Implicación: automatización y menús más simples.</li><li><b>Entorno específico</b>: las cadenas de hamburguesa "
     "gourmet y de comida informal rápida se llevan a los clientes dispuestos a pagar más, y los sustitutos se multiplican en las "
     "apps de reparto.</li></ul><p><b>Por tanto</b>: la ventaja (escala, locales, rapidez, regularidad) se mantiene si lo digital la convierte "
     "en un servicio más rápido y personal y el menú responde a la tendencia de la salud.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u3-environments': 'El entorno general (político, económico, sociocultural, tecnológico, ecológico y legal) escapa al control de cualquier empresa; el específico es su sector. Se vigilan ambos con escaneo, monitorización e inteligencia competitiva, y se traducen en previsiones y escenarios.',
    'u3-pestel': 'El PESTEL cubre seis dimensiones del entorno general. El perfil estratégico fija el alcance, elige variables clave y puntúa cada una de muy negativa (MN) a muy positiva (MP); los extremos son las oportunidades y amenazas.',
    'u3-five-forces': 'Las cinco fuerzas (entrantes, proveedores, compradores, sustitutivos y rivalidad) se llevan cada una parte del valor del sector: cuanto más fuertes, menos beneficio queda.',
    'u3-diamond': 'El Diamante de Porter explica por qué las empresas de ciertos lugares lideran el mundo: condiciones de los factores, de la demanda, sectores afines y estrategia y rivalidad se refuerzan entre sí, con el gobierno y el azar desde fuera. Donde coinciden forman un clúster.',
    'u3-groups': 'Un grupo estratégico reúne empresas con estrategias similares en las dimensiones clave; las barreras de movilidad protegen sus beneficios. Los rivales más cercanos están en tu grupo y la inteligencia competitiva anticipa sus movimientos.',
    'u3-sizing': 'El tamaño de mercado se estima de arriba abajo (población, segmento, compradores, compras, precio) y de abajo arriba (puntos de venta, volumen, precio); si coinciden, la cifra es creíble. Después se acota de TAM a SAM y a SOM y se proyecta con su crecimiento.',
}
