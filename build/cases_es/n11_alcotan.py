"""Caso nuevo tipo examen qz-n11 (kind="new"): Alcotán Seguros, una mutua de Valladolid cuyo plan latinoamericano descansa en una
adquisición en Colombia que no da resultado. Enunciado con el formato del caso de clase Termoibérica y ocho preguntas con el formato
del examen final del curso pasado (Veritas). Empresas, personas y cifras ficticias; cada número de una respuesta modelo sale del
enunciado y sus anexos.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


N11 = dict(
    id="qz-n11", kind="new", order=11,
    title="Alcotán Seguros: una mutua de Valladolid en Bogotá",
    toc="Alcotán Seguros",
    top=[7, 9, 10, 4, 8, 3],
    meta="Adquisición, estrategia internacional e implantación, 10 puntos, unas 3 horas",
    card=dict(sector="Seguros", type="Adquisición, estrategia internacional e implantación",
              brief="Una mutua española compró el 70 % de una aseguradora colombiana de corredores, la dirigió desde Valladolid y tres años "
                    "después gana un 2,6 % sobre lo invertido, con un comprador llamando a la puerta.",
              ask="¿Vender, comprar el resto o reenfocar, y cómo debe dirigir Alcotán Tequendal a partir de ahora?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Alcotán Seguros, caso docente ficticio",
             title="Alcotán Seguros: una mutua de Valladolid en Bogotá", sub="Caso sobre adquisiciones, estrategia internacional e implantación"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final "
           "del curso pasado.",
    context=[
        "<h4>1. Alcotán Seguros: de los carreteros de Valladolid a Bogotá</h4>",
        "<p>Alcotán Seguros nació en Valladolid en 1932, fundada por once cooperativas de carreteros y camioneros castellanos que no "
        "encontraban quien les asegurase los vehículos a un precio justo. Noventa años después sigue siendo una mutua: no tiene accionistas, "
        "pertenece a sus 1,9 millones de mutualistas, que eligen a 300 delegados de la asamblea general, y la asamblea elige a nueve de los "
        "doce consejeros. Una mutua no puede ampliar capital en bolsa; crece con el beneficio que retiene y, cuando el año es bueno, devuelve "
        "parte a sus mutualistas como retorno en la prima siguiente. En 2025 ese retorno fue de 30 millones de euros.</p>",
        "<p>En 2026 Alcotán emitió 2.080 millones de euros de primas en España con 4.100 empleados: autos el 46 %, hogar el 28 %, pymes el "
        "16 % y salud el 10 %. Su ventaja es una red de 2.600 agentes exclusivos, casi todos autónomos de pueblos, que "
        "solo venden pólizas de Alcotán, visitan al cliente en su casa y llevan sus siniestros como si fueran propios. «El agente es el "
        "asesor del cliente» es la primera línea del manual interno. La red da a Alcotán una de las tasas de anulación más bajas del mercado "
        "(el 9 % de las pólizas nuevas en su primer año) y un ratio combinado, siniestros más gastos sobre primas, de entre el 92 % y el 95 % "
        "durante una década. En 2022 sus fondos propios llegaron a 1.450 millones y su ratio de solvencia al 228 %, de los más sólidos del "
        "sector.</p>",
        "<p>Ignacio Larrauri, consejero delegado desde 2019 y director financiero de la mutua durante los doce años anteriores, veía el límite "
        "del modelo. El seguro de autos en España, casi la mitad del negocio, se había convertido en una guerra de precios entre bancos, "
        "aseguradoras directas y comparadores; el parque no crecía y los conductores jóvenes contrataban por el móvil, no con el agente de la "
        "plaza del pueblo. En noviembre de 2022 el consejo aprobó el plan «Alcotán Américas»: en 2028 el 20 % de las primas del grupo debía "
        "venir de Latinoamérica. Larrauri dijo a los delegados que la mutua llevaría «a América lo que hemos hecho en Castilla durante noventa "
        "años».</p>",
        "<h4>2. Tequendal y el plan «Alcotán Américas»</h4>",
        "<p>Colombia salió elegida entre cinco países: 52 millones de habitantes, un mercado de seguros generales que "
        "llevaba una década creciendo más que la economía, unas primas del 3 % del PIB frente al 5,5 % de España, un supervisor respetado y un "
        "tratado de inversiones con España. El idioma era el mismo y varios bancos y aseguradoras colombianos ya tenían socios españoles. En "
        "marzo de 2023 Alcotán compró por 210 millones de euros el 70 % de Tequendal Seguros, una aseguradora de Bogotá fundada en 1961 por "
        "Hernán Echeverri. La familia Echeverri conservó el 30 %, dos de los siete puestos del consejo y el derecho a vender su participación a "
        "Alcotán desde 2027 a un precio fijado por un experto independiente. Tequendal tenía 1.150 empleados, 260 millones de primas, un "
        "beneficio neto de 18 millones y un valor contable de 150 millones. Las aseguradoras colombianas cotizadas valían unas doce veces su "
        "beneficio, y el consejo de Alcotán exige una rentabilidad del 12 % a sus inversiones en Colombia.</p>",
        "<p>La memoria de la operación prometía 22 millones al año de sinergias en 2026: 9 millones por comprar el "
        "reaseguro como grupo, 8 millones por pasar Tequendal al sistema informático central de Alcotán y cerrar el suyo, y 5 millones por "
        "aplicar el modelo de siniestros de autos de Alcotán y su red de talleres concertados. Los costes de integración se presupuestaron en "
        "25 millones. Con esas sinergias y un crecimiento del 8 % anual, Tequendal llegaría en 2026 a 360 millones de primas y 36 millones de "
        "beneficio neto, un 12 % sobre los 210 millones pagados.</p>",
        "<p>Tequendal no tenía agentes propios: era una aseguradora de corredores. Novecientos corredores independientes, desde despachos "
        "unipersonales en Pereira hasta las grandes corredurías de Bogotá, colocaban el 85 % de sus primas. Su negocio tenía cuatro líneas que "
        "se parecían poco entre sí.</p>",
        "<p><b>Autos.</b> Seguro de coche para familias y empresas, vendido por corredores que comparan una docena de aseguradoras. Las tres "
        "aseguradoras de los mayores bancos tienen el 40 % del mercado y venden la póliza con cada préstamo de coche. El cliente cambia por "
        "pocos euros y el mercado apenas crece.</p>",
        "<p><b>SOAT.</b> El seguro obligatorio de accidentes que debe llevar todo vehículo en Colombia; la mitad de sus primas son de motos. El "
        "Gobierno fija la tarifa y la cobertura, y las aseguradoras solo compiten en rapidez de emisión y de pago a los hospitales. El fraude, "
        "con accidentes inventados o inflados con ayuda de algunas clínicas, mantiene la siniestralidad del mercado por encima del 80 %. Muchas "
        "aseguradoras lo conservan porque atrae clientes para otras pólizas.</p>",
        "<p><b>Pymes y daños.</b> El orgullo de Tequendal: paquetes para comercios, talleres, pequeñas fábricas y almacenes, suscritos por un "
        "equipo de 22 técnicos que conocían cada región, su riesgo sísmico y de inundación y a sus corredores. Era la línea que Camila Restrepo, "
        "actuaria de Manizales, había construido como responsable del negocio entre 2015 y 2024; en 2022 Tequendal lideraba el segmento.</p>",
        "<p><b>Rueda Segura.</b> La línea más nueva, lanzada en 2024 con Motoya, una fintech de Medellín fundada en 2019 que financia motos a "
        "repartidores y mototaxistas y cobra las cuotas semanales desde su aplicación. Quien financia con Motoya puede añadir, por unos 5 euros "
        "a la semana, cobertura de robo, accidente y de los días que no puede trabajar. A finales de 2026 había 85.000 repartidores asegurados, "
        "la prima media era de 260 euros al año y Motoya se quedaba el 30 % de cada prima como comisión. El acuerdo daba a Tequendal "
        "exclusividad hasta junio de 2027. Motoya quiere financiar 300.000 motos en 2029.</p>",
        T([
            ["Cómo se vende", "Corredores que comparan una docena de aseguradoras", "Corredores, gasolineras, internet",
             "Corredores que conocen la región", "Dentro de la aplicación de Motoya, pago semanal"],
            ["Qué decide la compra", "El precio", "La rapidez de emisión (la tarifa es fija)", "El consejo y el conocimiento del riesgo",
             "La comodidad y cubrir los ingresos perdidos"],
            ["Quién fija el precio", "El mercado, liderado por los bancos", "El Gobierno", "Los técnicos de Tequendal", "Tequendal, con una tarifa única"],
            ["Qué podía aportar Alcotán", "Modelo de siniestros, talleres", "Poco", "Reaseguro de grupo", "Capital para crecer"],
            ["Problema principal en 2026", "Precios rebajados para hacer volumen", "Fraude y tarifa regulada", "Riesgos rechazados por Madrid, técnicos perdidos",
             "Pérdidas y una exclusividad que se acaba"],
        ], ["", "Autos", "SOAT", "Pymes y daños", "Rueda Segura"]),
        "<h4>3. Tres años de integración: lo que se rompió</h4>",
        "<p>A finales de 2026 el plan quedaba lejos (Anexo 1). Tequendal emitió 282 millones de primas, 78 millones por debajo de la memoria; "
        "su ratio combinado fue del 101,5 % y su beneficio neto, 8,9 millones, la mitad que antes de la compra. Latinoamérica pesaba el 11,9 % "
        "de las primas del grupo. Lo que había cambiado no era el mercado, sino la forma de dirigir Tequendal.</p>",
        "<p><b>El proyecto Puente.</b> Pasar Tequendal al sistema central de Alcotán, la mayor sinergia, fue la primera decisión. El proyecto "
        "Puente tenía un presupuesto de 14 millones. En octubre de 2026 había gastado 31 y migrado el 60 % de las pólizas. El sistema "
        "español no sabía emitir la factura electrónica colombiana ni enviar al supervisor los datos del SOAT, así que los dos sistemas "
        "convivían, con dos equipos y conciliaciones manuales. Larrauri suspendió el proyecto en octubre. En vez de "
        "ahorrar 8 millones al año, la informática cuesta hoy 6 millones más que en 2022.</p>",
        "<p><b>Suscripción desde Madrid.</b> Alcotán aplicó su manual de suscripción español y envió cada riesgo grande al comité de reaseguro "
        "de Madrid, que se reúne cada mes. El comité rechazó almacenes y fábricas en zonas sísmicas «fuera del apetito del grupo». "
        "Tequendal perdió 140 clientes industriales y sus primas de pymes cayeron de 74 millones en 2022 a 60, en un segmento que crecía un 7 % "
        "anual. Se marcharon 9 de los 22 técnicos; cinco a Seguros Cordillera, la competidora a la que se había ido la propia Camila Restrepo "
        "en 2024. Comprar el reaseguro como grupo sí funcionó: ahorró 7 millones al año cuando los precios del reaseguro en Colombia subían un "
        "25 %.</p>",
        "<p><b>Corredores y agentes.</b> Alcotán creía en el agente exclusivo y en 2024 abrió 40 oficinas «Agencias Alcotán» en Bogotá, Medellín "
        "y Cali con 150 agentes vinculados. Para pagarlas recortó dos puntos la comisión de cartera de los corredores, que las vieron como "
        "competencia pagada con su dinero: los corredores activos bajaron de 900 a 610, y en 2025 una gran correduría de Bogotá se "
        "llevó a un rival una cartera de autos de 11 millones. En 2026 las agencias emitían el 9 % de las primas y ya se habían ido 60 de los "
        "150 agentes.</p>",
        "<p><b>Objetivos y personas.</b> Para dirigir Tequendal Larrauri eligió a Álvaro Mena, director territorial de Alcotán en León, con 26 "
        "años en la mutua y sin experiencia fuera de España ni con corredores. El 70 % de su bonus dependía de las primas; el capital y el ratio "
        "combinado no estaban entre sus objetivos. Para acercarse al plan bajó un 9 % los precios de autos en 2024, y el ratio combinado de "
        "autos pasó del 94 % al 101 %. El informe mensual a Valladolid mostraba primas, pólizas y agencias abiertas. Un producto nuevo tardaba "
        "nueve meses en lanzarse, frente a tres antes de la compra, y cualquier siniestro de más de 15.000 euros necesitaba la aprobación de "
        "Madrid. La rotación de la plantilla subió del 8 % al 21 %.</p>",
        "<p><b>Rueda Segura.</b> Fue la única línea que creció deprisa, pero perdía dinero: siniestralidad del 70 %, más el 30 % de comisión "
        "de Motoya y un 4 % de costes propios. La aplicación de Motoya registra cuántos kilómetros, a qué horas y por qué zonas circula cada "
        "repartidor, datos con los que se podría tarificar cada riesgo. La informática de Alcotán no podía incorporarlos, así que Tequendal "
        "cobraba a todos la misma tarifa. En noviembre de 2026 Ampara, una insurtech mexicana, ofreció a Motoya una comisión del 35 % y precios "
        "basados en sus datos cuando acabe la exclusividad.</p>",
        "<p><b>El capital y la mutua.</b> En 2025 el supervisor colombiano endureció los requisitos de capital y Tequendal necesitó 40 "
        "millones: Alcotán puso 28 y la familia Echeverri 12. En España la guerra de precios llevó el ratio combinado de Alcotán al 95 %, la "
        "solvencia bajó al 196 % y el consejo redujo a la mitad el retorno a los mutualistas, 15 millones en 2026. En la asamblea de junio de "
        "2026 Anselmo Gil, consejero elegido por los mutualistas y expresidente de una cooperativa de transporte de Medina del Campo, preguntó "
        "por qué «un camionero de Medina tiene que pagar las motos de Medellín». Las cuentas se aprobaron con el 61 % de los votos, el apoyo más "
        "bajo de su historia.</p>",
        "<p>En septiembre de 2026 Larrauri sustituyó a Álvaro Mena por Camila Restrepo, que volvió de Seguros Cordillera como consejera delegada "
        "de Tequendal y responsable de Alcotán Américas, con dependencia directa de él. En noviembre llegaron dos cartas. Grupo Sabana, un grupo financiero colombiano, ofreció 150 millones por el 70 % "
        "de Alcotán, oferta válida hasta el 28 de febrero de 2027. La familia Echeverri anunció que ejercerá su derecho a vender su 30 %, que el "
        "experto independiente ha valorado en 75 millones.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo de Alcotán se reúne en Valladolid el 26 de enero de 2027, y la asamblea de delegados tiene que aprobar en marzo cualquier "
        "capital nuevo para Colombia. Rosa Villalba, la directora financiera, quiere vender a Grupo Sabana, asumir la pérdida y usar el dinero "
        "para recuperar el retorno y la solvencia. Anselmo Gil habla por muchos delegados: primero España. Lucía Echeverri, hija de Hernán y "
        "consejera de Tequendal, quiere saber si Alcotán compra, vende o se queda antes de decidir nada más. Larrauri sigue "
        "creyendo en Latinoamérica, pero sabe que la asamblea no aprobará otro objetivo escrito en primas.</p>",
        "<p>Ha pedido a Camila Restrepo que presente al consejo una propuesta en tres partes:</p>",
        "<ol><li>Una recomendación entre las tres opciones sobre la mesa, con sus números: vender el 70 % a Grupo Sabana; comprar el 30 % de la "
        "familia e integrar Tequendal por completo; o mantener el 70 % y reenfocar la compañía.</li>"
        "<li>Qué debe ser Tequendal: qué líneas crecer, cuáles arreglar y cuáles abandonar, y qué hacer con Motoya antes de que acabe la "
        "exclusividad en junio de 2027.</li>"
        "<li>Cómo dirigirá Alcotán Colombia a partir de ahora: quién decide qué, con qué personas, y con qué indicadores y fechas sabrán el "
        "consejo y la asamblea si seguir o salir.</li></ol>",
        "<p>Camila sabe que Tequendal conserva lo que Alcotán pagó: una marca que los corredores respetan, el liderazgo en pymes y un socio con "
        "85.000 clientes jóvenes. También sabe que, tras muchas promesas desde 2022, el consejo juzgará su plan por sus números y por las "
        "fechas en que se puedan comprobar.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Tequendal antes de la compra, en la memoria de la operación y en la realidad (millones de euros salvo indicación)", html=T([
            ["Primas emitidas brutas", "260", "360", "282"],
            ["Ratio combinado", "97 %", "92 %", "101,5 %"],
            ["Resultado técnico", "7,8", "28,8", "−4,3"],
            ["Ingresos financieros", "20,0", "26,6", "18,0"],
            ["Beneficio neto (impuesto del 35 %)", "18,0", "36,0", "8,9"],
            ["Sinergias: reaseguro de grupo", "–", "9", "7"],
            ["Sinergias: un único sistema informático", "–", "8", "−6"],
            ["Sinergias: modelo de siniestros y talleres", "–", "5", "1"],
            ["Costes de integración, 2023 a 2026", "–", "25", "48"],
            ["Ratio de solvencia (mínimo legal 100 %)", "165 %", "150 %", "128 %"],
            ["Corredores activos", "900", "1.000", "610"],
            ["Técnicos de suscripción de pymes y daños", "22", "25", "13"],
            ["Rotación de la plantilla", "8 %", "8 %", "21 %"],
            ["Meses para lanzar un producto nuevo", "3", "3", "9"],
            ["Reclamaciones al supervisor por cada 10.000 pólizas", "2,1", "2,0", "4,4"],
        ], ["", "2022, antes de la compra", "2026, memoria", "2026, real"], num=(1, 2, 3)) +
            "<p>Dinero de Alcotán en Tequendal: 210 millones por el 70 % en 2023 y 28 millones de la ampliación de 2025. Ofertas sobre la mesa: "
            "Grupo Sabana, 150 millones por el 70 % de Alcotán; el 30 % de la familia Echeverri, valorado por el experto en 75 millones.</p>"),
        dict(title="Anexo 2. Las cuatro líneas de Tequendal en 2026", html=T([
            ["Primas 2022 (M€)", "120", "66", "74", "–", "260"],
            ["Primas 2026 (M€)", "128", "72", "60", "22", "282"],
            ["Crecimiento del mercado en 2026", "3 %", "8 %", "7 %", "45 %", "6 %"],
            ["Cuota de mercado de Tequendal", "6,0 %", "11,0 %", "9,0 %", "3,0 %", ""],
            ["Cuota del mayor competidor", "15,0 %", "19,0 %", "7,5 %", "25,0 %", ""],
            ["Siniestralidad", "72 %", "88 %", "58 %", "70 %", ""],
            ["Ratio de gastos, comisiones incluidas", "29 %", "25 %", "30 %", "34 %", ""],
            ["Ratio combinado", "101 %", "113 %", "88 %", "104 %", "101,5 %"],
            ["Capital exigido (M€)", "45", "25", "35", "10", "115"],
        ], ["", "Autos", "SOAT", "Pymes y daños", "Rueda Segura", "Total"], num=(1, 2, 3, 4, 5)) +
            "<p>Crecimiento en euros; el 6 % es la media de los seguros generales en Colombia. En el mercado de Rueda Segura (motos financiadas "
            "y repartidores) el mayor competidor es la aseguradora del primer banco del país.</p>"),
        dict(title="Anexo 3. Voces de la organización (entrevistas de Camila Restrepo, octubre a diciembre de 2026)", html=T([
            ["Álvaro Mena, consejero delegado de Tequendal hasta septiembre de 2026", "Me dieron un objetivo de primas y un manual español. "
             "Llegué al 78 % del objetivo y nadie en Valladolid me preguntó por el ratio combinado hasta que llegaron los siniestros."],
            ["Socio de una correduría de Bogotá", "Alcotán abrió una agencia a dos calles de mi oficina y la pagó con mi comisión. Respeto a la "
             "gente de Tequendal, pero coloco mis autos donde me tratan como a un socio."],
            ["Antiguo técnico de Tequendal, hoy en Seguros Cordillera", "Un almacén de Cali que asegurábamos desde hacía doce años sin un "
             "siniestro esperó cinco semanas la respuesta de Madrid. Fue que no. El corredor nos lo trajo a Cordillera."],
            ["Julián Ospina, fundador de Motoya", "Sabemos cuánto, cuándo y por dónde circula cada repartidor. Tequendal les cobra a todos lo "
             "mismo. En junio firmaremos con quien use los datos para proteger a nuestros repartidores a un precio justo."],
            ["Rosa Villalba, directora financiera de Alcotán", "Cada euro que ponemos en Bogotá es un euro que no devolvemos a los mutualistas. "
             "Vender con pérdidas duele; quedarse por orgullo dolería más."],
            ["Lucía Echeverri, consejera de Tequendal", "Mi padre vendió a Alcotán porque era una mutua que entendía de seguros. Luego nos "
             "dirigieron desde Valladolid como si fuéramos la territorial de León."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas y estrategia competitiva en el seguro colombiano",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Tequendal, en 2027: <b>1.1</b> Para evaluar la situación "
                  "competitiva de los seguros generales en Colombia, identifica el modelo más adecuado de los aprendidos en el curso, explícalo y "
                  "aplícalo, concluyendo sobre el atractivo de la industria para Tequendal (40 %). <b>1.2</b> Identifica la estrategia competitiva "
                  "que siguió Tequendal en pymes antes de 2023 y explica cómo la cambió la integración (30 %). <b>1.3</b> ¿Qué barreras de entrada "
                  "protegen hoy la posición de Tequendal y qué solidez tienen? (30 %).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 40/30/30: las cinco fuerzas de Porter con un veredicto por línea; la "
                    "estrategia genérica de Tequendal antes y después de la compra, con el reloj de Bowman; las barreras, cada una con lo que queda "
                    "de ella.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican el beneficio que una industria permite a largo "
                    "plazo: rivalidad, amenaza de entrada, sustitutivos, poder de los clientes y poder de los proveedores. La industria es <b>el seguro general en Colombia</b>; como las cuatro líneas son tan distintas, el veredicto "
                    "se da por línea.</p><ul>"
                    "<li><b>Rivalidad: alta en autos, media en pymes.</b> Las tres aseguradoras bancarias tienen el 40 % de autos y lo venden con "
                    "cada préstamo; autos crece un 3 % y el cliente cambia por pocos euros. En pymes el conocimiento de cada región todavía "
                    "distingue (Tequendal lidera con un 9 % frente al 7,5 %).</li>"
                    "<li><b>Amenaza de entrada: media y cambiando de forma.</b> La licencia y el capital son barreras reales, y el supervisor "
                    "endureció el capital en 2025. Pero los nuevos entran por plataformas ajenas: Ampara llega a los repartidores a través de "
                    "Motoya sin construir una red.</li>"
                    "<li><b>Sustitutivos: bajos a medios.</b> Las grandes empresas retienen sus riesgos; los repartidores recurren a ahorros "
                    "familiares o se quedan sin seguro; el SOAT no tiene sustitutivo porque es obligatorio.</li>"
                    "<li><b>Poder de los clientes: alto.</b> Los corredores colocan el 85 % de las primas y comparan una docena de aseguradoras; "
                    "uno se llevó 11 M€ en 2025. En el seguro integrado en plataformas el cliente es la plataforma: Motoya puede cambiar de "
                    "aseguradora en junio de 2027 y ya tiene una oferta al 35 %. En el SOAT el precio lo fija el Gobierno.</li>"
                    "<li><b>Poder de los proveedores: alto.</b> Los reaseguradores subieron precios un 25 %; en el SOAT algunas clínicas inflan "
                    "siniestros; los técnicos y actuarios buenos escasean y se los llevan (9 de 22).</li></ul>"
                    "<p class=\"reco\">Veredicto: una industria <b>moderadamente poco atractiva</b> en media, pero no de forma uniforme. SOAT y autos "
                    "son estructuralmente malos (tarifa fija y fraude; guerra de precios de los bancos); pymes y daños premia el conocimiento "
                    "especializado; el seguro integrado crece deprisa pero da el poder a quien tiene la plataforma del cliente.</p>"
                    "<h4>1.2 Estrategia: diferenciación en un segmento, y luego atascada en el medio</h4><p>Antes de 2023 Tequendal seguía una "
                    "estrategia de <b>diferenciación enfocada</b> en pymes: un objetivo estrecho (comercios, talleres y almacenes de las regiones) "
                    "atendido con algo que los rivales no tenían. En el reloj de Bowman, diferenciación a un precio razonable. Evidencias:</p><ul>"
                    "<li>22 técnicos que conocían cada región, sus riesgos sísmicos y de inundación y a sus corredores.</li>"
                    "<li>Liderazgo del segmento en 2022 (9 % de cuota frente al 7,5 % del siguiente).</li>"
                    "<li>Un ratio combinado del 88 %: riesgos bien seleccionados.</li></ul>"
                    "<p>La integración la empujó al centro del reloj: el manual de Madrid eliminó el criterio local (140 clientes industriales "
                    "perdidos, primas de 74 a 60 M€), mientras en autos Mena bajó precios un 9 % para hacer volumen (precio bajo sin costes bajos, "
                    "ratio combinado del 94 % al 101 %).</p>"
                    "<p class=\"reco\">Tequendal pasó de diferenciador enfocado claro a empresa <b>atascada en el medio</b>: ni la más barata ni ya "
                    "la que mejor conoce el riesgo.</p>"
                    "<h4>1.3 Barreras de entrada y lo que queda de ellas</h4>" + T([
                        ["Licencia y capital", "Alta, y más desde 2025", "Protege frente a aseguradoras nuevas, no frente a plataformas que usan la licencia de otra"],
                        ["Conocimiento de suscripción", "Era alta; hoy media", "Técnicos de 22 a 13; el conocimiento se fue a Seguros Cordillera"],
                        ["Relación con corredores", "Era alta; hoy media", "Corredores activos de 900 a 610 tras las agencias y el recorte de comisión"],
                        ["Marca y reputación", "Media", "Los corredores aún «respetan a la gente de Tequendal»; reclamaciones duplicadas (2,1 a 4,4)"],
                        ["Acceso a repartidores vía Motoya", "Baja", "Exclusividad solo hasta junio de 2027; Motoya tiene los datos y el cliente"],
                    ], ["Barrera", "Solidez en 2027", "Evidencia"]) +
                    "<p class=\"reco\">Las barreras que importaban eran personas y relaciones, y la integración las erosionó. Para proteger su "
                    "posición, Tequendal debe reconstruirlas: suscripción decidida en Colombia, corredores recuperados y una relación con Motoya "
                    "que sea más que un contrato que caduca.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="Distancia CAGE, internacionalización y modo de entrada",
             stem="Considerando la decisión que tomó Alcotán en 2022 de crecer en Latinoamérica: <b>2.1</b> Con el modelo más adecuado del curso, "
                  "analiza la distancia entre España y Colombia para una aseguradora como Alcotán y explica qué distancias subestimó el plan "
                  "(40 %). <b>2.2</b> Con la matriz de internacionalización, identifica la estrategia que Alcotán aplicó en la práctica y la que "
                  "conviene al negocio de Tequendal (30 %). <b>2.3</b> ¿Fue una adquisición mayoritaria el modo de entrada adecuado? ¿Debe Alcotán "
                  "comprar ahora el 30 % restante? (30 %).",
             answer="<h4>Estructura</h4><p>Una tabla CAGE con lo que parecía cerca en 2022 y lo que resultó lejos; después la matriz, con la "
                    "estrategia aplicada y la recomendada actividad por actividad; por último, un veredicto sobre el modo de entrada y sobre el "
                    "30 %.</p>"
                    "<h4>2.1 CAGE: cerca sobre el papel, lejos en seguros</h4><p>El marco CAGE de Ghemawat mide la distancia en cuatro dimensiones "
                    "(cultural, administrativa, geográfica y económica); cuanto mayor es, menos viaja la ventaja de la empresa. Hay que leerla para "
                    "la industria: en seguros importan la regulación, la distribución y los riesgos asegurados.</p>" + T([
                        ["Cultural", "Mismo idioma, socios españoles ya presentes",
                         "Cultura de corredor, no de agente; decisiones cerca del corredor; «el agente es el asesor» no viajó"],
                        ["Administrativa", "Tratado de inversiones, supervisor respetado",
                         "Otro supervisor y otras normas: factura electrónica, datos del SOAT, más capital en 2025 (40 M€)"],
                        ["Geográfica", "Vuelo directo Madrid-Bogotá",
                         "Seis o siete horas de diferencia; riesgos que España no tiene (terremotos, inundaciones); comité mensual en Madrid"],
                        ["Económica", "Mercado en crecimiento, primas del 3 % del PIB frente al 5,5 %",
                         "Rentas más bajas y muchas motos: el crecimiento está en el SOAT y los repartidores, no en el coche familiar y el hogar que Alcotán conoce"],
                    ], ["Distancia", "Lo que parecía cerca en 2022", "Lo que resultó lejos"]) +
                    "<p class=\"reco\">El plan midió la distancia por el idioma. La distancia real era administrativa y económica: otro canal, otra "
                    "regulación y otros riesgos. La ventaja de Alcotán (agentes exclusivos y una cartera española de autos y hogar) era justo lo que "
                    "no viajaba.</p>"
                    "<h4>2.2 La matriz de internacionalización</h4><p>La matriz cruza la <b>presión por reducir costes</b> con la <b>presión por "
                    "adaptarse localmente</b>: estrategia internacional (ambas bajas: replicar el modelo de casa y decidir en casa), estandarización "
                    "global (costes altos), multidoméstica (adaptación alta) y transnacional (ambas altas: centralizar lo que da escala y adaptar lo "
                    "que ve el cliente).</p><ul>"
                    "<li><b>Lo que aplicó Alcotán: una estrategia internacional.</b> Manual español, sistema informático español, comité de "
                    "reaseguro en Madrid, agencias al estilo español y un consejero delegado español: el modelo de casa copiado y controlado desde "
                    "Valladolid.</li>"
                    "<li><b>Lo que necesita el negocio: transnacional.</b> La presión por adaptación es alta (regulación, corredores, riesgos "
                    "locales, SOAT, repartidores); la presión por costes es alta en pocas actividades (reaseguro, capital, gestión de inversiones). "
                    "Evidencia: la única actividad centralizada que ahorró fue el reaseguro (7 M€); todo intento de estandarizar el lado del "
                    "cliente fracasó (informática −6 M€, agencias, manual).</li></ul>"
                    "<p class=\"reco\">Centralizar en el grupo la compra de reaseguro, el capital y las inversiones; dejar en Bogotá producto, "
                    "suscripción, precios, siniestros y distribución.</p>"
                    "<h4>2.3 El modo de entrada</h4><p>Los modos de entrada van de la exportación y las licencias a las alianzas, las empresas "
                    "conjuntas, las adquisiciones y las filiales creadas desde cero, y cambian control por rapidez y riesgo. En seguros la "
                    "adquisición suele ser la mejor entrada: compra la licencia, los corredores y un conocimiento local que costaría una década "
                    "construir. Un 70 % daba el control y mantenía implicada a la familia fundadora. El error no fue el modo sino la integración: "
                    "Alcotán compró conocimiento local y luego lo sustituyó por el suyo.</p>"
                    "<ul><li><b>A favor de comprar ya el 30 %</b>: control total, sin conflictos con el minoritario, el 100 % de la recuperación.</li>"
                    "<li><b>En contra</b>: 75 M€ más en un negocio que rinde un 2,6 % sobre lo ya invertido; la familia es uno de los pocos lazos con "
                    "los corredores; la asamblea debe aprobar el capital y el ambiente es contrario.</li></ul>"
                    "<p class=\"reco\">El modo de entrada fue razonable; no hay que comprar el 30 % ahora. Conviene negociar con la familia aplazar "
                    "la venta dos años a cambio de un precio ligado a resultados, y mantener a Lucía Echeverri en el consejo como puente con los "
                    "corredores.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Prima de adquisición, sinergias y riesgos de integración",
             stem="Sobre la adquisición de Tequendal en 2023: <b>3.1</b> Con el modelo aprendido en el curso, calcula el valor que pagó Alcotán "
                  "por Tequendal, la prima sobre su valor independiente y si las sinergias de la memoria la justificaban (40 %). <b>3.2</b> Con las "
                  "cifras reales de 2026, evalúa si la adquisición ha creado o destruido valor y qué rentabilidad obtiene Alcotán (30 %). "
                  "<b>3.3</b> Identifica los riesgos de integración que se materializaron y explica cómo debió gestionarse la integración (30 %).",
             answer="<h4>Estructura</h4><p>El puente de sinergias dos veces, con la memoria y con la realidad; después la rentabilidad del dinero "
                    "de Alcotán; por último, los riesgos de la lista del curso que se cumplieron y la integración que los habría evitado.</p>"
                    "<h4>3.1 El puente de sinergias de la memoria</h4><p>Una adquisición solo crea valor si las sinergias, netas de costes de "
                    "integración, valen más que la prima pagada: valor para el comprador = valor independiente + valor actual de las sinergias − "
                    "costes de integración. Las sinergias se valoran como una renta perpetua (S ÷ r) después de impuestos. Cifras para el 100 % de "
                    "Tequendal, r = 12 %.</p>" + WORK(
                        STEP("Precio pagado por el 100 %", "210 M€ compraron el 70 %.", calc=["Valor implícito: 210 / 0,70 = 300 M€",
                                                                                              "Precio sobre valor contable: 300 / 150 = 2,0 veces",
                                                                                              "PER pagado: 300 / 18 = 16,7 veces"]),
                        STEP("Valor independiente y prima", "Las aseguradoras colombianas cotizan a unas 12 veces beneficio.",
                             calc=["Valor independiente: 18 × 12 = 216 M€", "Prima: 300 − 216 = 84 M€", "Prima en %: 84 / 216 = 39 %"]),
                        STEP("Sinergias prometidas", "22 M€ al año antes de impuestos, como renta perpetua al 12 %.",
                             calc=["Después de impuestos: 22 × 0,65 = 14,3 M€ al año", "Valor actual: 14,3 / 0,12 = 119 M€",
                                   "Puente: 216 + 119 − 25 = 310 M€"],
                             r="310 M€ de valor frente a un precio de 300 M€: sobre el papel la operación creaba solo 10 M€.")) +
                    "<p class=\"reco\">La prima del 39 % (por encima del 30 % habitual) solo se justificaba si llegaban <b>todas</b> las sinergias a "
                    "tiempo y la integración no costaba más de lo previsto. El margen de seguridad era del 3 % del precio: una operación frágil "
                    "desde el primer día.</p>"
                    "<h4>3.2 El puente con las cifras de 2026</h4>" + WORK(
                        STEP("Sinergias conseguidas", "El reaseguro funcionó, la informática fue al revés, siniestros apenas se movió (Anexo 1).",
                             calc=["Sinergias 2026: 7 − 6 + 1 = 2 M€", "Después de impuestos: 2 × 0,65 = 1,3 M€",
                                   "Valor actual: 1,3 / 0,12 = 10,8 M€"]),
                        STEP("Valor para el comprador hoy", "El mismo valor independiente, con sinergias y costes de integración reales.",
                             calc=["Puente: 216 + 10,8 − 48 = 178,8 M€", "Valor destruido: 300 − 178,8 = 121,2 M€"]),
                        STEP("Rentabilidad del dinero de Alcotán", "Su parte del beneficio de 2026 sobre los 210 M€ y los 28 M€ de ampliación.",
                             calc=["Dinero invertido: 210 + 28 = 238 M€", "Parte del beneficio: 8,9 × 0,70 = 6,2 M€",
                                   "Rentabilidad: 6,2 / 238 = 2,6 %"],
                             r="Un 2,6 % frente al 12 % prometido y exigido.")) +
                    "<p class=\"reco\">La adquisición ha <b>destruido valor</b>: unos 121 M€ para el 100 %, unos 85 M€ para el 70 % de Alcotán. La "
                    "oferta de Grupo Sabana (150 M€ frente a 238 M€ invertidos) pone precio a esa pérdida.</p>"
                    "<h4>3.3 Riesgos de integración que se cumplieron</h4><ul>"
                    "<li><b>Financieros</b>: una prima alta apoyada en sinergias optimistas, la mayor de ellas la informática (8 M€), que era la más arriesgada.</li>"
                    "<li><b>Tecnológicos</b>: el proyecto Puente, 31 M€ frente a 14 M€, dos sistemas en paralelo.</li>"
                    "<li><b>Culturales</b>: una mutua de agentes absorbiendo una aseguradora de corredores; las agencias enfrentaron a Alcotán con los corredores (de 900 a 610).</li>"
                    "<li><b>Personas</b>: el comprador perdió lo que había pagado: 9 de 22 técnicos, rotación del 8 % al 21 %.</li>"
                    "<li><b>Competidores</b>: Seguros Cordillera se quedó con las personas y con los clientes.</li></ul>"
                    "<p>Cómo debió gestionarse: integrar de forma <b>selectiva</b>. Absorber solo lo que da escala (reaseguro, inversiones, "
                    "capital) y preservar lo que crea el valor (suscripción, corredores, siniestros, y la informática hasta una migración probada); "
                    "retener a las personas clave con planes de permanencia; poner al frente a un directivo local y fijar objetivos de beneficio y "
                    "capital, no de primas.</p>"
                    "<p class=\"reco\">Alcotán compró un especialista y lo integró como una sucursal. La lección vale para la decisión que viene: "
                    "elija la opción que elija, Tequendal debe dirigirse como una compañía con criterio propio, no como una territorial.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida de las líneas de Tequendal",
             stem="Considerando las cuatro líneas de negocio de Tequendal: <b>4.1</b> Identifica el modelo de cartera más adecuado del curso, "
                  "explícalo y sitúa en él cada línea con los datos del Anexo 2 (45 %). <b>4.2</b> Recomienda una estrategia para cada línea, con "
                  "especial atención al SOAT (35 %). <b>4.3</b> ¿En qué etapa del ciclo de vida está cada mercado? (20 %).",
             answer="<h4>Estructura</h4><p>La matriz BCG con los cálculos de cada posición, la matriz en una tabla, una estrategia por línea "
                    "coherente con el dinero que genera o consume cada una y el ciclo de vida como comprobación del eje de crecimiento.</p>"
                    "<h4>4.1 La matriz BCG</h4><p>La matriz del Boston Consulting Group sitúa cada negocio según el <b>crecimiento del mercado</b> "
                    "(su atractivo y la caja que necesita) y la <b>cuota de mercado relativa</b> (cuota propia sobre la del mayor competidor, "
                    "indicador de ventaja en costes y generación de caja). La línea divisoria del crecimiento es la media del mercado, el 6 %; la de "
                    "la cuota relativa, 1.</p>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Tequendal sobre la del mayor competidor (Anexo 2).",
                             calc=["Autos: 6,0 / 15,0 = 0,40", "SOAT: 11,0 / 19,0 = 0,58", "Pymes: 9,0 / 7,5 = 1,20",
                                   "Rueda Segura: 3,0 / 25,0 = 0,12"]),
                        STEP("Resultado técnico por línea", "Primas × (1 − ratio combinado), 2026.",
                             calc=["Autos: 128 × (1 − 101 %) = −1,28 M€", "SOAT: 72 × (1 − 113 %) = −9,36 M€",
                                   "Pymes: 60 × (1 − 88 %) = 7,20 M€", "Rueda Segura: 22 × (1 − 104 %) = −0,88 M€",
                                   "Total: −1,28 − 9,36 + 7,20 − 0,88 = −4,32 M€"],
                             r="Solo una línea gana dinero; el SOAT por sí solo pierde más de lo que gana pymes.")) + T([
                        ["Crecimiento alto (más del 6 %)", "<b>Estrella</b>: pymes y daños (7 %, 1,20)",
                         "<b>Dilemas</b>: SOAT (8 %, 0,58) y Rueda Segura (45 %, 0,12)"],
                        ["Crecimiento bajo (menos del 6 %)", "<b>Vacas lecheras</b>: ninguna", "<b>Perros</b>: autos (3 %, 0,40)"],
                    ], ["", "Cuota relativa alta (más de 1)", "Cuota relativa baja (menos de 1)"]) +
                    "<p class=\"reco\">Una cartera débil: ninguna vaca lechera que financie al resto, una estrella que la integración encogió "
                    "(primas de 74 a 60 M€ con su mercado creciendo un 7 %) y dos dilemas que pierden dinero.</p>"
                    "<h4>4.2 Una estrategia para cada línea</h4><ul>"
                    "<li><b>Pymes y daños (estrella): invertir.</b> Devolver a Bogotá la autoridad de suscripción, reconstruir el equipo (de 13 a "
                    "22) y recuperar los 140 clientes industriales a través de los corredores. Gana un 12 % de margen y será la vaca lechera cuando "
                    "su mercado madure.</li>"
                    "<li><b>Rueda Segura (dilema): invertir de forma selectiva.</b> Crece un 45 % pero la cuota es del 3 %: solo compensa con una "
                    "tarificación basada en datos que baje el ratio combinado del 104 % por debajo del 100 % (pregunta 5).</li>"
                    "<li><b>SOAT (un dilema que se comporta como un perro): salir.</b> Cuota relativa de 0,58 sin camino al liderazgo, una tarifa "
                    "que Tequendal no fija y un fraude que no controla; pierde 9,4 M€ y retiene 25 M€ de capital. Dejar de renovar y liquidar la "
                    "cartera en 2027 y 2028. El argumento de que trae clientes no se sostiene cuando se vende en gasolineras y por corredores que "
                    "colocan el resto en otra parte.</li>"
                    "<li><b>Autos (perro): cosechar y subir precios.</b> No perseguir volumen frente a los bancos; recuperar precios y el modelo de "
                    "siniestros para bajar el ratio combinado del 98 %, y mantenerlo como producto que los corredores necesitan para sus clientes "
                    "pymes.</li></ul>"
                    "<h4>4.3 Ciclo de vida</h4><ul>"
                    "<li><b>Autos: madurez</b> (crece un 3 %, pocos compradores nuevos, competencia en precio).</li>"
                    "<li><b>SOAT: madurez</b>, con un crecimiento que viene del número de motos, no de demanda nueva; precio regulado.</li>"
                    "<li><b>Pymes y daños: crecimiento</b>, a medida que el seguro se extiende entre las pequeñas empresas (7 %).</li>"
                    "<li><b>Rueda Segura: introducción pasando a crecimiento</b> (45 %; el producto y su tarifa aún se están definiendo).</li></ul>"
                    "<p class=\"reco\">El ciclo de vida confirma la matriz: el futuro de Tequendal está en los dos mercados que crecen, pymes y "
                    "repartidores, y ahí debe poner Camila el capital que libere el SOAT.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR: Rueda Segura y Motoya",
             stem="Considerando el acuerdo entre Tequendal y Motoya: <b>5.1</b> Con los modelos de negocio digitales del MIT CISR, identifica la "
                  "posición de Tequendal en Rueda Segura y justifícala con evidencias del caso (35 %). <b>5.2</b> Calcula la economía de Rueda "
                  "Segura por repartidor asegurado hoy, con tarificación por datos y con las condiciones de Ampara, y explica lo que muestran "
                  "(35 %). <b>5.3</b> ¿Qué debe proponer Tequendal a Motoya antes de junio de 2027? (30 %).",
             answer="<h4>Estructura</h4><p>El modelo y el cuadrante; después los números por repartidor en tres escenarios; por último, una "
                    "propuesta que se deriva de ambos.</p>"
                    "<h4>5.1 El modelo y la posición de Tequendal</h4><p>El modelo del MIT CISR clasifica los modelos de negocio digitales con dos "
                    "ejes: el <b>conocimiento del cliente final</b> (parcial o completo) y el <b>diseño del negocio</b> (una cadena de valor que la "
                    "empresa controla o un ecosistema de socios). Cuatro modelos: <b>Proveedor</b> (cadena de valor, conocimiento parcial, vende a "
                    "través de otros), <b>Omnicanal</b> (cadena de valor, conocimiento completo), <b>Productor modular</b> (ecosistema, conocimiento "
                    "parcial: un producto que se enchufa en plataformas ajenas) e <b>Impulsor del ecosistema</b> (ecosistema, conocimiento "
                    "completo: dirige la plataforma y a sus socios).</p>"
                    "<p>En Rueda Segura, Tequendal es un <b>Productor modular</b>:</p><ul>"
                    "<li>Su cobertura es un módulo dentro de la aplicación de Motoya, que se paga con la cuota semanal; el repartidor ve a Motoya, "
                    "no a Tequendal.</li>"
                    "<li>Motoya tiene el cliente y los datos (kilómetros, horas, zonas); Tequendal cobra a todos la misma tarifa.</li>"
                    "<li>La plataforma puede cambiar de módulo: la exclusividad acaba en junio de 2027 y Ampara se ha ofrecido a sustituirlo.</li></ul>"
                    "<p>Motoya es el <b>Impulsor del ecosistema</b>: dirige la plataforma donde los repartidores financian, pagan y se aseguran.</p>"
                    "<h4>5.2 Economía por repartidor</h4>" + WORK(
                        STEP("Hoy", "Prima media de 260 €; siniestralidad del 70 %, comisión de Motoya del 30 %, costes propios del 4 %.",
                             f="resultado por repartidor = prima × (1 − siniestralidad − comisión − costes propios)",
                             calc=["Hoy: 260 × (1 − 0,70 − 0,30 − 0,04) = −10,4 €",
                                   "Toda la línea: 0,085 M repartidores × −10,4 € = −0,9 M€"]),
                        STEP("Con tarificación por datos", "Tarifa individual con los datos de Motoya; supuesto: la siniestralidad baja al 60 %.",
                             calc=["Con datos: 260 × (1 − 0,60 − 0,30 − 0,04) = 15,6 €",
                                   "Con 300.000 repartidores: 0,30 M × 15,6 € = 4,7 M€"]),
                        STEP("Con las condiciones de Ampara", "Tarifa con datos, pero comisión del 35 %.",
                             calc=["Condiciones Ampara: 260 × (1 − 0,60 − 0,35 − 0,04) = 2,6 €"],
                             r="Los datos valen 26 € por repartidor (de −10,4 a 15,6); una comisión del 35 % entregaría casi todo a la plataforma.")) +
                    "<p class=\"reco\">El valor de Rueda Segura está en los datos, y los datos son de Motoya. Un proveedor de módulos sin datos solo "
                    "compite en comisión, una carrera que Tequendal pierde.</p>"
                    "<h4>5.3 La propuesta a Motoya</h4><ul>"
                    "<li><b>Compartir datos y resultado</b>, no solo la prima: una comisión base menor (por ejemplo, el 28 %) más una parte del "
                    "beneficio técnico, para que Motoya gane cuando sus repartidores sean más seguros.</li>"
                    "<li><b>Construir juntos la tarifa</b>: un equipo conjunto, una conexión de datos sencilla al margen del sistema central español "
                    "y un piloto con 10.000 repartidores antes de extenderlo (una prueba lean con un umbral claro: siniestralidad por debajo del "
                    "62 % en seis meses).</li>"
                    "<li><b>Añadir lo que Ampara no tiene</b>: una red de talleres y clínicas para repartidores (el modelo de siniestros de "
                    "Alcotán, que no funcionó en coches, encaja en motos) y pago rápido de los días perdidos.</li>"
                    "<li><b>Un acuerdo más largo</b> (cinco años) a cambio, con objetivos para las dos partes.</li></ul>"
                    "<p class=\"reco\">Tequendal no debe intentar ser el impulsor del ecosistema, que es el sitio de Motoya, sino el mejor módulo "
                    "dentro de él: la aseguradora que tarifica a los repartidores con datos y los atiende más rápido. Si el acuerdo lleva la "
                    "siniestralidad al 60 %, Rueda Segura será la próxima estrella; si no, mejor dejar caducar la exclusividad que aceptar el 35 %.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Mapa de grupos de interés y el propósito de una mutua",
             stem="Teniendo en cuenta que Alcotán es una mutua propiedad de sus asegurados: <b>6.1</b> Identifica los grupos de interés de la "
                  "decisión sobre Tequendal y sitúalos en el modelo más adecuado del curso (40 %). <b>6.2</b> ¿Es coherente el plan latinoamericano "
                  "con el propósito de una mutua? Apoya tu respuesta en cifras del caso (35 %). <b>6.3</b> ¿Puede el negocio de Tequendal con los "
                  "repartidores crear valor compartido? (25 %).",
             answer="<h4>Estructura</h4><p>Un mapa de grupos de interés en la matriz poder–interés de Mendelow con una acción para cada grupo; "
                    "después el propósito de una mutua y las cifras que contrastan el plan con él; por último, el valor compartido con los "
                    "repartidores.</p>"
                    "<h4>6.1 Grupos de interés en la matriz poder–interés</h4><p>Los grupos de interés son quienes influyen en la decisión o se ven "
                    "afectados por ella. La matriz de Mendelow los sitúa por <b>poder</b> e <b>interés</b>: gestionar de cerca a quien tiene ambos, "
                    "mantener satisfecho al poderoso con menos interés, mantener informado al interesado con poco poder y vigilar al resto.</p>" + T([
                        ["Asamblea de delegados y consejeros elegidos por los mutualistas (Anselmo Gil)", "Alto", "Alto", "Gestionar de cerca: aprueban el capital en marzo"],
                        ["Rosa Villalba y la dirección de Valladolid", "Alto", "Alto", "Gestionar de cerca: pactar los números antes del consejo"],
                        ["Supervisor colombiano", "Alto", "Medio", "Mantener satisfecho: capital, reclamaciones (4,4), salida del SOAT"],
                        ["Familia Echeverri (30 %)", "Medio", "Alto", "Gestionar de cerca: su derecho de venta y su lazo con los corredores"],
                        ["Corredores (85 % de las primas)", "Medio", "Alto", "Informar y recuperar: comisiones, rapidez de decisión"],
                        ["Motoya", "Medio", "Alto", "Negociar: la exclusividad acaba en junio de 2027"],
                        ["Empleados y técnicos de Tequendal", "Bajo", "Alto", "Mantener informados: permanencia, autoridad local"],
                        ["Grupo Sabana", "Medio", "Medio", "Mantener satisfecho: su oferta vence el 28 de febrero"],
                        ["Repartidores y clientes pymes", "Bajo", "Medio", "Vigilar: servicio, siniestros pagados a tiempo"],
                    ], ["Grupo de interés", "Poder", "Interés", "Acción"]) +
                    "<h4>6.2 El plan y el propósito de una mutua</h4><p>Una mutua existe para dar a sus mutualistas un buen seguro a un coste justo "
                    "a largo plazo; no tiene accionistas que exijan crecer. Crecer fuera es coherente con ese propósito solo si hace la mutua más "
                    "fuerte para sus mutualistas: más diversificación, más escala en reaseguro y una rentabilidad al menos igual a la que el dinero "
                    "obtendría en casa.</p>" + WORK(
                        STEP("Lo que han cedido los mutualistas", "Retorno por mutualista, antes y después del recorte.",
                             calc=["Retorno 2025: 30 / 1,9 = 15,8 € por mutualista", "Retorno 2026: 15 / 1,9 = 7,9 € por mutualista"]),
                        STEP("Cuánto de la mutua está en Colombia", "Dinero pagado y gastado frente a 1.450 M€ de fondos propios.",
                             calc=["Dinero en Colombia: 238 + 48 = 286 M€", "Peso en fondos propios: 286 / 1.450 = 19,7 %"],
                             r="Casi una quinta parte de los fondos propios de los mutualistas, rindiendo un 2,6 %.")) +
                    "<ul><li><b>A favor de la coherencia</b>: diversificar frente a la guerra de precios de autos en España; ahorro de reaseguro "
                    "(7 M€); una mutua puede mirar a más largo plazo que una aseguradora cotizada.</li>"
                    "<li><b>En contra</b>: solvencia del 228 % al 196 %; el retorno a la mitad; las cuentas aprobadas con solo el 61 %; el plan se "
                    "justificó en primas, un objetivo de crecimiento, no en valor para los mutualistas.</li></ul>"
                    "<p class=\"reco\">Tal como se ejecutó, el plan se alejó del propósito. Solo será coherente si se reformula en términos de los "
                    "mutualistas: una rentabilidad superior al 12 % sobre el dinero en Colombia, un techo de capital y una fecha para comprobarlo.</p>"
                    "<h4>6.3 Valor compartido con los repartidores</h4><p>Crear valor compartido es generar valor económico resolviendo un "
                    "problema social. Los repartidores son trabajadores jóvenes e informales que pierden sus ingresos si les roban la moto o se "
                    "lesionan.</p><ul>"
                    "<li><b>Valor social</b>: cobertura de ingresos perdidos y robo por unos 5 € a la semana para 85.000 personas con poco acceso al seguro.</li>"
                    "<li><b>Valor económico</b>: un mercado que crece un 45 %, y una tarifa por datos que premia conducir con prudencia reduce a la "
                    "vez accidentes y siniestros.</li>"
                    "<li><b>Condición</b>: precios transparentes, siniestros rápidos y no vender coberturas innecesarias; las reclamaciones ya son "
                    "4,4 por cada 10.000 pólizas.</li></ul>"
                    "<p class=\"reco\">Sí: Rueda Segura es la parte de Tequendal más cercana al origen de la mutua, el seguro de los que trabajan en "
                    "la carretera, y el argumento que Camila puede usar ante los delegados.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Las 7S de McKinsey, sistemas de control y liderazgo de la integración",
             stem="Centrándote en cómo ha dirigido Alcotán Tequendal desde 2023: <b>7.1</b> Con el modelo más adecuado del curso, diagnostica por "
                  "qué fracasó la integración y qué debe cambiar (50 %). <b>7.2</b> Evalúa el sistema de planificación y control aplicado a "
                  "Tequendal y propón uno mejor (25 %). <b>7.3</b> ¿Qué tipo de liderazgo debe ejercer Camila Restrepo? (25 %).",
             answer="<h4>Estructura</h4><p>Las 7S en una tabla, lo actual frente a lo necesario, con una línea sobre su encaje; después el sistema "
                    "de control, del centro de responsabilidad equivocado al adecuado; por último, el liderazgo, ligado a su posición entre Bogotá y "
                    "Valladolid.</p>"
                    "<h4>7.1 Las 7S de McKinsey</h4><p>El modelo de las 7S sostiene que una estrategia solo funciona si siete elementos tiran en la "
                    "misma dirección: tres duros (estrategia, estructura, sistemas) y cuatro blandos (valores compartidos, estilo, personal, "
                    "habilidades). En Tequendal todos tiraban hacia «ser una sucursal española», contra un negocio que necesitaba criterio local.</p>" + T([
                        ["Estrategia", "Crecer en primas; copiar el modelo español", "Especialista rentable: pymes, repartidores con datos; salir del SOAT"],
                        ["Estructura", "País dependiente de los comités funcionales de Madrid; siniestros de más de 15.000 € a Madrid",
                         "Tequendal como compañía con autoridad propia; Alcotán se queda reaseguro, capital e inversiones"],
                        ["Sistemas", "Migración Puente; informe mensual de primas y agencias", "Mantener el sistema de Tequendal con conexiones sencillas; informar de beneficio y capital"],
                        ["Valores compartidos", "«El agente es el asesor»", "El valor de servicio de la mutua, traducido a corredores y repartidores"],
                        ["Estilo", "Decisiones en comités mensuales en Madrid", "Decisiones cerca del corredor, en días"],
                        ["Personal", "Consejero delegado expatriado; rotación del 21 %", "Dirección local; plan de permanencia para los técnicos"],
                        ["Habilidades", "Autos y hogar en España, agentes", "Suscripción regional, gestión de corredores, tarificación con datos"],
                    ], ["S", "2023 a 2026", "Lo necesario"]) +
                    "<p class=\"reco\">Las 7S eran coherentes entre sí, pero con la estrategia equivocada. Camila debe cambiar primero las S duras "
                    "(autoridad, objetivos, sistemas) y conservar las S blandas de la antigua Tequendal que los corredores aún respetan.</p>"
                    "<h4>7.2 Planificación y control</h4><p>El sistema de control fija de qué responde cada directivo y lo mide. Tequendal se "
                    "dirigió como un <b>centro de ingresos</b> (primas, el 70 % del bonus) cuando es un <b>centro de beneficio e inversión</b>: su "
                    "director decide precios, riesgos y capital, así que debe responder de ellos.</p><ul>"
                    "<li><b>Lo que falló</b>: un objetivo de volumen llevó a la rebaja del 9 % y al 101 % de ratio combinado en autos; el capital y "
                    "la solvencia no eran objetivo de nadie; el informe mostraba actividad, no resultados.</li>"
                    "<li><b>Lo que hay que implantar</b>: objetivos de ratio combinado, rentabilidad del capital y solvencia; un bonus repartido entre "
                    "beneficio (40 %), ratio combinado (30 %) e indicadores de corredores y clientes (30 %); un cuadro de mando trimestral al consejo; "
                    "puntos de control en fechas pactadas de antemano.</li></ul>"
                    "<h4>7.3 Liderazgo</h4><p>Camila necesita un <b>liderazgo transformacional</b> hacia Tequendal, para devolver el orgullo y "
                    "recuperar a corredores y técnicos (construyó el negocio y se fue por la integración: su vuelta ya es un mensaje), combinado con "
                    "un lado <b>transaccional</b> claro hacia Valladolid: números, fechas y compromisos que el consejo pueda comprobar. Necesita "
                    "además el gobierno a su favor: dependencia directa de Larrauri, que ya tiene, y voz para Tequendal en las decisiones de "
                    "reaseguro y capital.</p>"
                    "<p class=\"reco\">La integración fracasó porque Alcotán dirigió una aseguradora de corredores con la estructura, los sistemas y "
                    "las personas de una mutua de agentes. El liderazgo de Camila debe volver a hacer colombiana a Tequendal y, a la vez, hacerla "
                    "responder ante la mutua en los términos que la mutua entiende: beneficio, capital y fechas.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030",
             stem="A partir de la situación descrita en el caso y de todo lo aprendido en el curso: <b>8.1</b> ¿Cuál es tu recomendación final a "
                  "Camila Restrepo para el consejo del 26 de enero de 2027? Haz una propuesta cualitativa y cuantitativa para Tequendal en el "
                  "periodo 2027 a 2030 (80 %). <b>8.2</b> Identifica los principales riesgos de tu plan y los indicadores que deben seguir el "
                  "consejo y la asamblea (20 %).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase; el diagnóstico que la sostiene; el plan en cuatro ejes; los números "
                    "frente a la oferta de Grupo Sabana; los riesgos y un cuadro de mando.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Mantener el 70 %, no comprar ahora el 30 % y reenfocar Tequendal como especialista "
                    "rentable en pymes y repartidores: salir del SOAT, subir precios en autos y devolver la autoridad a Bogotá, con un punto de "
                    "control a finales de 2028 en el que Alcotán vende si no se cumplen los números.</p>"
                    "<p><b>Diagnóstico</b>: dos segmentos atractivos en una industria que no lo es; una estrella encogida y un SOAT que pierde "
                    "9,4 M€; unos 85 M€ de valor destruido; un fallo de implantación más que de mercado.</p>"
                    "<p><b>El plan, en cuatro ejes</b>:</p><ol>"
                    "<li><b>Cartera</b>: liquidar el SOAT en 2027 y 2028 y liberar 25 M€ de capital; llevar autos a un ratio combinado del 97 %; "
                    "crecer en pymes un 12 % anual.</li>"
                    "<li><b>Repartidores</b>: un nuevo acuerdo con Motoya sobre datos y resultado compartido; 300.000 repartidores en 2030 con un "
                    "ratio combinado del 94 %.</li>"
                    "<li><b>Organización</b>: reparto transnacional (reaseguro y capital en el grupo; todo lo demás en Bogotá); parar Puente; "
                    "cerrar las agencias no rentables y devolver la comisión a los corredores.</li>"
                    "<li><b>Personas y control</b>: volver a 22 técnicos, planes de permanencia y objetivos de beneficio y capital.</li></ol>"
                    "<h4>Los números</h4><p>Supuestos: primas de autos estables en 128 M€; pymes crece un 12 % anual desde 60 M€; 260 € por "
                    "repartidor; ingresos financieros de 22 M€ en 2030; impuesto del 35 %.</p>" + WORK(
                        STEP("Primas en 2030", "Cuatro años de crecimiento en pymes; SOAT a cero.",
                             calc=["Factor de crecimiento: 1,12 × 1,12 × 1,12 × 1,12 = 1,574",
                                   "Pymes: 60 × 1,574 = 94,4 M€",
                                   "Rueda Segura: 0,30 M repartidores × 260 € = 78,0 M€",
                                   "Total: 128 + 94,4 + 78,0 = 300,4 M€"]),
                        STEP("Resultado técnico en 2030", "Primas × (1 − ratio combinado objetivo): 97 %, 88 %, 94 %.",
                             calc=["Autos: 128 × 3 % = 3,8 M€", "Pymes: 94,4 × 12 % = 11,3 M€",
                                   "Rueda Segura: 78,0 × 6 % = 4,7 M€", "Total: 3,8 + 11,3 + 4,7 = 19,8 M€"]),
                        STEP("Beneficio neto y parte de Alcotán", "Sumar ingresos financieros y restar impuestos.",
                             calc=["Antes de impuestos: 19,8 + 22 = 41,8 M€", "Beneficio neto: 41,8 × 0,65 = 27,2 M€",
                                   "El 70 % de Alcotán: 27,2 × 0,70 = 19,0 M€"]),
                        STEP("Frente a la oferta", "Vender hoy da 150 M€; quedarse supone renunciar a ellos. Los 238 M€ ya invertidos están hundidos.",
                             calc=["Sobre los 150 M€ que se dejan: 19,0 / 150 = 12,7 %",
                                   "Si se compra el 30 %: 27,2 / (150 + 75) = 12,1 %"],
                             r="Quedarse supera el 12 % exigido si el plan se cumple, con poco margen; comprar el 30 % añade riesgo "
                               "casi sin rentabilidad adicional.")) +
                    "<p>El objetivo del 20 % de primas desaparece: con España creciendo un 2 % anual (unos 2.251 M€), Latinoamérica sería cerca "
                    "del 12 % del grupo en 2030, suficiente si gana su rentabilidad.</p>"
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>Motoya firma con Ampara</b>: Rueda Segura desaparece y el beneficio de 2030 cae 4,7 M€ antes de impuestos; preparar una "
                    "segunda plataforma socia.</li>"
                    ""
                    "<li><b>La asamblea rechaza capital</b>: el plan no necesita capital nuevo; hay que decirlo.</li>"
                    "<li><b>Peso colombiano y tipos de interés</b>: mueven los ingresos financieros y el beneficio en euros.</li></ul>" + T([
                        ["Ratio combinado", "101,5 %", "Menos del 97 %", "Cerca del 93 %"],
                        ["Beneficio neto (M€)", "8,9", "Más de 18", "27"],
                        ["Rentabilidad sobre los 150 M€ a los que se renuncia", "4,1 %", "Más del 8 %", "Más del 12 %"],
                        ["Ratio de solvencia", "128 %", "Más del 150 %", "Más del 160 %"],
                        ["Corredores activos", "610", "800", "900"],
                        ["Repartidores asegurados", "85.000", "180.000", "300.000"],
                        ["Rotación de técnicos", "21 %", "Menos del 12 %", "Menos del 8 %"],
                    ], ["Indicador", "2026", "Control, finales de 2028", "Objetivo 2030"]) +
                    "<p class=\"reco\">Si a finales de 2028 el ratio combinado supera el 97 % o el beneficio no llega a 18 M€, Alcotán debe vender, con "
                    "una Tequendal más sana que valdrá más de 150 M€. Cada trimestre, una página con estas siete líneas.</p>"),
    ],
)

CASES = [N11]
