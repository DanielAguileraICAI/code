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
    source="El caso de clase del profesor para 2026–27, en formato de examen (empresa ficticia). Resumido con redacción propia para esta página; los anexos "
           "mantienen las cifras originales. El PDF numera las preguntas 1–7 y 9: no hay pregunta 8, y la pregunta integradora no lleva puntos impresos "
           "(las otras siete suman 9, así que se toma como 1 punto).",
    context=[
        "<p><b>1. La empresa.</b> Termoibérica fabrica bombas de calor de aerotermia y equipos de ventilación para viviendas y pequeños edificios en su planta "
        "de Paterna (Valencia). Fundada en 1987, vendió 184 M€ en 2023 con 920 empleados y un margen operativo del 9,8%, por encima de la media del sector "
        "en Europa. La hija del fundador, ingeniera industrial con un MBA y ocho años en una multinacional alemana de climatización, es consejera delegada desde 2019.</p>",
        "<p>Su ventaja siempre ha sido doble: un producto fiable y eficiente diseñado para el clima mediterráneo, y una red de <b>1.400 instaladores</b> "
        "en España y Portugal a los que la empresa forma, certifica y fideliza con un programa de puntos. El 92% de las ventas pasa por estos instaladores y "
        "por distribuidores profesionales; el consumidor final apenas conoce la marca. La fabricación se concentra en Paterna, y los compresores y los "
        "intercambiadores se compran a proveedores asiáticos y europeos.</p>",
        "<p><b>2. El plan de 2022.</b> El mercado ibérico de bombas de calor crecía deprisa gracias a las ayudas europeas a la rehabilitación, pero Termoibérica "
        "ya tenía una cuota del 23% y entraban grupos japoneses y chinos con precios un 20% más bajos. En diciembre de 2022 el consejo (tres hermanos de la "
        "familia fundadora y dos consejeros independientes) aprobó un objetivo: <b>el 30% de los ingresos fuera de la península ibérica en 2027</b>. Se descartó "
        "el norte de Europa (fabricantes alemanes y nórdicos, productos para clima frío). Se eligieron México, Chile y Marruecos por clima, idioma o cercanía, "
        "y se entró en los tres a la vez durante 2024, con un presupuesto de 28 M€ a tres años y un equipo de proyecto en Paterna dirigido por el director "
        "comercial, mano derecha del fundador durante veinte años.</p>",
        "<p><b>3. Tres mercados.</b> El equipo supuso que el producto que ganaba en España ganaría en cualquier clima templado si se vendía igual: el mismo "
        "catálogo exportado desde Paterna, el mismo manual de instalación traducido y el mismo programa de puntos para instaladores. Cada país exigía un "
        "modo de entrada distinto (Anexo 2).</p>",
        "<ul><li><b>México</b>, la gran apuesta: Termoibérica compró el 100% de un distribuidor de Monterrey (60 empleados, buenos contactos con promotoras "
        "inmobiliarias) por 11 M€. El mercado quiere frío, no calefacción, así que el equipo estrella resultaba caro y sobredimensionado; la red de 127 V / 60 Hz "
        "obligó a rediseñarlo y a obtener la certificación NOM (nueve meses); las marcas coreanas y chinas que fabrican en la región venden equipos equivalentes "
        "un 35% más baratos; las promotoras compran por precio y plazo de entrega; no hay ayudas.</li>"
        "<li><b>Chile</b>: un mercado pequeño (19 millones de habitantes) con normas de eficiencia energética exigentes e inviernos fríos que encajan con el "
        "producto. Filial comercial propia en Santiago, creada desde cero con un director general enviado desde Valencia y cinco empleados locales. Los equipos "
        "se homologaron para los programas públicos de sustitución de estufas de leña, pero los pedidos tardaban de 10 a 14 semanas en llegar desde Paterna, "
        "no había stock de repuestos en el país y los instaladores chilenos no conocían los equipos.</li>"
        "<li><b>Marruecos</b>: un auge de la construcción a dos horas de Valencia, con aranceles altos sobre el producto terminado importado y bajos sobre los "
        "componentes. Empresa mixta al 50% con un grupo familiar de Casablanca dueño de una distribuidora de material eléctrico y de una pequeña "
        "planta de montaje: el socio aporta la planta, los permisos y la red comercial; Termoibérica, la tecnología y los componentes. Desde el primer trimestre "
        "discreparon: el socio quería un equipo básico de bajo coste con su propia marca, vendido también a los hogares; Paterna se negó a asociar su marca a "
        "un producto de gama baja y exigió los estándares de calidad españoles antes de fabricar una sola unidad.</li></ul>",
        "<p><b>4. Dos años de implantación: qué se rompió.</b> A finales de 2026 las ventas internacionales eran de 21 M€ (el 10% del grupo, frente al 18% "
        "previsto para ese año) y las tres operaciones perdían dinero.</p>",
        "<ul><li><b>Estructura.</b> El proyecto internacional seguía dependiendo del director comercial de España, que lo llevaba a tiempo parcial. Los tres "
        "directores de país le reportaban a él, pero las decisiones de producto, precio y calidad se tomaban en comités de Paterna donde ninguna filial tenía "
        "voz. Una petición de Monterrey de una versión solo frío tardó siete meses en recibir respuesta: no.</li>"
        "<li><b>Sistemas.</b> El ERP, el sistema de calidad y el cuadro de mando comercial se copiaron de España. Los objetivos de las filiales se fijaron en "
        "unidades vendidas y el 80% del bonus de los directores dependía del volumen: México vendió con descuentos del 30% para llegar a la cifra; el director "
        "de Chile rechazó pedidos que no podía entregar a tiempo y quedó mal clasificado. Cada trimestre el consejo recibía un informe de dos páginas con ventas "
        "y margen por país, sin indicadores de servicio, de formación de instaladores ni de satisfacción del cliente. Nadie sabía cuántos instaladores "
        "certificados había fuera de España.</li>"
        "<li><b>Personal y habilidades.</b> México mantuvo al antiguo dueño del distribuidor (buen vendedor, ajeno a la cultura técnica); Chile tenía un "
        "expatriado valenciano sin experiencia previa en el extranjero; Marruecos, un director nombrado por el socio. Ninguno había pasado por la fábrica ni "
        "conocía el programa de instaladores que sostiene el negocio ibérico. En Paterna nadie conocía la certificación mexicana, la normativa chilena de "
        "eficiencia ni el mercado marroquí; los ingenieros veían las peticiones de las filiales como distracciones frente al lanzamiento de la nueva gama europea.</li>"
        "<li><b>Estilo y valores compartidos.</b> Una empresa familiar de ingenieros: producto perfecto, decisiones centralizadas, relaciones largas con los "
        "instaladores. Funcionaba cuando todos estaban a una hora de la fábrica; a seis husos horarios de Monterrey y con un socio que no entendía por qué un "
        "equipo básico era un problema, la cultura se convirtió en rigidez. En una reunión en Casablanca, el responsable de calidad de Paterna dijo que prefería "
        "no vender a vender algo que no fuera 100% Termoibérica. El socio se levantó de la mesa.</li>"
        "<li><b>Estrategia.</b> La consejera delegada se dio cuenta de que la empresa nunca había decidido qué tipo de empresa internacional quería ser: "
        "¿fabricar en Paterna o cerca de cada mercado? ¿Un solo catálogo o catálogos adaptados? ¿Qué decide la sede central y qué decide cada país? ¿Medir a "
        "las filiales por volumen, por margen o por la construcción de una red de instaladores como la española?</li></ul>",
        "<p>En octubre de 2026 dimitió el director general de Chile. En noviembre el socio marroquí anunció que ejercería la cláusula de salida de la empresa "
        "mixta si el equipo básico no se aprobaba antes de fin de año.</p>",
        "<p><b>5. La decisión.</b> El consejo se reúne el 18 de diciembre de 2026. Los consejeros independientes quieren replantear todo el proyecto; uno de los "
        "hermanos propone cerrar México y Marruecos y quedarse solo con Chile; el fundador, que sigue asistiendo, dice que el problema son las personas, no la "
        "estrategia. La consejera delegada debe presentar una propuesta en tres partes: (1) una estrategia internacional explícita (posición frente a las "
        "presiones de costes y de adaptación local, qué estandarizar y qué adaptar, si los modos de entrada siguen encajando); (2) un plan de implantación "
        "(estructura, sistemas, personal, habilidades, estilo y valores, y el liderazgo que necesita el proyecto); (3) un sistema de control (los indicadores "
        "que dirán al consejo cada trimestre si la implantación va por buen camino, y cuándo corregir o salir de un país). El objetivo del 30% para 2027 es "
        "inalcanzable; quiere uno nuevo, sabiendo que sin cambiar la forma de ejecutar cualquier cifra carece de sentido.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Resultados por país, 2026 (M€)", html=T([
            ["Ventas 2026", "192,0", "12,4", "6,1", "2,5"],
            ["Ventas previstas en el plan para 2026", "190,0", "24,0", "9,0", "9,0"],
            ["Margen operativo", "10,1%", "−8,5%", "−3,2%", "−21,0%"],
            ["Plazo de entrega medio (sem.)", "2", "6", "12", "5"],
            ["Instaladores certificados por la empresa", "1.400", "35", "22", "0"],
            ["Reclamaciones de garantía por cada 100 equipos", "1,1", "4,8", "2,6", "n/d"],
            ["Rotación del personal local", "4%", "31%", "18%", "n/d"],
        ], ["", "España y Portugal", "México", "Chile", "Marruecos (empresa mixta, 50%)"], num=(1, 2, 3, 4))),
        dict(title="Anexo 2. Las tres entradas (según el caso)", html=T([
            ["Modo de entrada", "Adquisición de un distribuidor (11 M€)", "Filial comercial propia", "Empresa mixta 50/50 con montaje local"],
            ["Qué compra el mercado", "Frío, precio y plazo de entrega", "Calefacción eficiente, regulación exigente", "Obra nueva y hoteles, sensible al precio"],
            ["Presión por reducir costes", "Muy alta (rivales asiáticos que fabrican en la región)", "Media", "Alta (aranceles sobre el producto terminado)"],
            ["Presión por adaptación local", "Alta (tensión de red, certificación NOM, uso para frío)", "Media (homologaciones, servicio)", "Alta (gama, marca, canal hacia los hogares)"],
            ["Principal obstáculo en 2025", "Producto inadecuado y caro", "Logística y servicio posventa", "Conflicto con el socio por la marca y la calidad"],
        ], ["", "México", "Chile", "Marruecos"])),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, noviembre de 2026, parafraseadas)", html=T([
            ["Director de México (antiguo dueño del distribuidor)", "Me compraron por mi red de promotoras y luego me dieron un producto que mis promotoras no quieren. Pido un equipo solo frío y recibo un correo de tres líneas desde Valencia."],
            ["Director de Chile (antes de dimitir)", "Cada repuesto tarda doce semanas. Cumplí el estándar de calidad y me penalizaron en el bonus por no llegar a las unidades."],
            ["Socio marroquí", "Pusimos la planta, los permisos y la red. Ellos ponen las reglas. Una empresa mixta no es una franquicia."],
            ["Director de ingeniería, Paterna", "Tenemos una gama nueva que lanzar en Europa y 40 ingenieros. No puedo poner a un equipo a rediseñar para 127 voltios cada vez que México lo pide."],
            ["Director comercial", "Lo internacional es el 10% del negocio y el 50% de mi tiempo. Alguien tiene que dedicarse a esto a tiempo completo, y no soy yo."],
            ["Consejero independiente", "No sé si lo estamos haciendo bien o mal. Me enseñan ventas y margen, no si estamos construyendo algo que dure."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        dict(pts=1.5, topic="Matriz de internacionalización",
             stem="Explica la matriz de internacionalización (presión por reducir costes frente a presión por adaptación local) y sus cuatro estrategias. "
                  "¿Qué estrategia ha seguido realmente Termoibérica en 2024–2026, aunque nunca la formulara? Justifícalo con tres evidencias del caso.",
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
             stem="Sitúa cada uno de los tres países en la matriz según las presiones descritas en el caso y argumenta qué estrategia internacional debería "
                  "adoptar Termoibérica a partir de 2027. Indica qué elementos estandarizarías (producto, marca, procesos, programa de instaladores) y cuáles "
                  "adaptarías en cada país.",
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
             stem="Compara los tres modos de entrada elegidos (adquisición, filial propia, empresa mixta) en control, compromiso de recursos, rapidez y "
                  "riesgo. ¿Fue acertado el modo de entrada en cada país? Propón, si procede, un modo alternativo para uno de ellos y justifícalo.",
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
             stem="Aplica el modelo de las 7S de McKinsey al proyecto internacional de Termoibérica. Para cada S, indica qué falla o está desalineado con la "
                  "estrategia, con evidencia del caso, y di cuál de las siete consideras el eslabón más débil y por qué.",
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
             stem="Diseña un cuadro de mando integral para el negocio internacional de Termoibérica: para cada una de las cuatro "
                  "perspectivas (financiera, clientes, procesos internos, aprendizaje y crecimiento) propón un objetivo estratégico y dos indicadores con su "
                  "meta para 2027. Explica cómo se enlazan causalmente las perspectivas (mapa estratégico) y qué problema del sistema de incentivos actual "
                  "corrige tu propuesta.",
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
             stem="Analiza el papel del liderazgo en la implantación: ¿qué falló en el liderazgo del proyecto (consejera delegada, director comercial, "
                  "directores de país, consejo)? Propón una estructura de gobierno para el negocio internacional (quién lo dirige, a quién reporta, qué decide "
                  "la sede central y qué decide cada país) y justifica el perfil de la persona que debería dirigirlo.",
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
             stem="Define los sistemas de planificación y control y explica, con un ejemplo del caso, cómo un sistema de control mal diseñado puede empujar "
                  "a la organización a comportamientos contrarios a la estrategia.",
             answer="<p><b>Definición.</b> Los procesos formales que traducen la estrategia en objetivos, presupuestos y metas para cada centro de "
                    "responsabilidad, miden el desempeño real frente a ellos y ponen en marcha las correcciones: planificar → ejecutar → medir → corregir. "
                    "Los incentivos se ligan a ellos.</p>"
                    "<p><b>Ejemplo.</b> Las filiales se medían en unidades y el 80% del bonus dependía del volumen, mientras que la estrategia necesitaba "
                    "margen, servicio y una red de instaladores. México hizo descuentos del 30% para llegar a la cifra (margen −8,5%); el director de Chile, "
                    "que protegió el servicio rechazando pedidos que no podía entregar, fue penalizado y dimitió. Lo que se mide es lo que se hace.</p>"),
        dict(pts=1, topic="Pregunta integradora: propuesta al consejo",
             stem="Eres la consejera delegada. Redacta, en una página, la propuesta que llevarás al consejo el 18 de diciembre: estrategia internacional, tres "
                  "decisiones inmediatas de implantación (incluida la respuesta al socio marroquí), el nuevo objetivo de ingresos internacionales para 2028 y "
                  "los cinco indicadores con los que pedirás al consejo que te evalúe cada trimestre.",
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

MCD = dict(
    id="qz-c02", kind="course", order=2,
    title="McDonald's: el entorno externo y su estrategia internacional",
    toc="McDonald's (caso de clase)",
    top=[3, 9, 6],
    meta="Análisis externo, posición competitiva, estrategia internacional, 10 puntos",
    card=dict(sector="Comida rápida", type="Análisis externo y estrategia internacional",
              brief="La mayor cadena de restaurantes del mundo, casi toda franquiciada, vio caer sus ventas comparables mientras los clientes pedían comida más sana y crecían rivales y apps de reparto.",
              ask="¿Qué tendencias amenazan su ventaja y funciona su estrategia internacional?"),
    source="El caso de clase del módulo 2. Las tres preguntas de debate son las del curso; el texto del caso es un caso de escuela de negocios protegido "
           "por derechos de autor y no se reproduce. El contexto de abajo solo usa hechos públicos ampliamente conocidos; los puntos se han añadido aquí "
           "para practicar.",
    context=[
        "<p><b>Contexto (hechos públicos).</b> McDonald's es la mayor cadena de restaurantes del mundo por ventas, con unos 40.000 restaurantes en más de "
        "100 países, cerca del 95% de ellos en manos de franquiciados. La empresa ingresa sobre todo por los alquileres y cánones que pagan los "
        "franquiciados, y es propietaria o arrendataria de buena parte de los inmuebles donde están sus restaurantes. Su ventaja se apoya en la escala en "
        "compras y publicidad, un sistema operativo muy estandarizado, ubicaciones privilegiadas y una de las marcas más valiosas del mundo.</p>",
        "<p>A mediados de la década de 2010 las ventas comparables cayeron varios años seguidos. Los clientes se desplazaban hacia una comida más sana y "
        "fresca, las cadenas de comida informal rápida ofrecían una calidad percibida mayor a precios algo más altos, las cadenas de cafeterías "
        "y las tiendas de conveniencia competían por los desayunos y los tentempiés, y las apps de reparto empezaban a cambiar la forma de comprar comida. La "
        "empresa respondió con un plan de reconducción: un menú más sencillo, desayunos todo el día en EE. UU., más restaurantes traspasados a franquiciados, "
        "quioscos de autopedido y una app móvil, y acuerdos con plataformas de reparto.</p>",
        "<p>Fuera de EE. UU., el menú básico y el sistema operativo son los mismos en todas partes, pero los menús se adaptan (sin ternera en la India, "
        "hamburguesas y postres locales en Asia y Europa) y la mayoría de los suministros se compran en cada país.</p>",
    ],
    questions=[
        dict(pts=3.5, topic="PESTEL: las tendencias que importan",
             stem="¿Qué tendencias del entorno externo de McDonald's tendrán mayor impacto en su capacidad para mantener su ventaja competitiva?",
             answer="<h4>Estructura</h4><p>Un PESTEL, pero solo con los factores que tocan las fuentes de la ventaja (escala, estandarización, ubicaciones, "
                    "marca, modelo de franquicia), cada uno con su signo (oportunidad o amenaza) y su impacto. Cerrar con los dos o tres que más importan.</p>"
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Sociocultural (amenaza, alto)</b>: tendencias de salud y producto fresco, preocupación por la obesidad y los ultraprocesados; los "
                    "clientes jóvenes valoran la autenticidad y la personalización. Erosiona la marca y el valor de un menú estándar.</li>"
                    "<li><b>Tecnológico (oportunidad y amenaza, alto)</b>: plataformas de reparto, apps, quioscos y fidelización basada en datos. La escala "
                    "permite a McDonald's invertir más que sus rivales; pero los agregadores cobran comisiones del 15–30% y se quedan con la relación con el cliente.</li>"
                    "<li><b>Económico (mixto, medio)</b>: en las crisis, quien busca precio baja de gama y acaba en McDonald's (oportunidad); la inflación de "
                    "salarios y de alimentos estrecha los márgenes de los franquiciados (amenaza), y un dólar fuerte reduce los beneficios en el extranjero "
                    "una vez convertidos.</li>"
                    "<li><b>Legal y político (amenaza, medio)</b>: subidas del salario mínimo, etiquetado e impuestos al azúcar, límites a la publicidad "
                    "infantil, normas que hacen al franquiciador corresponsable de los empleados de sus franquiciados.</li>"
                    "<li><b>Ecológico (amenaza, medio)</b>: residuos de envases, huella de carbono de la ternera y presión de reguladores e inversores por un "
                    "aprovisionamiento sostenible.</li></ul>"
                    "<p class=\"reco\">Conclusión: las tendencias de mayor impacto son el giro <b>sociocultural</b> hacia una comida más sana y fresca y el "
                    "giro <b>tecnológico</b> hacia el pedido digital y el reparto a domicilio; ambas atacan el núcleo de la ventaja (un menú estándar vendido en "
                    "restaurantes físicos). McDonald's debe renovar el menú y controlar su propio canal digital (app y fidelización) en lugar de depender de "
                    "los agregadores.</p>"),
        dict(pts=3, topic="Posición competitiva",
             stem="¿Cómo está posicionado McDonald's frente a sus principales competidores?",
             answer="<h4>Estructura</h4><p>Nombrar a los rivales por grupo estratégico, situar a McDonald's en precio y calidad percibida, y después juzgar "
                    "su estrategia genérica y de dónde viene la presión (cinco fuerzas).</p>"
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Grupos estratégicos</b>: cadenas globales de hamburguesas (Burger King, Wendy's), cadenas de pollo y otras de servicio rápido "
                    "(KFC, Subway), cadenas de comida informal rápida (precio más alto, imagen más fresca), cadenas de cafeterías y tiendas de conveniencia "
                    "(desayunos y tentempiés) y marcas virtuales nacidas del reparto.</li>"
                    "<li><b>Posición</b>: el líder del servicio rápido en escala, comodidad y precio; un <b>líder en costes con paridad de marca</b>: precio "
                    "bajo gracias a la escala en compras y operaciones, mientras la marca y las ubicaciones lo mantienen cerca de sus rivales en valor "
                    "percibido. Pierde en calidad percibida de la comida frente a la comida informal rápida.</li>"
                    "<li><b>Cinco fuerzas</b>: rivalidad alta (muchas cadenas, costes de cambio bajos); sustitutivos altos (comida informal rápida, reparto, "
                    "supermercados, comer en casa); clientes débiles uno a uno pero sensibles al precio; proveedores débiles frente a la escala de McDonald's; "
                    "a los nuevos entrantes les cuesta igualar los inmuebles y la marca, pero las marcas virtuales entran barato a través de las apps de reparto.</li></ul>"
                    "<p class=\"reco\">Conclusión: fuerte en coste, comodidad y alcance, más débil en calidad percibida y salud. Su posición es sostenible si "
                    "mantiene la ventaja en costes y cierra lo suficiente la brecha de calidad (ternera fresca, menú más sencillo) para dejar de perder "
                    "clientes frente a la comida informal rápida.</p>"),
        dict(pts=3.5, topic="Estrategia internacional",
             stem="¿Qué estrategia internacional sigue McDonald's? ¿Es eficaz? ¿Cómo?",
             answer="<h4>Estructura</h4><p>Situarla en la matriz de internacionalización con evidencia en cada eje y después juzgar su eficacia con "
                    "resultados y límites.</p>"
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Presión en costes: alta.</b> El servicio rápido es un negocio de margen bajo que compite en precio: las compras globales, los "
                    "procesos y equipos estándar y el marketing global mantienen bajos los costes.</li>"
                    "<li><b>Adaptación local: media.</b> Los productos básicos y el sistema operativo son estándar, pero los menús se adaptan a la religión, los "
                    "gustos y el nivel de precios (sin ternera en la India, productos locales en Asia y Europa), los suministros se compran en cada país y los "
                    "franquiciados son empresarios locales.</li>"
                    "<li>Por tanto, McDonald's sigue una estrategia <b>transnacional</b> («piensa en global, actúa en local»): una plataforma global (marca, "
                    "sistema operativo, menú básico, modelo inmobiliario) con adaptación local en los márgenes e ideas que viajan entre países.</li></ul>"
                    "<h4>Eficacia</h4><p>Es eficaz: el modelo de franquicia e inmobiliario le permite crecer con el capital de los franquiciados, la "
                    "estandarización protege la promesa de marca en todos los países, y los menús y proveedores locales reducen la distancia CAGE (cultural y "
                    "administrativa). Los límites: la complejidad (la proliferación del menú ralentizó el servicio antes de la reconducción), la exposición a "
                    "la política local y a boicots a la marca, y la dependencia de la rentabilidad de los franquiciados.</p>"
                    "<p class=\"reco\">Veredicto: eficaz, porque estandariza lo que crea escala y adapta solo lo que nota el cliente; hay que mantener global el "
                    "núcleo y dejar que cada país añada un menú local limitado y probado con datos.</p>"),
    ],
)

BULLI = dict(
    id="qz-c03", kind="course", order=3,
    title="elBulli: propósito, niveles de estrategia y grupos de interés",
    toc="elBulli (caso de clase)",
    top=[2, 1],
    meta="Fundamentos de estrategia, misión y grupos de interés, 10 puntos",
    card=dict(sector="Alta cocina", type="Fundamentos de estrategia y grupos de interés",
              brief="El restaurante de Ferran Adrià, elegido varias veces el mejor del mundo, perdía dinero, vivía de libros, consultoría y licencias, y acabó convertido en fundación.",
              ask="¿Es elBulli un negocio, qué estrategia sigue en cada nivel y adónde debería ir?"),
    source="El caso de clase del módulo 1: las preguntas son las que plantea sobre elBulli la presentación de introducción; los puntos se han añadido aquí "
           "para practicar. El contexto usa hechos públicos ampliamente difundidos.",
    context=[
        "<p><b>Contexto (hechos públicos).</b> elBulli era el restaurante del chef Ferran Adrià en Cala Montjoi (Roses, Cataluña). Tenía tres estrellas "
        "Michelin y fue elegido cinco veces mejor restaurante del mundo en la década de 2000. Solo abría unos seis meses al año, para cenas, y servía un largo "
        "menú degustación a unos 8.000 comensales por temporada, frente a un millón o más de solicitudes de reserva, según se publicó ampliamente. La otra "
        "mitad del año el equipo trabajaba en un taller creativo en Barcelona, donde desarrollaba y documentaba cientos de platos nuevos.</p>",
        "<p>Según se publicó ampliamente, el restaurante en sí perdía dinero; la marca se sostenía con otras actividades: libros y catálogos, consultoría para "
        "empresas de alimentación, licencias, catering, un hotel y conceptos de comida rápida. En 2011 el restaurante cerró y se convirtió en una fundación "
        "dedicada a la creatividad y la innovación culinarias.</p>",
    ],
    questions=[
        dict(pts=2, topic="¿Dónde estamos ahora?",
             stem="¿Dónde está elBulli ahora? ¿Por qué es el mejor restaurante del mundo y cuáles son sus retos?",
             answer="<h4>Estructura</h4><p>Análisis de la situación: interno (qué lo hace único) y externo (qué está cambiando), para terminar en los retos.</p>"
                    "<h4>Análisis</h4><ul><li><b>Por qué es el mejor</b>: una capacidad de innovación culinaria radical (técnicas nuevas, un menú nuevo cada "
                    "temporada), un proceso creativo separado del servicio (seis meses de taller), un equipo y un chef con una reputación sin igual, y una "
                    "experiencia única. En términos VRIO, la capacidad creativa es valiosa, rara, difícil de imitar (tácita, dependiente de la trayectoria, "
                    "socialmente compleja) y el taller la organiza.</li>"
                    "<li><b>Retos</b>: el restaurante pierde dinero (8.000 cubiertos por temporada no pagan un gran equipo creativo); la dependencia de un solo "
                    "chef; la presión de sorprender cada año; la imitación de sus técnicas por otros restaurantes.</li></ul>"
                    "<p class=\"reco\">Conclusión: elBulli es un laboratorio creativo de primer nivel mundial cuyo restaurante no es, por sí solo, un negocio "
                    "sostenible.</p>"),
        dict(pts=1.5, topic="¿Es elBulli un negocio?",
             stem="¿Es elBulli un negocio? ¿Podría serlo? ¿Debería serlo?",
             answer="<p><b>Como restaurante, no</b>: crea un valor enorme (un millón de solicitudes para 8.000 plazas indica una disposición a pagar muy "
                    "por encima del precio), pero captura poco, porque la capacidad es mínima y los precios se mantienen asequibles para tratarse de alta cocina.</p>"
                    "<p><b>Podría serlo</b> si capturara más valor: más cubiertos, precios más altos o subastas, o rentabilizando el conocimiento que crea "
                    "(libros, consultoría, licencias, productos), que es lo que hizo el grupo en su conjunto.</p>"
                    "<p class=\"reco\"><b>¿Debería serlo?</b> Solo si eso no destruye lo que crea el valor: el propósito es la creatividad, no el beneficio. "
                    "La respuesta correcta mantiene protegido el núcleo creativo (una fundación o un laboratorio) y deja que negocios separados capturen el "
                    "valor de la marca y del conocimiento.</p>"),
        dict(pts=2, topic="Los tres niveles de la estrategia",
             stem="¿Qué estrategia sigue elBulli? Responde en los tres niveles: corporativo (qué otros negocios, y por qué), competitivo y funcional (qué "
                  "equipos necesita y en qué deben destacar).",
             answer="<ul><li><b>Corporativo</b>: el grupo se diversifica hacia negocios relacionados que rentabilizan la marca y el conocimiento creativo: "
                    "libros, consultoría para empresas de alimentación, catering, licencias, conceptos de comida rápida. Es diversificación relacionada: "
                    "comparten la marca y el saber hacer, y financian el laboratorio.</li>"
                    "<li><b>Competitivo</b>: <b>enfoque en diferenciación</b>: una experiencia única e innovadora para un nicho global diminuto de gastrónomos; "
                    "el precio no es la palanca.</li>"
                    "<li><b>Funcional</b>: un equipo creativo (taller) que debe destacar en innovación y documentación; un equipo de cocina que debe destacar en "
                    "la ejecución precisa y constante de platos complejos; un equipo de sala que debe destacar en la experiencia. Los RR. HH. son clave: los "
                    "cocineros jóvenes vienen a aprender.</li></ul>"),
        dict(pts=1.5, topic="Misión, visión y creatividad",
             stem="¿Qué opinas del proceso creativo de elBulli? ¿Debe ir primero la creatividad o el cliente? Redacta una misión y una visión para elBulli.",
             answer="<p>El proceso creativo es la capacidad central: cerrar medio año para crear es lo que hace imposible copiar la experiencia. La "
                    "creatividad va primero <b>en elBulli</b> porque su propuesta de valor es la sorpresa; los clientes vienen a que les sorprendan, así que "
                    "servirles significa innovar. Un restaurante de masas pondría primero la opinión del cliente.</p>"
                    "<p><b>Misión</b>: crear experiencias culinarias nuevas mediante una creatividad constante y compartir el conocimiento con el mundo de la "
                    "gastronomía. <b>Visión</b>: ser el laboratorio de referencia de la innovación culinaria. <b>Valores</b>: creatividad, libertad, rigor, "
                    "generosidad para compartir.</p>"),
        dict(pts=1.5, topic="Grupos de interés",
             stem="¿Qué grupos de interés importan para elBulli y cómo los clasificarías?",
             answer="<p>Usar los atributos de Mitchell (poder, legitimidad, urgencia):</p><ul>"
                    "<li><b>Definitivos</b> (los tres): el chef y los socios (propietarios), el equipo creativo y de cocina.</li>"
                    "<li><b>Dominantes</b> (poder y legitimidad): los comensales y los críticos y guías gastronómicos que hacen la reputación; las empresas "
                    "socias que financian el laboratorio.</li>"
                    "<li><b>Dependientes o latentes</b>: los proveedores de productos raros, la comunidad local de Roses y el parque natural, los cocineros "
                    "jóvenes que quieren formarse allí.</li></ul>"
                    "<p class=\"reco\">Implicación: el modelo de negocio debe mantener a bordo al equipo y a quienes hacen la reputación; el dinero viene de "
                    "los negocios relacionados, no de los comensales.</p>"),
        dict(pts=1.5, topic="Adónde ir y cómo",
             stem="¿Adónde debería ir elBulli, en qué podría convertirse y cómo llegaría?",
             answer="<p>Dos caminos coherentes: (a) <b>mantener el restaurante</b> pero capturar más valor (más cubiertos o precios más altos) y proteger "
                    "la temporada creativa; (b) <b>convertirse en una fundación y un laboratorio</b> que cree y comparta conocimiento, financiado con libros, "
                    "consultoría, licencias y alianzas. El camino (b) encaja con el propósito y con las cuentas (el restaurante perdía dinero), y es lo que "
                    "ocurrió en 2011.</p>"
                    "<p class=\"reco\">Cómo: separar el núcleo creativo (un laboratorio sin ánimo de lucro) de los negocios que lo rentabilizan, firmar "
                    "alianzas con empresas de alimentación y de tecnología, y medir el éxito por la innovación que produce y su alcance, no por los cubiertos.</p>"),
    ],
)

SLIDES = dict(
    id="qz-c04", kind="course", order=4,
    title="Preguntas de las diapositivas",
    toc="Preguntas de las diapositivas",
    top=[3, 4],
    meta="Las preguntas tipo test y de debate que aparecen en las presentaciones, 4 puntos",
    card=dict(type="Banco de preguntas",
              brief="Las preguntas de test y de debate de las diapositivas de clase, cada una con su respuesta."),
    source="Preguntas que aparecen en las diapositivas del curso (unidades 2 y 3 del curso), con redacción propia. Respuestas escritas para esta página.",
    questions=[
        dict(pts=1, topic="Cadena de valor: actividades primarias",
             stem="Al evaluar sus actividades primarias, una aerolínea analizaría:",
             opts=[("Sus programas de formación para empleados", False), ("La gestión de equipajes", True),
                   ("Sus criterios para decidir si compra o arrienda aviones", False), ("La eficacia de su actividad de lobby", False)],
             why="<p>La gestión de equipajes forma parte de las <b>operaciones y el servicio</b>, una actividad primaria. La formación es gestión de RR. HH., "
                 "comprar o arrendar es aprovisionamiento y el lobby es infraestructura de la empresa: todas son actividades de apoyo.</p>"),
        dict(pts=1, topic="Recursos y capacidades",
             stem="Gillette combina varias tecnologías para lograr un éxito sin precedentes en el sector del afeitado. Es un ejemplo de sus…",
             opts=[("recursos tangibles", False), ("recursos intangibles", False), ("capacidades organizativas", True), ("actividades primarias sólidas", False)],
             why="<p>Combinar recursos (aquí, varias tecnologías) para obtener un resultado es una <b>capacidad</b>: la habilidad organizativa de coordinar "
                 "recursos. Las tecnologías en sí son recursos; la habilidad de combinarlas es la capacidad.</p>"),
        dict(pts=2, topic="Cinco fuerzas: una nueva pizzería",
             stem="Si te plantearas abrir una nueva pizzería en tu barrio, ¿cuál sería la amenaza de nuevos entrantes? ¿Cómo valorarías las demás fuerzas de "
                  "Porter en este sector? Explícalo.",
             answer="<h4>Análisis</h4><ul><li><b>Amenaza de nuevos entrantes: alta.</b> Poco capital (un local pequeño y un horno), ninguna economía de "
                    "escala relevante a nivel local, fácil acceso a los proveedores y apps de reparto que dan a cualquier recién llegado un alcance inmediato. "
                    "La fidelidad a la marca es débil.</li>"
                    "<li><b>Rivalidad: alta.</b> Muchas pizzerías locales y cadenas, productos parecidos, promociones de precio y comparación directa en la "
                    "misma app de reparto.</li>"
                    "<li><b>Sustitutivos: altos.</b> Cualquier otra comida para llevar, la pizza congelada, cocinar en casa.</li>"
                    "<li><b>Clientes: poder medio-alto.</b> Pequeños uno a uno, pero sin costes de cambio y con los precios a la vista en las apps; los propios "
                    "agregadores son compradores poderosos de tu capacidad (comisión del 15–30%).</li>"
                    "<li><b>Proveedores: poder bajo a medio.</b> Ingredientes genéricos con muchos proveedores; la excepción es la plataforma de reparto si "
                    "por ella llega la mayoría de los pedidos.</li></ul>"
                    "<p class=\"reco\">Conclusión: un sector poco atractivo en promedio. Solo conviene entrar con una diferenciación clara (calidad, un nicho, "
                    "una ubicación con poca competencia) o una ventaja en costes, y con un canal de pedidos propio para limitar la dependencia de los agregadores.</p>"),
    ],
)

THEORY = dict(
    id="qz-n12", kind="new", order=12,
    title="Repaso rápido de teoría: definiciones y distinciones",
    toc="Repaso rápido de teoría",
    top=[2, 3, 4, 6, 7, 9, 10],
    meta="Preguntas cortas de teoría como las que el examen añade al caso, 10 puntos",
    card=dict(type="Banco de preguntas",
              brief="Diez preguntas cortas de definiciones y distinciones, como las de teoría que el examen añade al caso."),
    source="Preguntas nuevas escritas para esta página, basadas en las definiciones que espera el curso (misión, visión, cinco fuerzas, VRIO, estrategias "
           "genéricas, Ansoff, las cuatro estrategias internacionales, 7S, cuadro de mando integral).",
    questions=[
        dict(pts=1, topic="Misión y visión",
             stem="¿Qué afirmación es una visión y no una misión?",
             opts=[("«Diseñamos, fabricamos y vendemos bombas de calor eficientes a través de instaladores certificados en la península ibérica.»", False),
                   ("«Ser la referencia en climatización limpia del hogar allí donde brille el sol.»", True),
                   ("«Calidad, confianza y relaciones duraderas.»", False),
                   ("«Alcanzar el 30% de los ingresos en el extranjero en 2027.»", False)],
             why="<p>Una <b>visión</b> es una imagen inspiradora del futuro que quiere la empresa. La primera es una <b>misión</b> (qué hace, para quién y "
                 "cómo), la tercera son <b>valores</b> y la cuarta un <b>objetivo</b>.</p>"),
        dict(pts=1, topic="Grupos de interés (Mitchell)",
             stem="Un grupo de vecinos protesta con urgencia contra una nueva planta; su reclamación es legítima, pero no tiene poder sobre la empresa. En la "
                  "tipología de Mitchell es un grupo de interés…",
             opts=[("definitivo", False), ("dependiente", True), ("dominante", False), ("durmiente", False)],
             why="<p>Legitimidad + urgencia sin poder = <b>dependiente</b>: depende de otros con poder (reguladores, medios) para hacerse oír. Poder + "
                 "legitimidad = dominante; los tres = definitivo; solo poder = durmiente.</p>"),
        dict(pts=1, topic="Cinco fuerzas",
             stem="¿Qué factor aumenta la amenaza de nuevos entrantes?",
             opts=[("Fuertes economías de escala en la producción", False), ("Costes de cambio altos para los clientes", False),
                   ("Fácil acceso a la distribución a través de marketplaces online", True), ("El control de las mejores ubicaciones por parte de las empresas establecidas", False)],
             why="<p>El fácil acceso a la distribución rebaja una <b>barrera de entrada</b>, así que la amenaza aumenta. Las otras tres son barreras que "
                 "protegen a las empresas establecidas.</p>"),
        dict(pts=1, topic="VRIO",
             stem="Un recurso es valioso y raro, pero fácil de imitar. Según el VRIO da…",
             opts=[("una desventaja competitiva", False), ("paridad competitiva", False), ("una ventaja competitiva temporal", True), ("una ventaja competitiva sostenible", False)],
             why="<p>Valioso + raro pero imitable = <b>ventaja temporal</b> (hasta que los rivales lo copian). Si además es costoso de imitar y la empresa "
                 "está organizada para explotarlo, la ventaja pasa a ser sostenible.</p>"),
        dict(pts=1, topic="Estrategias genéricas",
             stem="¿Cuál es el principal riesgo de quedar «atrapado a mitad de camino»?",
             answer="<p>Intentar ser a la vez más barato y más diferenciado sin lograr ninguna de las dos cosas: los costes son más altos que los del líder "
                    "en costes y la oferta es menos distintiva que la del diferenciador, así que la empresa pierde a los clientes sensibles al precio frente "
                    "al primero y a los que buscan calidad frente al segundo, y obtiene una rentabilidad inferior a la media. (Excepción: un movimiento de "
                    "océano azul que rompe la disyuntiva eliminando y reduciendo factores costosos mientras incrementa y crea otros.)</p>"),
        dict(pts=1, topic="Ansoff",
             stem="Un fabricante de bombas de calor empieza a vender sus equipos actuales a hoteles de Marruecos. En la matriz de Ansoff, esto es…",
             opts=[("penetración en el mercado", False), ("desarrollo de productos", False), ("desarrollo de mercados", True), ("diversificación", False)],
             why="<p>Producto actual, mercado nuevo (un país y un segmento nuevos) = <b>desarrollo de mercados</b>.</p>"),
        dict(pts=1, topic="Integración vertical",
             stem="Según la lógica de los costes de transacción, ¿cuándo debe una empresa integrar una actividad en lugar de comprarla en el mercado?",
             answer="<p>Cuando el <b>coste de usar el mercado</b> (buscar, negociar, redactar y hacer cumplir contratos, el riesgo de oportunismo cuando "
                    "los activos son específicos o el suministro es incierto) es <b>mayor que el coste de organizarla dentro</b> (administración, pérdida de "
                    "foco y de flexibilidad). Si los costes de transacción del mercado son menores, se externaliza (como hace McDonald's con sus proveedores "
                    "de carne).</p>"),
        dict(pts=1, topic="Estrategias internacionales",
             stem="¿Qué estrategia encaja en un sector con baja presión por reducir costes y alta presión por adaptación local?",
             opts=[("Internacional", False), ("Multidoméstica", True), ("Estandarización global", False), ("Transnacional", False)],
             why="<p>Baja presión en costes + alta capacidad de respuesta local = <b>multidoméstica</b>: descentralizada, con productos adaptados país a país.</p>"),
        dict(pts=1, topic="7S",
             stem="¿Cuáles son las S duras y cuáles las blandas en las 7S de McKinsey, y por qué importa la distinción?",
             answer="<p><b>Duras</b>: estrategia, estructura, sistemas (fáciles de poner por escrito y de cambiar por decisión). <b>Blandas</b>: valores "
                    "compartidos, estilo, personal, habilidades (cultura y personas, lentas de cambiar). Importa porque la implantación suele fallar en las "
                    "S blandas: cambiar el organigrama es rápido, cambiar los valores y las habilidades lleva años, y las siete deben estar alineadas, con los "
                    "valores compartidos en el centro.</p>"),
        dict(pts=1, topic="Cuadro de mando integral",
             stem="Nombra las cuatro perspectivas del cuadro de mando integral en su orden causal y da un indicador de cada una.",
             answer="<p><b>Aprendizaje y crecimiento</b> (rotación de personal, horas de formación) → <b>procesos internos</b> (plazo de entrega, tasa de "
                    "defectos) → <b>clientes</b> (satisfacción, retención, cuota de mercado) → <b>financiera</b> (crecimiento de los ingresos, margen, ROI). "
                    "Las mejoras en la base impulsan los resultados de arriba; el mapa estratégico dibuja estas flechas de causa y efecto.</p>"),
    ],
)

CASES = [TERMO, MCD, BULLI, SLIDES, THEORY]
