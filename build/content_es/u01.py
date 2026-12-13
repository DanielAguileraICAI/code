"""Unidad 1: el caso de examen, mapa y método. (Unidad modelo: las demás siguen esta estructura.)"""
from svg import Svg
import bilingual.u01 as B

N = 1
TITLE = "El caso de examen: mapa y método"
SHORT = "Mapa del caso"

INTRO = [
    "El examen final de CODE es un <b>caso práctico</b>: una empresa (a menudo ficticia, como Termoibérica), anexos con cifras y "
    "varias preguntas que piden aplicar las herramientas de la asignatura al caso, más alguna pregunta de teoría. Vale el 40% de la nota "
    "final y hay que sacar al menos un 5 sobre 10.",
    "Esta unidad es el mapa. Muestra dónde encaja cada herramienta en el proceso estratégico, cómo se traduce tu marco de consultoría "
    "(mercado, competencia, clientes, empresa, rentabilidad, salida al mercado y riesgos) a las herramientas de CODE, cómo leer los anexos "
    "y cómo escribir una respuesta que puntúe: conclusión, argumentos apoyados en cifras del caso y recomendación. Cada método se explica primero y después se aplica a un caso de la "
    "asignatura: El Bulli (módulo 1) para qué es la estrategia y sus niveles, McDonald's (módulo 2) para el árbol de factores, los anexos "
    "y la respuesta.",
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



# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="El proceso estratégico: análisis, formulación, implantación",
        lead="Cada herramienta de la asignatura vive en una de tres fases; situar la pregunta en su fase te dice qué herramienta usar.",
        mini=mini_process(),
        gl="Análisis (¿dónde estamos?) → formulación (¿adónde vamos y cómo?) → implantación (¿cómo, y con qué control?).",
        steps=[dict(
            id="u1-process",
            title="Qué es la estrategia: tres fases y un ciclo",
            kp="Una <b>estrategia</b> es el conjunto de decisiones que llevan a una empresa de donde está a donde quiere estar, con una ventaja "
               "sobre sus rivales que perdure. La <b>dirección estratégica</b> convierte esas decisiones en un proceso de tres fases: "
               "<b>análisis</b> (¿dónde estamos?), <b>formulación</b> (¿adónde queremos ir y cómo?) e <b>implantación</b> (¿cómo llegamos y "
               "mantenemos el rumbo?), bajo una misión y unos objetivos que marcan la dirección y con el control cerrando el ciclo. Cada "
               "herramienta de la asignatura vive en una fase, así que situar la pregunta del caso en su fase es el primer paso de cualquier respuesta.",
            fig=fig_process(),
            ft="El marco: tres fases bajo la misión, cerradas por el control",
            side=["De izquierda a derecha: cada fase responde a su pregunta con sus herramientas. La misión marca la dirección desde arriba; "
                  "el bucle rojo lleva los resultados al análisis."],
            cap="El proceso estratégico con las herramientas de la asignatura en cada fase, dibujado sin empresa: el caso de abajo lo rellena.",
            pts=[
                ("Misión y objetivos", "Por encima de las tres fases están la misión, la visión y los valores, que dicen para qué existe la "
                 "empresa, y los objetivos, que convierten ese propósito en metas con una cifra y una fecha (2.1.1, 2.2.1). Son la vara de medir "
                 "de todo lo que hay debajo: una opción que gana dinero pero traiciona la misión es una mala estrategia, y un objetivo que el "
                 "análisis demuestra inalcanzable hay que reescribirlo antes de juzgar cualquier estrategia con él."),
                ("Análisis", "El análisis pregunta dónde está la empresa. Fuera, lee el entorno general y el sector (PESTEL, cinco fuerzas, grupos "
                 "estratégicos, unidad 3); dentro, busca qué hace mejor que sus rivales y qué le falta (cadena de valor, VRIO, carteras, unidad 4), "
                 "con los números de la unidad 5 para medir ambas cosas. Termina en un DAFO (4.1.1), el puente hacia la fase siguiente, porque "
                 "cruzar fortalezas y debilidades con oportunidades y amenazas produce las opciones entre las que elegir. Un análisis que enumera "
                 "hechos sin decir qué significan para la decisión no ha terminado su trabajo."),
                ("Formulación", "La formulación elige entre esas opciones: dónde compite la empresa y cómo crece (estrategia corporativa, "
                 "unidades 7 y 9), cómo gana cada negocio a sus rivales (estrategia competitiva, unidad 6) y cómo ayudan la tecnología, la "
                 "sostenibilidad y el talento (unidad 8). Una buena formulación elige una opción y renuncia a las demás, y se puede rastrear hasta "
                 "el análisis: aprovecha una fortaleza, responde a una amenaza o cierra una carencia que reveló el DAFO. El paso 1.2.1 muestra los "
                 "tres niveles en los que se toman estas decisiones."),
                ("Implantación", "La implantación hace real la estrategia elegida mediante la estructura, las personas, los sistemas, la cultura y "
                 "el liderazgo (unidad 10; las 7S en 10.2.1). Es donde fracasan la mayoría de las estrategias, porque una buena elección ejecutada "
                 "por una organización pensada para la anterior da los mismos resultados que una mala elección. La matriz formulación × "
                 "implantación (10.1.1) separa las dos causas, y la diferencia importa en un caso: una pide una estrategia nueva, la otra arreglar "
                 "cómo se ejecuta la actual."),
                ("Control", "El control compara lo ocurrido con lo que prometían los objetivos y devuelve la diferencia al inicio: un nuevo "
                 "análisis y, si hace falta, una nueva formulación. Necesita indicadores fijados de antemano, financieros y no financieros, que es "
                 "lo que ordena el cuadro de mando integral (10.7.1). El ciclo es lo que convierte la estrategia en un proceso y no en un plan "
                 "escrito una vez: el entorno cambia, la empresa aprende y la estrategia se revisa."),
            ],
            how=["Para usar el marco en un caso, sitúa cada pregunta en su fase antes de responder: «¿qué tendencias importan?» es análisis, "
                 "«¿qué debe hacer?» es formulación, «¿por qué no funciona el plan?» es implantación y control. La fase te dice qué herramientas "
                 "abrir, qué puedes dar por hecho de preguntas anteriores y cómo debe terminar la respuesta: con un diagnóstico, una elección o una "
                 "corrección."],
            case=dict(name="El Bulli", ctx=[
                "El Bulli, el restaurante del chef Ferran Adrià en Cala Montjoi, cerca de Roses, en la Costa Brava, fue elegido mejor restaurante "
                "del mundo cinco veces en los años 2000 y tuvo tres estrellas Michelin. Abría alrededor de medio año, solo para cenas, y servía a "
                "unos cincuenta comensales por noche un menú degustación de decenas de pequeños platos, con creaciones nuevas cada temporada; el "
                "resto del año el equipo creaba en un taller de Barcelona. La demanda era enorme, unos dos millones de solicitudes de reserva para "
                "unas 8.000 plazas por temporada, y aun así el restaurante no se pagaba solo: la empresa vivía de libros, conferencias y asesorías "
                "a empresas de alimentación. En 2011 cerró como restaurante y se convirtió en una fundación dedicada a la creatividad. La "
                "asignatura lo usa para hacer las tres preguntas de toda estrategia: ¿dónde estamos?, ¿adónde queremos ir? y ¿cómo llegamos?"]),
            figs=[
                dict(case=True, t="El proceso aplicado: las tres preguntas de El Bulli en la asignatura son sus tres fases",
                     fig=B.ex_bulli_process("es"),
                     cap="El proceso estratégico de El Bulli hasta 2011, leído del caso: cada fase responde a una de las preguntas de la asignatura.",
                     side=["El diagnóstico es la paradoja del caso: unas 250 solicitudes por plaza y, aun así, un restaurante que pierde dinero. La "
                           "elección de 2011 la resuelve sin tocar la misión."]),
                dict(case=True, t="Formulación: el DAFO de El Bulli abre tres opciones y la misión elige una", fig=B.ex_bulli_options("es"),
                     cap="El DAFO de El Bulli antes de 2011 y tres opciones que abre, comprobadas frente a la misión y al dinero (las opciones son "
                         "una lectura del caso, no datos del caso).",
                     side=["Solo la opción C pasa la prueba de la misión sin las pérdidas de la A; su pregunta abierta, la financiación, pasa a la "
                           "implantación. El DAFO y sus cruces se ven en 4.1.1."]),
            ],
            trap="No recomiendes una estrategia sin decir por qué (análisis), ni la dejes sin decir cómo se lleva a cabo y cómo se mide "
                 "(implantación y control). Describir las fases sin situar el caso en ellas puntúa como una definición.",
            sm=["Análisis → formulación → implantación, con la misión y los objetivos arriba y el control cerrando el ciclo.",
                "El Bulli: las tres preguntas de la asignatura (dónde estamos, adónde ir, cómo llegar) son las tres fases."],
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
            kp="La estrategia se decide en tres <b>niveles</b> que responden a preguntas distintas. La estrategia <b>corporativa</b> decide en qué "
               "negocios y mercados está la empresa y cómo se reparten los recursos entre ellos; la estrategia <b>competitiva</b> (de negocio) "
               "decide cómo gana cada negocio a sus rivales; la estrategia <b>funcional</b> decide cómo cada área (operaciones, marketing, "
               "personas, finanzas) apoya esa forma de competir. Distinguirlas importa porque cada nivel tiene sus herramientas, y una respuesta "
               "dada en el nivel equivocado no responde a la pregunta.",
            fig=B.fig_levels("es"),
            ft="El marco: tres niveles, cada uno con su pregunta y sus herramientas",
            side=["Lee cada fila de izquierda a derecha: el nivel, su pregunta, las decisiones que toma y sus herramientas. Cada nivel enmarca al "
                  "de debajo y depende de él."],
            cap="Los tres niveles de la estrategia con la pregunta que responde cada uno, dibujados sin empresa: el caso de abajo los rellena.",
            pts=[
                ("Estrategia corporativa", "El nivel corporativo mira la empresa como una cartera: en qué sectores y países está, si crecer, "
                 "integrarse, diversificar o salir, y cómo se reparten el dinero y el talento entre los negocios. Sus herramientas son Ansoff y los "
                 "métodos de crecimiento (7.1.1, 7.4.1), la integración vertical (7.2.1), la diversificación (7.3.1), las matrices de cartera "
                 "(4.5.1, 4.6.1) y la estrategia internacional (unidad 9). Se decide arriba, y su prueba es si el conjunto vale más que los "
                 "negocios por separado."),
                ("Estrategia competitiva", "El nivel competitivo trabaja dentro de un negocio: cómo gana más que sus rivales, con un coste más bajo "
                 "o con algo único por lo que el cliente paga, en todo el mercado o en un nicho (6.1.1). Sus herramientas son las estrategias "
                 "genéricas de Porter, el reloj de Bowman y el océano azul (unidad 6), apoyadas en la cadena de valor y el VRIO (unidad 4). Como "
                 "se fija negocio a negocio, un grupo con varios negocios puede llevar una estrategia competitiva distinta en cada uno, y no debe "
                 "imponer una sola a todos."),
                ("Estrategia funcional", "El nivel funcional convierte la forma de competir en lo que cada área hace cada día: qué fabrica "
                 "operaciones y cómo, qué promete marketing, a quién contrata RR. HH. y cómo le paga, cómo lo financia todo finanzas. Las "
                 "decisiones funcionales son donde la estrategia se hace visible y donde está la mayor parte de su coste. También son el primer "
                 "sitio donde mirar cuando una estrategia que parece correcta sobre el papel no da resultados (7S, 10.2.1; control, 10.6.1)."),
                ("Cómo encajan los niveles", "Cada nivel enmarca al de debajo y depende de él: la elección corporativa de un negocio fija el "
                 "terreno, la estrategia competitiva fija en qué hay que ser excelente y las funciones deben cumplir exactamente eso. El encaje "
                 "funciona en los dos sentidos. Una diferenciación ejecutada por funciones pensadas para el bajo coste fracasa, y un negocio cuyas "
                 "funciones cumplen la estrategia con un coste que no recupera necesita una respuesta del nivel de arriba. En un caso, comprueba la "
                 "cadena de arriba abajo."),
            ],
            how=["Para usar el marco, fíjate en el verbo de la pregunta: entrar, comprar, salir o crecer apuntan al nivel corporativo; competir, "
                 "posicionarse o ganar, al competitivo; organizar, contratar, pagar o medir, al funcional. Responde en ese nivel con sus "
                 "herramientas y comprueba en una línea que los niveles de arriba y de abajo son coherentes con tu respuesta."],
            case=dict(name="El Bulli", ctx=[
                "El Bulli era más que un restaurante. Alrededor del comedor de Cala Montjoi la empresa tenía un taller creativo en Barcelona, "
                "publicaba libros sobre sus platos, daba conferencias y asesoraba a empresas de alimentación, y buena parte de sus ingresos venía "
                "de estas actividades y no del restaurante. El restaurante competía solo por singularidad: un menú degustación con creaciones "
                "nuevas cada temporada para unos pocos miles de gastrónomos al año, con una demanda muy superior a sus plazas y un gran equipo de "
                "cocina, muchos de ellos en prácticas. En 2011 la empresa tomó la decisión más grande de todas, dejar de servir cenas y ser una "
                "fundación, que cambió todos los niveles a la vez."]),
            figs=[
                dict(case=True, t="Tres niveles en El Bulli: una cartera pequeña, una forma de ganar y funciones pensadas para crear",
                     fig=B.ex_bulli_levels("es"),
                     cap="El Bulli antes de 2011 en cada nivel, según el caso: el restaurante era un negocio dentro de una cartera pequeña.",
                     side=["La fila corporativa explica la paradoja de 1.1.1: el restaurante daba la fama, y los otros negocios daban los ingresos "
                           "que lo mantenían abierto."]),
                dict(case=True, t="Cómo encajan los niveles: unas funciones pensadas para crear costaban más de lo que ingresaba el menú, y la "
                                  "solución fue corporativa",
                     fig=B.ex_bulli_fit("es"),
                     cap="Una elección competitiva seguida hasta las funciones y su coste, y de vuelta arriba hasta la respuesta corporativa.",
                     side=["El encaje funcionó perfectamente hacia abajo y aun así falló en el dinero: un nivel solo se juzga con los demás, y por "
                           "eso la respuesta de 2011 fue corporativa."]),
                dict(case=True, t="Leer el verbo: cinco preguntas sobre El Bulli ordenadas por nivel", fig=B.ex_bulli_triage("es"),
                     cap="Cinco preguntas que un examen podría hacer sobre El Bulli, cada una en su nivel; el nivel te dice qué unidad y qué "
                         "herramienta abrir.",
                     side=["El precio es competitivo porque forma parte de la posición (reloj de Bowman, 6.4.1); dejar las cenas es corporativo "
                           "porque cambia los negocios en los que está la empresa."]),
            ],
            trap="La estrategia competitiva se fija para cada negocio, no para el grupo: un grupo puede llevar un negocio con bajo coste y otro con "
                 "diferenciación. Y una pregunta corporativa (entrar, comprar, cerrar) no se responde con una estrategia competitiva: necesita el "
                 "negocio, el modo y el encaje con el resto del grupo.",
            sm=["<b>Corporativa</b>: en qué negocios y países; <b>competitiva</b>: cómo gana cada negocio; <b>funcional</b>: cómo lo apoya cada área.",
                "El Bulli: una cartera pequeña, un restaurante con enfoque en diferenciación y funciones pensadas para crear; 2011 fue una "
                "decisión corporativa."],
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
            kp="Un caso de consultoría empieza con un <b>árbol de factores</b>: la pregunta en la raíz, dividida en ramas que no se solapan y que "
               "juntas cubren todo lo que podría explicar la respuesta (MECE): mercado, competencia, clientes, empresa, cartera, rentabilidad, "
               "crecimiento y ejecución. CODE pide el mismo razonamiento con los nombres de la asignatura: cada rama tiene una herramienta que la "
               "convierte en argumento, y nombrarla y aplicarla es parte de la nota.",
            fig=fig_tree(),
            ft="El marco: cada rama del árbol de factores y su herramienta",
            side=["Cada fila es una rama del árbol, la herramienta de la asignatura que la analiza y la unidad que la explica. La unidad 12 "
                  "(12.1.1 a 12.8.1) da un árbol por tipo de caso."],
            cap="Las ramas de un árbol de factores de consultoría y la herramienta de CODE para cada una, dibujadas sin empresa: el caso de abajo "
                "las rellena.",
            pts=[
                ("La raíz: la pregunta", "El árbol parte de la pregunta exacta del caso, escrita como decisión (¿debe la empresa hacer X?) o como "
                 "problema (¿por qué caen los beneficios?). Una raíz precisa decide qué ramas importan: una pregunta sobre entrar en un mercado "
                 "empieza por el mercado y la competencia, una sobre beneficios que caen empieza por el árbol de rentabilidad. Reescribir la "
                 "pregunta en una línea antes de dibujar nada es la forma más barata de no responder a otra distinta."),
                ("Ramas MECE", "Las ramas deben ser mutuamente excluyentes, para no argumentar dos veces el mismo hecho, y colectivamente "
                 "exhaustivas, para no dejar fuera ninguna causa. El reparto habitual va de fuera hacia dentro: el mercado y sus tendencias, la "
                 "competencia, los clientes, después la empresa, su cartera y sus números, y por último el crecimiento y la ejecución. Refleja el "
                 "proceso estratégico (1.1.1): las primeras ramas son análisis externo, las del medio análisis interno y las últimas formulación e "
                 "implantación."),
                ("Una herramienta por rama", "Cada rama tiene una herramienta de la asignatura que la analiza con una lógica reconocida: PESTEL y "
                 "ciclo de vida para el mercado (3.2.1, 6.6.1), cinco fuerzas y grupos estratégicos para la competencia (3.3.1, 3.5.1), la curva "
                 "de valor para los clientes (6.5.1), cadena de valor y VRIO para la empresa (4.2.1, 4.3.1), las matrices BCG y GE para la cartera "
                 "(4.5.1, 4.6.1), árbol de rentabilidad y punto muerto para la rentabilidad (5.1.1, 5.2.1), Ansoff y los modos de entrada para el "
                 "crecimiento (7.1.1, 9.3.1), y las 7S y el cuadro de mando integral para la ejecución (10.2.1, 10.7.1). Nombrar la herramienta le "
                 "dice al corrector qué lógica aplicas; aplicarla demuestra que la entiendes."),
                ("Evidencia en cada rama", "Una rama solo puntúa si lleva evidencia del caso, idealmente una cifra que has transformado: una tasa "
                 "de crecimiento, un peso, una diferencia frente a un rival. Una rama sin evidencia es solo una hipótesis, y una rama cuya evidencia "
                 "no apunta a nada es ruido. La mayor parte de la evidencia sale de los anexos, y el paso 1.4.1 muestra los tres cálculos que la "
                 "extraen."),
                ("Podar y concluir", "El árbol es una herramienta para pensar, no la respuesta. Cuando cada rama tiene su evidencia, quédate con las "
                 "dos o tres que deciden la pregunta y lleva el resto adonde ayuda: el tamaño del problema a la conclusión, los obstáculos "
                 "prácticos a la recomendación. Las ramas que sobreviven son los argumentos de la pirámide de la respuesta (1.5.1); recorrer todas "
                 "las ramas con todas las herramientas puntúa como una lista de definiciones."),
            ],
            how=["En el examen, dibuja el árbol en el margen en dos minutos: la pregunta en la raíz, las ramas que aplican, la herramienta de cada "
                 "una y la evidencia del caso que vas a usar. Después escribe solo las ramas que deciden la respuesta, cada una con el nombre de su "
                 "herramienta."],
            case=dict(name="McDonald's", ctx=[
                "En 2015 McDonald's, la mayor cadena de restaurantes del mundo, vivía su peor bache en años. El beneficio neto cayó cerca de un "
                "15% en 2014 y ese año las ventas comparables (like-for-like) en EE. UU. bajaron por primera vez desde 2002, mientras su acción se "
                "quedaba muy por detrás de la bolsa. Las causas atravesaban todo el negocio: los clientes, sobre todo los jóvenes, se iban a "
                "cadenas de fast casual con comida más fresca; Burger King y Wendy's competían con más fuerza; la carta había crecido hasta 121 "
                "productos y frenaba el servicio; y los clientes ponían a McDonald's el último en satisfacción entre las grandes cadenas. Ese año "
                "llegó un nuevo consejero delegado para darle la vuelta. La asignatura hace tres preguntas sobre el caso: qué tendencias amenazan "
                "su ventaja, cómo está posicionado frente a sus rivales y qué estrategia internacional sigue."]),
            figs=[
                dict(case=True, t="El árbol aplicado: la pregunta de posicionamiento de McDonald's en seis ramas, cada una con su evidencia y "
                                  "su herramienta",
                     fig=B.ex_mcd_tree("es"),
                     cap="McDonald's en 2015: la raíz es la segunda pregunta del caso más qué cambiar; todas las cifras salen del caso.",
                     side=["Lee cada fila de izquierda a derecha: rama, evidencia, herramienta. La evidencia es lo que hace puntuar la rama; la "
                           "herramienta le dice al corrector qué lógica aplicas."]),
                dict(case=True, t="La raíz decide las ramas: las tres preguntas de la asignatura sobre McDonald's abren tres árboles distintos",
                     fig=B.ex_mcd_roots("es"),
                     cap="Las tres preguntas de la asignatura sobre McDonald's, cada una con su fase o nivel, las ramas que necesita, sus "
                         "herramientas y su evidencia.",
                     side=["La pregunta 1 se queda en el análisis externo, la 2 trabaja en el nivel competitivo y la 3 en el corporativo (1.2.1): "
                           "las herramientas se siguen de ahí."]),
                dict(case=True, t="Podar y concluir: tres de las seis ramas de McDonald's deciden la pregunta de posicionamiento",
                     fig=B.ex_mcd_prune("es"),
                     cap="Las seis ramas juzgadas para la pregunta 2: tres pasan a ser argumentos; las demás van a la conclusión, a la "
                         "recomendación o a una línea de contexto.",
                     side=["El mercado crece, así que no puede explicar la caída de las visitas a McDonald's: la evidencia apunta dentro de la "
                           "empresa y a sus rivales."]),
            ],
            trap="No metas todas las herramientas en todas las respuestas. Elige las ramas que deciden la pregunta, aplica sus herramientas con "
                 "datos del caso y concluye: recorrer el árbol entero puntúa como una lista de definiciones.",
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
            sm=["Raíz = la pregunta; ramas MECE de fuera hacia dentro; una herramienta por rama, cada una con evidencia del caso; poda hasta dos o tres.",
                "McDonald's: de seis ramas, empresa, competencia y clientes deciden la pregunta de posicionamiento."],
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
            title="De la tabla al diagnóstico: tres cálculos",
            kp="Los <b>anexos</b> tienen las cifras que la respuesta debe usar, pero una tabla no es un argumento hasta que se transforma. Tres "
               "cálculos hacen casi todo el trabajo: la <b>variación</b> frente a una referencia (el año anterior, el plan, un rival, el mercado), "
               "la <b>proporción</b> que pone cada cifra en contexto (un margen, el peso de cada parte en el total) y las <b>señales no "
               "financieras</b> (satisfacción, tiempo de servicio, rotación de personal) que explican por qué se movió el dinero. Hechos antes de "
               "escribir, convierten los anexos en un diagnóstico.",
            fig=B.fig_exhibits("es"),
            ft="El marco: tres cálculos convierten un anexo en un diagnóstico",
            side=["De izquierda a derecha: la tabla en bruto, los tres cálculos y el diagnóstico que dan. Comprueba antes unidades, años y "
                  "fuentes; cada resultado es evidencia."],
            cap="Los tres cálculos que convierten un anexo en un diagnóstico, dibujados sin empresa: el caso de abajo los aplica.",
            pts=[
                ("Variación frente a una referencia", "Una cifra sola no dice nada; frente a una referencia dice si las cosas mejoran o empeoran, "
                 "y cuánto. La referencia puede ser el año anterior (crecimiento), el plan u objetivo (desviación), o un rival o el mercado "
                 "(resultado relativo), y la pregunta decide cuál: una pregunta sobre el plan necesita real frente a plan, una sobre la posición "
                 "necesita la empresa frente a sus rivales. La variación es (nuevo − referencia) / referencia, y una caída en una línea se rastrea "
                 "hasta las líneas que la causan, como en el árbol de rentabilidad (5.1.1)."),
                ("Proporción: pesos y márgenes", "Los ratios ponen las cifras en proporción: el beneficio entre las ventas da el margen, cada parte "
                 "entre el total da su peso, las ventas entre tiendas o clientes dan la productividad de cada uno. Muestran lo que las cifras "
                 "absolutas esconden: un negocio puede aumentar sus ventas mientras se le estrecha el margen, o una unidad pequeña puede perder la "
                 "mayor parte del dinero. También hacen comparables empresas de tamaños distintos, y por eso las cifras de la asignatura (5.6.1) "
                 "son sobre todo ratios."),
                ("Señales no financieras", "Los resultados financieros son el final de una cadena que empieza en los clientes y las operaciones. "
                 "La satisfacción, los tiempos de servicio, las quejas, la rotación de personal y la cuota de mercado se mueven antes y explican por "
                 "qué se movió el dinero. Son la evidencia de las preguntas de implantación (7S, 10.2.1) y los indicadores del cuadro de mando "
                 "integral (10.7.1); un diagnóstico que se queda en las cifras financieras describe el síntoma, no la causa."),
                ("De las cifras al diagnóstico", "Los tres cálculos terminan en una frase: dónde está el problema, de qué tamaño es y por qué. Cada "
                 "cifra de esa frase debe ser una que has calculado, no una copiada, y debe apuntar a una decisión. Comprueba unidades, años y "
                 "fuentes antes de usar una cifra, y redondea con sentido: el corrector quiere el razonamiento, no los decimales."),
            ],
            how=["En el examen, dedica los primeros minutos a los anexos con la calculadora: dos o tres variaciones frente a la referencia correcta, "
                 "uno o dos ratios y las señales que los explican. Escribe cada resultado junto a la pregunta que responde, para que acabe como "
                 "evidencia en un argumento."],
            case=dict(name="McDonald's", ctx=[
                "El caso McDonald's termina con once anexos: la cotización frente a la bolsa, cinco años de datos financieros, las ventas mensuales "
                "en EE. UU., el tamaño del mercado de comida rápida en EE. UU., series económicas y de precios de alimentos, el crecimiento de la "
                "carta y la satisfacción del cliente de las cadenas de restaurantes. Juntos contienen la evidencia de todas las preguntas de la "
                "asignatura, pero solo una vez transformados. Los datos financieros son de toda la empresa, en millones de dólares; la satisfacción "
                "va de 0 a 100."]),
            figs=[
                dict(case=True, t="Los cálculos aplicados: los anexos de McDonald's dan un diagnóstico, una caída propia", fig=B.ex_mcd_diag("es"),
                     cap="Cuatro anexos del caso McDonald's pasados por los tres cálculos, hasta una sola frase.",
                     side=["Cada caja del centro contiene cifras que el caso no imprime: hubo que calcularlas. Eso es lo que convierte los anexos "
                           "en evidencia."]),
                dict(case=True, t="Variación frente a una referencia: el beneficio neto de McDonald's cae un 14,8% y su acción queda 31 puntos "
                                  "por detrás del mercado",
                     fig=B.ex_mcd_change("es"),
                     cap="El anexo 2 en variaciones anuales, y los resultados frente a otras dos referencias: el objetivo de la propia empresa y la "
                         "bolsa (anexo 1).",
                     side=["Tres referencias, una conclusión: peor que el año anterior, por debajo de su objetivo y muy por detrás del mercado. El "
                           "problema no es la economía; es McDonald's."]),
                dict(case=True, t="Proporción: el margen neto de McDonald's cae del 19,9% al 17,3% porque los costes no bajan con las ventas",
                     fig=B.ex_mcd_ratio("es"),
                     cap="Margen neto por año a partir del anexo 2, y la variación de 2014 desglosada: ventas y costes no se movieron juntos.",
                     side=["Perder 665 M$ de ventas costó 828 M$ de beneficio: los costes no bajaron con las ventas (apalancamiento "
                           "operativo, 5.3.1) y otros costes fuera del anexo subieron."]),
                dict(case=True, t="Señales: una carta de 121 productos frenó a McDonald's, y sus clientes lo ponen el último (67)",
                     fig=B.ex_mcd_signals("es"),
                     cap="La satisfacción de 2015 del anexo 11 y la cadena de señales que da el caso, desde la carta hasta las ventas.",
                     side=["Las señales explican el dinero: una carta más larga frena la cocina, el servicio lento baja la satisfacción y el "
                           "cliente descontento vuelve menos."]),
            ],
            trap="No copies la tabla en tu respuesta: transfórmala y di qué significa. «Las ventas fueron 27.441 M$» no es análisis; «las ventas "
                 "bajaron un 2,4% y el beneficio neto un 14,8%, así que los costes no siguieron a las ventas» sí lo es.",
            sm=["<b>Variación</b> frente a la referencia correcta, <b>proporción</b> (márgenes, pesos) y las <b>señales</b> que explican el dinero; "
                "después, una frase de diagnóstico.",
                "McDonald's: beneficio neto −14,8% en 2014, margen neto 19,9% → 17,3%, satisfacción la última (67): una caída propia."],
            rule="Tres cálculos antes de escribir: variación, proporción y señales.",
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
            kp="Una respuesta a un caso la lee un corrector que quiere saber, desde la primera línea, qué concluyes. La <b>pirámide de la "
               "respuesta</b> (del principio de la pirámide de los consultores) pone la conclusión arriba, la apoya en dos o tres argumentos que "
               "no se solapan, sostiene cada argumento con una herramienta de la asignatura y una cifra del caso, y termina con una recomendación: "
               "qué, cómo, cuándo y con qué indicador. La estructura es parte de la nota porque muestra el razonamiento, no solo el resultado.",
            fig=fig_answer(),
            ft="El marco: conclusión, argumentos, evidencia y recomendación",
            side=["Izquierda: se escribe de arriba abajo, primero la conclusión, con argumentos que no se solapan y se apoyan en datos del caso. "
                  "Derecha: cada argumento en tres pasos."],
            cap="La pirámide de la respuesta y los tres pasos de cada argumento, dibujados sin empresa: el caso de abajo los rellena.",
            pts=[
                ("Primero la conclusión", "La primera frase responde a la pregunta tal como se hace, con una posición que el corrector pueda "
                 "comprobar: no un tema, sino una afirmación que podría ser falsa. Escribirla primero te obliga a decidir antes de escribir y deja "
                 "que el corrector lea cada párrafo posterior como apoyo. Si la pregunta tiene varias partes, cada parte lleva su conclusión, en el "
                 "orden en que se pregunta."),
                ("Dos o tres argumentos", "Los argumentos son las razones por las que la conclusión es cierta. No deben solaparse, para que cada uno "
                 "aporte algo, y juntos deben bastar para sostener la conclusión. Dos o tres es el número justo: uno parece poco, cinco diluyen el "
                 "más fuerte. Las ramas del árbol de factores que sobrevivieron a la poda (1.3.1) suelen ser los argumentos."),
                ("Herramienta, dato, implicación", "Cada argumento se escribe en tres pasos: la herramienta de la asignatura y lo que dice; la "
                 "evidencia del caso que la aplica, idealmente una cifra calculada con los anexos (1.4.1); y la implicación, el «por tanto…» que lo "
                 "une a la conclusión. Una herramienta sin datos es una definición, unos datos sin herramienta son una descripción, y cualquiera de "
                 "las dos sin implicación deja al corrector terminar el razonamiento."),
                ("Recomendación", "La respuesta termina con lo que debe hacer la empresa: la acción, cómo se lleva a cabo, para cuándo y el "
                 "indicador con su meta que mostrará que funciona. El indicador une la respuesta al control (10.6.1, 10.7.1) y hace la "
                 "recomendación comprobable. Una recomendación que serviría para cualquier empresa («mejorar la calidad») puntúa poco; una que "
                 "nombra la palanca, la fecha y la cifra puntúa entera."),
            ],
            how=["En el examen, escribe la frase de conclusión antes que nada, después un párrafo corto por argumento (herramienta, cifra del caso, "
                 "por tanto…) y al final la recomendación. Dedica el tiempo que vale la pregunta: una de dos puntos merece el doble de palabras que "
                 "una de uno."],
            case=dict(name="McDonald's", ctx=[
                "La segunda pregunta de la asignatura sobre McDonald's es cómo está posicionado frente a sus principales competidores. El caso da "
                "lo que la respuesta necesita: su fuerza tradicional (comida rápida, barata y homogénea de una red que compra a una escala que "
                "ningún rival iguala), los rivales a cada lado (Burger King y Wendy's en comida rápida; Chipotle, Panera y hamburgueserías premium "
                "como Shake Shack en fast casual) y las cifras que muestran qué falló: una carta de 121 productos, un autoservicio en coche casi un "
                "minuto más lento que el de Wendy's, la peor satisfacción del cliente entre las grandes cadenas y menos visitas de jóvenes. Cinco "
                "productos siguen haciendo cerca del 30% de sus ventas. La recomendación de abajo es una opción defendible, no la solución del caso."]),
            figs=[
                dict(case=True, t="La pirámide rellena: McDonald's está atrapado a mitad de camino, en tres argumentos y una recomendación con fecha",
                     fig=B.ex_mcd_pyramid("es"),
                     cap="Una respuesta a la pregunta 2 de McDonald's construida con la pirámide; la recomendación es una opción defendible.",
                     side=["Los argumentos son las tres ramas que quedaron en 1.3.1: en azul, la herramienta y su evidencia; en naranja, lo que "
                           "significa. Los KPI hacen comprobable la recomendación."]),
                dict(case=True, t="Herramienta, dato, implicación: un argumento sobre McDonald's escrito débil y sólido",
                     fig=B.ex_mcd_rewrite("es"),
                     cap="La misma afirmación escrita dos veces y comprobada con cinco criterios: la versión sólida añade la herramienta, la "
                         "evidencia, una cifra y la implicación.",
                     side=["Lee fila a fila: cada criterio que falta en la frase débil cuesta puntos. La sólida se puede comprobar con el caso, "
                           "línea a línea."]),
            ],
            trap="Responde a lo que se pregunta, en el orden en que se pregunta: si la pregunta tiene tres partes (explicar, situar, justificar con "
                 "tres evidencias), escribe tres bloques y da exactamente tres evidencias.",
            sm=["Conclusión en la primera frase; dos o tres argumentos que no se solapan, cada uno herramienta → cifra del caso → «por tanto…».",
                "Recomendación con qué, cómo, cuándo y un KPI con meta. McDonald's: a mitad de camino; volver a la rapidez y al precio."],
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
