"""Unidad 1: el caso de examen, mapa y método. (Unidad modelo: las demás siguen esta estructura.)"""
from svg import Svg
import bilingual.u01 as B

N = 1
TITLE = "El caso de examen: mapa y método"
SHORT = "Mapa del caso"

INTRO = [
    "El examen es un <b>caso práctico</b>: una empresa, anexos con cifras y preguntas que piden aplicarle las herramientas de la "
    "asignatura. Vale el 40% de la nota y hay que sacar al menos un 5. Esta unidad da el método: dónde encaja cada herramienta y cómo "
    "escribir una respuesta que puntúe.",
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
        "<b>Calcula</b> con los anexos: real frente a plan, peso de cada parte en el total, márgenes y ratios (12.9.1).",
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
        (228, "2. Formulación", "¿Adónde vamos y cómo?", "solid_orange",
         [("Corporativa", "Ansoff, integración, diversificación, M&A"), ("Competitiva", "costes, diferenciación, Bowman, océano azul"), ("Palancas", "digital, ASG, talento, internacional")], "Unidades 6, 7, 8 y 9"),
        (436, "3. Implantación", "¿Cómo lo hacemos realidad?", "solid_green",
         [("Organización", "estructura y las 7S"), ("Personas", "cambio (Lewin) y liderazgo"), ("Control", "CMI y centros de responsabilidad")], "Unidad 10"),
    ]
    for x, head, q, tone, rows, units in cols:
        s.arrow(x + 92, 46, x + 92, 64, color="blue", sw=1.3)
        s.box(x, 66, 184, 40, q, tone=tone, title=head, size=11)
        for i, (t, b) in enumerate(rows):
            s.box(x, 114 + i * 52, 184, 48, b, title=t, tone="white", size=11, title_size=11)
        s.text(x + 92, 288, units, size=10.5, color="muted", italic=True)
    s.arrow(206, 190, 226, 190, color="fg", sw=1.6)
    s.arrow(414, 190, 434, 190, color="fg", sw=1.6)
    s.arrow(528, 296, 112, 296, color="red", curve=-22, label="control: ¿se cumplen los objetivos? Si no, vuelta al análisis",
            lsize=10.5, loff=(0, 26), dash="5 3")
    return s.render()


def mini_process():
    s = Svg(200, 110, "Tres cajas: análisis, formulación e implantación, con una flecha de control que vuelve al inicio.")
    # a cycle: analysis -> formulation -> implementation, and control back to analysis
    for t, tone, x, y in [('Análisis', "blue", 6, 8), ('Formulación', "orange", 126, 8), ('Implantación', "green", 66, 58)]:
        s.box(x, y, 68, 26, t, tone=tone, size=9, rx=6, pad=2)
    s.arrow(80, 21, 120, 21, color="fg", sw=1.2)
    s.arrow(150, 39, 128, 56, color="fg", sw=1.2)
    s.arrow(70, 56, 46, 39, color="red", sw=1.2, dash="4 3")
    s.text(100, 104, 'el control cierra el ciclo', size=9.5, color="red")
    return s.render()


def mini_levels():
    s = Svg(200, 110, "Tres bandas apiladas: corporativo (dónde), competitivo (cómo ganar), funcional (cómo apoya cada área).")
    for i, (t, q, tone) in enumerate([("Corporativo", "¿dónde?", "solid_blue"), ("Competitivo", "¿cómo ganar?", "solid_orange"), ("Funcional", "¿cómo apoyar?", "solid_green")]):
        y = 8 + i * 33
        s.box(10 + i * 10, y, 90 - i * 20, 27, t, tone=tone, size=9.5, bold=True, rx=5)
        s.text(110, y + 17, q, size=9.5, color="fg", anchor="start")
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
                ("Misión y objetivos", "La misión, la visión y los valores dicen para qué existe la empresa; los objetivos lo convierten en metas con una "
                                       "cifra y una fecha. Todo lo de debajo se juzga con ellos: una opción rentable que traiciona la misión es una mala "
                                       "estrategia."),
                ("Análisis", "El análisis pregunta dónde está la empresa: fuera, el entorno y el sector (PESTEL, cinco fuerzas, grupos "
                             "estratégicos); dentro, qué hace mejor que sus rivales y qué le falta (cadena de valor, VRIO, carteras). Termina en un "
                             "DAFO, cuyos cruces producen las opciones. Unos hechos sin lo que significan para la decisión aún no son un análisis."),
                ("Formulación", "La formulación elige entre esas opciones: dónde competir y crecer (corporativa), cómo gana cada negocio (competitiva) "
                                "y cómo ayudan la tecnología, la sostenibilidad y el talento. Una buena elige una opción, renuncia a las demás y se "
                                "rastrea hasta el DAFO: aprovecha una fortaleza, responde a una amenaza o cierra una carencia."),
                ("Implantación", "La implantación hace real la estrategia mediante la estructura, las personas, los sistemas, la cultura y el liderazgo "
                                 "(las 7S). Aquí fracasan la mayoría de las estrategias: una buena elección ejecutada por una organización pensada para "
                                 "la anterior rinde como una mala. La matriz formulación × implantación distingue las dos causas."),
                ("Control", "El control compara los resultados con los objetivos y devuelve la diferencia al análisis. Necesita indicadores fijados "
                            "de antemano, financieros y no financieros, como en el cuadro de mando integral. El ciclo convierte la estrategia en un "
                            "proceso y no en un plan escrito una vez."),
            ],
            how=["Sitúa primero cada pregunta en su fase: «¿qué tendencias importan?» es análisis, «¿qué debe hacer?» es formulación, "
                 "«¿por qué no funciona el plan?» es implantación y control. La fase te da las herramientas y el final: un diagnóstico, "
                 "una elección o una corrección."],
            case=dict(name="LEGO", ctx=[
                "LEGO, el fabricante danés del ladrillo, es de propiedad privada: un 75% es de KIRKBI, la sociedad de la familia "
                "fundadora Kirk Kristiansen, y un 25% de la Fundación LEGO. A comienzos de los años 2000 se había ido hacia parques "
                "Legoland, videojuegos, ropa y líneas de juguetes que exigían miles de piezas nuevas, mientras los videojuegos y los "
                "ladrillos compatibles más baratos le quitaban clientes. En 2003 las ventas cayeron más de un cuarto y perdió unos "
                "1.400 millones de coronas danesas antes de impuestos; en 2004 perdió unos 1.900 millones, el peor resultado de su "
                "historia. Ese año Jørgen Vig Knudstorp fue el primer consejero delegado ajeno a la familia: primero sobrevivir y "
                "después crecer; volver al ladrillo, vender o ceder en licencia el resto, reducir la complejidad y arreglar la cadena "
                "de suministro. LEGO volvió a ganar dinero en 2005 y en 2014, con el impulso de La LEGO película, sus ventas del "
                "semestre superaron a las de Mattel y fue el mayor fabricante de juguetes del mundo. Las opciones son una lectura del "
                "caso; las cifras rotuladas son datos públicos redondeados."]),
            figs=[
                dict(case=True, t="El proceso en LEGO: un diagnóstico, una elección, la ejecución y beneficios", fig=B.ex_lego_curve("es"),
                     cap="El proceso estratégico de LEGO de 2003 a 2014. La curva de beneficio es un esbozo ilustrativo de su forma; los puntos "
                         "rotulados son cifras públicas redondeadas.",
                     side=["Cada fase responde a la anterior: las pérdidas (análisis) fijan la elección (volver al ladrillo), y los beneficios de "
                           "2005 (control) la confirman."]),
                dict(case=True, t="Formulación: el DAFO de LEGO apunta al ladrillo, y esa elección funcionó", fig=B.ex_lego_swot("es"),
                     cap="El DAFO de LEGO hacia 2004 y tres opciones que abre, marcadas con los elementos de los que salen; las opciones y sus "
                         "marcas son una lectura del caso.",
                     side=["La opción elegida son dos cruces del DAFO en orden: primero supervivencia (debilidades × amenazas), después "
                           "crecimiento ofensivo (fortalezas × oportunidades)."]),
                dict(case=True, t="Implantación: cada medida corrigió una debilidad y el control, un error", fig=B.ex_lego_moves("es"),
                     cap="Las principales medidas de implantación de LEGO, la debilidad a la que responde cada una y lo que mostraron los "
                         "resultados (datos públicos redondeados).",
                     side=["El control no es solo una revisión final: la subcontratación a Flextronics no dio resultado, y LEGO la deshizo en "
                           "dos años."]),
            ],
            trap="No recomiendes una estrategia sin decir por qué (análisis), ni la dejes sin decir cómo se lleva a cabo y cómo se mide "
                 "(implantación y control). Describir las fases sin situar el caso en ellas puntúa como una definición.",
            sm=["Análisis → formulación → implantación, con la misión y los objetivos arriba y el control cerrando el ciclo.",
                "LEGO 2004: pérdidas y demasiadas piezas (análisis), volver al ladrillo (formulación), la mitad de piezas y parques vendidos "
                "(implantación): beneficios en 2005."],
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
                ("Estrategia corporativa", "El nivel corporativo mira la empresa como una cartera: en qué sectores y países, si crecer, integrarse, diversificar o "
                                           "salir, y cómo se reparten el dinero y el talento. Herramientas: Ansoff, la integración, la diversificación, las "
                                           "matrices de cartera y la estrategia internacional. Su prueba: ¿vale el conjunto más que los negocios por separado?"),
                ("Estrategia competitiva", "El nivel competitivo trabaja dentro de un negocio: un coste más bajo o algo único por lo que el cliente paga, en todo "
                                           "el mercado o en un nicho. Herramientas: las estrategias genéricas de Porter, el reloj de Bowman y el océano azul, "
                                           "apoyadas en la cadena de valor y el VRIO. Cada negocio de un grupo puede competir de forma distinta."),
                ("Estrategia funcional", "El nivel funcional convierte la forma de competir en el trabajo diario: qué fabrica operaciones, qué promete "
                                         "marketing, a quién contrata RR. HH. y cómo le paga, cómo lo financia finanzas. Aquí la estrategia se hace visible y "
                                         "cuesta dinero, y aquí, con las 7S, se mira primero cuando una estrategia que parece correcta no da resultados."),
                ("Cómo encajan los niveles", "Cada nivel enmarca al de debajo: la elección corporativa fija el terreno, la estrategia competitiva fija en qué hay "
                                             "que ser excelente y las funciones lo cumplen. Una diferenciación ejecutada por funciones pensadas para el bajo coste "
                                             "fracasa. Comprueba la cadena de arriba abajo."),
            ],
            how=["Fíjate en el verbo: entrar, comprar, salir o crecer apuntan al nivel corporativo; competir, posicionarse o ganar, al "
                 "competitivo; organizar, contratar, pagar o medir, al funcional. Responde en ese nivel y comprueba en una línea que los "
                 "niveles de arriba y de abajo encajan."],
            case=dict(name="LEGO", ctx=[
                "En 2004 LEGO era un grupo construido alrededor del ladrillo: juguetes con muchos temas, algunos con licencia (Star "
                "Wars desde 1999), cuatro parques Legoland, videojuegos, ropa y otros productos de marca. La recuperación actuó en "
                "todos los niveles. Corporativo: en 2005 vendió cerca del 70% de los parques Legoland a Merlin Entertainments, "
                "propiedad de Blackstone, cedió en licencia sus videojuegos y se centró en el ladrillo. Competitivo: un sistema de "
                "juego de precio superior, en el que cada ladrillo encaja con todos, renovado con temas con licencia, en lugar de una "
                "guerra de precios con las copias. Funcional: operaciones redujo a la mitad las piezas únicas y arregló la cadena de "
                "suministro, tras una subcontratación a Flextronics que se deshizo en 2008; marketing se volcó en los adultos "
                "aficionados y las comunidades en internet, más tarde LEGO Ideas; desarrollo de producto trabajó con costes objetivo. "
                "Las cifras son datos públicos redondeados."]),
            figs=[
                dict(case=True, t="Tres niveles en LEGO: fuera parques, ganar con el ladrillo, menos piezas", fig=B.ex_lego_levels("es"),
                     cap="LEGO desde 2004 en cada nivel de la estrategia, dibujado como cajas dentro de cajas: cada nivel trabaja dentro del marco "
                         "que fija el de arriba.",
                     side=["Vender los parques cambió en qué negocios está LEGO; el sobreprecio es cómo gana el negocio del juguete; menos piezas es "
                           "cómo lo apoya operaciones."]),
                dict(case=True, t="Cómo encajan los niveles: las pérdidas de LEGO acabaron al alinear los tres", fig=B.ex_lego_fit("es"),
                     cap="Los mismos tres niveles antes de 2004 y desde 2004, cada cadena con su resultado.",
                     side=["Antes de 2004 los costes de abajo superaron cualquier sobreprecio. El arreglo empezó arriba: con la cartera de "
                           "nuevo en el ladrillo, los niveles de abajo se alinearon."]),
                dict(case=True, t="Leer el verbo: cinco preguntas sobre LEGO ordenadas por nivel", fig=B.ex_lego_triage("es"),
                     cap="Cinco preguntas que un examen podría hacer sobre la recuperación de LEGO, cada una en su nivel; el nivel te dice qué "
                         "herramientas abrir.",
                     side=["Licenciar los videojuegos es corporativo porque decide qué negocios lleva LEGO por sí misma; dirigirse a los adultos "
                           "es competitivo: fija a quién sirve el negocio."]),
            ],
            trap="La estrategia competitiva se fija para cada negocio, no para el grupo: un grupo puede llevar un negocio con bajo coste y otro con "
                 "diferenciación. Y una pregunta corporativa (entrar, comprar, cerrar) no se responde con una estrategia competitiva: necesita el "
                 "negocio, el modo y el encaje con el resto del grupo.",
            sm=["<b>Corporativa</b>: en qué negocios y países; <b>competitiva</b>: cómo gana cada negocio; <b>funcional</b>: cómo lo apoya cada área.",
                "LEGO: conservar el ladrillo y vender los parques (corporativo), un sistema de juego con sobreprecio (competitivo), la mitad de "
                "piezas y una comunidad de aficionados (funcional)."],
            rule="Corporativa = dónde; competitiva = cómo ganar; funcional = cómo apoya cada área.",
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
               "respuesta</b> pone la conclusión arriba, la apoya en dos o tres argumentos que no se solapan, sostiene cada argumento con una herramienta de la asignatura y una cifra del caso, y termina con una recomendación: "
               "qué, cómo, cuándo y con qué indicador. La estructura es parte de la nota porque muestra el razonamiento, no solo el resultado.",
            fig=fig_answer(),
            ft="El marco: conclusión, argumentos, evidencia y recomendación",
            side=["Izquierda: se escribe de arriba abajo, primero la conclusión, con argumentos que no se solapan y se apoyan en datos del caso. "
                  "Derecha: cada argumento en tres pasos."],
            cap="La pirámide de la respuesta y los tres pasos de cada argumento, dibujados sin empresa: el caso de abajo los rellena.",
            pts=[
                ("Primero la conclusión", "La primera frase responde a la pregunta tal como se hace, con una posición que el corrector pueda comprobar: una "
                                          "afirmación que podría ser falsa, no un tema. Si la pregunta tiene varias partes, cada una lleva su conclusión, en el "
                                          "orden en que se pregunta."),
                ("Argumentos de apoyo", "Los argumentos son las razones por las que la conclusión se sostiene: sin solaparse y suficientes juntos. Dos o tres "
                                        "es lo justo: uno parece poco, cinco diluyen el más fuerte. Recorrer todas las herramientas puntúa como una lista de "
                                        "definiciones."),
                ("Herramienta, dato, implicación", "Cada argumento tiene tres pasos: la herramienta de la asignatura; la evidencia del caso, idealmente una cifra "
                                                   "calculada con los anexos; y la implicación, el «por tanto…» que vuelve a la conclusión. Una herramienta sin datos es "
                                                   "una definición, y unos datos sin herramienta son una descripción."),
                ("Recomendación", "Termina con lo que debe hacer la empresa: la acción, cómo, para cuándo y el indicador con su meta que mostrará que "
                                  "funciona. «Mejorar la calidad» sirve para cualquier empresa y puntúa poco; la palanca, la fecha y la cifra puntúan "
                                  "entera."),
            ],
            how=["Primero la frase de conclusión, después un párrafo corto por argumento (herramienta, cifra del caso, por tanto…) y al "
                 "final la recomendación. Reparte las palabras por puntos: una pregunta de dos puntos merece el doble que una de uno."],
            case=dict(name="McDonald's", ctx=[
                "La segunda pregunta de la asignatura sobre McDonald's es cómo está posicionado frente a sus principales competidores. "
                "El caso da su fuerza (comida rápida, barata y homogénea comprada a una escala que ningún rival iguala), los rivales a "
                "cada lado (Burger King y Wendy's en comida rápida; Chipotle, Panera y Shake Shack en fast casual) y lo que falló: 121 "
                "productos en la carta, un autoservicio en coche casi un minuto más lento que el de Wendy's, la peor satisfacción entre "
                "las grandes cadenas y menos jóvenes. Cinco productos siguen haciendo cerca del 30% de sus ventas. La recomendación de "
                "abajo es una opción defendible, no la solución del caso."]),
            figs=[
                dict(case=True, t="La pirámide en prosa: la respuesta sobre McDonald's, con cada parte marcada",
                     fig=B.ex_mcd_answer("es"),
                     cap="Una respuesta a la pregunta 2 de McDonald's tal como la escribirías, con cada parte marcada en el margen; la recomendación es una opción defendible.",
                     side=["Cada argumento va herramienta, dato, «por tanto…»; los tres cubren la empresa, sus rivales y sus clientes. Los KPI hacen comprobable la recomendación."]),
                dict(case=True, t="Herramienta, dato, implicación: un argumento de McDonald's, débil y sólido",
                     fig=B.ex_mcd_rewrite("es"),
                     cap="La misma afirmación escrita dos veces y comprobada con cinco criterios: la versión sólida añade la herramienta, la evidencia, una cifra y la implicación.",
                     side=["Lee fila a fila: cada criterio que falta en la frase débil cuesta puntos. La sólida se puede comprobar con el caso, línea a línea."]),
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
    ("Reescribe esta respuesta para que puntúe: «La estrategia de Termoibérica es internacional porque exporta».",
     "<p><b>Conclusión:</b> en la práctica Termoibérica ha seguido una estrategia <b>internacional</b> (el cuadrante de la asignatura con baja "
     "adaptación y poca atención al coste): ha replicado el modelo español de Paterna en tres mercados que pedían una adaptación local media o alta y, "
     "en México y Marruecos, costes más bajos.</p><p><b>Evidencia:</b> (1) exporta el mismo catálogo desde Paterna a tres climas distintos; "
     "(2) usa el mismo manual traducido y el mismo programa de puntos; (3) las decisiones de producto, precio y calidad se toman en Paterna sin "
     "voz de las filiales: la petición de un equipo solo de frío tardó siete meses y fue rechazada.</p><p><b>Implicación:</b> ahorra costes de "
     "adaptación, pero el producto no encaja y no compite en costes (México vende el 52% del plan y Marruecos el 28%). No es una estrategia global: "
     "una estrategia global habría buscado escala y ubicaciones de bajo coste, y todo se sigue fabricando en Paterna.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u1-process': 'Una estrategia es el conjunto de decisiones que llevan a la empresa de donde está a donde quiere estar, con una ventaja duradera. La dirección estratégica sigue tres fases, análisis, formulación e implementación, bajo una misión y unos objetivos, y el control cierra el ciclo.',
    'u1-levels': 'La estrategia se decide en tres niveles: corporativo (qué negocios y mercados), competitivo (cómo gana cada negocio) y funcional (cómo lo apoya cada área). Cada nivel tiene sus herramientas y responder en el nivel equivocado falla la pregunta.',
    'u1-answer': 'La pirámide de la respuesta pone primero la conclusión, luego dos o tres argumentos que no se solapan, cada uno apoyado en una herramienta del curso y una cifra del caso, y termina con una recomendación: qué, cómo, cuándo y con qué indicador.',
}
