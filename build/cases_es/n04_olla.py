"""qz-n04 Olla Viva: una start-up madrileña que decide si pivota a las oficinas o persevera con la suscripción a domicilio.
Un caso nuevo escrito para esta página con el formato del caso de clase (Termoibérica); las ocho preguntas siguen el examen final
del curso pasado (Veritas). Todas las empresas, personas y cifras son ficticias."""
from working import WORK, STEP


# ------------------------------------------------------------------ html helpers
def T(rows, head, num=()):
    return ('<div class="tbl"><table><thead><tr>' +
            "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
            "</tr></thead><tbody>" +
            "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>"
                    for r in rows) +
            "</tbody></table></div>")


def P(s):
    return "<p>%s</p>" % s


def UL(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def H(s):
    return "<h4>%s</h4>" % s


def RECO(s):
    return '<p class="reco">%s</p>' % s


# ================================================================== el caso
OLLA = dict(
    id="qz-n04", kind="new", order=4,
    title="Olla Viva: pivotar o perseverar",
    toc="Olla Viva",
    top=[2, 5, 3, 6, 4, 7, 8],
    meta="Lean Startup, economía unitaria y todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Start-up de alimentación", type="Lean Startup, pivote y economía unitaria",
              brief="Una start-up madrileña que vende comida casera en tarros de cristal dejó de crecer a domicilio mientras despegaba un "
                    "piloto de neveras en oficinas. La caja dura cuatro meses y un fondo pide foco.",
              ask="¿Perseverar a domicilio, pivotar a las oficinas o hacer las dos cosas, y con qué plan para 2027-2029?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Olla Viva, caso docente ficticio",
             title="Olla Viva: pivotar o perseverar", sub="Caso sobre Lean Startup, modelos de negocio y elección estratégica"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final "
           "del curso pasado.",
    context=[
        H("1. Olla Viva: cocina de casa en un tarro de cristal"),
        P("Olla Viva S.L. cocina platos preparados caseros y saludables en una cocina central de Getafe, al sur de Madrid, y los vende en "
          "tarros de cristal retornables. La fundaron en enero de 2025 Irene Salvat y Pablo Mena, dos ingenieros industriales que "
          "compartían piso en Chamberí y trabajaban sesenta horas semanales, ella en una consultora y él en la automoción. En 2026 la empresa facturó 1,93 millones de euros, tenía 24 empleados y perdió 1,08 millones de EBITDA. "
          "Irene es la consejera delegada; Pablo dirige la cocina, las compras y la logística."),
        P("En noviembre de 2024, hartos de pedir comida a domicilio, publicaron un formulario en cinco grupos de WhatsApp de amigos: un menú semanal de cinco platos caseros y saludables por 49 €, entregado el domingo por "
          "la tarde en tarros de cristal que se devolvían a la semana siguiente. Cocinaban los sábados en el restaurante de un tío de Pablo en Carabanchel y repartían en su coche. La primera semana pagaron 38 personas por transferencia; en Navidad eran "
          "90. Irene llamó a cada cliente tras la segunda entrega, y tres semanas después había cambiado la mitad de las recetas. Al "
          "constituir la empresa pintaron su misión en la pared de la cocina: «comida casera y saludable para quien no tiene tiempo de "
          "cocinar»."),
        P("En 2025 el experimento se convirtió en empresa. Los fundadores alquilaron una cocina de 600 m² en un polígono de Getafe, "
          "capaz de producir 30.000 platos al mes, y contrataron como jefa de cocina a Nuria Campos, doce años en restaurantes familiares "
          "y autora de las 40 recetas de la marca, y a seis cocineros. Para la verdura firmaron "
          "un contrato de dos años, hasta diciembre de 2027, con Huertas del Tajo, una cooperativa de 30 agricultores de Aranjuez que aporta el "
          "60 % de la verdura, con una compra mínima de 9 toneladas al mes, suficiente para unos 15.000 platos. El reparto a domicilio se "
          "externalizó a Pedalea Madrid, una cooperativa de nueve repartidores en bicicletas eléctricas de carga, pagados por horas con un "
          "contrato hasta junio de 2027. Retorna el 82 % de los tarros, que se recogen en la entrega siguiente y se lavan en la cocina."),
        P("El dinero llegó así: 300.000 € de familia y amigos en febrero de 2025; una ronda semilla de 1,2 millones en octubre de "
          "2025 con once business angels, liderada por Tomás Herrera, antiguo director de marketing de una multinacional de gran consumo que "
          "invirtió 400.000 € y entró en el consejo; y un préstamo participativo público de 400.000 € en mayo de 2026. Tras la ronda semilla "
          "los fundadores tenían el 72 % del capital, familia y amigos el 8 % y los business angels el 20 %. El consejo tiene cuatro miembros: "
          "los dos fundadores, Tomás Herrera y una consejera independiente, Beatriz Lozano, antigua directora financiera de un grupo de "
          "restauración colectiva."),
        H("2. Crecer sin crecer"),
        P("A domicilio, Olla Viva tenía algo que sus rivales no: comida que sabía a hecha por una persona, un tarro que quedaba bien en "
          "Instagram y una historia que gustaba a los periodistas. Los seguidores pasaron de 3.000 a 52.000 en dos "
          "años, la prensa y la televisión hablaron de los tarros, y el equipo celebraba cada 50.000 platos servidos con una tarta. En diciembre de "
          "2026 Olla Viva había entregado 287.000 platos a domicilio."),
        P("Detrás de las celebraciones, la suscripción había dejado de crecer. Desde finales de 2025 los suscriptores activos se quedaron en "
          "torno a 1.000 y en diciembre de 2026 bajaron a 900, aunque el marketing de pago (anuncios en Instagram y Google) subió de "
          "57.600 € en el cuarto trimestre de 2025 a 84.000 € en el tercero de 2026 (Anexo 1). Cada suscriptor nuevo costaba más y duraba "
          "menos: la tasa de bajas mensual pasó del 9 % a principios de 2025 al 26 % a finales de 2026. En una encuesta a 300 clientes dados de baja, el 41 % dijo que el menú se repetía, el 27 % habló del precio, el 18 % de la entrega única en domingo y el "
          "14 % de otros motivos."),
        P("El equipo respondió construyendo: en dieciocho meses lanzó una app nueva (cinco meses de trabajo y 85.000 €), rediseñó los "
          "tarros, añadió 25 recetas, creó un programa de fidelización y una línea alta en proteína. Ningún cambio se probó antes con un "
          "grupo pequeño y nadie midió si alguno reducía las bajas. La reunión de los lunes miraba seguidores, platos servidos y prensa. «Estábamos tan ocupados que creíamos que estábamos aprendiendo», reconoce Pablo."),
        P("El mercado tampoco ayudaba. Los platos preparados saludables a domicilio en Madrid, en suscripción o por pedido, movieron unos 85 "
          "millones de euros en 2026 y crecen alrededor de un 6 % al año tras el auge de la pandemia. El líder, Cocinario, "
          "pertenece a un gran grupo de alimentación, vende 18,7 millones al año en Madrid desde una cocina industrial de 200.000 platos al "
          "mes y cobra 5,90 € por plato frente a los 9,80 € de Olla Viva, con una carta de 60 platos que cambia cada semana. Una treintena de marcas pequeñas, las apps de reparto y los supermercados se reparten el resto. "
          "Cualquiera se cancela en dos clics, y en 2026 llegar a la misma audiencia de Instagram costó un 35 % más."),
        H("3. Un accidente en una oficina"),
        P("En marzo de 2026 Laura Prieto, directora de personas de Kódigo Labs, una empresa de software con 140 empleados en una oficina de "
          "Méndez Álvaro sin comedor, escribió a Olla Viva. Sus empleados gastaban entre 12 y 15 € al día en apps de reparto o usaban los "
          "cheques comida que ella pagaba, 9 € por día laborable. Irene lo trató como un experimento: escribió la hipótesis («al menos 300 platos al mes y ninguna baja en tres meses»), alquiló una nevera inteligente con "
          "lector de tarjetas y, desde abril, la llenaba cada mañana a las ocho desde una furgoneta. Cada plato costaba 6,50 €: la empresa "
          "pagaba la mitad a través de la app y el empleado 3,25 €. El primer mes los empleados compraron 380 platos."),
        P("El boca a boca entre directores de personas extendió el piloto, y en julio Olla Viva contrató a su primer comercial, Andrés "
          "Gil. A finales de diciembre de 2026 habían firmado 17 empresas y una se había dado de baja al mudarse a un edificio con comedor: 16 "
          "puntos activos, cada uno con unos 400 platos al mes. Alrededor del 8 % de los platos que se ponen en las neveras no se vende. La "
          "app tiene 2.300 empleados registrados y el 64 % compra al menos dos veces por semana. Olla Viva es dueña de las neveras, de "
          "4.500 € cada una, y regala el primer mes a cada cliente nuevo. El trabajo híbrido limita el volumen: en Madrid se va a la oficina 3,2 días por semana de media, y los viernes se vende un tercio que los martes."),
        T([
            ["Coste para la empresa", "Subvención de 4–5 € por plato, más espacio y equipos", "9 € por día laborable y empleado",
             "Nada, o una ayuda", "150 € al mes por nevera; subvención opcional", "La mitad de cada plato: 3,25 €"],
            ["Precio para el empleado", "5–6 €", "Lo cubre el cheque, más el exceso", "12–15 € con envío", "5,90–7,50 € (media 6,40 €)",
             "3,25 €"],
            ["Tamaño mínimo", "Unos 300 empleados", "Ninguno", "Ninguno", "Unos 50 empleados", "Unos 80 empleados (400 platos al mes)"],
            ["Puesta en marcha", "6 a 12 meses", "Inmediato", "Inmediato", "Dos semanas", "Dos semanas"],
            ["Comida", "Colectividades, caliente", "Lo que haya cerca", "Comida rápida, a menudo tarde",
             "Industrial, 7 días de vida útil", "Casera, cocinada la noche anterior"],
            ["Principal debilidad", "Coste fijo y espacio", "Caro; una hora fuera de la oficina", "Precio y salud", "Comida genérica",
             "8 % de merma; una sola cocina"],
        ], ["", "Comedor de empresa", "Cheques comida", "Apps de reparto", "Neveras Fresquibox", "Olla Viva Office"]),
        P("La comida en el trabajo es otro mercado. La comida desatendida en centros de trabajo de Madrid, neveras inteligentes y "
          "micromercados, vendió unos 14 millones de euros en 2026 y crece un 35 % al año. El líder, Fresquibox, ha levantado 20 millones, "
          "tiene 220 neveras en Madrid y Barcelona y vendió 5,6 millones en Madrid; las grandes de restauración colectiva empiezan a ofrecer neveras a clientes sin tamaño para un comedor. En noviembre Benefix, una plataforma de beneficios para "
          "empleados con 1.200 empresas clientes en España, 300 de ellas en Madrid, ofreció incluir Olla Viva Office en su catálogo, para que "
          "los empleados pagaran con su retribución flexible, por una comisión del 12 % de cada plato vendido así. Benefix "
          "pasaría además contactos a Andrés."),
        P("Irene lleva una tabla semanal con los platos, la merma y los pagos de cada punto, cohorte a cohorte. «Es lo primero que hacemos bien "
          "desde el formulario de WhatsApp», dice."),
        H("4. Lo que se está rompiendo"),
        P("<b>Caja.</b> A 31 de diciembre de 2026 Olla Viva tenía 380.000 € en el banco y quemaba 95.000 € al mes, 26.000 € de ellos en "
          "marketing de pago de la suscripción a domicilio (Anexo 2). Cierzo Ventures, un fondo madrileño de capital "
          "riesgo, ofrece liderar una ronda de 1,5 millones con una valoración previa de 4,5 millones y tres condiciones: foco "
          "en oficinas, 40 puntos activos a 30 de junio de 2027 y un puesto en el consejo con informes mensuales. La oferta vence el 31 de "
          "enero de 2027. Cada punto nuevo cuesta 3.000 € de tiempo comercial y mes gratis, más la nevera de 4.500 €."),
        P("<b>El negocio a domicilio.</b> Cocinario ha ofrecido 140.000 € por quedarse con la suscripción a domicilio: los suscriptores que "
          "acepten el traspaso, el derecho a vender a domicilio con el nombre Olla Viva durante tres años y el contrato de los repartidores. "
          "La oferta vale hasta el 31 de marzo de 2027. Tomás Herrera lo llama «vender el alma por seis semanas de caja»."),
        P("<b>La cocina.</b> En diciembre la cocina produjo unos 19.900 platos, dos tercios de su capacidad. Los platos de oficina son "
          "distintos: deben aguantar tres días en nevera y pasar por un microondas, mientras que los de casa se cocinan el sábado para toda la "
          "semana. El equipo lleva ahora dos planes de producción, uno los sábados y otro cada noche, y los platos de oficina que no se venden "
          "se tiran, porque el banco de alimentos de Getafe no los acepta sin registro de temperatura."),
        P("<b>Las personas.</b> Nuria Campos no está contenta: vino a cocinar para familias, y el turno de noche de las neveras ha caído sobre "
          "su equipo. Dos cocineros se fueron en otoño. Pablo está unido al negocio a domicilio que creó. Andrés firma unos dos "
          "puntos al mes; llegar a 40 en junio exigiría cuatro."),
        P("<b>Los socios.</b> Una furgoneta eléctrica cubre la ruta de oficinas en una mañana. Si las oficinas sustituyen a los hogares, "
          "Pedalea Madrid perdería un 70 % de sus horas antes de que su contrato acabe en junio de 2027. El mínimo de 9 toneladas al mes de Huertas del Tajo sigue vigente hasta diciembre de 2027."),
        P("<b>Las normas.</b> Desde el 1 de marzo de 2027 Madrid exigirá que "
          "las neveras desatendidas con platos preparados envíen registros continuos de temperatura a un registro municipal y que cada tarro "
          "lleve todos sus alérgenos. Cada una de las 16 neveras de Olla Viva necesita un kit de telemetría de 600 €; las nuevas lo incluyen "
          "al mismo precio."),
        H("5. La decisión"),
        P("El consejo se reúne el 14 de enero de 2027 en la sala de reuniones de la cocina de Getafe, y Elena Vidal, socia de Cierzo, se unirá "
          "en la segunda hora. Tomás Herrera invirtió en una marca de consumo y propone recortar costes, arreglar el "
          "menú y perseverar a domicilio. Pablo quiere hacer las dos cosas, porque la suscripción es la marca, la razón por la que Nuria sigue "
          "y el volumen que necesitan los agricultores. Beatriz Lozano, la consejera independiente, cree que los números ya han decidido. Irene Salvat tiene que presentar una propuesta en tres partes:"),
        "<ol><li>Un diagnóstico: qué han enseñado a Olla Viva dos años de suscripción a domicilio y nueve meses de oficinas, con la economía "
        "unitaria de cada negocio y la caja que queda.</li>"
        "<li>La decisión: perseverar, pivotar a las oficinas o hacer las dos cosas; qué hacer con la suscripción y con la oferta de "
        "Cocinario; y cómo competirá Olla Viva Office frente a Fresquibox, las empresas de restauración colectiva y los cheques comida.</li>"
        "<li>Un plan para 2027-2029: los experimentos de los seis primeros meses con sus umbrales, los hitos pactados con el fondo, la caja "
        "que necesita cada paso y los indicadores que el consejo revisará cada mes.</li></ol>",
        P("Irene sabe que el dinero de Cierzo da para unos dos años y que, si la empresa apuesta por el cliente equivocado, no habrá segunda "
          "ronda. En la pared de su despacho tiene enmarcado el formulario de WhatsApp de noviembre de 2024."),
    ],
    exhibits=[
        dict(title="Anexo 1. Suscripción a domicilio: cifras trimestrales de 2025 y 2026",
             html=T([
                 ["Seguidores en Instagram (miles)", "3", "8", "15", "24", "33", "41", "48", "52"],
                 ["Platos entregados a domicilio, acumulado (miles)", "7", "30", "65", "109", "155", "201", "245", "287"],
                 ["Marketing de pago (miles de €)", "13,0", "31,2", "45,6", "57,6", "66,0", "77,0", "84,0", "78,0"],
                 ["Suscriptores nuevos", "260", "520", "570", "640", "660", "700", "700", "600"],
                 ["Suscriptores activos al cierre", "240", "620", "870", "1.010", "1.030", "1.020", "970", "900"],
                 ["Tasa de bajas mensual", "9 %", "12 %", "15 %", "18 %", "21 %", "23 %", "25 %", "26 %"],
             ], ["", "T1 25", "T2 25", "T3 25", "T4 25", "T1 26", "T2 26", "T3 26", "T4 26"], num=(1, 2, 3, 4, 5, 6, 7, 8)) +
             P("Bajas: media mensual del trimestre. Cada suscriptor compra 3,0 cajas de cinco platos al mes.")),
        dict(title="Anexo 2. Economía unitaria y resultados",
             html=T([
                 ["Precio", "49 € por caja de 5 platos (9,80 € el plato)", "6,50 € por plato, la mitad la paga la empresa"],
                 ["Volumen por cliente", "3,0 cajas al mes", "400 platos al mes por punto"],
                 ["Ingreso por cliente y mes", "147 €", "2.600 € por punto"],
                 ["Costes variables", "35,60 € por caja: comida y tarro 19,50 €, repartidores 9,00 €, lavado y tarros perdidos 3,10 €, pago y "
                  "app 1,50 €, descuentos 2,50 €", "1.600 € por punto y mes: comida y envase 1.040 €, platos no vendidos 90 €, ruta de "
                  "furgoneta 300 €, pago, app y telemetría 170 €"],
                 ["Contribución por cliente y mes", "40,20 € (3 cajas de 13,40 €)", "1.000 € por punto"],
                 ["Coste de adquisición", "Marketing de pago ÷ suscriptores nuevos (Anexo 1)", "3.000 € de tiempo comercial y mes gratis, más "
                  "una nevera de 4.500 € propiedad de Olla Viva"],
                 ["Bajas", "Tasa de bajas mensual del Anexo 1", "1 en unos 70 meses-punto; los fundadores planifican con un 2 % al mes"],
                 ["Clientes a 31 de diciembre de 2026", "900 suscriptores", "16 puntos activos"],
             ], ["Economía unitaria, diciembre de 2026", "Suscripción a domicilio", "Olla Viva Office"]) +
             P("Valor de vida del cliente (LTV) = contribución mensual ÷ tasa de bajas mensual.") +
             T([
                 ["Ingresos, suscripción a domicilio", "1.750", "132,3"],
                 ["Ingresos, oficinas", "182", "41,6"],
                 ["Contribución, suscripción a domicilio", "480", "36,2"],
                 ["Contribución, oficinas", "70", "16,0"],
                 ["Marketing de pago, suscripción a domicilio", "(305)", "(26,0)"],
                 ["Costes fijos: cocina, plantilla, app, oficina central", "(1.328)", "(121,2)"],
                 ["EBITDA", "(1.083)", "(95,0)"],
                 ["Compra de neveras", "(77)", "0"],
                 ["Caja consumida", "(1.160)", "(95,0)"],
                 ["Caja a 31 de diciembre de 2026", "380", "380"],
             ], ["Resultados (miles de €)", "Año 2026", "Diciembre de 2026"], num=(1, 2))),
        dict(title="Anexo 3. Voces de la organización (diciembre de 2026)",
             html=T([
                 ["Tomás Herrera, business angel principal (400.000 €)", "«Invertí en una marca de consumo con 52.000 seguidores, no en una "
                  "empresa de máquinas expendedoras. Arreglad el menú y las familias se quedarán.»"],
                 ["Elena Vidal, socia de Cierzo Ventures", "«Lideramos la ronda si hay foco: 40 puntos en junio. Dos negocios con un balance tan "
                  "pequeño son dos medios negocios.»"],
                 ["Nuria Campos, jefa de cocina", "«Vine a cocinar para familias, no a llenar neveras. Si el menú de oficina es comida de verdad, "
                  "quiero diseñarlo; si es combustible, buscad a otra persona.»"],
                 ["Pedalea Madrid, cooperativa de repartidores", "«Una furgoneta a las oficinas cada mañana son un 70 % menos de horas para "
                  "nosotros. Tenemos contrato hasta junio y nueve familias.»"],
                 ["Huertas del Tajo, cooperativa agrícola", "«Plantamos para vosotros. Nuestro contrato tiene volúmenes mínimos hasta diciembre "
                  "de 2027.»"],
                 ["Laura Prieto, directora de personas, Kódigo Labs", "«A mi gente le encanta y nos cuesta mucho menos que los cheques. Nuestro "
                  "director financiero quiere las cifras cada trimestre.»"],
                 ["Andrés Gil, comercial", "«Los directores de personas dicen que sí en la primera reunión; el financiero tarda seis semanas. "
                  "Benefix me abriría puertas a las que no llego.»"],
                 ["Un suscriptor, reseña en internet", "«La comida es estupenda, pero el menú se repite cada dos semanas. He pausado tres veces.»"],
             ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas y barreras de entrada: comida a domicilio y en la oficina",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Olla Viva, en el año 2027: <b>1.1</b> Para evaluar el mercado de "
                  "platos preparados saludables a domicilio en Madrid, identifica el modelo más adecuado de los vistos en el curso, explícalo y "
                  "aplícalo, concluyendo sobre el atractivo de ese mercado para una empresa como Olla Viva (40%). <b>1.2</b> Aplica el mismo "
                  "modelo al mercado de la comida en el trabajo y compara los dos mercados (30%). <b>1.3</b> ¿Qué barreras de entrada protegen "
                  "cada negocio y cuáles podría construir Olla Viva en las oficinas? (30%).",
             answer=H("Estructura") + P("Tres partes, con pesos 40/30/30: las cinco fuerzas del mercado a domicilio con una conclusión; las mismas "
                                        "fuerzas en oficinas, una al lado de la otra; y las barreras que existen y las que Olla Viva puede "
                                        "construir.") +
             H("1.1 El modelo: las cinco fuerzas de Porter") +
             P("Las cinco fuerzas explican cuánto beneficio deja un sector a sus empresas: rivalidad, amenaza de entrada, sustitutivos, poder de "
               "los clientes y poder de los proveedores. Cuanto más fuertes, menos beneficio. El sector es el de <b>platos preparados saludables "
               "a domicilio en Madrid</b>: 85 M€ en 2026, con un crecimiento del 6 % anual.") +
             WORK(STEP("El tamaño de los jugadores", "Cuotas del mercado a domicilio en 2026.",
                       calc=["Cocinario: 18,7 / 85 = 22%",
                             "Olla Viva a domicilio: 1,75 / 85 = 2,1%",
                             "Cocinario frente a Olla Viva: 18,7 / 1,75 = 10,7 veces"],
                       r="El líder es más de diez veces mayor que Olla Viva a domicilio.")) +
             UL(["<b>Rivalidad: alta.</b> Cocinario vende a 5,90 € el plato frente a 9,80 €, cambia 60 platos cada semana y tiene una cocina de "
                 "200.000 platos al mes; treinta marcas pequeñas, las apps y los supermercados se disputan el resto. Con un 6 % de crecimiento, "
                 "cada cliente nuevo se le quita a un rival.",
                 "<b>Amenaza de entrada: alta.</b> Una cocina se alquila, las recetas se copian e Instagram está abierto a todos: la propia Olla "
                 "Viva entró con un formulario y una cocina prestada.",
                 "<b>Sustitutivos: altos.</b> Cocinar en casa, platos preparados del supermercado, apps de reparto, comer fuera.",
                 "<b>Poder de los clientes: alto.</b> Sin coste de cambio (dos clics), bajas del 26 % al mes, y el 27 % de los que se van cita "
                 "el precio.",
                 "<b>Poder de los proveedores: medio.</b> Los agricultores dependen de Olla Viva, pero el mínimo de 9 toneladas ata a la "
                 "empresa; la plataforma que le vende clientes, Instagram, subió sus precios un 35 % en 2026."]) +
             RECO("El mercado a domicilio es <b>poco atractivo para un jugador pequeño</b>: maduro, saturado, con clientes poderosos y un coste de "
                  "captación creciente. Solo gana dinero la escala (Cocinario) o un nicho muy fiel.") +
             H("1.2 El mercado de la oficina, comparado") +
             WORK(STEP("Cuotas de la comida en el trabajo en Madrid", "Comida desatendida, 14 M€ en 2026, con un crecimiento del 35 % anual.",
                       calc=["Fresquibox: 5,6 / 14 = 40%",
                             "Olla Viva Office: 0,18 / 14 = 1,3%"])) +
             T([
                 ["Rivalidad", "Alta: líder con escala, guerra de precios", "Media y creciente: Fresquibox tiene el 40 %, entran las de restauración colectiva, pero un 35 % de crecimiento deja sitio"],
                 ["Amenaza de entrada", "Alta", "Media: neveras, rutas, venta B2B, y la norma sanitaria de marzo de 2027 añade coste"],
                 ["Sustitutivos", "Altos", "Medios: cheques, apps y comedores, todos más caros para la empresa o el empleado"],
                 ["Poder de los clientes", "Alto: particulares, sin coste de cambio", "Medio: firma una empresa y se instala una nevera; 1 baja en 70 meses-punto"],
                 ["Poder de los proveedores", "Medio (anuncios, agricultores)", "Medio: agricultores, fabricantes de neveras, y Benefix como canal que pide un 12 %"],
             ], ["Fuerza", "Comida a domicilio", "Comida en el trabajo"]) +
             RECO("La comida en el trabajo es <b>más atractiva</b>: crece más, los clientes se quedan más y el líder compite con comida industrial, "
                  "no con cocina casera.") +
             H("1.3 Barreras de entrada") +
             UL(["<b>A domicilio: casi ninguna.</b> Marca y recetas se copian; los seguidores no son fidelidad (bajas del 26 %).",
                 "<b>En oficinas hoy: bajas a medias.</b> La nevera instalada y el hábito de 2.300 usuarios de la app son costes de cambio; la "
                 "nueva norma sanitaria (telemetría, alérgenos) encarece la entrada.",
                 "<b>Barreras que Olla Viva puede construir</b>: densidad de rutas por distrito (una furgoneta, más puntos, menos coste por "
                 "punto); contratos de 12 meses con los clientes; recetas pensadas para tres días en nevera; datos de la app para prever la "
                 "demanda de cada punto y reducir la merma; ser el primer operador que cumple la norma el 1 de marzo de 2027; el catálogo de "
                 "Benefix."]) +
             RECO("Olla Viva debe competir donde se pueden levantar barreras: en oficinas, con densidad en pocos distritos de Madrid, no en un "
                  "mercado a domicilio donde puede entrar cualquier cocinero con Instagram.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="Lean Startup: MVP, aprendizaje validado y pivote",
             stem="Teniendo en cuenta cómo nació Olla Viva y cómo ha crecido desde entonces: <b>2.1</b> Explica el método Lean Startup y valora si "
                  "la prueba de noviembre de 2024 fue un buen producto mínimo viable (30%). <b>2.2</b> ¿Qué hipótesis (de valor y de "
                  "crecimiento) ha validado Olla Viva y cuáles no, y qué métricas son de vanidad y cuáles accionables? Apóyalo con las cifras del "
                  "caso (40%). <b>2.3</b> ¿Es el paso a las oficinas un pivote? ¿De qué tipo, y debe Olla Viva pivotar o perseverar? (30%).",
             answer=H("Estructura") + P("El método y el juicio sobre el MVP; una tabla de hipótesis con evidencias y los dos tipos de métrica; "
                                        "después el tipo de pivote y la decisión.") +
             H("2.1 El método y el MVP") +
             P("Lean Startup trata un negocio nuevo como un conjunto de hipótesis que hay que probar. El ciclo <b>crear, medir, aprender</b> "
               "construye lo mínimo que prueba la hipótesis más arriesgada (el <b>producto mínimo viable</b>), mide comportamiento real con "
               "métricas accionables y aprende si hay que <b>pivotar o perseverar</b>. El progreso es aprendizaje validado, no actividad.") +
             UL(["<b>Un buen MVP</b>: un formulario en cinco grupos de WhatsApp, una cocina prestada y un coche particular. Barato, hecho en días, "
                 "y pedía dinero de verdad: pagaron 38 personas la primera semana y 90 en Navidad.",
                 "<b>El ciclo funcionó</b>: Irene llamó a cada cliente y la mitad de las recetas cambió en tres semanas.",
                 "<b>Su límite</b>: probó el valor entre amigos de amigos, los primeros usuarios. No decía nada de si desconocidos captados con "
                 "anuncios se quedarían."]) +
             RECO("Un MVP de manual para la hipótesis de valor; el error vino después, cuando la empresa dejó de experimentar.") +
             H("2.2 Hipótesis y métricas") +
             WORK(STEP("La hipótesis de crecimiento en números", "Coste de un suscriptor nuevo (marketing de pago ÷ suscriptores nuevos, Anexo 1) "
                       "al principio y al final, frente a la métrica de vanidad.",
                       calc=["CAC T1 2025: 13.000 / 260 = 50 €",
                             "CAC T4 2026: 78.000 / 600 = 130 €",
                             "Aumento del CAC: 130 / 50 = 2,6 veces",
                             "Seguidores: 52 / 3 = 17,3 veces",
                             "Suscriptores T4 26 frente a T4 25: 900 / 1.010 = 89%"],
                       r="Los seguidores se multiplicaron por 17 mientras cada cliente costaba 2,6 veces más y la base bajaba un 11 %.")) +
             T([
                 ["Valor, a domicilio", "38 pagaron la primera semana; 1.000 suscriptores; pero el 41 % de las bajas cita un menú repetitivo", "Validada para los primeros usuarios"],
                 ["Crecimiento, a domicilio", "CAC de 50 a 130 €; bajas del 9 % al 26 %; base estancada y luego a la baja", "<b>Rechazada</b>"],
                 ["Valor, en oficinas", "17 empresas firmadas, 1 baja; 400 platos por punto; el 64 % de los usuarios compra dos veces por semana", "Validada (muestra pequeña)"],
                 ["Crecimiento, en oficinas", "Dos puntos al mes con un comercial; Benefix sin probar", "Por probar"],
             ], ["Hipótesis", "Evidencia", "Veredicto"]) +
             UL(["<b>Métricas de vanidad</b>: seguidores en Instagram, platos servidos acumulados, apariciones en prensa, la tarta cada 50.000 "
                 "platos. Solo suben y no dicen al equipo qué hacer.",
                 "<b>Métricas accionables</b>: CAC por trimestre, bajas mensuales por cohorte, contribución por caja y por punto, platos y merma "
                 "por punto, tasa de repetición. Unen una causa con un efecto.",
                 "<b>Modo construir</b>: app, tarros, 25 recetas, fidelización, nada probado ni medido sobre las bajas. Actividad, no "
                 "aprendizaje."]) +
             RECO("A domicilio Olla Viva validó el valor pero no el crecimiento; en oficinas ha recorrido bien el ciclo, con una hipótesis escrita "
                  "y una tabla semanal por cohortes.") +
             H("2.3 Un pivote, y de qué tipo") +
             P("Un pivote es un cambio estructurado de un elemento del modelo de negocio para probar una nueva hipótesis fundamental manteniendo "
               "la visión. Pasar a las oficinas es un <b>pivote de segmento de cliente</b> (empresas y sus empleados en lugar de hogares), con un "
               "cambio de <b>arquitectura de negocio</b> (de B2C a B2B) y un nuevo <b>motor de crecimiento</b> (venta y boca a boca en lugar de "
               "anuncios). Se mantienen la misión, la cocina, las recetas y los agricultores.") +
             RECO("<b>Pivotar.</b> Perseverar es volver a apostar por una hipótesis de crecimiento que dieciocho meses y 305.000 € de marketing en "
                  "2026 han rechazado. La hipótesis de oficinas ha superado sus primeras pruebas; su motor de crecimiento es lo siguiente que "
                  "hay que probar.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Economía unitaria: CAC, LTV, bajas y autonomía de caja",
             stem="Con las cifras del caso (Anexos 1 y 2): <b>3.1</b> Calcula el CAC, el LTV, la ratio LTV/CAC y los meses necesarios para "
                  "recuperar el CAC de la suscripción a domicilio en el T1 de 2025 y en el T4 de 2026, y de Olla Viva Office (cuenta la nevera "
                  "como parte del coste de adquisición); repite la ratio de oficinas con una tasa de bajas mensual del 5% (50%). <b>3.2</b> "
                  "Calcula la autonomía de caja hoy, sin marketing de pago a domicilio y con la ronda de Cierzo, y la caja necesaria para llegar "
                  "a 40 puntos en junio de 2027 (30%). <b>3.3</b> Concluye: ¿qué negocio crea valor? (20%).",
             answer=H("Estructura") + P("Cada indicador con su fórmula, una tabla resumen, después la caja y un veredicto. La referencia habitual "
                                        "es una LTV/CAC de al menos 3.") +
             H("3.1 Economía unitaria") +
             WORK(STEP("CAC", "Marketing de pago del trimestre ÷ suscriptores nuevos; en un punto de oficina, venta y mes gratis más la nevera.",
                       f="CAC = gasto de adquisición ÷ clientes nuevos",
                       calc=["Domicilio T1 2025: 13.000 / 260 = 50 €",
                             "Domicilio T4 2026: 78.000 / 600 = 130 €",
                             "Punto de oficina: 3.000 + 4.500 = 7.500 €"]),
                  STEP("LTV", "Contribución mensual ÷ tasa de bajas mensual: la contribución durante la vida esperada del cliente.",
                       f="LTV = contribución mensual ÷ tasa de bajas mensual",
                       calc=["Domicilio T1 2025: 40,2 / 9% = 447 €",
                             "Domicilio T4 2026: 40,2 / 26% = 155 €",
                             "Oficina al 2%: 1.000 / 2% = 50.000 €",
                             "Oficina al 5%: 1.000 / 5% = 20.000 €"]),
                  STEP("LTV/CAC y recuperación", "La recuperación son los meses de contribución que devuelven el CAC.",
                       calc=["Domicilio T1 2025: 447 / 50 = 8,9",
                             "Domicilio T4 2026: 155 / 130 = 1,2",
                             "Oficina al 2%: 50.000 / 7.500 = 6,7",
                             "Oficina al 5%: 20.000 / 7.500 = 2,7",
                             "Recuperación domicilio T1 2025: 50 / 40,2 = 1,2 meses",
                             "Recuperación domicilio T4 2026: 130 / 40,2 = 3,2 meses",
                             "Recuperación oficina: 7.500 / 1.000 = 7,5 meses",
                             "Vida de un suscriptor T4 2026: 1 / 26% = 3,8 meses"])) +
             T([
                 ["CAC", "50 €", "130 €", "7.500 €", "7.500 €"],
                 ["Bajas mensuales", "9 %", "26 %", "2 %", "5 %"],
                 ["LTV", "447 €", "155 €", "50.000 €", "20.000 €"],
                 ["<b>LTV/CAC</b>", "<b>8,9</b>", "<b>1,2</b>", "<b>6,7</b>", "<b>2,7</b>"],
                 ["Recuperación", "1,2 meses", "3,2 meses", "7,5 meses", "7,5 meses"],
             ], ["", "Domicilio T1 2025", "Domicilio T4 2026", "Oficina, 2 %", "Oficina, 5 %"]) +
             RECO("Los primeros usuarios eran muy rentables; los clientes que hoy se captan con anuncios apenas devuelven su coste (1,2, y una "
                  "recuperación de 3,2 meses para una vida de 3,8). Un punto de oficina vale 6,7 veces su coste, y aún 2,7 con un 5 % de bajas.") +
             H("3.2 Caja") +
             WORK(STEP("Autonomía de caja", "Caja ÷ consumo mensual (miles de €).",
                       f="autonomía = caja ÷ consumo mensual",
                       calc=["Hoy: 380 / 95 = 4,0 meses",
                             "Consumo sin anuncios a domicilio: 95 − 26 = 69 k€",
                             "Sin anuncios a domicilio: 380 / 69 = 5,5 meses",
                             "Con la ronda: (380 + 1.500) / 69 = 27 meses"]),
                  STEP("Caja para llegar a 40 puntos", "24 puntos nuevos a 7.500 €, más un kit de telemetría para las 16 neveras actuales.",
                       calc=["Puntos nuevos: 40 − 16 = 24",
                             "Aperturas: 24 × 7.500 = 180.000 €",
                             "Telemetría: 16 × 600 = 9.600 €",
                             "Total: 180.000 + 9.600 = 189.600 €",
                             "Parte de la caja de hoy: 189,6 / 380 = 50%"])) +
             RECO("Sin la ronda, la caja se acaba en abril de 2027 (en junio sin anuncios a domicilio, antes en la práctica porque la contribución "
                  "a domicilio cae a medida que se van los suscriptores). El hito de 40 puntos se lleva por sí solo la mitad de la caja de hoy: "
                  "solo es alcanzable con la ronda.") +
             H("3.3 Conclusión") +
             UL(["La captación de pago a domicilio destruye valor en el margen: cada euro de anuncios devuelve unos 1,2 € de contribución antes de "
                 "costes fijos.",
                 "Las oficinas crean valor incluso con una tasa de bajas pesimista, pero el 2 % se apoya en una baja en unos 70 meses-punto: hay "
                 "que confirmarlo con más puntos y cohortes."]) +
             RECO("Parar el marketing de pago a domicilio en enero; llevar ese dinero a puntos de oficina, e informar de las bajas por cohorte cada "
                  "mes.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Estrategia competitiva: estrategias genéricas, Bowman y océano azul",
             stem="Teniendo en cuenta las alternativas que tienen las empresas de Madrid para dar de comer a sus empleados: <b>4.1</b> Identifica "
                  "la estrategia competitiva de la suscripción a domicilio y de Olla Viva Office con las estrategias genéricas de Porter y el "
                  "reloj estratégico de Bowman, y apóyala con evidencias (35%). <b>4.2</b> Aplica el marco del océano azul (eliminar, reducir, "
                  "incrementar, crear) a Olla Viva Office frente a los comedores, los cheques comida y Fresquibox (35%). <b>4.3</b> Calcula "
                  "cuánto ahorra un cliente como Kódigo Labs y concluye si la propuesta de oficinas es sostenible frente a Fresquibox y las "
                  "empresas de restauración colectiva (30%).",
             answer=H("Estructura") + P("Una posición para cada negocio con evidencias; una matriz ERIC; después los números del cliente y un "
                                        "juicio sobre la sostenibilidad.") +
             H("4.1 Estrategia genérica y Bowman") +
             P("Porter: una empresa obtiene rentabilidades superiores con liderazgo en costes o con diferenciación, en todo el mercado o en un "
               "segmento. El reloj de Bowman sitúa la oferta por precio y valor percibido.") +
             WORK(STEP("Posiciones de precio", "Precio por plato frente al rival principal de cada mercado.",
                       calc=["Prima frente a Cocinario: 9,80 / 5,90 = 1,66",
                             "Oficina frente a Fresquibox: 6,50 / 6,40 = 1,016",
                             "Precio del empleado frente al cheque: 3,25 / 9 = 36%"],
                       r="A domicilio Olla Viva cobra un 66 % más que el líder; en oficinas está a la par de Fresquibox.")) +
             UL(["<b>Domicilio: diferenciación en un segmento</b> (ruta 5 de Bowman): una prima del 66 % por sabor casero, tarros de cristal y una "
                 "historia, dirigida a un nicho de profesionales sin tiempo. La prima solo se sostiene si el cliente ve la diferencia, y el 41 % "
                 "se va porque el menú se repite.",
                 "<b>Oficina: diferenciación en un segmento</b> (oficinas de 80 a 300 empleados sin comedor) al precio de mercado, cerca de la "
                 "ruta <b>híbrida</b> 3 de Bowman frente a cheques y apps: el empleado paga 3,25 € en lugar de 9 a 15 € por mejor comida."]) +
             RECO("A domicilio la posición de prima ha perdido su base; en oficinas Olla Viva da más valor al mismo precio o a uno menor.") +
             H("4.2 Océano azul: la matriz ERIC") +
             T([
                 ["Eliminar", "La cuota por nevera (150 € al mes en Fresquibox); el mínimo de 300 empleados y el espacio de un comedor"],
                 ["Reducir", "El coste para la empresa frente a los cheques; el plazo de puesta en marcha, dos semanas frente a 6 a 12 meses"],
                 ["Incrementar", "La calidad de la comida: casera, cocinada la noche anterior, frente a platos industriales de 7 días"],
                 ["Crear", "El copago en la app; informes trimestrales de coste para personas y finanzas; datos de demanda por punto"],
             ], ["Acción", "Olla Viva Office"]) +
             P("La curva de valor se separa de las neveras industriales y copia la calidad del comedor sin su coste fijo: un comprador, el área de "
               "personas, al que ninguna opción atendía bien por debajo de 300 empleados.") +
             H("4.3 Cuánto ahorra un cliente y cuánto puede durar") +
             WORK(STEP("Ahorro de Kódigo Labs", "Coste por plato para la empresa con cheques (9 €) frente a Olla Viva (3,25 €), 400 platos al mes.",
                       calc=["Ahorro por plato: 9,00 − 3,25 = 5,75 €",
                             "Ahorro en porcentaje: 5,75 / 9,00 = 64%",
                             "Al mes: 400 × 5,75 = 2.300 €",
                             "Al año: 2.300 × 12 = 27.600 €"]),
                  STEP("Frente a Fresquibox", "Si la empresa paga la cuota y una subvención de 1,50 € por plato.",
                       calc=["Empresa con Fresquibox: 150 + 400 × 1,50 = 750 €",
                             "Empresa con Olla Viva: 400 × 3,25 = 1.300 €",
                             "Empleado con Fresquibox: 6,40 − 1,50 = 4,90 €"],
                       r="Fresquibox es más barato para la empresa; Olla Viva, para el empleado.")) +
             UL(["<b>A favor</b>: un ahorro grande y comprobable frente a los cheques; recetas y una jefa de cocina que los industriales no "
                 "tienen; costes de cambio una vez instalados la nevera y el hábito.",
                 "<b>En contra</b>: Fresquibox tiene 20 M€ y puede bajar su cuota o mejorar su comida; las de restauración colectiva pueden "
                 "copiar el modelo; una guerra de precios borraría una contribución de 1.000 € por punto."]) +
             RECO("Sostenible solo si Olla Viva mantiene la diferencia en la comida (Nuria, recetas para tres días en nevera), construye densidad "
                  "por distrito y vende el ahorro a los directores financieros en lugar de competir en precio con Fresquibox.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="VRIO, cadena de valor y modelo de negocio digital",
             stem="Teniendo en cuenta los recursos de Olla Viva y cómo trabaja: <b>5.1</b> Aplica el modelo VRIO a los principales recursos y "
                  "capacidades de Olla Viva y di cuáles se trasladan a las oficinas (40%). <b>5.2</b> ¿Qué actividades de la cadena de valor "
                  "cambian con el paso a las oficinas? Calcula el uso de la cocina hoy y con 40 puntos si el negocio a domicilio sigue igual "
                  "(30%). <b>5.3</b> Con los modelos de negocio digitales del MIT CISR, ¿dónde está Olla Viva hoy y hacia dónde debería ir Olla "
                  "Viva Office, teniendo en cuenta la oferta de Benefix? (30%).",
             answer=H("Estructura") + P("Una tabla VRIO con la consecuencia de cada recurso; la cadena de valor actividad por actividad con el "
                                        "cálculo de la cocina; después el cuadrante del MIT CISR hoy y el recomendado.") +
             H("5.1 VRIO") +
             P("Un recurso da una ventaja sostenible solo si es Valioso, Raro, difícil de Imitar y la empresa está Organizada para "
               "aprovecharlo.") +
             T([
                 ["Recetas de Nuria y cocina casera", "Sí", "Sí", "En parte: puede irse", "Sí", "Ventaja mientras siga", "Sí"],
                 ["Cocina de Getafe, 30.000 platos al mes", "Sí", "No", "No", "Sí", "Paridad", "Sí"],
                 ["Marca y 52.000 seguidores", "A domicilio", "No", "No", "Sí", "Paridad", "No: personas no compra por Instagram"],
                 ["Capacidad de experimentar (piloto, tabla de cohortes)", "Sí", "Sí", "En parte", "Desde 2026", "Ventaja temporal", "Sí"],
                 ["Suministro de Huertas del Tajo", "Sí", "En parte", "En parte", "Sí", "Ventaja temporal", "Sí"],
                 ["App con 2.300 empleados y sus datos", "Sí", "Sí", "En parte", "Empezando", "Ventaja temporal", "Sí"],
                 ["Neveras y ruta de la mañana", "Sí", "No: Fresquibox tiene 220", "No", "Sí", "Paridad hasta tener densidad", "Sí"],
             ], ["Recurso", "V", "R", "I", "O", "Resultado", "¿Se traslada?"]) +
             RECO("La ventaja está en la cocina y en la forma de aprender, no en la marca: casi todo lo que importa se traslada a las oficinas, y "
                  "el único recurso que no, la audiencia de Instagram, es el que más valora Tomás.") +
             H("5.2 Cadena de valor y cocina") +
             UL(["<b>Logística de entrada</b>: los mismos agricultores; la demanda se vuelve más estable entre semana.",
                 "<b>Operaciones</b>: recetas que aguantan tres días, turno de noche, control de merma por nevera.",
                 "<b>Logística de salida</b>: nueve repartidores el domingo pasan a ser una furgoneta cada mañana.",
                 "<b>Marketing y ventas</b>: los anuncios en Instagram pasan a ser venta B2B a personas y finanzas, y quizá Benefix.",
                 "<b>Servicio</b>: la atención al suscriptor pasa a ser gestión de cuentas, mantenimiento de neveras e informes trimestrales.",
                 "<b>Actividades de apoyo</b>: telemetría (tecnología), cocineros de noche y comerciales (personas), neveras (compras)."]) +
             WORK(STEP("Uso de la cocina", "A domicilio, 3 cajas de 5 platos al mes por suscriptor; capacidad de 30.000 platos al mes.",
                       calc=["Platos a domicilio hoy: 900 × 15 = 13.500",
                             "Platos de oficina hoy: 16 × 400 = 6.400",
                             "Total hoy: 13.500 + 6.400 = 19.900",
                             "Uso hoy: 19.900 / 30.000 = 66%",
                             "40 puntos, domicilio igual: 13.500 + 16.000 = 29.500",
                             "Uso: 29.500 / 30.000 = 98%"])) +
             RECO("Hacer las dos cosas al ritmo del fondo llena la cocina en junio y mantiene dos planes de producción: «las dos cosas» está cerca "
                  "del límite físico, no solo del financiero.") +
             H("5.3 Modelos de negocio digitales del MIT CISR") +
             P("El modelo cruza el conocimiento del cliente final (parcial o completo) con el diseño del negocio (cadena de valor propia o "
               "ecosistema): <b>Proveedor</b>, <b>Omnicanal</b>, <b>Productor modular</b> e <b>Impulsor del ecosistema</b>.") +
             UL(["<b>Hoy</b>: Olla Viva controla su cadena de valor y conoce a sus clientes finales por la suscripción y la app: un pequeño negocio "
                 "<b>Omnicanal</b> a domicilio, y en oficinas la app ya identifica a 2.300 usuarios.",
                 "<b>Benefix</b>: vender dentro del catálogo de Benefix convierte a Olla Viva en <b>Productor modular</b>, un producto enchufado a "
                 "la plataforma de otro, que se queda con la relación con el cliente y con un margen."]) +
             WORK(STEP("El coste del canal Benefix", "Un 12 % de cada plato de 6,50 € vendido por la plataforma.",
                       calc=["Comisión por plato: 6,50 × 12% = 0,78 €",
                             "Por punto: 400 × 0,78 = 312 €",
                             "Contribución por punto: 1.000 − 312 = 688 €"])) +
             RECO("Seguir siendo <b>Omnicanal</b> en oficinas: ser dueña de la app, los datos y la relación con el cliente. Usar Benefix para "
                  "conseguir contactos, idealmente con una tarifa única por cliente firmado, no como el lugar donde se paga cada plato. El papel "
                  "de Impulsor del ecosistema (otros productores en las neveras) es una opción posterior.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Matriz BCG, Ansoff y ciclo de vida",
             stem="Viendo Olla Viva como una cartera de dos negocios: <b>6.1</b> Sitúa la suscripción a domicilio y Olla Viva Office en la matriz "
                  "BCG, con los cálculos, di qué recomienda la matriz para cada uno y valora la oferta de Cocinario (40%). <b>6.2</b> Con la "
                  "matriz de Ansoff, clasifica las opciones de crecimiento de Olla Viva Office para 2027-2029 (más oficinas en Madrid, oficinas "
                  "en Barcelona, hospitales y universidades, desayunos y cenas para llevar) y recomienda una secuencia (35%). <b>6.3</b> ¿En qué "
                  "fase del ciclo de vida está cada mercado y qué implica? (25%).",
             answer=H("Estructura") + P("Los dos negocios en la matriz con sus números y el precio que ofrece Cocinario; las opciones de Ansoff "
                                        "en una tabla con una secuencia; después la fase del ciclo de vida de cada mercado.") +
             H("6.1 La matriz BCG") +
             P("La matriz BCG sitúa cada negocio por crecimiento del mercado (alto por encima de un 10 %) y cuota relativa (cuota propia ÷ la del "
               "mayor rival; alta por encima de 1). Las Estrellas necesitan caja y lideran; las Vacas lecheras financian al resto; los Dilemas "
               "necesitan caja para ganar o hay que abandonarlos; los Perros se exprimen o se venden.") +
             WORK(STEP("Cuota relativa", "Ventas de Olla Viva frente al líder de cada mercado (M€).",
                       calc=["Domicilio: 1,75 / 18,7 = 0,09",
                             "Oficina 2026: 0,18 / 5,6 = 0,03",
                             "Oficina al ritmo actual: 16 × 2.600 × 12 = 499.200 €",
                             "Oficina al ritmo actual: 0,5 / 5,6 = 0,09"]),
                  STEP("El precio de Cocinario", "La oferta por suscriptor frente al LTV de un suscriptor hoy.",
                       calc=["Precio por suscriptor: 140.000 / 900 = 156 €",
                             "LTV T4 2026: 40,2 / 26% = 155 €",
                             "Valor de la base: 900 × 155 = 139.500 €"])) +
             UL(["<b>Suscripción a domicilio: Perro.</b> Crece un 6 %, cuota relativa 0,09. Ni siquiera genera caja mientras necesita 26.000 € al "
                 "mes de anuncios.",
                 "<b>Olla Viva Office: Dilema.</b> Crece un 35 %, cuota relativa de 0,03 a 0,09. Necesita caja para ganar cuota antes de que el "
                 "mercado se consolide alrededor de Fresquibox.",
                 "<b>La oferta de Cocinario</b> paga el valor de los clientes actuales (156 € frente a un LTV de 155 €) y se lleva con ellos el "
                 "contrato de los repartidores, la producción del sábado y la atención de la dirección."]) +
             RECO("La matriz dice: exprimir o vender el Perro y usar la caja y la atención para convertir el Dilema en Estrella. El precio de "
                  "Cocinario es justo; el argumento para vender es el foco, no el dinero.") +
             H("6.2 Las opciones de crecimiento de Ansoff") +
             T([
                 ["Producto actual", "<b>Penetración de mercado</b>: más oficinas en Madrid, por distritos", "<b>Desarrollo de mercado</b>: "
                  "oficinas en Barcelona; hospitales y universidades"],
                 ["Producto nuevo", "<b>Desarrollo de producto</b>: desayunos y cenas para llevar para los mismos empleados",
                  "<b>Diversificación</b>: no se plantea"],
             ], ["", "Mercado actual (oficinas de Madrid)", "Mercado nuevo"]) +
             WORK(STEP("El tamaño del primer paso", "Clientes de Benefix en Madrid si firma uno de cada diez.",
                       calc=["Contactos de Benefix: 300 × 10% = 30 empresas"])) +
             UL(["<b>2027: penetración en Madrid</b>, 70 puntos, densidad por distrito; los contactos de Benefix podrían dar 30 por sí solos.",
                 "<b>2028: desarrollo de producto</b>: desayunos y cenas para llevar añaden platos a la misma nevera y la misma ruta y bajan el "
                 "coste por plato; los viernes se vende un tercio que los martes, así que esto llena la semana.",
                 "<b>2029: desarrollo de mercado</b> en Barcelona, que exige una segunda cocina y nueva financiación; hospitales y universidades "
                 "primero como pilotos."]) +
             RECO("Primero lo de menor riesgo: penetración, después desarrollo de producto sobre los mismos puntos y, por último, una ciudad "
                  "nueva.") +
             H("6.3 Ciclo de vida") +
             UL(["<b>Comida a domicilio: madurez.</b> El crecimiento ha bajado al 6 % tras el auge, muchos rivales, competencia en precio, un "
                 "líder con escala y anuncios cada vez más caros. Competir con eficiencia o en un nicho fiel; no comprar cuota.",
                 "<b>Comida en el trabajo: crecimiento.</b> Un 35 % al año, entradas con dinero de capital riesgo y normas que se están escribiendo "
                 "(la norma sanitaria de marzo de 2027). Ganar cuota y densidad antes de la depuración del sector."]) +
             RECO("La cartera está desequilibrada: el negocio que paga las facturas está en un mercado maduro y perdiendo cuota; el que tiene "
                  "futuro está en crecimiento y necesita caja ya.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Grupos de interés, propósito e impacto del pivote",
             stem="Teniendo en cuenta las personas y organizaciones a las que afecta la decisión: <b>7.1</b> Identifica los principales grupos de "
                  "interés de Olla Viva en esta decisión, clasifícalos por poder, legitimidad y urgencia y di cuáles son definitivos (40%). "
                  "<b>7.2</b> ¿Es coherente el paso a las oficinas con la misión y el propósito de Olla Viva? ¿Qué asuntos ESG son materiales y "
                  "qué dicen las cifras de merma? (30%). <b>7.3</b> ¿Cómo debe liderar Irene el cambio con la jefa de cocina y su equipo? (30%).",
             answer=H("Estructura") + P("El modelo de Mitchell en una tabla con una acción para cada grupo; la prueba de la misión y los asuntos "
                                        "materiales con los números de la merma; después un plan breve de cambio para la cocina.") +
             H("7.1 Grupos de interés por poder, legitimidad y urgencia") +
             P("Modelo de Mitchell: un atributo hace un grupo latente, dos uno expectante y los tres uno <b>definitivo</b>, que hay que gestionar "
               "primero.") +
             T([
                 ["Cierzo Ventures", "Sí: 1,5 M€", "Sí: futuro accionista", "Sí: 31 de enero", "<b>Definitivo</b>", "Pactar hitos alcanzables"],
                 ["Ayuntamiento de Madrid", "Sí: puede cerrar neveras", "Sí: la ley", "Sí: 1 de marzo", "<b>Definitivo</b>", "Telemetría y etiquetas antes de marzo"],
                 ["Tomás y los business angels", "Sí: consejo, aprueban la ronda", "Sí", "Sí: 14 de enero", "<b>Definitivo</b>", "Enseñarle antes la economía unitaria"],
                 ["Nuria y los cocineros", "Sí: las recetas", "Sí", "Media: pueden irse", "Dominante", "Darle el menú de oficina"],
                 ["Clientes de oficina", "Sí: pagan", "Sí", "Baja", "Dominante", "Informes trimestrales de coste"],
                 ["Pedalea Madrid", "Bajo", "Sí: contrato hasta junio", "Sí: un 70 % menos de horas", "Dependiente", "Cumplir el contrato; furgoneta para dos repartidores"],
                 ["Huertas del Tajo", "Bajo", "Sí: contrato hasta diciembre de 2027", "Media", "Dependiente", "Enseñar el volumen de oficinas"],
                 ["Suscriptores a domicilio", "Bajo", "Sí", "Baja", "Discrecional", "Atenderlos bien hasta decidir en marzo"],
             ], ["Grupo", "Poder", "Legitimidad", "Urgencia", "Tipo", "Acción"]) +
             WORK(STEP("Volumen para los agricultores", "El mínimo de 9 toneladas cubre unos 15.000 platos al mes.",
                       calc=["Platos de oficina con 40 puntos: 40 × 400 = 16.000"],
                       r="En junio las oficinas cubrirían por sí solas el mínimo de los agricultores.")) +
             H("7.2 Misión, propósito y ESG") +
             P("La misión es «comida casera y saludable para quien no tiene tiempo de cocinar». Nombra una necesidad, no un lugar: los empleados "
               "que comen de apps son exactamente esas personas. El pivote mantiene el propósito y cambia el cliente; lo que cambia es la "
               "historia de marca en la que invirtió Tomás.") +
             UL(["<b>Ambiental</b>: desperdicio de comida, tarros de cristal (retorna el 82 % a domicilio y casi todos en oficinas, donde se quedan "
                 "en el sitio), emisiones del reparto (bicicletas frente a una furgoneta).",
                 "<b>Social</b>: las horas de los repartidores, la renta de los agricultores, la nutrición de los empleados, la seguridad "
                 "alimentaria.",
                 "<b>Gobierno</b>: un nuevo consejero e informes mensuales; transparencia con los business angels."]) +
             WORK(STEP("Merma en oficinas", "El 8 % de los platos que se ponen en una nevera no se vende.",
                       calc=["Platos por punto: 400 / 0,92 = 435",
                             "No vendidos por punto: 435 − 400 = 35 platos",
                             "No vendidos con 40 puntos: 40 × 35 = 1.400 platos",
                             "Coste con 40 puntos: 40 × 90 = 3.600 € al mes"])) +
             RECO("Tirar 1.400 platos al mes contradice el propósito. La telemetría obligatoria desde marzo da el registro de temperatura que pide "
                  "el banco de alimentos: donar lo no vendido, rebajarlo a partir de las 15:00 y usar los datos de la app para llenar cada "
                  "nevera.") +
             H("7.3 Liderar el cambio en la cocina") +
             UL(["<b>Explicar el porqué con datos</b>: enseñar al equipo la economía unitaria y el riesgo de cierre, no solo el deseo del fondo.",
                 "<b>Dar a Nuria la responsabilidad</b>: directora culinaria de un menú de oficina que rote cada ocho semanas, que responde "
                 "también al 41 % que deja el servicio a domicilio por un menú repetitivo.",
                 "<b>Resolver el turno de noche</b>: contratar para él en lugar de estirar al equipo actual; ya se han ido dos cocineros.",
                 "<b>Victorias rápidas</b>: compartir cada semana con la cocina lo que dicen los clientes y el 64 % de repetición.",
                 "<b>Valores compartidos</b>: «casero» sigue siendo el estándar; nada de recetas industriales."]) +
             RECO("Irene debe ejercer un liderazgo transformacional: el propósito es el mismo, el cliente es nuevo, y quienes cocinan forman parte "
                  "del plan en lugar de sufrirlo.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
             stem="Basándote en la situación empresarial descrita en el caso y en todos los conocimientos adquiridos a lo largo del curso: "
                  "<b>8.1</b> ¿Cuál es tu recomendación final a Irene Salvat? Haz una propuesta cualitativa y cuantitativa del plan estratégico "
                  "que debe seguir Olla Viva en 2027-2029 (80%). <b>8.2</b> Identifica los principales riesgos de tu plan y los indicadores, con "
                  "sus objetivos, que el consejo debe revisar cada mes (20%).",
             answer=H("Estructura") + P("La recomendación en una frase; el diagnóstico que la sostiene; el plan por etapas; los números con sus "
                                        "supuestos; después los riesgos y un cuadro de mando.") +
             H("8.1 Recomendación") +
             RECO("<b>Pivotar a las oficinas y aceptar la ronda de Cierzo.</b> Parar ya el marketing de pago a domicilio, probar un último cambio "
                  "de retención hasta marzo y después mantener o vender la suscripción con una regla pactada hoy; construir densidad en Madrid "
                  "antes de cualquier ciudad nueva.") +
             P("<b>Diagnóstico</b>: el negocio a domicilio es un Perro en un mercado maduro con una LTV/CAC de 1,2; las oficinas son un Dilema en "
               "un mercado en crecimiento con 6,7 (2,7 con un 5 % de bajas); la ventaja es la cocina y la capacidad de aprender, que se "
               "trasladan; quedan cuatro meses de caja.") +
             P("<b>El plan, por etapas</b>:") +
             "<ol><li><b>Enero a marzo de 2027</b>: firmar la ronda; telemetría en las 16 neveras antes del 1 de marzo; parar los anuncios a "
             "domicilio; Nuria diseña un menú que rota cada ocho semanas; si las bajas a domicilio caen por debajo del 15 %, la suscripción sigue "
             "como línea pequeña sin anuncios; si no, aceptar los 140.000 € de Cocinario antes del 31 de marzo.</li>"
             "<li><b>Abril a diciembre de 2027</b>: 40 puntos en junio y 70 en diciembre, en tres distritos; un segundo comercial; Benefix como "
             "fuente de contactos; dos repartidores pasan a la ruta de furgoneta; contratos de 12 meses.</li>"
             "<li><b>2028</b>: desayunos y cenas para llevar en las mismas neveras; punto muerto; una ronda de serie A para una segunda "
             "cocina.</li>"
             "<li><b>2029</b>: Barcelona, con hospitales y universidades como pilotos.</li></ol>" +
             H("Los números") +
             WORK(STEP("La ronda", "1,5 M€ con una valoración previa de 4,5 M€ (M€).",
                       calc=["Valoración posterior: 4,5 + 1,5 = 6,0",
                             "Participación de Cierzo: 1,5 / 6,0 = 25%",
                             "Fundadores después: 72% × 0,75 = 54%"]),
                  STEP("Caja de 2027", "Supone un consumo operativo medio de 55.000 € al mes a medida que los puntos aportan contribución (miles "
                       "de €).",
                       calc=["Caja disponible: 380 + 1.500 = 1.880",
                             "Puntos nuevos en 2027: 70 − 16 = 54",
                             "Aperturas: 54 × 7,5 = 405",
                             "Consumo operativo: 55 × 12 = 660",
                             "Caja consumida: 405 + 10 + 660 = 1.075",
                             "Caja a final de 2027: 1.880 − 1.075 = 805"],
                       r="Unos 0,8 M€ a final de 2027 (más 140.000 € si se vende la suscripción): suficiente para llegar al punto muerto en 2028."),
                  STEP("Punto muerto y 2029", "Costes fijos de unos 125.000 € al mes en 2028; 1,9 M€ al año con dos cocinas en 2029; 180 puntos.",
                       calc=["Puntos para el punto muerto: 125.000 / 1.000 = 125",
                             "Ingresos 2029: 180 × 31.200 = 5.616.000 €",
                             "Contribución 2029: 180 × 12.000 = 2.160.000 €",
                             "EBITDA 2029: 2.160.000 − 1.900.000 = 260.000 €"])) +
             P("De 1,93 M€ de ingresos y 1,08 M€ de pérdidas en 2026 a unos 5,6 M€ y un EBITDA positivo en 2029, si las bajas de puntos y la "
               "contribución se mantienen.") +
             H("8.2 Riesgos y cuadro de mando mensual") +
             UL(["<b>Bajas de puntos por encima del plan</b>: el 2 % se apoya en una sola baja.",
                 "<b>Trabajo híbrido</b>: 3,2 días de oficina por semana; menos platos por punto.",
                 "<b>Fresquibox</b> baja su cuota o mejora su comida; las de restauración colectiva copian.",
                 "<b>Personas y seguridad</b>: Nuria se va; un incidente sanitario en una nevera."]) +
             T([
                 ["Clientes", "Puntos activos", "40 en junio y 70 en diciembre de 2027"],
                 ["Clientes", "Bajas mensuales de puntos por cohorte", "≤ 2 %; revisar si superan el 4 % tres meses"],
                 ["Financiera", "Contribución por punto y autonomía de caja", "≥ 1.000 €; autonomía ≥ 12 meses"],
                 ["Procesos", "Coste de abrir un punto; merma", "≤ 7.500 €; merma del 8 % al 5 %"],
                 ["Aprendizaje", "Rotación en cocina; experimentos cerrados por trimestre", "Ninguna salida clave; tres experimentos"],
             ], ["Perspectiva", "Indicador", "Objetivo"]) +
             RECO("Regla de parada pactada con el consejo: si las bajas de puntos o la contribución por punto no cumplen su objetivo durante un "
                  "trimestre, se paran las aperturas hasta conocer la causa.")),
    ],
)


CASES = [OLLA]
