"""Material del curso: el caso de clase del profesor (Termoibérica), los casos de clase con sus preguntas de debate, las preguntas de las
diapositivas y un repaso rápido de teoría (nuevo). Los enunciados están resumidos; las respuestas modelo se han escrito para esta página."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

TERMO = dict(
    id="qz-c01", kind="course", order=1,
    title="Termoibérica: de Paterna al mundo",
    toc="Termoibérica (caso de clase)",
    top=[9, 10],
    meta="Estrategia internacional e implantación, 10 puntos",
    card=dict(sector="Climatización", type="Estrategia internacional e implantación",
              brief="Un fabricante valenciano de bombas de calor entró a la vez en México, Chile y Marruecos con su modelo español, y a los dos años las tres operaciones pierden dinero.",
              ask="¿Qué estrategia internacional, plan de implantación y sistema de control debe llevar la consejera delegada al consejo?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Termoibérica, caso docente ficticio",
             title="Termoibérica: de Paterna al mundo", sub="Caso sobre internacionalización e implantación estratégica"),
    source="El caso de clase del profesor para 2026–27 (empresa ficticia), con el enunciado y las preguntas tal como vienen en el PDF. El PDF numera las "
           "preguntas 1–7 y 9: no hay pregunta 8, y la pregunta integradora no lleva puntos impresos (las otras siete suman 9, así que se toma como 1 punto).",
    context=[
        "<h4>1. Termoibérica: de Paterna al mundo</h4>",
        "<p>Termoibérica S.A. fabrica bombas de calor aerotérmicas y sistemas de ventilación para viviendas y pequeños edificios desde su planta de Paterna "
        "(Valencia). Fundada en 1987 por Vicente Soler, un ingeniero que empezó montando equipos de aire acondicionado para hoteles de la costa, la empresa "
        "facturó 184 millones de euros en 2023 con 920 empleados y un margen operativo del 9,8 %, por encima de la media europea del sector. Desde 2019 la "
        "dirige su hija, Marta Soler, ingeniera industrial con un MBA y ocho años en una multinacional alemana de climatización.</p>",
        "<p>La ventaja de Termoibérica siempre ha sido doble: un producto fiable y eficiente, adaptado al clima mediterráneo, y una red de 1.400 instaladores "
        "en España y Portugal que la empresa forma, certifica y fideliza con un programa de puntos. El 92 % de las ventas se hace a través de esos "
        "instaladores y de distribuidores profesionales; la marca apenas es conocida por el consumidor final. La fabricación está concentrada en Paterna, con "
        "compresores e intercambiadores comprados a proveedores asiáticos y europeos.</p>",
        "<p>En 2022 el consejo de administración, en el que se sientan los tres hermanos Soler y dos consejeros independientes, encargó a Marta un plan de "
        "crecimiento. El diagnóstico fue claro: el mercado ibérico de aerotermia crecía deprisa gracias a las ayudas europeas a la rehabilitación, pero la "
        "empresa ya tenía una cuota del 23 % y los grandes grupos japoneses y chinos estaban entrando con precios un 20 % inferiores. Seguir dependiendo de un "
        "solo mercado era arriesgado. El plan, aprobado en diciembre de 2022, fijaba un objetivo: que en 2027 el 30 % de los ingresos procediera de fuera de "
        "la península.</p>",
        "<p>Marta descartó el norte de Europa (dominado por fabricantes alemanes y nórdicos con producto para clima frío) y eligió tres mercados donde el "
        "clima, el idioma o la cercanía jugaban a favor: México, Chile y Marruecos. Para no dispersar recursos, la entrada en los tres países se haría en "
        "paralelo durante 2024, con un presupuesto total de 28 millones de euros en tres años y un equipo de proyecto en Paterna dirigido por el director "
        "comercial, Jorge Ferrer, hombre de confianza del fundador desde hacía veinte años.</p>",
        "<h4>2. Tres mercados, tres realidades</h4>",
        "<p>El equipo de proyecto partió de una premisa: el producto que triunfaba en España debía triunfar en cualquier clima templado si se vendía igual de "
        "bien. Se decidió exportar desde Paterna el mismo catálogo, con el mismo manual de instalación traducido y el mismo programa de puntos para "
        "instaladores. Cada país, sin embargo, exigió un modo de entrada distinto.</p>",
        "<p><b>México.</b> Era la gran apuesta: 130 millones de habitantes, una clase media urbana creciente y un boom de vivienda nueva en Monterrey, "
        "Guadalajara y Querétaro. Para ganar tiempo, Termoibérica compró por 11 millones de euros el 100 % de Climas del Norte, un distribuidor de Monterrey "
        "con 60 empleados y buena relación con promotores inmobiliarios. Pronto aparecieron las sorpresas. El mercado mexicano demanda sobre todo "
        "refrigeración, no calefacción, y el equipo estrella de Termoibérica, optimizado para calentar en invierno, resultaba caro y sobredimensionado. La red "
        "eléctrica (127 V y 60 Hz frente a los 230 V y 50 Hz europeos) obligó a rediseñar componentes y a pasar la certificación NOM, que tardó nueve meses. "
        "Las marcas coreanas y chinas, fabricando en la propia región, vendían equipos equivalentes un 35 % más baratos. Y los promotores no compraban por "
        "eficiencia energética, sino por precio y plazo de entrega: las ayudas públicas que habían impulsado la aerotermia en España no existían.</p>",
        "<p><b>Chile.</b> Mercado pequeño (19 millones de habitantes) pero con una regulación de eficiencia energética en edificios muy exigente y con un "
        "invierno frío en el centro y el sur, lo que encajaba con el producto. Se optó por una filial comercial propia en Santiago, creada desde cero con un "
        "director general enviado desde Valencia, Andrés Martí, y cinco empleados locales. El producto gustó y la filial consiguió homologar sus equipos para "
        "los programas públicos de recambio de calefactores de leña. El problema fue logístico y de servicio: los pedidos tardaban entre diez y catorce "
        "semanas en llegar desde Paterna, no había stock de repuestos en el país y los instaladores chilenos, acostumbrados a otras marcas, no conocían los "
        "equipos. Las ventas crecieron, pero despacio, y cada avería sin repuesto dañaba la reputación de la marca.</p>",
        "<p><b>Marruecos.</b> Un mercado de construcción en expansión, a dos horas de vuelo de Valencia, con aranceles altos para el producto terminado "
        "importado pero reducidos para componentes. La entrada se hizo mediante una joint venture al 50 % con Groupe Benali, un grupo familiar de Casablanca "
        "con negocios de distribución eléctrica y una pequeña planta de ensamblaje. El socio ponía la planta, los permisos y la red comercial; Termoibérica, "
        "la tecnología y los componentes. El plan era ensamblar localmente y vender a promotores y a hoteles. Desde el primer trimestre surgieron "
        "desacuerdos: Benali quería lanzar un equipo básico de bajo coste con marca propia y vender también a particulares; Paterna insistía en que la marca "
        "Termoibérica no podía asociarse a un producto de gama baja y en que la planta cumpliera los estándares de calidad españoles antes de producir una "
        "sola unidad.</p>",
        T([
            ["Modo de entrada", "Adquisición de distribuidor (11 M€)", "Filial comercial propia", "Joint venture 50/50 con ensamblaje local"],
            ["Qué vende el mercado", "Refrigeración, precio y plazo", "Calefacción eficiente, regulación exigente", "Construcción nueva, hoteles, sensibilidad al precio"],
            ["Presión por costes", "Muy alta (competidores asiáticos con fabricación regional)", "Media", "Alta (aranceles al producto terminado)"],
            ["Presión por adaptación local", "Alta (voltaje, certificación NOM, uso en refrigeración)", "Media (homologaciones, servicio)", "Alta (gama, marca, canal a particulares)"],
            ["Principal obstáculo en 2025", "Producto inadecuado y caro", "Logística y servicio posventa", "Conflicto con el socio sobre marca y calidad"],
        ], ["", "México", "Chile", "Marruecos"]),
        "<h4>3. Dos años de implantación: lo que se rompió</h4>",
        "<p>A finales de 2026 las cifras estaban lejos del plan. Las ventas internacionales sumaban 21 millones de euros (el 10 % del grupo, frente al 18 % "
        "previsto para ese año) y las tres operaciones perdían dinero. Pero lo que más preocupaba a Marta Soler no eran los números, sino lo que veía cuando "
        "viajaba.</p>",
        "<p><b>Estructura.</b> El proyecto internacional seguía dependiendo del director comercial de España, Jorge Ferrer, que lo gestionaba a ratos entre "
        "sus responsabilidades ibéricas. Los directores de México, Chile y Marruecos le reportaban a él, pero las decisiones de producto, precio y calidad se "
        "tomaban en los comités de Paterna, donde nadie de las filiales tenía voz. Una petición de Monterrey para fabricar una versión de solo frío tardó "
        "siete meses en obtener respuesta; la respuesta fue que no.</p>",
        "<p><b>Sistemas.</b> El ERP, el sistema de calidad y el cuadro de ventas se habían copiado tal cual de España. Los objetivos de cada filial se fijaban "
        "en unidades vendidas y los incentivos de los directores dependían en un 80 % de ese volumen. En México se vendían equipos con descuentos del 30 % "
        "para alcanzar la cifra; en Chile, el director rechazaba pedidos que no podía servir a tiempo y quedaba mal en el ranking. El consejo recibía cada "
        "trimestre un informe de dos páginas con ventas y margen por país, sin indicadores de servicio, de formación de instaladores ni de satisfacción de "
        "clientes. Nadie sabía cuántos instaladores certificados había fuera de España.</p>",
        "<p><b>Personal y habilidades.</b> Los tres directores de país eran distintos: en México siguió el antiguo dueño del distribuidor, buen vendedor pero "
        "ajeno a la cultura técnica de Termoibérica; en Chile, un expatriado valenciano sin experiencia previa fuera de España; en Marruecos, un directivo "
        "nombrado por el socio. Ninguno había pasado por la fábrica ni conocía el programa de instaladores que sostenía el negocio ibérico. En Paterna, en "
        "cambio, nadie hablaba de certificaciones mexicanas, de la ley chilena de eficiencia ni del mercado marroquí; los ingenieros veían las peticiones de "
        "las filiales como molestias que retrasaban el lanzamiento de la nueva gama europea.</p>",
        "<p><b>Estilo y valores compartidos.</b> La cultura de Termoibérica es la de una empresa familiar de ingenieros: producto perfecto, decisiones "
        "centralizadas, relaciones largas con los instaladores. En España funcionaba porque todos estaban a una hora de la fábrica. Con seis horas de "
        "diferencia horaria con Monterrey y un socio marroquí que no entendía por qué un equipo básico era un problema, la cultura se convertía en rigidez. En "
        "una reunión en Casablanca, el responsable de calidad de Paterna llegó a decir que prefería no vender a vender algo que no fuera cien por cien "
        "Termoibérica. El socio se levantó de la mesa.</p>",
        "<p><b>Estrategia.</b> Marta se dio cuenta de que la empresa nunca había decidido qué tipo de empresa internacional quería ser. Se había dado por "
        "supuesto que bastaba con replicar España. No había una respuesta a preguntas básicas: ¿se fabrica en Paterna o cerca de cada mercado? ¿Se mantiene "
        "un solo catálogo o se adapta? ¿Qué decide la central y qué decide cada país? ¿Se mide a las filiales por volumen, por margen o por construir una red "
        "de instaladores como la española?</p>",
        "<p>En octubre de 2026 el director de Chile dimitió. En noviembre, el socio marroquí envió un burofax anunciando que, si no se aprobaba el equipo "
        "básico antes de fin de año, ejercería la cláusula de salida de la joint venture.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo de administración se reúne el 18 de diciembre de 2026. Los dos consejeros independientes han pedido que se replantee todo el "
        "proyecto; uno de los hermanos Soler propone cerrar México y Marruecos y quedarse solo con Chile; el fundador, que sigue acudiendo a las reuniones, "
        "defiende que el problema es de gente y no de estrategia. Marta Soler tiene que presentar en esa reunión una propuesta en tres partes:</p>",
        "<ol><li>Una estrategia internacional explícita: qué posición adopta Termoibérica ante la presión por costes y por adaptación local, qué se "
        "estandariza y qué se adapta, y si los modos de entrada elegidos siguen siendo los adecuados.</li>"
        "<li>Un plan de implantación: qué cambios de estructura, sistemas, personas, habilidades, estilo y valores hacen falta para que esa estrategia "
        "funcione, y qué liderazgo necesita el proyecto.</li>"
        "<li>Un sistema de control: con qué indicadores sabrá el consejo, trimestre a trimestre, si la implantación avanza, y cuándo habría que corregir o "
        "abandonar un país.</li></ol>",
        "<p>El objetivo del 30 % de ingresos internacionales en 2027 ya no es alcanzable. Marta quiere proponer uno nuevo, pero sabe que, si no cambia la "
        "forma de ejecutar, cualquier cifra será papel mojado.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Resultados por país en 2026 (millones de euros)", html=T([
            ["Ventas 2026", "192,0", "12,4", "6,1", "2,5"],
            ["Ventas previstas en el plan para 2026", "190,0", "24,0", "9,0", "9,0"],
            ["Margen operativo", "10,1 %", "-8,5 %", "-3,2 %", "-21,0 %"],
            ["Plazo medio de entrega (semanas)", "2", "6", "12", "5"],
            ["Instaladores certificados por la empresa", "1.400", "35", "22", "0"],
            ["Reclamaciones de garantía por cada 100 equipos", "1,1", "4,8", "2,6", "n. d."],
            ["Rotación de la plantilla local", "4 %", "31 %", "18 %", "n. d."],
        ], ["", "España y Portugal", "México", "Chile", "Marruecos (JV, 50 %)"], num=(1, 2, 3, 4))),
        dict(title="Anexo 2. Voces de la organización (entrevistas de la CEO, noviembre de 2026)", html=T([
            ["Director de México (antiguo dueño de Climas del Norte)", "Me compraron por mi red de promotores y luego me dieron un producto que mis "
             "promotores no quieren. Pido un equipo de solo frío y me contestan desde Valencia con un correo de tres líneas."],
            ["Director de Chile (antes de dimitir)", "Cada vez que un cliente me pide un repuesto tengo que explicar que tarda doce semanas. He cumplido con la "
             "calidad y me han penalizado en el bonus por no llegar a las unidades."],
            ["Socio marroquí, Groupe Benali", "Pusimos la planta, los permisos y la red. Ellos ponen las normas. Una joint venture no es una franquicia."],
            ["Director de ingeniería, Paterna", "Tenemos una gama nueva que lanzar en Europa y 40 ingenieros. No puedo dedicar un equipo a rediseñar para 127 "
             "voltios cada vez que México pide algo."],
            ["Jorge Ferrer, director comercial", "El proyecto internacional es un 10 % del negocio y me ocupa el 50 % del tiempo. Alguien tiene que dedicarse a "
             "esto a tiempo completo, y no soy yo."],
            ["Consejero independiente", "No sé si vamos bien o mal. Me enseñan ventas y margen, pero no sé si estamos construyendo algo que dure."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        dict(pts=1.5, topic="Matriz de internacionalización",
             stem='Explica la matriz de internacionalización (presión por reducir costes frente a presión por adaptarse localmente) y sus cuatro estrategias. ¿Qué estrategia ha seguido Termoibérica de hecho entre 2024 y 2026, aunque nunca la formulara? Justifícalo con tres evidencias del caso.',
             answer="<h4>Estructura</h4><p>Tres bloques, como pide la pregunta: (1) la matriz y sus cuatro estrategias; (2) el veredicto para Termoibérica; "
                    "(3) tres evidencias, y después una línea sobre lo que implica.</p>"
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Cumplimiento del plan por país", "Ventas de 2026 como parte de las ventas del plan para 2026 (Anexo 1, M€): mide "
                             "cuánto se aleja cada operación del plan.",
                             f="cumplimiento del plan = ventas 2026 ÷ ventas del plan para 2026",
                             calc=["México    = 12,4 / 24,0 = 52%",
                                   "Chile     = 6,1 / 9,0 = 68%",
                                   "Marruecos = 2,5 / 9,0 = 28%"],
                             r="México y Marruecos, con presión alta en los dos ejes, solo alcanzan el 52% y el 28% del plan.")) +
                    "<h4>La matriz</h4><p>Eje vertical: presión por reducir costes (integración global). Eje horizontal: presión por adaptación local "
                    "(capacidad de respuesta local).</p><ul>"
                    "<li><b>Internacional</b> (baja, baja): explotar fuera el conocimiento y las competencias clave de la empresa matriz; recursos y decisiones "
                    "clave centralizados; poca adaptación. Fortaleza: aprovecha lo que hizo buena a la empresa en su país con un coste de adaptación bajo. "
                    "Límite: mal encaje local, desaprovecha las ideas locales.</li>"
                    "<li><b>Multidoméstica</b> (presión en costes baja, local alta): productos, precios y marketing adaptados país a país; descentralizada. "
                    "Fortaleza: encaje local. Límites: sin economías de escala, conocimiento difícil de transferir, riesgo de sobreadaptación.</li>"
                    "<li><b>Estandarización global</b> (presión en costes alta, local baja): un producto estándar fabricado a escala en las ubicaciones más baratas; "
                    "centralizada. Fortaleza: economías de escala y de experiencia. Límite: ignora las necesidades locales.</li>"
                    "<li><b>Transnacional</b> (alta, alta): eficiencia, adaptación local y aprendizaje a la vez; cada actividad de la cadena de valor se sitúa "
                    "donde mejor funciona, unas centralizadas y otras locales. Fortaleza: lo mejor de ambas. Límite: compleja de coordinar.</li></ul>"
                    "<h4>Veredicto y evidencias</h4><p>En la práctica Termoibérica siguió una <b>estrategia internacional</b>: replicar el modelo español y "
                    "dirigirlo desde Paterna.</p><ul>"
                    "<li><b>El mismo producto y el mismo programa en todas partes</b>: el mismo catálogo exportado desde Paterna a tres climas distintos, el "
                    "mismo manual traducido y el mismo programa de puntos para instaladores («venderlo igual»).</li>"
                    "<li><b>Decisiones centralizadas</b>: producto, precio y calidad se deciden en comités de Paterna donde ninguna filial tiene voz; la "
                    "petición de un equipo solo frío de Monterrey tardó siete meses y fue rechazada.</li>"
                    "<li><b>Sistemas copiados de casa</b>: ERP, sistema de calidad, cuadro de mando y objetivos en unidades, copiados de España.</li></ul>"
                    "<p>No es una estrategia global: una estrategia global busca escala y ubicaciones de bajo coste, mientras que Termoibérica fabrica todo en "
                    "Paterna y es un 35% más cara que los rivales regionales en México. Tampoco es multidoméstica ni transnacional: no se adaptó nada.</p>"
                    "<p class=\"reco\">Implicación: una estrategia internacional solo funciona donde ambas presiones son bajas; México y Marruecos muestran "
                    "presiones altas en los dos ejes, lo que explica un cumplimiento del plan del 52% y del 28%.</p>"),
        dict(pts=1.5, topic="Situar los países; estrategia desde 2027",
             stem='Sitúa cada uno de los tres países en la matriz según las presiones que describe el caso y argumenta qué estrategia internacional debería adoptar Termoibérica a partir de 2027. Indica expresamente qué elementos propondrías estandarizar (producto, marca, procesos, programa de instaladores) y cuáles adaptar en cada país.',
             answer="<h4>Estructura</h4><p>Situar cada país con la evidencia del caso, sacar la conclusión y cerrar con una tabla de qué estandarizar y qué adaptar.</p>"
                    "<h4>Posición de cada país</h4><ul>"
                    "<li><b>México: presión en costes alta, adaptación local alta.</b> Fabricantes asiáticos regionales un 35% más baratos y promotoras que compran por precio y "
                    "plazo; red de 127 V / 60 Hz, certificación NOM y demanda de frío más que de calefacción.</li>"
                    "<li><b>Marruecos: presión en costes alta, adaptación local alta.</b> Aranceles sobre el producto terminado y compradores sensibles al precio; el socio quiere una "
                    "gama básica, su propia marca y un canal hacia los hogares.</li>"
                    "<li><b>Chile: presiones medias en ambos ejes.</b> El producto encaja (inviernos fríos, normas de eficiencia exigentes); lo que hay que adaptar son las "
                    "homologaciones y el servicio.</li></ul>"
                    "<h4>Estrategia desde 2027</h4><p>Una estrategia <b>transnacional</b>: mantener lo que es un activo global y adaptar lo que exigen los "
                    "mercados. Estandarizarlo todo ya ha fracasado; adaptarlo todo destruiría la escala de una empresa de 213 M€.</p>"
                    + T([
                        ["Plataforma común (módulos de compresor e intercambiador, controles)", "Estandarizar", "Estandarizar", "Estandarizar"],
                        ["Promesa de marca y estándares de calidad", "Estandarizar", "Estandarizar", "Estandarizar para la marca Termoibérica; una segunda marca para el equipo básico"],
                        ["Programa de certificación de instaladores (el activo VRIO)", "Estandarizar el método, con formadores locales", "Estandarizar", "Estandarizar"],
                        ["Gama", "Adaptar: equipo solo frío o reversible para 127 V", "Mantener la gama actual", "Adaptar: equipo básico, montado en el país"],
                        ["Aprovisionamiento y montaje", "Adaptar: componentes o montaje regionales para cerrar la brecha del 35%", "Enviar desde Paterna", "Montaje local a partir de kits (aranceles bajos sobre componentes)"],
                        ["Precio, canal y servicio", "Adaptar a las promotoras", "Adaptar: stock de repuestos en Santiago, servicio local", "Adaptar: hoteles y promotoras; hogares con la segunda marca"],
                    ], ["Elemento", "México", "Chile", "Marruecos"]) +
                    "<p class=\"reco\">Recomendación: transnacional, organizada por regiones (un centro regional para América que atienda a México y Chile), "
                    "con la sede central como dueña de la plataforma, la marca, la calidad y el método de instaladores, y cada país dueño de las variantes de "
                    "gama, el precio, el canal y el servicio.</p>"),
        dict(pts=1, topic="Modos de entrada",
             stem='Compara los tres modos de entrada elegidos (adquisición, filial propia, joint venture) en términos de control, compromiso de recursos, velocidad y riesgo. ¿Fue acertado el modo de entrada en cada país? Propón, si procede, un modo alternativo para uno de ellos y justifícalo.',
             answer="<h4>Comparación</h4>" + T([
                 ["Adquisición (México)", "Alto", "Alto (11 M€ por adelantado)", "Rápida: una red desde el primer día", "Alto: pagar por activos que quizá no encajen; integración"],
                 ["Filial propia (Chile)", "Total", "Medio", "Lenta: creada desde cero", "Medio-alto: todo el riesgo es propio, pero pequeño"],
                 ["Empresa mixta 50/50 (Marruecos)", "Compartido: riesgo de bloqueo", "Medio", "Bastante rápida: planta y permisos del socio", "Conflicto con el socio, fuga de saber hacer"],
             ], ["Modo", "Control", "Compromiso", "Rapidez", "Riesgo"]) +
                    "<h4>Valoración</h4><ul><li><b>México</b>: la adquisición compró rapidez y una red de promotoras, pero fue prematura: 11 M€ por un canal "
                    "sin un producto que encaje. El modo no es el problema principal; lo es el producto.</li>"
                    "<li><b>Chile</b>: una filial encaja en un mercado pequeño y regulado donde importa controlar la marca y el servicio. El fallo es la "
                    "logística (12 semanas), no el modo: mantenerla.</li>"
                    "<li><b>Marruecos</b>: la empresa mixta tenía sentido por los aranceles y los permisos, pero un 50/50 sin un ámbito acordado (marca, gama, "
                    "clientes) lleva el bloqueo incorporado; el socio tiene la cláusula de salida.</li></ul>"
                    "<p class=\"reco\">Alternativa para Marruecos: convertir la empresa mixta en un <b>acuerdo de suministro y licencia</b>. El socio lanza su "
                    "equipo básico con su propia marca y componentes de Termoibérica, y paga un canon; Termoibérica mantiene su marca para hoteles y promotoras "
                    "y vende componentes, que entran con aranceles bajos. Elimina el bloqueo, protege la marca y conserva presencia en el país con poco capital.</p>"),
        dict(pts=2, topic="Modelo de las 7S de McKinsey",
             stem='Aplica el modelo de las 7S de McKinsey al proyecto internacional de Termoibérica. Para cada S, indica qué está fallando o qué está desalineado con la estrategia, con evidencias del caso, y señala cuál de las siete consideras el eslabón más débil y por qué.',
             answer="<h4>Estructura</h4><p>Una línea por S con su evidencia (primero las S duras: estrategia, estructura, sistemas; después las blandas: "
                    "valores compartidos, estilo, personal, habilidades) y, al final, el eslabón más débil.</p>"
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Estrategia</b>: nunca decidió qué tipo de empresa internacional quería ser; supuso que bastaba con replicar España (P1).</li>"
                    "<li><b>Estructura</b>: lo internacional lo lleva a tiempo parcial el director comercial de España («el 10% del negocio, el 50% de mi "
                    "tiempo»); decisiones en comités de Paterna sin voz de las filiales; siete meses para responder a la petición del equipo solo frío.</li>"
                    "<li><b>Sistemas</b>: ERP, calidad y cuadro de mando copiados de España; objetivos en unidades y el 80% del bonus ligado al volumen, lo que "
                    "empujó a descuentos del 30% en México (margen −8,5%) y penalizó a Chile por proteger el servicio; el consejo solo ve ventas y margen; "
                    "nadie cuenta los instaladores fuera de España.</li>"
                    "<li><b>Valores compartidos</b>: «producto perfecto, decisiones centralizadas» se convirtió en rigidez fuera: «antes no vender que vender "
                    "algo que no sea 100% Termoibérica»; el socio se levantó de la mesa.</li>"
                    "<li><b>Estilo</b>: centralizado y de arriba abajo; el fundador aún lo plantea como un problema de personas; no hay diálogo con las filiales "
                    "ni con el socio.</li>"
                    "<li><b>Personal</b>: directores de país inadecuados (un vendedor ajeno a la cultura técnica, un expatriado sin experiencia fuera, una "
                    "persona nombrada por el socio); rotación del 31% en México y del 18% en Chile; el director de Chile dimitió.</li>"
                    "<li><b>Habilidades</b>: la habilidad clave del negocio ibérico (construir una red de instaladores) no se transfirió: 35, 22 y 0 "
                    "instaladores certificados frente a 1.400 en casa; a Paterna le falta conocimiento regulatorio de los nuevos mercados; la capacidad de "
                    "ingeniería está atada a la gama europea.</li></ul>"
                    "<h4>Eslabón más débil</h4><p class=\"reco\"><b>Estrategia</b>: como nadie decidió qué significaba tener éxito fuera, todas las demás S "
                    "se copiaron de España por defecto (estructura, sistemas, personal). Los sistemas son el síntoma más urgente de corregir, porque el bonus "
                    "por volumen empuja activamente contra la estrategia; los valores compartidos son los más lentos de cambiar.</p>"),
        dict(pts=1.5, topic="Cuadro de mando integral",
             stem='Diseña un Balanced Scorecard para el negocio internacional de Termoibérica: para cada una de las cuatro perspectivas (financiera, clientes, procesos internos, aprendizaje y crecimiento) propón un objetivo estratégico y dos indicadores con su meta para 2027. Explica cómo se relacionan causalmente las perspectivas (mapa estratégico) y qué problema del sistema de incentivos actual corrige tu propuesta.',
             answer="<h4>Cuadro de mando</h4>" + T([
                 ["Financiera", "Crecimiento internacional rentable", "Ventas internacionales ≥ 28 M€ (2026: 21 M€); margen operativo fuera ≥ −2% (2026: −8,4%)"],
                 ["Clientes", "Instaladores y clientes que confían en la marca fuera de España", "Instaladores certificados fuera ≥ 150 (2026: 57); reclamaciones de garantía ≤ 2,0 por cada 100 equipos (México 4,8)"],
                 ["Procesos internos", "Servir rápido con un producto que encaje", "Plazo de entrega en Chile ≤ 4 semanas (12) con un nivel de servicio de repuestos ≥ 95%; equipo solo frío para México lanzado en el T3 2027"],
                 ["Aprendizaje y crecimiento", "Equipos locales que conocen el modelo Termoibérica", "Rotación del personal local ≤ 15% (México 31%); el 100% de los directores de país y formadores certificados en Paterna"],
             ], ["Perspectiva", "Objetivo", "Indicadores y metas para 2027"]) +
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Ventas internacionales 2026", "Ventas de los tres países fuera de España (Anexo 1, M€) y el crecimiento que exige el "
                             "objetivo de 2027.",
                             calc=["ventas fuera 2026    = 12,4 + 6,1 + 2,5 = 21,0 M€",
                                   "crecimiento al objetivo = 28 / 21,0 − 1 = 33%"]),
                        STEP("Margen operativo fuera de España 2026", "Beneficio operativo de cada país (margen operativo × ventas), sumado y "
                             "dividido entre las ventas fuera.",
                             f="margen fuera = suma de beneficios operativos ÷ ventas fuera",
                             calc=["México   = −8,5% × 12,4 = −1,054 M€",
                                   "Chile    = −3,2% × 6,1 = −0,195 M€",
                                   "Marruecos = −21,0% × 2,5 = −0,525 M€",
                                   "beneficio = −1,054 − 0,195 − 0,525 = −1,774 M€",
                                   "margen    = −1,774 / 21,0 = −8,4%"],
                             r="El negocio internacional perdió 1,8 M€ en 2026, un margen del −8,4%."),
                        STEP("Instaladores certificados fuera 2026", "Instaladores certificados por la empresa en cada país (Anexo 1).",
                             calc=["instaladores = 35 + 22 + 0 = 57"]),
                        STEP("Pesos de la nueva prima", "Los cuatro pesos del ejemplo deben sumar la prima completa.",
                             calc=["pesos = 30% + 20% + 25% + 25% = 100%"])) +
                    "<h4>Mapa estratégico</h4><p>Equipos locales formados y estables e ingeniería dedicada (aprendizaje) → servicio rápido, un producto que "
                    "encaja e instaladores certificados (procesos) → instaladores que recomiendan la marca y menos reclamaciones (clientes) → ventas a precios "
                    "sanos y margen positivo (financiera).</p>"
                    "<p class=\"reco\">Corrección de los incentivos: hoy el 80% del bonus depende de las unidades, así que los directores compran volumen con "
                    "descuentos (México −30%) y se les castiga por proteger el servicio (Chile). Hay que pagar por una combinación equilibrada, p. ej. 30% "
                    "margen, 20% ventas, 25% instaladores certificados y reclamaciones, 25% plazo de entrega y satisfacción del cliente.</p>"),
        dict(pts=1, topic="Liderazgo y gobierno corporativo",
             stem='Analiza el papel del liderazgo en la implantación: ¿qué ha fallado en el liderazgo del proyecto (CEO, director comercial, directores de país, consejo)? Propón una estructura de gobierno del negocio internacional (quién lidera, a quién reporta, qué decide la central y qué decide cada país) y justifica el perfil de la persona que debería dirigirlo.',
             answer="<h4>Qué falló</h4><ul><li><b>Consejera delegada</b>: delegó una apuesta estratégica en un directivo a tiempo parcial y nunca hizo "
                    "explícita la estrategia.</li>"
                    "<li><b>Director comercial</b>: sin tiempo, España primero, y convertido en un filtro entre las filiales y Paterna.</li>"
                    "<li><b>Directores de país</b>: perfiles equivocados y sin autoridad sobre el producto ni el precio.</li>"
                    "<li><b>Consejo</b>: aprobó un objetivo del 30% sin plan de implantación y solo lee ventas y margen.</li></ul>"
                    "<h4>Gobierno</h4><p>Crear una <b>división internacional</b> dirigida por un director internacional a tiempo completo que reporte a la "
                    "consejera delegada y forme parte del comité de dirección; los directores de país reportan a este director. Un comité internacional "
                    "mensual con ingeniería, operaciones y calidad, más una célula de ingeniería dedicada a las variantes regionales. La sede central decide "
                    "la plataforma y la tecnología, la marca, los estándares de calidad, el método de instaladores y la asignación de capital; cada país decide "
                    "las variantes de gama dentro de la plataforma, el precio, el canal, la contratación local y el servicio.</p>"
                    "<p class=\"reco\">Perfil: un director general internacional con experiencia en climatización o en equipos industriales, que haya dirigido "
                    "filiales en Latinoamérica, conozca los canales de instaladores, tenga credibilidad técnica ante los ingenieros de Paterna y un estilo "
                    "participativo y transformacional capaz de cambiar una cultura centralizada sin perder su calidad.</p>"),
        dict(pts=0.5, topic="Teoría: sistemas de planificación y control",
             stem='Define el concepto de sistemas de planificación y control y explica, con un ejemplo del caso, cómo un sistema de control mal diseñado puede empujar a la organización a comportamientos contrarios a la estrategia.',
             answer="<p><b>Definición.</b> Los procesos formales que traducen la estrategia en objetivos, presupuestos y metas para cada centro de "
                    "responsabilidad, miden el desempeño real frente a ellos y ponen en marcha las correcciones: planificar → ejecutar → medir → corregir. "
                    "Los incentivos se ligan a ellos.</p>"
                    "<p><b>Ejemplo.</b> Las filiales se medían en unidades y el 80% del bonus dependía del volumen, mientras que la estrategia necesitaba "
                    "margen, servicio y una red de instaladores. México hizo descuentos del 30% para llegar a la cifra (margen −8,5%); el director de Chile, "
                    "que protegió el servicio rechazando pedidos que no podía entregar, fue penalizado y dimitió. Lo que se mide es lo que se hace.</p>"),
        dict(pts=1, topic="Pregunta integradora: propuesta al consejo",
             stem='<b>Pregunta integradora.</b> Eres Marta Soler. Redacta en una página la propuesta que llevarás al consejo del 18 de diciembre: estrategia internacional, tres decisiones de implantación inmediatas (incluida la respuesta al socio marroquí), el nuevo objetivo de ingresos internacionales para 2028 y los cinco indicadores con los que pedirás que el consejo te evalúe cada trimestre.',
             answer="<h4>Estructura</h4><p>Primero la respuesta, después los cuatro bloques que enumera la pregunta. Una página significa párrafos cortos, "
                    "cifras y nada de repetir teoría.</p>"
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Cumplimiento del plan y pérdida fuera", "Ventas de 2026 frente al plan y pérdida operativa de los tres países "
                             "(Anexo 1, M€).",
                             f="cumplimiento del plan = ventas 2026 ÷ ventas del plan para 2026",
                             calc=["México    = 12,4 / 24,0 = 52%",
                                   "Chile     = 6,1 / 9,0 = 68%",
                                   "Marruecos = 2,5 / 9,0 = 28%",
                                   "",
                                   "pérdida   = 8,5% × 12,4 + 3,2% × 6,1 + 21,0% × 2,5",
                                   "pérdida   = 1,054 + 0,195 + 0,525 = 1,774 M€ al año"],
                             r="Fuera alcanzamos el 52%, el 68% y el 28% del plan y perdemos en torno a 1,8 M€ al año."),
                        STEP("Objetivo de ingresos internacionales para 2028", "México, Chile y Marruecos suman el objetivo; su peso en el grupo "
                             "supone que Iberia (192 M€ en 2026) crece un 4% al año durante dos años.",
                             calc=["objetivo 2028    = 24 + 12 + 4 = 40 M€",
                                   "Iberia 2028      = 192 × 1,04 × 1,04 = 207,7 M€",
                                   "grupo 2028       = 207,7 + 40 = 247,7 M€",
                                   "parte fuera      = 40 / 247,7 = 16,1%"],
                             r="Ingresos internacionales de 40 M€, en torno al 16% de un grupo de 248 M€.")) +
                    "<h4>Propuesta modelo</h4><p><b>Diagnóstico en una línea.</b> Fuera vendimos el 52%, el 68% y el 28% de lo previsto y perdemos 1,8 M€ "
                    "al año porque exportamos el modelo español sin decidir qué tipo de empresa internacional somos; es un problema de estrategia y de "
                    "ejecución, no solo de personas.</p>"
                    "<p><b>Estrategia.</b> Transnacional, con foco en América: una sola plataforma, marca, estándar de calidad y programa de instaladores; "
                    "gama, aprovisionamiento, precio y servicio adaptados a cada país. Mantenemos México y Chile y reestructuramos Marruecos.</p>"
                    "<p><b>Tres decisiones inmediatas.</b> (1) Nombrar un director internacional a tiempo completo que me reporte directamente, con una célula "
                    "de ingeniería dedicada de cuatro ingenieros. (2) Sustituir el bonus por volumen y el informe de dos páginas por un cuadro de mando "
                    "integral desde el T1 2027. (3) Marruecos: no lanzaremos un equipo de gama baja con nuestra marca; ofrecemos al socio un acuerdo de "
                    "suministro y licencia para su equipo básico de marca propia con nuestros componentes; si lo rechaza, ejercemos la cláusula de salida y "
                    "solo le suministramos componentes. En paralelo: stock de repuestos en Santiago en seis meses y un equipo solo frío para México en el T3 2027.</p>"
                    "<p><b>Nuevo objetivo.</b> Ingresos internacionales de <b>40 M€ en 2028</b> (México 24, Chile 12, Marruecos 4 en componentes y cánones), "
                    "en torno al 16% de un grupo de 248 M€ (suponiendo que Iberia crece un 4% al año, hasta unos 208 M€), con el margen "
                    "operativo internacional al menos en equilibrio. El 30% sigue siendo la ambición a largo plazo, no una fecha.</p>"
                    "<p class=\"reco\"><b>Cinco indicadores trimestrales:</b> ventas internacionales y margen operativo por país; instaladores certificados "
                    "fuera de España; plazo de entrega y nivel de servicio de repuestos; reclamaciones de garantía por cada 100 equipos; rotación del personal "
                    "local. Si un país incumple las metas de margen y de instaladores cuatro trimestres seguidos, presentamos una propuesta de salida.</p>"),
    ],
)


CASES = [TERMO]
