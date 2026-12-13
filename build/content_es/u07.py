"""Unidad 7: crecimiento. Ansoff, integración vertical y costes de transacción, diversificación y parenting, crear/aliarse/comprar, fusiones y adquisiciones, reestructuración y abandono."""
from svg import Svg, C
import bilingual.u07 as B

N = 7
TITLE = "Crecimiento: Ansoff, integración, diversificación y fusiones y adquisiciones (M5, Disney)"
SHORT = "Estrategia corporativa"


def _n(v, d=1):
    """Número con formato español: coma decimal y punto de miles."""
    s = "%.*f" % (d, v)
    neg = s.startswith("-")
    ent, _, dec = s.lstrip("-").partition(".")
    ent = "{:,}".format(int(ent)).replace(",", ".")
    return ("−" if neg else "") + ent + ("," + dec if dec else "")


INTRO = [
    'La unidad 7 es estrategia corporativa: en qué negocios estar y cómo llegar. Cubre la dirección del crecimiento (Ansoff), los límites de la empresa (integración vertical, diversificación) y el método (crecimiento interno, alianzas, F&A), y acaba con la reestructuración y la salida.',
    'El caso es Disney: diversificación relacionada, desarrollo de mercados en el exterior, Pixar, Marvel, Lucasfilm y Fox, y el streaming con Disney+.',
    'En el examen responde cómo crecer, si integrar, crear, aliarse o comprar, cuánto pagar por una adquisición y qué hacer con una división con pérdidas.',
]

KEYWORDS = [
    ("Estrategia corporativa", "decide en qué negocios compite la empresa y cómo crean juntos más valor que por separado (sinergia)."),
    ("Matriz de Ansoff (matriz producto-mercado)", "cuatro direcciones de crecimiento: penetración en el mercado, desarrollo de productos, desarrollo de mercados y diversificación."),
    ("Integración vertical", "hacer dentro lo que hacían los proveedores (hacia atrás) o los clientes (hacia delante); compensa cuando los costes de transacción superan a los de administración."),
    ("Diversificación relacionada", "negocios nuevos que comparten recursos o actividades con los actuales: economías de alcance y poder de mercado."),
    ("Parenting", "cómo aporta valor el centro corporativo a negocios no relacionados: funciones centrales, reestructuración y gestión de la cartera."),
    ("Fusión y adquisición (M&amp;A)", "crecimiento externo uniéndose a otra empresa o comprándola, normalmente con una prima superior al 30%."),
    ("Alianza estratégica", "cooperación entre empresas que mantienen su personalidad jurídica: contratos, franquicia, licencia, subcontratación, spin-off, consorcio, joint venture."),
    ("Reestructuración", "redefinir el campo de actividad de la empresa: reestructurar activos, capital o gestión, o abandonar mediante venta, cosecha o liquidación."),
]

SM_BIG = dict(
    title="Cómo responder a «¿cómo debe crecer?»",
    sm=[
        "<b>Dirección</b>: sitúa cada opción en la matriz de Ansoff y mide qué parte de la brecha de crecimiento cubre.",
        "<b>Límites</b>: fabricar o comprar comparando costes de transacción y de administración; antes la diversificación relacionada que la no relacionada.",
        "<b>Método</b>: crear, aliarse o comprar, según velocidad, control, coste, riesgo de integración y reversibilidad.",
        "<b>Si se compra</b>: prima por debajo de las sinergias netas; enumera los riesgos; control al 50% y al 80%.",
        "<b>Qué dejar</b>: reestructura activos, capital o gestión, o abandona mediante venta, cosecha o liquidación.",
    ],
    rule="Dónde crecer → dónde poner el límite de la empresa → crear, aliarse o comprar → cuánto vale.",
)


# ------------------------------------------------------------------ 7.1 Ansoff

def mini_ansoff():
    s = Svg(200, 110, "Tres escalones crecientes: penetración, desarrollo de productos o mercados, diversificación; el riesgo sube en cada escalón.")
    steps = [(6, 76, 60, 28, "Penetración", "green"), (70, 52, 60, 52, "Desarrollo\nprod./merc.", "blue"), (134, 28, 60, 76, "Diversifi-\ncación", "orange")]
    for x, y, w, h, t, tone in steps:
        s.rect(x, y, w, h, fill=C[tone + "_s"], stroke=C[tone], rx=4)
        s.text(x + w / 2, y + 15, t, size=9, bold=True, color=tone, valign="top" if False else "baseline")
    s.arrow(14, 62, 124, 16, color="red", sw=1.4)
    s.text(46, 30, "riesgo ↑", size=10, color="red", bold=True)
    return s.render()

def mini_integration():
    s = Svg(200, 110, "Un proveedor, la empresa y un distribuidor en fila; una flecha hacia el proveedor es integración hacia atrás y una flecha hacia el distribuidor es integración hacia delante.")
    for x, w, t, tone in [(6, 56, "Proveedor", "grey"), (72, 56, "Empresa", "solid_blue"), (134, 62, "Distribuidor", "grey")]:
        s.box(x, 42, w, 26, t, tone=tone, size=9.5, rx=5, pad=2, bold=tone != "grey")
    s.arrow(92, 40, 36, 40, color="orange", curve=20, sw=1.5)
    s.text(64, 14, "hacia atrás", size=9.5, color="orange", bold=True)
    s.arrow(108, 70, 164, 70, color="green", curve=20, sw=1.5)
    s.text(136, 104, "hacia delante", size=9.5, color="green", bold=True)
    return s.render()

def mini_divers():
    s = Svg(200, 110, "U invertida: los resultados suben de un negocio único a la diversificación relacionada y bajan con la no relacionada.")
    s.line(20, 90, 194, 90, color="muted")
    s.line(20, 90, 20, 6, color="muted")
    s.vtext(11, 48, "resultados", size=9, color="muted", bold=False)
    s.path("M24,84 Q100,-10 186,70", color="blue", sw=2)
    s.circle(31.6, 75, 4, tone="solid_blue")
    s.circle(102.5, 33.5, 4.5, tone="solid_green")
    s.circle(177.4, 62.4, 4, tone="solid_orange")
    s.text(34, 103, "único", size=9.5, color="muted")
    s.text(86, 103, "relacionada", size=9.5, color="green", bold=True)
    s.text(198, 103, "no relacionada", size=9.5, color="orange", bold=True, anchor="end")
    return s.render()

def mini_modes():
    s = Svg(200, 110, "Una necesidad de crecer se divide en tres caminos: crear, aliarse o comprar.")
    s.box(4, 40, 58, 30, "necesidad\nde crecer", tone="grey", size=9.5, rx=5, pad=2)
    for i, (t, sub, tone) in enumerate([("Crear", "lento, propio", "blue"), ("Aliarse", "compartido", "purple"), ("Comprar", "rápido, con prima", "orange")]):
        y = 4 + i * 36
        s.box(100, y, 96, 30, sub, title=t, tone=tone, size=9, title_size=10, rx=5, pad=2)
        s.arrow(63, 55, 98, y + 15, color="muted", sw=1.2)
    return s.render()

def mini_ma():
    s = Svg(200, 110, "Dos barras: sinergias netas que valen el 27,5% del valor de la empresa objetivo frente a una prima pagada del 35%; la diferencia destruye valor.")
    base = 92
    for x, v, lab, tone in [(18, 27.5, "sinergias", "green"), (78, 35, "prima", "orange")]:
        col = C[tone]
        s.rect(x, base - v * 2, 40, v * 2, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(x + 20, base - v * 2 - 4, _n(v, 1 if v % 1 else 0) + "%", size=9.5, bold=True)
        s.text(x + 20, base + 12, lab, size=9.5, color="muted")
    s.line(8, base, 126, base, color="muted")
    s.line(58, base - 55, 118, base - 55, color="red", dash="3 2")
    s.text(160, 36, "prima", size=9.5, color="red", bold=True)
    s.text(160, 48, "> sinergias", size=9.5, color="red", bold=True)
    s.text(160, 64, "= valor", size=9.5, color="red", bold=True)
    s.text(160, 76, "destruido", size=9.5, color="red", bold=True)
    return s.render()

def mini_restr():
    s = Svg(200, 110, "Un negocio con pérdidas se bifurca en dos opciones: arreglarlo (activos, capital, gestión) o abandonarlo (venta, cosecha, liquidación).")
    s.box(4, 38, 62, 34, "unidad con\npérdidas", tone="grey", size=9.5, rx=5, pad=2)
    s.box(96, 6, 100, 44, "activos; capital; gestión", title="Arreglar", tone="blue", size=9, title_size=10, rx=5, pad=3)
    s.box(96, 60, 100, 44, "venta; cosecha; liquidación", title="Salir", tone="red", size=9, title_size=10, rx=5, pad=3)
    s.arrow(67, 50, 94, 30, color="blue", sw=1.3)
    s.arrow(67, 62, 94, 80, color="red", sw=1.3)
    return s.render()


CHAPTERS = [
    dict(
        title="Dónde crecer: la matriz producto-mercado de Ansoff",
        lead="El crecimiento va en cuatro direcciones según el producto y el mercado sean nuevos o no; el riesgo crece a medida que la empresa se aleja de lo que conoce.",
        mini=mini_ansoff(),
        gl="Producto actual o nuevo × mercado actual o nuevo: el riesgo crece cuanto más se aleja la empresa de lo que conoce.",
        steps=[dict(
            id="u7-ansoff",
            title="Cuatro direcciones de crecimiento y la brecha de crecimiento",
            kp="La matriz de Ansoff (matriz producto-mercado) responde a la primera pregunta de la estrategia corporativa: <b>en qué dirección "
               "crecer</b>. Cruza <b>productos existentes o nuevos</b> con <b>mercados existentes o nuevos</b>. Tres celdas son de expansión, "
               "<b>penetración en el mercado</b>, <b>desarrollo de productos</b> y <b>desarrollo de mercados</b>; la cuarta, la "
               "<b>diversificación</b>, supone productos nuevos para mercados nuevos. El riesgo y la necesidad de capacidades nuevas crecen al "
               "alejarse de la celda 1, y la <b>brecha de crecimiento</b> muestra hasta dónde llegan las celdas más seguras.",
            fig=B.fig_ansoff_frame("es"),
            ft="El marco: producto × mercado y la brecha de crecimiento",
            side=["La matriz nombra la dirección de cada paso; las barras suman lo que dan las tres celdas de expansión y dejan la brecha "
                           "que solo cierra un riesgo mayor o una meta menor."],
            cap="Las cuatro direcciones de Ansoff y la brecha de crecimiento, dibujadas sin cifras: el caso de abajo sitúa una empresa real en cada celda y mide su brecha.",
            pts=[
                ("Dos preguntas, cuatro direcciones", "Toda opción de crecimiento responde a dos preguntas: ¿vende la empresa un producto que ya "
                 "fabrica o uno nuevo, y a clientes que ya atiende o a otros nuevos? Las respuestas dan cuatro direcciones, numeradas según lo que "
                 "se alejan del negocio actual. La matriz dice dónde crecer, no cómo: el mismo movimiento puede hacerse con medios propios, con un "
                 "socio o comprando, y el método nunca cambia la celda."),
                ("Penetración en el mercado", "La penetración vende más de los mismos productos en el mismo mercado: gana a quien nunca compró la "
                 "categoría, quita clientes a los rivales, aumenta cuánto y con qué frecuencia compra cada cliente o compra a un rival para quedarse "
                 "con su clientela. Es la celda de menos riesgo porque usa lo que la empresa ya sabe hacer, pero la limita el tamaño del mercado: en "
                 "un mercado maduro cada punto de cuota se le quita a un rival que responde."),
                ("Desarrollo de productos", "El desarrollo de productos ofrece productos nuevos o mejorados a los clientes que la empresa ya "
                 "atiende, mediante innovación o una gama más amplia. Reutiliza la marca, el canal y el conocimiento del cliente, así que su riesgo "
                 "está en el propio producto: la empresa debe dominar una tecnología o un proceso nuevos, y el producto nuevo puede canibalizar al "
                 "antiguo en lugar de sumarse a él."),
                ("Desarrollo de mercados", "El desarrollo de mercados lleva los productos actuales a segmentos, usos, canales o países nuevos. El "
                 "producto está probado, así que el riesgo está en el mercado: clientes, normas y rivales distintos que la empresa aprende a "
                 "conocer con un coste. Salir al exterior es el caso más grande y añade la distancia CAGE; un país nuevo con el mismo "
                 "producto es desarrollo de mercados, no diversificación."),
                ("Diversificación", "La diversificación ofrece productos nuevos a mercados nuevos, así que la empresa debe aprender ambas cosas a la "
                 "vez y es donde menos puede reutilizar. Por eso es la celda de más riesgo y la que con más frecuencia se aborda comprando. Que cree "
                 "valor depende de si el negocio nuevo comparte recursos con los antiguos (relacionada) o solo un centro corporativo (no "
                 "relacionada)."),
                ("La brecha de crecimiento", "La brecha de crecimiento compara el objetivo con el punto al que llegará la empresa: objetivo − hoy − "
                 "lo que aporta cada celda de expansión. Cada opción se mide con los datos del caso y se cuentan primero las más baratas y seguras; "
                 "lo que falta debe venir de la diversificación, de una adquisición o de un objetivo menor. La opción que cubre la brecha se juzga "
                 "después por su rentabilidad, no por los ingresos que añade, porque crecer comprando a cualquier precio destruye valor."),
            ],
            how=["En un caso, sitúa cada opción en una celda, mide lo que aporta con los datos de los anexos y súmalo desde hoy. Recomienda primero "
                 "las celdas de menos riesgo, muestra la brecha que queda y di cómo debería hacerse el movimiento más arriesgado (crear, aliarse o "
                 "comprar)."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney nació en 1923 como estudio de animación; Mickey Mouse apareció en 1928 y Blancanieves, su primer largometraje, en 1937. "
                "Abrió Disneyland en California en 1955 y Walt Disney World en Florida en 1971, y desde esas películas y esos parques ha crecido "
                "en todas las direcciones de la matriz de Ansoff: más gasto por visitante en los mismos parques, películas nuevas y un servicio de "
                "streaming para las mismas familias, la fórmula de los parques en otros países, y negocios nuevos como los cruceros y la "
                "televisión. Cuando lo que podía hacer por sí misma no bastaba, compró: Pixar, Marvel, Lucasfilm y, en 2019, la mayor parte de "
                "21st Century Fox. Los movimientos y las fechas de abajo son reales; el índice de crecimiento de la diapositiva de la brecha es "
                "ilustrativo."]),
            figs=[
                dict(case=True, t="Las cuatro celdas: Disney ha crecido en todas desde 1971", fig=B.ex_ansoff_timeline("es"),
                     cap="Los movimientos de Disney en una línea de tiempo, una franja por celda de la matriz de Ansoff, con sus fechas.",
                     side=["Cada paso conserva algo que Disney ya tenía: los mismos parques y visitantes, las mismas familias, la misma fórmula de "
                           "parque o los personajes de un negocio nuevo."]),
                dict(case=True, t="De la celda 1 a la 4: lejos de sus parques, Disney tuvo más que aprender",
                     fig=B.ex_ansoff_risk("es"),
                     cap="Qué reutilizó cada movimiento, qué tuvo que aprender Disney y el riesgo que conllevó.",
                     side=["La parte verde se encoge y la naranja crece de izquierda a derecha: el riesgo sigue a la parte de capacidades nuevas, "
                           "no al tamaño del movimiento."]),
                dict(case=True, t="La brecha de crecimiento: Disney la cerró comprando casi toda Fox",
                     fig=B.ex_ansoff_gap("es"),
                     cap="Hasta dónde llevan a Disney sus propias celdas frente a la meta (índice ilustrativo, hoy = 100) y la operación real que cerró la brecha.",
                     side=["El índice es ilustrativo; la lógica es la del curso: cuenta antes las celdas más baratas y juzga lo que cubre la brecha "
                           "por su rentabilidad, no por sus ingresos."]),
            ],
            trap="Ansoff dice <b>dónde</b> crecer, no <b>cómo</b>: el mismo desarrollo de mercados puede ser orgánico, una alianza o una adquisición. "
                 "Y un país nuevo con el mismo producto es desarrollo de mercados, no diversificación.",
            sm=["Penetración → desarrollo de productos o de mercados → diversificación: el riesgo y las capacidades nuevas crecen de la celda 1 a la 4.",
                "Brecha de crecimiento = objetivo − hoy − lo que aporta cada celda. Disney llenó todas las celdas y compró Fox para el resto."],
            rule="Clasifica cada opción de crecimiento en Ansoff, mídela y empieza por las celdas de menos riesgo.",
        )],
    ),
    dict(
        title="Fabricar o comprar: integración vertical y costes de transacción",
        lead="Una empresa trae una actividad dentro cuando usar el mercado cuesta más que gestionarla internamente.",
        mini=mini_integration(),
        gl="Hacia atrás, a los proveedores; hacia delante, a los clientes; integrar si los costes de transacción superan a los de administración.",
        steps=[dict(
            id="u7-integration",
            title="Costes de transacción frente a costes de administración",
            kp="La integración vertical decide dónde está la frontera de la empresa a lo largo del sistema de valor: lleva dentro actividades de "
               "sus proveedores (<b>hacia atrás</b>) o de sus clientes (<b>hacia delante</b>). Usar el mercado tiene <b>costes de transacción</b> "
               "(Ct: búsqueda, negociación, contratos, supervisión, ejecución); hacerlo dentro tiene <b>costes de administración</b> (Cadm). Si "
               "Ct &lt; Cadm, se compra en el mercado; si Ct &gt; Cadm, se integra.",
            fig=B.fig_integ_frame("es"),
            ft="El marco: la frontera de la empresa, y Ct frente a Cadm",
            side=["A la izquierda, las dos direcciones del sistema de valor; a la derecha, un insumo comprado o fabricado: cada barra suma "
                           "precio o coste y coste oculto; gana la más baja."],
            cap="La integración vertical y la regla de fabricar o comprar, dibujadas sin cifras: el caso de abajo muestra hacia dónde se movió una empresa real y por qué.",
            pts=[
                ("Hacia atrás y hacia delante", "Todo producto recorre un sistema de valor: proveedores, la empresa, distribuidores y "
                 "clientes finales. Integrarse hacia atrás lleva dentro una actividad del proveedor, para asegurar un insumo o su calidad; "
                 "integrarse hacia delante asume la distribución o la venta, para acercarse al cliente y quedarse con ese margen. En ambos casos la "
                 "pregunta es la misma: ¿vale más esta actividad gestionada por la empresa que comprada en el mercado?"),
                ("Costes de transacción", "Comprar en el mercado cuesta más que el precio: la empresa debe buscar proveedores, negociar, redactar y "
                 "supervisar contratos y hacerlos cumplir cuando algo falla. Estos costes de transacción crecen con tres factores: la especificidad "
                 "de los activos (inversiones que solo sirven para esa relación y exponen a una de las partes al hold-up), la incertidumbre "
                 "(resultados difíciles de definir o medir en un contrato) y la frecuencia (la misma operación repetida lo bastante como para "
                 "justificar una estructura propia)."),
                ("Costes de administración", "Hacer la actividad dentro también cuesta: coordinación y gastos generales, capital inmovilizado en "
                 "activos que quizá no se usen del todo e incentivos más débiles, porque una unidad interna ya no tiene que ganarse el negocio "
                 "frente al mercado. Integrarse añade además rigidez, porque la empresa puede quedar atada a una tecnología vieja, y un proveedor "
                 "especializado con escala suele fabricar el insumo más barato de lo que podría la empresa."),
                ("La regla de decisión", "Compara los dos costes completos: precio de mercado más costes de transacción frente a coste propio más "
                 "costes de administración. Se compra cuando Ct &lt; Cadm y se fabrica cuando Ct &gt; Cadm. Un insumo estándar con muchos "
                 "proveedores se compra, porque la competencia mantiene bajos el precio y los Ct; un insumo específico con pocos proveedores se "
                 "fabrica, porque los Ct se disparan. Con volúmenes, el punto muerto muestra dónde se cruzan las dos rectas de coste."),
                ("La parte estratégica y las opciones intermedias", "La comparación de costes no es toda la respuesta: integrarse puede proteger una "
                 "fuente de ventaja, como un insumo escaso o la relación con el cliente, o limitarse a inmovilizar capital. Entre el mercado "
                 "y la jerarquía hay formas intermedias: los contratos a largo plazo, las licencias y las participaciones minoritarias conservan "
                 "parte del control sin poseer toda la actividad."),
            ],
            how=["En un caso, enumera los costes de transacción con pruebas del caso (pocos proveedores, activos específicos, conflictos, retrasos en "
                 "las entregas), estima los dos costes completos con las cifras de los anexos y decide. Después añade la parte estratégica: ¿poseer "
                 "la actividad protege la ventaja o solo inmoviliza capital?"],
            case=dict(name="The Walt Disney Company", ctx=[
                "Las películas de Disney necesitan un flujo constante de personajes e historias, y la empresa ha trazado su frontera de forma "
                "distinta en cada eslabón. Desde 1991 Pixar hacía películas de animación por ordenador que Disney financiaba y distribuía por "
                "contrato; cuando en 2004 fracasaron las negociaciones para renovarlo, Disney compró Pixar en 2006 por unos 7.400 M$ en acciones, "
                "y después compró Marvel (2009) y Lucasfilm (2012). Los juguetes van en sentido contrario: Disney cede la licencia de sus "
                "personajes a fabricantes como Hasbro y Mattel y cobra un royalty. En el extremo del cliente avanzó hacia delante: en 2017 "
                "anunció que sus estrenos dejarían Netflix, tomó el control de la tecnológica de streaming BAMTech y lanzó Disney+ en 2019."]),
            figs=[
                dict(t="El cálculo: fabricar o comprar 50.000 bisagras", fig=B.calc_hinges("es"),
                     cap="Ejemplo resuelto 1 de esta unidad: el coste completo de comprar frente al de fabricar, y el volumen en el que se igualan.",
                     side=["Cada coste completo es el precio o el coste propio más su coste oculto; las dos rectas se cruzan hacia las 27.800 "
                           "bisagras, el punto muerto."]),
                dict(case=True, t="Hacia atrás y hacia delante: Disney compró estudios y llegó al espectador",
                     fig=B.ex_integ_chain("es"),
                     cap="El sistema de valor de Disney: lo que posee, lo que cede con licencia y lo que deja al mercado.",
                     side=["Disney posee los eslabones donde se crean y se muestran sus personajes, y cede con licencia los que otros hacen más "
                           "barato, como las fábricas de juguetes."]),
                dict(case=True, t="Costes de transacción: altos para Pixar, bajos para los juguetes",
                     fig=B.ex_integ_drivers("es"),
                     cap="Los tres factores de los costes de transacción, y el coste de administración, para las películas de Pixar y para los juguetes.",
                     side=["Especificidad, incertidumbre y frecuencia altas encarecían el contrato con Pixar, y Disney compró; los juguetes son "
                           "trabajo estándar para muchos fabricantes: licencia."]),
                dict(case=True, t="Hacia delante: Disney pasó sus estrenos de Netflix a Disney+ (2019)",
                     fig=B.ex_integ_forward("es"),
                     cap="Ceder los estrenos a una plataforma frente a tener un servicio propio: lo que aporta y lo que cuesta cada opción.",
                     side=["La licencia traía caja sin invertir, pero el espectador y los datos se quedaban en Netflix; Disney juzgó ese coste "
                           "oculto mayor que el de gestionar su propio servicio."]),
            ],
            trap="No compares solo el precio: el proveedor puede ser más barato que tu coste propio (tiene escala) y aun así integrarse puede salir "
                 "mejor si los costes de transacción son altos. Y la integración no es todo o nada: contratos a largo plazo, licencias y "
                 "participaciones minoritarias quedan en medio.",
            sm=["Hacia atrás (proveedor) o hacia delante (cliente). Integrar cuando los Ct (búsqueda, negociación, contratos, supervisión, "
                "inversiones específicas) superan a los Cadm.",
                "Disney compró Pixar, Marvel y Lucasfilm (hacia atrás), lanzó Disney+ (hacia delante) y cede la licencia de sus juguetes (mercado)."],
            rule="Comprar cuando Ct < Cadm, fabricar cuando Ct > Cadm; la especificidad de los activos es lo que dispara Ct.".replace("<", "&lt;").replace(">", "&gt;"),
        )],
    ),
    dict(
        title="Diversificación relacionada o no relacionada, y qué aporta el centro",
        lead="La diversificación solo crea valor si los negocios valen más juntos que por separado: por recursos compartidos o por un centro corporativo que los gestiona mejor.",
        mini=mini_divers(),
        gl="Relacionada: vínculos horizontales (alcance, poder de mercado). No relacionada: vínculos verticales (parenting, reestructuración, cartera).",
        steps=[dict(
            id="u7-diversification",
            title="Sinergias horizontales frente a un centro que aporta valor",
            kp="La diversificación añade negocios con productos nuevos en mercados nuevos, y solo crea valor si los negocios valen más juntos que "
               "por separado. En la diversificación <b>relacionada</b> el valor sale de vínculos horizontales, recursos y actividades que los "
               "negocios comparten; en la <b>no relacionada</b> no los hay, así que el valor debe aportarlo el <b>centro corporativo</b>, con "
               "mejores funciones centrales, con la reestructuración o con el reparto de la caja.",
            fig=B.fig_div_frame("es"),
            ft="El marco: vínculos horizontales o un centro que aporta valor",
            side=["A la izquierda, los vínculos unen negocios que comparten un recurso; a la derecha, solo bajan desde la oficina central. "
                           "Abajo, la prueba que ambas deben superar."],
            cap="La diversificación relacionada y la no relacionada y la prueba que comparten, dibujadas sin cifras: el caso de abajo muestra un grupo construido sobre un recurso.",
            pts=[
                ("La prueba: 1 + 1 &gt; 2", "Un grupo diversificado solo tiene sentido si cada negocio vale más dentro que fuera, y Porter lo "
                 "convierte en tres pruebas. El sector nuevo debe ser atractivo (las cinco fuerzas); el coste de entrar no debe comerse el "
                 "beneficio futuro, que es donde falla una prima de adquisición alta; y el negocio debe estar mejor dentro del grupo, "
                 "gracias a una sinergia a la que se pueda dar nombre y número."),
                ("Diversificación relacionada", "Los negocios relacionados comparten recursos y actividades: una marca, una tecnología, un canal o "
                 "una competencia. Compartir da economías de alcance, un mismo recurso al servicio de varios negocios con un coste total menor, y "
                 "poder de mercado: negociación conjunta, subvenciones cruzadas entre negocios y la opción de integrarse verticalmente. El "
                 "riesgo es sobrestimar el vínculo: compartir clientes o un nombre no es sinergia si no cambia costes o ingresos."),
                ("Diversificación no relacionada", "Sin operaciones compartidas, la oficina corporativa debe aportar el "
                 "valor por sí misma, con tres papeles. Como matriz aporta funciones centrales competentes y saber hacer directivo; "
                 "como reestructuradora compra negocios y sanea sus activos, su capital y su gestión; como gestora de la cartera mueve la "
                 "caja entre ellos. Si no hace nada de esto mejor que los propios negocios o el mercado de capitales, el grupo vale menos que sus "
                 "partes, y por eso los conglomerados suelen cotizar con descuento."),
                ("Gestión de la cartera", "El papel de gestora de la cartera usa la matriz BCG: las vacas lecheras, con mucha cuota en "
                 "mercados lentos, financian a las estrellas y a los dilemas que merece la pena apoyar, y los perros se arreglan o se venden. El "
                 "centro solo aporta valor si reparte esa caja mejor de lo que lo harían los inversores comprando ellos mismos las acciones; si no, "
                 "los accionistas podrían diversificar por su cuenta, sin coste."),
                ("Motivos de los directivos", "A veces la diversificación se elige pensando en los directivos y no en los accionistas: crecer por "
                 "crecer, el prestigio, una retribución mayor o repartir un riesgo que los inversores reparten más barato por su cuenta. Estos "
                 "motivos no pasan la prueba de estar mejor dentro, y el curso los cuenta entre las razones habituales por las que la "
                 "diversificación destruye valor."),
            ],
            how=["En un caso, clasifica el negocio nuevo (relacionado a través de qué recurso, o no relacionado), da nombre a la sinergia y ponle un "
                 "número, y aplica las tres pruebas: un sector atractivo, un coste de entrada inferior al valor creado y un negocio que esté mejor "
                 "dentro del grupo."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Los negocios de Disney están unidos por un recurso: sus personajes e historias, desde Mickey Mouse y las princesas hasta los "
                "personajes de Pixar, Marvel y Star Wars. Una película crea el personaje; los parques, los cruceros, los juguetes, los "
                "videojuegos, los musicales, la televisión y Disney+ ganan dinero con él durante años y lo mantienen vivo entre película y "
                "película. Frozen (2013) siguió ese camino, y Marvel, comprada en 2009 por unos 4.000 M$ en efectivo y acciones, se compró para "
                "alimentarlo. El centro del grupo actúa además como gestor de la cartera y mueve caja de los parques y de los canales de "
                "televisión para financiar las pérdidas del streaming."]),
            figs=[
                dict(case=True, t="Diversificación relacionada: Frozen alimentó seis negocios de Disney",
                     fig=B.ex_div_related("es"),
                     cap="El recorrido de Frozen por los negocios de Disney de 2013 a 2020, una franja por negocio.",
                     side=["Cada negocio reutiliza un personaje que las películas ya han pagado, y eso son economías de alcance; el tamaño de "
                           "Disney en licencias y parques añade poder de mercado."]),
                dict(case=True, t="La prueba: Marvel superó el atractivo y estar mejor dentro; ojo al precio",
                     fig=B.ex_div_tests("es"),
                     cap="Las tres pruebas de Porter aplicadas a la compra de Marvel por Disney, con las pruebas de que estaba mejor dentro.",
                     side=["Lo que vino después confirma la prueba de estar mejor dentro: los personajes de Marvel ganaron más en Disney, en cine, "
                           "parques y Disney+, que Marvel por su cuenta."]),
                dict(case=True, t="Gestión de la cartera: parques y TV pagaron las pérdidas del streaming",
                     fig=B.ex_div_portfolio("es"),
                     cap="Los principales negocios de Disney en la matriz BCG (posiciones leídas del caso, no datos de mercado) y la caja que movió el centro.",
                     side=["Los parques son la vaca lechera y Disney+ el dilema; el centro solo aporta valor si financia la apuesta del streaming "
                           "mejor de lo que lo harían los inversores."]),
            ],
            trap="Compartir clientes o un nombre no es sinergia si no cambia costes o ingresos. Y diversificar porque al grupo le sobra caja, o por "
                 "prestigio, no pasa la prueba de estar mejor dentro.",
            sm=["Relacionada: recursos y actividades compartidos (alcance, poder de mercado). No relacionada: un centro que aporta valor "
                "(parenting, reestructuración, cartera).",
                "Tres pruebas: sector atractivo, coste de entrada, estar mejor dentro. Disney: un fondo de personajes en todos sus negocios."],
            rule="Diversifica solo donde puedas nombrar el recurso compartido, o la habilidad del centro, y ponerle un número.",
        )],
    ),
    dict(
        title="Crear, aliarse o comprar: desarrollo interno, alianzas y fusiones y adquisiciones",
        lead="Una vez clara la dirección, toca elegir el método: hacerlo uno mismo, cooperar con un socio o comprar una empresa que ya funciona.",
        mini=mini_modes(),
        gl="Crear: control, pero lento. Aliarse: compartido, más rápido, reversible. Comprar: rápido y con control, pero prima y riesgo de integración.",
        steps=[dict(
            id="u7-modes",
            title="Elegir el método de crecimiento y los siete tipos de alianza",
            kp="Una vez clara la dirección, la empresa elige el método de crecimiento: el <b>desarrollo interno</b> (crear con sus propios "
               "recursos), una <b>alianza estratégica</b> (cooperar con socios que mantienen su personalidad jurídica) o una <b>fusión o "
               "adquisición</b>. Ningún método es el mejor en general: cada uno gana en algunos de los cinco criterios, velocidad, control, coste "
               "y capital, riesgo de integración y reversibilidad, y es el caso el que decide cuáles importan.",
            fig=B.fig_modes_frame("es"),
            ft="El marco: crear, aliarse o comprar según cinco criterios",
            side=["Lee una fila para comparar los métodos en un criterio: verde es fortaleza y rojo, debilidad. Velocidad frente a control "
                           "y reversibilidad es el dilema habitual."],
            cap="Los tres métodos de crecimiento en los cinco criterios, dibujados sin empresas: el caso de abajo muestra qué criterio decidió cada elección real.",
            pts=[
                ("Crear: desarrollo interno", "Crear mantiene el control total y evita repartir beneficios, unir cadenas de valor o mezclar culturas, "
                 "y reparte la inversión en el tiempo sin pagar prima. Su precio es el tiempo: las capacidades nuevas tardan años en desarrollarse, "
                 "y en un mercado rápido los rivales se quedan antes con los mejores clientes. Encaja cuando la capacidad está cerca de lo que la "
                 "empresa ya hace y la velocidad no es decisiva."),
                ("Aliarse: alianzas", "Una alianza pone en común recursos y capacidades mientras cada socio mantiene su personalidad jurídica y "
                 "económica. Da acceso a mercados, dinero, saber hacer, costes menores o tecnología con menos capital, y se puede deshacer. Funciona "
                 "cuando el socio aporta fortalezas complementarias y difíciles de copiar y ambos confían el uno en el otro; falla por conflictos de "
                 "control, beneficios que se reparten y saber hacer que se escapa hacia un futuro rival. El curso distingue siete tipos, de vínculo "
                 "más laxo a más estrecho: contrato a largo plazo, franquicia, licencia, subcontratación, spin-off, consorcio y empresa mixta, "
                 "con la UTE como versión temporal."),
                ("Comprar: fusiones y adquisiciones", "Comprar es el método más rápido y da el control total por encima de la mitad de las acciones, "
                 "junto con recursos que no se podrían crear a tiempo. Sus costes llegan el primer día: una prima, a menudo superior al "
                 "30%, y un riesgo de integración que está detrás de la mayoría de las operaciones fallidas. Encaja cuando la velocidad importa y "
                 "la empresa comprada tiene algo único, siempre que el precio quede por debajo del valor que aporta."),
                ("Los cinco criterios", "Velocidad, control, coste y capital, riesgo de integración y reversibilidad rara vez apuntan en la misma "
                 "dirección, así que la elección es un compromiso: comprar es rápido pero caro y difícil de deshacer, crear da control pero es "
                 "lento, y aliarse queda en medio. Pon números a las opciones cuando el caso lo permita, con el VAN, y después pondera los "
                 "criterios que el caso subraya. El mismo compromiso vuelve cuando una empresa elige cómo entrar en un país."),
            ],
            how=["En un caso, nombra las opciones, puntúalas en los cinco criterios con las pruebas del caso, valóralas cuando los anexos lo permitan "
                 "y recomienda una con el criterio que la decide. Si es una alianza, nombra el tipo con precisión."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney ha usado todos los métodos de crecimiento. Construyó por sí misma sus parques de Estados Unidos, Disneyland en 1955 y Walt "
                "Disney World en 1971, y creó Disney+ dentro de casa sobre una tecnología de streaming que había comprado. Fuera eligió una fórmula "
                "distinta para cada parque: Tokyo Disneyland (1983) es propiedad de una empresa japonesa que lo gestiona con licencia, Disneyland "
                "París (1992) empezó como una sociedad cotizada con accionistas externos a los que Disney compró su parte en 2017, y Hong Kong "
                "(2005) y Shanghái (2016) son empresas mixtas con el Gobierno de Hong Kong y con un grupo estatal de Shanghái. Para conseguir "
                "personajes e historias compró empresas: Pixar, Marvel, Lucasfilm y la mayor parte de 21st Century Fox."]),
            figs=[
                dict(t="El cálculo: crear, aliarse o comprar para PagoYa", fig=B.calc_pagoya("es"),
                     cap="Ejemplo resuelto 3 de esta unidad: los tres métodos valorados con el VAN, beneficios perpetuos al 10%.",
                     side=["Una perpetuidad vale beneficio / tipo un año antes del primer pago; descuéntala a hoy y resta lo que pagas."]),
                dict(case=True, t="Crear, aliarse o comprar: Disney ganó un criterio y cedió otro cada vez",
                     fig=B.ex_modes_tradeoff("es"),
                     cap="Tres elecciones reales de Disney, cada una entre el criterio que cedió y el que la decidió.",
                     side=["Cada elección renunció a algo: el parque de Florida tardó años, Shanghái comparte el control con un socio estatal y "
                           "Marvel costó una prima; cada una ganó en lo decisivo."]),
                dict(case=True, t="Aliarse: fuera, Disney eligió una fórmula distinta para cada parque",
                     fig=B.ex_modes_parks("es"),
                     cap="Los parques de Disney en una línea de tiempo, coloreados según el método de entrada.",
                     side=["La celda de Ansoff es la misma; cambia quién invierte, quién controla y quién se queda el beneficio, desde una licencia "
                           "sin capital de Disney hasta la propiedad total."]),
                dict(case=True, t="Siete tipos de alianza: Disney licencia lo pequeño y comparte lo grande",
                     fig=B.ex_modes_alliances("es"),
                     cap="Los siete tipos de alianza del curso, de más laxa a más estrecha, con el uso que hace Disney de cada uno.",
                     side=["Disney usa los dos extremos de la escala: licencias y contratos si un socio puede hacer el trabajo, empresas mixtas si "
                           "un mercado exige una gran inversión compartida."]),
            ],
            trap="Una empresa mixta es una empresa nueva propiedad de los socios; un consorcio o un contrato a largo plazo no lo son. En una "
                 "franquicia el franquiciado lleva todo el negocio con tu formato; en una licencia solo paga por usar un activo.",
            sm=["Crear = control, lento; aliarse = compartido, más rápido, reversible; comprar = rápido, control total, prima y riesgo de integración.",
                "Siete tipos de alianza: contrato, franquicia, licencia, subcontratación, spin-off, consorcio, empresa mixta/UTE. Parques Disney: "
                "propios, con licencia, empresas mixtas."],
            rule="Elige el método por velocidad, control, coste y reversibilidad, y nombra con precisión el tipo de alianza.",
        )],
    ),
    dict(
        title="Fusiones y adquisiciones: sinergias, prima, riesgos y defensas",
        lead="Una adquisición solo crea valor si las sinergias, netas de costes de integración, valen más que la prima pagada.",
        mini=mini_ma(),
        gl="Valor para el comprador = independiente + sinergias − costes de integración; pagar más que eso destruye valor.",
        steps=[dict(
            id="u7-ma",
            title="¿Creará valor la operación? El puente de sinergias",
            kp="En una <b>fusión</b> dos empresas se combinan en una sola entidad jurídica; en una <b>adquisición</b> una compra las acciones de "
               "otra y ambas pueden seguir existiendo. El comprador suele pagar una <b>prima</b> sobre el valor de mercado, a menudo superior al "
               "30%, y el curso cita que entre el 70% y el 90% de las adquisiciones destruyen valor para los accionistas del comprador. Una "
               "operación solo crea valor si las <b>sinergias</b>, netas de los costes de integración, valen más que la prima.",
            fig=B.fig_ma_frame("es"),
            ft="El marco: el puente de sinergias y el control según la participación",
            side=["Las barras suben del valor independiente de la empresa comprada a su valor para este comprador; si la barra del precio "
                           "es más alta, la prima ha regalado las sinergias."],
            cap="El puente de sinergias, las reglas que lo acompañan y el control que da cada participación, dibujados sin cifras: el caso de abajo los llena con operaciones reales.",
            pts=[
                ("Fusión o adquisición", "En una fusión queda una sola entidad jurídica: dos empresas crean una nueva (fusión pura), una absorbe a "
                 "la otra (absorción) o una empresa separa una unidad que se fusiona con otra (escisión). En una adquisición el comprador toma una "
                 "participación en la empresa comprada, que puede seguir como filial. Se paga en efectivo, con deuda o con acciones del comprador, y "
                 "si la empresa cotiza el instrumento es una oferta pública de adquisición (OPA) a todos los accionistas. Los motivos que da el "
                 "curso son la velocidad, recursos que el comprador no tiene, las sinergias, la concentración de un sector y la entrada en "
                 "segmentos nuevos."),
                ("Valor independiente", "El puente parte de lo que vale la empresa comprada por sí sola: su mercado y su fase, sus competidores y "
                 "sustitutivos, su cuota y sus resultados recientes, valorados como cualquier inversión con sus flujos de caja descontados. Si cotiza, "
                 "la cotización es la primera referencia. Lo que la empresa podría lograr sin este comprador va aquí y no entre las sinergias, o el "
                 "comprador paga dos veces por el mismo valor."),
                ("Sinergias y costes de integración", "Las sinergias son el valor extra que solo se crea porque las dos empresas se unen. Las de "
                 "costes salen de la escala en personal, edificios, distribución, producción e I+D, y son las más fiables; las de ingresos salen de "
                 "vender los productos del otro, canales nuevos, tecnología o talento, y son las más difíciles de lograr. Ambas llegan más tarde y "
                 "son inciertas, así que se valoran en valor actual (una perpetuidad de S al año vale S / r) y se restan los costes de integración "
                 "de unir sistemas, personas y marcas."),
                ("La prima y la regla del valor", "La prima es lo que se paga por encima del valor independiente, y se la llevan el primer día los "
                 "accionistas de la empresa comprada. El comprador solo gana si las sinergias netas la superan, así que la prima máxima es sinergias "
                 "netas / valor independiente, y de ella sale el precio máximo. Una guerra de ofertas sube la prima sin cambiar las sinergias: suele "
                 "ganar quien más las ha sobrestimado, una de las razones por las que tantas adquisiciones destruyen valor."),
                ("Riesgos", "La lista de comprobación pone los riesgos frente a las sinergias. Los financieros son el precio, su financiación y los "
                 "errores al estimar flujos o sinergias; los legales, las autoridades de competencia y los permisos, que pueden obligar a vender o "
                 "bloquear la operación; los rivales pueden pujar contra el comprador o copiar las sinergias; y los de integración están en las "
                 "operaciones, la cultura y la tecnología, donde sistemas y líderes que chocan hacen perder a las personas por las que se pagó."),
                ("Control por participación y defensas", "Lo que controla el comprador depende de su participación: por debajo del 50%, una "
                 "minoría con influencia pero sin mando; del 50% al 80%, control mayoritario que gestiona y consolida la empresa; por encima del "
                 "80%, control absoluto. La empresa objetivo puede resistirse a una oferta hostil con defensas, el chantaje (greenmail: recomprar "
                 "con prima las acciones del tiburón), los blindajes (grandes indemnizaciones a los directivos despedidos) o las píldoras venenosas "
                 "(acciones nuevas baratas para los accionistas actuales si triunfa la oferta), que pueden proteger a los grupos de interés pero "
                 "también atrincherar a los directivos frente a una buena oferta."),
            ],
            how=["En un caso, valora la empresa por sí sola, suma cada sinergia en valor actual, resta los costes de integración y compara el "
                 "resultado con el precio: di si la operación crea valor, cuál es la prima máxima y qué riesgos de la lista podrían frenarla. "
                 "Después indica el control que da la participación propuesta."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney es uno de los compradores más activos de su sector, y sus grandes operaciones muestran cada parte del marco de fusiones y "
                "adquisiciones. Compró Pixar en 2006 por unos 7.400 M$ en acciones, y Marvel en 2009 y Lucasfilm en 2012 por unos 4.000 M$ cada "
                "una. Su mayor operación fue 21st Century Fox: Disney acordó en diciembre de 2017 comprar la mayor parte de los activos de cine, "
                "televisión e internacionales de Fox, Comcast presentó en junio de 2018 una oferta mayor en efectivo, Disney subió la suya a "
                "71.300 M$ en efectivo y acciones y Comcast se retiró; la operación se cerró en marzo de 2019. Con ella llegó la mayoría de Hulu, "
                "que Disney llevó después al 100%. Los precios son los publicados."]),
            figs=[
                dict(case=True, t="Sinergias: Disney pagó Pixar en 2006; las sinergias llegaron durante años",
                     fig=B.ex_ma_pixar("es"),
                     cap="El precio que pagó Disney por Pixar en 2006 y las sinergias que llegaron después, en una línea de tiempo.",
                     side=["La operación se cita como un éxito porque lo que Disney obtuvo en parques, productos y con los líderes de Pixar en "
                           "Disney Animation valió más que la prima pagada."]),
                dict(case=True, t="La prima: la puja con Comcast subió Fox de 52.400 M$ a 71.300 M$",
                     fig=B.ex_ma_fox_price("es"),
                     cap="Las tres ofertas por 21st Century Fox (2017–2018) y lo que el precio extra supuso para la regla del valor.",
                     side=["La guerra de ofertas añadió unos 19.000 M$ al precio y ninguna sinergia: a un 10% ilustrativo, eso solo igualaba las "
                           "sinergias de costes que anunció Disney."]),
                dict(case=True, t="Riesgos: la compra de Fox tocó las casillas legal, financiera y de rivales",
                     fig=B.ex_ma_fox_risks("es"),
                     cap="La lista de comprobación de fusiones y adquisiciones llena con la compra de Fox: las sinergias que esperaba Disney y los riesgos que trajo.",
                     side=["Los reguladores obligaron a vender las 22 cadenas deportivas regionales de Fox y la oferta de Comcast fijó el precio: "
                           "dos riesgos con coste antes de las sinergias."]),
                dict(case=True, t="Control por participación: Disney pasó del 30% al 100% de Hulu",
                     fig=B.ex_ma_hulu("es"),
                     cap="La participación de Disney en Hulu a lo largo del tiempo, frente a los umbrales de control del 50% y el 80%.",
                     side=["Como socio minoritario Disney debía ponerse de acuerdo con estudios rivales; con la mayoría en 2019 gestionó Hulu, y "
                           "con el 100% pudo integrarlo en Disney+ sin nadie más."]),
            ],
            trap="No cuentes sinergias que el comprador podría lograr sin comprar, o que los rivales pueden copiar. La prima se paga el primer día, "
                 "mientras que las sinergias llegan después y son inciertas: descuéntalas y resta los costes de integración.",
            sm=["Valor para el comprador = independiente + VA(sinergias) − costes de integración; prima inferior a las sinergias netas. Control: "
                "&lt;50% minoritario, 50 a 80% mayoritario, &gt;80% absoluto.",
                "Disney: las sinergias de Pixar superaron su prima; la guerra de ofertas por Fox subió el precio en unos 19.000 M$."],
            rule="Paga una prima inferior a las sinergias netas, o retírate.",
        )],
    ),
    dict(
        title="Reestructuración y abandono: lo que la empresa deja de hacer",
        lead="Cuando un negocio destruye valor, el centro intenta primero arreglarlo (activos, capital, gestión) y, si no, lo abandona mediante venta, cosecha o liquidación.",
        mini=mini_restr(),
        gl="Arreglarlo (activos, capital, gestión) o abandonarlo: venta, cosecha o liquidación, la que más valga.",
        steps=[dict(
            id="u7-restructuring",
            title="Arreglarlo o dejarlo",
            kp="La reestructuración es lo contrario del crecimiento: la empresa redefine su campo de actividad cuando un negocio destruye valor. "
               "Primero diagnostica por qué, después intenta arreglar el negocio por dentro reestructurando sus <b>activos</b>, su <b>capital</b> "
               "o su <b>gestión</b>; si no basta, opta por el abandono mediante <b>venta</b>, <b>cosecha</b> o <b>liquidación</b>, la que más "
               "valga.",
            fig=B.fig_restr_frame("es"),
            ft="El marco: diagnosticar, arreglar dentro o salir por el mayor valor",
            side=["Lee de izquierda a derecha: la causa decide si el negocio se puede arreglar dentro, y solo cuando no se puede se comparan las "
                  "tres salidas por el valor de cada una."],
            cap="Del diagnóstico a la decisión, dibujado sin cifras: el caso de abajo muestra cada remedio y cada salida en un mismo grupo.",
            pts=[
                ("Diagnosticar la causa", "Los detonantes son las pérdidas o un negocio sin sinergias con el resto del grupo, pero el remedio "
                 "depende de la causa. El curso cita la gestión ineficiente, un crecimiento por encima de la capacidad de la empresa, una "
                 "estrategia competitiva equivocada, los costes altos, los rivales nuevos y una caída estructural de la demanda. Las cuatro "
                 "primeras suelen poder arreglarse dentro; las dos últimas cambian el propio sector y a menudo piden una salida, como en la fase "
                 "de declive del ciclo de vida."),
                ("Reestructurar activos y capital", "La reestructuración de activos vende o cierra los activos improductivos y recorta la base de "
                 "costes, para que el negocio conserve solo lo que gana su coste de capital. La de capital cambia la mezcla de deuda y fondos "
                 "propios: más fondos propios cuando la deuda pesa demasiado, más deuda cuando un negocio sólido puede soportarla. Ambas reparan las "
                 "cifras pero no la razón por la que fallaron, así que no bastan si la causa era la estrategia o el mercado."),
                ("Reestructurar la gestión", "La reestructuración de la gestión cambia el equipo directivo, la estructura y las líneas de reporte: "
                 "quién controla cada presupuesto y quién responde de cada resultado. Es el remedio cuando la causa es una gestión ineficiente o una "
                 "estructura que ya no encaja con la estrategia, la idea de que la estructura sigue a la estrategia. Es también el cambio "
                 "más difícil, porque mueve poder y puestos de trabajo, y necesita una buena gestión del cambio."),
                ("Salir: venta, cosecha o liquidación", "La venta pasa el negocio a quien lo valora más: otra empresa, el público mediante una "
                 "oferta pública de venta (OPV) o sus directivos en una compra por la dirección. La cosecha deja de invertir, fija precios para "
                 "sacar el máximo de caja y deja que el negocio encoja antes de cerrarlo. La liquidación vende los activos uno a uno. La cosecha no "
                 "rescata nada: saca la caja durante la caída y puede acelerar el declive."),
                ("Elegir el mayor valor", "Las salidas se comparan como valores en la misma fecha: el precio de venta hoy, el valor actual de la caja "
                 "de la cosecha y lo que se obtiene por los activos. Elige el mayor, pero revisa las estimaciones cuando dos estén cerca, "
                 "porque la oferta de un comprador es segura y la caja de la cosecha no, y comprueba qué da la unidad al resto del grupo: clientes "
                 "compartidos, capacidad o una marca pueden irse con ella."),
            ],
            how=["En un caso, nombra la causa de las pérdidas con las pruebas del caso, di si puede arreglarse dentro y con qué tipo de "
                 "reestructuración y, si no, valora las tres salidas y recomienda la mayor. Añade la parte de las personas: anunciar pronto una "
                 "salida protege el precio, pero exige un plan para la plantilla y los clientes."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Después de 2019 Disney afrontó varios problemas a la vez: el streaming perdía dinero cada año mientras Disney+ crecía, el abandono "
                "de la televisión de pago reducía la audiencia de sus canales tradicionales y una reorganización de 2020 había "
                "alejado las decisiones de presupuesto de quienes hacían los contenidos. Bob Iger volvió como consejero delegado en noviembre de "
                "2022 y en 2023 reorganizó el grupo en tres segmentos, recortó unos 7.000 empleos y fijó un objetivo de ahorro de 5.500 M$; el "
                "streaming tuvo su primer beneficio en 2024. Disney también ha salido de negocios: vendió Miramax en 2010, vendió las cadenas "
                "deportivas regionales de Fox en 2019 por exigencia de los reguladores, cerró el estudio de animación Blue Sky en 2021 y en 2024 "
                "integró su negocio en la India en una empresa mixta dirigida por Reliance."]),
            figs=[
                dict(t="El cálculo: vender, cosechar o liquidar una división", fig=B.calc_harvest("es"),
                     cap="Ejemplo resuelto 6 de esta unidad: descuenta la caja de la cosecha año a año y compárala con la oferta y con el valor de los activos.",
                     side=["La caja de cada año se divide por 1,1 elevado a su año: 7,27 + 4,96 + 4,51 = 16,7, algo menos que la oferta de 18 M€, "
                           "así que vender gana por poco."]),
                dict(case=True, t="Diagnosticar la causa: cada problema de Disney tras 2020 tuvo su remedio",
                     fig=B.ex_restr_diag("es"),
                     cap="Cinco causas de la lista del curso, las pruebas en el caso de Disney y el remedio que eligió.",
                     side=["Crecimiento desbordado, gestión y costes se arreglaron dentro; el declive de la televisión y los derechos perdidos en "
                           "la India llevaron a la cosecha y a salir en parte."]),
                dict(case=True, t="Reestructurar la gestión: en 2023 el presupuesto volvió a los creativos",
                     fig=B.ex_restr_mgmt("es"),
                     cap="La estructura de Disney antes y después de la reorganización de 2023.",
                     side=["En 2020 una unidad de distribución aparte decidía adónde iba cada contenido y con qué presupuesto; desde 2023 los "
                           "líderes de cada segmento controlan ambas cosas."]),
                dict(case=True, t="Salir: Disney usó las tres vías, una venta, una cosecha y un cierre",
                     fig=B.ex_restr_exits("es"),
                     cap="Las salidas de Disney ordenadas por los tres tipos del curso; leer los canales de televisión como una cosecha es una interpretación del caso.",
                     side=["Cada salida sigue la regla del valor: venta cuando un comprador valoraba la unidad más que Disney, cierre cuando no "
                           "quedaban ni comprador ni caja."]),
            ],
            trap="La cosecha no rescata un negocio: lo deja encoger mientras saca la caja. Y la unidad con pérdidas no siempre es la que hay que "
                 "dejar: comprueba antes qué aporta al resto del grupo.",
            sm=["Arreglar dentro: activos, capital o gestión. Salir: venta, cosecha o liquidación, la que más valga.",
                "Disney 2023: tres segmentos, unos 7.000 empleos y 5.500 M$ de ahorro; vendió Miramax y las cadenas deportivas de Fox y cerró Blue Sky."],
            rule="Diagnostica la causa, arregla lo que se pueda y, si no se puede, sal por el mayor valor.",
        )],
    ),
]

EXS = [
    ("Un fabricante de muebles compra 50.000 bisagras al año a 2,00 € cada una. Buscar, negociar y supervisar al proveedor cuesta 30.000 € al año, y "
     "las entregas tardías cuestan otros 20.000 € en producción parada. Fabricar las bisagras exige máquinas con 60.000 € de amortización anual, "
     "1,10 € de materiales y mano de obra por bisagra y 15.000 € de gastos de coordinación. ¿Fabricar o comprar? ¿Y si el volumen baja a 30.000?",
     "<p><b>Comprar</b>: 50.000 × 2,00 = 100.000 € + costes de transacción 30.000 + 20.000 = <b>150.000 €</b> (3,00 € por bisagra).</p>"
     "<p><b>Fabricar</b>: 60.000 + 50.000 × 1,10 + 15.000 = <b>130.000 €</b> (2,60 € por bisagra). Los costes de transacción (50.000 €) superan a los "
     "de administración (15.000 €) en más de lo que el coste de producción propio supera al precio de mercado (115.000 − 100.000 = 15.000 €): fabricar, "
     "con un ahorro de 20.000 € (13%).</p>"
     "<p>Con 30.000 bisagras: comprar = 60.000 + 50.000 = 110.000 €; fabricar = 60.000 + 33.000 + 15.000 = 108.000 €. Casi igual: las máquinas son un "
     "coste fijo, así que la integración solo compensa con volumen suficiente. Comprueba antes si un contrato mejor (penalizaciones por retraso) reduciría los costes de transacción.</p>"),
    ("ParqueSol, una cadena ficticia de parques infantiles con 80 M€ de ingresos, quiere 120 M€ en cuatro años. Opciones: (a) abonos anuales y más gasto "
     "por visita en sus tres parques, +10 M€; (b) centros de juego cubiertos para las mismas familias en las mismas ciudades, +8 M€; (c) un parque en "
     "Portugal, +12 M€; (d) comprar una cadena de boleras en otras ciudades, +15 M€ de ingresos con un margen del 20%, por 90 M€. Clasifica las opciones "
     "y cierra la brecha.",
     "<p>(a) <b>Penetración en el mercado</b>; (b) <b>desarrollo de productos</b> (producto nuevo, mismos clientes); (c) <b>desarrollo de mercados</b> "
     "(mismo producto, país nuevo); (d) <b>diversificación</b> por adquisición (producto nuevo, clientes nuevos).</p>"
     "<p>80 + 10 + 8 + 12 = 110 M€: una brecha de 10 M€. La opción (d) la cierra (125 M€), pero aporta 15 × 20% = 3 M€ de beneficio al año por 90 M€, "
     "una rentabilidad del 3,3%: pobre, y en la celda de más riesgo.</p><p><b>Recomendación</b>: hacer (a), (b) y (c) en ese orden, y bajar el objetivo "
     "a unos 110 M€ o buscar una diversificación relacionada que use los personajes (por ejemplo, licencias) en lugar de las boleras.</p>"),
    ("PagoYa, una fintech española ficticia, quiere entrar en México. Crear: 25 M€ hoy, beneficio de 8 M€ al año desde el año 4. Joint venture 50/50 con "
     "un banco mexicano: 10 M€ hoy, beneficio de 12 M€ al año desde el año 2, la mitad para PagoYa. Comprar una fintech local: 70 M€ hoy, beneficio de "
     "10 M€ al año desde el año 1 (sinergias incluidas). Tasa de descuento del 10%, beneficios como rentas perpetuas. ¿Qué método?",
     "<p><b>Crear</b>: (8 / 0,10) / 1,1³ = 80 / 1,331 = 60,1 → VAN 60,1 − 25 = <b>35,1 M€</b>.</p>"
     "<p><b>Joint venture</b>: (6 / 0,10) / 1,1 = 54,5 → VAN 54,5 − 10 = <b>44,5 M€</b>.</p>"
     "<p><b>Comprar</b>: 10 / 0,10 = 100 → VAN 100 − 70 = <b>30,0 M€</b>.</p>"
     "<p>La joint venture crea más valor, es rápida y reversible, y el banco aporta licencias y clientes. Sus riesgos son el control compartido y los "
     "conflictos con el socio: pactar una opción para comprar más adelante la mitad del socio. Comprar es lo más rápido, pero el precio deja el menor valor.</p>"),
    ("BuyCo ofrece 26 € por acción de TargetCo, que cotiza a 20 € y tiene 50 millones de acciones. Sinergias esperadas: 12 M€ al año de ahorro de costes y "
     "4 M€ al año de beneficio adicional por ingresos, como rentas perpetuas al 10%; los costes de integración son 30 M€. (a) ¿Crea valor la operación "
     "para BuyCo? (b) ¿Cuál es el precio máximo por acción? (c) ¿Qué controla BuyCo con el 60% de las acciones?",
     "<p>(a) Valor independiente = 20 × 50 millones = 1.000 M€. Prima = 6 / 20 = 30%, 300 M€. Sinergias netas = 12 / 0,10 + 4 / 0,10 − 30 = 120 + 40 − 30 = "
     "<b>130 M€</b>. 130 − 300 = <b>−170 M€</b>: destruye valor.</p>"
     "<p>(b) Prima máxima = 130 / 1.000 = 13%: <b>22,60 €</b> por acción.</p>"
     "<p>(c) El 60% es <b>control mayoritario</b> (del 50 al 80%): controla el consejo y consolida TargetCo, pero quedan accionistas minoritarios; por "
     "encima del 80% tendría el control absoluto.</p>"),
    ("Clasifica cada cooperación: (a) Nestlé vende café y cápsulas Starbucks en supermercados desde 2018; (b) empresarios locales que gestionan "
     "restaurantes McDonald's; (c) Airbus en 1970; (d) Inditex y Trent (grupo Tata) venden Zara en la India; (e) Foxconn monta iPhones; (f) tres "
     "constructoras hacen juntas un tramo de autopista.",
     "<p>(a) <b>Licencia</b>: el derecho a usar una marca. (b) <b>Franquicia</b> (de servicios: marca, formato y know-how). (c) <b>Consorcio</b>: "
     "varias empresas hacen lo que ninguna podría sola. (d) <b>Joint venture</b>: una empresa propiedad de ambos socios. (e) <b>Subcontratación</b>: Apple "
     "mantiene la responsabilidad del producto. (f) <b>UTE</b>: una unión temporal de empresas para un proyecto.</p>"),
    ("La división de un grupo ya no tiene beneficio operativo y necesita 5 M€ al año de inversión para seguir siendo competitiva. Un rival ofrece 18 M€ por "
     "ella. Si el grupo deja de invertir, la división genera 8 M€, 6 M€ y 4 M€ en tres años y después cierra, vendiendo sus activos por 2 M€. Vender los "
     "activos hoy daría 12 M€. Tasa de descuento del 10%. ¿Qué debe hacer el grupo?",
     "<p><b>Venta</b>: <b>18 M€</b> hoy.</p>"
     "<p><b>Cosecha</b>: 8 / 1,1 + 6 / 1,1² + (4 + 2) / 1,1³ = 7,27 + 4,96 + 4,51 = <b>16,7 M€</b>.</p>"
     "<p><b>Liquidación</b>: <b>12 M€</b>.</p>"
     "<p>Vender: 18 &gt; 16,7 &gt; 12. Antes de decidir, revisa la causa (si fuera mala gestión, una reestructuración de la gestión podría valer más que "
     "cualquier salida) y si la división da al resto del grupo sinergias que se perderían.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u7-ansoff': 'La matriz de Ansoff cruza productos y mercados existentes o nuevos: penetración, desarrollo de producto, desarrollo de mercado y diversificación. El riesgo sube al alejarse de la primera celda y la brecha de crecimiento muestra hasta dónde llegan las celdas más seguras.',
    'u7-integration': 'La integración vertical fija el límite de la empresa a lo largo del sistema de valor, hacia atrás (proveedores) o hacia delante (clientes). Si los costes de transacción (Ct) son menores que los de administración (Cadm), se compra en el mercado; si son mayores, se integra.',
    'u7-diversification': 'La diversificación añade productos nuevos en mercados nuevos y crea valor solo si los negocios valen más juntos. Relacionada: los vínculos horizontales comparten recursos y actividades. No relacionada: el valor viene de las funciones centrales, la reestructuración o la asignación de caja del centro.',
    'u7-modes': 'Tras la dirección se elige el método: desarrollo interno, alianza (los socios mantienen su identidad) o fusión o adquisición. Se comparan por velocidad, control, coste y capital, riesgo de integración y reversibilidad.',
    'u7-ma': 'Una fusión crea una sola entidad legal; una adquisición compra las acciones de otra. Se suele pagar una prima superior al 30% y el curso cita que el 70 a 90% de las operaciones destruye valor, así que solo compensa si las sinergias netas superan la prima.',
    'u7-restructuring': 'La reestructuración redefine el alcance cuando un negocio destruye valor: se diagnostica la causa, se arregla reestructurando activos, capital o dirección y, si no basta, se sale por venta, cosecha o liquidación, la que más valga.',
}
