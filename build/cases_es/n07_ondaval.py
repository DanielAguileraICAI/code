"""Caso nuevo tipo examen qz-n07 (kind="new"): Ondaval Packaging, un fabricante de envases de plástico bajo presión ESG.

El enunciado sigue el formato del caso de clase (Termoibérica); las ocho preguntas siguen el examen final del curso pasado (Veritas).
Todas las empresas, personas y cifras son ficticias. Cada número de una respuesta modelo se deriva del caso y de sus anexos.
"""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")


def reco(t):
    return '<p class="reco">%s</p>' % t


N07 = dict(
    id="qz-n07",
    kind="new",
    order=7,
    title="Ondaval Packaging: el plástico bajo presión ESG",
    toc="Ondaval Packaging",
    top=[8, 3, 4, 7, 10],
    meta="Sostenibilidad, ESG y estrategia corporativa, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Envases de plástico", type="Sostenibilidad, ESG y estrategia corporativa",
              brief="Un fabricante familiar aragonés de envases de plástico para alimentación afronta un impuesto al plástico, clientes que exigen contenido reciclado, resina reciclada escasa y un plan de sostenibilidad incumplido.",
              ask="¿Comprar resina reciclada, construir una planta de reciclaje o pasarse a las bandejas de fibra, y cómo ejecutar el nuevo plan?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Ondaval Packaging, caso docente ficticio",
             title="Ondaval Packaging: el plástico bajo presión ESG", sub="Caso sobre sostenibilidad, ESG y estrategia corporativa"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Ondaval Packaging: paredes finas y cerca del cliente</h4>",
        "<p>Ondaval Packaging S.L. fabrica envases rígidos de plástico para alimentación y cuidado personal en cinco plantas situadas en España, "
        "Portugal y Francia. La fundó en 1971 en La Almunia de Doña Godina, en el valle del Jalón (Zaragoza), Mariano Barrachina, un mecánico "
        "que empezó inyectando cajas de plástico para los fruticultores de la comarca. Cincuenta y cinco años después es una empresa familiar "
        "en tercera generación: en 2026 facturó 240 millones de euros con 1.150 empleados y un margen EBITDA del 12,6 %, y transformó 96.000 "
        "toneladas de plástico. Desde 2021 la dirige Elena Barrachina, nieta del fundador, ingeniera química que pasó nueve años en una "
        "multinacional de gran consumo antes de volver a la empresa familiar.</p>",
        "<p>La empresa tiene tres líneas de negocio (Anexo 1). Las bandejas de PET para carne, aves y pescado son la mayor, con 100 millones de "
        "euros de ventas; los tarros de polipropileno (PP) para yogures, postres y queso fresco aportan 80 millones, y las botellas de "
        "polietileno de alta densidad (HDPE) para champús, geles y detergentes, 60 millones. Sus clientes son grandes marcas de alimentación "
        "y de cuidado personal y los fabricantes de la marca propia de los supermercados. Los cinco mayores suman el 58 % de las ventas, los "
        "contratos duran de uno a tres años y los precios se revisan cada trimestre según el precio de la resina, que supone alrededor del "
        "60 % del coste de las ventas.</p>",
        "<p>La ventaja de Ondaval siempre se ha apoyado en tres cosas. La primera son las <b>paredes finas</b>: sus moldes se diseñan en su propio "
        "taller de utillaje de Épila y sus envases usan alrededor de un 12 % menos de plástico que los del competidor medio con la misma "
        "resistencia. La segunda es la <b>proximidad</b>: todas las plantas están a menos de 150 km de las fábricas de sus principales clientes, "
        "las muestras están listas en 48 horas y las entregas llegan justo a tiempo. La tercera son las <b>relaciones</b>: gestores de cuenta "
        "que tratan con los mismos compradores desde hace años. Ondaval no vende al consumidor y su nombre no aparece en ningún lineal. Entre "
        "2010 y 2022 este modelo dio márgenes por encima de la media del sector, en torno al 11 %, y pagó dos adquisiciones: la planta de "
        "Leiria, en Portugal, en 2014, y la de Montauban, en Francia, en 2019.</p>",
        "<p>El consejo de administración tiene cinco miembros, todos de la familia: Elena; su padre, Tomás Barrachina, que lo preside; un tío y "
        "dos primos. No hay consejeros independientes y cada año se reparte como dividendo el 40 % del beneficio neto. «Aquí decidimos "
        "alrededor de la mesa de la cocina», suele decir Tomás.</p>",
        "<h4>2. El plástico, en el punto de mira</h4>",
        "<p>Hasta 2020 el debate sobre el plástico ocurría en otros sectores. En cinco años llegó a Ondaval por todos los frentes a la vez.</p>",
        "<p><b>Regulación.</b> Desde enero de 2023 España grava los envases de plástico no reutilizables con 0,45 euros por kilo de plástico no "
        "reciclado. Ondaval repercute el impuesto a sus clientes españoles, que se llevan 40.000 de sus 96.000 toneladas, y en 2026 la factura "
        "ascendió a 15,5 millones de euros; los compradores negocian ya el impuesto con la misma dureza que el precio. El nuevo reglamento "
        "europeo de envases obliga a que todos los envases sean reciclables en 2030 y fija un contenido reciclado mínimo para los envases de "
        "plástico a partir de ese año. La alimentación añade un obstáculo más: solo puede estar en contacto con alimentos el plástico "
        "reciclado en procesos de descontaminación autorizados por las autoridades de seguridad alimentaria. En la práctica eso significa PET "
        "reciclado (rPET); apenas existe PP o HDPE reciclado apto para uso alimentario.</p>",
        "<p><b>Clientes.</b> Los tres mayores clientes se han comprometido públicamente a llegar a un 30 % de contenido reciclado en sus envases "
        "en 2028 y a reducir a la mitad la huella de sus envases en 2030. Piden a cada proveedor la huella de carbono de cada producto y le "
        "envían un cuestionario anual de sostenibilidad que puntúa una agencia de calificación: Ondaval obtuvo 41 sobre 100 en 2026, por "
        "debajo de dos de sus rivales. En 2025 un cliente cárnico trasladó el 9 % de su volumen de bandejas a un fabricante de bandejas de "
        "cartón. «No es el precio, es la historia en el lineal», le dijo su comprador a la directora comercial de Ondaval.</p>",
        "<p><b>Proveedores.</b> El rPET apto para alimentos escasea. Los fabricantes de botellas, obligados a incorporar contenido reciclado en "
        "las botellas de bebidas, han cerrado la mayoría de los contratos a largo plazo, y las bandejas usadas son difíciles de recoger y "
        "clasificar. El rPET cuesta unos 1.700 euros por tonelada, frente a 1.300 el PET virgen: una prima de 400 euros. Ondaval lo compra en "
        "el mercado al contado a cuatro recicladores; en 2025 dos de ellos dejaron de servir durante meses.</p>",
        "<p><b>Bancos y fondo.</b> El préstamo sindicado de 80 millones de euros vence en julio de 2027. Los bancos ofrecen convertirlo en un "
        "préstamo vinculado a la sostenibilidad: el diferencial baja 0,15 puntos porcentuales si en 2029 el contenido reciclado llega al 25 % y "
        "las emisiones de alcance 1 y 2 bajan a 30.000 toneladas de CO2e, y sube 0,10 puntos si no se cumple. Al mismo tiempo, la familia "
        "negocia con Brezo Impact Partners, un fondo especializado en industria sostenible, una ampliación de capital de 50 millones de euros "
        "por el 30 % de la empresa. Sus condiciones: una comisión ESG en el consejo presidida por un independiente, un análisis de doble "
        "materialidad, una retribución de los directivos ligada a objetivos ESG y un informe verificado por un tercero. Tomás ve «a un extraño "
        "en la mesa de la cocina»; Elena ve el dinero que Ondaval necesita para invertir.</p>",
        "<p><b>Vecinos.</b> En octubre de 2026 una asociación ecologista local, Ríos Vivos, publicó fotos de granza de plástico en una acequia "
        "que desagua en el Ebro junto a la planta de Tudela. El director de la planta lo atribuyó a un vertido durante la descarga de un "
        "camión, pero la prensa local siguió la historia una semana, el Gobierno regional abrió una inspección y un cliente pidió auditar la "
        "planta.</p>",
        "<h4>3. Ondaval Circular 2030: cuatro años después</h4>",
        "<p>En 2022 el consejo aprobó «Ondaval Circular 2030», un plan redactado en tres meses por una consultora externa, con objetivos para "
        "2026 y 2030 (Anexo 2). Elena lo presentó en un acto con clientes y fue bien recibido. Cuatro años después, la mayoría de los "
        "indicadores va con retraso: el contenido reciclado llegó al 14 % frente al 20 % previsto, la electricidad renovable al 31 % frente al "
        "50 %, y los incidentes de pérdida de granza subieron de tres a cinco. En noviembre de 2026 Elena encargó una revisión interna. Sus "
        "conclusiones fueron claras.</p>",
        "<p><b>Estructura.</b> El plan tiene un único responsable, el técnico de sostenibilidad Raúl Sancho, que depende del director de "
        "calidad, no tiene presupuesto propio y no puede pedir nada a las plantas. Cada planta decide sus inversiones y el consejo habló del "
        "plan una vez al año.</p>",
        "<p><b>Sistemas e incentivos.</b> El bonus de los directores de planta depende por completo de la producción, la merma y el coste por "
        "tonelada, y a compras se le mide por el precio de la resina. Cada tonelada de rPET sube el coste por tonelada, así que comprarlo "
        "penaliza a ambos. El ERP no registra el contenido reciclado de cada producto; los datos se recogen a mano en hojas de cálculo cada "
        "trimestre.</p>",
        "<p><b>Decisiones.</b> Un contrato de compra de electricidad renovable a doce años (PPA) esperó un año sobre la mesa del consejo. «Doce "
        "años es más que cualquier contrato que hayamos firmado nunca», dijo Tomás. Al final se firmó para dos de las cinco plantas.</p>",
        "<p><b>Habilidades.</b> Nadie en la empresa sabía hacer un análisis de ciclo de vida ni cómo se aplican al material reciclado las "
        "normas de contacto con alimentos. Los cuestionarios de sostenibilidad de los clientes los respondía el equipo comercial.</p>",
        "<p><b>Huecos del plan.</b> El plan no tenía objetivo para las emisiones de alcance 3, que proceden sobre todo de producir la resina "
        "virgen que compra Ondaval, ni para la seguridad alimentaria del material reciclado, ni un presupuesto de inversión detrás de ningún "
        "objetivo.</p>",
        "<p>En 2026, por primera vez, Ondaval hizo un análisis de materialidad con 140 clientes, empleados, proveedores, bancos, ONG y vecinos "
        "(Anexo 2). La regla de la empresa es que un asunto es material si puntúa 3,5 o más en los dos ejes. Un resultado sorprendió al equipo "
        "directivo: la pérdida de granza obtuvo un 3,8 entre los grupos de interés, pero solo un 2,4 en impacto sobre el negocio.</p>",
        "<h4>4. La decisión</h4>",
        "<p>La dirección ha preparado tres opciones para responder a lo que piden clientes y reguladores en contenido reciclado. La primera es "
        "seguir comprando rPET en el mercado y pagar la prima. La segunda, una planta de reciclaje en joint venture con Recialsa, un grupo de "
        "gestión de residuos con plantas de clasificación en Aragón y Navarra: Ondaval tendría el 60 % y, desde 2029, la planta convertiría las "
        "bandejas usadas recogidas en la región en 25.000 toneladas anuales de escamas de rPET aptas para alimentos, a un coste 300 euros por "
        "tonelada inferior al precio de mercado del rPET, una vez que las autoridades aprueben su proceso. La tercera, una línea de bandejas de "
        "fibra moldeada, hechas de pasta de madera y fibra de caña de azúcar, que sustituiría 8.000 toneladas de bandejas de PET para carne "
        "desde 2028. Dos clientes cárnicos están interesados, el proveedor de los equipos ofrece una línea piloto de 4 millones de euros para "
        "1.000 toneladas antes de la inversión completa, y nadie conoce todavía el margen.</p>",
        T([
            ["Inversión", "Ninguna", "42 M€ (el 60 % de Ondaval: 25,2 M€)", "30 M€ (línea piloto: 4 M€)"],
            ["Disponible desde", "2027", "2029", "2028"],
            ["Contenido reciclado alcanzable", "22 % en 2028, como máximo", "40 % desde 2029 (25.000 t de la planta más las compras actuales)", "No aplica: sustituye 8.000 t de bandejas de PET"],
            ["Coste del material", "400 €/t por encima del PET virgen", "300 €/t por debajo del rPET de mercado", "Fibra; margen desconocido"],
            ["Qué obtienen los clientes", "Contenido reciclado, poco a poco", "Contenido reciclado y un circuito cerrado en su región", "Una bandeja sin plástico para parte de la gama"],
            ["Riesgo principal", "Suministro y precio del rPET", "Tecnología, recogida de bandejas usadas, aprobación, gobierno de la JV", "Margen sin probar; la fibra no sirve para todos los alimentos"],
        ], ["", "1. Comprar rPET en el mercado", "2. Planta de reciclaje (JV 60/40)", "3. Bandejas de fibra moldeada"]),
        "<p>El consejo se reúne el 25 de enero de 2027. El director financiero, Javier Lahoz, desconfía de la planta y prefiere la primera "
        "opción, que mantiene intacto el dividendo el año en que se renegocia el préstamo. La directora comercial, Pilar Ezquerra, quiere la "
        "línea de fibra antes de que más clientes se pasen al cartón. Tomás Barrachina y su hermano preguntan si todo esto es necesario o si "
        "Ondaval podría limitarse a cumplir la ley y repercutir el coste a los clientes, como hizo con el impuesto. Brezo Impact Partners "
        "quiere una respuesta antes del 31 de marzo. Elena Barrachina tiene que presentar una propuesta en tres partes:</p>",
        "<ol><li>Un diagnóstico de la posición competitiva de Ondaval: cómo cambian estas presiones su sector y si su ventaja sigue en pie.</li>"
        "<li>Una estrategia de sostenibilidad y una decisión de inversión: qué asuntos son materiales, qué opciones tomar, con los números que "
        "las sostienen, y cómo la sostenibilidad se convierte en un motivo para que los clientes elijan a Ondaval y no en un coste de seguir "
        "en el negocio.</li>"
        "<li>Un plan de implantación: gobierno, estructura, incentivos y los indicadores con los que el consejo, los bancos y el fondo "
        "seguirán el avance.</li></ol>",
        "<p>Elena sabe que en 2022 los objetivos eran los correctos y la ejecución no. «Un segundo plan que fracase», escribió en sus notas, "
        "«nos costará a la vez los clientes, el préstamo y el fondo».</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Ondaval en cifras, 2026: líneas de negocio y datos de referencia", html=T([
            ["Ventas (M€)", "100", "80", "60", "240"],
            ["Toneladas transformadas (miles)", "38", "30", "28", "96"],
            ["Margen EBITDA", "11,5 %", "14,0 %", "12,5 %", "12,6 %"],
            ["Crecimiento del mercado ibérico en volumen (anual, 2022–2026)", "1 %", "2 %", "4 %", "–"],
            ["Cuota de mercado de Ondaval en la península", "24 %", "14 %", "8 %", "–"],
            ["Cuota del mayor competidor", "16 %", "21 %", "20 %", "–"],
            ["Contenido reciclado", "30 %", "2 %", "5 %", "14 %"],
        ], ["", "Bandejas de PET (carne y pescado)", "Tarros de PP (lácteos y postres)", "Botellas de HDPE (cuidado personal)", "Total"], num=(1, 2, 3, 4)) +
            "<p>Bandejas alimentarias de fibra moldeada en la península: un mercado que crece un 18 % al año y cuyo líder tiene el 35 %; Ondaval "
            "no participa. Precio medio: 2.500 € por tonelada de envase. PET virgen, 1.300 € por tonelada; rPET apto para alimentos, 1.700 €. "
            "Emisiones: 2,2 t de CO2e por tonelada de resina virgen producida y 0,6 t por tonelada de resina reciclada. Alcance 1 (gas, "
            "vehículos): 12.000 t de CO2e; alcance 2 (electricidad comprada): 25.000 t; un PPA para las cinco plantas eliminaría 18.000 t del "
            "alcance 2 desde 2028 sin inversión. Impuesto español al plástico: 450 € por tonelada de plástico no reciclado sobre las 40.000 t "
            "vendidas en España. Préstamo sindicado: 80 M€. Beneficio neto 2026: 11 M€.</p>"),
        dict(title="Anexo 2. «Ondaval Circular 2030»: plan, resultados y análisis de materialidad", html=T([
            ["Ventas (M€)", "221", "250", "240", "–"],
            ["Margen EBITDA", "13,8 %", "14,0 %", "12,6 %", "–"],
            ["Contenido reciclado (% de toneladas)", "9 %", "20 %", "14 %", "35 %"],
            ["Productos diseñados para reciclar (% de referencias)", "71 %", "85 %", "78 %", "100 %"],
            ["Emisiones de alcance 1 y 2 (miles de t de CO2e)", "41", "34", "37", "20"],
            ["Electricidad renovable", "22 %", "50 %", "31 %", "100 %"],
            ["Emisiones de alcance 3 (miles de t de CO2e)", "270", "sin objetivo", "262", "sin objetivo"],
            ["Impuesto al plástico facturado en España (M€)", "16,0", "–", "15,5", "–"],
            ["Incidentes de pérdida de granza notificados", "3", "0", "5", "0"],
            ["Frecuencia de accidentes (por millón de horas trabajadas)", "14,2", "10,0", "12,8", "5,0"],
            ["Mujeres en puestos directivos", "18 %", "25 %", "21 %", "35 %"],
            ["Calificación de sostenibilidad de los clientes (0 a 100)", "35", "55", "41", "70"],
        ], ["Indicador", "2023", "Plan 2026", "Real 2026", "Objetivo 2030"], num=(1, 2, 3, 4)) +
            "<p>Análisis de materialidad 2026: 140 grupos de interés, puntuaciones medias de 1 a 5.</p>" + T([
            ["A. Contenido reciclado de los envases", "4,7", "4,6"],
            ["B. Diseño para el reciclaje", "4,5", "4,2"],
            ["C. Seguridad alimentaria del material reciclado", "4,4", "4,5"],
            ["D. Emisiones de alcance 3 (producción de resina)", "4,2", "3,6"],
            ["E. Energía y emisiones de alcance 1 y 2", "3,6", "3,9"],
            ["F. Pérdida de granza de plástico (microplásticos)", "3,8", "2,4"],
            ["G. Seguridad y salud en las plantas", "3,9", "3,2"],
            ["H. Gobierno ESG (consejo, retribución de directivos)", "3,0", "3,4"],
            ["I. Diversidad en la dirección", "2,8", "2,1"],
            ["J. Relación con las comunidades vecinas", "2,2", "1,9"],
            ["K. Consumo de agua", "1,8", "1,6"],
        ], ["Asunto", "Importancia para los grupos de interés (impacto en las personas y el planeta)", "Impacto en el negocio de Ondaval (financiero)"], num=(1, 2))),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, diciembre de 2026)", html=T([
            ["Javier Lahoz, director financiero", "Nosotros hacemos envases, no residuos. Una planta de reciclaje inmoviliza 25 millones durante "
             "cinco o seis años en un negocio que no conocemos, justo el año en que renegociamos el préstamo."],
            ["Pilar Ezquerra, directora comercial", "Mi mayor cliente ya ha pasado el 9 % de sus bandejas al cartón. Si le ofrecemos una bandeja de "
             "fibra, se queda con nosotros; si no, se irá el siguiente 9 %."],
            ["Raúl Sancho, técnico de sostenibilidad", "Envío los cuestionarios y recojo los datos en hojas de cálculo, pero nadie es dueño de los "
             "objetivos. Soy la única persona que se dedica a esto, y dependo de calidad."],
            ["Director de la planta de Tudela", "Mi bonus depende de toneladas, merma y coste por tonelada. Cada tonelada de rPET me empeora el "
             "coste, y contener la granza cuesta un dinero que no está en mi presupuesto."],
            ["Tomás Barrachina, presidente", "Llevamos cincuenta y cinco años cumpliendo todas las leyes. ¿Por qué vamos a hacer más de lo que "
             "pide la ley y sentar a un fondo a nuestra mesa para que nos vigile?"],
            ["Socio de Brezo Impact Partners", "No invertimos en empresas que cumplen. Invertimos en las que van a ganar la transición, y "
             "necesitamos ver objetivos con responsables y dinero detrás."],
            ["Consejero delegado de Recialsa", "Nosotros recogemos las bandejas pero no tenemos cliente; Ondaval tiene el cliente pero no el "
             "material. Juntos cerramos el círculo."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y VRIO",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Ondaval, en el año 2027: <b>1.1</b> Para evaluar la situación "
                  "competitiva del sector de envases rígidos de plástico en la península, identifica el modelo más adecuado de los vistos en el "
                  "curso, explícalo y aplícalo, concluyendo cómo cambian el atractivo del sector las presiones que describe el caso (40%). "
                  "<b>1.2</b> Identifica la estrategia competitiva que ha seguido Ondaval y apóyala con evidencias del caso (25%). <b>1.3</b> "
                  "Valora con el modelo VRIO si las fuentes de la ventaja de Ondaval le siguen dando una ventaja competitiva sostenible (35%).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 40/25/35: las cinco fuerzas de Porter con una conclusión sobre el atractivo; la "
                    "estrategia genérica con evidencias; una tabla VRIO de los recursos que sostienen la ventaja y la conclusión.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican la rentabilidad a largo plazo que permite "
                    "un sector: rivalidad, amenaza de entrada, amenaza de sustitutivos y poder de negociación de clientes y de proveedores. El "
                    "sector aquí es el de <b>envases rígidos de plástico para alimentación y cuidado personal en la península</b>.</p>" + WORK(
                        STEP("Peso de los mayores clientes", "Parte de las ventas en los cinco mayores (apartado 1).",
                             calc=["Cinco mayores: 240 × 58% = 139,2 M€"]),
                        STEP("Las ventas suben, el beneficio no", "EBITDA a partir de ventas y margen (Anexo 2).",
                             calc=["Crecimiento de ventas: 240 / 221 − 1 = 8,6%",
                                   "EBITDA 2023: 221 × 13,8% = 30,5 M€",
                                   "EBITDA 2026: 240 × 12,6% = 30,2 M€"],
                             r="Las ventas crecieron un 8,6%, pero el EBITDA bajó algo: el sector está estrujando a Ondaval.")) +
                    "<ul><li><b>Clientes: poder alto y creciente.</b> Cinco clientes compran 139 M€; los precios se revisan cada trimestre; "
                    "los clientes negocian el impuesto, exigen un 30% de reciclado en 2028 y puntúan a los proveedores (Ondaval, 41 sobre 100).</li>"
                    "<li><b>Proveedores: poder creciente.</b> La resina virgen viene de pocos grupos petroquímicos; el rPET alimentario escasea, "
                    "cuesta 400 € más por tonelada y sus contratos los tienen los fabricantes de botellas; dos recicladores fallaron en 2025.</li>"
                    "<li><b>Sustitutivos: amenaza en rápido aumento.</b> Bandejas de cartón y de fibra moldeada, un mercado que crece un 18% al "
                    "año; un cliente ya ha trasladado el 9% de sus bandejas.</li>"
                    "<li><b>Rivalidad: media a alta.</b> Mercados maduros que crecen entre el 1% y el 4%; competencia en precio por tonelada y "
                    "ahora también en contenido reciclado y calificaciones, donde dos rivales puntúan por encima de Ondaval.</li>"
                    "<li><b>Amenaza de entrada: baja a media.</b> Moldes, certificación alimentaria y proximidad protegen a los que ya están; los "
                    "verdaderos entrantes llegan desde la fibra y el cartón.</li></ul>"
                    + reco("Conclusión: un sector maduro que se vuelve <b>menos atractivo</b>, estrujado por clientes poderosos, insumos más "
                           "escasos y sustitutivos. Solo sigue siendo atractivo para quien asegure material reciclado y ofrezca menos huella.") +
                    "<h4>1.2 Estrategia competitiva: liderazgo en costes con servicio</h4><p>En términos de Porter, Ondaval sigue un "
                    "<b>liderazgo en costes</b> con ámbito amplio, matizado por el servicio; en el reloj de Bowman se sitúa en la ruta "
                    "<b>híbrida</b> (precio bajo con un beneficio añadido). Evidencias:</p><ul>"
                    "<li><b>Coste</b>: las paredes finas usan un 12% menos de plástico, y la resina es el 60% del coste de las ventas.</li>"
                    "<li><b>Venta por precio</b>: precios trimestrales indexados a la resina; ninguna marca ante el consumidor.</li>"
                    "<li><b>El servicio como beneficio añadido</b>: plantas a menos de 150 km, muestras en 48 horas, entregas justo a tiempo.</li></ul>"
                    + reco("El nuevo motivo para elegir proveedor, contenido reciclado y poca huella, es justo donde Ondaval va por detrás.") +
                    "<h4>1.3 VRIO: ¿sigue siendo sostenible la ventaja?</h4>" + T([
                        ["Moldes de pared fina de su propio taller", "Sí", "Sí", "En parte (años de saber hacer)", "Sí", "Sostenible, si se presenta como menos plástico"],
                        ["Plantas cerca de los clientes", "Sí", "En parte", "No (los rivales pueden construirlas)", "Sí", "Temporal"],
                        ["Relaciones largas con los cinco mayores", "Sí", "En parte", "En parte", "En parte", "Temporal: un cliente ya se va"],
                        ["Material reciclado alimentario asegurado", "Sí", "Sí", "No lo tiene", "No", "Desventaja"],
                        ["Datos ESG, ACV y gobierno", "Sí", "No", "No lo tiene", "No", "Desventaja"],
                    ], ["Recurso", "V", "R", "I", "O", "Resultado"]) +
                    reco("La ventaja era sostenible en costes; el valor se ha desplazado al contenido reciclado y a la huella, donde Ondaval no "
                         "tiene recursos. Las paredes finas siguen contando, porque reducir plástico es el primer escalón de la jerarquía de "
                         "residuos, pero la ventaja solo durará si Ondaval construye los recursos que le faltan.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL y DAFO",
             stem="Teniendo en cuenta el entorno en el que opera Ondaval: <b>2.1</b> Aplica el modelo PESTEL para analizar el entorno de Ondaval "
                  "en 2027, indicando para cada factor si es una oportunidad o una amenaza para la empresa (50%). <b>2.2</b> Elabora un "
                  "diagnóstico DAFO de Ondaval en el momento actual y extrae la principal implicación estratégica (50%).",
             answer="<h4>Estructura</h4><p>Una tabla PESTEL con evidencias y el signo de cada factor, un cálculo sobre el impuesto al plástico y "
                    "después un DAFO cuyas oportunidades y amenazas salen del PESTEL y cuyas fortalezas y debilidades son internas.</p>"
                    "<h4>2.1 PESTEL en 2027</h4>" + WORK(
                        STEP("Coste del impuesto español al plástico", "Toneladas vendidas en España, parte no reciclada e impuesto por tonelada (Anexo 1).",
                             f="impuesto = toneladas en España × (1 − parte reciclada) × 450 €",
                             calc=["Impuesto 2026: 40.000 × 86% × 450 = 15.480.000 €",
                                   "Por punto de reciclado: 40.000 × 1% × 450 = 180.000 €"],
                             r="15,5 M€ al año; cada punto de contenido reciclado ahorra 180.000 € a los clientes.")) + T([
                        ["Político", "Ofensiva europea contra los residuos de plástico; reglamento de envases con reciclabilidad y contenido reciclado desde 2030", "Amenaza para los rezagados, oportunidad para el primero"],
                        ["Económico", "Impuesto de 15,5 M€; rPET 400 €/t más caro; bancos y fondos ponen precio al ESG (diferencial, 50 M€ de Brezo)", "Amenaza, con el acceso al capital como oportunidad"],
                        ["Social", "Rechazo del consumidor al plástico; los tres mayores clientes prometen un 30% de reciclado; el 9% de las bandejas de un cliente, al cartón", "Amenaza"],
                        ["Tecnológico", "Maduran el reciclaje alimentario de bandejas y la fibra moldeada; el diseño de pared fina ahorra material", "Oportunidad"],
                        ["Ecológico", "Huella dominada por la resina (alcance 3); microplásticos y granza en los ríos", "Amenaza"],
                        ["Legal", "Ley del impuesto, normas de contacto alimentario para el plástico reciclado, información ESG y doble materialidad que exige el fondo", "Amenaza, con costes de cumplimiento"],
                    ], ["Factor", "Evidencia del caso", "Para Ondaval"]) +
                    reco("Hoy la mayoría de los factores son amenazas, pero los legales y sociales crean también un mercado para quien "
                         "ofrezca primero envases reciclados, reciclables y con poco carbono.") +
                    "<h4>2.2 DAFO actual</h4>" + T([
                        ["<b>Fortalezas</b>: líder en bandejas de PET (24%); paredes finas, un 12% menos de plástico; taller de utillaje propio; "
                         "plantas a menos de 150 km de los clientes; relaciones largas; EBITDA de 30 M€.",
                         "<b>Debilidades</b>: contenido reciclado del 14% frente al 20% previsto; sin rPET asegurado; calificación de 41 sobre 100; "
                         "un técnico de sostenibilidad sin poder; bonus solo por producción; consejo familiar sin independientes; cinco "
                         "incidentes de granza."],
                        ["<b>Oportunidades</b>: compromisos del 30% de los clientes; ahorro fiscal de 180.000 € por punto; reciclaje de bandejas "
                         "en JV con Recialsa; bandejas de fibra (+18% al año); préstamo vinculado a la sostenibilidad; 50 M€ de un fondo de impacto.",
                         "<b>Amenazas</b>: sustitución por cartón y fibra; rPET escaso y caro; normas de 2030; clientes concentrados (58%); rivales "
                         "mejor calificados; vigilancia de la ONG e inspección en Tudela."],
                    ], ["Favorable", "Desfavorable"]) +
                    reco("Implicación: usar las fortalezas (saber hacer en costes, acceso al cliente) para aprovechar la oportunidad del "
                         "contenido reciclado antes de que las debilidades de suministro y de gobierno conviertan la amenaza de sustitución en "
                         "volumen perdido.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Matriz BCG, ciclo de vida de la industria y Ansoff",
             stem="Considerando las líneas de negocio de Ondaval (Anexo 1): <b>3.1</b> Explica la matriz BCG de crecimiento y cuota y sitúa en "
                  "ella las tres líneas de negocio de Ondaval y la línea propuesta de bandejas de fibra moldeada, con los cálculos que justifican "
                  "cada posición (40%). <b>3.2</b> Identifica la etapa del ciclo de vida de la industria en que están los envases rígidos de "
                  "plástico y las bandejas de fibra moldeada, y qué implica para cada uno (25%). <b>3.3</b> Con la matriz de Ansoff, clasifica las "
                  "opciones de crecimiento de Ondaval y recomienda cuáles priorizar (35%).",
             answer="<h4>Estructura</h4><p>La matriz en breve, los números de cada línea y una tabla de ubicación; las etapas del ciclo de vida; "
                    "después las cuatro opciones de Ansoff aplicadas a Ondaval con una recomendación.</p>"
                    "<h4>3.1 La matriz BCG</h4><p>Una herramienta de cartera para decidir dónde pone su dinero una empresa. Eje vertical: "
                    "<b>crecimiento del mercado</b>, con un corte en torno al 10%. Eje horizontal: <b>cuota de mercado relativa</b>, la cuota propia "
                    "dividida por la del mayor competidor, con el corte en 1. Las Estrellas (alto, alto) necesitan caja para mantenerse; las Vacas "
                    "lecheras (crecimiento bajo, cuota alta) la generan; los Dilemas (crecimiento alto, cuota baja) necesitan caja y una decisión; "
                    "los Perros (bajo, bajo) se mantienen o se desinvierten.</p>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Ondaval dividida por la del mayor competidor (Anexo 1).",
                             calc=["Bandejas de PET: 24 / 16 = 1,5", "Tarros de PP: 14 / 21 = 0,67", "Botellas de HDPE: 8 / 20 = 0,4",
                                   "Bandejas de fibra: 0 / 35 = 0"]),
                        STEP("EBITDA por línea", "Ventas por margen, para ver de dónde sale la caja.",
                             calc=["Bandejas de PET: 100 × 11,5% = 11,5 M€", "Tarros de PP: 80 × 14% = 11,2 M€",
                                   "Botellas de HDPE: 60 × 12,5% = 7,5 M€",
                                   "Total: 11,5 + 11,2 + 7,5 = 30,2 M€",
                                   "Bandejas y tarros: (11,5 + 11,2) / 30,2 = 75%"],
                             r="Bandejas y tarros generan tres cuartas partes de la caja.")) + T([
                        ["Bandejas de PET", "1%", "1,5", "Vaca lechera", "Generar caja; defenderse de la fibra; subir el reciclado"],
                        ["Tarros de PP", "2%", "0,67", "Perro sobre el papel, pero con un 14% de margen", "Mantener y cosechar; diseño para el reciclaje"],
                        ["Botellas de HDPE", "4%", "0,4", "Perro", "Revisar; menos expuesta a las normas alimentarias, mantener mientras sea rentable"],
                        ["Bandejas de fibra moldeada", "18%", "0", "Dilema", "Invertir de forma selectiva, primero con un piloto"],
                    ], ["Línea", "Crecimiento del mercado", "Cuota relativa", "Cuadrante", "Papel"], num=(1, 2)) +
                    reco("La Vaca lechera financia la transición. Leer los tarros de PP como un Perro muestra el límite de la matriz: ignora la "
                         "rentabilidad.") +
                    "<h4>3.2 Ciclo de vida de la industria</h4><ul>"
                    "<li><b>Envases rígidos de plástico: madurez</b>, con algunos formatos camino del declive: crecimiento del 1% al 4%, "
                    "competencia en precio, concentración (Ondaval compró dos plantas), normas que expulsan algunos formatos de un solo uso. "
                    "Implicación: eficiencia, generación de caja y reposicionamiento en contenido reciclado.</li>"
                    "<li><b>Bandejas de fibra moldeada: crecimiento</b>: un 18% al año, un líder con el 35%, una tecnología que aún mejora. "
                    "Implicación: entrar pronto o no entrar, aceptando invertir antes de ganar.</li></ul>"
                    "<h4>3.3 Las opciones de crecimiento de Ansoff</h4>" + T([
                        ["Penetración de mercado (productos actuales, mercados actuales)", "Ganar volumen en los clientes actuales con bandejas y tarros de alto contenido reciclado"],
                        ["Desarrollo de producto (productos nuevos, mercados actuales)", "Bandejas de fibra y tarros de PP monomaterial reciclables para los mismos clientes"],
                        ["Desarrollo de mercado (productos actuales, mercados nuevos)", "Más clientes en Francia y Portugal desde las plantas de Leiria y Montauban"],
                        ["Diversificación (productos nuevos, mercados nuevos)", "Ninguna clara; la JV de reciclaje es integración vertical hacia atrás, no diversificación"],
                    ], ["Opción", "Para Ondaval"]) +
                    reco("Priorizar la <b>penetración con contenido reciclado</b> (defiende el 58% de las ventas en los cinco mayores) y el "
                         "<b>desarrollo de producto</b> en fibra mediante un piloto; el desarrollo de mercado puede esperar a que se resuelva el "
                         "problema del material.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Grupos de interés, doble materialidad y ESG",
             stem="Basándote en la realidad actual de las empresas y de sus grupos de interés: <b>4.1</b> Identifica los principales grupos de "
                  "interés de Ondaval, sitúalos en un mapa de poder e interés y explica qué exige cada uno (30%). <b>4.2</b> Construye la matriz de "
                  "materialidad con el Anexo 2, explica la doble materialidad y concluye qué asuntos deberían ser materiales para Ondaval (40%). "
                  "<b>4.3</b> ¿Es el ESG un coste de cumplimiento o una fuente de ventaja competitiva para Ondaval? Responde a la pregunta del "
                  "presidente con argumentos y cifras del caso (30%).",
             answer="<h4>Estructura</h4><p>Una tabla de grupos de interés con poder, interés y exigencias; la matriz con sus cuadrantes y el "
                    "argumento de la doble materialidad; después una respuesta directa, con números, a «¿por qué no limitarse a cumplir?».</p>"
                    "<h4>4.1 Mapa de grupos de interés</h4>" + T([
                        ["Grandes clientes (58% de las ventas)", "Alto", "Alto", "30% de reciclado en 2028, huella por producto, buena calificación: gestionar de cerca"],
                        ["Bancos (préstamo de 80 M€)", "Alto", "Medio", "25% de reciclado y alcance 1 y 2 de 30.000 t en 2029: gestionar de cerca"],
                        ["Brezo Impact Partners", "Alto", "Alto", "Comisión ESG, doble materialidad, retribución ESG, informe verificado: gestionar de cerca"],
                        ["Accionistas familiares", "Alto", "Medio", "Control y dividendo: mantener satisfechos y convencidos"],
                        ["Reguladores y Gobierno regional", "Alto", "Medio", "Cumplimiento, inspección de la granza: mantener satisfechos"],
                        ["Empleados y directores de planta", "Medio", "Alto", "Seguridad (12,8 accidentes) y bonus justos: mantener informados e implicados"],
                        ["ONG y vecinos (Ríos Vivos)", "Bajo, creciente con la prensa", "Alto", "Cero pérdidas de granza, transparencia: mantener informados"],
                        ["Proveedores de rPET y Recialsa", "Medio", "Medio", "Volúmenes a largo plazo y alianza"],
                    ], ["Grupo de interés", "Poder", "Interés", "Qué exige y cómo gestionarlo"]) +
                    "<h4>4.2 Matriz de materialidad y doble materialidad</h4>" + WORK(
                        STEP("Peso del alcance 3 en la huella", "Emisiones de alcance 1, 2 y 3 en miles de t de CO2e (Anexos 1 y 2).",
                             calc=["Huella: 12 + 25 + 262 = 299", "Peso del alcance 3: 262 / 299 = 87,6%"],
                             r="El alcance 3 es el 87,6% de la huella, y el plan no tenía objetivo para él.")) +
                    "<ul><li><b>Materiales en los dos ejes (3,5 o más)</b>: A contenido reciclado (4,7; 4,6), C seguridad alimentaria (4,4; 4,5), "
                    "B diseño para el reciclaje (4,5; 4,2), D alcance 3 (4,2; 3,6), E energía y alcance 1 y 2 (3,6; 3,9).</li>"
                    "<li><b>Altos solo para los grupos de interés</b>: F pérdida de granza (3,8; 2,4) y G seguridad y salud (3,9; 3,2).</li>"
                    "<li><b>Por debajo de los dos umbrales</b>: H gobierno (3,0; 3,4), I diversidad, J comunidades, K agua.</li></ul>"
                    "<p><b>Doble materialidad</b>: un asunto es material si importa por el impacto de la empresa en las personas y el planeta "
                    "(de dentro afuera) <b>o</b> por su efecto en el valor financiero de la empresa (de fuera adentro). La regla de Ondaval de "
                    "«los dos ejes» es demasiado estrecha: la granza queda fuera con un 2,4 en el eje de negocio, pero los incidentes subieron de "
                    "3 a 5, una ONG, la prensa y un inspector están encima, y estos asuntos suelen acabar en normas, multas y auditorías de "
                    "clientes.</p>"
                    + reco("Lista material: A, B, C, D y E, más F y G por doble materialidad. Tres de ellos no tenían objetivo en 2022: alcance "
                           "3, seguridad alimentaria del material reciclado y pérdida de granza.") +
                    "<h4>4.3 ¿Coste de cumplimiento o ventaja?</h4>" + WORK(
                        STEP("Lo que hay en juego en dinero", "Cifras del caso.",
                             calc=["Impuesto ahorrado por punto: 40.000 × 1% × 450 = 180.000 €",
                                   "Diferencial: 0,15% × 80.000.000 = 120.000 €",
                                   "Ventas en los cinco mayores: 240 × 58% = 139,2 M€"])) +
                    "<ul><li><b>Cumplir no basta</b>: los clientes quieren un 30% en 2028, antes que la ley; el rPET escasea, así que quien llegue "
                    "tarde pagará más o no lo conseguirá; un cliente ya ha trasladado el 9% de sus bandejas.</li>"
                    "<li><b>El ESG puede ser una ventaja</b> si cambia lo que compran los clientes: cada punto de reciclado les ahorra 180.000 € "
                    "de impuesto; un circuito cerrado en su región es una historia para su lineal; una mejor calificación mantiene a Ondaval en "
                    "la lista corta.</li>"
                    "<li><b>La financiación lo sigue</b>: el diferencial es poco (120.000 €), pero los 50 M€ del fondo no.</li></ul>"
                    + reco("Respuesta al presidente: limitarse a cumplir no protege 139 M€ de ventas; el ESG es una ventaja cuando se integra "
                           "en el producto, el coste y el suministro, no cuando se cuenta aparte.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Alcances de emisiones, economía circular y descarbonización",
             stem="Considerando los compromisos de sostenibilidad que piden los clientes y los bancos de Ondaval: <b>5.1</b> Explica los tres "
                  "alcances de emisiones y calcula el peso de cada uno en la huella de carbono de Ondaval en 2026 (25%). <b>5.2</b> Calcula cuánto "
                  "bajarían las emisiones de alcance 3 y el impuesto español al plástico si el contenido reciclado subiera del 14% al objetivo de "
                  "2030, el 35%, y si el ahorro fiscal paga la compra de ese rPET en el mercado (40%). <b>5.3</b> Propón un plan de economía "
                  "circular y descarbonización para Ondaval con al menos cinco palancas, ordenadas por la jerarquía de residuos y por alcance de "
                  "emisiones (35%).",
             answer="<h4>Estructura</h4><p>Definiciones y reparto de la huella; los tres cálculos y la conclusión; después una tabla de "
                    "palancas.</p>"
                    "<h4>5.1 Los tres alcances</h4><ul>"
                    "<li><b>Alcance 1</b>: emisiones directas de fuentes propiedad de la empresa (quemadores de gas, vehículos).</li>"
                    "<li><b>Alcance 2</b>: emisiones de la electricidad y el calor que compra.</li>"
                    "<li><b>Alcance 3</b>: el resto de emisiones de su cadena de valor, aguas arriba (resina, transporte) y aguas abajo (uso y fin "
                    "de vida).</li></ul>" + WORK(
                        STEP("Huella por alcance", "Miles de t de CO2e, 2026 (Anexos 1 y 2).",
                             calc=["Huella: 12 + 25 + 262 = 299",
                                   "Alcance 1: 12 / 299 = 4,0%",
                                   "Alcance 2: 25 / 299 = 8,4%",
                                   "Alcance 3: 262 / 299 = 87,6%"],
                             r="El problema climático es la resina, no las plantas.")) +
                    "<h4>5.2 Efecto de un 35% de contenido reciclado</h4>" + WORK(
                        STEP("Toneladas recicladas adicionales", "Volumen por el cambio en la parte reciclada.",
                             calc=["Toneladas extra: 96.000 × (35% − 14%) = 20.160 t"]),
                        STEP("Alcance 3 evitado", "Cada tonelada que cambia ahorra la diferencia entre resina virgen y reciclada.",
                             calc=["Ahorro por tonelada: 2,2 − 0,6 = 1,6 t",
                                   "Alcance 3 evitado: 20.160 × 1,6 = 32.256 t",
                                   "Parte del alcance 3: 32.256 / 262.000 = 12,3%"]),
                        STEP("Impuesto que ahorran los clientes españoles", "Impuesto sobre la parte no reciclada de 40.000 t.",
                             calc=["Impuesto al 35%: 40.000 × 65% × 450 = 11.700.000 €",
                                   "Impuesto al 14%: 40.000 × 86% × 450 = 15.480.000 €",
                                   "Ahorro: 15,48 − 11,7 = 3,78 M€ al año"]),
                        STEP("Prima pagada por el rPET", "Toneladas recicladas adicionales a 400 € por encima del virgen.",
                             calc=["Prima: 20.160 × 400 = 8.064.000 €",
                                   "Cubierto por el impuesto: 3,78 / 8,064 = 47%"],
                             r="El ahorro fiscal cubre menos de la mitad de la prima.")) +
                    reco("Un 35% de reciclado elimina unas 32.000 t de alcance 3, casi tanto como todo el alcance 1 y 2 (37.000 t), pero "
                         "comprado en el mercado cuesta 8,1 M€ frente a 3,8 M€ de impuesto ahorrado, porque el impuesto solo se aplica a las "
                         "40.000 t vendidas en España. El contenido reciclado necesita material más barato, que es el argumento de la opción 2.") +
                    "<h4>5.3 Palancas de economía circular y descarbonización</h4>" + T([
                        ["Reducir: extender la pared fina a todas las líneas", "Jerarquía de residuos 1; alcance 3", "Menos resina por envase, menos impuesto"],
                        ["Reutilizar: cajas retornables para el transporte a clientes industriales", "Jerarquía de residuos 2", "Menos envase secundario"],
                        ["Diseñar para reciclar: envases monomaterial, del 78% al 100%", "Jerarquía de residuos 3", "Cumple la norma de 2030; los envases pueden volver"],
                        ["Reciclar en circuito cerrado: bandejas recogidas en la región convertidas en escamas alimentarias (JV)", "Jerarquía de residuos 3; alcance 3", "40% de reciclado desde 2029"],
                        ["PPA para las cinco plantas", "Alcance 2", "−18.000 t desde 2028 sin inversión"],
                        ["Electrificar el calor, sustituir extrusoras antiguas", "Alcance 1", "Parte de las 12.000 t"],
                        ["Cero pérdidas de granza: contención auditada en todas las plantas", "Contaminación", "De 5 incidentes a 0"],
                        ["Análisis de ciclo de vida de cada producto", "Todos los alcances", "La huella que piden los clientes"],
                    ], ["Palanca", "Dónde actúa", "Efecto"]) +
                    reco("El contenido reciclado es la mayor palanca para la circularidad y para el carbono; el PPA es la victoria más rápida "
                         "para el objetivo de alcance 1 y 2 de los bancos.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Integración vertical: comprar, integrar o sustituir",
             stem="Teniendo en cuenta las tres opciones que la dirección ha llevado al consejo: <b>6.1</b> Explica el modelo de integración "
                  "vertical y la lógica de costes de transacción que hay detrás, y analiza si la opción 2 encaja en él (30%). <b>6.2</b> Compara "
                  "las tres opciones con números (coste o ahorro anual, inversión, plazo de recuperación, contenido reciclado alcanzado, "
                  "emisiones evitadas) y sus riesgos, y haz una recomendación (45%). <b>6.3</b> Explica cómo podría usarse el enfoque lean startup "
                  "para decidir sobre la línea de bandejas de fibra moldeada (25%).",
             answer="<h4>Estructura</h4><p>El modelo y su lógica aplicados al rPET; un bloque de números por opción y una recomendación; "
                    "después crear, medir y aprender para la línea de fibra.</p>"
                    "<h4>6.1 Integración vertical y opción 2</h4><p>La integración vertical consiste en asumir etapas sucesivas del sistema de "
                    "valor: <b>hacia atrás</b>, hacia los insumos, o <b>hacia delante</b>, hacia el cliente; de forma completa, parcial (hacer una "
                    "parte y comprar el resto) o mediante <b>cuasi integración</b> (contratos largos, alianzas, joint ventures). La lógica de "
                    "costes de transacción: integrar cuando usar el mercado cuesta más que hacer la actividad dentro, lo que ocurre cuando el "
                    "insumo es <b>específico</b>, el suministro es <b>incierto</b> y las compras son <b>frecuentes</b>.</p><ul>"
                    "<li><b>Específico</b>: el rPET alimentario exige un proceso de descontaminación aprobado.</li>"
                    "<li><b>Incierto</b>: los contratos los tienen los fabricantes de botellas; dos recicladores fallaron en 2025.</li>"
                    "<li><b>Frecuente y crítico</b>: la resina es el 60% del coste y se compra cada semana.</li></ul>"
                    + reco("La opción 2 es una <b>integración vertical parcial hacia atrás</b> mediante una joint venture: Ondaval comparte "
                           "inversión y riesgo y gana el saber hacer de Recialsa en la recogida, que no tiene.") +
                    "<h4>6.2 Las opciones en números</h4>" + WORK(
                        STEP("Opción 1: comprar en el mercado", "Del 14% al 22% de reciclado con una prima de 400 €; baja el impuesto español.",
                             calc=["Toneladas extra: 96.000 × (22% − 14%) = 7.680 t",
                                   "Coste extra: 7.680 × 400 = 3.072.000 €",
                                   "Impuesto ahorrado: 40.000 × 8% × 450 = 1.440.000 €",
                                   "Coste neto: 3,07 − 1,44 = 1,63 M€ al año",
                                   "Alcance 3 evitado: 7.680 × 1,6 = 12.288 t"]),
                        STEP("Opción 2: planta de reciclaje", "25.000 t a 300 € por debajo del mercado; Ondaval tiene el 60% e invierte 25,2 M€.",
                             calc=["Ahorro de la JV: 25.000 × 300 = 7.500.000 €",
                                   "Parte de Ondaval: 7,5 × 60% = 4,5 M€ al año",
                                   "Plazo de recuperación: 25,2 / 4,5 = 5,6 años",
                                   "Reciclado: (13.440 + 25.000) / 96.000 = 40%",
                                   "Alcance 3 evitado: 25.000 × 1,6 = 40.000 t"]),
                        STEP("Opción 3: bandejas de fibra", "Peso en el negocio y dinero en riesgo en un piloto.",
                             calc=["Parte del volumen: 8.000 / 96.000 = 8,3%",
                                   "Parte de las bandejas de PET: 8.000 / 38.000 = 21%",
                                   "Piloto frente a línea completa: 4 / 30 = 13%"])) + T([
                        ["Efecto anual", "1,6 M€ de coste neto", "4,5 M€ de ahorro para Ondaval", "Margen desconocido"],
                        ["Inversión", "Ninguna", "25,2 M€, recuperación en 5,6 años", "30 M€ (4 M€ el piloto)"],
                        ["Contenido reciclado", "22% en 2028", "40% desde 2029", "Saca del plástico el 8,3% del volumen"],
                        ["Alcance 3 evitado", "12.288 t", "40.000 t", "Aún sin medir"],
                        ["Riesgo principal", "Suministro y precio", "Tecnología, recogida, aprobación, gobierno de la JV", "Margen; la fibra no sirve para todos los alimentos"],
                    ], ["", "1. Comprar", "2. Planta en JV", "3. Fibra"]) +
                    reco("La opción 1 ya, como puente hasta el 22% en 2028; la opción 2 para el 40% desde 2029 (cumple el 25% del banco y el "
                         "objetivo del 35% en 2030); y la opción 3 solo como piloto de 4 M€ con un cliente. Son complementarias, no rivales.") +
                    "<h4>6.3 Lean startup para la línea de fibra</h4><ol>"
                    "<li><b>Hipótesis</b>: los clientes cárnicos pagarán una prima por una bandeja sin plástico; la fibra aguanta la carne con "
                    "líquidos durante la vida útil exigida; el margen llega al 12,6% del grupo.</li>"
                    "<li><b>Producto mínimo viable</b>: la línea piloto de 4 M€ para 1.000 t, con los dos clientes interesados.</li>"
                    "<li><b>Medir</b>: precio conseguido, merma, devoluciones y reclamaciones, coste por tonelada, pedidos repetidos.</li>"
                    "<li><b>Aprender y decidir</b> a finales de 2027: perseverar con la línea de 30 M€, pivotar (otro alimento, otro cliente) o "
                    "parar, habiendo arriesgado el 13% del dinero.</li></ol>"
                    + reco("El lean startup convierte una apuesta de 30 M€ con margen desconocido en un experimento de 4 M€ con fecha límite.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="7S y sistemas de control: por qué el plan se quedó corto",
             stem="«Ondaval Circular 2030» fijó los objetivos correctos pero no los alcanzó: <b>7.1</b> Mide cuánto se quedó corto el plan, "
                  "calculando la parte del avance previsto que se logró en al menos cinco indicadores del Anexo 2 (25%). <b>7.2</b> Identifica el "
                  "modelo más adecuado del curso para diagnosticar por qué no se implantó la estrategia, explícalo y aplícalo a Ondaval (45%). "
                  "<b>7.3</b> Propón el sistema de gobierno y control que necesita el nuevo plan: quién es su responsable, cómo se retribuye a los "
                  "directivos y qué cuadro de mando integral debería seguir el consejo (30%).",
             answer="<h4>Estructura</h4><p>El cálculo del avance; las 7S en una tabla, con la evidencia del caso y el cambio para cada S; después "
                    "el gobierno, la retribución y el cuadro de mando.</p>"
                    "<h4>7.1 Cuánto se quedó corto el plan</h4>" + WORK(
                        STEP("Parte del avance previsto", "La parte del camino previsto entre 2023 y el plan de 2026 que se recorrió.",
                             f="avance = (real 2026 − 2023) ÷ (plan 2026 − 2023)",
                             calc=["Contenido reciclado: (14 − 9) / (20 − 9) = 45%",
                                   "Electricidad renovable: (31 − 22) / (50 − 22) = 32%",
                                   "Alcances 1 y 2: (41 − 37) / (41 − 34) = 57%",
                                   "Diseño para reciclar: (78 − 71) / (85 − 71) = 50%",
                                   "Accidentes: (14,2 − 12,8) / (14,2 − 10,0) = 33%",
                                   "Mujeres directivas: (21 − 18) / (25 − 18) = 43%",
                                   "Calificación de clientes: (41 − 35) / (55 − 35) = 30%"],
                             r="Entre el 30% y el 57% del avance previsto; los incidentes de granza fueron a peor (de 3 a 5).")) +
                    "<h4>7.2 Las 7S de McKinsey</h4><p>Una estrategia se implanta cuando encajan siete elementos: tres duros (estrategia, "
                    "estructura, sistemas) y cuatro blandos (valores compartidos, estilo, personal, habilidades). Ondaval solo cambió la "
                    "estrategia.</p>" + T([
                        ["Estrategia", "Objetivos correctos, sin inversión, sin objetivo de alcance 3, sin suministro de rPET", "Objetivos con dinero y una decisión de suministro detrás"],
                        ["Estructura", "Un técnico bajo el director de calidad; las plantas deciden solas", "Un director de sostenibilidad que dependa de la consejera delegada, con equipo y presupuesto"],
                        ["Sistemas", "Bonus por producción, merma y coste por tonelada; ERP ciego al contenido reciclado", "ESG en los bonus y en el ERP; informes trimestrales"],
                        ["Valores compartidos", "«Cumplimos la ley»", "«Ganamos usando menos plástico y mejor»"],
                        ["Estilo", "Decisiones en la mesa de la cocina; PPA retrasado un año", "Un consejo con independientes y una comisión ESG"],
                        ["Personal", "Nadie se dedica a ello, salvo Raúl Sancho", "Responsables ESG en cada planta"],
                        ["Habilidades", "Sin ACV ni conocimiento de contacto alimentario; los comerciales responden los cuestionarios", "Contratar y formar: ACV, seguridad alimentaria del reciclado, datos ESG"],
                    ], ["S", "Ondaval 2022–2026", "Cambio necesario"]) +
                    reco("El plan falló en los elementos blandos y en los sistemas: lo que se medía y se pagaba no cambió, así que la "
                         "organización siguió haciendo aquello por lo que se le pagaba.") +
                    "<h4>7.3 Gobierno y control</h4><ul>"
                    "<li><b>Responsable</b>: Elena como impulsora; un director de sostenibilidad en el comité de dirección.</li>"
                    "<li><b>Consejo</b>: una comisión ESG presidida por un independiente, como pide Brezo; el plan en el orden del día cada "
                    "trimestre.</li>"
                    "<li><b>Retribución</b>: entre el 20% y el 30% del variable de directivos y directores de planta ligado a indicadores ESG; "
                    "compras medida por el coste total con impuesto, no por el precio de la resina.</li></ul>" + T([
                        ["Financiera", "Margen EBITDA de vuelta al 14%; ahorro de la JV de 4,5 M€ al año desde 2029"],
                        ["Clientes", "Contenido reciclado del 22% en 2028 y del 40% en 2029; calificación de 41 a 70"],
                        ["Procesos internos", "100% diseñado para reciclar; cero incidentes de granza; alcances 1 y 2 en 19.000 t"],
                        ["Aprendizaje y crecimiento", "ACV de cada producto; accidentes de 12,8 a 6; 30% de mujeres directivas"],
                    ], ["Perspectiva", "Indicador y objetivo"]) +
                    reco("Menos indicadores, cada uno con un objetivo, un responsable y un peso en el bonus de alguien.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030",
             stem="Basándote en la situación empresarial descrita en el caso y en todo lo aprendido durante el curso: <b>8.1</b> ¿Cuál es tu "
                  "recomendación estratégica final a Elena Barrachina para el consejo del 25 de enero de 2027? Haz una propuesta cualitativa y "
                  "cuantitativa del plan estratégico que Ondaval debería seguir en 2027–2030 (80%). <b>8.2</b> Identifica los tres riesgos "
                  "principales de tu plan y los cinco indicadores, con objetivos, que deberían seguir el consejo, los bancos y Brezo Impact "
                  "Partners (20%).",
             answer="<h4>Estructura</h4><p>Primero la recomendación en una frase; después el diagnóstico, el plan en cuatro ejes, los números con "
                    "sus supuestos y un calendario. Luego los riesgos y los indicadores.</p>"
                    "<h4>8.1 Recomendación</h4>"
                    + reco("Convertirse en el <b>proveedor de envases alimentarios de circuito cerrado de la península</b>: menos plástico, más "
                           "contenido reciclado y un circuito regional, para que la sostenibilidad sea el motivo por el que los clientes eligen a "
                           "Ondaval, con las opciones 1 y 2, un piloto de fibra, el PPA y el capital del fondo bajo un nuevo gobierno.") +
                    "<p><b>Diagnóstico</b>: un sector maduro que pierde atractivo; una ventaja basada en el coste que los clientes ya dan por "
                    "supuesta; una Vaca lechera en las bandejas; un plan que falló en la ejecución.</p>"
                    "<p><b>El plan, en cuatro ejes</b>:</p><ol>"
                    "<li><b>Material</b>: comprar rPET hasta el 22% en 2028 como puente; la JV con Recialsa para el 40% desde 2029.</li>"
                    "<li><b>Producto</b>: pared fina y diseño monomaterial en todas las líneas; un piloto de fibra con dos clientes cárnicos.</li>"
                    "<li><b>Carbono</b>: un PPA para las cinco plantas en 2027; electrificar el calor; cero pérdidas de granza.</li>"
                    "<li><b>Gobierno</b>: aceptar los 50 M€ de Brezo con una comisión ESG, un presidente independiente de la comisión, "
                    "retribución ESG y un director de sostenibilidad.</li></ol>"
                    "<h4>Los números</h4><p>Supuestos: el volumen crece un 1% al año; el precio se mantiene en 2.500 € por tonelada; 6 M€ para "
                    "electrificación y contención de granza.</p>" + WORK(
                        STEP("Inversión y financiación", "La parte de Ondaval en la JV, el piloto y las plantas, frente al capital del fondo.",
                             calc=["Inversión: 25,2 + 4 + 6 = 35,2 M€",
                                   "Sobrante del fondo: 50 − 35,2 = 14,8 M€"],
                             r="El fondo paga el plan y deja 14,8 M€ para la línea de fibra completa si el piloto funciona."),
                        STEP("Ventas en 2030", "Cuatro años al 1% son un factor de 1,04 aproximadamente.",
                             calc=["Toneladas 2030: 96.000 × 1,04 = 99.840 t",
                                   "Ventas 2030: 99.840 × 2.500 = 249.600.000 €"]),
                        STEP("EBITDA en 2030", "El margen actual más la parte de Ondaval en el ahorro de la JV.",
                             calc=["EBITDA base: 249,6 × 12,6% = 31,4 M€",
                                   "Con la JV: 31,4 + 4,5 = 35,9 M€",
                                   "Margen: 35,9 / 249,6 = 14,4%"]),
                        STEP("Contenido reciclado y emisiones en 2030", "Las escamas de la JV se suman a las compras actuales.",
                             calc=["Reciclado: (13.440 + 25.000) / 99.840 = 38,5%",
                                   "Alcance 3: 262 − 40 = 222 miles de t",
                                   "Alcances 1 y 2: 37 − 18 = 19 miles de t"],
                             r="Por encima del objetivo del 35% para 2030, y los alcances 1 y 2 por debajo de las 30.000 t del banco y del "
                               "objetivo de 20.000 t para 2030.")) +
                    T([
                        ["2027", "Préstamo firmado como vinculado a la sostenibilidad; entra el fondo; PPA; constitución de la JV; piloto de fibra encargado"],
                        ["2028", "22% de reciclado; decisión sobre la fibra (perseverar o parar); el PPA elimina 18.000 t"],
                        ["2029", "Planta de la JV en marcha; 40% de reciclado; objetivos del préstamo cumplidos"],
                        ["2030", "Margen EBITDA del 14,4%; todos los envases reciclables; cero pérdidas de granza"],
                    ], ["Año", "Hitos"]) +
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>La planta de la JV se retrasa o no se aprueba</b>: seguir comprando rPET; invertir por fases; cláusulas en el contrato "
                    "con Recialsa.</li>"
                    "<li><b>No se recogen bastantes bandejas usadas</b>: acuerdos con ayuntamientos y clientes para recuperar bandejas.</li>"
                    "<li><b>Conflicto entre la familia y el fondo</b>: un pacto de socios con materias reservadas claras antes de firmar.</li></ul>"
                    + T([
                        ["Contenido reciclado", "14%", "22% (2028), 40% (2029)"],
                        ["Emisiones de alcance 1 y 2", "37.000 t", "19.000 t (2029)"],
                        ["Intensidad de alcance 3 (t de CO2e por t)", "2,73", "2,2 (2030)"],
                        ["Incidentes de granza", "5", "0"],
                        ["Margen EBITDA", "12,6%", "14,4% (2030)"],
                    ], ["Indicador", "2026", "Objetivo"]) +
                    "<p>La intensidad de alcance 3 hoy es de 262 miles de t sobre 96 miles de t de producto, 2,73; con 222 sobre 99,8 baja a "
                    "2,2.</p>"),
    ],
)


CASES = [N07]
