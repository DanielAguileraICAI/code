"""Brío Fitness (qz-n05): un caso de examen nuevo escrito para esta página con el formato del caso de clase Termoibérica, con ocho
preguntas en el formato del examen final del curso pasado (Veritas). Empresa, personas y cifras ficticias."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


BRIO = dict(
    id="qz-n05", kind="new", order=5,
    title="Brío Fitness: la guerra de precios",
    toc="Brío Fitness",
    top=[6, 5, 3, 4, 7, 8],
    meta="Estrategia competitiva y rentabilidad en una guerra de precios, todo el temario, 10 puntos, unas 3 horas",
    card=dict(sector="Gimnasios", type="Estrategia competitiva y rentabilidad",
              brief="Una cadena low cost de un fondo llegó a 64 gimnasios, pero la bajada de precios del líder, los alquileres y la energía "
                    "han borrado su beneficio y amenazan su covenant.",
              ask="¿Debe Brío igualar la bajada de precio, subir de gama con Brío Plus o recortar costes, y qué plan debe seguir en 2027–2029?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Brío Fitness, caso docente ficticio",
             title="Brío Fitness: la guerra de precios", sub="Caso sobre estrategia competitiva y rentabilidad"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Brío Fitness: gimnasios sin adornos</h4>",
        "<p>Brío Fitness S.L. es una cadena de gimnasios low cost con sede en Valencia. Sus fundadores, Andrés "
        "Vidal y Sonia Llorca, se conocieron como directivos de una cadena hotelera española, donde aprendieron a llenar habitaciones, a trabajar "
        "con plantillas ajustadas y a gestionar un edificio que nunca cierra. En marzo de 2016 abrieron el primer Brío en una antigua tienda de muebles del barrio de "
        "Russafa, en Valencia, con 400.000 euros de ahorros, un préstamo familiar y un arrendamiento de las máquinas. Diez años después, en 2026, "
        "Brío tenía 64 gimnasios en catorce ciudades españolas, 205.000 socios, unos ingresos de 56,5 millones de euros y unos 450 empleados, un "
        "tercio de ellos a tiempo parcial. Todas las cuotas del caso se dan sin IVA.</p>",
        "<p>El modelo fue sencillo desde el primer día. Un gimnasio Brío tiene unos 1.700 m² de máquinas y peso libre, sin piscina, sin spa y sin "
        "clases colectivas. Abre de 6:00 a medianoche todos los días del año. Los socios se dan de alta y pagan en una aplicación, entran con un "
        "código QR por un torno y pueden darse de baja en cualquier momento: no hay permanencia ni matrícula. Trabajan dos o tres personas por "
        "turno, sobre todo para mantener la sala limpia y segura. La cuota de tarifa era de 19,90 euros al mes en 2016 y es de 23,00 euros desde "
        "2023. A Vidal le gustaba decir que Brío vendía “una habitación de hotel para el cuerpo: limpia, segura y siempre abierta, sin nada que "
        "no uses”.</p>",
        "<p>Lo que distinguía a Brío de otras cadenas low cost era dónde abría. En lugar de grandes naves a las afueras, Sonia Llorca buscaba "
        "bajos comerciales en el centro de las ciudades, antiguos cines y supermercados cerrados, a poca distancia a pie de donde la gente vive y "
        "trabaja. Los locales son pequeños y más caros por metro cuadrado, pero los socios pueden entrenar antes del trabajo, a mediodía o de "
        "camino a casa. En la encuesta a socios de 2026, el 62 % dijo que eligió Brío por su ubicación, el 48 % por su precio y el 35 % por su "
        "horario; el 58 % va andando al gimnasio.</p>",
        "<p>El crecimiento fue rápido. Brío tenía 12 gimnasios en 2019, 30 en 2022 y 48 en 2024. En 2023 el fondo de capital riesgo Montecalma Partners compró el 55 % de la "
        "empresa; los fundadores conservaron el 45 %. El plan de negocio aprobado por el consejo en 2024 apuntaba a 70 gimnasios en 2026 y 100 en "
        "2028, financiados con deuda bancaria, y el fondo prevé vender su participación en 2029. El préstamo incluye un covenant: la deuda neta "
        "debe mantenerse por debajo de <b>4,0 veces el EBITDA</b>. Si Brío lo incumple, los bancos pueden exigir la devolución anticipada o "
        "imponer sus propias condiciones, como la paralización de nuevas aperturas.</p>",
        "<p>Las oficinas centrales son pequeñas: finanzas, marketing, un equipo de expansión de ocho personas que busca y acondiciona locales y otro de sistemas de cuatro que mantiene la aplicación. El bonus de cada gerente de gimnasio depende de las altas nuevas. En el consejo se sientan Vidal, consejero delegado, dos socios del fondo y un consejero independiente; Llorca es directora de operaciones.</p>",
        "<h4>2. Un mercado que se ha llenado</h4>",
        "<p>Durante una década los gimnasios low cost fueron el motor del fitness en España (Anexo 2). Entre 2019 y 2026 el número de socios de "
        "gimnasios en España pasó de 5,4 a 6,4 millones, y la proporción de los que entrenan en un low cost subió del 22 % al 38 %. En 2025 y 2026, sin embargo, el motor se frenó: "
        "los nuevos gimnasios low cost abrían mucho más deprisa de lo que llegaban socios nuevos, y el número de socios por gimnasio empezó a "
        "bajar.</p>",
        "<p><b>Ritmo24.</b> La mayor cadena pertenece a un grupo europeo con 1.100 gimnasios en seis países y compra las máquinas, el software y "
        "la energía para todo el grupo. En España tiene 230 gimnasios de unos 2.500 m² en parques comerciales con aparcamiento gratuito. En septiembre de 2026 Ritmo24 bajó su cuota de tarifa de "
        "20,50 a 16,50 euros al mes y prometió ese precio de por vida a todos los que se dieran de alta antes de marzo de 2027. Cuarenta de los 64 gimnasios de "
        "Brío están a menos de dos kilómetros de un Ritmo24.</p>",
        "<p><b>Nexo Gym.</b> Una cadena familiar con 95 gimnasios, algunos con unas pocas clases. Siguió a Ritmo24 hasta los 16,50 euros solo en Valencia y Zaragoza, donde compite cara a cara con Brío, y mantuvo los 21,00 euros en el resto.</p>",
        "<p><b>Estudios boutique y otros sustitutivos.</b> En el otro extremo, unos 600 estudios boutique de ciclo indoor, HIIT, boxeo o yoga "
        "cobran entre 65 y 100 euros al mes por clases en grupos reducidos y una comunidad. Los polideportivos municipales ofrecen piscina y clases por 25 a 35 euros al mes. Las aplicaciones de fitness con clases en "
        "vídeo cuestan unos 10 euros al mes, y los grupos de running y de entrenamiento al aire libre son gratuitos.</p>",
        "<p><b>PaseFit.</b> Desde 2023 una plataforma de bienestar corporativo, PaseFit, vende a las empresas un pase mensual único que sus "
        "empleados pueden usar en 2.000 gimnasios y estudios de España. En 2026 unos 18.000 socios de Brío, el 9 % del total, llegaban a través "
        "de PaseFit. PaseFit paga a Brío 9,00 euros por usuario activo al mes y se queda con la relación "
        "con el usuario: el empleado reserva en la aplicación de PaseFit y Brío no sabe quién es. En noviembre PaseFit pidió a todos sus "
        "gimnasios asociados una rebaja del 10 % de su tarifa para 2027.</p>",
        "<p><b>Costes.</b> Al mismo tiempo subieron los costes. La factura de energía por gimnasio de Brío pasó de 90.000 a 115.000 euros al año, "
        "porque sus edificios del centro son antiguos, están mal aislados y abren dieciocho horas al día. Una nueva normativa de eficiencia "
        "energética de edificios exigirá a los locales no residenciales alcanzar al menos la calificación E en 2030; la mayoría de los locales "
        "de Brío tienen una F o una G. Los alquileres del centro subieron en cada renovación, y los gimnasios abiertos en 2025 y 2026 llegaron "
        "con alquileres de unos 240.000 euros al año, frente a 190.000 en los gimnasios más antiguos. Tres subidas del salario mínimo "
        "encarecieron el personal.</p>",
        T([
            ["Gimnasios en España", "64", "230", "95", "unos 600"],
            ["Cuota de tarifa (€ al mes)", "23,00", "16,50 (20,50 hasta agosto de 2026)", "21,00 (16,50 en dos ciudades)", "65 a 100"],
            ["Ubicación típica", "Bajos comerciales en el centro", "Parques comerciales con aparcamiento", "Mixta", "Centro"],
            ["Tamaño (m²)", "1.700", "2.500", "1.800", "250"],
            ["Socios por gimnasio", "3.200", "4.100", "2.900", "350"],
            ["Costes fijos por gimnasio, amortización incluida (miles de € al año)", "685", "690", "640", "n. d."],
            ["Coste variable por socio y mes (€)", "2,50", "2,10", "2,40", "n. d."],
            ["Clases colectivas", "No", "No", "Algunas", "El centro de la oferta"],
            ["Propiedad", "Fondo 55 %, fundadores 45 %", "Grupo europeo", "Familiar", "Propietarios independientes"],
        ], ["2026", "Brío", "Ritmo24", "Nexo Gym", "Estudios boutique"]),
        "<h4>3. 2026: crecer sin ganar dinero</h4>",
        "<p>Brío abrió 16 gimnasios en 2025 y 2026, pero no cumplió su plan: terminó 2026 con 64 gimnasios en lugar de 70, porque seis de los "
        "locales que había negociado se cayeron. Los ingresos crecieron un 23 % en dos años, hasta 56,5 millones de euros, pero el beneficio "
        "operativo casi desapareció: de 8,3 millones en 2024 a 1,0 millón en 2026 (Anexo 1). El consejo esperaba 16,5 millones.</p>",
        "<p><b>Socios.</b> Para llenar los gimnasios nuevos, marketing encadenó promociones casi todo el año (primer mes gratis, tres meses a mitad de precio). La cuota media realmente cobrada bajó de 22,00 a 21,50 euros, también por los usuarios de PaseFit. "
        "Los socios por gimnasio bajaron de 3.400 a 3.200 y la tasa mensual de bajas subió del 3,5 % al 4,5 %, lo que significa que cerca de la "
        "mitad de los socios que se dan de alta se van antes de un año. Entre las 18:00 y las 21:00 los gimnasios están llenos: el 31 % de los "
        "socios que se dieron de baja en 2026 dio como motivo principal “siempre está lleno en hora punta”, por delante del precio (24 %).</p>",
        "<p><b>Los gimnasios nuevos.</b> De los 16 gimnasios abiertos en 2025 y 2026, cinco seguían por debajo de 2.500 socios a finales de "
        "2026. Un gimnasio nuevo cuesta 1,2 millones de euros entre obra y equipamiento y tarda unos dieciocho meses en alcanzar su número normal "
        "de socios. El equipo de expansión elegía los locales por el tráfico de la calle y la disponibilidad; nadie comparaba el alquiler de un "
        "gimnasio nuevo con los socios que podía albergar.</p>",
        "<p><b>Personas.</b> La rotación de la plantilla llegó al 38 % en 2026. Los gerentes cobran por altas, no por socios que se quedan. Nadie en la sala está formado para aconsejar a los socios sobre su entrenamiento, y la "
        "encuesta muestra que los socios que nunca hablan con nadie en el gimnasio se dan de baja el doble de rápido que los que sí lo hacen.</p>",
        "<p><b>La aplicación.</b> Todos los socios entran con la aplicación, así que Brío sabe quién entrena, cuándo, con qué frecuencia y en qué "
        "gimnasio. Los datos se usan para cobrar y para abrir el torno. El equipo de sistemas ha propuesto usarlos para avisar de los socios con "
        "riesgo de baja y para repartir las visitas fuera de la hora punta, pero el proyecto lleva un año esperando presupuesto.</p>",
        "<p><b>El covenant.</b> La deuda neta llegó a 33 millones de euros a finales de 2026, 3,8 veces el EBITDA. La directora financiera, "
        "Lucía Ferrándiz, ha advertido al consejo de que “con un mal trimestre, las reglas las pone el banco, no nosotros”.</p>",
        "<p><b>El piloto de Brío Plus.</b> En junio de 2026 Sonia Llorca lanzó un piloto en cuatro gimnasios (dos en Valencia, uno en Alicante y "
        "uno en Castellón), elegidos porque tenían una sala libre. Brío Plus es un segundo nivel por 10 euros más al mes que añade clases "
        "colectivas con monitor, una zona de recuperación y un pase mensual para invitados. En diciembre, el 18 % de los socios de esos "
        "gimnasios se había pasado a Plus, los cuatro gimnasios habían ganado 120 socios cada uno frente a gimnasios Brío parecidos, y la tasa "
        "mensual de bajas de los socios Plus era del 2,5 %. Cada gimnasio necesita 60.000 euros al año de monitores y una reforma de 80.000 "
        "euros. De los 64 gimnasios, 40 tienen una sala donde podrían darse las clases.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo se reúne el 14 de enero de 2027, y los bancos han pedido un nuevo plan de negocio antes de que acabe febrero. El equipo "
        "directivo ha preparado tres opciones (Anexo 2):</p>",
        "<p><b>A. Responder en precio.</b> Bajar la cuota de tarifa de 23,00 a 19,50 euros y reducir las promociones, lo que baja la cuota media "
        "en 2,00 euros, de 21,50 a 19,50. Marketing estima que, si Brío no responde, los 40 gimnasios cercanos a un Ritmo24 perderán el 6 % de "
        "sus socios.</p>",
        "<p><b>B. Brío Plus.</b> Extender el segundo nivel a los 40 gimnasios que tienen sala para clases, manteniendo la cuota básica en 23,00 "
        "euros.</p>",
        "<p><b>C. Brío Lean.</b> Rehabilitar energéticamente todos los gimnasios e instalar quioscos de recepción de autoservicio, y abrir solo 6 gimnasios al año en lugar de 20, todos en parques comerciales con alquileres más bajos.</p>",
        "<p>El consejo está dividido. Íñigo Salcedo, el socio del fondo, quiere seguir abriendo veinte gimnasios al año: “en low cost, la escala "
        "es la única defensa; si paramos, Ritmo24 se queda con nuestras ciudades”. Lucía Ferrándiz responde que el covenant no lo permite. Sonia "
        "Llorca rechaza la bajada de precio: “nunca seremos más baratos que Ritmo24, así que dejemos de fingir; nuestros socios vienen porque "
        "estamos al lado de su casa”. El consejero independiente ha pedido un plan que el consejo pueda seguir trimestre a trimestre. Andrés "
        "Vidal tiene que presentar:</p>",
        "<ol><li>Un diagnóstico de por qué el beneficio de Brío se ha hundido mientras crecían sus ingresos, y de qué queda de su ventaja "
        "competitiva.</li>"
        "<li>Cómo competirá Brío a partir de ahora: si responde a Ritmo24 en precio, sube de gama con Brío Plus, recorta costes con Brío Lean o "
        "las combina, y qué hace con PaseFit.</li>"
        "<li>Un plan para 2027 a 2029 con cifras: aperturas, inversión, EBITDA y el ratio del covenant de cada año.</li>"
        "<li>Los indicadores con los que el consejo sabrá, cada trimestre, si el plan funciona.</li></ol>",
        "<p>Vidal sabe que el fondo quiere crecimiento y el banco quiere seguridad, y que el plan de 2024 de 100 gimnasios en 2028 ya no es "
        "posible. Lo que tiene que decidir es qué tipo de empresa debe ser Brío cuando el fondo venda su participación.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Brío Fitness: el gimnasio medio y el grupo", html=T([
            ["Gimnasios (media abierta en el año)", "48", "70", "64"],
            ["Socios por gimnasio (media)", "3.400", "3.500", "3.200"],
            ["Cuota media por socio y mes, después de promociones (€)", "22,00", "22,50", "21,50"],
            ["Otros ingresos por socio y mes: entrenamiento personal, bebidas (€)", "1,50", "1,80", "1,50"],
            ["Coste variable por socio y mes: comisiones de cobro, seguro, aplicación (€)", "2,00", "2,00", "2,50"],
            ["Alquiler por gimnasio (miles de € al año)", "180", "190", "205"],
            ["Personal por gimnasio (miles de € al año)", "160", "165", "170"],
            ["Energía por gimnasio (miles de € al año)", "90", "85", "115"],
            ["Mantenimiento y otros por gimnasio (miles de € al año)", "70", "70", "75"],
            ["Amortización de equipos y obra por gimnasio (miles de € al año)", "120", "120", "120"],
            ["Costes centrales (millones de € al año)", "4,0", "5,0", "5,5"],
            ["Tasa mensual de bajas de socios", "3,5 %", "3,5 %", "4,5 %"],
            ["Deuda neta a final de año (millones de €)", "18", "30", "33"],
        ], ["", "2024 real", "2026 plan", "2026 real"], num=(1, 2, 3)) +
            "<p>EBIT por gimnasio = socios × (cuota + otros ingresos − coste variable) × 12 − costes fijos (alquiler, personal, energía, "
            "mantenimiento, amortización). EBIT del grupo = gimnasios × EBIT por gimnasio − costes centrales. EBITDA = EBIT + amortización. "
            "Covenant: deuda neta por debajo de 4,0 × EBITDA. Un gimnasio admite como máximo unos 4.000 socios antes de que la hora punta se "
            "sature. Caja que queda cada año después de intereses, impuestos y reposición de equipos gastados, antes de cualquier inversión "
            "nueva: unos 3 millones de euros con el EBITDA de 2026; cada euro adicional de EBITDA añade unos 70 céntimos.</p>"),
        dict(title="Anexo 2. El mercado español y las tres opciones", html=T([
            ["Socios de gimnasios en España (millones)", "5,4", "5,6", "6,2", "6,4"],
            ["Proporción de socios en gimnasios low cost", "22 %", "30 %", "36 %", "38 %"],
            ["Gimnasios low cost en España", "420", "640", "820", "960"],
            ["Cuota de tarifa media de los low cost (€ al mes)", "19,00", "19,80", "20,60", "18,90"],
        ], ["", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) + T([
            ["A. Responder en precio", "Cuota media 2,00 € más baja en los 64 gimnasios", "Ninguna",
             "Evita perder el 6 % de los socios en los 40 gimnasios cercanos a un Ritmo24"],
            ["B. Brío Plus", "Nivel por 10 € más al mes en 40 gimnasios; 60.000 € de monitores por gimnasio y año", "Reforma de 80.000 € por gimnasio",
             "Piloto: el 18 % de los socios sube de nivel, 120 socios más por gimnasio, bajas Plus del 2,5 % al mes"],
            ["C. Brío Lean: rehabilitación", "Placas solares, bombas de calor y LED en todos los gimnasios", "150.000 € por gimnasio",
             "Ahorra 45.000 € de energía por gimnasio y año"],
            ["C. Brío Lean: quioscos", "Recepción de autoservicio", "20.000 € por gimnasio", "Ahorra 30.000 € de personal por gimnasio y año"],
            ["C. Brío Lean: aperturas", "6 gimnasios al año en parques comerciales en lugar de 20", "1,2 millones de € por gimnasio",
             "Desde el segundo año: 3.600 socios, costes fijos de 550.000 € al año con 120.000 € de amortización"],
        ], ["Opción", "Qué cambia", "Inversión", "Efecto esperado"])),
        dict(title="Anexo 3. Voces de la organización (entrevistas del consejero delegado, diciembre de 2026)", html=T([
            ["Lucía Ferrándiz, directora financiera", "Estamos en 3,8 veces EBITDA. Veinte aperturas al año son 24 millones de inversión que el "
             "banco no nos va a prestar."],
            ["Gerente de un gimnasio piloto en Valencia", "Brío Plus ha traído de vuelta a gente que se había ido a un estudio de ciclo indoor. "
             "Las clases se llenan a las siete de la tarde, y esos socios hablan con nosotros."],
            ["Socia que se dio de baja en octubre", "Está cerca y es barato, pero a las siete de la tarde haces cola en todas las máquinas. Por "
             "tres euros más me voy al grande del centro comercial."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Brío Fitness, en 2027: <b>1.1</b> Para evaluar la situación "
                  "competitiva del sector de los gimnasios low cost en España, identifica el modelo más adecuado de los vistos en el curso, "
                  "explícalo y aplícalo, concluyendo sobre el atractivo del sector para una empresa como Brío (40 %). <b>1.2</b> Identifica la "
                  "estrategia competitiva que siguió Brío en su fundación y apóyala con evidencias del caso (25 %). <b>1.3</b> Define qué "
                  "barreras de entrada protegen el negocio de Brío y si resisten la bajada de precio de Ritmo24 (35 %).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 40/25/35: las cinco fuerzas de Porter con cifras del Anexo 2 y una conclusión "
                    "sobre el atractivo; la estrategia genérica de origen con evidencias; las barreras y si siguen protegiendo a Brío.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican el beneficio que permite un sector a largo "
                    "plazo: rivalidad, amenaza de entrada, sustitutivos, poder de los clientes y poder de los proveedores. "
                    "Sector: <b>gimnasios low cost en España</b>.</p>" + WORK(
                        STEP("Socios por gimnasio low cost", "Socios en low cost (socios × proporción) entre el número de gimnasios low cost.",
                             calc=["2024: 6.200.000 × 36 % = 2.232.000 socios",
                                   "2026: 6.400.000 × 38 % = 2.432.000 socios",
                                   "Por gimnasio 2024: 2.232.000 / 820 = 2.722",
                                   "Por gimnasio 2026: 2.432.000 / 960 = 2.533",
                                   "Crecimiento de socios: 2.432.000 / 2.232.000 − 1 = 9,0 %",
                                   "Crecimiento de gimnasios: 960 / 820 − 1 = 17,1 %"],
                             r="La oferta creció el doble que la demanda: cada gimnasio tiene menos socios que repartirse."),
                        STEP("Cuotas del segmento low cost", "Socios de cada cadena entre todos los socios low cost en 2026.",
                             calc=["Ritmo24: 230 × 4.100 = 943.000 socios",
                                   "Cuota de Ritmo24: 943.000 / 2.432.000 = 38,8 %",
                                   "Brío: 64 × 3.200 = 204.800 socios",
                                   "Cuota de Brío: 204.800 / 2.432.000 = 8,4 %"],
                             r="Ritmo24 tiene cuatro veces y media los socios de Brío.")) +
                    "<ul><li><b>Rivalidad: muy alta.</b> La capacidad crece más que los socios, los costes fijos son altos, el servicio es igual "
                    "y cambiar no cuesta nada; el líder ha abierto una guerra de precios (de 20,50 a 16,50 €; la cuota media del segmento, de "
                    "20,60 a 18,90 €).</li>"
                    "<li><b>Amenaza de entrada: media a alta.</b> Un gimnasio cuesta 1,2 millones y los locales se alquilan con facilidad; el "
                    "segmento pasó de 420 a 960 gimnasios en siete años.</li>"
                    "<li><b>Sustitutivos: altos.</b> Estudios boutique, polideportivos a 25 a 35 €, aplicaciones a 10 €, entrenar al aire libre.</li>"
                    "<li><b>Poder de los clientes: alto.</b> Se va cuando quiere (bajas del 4,5 % al mes) y PaseFit agrupa al 9 % de los socios de Brío y pide una rebaja del 10 %.</li>"
                    "<li><b>Poder de los proveedores: medio.</b> Los propietarios del centro suben el alquiler en cada renovación (240.000 € frente a 190.000 €); la energía se encareció.</li></ul>"
                    "<p class=\"reco\">Conclusión: un segmento <b>poco atractivo</b> en 2027: la demanda aún crece algo (+9 % en dos años), pero "
                    "la capacidad crece más, y la guerra de precios lleva el beneficio hacia quien tiene el menor coste, que no es Brío.</p>"
                    "<h4>1.2 Estrategia de origen: liderazgo en costes con enfoque en la cercanía</h4><p>En términos de Porter, Brío eligió una "
                    "<b>estrategia de bajo coste</b>, con un enfoque estrecho en los socios que quieren un gimnasio cerca de casa o del trabajo. "
                    "Evidencias:</p><ul>"
                    "<li>Sin piscina, spa ni clases; dos o tres personas por turno; aplicación y QR en lugar de recepción.</li>"
                    "<li>Una cuota baja (19,90 € en 2016), sin permanencia ni matrícula.</li>"
                    "<li>Locales pequeños en el centro, a poca distancia a pie: el 62 % se apunta por la ubicación y el 58 % va andando.</li></ul>"
                    "<p class=\"reco\">El precio bajo era el billete de entrada; la cercanía era el motivo real para elegir Brío frente a otro "
                    "low cost.</p>"
                    "<h4>1.3 Barreras de entrada y si resisten</h4><ul>"
                    "<li><b>Ubicaciones</b>: los buenos locales del centro son escasos; la cadena que los tiene bloquea a otros cerca.</li>"
                    "<li><b>Marca y base de socios</b>: 205.000 socios y una aplicación que conoce a cada uno.</li>"
                    "<li><b>Capital</b>: 1,2 millones por gimnasio, una barrera para los pequeños, no para un grupo europeo.</li>"
                    "<li><b>Economías de escala</b>: las de Brío son pequeñas al lado de las de Ritmo24 (1.100 gimnasios comprando juntos).</li></ul>"
                    "<p>Frente a Ritmo24 solo resisten en parte. Ritmo24 ya está a menos de 2 km de 40 de sus 64 gimnasios, y 6,50 € al mes bastan para que algunos socios cojan el coche. La barrera que resiste es la cercanía en hora punta, y la saturación la erosiona.</p>"
                    "<p class=\"reco\">Brío debe proteger lo que es difícil de copiar (ubicaciones, la relación con sus socios, los datos de su "
                    "aplicación) en lugar de pelear en la única variable en la que el líder es más fuerte.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL en la fundación y en 2027; DAFO",
             stem="Teniendo en cuenta el entorno en el que opera Brío Fitness: <b>2.1</b> Aplica el modelo PESTEL y analiza el entorno de Brío "
                  "en el momento de su fundación (2016) y en 2027 (50 %). <b>2.2</b> Elabora un diagnóstico DAFO de Brío en el momento actual "
                  "(50 %).",
             answer="<h4>Estructura</h4><p>Una tabla PESTEL con los dos momentos uno al lado del otro y lo que significa cada cambio para "
                    "Brío; después un DAFO cuyas fortalezas y debilidades son internas y cuyas oportunidades y amenazas salen del PESTEL y de las "
                    "cinco fuerzas.</p>"
                    "<h4>2.1 PESTEL, 2016 frente a 2027</h4>" + T([
                        ["Político", "Poco interés público por el fitness; el deporte, visto como ocio privado.",
                         "Campañas de salud pública contra el sedentarismo; se anima a las empresas a pagar el bienestar de sus empleados, lo "
                         "que alimenta a PaseFit.",
                         "Oportunidad, pero a través de un intermediario"],
                        ["Económico", "Recuperación tras la crisis; locales vacíos baratos en el centro; energía barata.",
                         "Alquileres al alza en cada renovación (240.000 € en los nuevos); energía de 90.000 a 115.000 € por gimnasio; tres "
                         "subidas del salario mínimo; hogares que miran cada cuota mensual.",
                         "Amenaza"],
                        ["Social", "El low cost acaba de llegar; el 22 % de los socios en low cost en 2019.",
                         "Entrenar es un hábito (6,4 millones de socios, 38 % en low cost), pero los jóvenes buscan comunidad y clases "
                         "(estudios boutique).",
                         "Oportunidad y amenaza"],
                        ["Tecnológico", "Aplicaciones y acceso con QR como novedad que ahorra personal.",
                         "Las aplicaciones son estándar; datos para prever bajas y repartir la hora punta; clases en vídeo en casa; plataformas "
                         "agregadoras.",
                         "Oportunidad si Brío usa sus datos"],
                        ["Ecológico", "Poca preocupación por el consumo energético de los edificios.",
                         "Presión para reducir emisiones; las placas solares y las bombas de calor se recuperan en unos tres años.",
                         "Oportunidad (coste e imagen)"],
                        ["Legal", "Pocas normas más allá de las licencias de apertura.",
                         "Norma de eficiencia energética: calificación E en 2030, y la mayoría de los locales de Brío tienen F o G; normas de "
                         "consumo sobre la baja de suscripciones.",
                         "Amenaza con fecha límite"],
                    ], ["Factor", "En la fundación (2016)", "En 2027", "Para Brío"]) +
                    "<p class=\"reco\">En 2016 el entorno empujaba a Brío (locales baratos, energía barata, un hábito nuevo). En 2027 los "
                    "factores económicos y legales suben sus costes fijos, mientras los sociales y tecnológicos premian a quien ofrece algo más "
                    "que una máquina.</p>"
                    "<h4>2.2 DAFO hoy</h4>" + T([
                        ["<b>Fortalezas</b>: ubicaciones en el centro a poca distancia a pie (el 62 % se apunta por la ubicación); 205.000 socios "
                         "y una aplicación con datos de cada visita; un modelo ajustado dirigido por fundadores que conocen la operación; un "
                         "piloto (Brío Plus) que ha funcionado: el 18 % sube de nivel, bajas del 2,5 %.",
                         "<b>Debilidades</b>: coste por socio un 26 % por encima de Ritmo24; edificios antiguos que gastan mucha energía; EBIT "
                         "caído a 1,0 millón; deuda neta de 3,8 × EBITDA, cerca del límite de 4,0; bajas del 4,5 %; rotación del 38 %; "
                         "gerentes pagados por altas; datos sin usar."],
                        ["<b>Oportunidades</b>: socios que quieren clases y comunidad pero no pueden pagar 65 a 100 €; rehabilitación energética "
                         "que se recupera deprisa; bienestar corporativo; usar los datos para reducir bajas y repartir la hora punta.",
                         "<b>Amenazas</b>: la guerra de precios de Ritmo24 (16,50 € de por vida); Nexo siguiéndola en dos ciudades; PaseFit "
                         "pidiendo una rebaja del 10 %; alquileres y energía al alza; la norma de eficiencia de 2030; un incumplimiento del "
                         "covenant que daría el control al banco."],
                    ], ["Positivo", "Negativo"]) +
                    "<p class=\"reco\">Lectura: las fortalezas de Brío (ubicaciones, socios, datos, el piloto Plus) encajan con las oportunidades "
                    "del lado del valor, no del precio. La combinación peligrosa es costes fijos altos con un líder que baja precios y un "
                    "covenant casi sin margen.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Reloj de Bowman, océano azul y ciclo de vida del sector",
             stem="La bajada de precio de Ritmo24 ha convertido el segmento low cost en una guerra de precios: <b>3.1</b> Enumera y explica "
                  "brevemente las cuatro fases del ciclo de vida del sector y, con los datos del Anexo 2, identifica en qué fase está el "
                  "segmento de los gimnasios low cost en España (30 %). <b>3.2</b> Sitúa a Brío, Ritmo24, Nexo Gym y los estudios boutique en "
                  "el reloj estratégico de Bowman y calcula, con los datos del caso, si Brío puede ganar una guerra de precios a Ritmo24 "
                  "(40 %). <b>3.3</b> Utiliza el esquema de las cuatro acciones de la estrategia del océano azul para valorar si Brío Plus crea "
                  "un espacio de mercado nuevo o solo un gimnasio mejor (30 %).",
             answer="<h4>Estructura</h4><p>Las cuatro fases y las evidencias de la fase actual; el reloj con un coste por socio para cada "
                    "cadena; la matriz de las cuatro acciones para Brío Plus con una conclusión.</p>"
                    "<h4>3.1 El ciclo de vida del sector</h4><ul>"
                    "<li><b>Introducción</b>: pocas empresas, una idea nueva, hay que educar al mercado.</li>"
                    "<li><b>Crecimiento</b>: las ventas crecen deprisa, entran muchas empresas, los precios bajan pero los beneficios suben.</li>"
                    "<li><b>Madurez</b>: el crecimiento se frena, la oferta se estandariza, sobrecapacidad, competencia en precio, "
                    "concentración.</li>"
                    "<li><b>Declive</b>: las ventas caen, las empresas salen o cosechan.</li></ul>"
                    "<p>El segmento low cost está <b>entrando en la madurez</b>. Sus socios crecieron un 41 % entre 2019 y 2022, pero solo un "
                    "9 % entre 2024 y 2026, mientras los gimnasios crecían un 17 % y los socios por gimnasio bajaban de 2.722 a 2.533 (pregunta "
                    "1). La cuota de tarifa media bajó de 20,60 a 18,90 €, el líder abrió una guerra de precios y la oferta es igual en todas "
                    "partes.</p>"
                    "<p class=\"reco\">En la madurez ganan los que tienen el menor coste o una diferencia real; los de en medio quedan "
                    "atrapados.</p>"
                    "<h4>3.2 El reloj de Bowman y la guerra de precios</h4><ul>"
                    "<li><b>Ritmo24</b>: ruta 2, precio bajo, posible gracias a la escala y a locales baratos en parques comerciales.</li>"
                    "<li><b>Brío</b>: entre las rutas 2 y 3, precio bajo con el valor añadido de la cercanía; la opción A lo empujaría a la "
                    "ruta 2 frente a un líder con costes más bajos.</li>"
                    "<li><b>Nexo Gym</b>: ruta 3, híbrida, con algunas clases a 21,00 €.</li>"
                    "<li><b>Estudios boutique</b>: ruta 5, diferenciación enfocada a 65 a 100 €.</li></ul>" + WORK(
                        STEP("Coste completo por socio y mes", "Costes fijos por gimnasio repartidos entre sus socios, más el coste variable.",
                             f="coste por socio = costes fijos ÷ (socios × 12) + coste variable",
                             calc=["Brío: 685.000 / (3.200 × 12) + 2,50 = 20,34 €",
                                   "Ritmo24: 690.000 / (4.100 × 12) + 2,10 = 16,12 €",
                                   "Nexo Gym: 640.000 / (2.900 × 12) + 2,40 = 20,79 €",
                                   "Brío por encima de Ritmo24: 20,34 / 16,12 − 1 = 26,2 %"]),
                        STEP("Brío con el gimnasio lleno", "Incluso con los 4.000 socios que admite un gimnasio Brío.",
                             calc=["Brío lleno: 685.000 / (4.000 × 12) + 2,50 = 16,77 €"],
                             r="Incluso lleno, el coste por socio de Brío supera al de Ritmo24.")) +
                    "<p class=\"reco\">Brío no puede ganar una guerra de precios: Ritmo24 gana dinero a 16,50 € y Brío no, ni siquiera con el "
                    "gimnasio lleno. Ir hacia el precio más bajo es pelear con el líder donde es más fuerte.</p>"
                    "<h4>3.3 Brío Plus y el océano azul</h4>" + T([
                        ["Eliminar", "Las promociones de precio que llenan los gimnasios de socios que se van (la permanencia y la matrícula ya no "
                         "existen)."],
                        ["Reducir", "La dependencia del espacio de máquinas en hora punta; la distancia de precio con los estudios boutique."],
                        ["Incrementar", "El contacto con el personal, que reduce las bajas a la mitad; el sentido de comunidad."],
                        ["Crear", "Clases y recuperación dentro de un gimnasio de 33 € cerca de casa; un pase de invitado que trae socios nuevos."],
                    ], ["Acción", "Brío Plus"]) +
                    "<p>Brío Plus deja de compararse solo en precio y se dirige a los no clientes que están entre el low cost y el estudio "
                    "boutique: gente que quiere clases pero no puede pagar 65 a 100 €. Aun así, Nexo Gym y los polideportivos ya ofrecen clases, "
                    "así que el espacio es menos nuevo de lo que parece.</p>"
                    "<p class=\"reco\">Brío Plus es un paso hacia un océano azul, no un océano azul: un movimiento real fuera de la guerra de "
                    "precios que los rivales pueden copiar. Merece la pena porque se apoya en lo que Brío tiene (ubicaciones, socios) y no en el "
                    "precio.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Árbol de beneficio, punto muerto y apalancamiento operativo",
             stem="Los ingresos de Brío crecieron casi una cuarta parte entre 2024 y 2026 mientras su beneficio operativo casi desaparecía: "
                  "<b>4.1</b> Construye el árbol de beneficio de Brío y explica, con cifras, qué ramas explican la caída del EBIT por gimnasio "
                  "(40 %). <b>4.2</b> Calcula el punto muerto en socios por gimnasio, el margen de seguridad y el grado de apalancamiento "
                  "operativo en 2024 y 2026, y explica qué significan (35 %). <b>4.3</b> Calcula el ratio del covenant en 2026 y cuánto pueden "
                  "caer los socios antes de que Brío lo incumpla (25 %).",
             answer="<h4>Estructura</h4><p>El beneficio abierto en sus impulsores con un puente de 2024 a 2026; después el punto muerto, el "
                    "margen de seguridad y el apalancamiento; por último el covenant y su margen.</p>"
                    "<h4>4.1 El árbol de beneficio</h4><p>Beneficio = ingresos − costes. Ingresos = gimnasios × socios por gimnasio × (cuota + "
                    "otros ingresos) × 12; costes = coste variable por socio, los costes fijos de cada gimnasio (alquiler, personal, energía, "
                    "mantenimiento, amortización) y los costes centrales.</p>" + WORK(
                        STEP("EBIT por gimnasio", "Contribución de los socios menos los costes fijos del gimnasio (Anexo 1).",
                             calc=["2024: 3.400 × (22,00 + 1,50 − 2,00) × 12 = 877.200 €",
                                   "2026: 3.200 × (21,50 + 1,50 − 2,50) × 12 = 787.200 €",
                                   "Fijos 2024: 180 + 160 + 90 + 70 + 120 = 620 k€",
                                   "Fijos 2026: 205 + 170 + 115 + 75 + 120 = 685 k€",
                                   "EBIT 2024: 877,2 − 620 = 257,2 k€",
                                   "EBIT 2026: 787,2 − 685 = 102,2 k€"]),
                        STEP("Puente por gimnasio", "Cada rama valorada por separado; los socios perdidos, a su contribución de 2024 de 21,50 € al mes.",
                             calc=["Socios: 200 × 21,50 × 12 = 51.600 €",
                                   "Cuota: 0,50 × 3.200 × 12 = 19.200 €",
                                   "Coste variable: 0,50 × 3.200 × 12 = 19.200 €",
                                   "Costes fijos: 25 + 10 + 25 + 5 = 65 k€",
                                   "Caída total: 51,6 + 19,2 + 19,2 + 65 = 155,0 k€",
                                   "Comprobación: 257,2 − 155,0 = 102,2 k€",
                                   "Peso de los fijos: 65 / 155 = 42 %",
                                   "Peso de los socios: 51,6 / 155 = 33 %"]),
                        STEP("Grupo", "Gimnasios × EBIT por gimnasio − costes centrales.",
                             calc=["2024: 48 × 257,2 − 4.000 = 8.346 k€",
                                   "2026: 64 × 102,2 − 5.500 = 1.041 k€"])) +
                    "<p class=\"reco\">Los costes fijos (42 %; solo alquiler y energía, 50.000 €) y los socios perdidos (33 %) explican tres "
                    "cuartas partes de la caída. Los 16 gimnasios nuevos añadieron ingresos, no beneficio.</p>"
                    "<h4>4.2 Punto muerto, margen de seguridad y apalancamiento operativo</h4>" + WORK(
                        STEP("Punto muerto y margen de seguridad", "Socios necesarios para cubrir los costes fijos, y el colchón por encima.",
                             f=["punto muerto = costes fijos ÷ contribución por socio y año",
                                "margen de seguridad = (socios − punto muerto) ÷ socios"],
                             calc=["Contribución 2024: (22,00 + 1,50 − 2,00) × 12 = 258 €",
                                   "Contribución 2026: (21,50 + 1,50 − 2,50) × 12 = 246 €",
                                   "Punto muerto 2024: 620.000 / 258 = 2.403 socios",
                                   "Punto muerto 2026: 685.000 / 246 = 2.785 socios",
                                   "Margen 2024: (3.400 − 2.403) / 3.400 = 29,3 %",
                                   "Margen 2026: (3.200 − 2.785) / 3.200 = 13,0 %"]),
                        STEP("Grado de apalancamiento operativo", "Contribución entre EBIT: cuántos puntos se mueve el EBIT por cada 1 % de socios.",
                             calc=["GAO 2024: 877,2 / 257,2 = 3,4",
                                   "GAO 2026: 787,2 / 102,2 = 7,7"])) +
                    "<p class=\"reco\">El punto muerto subió casi 400 socios y el colchón bajó del 29 % al 13 %. Con un apalancamiento de 7,7, "
                    "una caída del 5 % de los socios recorta el EBIT por gimnasio en torno a un 38 %: el gimnasio se ha vuelto frágil.</p>"
                    "<h4>4.3 El covenant</h4>" + WORK(
                        STEP("Ratio y margen", "EBITDA = EBIT + amortización; el límite es 4,0 × EBITDA.",
                             calc=["EBITDA 2026: 1.040,8 + 64 × 120 = 8.720,8 k€",
                                   "Ratio 2026: 33.000 / 8.720,8 = 3,78",
                                   "EBITDA mínimo: 33.000 / 4,0 = 8.250 k€",
                                   "Margen: 8.720,8 − 8.250 = 470,8 k€",
                                   "Margen en %: 470,8 / 8.720,8 = 5,4 %",
                                   "Un 1 % menos de socios: 64 × 3.200 × 1 % × 246 = 503.808 €"])) +
                    "<p class=\"reco\">Brío está en 3,8 veces, frente a 1,3 en 2024. Perder el 1 % de sus socios, unas 2.000 personas, bastaría "
                    "para incumplir el covenant. Cualquier opción que baje el EBITDA, o que añada deuda antes de añadir EBITDA, queda "
                    "descartada.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Cadena de valor y VRIO",
             stem="Para entender de dónde viene la ventaja competitiva de Brío: <b>5.1</b> Describe la cadena de valor de un gimnasio Brío, "
                  "identificando qué actividades crean valor para el socio y cuáles generan el coste (35 %). <b>5.2</b> Aplica el modelo VRIO "
                  "a los principales recursos y capacidades de Brío y concluye cuáles dan una ventaja sostenible (45 %). <b>5.3</b> Recomienda "
                  "qué actividades debe proteger Brío y cuáles podría automatizar o externalizar (20 %).",
             answer="<h4>Estructura</h4><p>La cadena de valor de Porter adaptada a un gimnasio, con las cifras de coste del caso; una tabla "
                    "VRIO; una recomendación breve.</p>"
                    "<h4>5.1 La cadena de valor de un gimnasio Brío</h4><p>La cadena de valor divide la empresa en actividades primarias, que "
                    "crean y prestan el servicio, y actividades de apoyo. Aplicada a un gimnasio medio en 2026 (costes fijos de 685.000 €):</p><ul>"
                    "<li><b>Selección y acondicionamiento del local</b>: buscar locales cerca de los socios; genera el alquiler (205.000 €, el "
                    "30 % de los fijos) y la amortización (120.000 €). La principal fuente de valor: el 62 % se apunta por la ubicación.</li>"
                    "<li><b>Operaciones</b>: abrir dieciocho horas, limpieza, máquinas, energía (115.000 €), personal (170.000 €). El valor "
                    "viene del horario y la limpieza; la saturación en hora punta lo destruye (31 % de las bajas).</li>"
                    "<li><b>Marketing y ventas</b>: promociones y altas; traen socios que se van, así que aportan poco valor.</li>"
                    "<li><b>Servicio y retención</b>: casi inexistente, aunque los socios que hablan con el personal se dan de baja la mitad de "
                    "rápido.</li>"
                    "<li><b>Apoyo</b>: infraestructura (oficinas centrales ajustadas, 5,5 millones), recursos humanos (rotación del 38 %, bonus "
                    "por altas), tecnología (la aplicación), aprovisionamiento (energía y máquinas sin la escala de Ritmo24).</li></ul>"
                    "<p class=\"reco\">El valor está en la ubicación y el horario; el coste, en el alquiler, la energía y el personal. La "
                    "retención, la actividad que protegería a los socios, es el eslabón que falta.</p>"
                    "<h4>5.2 VRIO</h4>" + T([
                        ["Ubicaciones en el centro a poca distancia a pie", "Sí", "Sí", "En parte: los locales tardan años en encontrarse", "Sí",
                         "Ventaja sostenible, mientras la saturación no la erosione"],
                        ["Modelo operativo low cost (aplicación, QR, poco personal)", "Sí", "No", "No", "Sí", "Paridad"],
                        ["Datos de los socios en la aplicación (205.000)", "Sí", "En parte", "Sí: PaseFit también oculta sus usuarios a los rivales",
                         "No: sin usar", "Ventaja potencial sin explotar"],
                        ["Conocimiento operativo de los fundadores", "Sí", "En parte", "En parte", "Sí", "Ventaja temporal"],
                        ["Brío Plus (clases en un low cost)", "Sí", "Sí, hoy", "No: Nexo tiene clases", "En construcción", "Ventaja temporal"],
                        ["Acceso a capital (el fondo)", "Sí", "No", "No", "Sí", "Paridad, limitada por el covenant"],
                    ], ["Recurso o capacidad", "Valioso", "Raro", "Difícil de imitar", "Organizado", "Implicación"]) +
                    "<p class=\"reco\">Solo la red de ubicaciones da una ventaja sostenible. Los datos podrían ser una segunda, pero Brío no está "
                    "organizado para usarlos. La escala y el coste no dan ventaja frente a Ritmo24.</p>"
                    "<h4>5.3 Proteger, automatizar, externalizar</h4><ul>"
                    "<li><b>Proteger</b>: la selección de locales (comparando el alquiler con los socios que puede albergar cada local), la "
                    "aplicación y la relación con el socio, y un equipo de retención en la sala.</li>"
                    "<li><b>Automatizar</b>: la recepción con quioscos (ahorra 30.000 € por gimnasio) y la gestión de la hora punta con la "
                    "aplicación.</li>"
                    "<li><b>Externalizar</b>: la limpieza, el mantenimiento de máquinas y la producción de energía mediante un contrato solar.</li></ul>"
                    "<p class=\"reco\">Automatizar la transacción e invertir el ahorro en la relación: lo contrario de vender Brío a través de "
                    "PaseFit.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Matriz de Ansoff: opciones de crecimiento en cifras",
             stem="El plan de 2024 apuntaba a 100 gimnasios en 2028, y el equipo directivo propone ahora las opciones A, B y C: <b>6.1</b> "
                  "Explica la matriz de Ansoff y clasifica en ella el plan del fondo y las opciones A, B y C (25 %). <b>6.2</b> Evalúa las "
                  "opciones en cifras: efecto sobre el EBITDA, inversión, plazo de recuperación y ratio del covenant, comparadas con el plan del "
                  "fondo de veinte aperturas en 2027 (50 %). <b>6.3</b> Recomienda qué opción o combinación debe seguir Brío y en qué orden "
                  "(25 %).",
             answer="<h4>Estructura</h4><p>Las cuatro casillas y dónde cae cada opción; cada opción calculada por separado a partir del "
                    "EBITDA de 2026 de 8.720,8 k€ y una deuda neta de 33 millones; una recomendación con un orden.</p>"
                    "<h4>6.1 La matriz de Ansoff</h4><p>Ansoff cruza productos (actuales o nuevos) con mercados (actuales o nuevos): penetración "
                    "de mercado, desarrollo de mercado, desarrollo de producto y diversificación, de menos a más arriesgada.</p><ul>"
                    "<li><b>Plan del fondo, 20 gimnasios al año en ciudades nuevas</b>: desarrollo de mercado (mismo producto, lugares nuevos).</li>"
                    "<li><b>A, bajada de precio</b>: penetración de mercado, defendiendo cuota con precio.</li>"
                    "<li><b>B, Brío Plus</b>: desarrollo de producto para los socios actuales y para no clientes que quieren clases.</li>"
                    "<li><b>C, Brío Lean</b>: penetración con una base de costes más baja; sus gimnasios en parques comerciales son un desarrollo "
                    "de mercado lento.</li></ul>"
                    "<h4>6.2 Las opciones en cifras</h4>" + WORK(
                        STEP("Plan del fondo", "Veinte gimnasios a 1,2 millones; los nuevos apenas aportan EBITDA el primer año; 3 millones de caja.",
                             calc=["Inversión: 20 × 1,2 = 24 M€",
                                   "Deuda neta: 33 + 24 − 3 = 54 M€",
                                   "Ratio: 54 / 8,72 = 6,2"],
                             r="Incumplimiento en 2027."),
                        STEP("A. Responder en precio", "2,00 € menos de cada socio, frente a los socios que evita perder.",
                             calc=["Coste: 64 × 3.200 × 2,00 × 12 = 4.915.200 €",
                                   "Pérdida evitada: 40 × 3.200 × 6 % × 246 = 1.889.280 €",
                                   "Neto: 4.915,2 − 1.889,3 = 3.025,9 k€ al año",
                                   "Ratio: 33.000 / (8.720,8 − 4.915,2) = 8,7"],
                             r="Cuesta 3 millones al año e incumple el covenant de inmediato."),
                        STEP("B. Brío Plus, por gimnasio", "Subidas de nivel, socios nuevos a 246 €, menos monitores; después los 40 gimnasios.",
                             calc=["Subidas de nivel: 3.200 × 18 % × 10 × 12 = 69.120 €",
                                   "Socios nuevos: 120 × 246 = 29.520 €",
                                   "Neto: 69.120 + 29.520 − 60.000 = 38.640 €",
                                   "Recuperación: 80.000 / 38.640 = 2,1 años",
                                   "40 gimnasios: 40 × 38.640 = 1.545.600 €",
                                   "Inversión: 40 × 80.000 = 3.200.000 €"]),
                        STEP("C. Brío Lean, gimnasios actuales", "Rehabilitación y quioscos en los 64.",
                             calc=["Ahorro por gimnasio: 45 + 30 = 75 k€",
                                   "Recuperación: (150 + 20) / 75 = 2,3 años",
                                   "64 gimnasios: 64 × 75 = 4.800 k€",
                                   "Inversión: 64 × 170 = 10.880 k€",
                                   "Nuevo punto muerto: (685.000 − 75.000) / 246 = 2.480 socios"]),
                        STEP("C. Un gimnasio en parque comercial", "Desde el segundo año (Anexo 2).",
                             calc=["EBIT: 3.600 × 246 − 550.000 = 335.600 €",
                                   "EBITDA: 335.600 + 120.000 = 455.600 €",
                                   "Recuperación: 1.200.000 / 455.600 = 2,6 años"])) +
                    "<p class=\"reco\">El plan del fondo y la opción A incumplen el covenant. B y C se recuperan en dos o tres años y suben el "
                    "EBITDA; C es la palanca mayor (4,8 millones) y baja el punto muerto de 2.785 a 2.480 socios.</p>"
                    "<h4>6.3 Recomendación</h4><p>Combinar <b>C y B, sin A</b>, en este orden:</p><ol>"
                    "<li><b>2027</b>: quioscos en todos los gimnasios y rehabilitación en la mitad (ahorros rápidos, primero el covenant); Brío "
                    "Plus en los 40 gimnasios con sala, los que se enfrentan a Ritmo24.</li>"
                    "<li><b>2028</b>: el resto de la rehabilitación y los primeros 6 gimnasios en parques comerciales.</li>"
                    "<li><b>2029</b>: hasta 10 aperturas mientras el ratio siga por debajo de 3,5.</li></ol>"
                    "<p class=\"reco\">Primero penetración y desarrollo de producto, después desarrollo de mercado: el orden de la matriz de "
                    "Ansoff es también el orden que permite el covenant.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Modelos de negocio digital del MIT CISR y Lean Startup",
             stem="A partir de los modelos de digitalización y los métodos de emprendimiento vistos en el curso: <b>7.1</b> Explica el marco "
                  "del MIT CISR de modelos de negocio digital y sitúa en él a Brío hoy, teniendo en cuenta su aplicación y la plataforma "
                  "PaseFit (40 %). <b>7.2</b> Explica el método Lean Startup y valora si el piloto de Brío Plus es una evidencia válida para "
                  "extender el nivel a 40 gimnasios (35 %). <b>7.3</b> Propón el siguiente experimento que debería hacer Brío antes de la "
                  "extensión, con su hipótesis y la métrica que la confirmaría (25 %).",
             answer="<h4>Estructura</h4><p>La matriz y el lugar de Brío en cada eje; el ciclo construir, medir, aprender aplicado al piloto; un "
                    "experimento con hipótesis, métrica y umbral.</p>"
                    "<h4>7.1 El marco del MIT CISR</h4><p>Dos ejes: <b>conocimiento del cliente final</b> (parcial o completo) y <b>diseño del "
                    "negocio</b> (cadena de valor o ecosistema). Cuatro modelos: <b>Proveedor</b> (cadena de valor, conocimiento parcial: vende a "
                    "través de otros y compite en coste); <b>Omnicanal</b> (cadena de valor, conocimiento completo: es dueño de la relación en "
                    "todos los canales); <b>Productor modular</b> (ecosistema, conocimiento parcial: un servicio que se enchufa en los "
                    "ecosistemas de otros); <b>Impulsor del ecosistema</b> (ecosistema, conocimiento completo: el destino para una necesidad, "
                    "que selecciona a terceros).</p><ul>"
                    "<li><b>Brío es un negocio de cadena de valor</b>: controla sus gimnasios, su personal y su aplicación.</li>"
                    "<li><b>Con el 91 % de los socios el conocimiento es completo</b>: cada visita pasa por la aplicación. Por posición, Brío es "
                    "<b>Omnicanal</b>, pero no usa los datos.</li>"
                    "<li><b>Con el 9 % que llega por PaseFit es un Productor modular</b>: PaseFit es el impulsor del ecosistema, es dueño del "
                    "usuario y fija el precio (9,00 €, y ahora una rebaja del 10 %).</li></ul>" + WORK(
                        STEP("Lo que deja un usuario de PaseFit", "Frente a un socio directo que paga la cuota media.",
                             calc=["Usuario PaseFit 2027: 9,00 × (1 − 10 %) = 8,10 €",
                                   "Socio directo: 21,50 + 1,50 − 2,50 = 20,50 €"],
                             r="Un usuario de PaseFit aporta menos de la mitad de lo que deja un socio directo, y menos que el coste completo de "
                               "20,34 €.")) +
                    "<p class=\"reco\">Brío debe convertirse en un negocio Omnicanal completo (usar los datos para reducir bajas y repartir la "
                    "hora punta) y limitar su dependencia de PaseFit, o irá derivando hacia un productor modular que compite en coste.</p>"
                    "<h4>7.2 Lean Startup y el piloto</h4><p>Lean Startup pone a prueba una hipótesis de negocio con un producto mínimo viable, "
                    "mide el comportamiento real y decide perseverar o pivotar (construir, medir, aprender) antes de invertir a escala.</p><ul>"
                    "<li><b>Bien</b>: una oferta real a un precio real, una comparación con gimnasios parecidos, comportamiento medido (el 18 % "
                    "sube de nivel, 120 socios más, bajas Plus del 2,5 %).</li>"
                    "<li><b>Débil</b>: solo cuatro gimnasios, elegidos porque tenían sala; seis meses, así que aún no se conocen las bajas de los "
                    "socios nuevos; ningún gimnasio piloto se enfrenta a un Ritmo24 a 16,50 €; el entusiasmo de los gerentes puede haber empujado "
                    "las subidas de nivel.</li></ul>"
                    "<p class=\"reco\">Es una evidencia válida de que la idea funciona, pero todavía no de que funcione en los 40 gimnasios que "
                    "importan.</p>"
                    "<h4>7.3 El siguiente experimento</h4><p><b>Hipótesis</b>: en los gimnasios cercanos a un Ritmo24, Brío Plus retiene socios "
                    "mejor que una bajada de precio. <b>Prueba</b>: de febrero a mayo de 2027, lanzar Plus en 8 gimnasios cercanos a un Ritmo24 "
                    "y dejar otros 8 parecidos como grupo de control. <b>Métricas</b>: bajas y socios frente al control, proporción de subidas de "
                    "nivel, ocupación de las clases en hora punta. <b>Umbral</b>: al menos un 15 % de subidas de nivel y bajas un punto por "
                    "debajo del control; si no, pivotar a una versión más barata.</p>"
                    "<p class=\"reco\">Cuatro meses y 8 reformas (640.000 €) compran la evidencia antes de comprometer 3,2 millones.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
             stem="A partir de la situación de la empresa descrita en el caso y de todos los conocimientos adquiridos a lo largo del curso: "
                  "<b>8.1</b> ¿Cuál es tu recomendación estratégica final a Andrés Vidal para Brío? Haz una propuesta cualitativa y cuantitativa "
                  "del plan estratégico que la empresa debería seguir en el periodo 2027–2029 (80 %). <b>8.2</b> Identifica los tres riesgos "
                  "principales de tu plan y los indicadores que el consejo debería seguir cada trimestre, con una meta para cada uno (20 %).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase; el diagnóstico que la sostiene; el plan por años; las cifras con sus "
                    "supuestos; después los riesgos y un cuadro de mando breve.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">No igualar el precio de Ritmo24. Competir como <b>el gimnasio de al lado de "
                    "casa con algo más</b>: recortar costes fijos con Brío Lean, subir el valor con Brío Plus, retener socios con los datos y "
                    "volver a crecer solo cuando el covenant lo permita.</p>"
                    "<p><b>Diagnóstico</b>: un segmento maduro en guerra de precios; un líder con un coste por socio un 26 % menor; la ventaja de "
                    "Brío es la ubicación, no el coste; un punto muerto que ha subido a 2.785 socios y un covenant que se rompe con un 1 % menos "
                    "de socios.</p>"
                    "<p><b>El plan</b>:</p><ol>"
                    "<li><b>2027, arreglar el gimnasio</b>: quioscos en los 64 gimnasios, rehabilitación en 32, Brío Plus en los 40 gimnasios "
                    "con sala después del experimento; ninguna apertura; gerentes pagados por socios que se quedan; un equipo de retención que "
                    "usa los datos de la aplicación; PaseFit limitado al 10 % de los socios.</li>"
                    "<li><b>2028, terminar y volver a abrir</b>: rehabilitación de los otros 32 gimnasios; 6 gimnasios en parques comerciales.</li>"
                    "<li><b>2029, crecer</b>: 10 aperturas mientras el ratio siga por debajo de 3,5.</li></ol>"
                    "<h4>Las cifras</h4><p>Supuestos: sin bajada de precio, así que los 40 gimnasios pierden el 6 % de sus socios; efectos en su "
                    "ritmo anual completo; los gimnasios nuevos aportan EBITDA desde su segundo año; la caja antes de inversiones es de 3 millones "
                    "más el 70 % del EBITDA adicional (Anexo 1).</p>" + WORK(
                        STEP("2027", "Desde 8.720,8 k€; se suman Plus, quioscos y la mitad de la rehabilitación; se restan los socios perdidos.",
                             calc=["EBITDA: 8.720,8 − 1.889,3 + 1.545,6 + 1.920 + 1.440 = 11.737,1 k€",
                                   "Inversión: 3.200 + 1.280 + 4.800 = 9.280 k€",
                                   "Caja: 3.000 + 70 % × (11.737,1 − 8.720,8) = 5.111,4 k€",
                                   "Deuda neta: 33.000 + 9.280 − 5.111,4 = 37.168,6 k€",
                                   "Ratio: 37.168,6 / 11.737,1 = 3,17"]),
                        STEP("2028", "Segunda mitad de la rehabilitación; 6 gimnasios nuevos.",
                             calc=["EBITDA: 11.737,1 + 32 × 45 = 13.177,1 k€",
                                   "Inversión: 32 × 150 + 6 × 1.200 = 12.000 k€",
                                   "Caja: 3.000 + 70 % × (13.177,1 − 8.720,8) = 6.119,4 k€",
                                   "Deuda neta: 37.168,6 + 12.000 − 6.119,4 = 43.049,2 k€",
                                   "Ratio: 43.049,2 / 13.177,1 = 3,27"]),
                        STEP("2029", "Maduran los 6 gimnasios de 2028; 10 aperturas a 1,2 millones.",
                             calc=["EBITDA: 13.177,1 + 6 × 455,6 = 15.910,7 k€",
                                   "Caja: 3.000 + 70 % × (15.910,7 − 8.720,8) = 8.032,9 k€",
                                   "Deuda neta: 43.049,2 + 12.000 − 8.032,9 = 47.016,3 k€",
                                   "Ratio: 47.016,3 / 15.910,7 = 2,95"],
                             r="80 gimnasios a finales de 2029, un EBITDA que pasa de 8,7 a 15,9 millones y un ratio que baja de 3,8 a 3,0: una "
                               "empresa que el fondo puede vender.")) +
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>Ritmo24 va más lejos</b> (una segunda bajada o aperturas al lado de Brío): responder con Plus y retención, nunca con "
                    "precio.</li>"
                    "<li><b>Brío Plus no repite el piloto</b>: extenderlo solo después del experimento; parar si las subidas de nivel no llegan "
                    "al 15 %.</li>"
                    "<li><b>Los ahorros llegan tarde</b> (obras, permisos): primero los quioscos, la rehabilitación gimnasio a gimnasio; ninguna "
                    "apertura mientras el ratio supere 3,5.</li></ul>" + T([
                        ["Financiera", "Deuda neta ÷ EBITDA", "Por debajo de 3,5 en 2027 y de 3,0 en 2029"],
                        ["Financiera", "Costes fijos por gimnasio", "De 685.000 a 610.000 €"],
                        ["Clientes", "Tasa mensual de bajas", "Del 4,5 % al 3,5 %"],
                        ["Clientes", "Proporción de socios en Brío Plus", "Del 18 % al 25 % en los gimnasios Plus"],
                        ["Procesos", "Socios por gimnasio", "Al menos 3.200; nunca menos de 2.500 en un gimnasio con más de 18 meses"],
                        ["Aprendizaje", "Rotación de la plantilla", "Del 38 % al 25 %"],
                    ], ["Perspectiva", "Indicador", "Meta"])),
    ],
)

CASES = [BRIO]
