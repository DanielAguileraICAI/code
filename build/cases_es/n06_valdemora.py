"""Caso nuevo tipo examen qz-n06 (kind="new"): Banco Valdemora, un banco regional que se hace digital.

El enunciado sigue el formato del caso de clase (Termoibérica); las ocho preguntas siguen el examen final del curso pasado (Veritas),
1,25 puntos cada una. Todas las empresas, personas y cifras son ficticias. Cada número de una respuesta modelo se deriva del caso.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

R = lambda s: '<p class="reco">%s</p>' % s
UL = lambda items: "<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items)


N06 = dict(
    id="qz-n06", kind="new", order=6,
    title="Banco Valdemora: un banco regional se hace digital",
    toc="Banco Valdemora",
    top=[8, 3, 4, 6, 2, 10],
    meta="Caso tipo examen, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Banca", type="Transformación digital, todo el curso",
              brief="Un banco regional de campo y de pueblos lanzó una app, cerró oficinas y creó una plataforma agraria: la app funciona, la "
                    "plataforma no despega y el territorio está en pie de guerra.",
              ask="¿Qué modelo de negocio digital, qué plan y qué sistema de control debe llevar la consejera delegada al consejo para 2027–2029?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Banco Valdemora, caso docente ficticio",
             title="Banco Valdemora: un banco regional se hace digital", sub="Caso sobre transformación digital e implantación de la estrategia"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Banco Valdemora: de caja de ahorros a la app</h4>",
        "<p>Banco Valdemora S.A. es el banco de las explotaciones agrarias y de los pueblos de Castilla y León. Nació en 1904 como Caja de "
        "Ahorros de Valdemora, una caja provincial fundada por un grupo de propietarios agrícolas y párrocos para prestar a los agricultores "
        "que no tenían acceso al crédito, y se convirtió en banco comercial en 2013, cuando la reforma de las cajas de ahorros la obligó a "
        "traspasar su negocio a una sociedad anónima. La Fundación Valdemora, heredera de la antigua caja, conservó el 62 % del capital; el "
        "resto se colocó entre unos 9.000 inversores locales y dos familias empresarias de la región. El banco tiene su sede en Palencia. A "
        "finales de 2023 sumaba 21.000 millones de euros de activos, 1,1 millones de clientes activos, 310 oficinas, 2.450 empleados y un "
        "margen bruto de 520 millones de euros, y ganó 96 millones de euros.</p>",
        "<p>Su ventaja siempre ha sido la proximidad. En 180 pueblos es el único banco con oficina, y financia a una de cada tres explotaciones "
        "agrarias de la región. La agricultura y las pymes agroalimentarias suponen el 34 % de la cartera de crédito, y los 120 especialistas "
        "agrarios del banco conocen los cultivos, las cooperativas y el calendario de las ayudas europeas de la PAC mejor que cualquier rival. "
        "Los agricultores dicen que el director de Valdemora “conoce al abuelo del cliente”, y la morosidad del crédito agrario se ha mantenido "
        "por debajo del 1,5 % a lo largo de tres sequías. La fundación dedica los dividendos que recibe, unos 40 millones de euros al año, a "
        "obra social, cultura y desarrollo rural, lo que da al banco una reputación en la región que ningún competidor nacional tiene.</p>",
        "<p>Sus debilidades son la edad y el coste. El cliente medio tiene 58 años y solo el 19 % de las cuentas corrientes nuevas de 2023 las "
        "abrieron menores de 35 años. El ratio de eficiencia era del 61 %, frente al 45–50 % de los grandes bancos nacionales, y la app tenía "
        "una valoración de 2,9 sobre 5 en las tiendas. Además, el 38 % de los préstamos agrarios nuevos llegaba a través de cooperativas y "
        "concesionarios de maquinaria que enviaban a sus socios al banco para financiarse: Valdemora conocía a esos agricultores por un "
        "expediente de préstamo, no por una relación.</p>",
        "<p>En septiembre de 2023 el consejo nombró consejera delegada a Lucía Arroyo, de 47 años, economista vallisoletana que había dirigido "
        "durante seis años la unidad digital de un banco nacional. El presidente de la fundación y del consejo, Ignacio Peral, resumió su "
        "encargo en la nota de prensa: “modernizar el banco sin perder lo que lo hace distinto”.</p>",
        "<h4>2. El plan “Valdemora 2027”</h4>",
        "<p>En noviembre de 2023 el consejo aprobó el plan “Valdemora 2027”, con un presupuesto de tecnología y digital de 95 millones de euros "
        "para 2024–2026. Los dos bancos nacionales presentes en la "
        "región cerraban oficinas en los pueblos y competían en precio y en sus apps; Caja Rural del Duero, un banco cooperativo con raíces "
        "profundas entre los cerealistas, era el principal rival en crédito agrario; y los neobancos ofrecían cuentas gratuitas y pagos "
        "inmediatos y ganaban a los clientes jóvenes de Valladolid, Burgos y León. Los tipos de interés, tras una década en cero, habían subido "
        "en 2022 y 2023 y habían inflado los márgenes de todos los bancos, pero los analistas esperaban que volvieran a bajar desde 2025. Y la "
        "campaña nacional de 2022 contra la exclusión financiera de las personas mayores había llevado a la banca a comprometerse a mantener la "
        "atención presencial para quien la necesitara. El plan tenía tres pilares.</p>",
        "<p><b>Una app nueva.</b> Alta de clientes totalmente digital en diez minutos, una única plataforma de datos de clientes, y préstamos, "
        "seguros y fondos que se pudieran contratar desde el móvil. Los objetivos para 2026 eran un 65 % de clientes digitales activos, un 35 % "
        "de cuentas nuevas abiertas por menores de 35 años y un 40 % de productos vendidos por canales digitales.</p>",
        "<p><b>Una red más ligera.</b> Cerrar 90 oficinas (de 310 a 220), convertir 40 de las restantes en “centros agro” con gestores "
        "agrarios especializados, añadir asesoramiento por vídeo para los clientes cuya oficina cerrara y reducir la plantilla de 2.450 a 2.150 "
        "personas mediante prejubilaciones. Cada oficina cerrada ahorraría unos 0,4 millones de euros al año, y el empleado medio cuesta al "
        "banco 62.000 euros al año. El ratio de eficiencia bajaría al 52 %.</p>",
        "<p><b>Campo Abierto.</b> El pilar más ambicioso: una plataforma digital donde los agricultores gestionarían su explotación. Terceros "
        "(distribuidores de insumos, concesionarios de maquinaria, una aseguradora agraria, una startup agrotecnológica que vendía datos de "
        "clima y suelo, agrónomos independientes) venderían a través de ella, mientras el banco aportaba los pagos, el circulante y la ayuda "
        "para tramitar la solicitud de la PAC. Valdemora cobraría una comisión del 4 % sobre las ventas de los socios y 15 euros al mes a las "
        "explotaciones que compraran el servicio de datos prémium. Los objetivos para 2026 eran 18.000 explotaciones, 60 socios y 9 millones de "
        "euros de ingresos, con un presupuesto de 22 millones dentro de los 95. El lema de la presentación al consejo era “el lugar donde se "
        "gestiona la explotación”.</p>",
        T([
            ["Oficinas en la región", "310", "190", "240", "0"],
            ["Cuota del crédito agrario de la región", "31 %", "24 %", "22 %", "menos del 1 %"],
            ["Ratio de eficiencia", "61 %", "55 %", "47 %", "pérdidas"],
            ["Edad media del cliente", "58", "55", "47", "31"],
            ["Valoración de la app en las tiendas (sobre 5)", "2,9", "3,6", "4,5", "4,7"],
            ["Por qué lo eligen los clientes", "Proximidad, conocimiento de la explotación, confianza", "Crédito agrario, vínculo con las cooperativas",
             "Precio, gama de productos, app", "Cuenta gratuita, pagos inmediatos"],
        ], ["La banca en Castilla y León, 2023", "Banco Valdemora", "Caja Rural del Duero", "Dos bancos nacionales (juntos)", "Neobancos"],
            num=(1, 2, 3, 4)),
        "<h4>3. Dos años de implantación: lo que funcionó y lo que se rompió</h4>",
        "<p>A finales de 2026 los resultados eran desiguales (Anexo 1). El margen bruto había llegado a 548 millones de euros y el beneficio a "
        "104 millones, más por los tipos de interés que por el plan. El ratio de eficiencia estaba en el 57 %, no en el 52 %, y el gasto en "
        "tecnología y digital había alcanzado 118 millones frente a los 95 presupuestados. El equipo de estrategia calculaba que la bajada de "
        "tipos prevista restaría unos 30 millones de euros al año de margen bruto en 2028.</p>",
        "<p><b>La app.</b> La app funcionó. El alta llevaba once minutos, la valoración subió a 4,3, el 58 % de los clientes eran digitales "
        "activos y la parte de cuentas nuevas abiertas por menores de 35 años pasó del 19 % al 27 %. Las ventas digitales, sin embargo, se "
        "quedaron en el 31 % de los productos frente al 40 % previsto.</p>",
        "<p><b>Campo Abierto.</b> La plataforma se construyó en catorce meses con un equipo de 60 personas y un desarrollador externo, y se "
        "lanzó en mayo de 2025 en las nueve provincias a la vez, con once módulos y una campaña de publicidad de 3 millones de euros, antes de "
        "ningún piloto con agricultores reales. Costó 31 millones frente a los 22 presupuestados. Los agricultores se registraban para tramitar "
        "la solicitud de la PAC, que Valdemora ofrecía gratis, y el 70 % no usaba nada más. Los grandes distribuidores de insumos se negaron a "
        "entrar: la plataforma mostraría sus precios junto a los de sus competidores y el banco se quedaría con los datos de sus clientes. En "
        "2025 las dos mayores cooperativas de la región, Unión Cerealista del Duero y Agrocampo, lanzaron su propia app para sus 21.000 "
        "explotaciones socias, con Caja Rural del Duero dentro.</p>",
        "<p><b>Una señal desde Benavente.</b> En octubre de 2025 el centro agro de Benavente (Zamora), por iniciativa propia, empezó a ofrecer "
        "por la app un anticipo de la PAC, aprobado en 48 horas, a los agricultores cuyo pago se retrasaba. En tres meses lo pidieron 900 "
        "explotaciones, con un anticipo medio de 14.000 euros y ningún impago. El piloto costó 0,4 millones de euros, sobre todo el tiempo de "
        "dos analistas y un formulario sencillo montado sobre la app existente. La directora de negocio agrario, Elena Robles, pidió extenderlo "
        "a todos los centros agro; el equipo digital, ocupado con la hoja de ruta del marketplace, lo puso en la cola para 2027.</p>",
        "<p><b>Tecnología.</b> El sistema central del banco era de 1998. El equipo digital tardó nueve meses en conseguir acceso a los datos de "
        "clientes, tres versiones de Campo Abierto se retrasaron y la plataforma única de datos de clientes que prometía el plan estaba a medio "
        "construir.</p>",
        "<p><b>Estructura e incentivos.</b> El equipo digital, que pasó de 25 a 140 personas, lo dirige el director digital, Martín Ochoa, "
        "fichado de un neobanco, y depende de la consejera delegada; muchos de sus miembros trabajan desde Madrid. La red de oficinas, con 1.900 "
        "personas, depende del director de banca minorista, Ramón Gil, que lleva 31 años en Valdemora. Campo Abierto es un proyecto dentro del "
        "equipo digital, mientras que los especialistas agrarios están en las oficinas. A los directores de oficina se les mide y se les paga "
        "por los préstamos, seguros y fondos vendidos en su oficina; un producto que un cliente de la oficina contrata en la app se apunta a "
        "“digital”. Cada trimestre el consejo recibe un informe de dos páginas con las descargas, la valoración y el NPS de la app.</p>",
        "<p><b>Personas.</b> La edad media de la plantilla de oficinas es de 52 años y solo el 35 % ha recibido formación digital (el plan "
        "decía el 80 %). El equipo digital, que cobra en torno a un 40 % más que un director de oficina, pierde el 22 % de su gente cada año. "
        "La cultura del banco es prudente y personal; el equipo digital habla de sprints y de productos mínimos viables. En los pasillos de "
        "Palencia a los dos grupos se les conoce como “el banco” y “Madrid”.</p>",
        "<p><b>El territorio.</b> Los cierres de oficinas se anunciaron desde la sede en febrero de 2025 sin negociar el calendario. El "
        "sindicato mayoritario convocó dos huelgas, los alcaldes de 30 pueblos protestaron ante la sede y la Junta, que tiene parte de sus "
        "cuentas en Valdemora, amenazó con llevárselas. El banco congeló los cierres en 236 oficinas y respondió con cuatro oficinas móviles "
        "que visitan 60 pueblos a la semana.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo se reúne el 15 de enero de 2027. El equipo de estrategia ha preparado tres opciones para 2027–2029 (Anexo 2): (A) hacer "
        "crecer Campo Abierto abriéndolo a muchos más socios y comprando la startup agrotecnológica; (B) convertir el crédito agrario de "
        "Valdemora y su anticipo de la PAC en productos enchufables que las cooperativas y los concesionarios puedan ofrecer dentro de sus "
        "propias apps mediante API; (C) cerrar el marketplace, mantener el módulo de la PAC dentro de la app del banco e invertir en integrar "
        "oficinas, centros agro y app en torno a los clientes propios de Valdemora. Las opciones no son excluyentes, pero el presupuesto es "
        "limitado.</p>",
        "<p>Las posiciones son conocidas. Ignacio Peral quiere dividendos estables para la fundación y ningún conflicto más con los alcaldes: "
        "“este banco existe para los pueblos”. Martín Ochoa defiende la opción A: las plataformas las gana quien llega primero, y parar ahora "
        "sería tirar 31 millones. Elena Robles defiende la opción B: los agricultores quieren el crédito donde ya están, y Benavente lo "
        "demuestra. Ramón Gil cree que el problema no es la estrategia, sino que la app se hizo contra las oficinas. Los dos consejeros "
        "independientes piden una elección clara con números y quieren saber por qué los dos primeros años salieron como salieron. Lucía Arroyo "
        "tiene que presentar una propuesta en cuatro partes:</p>",
        "<ol><li>Un diagnóstico: el entorno, la posición competitiva de Valdemora, su cartera de negocios y aquello sobre lo que puede "
        "construir.</li>"
        "<li>Una elección estratégica: qué modelo de negocio digital debe seguir Valdemora, qué opción o combinación de opciones, y con qué "
        "números.</li>"
        "<li>Un plan de implantación: organización, incentivos, personas, la red y el territorio, y cómo se probarán los próximos productos "
        "digitales antes de escalarlos.</li>"
        "<li>Un sistema de control: las metas para 2029 y los indicadores con los que el consejo debería juzgar el plan cada trimestre.</li></ol>",
        "<p>Lucía Arroyo sabe que el banco ha tenido tres años y 118 millones de euros para demostrar que puede cambiar. Sabe también que el "
        "consejo no le dará otros tres sin números, y que los pueblos, el sindicato y las cooperativas estarán mirando lo que Valdemora haga a "
        "continuación.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. “Valdemora 2027”: punto de partida, plan y cifras reales", html=T([
            ["Clientes activos (miles)", "1.100", "1.150", "1.060"],
            ["Clientes digitales activos (% de los activos)", "41 %", "65 %", "58 %"],
            ["Cuentas nuevas abiertas por menores de 35 años (%)", "19 %", "35 %", "27 %"],
            ["Productos vendidos por canales digitales (% de las ventas)", "12 %", "40 %", "31 %"],
            ["NPS de la app", "+4", "+30", "+22"],
            ["Oficinas", "310", "220", "236"],
            ["Empleados", "2.450", "2.150", "2.290"],
            ["Margen bruto (M€)", "520", "560", "548"],
            ["Costes de explotación (M€)", "317", "291", "312"],
            ["Ratio de eficiencia", "61 %", "52 %", "57 %"],
            ["Comisiones netas (M€)", "118", "140", "126"],
            ["Beneficio neto (M€)", "96", "120", "104"],
            ["Campo Abierto: explotaciones registradas", "n. d.", "18.000", "6.300"],
            ["Campo Abierto: socios que venden en la plataforma", "n. d.", "60", "14"],
            ["Campo Abierto: explotaciones registradas que compraron a un socio", "n. d.", "50 %", "12 %"],
            ["Campo Abierto: ingresos (M€)", "n. d.", "9,0", "1,8"],
            ["Campo Abierto: coste acumulado 2024–2026 (M€)", "n. d.", "22", "31"],
            ["Gasto en tecnología y digital acumulado 2024–2026 (M€)", "n. d.", "95", "118"],
            ["Plantilla con formación digital (%)", "8 %", "80 %", "35 %"],
            ["Rotación del equipo digital (% al año)", "n. d.", "10 %", "22 %"],
        ], ["Indicador", "2023", "Plan 2026", "Real 2026"], num=(1, 2, 3))),
        dict(title="Anexo 2. Líneas de negocio en 2026 y opciones del equipo de estrategia para 2027–2029", html=T([
            ["Crédito agrario y agroalimentario", "160", "3 %", "31 %", "24 %"],
            ["Crédito a pymes (otros sectores)", "95", "3 %", "21 %", "19 %"],
            ["Hipotecas sobre vivienda", "120", "2 %", "14 %", "22 %"],
            ["Seguros y gestión de activos", "70", "7 %", "12 %", "16 %"],
            ["Crédito al consumo y tarjetas", "60", "6 %", "8 %", "20 %"],
            ["Campo Abierto (servicios digitales para explotaciones)", "1,8", "35 %", "6 %", "20 %"],
            ["Tesorería y otros", "41,2", "n. d.", "n. d.", "n. d."],
            ["Total", "548", "", "", ""],
        ], ["Línea de negocio", "Margen bruto 2026 (M€)", "Crecimiento del mercado en la región (% anual)", "Cuota de Valdemora en el mercado regional",
            "Cuota del mayor rival"], num=(1, 2, 3, 4)) +
            "<p>El mercado bancario de la región en su conjunto creció un 4 % anual en 2024–2026. En Campo Abierto, la cuota es el porcentaje de "
            "las 105.000 explotaciones de la región registradas en la plataforma; el mayor rival es la app de las cooperativas.</p>" + T([
            ["Inversión 2027–2029 (M€)", "38", "12", "15"],
            ["Contribución anual en velocidad de crucero, desde 2030 (M€)", "9,0", "4,0", "5,0"],
            ["Condición para alcanzarla", "25.000 explotaciones y 120 socios", "9 cooperativas y 3 plataformas de concesionarios conectadas",
             "45 % de productos vendidos en digital"],
            ["Probabilidad de cumplir la condición (estimación del equipo)", "35 %", "60 %", "75 %"],
            ["Quién tiene la relación con el agricultor", "Valdemora", "La cooperativa o el concesionario", "Valdemora"],
            ["Riesgo principal", "Los socios no entran; solo sobreviven una o dos plataformas por dominio", "Margen pequeño por préstamo; los socios "
             "pueden enchufar otro banco", "Poco crecimiento entre agricultores que no son clientes"],
        ], ["Opción", "A. Hacer crecer Campo Abierto", "B. Productos enchufables (API)", "C. Integrar oficinas y app"])),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, noviembre de 2026)", html=T([
            ["Director de oficina, pueblo de Zamora", "Si un cliente mío firma un préstamo en la app, la venta se va a Madrid. ¿Por qué le voy a "
             "decir que se la descargue?"],
            ["Martín Ochoa, director digital", "Construimos la plataforma en catorce meses. El banco tardó nueve de ellos en darnos acceso a los "
             "datos de clientes."],
            ["Elena Robles, directora de negocio agrario", "Los agricultores vienen por el formulario de la PAC, no por un marketplace. Lo que "
             "nos piden es crédito cuando la ayuda se retrasa."],
            ["Director comercial, gran distribuidor de insumos", "¿Por qué iba a poner mis precios en la web de un banco al lado de los de mis "
             "competidores y darle los datos de mis clientes?"],
            ["Representante sindical", "Cerrar la oficina de un pueblo de 400 habitantes es cerrar el pueblo. Nadie nos preguntó cómo hacerlo."],
            ["Presidente de Unión Cerealista del Duero", "Nuestros socios ya usan nuestra app. Si Valdemora nos diera un botón para ofrecer su "
             "crédito dentro, hablaríamos mañana."],
            ["Consejero independiente", "Cada trimestre me enseñan la valoración de la app. No sé si estamos construyendo un negocio."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Banco Valdemora, en el año 2027: <b>1.1</b> Para evaluar la "
                  "situación competitiva de la banca minorista en Castilla y León, identifica el modelo más adecuado de los vistos en el curso, "
                  "explícalo y aplícalo, concluyendo sobre el atractivo del sector para un banco como Valdemora (35%). <b>1.2</b> Identifica la "
                  "estrategia competitiva que ha seguido Valdemora históricamente y apóyala con evidencias del caso (30%). <b>1.3</b> Define qué "
                  "barreras de entrada protegen el negocio de Valdemora y cómo puede defender su posición frente a los bancos nacionales, los "
                  "neobancos y la app de las cooperativas (35%).",
             answer="<h4>Estructura</h4><p>Tres partes con pesos 35/30/35: las cinco fuerzas con un veredicto sobre el atractivo; la estrategia "
                    "genérica con evidencias; las barreras y cómo defenderlas.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican la rentabilidad a largo plazo que permite "
                    "un sector: rivalidad, amenaza de entrada, sustitutivos y poder de negociación de clientes y de proveedores. Cuanto más "
                    "fuertes son, menos beneficio queda. Sector: <b>banca minorista y agraria en Castilla y León</b>.</p>" + WORK(
                        STEP("La brecha de costes de Valdemora", "Cuánto costaría Valdemora en 2026 con el 47 % de ratio de eficiencia de los "
                             "bancos nacionales (tabla de la sección 2 y Anexo 1).",
                             f="exceso de coste = costes reales − margen bruto × ratio de eficiencia de los rivales",
                             calc=["Costes al 47%: 548 × 47% = 257,6 M€",
                                   "Exceso de coste: 312 − 257,6 = 54,4 M€ al año"],
                             r="Valdemora gasta unos 54 millones al año más de lo que gastaría un banco nacional con los mismos ingresos.")) +
                    UL(["<b>Rivalidad: alta.</b> Dos bancos nacionales con un 47 % de ratio de eficiencia y apps de 4,5; Caja Rural del "
                        "Duero con el 24 % del crédito agrario; un mercado que crece un 4 % al año; productos que parecen iguales.",
                        "<b>Amenaza de entrada: alta en banca minorista, baja en crédito agrario.</b> Los neobancos no necesitan oficinas (cuenta "
                        "gratuita, cliente medio de 31 años). El crédito agrario exige conocer cultivos y ayudas, y eso no lo tienen.",
                        "<b>Sustitutivos: en aumento.</b> La app de las cooperativas (21.000 explotaciones), la financiación del concesionario, "
                        "las apps de pago.",
                        "<b>Poder de los clientes: medio y creciente.</b> Cambiar de cuenta lleva minutos en una app; las grandes explotaciones y "
                        "las pymes agroalimentarias negocian; el cliente mayor del pueblo apenas tiene alternativa.",
                        "<b>Poder de los proveedores: medio.</b> El ciclo de tipos lo fija el BCE; el talento digital escaso (22 % de rotación) "
                        "y los proveedores informáticos de un sistema de 1998 tienen poder."]) +
                    R("Veredicto: un sector <b>maduro y poco atractivo</b>, presionado por rivales de bajo coste y por nuevos entrantes en la "
                      "banca minorista. Solo sigue siendo atractivo en el nicho donde el conocimiento cuenta: la banca agraria y agroalimentaria.") +
                    "<h4>1.2 Estrategia histórica: diferenciación enfocada</h4><p>En términos de Porter, Valdemora ha competido por "
                    "<b>diferenciación con un ámbito estrecho</b> (ruta 5 del reloj de Bowman): un servicio distinto para un segmento, las "
                    "explotaciones y los pueblos de una región, no precios bajos.</p>" +
                    UL(["<b>Ámbito estrecho</b>: una región, el 34 % de la cartera en agricultura y agroalimentación, una de cada tres "
                        "explotaciones financiadas.",
                        "<b>Diferenciación por conocimiento y proximidad</b>: 120 especialistas agrarios, la única oficina en 180 pueblos, el "
                        "director que “conoce al abuelo del cliente”, morosidad por debajo del 1,5 % en tres sequías.",
                        "<b>No es liderazgo en costes</b>: 61 % de ratio de eficiencia frente al 47 %, una app valorada con un 2,9."]) +
                    R("Un enfoque sólido, pero pagado con una red cara: el plan digital intentó bajar el coste sin perder la diferencia.") +
                    "<h4>1.3 Barreras de entrada y cómo defenderlas</h4>" +
                    UL(["<b>Conocimiento y datos de la explotación</b>: cultivos, calendario de la PAC, 120 especialistas, un historial de "
                        "morosidad baja.",
                        "<b>Confianza y fundación</b>: 40 millones al año de obra social, 120 años en la región.",
                        "<b>Presencia física</b>: 236 oficinas y 40 centros agro donde no hay nadie más.",
                        "<b>Regulación y capital</b>: la licencia bancaria y las normas de solvencia impiden prestar a la mayoría de las fintech."]) +
                    "<p>Son altas frente a los neobancos en crédito agrario, pero <b>bajas en la banca del día a día</b>, y la app de las "
                    "cooperativas ataca la barrera que más importa, la relación con el agricultor. Para defenderse:</p>" +
                    UL(["Convertir el conocimiento en rapidez: el anticipo de Benavente en 48 horas es difícil de copiar.",
                        "Estar dentro de la app de las cooperativas en lugar de combatirla, para que el banco rival no se quede solo con ese canal.",
                        "Cerrar la brecha de 54 millones para no perder por precio a los clientes jóvenes."]) +
                    R("Las barreras de Valdemora son el conocimiento, la confianza y la presencia, no la tecnología; el plan debe usar las "
                      "herramientas digitales para hacerlas más rápidas y baratas, no para sustituirlas.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL y DAFO en 2027",
             stem="Teniendo en cuenta el entorno en el que opera Banco Valdemora: <b>2.1</b> Aplica el modelo PESTEL y analiza el entorno de un "
                  "banco regional como Valdemora en 2027, indicando para cada factor si es una oportunidad o una amenaza (50%). <b>2.2</b> "
                  "Elabora un diagnóstico DAFO de Valdemora en el momento actual y extrae la principal implicación estratégica (50%).",
             answer="<h4>Estructura</h4><p>Una tabla PESTEL con una línea por factor, su evidencia y su signo para Valdemora; después un DAFO "
                    "cuyas fortalezas y debilidades son internas y cuyas oportunidades y amenazas salen del PESTEL y de las cinco fuerzas; y una "
                    "línea que cruce las dos cosas (qué significa el DAFO).</p>"
                    "<h4>2.1 PESTEL en 2027</h4><p>El PESTEL analiza el macroentorno, los factores que ninguna empresa controla, para encontrar "
                    "los que van a cambiar el sector.</p>" + T([
                        ["Político", "Presión de los alcaldes y de la Junta contra los cierres; la política agraria europea y sus ayudas; la "
                         "despoblación rural en la agenda política.", "Amenaza (cierres) y oportunidad (crédito ligado a la PAC)"],
                        ["Económico", "Bajada de tipos prevista, unos 30 millones al año menos de margen bruto en 2028; renta agraria volátil por "
                         "sequías y precios; pagos de la PAC que se retrasan.", "Amenaza para los márgenes, oportunidad en crédito de circulante"],
                        ["Social", "Pueblos envejecidos (cliente medio de 58 años) y una campaña de 2022 contra la exclusión financiera de los "
                         "mayores; clientes jóvenes que quieren una app.", "Las dos cosas: dos segmentos con necesidades opuestas"],
                        ["Tecnológico", "Banca móvil, API y banca abierta, sistemas en la nube, datos y agronomía por satélite; neobancos con "
                         "apps valoradas con un 4,7.", "Oportunidad, y amenaza si Valdemora sigue siendo lento"],
                        ["Ecológico", "Sequías y riesgo climático en la cartera agraria; exigencias europeas de agricultura sostenible; "
                         "finanzas verdes.", "Riesgo en la cartera, oportunidad en préstamos de transición"],
                        ["Legal", "Normas de solvencia bancaria, normas de banca abierta que permiten a terceros conectarse a los bancos, "
                         "protección de datos, compromisos de atención presencial a los mayores.", "Oportunidad para productos enchufables, "
                         "coste de cumplimiento"],
                    ], ["Factor", "Evidencia en 2027", "Para Valdemora"]) +
                    R("El entorno empuja en dos direcciones a la vez: digital y más barato para los jóvenes y para la eficiencia, presente y "
                      "humano para los pueblos. La banca abierta hace posible el modelo enchufable (opción B).") +
                    "<h4>2.2 DAFO actual</h4>" + T([
                        ["<b>Fortalezas</b>: conocimiento agrario y 31 % del crédito agrario; único banco en 180 pueblos; confianza y una "
                         "fundación que devuelve 40 millones al año; morosidad baja; una app que ya funciona (4,3, 58 % de clientes digitales "
                         "activos); el producto de Benavente.",
                         "<b>Debilidades</b>: 57 % de ratio de eficiencia, unos 54 millones al año por encima de un banco nacional; un sistema "
                         "central de 1998; dos culturas e incentivos contra la app; 35 % de la plantilla formada; Campo Abierto en el 35 % de su "
                         "objetivo de explotaciones."],
                        ["<b>Oportunidades</b>: banca abierta y API; cooperativas dispuestas a hablar (21.000 explotaciones); retrasos de la PAC "
                         "que crean demanda de anticipos; finanzas verdes y de transición para las explotaciones; clientes jóvenes en las ciudades.",
                         "<b>Amenazas</b>: bajada de tipos; neobancos y bancos nacionales en la banca del día a día; la app de las cooperativas "
                         "con un banco rival dentro; conflicto político por los cierres; sequías."],
                    ], ["Favorable", "Desfavorable"]) +
                    R("Implicación: usar las fortalezas (conocimiento agrario, confianza) para aprovechar la oportunidad de la banca abierta a "
                      "través de las cooperativas, y corregir la debilidad de costes antes de que la bajada de tipos la deje al descubierto. El "
                      "DAFO apunta a las opciones B y C, no a la A.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="VRIO y cadena de valor",
             stem="Entendiendo los recursos y capacidades que Banco Valdemora ha construido en 120 años: <b>3.1</b> Identifica sus principales "
                  "recursos y capacidades y aplícales el modelo VRIO (50%). <b>3.2</b> Con la cadena de valor de Porter, explica qué "
                  "actividades ha cambiado el plan digital y dónde crea o pierde valor Valdemora (25%). <b>3.3</b> Concluye si Valdemora tiene "
                  "una ventaja competitiva sostenible y sobre qué recursos debería construirse el plan 2027–2029 (25%).",
             answer="<h4>Estructura</h4><p>Una tabla VRIO (una fila por recurso, las cuatro preguntas de sí o no y el resultado), después la "
                    "cadena de valor con las actividades que tocó el plan, y una conclusión que una las dos cosas con la elección de opciones.</p>"
                    "<h4>3.1 VRIO</h4><p>El VRIO hace cuatro preguntas a cada recurso: ¿es Valioso (aprovecha una oportunidad o neutraliza una "
                    "amenaza), es Raro, es costoso de Imitar y está la empresa Organizada para capturar su valor? Solo un sí en las cuatro da una "
                    "ventaja sostenida.</p>" + T([
                        ["Conocimiento de explotaciones y ayudas (120 especialistas, morosidad baja)", "Sí", "Sí", "Sí", "En parte", "Ventaja no explotada del todo"],
                        ["Confianza y papel social de la fundación", "Sí", "Sí", "Sí", "Sí", "Ventaja sostenida"],
                        ["Red de 236 oficinas y 40 centros agro", "Sí", "Sí", "No (cara pero copiable)", "En parte", "Ventaja temporal, coste alto"],
                        ["La nueva app (4,3, 58 % activos)", "Sí", "No", "No", "Sí", "Paridad competitiva"],
                        ["Plataforma Campo Abierto", "Dudoso", "No", "No", "No", "Desventaja hoy"],
                        ["Capacidad ágil de producto (Benavente, 48 horas)", "Sí", "Sí", "Sí", "No", "Ventaja potencial, sin organizar"],
                    ], ["Recurso o capacidad", "V", "R", "I", "O", "Resultado"]) +
                    R("La ventaja está en el conocimiento agrario y la confianza, no en la tecnología. La letra débil es la O: los incentivos "
                      "apuntan las ventas de la app a “digital”, los especialistas están lejos del equipo de producto y Benavente esperó en una cola.") +
                    "<h4>3.2 Cadena de valor</h4><p>La cadena de valor divide la empresa en actividades primarias (en un banco: captación y "
                    "venta, análisis de riesgos, gestión de la operativa, posventa) y actividades de apoyo (infraestructura, recursos humanos, "
                    "tecnología, compras).</p>" +
                    UL(["<b>Captación y venta</b>: pasó en parte a la app (31 % digital), pero el 38 % del crédito agrario sigue llegando por "
                        "cooperativas y concesionarios: valor que capturan otros.",
                        "<b>Análisis de riesgos</b>: la verdadera fuente de valor (morosidad por debajo del 1,5 %); Benavente muestra que puede ser "
                        "más rápido.",
                        "<b>Operativa y servicio</b>: oficinas cerradas, oficinas móviles añadidas; valor en riesgo en los pueblos.",
                        "<b>Tecnología</b>: 118 millones gastados, pero un sistema central de 1998; los datos tardaron nueve meses en llegar al equipo.",
                        "<b>Recursos humanos</b>: dos tribus, 35 % de formados, 22 % de rotación en digital."]) +
                    R("El valor se crea en el análisis de riesgos y se pierde en un servicio caro y en una capa tecnológica que lo frena todo.") +
                    "<h4>3.3 Conclusión</h4><p>Valdemora tiene una <b>ventaja sostenida solo en un nicho</b>: conocer y financiar la explotación, "
                    "respaldada por la confianza. El plan debe construirse sobre ella: acelerar el análisis de riesgos (el modelo Benavente), "
                    "llevarlo donde ya están los agricultores (las apps de las cooperativas) y organizar el banco para que ese conocimiento llegue "
                    "al producto.</p>" +
                    R("Construir 2027–2029 sobre el conocimiento y la confianza, y arreglar primero la O del VRIO; no construir sobre una "
                      "plataforma que no tiene ni V, ni R, ni I.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida de la industria",
             stem="Una buena herramienta para entender los negocios de Banco Valdemora es la matriz BCG de crecimiento y cuota de mercado, que a "
                  "su vez puede relacionarse con el ciclo de vida de la industria. Con los datos del Anexo 2: <b>4.1</b> Explica el propósito de "
                  "la matriz, qué miden sus ejes y sus cuatro cuadrantes (25%). <b>4.2</b> Sitúa cada línea de negocio de Valdemora en la "
                  "matriz, con los cálculos, y comenta el equilibrio de la cartera (45%). <b>4.3</b> Relaciona el resultado con el ciclo de vida "
                  "de la banca minorista y recomienda qué hacer con cada línea (30%).",
             answer="<h4>Estructura</h4><p>La teoría en pocas líneas, después las cuotas relativas como cálculo paso a paso, una tabla que sitúe "
                    "cada línea, el peso de cada cuadrante en el margen bruto y, por último, el ciclo de vida y la estrategia por línea.</p>"
                    "<h4>4.1 La matriz</h4><p>La matriz BCG ayuda a una empresa a repartir la caja entre sus negocios. El eje vertical es el "
                    "crecimiento del mercado (atractivo y caja que se necesita) y el horizontal la <b>cuota de mercado relativa</b>: la cuota "
                    "propia dividida entre la del mayor rival (por encima de 1 significa liderazgo, un indicador de ventaja en costes y de caja "
                    "generada). Cuadrantes: <b>Estrellas</b> (crecimiento alto, cuota alta: invertir), <b>Vacas lecheras</b> (crecimiento bajo, "
                    "cuota alta: cosechar y financiar el resto), <b>Dilemas</b> (crecimiento alto, cuota baja: invertir de forma selectiva o "
                    "salir) y <b>Perros</b> (crecimiento bajo, cuota baja: mantener, reposicionar o desinvertir). Corte de crecimiento: 4 %, lo "
                    "que crece el mercado bancario de la región.</p>"
                    "<h4>4.2 La cartera de Valdemora</h4>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Valdemora dividida entre la cuota del mayor rival (Anexo 2).",
                             f="cuota relativa = cuota propia ÷ cuota del mayor rival",
                             calc=["Crédito agrario: 31 / 24 = 1,29",
                                   "Crédito a pymes: 21 / 19 = 1,11",
                                   "Hipotecas: 14 / 22 = 0,64",
                                   "Seguros y fondos: 12 / 16 = 0,75",
                                   "Crédito al consumo: 8 / 20 = 0,40",
                                   "Campo Abierto: 6 / 20 = 0,30"]),
                        STEP("Peso de cada cuadrante", "Margen bruto de las líneas de cada cuadrante sobre el total de 548 millones.",
                             calc=["Vacas lecheras: (160 + 95) / 548 = 46,5%",
                                   "Dilemas: (70 + 60 + 1,8) / 548 = 24,1%",
                                   "Perros: 120 / 548 = 21,9%"],
                             r="Casi la mitad del margen bruto viene de Vacas lecheras; no hay ninguna Estrella.")) + T([
                        ["Crédito agrario y agroalimentario", "3 %", "1,29", "Vaca lechera (el núcleo)"],
                        ["Crédito a pymes", "3 %", "1,11", "Vaca lechera (líder débil)"],
                        ["Hipotecas sobre vivienda", "2 %", "0,64", "Perro"],
                        ["Seguros y gestión de activos", "7 %", "0,75", "Dilema"],
                        ["Crédito al consumo y tarjetas", "6 %", "0,40", "Dilema"],
                        ["Campo Abierto", "35 %", "0,30", "Dilema (pequeño y muy por detrás)"],
                    ], ["Línea", "Crecimiento del mercado", "Cuota relativa", "Cuadrante"], num=(1, 2)) +
                    R("Una cartera desequilibrada: Vacas lecheras fuertes, tres Dilemas que compiten por la caja y ninguna Estrella. El dinero "
                      "gastado en Campo Abierto (31 millones para 1,8 millones de ingresos) fue al Dilema con la posición más débil.") +
                    "<h4>4.3 Ciclo de vida y recomendaciones</h4><p>La banca minorista está en <b>madurez</b>: crecimiento del 2–4 %, "
                    "concentración, competencia en precio, cierre de oficinas y la eficiencia como palanca principal. Los servicios digitales "
                    "para explotaciones están en la fase de <b>introducción/emergente</b>: crecimiento rápido, sin diseño dominante y con una "
                    "criba por llegar (la app de las cooperativas ya va por delante).</p>" +
                    UL(["<b>Crédito agrario</b>: protegerlo y ordeñarlo, pero hacerlo más rápido (Benavente) y llevarlo a las apps de las "
                        "cooperativas.",
                        "<b>Crédito a pymes</b>: mantener y digitalizar procesos para defender un liderazgo débil.",
                        "<b>Hipotecas</b>: fijar precios por rentabilidad, vender por la app, no perseguir volumen.",
                        "<b>Seguros y fondos</b>: el Dilema más prometedor: vender a la base de clientes por la app (comisiones).",
                        "<b>Crédito al consumo</b>: invertir solo en ofertas digitales preconcedidas a clientes propios.",
                        "<b>Campo Abierto</b>: dejar de invertir en el marketplace; mantener el módulo de la PAC como puerta de entrada al "
                        "crédito agrario."]) +
                    R("Usar las Vacas lecheras para financiar la eficiencia y las ventas digitales que exige un sector maduro, no una nueva "
                      "carrera de plataformas.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR",
             stem="Basándote en los modelos de digitalización vistos en el curso y en la situación de Banco Valdemora a finales de 2026: "
                  "<b>5.1</b> Explica el marco de modelos de negocio digitales del MIT CISR, sus dos dimensiones y sus cuatro modelos (20%). "
                  "<b>5.2</b> Diagnostica a Valdemora en 2023 y después del plan, cuantifica lo lejos que está Campo Abierto de sus objetivos y "
                  "explica por qué no ha despegado (40%). <b>5.3</b> Sitúa las opciones A, B y C en el marco y propón una evolución estratégica "
                  "para Valdemora (40%).",
             answer="<h4>Estructura</h4><p>La matriz con sus dos ejes y sus cuatro modelos; el diagnóstico con las cifras de la plataforma frente "
                    "al plan; después las opciones en la matriz y un camino recomendado.</p>"
                    "<h4>5.1 El marco</h4><p>El marco del MIT CISR cruza el <b>conocimiento del cliente final</b> (parcial o completo) con el "
                    "<b>diseño del negocio</b> (una cadena de valor que la empresa controla o un ecosistema de socios). Cuatro modelos: "
                    "<b>Proveedor</b> (cadena de valor, conocimiento parcial: vende a través de otros), <b>Omnicanal</b> (cadena de valor, "
                    "conocimiento completo: una experiencia integrada en todos los canales), <b>Productor modular</b> (ecosistema, conocimiento "
                    "parcial: productos enchufables dentro de los ecosistemas de otras empresas) e <b>Impulsor del ecosistema</b> (ecosistema, "
                    "conocimiento completo: organiza a los socios en torno a un dominio de cliente y se queda con la relación). En la "
                    "investigación, los Impulsores del ecosistema muestran el mejor crecimiento y los mejores márgenes, pero necesitan las "
                    "capacidades de los otros modelos y además gobernar a los socios.</p>"
                    "<h4>5.2 Diagnóstico</h4>" + WORK(
                        STEP("Campo Abierto frente al plan", "Real 2026 sobre plan 2026 (Anexo 1).",
                             f="parte del plan alcanzada = real ÷ plan",
                             calc=["Explotaciones: 6.300 / 18.000 = 35%",
                                   "Socios: 14 / 60 = 23%",
                                   "Ingresos: 1,8 / 9,0 = 20%"]),
                        STEP("Explotaciones que compraron a un socio", "Parte que compró por explotaciones registradas, real y plan.",
                             calc=["Real: 12% × 6.300 = 756 explotaciones",
                                   "Plan: 50% × 18.000 = 9.000 explotaciones",
                                   "Parte del plan: 756 / 9.000 = 8%"],
                             r="Solo existe el 8 % de las explotaciones compradoras previstas: los dos lados de la plataforma nunca se encontraron.")) +
                    UL(["<b>2023: entre Proveedor y Omnicanal.</b> Productos propios por oficinas propias (cadena de valor), relación cercana en "
                        "los pueblos, pero conocimiento parcial: 41 % de clientes digitales activos, datos en un sistema de 1998, 38 % del "
                        "crédito agrario a través de cooperativas y concesionarios, donde Valdemora actúa como Proveedor.",
                        "<b>El plan: Impulsor del ecosistema de un salto</b> (“el lugar donde se gestiona la explotación”), el movimiento más "
                        "difícil de la matriz.",
                        "<b>Por qué falló</b>: sin efectos de red (los agricultores vinieron por un módulo gratuito, los socios no vinieron porque "
                        "no había compradores); una mala propuesta a los socios (precios junto a los rivales, datos para el banco); un ecosistema "
                        "rival que llegó antes (la app de las cooperativas con 21.000 explotaciones); sin plataforma robusta (nueve meses para "
                        "llegar a los datos); sin una marca de destino para la explotación."]) +
                    R("Hoy Valdemora avanza hacia Omnicanal con sus propios clientes (58 % activos, app con un 4,3), pero ha fracasado como "
                      "Impulsor del ecosistema.") +
                    "<h4>5.3 Opciones y evolución</h4>" + T([
                        ["A. Hacer crecer Campo Abierto", "Impulsor del ecosistema", "El mismo salto que falló; 35 % de probabilidad"],
                        ["B. Productos enchufables (API)", "Productor modular", "Usa el conocimiento del crédito agrario donde ya están los "
                         "agricultores; 60 %"],
                        ["C. Integrar oficinas y app", "Omnicanal", "Se apoya en la app que funciona y en la confianza; 75 %"],
                    ], ["Opción", "Modelo del MIT CISR", "Encaje"]) +
                    R("Camino recomendado: convertirse en un banco <b>Omnicanal</b> de verdad para sus propios clientes (C) y, a la vez, en "
                      "<b>Productor modular</b> de crédito agrario dentro de las apps de cooperativas y concesionarios (B). Impulsor del "
                      "ecosistema es una opción posterior, cuando existan los datos, la plataforma y los socios, no un punto de partida.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Lean startup: el lanzamiento de Campo Abierto y el piloto de Benavente",
             stem="Considerando cómo ha lanzado Banco Valdemora sus nuevos productos digitales: <b>6.1</b> Explica el método lean startup y sus "
                  "conceptos clave (35%). <b>6.2</b> Compara el lanzamiento de Campo Abierto con el piloto de Benavente con la lógica lean "
                  "startup y las cifras del caso (35%). <b>6.3</b> Propón cómo debería Valdemora probar y escalar sus próximos productos "
                  "digitales en 2027, con las hipótesis, el producto mínimo viable y las métricas (30%).",
             answer="<h4>Estructura</h4><p>El método y su vocabulario; los dos lanzamientos comparados uno junto a otro con su coste por "
                    "explotación; un plan concreto de experimentos para 2027.</p>"
                    "<h4>6.1 El método</h4><p>El lean startup trata un producto nuevo como un conjunto de <b>hipótesis</b> sobre los clientes "
                    "que hay que probar deprisa y barato. El ciclo es <b>crear, medir, aprender</b>: crear un <b>producto mínimo viable</b> (la "
                    "versión más pequeña que pone a prueba la hipótesis más arriesgada), medir el comportamiento real con <b>métricas "
                    "accionables</b> (no métricas de vanidad como las descargas), aprender y después <b>perseverar o pivotar</b> (cambiar un "
                    "elemento del modelo conservando lo aprendido). El aprendizaje validado va antes que la escala.</p>"
                    "<h4>6.2 Dos lanzamientos comparados</h4>" + WORK(
                        STEP("Desvío y coste por explotación de Campo Abierto", "Coste frente a presupuesto, y después el coste por "
                             "explotación registrada y por explotación que compró de verdad (Anexo 1 y pregunta 5).",
                             calc=["Desvío: 31 / 22 − 1 = 41%",
                                   "Por explotación registrada: 31.000.000 / 6.300 = 4.921 €",
                                   "Por explotación compradora: 31.000.000 / 756 = 41.005 €"]),
                        STEP("El piloto de Benavente", "Coste por explotación atendida y crédito anticipado en tres meses (sección 3).",
                             calc=["Coste por explotación: 400.000 / 900 = 444 €",
                                   "Crédito anticipado: 900 × 14.000 = 12.600.000 €"],
                             r="Benavente llegó a más explotaciones que pagan que el marketplace (900 frente a 756) con un 1 % de su coste.")) + T([
                        ["Punto de partida", "Una visión: “el lugar donde se gestiona la explotación”", "Un problema del cliente: la ayuda se retrasa"],
                        ["Producto", "Once módulos, catorce meses, nueve provincias a la vez", "Un formulario sencillo sobre la app existente"],
                        ["Medición", "Explotaciones registradas, valoración de la app (vanidad)", "Explotaciones que pidieron el anticipo, impagos (accionable)"],
                        ["Aprendizaje", "El 70 % solo usa el módulo gratuito: se ignoró", "Demanda demostrada en tres meses"],
                        ["Decisión", "Perseverar y pedir más dinero (opción A)", "Habría que escalarlo; está esperando en la cola"],
                    ], ["", "Campo Abierto", "Piloto de Benavente"]) +
                    R("Campo Abierto fue un lanzamiento de golpe, lo contrario del lean; el 70 % que solo usaba el módulo de la PAC era la señal "
                      "para pivotar hacia el crédito ligado a la ayuda, y Benavente lo confirmó.") +
                    "<h4>6.3 Los experimentos de 2027</h4>" +
                    UL(["<b>Hipótesis 1</b>: los socios de una cooperativa pedirán un anticipo de la PAC ofrecido dentro de la app de su "
                        "cooperativa. Producto mínimo viable: un botón por API con Unión Cerealista del Duero en una provincia, tres meses. "
                        "Métricas: explotaciones que lo piden, coste por explotación, morosidad. Umbral: 1.000 explotaciones y morosidad por "
                        "debajo del 1 %.",
                        "<b>Hipótesis 2</b>: los clientes agrarios de Valdemora contratarán seguros y fondos en la app si la venta se apunta a su "
                        "oficina. Producto mínimo viable: cambiar los incentivos en 20 oficinas frente a 20 oficinas de control. Métrica: ventas "
                        "digitales por cliente.",
                        "<b>Hipótesis 3</b>: los clientes mayores de pueblos sin oficina usarán el asesoramiento por vídeo con ayuda de la "
                        "oficina móvil. Métricas: uso repetido, reclamaciones.",
                        "<b>Reglas</b>: presupuestos pequeños (menos de 0,5 millones cada uno), un equipo mixto de especialistas y desarrolladores, "
                        "una revisión mensual en la que la dirección decide perseverar, pivotar o parar."]) +
                    R("Escalar solo lo que haya pasado una prueba barata: primero Benavente, a través de las cooperativas, antes de cualquier "
                      "nuevo gasto en plataforma.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Modelo de las 7S de McKinsey, grupos de interés y gestión del cambio",
             stem="Teniendo en cuenta cómo se ha implantado el plan “Valdemora 2027”: <b>7.1</b> Aplica el modelo de las 7S de McKinsey a la "
                  "transformación digital de Valdemora, indicando qué está desalineado en cada S y cuál es el eslabón más débil (40%). "
                  "<b>7.2</b> Identifica los grupos de interés afectados por la transformación y sitúalos según su poder y su interés (30%). "
                  "<b>7.3</b> Con el modelo de Lewin, propón cómo gestionar la siguiente fase del cambio, incluidos los cierres de oficinas "
                  "pendientes (30%).",
             answer="<h4>Estructura</h4><p>Una tabla de las 7S (S duras y blandas, evidencia, desalineación) y el eslabón más débil; un mapa de "
                    "poder e interés con la acción para cada grupo; las tres fases de Lewin con acciones concretas y las cifras de la brecha.</p>"
                    "<h4>7.1 Las 7S</h4><p>El modelo de las 7S sostiene que una estrategia solo funciona cuando siete elementos están alineados: "
                    "tres duros (estrategia, estructura, sistemas) y cuatro blandos (valores compartidos, estilo, personal, habilidades).</p>" + T([
                        ["Estrategia", "Tres pilares sin prioridad; se intentó ser Impulsor del ecosistema manteniendo un modelo de oficinas"],
                        ["Estructura", "Dos bancos: digital (140, consejera delegada) y red (1.900, director de banca minorista); nadie es dueño "
                         "del agricultor como cliente"],
                        ["Sistemas", "Retribución de la oficina por sus ventas, ventas de la app apuntadas a “digital”; el consejo solo ve la "
                         "valoración de la app; sistema central de 1998"],
                        ["Valores compartidos", "Prudencia y confianza personal frente a velocidad y datos: “el banco” y “Madrid”"],
                        ["Estilo", "De arriba abajo: cierres anunciados sin negociar, dos huelgas, 30 alcaldes protestando"],
                        ["Personal", "Plantilla de oficinas con 52 años de media; equipo digital que cobra un 40 % más y pierde un 22 % al año"],
                        ["Habilidades", "35 % de formados frente al 80 %; sin gestión de socios ni de plataformas; el saber agrario lejos del "
                         "equipo de producto"],
                    ], ["S", "Desalineación en Valdemora"]) +
                    R("Eslabón más débil: los <b>sistemas</b>, los incentivos. Ponen a 1.900 personas en contra de la app (la cita del director "
                      "de Zamora), explican por qué las ventas digitales se quedaron en el 31 % frente al 40 % y son la S más rápida de cambiar.") +
                    "<h4>7.2 Grupos de interés</h4>" + T([
                        ["Poder alto, interés alto", "Fundación (62 %), Junta, sindicato, cooperativas", "Gestionar de cerca: implicarlos en el "
                         "plan, pactar el calendario, ofrecer a las cooperativas una alianza"],
                        ["Poder alto, interés menor", "Supervisor bancario, bancos nacionales", "Mantener satisfechos: solvencia, cumplimiento"],
                        ["Poder menor, interés alto", "Alcaldes, clientes mayores, plantilla de oficinas, socios de Campo Abierto", "Mantener "
                         "informados: oficinas móviles, formación, un mensaje claro a los socios"],
                        ["Poder menor, interés menor", "Clientes jóvenes urbanos, accionistas minoritarios", "Seguimiento"],
                    ], ["Grupo", "Grupos de interés", "Acción"]) +
                    R("La fundación, el sindicato, la Junta y las cooperativas pueden parar el plan cada uno por su lado: tienen que formar parte "
                      "de él, no enterarse después, como en febrero de 2025.") +
                    "<h4>7.3 Lewin: descongelar, cambiar, recongelar</h4>" + WORK(
                        STEP("El tamaño de la brecha", "Personas que faltan por formar para llegar al 80 %, bajas digitales al año y cierres "
                             "pendientes (Anexo 1).",
                             calc=["Por formar: 2.290 × (80% − 35%) = 1.031 personas",
                                   "Bajas digitales: 140 × 22% = 31 personas al año",
                                   "Cierres pendientes: 236 − 220 = 16 oficinas"])) +
                    UL(["<b>Descongelar</b>: compartir los hechos (57 % de ratio de eficiencia frente al 47 %, 30 millones menos de ingresos por "
                        "los tipos); pactar los 16 cierres con el sindicato y los alcaldes antes de anunciarlos; contar Benavente como un éxito "
                        "del propio banco.",
                        "<b>Cambiar</b>: equipos mixtos por segmento de cliente (especialistas y desarrolladores); que la oficina se apunte las "
                        "ventas de sus clientes en la app; formar a unas 1.030 personas; victorias rápidas como el anticipo de la PAC en todos "
                        "los centros agro.",
                        "<b>Recongelar</b>: nuevos incentivos y un cuadro de mando integral; promocionar a directores de oficina respetados que "
                        "lideren el cambio; firmar con los alcaldes el servicio de oficinas móviles como un compromiso duradero."]) +
                    R("Las tácticas: comunicación, participación y negociación con el sindicato y los alcaldes, y el apoyo de personas respetadas "
                      "de dentro; la imposición ya produjo dos huelgas.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
             stem="Basándote en la situación empresarial descrita en el caso y en todo lo aprendido durante el curso: <b>8.1</b> ¿Cuál es tu "
                  "recomendación estratégica final a Lucía Arroyo para el futuro de Banco Valdemora? Haz una propuesta cualitativa y "
                  "cuantitativa del plan estratégico que el banco debería abordar en el periodo 2027–2029, usando las opciones del Anexo 2 "
                  "(80%). <b>8.2</b> Identifica los principales riesgos de tu plan y los indicadores que el consejo debería seguir cada "
                  "trimestre (20%).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase; el diagnóstico que la sostiene; el plan en cuatro ejes; los números "
                    "(opciones y cuenta de resultados de 2029) con sus supuestos; después los riesgos y los indicadores trimestrales.</p>"
                    "<h4>8.1 Recomendación</h4>" +
                    R("Elegir <b>C + B y congelar A</b>: un banco Omnicanal para sus propios clientes y un Productor modular de crédito agrario "
                      "dentro de las apps de las cooperativas, financiado por las Vacas lecheras y pagado con el cierre de la brecha de costes.") +
                    "<p><b>Diagnóstico</b>: un sector maduro presionado por rivales de bajo coste (pregunta 1), una ventaja en conocimiento "
                    "agrario y confianza mal organizada (pregunta 3), una cartera con Vacas lecheras y sin Estrellas (pregunta 4) y una apuesta "
                    "de ecosistema que fracasó (pregunta 5).</p><ol>"
                    "<li><b>Clientes</b>: una experiencia integrada entre oficina, centro agro, app y vídeo; seguros y fondos vendidos a la base "
                    "de clientes.</li>"
                    "<li><b>Crédito agrario en todas partes</b>: el anticipo de Benavente en todos los centros agro y, por API, en las apps de 9 "
                    "cooperativas y 3 plataformas de concesionarios.</li>"
                    "<li><b>Eficiencia</b>: los 16 cierres pendientes pactados, 140 prejubilaciones, una capa de API y datos sobre el sistema "
                    "antiguo.</li>"
                    "<li><b>Organización</b>: un responsable del negocio agrario dueño del agricultor en todos los canales; incentivos "
                    "compartidos.</li></ol>" + WORK(
                        STEP("Plazo de recuperación si todo sale según el plan", "Inversión sobre contribución anual (Anexo 2).",
                             calc=["A: 38 / 9,0 = 4,2 años", "B: 12 / 4,0 = 3,0 años", "C: 15 / 5,0 = 3,0 años"]),
                        STEP("Plazo de recuperación esperado", "Contribución ponderada por la probabilidad de cumplir cada condición.",
                             calc=["Beneficio A: 9,0 × 35% = 3,15 M€", "Recuperación A: 38 / 3,15 = 12,1 años",
                                   "Beneficio B: 4,0 × 60% = 2,4 M€", "Recuperación B: 12 / 2,4 = 5,0 años",
                                   "Beneficio C: 5,0 × 75% = 3,75 M€", "Recuperación C: 15 / 3,75 = 4,0 años",
                                   "Inversión B y C: 12 + 15 = 27 M€",
                                   "Beneficio B y C: 2,4 + 3,75 = 6,15 M€",
                                   "Recuperación B y C: 27 / 6,15 = 4,4 años"]),
                        STEP("Cuenta de resultados de 2029", "Supuestos: los tipos restan 30 millones de ingresos; las comisiones crecen un "
                             "20 % con las ventas digitales; 16 cierres a 0,4 millones cada uno; 140 empleados menos a 62.000 euros.",
                             calc=["Más comisiones: 126 × 20% = 25,2 M€",
                                   "Ingresos 2029: 548 − 30 + 25,2 = 543,2 M€",
                                   "Menos plantilla: 2.290 − 2.150 = 140 personas",
                                   "Ahorro en oficinas: 16 × 0,4 = 6,4 M€",
                                   "Ahorro en plantilla: 140 × 0,062 = 8,7 M€",
                                   "Costes 2029: 312 − 6,4 − 8,7 = 296,9 M€",
                                   "Ratio de eficiencia: 296,9 / 543,2 = 54,7%",
                                   "Margen antes de provisiones: 543,2 − 296,9 = 246,3 M€"],
                             r="El margen antes de provisiones sube de 236 a unos 246 millones pese a la bajada de tipos, y el ratio de "
                               "eficiencia baja a cerca del 55 %. El 52 % del plan anterior no es realista en 2029; B y C añaden unos 6 millones "
                               "al año desde 2030.")) +
                    R("Los 27 millones de B y C se recuperan en unos 4,4 años con cifras esperadas, frente a 12,1 de la A: el consejo obtiene "
                      "más valor con menos dinero y menos riesgo.") +
                    "<h4>8.2 Riesgos e indicadores trimestrales</h4>" +
                    UL(["<b>Riesgos</b>: que las cooperativas enchufen otro banco (mitigar con exclusividad y rapidez); que los tipos bajen "
                        "más de lo previsto; una sequía que suba la morosidad; un nuevo conflicto por los cierres; retrasos en la capa de API.",
                        "<b>Hitos</b>: si a finales de 2027 hay menos de 4 cooperativas conectadas, revisar B; si las ventas digitales no llegan "
                        "al 38 % en 2028, revisar C."]) + T([
                        ["Financiera", "Ratio de eficiencia", "Del 57 % al 55 %"],
                        ["Clientes", "Clientes digitales activos; cuentas nuevas de menores de 35 años", "Del 58 % al 68 %; del 27 % al 33 %"],
                        ["Procesos", "Cooperativas y plataformas de concesionarios conectadas; crédito agrario a través de ellas", "De 0 a 12; "
                         "100 millones al año"],
                        ["Personas", "Plantilla con formación digital; rotación del equipo digital", "Del 35 % al 80 %; del 22 % al 12 %"],
                    ], ["Perspectiva", "Indicador", "Meta 2029"]) +
                    R("Juzgar el plan cada trimestre con estos indicadores adelantados y de resultado, no solo con la valoración de la app.")),
    ],
)

CASES = [N06]
