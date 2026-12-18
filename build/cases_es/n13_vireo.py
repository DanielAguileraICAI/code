"""Caso nuevo tipo examen qz-n13 (kind="new"): Vireo, un fabricante de zapatillas de Elche, escrito como el último simulacro completo antes del final.
Toca las preguntas que más salieron en el curso y en el final del curso pasado: cinco fuerzas, Bowman y VRIO; PESTEL y DAFO;
BCG con números; integración vertical y fabricar o comprar; estrategia internacional, CAGE, modos de entrada y una adquisición; ESG,
greenwashing y economía circular; MIT CISR; el plan integrador con un cuadro de mando. Enunciado con el formato del caso de clase
Termoibérica y ocho preguntas con el formato del examen final del curso pasado (Veritas). Las respuestas modelo se escriben como líneas
simples, tal como se teclean en la caja de texto del examen. Empresas, personas y cifras ficticias; cada número de una respuesta modelo
sale del enunciado y sus anexos.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

L = lambda *xs: "<ul>" + "".join("<li>%s</li>" % x for x in xs) + "</ul>"   # one typed line per element


N13 = dict(
    id="qz-n13", kind="new", order=13,
    title="Vireo: zapatillas de Elche en una encrucijada",
    toc="Vireo (último simulacro)",
    top=[3, 4, 6, 7, 8, 9, 10],
    meta="Todo el curso en un caso, 10 puntos, unas 3 horas",
    card=dict(sector="Calzado", type="Todo el curso: estrategia, crecimiento, internacional, sostenibilidad, digital",
              brief="Una fábrica de Elche convertida en marca de zapatillas sostenibles vende más cada año pero gana menos; su alegación "
                    "“neutro en carbono” ya es ilegal y tres vías hacia Estados Unidos esperan decisión.",
              ask="¿Qué debe ser Vireo en 2030 y cuáles de las propuestas que el consejo tiene sobre la mesa debe aceptar?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Caso Vireo, caso docente ficticio",
             title="Vireo: zapatillas de Elche en una encrucijada", sub="Caso sobre estrategia competitiva, crecimiento, sostenibilidad y negocio digital"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final "
           "del curso pasado.",
    context=[
        "<h4>1. Vireo: de taller para otros a marca propia</h4>",
        "<p>Vicente Pastor abrió Calzados Pastor en Elche, la capital del calzado español, en 1979. Durante treinta años la empresa fabricó "
        "zapatos de piel de mujer para otros: primero para grandes almacenes y, desde los años noventa, para los grandes grupos de moda, que "
        "los vendían con sus propias marcas. En 2008 fabricaba 1,6 millones de pares al año con 600 trabajadores. No tenía marca, no sabía "
        "quién llevaba sus zapatos y ganaba un margen neto del 3%. En 2009 dos de sus tres clientes se llevaron sus pedidos a Asia y las "
        "ventas cayeron un 35% en un solo año.</p>",
        "<p>Ese año volvió a Elche Laura Pastor, la hija de Vicente. Era ingeniera industrial y había pasado seis años en desarrollo de "
        "producto en una multinacional de ropa deportiva en Alemania. Su propuesta fue dejar de ser solo una fábrica para otros y lanzar una "
        "marca: zapatillas urbanas cómodas, hechas en Elche, con materiales que hicieran menos daño. Vireo se lanzó en 2011 con tres modelos "
        "a 95 €, vendidos en 40 zapaterías multimarca de España. Laura pasó a ser consejera delegada en 2016; Vicente preside el consejo y la "
        "familia sigue teniendo el 100% de la empresa.</p>",
        "<p>El crecimiento llegó paso a paso. En 2015 Vireo compró por 9 millones de euros Curtidos Molina, una curtiduría de Elche fundada "
        "cincuenta años antes cuyos dueños no tenían sucesor. Molina fue una de las primeras curtidurías de España en curtir sin cromo, un "
        "proceso que usa productos químicos menos tóxicos y da una piel más suave; hoy suministra el 60% de la piel de Vireo y vende el resto "
        "a otros fabricantes de calzado. La tienda online abrió en 2017, las primeras tiendas propias en 2019, la línea infantil Vireo Mini "
        "en 2021 y Segunda Pisada, un servicio de reparación y reventa de zapatos Vireo usados, en 2023. En 2026 Vireo facturó 186 millones "
        "de euros con 1.150 empleados, vendió 1,25 millones de pares de marca propia en 22 países, el 41% fuera de España, y seguía "
        "fabricando 0,9 millones de pares al año de marca blanca para tres grupos de moda. Su eslogan, “Pisa ligero”, va impreso dentro de "
        "cada zapato.</p>",
        "<h4>2. El mercado: ahora todos venden zapatillas “sostenibles”</h4>",
        "<p>El mercado europeo de zapatillas valía 28.000 millones de euros en 2026 y crecía un 4% al año. Dentro de él, el segmento de las "
        "zapatillas sostenibles, que el sector define como calzado con al menos un 50% de materiales reciclados o de origen biológico y una "
        "cadena de suministro trazable, valía 1.400 millones de euros y crecía un 9% al año. Vireo lo lideraba con una cuota del 8,4%. "
        "Sauvel, una marca de París fundada en 2014 que fabrica sus zapatos en Brasil, tenía el 7,0% y era fuerte en Francia y Alemania; "
        "Nordik Run, de Copenhague, tenía el 5,5%. Los gigantes mundiales del material deportivo habían lanzado líneas eco que juntas tenían "
        "cerca del 30% del segmento, con precios de 100 a 140 € y presupuestos de marketing que ningún especialista podía igualar. En 2024 "
        "las cadenas de moda rápida lanzaron zapatillas “conscientes” a 39 €, con etiquetas como “eco” y “responsable” y un 15% de contenido "
        "reciclado. Entre 2022 y 2025 se lanzaron en Europa unas 40 marcas sostenibles nuevas, casi todas fabricando en Asia y vendiendo solo "
        "online; en 2026 la mitad había cerrado. El coste de captar un cliente online en España había subido de 22 € en 2022 a 34 € en "
        "2026.</p>",
        "<p>También cambiaban los canales. Las zapaterías independientes, los primeros clientes de Vireo, cerraban a un ritmo de cerca del 6% "
        "al año, y las que sobrevivían compraban menos y más tarde. Online, el marketplace Modara gestionaba el 60% de las ventas de moda "
        "multimarca del sur de Europa; cobraba a las marcas una comisión del 28% y les pedía que financiaran parte de sus campañas de "
        "descuentos. Una encuesta de 2025 a consumidores españoles mostró que el 33% pagaría un 20% más por unas zapatillas cuya "
        "sostenibilidad verificara un tercero independiente, que el 61% no sabía distinguir una alegación ambiental real de una vaga y que el "
        "44% de los menores de 30 años había comprado ropa o calzado de segunda mano el año anterior. La piel se había encarecido un 18% entre "
        "2024 y 2026, empujada por el precio del ganado y por las normas europeas contra la deforestación, que incluyen la piel y se aplican a "
        "los grandes operadores desde finales de 2026.</p>" + T([
            ["Precio de venta al público del modelo principal", "119 €", "135 €", "125 €", "De 100 a 140 €", "39 €"],
            ["Dónde se fabrica", "Elche, España", "Brasil", "Portugal", "Asia", "Asia"],
            ["Cuota del segmento sostenible", "8,4%", "7,0%", "5,5%", "Cerca del 30% en conjunto", "Fuera del segmento"],
            ["Materiales reciclados o de origen biológico", "62%", "55%", "58%", "50%", "15%"],
            ["Peso de la venta directa", "48%", "60%", "35%", "No se publica", "100% (tiendas propias)"],
        ], ["", "Vireo", "Sauvel", "Nordik Run", "Líneas eco de los gigantes", "Líneas “conscientes” de moda rápida"]),
        "<h4>3. Dentro de Vireo: más ventas, menos margen</h4>",
        "<p>La fábrica de Elche puede producir 2,4 millones de pares al año; en 2026 produjo 2,15 millones, 1,25 millones para Vireo y 0,9 "
        "millones de marca blanca. Un par de Vireo cuesta 25 € en materiales y mano de obra directa, y los costes fijos de la fábrica son 14 "
        "millones de euros al año; el departamento financiero calcula un coste completo de 31,5 € por par. Los grupos de moda pagan 40 € por "
        "par de marca blanca, que cuesta 33 € en materiales y mano de obra; pagan a 120 días y negocian una bajada de precio de cerca del 3% "
        "cada año. “La marca blanca es un perro en la matriz”, dice el director financiero, Andrés Mira. “Deberíamos cerrarla y ponerlo todo "
        "en Vireo”.</p>",
        "<p>Los ingresos han crecido cada año desde 2022, pero el margen EBITDA ha bajado del 13,0% al 9,7% (Anexo 1). El equipo directivo da "
        "cuatro razones: la piel más cara; la comisión y las campañas de descuentos de Modara; siete de las 21 tiendas propias, abiertas en "
        "centros comerciales en 2021 y 2022, pierden dinero; y la forma de vender a las zapaterías. Los 14 comerciales que atienden a las "
        "zapaterías multimarca cobran un bonus de hasta el 40% de su sueldo según los pares que colocan en las tiendas cada trimestre. En el "
        "último trimestre de 2025 ofrecieron descuentos de hasta el 25% para cerrar pedidos; en enero las zapaterías vendían Vireo con un 30% "
        "de descuento mientras la web de Vireo vendía a precio completo. Las quejas en redes sociales se multiplicaron, y el porcentaje de "
        "pares que las zapaterías vendían a precio completo bajó del 71% al 58%. El director comercial, Jordi Vidal, defiende el sistema: "
        "“Si dejamos de empujar, las tiendas darán el espacio a los gigantes”.</p>",
        "<p>Vireo tiene 410.000 clientes online registrados, y el 27% vuelve a comprar en doce meses. Pero las tiendas funcionan con otro "
        "sistema: un cliente que compra en la tienda de Barcelona es un desconocido para la web, y nadie en la empresa es responsable de los "
        "datos de clientes; las seis personas de marketing dedican la mayor parte de su tiempo a comprar publicidad online. La información que "
        "recoge Segunda Pisada sobre qué modelos se desgastan antes, y dónde, se guarda en una hoja de cálculo del taller de reparación.</p>",
        "<p>El director de operaciones, Tomás Ferri, propone llevar 0,5 millones de pares, toda Vireo Mini (0,2 millones) y 0,3 millones de "
        "pares de los modelos de adulto más sencillos, a un socio de São João da Madeira, en el clúster del calzado de Portugal, que ofrece "
        "26 € por par con el transporte incluido. “En Elche pagamos 31,5 € y en Portugal 26 €: 5,50 € por par, 2,75 millones al año”. El "
        "comité de empresa advierte de que hay 120 empleos en riesgo, y Laura se pregunta qué significa “hecho en España” si parte de la gama "
        "no lo es.</p>",
        "<h4>4. Sostenibilidad: una alegación que ya no se sostiene</h4>",
        "<p>Vireo mide la huella de sus zapatos: 7,9 kg de CO2 equivalente por par, frente a una media del sector de 13,6, con un 62% de "
        "materiales reciclados o de origen biológico y piel curtida sin cromo. Desde 2022 sus cajas y su web dicen “Zapatillas neutras en "
        "carbono”: Vireo compra créditos de carbono forestales por 0,9 millones de euros al año para compensar las emisiones que no evita. La "
        "responsable de sostenibilidad, Nuria Gil, ha advertido al equipo directivo de que la directiva europea para empoderar a los "
        "consumidores en la transición ecológica se aplica desde el 27 de septiembre de 2026 y prohíbe afirmar que un producto es neutro para "
        "el clima porque sus emisiones se compensan, así como las alegaciones ambientales genéricas que no se pueden demostrar. Las 180.000 "
        "cajas de los almacenes y toda la web siguen llevando la alegación, y una asociación de consumidores ya ha denunciado a dos cadenas "
        "de moda rápida ante las autoridades.</p>",
        "<p>La curtiduría es el otro punto débil. Usa 48 litros de agua por metro cuadrado de piel, frente a 30 en las mejores curtidurías "
        "europeas, en una provincia donde las sequías son cada vez más frecuentes; en 2025 una inspección encontró un vertido de aguas "
        "residuales por encima de los límites legales y le impuso una multa de 120.000 €. Una mejora de 4 millones de euros bajaría el consumo "
        "a 28 litros. Vireo no está obligada a publicar un informe de sostenibilidad, pero sus dos mayores clientes minoristas le exigirán "
        "uno auditado a partir de 2027.</p>",
        "<p>Segunda Pisada recompra zapatos Vireo usados a cambio de un vale de 20 €. En 2026 recogió 70.000 pares: 52.000 se reacondicionaron "
        "y se revendieron a una media de 62 €, y 18.000 se trituraron en granulado para suelas nuevas. También reparó 26.000 pares a clientes, "
        "a 30 € cada uno. Sus ingresos fueron de 4 millones de euros, con pérdidas. Las normas europeas aprobadas en 2025 obligan a cada "
        "Estado miembro a implantar la responsabilidad ampliada del productor para el textil y el calzado antes de 2028: las marcas pagarán "
        "una tasa por cada par que pongan en el mercado, menor para los productos que duran más y se pueden reparar.</p>",
        "<h4>5. Tres propuestas y una reunión del consejo</h4>",
        "<p>El mercado estadounidense de zapatillas sostenibles es unas tres veces el segmento europeo. Vireo ya vende allí 1,2 millones de "
        "euros a través de su web, con envíos desde España, devoluciones del 28% (14% en Europa), aranceles del 15% sobre el calzado europeo "
        "desde 2025 y un coste de captar un cliente online de 61 €. El director internacional, Marc Dubois, ha estudiado tres vías de entrada "
        "(Anexo 4): un contrato exclusivo de diez años con Brookfield Footwear, un distribuidor que atiende a 900 tiendas; una filial propia "
        "con tienda online, un almacén en Nueva Jersey y dos tiendas en Nueva York; o comprar Trailmark, una marca de Portland fundada en 2016 "
        "que vende online y fabrica sus zapatos en Vietnam, cuyos fundadores piden 70 millones de euros. Para financiar Estados Unidos, un "
        "fondo de capital riesgo ha ofrecido 40 millones de euros por el 30% de Vireo.</p>",
        "<p>La directora digital, Irene Sanz, quiere ir más allá. Su proyecto, Vireo Circular, abriría la web de Segunda Pisada a otras marcas "
        "sostenibles, que venderían allí sus propios zapatos de segunda mano y sus servicios de reparación, y Vireo se quedaría una comisión "
        "del 15% de cada venta. La plataforma costaría 6 millones de euros y, según su plan, llegaría a 30 millones de euros de ventas en 2030 "
        "con 40 marcas. Doce marcas pequeñas han mostrado interés; Sauvel se ha negado: “No venderemos a través de un competidor”.</p>",
        "<p>El 16 de marzo de 2027 Laura Pastor presentará al consejo el plan 2027-2030. Sobre la mesa están las tres opciones para Estados "
        "Unidos y la oferta del fondo, Vireo Circular, el cierre de la marca blanca y el traslado a Portugal, el bonus comercial y la alegación "
        "de las 180.000 cajas. Su padre le ha dado su opinión: “Fuimos una fábrica para otros durante treinta años. No quiero que nos "
        "convirtamos en una marca fabricada por otros”. Laura tiene la suya: “Nuestra sostenibilidad es nuestra diferencia. Si no es verdad, "
        "no tenemos nada”.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Principales cifras de Vireo, de 2022 a 2026 (millones de euros salvo indicación)", html=T([
            ["Ingresos", "132", "148", "163", "177", "186"],
            ["EBITDA", "17,2", "19,0", "19,6", "18,9", "18,0"],
            ["Margen EBITDA", "13,0%", "12,8%", "12,0%", "10,7%", "9,7%"],
            ["Beneficio neto", "8,9", "9,6", "9,1", "7,8", "6,6"],
            ["Deuda neta", "12", "9", "15", "24", "31"],
            ["Pares de marca propia vendidos (millones)", "0,82", "0,94", "1,06", "1,16", "1,25"],
            ["Empleados", "880", "960", "1.040", "1.110", "1.150"],
        ], ["", "2022", "2023", "2024", "2025", "2026"], num=(1, 2, 3, 4, 5))),
        dict(title="Anexo 2. Unidades de negocio en 2026", html=T([
            ["Vireo Urban (zapatillas de adulto)", "118", "+12%", "Zapatillas sostenibles, Europa, 1.400 M€", "+9%", "8,4%", "7,0% (Sauvel)", "15%"],
            ["Vireo Mini (infantil)", "17", "+21%", "Calzado infantil sostenible, Europa, 1.400 M€", "+11%", "1,2%", "9,6%", "2%"],
            ["Marca blanca para grupos de moda", "36", "−6%", "Fabricación de calzado para terceros, España, 1.200 M€", "−2%", "3,0%", "12%", "1,2%"],
            ["Curtiduría, ventas a otros fabricantes", "11", "+1%", "Piel curtida sin cromo, España, 61 M€", "+1%", "18%", "12%", "14%"],
            ["Segunda Pisada (reparación y reventa)", "4", "+60%", "Calzado de segunda mano y reparación, España, 160 M€", "+25%", "2,5%", "20%", "−10%"],
        ], ["Unidad", "Ingresos M€", "Crecimiento de la unidad", "Su mercado", "Crecimiento del mercado", "Cuota de Vireo", "Cuota del mayor rival", "Margen EBITDA"]) +
            "<p>El mercado europeo del calzado en su conjunto crece un 4% al año. Los márgenes de cada unidad incluyen su parte de los costes "
            "fijos de la fábrica; los costes centrales no asignados a ninguna unidad fueron de 1,6 millones de euros en 2026.</p>"),
        dict(title="Anexo 3. Ventas de la marca Vireo por canal, 2026 (Urban y Mini, 135 millones de euros)", html=T([
            ["Zapaterías multimarca", "38%", "42%", "−4%", "14 comerciales; bonus por pares colocados en las tiendas"],
            ["Marketplaces (sobre todo Modara)", "14%", "38%", "+18%", "Comisión del 28%; campañas de descuentos cofinanciadas"],
            ["Tienda online propia", "30%", "64%", "+24%", "410.000 clientes registrados; el 27% repite en un año"],
            ["Tiendas propias (21)", "18%", "66%", "+6%", "Margen antes de los costes de tienda; 7 tiendas pierden dinero"],
        ], ["Canal", "Peso en las ventas de la marca", "Margen bruto", "Crecimiento 2026", "Notas"])),
        dict(title="Anexo 4. Tres vías de entrada en Estados Unidos, según las presenta el director internacional", html=T([
            ["Inversión de Vireo", "Ninguna", "22 M€ en 3 años", "70 M€ pedidos por el 100%"],
            ["Ingresos para Vireo en el año 3", "16,2 M€ (45% de 36 M€ de ventas al público)", "25 M€", "44 M€ hoy (Trailmark)"],
            ["Margen EBITDA en el año 3", "12%", "8% (14% desde el año 5, sobre 40 M€)", "8% hoy (3,5 M€)"],
            ["Control de marca, precio y datos de clientes", "Bajo: el distribuidor elige las tiendas y el precio", "Total", "Total, pero de otra marca"],
            ["Tiempo para llegar al mercado", "6 meses", "18 meses", "Inmediato"],
            ["Otras condiciones", "Exclusividad de 10 años para todo el país", "Curva de aprendizaje; punto muerto en el año 4", "Fabricada en Vietnam; sinergias de 3 M€ al año antes de impuestos"],
        ], ["", "A. Distribuidor (Brookfield)", "B. Filial propia", "C. Comprar Trailmark"]) +
            "<p>Las empresas de calzado cotizadas valen unas 11 veces su EBITDA. Vireo valora el dinero con un coste de capital del 10%; el tipo "
            "impositivo es del 25%. El fondo de capital riesgo ofrece 40 millones de euros por el 30% de las acciones de Vireo.</p>"),
        dict(title="Anexo 5. Sostenibilidad y Segunda Pisada, 2026", html=T([
            ["Huella de carbono por par", "7,9 kg CO2e", "Media del sector 13,6 kg"],
            ["Materiales reciclados o de origen biológico", "62%", "Mínimo del segmento 50%"],
            ["Créditos de carbono comprados", "0,9 M€ al año", "Base de la alegación “neutro en carbono” de las cajas y la web"],
            ["Agua de la curtiduría por m² de piel", "48 litros", "Mejores curtidurías europeas 30; tras una mejora de 4 M€, 28"],
            ["Pares recogidos a cambio de un vale de 20 €", "70.000", "52.000 reacondicionados y revendidos a 62 €; 18.000 triturados para suelas"],
            ["Pares reparados a clientes", "26.000", "A 30 € cada uno"],
            ["Pares de marca propia vendidos", "1,25 millones", ""],
        ], ["Indicador", "Vireo 2026", "Referencia"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva, Bowman y VRIO",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Vireo en 2027: <b>1.1</b> Para evaluar la situación competitiva "
                  "del segmento de las zapatillas sostenibles en Europa, identifica el modelo más adecuado de los aprendidos en el curso, "
                  "explícalo y aplícalo, concluyendo sobre su atractivo para Vireo (40%). <b>1.2</b> Identifica la estrategia competitiva que ha "
                  "seguido Vireo desde 2011, sitúala en el reloj estratégico de Bowman y explica qué decisiones de 2025 a 2027 la ponen en riesgo "
                  "(30%). <b>1.3</b> Aplica el modelo VRIO a dos recursos de Vireo, la curtiduría y sus datos de clientes: ¿cuál da una ventaja "
                  "competitiva sostenible, cuál no, y por qué? (30%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>Tres partes: una línea por fuerza y un veredicto; la estrategia nombrada en la "
                    "primera línea con tres evidencias y los riesgos; una línea VRIO por recurso con el resultado.</p>"
                    "<h4>1.1 Cinco fuerzas</h4><p><b>Las cinco fuerzas de Porter explican qué parte del valor que crea una industria pueden "
                    "retener sus empresas. El segmento de las zapatillas sostenibles es moderadamente atractivo: crece un 9% al año, pero la "
                    "rivalidad y el poder de los canales son altos; solo es atractivo para una marca que pueda demostrar su diferencia.</b></p>" + L(
                        "<b>Rivalidad: alta.</b> Vireo 8,4%, Sauvel 7,0%, Nordik Run 5,5% y las líneas eco de los gigantes cerca del 30% con un "
                        "marketing enorme; el crecimiento del 9% la suaviza un poco.",
                        "<b>Amenaza de entrada: media.</b> 40 marcas nuevas entre 2022 y 2025 (producción externalizada en Asia, venta online), "
                        "pero la mitad cerró: el coste de un cliente subió de 22 € a 34 € y una cadena de suministro verificada es difícil de construir.",
                        "<b>Sustitutivos: medios.</b> El calzado de segunda mano (el 44% de los menores de 30 compra de segunda mano) y las líneas "
                        "“conscientes” de 39 € para los compradores que no distinguen la diferencia (61%).",
                        "<b>Poder de los clientes: alto.</b> El consumidor cambia sin coste; Modara tiene el 60% de las ventas multimarca online y se "
                        "lleva un 28% más los descuentos; las zapaterías que sobreviven compran menos y más tarde.",
                        "<b>Poder de los proveedores: medio.</b> La piel un 18% más cara y las normas contra la deforestación, pero la curtiduría "
                        "propia de Vireo cubre el 60% de su piel.") +
                    "<p class=\"reco\">Conclusión: un segmento atractivo para un líder diferenciado que controla su suministro y su cliente; poco "
                    "atractivo para una marca que depende de intermediarios y no puede demostrar lo que afirma. Vireo tiene que moverse hacia lo "
                    "primero.</p>"
                    "<h4>1.2 Estrategia competitiva</h4><p><b>Vireo sigue una estrategia de diferenciación focalizada: un nicho (compradores "
                    "urbanos que quieren zapatos cómodos y sostenibles) atendido con algo que los demás no pueden ofrecer fácilmente. En el reloj "
                    "de Bowman es diferenciación (ruta 4), con un precio cercano al de los gigantes y por encima del mercado masivo.</b></p>" + L(
                        "<b>Evidencia 1:</b> 62% de materiales reciclados o de origen biológico y piel sin cromo de su propia curtiduría.",
                        "<b>Evidencia 2:</b> hecho en Elche, 7,9 kg CO2e por par frente a una media de 13,6.",
                        "<b>Evidencia 3:</b> 119 € frente a 39 € de la moda rápida y de 100 a 140 € de los gigantes; líder del segmento con un 8,4%.",
                        "<b>Riesgo 1, el precio:</b> el bonus por pares colocados llevó a descuentos del 25% y a ventas con un 30% de descuento; la "
                        "venta a precio completo bajó del 71% al 58%.",
                        "<b>Riesgo 2, la propia diferencia:</b> la alegación “neutro en carbono” ya es ilegal, y llevar pares a Portugal debilita el "
                        "“hecho en Elche”.") +
                    "<p class=\"reco\">Conclusión: la estrategia es correcta, pero estas decisiones empujan a Vireo hacia el centro del reloj, con "
                    "descuentos que erosionan la prima de precio y una diferencia que ya no se puede demostrar: el riesgo de quedarse atascada en "
                    "el medio.</p>"
                    "<h4>1.3 VRIO</h4><p><b>La curtiduría da una ventaja competitiva sostenible; los datos de clientes son una ventaja que Vireo "
                    "posee pero no explota, porque la empresa no está organizada para usarlos.</b></p>" + L(
                        "<b>Curtiduría: valiosa sí</b> (piel más suave y menos tóxica, el 60% del suministro en un mercado con la piel un 18% más "
                        "cara); <b>rara sí</b> (el 18% de la piel sin cromo de España, la líder); <b>difícil de imitar sí</b> (cincuenta años de "
                        "saber hacer, permisos, dependencia de la trayectoria); <b>organizada sí</b> (integrada con el diseño y la fábrica) → "
                        "<b>ventaja sostenible</b>, siempre que arregle su consumo de agua (48 litros frente a 30).",
                        "<b>Datos de clientes: valiosos sí</b> (410.000 clientes, 27% de repetición, 70.000 pares al año de datos de desgaste); "
                        "<b>raros sí</b> frente a zapaterías y marketplaces; <b>difíciles de imitar, a medias</b>; <b>organizados no</b>: tiendas y "
                        "web en sistemas distintos, nadie responsable de los datos, los datos de Segunda Pisada en una hoja de cálculo → <b>ventaja "
                        "sin explotar</b>.") +
                    "<p class=\"reco\">Conclusión: Vireo debe proteger la curtiduría y organizar los datos: una única identidad de cliente en "
                    "tiendas y web, un responsable de los datos de clientes e indicadores que los usen.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Enumerar las fuerzas sin el veredicto sobre el atractivo.",
                                                           "Llamar a la estrategia “liderazgo en costes” porque el precio es menor que el de Sauvel: 119 € está muy por encima del mercado masivo.",
                                                           "Responder a la O del VRIO sobre el recurso (“los datos son buenos”) en lugar de sobre la empresa (“nadie es responsable, dos sistemas”).")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL, DAFO y DAFO cruzado",
             stem="Teniendo en cuenta el entorno en el que opera Vireo: <b>2.1</b> Aplica el modelo PESTEL al entorno de Vireo en 2027, "
                  "calificando cada factor como oportunidad o amenaza, e identifica los dos que más importan (40%). <b>2.2</b> Elabora un "
                  "diagnóstico DAFO de Vireo en el momento actual (40%). <b>2.3</b> A partir del DAFO, deduce una estrategia ofensiva (fortalezas "
                  "con oportunidades) y una defensiva (debilidades frente a amenazas) (20%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>Seis líneas PESTEL con su calificación y después las dos que importan; un DAFO con "
                    "tres o cuatro puntos por cuadrante y una cifra en cada uno; dos estrategias cruzadas de una línea cada una.</p>"
                    "<h4>2.1 PESTEL</h4><p><b>El PESTEL analiza las seis fuerzas del macroentorno que la empresa no puede controlar pero a las "
                    "que debe adaptarse. Para Vireo, el entorno premia la sostenibilidad demostrada y castiga las alegaciones vagas: los factores "
                    "legal y social son los que más importan.</b></p>" + L(
                        "<b>Político (oportunidad):</b> responsabilidad ampliada del productor para el calzado antes de 2028, con tasas menores para "
                        "los zapatos que duran y se pueden reparar; los aranceles del 15% de Estados Unidos son una amenaza para el plan americano.",
                        "<b>Económico (amenaza):</b> la piel un 18% más cara, el coste de un cliente de 22 € a 34 €, y hogares que siguen comparando "
                        "precios con zapatillas de 39 €.",
                        "<b>Social (oportunidad):</b> el 33% pagaría un 20% más por una sostenibilidad verificada y el 44% de los menores de 30 "
                        "compra de segunda mano; pero el 61% no distingue las alegaciones reales de las vagas.",
                        "<b>Tecnológico (oportunidad):</b> trazabilidad y datos de producto, reciclado de suelas, venta online y plataformas de reventa.",
                        "<b>Ecológico (amenaza y oportunidad):</b> sequías en Alicante frente a una curtiduría que usa 48 litros por m²; una "
                        "preocupación climática que favorece los productos de baja huella (7,9 kg frente a 13,6).",
                        "<b>Legal (amenaza ahora, oportunidad después):</b> la directiva europea de consumo prohíbe desde septiembre de 2026 las "
                        "alegaciones de “neutralidad climática” basadas en compensaciones; las normas contra la deforestación incluyen la piel desde "
                        "finales de 2026.") +
                    "<p class=\"reco\">Los dos que más importan: el legal (la propia alegación de Vireo ya es ilegal, pero las mismas normas "
                    "castigan las alegaciones vagas de las cadenas de moda rápida) y el social (un tercio de los compradores paga más por una "
                    "sostenibilidad verificada). Juntos convierten la prueba en la fuente de la prima de precio.</p>"
                    "<h4>2.2 DAFO</h4>" + L(
                        "<b>Fortalezas:</b> líder del segmento (8,4%); curtiduría propia sin cromo (60% de la piel); huella de 7,9 kg frente a "
                        "13,6; hecho en Elche; 410.000 clientes online; Segunda Pisada como servicio circular pionero.",
                        "<b>Debilidades:</b> margen EBITDA del 13,0% al 9,7%; deuda neta de 12 M€ a 31 M€; descuentos provocados por el bonus "
                        "comercial (venta a precio completo del 58%); 7 de 21 tiendas pierden dinero; datos de clientes sin organizar; una alegación "
                        "ilegal en 180.000 cajas.",
                        "<b>Oportunidades:</b> segmento que crece un 9%; una prima del 20% por sostenibilidad verificada; responsabilidad del "
                        "productor que premia la reparación; la segunda mano entre los jóvenes; un mercado estadounidense tres veces el segmento europeo.",
                        "<b>Amenazas:</b> las líneas eco de los gigantes (30%) y las zapatillas “conscientes” de 39 €; el poder de Modara (28% más "
                        "descuentos); piel más cara y normas contra la deforestación; sequías frente a la curtiduría; aranceles del 15% en Estados Unidos.") +
                    "<h4>2.3 DAFO cruzado</h4>" + L(
                        "<b>Ofensiva (fortalezas con oportunidades):</b> convertir la huella verificada y la curtiduría en una alegación verificada "
                        "por un tercero y un pasaporte de producto, para captar al 33% que paga más y dejar atrás las alegaciones vagas.",
                        "<b>Defensiva (debilidades frente a amenazas):</b> frenar los descuentos (bonus sobre ventas a precio completo, no sobre "
                        "pares colocados) y llevar ventas a los canales propios, para defender el margen frente a Modara y los gigantes.") +
                    "<h4>Dónde se pierden puntos</h4>" + L("Meter hechos internos (la curtiduría, el bonus) en el PESTEL: es solo el macroentorno.",
                                                           "Un DAFO sin cifras, u oportunidades que no se enlazan con el PESTEL recién escrito.",
                                                           "Escribir recomendaciones dentro del DAFO: van en la 2.3 y en la pregunta 8.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Matriz BCG, ciclo de vida y la contribución de la marca blanca",
             stem="Sobre la cartera de negocios de Vireo: <b>3.1</b> Sitúa las cinco unidades de negocio de Vireo en la matriz BCG, mostrando "
                  "cómo se calcula cada eje, relaciónalas con el ciclo de vida de la industria y di qué recomienda la matriz para cada una (50%). "
                  "<b>3.2</b> El director financiero propone cerrar la fabricación de marca blanca porque “es un perro”. Calcula lo que aporta hoy "
                  "la marca blanca y qué pasaría con el coste por par de la fábrica sin ella. ¿Estás de acuerdo con él? (50%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>Los dos ejes calculados y una línea por unidad con su cuadrante, su etapa del ciclo "
                    "de vida y su recomendación; después la contribución de la marca blanca y un sí o un no claro.</p>"
                    "<h4>3.1 Matriz BCG</h4><p><b>La matriz BCG sitúa cada negocio según el crecimiento de su mercado (eje vertical, dividido en "
                    "el 4% del mercado europeo del calzado) y su cuota de mercado relativa, su cuota sobre la del mayor rival (eje horizontal, "
                    "dividido en 1). Vireo tiene una estrella, una vaca lechera, dos dilemas y un perro.</b></p>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Vireo sobre la del mayor rival (Anexo 2).",
                             calc=["Urban: 8,4 / 7,0 = 1,2", "Mini: 1,2 / 9,6 = 0,125", "Marca blanca: 3,0 / 12 = 0,25",
                                   "Curtiduría: 18 / 12 = 1,5", "Segunda Pisada: 2,5 / 20 = 0,125"]),
                        STEP("Quién gana el dinero", "Ingresos × margen EBITDA, después los costes centrales.",
                             calc=["Urban: 118 × 0,15 = 17,7 M€", "Mini: 17 × 0,02 = 0,34 M€", "Marca blanca: 36 × 0,012 = 0,43 M€",
                                   "Curtiduría: 11 × 0,14 = 1,54 M€", "Pérdida de Segunda Pisada: 4 × 0,10 = 0,4 M€",
                                   "Unidades: 17,7 + 0,34 + 0,43 + 1,54 − 0,4 = 19,61 M€", "Grupo: 19,61 − 1,6 = 18,01 M€"],
                             r="Urban gana el 90% del EBITDA de las unidades (17,7 de 19,6).")) + L(
                        "<b>Urban: estrella</b> (crecimiento del 9%, cuota relativa 1,2). Etapa de crecimiento. Invertir para mantener el liderazgo.",
                        "<b>Curtiduría: vaca lechera</b> (crecimiento del 1%, cuota relativa 1,5). Madurez. Mantenerla eficiente y usar su caja, pero "
                        "financiar la mejora del agua: también es la fuente de la diferencia de Urban.",
                        "<b>Mini: dilema</b> (crecimiento del 11%, cuota relativa 0,125). Etapa de crecimiento. Invertir de forma selectiva o salir: "
                        "gana un 2%.",
                        "<b>Segunda Pisada: dilema</b> (crecimiento del 25%, cuota relativa 0,125). Introducción. Invertir solo si apoya a la marca y "
                        "la responsabilidad del productor, todavía no como negocio por sí mismo.",
                        "<b>Marca blanca: perro</b> (mercado −2%, cuota relativa 0,25). Declive. La matriz dice cosechar o desinvertir.") +
                    "<h4>3.2 ¿Debe cerrar la marca blanca?</h4>" + WORK(
                        STEP("Contribución de la marca blanca", "Precio menos coste variable, por los pares fabricados.",
                             calc=["Por par: 40 − 33 = 7 €", "Total: 7 × 0,9 = 6,3 M€ al año", "Peso en el EBITDA: 6,3 / 18,0 = 35%"]),
                        STEP("Coste fijo por par en Elche", "Los 14 M€ de la fábrica repartidos entre todos los pares, con y sin marca blanca.",
                             calc=["Hoy: 14 / 2,15 = 6,51 € por par", "Sin marca blanca: 14 / 1,25 = 11,2 € por par",
                                   "Coste completo de un par Vireo hoy: 25 + 6,51 = 31,51 €",
                                   "Sin marca blanca: 25 + 11,2 = 36,2 €"]),
                        STEP("Cuándo necesita Vireo la capacidad", "La marca propia crece cerca de un 10% al año; la marca blanca ocupa lo que queda.",
                             calc=["Pares propios en 2028: 1,25 × 1,1 × 1,1 = 1,5125 millones",
                                   "Capacidad libre entonces: 2,4 − 1,5125 = 0,8875 millones"],
                             r="Desde 2028 la marca blanca ya no cabe entera: debe reducirse a medida que crece la marca.")) +
                    "<p class=\"reco\">No, no estoy de acuerdo con cerrarla ahora. La marca blanca es un perro en la matriz, pero aporta 6,3 "
                    "millones de euros a los costes fijos de la fábrica, el 35% del EBITDA del grupo, y sin ella cada par Vireo costaría 4,69 € "
                    "más. Hay que cosecharla, no cerrarla: mantenerla para llenar capacidad, rechazar las bajadas anuales de precio y reducirla a "
                    "medida que los pares propios de Vireo llenen la fábrica a partir de 2028.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Situar las unidades sin calcular la cuota relativa (cuota sobre la del mayor rival, no sobre el mercado).",
                                                           "Seguir la matriz a ciegas: un perro que cubre costes fijos no se cierra mientras la capacidad está ociosa.",
                                                           "Confundir el EBITDA después de costes asignados (0,43) con la contribución que desaparece (6,3).")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Integración vertical y la decisión de fabricar o comprar",
             stem="Teniendo en cuenta las operaciones de Vireo: <b>4.1</b> Explica el modelo de integración vertical y analiza el grado de "
                  "integración actual de Vireo, hacia atrás y hacia delante (40%). <b>4.2</b> Evalúa la propuesta de Tomás Ferri de llevar 0,5 "
                  "millones de pares a Portugal: comprueba su cifra de 2,75 millones de euros de ahorro, identifica los argumentos a favor y en "
                  "contra y haz una recomendación (60%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>El modelo en dos líneas y Vireo a los dos lados de la cadena; después el cálculo "
                    "del director, el correcto, los argumentos y una recomendación con una condición.</p>"
                    "<h4>4.1 Integración vertical</h4><p><b>La integración vertical consiste en que una empresa haga ella misma las etapas "
                    "anteriores (hacia atrás: los insumos) o posteriores (hacia delante: distribución y venta) en lugar de comprarlas en el "
                    "mercado. Vireo está muy integrada por los dos lados, y las dos integraciones apoyan su diferenciación.</b></p>" + L(
                        "<b>Hacia atrás:</b> curtiduría propia desde 2015 (el 60% de su piel, sin cromo) y fábrica propia en Elche; compra en el "
                        "mercado el caucho y los materiales reciclados.",
                        "<b>Hacia delante:</b> el 48% de las ventas de la marca es directo (online 30%, tiendas propias 18%), el resto a través de "
                        "zapaterías (38%) y marketplaces (14%).",
                        "<b>Por qué encaja:</b> la curtiduría asegura el insumo escaso y la diferencia; la venta directa da los mejores márgenes (64% "
                        "y 66% frente a 42% y 38%) y los datos de clientes.",
                        "<b>Lo que cuesta:</b> 14 M€ de costes fijos de fábrica, tiendas que pierden dinero (7 de 21), menos flexibilidad cuando "
                        "cambia la demanda.") +
                    "<h4>4.2 El traslado a Portugal</h4>" + WORK(
                        STEP("La cifra del director", "Coste completo en Elche frente al precio portugués.",
                             calc=["Por par: 31,5 − 26 = 5,5 €", "En 0,5 millones de pares: 5,5 × 0,5 = 2,75 M€"]),
                        STEP("La comparación correcta", "Los 14 M€ de costes fijos se quedan en Elche; solo desaparece el coste variable de 25 €.",
                             calc=["Por par: 26 − 25 = 1 € más en Portugal", "En 0,5 millones de pares: 1 × 0,5 = 0,5 M€ más al año"]),
                        STEP("Qué pasa con los pares que quedan en Elche", "Los mismos costes fijos entre menos pares.",
                             calc=["Pares restantes: 2,15 − 0,5 = 1,65 millones", "Coste fijo por par: 14 / 1,65 = 8,48 €"],
                             r="En lugar de ahorrar 2,75 M€, Vireo perdería 0,5 M€ al año, salvo que recortara más de 0,5 M€ de costes fijos.")) + L(
                        "<b>A favor:</b> flexibilidad para cuando la fábrica esté llena (desde 2028, aproximadamente); un clúster con proveedores "
                        "cualificados cerca de España; solo compensa si Elche cierra una línea y ahorra costes fijos.",
                        "<b>En contra:</b> hoy cuesta más; el “hecho en Elche” es parte de la diferencia; 120 empleos y la confianza del comité de "
                        "empresa; menos control de la calidad y los materiales; más emisiones de transporte.") +
                    "<p class=\"reco\">Recomendación: rechazar el traslado ahora; se apoya en un coste completo que incluye costes fijos que no "
                    "desaparecen. Usar primero la capacidad libre de Elche, reducir la marca blanca a medida que crece la marca y volver a "
                    "estudiar un socio portugués solo para el volumen extra cuando la fábrica esté llena, manteniendo los modelos principales "
                    "hechos en Elche.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Aceptar los 2,75 M€ sin preguntar qué costes desaparecen de verdad.",
                                                           "Dar argumentos a favor y en contra sin una recomendación y su condición.",
                                                           "Olvidar que la integración es un medio al servicio de la estrategia: hay que contrastarla con la diferenciación.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Matriz de internacionalización, CAGE y modos de entrada en Estados Unidos",
             stem="Sobre el crecimiento internacional de Vireo: <b>5.1</b> Con la matriz de internacionalización, identifica la estrategia "
                  "internacional que sigue Vireo hoy y la que debería seguir si entra en Estados Unidos (30%). <b>5.2</b> Compara con el modelo "
                  "CAGE la distancia entre España y Francia y entre España y Estados Unidos (25%). <b>5.3</b> Compara las tres opciones para entrar "
                  "en Estados Unidos en cuanto a control, recursos, rapidez y riesgo, valora la adquisición de Trailmark y haz una recomendación "
                  "(45%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>Las dos presiones y la estrategia nombrada; cuatro líneas CAGE para cada par de "
                    "países; una línea por opción, la adquisición valorada y una recomendación.</p>"
                    "<h4>5.1 Matriz de internacionalización</h4><p><b>La matriz cruza la presión por reducir costes con la presión por adaptarse "
                    "localmente. Vireo sigue una estrategia internacional: los mismos productos, hechos en Elche y vendidos fuera con poca "
                    "adaptación. En Estados Unidos debería mantener ese núcleo y adaptar localmente la horma, la gama y el canal.</b></p>" + L(
                        "<b>Presión por costes: media.</b> Los compradores pagan una prima por la sostenibilidad verificada; Vireo no compite con "
                        "precios de 39 €.",
                        "<b>Presión por adaptación en Europa: baja.</b> Los mismos modelos se venden en 22 países.",
                        "<b>Presión por adaptación en Estados Unidos: mayor.</b> Devoluciones del 28% frente al 14% (horma y tallas), canales "
                        "distintos, aranceles del 15%.",
                        "<b>Estrategia:</b> internacional hoy; para Estados Unidos, mantener estándar la marca, los materiales y la fábrica y adaptar "
                        "la horma, la gama y el canal, avanzando hacia una lógica transnacional si algún día se crea un centro local.") +
                    "<h4>5.2 CAGE</h4>" + L(
                        "<b>Cultural:</b> Francia cerca (gustos parecidos, un mercado que Vireo ya atiende); Estados Unidos lejos (horma, estilos "
                        "deportivos, el “hecho en España” significa poco).",
                        "<b>Administrativa:</b> Francia ninguna (mercado único, euro); Estados Unidos aranceles del 15%, otras normas de etiquetado "
                        "y de alegaciones.",
                        "<b>Geográfica:</b> Francia a uno o dos días en camión; Estados Unidos al otro lado del océano, devoluciones costosas (28%).",
                        "<b>Económica:</b> Francia renta y mercado parecidos; Estados Unidos tres veces el segmento, pero un cliente cuesta 61 € "
                        "frente a 34 €.") +
                    "<p class=\"reco\">Estados Unidos está lejos en las cuatro dimensiones: el tamaño del mercado es real, pero también la "
                    "distancia; una entrada con aprendizaje y control es mejor que una rápida.</p>"
                    "<h4>5.3 Las tres opciones</h4>" + WORK(
                        STEP("Distribuidor", "Vireo vende a Brookfield al 45% del precio de venta al público.",
                             calc=["Ingresos año 3: 36 × 0,45 = 16,2 M€", "EBITDA año 3: 16,2 × 0,12 = 1,94 M€"]),
                        STEP("Filial propia", "22 M€ invertidos en tres años.",
                             calc=["EBITDA año 3: 25 × 0,08 = 2,0 M€", "EBITDA año 5: 40 × 0,14 = 5,6 M€"]),
                        STEP("Trailmark: precio y prima", "Piden 70 M€; las empresas comparables valen 11 veces el EBITDA.",
                             calc=["Precio sobre EBITDA: 70 / 3,5 = 20 veces", "Valor independiente: 3,5 × 11 = 38,5 M€",
                                   "Prima: 70 − 38,5 = 31,5 M€", "Prima en %: 31,5 / 38,5 = 82%"]),
                        STEP("Trailmark: ¿la pagan las sinergias?", "3 M€ al año antes de impuestos, como renta perpetua al 10%.",
                             calc=["Después de impuestos: 3 × 0,75 = 2,25 M€ al año", "Valor actual: 2,25 / 0,10 = 22,5 M€",
                                   "Valor para Vireo: 38,5 + 22,5 = 61 M€", "Valor destruido: 70 − 61 = 9 M€"]),
                        STEP("Trailmark: la deuda", "Deuda neta sobre EBITDA, hoy y después de pagar 70 M€ con deuda.",
                             calc=["Hoy: 31 / 18 = 1,72 veces", "Después: (31 + 70) / (18 + 3,5) = 4,7 veces"])) + L(
                        "<b>A. Distribuidor:</b> control bajo (precio, tiendas, datos), sin recursos, rápido (6 meses), riesgo financiero bajo pero "
                        "un bloqueo de diez años sobre todo el país.",
                        "<b>B. Filial:</b> control total y los datos de clientes, 22 M€, lenta (18 meses, punto muerto en el año 4), riesgo de mercado.",
                        "<b>C. Trailmark:</b> inmediata, pero destruye 9 M€ de valor, lleva la deuda a 4,7 veces el EBITDA y compra una marca "
                        "fabricada en Vietnam que contradice el “hecho en Elche”.") +
                    "<p class=\"reco\">Recomendación: la opción B, por fases: empezar con la tienda online y el almacén de Nueva Jersey para "
                    "corregir la horma y las devoluciones, añadir las tiendas de Nueva York solo cuando bajen las devoluciones y vender a "
                    "zapaterías seleccionadas sin exclusividad. Rechazar Trailmark y el contrato exclusivo de diez años.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Elegir la adquisición porque es la más rápida, sin valorar la prima frente a las sinergias.",
                                                           "Comparar las opciones sin los cuatro criterios del curso: control, recursos, rapidez, riesgo.",
                                                           "Un CAGE con solo la línea cultural.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Doble materialidad, greenwashing y economía circular",
             stem="Sobre la sostenibilidad de Vireo: <b>6.1</b> Aplica a Vireo el principio de doble materialidad: identifica dos asuntos "
                  "materiales desde la perspectiva de impacto y dos desde la perspectiva financiera (30%). <b>6.2</b> ¿Es greenwashing la alegación "
                  "“neutro en carbono” de Vireo? ¿Qué diferencia hay entre Vireo y las líneas “conscientes” de la moda rápida, y qué debe hacer "
                  "Vireo con su alegación? (40%). <b>6.3</b> Sitúa Segunda Pisada en la escalera de las R de la economía circular y propón cómo "
                  "subirla, con un objetivo para 2030 (30%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>Dos líneas por perspectiva; un sí o un no sobre el greenwashing en la primera "
                    "línea, la diferencia y la solución; cada actividad de Segunda Pisada en su peldaño y después el objetivo.</p>"
                    "<h4>6.1 Doble materialidad</h4><p><b>La doble materialidad hace dos preguntas: cómo afecta la empresa a las personas y al "
                    "planeta (impacto, de dentro afuera) y cómo afecta la sostenibilidad a los resultados de la empresa (financiera, de fuera "
                    "adentro). Para Vireo, el agua de la curtiduría y la huella del producto son materiales desde los dos lados.</b></p>" + L(
                        "<b>Impacto 1: agua y productos químicos de la curtiduría</b>, 48 litros por m² frente a 30, en una provincia con sequías, "
                        "y una multa por un vertido por encima de los límites.",
                        "<b>Impacto 2: carbono y fin de vida de 1,25 millones de pares al año</b>, 7,9 kg CO2e por par, y los zapatos que acaban en "
                        "el vertedero.",
                        "<b>Financiero 1: la alegación y las normas</b>, la prohibición de las alegaciones basadas en compensaciones, 180.000 cajas "
                        "que reetiquetar y un riesgo reputacional.",
                        "<b>Financiero 2: la piel y la responsabilidad del productor</b>, la piel un 18% más cara, las normas contra la "
                        "deforestación y una tasa por par desde 2028.") +
                    "<h4>6.2 Greenwashing</h4><p><b>Sí, hoy la alegación es greenwashing: “neutro en carbono” se apoya en 0,9 M€ de "
                    "compensaciones, no en el producto, y la UE prohíbe ese tipo de alegación desde septiembre de 2026. Pero la sustancia de Vireo "
                    "es real, y eso es justo lo que la separa de las líneas de moda rápida.</b></p>" + WORK(
                        STEP("Lo que Vireo puede demostrar", "Su huella frente a la media del sector.",
                             calc=["Reducción: 1 − 7,9 / 13,6 = 0,42, un 42% menos"]),
                        STEP("Dónde rendiría más el dinero de las compensaciones", "La mejora de la curtiduría frente a cuatro años de créditos.",
                             calc=["Créditos de cuatro años: 0,9 × 4 = 3,6 M€", "Agua ahorrada: (48 − 28) / 48 = 0,42, un 42% menos"])) + L(
                        "<b>Competir con propósito:</b> el cambio está en el producto y las operaciones (62% reciclado, sin cromo, 7,9 kg), medido "
                        "y verificable.",
                        "<b>Competir por apariencia:</b> etiquetas “eco” y “responsable” sobre un 15% de contenido reciclado a 39 €; palabras vagas "
                        "que no se pueden demostrar.",
                        "<b>Solución:</b> retirar la alegación ya (primero la web, después reetiquetar las cajas), sustituirla por una concreta y "
                        "verificada (“7,9 kg CO2e por par, un 42% por debajo de la media del sector, verificado por un organismo independiente”), "
                        "llevar el presupuesto de compensaciones a la curtiduría y publicar el informe auditado que exigirán los minoristas.") +
                    "<p class=\"reco\">Conclusión: el greenwashing es una amenaza real, pero la mejor defensa es la misma que la mejor estrategia: "
                    "demostrar la diferencia en lugar de anunciarla.</p>"
                    "<h4>6.3 Escalera de las R</h4>" + WORK(
                        STEP("Hasta dónde llega Segunda Pisada", "Pares recogidos sobre pares de marca propia vendidos.",
                             calc=["Tasa de recogida: 70.000 / 1.250.000 = 5,6%", "Reutilizados: 52.000 / 70.000 = 74%",
                                   "Ingresos: 52.000 × 62 + 26.000 × 30 = 4.004.000 €"])) + L(
                        "<b>R3 Reutilizar y R5 Restaurar:</b> 52.000 pares reacondicionados y revendidos.",
                        "<b>R4 Reparar:</b> 26.000 pares reparados a clientes.",
                        "<b>R8 Reciclar:</b> 18.000 pares triturados en granulado para suelas, el peldaño útil más bajo.",
                        "<b>Subir:</b> R1 Repensar y R2 Reducir, diseñando zapatos para repararse (suelas que se puedan cambiar), lo que también baja "
                        "la tasa de responsabilidad del productor; los datos de reparación, hoy en una hoja de cálculo, dicen a diseño qué modelos fallan.") +
                    "<p class=\"reco\">Objetivo para 2030: recoger el 15% de los pares vendidos (desde el 5,6%), con al menos el 80% de ellos "
                    "reutilizados o reparados, y todos los modelos nuevos diseñados para repararse.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Decir “no es greenwashing porque Vireo es de verdad sostenible”: se juzga la alegación, no la empresa.",
                                                           "Una doble materialidad con solo el lado del impacto.",
                                                           "Una respuesta sobre la escalera de las R sin nombrar los peldaños o sin objetivo.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR y Vireo Circular",
             stem="Basándote en los modelos de digitalización vistos en el curso y en la situación de Vireo a 2027: <b>7.1</b> Explica el marco "
                  "de modelos de negocio digitales del MIT CISR (20%). <b>7.2</b> Haz un diagnóstico de la posición actual de Vireo con las "
                  "dimensiones del modelo, justificándolo con datos del caso (40%). <b>7.3</b> Evalúa la propuesta Vireo Circular de Irene Sanz: "
                  "¿qué movimiento en el modelo representa, está Vireo preparada para él y qué recomiendas? (40%).",
             answer="<h4>Estructura (unos 18 minutos)</h4><p>El marco en tres líneas; Vireo en cada eje con cifras; la propuesta como un "
                    "movimiento en la matriz, la prueba de si está preparada y una recomendación por etapas.</p>"
                    "<h4>7.1 El marco</h4><p><b>El MIT CISR clasifica una empresa según dos preguntas: cuánto sabe de su cliente final "
                    "(conocimiento parcial o completo) y si controla su propia cadena de valor u orquesta un ecosistema en el que terceros, incluso "
                    "rivales, venden a través de ella a cambio de una comisión.</b></p>" + L(
                        "<b>Proveedor:</b> cadena de valor, conocimiento parcial; vende a través de otros; su ventaja está en el producto.",
                        "<b>Omnicanal:</b> cadena de valor, conocimiento completo; es dueño del cliente en todos los canales; su ventaja está en la "
                        "experiencia.",
                        "<b>Productor modular:</b> ecosistema, conocimiento parcial; una pieza que se enchufa a las plataformas de otros.",
                        "<b>Impulsor del ecosistema:</b> ecosistema, conocimiento completo; el destino donde venden otros; contenido, experiencia y "
                        "plataforma juntos, con el mayor crecimiento y los mayores márgenes.") +
                    "<h4>7.2 Vireo hoy</h4><p><b>Vireo está a medio camino entre proveedor y omnicanal: controla su cadena de valor y vende la "
                    "mitad de sus zapatos de forma directa, pero todavía no tiene una visión completa de su cliente.</b></p>" + WORK(
                        STEP("Cuánto vende Vireo de forma directa", "Tienda online propia más tiendas propias (Anexo 3).",
                             calc=["Directo, % de ventas: 30 + 18 = 48", "A través de intermediarios, % de ventas: 38 + 14 = 52",
                                   "Diferencia de margen bruto: 64 − 42 = 22 puntos"])) + L(
                        "<b>Conocimiento del cliente: parcial.</b> 410.000 clientes online y un 27% de repetición, pero tiendas en otro sistema, sin "
                        "identidad única y sin nadie responsable de los datos; el 52% de las ventas pasa por zapaterías y Modara, que se quedan el cliente.",
                        "<b>Diseño del negocio: cadena de valor.</b> Curtiduría, fábrica, marca y canales propios; ningún tercero vende a través de Vireo.",
                        "<b>Ventaja digital:</b> el producto (contenido), con la experiencia todavía por construir.") +
                    "<h4>7.3 Vireo Circular</h4><p><b>Vireo Circular es un movimiento hacia impulsor del ecosistema: otras marcas venderían a "
                    "través de Vireo y Vireo cobraría una comisión. La dirección es correcta, pero Vireo no está preparada: el modelo necesita "
                    "antes un conocimiento completo del cliente.</b></p>" + WORK(
                        STEP("El premio", "Comisión del 15% sobre las ventas previstas para 2030.",
                             calc=["Comisión: 30 × 0,15 = 4,5 M€ al año", "Inversión sobre comisión anual: 6 / 4,5 = 1,33 años"]),
                        STEP("Lo lejos que está del plan", "Marcas interesadas frente a marcas necesarias.",
                             calc=["Cobertura: 12 / 40 = 30%"])) + L(
                        "<b>A favor:</b> encaja con el propósito, con las normas de responsabilidad del productor y con los compradores jóvenes de "
                        "segunda mano; datos de muchas marcas; una comisión sin existencias.",
                        "<b>En contra:</b> solo 12 de 40 marcas, el mayor rival se niega, los 4,5 M€ dependen de llegar a 30 M€ de ventas, y Vireo "
                        "todavía no ve a sus propios clientes en todos los canales.") +
                    "<p class=\"reco\">Recomendación: completar primero el modelo omnicanal en 2027-2028 (una identidad de cliente en tiendas, "
                    "web y Segunda Pisada; un responsable de los datos; fidelización e historial de reparaciones), y después abrir Vireo Circular "
                    "en 2029 con un piloto con las 12 marcas y una decisión de seguir o parar al llegar a 10 M€ de ventas.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Llamar a Vireo impulsor del ecosistema porque vende online: por ella solo pasan sus propios productos.",
                                                           "Recomendar la plataforma sin el número (4,5) y la condición (antes, una visión completa del cliente).",
                                                           "Explicar los cuatro modelos sin situar a la empresa en los dos ejes con evidencias.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030, sistema de control y cuadro de mando integral",
             stem="Pregunta integradora. A partir de la situación empresarial descrita en el caso y de todo lo aprendido a lo largo del curso: "
                  "<b>8.1</b> ¿Cuál es tu recomendación estratégica final a Laura Pastor para 2027 a 2030? Haz una propuesta cualitativa y "
                  "cuantitativa que cubra la estrategia, la vía de crecimiento, la cartera y las decisiones que el consejo tiene sobre la mesa, con "
                  "un objetivo de ingresos y de margen para 2030 (80%). <b>8.2</b> Explica cómo el incentivo comercial de Vireo empuja en contra "
                  "de su estrategia y propón los cinco indicadores que debe seguir el consejo, con su objetivo para 2030 (20%).",
             answer="<h4>Estructura (unos 25 minutos)</h4><p>Una línea con la recomendación; la estrategia; la vía de crecimiento con Ansoff; "
                    "una línea por cada decisión sobre la mesa; los números de 2030; después el incentivo y cinco indicadores con objetivos.</p>"
                    "<h4>8.1 El plan</h4><p><b>Recomendación: Vireo debe seguir siendo un diferenciador focalizado y hacer demostrable su "
                    "diferencia, recuperar el margen con sus canales propios y entrar en Estados Unidos paso a paso, sin comprar crecimiento: 270 "
                    "millones de euros de ingresos y un margen EBITDA del 12% en 2030.</b></p>" + L(
                        "<b>Estrategia:</b> diferenciación focalizada construida sobre pruebas: huella verificada, piel sin cromo, hecho en Elche, "
                        "reparación.",
                        "<b>Penetración de mercado (Ansoff):</b> crecer en Urban cerca de un 10% al año, llevar ventas a los canales propios (del 48% "
                        "al 60% directo), cerrar o trasladar las 7 tiendas con pérdidas.",
                        "<b>Desarrollo de producto:</b> Mini solo si llega a un margen del 5% en 2028; Segunda Pisada como servicio de la marca.",
                        "<b>Desarrollo de mercado:</b> Estados Unidos con una filial propia, primero online (2028) y después tiendas; ni Trailmark ni "
                        "exclusividad de diez años.",
                        "<b>Diversificación:</b> ninguna; Vireo Circular abre en 2029 solo cuando la visión del cliente esté completa.",
                        "<b>Cartera:</b> invertir en Urban (estrella), mantener la curtiduría (vaca lechera) y financiar su mejora del agua, cosechar "
                        "la marca blanca a medida que se llena la fábrica, decidir sobre Mini en 2028.",
                        "<b>Operaciones:</b> ningún traslado a Portugal mientras Elche tenga capacidad libre.",
                        "<b>Alegación:</b> retirar ya el “neutro en carbono” y sustituirlo por una cifra verificada; los 0,9 M€ de créditos van a la "
                        "curtiduría.",
                        "<b>Financiación:</b> flujo de caja operativo y deuda por debajo de 2,5 veces el EBITDA; los 40 M€ del fondo por el 30% no "
                        "hacen falta para una entrada por fases y diluirían a la familia.") + WORK(
                        STEP("Ingresos en 2030", "La trayectoria de cada unidad (M€).",
                             calc=["Urban, +10% al año: 118 × 1,1 × 1,1 × 1,1 × 1,1 = 172,8",
                                   "Mini, +15% al año: 17 × 1,15 × 1,15 × 1,15 × 1,15 = 29,7",
                                   "Marca blanca, 0,5 millones de pares: 0,5 × 40 = 20",
                                   "Total: 172,8 + 29,7 + 20 + 12 + 10 + 25 = 269,5"],
                             r="La curtiduría con 12 M€, Segunda Pisada con 10 M€ y Estados Unidos con 25 M€ completan los 270 M€."),
                        STEP("Margen en 2030", "Vuelta al 12% gracias a la venta directa, los precios completos y menos tiendas con pérdidas.",
                             calc=["EBITDA: 270 × 0,12 = 32,4 M€", "Frente a 2026: 32,4 / 18,0 = 1,8 veces"])) +
                    "<h4>8.2 El incentivo y el cuadro de mando</h4><p><b>El bonus paga a los comerciales por los pares colocados en las zapaterías, "
                    "así que premia los descuentos: un sistema de control que mide volumen empuja una estrategia de diferenciación hacia el "
                    "precio.</b></p>" + L(
                        "<b>Efecto:</b> descuentos del 25% para cerrar pedidos, zapaterías vendiendo con un 30% de descuento, venta a precio completo "
                        "del 71% al 58% y conflicto de canal con la propia web de Vireo.",
                        "<b>Solución:</b> pagar por los pares vendidos al consumidor a precio completo y por el margen de cada zapatería, no por los "
                        "pares colocados.") + L(
                        "<b>Financiera:</b> margen EBITDA del 9,7% al 12%.",
                        "<b>Clientes:</b> venta a precio completo en zapaterías del 58% al 75%.",
                        "<b>Clientes:</b> repetición de compra en un año del 27% al 35%.",
                        "<b>Procesos internos:</b> huella verificada por par de 7,9 kg a 6,5 kg CO2e.",
                        "<b>Aprendizaje y crecimiento:</b> clientes con una identidad única en todos los canales, de ninguno al 80%.") +
                    "<p class=\"reco\">Principales riesgos: la curva de aprendizaje en Estados Unidos (devoluciones, coste de un cliente), la "
                    "reacción de las zapaterías al nuevo bonus y un golpe a la reputación mientras se retira la alegación; cada uno tiene arriba "
                    "su indicador.</p>"
                    "<h4>Dónde se pierden puntos</h4>" + L("Un plan cualitativo sin números para 2030: la pregunta pide las dos cosas.",
                                                           "Dejar sin respuesta decisiones que están sobre la mesa (Trailmark, Portugal, marca blanca, la alegación).",
                                                           "Indicadores sin cifra de partida ni objetivo.")),
    ],
)

CASES = [N13]
