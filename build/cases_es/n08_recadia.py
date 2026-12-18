"""Caso nuevo tipo examen qz-n08 (kind="new"): Recadia, una plataforma de reparto y sus repartidores.

Escrito con el formato del caso de clase Termoibérica (enunciado, contexto, anexos) y con ocho preguntas con el formato del examen
final del curso pasado (Veritas). Todas las empresas, personas y cifras son ficticias. Cada cifra de una respuesta modelo sale del
caso y sus anexos, o de un supuesto que la respuesta explica.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N08 = dict(
    id="qz-n08", kind="new", order=8,
    title="Recadia: una plataforma de reparto y sus repartidores",
    toc="Recadia",
    top=[3, 6, 4, 8, 7, 5, 2, 10],
    meta="Todo el temario sobre una plataforma de reparto, ocho preguntas, 10 puntos, unas 3 horas",
    card=dict(sector="Plataformas de reparto", type="Caso tipo examen: estrategia de plataformas, talento y regulación",
              brief="Una app valenciana de reparto con pérdidas, tercera en las grandes ciudades y líder en las pequeñas, mezcla repartidores "
                    "contratados con flotas subcontratadas; tras la Ley Rider llegan una multa, una huelga y restaurantes enfadados.",
              ask="¿Dónde debe competir Recadia, qué modelo de repartidores debe elegir y cómo alcanza el equilibrio en 2028?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Recadia, caso docente ficticio",
             title="Recadia: una plataforma de reparto y sus repartidores", sub="Caso sobre estrategia de plataformas, talento y regulación"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Recadia: de Ruzafa a 34 ciudades</h4>",
        "<p>Recadia S.L. gestiona una aplicación de reparto a domicilio de comida de restaurantes y de productos de supermercado. La fundaron "
        "en Valencia en 2017 Pablo Ferrándiz y Sara Llopis, dos ingenieros de telecomunicación que habían pasado cinco años programando "
        "software de planificación de rutas para una empresa de logística. La primera versión de la aplicación tenía 40 restaurantes del "
        "barrio de Ruzafa, y los primeros repartidores eran estudiantes universitarios con su propia bicicleta. En 2026 Recadia operaba en 34 "
        "ciudades españolas, trabajaba con 6.800 restaurantes asociados y 3.900 repartidores, entregó 9,96 millones de pedidos y tuvo unos "
        "ingresos netos de 88,8 millones de euros, con una pérdida operativa de 11,0 millones. Pablo Ferrándiz es el consejero delegado; Sara "
        "Llopis, la directora de operaciones.</p>",
        "<p>Recadia es una plataforma con tres lados: los clientes que piden, los restaurantes que cocinan y los repartidores que entregan. En "
        "un pedido de restaurante cobra una comisión del 28 % sobre la cuenta, que es de 24 euros de media, más una tarifa de envío de 2,20 "
        "euros que paga el cliente: 8,92 euros de ingreso neto por pedido. Con eso paga el reparto, cerca de 1,10 euros por pedido de "
        "comisiones de pago, atención al cliente y reembolsos, y 20,0 millones de euros al año de costes fijos (un equipo tecnológico de 140 "
        "ingenieros, oficinas en Valencia y Madrid, las dark stores y el marketing). La web de la empresa se abre con su propósito: «Tu ciudad, "
        "en tu casa en 30 minutos, con justicia para todos los que lo hacen posible».</p>",
        "<p>La idea de ventaja de los fundadores era la cercanía. Siete de cada diez restaurantes asociados son negocios independientes, no "
        "cadenas. Un restaurante nuevo empieza a vender en 48 horas con fotografías hechas por Recadia, y cada ciudad tiene gestores de cuenta "
        "locales que visitan a los restaurantes en persona. Hasta 2021 la comisión era del 22 %, muy por debajo de la de las plataformas "
        "globales, y Recadia llegó la primera a muchas ciudades medianas (Castellón, Murcia, Albacete, Badajoz, Logroño) donde los grandes "
        "llegaron tarde o nunca. Para financiar su expansión levantó 12 millones de euros en 2019 y 45 millones en 2021 de dos fondos de "
        "capital riesgo, Lonja Capital y Turia Ventures, que hoy tienen el 55 % del capital. En 2022 subió la comisión al 28 % para pagar el "
        "crecimiento. A finales de 2026 tenía 24 millones de euros en caja.</p>",
        "<p>En 2021, en pleno auge de la pandemia, Recadia lanzó el reparto de supermercado: 40 dark stores, pequeños almacenes cerrados al "
        "público, en las 14 ciudades más grandes. Un pedido de supermercado es de 34 euros de media; Recadia compra los productos, se queda un "
        "margen bruto del 20 % y cobra 2,10 euros de envío, así que ingresa 8,90 euros por pedido. Las dark stores cuestan 6,5 millones de "
        "euros al año en alquiler y personal, que forman parte de los 20,0 millones de costes fijos. Los inversores han aceptado las pérdidas "
        "hasta ahora, pero en octubre de 2026 pusieron una condición a cualquier plan nuevo: Recadia debe alcanzar el equilibrio operativo en "
        "2028.</p>",
        "<h4>2. Un mercado de gigantes</h4>",
        "<p>Los españoles gastaron unos 3.000 millones de euros en comida a domicilio en 2026. El mercado creció más de un 25 % anual entre 2019 "
        "y 2021; desde entonces el crecimiento se ha frenado cada año, hasta el 8 % en las 14 grandes ciudades y el 5 % en las más pequeñas "
        "en 2026. En 2025 una cuarta plataforma, Comilón, salió de España y vendió su base de clientes al líder. Los clientes cambian de "
        "aplicación con facilidad: el 68 % de los clientes de Recadia tiene al menos dos aplicaciones de reparto en el móvil y compara plazos y "
        "tarifas antes de pedir. Los restaurantes hacen lo mismo: el 81 % de los asociados de Recadia está también en Velocce o en Hungrix.</p>",
        "<p><b>Velocce.</b> Un grupo europeo presente en 22 países, en España desde 2015 y líder en las grandes ciudades. Opera en 60 ciudades "
        "españolas, gasta en marketing más de lo que ingresa Recadia y desde 2021 contrata directamente a todos sus repartidores. Usa sus datos para vender publicidad a los restaurantes y para gestionar cocinas propias, que "
        "cocinan para varias marcas virtuales que solo existen en la aplicación.</p>",
        "<p><b>Hungrix.</b> Un grupo estadounidense, cotizado en bolsa, que entró en España en 2018 y se concentra en las grandes ciudades y en "
        "la costa. Contrata a sus repartidores en las grandes ciudades y trabaja con flotas en el resto, y compite con una suscripción mensual "
        "que elimina la tarifa de envío.</p>",
        T([
            ["Origen y llegada a España", "Valencia, 2017", "Grupo europeo, 2015", "Grupo estadounidense, 2018"],
            ["Ciudades españolas", "34", "60", "25"],
            ["Cuota de pedidos, 14 grandes ciudades", "10 %", "44 %", "31 %"],
            ["Cuota de pedidos, 20 ciudades más pequeñas", "41 %", "18 %", "22 %"],
            ["Comisión a los restaurantes", "28 %", "30 %", "27 %"],
            ["Modelo de repartidores", "Híbrido: 36 % contratados, 64 % flotas", "Todos contratados", "Contratados en grandes ciudades, flotas en el resto"],
            ["Tiempo medio de entrega (minutos)", "34", "29", "31"],
            ["Valoración de la aplicación (sobre 5)", "4,1", "4,4", "4,3"],
        ], ["", "Recadia", "Velocce", "Hungrix"]),
        "<p>El resto del mercado es de aplicaciones locales, de cadenas de restaurantes con reparto propio y de la comida para llevar. Las "
        "grandes cadenas de pizzas y hamburguesas reparten con su propio personal y usan las plataformas solo para llegar a clientes nuevos. En "
        "las ciudades más pequeñas Recadia sigue siendo la referencia: llegó la primera, conoce a los restaurantes y tiene la red de "
        "repartidores más densa.</p>",
        "<p>El supermercado es otro mercado. El reparto rápido de supermercado creció un 21 % en 2026, pero las cadenas de supermercados han "
        "entrado con sus propias aplicaciones; la líder, Merkaya Ya, es de una cadena nacional de supermercados y tiene el 26 % del mercado, "
        "frente al 5 % de Recadia. Desde 2024 los ayuntamientos de Madrid y Barcelona restringen las dark stores en calles residenciales por "
        "el ruido y el tráfico, y otras ciudades preparan normas parecidas. El negocio de supermercado de Recadia cubre sus costes de reparto, "
        "pero no los 6,5 millones de sus dark stores.</p>",
        "<p>Las reglas del juego también han cambiado para los repartidores. La Ley Rider de 2021 presume la relación laboral de los "
        "repartidores organizados a través de una plataforma digital y da a los representantes de los trabajadores el derecho a ser "
        "informados de los algoritmos que afectan a sus condiciones de trabajo. La directiva europea sobre el trabajo en plataformas, aprobada "
        "en 2024, extiende la misma presunción y la transparencia de la gestión algorítmica a toda la Unión y debe aplicarse desde finales de "
        "2026.</p>",
        "<h4>3. Dos clases de repartidores: lo que se rompió en 2026</h4>",
        "<p>Hasta 2021 los repartidores de Recadia eran autónomos. Tras la Ley Rider, los fundadores eligieron un modelo híbrido. Recadia "
        "contrató a 1.400 repartidores como empleados a tiempo parcial, con contratos de 25 horas, y compró el resto de su capacidad a 23 "
        "empresas de flotas subcontratadas, que aportan 2.500 repartidores y cobran 13,20 euros por hora de repartidor. Un repartidor "
        "contratado le cuesta a Recadia 15,80 euros la hora, con la seguridad social, el equipo y el seguro. Los repartidores de flota llevan "
        "la chaqueta y la caja de Recadia, usan su aplicación y reciben los pedidos de su algoritmo, pero los contratan, les pagan y los "
        "despiden las flotas. Sara Llopis defendió entonces el modelo como la única forma de cubrir los viernes por la noche y los días de "
        "lluvia sin pagar horas muertas los martes por la tarde. En las 20 ciudades más pequeñas casi todos los repartidores vienen hoy de "
        "una flota.</p>",
        "<p><b>Reclutamiento.</b> Contratar a un empleado se hace en línea y le cuesta a Recadia unos 420 euros. Las flotas reclutan por el boca "
        "a boca, a menudo entre inmigrantes recién llegados; en la primavera de 2026 una inspección en Valencia encontró repartidores de flota "
        "trabajando sin permiso de trabajo.</p>",
        "<p><b>Formación.</b> Los empleados reciben 12 horas de acogida: seguridad vial, higiene alimentaria, la aplicación y atención al "
        "cliente. Los repartidores de flota reciben dos horas, casi todas sobre cómo usar la aplicación.</p>",
        "<p><b>La puntuación de excelencia.</b> El algoritmo asigna los turnos según una puntuación de 0 a 100: un 40 % de tasa de aceptación de "
        "los pedidos ofrecidos, un 40 % de velocidad y un 20 % de valoración del cliente. Los repartidores con mejor puntuación eligen turno "
        "primero y se quedan con las noches del fin de semana, cuando las propinas son más altas; los que rechazan pedidos o van despacio bajan "
        "en la clasificación. La fórmula nunca se ha enseñado a los representantes de los trabajadores. El sindicato dice que castiga la "
        "enfermedad, la lluvia y conducir con prudencia.</p>",
        "<p><b>Retribución y carrera.</b> Los empleados cobran el salario por hora de su convenio más 0,40 euros por pedido a partir de dos "
        "pedidos a la hora. Lo que las flotas pagan a sus repartidores, Recadia no lo sabe. No hay carrera profesional: un repartidor con cinco "
        "años en la empresa hace el mismo trabajo que uno que empezó la semana pasada.</p>",
        "<p><b>Supervisión.</b> Seis coordinadores supervisan a 3.900 repartidores. La directora de recursos humanos, Nuria Cabanes, lo resume "
        "así: «No evaluamos a los repartidores, los ordena el algoritmo». La rotación mensual es del 4,5 % entre los empleados y del 11,8 % "
        "entre los repartidores de flota, y las diferencias de retrasos, quejas y accidentes entre los dos grupos son grandes (Anexo 2).</p>",
        "<p>El otoño de 2026 lo sacó todo a la luz.</p>",
        "<p><b>La inspección.</b> En septiembre la Inspección de Trabajo concluyó que los repartidores de flota eran en realidad trabajadores de "
        "Recadia, cedidos ilegalmente a través de las flotas, y propuso una multa de 9,6 millones de euros más 21,0 millones de cotizaciones a "
        "la seguridad social no pagadas de 2022 a 2025. Recadia puede recurrir; no se espera sentencia antes de 2028, y las cotizaciones siguen "
        "acumulándose por cada año que el modelo continúe.</p>",
        "<p><b>El sindicato.</b> El sindicato mayoritario exige la contratación directa de todos los repartidores, la información sobre el "
        "algoritmo que reconoce la ley y el fin de la puntuación de excelencia. Ha pedido la fórmula tres veces por escrito y ha convocado una "
        "huelga para la semana anterior a Navidad, la de más pedidos del año.</p>",
        "<p><b>Las flotas.</b> Las tres mayores empresas de flotas dependen de Recadia para el 90 % de sus ingresos, y una de ellas ha "
        "amenazado con demandar si se cancela su contrato. Una asociación de repartidores autónomos, en cambio, defiende la libertad de "
        "trabajar cuando quieran y se opone a los contratos fijos.</p>",
        "<p><b>Los restaurantes.</b> La asociación de restaurantes asociados se queja de entregas tardías y frías y pide a Recadia que vuelva a "
        "una comisión del 22 %. La valoración de la aplicación ha caído de 4,5 a 4,1 estrellas en dos años, y en Madrid y Barcelona algunos de "
        "los restaurantes más conocidos han dejado Recadia para trabajar solo con Velocce.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo de administración se reúne el 20 de diciembre de 2026. El equipo directivo no se pone de acuerdo. Nuria Cabanes quiere "
        "contratar a todos los repartidores: «No podemos pedir a restaurantes y clientes que crean en un propósito en el que no creen nuestros "
        "propios repartidores». El director de operaciones, Toni Sempere, defiende las flotas como la única fuente de flexibilidad. Sara "
        "Llopis propone una vía intermedia: contratar repartidores donde haya densidad suficiente y dejar de repartir en las ciudades más "
        "pequeñas, donde los restaurantes repartirían con su propio personal. Iñaki Zubiri, socio de Lonja Capital y consejero, ha pedido una "
        "sola cosa: «Arréglalo, pero no te cargues el camino al equilibrio en 2028». También ha preguntado si habría que cerrar el negocio de "
        "supermercado. Sobre la mesa hay tres opciones para los repartidores:</p>",
        "<p><b>Opción A.</b> Contratar directamente a los 2.500 repartidores de flota durante 2027, con un nuevo sistema de evaluación y de "
        "retribución, en todas las ciudades. <b>Opción B.</b> Mantener el modelo híbrido, recurrir la multa y auditar a las flotas con más "
        "rigor. <b>Opción C.</b> Contratar a los repartidores de flota de las 14 grandes ciudades y del negocio de supermercado, y convertir las "
        "20 ciudades más pequeñas en un modelo de solo intermediación: Recadia solo listaría a los restaurantes, cobraría una comisión menor "
        "y dejaría el reparto al personal de cada restaurante. El Anexo 2 da los parámetros de cada opción.</p>",
        "<p>Pablo Ferrándiz tiene que presentar una propuesta en cuatro partes:</p>",
        "<ol><li>Dónde debe competir Recadia y cómo: qué ciudades y negocios, y con qué posición competitiva frente a Velocce y Hungrix.</li>"
        "<li>El modelo de repartidores (A, B, C o una combinación), con los números y un camino creíble al equilibrio operativo en 2028.</li>"
        "<li>Un plan de personas y de grupos de interés: evaluación, retribución y carrera de los repartidores, y cómo tratar con el sindicato, "
        "la Inspección, las flotas y los restaurantes.</li>"
        "<li>Los indicadores con los que el consejo seguirá el plan cada trimestre.</li></ol>",
        "<p>Faltan diez días para la huelga. Pablo sabe que lo que elija lo juzgarán a la vez repartidores, restaurantes, clientes e "
        "inversores, y que la palabra «justicia» del propósito de Recadia se leerá a la luz de lo que la empresa decida esa tarde.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Resultados y mercados por negocio, 2026 (millones de euros salvo indicación)", html=T([
            ["Pedidos entregados (millones)", "6,60", "2,16", "1,20", "9,96"],
            ["Ingreso neto por pedido (€)", "8,92", "8,92", "8,90", ""],
            ["Ingresos netos", "58,87", "19,27", "10,68", "88,82"],
            ["Coste de reparto (contratados y flotas)", "45,56", "15,00", "8,30", "68,86"],
            ["Otros costes variables (1,10 € por pedido)", "7,26", "2,38", "1,32", "10,96"],
            ["Contribución", "6,05", "1,89", "1,06", "9,00"],
            ["Costes fijos (de ellos, dark stores: 6,50)", "", "", "", "20,00"],
            ["Resultado operativo", "", "", "", "−11,00"],
            ["Crecimiento del mercado en 2026", "8 %", "5 %", "21 %", ""],
            ["Cuota de pedidos de Recadia", "10 %", "41 %", "5 %", ""],
            ["Cuota del mayor competidor", "44 % (Velocce)", "22 % (Hungrix)", "26 % (Merkaya Ya)", ""],
        ], ["", "Restaurantes, 14 grandes ciudades", "Restaurantes, 20 ciudades más pequeñas", "Supermercado, 40 dark stores", "Total"], num=(1, 2, 3, 4))),
        dict(title="Anexo 2. Repartidores por modelo, la factura regulatoria y las tres opciones, 2026", html=T([
            ["Repartidores (media)", "1.400", "2.500"],
            ["Horas de repartidor en el año (millones)", "1,85", "3,00"],
            ["Pedidos entregados (millones)", "4,26", "5,70"],
            ["Pedidos por hora de repartidor", "2,3", "1,9"],
            ["Coste para Recadia por hora de repartidor (€)", "15,80", "13,20"],
            ["Rotación mensual", "4,5 %", "11,8 %"],
            ["Formación de acogida (horas)", "12", "2"],
            ["Entregas tardías (más de 40 minutos, % de pedidos)", "6 %", "13 %"],
            ["Quejas de clientes por cada 1.000 pedidos", "3,1", "7,4"],
            ["Accidentes por cada 100 repartidores al año", "4,0", "9,5"],
            ["Coste de reclutamiento por contratación (€)", "420", "lo paga la flota"],
        ], ["", "Repartidores contratados", "Repartidores de flota"], num=(1, 2)) +
            "<p>Pedidos entregados por repartidores de flota, por negocio: 2,90 millones en las grandes ciudades, 2,10 millones en las ciudades "
            "más pequeñas y 0,70 millones en supermercado.</p>" + T([
                ["Inspección: multa propuesta (M€)", "9,6"],
                ["Inspección: cotizaciones a la seguridad social no pagadas, 2022 a 2025 (M€)", "21,0"],
                ["Opción A: coste único de transición por contratación, formación, equipo y asesoría legal (M€)", "4,0"],
                ["Opción B: auditorías más estrictas de las flotas (M€ al año)", "0,6"],
                ["Opción C: repartidores de flota que contratar en las grandes ciudades y en supermercado", "unos 1.580"],
                ["Opción C: coste único de transición (M€)", "2,5"],
                ["Opción C, ciudades más pequeñas: comisión sobre una cuenta de 24 €, sin tarifa de envío ni coste de reparto", "12 %"],
                ["Opción C, ciudades más pequeñas: otros costes variables (€ por pedido)", "0,80"],
                ["Opción C, ciudades más pequeñas: caída prevista de pedidos", "30 %"],
            ], ["Concepto", "Valor"], num=(1,))),
        dict(title="Anexo 3. Voces de la organización (noviembre y diciembre de 2026)", html=T([
            ["Repartidor contratado, Valencia, tres años en Recadia", "«El sueldo por hora está bien. Lo que me mata es la puntuación: si paro "
             "en un semáforo en rojo pierdo puntos frente a los de flota, que no paran»."],
            ["Repartidor de flota, Madrid", "«No sé quién es mi jefe. Me paga la flota, la aplicación me dice qué hacer y el cliente me puntúa»."],
            ["Dueño de una empresa de flotas", "«El noventa por ciento de mi facturación es Recadia. Si contratan a mis repartidores, mi empresa "
             "desaparece»."],
            ["Delegado sindical", "«La ley dice que tenemos derecho a saber cómo decide el algoritmo. Lo hemos pedido tres veces»."],
            ["Toni Sempere, director de operaciones", "«Las flotas me dan flexibilidad para los viernes por la noche y los días de lluvia. Con "
             "empleados pago horas muertas los martes por la tarde»."],
            ["Dueña de un restaurante en Murcia", "«Recadia fue la primera en creer en nosotros. Ahora una pizza fría es mi mala reseña, no la "
             "suya»."],
            ["Iñaki Zubiri, Lonja Capital", "«Velocce puede perder dinero diez años más. Nosotros no. Cualquier plan tiene que enseñarme 2028»."],
            ["Nuria Cabanes, directora de RR. HH.", "«Para 3.900 personas tenemos seis coordinadores. Nadie le dice a un repartidor qué hace "
             "bien»."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Recadia, en 2027: <b>1.1</b> Para evaluar la situación "
                  "competitiva del reparto de comida a domicilio en España, identifica el modelo más adecuado de los vistos en el curso, "
                  "explícalo y aplícalo, concluyendo sobre el atractivo del sector para una empresa como Recadia (35%). <b>1.2</b> Identifica "
                  "la estrategia competitiva que siguió Recadia en sus primeros años y la que sigue en 2026, y justifica ambas con evidencias "
                  "del caso (30%). <b>1.3</b> Define qué barreras de entrada protegen el negocio de Recadia, dónde funcionan y cómo puede "
                  "reforzarlas (35%).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 35/30/35: las cinco fuerzas de Porter con una conclusión sobre el atractivo; "
                    "la estrategia genérica al nacer y hoy, con evidencias; las barreras, separando grandes ciudades y ciudades más pequeñas, y "
                    "cómo elevarlas.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican la rentabilidad a largo plazo que permite "
                    "un sector: rivalidad, amenaza de entrada, sustitutivos, poder de los compradores y poder de los proveedores. Cuanto más "
                    "fuertes, menos beneficio queda. El sector es el de las <b>plataformas de reparto de comida en España</b>; en una "
                    "plataforma hay dos grupos de compradores (clientes y restaurantes) y el proveedor clave es el repartidor.</p>" + WORK(
                        STEP("Concentración en las grandes ciudades", "Cuotas de pedidos en las 14 grandes ciudades (tabla del apartado 2).",
                             calc=["Dos plataformas globales: 44% + 31% = 75%", "Recadia frente al líder: 10 / 44 = 0,23"],
                             r="Dos gigantes tienen tres cuartas partes del mercado; Recadia es una quinta parte del líder."),
                        STEP("Lo que Recadia se queda de cada pedido", "Ingreso neto sobre lo que paga el cliente (cuenta más envío).",
                             calc=["Tasa de captura: 8,92 / (24,00 + 2,20) = 34%"],
                             r="Un tercio de lo que paga el cliente se queda en Recadia, y el reparto se come casi todo.")) +
                    "<ul><li><b>Rivalidad: alta.</b> Dos grupos globales con mucho músculo financiero, un crecimiento que baja al 8 % y al "
                    "5 %, una concentración en marcha (Comilón salió en 2025) y competencia en tarifas, suscripciones y plazo de entrega.</li>"
                    "<li><b>Poder de los compradores: alto en los dos lados.</b> El 68 % de los clientes tiene dos o más aplicaciones y compara "
                    "tarifas; el 81 % de los restaurantes está en varias plataformas y su asociación exige el 22 % en lugar del 28 %; las "
                    "grandes cadenas reparten solas.</li>"
                    "<li><b>Poder de los proveedores: en aumento.</b> Los repartidores eran un recurso barato y flexible; la Ley Rider, la "
                    "directiva europea, la Inspección y el sindicato los han convertido en uno caro y organizado.</li>"
                    "<li><b>Sustitutivos: medios.</b> Comida para llevar, reparto propio de las cadenas, cocinar en casa; en supermercado, las "
                    "aplicaciones de las cadenas.</li>"
                    "<li><b>Amenaza de entrada: baja en comida, media en supermercado.</b> Los efectos de red ciudad a ciudad y el coste de "
                    "contratar repartidores frenan a los nuevos; las cadenas de supermercados entran desde sus propias tiendas.</li></ul>"
                    "<p class=\"reco\">Conclusión: un sector <b>poco atractivo</b> para un jugador pequeño. El beneficio es para quien tiene "
                    "densidad y escala en cada ciudad. Para Recadia es atractivo solo donde lidera (las ciudades más pequeñas), no en las "
                    "grandes.</p>"
                    "<h4>1.2 La estrategia al nacer y en 2026</h4><ul>"
                    "<li><b>Al nacer: enfoque.</b> Un ámbito estrecho (Valencia y después ciudades medianas sin los grandes, restaurantes "
                    "independientes) con un servicio diferenciado (alta en 48 horas, gestores de cuenta locales) y una comisión más baja "
                    "(22 %). En el reloj de Bowman, una ruta híbrida dentro de un nicho.</li>"
                    "<li><b>En 2026: atrapada en medio.</b> El ámbito es amplio (34 ciudades, supermercado), pero Recadia no es la más barata "
                    "para los restaurantes (28 % frente al 27 % de Hungrix) ni la de mejor servicio (34 minutos y 4,1 estrellas, lo peor de "
                    "las tres). No tiene escala para el liderazgo en costes (10 % en las grandes ciudades) y ha perdido su diferenciación.</li></ul>"
                    "<p class=\"reco\">Recadia salió del nicho que la hizo fuerte y ahora está atrapada entre dos gigantes en su propio "
                    "terreno.</p>"
                    "<h4>1.3 Barreras de entrada y cómo reforzarlas</h4><ul>"
                    "<li><b>Efectos de red locales</b>: más restaurantes atraen más clientes y al revés. Reales en las 20 ciudades más pequeñas "
                    "(41 % de cuota, pionera), débiles en las grandes (10 %).</li>"
                    "<li><b>Relación con los restaurantes independientes</b>: el 70 % de los asociados, gestores que los visitan. Imitable, "
                    "pero despacio.</li>"
                    "<li><b>Densidad de repartidores</b>: la red más densa de las ciudades más pequeñas reduce los plazos.</li>"
                    "<li><b>Capital y regulación</b>: contratar repartidores y cumplir la transparencia algorítmica encarecen la entrada para "
                    "todos, una barrera que favorece a quien se adapte primero.</li></ul>"
                    "<p class=\"reco\">Las barreras de Recadia son locales, no nacionales. Para reforzarlas: defender la densidad donde lidera "
                    "(exclusivas con los favoritos locales, fidelización), ser la plataforma de los independientes y convertir el empleo justo "
                    "en una diferencia visible antes de que la directiva obligue a todos.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL en la fundación y en 2027; DAFO",
             stem="Teniendo en cuenta el entorno en el que opera Recadia: <b>2.1</b> Aplica el modelo PESTEL y analiza el entorno de Recadia "
                  "en el momento de su fundación (2017) y en 2027 (50%). <b>2.2</b> Elabora un diagnóstico DAFO de Recadia en el momento "
                  "actual (50%).",
             answer="<h4>Estructura</h4><p>Una tabla PESTEL con los dos momentos uno al lado del otro y lo que significa cada cambio para "
                    "Recadia; después un DAFO cuyas fortalezas y debilidades son internas y cuyas oportunidades y amenazas salen del PESTEL y "
                    "de las cinco fuerzas.</p>"
                    "<h4>2.1 PESTEL, 2017 frente a 2027</h4>" + T([
                        ["Político", "Economía de plataformas tolerada; poco debate público sobre el trabajo en plataformas.",
                         "Gobiernos y sindicatos tratan a los repartidores como un asunto social; los ayuntamientos restringen las dark "
                         "stores (Madrid, Barcelona).",
                         "Amenaza"],
                        ["Económico", "Capital riesgo barato; los inversores pagan crecimiento, no beneficio.",
                         "El capital escasea y exige beneficio (equilibrio en 2028); la inflación hace que el cliente compare tarifas.",
                         "Amenaza"],
                        ["Social", "Clientes urbanos jóvenes descubren el reparto; los repartidores son estudiantes en bicicleta.",
                         "El reparto es un hábito (3.000 M€ al año), pero a clientes y restaurantes les importa cómo se trata a los "
                         "repartidores; muchos son inmigrantes recién llegados.",
                         "Oportunidad y amenaza"],
                        ["Tecnológico", "Aplicaciones y algoritmos básicos de asignación.",
                         "Asignación con IA, agrupación de pedidos, bicicletas eléctricas, datos para restaurantes y publicidad; algoritmos "
                         "bajo escrutinio legal.",
                         "Oportunidad"],
                        ["Ecológico", "Poca preocupación por la logística urbana.",
                         "Zonas de bajas emisiones, normas de envases, presión por una última milla limpia.",
                         "Oportunidad (bicicletas normales y eléctricas)"],
                        ["Legal", "Repartidores autónomos; sin normas específicas.",
                         "Ley Rider (2021), directiva europea de trabajo en plataformas aplicable desde finales de 2026: presunción de "
                         "laboralidad y transparencia algorítmica; inspección de 30,6 M€.",
                         "Gran amenaza, y una barrera para quien cumpla"],
                    ], ["Factor", "En la fundación (2017)", "En 2027", "Para Recadia"]) +
                    "<p class=\"reco\">En 2017 el entorno premiaba crecer deprisa con repartidores baratos y dinero barato; en 2027 premia "
                    "cumplir, ser eficiente y ganar dinero. El modelo que hizo crecer a Recadia es el que ahora castiga el entorno.</p>"
                    "<h4>2.2 DAFO hoy</h4>" + T([
                        ["<b>Fortalezas</b>: líder en las 20 ciudades más pequeñas (41 %); relación con los restaurantes independientes (70 % "
                         "de los asociados); tecnología propia (140 ingenieros); 1.400 repartidores contratados que entregan 2,3 pedidos a la "
                         "hora con menos quejas y accidentes; 24 M€ en caja.",
                         "<b>Debilidades</b>: pérdida operativa de 11,0 M€ y una contribución de solo 0,90 € por pedido; 10 % de cuota en las "
                         "grandes ciudades; el peor plazo y la peor valoración de las tres; la mayoría de las horas, de flotas; un supermercado "
                         "que no cubre sus dark stores; seis coordinadores para 3.900 repartidores."],
                        ["<b>Oportunidades</b>: la directiva sube los costes de todos y premia a quien cumpla primero; los restaurantes "
                         "independientes quieren una alternativa a los gigantes; mejoras de eficiencia con agrupación de pedidos y bicicletas "
                         "eléctricas; servicios y datos para restaurantes.",
                         "<b>Amenazas</b>: 30,6 M€ de exposición regulatoria; huelga en el pico de Navidad; rivales globales que pueden perder "
                         "dinero durante años; restricciones a las dark stores; restaurantes que se van y exigen el 22 %; el plazo de los "
                         "inversores."],
                    ], ["Favorable", "Desfavorable"]) +
                    "<p class=\"reco\">Lectura: la fortaleza que importa (liderazgo y cercanía en las ciudades más pequeñas) se encuentra con "
                    "la oportunidad de ser la alternativa justa y local; el peligro es que la debilidad de la economía por pedido coincida a "
                    "la vez con la factura regulatoria y con el plazo de los inversores.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida del sector",
             stem="Recadia tiene tres negocios: reparto de restaurantes en las 14 grandes ciudades, reparto de restaurantes en las 20 "
                  "ciudades más pequeñas y reparto de supermercado desde dark stores. <b>3.1</b> Explica la finalidad de la matriz BCG de "
                  "crecimiento y cuota, qué miden sus ejes y cómo, y las características de sus cuatro cuadrantes (25%). <b>3.2</b> Sitúa cada "
                  "uno de los tres negocios de Recadia en la matriz con los datos del Anexo 1 y di qué recomienda la matriz para cada uno "
                  "(45%). <b>3.3</b> Identifica la etapa del ciclo de vida del sector del reparto de comida y del reparto de supermercado en "
                  "España, y explica qué implica para la forma en que Recadia debe competir (30%).",
             answer="<h4>Estructura</h4><p>La teoría de la matriz; los tres negocios situados con su cuota relativa calculada; después el "
                    "ciclo de vida de cada mercado y lo que significa.</p>"
                    "<h4>3.1 La matriz BCG</h4><ul>"
                    "<li><b>Finalidad</b>: una herramienta de cartera para decidir dónde invierte una empresa entre sus negocios, equilibrando "
                    "los que generan caja y los que la consumen.</li>"
                    "<li><b>Ejes</b>: vertical, <b>tasa de crecimiento del mercado</b> (crecimiento anual del mercado, con un corte en torno "
                    "al 10 %); horizontal, <b>cuota de mercado relativa</b> (cuota propia dividida entre la del mayor competidor, con el corte "
                    "en 1).</li>"
                    "<li><b>Cuadrantes</b>: <b>Estrellas</b> (crecimiento alto, cuota alta: invertir para mantener el liderazgo); <b>Vacas "
                    "lecheras</b> (crecimiento bajo, cuota alta: generan caja con poca inversión); <b>Dilemas</b> (crecimiento alto, cuota "
                    "baja: invertir de forma selectiva o salir); <b>Perros</b> (crecimiento bajo, cuota baja: mantener por la caja, "
                    "reorientar o desinvertir).</li></ul>"
                    "<h4>3.2 Los tres negocios de Recadia</h4>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Recadia entre la cuota del mayor competidor (Anexo 1).",
                             f="cuota relativa = cuota propia ÷ cuota del mayor competidor",
                             calc=["Grandes ciudades: 10 / 44 = 0,23", "Ciudades más pequeñas: 41 / 22 = 1,86",
                                   "Supermercado: 5 / 26 = 0,19"]),
                        STEP("Caja que deja cada negocio", "Contribución del Anexo 1; el supermercado carga además con las dark stores.",
                             calc=["Supermercado tras dark stores: 1,06 − 6,50 = −5,44 M€",
                                   "Peso en la contribución, grandes: 6,05 / 9,00 = 67%"],
                             r="Las grandes ciudades aportan dos tercios de la contribución; el supermercado quema 5,4 M€.")) +
                    T([
                        ["Restaurantes, grandes ciudades", "8 %", "0,23", "Perro (cerca de la línea de crecimiento)", "No librar una guerra de cuota; defender un nicho rentable"],
                        ["Restaurantes, ciudades más pequeñas", "5 %", "1,86", "Vaca lechera", "Proteger el liderazgo, invertir poco, recoger caja"],
                        ["Supermercado, dark stores", "21 %", "0,19", "Dilema", "Invertir solo si hay camino al liderazgo; si no, reducir o salir"],
                    ], ["Negocio", "Crecimiento", "Cuota relativa", "Cuadrante", "Qué recomienda la matriz"], num=(1, 2)) +
                    "<ul><li><b>Grandes ciudades</b>: según el manual, un perro, pero aporta el 67 % de la contribución. La lección no es "
                    "cerrarlo, sino dejar de pagar por cuota frente a Velocce y hacer rentable cada pedido.</li>"
                    "<li><b>Ciudades más pequeñas</b>: la vaca lechera, pero flaca (1,89 M€), porque casi todos sus repartidores son de flota: "
                    "su caja depende de resolver allí el modelo de repartidores de forma barata.</li>"
                    "<li><b>Supermercado</b>: un dilema sin un camino realista al liderazgo (5 % frente al 26 % de una cadena de "
                    "supermercados) y con las dark stores restringidas por los ayuntamientos.</li></ul>"
                    "<p class=\"reco\">La cartera está desequilibrada: una vaca flaca financia un perro grande y un dilema que quema 5,4 M€. "
                    "Ordeñar la vaca, hacer rentable el perro y reducir el supermercado a las dark stores que se pagan solas.</p>"
                    "<h4>3.3 Ciclo de vida del sector</h4><ul>"
                    "<li><b>Reparto de comida: madurez.</b> El crecimiento baja de más del 25 % al 8 % y al 5 %; hay concentración (salió "
                    "Comilón); se compite en precio, tarifas y suscripciones; regulación y servicio estándar. En la madurez el beneficio sale "
                    "de la eficiencia y de nichos fieles, no del crecimiento.</li>"
                    "<li><b>Reparto de supermercado: crecimiento, con una concentración temprana.</b> Crece un 21 %, pero entran rivales "
                    "fuertes (las cadenas de supermercados) con sus propias tiendas y el modelo de dark stores choca con la regulación.</li></ul>"
                    "<p class=\"reco\">Recadia sigue comportándose como si el reparto de comida estuviera en crecimiento (expansión, cuota, "
                    "pérdidas). En un mercado maduro debe competir en coste por pedido y con una posición enfocada, coherente con la lectura "
                    "de la BCG.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR y lean startup",
             stem="A partir de los modelos de negocio digitales vistos en el curso y de la situación de Recadia en 2026: <b>4.1</b> Explica "
                  "el marco del MIT CISR y los cuatro modelos que contempla (25%). <b>4.2</b> Diagnostica dónde se sitúan en el marco el "
                  "negocio de restaurantes y el de supermercado de Recadia, y adónde llevaría la opción C a las 20 ciudades más pequeñas "
                  "(40%). <b>4.3</b> Antes de aplicar la opción C en las 20 ciudades, ¿cómo la probarías con el enfoque lean startup? Define la "
                  "hipótesis, el producto mínimo viable, las métricas y la regla de decisión (35%).",
             answer="<h4>Estructura</h4><p>La matriz y sus cuatro modelos; cada negocio de Recadia situado con evidencias; después la "
                    "opción C como un experimento con números para decidir.</p>"
                    "<h4>4.1 El marco del MIT CISR</h4><p>Dos dimensiones. <b>Conocimiento del cliente final</b>: parcial o completo. "
                    "<b>Diseño del negocio</b>: cadena de valor (la empresa controla su propia cadena de actividades) o ecosistema (la empresa "
                    "coordina una red de socios que atienden al cliente). Cuatro modelos:</p><ul>"
                    "<li><b>Proveedor</b> (cadena de valor, conocimiento parcial): vende a través de otros; riesgo de competir solo en coste.</li>"
                    "<li><b>Omnicanal</b> (cadena de valor, conocimiento completo): es dueño de la relación con el cliente en todos los canales "
                    "y vende sus propios productos.</li>"
                    "<li><b>Productor modular</b> (ecosistema, conocimiento parcial): un servicio que se conecta a muchos ecosistemas.</li>"
                    "<li><b>Impulsor del ecosistema</b> (ecosistema, conocimiento completo): el destino para una necesidad del cliente, que "
                    "selecciona ofertas de terceros y gana con la plataforma y sus datos.</li></ul>"
                    "<h4>4.2 Diagnóstico</h4><ul>"
                    "<li><b>Restaurantes: un impulsor del ecosistema a medio hacer.</b> Recadia es dueña del cliente (la aplicación, sus datos, "
                    "las valoraciones) y selecciona la oferta de 6.800 restaurantes que no son suyos. Pero gestiona el reparto como su propia "
                    "cadena de valor (repartidores, asignación), que es donde están sus costes y su riesgo legal. Frente a Velocce es un "
                    "impulsor débil: menos datos, sin negocio de publicidad, sin marcas virtuales.</li>"
                    "<li><b>Supermercado: omnicanal.</b> Recadia compra los productos, tiene existencias en sus dark stores y vende con su "
                    "propia aplicación: una cadena de valor con conocimiento completo del cliente, frente a supermercados que hacen lo mismo "
                    "con más tiendas.</li>"
                    "<li><b>La opción C en las ciudades más pequeñas: un impulsor del ecosistema puro.</b> Recadia conserva el cliente y la "
                    "selección, cobra el 12 % de una cuenta de 24 € y deja el reparto a los restaurantes como socios. Menos ingreso por pedido, "
                    "sin coste de reparto, sin riesgo de flotas.</li></ul>"
                    "<p class=\"reco\">La opción C no es una retirada: lleva las ciudades más pequeñas al modelo en el que el activo real de "
                    "Recadia (sus clientes y sus relaciones locales) rinde más y su actividad más débil (el reparto con flotas) desaparece.</p>"
                    "<h4>4.3 Probar la opción C con lean startup</h4><p>El lean startup sustituye un lanzamiento a lo grande por un ciclo de "
                    "construir, medir y aprender: formular la hipótesis más arriesgada, probarla con un producto mínimo viable, medir con "
                    "métricas accionables y después perseverar o pivotar.</p>" + WORK(
                        STEP("Qué debe demostrar la prueba", "La opción C compensa si conserva suficiente volumen (Anexo 2): contribución "
                             "por pedido hoy y con la opción C.",
                             calc=["Hoy: 1,89 / 2,16 = 0,875 € por pedido",
                                   "Opción C: 24 × 12% − 0,80 = 2,08 € por pedido",
                                   "Pedidos que hay que conservar: 0,875 / 2,08 = 42%"],
                             r="La opción C mejora el modelo actual mientras conserve más del 42 % de los pedidos; el plan supone el 70 %.")) +
                    "<ul><li><b>Hipótesis</b>: en las ciudades pequeñas los restaurantes repartirán con su propio personal y los clientes "
                    "seguirán pidiendo, de modo que se mantenga al menos el 70 % de los pedidos y no suban las quejas.</li>"
                    "<li><b>Producto mínimo viable</b>: tres de las 20 ciudades durante tres meses (por ejemplo, una donde Recadia es muy "
                    "fuerte, una media y una débil), con un distintivo de reparto del restaurante, una pantalla sencilla de seguimiento y una "
                    "guía para los restaurantes.</li>"
                    "<li><b>Métricas</b>: pedidos conservados frente a los mismos meses de 2026; restaurantes que aceptan repartir; plazo de "
                    "entrega y quejas por cada 1.000 pedidos; clientes perdidos frente a Hungrix.</li>"
                    "<li><b>Regla de decisión</b>: por encima del 70 % de pedidos conservados y con las quejas al nivel actual, extender a las "
                    "20 ciudades; entre el 42 % y el 70 %, extender con un grupo de repartidores contratados compartidos para los restaurantes "
                    "sin personal (un pivote); por debajo del 42 %, parar.</li></ul>"
                    "<p class=\"reco\">Probar en tres ciudades mientras sigue la inspección: cuesta poco, responde con datos a la pregunta más "
                    "arriesgada y da al consejo una regla, no una opinión.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Integración vertical: contratar, subcontratar o dejar el reparto a los restaurantes",
             stem="Teniendo en cuenta cómo organiza Recadia el reparto de sus pedidos: <b>5.1</b> Explica el modelo de integración vertical "
                  "y la lógica de los costes de transacción que hay detrás de la elección entre hacer una actividad dentro, comprarla en el "
                  "mercado o formas intermedias, y sitúa en él las opciones A, B y C (40%). <b>5.2</b> Identifica argumentos a favor y en "
                  "contra de integrar la actividad de reparto contratando a todos los repartidores (35%). <b>5.3</b> Recomienda el grado de "
                  "integración para cada tipo de ciudad y de negocio (25%).",
             answer="<h4>Estructura</h4><p>El modelo y la prueba de los costes de transacción; las tres opciones situadas en él; una tabla "
                    "a favor y en contra; una recomendación por ciudad y negocio.</p>"
                    "<h4>5.1 El modelo y las tres opciones</h4><p>La integración vertical consiste en asumir etapas sucesivas del sistema de "
                    "valor, hacia atrás, hacia los insumos, o hacia delante, hacia el cliente; puede ser total, parcial (hacer una parte y "
                    "comprar el resto) o una cuasi integración (contratos a largo plazo, control sin propiedad). La lógica de los costes de "
                    "transacción: integrar cuando usar el mercado cuesta más que hacer la actividad dentro, lo que ocurre cuando los activos son "
                    "específicos, la incertidumbre es alta y el intercambio es frecuente.</p><ul>"
                    "<li><b>Opción A: integración total hacia atrás</b> del reparto: Recadia contrata a todos los repartidores.</li>"
                    "<li><b>Opción B: integración parcial</b>: el 36 % de los repartidores dentro y el 64 % comprado a flotas, con las flotas "
                    "bajo la chaqueta y el algoritmo de Recadia, una cuasi integración que la Inspección interpreta como cesión ilegal de "
                    "trabajadores.</li>"
                    "<li><b>Opción C: integrar donde el reparto es esencial y desintegrar en el resto</b>: repartidores contratados en las "
                    "grandes ciudades y en supermercado; en las ciudades más pequeñas el reparto sale de la cadena de Recadia y pasa a los "
                    "restaurantes.</li></ul>"
                    "<p>Aplicando la prueba al reparto: la <b>frecuencia</b> es máxima (10 millones de pedidos al año); la <b>especificidad</b> "
                    "es real (repartidores formados en la aplicación, los estándares y la marca de Recadia: el cliente ve su chaqueta); la "
                    "<b>incertidumbre</b> es alta, y la opción de mercado se ha vuelto insegura legalmente. La prueba apunta a integrar donde "
                    "el reparto forma parte de la promesa.</p>"
                    "<h4>5.2 A favor y en contra de contratar a todos los repartidores</h4>" + T([
                        ["Elimina el riesgo de cesión ilegal y las cotizaciones que se acumulan cada año (unos 5 M€)",
                         "Coste por hora más alto (15,80 € frente a 13,20 €) y horas muertas en los periodos tranquilos"],
                        ["Control de la calidad: los empleados llegan tarde en el 6 % de los pedidos frente al 13 %, con 3,1 quejas por cada "
                         "1.000 frente a 7,4",
                         "Menos flexibilidad para los picos (viernes por la noche, lluvia)"],
                        ["Los empleados entregan 2,3 pedidos a la hora frente a 1,9, así que el coste por pedido es parecido",
                         "4,0 M€ de coste único y el reclutamiento que hoy pagan las flotas"],
                        ["Seguridad (4,0 accidentes por cada 100 frente a 9,5) y un propósito que se vuelve creíble",
                         "Conflicto con las flotas (dependen al 90 %, amenazan con demandar) y con los autónomos que quieren libertad"],
                        ["Una barrera para los rivales que aún no se han adaptado a la directiva",
                         "En las ciudades más pequeñas, con poca densidad, un coste fijo por hora pesa más"],
                    ], ["A favor", "En contra"]) +
                    "<h4>5.3 Recomendación</h4><ul>"
                    "<li><b>Grandes ciudades y supermercado: integrar.</b> Frecuencia y densidad altas; el reparto forma parte de la promesa y "
                    "de la diferencia de valoración frente a Velocce. Cubrir los picos con contratos a tiempo parcial y de horario flexible, no "
                    "con flotas.</li>"
                    "<li><b>Ciudades más pequeñas: desintegrar</b> (opción C) después de la prueba de la pregunta 4: reparten los restaurantes "
                    "y Recadia conserva el cliente. Donde los restaurantes no puedan, un pequeño grupo de repartidores contratados "
                    "compartidos.</li>"
                    "<li><b>Flotas: terminar la cuasi integración</b> en seis meses; ofrecer a los mejores dueños de flotas puestos de "
                    "responsables de zona.</li></ul>"
                    "<p class=\"reco\">Integrar la actividad donde crea la diferencia y el riesgo; dejar que la haga el mercado (los "
                    "restaurantes) donde el activo de Recadia es el cliente, no el reparto.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Las opciones A, B y C en números: economía por pedido y punto de equilibrio",
             stem="Con los Anexos 1 y 2: <b>6.1</b> Calcula la contribución por pedido de Recadia en 2026 y el número de pedidos que "
                  "necesitaría para alcanzar el equilibrio con la economía por pedido actual; comenta la condición de los inversores (30%). "
                  "<b>6.2</b> Calcula el efecto anual sobre el resultado operativo de las opciones A, B y C, con los repartidores "
                  "convertidos entregando 2,3 o 1,9 pedidos a la hora, y compáralo con la exposición regulatoria (50%). <b>6.3</b> Concluye "
                  "qué opción favorecen los números y qué supuesto decide el resultado (20%).",
             answer="<h4>Estructura</h4><p>Primero la economía por pedido y el punto de equilibrio; después el coste por pedido de cada "
                    "plantilla y las tres opciones, cada una con su efecto anual y su coste único; por último, el veredicto.</p>"
                    "<h4>6.1 Economía por pedido y punto de equilibrio</h4>" + WORK(
                        STEP("Contribución por pedido", "Contribución total entre pedidos totales (Anexo 1).",
                             f="contribución por pedido = contribución ÷ pedidos",
                             calc=["9,00 / 9,96 = 0,90 € por pedido"]),
                        STEP("Equilibrio con la economía actual", "Pedidos que pagan 20,0 M€ de costes fijos.",
                             f="pedidos de equilibrio = costes fijos ÷ contribución por pedido",
                             calc=["20,0 / 0,904 = 22,1 millones de pedidos", "Frente a hoy: 22,1 / 9,96 = 2,2 veces"],
                             r="Recadia necesitaría 2,2 veces sus pedidos en un mercado que crece entre el 5 % y el 8 %: el volumen no basta.")) +
                    "<p class=\"reco\">La condición de los inversores exige casi duplicar la contribución por pedido (unos 1,80 € con 11 "
                    "millones de pedidos) y recortar costes fijos; el modelo de repartidores es la palanca principal.</p>"
                    "<h4>6.2 Las tres opciones</h4>" + WORK(
                        STEP("Coste de reparto por pedido de cada plantilla", "Coste por hora entre pedidos por hora (Anexo 2).",
                             calc=["Contratados: 15,80 / 2,3 = 6,87 €", "Flota: 13,20 / 1,9 = 6,95 €"],
                             r="Los empleados cuestan un 20 % más por hora, pero algo menos por pedido."),
                        STEP("Opción A con 2,3 pedidos a la hora", "Los 5,70 millones de pedidos de flota los entregan empleados; "
                             "Recadia asume además el reclutamiento (2.500 repartidores, 4,5 % al mes).",
                             calc=["Ahorro: 5,70 × (6,95 − 6,87) = 0,46 M€",
                                   "Contrataciones: 2.500 × 4,5% × 12 = 1.350 al año",
                                   "Reclutamiento: 1.350 × 420 = 567.000 €",
                                   "Neto: 0,57 − 0,46 = 0,11 M€ más al año"],
                             r="Prácticamente neutra, más 4,0 M€ una sola vez."),
                        STEP("Opción A con 1,9 pedidos a la hora", "Las mismas 3,00 millones de horas, pagadas a tarifa de empleado.",
                             calc=["Sobrecoste de las horas: 3,00 × (15,80 − 13,20) = 7,80 M€",
                                   "Con reclutamiento: 7,80 + 0,57 = 8,37 M€ al año"]),
                        STEP("Opción C, ciudades más pequeñas", "Solo intermediación: pedidos −30 %, 12 % de 24 €, 0,80 € de otros costes.",
                             calc=["Pedidos: 2,16 × 0,70 = 1,512 millones",
                                   "Contribución: 1,512 × (24 × 12% − 0,80) = 3,14 M€",
                                   "Frente a hoy: 3,14 − 1,89 = 1,25 M€ mejor"]),
                        STEP("Opción C, grandes ciudades y supermercado", "3,60 millones de pedidos de flota convertidos; 1.580 "
                             "repartidores que reclutar.",
                             calc=["Con 2,3: 3,60 × (6,95 − 6,87) = 0,29 M€ de ahorro",
                                   "Reclutamiento: 1.580 × 4,5% × 12 × 420 = 358.344 €",
                                   "Con 1,9: 3,60 / 1,9 × (15,80 − 13,20) = 4,93 M€ más"]),
                        STEP("Opción C en total", "Las dos partes juntas, por año.",
                             calc=["Con 2,3: 1,25 + 0,29 − 0,36 = 1,18 M€ mejor",
                                   "Con 1,9: 1,25 − 4,93 − 0,36 = −4,04 M€"],
                             r="Con 2,3 pedidos a la hora la opción C mejora el resultado en 1,2 M€ al año, más 2,5 M€ una sola vez."),
                        STEP("La opción B y la factura regulatoria", "La multa y las cotizaciones de cuatro años, más las auditorías.",
                             calc=["Exposición: 9,6 + 21,0 = 30,6 M€",
                                   "Acumulación por año: 21,0 / 4 = 5,25 M€",
                                   "Coste anual de B: 5,25 + 0,6 = 5,85 M€"],
                             r="B parece gratis, pero arrastra unos 5,9 M€ al año de riesgo y deja 30,6 M€ sobre la mesa.")) +
                    "<h4>6.3 Veredicto</h4><ul>"
                    "<li><b>La opción B</b> es la más cara cuando se cuenta el pasivo que se acumula, y no para la huelga.</li>"
                    "<li><b>La opción A</b> es casi neutra con 2,3 pedidos a la hora y cuesta 8,4 M€ al año con 1,9.</li>"
                    "<li><b>La opción C</b> es la mejor con 2,3 (+1,2 M€ al año) y limita el riesgo con 1,9 (−4,0 M€ frente a −8,4 M€), porque "
                    "convierte a menos repartidores y gana más en las ciudades más pequeñas.</li>"
                    "<li>Los 30,6 M€ de 2022 a 2025 siguen ahí con cualquier opción: hay que negociarlos.</li></ul>"
                    "<p class=\"reco\">Los números favorecen la C, y un supuesto lo decide todo: los <b>pedidos por hora de repartidor</b>. "
                    "Cada 0,1 pedidos a la hora menos cuesta cerca de 1,1 M€ al año en la C y 1,8 M€ en la A.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Ciclo de RR. HH., evaluación del desempeño y grupos de interés",
             stem="Teniendo en cuenta las personas que hacen posible el servicio de Recadia: <b>7.1</b> Identifica los principales grupos de "
                  "interés de Recadia, clasifícalos con el modelo de Mitchell (poder, legitimidad, urgencia) y di cuáles son definitivos hoy "
                  "(30%). <b>7.2</b> Aplica el ciclo de RR. HH., de la incorporación a la salida, a los repartidores de Recadia, comparando "
                  "contratados y de flota con las evidencias del Anexo 2 (40%). <b>7.3</b> Evalúa la puntuación de excelencia como sistema de "
                  "evaluación del desempeño y propón un sistema alternativo de evaluación y retribución coherente con el propósito de Recadia "
                  "(30%).",
             answer="<h4>Estructura</h4><p>Los atributos de Mitchell y una clasificación con evidencias; una línea por etapa del ciclo de "
                    "RR. HH. con las cifras del caso; una crítica de la puntuación y una propuesta.</p>"
                    "<h4>7.1 Grupos de interés con el modelo de Mitchell</h4><p>Poder para imponer su voluntad, legitimidad de su "
                    "reivindicación, urgencia de su reivindicación. Con los tres, un grupo es <b>definitivo</b>; con poder y legitimidad, "
                    "dominante; con legitimidad y urgencia, dependiente; con poder y urgencia, peligroso.</p>" + T([
                        ["Inspección de Trabajo y tribunales", "Sí (30,6 M€)", "Sí (la ley)", "Sí (multa propuesta)", "Definitivo"],
                        ["Sindicato", "Sí (huelga en Navidad)", "Sí (derecho al algoritmo)", "Sí (lo ha pedido tres veces)", "Definitivo"],
                        ["Inversores (55 %)", "Sí (consejo, financiación)", "Sí", "Sí (equilibrio en 2028)", "Definitivo"],
                        ["Restaurantes", "Sí (pueden irse, el 81 % está en varias)", "Sí", "Media", "Dominante"],
                        ["Repartidores, uno a uno", "Bajo", "Sí", "Sí (9,5 accidentes por cada 100)", "Dependiente"],
                        ["Empresas de flotas", "Bajo (pueden demandar)", "Débil", "Sí (90 % de sus ingresos)", "Dependiente, cerca de peligroso"],
                        ["Clientes y ayuntamientos", "Sí", "Sí", "Baja o media", "Dominante"],
                    ], ["Grupo de interés", "Poder", "Legitimidad", "Urgencia", "Tipo"]) +
                    "<p class=\"reco\">Hay que gestionar tres grupos definitivos antes del 20 de diciembre: un acuerdo con el sindicato para "
                    "parar la huelga, conversaciones con la Inspección y números para los inversores.</p>"
                    "<h4>7.2 El ciclo de RR. HH.</h4>" + WORK(
                        STEP("Peso de las flotas en la capacidad", "Horas de cada plantilla (Anexo 2).",
                             calc=["3,00 / (1,85 + 3,00) = 62%"]),
                        STEP("Contrataciones de reposición al año", "Repartidores × rotación mensual × 12.",
                             calc=["Contratados: 1.400 × 4,5% × 12 = 756 contrataciones",
                                   "Flotas: 2.500 × 11,8% × 12 = 3.540 contrataciones",
                                   "Plantilla de flota renovada: 3.540 / 2.500 = 1,4 veces"]),
                        STEP("Supervisión y accidentes", "Repartidores por coordinador; accidentes al año por grupo.",
                             calc=["3.900 / 6 = 650 repartidores por coordinador",
                                   "Contratados: 1.400 × 4,0 / 100 = 56 accidentes",
                                   "Flotas: 2.500 × 9,5 / 100 = 237,5 accidentes"])) +
                    "<ul><li><b>Planificación</b>: no hay plan de plantilla por ciudad y hora; las flotas sirven de colchón (62 % de las "
                    "horas).</li>"
                    "<li><b>Reclutamiento</b>: en línea a 420 € para los empleados; boca a boca y repartidores sin permiso en las flotas; la "
                    "plantilla de flota se renueva 1,4 veces al año.</li>"
                    "<li><b>Acogida y formación</b>: 12 horas frente a 2, y se nota en los retrasos (6 % frente a 13 %), las quejas (3,1 frente "
                    "a 7,4) y unos 238 accidentes al año en las flotas frente a 56.</li>"
                    "<li><b>Evaluación</b>: nadie evalúa; el algoritmo ordena; un coordinador por cada 650 repartidores.</li>"
                    "<li><b>Retribución</b>: los empleados tienen salario y un variable por pedido; lo que cobran los de flota se desconoce.</li>"
                    "<li><b>Desarrollo y retención</b>: sin carrera, sin reconocimiento.</li>"
                    "<li><b>Relaciones laborales y salida</b>: la petición legal del sindicato, ignorada tres veces; las salidas no se "
                    "gestionan.</li></ul>"
                    "<p class=\"reco\">Recadia tiene dos plantillas con una sola chaqueta. Elija la opción que elija, el ciclo de RR. HH. debe "
                    "ser uno solo para todos los que la llevan.</p>"
                    "<h4>7.3 La puntuación de excelencia y una alternativa</h4><p>La puntuación es una <b>clasificación</b> construida con lo "
                    "fácil de contar (aceptación 40 %, velocidad 40 %, valoración 20 %) con un efecto directo en la paga (los turnos con "
                    "propinas). Mide la conducta equivocada: premia la velocidad sobre la seguridad, castiga la enfermedad y la lluvia, enfrenta "
                    "a los repartidores entre sí y es opaca, en contra de la ley. Contradice la palabra «justicia» del propósito.</p><ul>"
                    "<li><b>Evaluación</b>: una escala de calificación anclada en conductas sobre conducción segura, puntualidad, manipulación "
                    "de alimentos y trato al cliente, más indicadores ajustados por zona y meteorología; comentarios mensuales de jefes de "
                    "equipo (uno por cada 40 repartidores, que además es un escalón de carrera); la fórmula compartida con los representantes "
                    "de los trabajadores.</li>"
                    "<li><b>Retribución</b>: el salario del convenio, un variable por pedido a partir de un umbral, una prima trimestral de "
                    "seguridad y calidad, y la elección de turnos por antigüedad y evaluación, no por velocidad.</li></ul>"
                    "<p class=\"reco\">Sustituir la clasificación por una evaluación transparente que premie el reparto seguro y fiable: es lo "
                    "que piden la ley, el sindicato y el propio propósito de Recadia.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
             stem="A partir de la situación descrita en el caso y de todos los conocimientos adquiridos en el curso: <b>8.1</b> Eres Pablo "
                  "Ferrándiz. ¿Cuál es tu recomendación estratégica al consejo del 20 de diciembre de 2026? Haz una propuesta cualitativa y "
                  "cuantitativa del plan 2027–2029, que incluya el modelo de repartidores y el camino al equilibrio operativo en 2028 (80%). "
                  "<b>8.2</b> Identifica los tres riesgos principales de tu plan y los indicadores que el consejo debería seguir cada "
                  "trimestre, con sus metas (20%).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase; el diagnóstico que la sostiene; el plan en cuatro ejes; los números "
                    "hasta 2028 con sus supuestos; después los riesgos y un cuadro de mando.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Reenfocar Recadia como la <b>plataforma justa y local de los restaurantes "
                    "independientes</b>: repartidores contratados donde el reparto es la promesa (grandes ciudades y supermercado), solo "
                    "intermediación en las ciudades más pequeñas después de una prueba, un negocio de supermercado más pequeño y el coste por pedido como "
                    "medida de cada decisión.</p>"
                    "<p><b>Diagnóstico</b>: un sector maduro y poco atractivo; Recadia atrapada en medio; una vaca lechera flaca, un perro y "
                    "un dilema que quema 5,4 M€; un modelo de repartidores ilegal y contrario a su propósito.</p><ol>"
                    "<li><b>Posicionamiento</b>: diferenciación enfocada. En las grandes ciudades, competir por los restaurantes independientes "
                    "y por la calidad (plazo y valoración), no por cuota; en las ciudades más pequeñas, defender el liderazgo.</li>"
                    "<li><b>Repartidores</b>: opción C, por fases. Contratar a los 1.580 repartidores de flota de las grandes ciudades y del "
                    "supermercado ciudad a ciudad en 2027; probar la intermediación en tres ciudades pequeñas (pregunta 4) antes de "
                    "extenderla; ningún contrato nuevo con flotas.</li>"
                    "<li><b>Cartera</b>: el supermercado reducido a las 28 dark stores que cubren sus costes (se cierran 12); ordeñar las "
                    "ciudades más pequeñas.</li>"
                    "<li><b>Personas y grupos de interés</b>: un acuerdo con el sindicato antes de la huelga (calendario de contratación, "
                    "comisión del algoritmo, fin de la clasificación en marzo); negociar los 30,6 M€ con la Inspección; seis meses de "
                    "transición para las flotas; marketing y datos para los restaurantes en exclusiva, con la comisión en el 28 %.</li></ol>"
                    "<h4>Los números hasta 2028</h4><p>Supuestos: los pedidos de las grandes ciudades crecen un 6 % al año; los repartidores "
                    "contratados llegan a 2,5 pedidos a la hora con agrupación de pedidos y bicicletas eléctricas; la tarifa de envío sube "
                    "0,40 €; el supermercado mantiene 1,20 millones de pedidos; opción C en todas las ciudades pequeñas desde 2028; 1,0 M€ más "
                    "al año para jefes de equipo y RR. HH.</p>" + WORK(
                        STEP("Grandes ciudades", "Pedidos y contribución por pedido en 2028.",
                             calc=["Pedidos: 6,60 × 1,06 × 1,06 = 7,42 millones",
                                   "Reparto por pedido: 15,80 / 2,5 = 6,32 €",
                                   "Por pedido: 24 × 28% + 2,60 − 6,32 − 1,10 = 1,90 €",
                                   "Contribución: 7,42 × 1,90 = 14,10 M€"]),
                        STEP("Supermercado y ciudades más pequeñas", "El mismo coste de reparto; intermediación como en la pregunta 6.",
                             calc=["Supermercado: 1,20 × (8,90 + 0,40 − 6,32 − 1,10) = 2,26 M€",
                                   "Ciudades más pequeñas: 3,14 M€"]),
                        STEP("Costes fijos y resultado", "Doce dark stores cerradas y más gasto en personas.",
                             calc=["Ahorro en dark stores: 6,50 × 12 / 40 = 1,95 M€",
                                   "Costes fijos: 20,00 − 1,95 + 1,00 = 19,05 M€",
                                   "Resultado: 14,10 + 2,26 + 3,14 − 19,05 = 0,45 M€"],
                             r="Equilibrio operativo en 2028 con un margen de 0,45 M€: alcanzable, pero justo.")) +
                    "<p>Los costes únicos (2,5 M€ y lo que se pacte sobre los 30,6 M€) salen de los 24 M€ de caja. "
                    "Sensibilidad: con 2,4 pedidos a la hora el coste de reparto sube 0,26 € por pedido sobre 8,62 millones de pedidos, unos "
                    "2,3 M€, y el plan acaba con una pérdida de unos 1,8 M€. La productividad es la clave del plan.</p>"
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>La productividad no llega a 2,5</b>: parar la conversión en ciudades nuevas hasta que llegue.</li>"
                    "<li><b>La intermediación pierde más del 30 % de los pedidos</b>: mantener un grupo de repartidores compartidos (regla de "
                    "decisión de la pregunta 4).</li>"
                    "<li><b>La subida de la tarifa espanta clientes</b>: revisar el precio cada trimestre frente a los pedidos por cliente.</li></ul>" + T([
                        ["Financiera", "Contribución por pedido", "De 0,90 € a 1,90 € en 2028; equilibrio operativo en 2028"],
                        ["Clientes", "Valoración de la aplicación y plazo de entrega", "De 4,1 a 4,4; de 34 a 30 minutos"],
                        ["Procesos", "Pedidos por hora de repartidor; entregas tardías", "De 2,3 a 2,5; por debajo del 6 %"],
                        ["Aprendizaje y personas", "Rotación mensual; accidentes por cada 100 repartidores", "Por debajo del 4,5 %; por debajo de 4,0"],
                    ], ["Perspectiva", "Indicador", "Meta"]) +
                    "<p class=\"reco\">Si la contribución por pedido y la productividad van bien, el propósito y el equilibrio son el mismo "
                    "plan.</p>"),
    ],
)

CASES = [N08]
