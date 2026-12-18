"""Caso nuevo tipo examen qz-n09 (kind="new"): Orvalia Hotels, una cadena de hoteles de playa que estudia comprar una cadena urbana.

Escrito para esta página con el formato del caso de clase (Termoibérica); las preguntas siguen el examen final del curso pasado (Veritas).
Todas las empresas, personas y cifras son ficticias. Cada número de una respuesta modelo se deriva del caso y de sus anexos.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N09 = dict(
    id="qz-n09", kind="new", order=9,
    title="Orvalia Hotels: de la playa a la ciudad",
    toc="Orvalia Hotels",
    top=[7, 3, 4, 6, 8, 10],
    meta="Todo el curso a partir de una adquisición, 10 puntos, 3 horas",
    card=dict(sector="Hoteles", type="Adquisición y crecimiento corporativo",
              brief="Una cadena familiar de hoteles de playa de Alicante, medio vacía cada invierno, estudia comprar una cadena urbana de 19 hoteles que un fondo vende por 530 millones de euros.",
              ask="¿Debe Orvalia comprar Plazuela, a qué precio y cómo integrarla, o debe entrar en la ciudad de otra forma?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Orvalia Hotels, caso docente ficticio",
             title="Orvalia Hotels: de la playa a la ciudad", sub="Caso sobre crecimiento corporativo, adquisiciones e integración"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Orvalia Hotels: de una pensión a 28 resorts</h4>",
        "<p>Orvalia Hotels S.A. gestiona hoteles vacacionales de playa para familias y parejas desde su sede de Alicante. La fundó en 1979 "
        "Tomás Orts, un camarero que convirtió la pensión de doce habitaciones de sus padres en Benidorm en un hotel y después, con los "
        "contratos de los grandes turoperadores europeos de los años ochenta, en una cadena. En 2026 Orvalia explotaba 28 resorts de cuatro y "
        "cinco estrellas con 9.800 habitaciones: 19 en la península, en la Costa Blanca y la Costa del Sol (6.700 habitaciones), y 9 en "
        "Canarias (3.100 habitaciones). Facturó 410 millones de euros, con un EBITDA de 98 millones y una deuda neta de 180 millones. Desde "
        "2015 la preside con funciones ejecutivas el hijo del fundador, Jaume Orts, economista que pasó seis años en un grupo hotelero "
        "internacional de Palma. La directora financiera, Nuria Sempere, llegó en 2019 desde una firma de auditoría. La familia controla toda "
        "la empresa a través de un holding; en el consejo se sientan tres miembros de la familia Orts y dos consejeros independientes.</p>",
        "<p>La ventaja de Orvalia siempre ha descansado en tres cosas. La primera, sus ubicaciones: 24 de los 28 hoteles son en propiedad, casi "
        "todos en primera línea de playa, comprados cuando el suelo de la costa aún era barato. La segunda, una fórmula de todo incluido que "
        "funciona como un reloj para las familias, con miniclubs, equipos de animación y bufés, y una plantilla que se queda: la antigüedad "
        "media es de once años. La tercera, su club de fidelización, Orvalia Club, con 1,2 millones de socios; el 38 % de los clientes repite "
        "y el 40 % de los socios vive en Madrid, Barcelona o Valencia. Los precios están en la zona media del mercado, con una tarifa media "
        "diaria de 132 euros, y las opiniones de los clientes dan una nota media de 8,7 sobre 10.</p>",
        "<p>Los hoteles de Canarias, comprados entre 2004 y 2012, son el éxito discreto del grupo. Están al 84 % de ocupación todo el año, con "
        "clientes británicos, alemanes y nórdicos en invierno y familias españolas en verano, y tienen el margen más alto del grupo. Pero en "
        "las islas Orvalia es un jugador pequeño, muy por detrás de las cadenas locales que tienen los mejores solares, y cada hotel nuevo "
        "allí supone una larga batalla por la licencia.</p>",
        "<p>Las habitaciones se venden por tres canales. Los turoperadores compran el 35 % de las pernoctaciones con un año de antelación, en "
        "cupos de habitaciones a precios fijos por temporada y con un descuento de alrededor del 25 % sobre la tarifa publicada. Las agencias "
        "de viajes online venden el 40 %, con una comisión del 18 % por reserva. El 25 % restante se vende de forma directa por la web, el "
        "centro de llamadas y el Club, con un coste de alrededor del 7 % de los ingresos por habitaciones en marketing, comisiones de pago y "
        "puntos de fidelización. Los precios se fijan una vez al año, en octubre, para cada temporada. El sistema de gestión hotelera se "
        "instaló en 2009 y funciona en servidores propios en Alicante; la aplicación, lanzada en 2021, tiene 210.000 descargas.</p>",
        "<h4>2. Un negocio atado al calendario</h4>",
        "<p>El problema de Orvalia es el calendario. En la península sus hoteles están al 92 % en julio y agosto, pero solo al 48 % entre "
        "noviembre y febrero, y nueve de ellos cierran tres meses cada invierno. Unos 1.200 empleados fijos discontinuos se van a casa cada "
        "noviembre; en 2026 el 22 % no volvió en primavera, y encontrar cocineros y camareros para Semana Santa es cada año más difícil. Solo "
        "los hoteles canarios trabajan todo el año, gracias al cliente de invierno del norte de Europa. En 2025 Jaume Orts fijó un objetivo "
        "para 2030: que la mitad del EBITDA del grupo se ganara fuera de julio y agosto. En 2026 la cifra fue del 31 %.</p>",
        "<p><b>La costa está llena.</b> Quedan pocos solares en primera línea y dos gobiernos autonómicos han congelado las nuevas plazas "
        "turísticas en el litoral. Varios ayuntamientos han subido la tasa turística, y vecinos de Málaga y de Canarias se han manifestado "
        "contra el turismo masivo y su efecto sobre la vivienda. La sequía de 2024 trajo restricciones de agua en la Costa del Sol: un resort "
        "de Orvalia consume 420 litros por pernoctación, frente a unos 280 en un hotel urbano. Los veranos son más calurosos, y cada vez más "
        "familias reservan junio y septiembre en lugar de agosto.</p>",
        "<p><b>Los intermediarios.</b> Dos turoperadores concentran el 70 % del negocio con turoperadores y negocian cada año con más dureza. "
        "Las dos grandes agencias de viajes online han subido sus tarifas por visibilidad y son dueñas de la relación con el cliente que "
        "reserva a través de ellas. Orvalia solo conoce el nombre de uno de cada cuatro clientes antes de su llegada.</p>",
        "<p><b>Un intento fallido.</b> En 2019 Orvalia alquiló un hotel boutique de 90 habitaciones en el centro de Valencia. Se gestionó desde "
        "Alicante como un resort: precios fijos por temporada, sin equipo de ventas a empresas y con el mismo bufé. Perdió dinero tres años y "
        "cerró en 2022. La lección, en palabras de un directivo, fue que un hotel urbano no es un resort pequeño.</p>",
        "<p><b>El dinero.</b> Orvalia genera unos 70 millones de euros de caja al año después de impuestos. Unos 25 millones se van en "
        "mantenimiento, para conservar los resorts en cuatro y cinco estrellas, y unos 20 millones en dividendos para el holding familiar, del "
        "que viven varios miembros de la familia. Una deuda neta de 1,8 veces el EBITDA es la más baja en una década, y los bancos han dicho "
        "que financiarían una adquisición grande, dentro de su covenant.</p>",
        "<h4>3. Plazuela en venta: tres formas de entrar en la ciudad</h4>",
        "<p>En septiembre de 2026 Altamar Capital, un fondo de capital riesgo, puso en venta Plazuela Urban Hotels, siete años después de "
        "comprarla. Plazuela tiene 19 hoteles de cuatro estrellas con 3.100 habitaciones en Madrid, Barcelona, Valencia, Sevilla, Málaga, "
        "Bilbao, Lisboa y Oporto: 5 en propiedad, 11 en alquiler y 3 gestionados para sus propietarios mediante contratos de gestión. En 2026 "
        "facturó 165 millones de euros con un EBITDA de 38 millones. Los viajeros de negocios son el 45 % de sus pernoctaciones, los turistas de "
        "escapada urbana el 40 % y las reuniones, incentivos, congresos y eventos el 15 %. La ocupación es del 81 % a lo largo del año, con "
        "picos en primavera y otoño y un valle en agosto, justo cuando Orvalia está llena. Su consejero delegado, Andrés Villalba, viene del "
        "revenue management; un equipo de doce analistas cambia los precios cientos de veces al día con un algoritmo alimentado por el sistema "
        "de gestión en la nube instalado en 2022. Su marca de estilo de vida funciona con los clientes menores de 40 años, que son el 52 %, y "
        "vende el 40 % de sus habitaciones de forma directa, sobre todo por su aplicación. El fondo pide 530 millones de euros por la empresa, "
        "libre de deuda. Una cadena de resorts mallorquina, Grupo Lunamar, también puja.</p>",
        "<p>Plazuela nació en Madrid en 2008, cuando una familia inmobiliaria convirtió tres de sus edificios en hoteles. Altamar la compró en "
        "2019 con 12 hoteles, renegoció los alquileres durante la pandemia, abrió o incorporó otros siete, instaló el sistema en la nube y "
        "fichó a Villalba. El plazo del fondo vence en 2027, así que tiene que vender este año, y ha dejado claro que se quedará con el precio "
        "más alto.</p>",
        "<p><b>Dos formas de vender una habitación.</b> Un resort vende con meses de antelación, un tercio a turoperadores, a precios fijados "
        "en octubre. Un hotel urbano vende a última hora, desde un móvil, a un precio que cambia a lo largo del día; Plazuela vende solo el "
        "5 % a turoperadores.</p>",
        "<p><b>Dos organizaciones.</b> Orvalia se dirige desde Alicante: un comité familiar aprueba precios, menús y toda inversión de más de "
        "200.000 euros, y los directores de hotel son directivos veteranos con sueldo fijo. Plazuela tiene una sede de 60 personas en Madrid y "
        "da a sus directores de hotel una amplia autonomía, con el 30 % de su retribución ligado al beneficio operativo bruto de cada hotel. "
        "La rotación de la plantilla de Plazuela es del 24 % anual frente al 9 % de Orvalia, y la edad media de sus empleados es de 31 años "
        "frente a 42. Villalba y 14 directores de hotel cobrarán un bonus de permanencia si siguen 18 meses después de la venta.</p>",
        "<p><b>Los alquileres.</b> Seis de los once contratos de alquiler de Plazuela incluyen una cláusula de cambio de control: el "
        "propietario debe consentir al nuevo dueño. Las rentas de esos seis hoteles están por debajo de los precios actuales de mercado.</p>",
        "<p>Antes de la subasta, la directora de estrategia de Orvalia, Clara Beneyto, valoró dos alternativas a la compra. La primera es una "
        "alianza comercial con Hoteles Ciudadela, una cadena urbana de 25 hoteles: los socios del Club ganarían y gastarían puntos en los "
        "hoteles de ambas y las dos venderían juntas eventos y viajes de incentivo; Ciudadela, con sede en Barcelona, no tiene programa de "
        "fidelización propio y está dispuesta a firmar. La segunda es crecer de forma orgánica con una marca nueva, Orvalia City: seis hoteles "
        "en alquiler en Madrid, Barcelona, Valencia, Sevilla, Málaga y Lisboa, abiertos de uno en uno o de dos en dos entre 2028 y 2031.</p>",
        T([
            ["Capital necesario (M€)", "530 de precio + 20 de integración", "casi 0", "60 (acondicionar 6 hoteles alquilados)"],
            ["EBITDA añadido a pleno rendimiento (M€)", "38 + 16 de sinergias", "3,0, menos 0,5 al año de coste de gestión", "12,0 (6 hoteles × 2,0)"],
            ["Plazo hasta el pleno efecto", "2 años", "1 año", "2032"],
            ["Compromisos de alquiler", "11 contratos vigentes, 31 M€ de renta al año", "ninguno", "6 contratos nuevos, 14 M€ al año durante 15 años"],
            ["Control", "Total", "Bajo (un contrato)", "Total"],
            ["Reversibilidad", "Baja", "Alta", "Media"],
            ["Riesgo principal", "Pagar de más, integración, deuda", "Dependencia del socio, ganancias pequeñas", "Sin experiencia urbana, lentitud, rentas"],
        ], ["", "Comprar Plazuela", "Alianza con Ciudadela", "Orgánico: Orvalia City"]),
        "<h4>4. La decisión</h4>",
        "<p>Las ofertas vinculantes vencen el 31 de enero de 2027 y el consejo se reúne el 20 de enero. Las posiciones están claras. Jaume Orts "
        "quiere la operación: las ciudades se llenan en invierno, cuando sus resorts están vacíos, y una cadena como Plazuela no volverá a "
        "venderse en esta década. Nuria Sempere apoya la lógica pero no el precio, y recuerda que los préstamos bancarios llevan un covenant: "
        "la deuda neta no puede superar cuatro veces el EBITDA. Remedios Orts, hija del fundador, habla en nombre de dos familiares que temen "
        "la deuda y prefieren abrir Orvalia City paso a paso. Un consejero independiente pregunta qué sabe Orvalia de gestionar hoteles urbanos "
        "que no sepa el fondo, y recuerda Valencia. Andrés Villalba ha hecho saber que solo se quedará si Plazuela conserva su marca, sus "
        "sistemas y su equipo. Clara Beneyto añade una última advertencia: gane quien gane, el otro pujador seguirá siendo un competidor, y "
        "perder la subasta no puede dejar a Orvalia sin un plan para el invierno.</p>",
        "<p>El consejo ha pedido a Nuria Sempere que presente una propuesta en cuatro partes:</p>",
        "<ol><li>Un diagnóstico: ¿necesita Orvalia crecer más allá de la costa, y es la ciudad el lugar adecuado, comparada con sus otros "
        "negocios?</li>"
        "<li>La vía y el precio: adquisición, alianza o crecimiento orgánico; si Orvalia puja, el precio máximo y cómo financiarlo dentro del "
        "covenant.</li>"
        "<li>Un plan de integración: qué integrar y qué preservar, quién lo lidera y cómo retener a las personas que hacen valiosa a "
        "Plazuela.</li>"
        "<li>Un plan estratégico para 2027–2030 con cifras, y los indicadores que el consejo debe seguir cada trimestre.</li></ol>",
        "<p>Nuria sabe que el hotel de Valencia le costó a Orvalia 6 millones de euros. Una adquisición fallida costaría casi cien veces más, "
        "y perder Plazuela frente a Grupo Lunamar dejaría a la familia con el mismo problema de invierno y un rival más fuerte.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Orvalia y Plazuela en 2026", html=T([
            ["Hoteles", "28", "19"],
            ["Habitaciones", "9.800", "3.100"],
            ["Pernoctaciones vendidas (miles)", "2.540", "917"],
            ["Ingresos (M€)", "410", "165"],
            ["de los que ingresos por habitaciones (M€)", "335", "136"],
            ["EBITDA (M€)", "98", "38"],
            ["Inversión de mantenimiento (M€ al año)", "25", "6"],
            ["Ocupación a lo largo del año", "71 %", "81 %"],
            ["Ocupación de noviembre a febrero (Orvalia: península)", "48 %", "79 %"],
            ["Ocupación en julio y agosto", "92 %", "66 %"],
            ["Tarifa media diaria (€)", "132", "148"],
            ["Pernoctaciones por canal: turoperadores, agencias online, directo", "35 %, 40 %, 25 %", "5 %, 55 %, 40 %"],
            ["Clientes menores de 40 años", "24 %", "52 %"],
            ["Hoteles en propiedad, en alquiler, gestionados", "24, 4, 0", "5, 11, 3"],
            ["Empleados (Orvalia: pico de verano)", "4.600", "1.750"],
            ["Rotación anual de la plantilla", "9 %", "24 %"],
            ["Deuda neta (M€)", "180", "se vende libre de deuda"],
        ], ["", "Orvalia Hotels", "Plazuela Urban Hotels"], num=(1, 2)) +
            "<p>Los negocios de Orvalia y sus mercados (crecimiento anual previsto del mercado, 2027–2030; se espera que el mercado hotelero "
            "de España y Portugal crezca un 4 % al año).</p>" + T([
                ["Ingresos 2026 (M€)", "280", "130", "165"],
                ["EBITDA 2026 (M€)", "62", "36", "38"],
                ["Inversión de mantenimiento (M€ al año)", "15", "10", "6"],
                ["Crecimiento anual del mercado", "2 %", "6 %", "7 %"],
                ["Cuota de mercado del negocio", "11 %", "4 %", "5 %"],
                ["Cuota de mercado del mayor rival", "8 %", "10 %", "9 %"],
            ], ["", "Resorts de la península", "Resorts de Canarias", "Plazuela (urbano)"], num=(1, 2, 3))),
        dict(title="Anexo 2. La operación: precio, sinergias y financiación (estimaciones de los asesores, diciembre de 2026)", html=T([
            ["Precio pedido, valor de empresa libre de deuda (M€)", "530"],
            ["Valor de Plazuela por sí sola, descuento de flujos de caja (M€)", "430"],
            ["Operaciones recientes de hoteles urbanos en España y Portugal, VE/EBITDA", "de 11,0x a 12,5x"],
            ["Sinergias de costes a pleno rendimiento, EBITDA (M€): compras 4,0, servicios centrales 3,5, comisiones ahorradas a agencias online 2,5", "10,0"],
            ["Sinergias de ingresos a pleno rendimiento, EBITDA (M€): estancias urbanas del Club 2,5, eventos de invierno en resorts 2,0, viajes de incentivo 1,5", "6,0"],
            ["Tipo impositivo sobre las sinergias", "25 %"],
            ["Calendario", "Año 1: 50 % de las sinergias de costes y ninguna de ingresos; 100 % de ambas desde el año 2"],
            ["Costes únicos de integración después de impuestos, pagados con caja de Orvalia al cierre (M€)", "20"],
            ["Tasa de descuento", "10 %"],
            ["Financiación propuesta (M€)", "350 de deuda bancaria nueva + 180 de capital del holding familiar"],
            ["Covenant bancario", "deuda neta ≤ 4,0 × EBITDA"],
        ], ["Concepto", "Valor"]) +
            "<p>Los asesores valoran las sinergias como una renta perpetua sin crecimiento: importe anual después de impuestos dividido entre "
            "la tasa de descuento.</p>"),
        dict(title="Anexo 3. Voces de la organización (diciembre de 2026)", html=T([
            ["Jaume Orts, presidente ejecutivo", "Cada invierno cerramos nueve hoteles y mandamos a casa a 1.200 personas. Las ciudades se llenan en "
             "invierno. Si Lunamar compra Plazuela, nos pasaremos diez años lamentándolo."],
            ["Nuria Sempere, directora financiera", "A 530 le pagamos hoy al fondo unas sinergias que todavía no hemos conseguido. Y a cuatro veces "
             "el EBITDA, un mal verano rompe el covenant."],
            ["Andrés Villalba, consejero delegado de Plazuela", "Nuestros clientes reservan el martes para el jueves. Un resort vende con un año "
             "de antelación a un turoperador. Si los precios los fija Alicante, me voy, y mi equipo también."],
            ["Responsable de Orvalia Club", "El cuarenta por ciento de nuestros socios vive en las ciudades donde está Plazuela, y entre octubre y "
             "mayo no les ofrecemos nada."],
            ["Revenue manager de Plazuela", "Cambiamos los precios cientos de veces al día. Si nos pasan al sistema de 2009 de los resorts, la "
             "mitad de mi equipo se irá en un mes."],
            ["Propietario de seis hoteles de Plazuela", "Un cambio de dueño necesita mi firma. Mis rentas están por debajo del mercado. Ya "
             "hablaremos."],
            ["Director de un resort de Orvalia en Benidorm", "Mi gente quiere trabajar en invierno. Si hay eventos en nuestros hoteles en enero, "
             "puedo mantenerla todo el año."],
            ["Consejero independiente", "¿Qué sabemos nosotros de gestionar hoteles urbanos que no sepa el fondo? Ya lo intentamos una vez, en "
             "Valencia."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="PESTEL y cinco fuerzas del sector hotelero",
             stem="Teniendo en cuenta el entorno en el que opera Orvalia Hotels, en el año 2027: <b>1.1</b> Identifica el modelo más adecuado "
                  "de los vistos en el curso para analizar el macroentorno del negocio de resorts de Orvalia, explícalo y aplícalo (35%). "
                  "<b>1.2</b> Analiza la situación competitiva del sector de hoteles urbanos en España y Portugal con el modelo más adecuado, "
                  "concluyendo sobre su atractivo para una empresa como Orvalia (40%). <b>1.3</b> Comparando ambos análisis, ¿justifica el "
                  "entorno que Orvalia busque crecer más allá de la costa? (25%).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 35/40/25: una tabla PESTEL del negocio de resorts con el efecto de cada "
                    "factor; las cinco fuerzas de Porter de los hoteles urbanos con una conclusión; una comparación breve que responde a la "
                    "pregunta.</p>"
                    "<h4>1.1 PESTEL del negocio de resorts</h4><p>El PESTEL recorre los seis grupos de factores del macroentorno (políticos, "
                    "económicos, sociales, tecnológicos, ecológicos y legales) que la empresa no controla pero a los que debe adaptarse. La "
                    "clave es quedarse solo con los factores que cambian el beneficio de Orvalia y decir en qué dirección.</p>" + T([
                        ["Político", "Dos comunidades congelan las plazas turísticas nuevas; los ayuntamientos suben la tasa turística; protestas contra el turismo masivo.",
                         "Amenaza: no hay sitio para crecer en la costa y sube el coste por cliente"],
                        ["Económico", "Demanda turística fuerte, pero turoperadores y agencias online aprietan el margen (25% de descuento, 18% de comisión).",
                         "Amenaza para el margen"],
                        ["Social", "Las familias pasan de agosto a junio y septiembre; los viajeros jóvenes reservan desde el móvil a última hora.",
                         "Oportunidad (temporadas intermedias) y amenaza (solo el 24% de clientes menores de 40)"],
                        ["Tecnológico", "Reserva móvil, precios dinámicos, sistemas en la nube; Orvalia usa un sistema de 2009 y conoce a uno de cada cuatro clientes.",
                         "Amenaza si no invierte"],
                        ["Ecológico", "Sequía y restricciones de agua (420 litros por pernoctación), veranos más calurosos.",
                         "Amenaza para el modelo de verano, coste de adaptación"],
                        ["Legal", "Contratos fijos discontinuos; moratorias de plazas turísticas; normas sobre vivienda turística.",
                         "Neutral o amenaza: la plantilla se va a casa cada invierno"],
                    ], ["Factor", "Evidencia en 2027", "Efecto en Orvalia"]) +
                    "<p class=\"reco\">El macroentorno se vuelve contra el crecimiento en la costa: la regulación bloquea plazas nuevas, el "
                    "clima y el agua añaden costes y la demanda se desplaza a los bordes del verano. Favorece a un negocio que gane dinero fuera "
                    "de julio y agosto.</p>"
                    "<h4>1.2 Cinco fuerzas de los hoteles urbanos en España y Portugal</h4><p>Las cinco fuerzas explican la rentabilidad a "
                    "largo plazo que permite un sector; cuanto más fuertes, menos beneficio queda.</p><ul>"
                    "<li><b>Rivalidad: media a alta.</b> Muchas cadenas e independientes en cada ciudad; pero la demanda crece un 7% al año "
                    "(anexo 1) y la ocupación es alta (81% en Plazuela), lo que suaviza las guerras de precios.</li>"
                    "<li><b>Amenaza de entrada: media.</b> Los solares céntricos son escasos y caros, y gestionar un hotel urbano exige "
                    "revenue management y ventas a empresas (el fracaso de Orvalia en Valencia). El alquiler rebaja la barrera de capital.</li>"
                    "<li><b>Sustitutivos: media.</b> Los pisos turísticos para escapadas, cada vez más limitados por las ciudades; las "
                    "videollamadas para algunos viajes de negocios.</li>"
                    "<li><b>Poder de los clientes: medio.</b> Las empresas negocian tarifas corporativas y eventos; el cliente particular "
                    "compara precios en el móvil, pero reserva tarde y paga la tarifa del día.</li>"
                    "<li><b>Poder de los proveedores: alto en dos puntos.</b> Las agencias online venden el 55% de las pernoctaciones de "
                    "Plazuela al 18%, y los propietarios tienen los alquileres (seis con cláusula de cambio de control).</li></ul>"
                    "<p class=\"reco\">Conclusión: un sector <b>atractivo</b> para quien tenga las capacidades adecuadas: crece más que los "
                    "resorts, se llena todo el año y está menos expuesto a la congelación de plazas. Parte de su beneficio se lo quedan las "
                    "agencias online y los propietarios, así que el ganador necesita canal directo y buenos alquileres.</p>"
                    "<h4>1.3 ¿Justifica el entorno salir de la costa?</h4><ul>"
                    "<li><b>Empuje</b>: plazas congeladas, agua, calor y tasas turísticas limitan el crecimiento del negocio principal; el "
                    "mercado de la península crece un 2%.</li>"
                    "<li><b>Atracción</b>: los hoteles urbanos crecen un 7% al año y tienen su pico cuando los resorts están vacíos (79% de "
                    "ocupación en invierno frente al 48%).</li>"
                    "<li><b>Cautela</b>: que un sector sea atractivo no convierte a Orvalia en un buen dueño; las fuerzas premian capacidades "
                    "que no tiene.</li></ul>"
                    "<p class=\"reco\">Sí: el entorno justifica mirar más allá de la costa, y la ciudad es el destino lógico. No justifica "
                    "cualquier precio ni cualquier vía: Orvalia debe entrar de una forma que traiga consigo las capacidades urbanas.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="Estrategia competitiva genérica y VRIO de las dos cadenas",
             stem="Teniendo en cuenta cómo compite cada cadena en su mercado: <b>2.1</b> Identifica la estrategia competitiva genérica de "
                  "Orvalia y la de Plazuela y apoya cada una con evidencias del caso (30%). <b>2.2</b> Con el modelo más adecuado de los vistos "
                  "en el curso, analiza qué recursos y capacidades aportaría cada cadena al grupo y cuáles dan una ventaja competitiva "
                  "sostenible (45%). <b>2.3</b> ¿Son compatibles las dos ventajas dentro de un mismo grupo, o hay riesgo de quedarse atrapado "
                  "en el medio? (25%).",
             answer="<h4>Estructura</h4><p>La estrategia genérica de cada cadena con evidencias; una tabla VRIO con los recursos de ambas y "
                    "dos cifras que miden su rendimiento; una conclusión sobre si encajan.</p>"
                    "<h4>2.1 Estrategias genéricas</h4><p>Las estrategias genéricas de Porter combinan la fuente de la ventaja (coste o "
                    "diferenciación) con el ámbito (amplio o un segmento).</p><ul>"
                    "<li><b>Orvalia: diferenciación enfocada en familias y parejas de vacaciones</b>, a precio medio (132 €): ubicaciones en "
                    "primera línea, una fórmula de todo incluido fiable, miniclubs, una nota de 8,7 y un club con 1,2 millones de socios. En el "
                    "reloj de Bowman, cerca de la ruta híbrida: buena relación calidad precio, con la disciplina de costes de una cadena que se "
                    "llena en verano.</li>"
                    "<li><b>Plazuela: diferenciación enfocada en el viajero urbano</b>, de negocios y de escapada: una marca de estilo de vida "
                    "para menores de 40 (52% de los clientes), ubicaciones céntricas, aplicación propia y precios dinámicos (148 €). La ruta de "
                    "diferenciación de Bowman.</li></ul>"
                    "<p class=\"reco\">Las dos se diferencian en un segmento, pero en segmentos distintos y con armas distintas: Orvalia por "
                    "ubicación y servicio, Plazuela por marca, datos y gestión del precio.</p>"
                    "<h4>2.2 VRIO de los recursos que aporta cada cadena</h4><p>El VRIO pregunta de cada recurso si es valioso, raro, difícil "
                    "de imitar y si la organización lo aprovecha; solo un sí en los cuatro da una ventaja sostenida.</p>" + WORK(
                        STEP("Ingreso por habitación disponible (RevPAR)", "Tarifa media diaria por ocupación del año (anexo 1): lo que gana "
                             "cada habitación en un día medio, se venda o no.",
                             f="RevPAR = tarifa media diaria × ocupación",
                             calc=["Orvalia: 132 × 71% = 93,7 €", "Plazuela: 148 × 81% = 119,9 €"],
                             r="Cada habitación de Plazuela gana al día un 28% más que una de Orvalia."),
                        STEP("EBITDA por habitación", "EBITDA entre el número de habitaciones, en miles de euros.",
                             calc=["Orvalia: 98.000 / 9.800 = 10,0 k€", "Plazuela: 38.000 / 3.100 = 12,3 k€"],
                             r="Plazuela saca más beneficio de cada habitación, aunque alquila la mayoría de sus hoteles.")) + T([
                        ["Hoteles propios en primera línea (Orvalia)", "Sí", "Sí", "Sí (no quedan solares)", "Sí", "Sostenida"],
                        ["Operación de todo incluido, plantilla fiel (Orvalia)", "Sí", "En parte", "En parte", "Sí", "Temporal"],
                        ["Orvalia Club, 1,2 millones de socios", "Sí", "Sí", "En parte", "No (nada que ofrecer en invierno)", "Sin aprovechar"],
                        ["Revenue management y sistemas en la nube (Plazuela)", "Sí", "Sí", "Sí (equipo y datos)", "Sí", "Sostenida mientras siga el equipo"],
                        ["Marca de estilo de vida y aplicación, 40% directo (Plazuela)", "Sí", "Sí", "En parte", "Sí", "Temporal"],
                        ["Alquileres céntricos por debajo de mercado (Plazuela)", "Sí", "Sí", "Sí", "Sí, si los propietarios consienten", "Sostenida, en riesgo"],
                    ], ["Recurso", "V", "R", "I", "O", "Ventaja"]) +
                    "<p class=\"reco\">La ventaja duradera de Orvalia es su suelo; la de Plazuela, sus personas y sus datos. La segunda se va "
                    "de la empresa si se va el equipo, y eso convierte la retención en parte del precio.</p>"
                    "<h4>2.3 ¿Compatibles o atrapados en el medio?</h4><ul>"
                    "<li><b>Compatibles</b> si cada negocio mantiene su estrategia y el grupo comparte solo lo que no la diluye: el Club, las "
                    "compras, los servicios centrales y la venta de eventos.</li>"
                    "<li><b>Atrapados en el medio</b> si Orvalia impone un solo modelo: los precios de resort en los hoteles urbanos (el error "
                    "de Valencia) o una marca de estilo de vida en resorts familiares. El grupo no sería ni el mejor resort familiar ni el mejor "
                    "hotel urbano.</li></ul>"
                    "<p class=\"reco\">Las ventajas son compatibles como una cartera de dos negocios enfocados, no como una sola cadena "
                    "fusionada. Eso marca la integración: preservar Plazuela y conectar a los clientes.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida de la industria",
             stem="El consejo de Orvalia quiere ver el grupo como una cartera de negocios antes de decidir. Con los datos del anexo 1: "
                  "<b>3.1</b> Explica el propósito de la matriz BCG de crecimiento y cuota de mercado, qué miden sus ejes y sus cuatro "
                  "cuadrantes (25%). <b>3.2</b> Sitúa en la matriz los resorts de la península, los de Canarias y Plazuela, y explica qué "
                  "implica cada posición para la caja del grupo (45%). <b>3.3</b> ¿En qué fase del ciclo de vida de la industria están los "
                  "resorts de playa y los hoteles urbanos, y cómo se relaciona con tu respuesta a la 3.2? (30%).",
             answer="<h4>Estructura</h4><p>La teoría de la matriz; después los tres negocios situados con su cuota relativa y el crecimiento "
                    "de su mercado y la caja que genera cada uno; por último, el ciclo de vida como comprobación de la ubicación.</p>"
                    "<h4>3.1 La matriz BCG</h4><ul>"
                    "<li><b>Propósito</b>: decidir dónde pone el dinero un grupo entre sus negocios, equilibrando los que generan caja con los "
                    "que la necesitan.</li>"
                    "<li><b>Ejes</b>: en vertical, el crecimiento anual del mercado; en horizontal, la cuota de mercado relativa (cuota propia "
                    "entre la del mayor rival), con el corte en 1. El corte clásico de crecimiento es el 10%; en un sector maduro se fija en la "
                    "media del sector, aquí el 4% previsto para la hotelería de España y Portugal.</li>"
                    "<li><b>Cuadrantes</b>: <b>estrellas</b> (crecimiento alto, cuota alta: invertir), <b>vacas lecheras</b> (crecimiento bajo, "
                    "cuota alta: recoger caja), <b>dilemas</b> (crecimiento alto, cuota baja: invertir de forma selectiva o salir), "
                    "<b>perros</b> (crecimiento bajo, cuota baja: mantener o desinvertir).</li></ul>"
                    "<h4>3.2 Los tres negocios</h4>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota propia entre la cuota del mayor rival (anexo 1).",
                             f="cuota relativa = cuota propia ÷ cuota del mayor rival",
                             calc=["Resorts de la península: 11 / 8 = 1,38", "Resorts de Canarias: 4 / 10 = 0,40", "Plazuela: 5 / 9 = 0,56"]),
                        STEP("Caja después del mantenimiento", "EBITDA menos la inversión de mantenimiento que necesita cada negocio (M€ al año).",
                             calc=["Resorts de la península: 62 − 15 = 47 M€", "Resorts de Canarias: 36 − 10 = 26 M€", "Plazuela: 38 − 6 = 32 M€"],
                             r="Los resorts de la península generan la mayor parte de la caja y tendrían que cargar con la adquisición.")) + T([
                        ["Resorts de la península", "1,38", "2%", "Vaca lechera", "Recoger: financiar el grupo, mantener la calidad, llenar el invierno"],
                        ["Resorts de Canarias", "0,40", "6%", "Dilema", "Invertir de forma selectiva para ganar cuota, o mantener"],
                        ["Plazuela (urbano)", "0,56", "7%", "Dilema", "Necesita inversión para liderar; comprado, no construido"],
                    ], ["Negocio", "Cuota relativa", "Crecimiento", "Cuadrante", "Implicación"], num=(1, 2)) +
                    "<ul><li>Comprar Plazuela añade un segundo dilema financiado por la única vaca lechera. Los 47 M€ al año de la península "
                    "tienen que pagar el mantenimiento de los demás, el crecimiento en Canarias y los intereses de 350 M€ de deuda nueva.</li>"
                    "<li>Los resorts canarios ya son el negocio de todo el año del grupo; un consejo que quiere beneficio en invierno debería "
                    "preguntarse si crecer allí es más barato que comprar en la ciudad.</li></ul>"
                    "<p class=\"reco\">La matriz respalda la entrada en un mercado que crece, pero avisa sobre la caja: dos dilemas y una vaca "
                    "es una cartera estrecha. La operación solo funciona a un precio que no deje sin alimento a la vaca.</p>"
                    "<h4>3.3 El ciclo de vida de la industria</h4><ul>"
                    "<li><b>Introducción o emergente</b>: ventas bajas, precios altos, pocos competidores. <b>Crecimiento</b>: la demanda sube "
                    "deprisa y entran rivales. <b>Madurez</b>: el crecimiento se frena, el producto se estandariza, se compite en precio y hay "
                    "concentración. <b>Declive</b>: las ventas caen.</li>"
                    "<li><b>Resorts de playa: madurez.</b> Crecimiento del 2%, un producto de todo incluido estándar, intermediarios que fijan "
                    "precios, concentración entre cadenas (Lunamar puja) y ninguna oferta nueva permitida.</li>"
                    "<li><b>Hoteles urbanos: crecimiento tardío.</b> Crecimiento del 7%, conceptos nuevos de estilo de vida, venta directa "
                    "digital y precios dinámicos que todavía separan a ganadores de perdedores.</li></ul>"
                    "<p class=\"reco\">Coherente con la 3.2: la vaca lechera está en una industria madura y el dilema en una que crece. Pasar "
                    "caja de la madurez al crecimiento es lo que recomienda la BCG, siempre que Orvalia consiga convertir a Plazuela en "
                    "líder.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Ansoff y modos de crecimiento: adquisición, alianza o crecimiento orgánico",
             stem="Teniendo en cuenta las opciones de crecimiento de Orvalia descritas en el caso: <b>4.1</b> Con la matriz de Ansoff y los "
                  "tipos de diversificación vistos en el curso, clasifica la entrada en hoteles urbanos y explica su lógica estratégica (35%). "
                  "<b>4.2</b> Compara las tres formas de entrar en la ciudad (adquisición, alianza, crecimiento orgánico) en control, "
                  "velocidad, capital, riesgo y reversibilidad, y calcula cuánto EBITDA añade cada una por euro de capital (40%). <b>4.3</b> "
                  "¿En qué condiciones sería cada vía la adecuada para Orvalia? (25%).",
             answer="<h4>Estructura</h4><p>Clasificar el movimiento; comparar las tres vías en una tabla y con dos cifras; después, la "
                    "condición que hace mejor a cada vía.</p>"
                    "<h4>4.1 Ansoff y tipo de diversificación</h4><p>Ansoff cruza productos (actuales o nuevos) con mercados (actuales o "
                    "nuevos): penetración, desarrollo de mercados, desarrollo de productos y diversificación.</p><ul>"
                    "<li><b>Desarrollo de mercados con un producto nuevo</b>: clientes nuevos (viajeros de negocios, eventos, escapadas), "
                    "lugares nuevos (ocho ciudades, Portugal) y un producto distinto, el hotel urbano. Está en la frontera de la "
                    "<b>diversificación relacionada</b>: mismo sector y recursos compartidos (Club, compras, marca, servicios centrales).</li>"
                    "<li><b>Crecimiento horizontal</b> por desarrollo externo, si Orvalia compra.</li>"
                    "<li><b>La lógica</b>: contraestacionalidad (79% de ocupación en invierno frente al 48%), un Club con el 40% de los socios "
                    "en las ciudades de Plazuela y unas capacidades urbanas que Orvalia no tiene.</li></ul>" + WORK(
                        STEP("Peso de Plazuela en el grupo", "Ingresos de las dos cadenas (anexo 1).",
                             calc=["Ingresos del grupo: 410 + 165 = 575 M€", "Peso de Plazuela: 165 / 575 = 28,7%"]),
                        STEP("EBITDA añadido por euro de capital", "EBITDA a pleno rendimiento entre el capital que necesita cada vía "
                             "(tabla del apartado 3).",
                             f="rendimiento del capital = EBITDA añadido ÷ capital",
                             calc=["Adquisición: (38 + 16) / (530 + 20) = 9,8%", "Orgánico: 12 / 60 = 20,0%",
                                   "Alianza: 3,0 − 0,5 = 2,5 M€ al año, sin capital"]),
                        STEP("Lo que compromete de verdad el crecimiento orgánico", "El acondicionamiento es pequeño, pero los alquileres "
                             "atan a la empresa.",
                             calc=["Renta comprometida: 14 × 15 = 210 M€", "Capital más renta: 60 + 210 = 270 M€"],
                             r="El crecimiento orgánico parece el doble de rentable por euro, pero solo desde 2032 y con 210 M€ de rentas "
                               "detrás.")) +
                    "<h4>4.2 Comparación de las vías</h4>" + T([
                        ["Control", "Total", "Bajo", "Total"],
                        ["Velocidad", "2 años", "1 año", "5 a 6 años"],
                        ["Capital", "550 M€", "Ninguno", "60 M€ más 210 M€ de rentas"],
                        ["EBITDA a pleno rendimiento", "54 M€", "2,5 M€", "12 M€"],
                        ["Riesgo", "Alto: precio, deuda, integración", "Bajo", "Medio: sin experiencia, como en Valencia"],
                        ["Reversibilidad", "Baja", "Alta", "Media"],
                        ["Capacidades que se ganan", "Todo un equipo urbano", "Pocas", "Hay que contratarlas"],
                    ], ["", "Adquisición", "Alianza", "Orgánico"]) +
                    "<p class=\"reco\">La adquisición es la única vía que cambia deprisa el tamaño y el calendario del grupo, y la única que "
                    "trae capacidades urbanas; también es la más cara por euro y la más difícil de deshacer.</p>"
                    "<h4>4.3 Cuándo es adecuada cada vía</h4><ul>"
                    "<li><b>Adquisición</b>: si el precio queda por debajo del valor por sí sola más las sinergias que Orvalia puede lograr, si "
                    "los propietarios consienten y si el equipo de revenue se queda.</li>"
                    "<li><b>Alianza</b>: si el precio se dispara o gana Lunamar; llena la oferta de invierno del Club casi sin coste y permite "
                    "a Orvalia aprender.</li>"
                    "<li><b>Orgánico</b>: como vía de largo plazo si la familia no acepta deuda, empezando por uno o dos hoteles piloto "
                    "dirigidos por un equipo urbano contratado, nunca desde Alicante.</li></ul>"
                    "<p class=\"reco\">Pujar con disciplina; si el precio supera el nivel de retirada, combinar ya la alianza con un Orvalia "
                    "City pausado.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Sinergias, prima de adquisición y múltiplo de valoración",
             stem="Teniendo en cuenta las condiciones de la venta del anexo 2: <b>5.1</b> Explica de dónde procede el valor de una "
                  "adquisición y clasifica las sinergias que esperan los asesores (25%). <b>5.2</b> Calcula la prima de adquisición, el valor "
                  "actual de las sinergias neto de los costes de integración y el múltiplo VE/EBITDA del precio pedido, y concluye si los 530 "
                  "millones están justificados (45%). <b>5.3</b> ¿Cuánto es lo máximo que debería ofrecer Orvalia, y puede financiar ese precio "
                  "sin romper su covenant? (30%).",
             answer="<h4>Estructura</h4><p>La regla de valor de una adquisición; las sinergias clasificadas; la prima frente al valor actual "
                    "de las sinergias y el múltiplo frente a las operaciones recientes; el precio de retirada y la prueba del covenant.</p>"
                    "<h4>5.1 De dónde sale el valor</h4><p>Un comprador solo crea valor si el valor actual de las sinergias, neto de los costes "
                    "de integración, supera la prima pagada sobre el valor de la empresa por sí sola. Si no, la ganancia se la lleva el "
                    "vendedor.</p><ul>"
                    "<li><b>Sinergias de costes</b> (economías de escala y de canal): compras 4,0, servicios centrales 3,5, comisiones de "
                    "agencias online 2,5; en total, 10 M€. Las más fiables: las controla Orvalia.</li>"
                    "<li><b>Sinergias de ingresos</b> (venta cruzada): estancias urbanas del Club 2,5, eventos de invierno en resorts 2,0, "
                    "viajes de incentivo 1,5; en total, 6 M€. Menos fiables: dependen de los clientes.</li>"
                    "<li><b>Fuera de las cifras</b>: una caja más estable a lo largo del año, capacidades de revenue management y una marca más "
                    "joven.</li></ul>"
                    "<h4>5.2 Prima, sinergias y múltiplo</h4>" + WORK(
                        STEP("Prima", "Precio pedido sobre el valor por sí sola.",
                             calc=["Prima: 530 − 430 = 100 M€", "Prima en %: 100 / 430 = 23,3%"]),
                        STEP("Valor de las sinergias a pleno rendimiento", "Después de impuestos, como renta perpetua al 10%.",
                             calc=["Tras impuestos: 16 × (1 − 25%) = 12 M€ al año", "Perpetuidad: 12 / 10% = 120 M€"]),
                        STEP("Lo que falta el primer año", "La mitad de las sinergias de costes y ninguna de ingresos en el año 1: faltan "
                             "5 + 6 = 11 M€, descontados un año.",
                             calc=["Tras impuestos: 11 × 0,75 = 8,25 M€", "Descontado: 8,25 / 1,1 = 7,5 M€"]),
                        STEP("Valor actual neto de las sinergias", "Perpetuidad menos lo que falta el primer año y los costes de integración.",
                             calc=["VAN: 120 − 7,5 − 20 = 92,5 M€", "VAN menos prima: 92,5 − 100 = −7,5 M€"],
                             r="Aunque lleguen todas las sinergias, el comprador paga 7,5 M€ más de lo que gana."),
                        STEP("Múltiplos", "Valor de empresa entre EBITDA.",
                             calc=["Precio pedido: 530 / 38 = 13,9x", "Valor por sí sola: 430 / 38 = 11,3x",
                                   "Con todas las sinergias: 530 / (38 + 16) = 9,8x"])) +
                    "<p class=\"reco\">Los 530 M€ no están justificados: 13,9x está por encima de todas las operaciones recientes (de 11,0x a "
                    "12,5x), y solo podría pagarlos un comprador que cuente todas sus sinergias y se las regale al vendedor.</p>"
                    "<h4>5.3 Oferta máxima y financiación</h4>" + WORK(
                        STEP("Sinergias prudentes", "Sinergias de ingresos recortadas a la mitad, porque dependen de los clientes.",
                             calc=["Tras impuestos: 13 × 0,75 = 9,75 M€", "Perpetuidad: 9,75 / 10% = 97,5 M€",
                                   "Falta el primer año: 8 × 0,75 / 1,1 = 5,45 M€", "VAN: 97,5 − 5,45 − 20 = 72,05 M€"]),
                        STEP("Precio de retirada", "Valor por sí sola más las sinergias prudentes.",
                             calc=["Máximo: 430 + 72 = 502 M€"]),
                        STEP("Covenant al precio pedido", "Deuda neta tras la operación entre el EBITDA conjunto; la integración se paga con caja.",
                             calc=["Deuda neta: 180 + 350 + 20 = 550 M€", "EBITDA: 98 + 38 = 136 M€", "Apalancamiento: 550 / 136 = 4,04x"]),
                        STEP("Covenant con una oferta de 480", "El mismo capital de 180, así que 300 de deuda nueva.",
                             calc=["Deuda neta: 180 + 300 + 20 = 500 M€", "Apalancamiento: 500 / 136 = 3,68x"],
                             r="A 530 M€ el covenant se rompe el primer día; a 480 M€ queda margen, todavía estrecho.")) +
                    "<p class=\"reco\">Abrir en unos 480 M€, retirarse por encima de 500 M€ y no pedir más de 300 M€ de deuda: cualquier precio "
                    "superior necesita más capital de la familia, no más deuda bancaria.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR",
             stem="Teniendo en cuenta cómo se venden las habitaciones de hotel en 2027: <b>6.1</b> Explica el marco del MIT CISR de modelos "
                  "de negocio digitales y sus cuatro modelos (25%). <b>6.2</b> Sitúa a Orvalia y a Plazuela en el marco con evidencias del "
                  "caso, y calcula lo que paga cada cadena al año a las agencias de viajes online (40%). <b>6.3</b> Propón cómo debería "
                  "evolucionar el grupo conjunto en el marco y comprueba si la sinergia de comisiones del anexo 2 es realista (35%).",
             answer="<h4>Estructura</h4><p>El marco; cada cadena situada en los dos ejes; el coste de las agencias online; un camino para el "
                    "grupo con una cifra que pone a prueba la sinergia.</p>"
                    "<h4>6.1 El marco del MIT CISR</h4><p>Dos dimensiones. <b>Conocimiento del cliente final</b>: parcial (otro es dueño de "
                    "la relación) o completo. <b>Diseño del negocio</b>: cadena de valor (la empresa controla su propia cadena) o ecosistema "
                    "(coordina una red de socios). Cuatro modelos:</p><ul>"
                    "<li><b>Proveedor</b>: cadena de valor y conocimiento parcial; vende por el canal de otro y compite en precio.</li>"
                    "<li><b>Omnicanal</b>: cadena de valor y conocimiento completo; es dueño de la relación con el cliente en todos los "
                    "canales.</li>"
                    "<li><b>Productor modular</b>: ecosistema y conocimiento parcial; productos que se enchufan en las plataformas de otros.</li>"
                    "<li><b>Impulsor del ecosistema</b>: ecosistema y conocimiento completo; es dueño de la plataforma a la que acuden los "
                    "clientes, como las agencias de viajes online.</li></ul>"
                    "<h4>6.2 Orvalia y Plazuela hoy</h4>" + WORK(
                        STEP("Comisiones pagadas a las agencias online", "Ingresos por habitaciones × parte vendida por agencias online × "
                             "18% de comisión (anexo 1 y apartado 1).",
                             calc=["Orvalia: 335 × 40% × 18% = 24,1 M€", "Plazuela: 136 × 55% × 18% = 13,5 M€",
                                   "Juntas: 24,1 + 13,5 = 37,6 M€ al año"],
                             r="Una cuarta parte del EBITDA de Orvalia se va cada año a las agencias online.")) +
                    "<ul><li><b>Orvalia: un Proveedor</b> que avanza despacio hacia Omnicanal. El 75% de las pernoctaciones pasa por "
                    "turoperadores y agencias online, que son dueños del cliente; conoce a uno de cada cuatro clientes antes de que llegue; fija "
                    "los precios una vez al año; tiene un sistema de 2009. El Club (1,2 millones de socios) es el activo que podría hacerla "
                    "Omnicanal.</li>"
                    "<li><b>Plazuela: entre Proveedor y Omnicanal.</b> Un 40% de venta directa por su aplicación, un sistema en la nube y "
                    "precios dinámicos basados en sus propios datos; pero el 55% se sigue vendiendo por las agencias.</li></ul>"
                    "<p class=\"reco\">Ninguna de las dos es impulsora del ecosistema, ni debe intentarlo: ese lugar es de las agencias. El "
                    "objetivo realista es Omnicanal.</p>"
                    "<h4>6.3 El camino del grupo</h4>" + WORK(
                        STEP("Ahorro por cada punto que pasa a directo", "Cada punto de los ingresos por habitaciones conjuntos que pasa de las "
                             "agencias (18%) a la venta directa (7%) ahorra 11 puntos de coste.",
                             calc=["Ingresos por habitaciones: 335 + 136 = 471 M€", "Un punto: 471 × 1% × 11% = 0,52 M€"]),
                        STEP("Desplazamiento que exige la sinergia", "Sinergia del anexo 2 entre el ahorro por punto.",
                             calc=["Puntos necesarios: 2,5 / 0,52 = 4,8"],
                             r="Hay que pasar unos 5 puntos de los ingresos por habitaciones de las agencias a la venta directa: realista, "
                               "porque Plazuela ya vende el 40% en directo.")) +
                    "<ol><li><b>Una sola identidad de cliente</b>: un único Club para las dos cadenas, con puntos ganados en un resort que se "
                    "gastan en la ciudad.</li>"
                    "<li><b>La plataforma de Plazuela para todo el grupo</b>: su sistema en la nube y su algoritmo de precios pasan a los "
                    "resorts, no al revés.</li>"
                    "<li><b>Datos de cada cliente</b>: objetivo de conocer al 60% de los clientes antes de su llegada en 2030.</li>"
                    "<li><b>Las agencias como canal, no como dueñas</b>: mantenerlas para captar clientes nuevos y llenar el invierno con el "
                    "Club.</li></ol>"
                    "<p class=\"reco\">Llevar al grupo de Proveedor a Omnicanal con la tecnología de Plazuela y el Club de Orvalia; la sinergia "
                    "de comisiones es creíble, y el paso a la venta directa podría valer más de 2,5 M€.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Las 7S de McKinsey y el liderazgo de la integración",
             stem="Si Orvalia gana la subasta, el valor de la operación dependerá de la integración: <b>7.1</b> Identifica el modelo más "
                  "adecuado de los vistos en el curso para comparar las dos organizaciones, explícalo y aplícalo a Orvalia y a Plazuela (45%). "
                  "<b>7.2</b> ¿Qué elementos integrarías y cuáles preservarías, y quién debe liderar la integración? (35%). <b>7.3</b> "
                  "Identifica los grupos de interés cuyo apoyo necesita la operación y cómo gestionarías cada uno (20%).",
             answer="<h4>Estructura</h4><p>El modelo de las 7S con las dos organizaciones en paralelo; qué integrar y qué preservar, y el "
                    "liderazgo; un mapa breve de grupos de interés.</p>"
                    "<h4>7.1 Las 7S de McKinsey</h4><p>Siete elementos que deben encajar para que una estrategia funcione: tres duros "
                    "(estrategia, estructura, sistemas) y cuatro blandos (valores compartidos, estilo, personal, habilidades), con los valores "
                    "compartidos en el centro. En una adquisición muestra dónde chocan dos organizaciones.</p>" + T([
                        ["Estrategia", "Vacacional, estacional, vendida con un año de antelación", "Urbana, todo el año, vendida a última hora", "Alto"],
                        ["Estructura", "Centralizada en Alicante; un comité familiar aprueba lo que pase de 200.000 €", "Sede ligera; directores de hotel autónomos", "Alto"],
                        ["Sistemas", "Sistema de 2009, precios fijados en octubre", "Sistema en la nube, precios que cambian cientos de veces al día", "Muy alto"],
                        ["Valores compartidos", "Familia, hospitalidad, lealtad", "Resultados, datos, juventud", "Medio"],
                        ["Estilo", "Paternalista, con la familia del fundador presente", "Orientado a resultados, 30% de retribución variable", "Alto"],
                        ["Personal", "4.600, edad media 42, rotación 9%", "1.750, edad media 31, rotación 24%", "Medio"],
                        ["Habilidades", "Operación de todo incluido, turoperadores", "Revenue management, ventas a empresas y eventos", "Complementarias"],
                    ], ["S", "Orvalia", "Plazuela", "Choque"]) +
                    "<p class=\"reco\">Las dos organizaciones difieren en seis de los siete elementos. El eslabón más débil son los sistemas y "
                    "el estilo: si Alicante impone su sistema y sus aprobaciones, se van las capacidades que justifican el precio.</p>"
                    "<h4>7.2 Integrar, preservar y liderar</h4><ul>"
                    "<li><b>Integrar</b> (donde están las sinergias): compras, servicios centrales (finanzas, jurídico, seguros), el Club y los "
                    "datos de clientes, y la venta a empresas y de eventos en las dos cadenas.</li>"
                    "<li><b>Preservar</b> (donde está el valor): la marca de Plazuela, su equipo de precios, su sistema en la nube, la autonomía "
                    "de sus directores y su retribución variable. Mejor aún, adoptar su sistema y su gestión de precios en los resorts.</li>"
                    "<li><b>Liderazgo</b>: una oficina de integración dirigida por Nuria Sempere, responsable de los objetivos de sinergias, con "
                    "Andrés Villalba al frente de Plazuela y dentro del comité de dirección del grupo. El papel del presidente es proteger a "
                    "Plazuela de los hábitos de Alicante, con un plan de gestión del cambio que explique a las dos plantillas qué no va a "
                    "cambiar.</li>"
                    "<li><b>Retención</b>: extender los bonus de 18 meses a los doce analistas de revenue, ligados a quedarse y a los "
                    "resultados.</li></ul>"
                    "<h4>7.3 Grupos de interés</h4>" + T([
                        ["Propietarios de seis hoteles", "Poder alto, interés alto", "Negociar el consentimiento antes de firmar; aceptar una subida moderada de renta"],
                        ["Equipo de Plazuela", "Poder alto sobre el valor", "Plan de retención, autonomía por escrito"],
                        ["Plantilla de Orvalia", "Interés alto", "Trabajo en invierno en resorts reabiertos; ningún despido por la operación"],
                        ["Accionistas familiares", "Poder alto", "Un límite de deuda que aprueben; un plan con fechas"],
                        ["Bancos", "Titulares del covenant", "Apalancamiento por debajo de 4,0x desde el primer día"],
                        ["Ayuntamientos y vecinos", "Licencias, reputación", "Compromisos de agua y de empleo local"],
                    ], ["Grupo de interés", "Poder e interés", "Cómo gestionarlo"]) +
                    "<p class=\"reco\">Gestionar de cerca a quienes pueden parar la operación (propietarios, familia, bancos) y retener a "
                    "quienes crean su valor (el equipo de Plazuela).</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030",
             stem="Basándote en la situación descrita en el caso y en todos los conocimientos adquiridos durante el curso: <b>8.1</b> ¿Cuál "
                  "es tu recomendación final a Nuria Sempere para el consejo del 20 de enero de 2027? Haz una propuesta cualitativa y "
                  "cuantitativa del plan estratégico de Orvalia para el periodo 2027–2030 (80%). <b>8.2</b> Identifica los principales riesgos "
                  "de tu plan y los indicadores que el consejo debe seguir cada trimestre (20%).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase; el diagnóstico que la sostiene; el plan en cuatro ejes; las cifras "
                    "con sus supuestos; los objetivos como cuadro de mando. Después, los riesgos con sus indicadores.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Pujar por Plazuela con disciplina: abrir en 480 M€, retirarse por encima de "
                    "500 M€, financiarla con no más de 300 M€ de deuda nueva e integrar solo clientes, compras y servicios centrales. Si el "
                    "precio sube más, firmar la alianza con Ciudadela y abrir Orvalia City despacio.</p>"
                    "<p><b>Diagnóstico</b>: una vaca lechera en una costa madura y regulada; el problema es el invierno (48% de ocupación, 31% "
                    "del EBITDA fuera del verano); la ciudad crece un 7% al año y se llena en invierno; Plazuela aporta las capacidades que a "
                    "Orvalia le faltan, pero a 530 M€ el vendedor se queda con todas las sinergias y el covenant se rompe.</p>"
                    "<p><b>El plan, en cuatro ejes</b>:</p><ol>"
                    "<li><b>Cartera</b>: dos negocios enfocados, resorts y ciudad, en un solo grupo y con un solo Club.</li>"
                    "<li><b>Calendario</b>: reabrir tres resorts de la península en invierno para eventos y viajes de incentivo vendidos por el "
                    "equipo comercial de Plazuela; trabajo en invierno para los fijos discontinuos.</li>"
                    "<li><b>Digital</b>: el sistema y la gestión de precios de Plazuela en todos los hoteles; venta directa en Orvalia del 25% "
                    "al 35%.</li>"
                    "<li><b>Sostenibilidad</b>: consumo de agua por pernoctación de 420 a 340 litros, para proteger licencias y costes.</li></ol>"
                    "<h4>Las cifras</h4>" + WORK(
                        STEP("EBITDA en 2030", "Orvalia crece alrededor de un 3% al año (×1,09 en tres años), Plazuela un 5% (×1,16), más "
                             "las sinergias de costes y la mitad de las de ingresos.",
                             calc=["Orvalia: 98 × 1,09 = 106,8 M€", "Plazuela: 38 × 1,16 = 44,1 M€",
                                   "Sinergias: 10 + 3 = 13 M€", "Grupo: 106,8 + 44,1 + 13 = 163,9 M€"]),
                        STEP("Ingresos en 2030", "El mismo crecimiento para los ingresos, antes de las sinergias de ingresos.",
                             calc=["Grupo: 410 × 1,09 + 165 × 1,16 = 638,3 M€"]),
                        STEP("Deuda", "Oferta de 480: 300 de deuda nueva y 20 de integración con caja; los cerca de 35 M€ al año que quedan "
                             "tras mantenimiento, intereses y dividendos se destinan a amortizar deuda durante cuatro años.",
                             calc=["Cierre: 180 + 300 + 20 = 500 M€", "Apalancamiento al cierre: 500 / 136 = 3,68x",
                                   "Deuda neta 2030: 500 − 35 × 4 = 360 M€", "Apalancamiento 2030: 360 / 163,9 = 2,2x"],
                             r="El apalancamiento baja de 3,7x a 2,2x y vuelve a una zona cómoda en 2030.")) +
                    T([
                        ["Financiera", "Crecer y desapalancarse", "EBITDA de 136 a 164 M€; apalancamiento de 3,7x a 2,2x"],
                        ["Clientes", "Llenar todo el año", "EBITDA fuera de julio y agosto del 31% al 45%; socios del Club de 1,2 a 1,6 millones"],
                        ["Procesos", "Vender en directo", "Venta directa en Orvalia del 25% al 35%; ocupación de invierno en la península del 48% al 58%"],
                        ["Aprendizaje", "Retener y extender las capacidades urbanas", "90% del personal clave de Plazuela retenido; fijos discontinuos que vuelven del 78% al 90%"],
                    ], ["Perspectiva", "Objetivo", "Indicador y meta para 2030"]) +
                    "<h4>8.2 Riesgos e indicadores</h4>" + T([
                        ["Pagar de más en la subasta", "Precio por encima de 500 M€", "Retirarse; pasar a la alianza"],
                        ["Romper el covenant", "Apalancamiento de cada trimestre", "Por encima de 3,8x: parar dividendos e inversión que no sea de mantenimiento"],
                        ["Pérdida del equipo urbano", "Salidas de analistas de revenue y directores", "Retención del 90% a los 18 meses"],
                        ["Los propietarios no consienten", "Consentimientos firmados antes del cierre", "Seis de seis, o un precio menor"],
                        ["Sinergias con retraso", "Sinergias logradas frente al plan", "5 M€ en 2027, 13 M€ en 2028"],
                        ["Falla el plan de invierno", "Ocupación de invierno de los resorts reabiertos", "Al menos un 55% en el invierno de 2028"],
                    ], ["Riesgo", "Indicador", "Meta o alarma"]) +
                    "<p class=\"reco\">Cinco indicadores cada trimestre: apalancamiento, sinergias logradas, retención del personal clave de "
                    "Plazuela, ocupación de invierno y peso de la venta directa. Si dos de ellos fallan dos trimestres seguidos, el consejo "
                    "revisa el plan.</p>"),
    ],
)

CASES = [N09]
