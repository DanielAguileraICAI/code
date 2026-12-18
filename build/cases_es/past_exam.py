"""Examen final real del curso pasado (2025-26): el caso Veritas con sus ocho preguntas tal como se pusieron, cada una el 12,5% de la nota.
El texto del caso es un caso publicado con derechos de autor: el enunciado resume sus hechos; las respuestas modelo se han escrito para esta página."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

VERITAS = dict(
    id="qz-c05", kind="course", order=0,
    title="Veritas: un supermercado ecológico cuando todos venden ecológico",
    toc="Veritas (examen final del curso pasado)",
    top=[3, 6, 8, 2, 4, 7],
    meta="Examen final real del curso pasado, todo el temario, 10 puntos, unas 3 horas",
    card=dict(sector="Distribución de alimentación ecológica", type="Examen final real 2025–26",
              brief="La primera cadena de supermercados ecológicos de España y primera B Corp europea del sector tuvo sus primeras pérdidas cuando todos empezaron a vender ecológico y creció el greenwashing.",
              ask="¿Cómo puede Veritas seguir siendo diferente y qué plan debe seguir en 2026–2029?"),
    source="Examen final real del curso pasado (2025–26): las ocho preguntas tal como se pusieron, cada una vale el 12,5% de la nota (1,25 "
           "puntos sobre 10). El caso es un caso publicado de escuela de negocios y no se reproduce: el enunciado de abajo resume sus hechos "
           "con nuestras palabras. El examen pregunta por 2025 y el caso termina en 2022; las respuestas usan las cifras del caso y dicen "
           "cuándo suponen algo.",
    context=[
        "<p><b>1. La empresa.</b> Veritas es una cadena española de supermercados ecológicos fundada en Barcelona en 2002 por las familias "
        "de su fundador y consejero delegado, Silvio Elías, y del grupo de aceites Borges, con otros socios. El fundador conoció los productos "
        "ecológicos como comprador en una cadena de supermercados holandesa. El objetivo era normalizar la compra ecológica: una cadena "
        "especializada de supermercados, que no existía en España, con volumen suficiente para reducir el diferencial de precio que alejaba "
        "al cliente (debido a una logística ineficiente, demasiados intermediarios y márgenes muy amplios).</p>",
        "<p>Las siete primeras tiendas (2002–03) se presentaban como “productos ecológicos” y solo atrajeron a los convencidos, que compraban "
        "de vez en cuando. Veritas se reposicionó hacia la <b>alimentación saludable y “de verdad” para todos</b>, convirtió al personal de "
        "tienda en educador y habló con el cliente con talleres, una revista, boletines y redes sociales. Las ventas crecieron entre el 15% y "
        "el 25% al año desde 2005; ganó dinero desde 2009 y abrió unas tres tiendas al año con una inversión de 300.000 a 500.000 € cada una. "
        "El sobreprecio frente a la alimentación convencional bajó del 50–100% a cerca del 20%.</p>",
        "<p><b>2. El negocio en 2020.</b> Ventas del grupo de <b>106 M€</b> (+8%), una cuota del 9,5% de la distribución especializada en "
        "productos ecológicos en España (24,8% en Cataluña), 77 tiendas, un canal online que creció más del 200% en 2020, 770 empleados y más "
        "de 6.000 referencias ecológicas certificadas, 550 de marca propia. Todo lo que vende es ecológico. <b>2021 lo cerró con pérdidas</b>, "
        "las primeras en mucho tiempo.</p>",
        "<p><b>3. El mercado.</b> Lo ecológico era solo el 2,5% del gasto en alimentación en España, frente al 12,1% de Dinamarca, el 11,3% de "
        "Austria o el 6,4% de Alemania (anexo 1). En una encuesta de 2021, el 29% de los consumidores europeos no pagaría más por comida "
        "ecológica y solo el 14% pagaría más de un 10% extra. Los motivos de compra eran la salud, evitar pesticidas, el medio ambiente, el "
        "bienestar animal y el sabor. Las cadenas generalistas entraron: Carrefour con más de 2.000 productos ecológicos, tienda online y "
        "tiendas ecológicas desde 2017; Eroski con 1.600 referencias (un 6% de marca propia); la marca ecológica de Aldi en el 21% de sus "
        "tiques; Lidl, Dia y otras con un 15% o más de la cesta básica certificada. También se multiplicaron los especialistas (Naturitas, "
        "Herbolario Navarro, Planeta Huerto y otros). En 2022 un sindicato agrario catalán acusó a una cadena regional con pocos productos "
        "ecológicos de presentarse como supermercado ecológico: competencia desleal que además presionaba a la baja el precio en origen.</p>",
        "<p>La directora de comunicación, marketing e impacto de Veritas resumía el problema: lo ecológico ya resulta atractivo, pero el "
        "cliente no mira detrás de la etiqueta, y una cadena que pone “bio” en sus bolsas puede vender cien productos ecológicos de diez mil. "
        "La dirección admitía que, si su estrategia se apoya en un producto ecológico y un precio, una gran cadena podría copiarla mañana.</p>",
        "<p><b>4. El impacto.</b> En 2016 Veritas fue la primera cadena de supermercados de Europa certificada como <b>B Corp</b>, con 80,3 "
        "puntos (el umbral es 80 y el máximo 200); llegó a 96,8 en 2018 y a 97,6 en 2020, frente a 50,9 de una empresa convencional (anexo 2). "
        "Su modelo de negocio de impacto es la reducción de tóxicos: solo vende productos ecológicos. La recertificación, ahora cada tres años, "
        "tocaba en 2023, y B Lab actualiza su evaluación con regularidad. Algunas iniciativas:</p>",
        "<ul><li><b>Proveedores</b>: 530 proveedores nacionales (88%), agricultores y distribuidores de todos los tamaños; un manual de buenas "
        "prácticas para llevarlos hacia la agricultura regenerativa; la exigencia de envases sin bisfenol, que hizo que algunos descubrieran "
        "que lo usaban.</li>"
        "<li><b>Residuos</b>: un residuo orgánico de primera calidad por cuya recogida todavía paga (“una mina de oro”); la cerveza Segunda "
        "Vida, hecha con el pan que no se vende; donaciones de alimentos a punto de caducar, limitadas por lo que pueden absorber las entidades "
        "locales; una cocina central que convierte la fruta y verdura tocada en compotas y salsas con un mínimo del 70% de materia "
        "aprovechada.</li>"
        "<li><b>Envases</b>: botellas de agua de vidrio retornables con un 80% de retorno pero un gran coste logístico; un sistema anterior de "
        "botellas de vino retornables llegó al 15% de retorno y se abandonó porque lavarlas en una planta lejana hacía cada botella más cara "
        "que una nueva.</li>"
        "<li><b>Energía</b>: electricidad 100% renovable, emisiones un 46% por debajo de 2015 pese a tener 42 tiendas más, cambio de gases "
        "refrigerantes (−60%).</li></ul>",
        "<p><b>5. El dilema.</b> Lo ecológico ya no diferencia por sí solo. ¿Puede Veritas unir su propósito y su impacto con la "
        "diferenciación que necesita, qué tensiones aparecen entre ambos, entenderá el cliente el esfuerzo y puede una certificación como "
        "B Corp protegerla del greenwashing?</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. La alimentación ecológica en Europa, 2020", html=T([
            ["Alemania", "14.990", "83,7", "179", "6,4%"],
            ["Francia", "12.699", "65,2", "195", "6,5%"],
            ["Italia", "3.872", "60,4", "64", "3,5%"],
            ["España", "2.528", "46,7", "54", "2,5%"],
        ], ["País", "Ventas minoristas ecológicas (M€)", "Población (millones)", "Por habitante (€)", "Peso de lo ecológico en el gasto en alimentación"], num=(1, 2, 3, 4)) +
            "<p>El gasto por habitante se ha recalculado con las dos primeras columnas (ventas ÷ población). Otros pesos: Dinamarca 12,1%, "
            "Austria 11,3%, Suiza 10,8%, Irlanda 2,5%.</p>"),
        dict(title="Anexo 2. Evaluación de impacto B de Veritas, 2020 (puntos)", html=T([
            ["Gobernanza", "16,1", "misión asegurada 10,0, ética y transparencia 5,2"],
            ["Trabajadores", "19,2", "salud, bienestar y seguridad 8,4, compromiso 3,2"],
            ["Comunidad", "20,2", "impacto económico 6,6, cadena de suministro 5,3"],
            ["Clientes", "2,8", "solo gestión de clientes"],
            ["Medio ambiente", "39,0", "reducción de tóxicos (modelo de negocio de impacto) 13,5, aire y clima 10,7, agua 1,0"],
            ["Total", "97,6", "empresa convencional 50,9; umbral de certificación 80; máximo 200"],
        ], ["Área de impacto", "Puntos", "Detalle"], num=(1,))),
        dict(title="Anexo 3. Fechas clave", html=T([
            ["2002–03", "Fundación; siete tiendas que venden “productos ecológicos”"],
            ["2005–2020", "Reposicionamiento hacia alimentación de verdad para todos; ventas +15–25% al año"],
            ["2009", "Primeros beneficios; unas tres aperturas al año"],
            ["2016", "Primera cadena de supermercados de Europa certificada B Corp (80,3 puntos)"],
            ["2020", "106 M€ de ventas, 77 tiendas, 9,5% de la distribución especializada, 97,6 puntos B"],
            ["2021", "Primeras pérdidas en mucho tiempo"],
            ["2023", "Toca recertificarse como B Corp"],
        ], ["Año", "Hecho"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Veritas, en el año 2025: <b>1.1</b> Para evaluar la situación "
                  "competitiva del sector de los supermercados, identifica el modelo más adecuado de los vistos en el curso, explícalo y aplícalo, "
                  "concluyendo sobre el atractivo del sector para una empresa como Veritas (35%). <b>1.2</b> Identifica la estrategia competitiva "
                  "que sigue Veritas en sus inicios y apóyala con evidencias del caso (30%). <b>1.3</b> Define qué barreras de entrada tiene el "
                  "negocio de Veritas y cómo puede proteger su posición frente a sus competidores (35%).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 35/30/35: las cinco fuerzas de Porter con una conclusión sobre el atractivo; la "
                    "estrategia genérica del inicio con evidencias; las barreras que protegen a Veritas y cómo reforzarlas.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican la rentabilidad a largo plazo que permite un "
                    "sector: rivalidad entre competidores, amenaza de nuevos entrantes, amenaza de sustitutivos, poder de negociación de los "
                    "clientes y de los proveedores. Cuanto más fuertes, menos beneficio queda para las empresas. Primero se define el sector: la "
                    "<b>venta minorista de alimentación ecológica en España</b>, donde compiten los especialistas y las gamas ecológicas de los "
                    "supermercados generalistas.</p>" + WORK(
                        STEP("Cuánto margen de crecimiento tiene el mercado", "Ventas minoristas ecológicas por habitante (anexo 1).",
                             calc=["España: 2.528 / 46,7 = 54,1 €", "Alemania: 14.990 / 83,7 = 179,1 €", "España frente a Alemania: 54,1 / 179,1 = 30%"],
                             r="Un español gasta en ecológico menos de un tercio que un alemán: el mercado aún puede crecer mucho."),
                        STEP("El peso de Veritas en toda la venta ecológica", "Ventas del grupo en 2020 frente a toda la venta minorista ecológica en España.",
                             calc=["Cuota de Veritas: 106 / 2.528 = 4,2%"],
                             r="El 9,5% del canal especializado, pero solo un 4% de toda la comida ecológica vendida: los generalistas ya venden la mayor parte.")) +
                    "<ul><li><b>Rivalidad: alta y creciente.</b> Todas las grandes cadenas venden ecológico: Carrefour (más de 2.000 productos, "
                    "tiendas ecológicas desde 2017), Eroski (1.600 referencias), Aldi (ecológico en el 21% de los tiques), Lidl y Dia (15% o "
                    "más); los especialistas se multiplican (Naturitas, Herbolario Navarro). La etiqueta ecológica ya no distingue a nadie, así "
                    "que la rivalidad pasa al precio.</li>"
                    "<li><b>Amenaza de entrada: alta por parte de los generalistas, media por parte de nuevos especialistas.</b> Una cadena que "
                    "ya tiene tiendas, logística y poder de compra solo añade una gama o transforma una tienda. Un especialista nuevo necesita "
                    "escala, una base de proveedores y credibilidad.</li>"
                    "<li><b>Sustitutivos: media.</b> La compra directa al agricultor, las cestas a domicilio y los mercados, las tiendas solo "
                    "online y los productos “naturales” o “de proximidad” sin certificar, que parecen ecológicos y cuestan menos.</li>"
                    "<li><b>Poder de los clientes: alto.</b> Sin coste de cambio, con mucha oferta y poca disposición a pagar: el 29% no pagaría "
                    "nada más y solo el 14% más de un 10%, por debajo del sobreprecio de Veritas, cercano al 20%. El núcleo fiel de convencidos es "
                    "la excepción.</li>"
                    "<li><b>Poder de los proveedores: bajo a medio.</b> 530 proveedores nacionales fragmentados, sobre todo pequeñas fincas; pero "
                    "la oferta certificada en España es limitada, los generalistas ahora compiten por ella y los fabricantes de marca ecológica "
                    "tienen más poder.</li></ul>"
                    "<p class=\"reco\">Conclusión: un sector <b>en crecimiento pero poco atractivo</b>. La demanda tiene recorrido (54 € por "
                    "habitante, 2,5% de la alimentación), pero la estructura aprieta los márgenes: generalistas con escala, clientes sensibles al "
                    "precio y una etiqueta que cualquiera puede llevar. Las pérdidas de 2021 son el síntoma. Solo es atractivo para quien se "
                    "diferencie más allá de la etiqueta.</p>"
                    "<h4>1.2 La estrategia del inicio: diferenciación focalizada</h4><p>En términos de Porter, Veritas eligió la "
                    "<b>diferenciación</b> con un <b>ámbito estrecho</b>: una oferta única para el segmento ecológico, con sobreprecio. En el reloj "
                    "de Bowman, la ruta 5. Evidencias:</p><ul>"
                    "<li><b>Una oferta única</b>: 100% ecológica certificada, la primera cadena especializada de supermercados ecológicos de "
                    "España, supermercados en lugar de pequeños herbolarios mixtos.</li>"
                    "<li><b>Un público estrecho</b>: las primeras tiendas hablaban a los convencidos (“Veritas, productos ecológicos”) y solo "
                    "entraban ellos.</li>"
                    "<li><b>Valor construido con conocimiento</b>: personal educador, talleres, revista y boletines para explicar el producto.</li>"
                    "<li><b>Un precio superior</b>: entre un 50% y un 100% por encima de la alimentación convencional al principio.</li></ul>"
                    "<p>No era liderazgo en costes: el volumen servía para <b>reducir</b> el sobreprecio (hasta el 20%), no para vender más "
                    "barato. El paso a “alimentación de verdad para todos” amplió el ámbito hacia la diferenciación amplia (ruta 4).</p>"
                    "<h4>1.3 Barreras de entrada y cómo protegerlas</h4><p>Las barreras que tiene hoy Veritas:</p><ul>"
                    "<li><b>Marca y confianza</b>: 20 años como pionera, primera cadena de supermercados B Corp de Europa, 97,6 puntos frente a 50,9.</li>"
                    "<li><b>Escala en su nicho</b>: 77 tiendas y el 24,8% de Cataluña le dan densidad de ubicaciones y de logística.</li>"
                    "<li><b>Red de proveedores y conocimiento</b>: 530 proveedores nacionales, un manual de buenas prácticas, exigencias como la "
                    "de envases sin bisfenol.</li>"
                    "<li><b>Marca propia y elaboración</b>: 550 referencias de marca propia y una cocina central.</li>"
                    "<li><b>Personas y clientes</b>: personal formado y un canal online que se triplicó en 2020.</li></ul>"
                    "<p>Son altas para un especialista nuevo pero <b>bajas frente a un generalista</b>: el producto y el precio se pueden copiar "
                    "(“Carrefour podría hacerlo mañana”). Para proteger su posición, Veritas debe llevar su diferencia del producto a lo que es "
                    "difícil de copiar:</p><ul>"
                    "<li><b>Impacto verificable</b>: trazabilidad por producto y datos de impacto publicados, para que la diferencia se pueda "
                    "demostrar.</li>"
                    "<li><b>Suministro asegurado</b>: contratos a largo plazo con productores clave que pasen a la agricultura regenerativa, en "
                    "exclusiva para su marca propia.</li>"
                    "<li><b>Costes de cambio</b>: asesoramiento del personal, un programa de fidelización, suscripciones y una comunidad en torno "
                    "a la alimentación saludable.</li>"
                    "<li><b>Servicios circulares</b> que los generalistas no ofrecen: retornables, compost que vuelve a las fincas.</li>"
                    "<li><b>Primero densidad</b>: defender Cataluña y crecer ciudad a ciudad antes de dispersarse.</li></ul>"
                    "<p class=\"reco\">La etiqueta ecológica es ya un billete de entrada, no una barrera; las barreras de Veritas son la confianza, "
                    "los proveedores y el conocimiento, y debe invertir en hacerlas visibles.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL al inicio y en 2025; DAFO",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Veritas: <b>2.1</b> Aplica el modelo PESTEL y analiza el entorno de "
                  "Veritas en el momento de su lanzamiento y en 2025 (50%). <b>2.2</b> Elabora un diagnóstico DAFO de Veritas en el momento actual (50%).",
             answer="<h4>Estructura</h4><p>Una tabla PESTEL con los dos momentos uno al lado del otro y el sentido de cada cambio; después un "
                    "DAFO cuyas fortalezas y debilidades son internas y cuyas oportunidades y amenazas salen del PESTEL y de las cinco fuerzas.</p>"
                    "<h4>2.1 PESTEL, 2002 frente a 2025</h4>" + T([
                        ["Político", "Poco apoyo público a la agricultura ecológica; una política pensada para la agricultura convencional.",
                         "Pacto Verde Europeo y estrategia De la granja a la mesa, con el objetivo de un 25% de la superficie agraria en ecológico en "
                         "2030; políticas públicas sobre desperdicio alimentario y envases.",
                         "Oportunidad"],
                        ["Económico", "Economía en crecimiento, pero lo ecológico un 50–100% más caro: logística ineficiente y muchos intermediarios.",
                         "La inflación de los alimentos desde 2022 lleva a los hogares a comprar más barato; la escala de los generalistas abarata lo "
                         "ecológico; poca disposición a pagar.",
                         "Amenaza"],
                        ["Social", "Lo ecológico se ve como dietético o “hippy”; poco conocimiento; oferta dispersa.",
                         "Lo ecológico es corriente y atractivo: salud, bienestar animal, proximidad; pero el cliente no mira detrás de la etiqueta.",
                         "Oportunidad y amenaza"],
                        ["Tecnológico", "La compra de alimentación online estaba empezando.",
                         "El comercio electrónico es normal (online de Veritas +200% en 2020); datos, aplicaciones y herramientas de trazabilidad como "
                         "los códigos QR.",
                         "Oportunidad"],
                        ["Ecológico", "Poca preocupación por el clima y el suelo.",
                         "Cambio climático, escasez de agua, pérdida de biodiversidad y residuos: las razones de la agricultura ecológica y regenerativa.",
                         "Oportunidad"],
                        ["Legal", "Normas europeas de certificación ecológica.",
                         "Reglamento europeo de producción ecológica más estricto (aplicado desde 2022), límites al bisfenol en envases, leyes españolas "
                         "de envases y de desperdicio alimentario, normas europeas contra las alegaciones ecológicas vagas (2024).",
                         "Oportunidad (protege al auténtico), con costes de cumplimiento"],
                    ], ["Factor", "En el lanzamiento (2002)", "En 2025", "Para Veritas"]) +
                    "<p class=\"reco\">En 2002 el propio entorno era la barrera (conocimiento y precio); en 2025 favorece lo ecológico y el impacto "
                    "verificado. La amenaza ha pasado del entorno a la competencia.</p>"
                    "<h4>2.2 DAFO hoy</h4>" + T([
                        ["<b>Fortalezas</b>: pionera y líder de los especialistas (9,5%, 24,8% en Cataluña); 100% ecológica, más de 6.000 referencias, "
                         "550 de marca propia; B Corp con 97,6 puntos; personal formado y una cultura de propósito; energía 100% renovable, −46% de "
                         "emisiones; canal online.",
                         "<b>Debilidades</b>: primeras pérdidas en 2021; precios un 20% por encima de lo convencional; pequeña frente a los "
                         "generalistas (4,2% de toda la venta ecológica); concentrada en Cataluña; puntuaciones B bajas en clientes (2,8) y agua "
                         "(1,0); proyectos circulares que cuestan dinero."],
                        ["<b>Oportunidades</b>: un mercado con recorrido (2,5% de la alimentación, 30% del gasto alemán por habitante); el impulso "
                         "europeo a la agricultura ecológica y las normas contra el greenwashing; la agricultura regenerativa como siguiente estándar; "
                         "comercio electrónico y datos; el compost y los residuos como ingreso.",
                         "<b>Amenazas</b>: generalistas que venden ecológico con escala y a menor precio; greenwashing que confunde al cliente y baja "
                         "los precios en origen; inflación y sensibilidad al precio; nuevos especialistas y tiendas solo online."],
                    ], ["Favorable", "Desfavorable"]) +
                    "<p class=\"reco\">Lectura: las fortalezas que importan (confianza, proveedores, impacto verificado) se encuentran con dos "
                    "oportunidades (normas contra el greenwashing, agricultura regenerativa). El peligro es la debilidad en precio frente a la "
                    "escala de los generalistas.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Competir con propósito, ventaja sostenible y B Corp",
             stem="Entendiendo la visión original con la que nació Veritas, así como el entorno competitivo en el que se encuentra actualmente: "
                  "<b>3.1</b> ¿Puede una empresa competir a través del propósito y generando un impacto positivo? (35%). <b>3.2</b> ¿Puede una "
                  "empresa como Veritas crear una ventaja competitiva sostenible en el tiempo? (30%). <b>3.3</b> ¿Tener la certificación B Corp "
                  "hace a Veritas una empresa más competitiva? (35%).",
             answer="<h4>Estructura</h4><p>Cada subpregunta lleva un sí o un no claro, la condición que lo hace cierto y las evidencias del caso.</p>"
                    "<h4>3.1 Competir con propósito: sí, si el propósito es el modelo de negocio</h4><p>El propósito dice por qué existe la "
                    "empresa. Se convierte en una forma de competir cuando crea un valor por el que el cliente paga a la vez que crea valor para "
                    "otros grupos de interés (valor compartido). Cuatro condiciones:</p><ul>"
                    "<li><b>Está dentro de lo que se vende</b>: el modelo de negocio de impacto de Veritas es la reducción de tóxicos, porque solo "
                    "vende ecológico; el propósito es el producto, no una campaña.</li>"
                    "<li><b>El cliente lo valora</b>: la salud es el primer motivo de compra ecológica; el sobreprecio bajó a un 20%, que acepta más gente.</li>"
                    "<li><b>Se paga a sí mismo</b>: crecer un 15–25% al año y ganar dinero desde 2009 lo demuestran; el fracaso de las botellas "
                    "de vino y las pérdidas de 2021 muestran que el impacto sin caso de negocio destruye valor.</li>"
                    "<li><b>Es creíble</b>: medido y verificado (B Corp, memoria integrada).</li></ul>"
                    "<p class=\"reco\">Sí, pero el propósito es una fuente de diferenciación, no un sustituto de ella: cuando los rivales copian "
                    "la parte visible (los productos ecológicos), el propósito tiene que notarse en lo que no pueden copiar.</p>"
                    "<h4>3.2 Una ventaja sostenible: sí, pero no en el producto</h4><p>Se prueban los recursos con el VRIO (valioso, raro, "
                    "difícil de imitar, organizado para explotarlo):</p>" + T([
                        ["Surtido 100% ecológico", "Sí", "No", "No", "Sí", "Paridad"],
                        ["Marca propia (550 referencias)", "Sí", "En parte", "No", "Sí", "Temporal"],
                        ["Densidad de tiendas en Cataluña", "Sí", "Sí", "En parte", "Sí", "Temporal"],
                        ["Confianza como pionera y B Corp", "Sí", "Sí", "Sí (20 años)", "Sí", "Sostenible"],
                        ["Red de proveedores hacia lo regenerativo", "Sí", "Sí", "Sí (relaciones)", "En parte (manual)", "Sostenible si se organiza"],
                        ["Personal educador, cultura de propósito", "Sí", "Sí", "Sí (cultura)", "En parte", "Sostenible si se organiza"],
                    ], ["Recurso", "V", "R", "I", "O", "Ventaja"]) +
                    "<p class=\"reco\">Sí: en la confianza, las relaciones con proveedores y la cultura, que tardan años en construirse. No en el "
                    "producto ni en el precio, que los generalistas ya igualan. Solo dura si Veritas sigue subiendo el listón (de ecológico a "
                    "regenerativo).</p>"
                    "<h4>3.3 B Corp: más competitiva solo si la usa y la explica</h4><ul>"
                    "<li><b>A favor</b>: verificación externa frente al greenwashing; una hoja de ruta para mejorar (de 80,3 a 97,6 en cuatro años); "
                    "una historia de pionera (la primera de Europa); la misión asegurada en la gobernanza (10 puntos); atractivo para talento, "
                    "inversores y socios.</li>"
                    "<li><b>En contra</b>: pocos clientes conocen el sello; certifica la empresa, no cada producto; cuesta tiempo y dinero; "
                    "cualquier rival puede certificarse; y la propia puntuación de Veritas tiene huecos (clientes 2,8, agua 1,0).</li></ul>"
                    "<p class=\"reco\">El sello por sí solo no vende más; hace a Veritas más competitiva cuando lo usa para mejorar y lo convierte "
                    "en una prueba que el cliente entiende. Es credibilidad, no una ventaja por sí misma.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Greenwashing, propósito y ESG",
             stem="Basándote en la realidad actual de las empresas y de sus grupos de interés: <b>4.1</b> ¿Es el greenwashing una amenaza real "
                  "para las empresas que quieren diferenciarse por ser más sostenibles y generar un impacto positivo? (30%). <b>4.2</b> ¿Qué "
                  "diferencia hay entre competir con propósito y competir por apariencia? (30%). <b>4.3</b> ¿Qué recomendarías a Veritas para "
                  "combatir las prácticas de greenwashing? (40%).",
             answer="<h4>Estructura</h4><p>Definir el greenwashing y responder con mecanismos y evidencias; comparar propósito y apariencia punto "
                    "por punto; después recomendaciones, cada una con lo que cambia y cómo medirlo.</p>"
                    "<h4>4.1 Una amenaza real: sí</h4><p>El greenwashing es atribuirse un beneficio ambiental o social que la práctica no "
                    "respalda: palabras vagas, unos pocos productos verdes que tiñen toda la tienda, etiquetas e imágenes. Perjudica a la empresa "
                    "auténtica de cuatro formas:</p><ul>"
                    "<li><b>Borra la diferencia</b>: una tienda que pone “bio” en sus bolsas con cien productos ecológicos de diez mil parece "
                    "igual a un cliente que no lo comprueba.</li>"
                    "<li><b>Baja los precios</b>: el sindicato agrario denunció una competencia desleal que bajaba los precios en origen.</li>"
                    "<li><b>Genera desconfianza</b>: los escándalos vuelven al cliente escéptico ante cualquier afirmación, también las verdaderas.</li>"
                    "<li><b>Es barato y el impacto real no</b>: las retornables y la energía renovable cuestan dinero; un eslogan no.</li></ul>"
                    "<p>También es una oportunidad: las normas europeas contra las alegaciones ecológicas vagas y un cliente mejor informado "
                    "premian a quien puede demostrar.</p>"
                    "<h4>4.2 Propósito frente a apariencia</h4>" + T([
                        ["Dónde vive", "En el modelo de negocio, las operaciones y la cadena de suministro", "En el marketing y el envase"],
                        ["Alcance", "Toda la oferta (100% ecológica)", "Unos pocos productos o una línea"],
                        ["Prueba", "Medido y verificado por un tercero (B Corp, memoria integrada)", "Afirmaciones vagas y sellos propios"],
                        ["Renuncias", "Acepta costes y menos margen (retornables, renovables, apoyo a proveedores)", "Evita cualquier coste"],
                        ["Horizonte", "Años; decisiones coherentes en el tiempo", "Una campaña"],
                        ["Riesgo", "Una reputación duradera", "Rechazo, multas y pérdida de confianza cuando se descubre"],
                    ], ["", "Competir con propósito", "Competir por apariencia"]) +
                    "<p>Veritas frente a la cadena denunciada en 2022 es el propio ejemplo del caso.</p>"
                    "<h4>4.3 Qué debería hacer Veritas</h4><ol>"
                    "<li><b>Demostrar, no afirmar</b>: trazabilidad por producto (un código QR con la finca, las prácticas y la huella) y cifras "
                    "concretas en lugar de adjetivos (100% ecológico, 100% renovable, −46% de emisiones). Medida: porcentaje de referencias "
                    "trazables.</li>"
                    "<li><b>Subir el listón</b>: un programa regenerativo con proveedores a partir del manual de buenas prácticas, para que la "
                    "diferencia vaya siempre por delante de lo que otros pueden copiar. Medida: porcentaje de producto fresco de fincas "
                    "regenerativas.</li>"
                    "<li><b>Hacer visible la comparación, con hechos</b>: “aquí todo es ecológico” frente a una parte de una gama; el personal, los "
                    "talleres y la aplicación enseñan a leer etiquetas.</li>"
                    "<li><b>Corregir su propio punto débil</b>: el área de clientes puntúa 2,8 en B Corp; el marketing ético, los canales de "
                    "opinión y la formación del cliente la suben. Medida: la puntuación en la próxima recertificación.</li>"
                    "<li><b>Crear alianzas</b>: con sindicatos agrarios, certificadoras y otras B Corp, para impulsar que se apliquen las normas "
                    "sobre alegaciones ecológicas y denunciar las engañosas.</li>"
                    "<li><b>Controlar sus propias afirmaciones</b>: ninguna sin prueba, revisadas por la dirección de impacto y publicadas en una "
                    "memoria auditada.</li></ol>"
                    "<p class=\"reco\">La mejor defensa contra el greenwashing es hacer el impacto verificable y fácil de ver: lo que no se puede "
                    "demostrar se puede copiar.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Integración vertical",
             stem="Teniendo en cuenta la situación empresarial descrita en el caso: <b>5.1</b> Explica qué es el modelo de integración vertical y "
                  "analiza si la situación actual de Veritas encaja en él o no (50%). <b>5.2</b> Identifica argumentos a favor y en contra de una "
                  "mayor integración vertical de Veritas en el futuro y haz una recomendación sobre esa estrategia (50%).",
             answer="<h4>Estructura</h4><p>Definir el modelo y sus grados, situar a Veritas en la cadena de la finca al cliente, después los "
                    "argumentos a favor y en contra, y una recomendación.</p>"
                    "<h4>5.1 El modelo y dónde está Veritas</h4><p>La integración vertical consiste en asumir etapas sucesivas del sistema de "
                    "valor: <b>hacia atrás</b>, hacia los insumos (cultivo, elaboración), o <b>hacia delante</b>, hacia el cliente (distribución, "
                    "venta). Puede ser total, parcial (hacer una parte y comprar el resto) o una <b>cuasi integración</b> (contratos a largo plazo, "
                    "alianzas, control sin propiedad). La teoría: integrar cuando el coste de usar el mercado (los costes de transacción, altos si "
                    "los activos son específicos, la incertidumbre es alta y los intercambios frecuentes) supera el coste de hacer la actividad "
                    "dentro.</p>"
                    "<p>Veritas es un minorista que ha integrado parte de la cadena:</p><ul>"
                    "<li><b>Distribución y venta</b>: tiendas propias, tienda online y logística; nació para eliminar intermediarios.</li>"
                    "<li><b>Algo de elaboración</b>: una cocina central que hace productos con el excedente, y 550 referencias de marca propia.</li>"
                    "<li><b>Ni cultiva ni fabrica</b>: compra a 530 proveedores.</li>"
                    "<li><b>Cuasi integración con proveedores</b>: exigencias (ecológico, sin bisfenol), un manual de buenas prácticas, visitas y "
                    "trabajo conjunto.</li></ul>"
                    "<p class=\"reco\">Encaja solo en parte: integrada en distribución y venta, cuasi integrada con los proveedores, no integrada "
                    "en la producción.</p>"
                    "<h4>5.2 Más integración: a favor y en contra</h4>" + T([
                        ["Asegura un suministro certificado y regenerativo por el que ahora compiten los generalistas",
                         "Capital: cada tienda ya cuesta 300.000–500.000 €, y la empresa perdió dinero en 2021"],
                        ["Controla la calidad y la trazabilidad: prueba frente al greenwashing",
                         "Cultivar es otro negocio: otras capacidades, riesgo climático y de cosecha"],
                        ["Se queda con el margen de los intermediarios y reduce el sobreprecio",
                         "Menos flexibilidad y variedad: 6.000 referencias de 530 proveedores"],
                        ["Una diferencia difícil de copiar (productos regenerativos propios)",
                         "Conflicto con los proveedores que forman parte de su historia de impacto"],
                        ["Cierra ciclos: el compost de sus residuos vuelve a las fincas",
                         "Costes de transacción bajos: muchos proveedores, productos certificados estándar, el mercado funciona"],
                    ], ["A favor", "En contra"]) +
                    "<p class=\"reco\">Recomendación: no integrarse del todo hacia atrás (sin fincas propias), sino profundizar la <b>cuasi "
                    "integración</b>: contratos a largo plazo con precio y volumen para los productores clave de fresco que pasen a la agricultura "
                    "regenerativa; más marca propia donde el margen y la diferencia son altos; un ciclo de compost que se vende a los proveedores; "
                    "mantener la cocina central. Gana control y prueba sin el capital ni el riesgo de ser dueña de las fincas.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida de la industria",
             stem="Una buena herramienta para entender el posicionamiento actual de Veritas como supermercado sería la matriz BCG de crecimiento "
                  "y cuota de mercado, que a su vez podría relacionarse con el ciclo de vida de la industria. En el contexto del caso: <b>6.1</b> "
                  "Explica (i) el propósito y objetivo de la matriz; (ii) qué se mide en sus ejes y cómo se miden esas variables; (iii) cada uno "
                  "de sus cuadrantes y sus características (30%). <b>6.2</b> Establece en qué cuadrante situarías a Veritas como producto "
                  "pionero frente a la competencia, explicando las razones (40%). <b>6.3</b> Enumera y explica brevemente las cuatro etapas del "
                  "ciclo de vida de la industria y, en relación con la respuesta anterior, indica en qué fase crees que está Veritas y por qué (30%).",
             answer="<h4>Estructura</h4><p>La teoría de la matriz en tres partes, después la ubicación con una cifra y, por último, el ciclo de "
                    "vida y la relación entre ambos.</p>"
                    "<h4>6.1 La matriz BCG</h4><ul>"
                    "<li><b>Propósito</b>: una herramienta de cartera para decidir dónde pone el dinero una empresa entre sus negocios o "
                    "productos, equilibrando los que generan caja con los que la necesitan.</li>"
                    "<li><b>Ejes</b>: en vertical, la <b>tasa de crecimiento del mercado</b>, el crecimiento anual de las ventas del mercado, con "
                    "el corte en torno al 10%. En horizontal, la <b>cuota de mercado relativa</b>, la cuota propia dividida por la del mayor "
                    "competidor, con el corte en 1 (por encima de 1, se lidera); en el dibujo clásico la cuota alta está a la izquierda. El tamaño "
                    "del círculo indica las ventas de cada negocio.</li>"
                    "<li><b>Cuadrantes</b>: <b>estrella</b> (crecimiento alto, cuota alta): líder en un mercado que crece, necesita caja para "
                    "seguir, invertir. <b>Vaca lechera</b> (crecimiento bajo, cuota alta): genera caja con poca inversión, se ordeña para "
                    "financiar a otros. <b>Dilema</b> (crecimiento alto, cuota baja): necesita caja y su futuro está abierto, invertir de forma "
                    "selectiva o salir. <b>Perro</b> (crecimiento bajo, cuota baja): poca caja y pocas perspectivas, mantener o desinvertir.</li></ul>"
                    "<h4>6.2 Veritas: hoy un dilema, una estrella en su nicho hasta 2020</h4>" + WORK(
                        STEP("Cuota en el mercado en el que compite", "Veritas frente a toda la venta minorista ecológica en España (anexo 1).",
                             calc=["Cuota de Veritas: 106 / 2.528 = 4,2%"],
                             r="Las grandes cadenas venden más comida ecológica que Veritas, así que su cuota relativa es menor que 1.")) +
                    "<ul><li><b>El crecimiento es alto</b>: lo ecológico es el 2,5% del gasto en alimentación frente al 6–12% de los países "
                    "vecinos, y Veritas creció un 15–25% al año.</li>"
                    "<li><b>La cuota relativa es baja</b> en el mercado que ahora importa, toda la alimentación ecológica, donde Carrefour, Eroski "
                    "o Aldi venden más.</li>"
                    "<li><b>Consume caja</b>: las pérdidas de 2021 y la inversión necesaria para defender su posición encajan con un dilema.</li></ul>"
                    "<p>Como pionera fue una <b>estrella</b> mientras el mercado relevante era el canal especializado (líder con el 9,5%, 24,8% en "
                    "Cataluña, crecimiento rentable). Cuando entraron los generalistas, el mercado se amplió y Veritas pasó a <b>dilema</b>.</p>"
                    "<p class=\"reco\">Consecuencia: invertir de forma selectiva para recuperar una posición de liderazgo donde pueda (Cataluña, "
                    "impacto verificado) o se convertirá en perro cuando el crecimiento se frene.</p>"
                    "<h4>6.3 El ciclo de vida de la industria</h4><ul>"
                    "<li><b>Introducción</b>: ventas bajas, precios y costes altos, hay que educar al mercado, pocos rivales, pérdidas.</li>"
                    "<li><b>Crecimiento</b>: las ventas suben rápido, entran rivales, bajan los precios, crecen los beneficios.</li>"
                    "<li><b>Madurez</b>: el crecimiento se frena, el producto se estandariza, se compite en precio, hay depuración y concentración.</li>"
                    "<li><b>Declive</b>: las ventas caen, las empresas salen u ordeñan el negocio.</li></ul>"
                    "<p>La venta ecológica en España está en un <b>crecimiento tardío que pasa a la madurez</b>. Señales de madurez: lo ecológico "
                    "es corriente, todos los generalistas lo venden con marca propia, el sobreprecio bajó del 50–100% al 20%, el producto ya no "
                    "diferencia y Veritas tuvo pérdidas. Señales de que aún crece: el 2,5% del gasto en alimentación y 54 € por habitante frente a "
                    "179 € en Alemania.</p>"
                    "<p class=\"reco\">Encaja con el dilema: el mercado aún crece, pero la competencia ya es de escala y precio, así que Veritas "
                    "debe fijar su diferencia antes de que llegue la madurez.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR",
             stem="Basándote en los modelos de digitalización vistos en el curso y en la situación de Veritas descrita en el caso a 2025: "
                  "<b>7.1</b> Explica en detalle el marco de digitalización del MIT y las distintas opciones que contempla (20%). <b>7.2</b> Haz un "
                  "diagnóstico de la situación actual de Veritas con las dimensiones del modelo y justifica el razonamiento del análisis (40%). "
                  "<b>7.3</b> Propón una evolución estratégica de Veritas respecto a este modelo, coherente con la estrategia competitiva que, en "
                  "tu opinión, debería adoptar la empresa en el futuro (40%).",
             answer="<h4>Estructura</h4><p>La matriz y sus cuatro modelos; Veritas situada en cada eje con evidencias; un camino con etapas e "
                    "indicadores, ligado a la estrategia competitiva.</p>"
                    "<h4>7.1 El marco del MIT CISR (modelos de negocio digitales)</h4><p>Dos dimensiones. <b>Conocimiento del cliente final</b>: "
                    "parcial (otro es dueño de la relación) o completo (la empresa sabe quién compra, qué y por qué). <b>Diseño del negocio</b>: "
                    "cadena de valor (la empresa controla una cadena de actividades propias y proveedores) o ecosistema (la empresa coordina una red "
                    "de socios que atienden al cliente). Cuatro modelos:</p><ul>"
                    "<li><b>Proveedor</b> (cadena de valor, conocimiento parcial): vende a través de otros; riesgo de convertirse en una materia "
                    "prima que compite en coste.</li>"
                    "<li><b>Omnicanal</b> (cadena de valor, conocimiento completo): dueña de la relación con el cliente en los canales físicos y "
                    "digitales; la ventaja es una experiencia de cliente integrada.</li>"
                    "<li><b>Productor modular</b> (ecosistema, conocimiento parcial): un producto o servicio que se enchufa a muchos ecosistemas "
                    "mediante API; tiene que ser el mejor de su categoría y eficiente.</li>"
                    "<li><b>Impulsor del ecosistema</b> (ecosistema, conocimiento completo): el destino para una necesidad del cliente, que "
                    "selecciona las ofertas de terceros y gana con la plataforma y los datos.</li></ul>"
                    "<p>Los modelos con conocimiento completo y en ecosistema tienden a crecer más y a ganar más; moverse entre ellos es una "
                    "decisión estratégica.</p>"
                    "<h4>7.2 Diagnóstico: un minorista omnicanal a medio construir</h4><ul>"
                    "<li><b>Diseño del negocio: cadena de valor.</b> Veritas controla sus tiendas, su marca propia, la cocina central y la "
                    "logística, y gestiona 530 proveedores; sus socios (entidades de donación, la cerveza de pan) son proveedores de su cadena, "
                    "no una plataforma.</li>"
                    "<li><b>Conocimiento del cliente: bastante completo.</b> Vende directamente en tienda y online (+200% en 2020) y habla con el "
                    "cliente con boletines, correos, talleres y su revista.</li>"
                    "<li><b>Pero no usa los datos</b>: el caso no muestra programa de fidelización, visión única del cliente ni personalización.</li></ul>"
                    "<p class=\"reco\">Omnicanal por posición, todavía no por capacidad. Si no aprovecha lo que sabe de sus clientes, se desliza "
                    "hacia una posición de proveedor frente a generalistas con más escala y más datos.</p>"
                    "<h4>7.3 La evolución: omnicanal completa y después un ecosistema de alimentación saludable y sostenible</h4>"
                    "<p>Estrategia competitiva: <b>diferenciación por impacto verificado y conocimiento</b> (ruta 4 de Bowman), no por precio.</p><ol>"
                    "<li><b>2026–2027, omnicanal completa</b>: una identidad de cliente en tienda, web y aplicación; un programa de fidelización; "
                    "ofertas personalizadas; trazabilidad de cada producto en la aplicación; recogida en tienda y una cesta ecológica semanal por "
                    "suscripción. Indicadores: ventas de clientes identificados, tasa de repetición, peso del online en las ventas.</li>"
                    "<li><b>2028–2029, hacia impulsor del ecosistema</b>: abrir la plataforma a terceros con la selección de Veritas: productores "
                    "ecológicos locales que venden directamente, nutricionistas, talleres de cocina, envases retornables e intercambio de compost. "
                    "La confianza en Veritas es lo que hace que otros quieran estar. Indicadores: ventas de terceros en la plataforma, socios "
                    "activos, ingresos por servicios.</li></ol>"
                    "<p class=\"reco\">Ni proveedor ni productor modular: los dos renuncian a la relación con el cliente, que es justo donde está "
                    "la diferencia de Veritas.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2026-2029",
             stem="Basándote en la situación empresarial descrita en el caso y en todo lo aprendido durante el curso: <b>8.1</b> ¿Cuál es tu "
                  "recomendación estratégica final a Silvio Elías para el futuro de Veritas? Haz una propuesta cualitativa y cuantitativa del "
                  "plan estratégico que la empresa debería abordar en el periodo 2026–2029 (80%). <b>8.2</b> Identifica tres buenas prácticas o "
                  "lecciones aprendidas que presentó el ponente invitado de Ferrovial en la sesión de sostenibilidad y que se apliquen a la "
                  "realidad actual de Veritas (20%).",
             answer="<h4>Estructura</h4><p>Primero la recomendación en una frase; después el diagnóstico que la sostiene, el plan en cuatro ejes, "
                    "los números con sus supuestos, los objetivos como cuadro de mando y los riesgos. Luego las tres lecciones, cada una unida a un "
                    "hecho de Veritas.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Diferenciarse por <b>impacto verificado y conocimiento</b>, no por la etiqueta "
                    "ecológica: ser la cadena donde cada producto se puede demostrar, crecer de forma selectiva en España y volver a ganar dinero, "
                    "con cuatro años de objetivos con fecha.</p>"
                    "<p><b>Diagnóstico</b>: un sector en crecimiento pero menos atractivo (generalistas, clientes sensibles al precio), un dilema "
                    "en la BCG, una ventaja que está en la confianza, los proveedores y la cultura, y pérdidas en 2021.</p>"
                    "<p><b>El plan, en cuatro ejes</b>:</p><ol>"
                    "<li><b>Oferta</b>: de ecológica a regenerativa y trazable; más marca propia; el personal como asesor.</li>"
                    "<li><b>Canales</b>: omnicanal completa (identidad de cliente, aplicación, suscripciones) y después un ecosistema de "
                    "alimentación saludable.</li>"
                    "<li><b>Proveedores</b>: contratos a largo plazo con productores clave que pasen a la agricultura regenerativa (cuasi "
                    "integración) y un ciclo de compost.</li>"
                    "<li><b>Crecimiento</b>: penetración de mercado en Cataluña y desarrollo de mercado selectivo en algunas ciudades españolas "
                    "(Ansoff), tres aperturas al año y ninguna más hasta que se recuperen los márgenes.</li></ol>"
                    "<h4>Los números</h4><p>El caso no da cifras posteriores a 2021; el plan supone ventas en 2025 al nivel de 2020 y explica cada "
                    "supuesto.</p>" + WORK(
                        STEP("Ventas por tienda", "Ventas de 2020 entre las tiendas de 2020.", calc=["Ventas por tienda: 106 / 77 = 1,38 M€"]),
                        STEP("Aperturas y su coste", "Tres tiendas al año durante cuatro años, al punto medio de 300.000–500.000 €.",
                             calc=["Tiendas nuevas: 3 × 4 = 12 tiendas", "Inversión en tiendas: 12 × 0,4 = 4,8 M€"]),
                        STEP("Ventas de las tiendas nuevas", "Se supone que cada tienda nueva llega a la media cuando madura.",
                             calc=["Ventas de las tiendas nuevas: 12 × 1,38 = 16,6 M€"]),
                        STEP("Ventas del negocio actual", "Tiendas y online creciendo un 4% al año durante cuatro años, un factor de 1,17.",
                             calc=["Negocio actual en 2029: 106 × 1,17 = 124,0 M€"]),
                        STEP("Ventas y beneficio en 2029", "Se suman las dos; objetivo de un 3% de margen operativo cuando el plan madure.",
                             calc=["Ventas en 2029: 124,0 + 16,6 = 140,6 M€", "Beneficio operativo en 2029: 140,6 × 3% = 4,2 M€"],
                             r="Unos 141 M€ de ventas y 4 M€ de beneficio operativo, frente a pérdidas en 2021; 4,8 M€ de inversión en tiendas más la "
                               "inversión digital, financiadas con la caja de las operaciones y deuda.")) +
                    "<h4>Objetivos para 2029 (cuadro de mando integral)</h4>" + T([
                        ["Financiera", "Volver a ganar dinero creciendo", "Ventas de 106 a 141 M€; margen operativo de pérdidas a un 3%"],
                        ["Clientes", "Líder de confianza de los especialistas", "Cuota de la distribución especializada del 9,5% al 12%; 60% de las ventas de clientes identificados"],
                        ["Procesos", "Una oferta demostrable y regenerativa", "30% del producto fresco de fincas regenerativas; toda la marca propia trazable"],
                        ["Aprendizaje e impacto", "Un impacto que sigue subiendo", "Puntuación B Corp de 97,6 a 110 (recertificaciones de 2026 y 2029); área de clientes de 2,8 a 8"],
                    ], ["Perspectiva", "Objetivo", "Indicador y meta"]) +
                    "<p><b>Riesgos e hitos</b>: si en 2026 no crecen las ventas de las tiendas existentes, parar las aperturas y centrarse en el "
                    "margen; si el programa de fidelización no llega al 40% de las ventas en 2027, revisar el plan digital; revisión anual con el "
                    "consejo.</p>"
                    "<h4>8.2 Tres lecciones de la sesión de Ferrovial</h4><p>La charla no está en el material disponible para esta página, así "
                    "que las lecciones deben salir de tus apuntes. Una buena respuesta nombra cada lección y la une a un hecho de Veritas. Tres "
                    "lecciones que los grandes grupos suelen presentar sobre sostenibilidad, y cómo se aplican:</p><ol>"
                    "<li><b>Empezar por la materialidad</b>: centrarse en los pocos temas que importan al negocio y a sus grupos de interés. Para "
                    "Veritas: suelo, tóxicos, residuos y envases, no todo.</li>"
                    "<li><b>Objetivos medibles, con fecha y ligados al dinero</b>: objetivos climáticos basados en la ciencia, retribución de los "
                    "directivos y financiación ligadas a ellos. Para Veritas: objetivos B Corp y regenerativos con fecha, unidos al bonus de los "
                    "directivos.</li>"
                    "<li><b>Verificación y transparencia</b>: una memoria integrada verificada como respuesta al escepticismo. Para Veritas: la "
                    "mejor arma contra el greenwashing.</li></ol>"),
    ],
)

CASES = [VERITAS]
