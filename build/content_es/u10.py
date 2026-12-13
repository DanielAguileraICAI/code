"""Unidad 10: hacer que ocurra, implantación y control (M10, Mapfre en Latinoamérica).
Cada paso aplica su herramienta a Mapfre en Latinoamérica (hechos públicos; cifras en euros ilustrativas);
los ejemplos resueltos usan el caso de clase Termoibérica (plan internacional 2022-2027)."""
from svg import Svg
import bilingual.u10 as B

N = 10
TITLE = "Hacer que ocurra: implantación y control"
SHORT = "Implantación y control"

INTRO = [
    "Una estrategia vale lo que da su ejecución. Esta unidad trata la <b>implantación estratégica</b>, el módulo 10 del curso: cómo "
    "distinguir una mala estrategia de una estrategia mal ejecutada, cómo alinear la organización (las 7S de McKinsey), cómo la "
    "estructura, la gestión del cambio y el liderazgo hacen real una estrategia, y cómo los sistemas de planificación y control y el "
    "cuadro de mando integral muestran si funciona.",
    "Es la unidad con más peso en el examen. En el caso de clase Termoibérica, las 7S (2 puntos), el cuadro de mando integral (1,5), el "
    "liderazgo y el gobierno (1) y los sistemas de control (0,5) suman 5 de los 10 puntos, más parte de la pregunta integradora. Los "
    "ejemplos resueltos del final usan Termoibérica: el plan de 2022 de lograr el 30% de los ingresos fuera de Iberia en 2027 llegó al 10% "
    "en 2026, con tres filiales en pérdidas, un bonus por unidades vendidas que empujó descuentos del 30% en México y un consejo que no "
    "sabía si el proyecto iba por buen camino.",
    "El caso del curso para el módulo, aplicado en cada paso, es <b>Mapfre en Latinoamérica</b>: una aseguradora española que tuvo que "
    "adaptar su estrategia, su organización y sus controles a países muy distintos. Las preguntas son las mismas que en Termoibérica: qué "
    "decide la sede central y qué decide cada país, cómo se mide cada unidad y qué indicadores le dicen al consejo que la estrategia "
    "funciona. Los hechos sobre Mapfre son públicos; los ejemplos de país y las cifras en euros de sus diapositivas son ilustrativos.",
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


# ------------------------------------------------------------------ chapter minis (figures: bilingual/u10.py)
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


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="¿Mala estrategia o mala ejecución? La matriz formulación × implantación",
        lead="Antes de arreglar nada, hay que decidir si falló la estrategia, la ejecución o las dos.",
        mini=mini_matrix(),
        gl="Buen plan × mala ejecución = problema; plan débil × gran ejecución = rescate o ruina; ambos malos = fracaso.",
        steps=[dict(
            id="u10-matrix",
            title="Cuatro resultados y dos ajustes",
            kp="La <b>implantación estratégica</b> es el conjunto de decisiones y actividades que convierten una estrategia formulada en "
               "resultados, con tiempo y recursos limitados. La matriz formulación × implantación juzga las dos cosas por separado: si la estrategia "
               "era la adecuada para su mercado y si la organización la llevó a cabo. Al cruzar las dos respuestas salen cuatro resultados, éxito, "
               "problema, rescate o ruina y fracaso, y cada uno pide un remedio distinto; por eso el diagnóstico va antes que cualquier arreglo.",
            fig=B.fig_matrix("es"),
            ft="El marco: formulación × implantación y los dos ajustes",
            side=["Las columnas preguntan si la estrategia encaja con el mercado y las filas si la organización la ejecutó; cada eje es uno de "
                  "los dos ajustes de la derecha."],
            cap="Los cuatro resultados de formulación × implantación y los dos ajustes que necesita una estrategia, sin empresa: el caso de "
                "abajo los rellena.",
            pts=[
                ("Dos juicios, no uno", "Unos malos resultados pueden venir de una estrategia que no encaja con el mercado o de una organización que "
                 "no supo ejecutar una estrategia sensata, y los resultados por sí solos no distinguen una cosa de la otra. Por eso la matriz hace dos "
                 "preguntas, cada una con su propia evidencia: ¿es apropiada la estrategia formulada, encaja con los clientes, los rivales y la "
                 "regulación analizados en las unidades 3 y 9? ¿Y es excelente la estrategia implantada, se montaron la estructura, los sistemas y "
                 "las personas para llevarla a cabo? La formulación es trabajo de unos pocos altos directivos; la implantación implica a toda la "
                 "organización y necesita gestión y liderazgo además de análisis, y por eso las dos pueden fallar por separado."),
                ("Éxito y fracaso", "En la diagonal los dos juicios coinciden. El éxito, una estrategia apropiada bien ejecutada, es la única celda "
                 "en la que se cumplen según lo previsto los objetivos de crecimiento, valor o beneficio. El fracaso, una estrategia inapropiada mal "
                 "ejecutada, es la celda más difícil de diagnosticar, porque cada problema oculta al otro: los directivos culpan a la ejecución de lo "
                 "que es un error estratégico, o reescriben una estrategia que nunca se llegó a probar de verdad. La salida es fijar el orden: decidir "
                 "primero la estrategia y luego alinear la organización con ella mediante las 7S (10.2.1)."),
                ("Problema", "El problema es una estrategia sensata mal ejecutada: el plan encaja con el mercado, pero la organización no lo lleva a "
                 "cabo, porque las tareas clave no están asignadas, los incentivos empujan en otra dirección o a las personas les faltan habilidades. "
                 "Su peligro es la conclusión equivocada: los resultados se parecen a los de una mala estrategia, y los directivos tienen la tentación "
                 "de abandonar un buen plan en lugar de arreglar su ejecución. El remedio es organizativo, estructura, sistemas, personas y liderazgo "
                 "(10.3 a 10.6), no una estrategia nueva."),
                ("Rescate o ruina", "Rescate o ruina, que el curso también llama ruleta, es una estrategia débil ejecutada de forma excelente. Una "
                 "buena ejecución puede rescatarla, porque una organización capaz nota que el plan no funciona y lo adapta por el camino, convirtiendo "
                 "una estrategia deliberada en una emergente mejor; o puede arruinar antes a la empresa, empujándola con eficacia más lejos por el "
                 "camino equivocado. Cuál de las dos cosas ocurre depende de si la organización lee sus resultados con honestidad, y por eso esta celda "
                 "pide control estratégico (10.6.1): comprobar si siguen valiendo las premisas del plan."),
                ("Dos ajustes", "Detrás de los dos ejes están los dos ajustes que necesita toda estrategia. El ajuste estratégico une la estrategia "
                 "con el contexto externo, el mercado, los rivales y la regulación, y se comprueba con las herramientas de las unidades 3 y 9. El "
                 "ajuste organizativo une la estrategia con la estructura, los sistemas, las personas y la cultura de la empresa, y se comprueba con "
                 "las 7S. Una estrategia que rompe el primer ajuste está en la columna de la derecha; una que rompe solo el segundo está en problema."),
                ("Por qué falla la implantación", "El curso da seis causas previsibles: lleva más tiempo del previsto; las tareas clave no se definen "
                 "ni se coordinan; al personal le faltan habilidades y formación; intervienen hechos que la empresa no controla; los jefes de "
                 "departamento lideran con debilidad; y el sistema de información no sigue el avance. Abrir muchos frentes a la vez, varios países o "
                 "productos lanzados juntos, las multiplica, y por eso un despliegue por etapas es menos arriesgado que uno simultáneo. Cada causa "
                 "remite a una sección posterior de esta unidad, de la estructura (10.3.1) a los sistemas de control (10.6.1)."),
            ],
            how=["Para usar la matriz en un caso, se empieza por lo real frente a lo previsto en cada unidad y se sitúa cada unidad con una evidencia "
                 "por eje: un hecho del mercado para la columna y un hecho de la organización para la fila. La celda da el remedio: arreglar la "
                 "ejecución en problema, decidir antes la estrategia en fracaso, hacer control estratégico en rescate o ruina."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "Mapfre nació en España en 1933 como mutua de seguros; hoy es un grupo cotizado cuyo accionista mayoritario, con cerca del 70% de las "
                "acciones, es la Fundación Mapfre. Desde los años ochenta se expandió por Latinoamérica, sobre todo comprando aseguradoras locales, "
                "hasta estar presente en prácticamente todos los países de la región; Brasil se convirtió en su mayor mercado después de España, y en "
                "2024 Latinoamérica fue la región que más aportó al beneficio del grupo. El seguro se regula país por país: cada país autoriza a las "
                "aseguradoras, fija las reglas de capital y tiene su propio supervisor, las pólizas las venden agentes, corredores y bancos locales, y "
                "los resultados se obtienen en monedas locales. En Brasil Mapfre vende también en las oficinas de Banco do Brasil, en una alianza "
                "formada en 2010 y reorganizada en 2018. El caso gira en torno a cómo un grupo, con una marca y unos valores, implanta una estrategia "
                "en países tan distintos, y a cómo saber, cuando un país pierde dinero, si falla la estrategia o su ejecución. Las cifras de los "
                "países en las diapositivas son ilustrativas."]),
            figs=[
                dict(case=True, t="Ajuste estratégico: el seguro se regula y se vende país por país, y la estrategia de Mapfre está hecha para "
                                  "adaptarse a cada uno",
                     fig=B.ex_fit("es"),
                     cap="Lo que exige el mercado latinoamericano de seguros y la respuesta de Mapfre a cada exigencia, con hechos públicos del grupo.",
                     side=["Cada exigencia del mercado es local y cada respuesta también; lo común, la marca, los valores y las reglas de riesgo, es lo "
                           "que puede compartir un grupo multidoméstico."]),
                dict(case=True, t="Problema o fracaso: dos países ilustrativos de Mapfre con el mismo ratio combinado del 105% necesitan remedios "
                                  "opuestos",
                     fig=B.ex_diagnose("es"),
                     cap="Dos unidades de país ilustrativas con la misma pérdida, situadas en la matriz con una evidencia por eje.",
                     side=["Un ratio combinado por encima del 100% es una pérdida técnica (11.4.1). La cifra es la misma; la evidencia de cada eje "
                           "decide la celda, y la celda decide el remedio."]),
            ],
            trap="No hay que concluir «la estrategia ha fallado» solo por los resultados: unos malos resultados encajan igual con una mala estrategia "
                 "que con una mala ejecución. Hay que dar evidencia de los dos ejes antes de situar el caso, y situar cada unidad por separado: un "
                 "país puede estar en problema mientras otro está en fracaso.",
            sm=["Situar cada unidad: <b>éxito</b>, <b>problema</b> (buena estrategia, mala ejecución), <b>rescate o ruina</b> o <b>fracaso</b>, con "
                "una evidencia por eje.",
                "Dos ajustes: <b>estratégico</b> (estrategia ↔ mercado) y <b>organizativo</b> (estrategia ↔ estructura, sistemas, personas). Mapfre: "
                "una estrategia multidoméstica para un sector multidoméstico."],
            rule="Juzgar por separado la estrategia y su ejecución, con evidencia de cada una.",
        )],
    ),
    dict(
        title="Las 7S de McKinsey: siete piezas que deben tirar en la misma dirección",
        lead="La herramienta que el examen pide más a menudo en las preguntas de implantación: una línea por S, con evidencia del caso, y un veredicto.",
        mini=mini_7s(),
        gl="S duras (estrategia, estructura, sistemas) y blandas (estilo, personal, habilidades, valores compartidos) deben encajar con la estrategia.",
        steps=[dict(
            id="u10-7s",
            title="Siete S que deben encajar con la estrategia: Mapfre, S a S",
            kp="Las <b>7S de McKinsey</b> enumeran siete elementos de una organización que deben estar alineados para que una estrategia funcione: "
               "tres <b>duros</b>, estrategia, estructura y sistemas, y cuatro <b>blandos</b>, estilo, personal, habilidades y, en el centro, los "
               "valores compartidos. Están interconectados, de modo que un cambio en uno obliga a cambiar los demás, y una estrategia fracasa si "
               "cualquiera de ellos tira en la dirección contraria. Es la herramienta que el examen pide más a menudo en las preguntas de implantación.",
            fig=B.fig_7s("es"),
            ft="El marco: siete S alrededor de los valores compartidos",
            side=["Cada S está unida a todas las demás: si cambia una, el resto debe seguirla. Las S duras, en azul, se definen y cambian rápido; "
                  "las blandas, en morado, tardan años."],
            cap="Las 7S de McKinsey con una definición de una línea para cada S, sin empresa.",
            pts=[
                ("Siete piezas, todas conectadas", "Lo importante del modelo no es la lista sino los vínculos. Una nueva estrategia necesita una "
                 "estructura que dé a alguien el poder de llevarla a cabo, sistemas que la midan y la paguen, personas con las habilidades para hacerla "
                 "y un estilo y unos valores que la hagan sentir correcta; si una pieza se queda como estaba, tira de las demás hacia atrás. Por eso las "
                 "7S son la prueba del ajuste organizativo, el segundo eje de la matriz de 10.1.1, y por eso arreglar una S suele exigir cambiar otras "
                 "dos o tres."),
                ("Las S duras: estrategia, estructura, sistemas", "La estrategia es el plan para ganar, dónde competir y cómo; la estructura es quién "
                 "depende de quién y dónde se toman las decisiones (10.3.1); los sistemas son los procesos, la informática, los presupuestos, los KPI "
                 "y los incentivos con los que se hace y se retribuye el trabajo (10.6.1). Son fáciles de describir y una decisión de la dirección "
                 "puede cambiarlos en meses. Los sistemas merecen atención especial, porque los incentivos son la palanca más directa sobre la "
                 "conducta: un bonus que premia lo que no es gana a cualquier discurso sobre la estrategia."),
                ("Las S blandas: estilo, personal, habilidades", "El estilo es cómo se comportan, deciden y reparten su tiempo los altos directivos; el "
                 "personal es quiénes son las personas y cómo se seleccionan, se desarrollan y se retienen (el ciclo de RR. HH., 8.5.1); las "
                 "habilidades son aquello en lo que es buena la organización en su conjunto. Son más difíciles de ver y más lentas de cambiar, a menudo "
                 "años, porque viven en hábitos y carreras. Personal y habilidades se confunden con facilidad: el personal cuenta y describe a las "
                 "personas; las habilidades describen las capacidades de la organización."),
                ("Los valores compartidos en el centro", "Los valores compartidos son las creencias centrales que mantienen unidas a las otras seis; "
                 "están en el centro porque todas las demás S se leen a través de ellos. Los valores facilitan mucho la implantación cuando encajan con "
                 "la estrategia y la dificultan mucho cuando no: un valor que un día construyó la empresa, la obsesión por la perfección o por la "
                 "prudencia, puede volverse rigidez cuando la estrategia pide rapidez o adaptación local. Los valores se declaran en la misión (2.1.1), "
                 "pero la prueba es si la conducta los sigue."),
                ("Juzgar cada S y nombrar el eslabón más débil", "Una respuesta con las 7S juzga cada S frente a la estrategia, alineada o no, con "
                 "evidencia del caso, y termina con un veredicto: qué S rompe la cadena y qué cambiar primero. Cualquier S puede ser el eslabón más "
                 "débil si se argumenta, pero dos tipos aparecen a menudo: sistemas que premian conductas contrarias a la estrategia y una estrategia "
                 "tan vaga que no hay nada con lo que alinearse. Como las S duras cambian en meses y las blandas en años, el plan empieza por las duras "
                 "y sigue trabajando las blandas con el proceso de cambio de 10.4.1."),
            ],
            how=["Una pregunta de 7S se responde con una línea corta por S, siempre en el mismo orden, cada una con lo que es en el caso, la evidencia "
                 "(una cifra o una cita) y si encaja con la estrategia; después se nombra el eslabón más débil y se dice por qué. En una multinacional "
                 "se añade la pregunta en la que suele girar el caso: qué S fija el grupo para todos los países y cuáles adapta cada país."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "Mapfre dirige Latinoamérica con una sola marca y los mismos valores corporativos en todas partes, mientras sus compañías de país, la "
                "mayoría aseguradoras locales que compró, mantienen su propia dirección, sus productos y sus redes de agentes. Su visión declarada es "
                "ser la aseguradora global de confianza, y entre sus valores están la solvencia, la integridad, el servicio y la innovación; su "
                "accionista mayoritario, la Fundación Mapfre, tiene cerca del 70% de las acciones, lo que da un estilo prudente y de largo plazo. La "
                "pregunta de las 7S para el caso es si las siete piezas encajan con una estrategia de adaptación local bajo estándares de grupo. Los "
                "veredictos de las diapositivas son un juicio a partir de hechos públicos, no la evaluación de la propia Mapfre."]),
            figs=[
                dict(case=True, t="Las 7S en Mapfre: una marca y unos valores compartidos mantienen unidas a compañías de país que se adaptan a cada "
                                  "mercado",
                     fig=B.ex_7s("es"),
                     cap="Cada S de Mapfre en Latinoamérica con su evidencia: en verde lo que encaja con una estrategia de adaptación local bajo una "
                         "marca, en naranja la S que vigilar.",
                     side=["Seis S se alinean con la adaptación local; los sistemas deben servir a la vez al grupo y a cada país, y por eso son la S "
                           "que vigilar."]),
                dict(case=True, t="Juzgar cada S: Mapfre estandariza lo que da confianza y escala y adapta lo que ve el cliente; los sistemas sirven "
                                  "a dos amos",
                     fig=B.ex_7s_split("es"),
                     cap="Para cada S, lo que fija el grupo para todos los países, lo que adapta cada país y un veredicto (un juicio a partir del caso).",
                     side=["El eslabón más débil: los sistemas llevan a la vez reglas de grupo y tarifas locales, y un KPI fijado en Madrid puede "
                           "empujar a un país contra su propio mercado (10.6.1)."]),
            ],
            trap="Las 7S no son siete definiciones. Cada S se juzga frente a la estrategia con evidencia del caso, y la respuesta termina con un "
                 "veredicto. No hay que confundir el <b>personal</b> (las personas: perfiles, selección, número) con las <b>habilidades</b> (lo que "
                 "sabe hacer la organización en su conjunto).",
            sm=["S duras: <b>estrategia, estructura, sistemas</b>; S blandas: <b>estilo, personal, habilidades</b>, con los <b>valores "
                "compartidos</b> en el centro. Una línea por S con evidencia y después el eslabón más débil.",
                "Mapfre: una marca y unos valores compartidos, compañías y canales locales; los sistemas, con reglas de grupo y tarifas locales, son "
                "la S que vigilar."],
            rule="Juzgar cada S frente a la estrategia, con evidencia, y terminar con el eslabón más débil.",
        )],
    ),
    dict(
        title="La estructura sigue a la estrategia",
        lead="Cada vía de crecimiento necesita su propia estructura; una estructura heredada de la estrategia anterior bloquea en silencio la nueva.",
        mini=mini_structure(),
        gl="Crecer → funcional; integrar → centralizada; diversificar → divisiones u holding; salir fuera → división internacional y luego global.",
        steps=[dict(
            id="u10-structure",
            title="De la empresa funcional a las divisiones, los holdings y las estructuras internacionales",
            kp="La regla de Chandler es que <b>la estructura sigue a la estrategia</b>: cuando una empresa crece, se integra, se diversifica o sale "
               "al exterior, la estructura que servía a la estrategia anterior deja de funcionar y hace falta otra, funcional, divisional, holding, "
               "internacional o global. El cambio llega con retraso y no mejora los resultados por sí solo, pero una estructura que no encaja con la "
               "estrategia la bloquea en silencio.",
            fig=B.fig_structure("es"),
            ft="El marco: una estructura para cada vía de crecimiento",
            side=["Cada fila se lee de izquierda a derecha: la estrategia de crecimiento y después la estructura que pide. El recuadro de abajo a "
                  "la izquierda da los límites de la regla."],
            cap="Cada estrategia de crecimiento con la estructura que la sigue, según Chandler, sin empresa.",
            fig2=B.fig_intl("es"),
            ft2="El marco: la estructura que necesita cada estrategia internacional",
            side2=["Los mismos ejes que la matriz de internacionalización de 9.2.1; cada celda muestra el organigrama que encaja con esa estrategia."],
            cap2="Las cuatro estrategias internacionales con el organigrama que encaja con cada una, sin empresa.",
            pts=[
                ("La regla de Chandler", "Chandler estudió cómo cambiaron su organización las grandes empresas estadounidenses de principios del siglo "
                 "XX a medida que crecían, y encontró siempre la misma secuencia: una nueva estrategia creaba problemas administrativos que la "
                 "estructura anterior no podía resolver, los resultados se resentían y solo entonces se rediseñaba la estructura. La lección para un "
                 "caso es leer primero la estrategia y después preguntar si la estructura la deja funcionar: quién tiene autoridad para llevarla a "
                 "cabo, dónde se toman las decisiones y a qué distancia están quienes conocen el mercado de quienes deciden."),
                ("De la simple a la funcional", "Una empresa pequeña tiene una estructura simple: el fundador lo decide casi todo. El crecimiento en "
                 "tamaño lleva a una estructura funcional, con departamentos de producción, ventas y finanzas, que aporta especialización, economías de "
                 "escala y un control estrecho. Su debilidad aparece cuando la empresa añade productos o mercados: cada decisión que cruza funciones "
                 "sube hasta arriba, que se satura y se vuelve lenta. La integración vertical (7.2.1) mantiene una estructura funcional centralizada, "
                 "porque las etapas de una misma cadena de valor deben coordinarse desde el centro."),
                ("Divisiones y holdings", "La diversificación relacionada (7.3.1) pide una estructura multidivisional, la forma M: divisiones por "
                 "producto o mercado, cada una con sus funciones y un directivo responsable de sus resultados, bajo una sede que asigna el capital y "
                 "comparte recursos entre ellas. Da foco y una responsabilidad clara a costa de duplicar funciones y de que las divisiones compitan por "
                 "los recursos. La diversificación no relacionada lleva a un holding: empresas independientes controladas por sus resultados "
                 "financieros desde un centro pequeño, el estilo de control financiero de 10.6.1."),
                ("Salir al exterior", "La expansión internacional suele empezar con una división internacional que agrupa el negocio exterior mientras "
                 "es pequeño; encaja con la estrategia internacional, el modelo del país de origen replicado fuera. Cuando el negocio exterior crece, "
                 "la estructura debe seguir a la estrategia internacional de 9.2.1: una estrategia de estandarización global encaja con divisiones "
                 "mundiales de producto dirigidas desde la sede; una multidoméstica, con filiales por país o región con mucha autonomía; una "
                 "transnacional necesita una matriz de producto y país con derechos de decisión claros (10.5.1)."),
                ("Límites de la regla", "La regla se estudió en estrategias de crecimiento, la transición es lenta y desigual, y cambiar solo la "
                 "estructura rara vez arregla una estrategia: los sistemas, las personas y el estilo deben seguirla (10.2.1). La influencia también va "
                 "en sentido contrario, porque la estructura condiciona lo que ven los directivos y, por tanto, qué estrategias proponen. Y nunca se "
                 "debe recomendar una matriz por reflejo: da a las personas dos jefes y frena las decisiones, así que solo compensa cuando de verdad "
                 "importan a la vez el producto y el país."),
            ],
            how=["En un caso, se nombra la estrategia, su vía de crecimiento y su estrategia internacional, después la estructura que tiene la "
                 "empresa, y se dice si encajan; si no, se recomienda la estructura que sigue a la estrategia, con quién depende de quién y qué decide "
                 "cada nivel (10.5.1)."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "La organización de Mapfre cambió a la vez que su estrategia. Empezó como una única mutua de seguros en España; añadió ramos "
                "relacionados como el seguro de vida, el reaseguro (Mapfre Re), la asistencia y los grandes riesgos de empresas; y desde los años "
                "ochenta salió al exterior, sobre todo comprando aseguradoras locales en Latinoamérica. Sus informes anuales de 2018 a 2020 describen "
                "el resultado: unidades de negocio (seguros, reaseguro, asistencia y riesgos globales) cruzadas con áreas territoriales (Iberia, "
                "Latinoamérica e Internacional) y áreas regionales, con Latinoamérica dividida en Brasil, LatAm Norte (México, Centroamérica y "
                "República Dominicana) y LatAm Sur. Bajo las regiones, cada país tiene una aseguradora autorizada localmente con su propia dirección y "
                "su consejo, porque el seguro se autoriza, se supervisa y se vende país por país."]),
            figs=[
                dict(case=True, t="La estructura sigue a la estrategia: cada etapa del crecimiento de Mapfre añadió la estructura que predice "
                                  "Chandler, hasta unidades de negocio × áreas regionales",
                     fig=B.ex_structure_path("es"),
                     cap="La trayectoria de crecimiento de Mapfre en las filas de la figura de Chandler, con hechos públicos y sus informes anuales "
                         "de 2018 a 2020.",
                     side=["Los ramos relacionados pasaron a ser unidades de negocio y la expansión exterior, áreas regionales: una matriz ligera, porque "
                           "el seguro se dirige país por país."]),
                dict(case=True, t="Salir al exterior: la alta presión por adaptación local sitúa a Mapfre en la celda multidoméstica, y su "
                                  "estructura se apoya en compañías de país",
                     fig=B.ex_structure_quad("es"),
                     cap="El negocio latinoamericano de Mapfre en la matriz de internacionalización, con la evidencia de cada eje y la estructura "
                         "que la sigue.",
                     side=["La estrategia es multidoméstica y la estructura también; las funciones de grupo que comparten reaseguro, informática y "
                           "capital dan un toque transnacional."]),
            ],
            trap="No hay que recomendar una matriz por reflejo: da a las personas dos jefes y solo compensa cuando importan a la vez el producto y el "
                 "país. Y un nuevo organigrama no es un plan de implantación: los sistemas, las personas y el estilo deben seguirlo.",
            sm=["La estructura sigue a la estrategia: tamaño → funcional; integración vertical → funcional centralizada; diversificación relacionada "
                "→ divisiones; no relacionada → holding; exterior → división internacional y luego divisiones de producto, países o una matriz.",
                "Encajar con la estrategia internacional: estandarización global ↔ divisiones de producto; multidoméstica ↔ compañías de país "
                "(Mapfre); transnacional ↔ matriz."],
            rule="Primero la estrategia, después la estructura que la lleva a cabo.",
        )],
    ),
    dict(
        title="El cambio: Lewin y la resistencia",
        lead="Una nueva estrategia necesita cambio organizativo, y el cambio encuentra resistencia; la respuesta nombra las dos cosas y las planifica.",
        mini=mini_change(),
        gl="Descongelar con cifras, cambiar con las personas, recongelar con incentivos; nombrar cada resistencia y su táctica.",
        steps=[dict(
            id="u10-change",
            title="Descongelar, cambiar, recongelar y gestionar la resistencia",
            kp="Una nueva estrategia suele necesitar <b>cambio organizativo</b>. El modelo de Lewin tiene tres fases: <b>descongelación</b> (hacer "
               "sentir la necesidad del cambio), <b>cambio</b> (pasar a la nueva estructura, los nuevos sistemas y la nueva conducta) y "
               "<b>recongelación</b> (fijar la nueva forma de trabajar). La resistencia es inevitable, individual, de grupo u organizativa, y cada "
               "tipo se reduce con la táctica que le encaja.",
            fig=B.fig_change("es"),
            ft="El marco: las tres fases de Lewin, la resistencia y las tácticas",
            side=["Arriba, las tres fases. En medio, los tres niveles de resistencia que empujan en contra. Abajo, las cinco tácticas, cada una "
                  "para una resistencia concreta."],
            cap="Las tres fases de Lewin, los tres niveles de resistencia y las cinco tácticas que la reducen, sin empresa.",
            pts=[
                ("Detonante y agente", "El cambio empieza con síntomas, resultados que caen y grupos de interés que se quejan, y necesita un agente, "
                 "normalmente la alta dirección. El agente cambia cosas formales, la estructura, los procesos, los sistemas y la política de RR. HH., "
                 "y debe mover también las informales, la conducta de personas y grupos y la cultura, que no obedecen a una decisión. El cambio puede "
                 "ser gradual, mediante estrategias emergentes, o amplio y planificado, mediante estrategias deliberadas; cuanto mayor es la distancia "
                 "entre la forma de trabajar anterior y la nueva estrategia, más necesita el plan las tres fases."),
                ("Descongelación", "Nadie cambia lo que cree que funciona. La descongelación hace sentir la necesidad del cambio: muestra con cifras la "
                 "brecha entre resultados y plan, el coste de no hacer nada y lo que seguirá igual, lo que reduce el miedo a lo desconocido. Saltársela "
                 "es el error más común: anunciar una nueva estructura a personas que no ven ningún problema crea resistencia, no cambio."),
                ("Cambio", "En la fase de cambio la organización pasa a la nueva estructura, los nuevos sistemas y la nueva conducta. Funciona mejor con "
                 "una secuencia clara, empezando por las S duras que pueden cambiar rápido (10.2.1), con pruebas piloto y victorias rápidas que "
                 "demuestren que la nueva forma funciona, y con las personas afectadas participando en el diseño, para que el plan sea también suyo y "
                 "no solo de la dirección."),
                ("Recongelación", "La recongelación fija la nueva forma de trabajar, para que sobreviva cuando la atención se va a otra parte: "
                 "incentivos y KPI que premian la nueva conducta (10.6.1), rutinas, formación y acogida que la enseñan a los recién llegados, y "
                 "directivos que dan ejemplo. Sin ella la organización vuelve a sus viejos hábitos en pocos meses, y por eso el nuevo bonus y el nuevo "
                 "cuadro de mando pertenecen a esta fase."),
                ("Tres niveles de resistencia", "La resistencia individual nace de la personalidad, los hábitos, el miedo a lo desconocido y la "
                 "pérdida de derechos adquiridos. La resistencia de grupo nace de la defensa de los intereses y el poder del grupo. La resistencia "
                 "organizativa nace de la estructura actual, las rutinas de gestión y la cultura, y sobrevive a las personas que la crearon. Quienes se "
                 "resisten son grupos de interés, así que se pueden ordenar por poder, legitimidad y urgencia (2.3.1) para decidir a cuáles atender "
                 "primero."),
                ("Cinco tácticas", "El curso da cinco tácticas: información y comunicación, participación y compromiso, negociación e incentivos, "
                 "difusión rápida del cambio y apoyo de personas clave. Cada una encaja con una resistencia distinta: la información responde al miedo "
                 "a lo desconocido, la participación a un grupo que pierde control, la negociación a alguien con poder real y algo que perder, la "
                 "difusión rápida a rutinas que si no sobrevivirían en paralelo, y una persona clave respetada arrastra al resto. Una respuesta sólida "
                 "nombra cada resistencia con evidencia del caso y le da su propia táctica."),
            ],
            how=["El plan se escribe como un calendario: el detonante, las tres fases con acciones fechadas y una señal medible de avance, y una tabla "
                 "de resistencias con el nivel de cada una y la táctica y la oferta concreta que le encajan."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "Mapfre creció en Latinoamérica sobre todo comprando aseguradoras locales y convirtiéndolas en compañías Mapfre: una marca, las reglas "
                "de grupo de solvencia, riesgo e información, y el reaseguro a través del grupo, manteniendo los equipos locales y las redes de agentes "
                "que tienen a los clientes. Cada una de esas integraciones es un proceso de cambio, y sus resistencias son previsibles: los directivos "
                "de la compañía comprada, que pierden autonomía; sus agentes y corredores, que pueden llevarse a sus clientes; y su personal y sus "
                "rutinas. Las diapositivas aplican Lewin a una integración ilustrativa; los meses, los ratios y las ofertas no son los de Mapfre."]),
            figs=[
                dict(case=True, t="Descongelar, cambiar, recongelar: integrar una aseguradora comprada en Mapfre, de la brecha a los nuevos hábitos "
                                  "(plan ilustrativo)",
                     fig=B.ex_change_plan("es"),
                     cap="Las fases de Lewin en un calendario de dos años para una aseguradora comprada ilustrativa, con su ratio combinado "
                         "acercándose al del grupo.",
                     side=["La descongelación empieza con la brecha en cifras; el cambio mueve marca, reglas y sistemas; la recongelación cambia lo "
                           "que se paga, y eso mantiene el ratio en el 96%."]),
                dict(case=True, t="Resistencia y tácticas: cada grupo que pierde algo en la integración recibe la táctica que le encaja",
                     fig=B.ex_change_resist("es"),
                     cap="Cuatro resistencias a la integración, su nivel y lo que temen, y la táctica y la oferta para cada una (ilustrativo).",
                     side=["Los agentes pueden irse con sus clientes, así que reciben negociación, no una circular; los directivos que pierden "
                           "autonomía, un sitio donde se fijan las reglas."]),
            ],
            trap="No hay que saltarse la descongelación ni pararse en el cambio: sin recongelación, incentivos, KPI y rutinas, la organización vuelve "
                 "a sus viejos hábitos. Una misma táctica para todos es una respuesta débil: cada resistencia necesita la suya.",
            sm=["Descongelación (la brecha en cifras) → cambio (estructura, sistemas, conducta) → recongelación (incentivos, KPI, rutinas). "
                "Resistencia: individual, de grupo, organizativa.",
                "Tácticas: información, participación, negociación e incentivos, difusión rápida, personas clave, una por resistencia. Mapfre al "
                "integrar una aseguradora comprada: negociación para los agentes, participación para los directivos."],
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
            kp="El <b>liderazgo</b> es la capacidad de mover una organización hacia su estrategia. La gestión afronta la complejidad con planes, "
               "presupuestos y autoridad formal; el liderazgo afronta el cambio con dirección, alineamiento y motivación; una empresa necesita los "
               "dos. Una respuesta de liderazgo usa las cuatro actividades del líder, el estilo que pide la dirección estratégica y las fuentes de "
               "poder, y termina con un <b>gobierno corporativo</b> claro: roles, líneas de dependencia y quién decide qué.",
            fig=B.fig_styles("es"),
            ft="El marco: estilo, poder y las cuatro actividades del líder",
            side=["A la izquierda, el estilo que pide cada dirección estratégica; a la derecha, de dónde viene el poder; abajo, las cuatro "
                  "actividades de todo líder estratégico."],
            cap="El estilo de liderazgo según la dirección estratégica, las fuentes de poder y las cuatro actividades del líder, sin empresa.",
            fig2=B.fig_gov("es"),
            ft2="El marco: el gobierno, de los propietarios a las unidades",
            side2=["El gobierno responde a cuatro preguntas: quién tiene qué rol, quién depende de quién, quién decide qué y cómo controla el consejo."],
            cap2="Una plantilla de gobierno: propietarios, consejo, consejero delegado y sede, responsables de unidad, y los derechos de decisión "
                 "entre ellos, sin empresa.",
            pts=[
                ("Gestión y liderazgo", "La gestión y el liderazgo responden a problemas distintos. La gestión afronta la complejidad: planifica, "
                 "presupuesta, organiza y controla, con la autoridad del puesto. El liderazgo afronta el cambio: marca una dirección, alinea a las "
                 "personas con ella y las motiva, con tanta influencia como autoridad. Mucha gestión sin liderazgo da una burocracia asfixiante; mucho "
                 "liderazgo sin gestión da seguidores entusiastas y ningún control. Implantar una estrategia nueva necesita los dos, y por eso el curso "
                 "trata el liderazgo como parte de la implantación."),
                ("Las cuatro actividades del líder", "El curso da al líder estratégico cuatro actividades: marcar la dirección, leyendo el entorno y "
                 "los grupos de interés y convirtiéndolos en una visión que la gente entiende; diseñar la organización, la estructura, los sistemas y "
                 "los incentivos que la llevan a cabo (10.3 y 10.6); crear una cultura de excelencia y ética, con el ejemplo, códigos de conducta y "
                 "recompensas a la conducta correcta; y gestionar la presión política, conociendo la estructura de poder, negociando y creando "
                 "consenso. La inteligencia emocional, autoconocimiento, autocontrol, motivación, empatía y habilidad social, es lo que hace funcionar "
                 "las dos últimas."),
                ("El estilo sigue a la dirección estratégica", "Ningún estilo es el mejor en todas las situaciones. El crecimiento pide un "
                 "emprendedor, innovador y dispuesto a asumir riesgos; la cosecha o el crecimiento estable, un profesional, estable y que trabaja en "
                 "equipo y acepta cambios pequeños; la estabilidad, un conservador, eficiente y centrado en las prioridades; la supervivencia, un "
                 "visionario, fuerte, analítico, exigente y flexible con los recursos. En un caso, primero se nombra la dirección de cada negocio (las "
                 "herramientas de cartera de la unidad 4 ayudan) y después se dice si el perfil de su líder encaja con ella."),
                ("Fuentes de poder", "El poder de un líder viene del puesto, poder legítimo (la autoridad del cargo), de recompensa, coercitivo y de "
                 "información, o de la persona, poder experto (lo que sabe el líder) y referente (cuánto se identifica la gente con él). El cambio "
                 "necesita los dos tipos: el puesto da el derecho a decidir y la persona da a los demás un motivo para seguirle, lo que importa sobre "
                 "todo cuando el líder debe ganarse a gente a la que no llega la jerarquía, como el personal de un socio."),
                ("Gobierno corporativo", "El gobierno corporativo fija quién tiene qué rol, quién depende de quién, quién decide qué y cómo controlan el "
                 "resultado los propietarios y el consejo. En una multinacional la parte clave es el reparto de los derechos de decisión entre la sede y "
                 "las unidades: la sede se queda lo que da escala y confianza, como la marca, el capital, los estándares comunes y la decisión de entrar "
                 "en un mercado o salir de él; las unidades deciden lo que ve el cliente, como productos, precios, canales y contratación local. El "
                 "consejo controla con un cuadro de mando (10.7.1) y reglas claras de salida de un negocio (7.6.1)."),
            ],
            how=["En un caso, se diagnostica a cada actor frente a las actividades del líder, se dice si el estilo y el poder de cada líder encajan con "
                 "la dirección de su negocio y se propone un gobierno con roles, líneas de dependencia y derechos de decisión; se termina con cómo lo "
                 "controlará el consejo."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "El gobierno de Mapfre empieza por su propietario: la Fundación Mapfre tiene cerca del 70% de las acciones a través de Cartera Mapfre, "
                "un accionista mayoritario de largo plazo, y el resto cotiza en Madrid. El consejo de MAPFRE S.A., con consejeros independientes, "
                "supervisa una dirección de grupo en Madrid que dirige Latinoamérica mediante un área territorial y tres áreas regionales; cada "
                "compañía de país es una aseguradora autorizada localmente, con su propio consejo, que responde ante su propio supervisor. En Brasil "
                "parte del negocio se comparte con un socio: los seguros de vida, agrarios y de hogar vendidos en las oficinas de Banco do Brasil se "
                "gestionan junto con el banco. El reparto de los derechos de decisión de la diapositiva es una lectura del caso, no el reglamento "
                "interno de Mapfre, y las situaciones de país de la segunda diapositiva son ilustrativas."]),
            figs=[
                dict(case=True, t="Gobierno: un accionista mayoritario de largo plazo, un consejo de grupo, regiones y compañías de país, y lo que "
                                  "decide cada uno",
                     fig=B.ex_gov("es"),
                     cap="El gobierno de Mapfre de sus propietarios a sus compañías de país, con las decisiones que toma el grupo, cada país y el "
                         "socio bancario (una lectura del caso).",
                     side=["El grupo se queda lo que da escala y confianza: capital, riesgo, marca, entrada y salida. Los países deciden lo que ve el "
                           "cliente; el canal bancario se comparte."]),
                dict(case=True, t="El estilo sigue a la dirección: un mismo grupo necesita líderes distintos para un canal bancario que crece, una "
                                  "cartera madura de autos y una crisis de inflación",
                     fig=B.ex_styles("es"),
                     cap="Tres situaciones de país ilustrativas en la Latinoamérica de Mapfre, el líder que necesita cada una y el poder que ese "
                         "líder debe usar.",
                     side=["El grupo no puede nombrar el mismo perfil en todas partes: el líder adecuado para un país depende de si el negocio crece, "
                           "está estable o lucha por sobrevivir."]),
            ],
            trap="«El problema son las personas» es media respuesta: en las 7S el personal es una S de siete, y los nuevos líderes con la misma "
                 "estructura, los mismos incentivos y los mismos derechos de decisión caen en la misma trampa. Y el liderazgo no es solo el consejero "
                 "delegado: un caso pregunta por el consejo, el consejero delegado, los líderes de país o de proyecto y cómo se relacionan.",
            sm=["Actividades del líder: dirección, organización, cultura y ética, presión política. El estilo sigue a la dirección: emprendedor "
                "(crecimiento), profesional (cosecha), conservador (estabilidad), visionario (supervivencia); poder del puesto o de la persona.",
                "Gobierno: roles, líneas de dependencia, derechos de decisión, control del consejo. Mapfre: una fundación tiene cerca del 70%; el "
                "grupo decide capital, riesgo y marca, y los países lo que ve el cliente."],
            rule="Nombrar al líder, la línea de dependencia y los derechos de decisión.",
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
            kp="Los <b>sistemas de planificación y control</b> fijan objetivos, asignan recursos y comparan los resultados con el plan para corregir "
               "las desviaciones. Cada unidad se dirige como un <b>centro de responsabilidad</b> acorde con lo que controla su directivo, costes, "
               "ingresos, beneficios, inversión o gasto discrecional, y se mide en consecuencia. Como las personas entregan aquello por lo que se las "
               "mide, un KPI mal elegido las empuja a actuar contra la estrategia.",
            fig=B.fig_control("es"),
            ft="El marco: cinco centros de responsabilidad",
            side=["Hacia abajo el directivo controla más, costes, luego ingresos, luego capital, y la medida se amplía del coste al beneficio y al "
                  "ROI (5.6.1)."],
            cap="Cinco centros de responsabilidad, lo que controla cada directivo y por lo que se le mide, y una unidad típica de cada tipo, sin "
                "empresa.",
            fig2=B.fig_control_styles("es"),
            ft2="El marco: cómo controlar y por qué importa la medida",
            side2=["Arriba, el ciclo de control, cuatro formas de controlar y dos estilos de planificación. Abajo, el KPI guía la conducta, y tres "
                   "errores hacen que guíe la equivocada."],
            cap2="El ciclo de control con sus dos niveles, cuatro formas de controlar, dos estilos de planificación y los tres errores al fijar "
                 "objetivos, sin empresa.",
            pts=[
                ("El ciclo de control", "El control es un ciclo: planificar, ejecutar, medir, comparar con el plan y corregir. Funciona a dos niveles. "
                 "El control de la implantación mira atrás y pregunta si el plan se está ejecutando como se pretendía; el control estratégico mira "
                 "adelante y pregunta si siguen valiendo las premisas del plan, el mercado, los rivales y la regulación. Una empresa que solo hace el "
                 "primero puede ejecutar a la perfección una estrategia muerta, la celda de rescate o ruina de 10.1.1."),
                ("Cuatro formas de controlar", "El curso distingue la supervisión directa, en la que unas pocas personas toman o revisan las "
                 "decisiones, que funciona en empresas pequeñas o en una crisis; los sistemas culturales, en los que la selección, la socialización y "
                 "las recompensas llevan a las personas a controlarse a sí mismas; los objetivos de desempeño, KPI que dejan a la unidad libre para "
                 "elegir cómo pero la atan a las cifras; y los mercados internos, en los que las unidades se compran y se venden entre sí a precios "
                 "acordados. Las grandes multinacionales combinan las tres últimas: una cultura compartida, objetivos por unidad y precios internos "
                 "para los servicios compartidos."),
                ("Planificación estratégica o control financiero", "Dos estilos de planificación describen la relación del centro con sus unidades. En "
                 "la planificación estratégica el centro participa en la redacción de los planes, asigna los recursos y controla cómo se ejecuta la "
                 "estrategia, con menos autonomía y más apoyo para las unidades; encaja con negocios relacionados que comparten recursos. En el control "
                 "financiero cada unidad redacta su propio plan y responde estrictamente de sus resultados financieros, con mucha autonomía y bonus "
                 "altos; encaja con una cartera de negocios no relacionados, el holding de 10.3.1."),
                ("Centros de responsabilidad", "Una unidad es un centro de costes si su directivo controla solo los costes (se mide por coste por "
                 "unidad, defectos, eficiencia); un centro de ingresos si controla las ventas pero no los precios ni los costes (volumen o valor de "
                 "ventas); un centro de beneficios si controla precios y costes (margen operativo); un centro de inversión si además decide sus "
                 "inversiones (ROI = beneficio / capital empleado, comparado con el coste del capital); y un centro de gasto discrecional si es una "
                 "función de apoyo cuyo resultado es difícil de medir (crecimiento de su presupuesto). La regla es medir a cada directivo por lo que de "
                 "verdad controla: quien responde de una cifra que no puede mover no aprende nada de ella."),
                ("Se obtiene lo que se mide", "Un KPI no es neutral: dice a las personas qué importa, y ellas lo entregan. El curso nombra tres "
                 "errores: una medida inadecuada, fácil de contar más que importante, como el volumen en lugar del margen; un nivel inadecuado, tan "
                 "alto que se ignora o tan bajo que se cumple sin esfuerzo; y una competencia interna excesiva, rankings que no dan a las unidades "
                 "ningún motivo para compartir. El diseño de la retribución (8.6.1) sigue la misma lógica: premiar lo que necesita la estrategia y "
                 "comprobar qué conducta premiará un indicador antes de adoptarlo."),
            ],
            how=["En un caso, se clasifica cada unidad como centro de responsabilidad según lo que controla su directivo, se comprueba si su KPI y su "
                 "bonus encajan con ese centro y con la estrategia, y se calcula con las cifras del caso qué premia el KPI actual; después se propone "
                 "la medida corregida."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "Cada compañía de país de Mapfre fija sus propias tarifas, suscribe sus propios riesgos y mantiene el capital que exige su supervisor "
                "local; el grupo fija reglas comunes de solvencia, riesgo e información y lee todos los resultados en euros. Eso concreta las "
                "preguntas de control: qué tipo de centro de responsabilidad es cada unidad, por qué se debe pagar al director de país de una "
                "aseguradora cuando el volumen de primas es fácil de comprar con precios bajos, y cómo juzgar a un país cuya moneda cae frente al euro, "
                "como han hecho el peso argentino y el real brasileño en los últimos años. Las unidades, las carteras de pólizas y los tipos de cambio "
                "de las diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="Centros de responsabilidad: una compañía de país de Mapfre fija sus tarifas y mantiene su propio capital, así "
                                  "que es un centro de inversión",
                     fig=B.ex_centres("es"),
                     cap="Los cinco centros de responsabilidad con una unidad ilustrativa de Mapfre de cada tipo y la medida que le encaja.",
                     side=["La compañía de país controla costes, ingresos y su propio capital, así que se mide por la rentabilidad de ese capital; un "
                           "ramo dentro de ella es un centro de beneficios."]),
                dict(case=True, t="Se obtiene lo que se mide: un bonus por crecimiento de primas premia una bajada de precios del 10% que convierte "
                                  "5 M€ de beneficio en 6 M€ de pérdida",
                     fig=B.ex_bonus("es"),
                     cap="Dos opciones para una cartera de autos ilustrativa: el bonus por crecimiento de primas paga más por la que pierde dinero.",
                     side=["Las primas bajan por póliza pero los siniestros siguen al número de pólizas: crecer barato lleva el ratio combinado por "
                           "encima del 100% (11.4.1). Hay que medir el ratio."]),
                dict(case=True, t="Medir lo que controla el directivo: una caída del 30% de la moneda recorta un 30% el resultado en euros aunque "
                                  "el país cumplió el plan",
                     fig=B.ex_fx("es"),
                     cap="Una compañía de país ilustrativa con el mismo resultado en moneda local dos años seguidos y una moneda que pierde un 30% "
                         "frente al euro.",
                     side=["El director del país controla el resultado local, no el tipo de cambio: hay que juzgar al país en moneda local y dejar "
                           "el riesgo de conversión al grupo."]),
            ],
            trap="Un KPI fácil de medir (unidades vendidas, primas emitidas, cuentas abiertas) no es necesariamente el que importa. La banca minorista "
                 "de Wells Fargo es el caso real clásico: unos objetivos agresivos de venta cruzada llevaron a los empleados a abrir millones de "
                 "cuentas que los clientes no habían pedido, un escándalo que estalló en 2016. Siempre hay que preguntar qué conducta premiará el "
                 "indicador.",
            sm=["Centros: costes, ingresos, beneficios, inversión (ROI), gasto discrecional; medir a cada directivo por lo que controla. El control "
                "de la implantación mira atrás; el estratégico, adelante.",
                "Errores al fijar objetivos: medida inadecuada, nivel inadecuado, competencia interna. Mapfre: cada país es un centro de inversión, "
                "pagado por el ratio combinado, no por el crecimiento de primas, en moneda local."],
            rule="Medir a cada directivo por lo que controla y por lo que necesita la estrategia.",
        )],
    ),
    dict(
        title="El cuadro de mando integral y el mapa estratégico",
        lead="Cuatro perspectivas, pocos objetivos con metas y las flechas de causa y efecto que lo convierten en una estrategia.",
        mini=mini_bsc(),
        gl="Aprendizaje → procesos → clientes → financiera: objetivos con indicador, meta y acción, unidos por causa y efecto.",
        steps=[dict(
            id="u10-bsc",
            title="Un cuadro de mando y un mapa estratégico que muestran si la estrategia funciona",
            kp="El <b>cuadro de mando integral</b> (Balanced Scorecard, Kaplan y Norton) traduce la estrategia en objetivos, indicadores, metas y "
               "acciones en cuatro perspectivas: <b>financiera</b>, <b>clientes</b>, <b>procesos internos</b> y <b>aprendizaje y crecimiento</b>. "
               "El <b>mapa estratégico</b> une los objetivos con flechas de causa y efecto desde las personas y los sistemas, abajo, hasta los "
               "resultados financieros, arriba, para que el consejo vea no solo si la estrategia rinde sino por qué.",
            fig=B.fig_bsc("es"),
            ft="El marco: cuatro perspectivas unidas por causa y efecto",
            side=["Cada perspectiva responde a una pregunta, y la flecha dice que las de abajo impulsan las de arriba. Cada objetivo necesita las "
                  "cuatro columnas de la derecha."],
            cap="Las cuatro perspectivas del cuadro de mando integral con sus preguntas e indicadores típicos, y las cuatro columnas de cada "
                "objetivo, sin empresa.",
            pts=[
                ("Por qué equilibrar", "Los resultados financieros son indicadores retrasados: dicen lo que ya ha pasado y llegan tarde para "
                 "corregirlo. El cuadro de mando los equilibra con indicadores no financieros y adelantados, sobre clientes, procesos, personas y "
                 "sistemas, que se mueven antes y explican los resultados financieros que vendrán. También equilibra el corto plazo con el largo, y la "
                 "visión de los accionistas con la de los clientes y los empleados; por eso al menos la mitad de los indicadores de un buen cuadro de "
                 "mando son no financieros."),
                ("Perspectiva financiera", "Responde a cómo ven la estrategia los accionistas: crecimiento de los ingresos, márgenes, rentabilidad de "
                 "los activos o de los fondos propios (5.6.1) y productividad. Está en lo alto del mapa porque todos los demás objetivos deberían acabar "
                 "notándose aquí; un objetivo que no lleva a ningún resultado financiero o le falta un eslabón o no es estratégico."),
                ("Perspectiva de clientes", "Responde a cómo ven los clientes a la empresa, en los segmentos a los que apunta la estrategia: cuota de "
                 "mercado, captación, retención, satisfacción y rentabilidad por cliente. Convierte la propuesta de valor en resultados medibles, así "
                 "que debe seguir a la estrategia competitiva de la unidad 6: un líder en costes y un diferenciador no miden lo mismo."),
                ("Procesos internos", "Responde a en qué pocos procesos debe destacar la empresa para cumplir los objetivos de clientes: plazos de "
                 "entrega, defectos, peso de las ventas de productos nuevos y tiempo de desarrollo, y en servicios la rapidez y la calidad del propio "
                 "servicio. Son las actividades de la cadena de valor (4.2.1) donde se construye la ventaja, medidas mientras ocurren y no después."),
                ("Aprendizaje y crecimiento", "Responde a cómo sigue mejorando la empresa: las habilidades, los sistemas de información y la cultura de "
                 "los que dependen los procesos, medidos con la satisfacción y la retención del personal, la formación, las sugerencias aplicadas y la "
                 "información disponible para quien la necesita. Está en la base del mapa porque todo lo demás se apoya en ella, y es la perspectiva "
                 "que más a menudo se deja vacía."),
                ("El mapa estratégico y las cuatro columnas", "El mapa estratégico dibuja los objetivos de las cuatro perspectivas con flechas que se "
                 "leen «si esto mejora, aquello mejora», del aprendizaje a los procesos, a los clientes y a los resultados financieros; sin las flechas "
                 "el cuadro de mando es un panel de indicadores, no una estrategia. Después cada objetivo recibe las cuatro columnas del curso: el "
                 "objetivo, su indicador, una meta numérica con fecha, como un objetivo SMART (2.2.1), y la acción que la moverá. Hay que mantenerlo "
                 "corto, uno o dos objetivos por perspectiva, y atar a él los incentivos de 10.6.1."),
            ],
            how=["En un caso, el mapa se construye desde abajo: qué deben aprender las personas y los sistemas, en qué procesos hay que destacar, qué "
                 "deben ver los clientes y qué resultados se siguen. Cada objetivo lleva un indicador, el valor de hoy calculado con el caso, una meta "
                 "con fecha y una acción, y se dice qué corrige el cuadro de mando en el sistema de control actual."],
            case=dict(name="Mapfre en Latinoamérica", ctx=[
                "En una aseguradora la parte financiera del mapa está bien definida: el ratio combinado, siniestros más gastos sobre primas, dice si la "
                "suscripción gana dinero (11.4.1), y la rentabilidad del capital que debe mantener cada país dice si el negocio vale ese capital. Lo "
                "que los mueve es menos visible: tarificar bien cada riesgo, retener a los buenos clientes, pagar rápido los siniestros, y agentes y "
                "empleados del banco que venden los productos adecuados. El cuadro de mando de las diapositivas es uno ilustrativo para una compañía de "
                "país de Mapfre: su ratio combinado del 96% es el 68% + 28% del ejemplo resuelto 6, y las demás cifras son ilustrativas."]),
            figs=[
                dict(case=True, t="Mapa estratégico: en una compañía de país ilustrativa de Mapfre, agentes formados y siniestros rápidos llevan a "
                                  "la retención y a un ratio combinado menor",
                     fig=B.ex_bsc_map("es"),
                     cap="Un mapa estratégico ilustrativo para una compañía de país de Mapfre: cada recuadro es un objetivo con su indicador y su "
                         "meta; las flechas se leen «si esto mejora, aquello mejora».",
                     side=["De abajo arriba: datos de tarificación, agentes formados y siniestros digitales mueven los procesos; estos retienen "
                           "clientes, y retención y tarifas bajan el ratio."]),
                dict(case=True, t="Metas con cifras: bajar el ratio combinado del 96% al 94% suma 10 M€ y sube la rentabilidad del capital local "
                                  "del 11,3% al 15%",
                     fig=B.ex_bsc_base("es"),
                     cap="Cada indicador del cuadro de mando ilustrativo con el valor de hoy calculado, la meta y el cambio que pide.",
                     side=["Dos puntos de ratio combinado sobre 500 M€ de primas son 10 M€ de beneficio técnico; tras un impuesto del 25%, son 3,75 "
                           "puntos de rentabilidad sobre 200 M€ de capital."]),
            ],
            trap="Un cuadro de mando no es una lista de KPI en cuatro cajas. Sin metas, fechas y vínculos de causa y efecto es un panel de "
                 "indicadores, no una estrategia. Hay que mantenerlo corto y que al menos la mitad de los indicadores sean adelantados y no "
                 "financieros.",
            sm=["Cuatro perspectivas: financiera, clientes, procesos internos, aprendizaje y crecimiento; cada objetivo con indicador, meta y fecha, "
                "y acción. Mapa estratégico: aprendizaje → procesos → clientes → financiera.",
                "Cuadro de mando de un país de Mapfre: ratio combinado 96% → 94% y rentabilidad del capital 11,3% → 15% arriba, movidos por la "
                "retención, los siniestros rápidos, los datos de tarificación y los agentes formados."],
            rule="Objetivos unidos de abajo arriba por causa y efecto, cada uno con meta y fecha.",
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
