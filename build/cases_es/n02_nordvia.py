"""Caso nuevo de estilo examen qz-n02, Nordvía Bikes: un fabricante vasco de bicicletas eléctricas que tiene que salir fuera. El
enunciado sigue el formato del caso de clase (Termoibérica) y las ocho preguntas siguen el examen final del curso pasado (Veritas).
Empresa, personas y cifras ficticias."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

NORDVIA = dict(
    id="qz-n02", kind="new", order=2,
    title="Nordvía Bikes: de Vitoria a Europa",
    toc="Nordvía Bikes",
    top=[9, 3, 4, 8, 10],
    meta="Estrategia internacional, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Bicicletas eléctricas", type="Estrategia internacional",
              brief="Un fabricante vasco de bicicletas eléctricas con baterías propias ve estancarse su mercado y caer su margen tras un "
                    "piloto fallido en Francia. El consejo quiere un 35 % de ingresos de fuera en 2030.",
              ask="¿En qué mercados entrar, en qué orden y con qué modo de entrada, y cómo debe Nordvía ejecutar el plan?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Nordvía Bikes, caso docente ficticio",
             title="Nordvía Bikes: de Vitoria a Europa", sub="Caso sobre estrategia internacional y crecimiento"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final "
           "del curso pasado.",
    context=[
        "<h4>1. Nordvía Bikes: de Vitoria a Europa</h4>",
        "<p>Nordvía Bikes S.L. diseña y monta bicicletas eléctricas en Vitoria-Gasteiz (Álava). La fundó en 2013 Josu Arana, un ingeniero "
        "electrónico que había pasado doce años diseñando sistemas de baterías para un proveedor vasco de automoción. Su apuesta era sencilla: el "
        "punto débil de una bicicleta eléctrica no era el cuadro ni el motor, sino la batería, que perdía autonomía a los dos o tres inviernos y "
        "que casi todas las marcas compraban hecha en Asia. En 2026 Nordvía vendió 64.000 "
        "bicicletas, facturó 96 millones de euros con 280 empleados y tenía en torno al 19 % del mercado español. Desde 2022 la dirige Ane "
        "Garmendia, ingeniera industrial que pasó nueve años como consultora de estrategia, dos de ellos en Lyon, antes de llegar como consejera "
        "delegada.</p>",
        "<p>La ventaja de Nordvía tiene tres piezas. La primera es la batería: la empresa diseña sus propios packs y su software de gestión, "
        "compra las celdas a dos fabricantes coreanos y monta los packs en Vitoria. Sus packs conservan el 80 % de la capacidad tras 1.000 "
        "cargas, frente a 600 o 700 de media en el mercado, y desde 2020 Nordvía ofrece una <b>garantía de cinco años en la batería</b>, cuando "
        "lo habitual en el sector son dos. La segunda es la red de tiendas: 420 tiendas de bicicletas independientes en España y Portugal venden "
        "el 85 % de sus bicicletas, ganan un margen de alrededor del 40 % sobre un precio de venta al público de unos 2.500 euros y reciben "
        "formación dos veces al año en Vitoria para diagnosticar y reparar la batería. Una reparación en garantía tarda de media cuatro días "
        "laborables. La tercera es Nordvía Connect, una aplicación lanzada en 2021 que lee la batería y muestra la autonomía, el estado de la "
        "batería y la posición de la bicicleta si la roban. Los cuadros llegan de dos fabricantes taiwaneses y los motores de un proveedor "
        "alemán; la planta de Vitoria, con capacidad para 90.000 bicicletas al año, lo monta todo.</p>",
        "<p>La gama tiene tres familias (Anexo 1). Las urbanas, el producto original, son casi dos tercios de las unidades; las de trekking, "
        "para rutas largas, llegaron en 2018, y las de carga, para familias y mensajeros, en 2022. El servicio de baterías y los recambios, "
        "vendidos a través de las tiendas a las 240.000 Nordvía que circulan, suman otros 2 millones al año.</p>",
        "<p>La familia Arana tiene el 60 % del capital. Ekialde Capital, un fondo de inversión regional, compró el otro 40 % en 2021 para "
        "financiar la línea de baterías, y su periodo de inversión termina en 2031. El consejo tiene cinco miembros: Josu Arana como presidente, "
        "su hermana Miren, Ane Garmendia y dos consejeros nombrados por el fondo, entre ellos Íñigo Lasa.</p>",
        "<h4>2. Un mercado que dejó de crecer</h4>",
        "<p>La pandemia duplicó el mercado español de bicicletas eléctricas entre 2019 y 2022. Después se frenó. En 2023 y 2024 las tiendas se "
        "quedaron con demasiado stock y lo liquidaron con fuertes descuentos; las marcas asiáticas empezaron a vender por internet, directamente "
        "al consumidor, a precios en torno a un 30 % por debajo de Nordvía; y las ayudas autonómicas a la compra "
        "se recortaron o desaparecieron. El mercado español se quedó en unas 300.000 bicicletas al año, y la "
        "asociación del sector prevé que crezca solo un 2 % anual hasta 2030. Las urbanas, el núcleo de Nordvía, retroceden ligeramente; el único "
        "segmento que sigue creciendo con fuerza es el de carga, un 12 % al año, liderado por marcas holandesas y alemanas.</p>",
        "<p>También se volvió más difícil ganar dinero. Las tres mayores marcas, Nordvía entre ellas, tienen el 38 % del mercado español; el "
        "resto se lo reparten más de sesenta marcas. Una tienda típica trabaja con seis u ocho marcas y empuja la que mejor margen le da cada temporada. Por el lado de los "
        "proveedores, dos fabricantes alemanes hacen la mayoría de los motores centrales que se venden en Europa, y en 2023 ambos subieron sus "
        "precios un 12 %. Las celdas se compran en mercados globales y su precio sigue al del automóvil. Los compradores comparan precios en "
        "internet, y muchos se plantean una bicicleta convencional, un patinete eléctrico o la bicicleta pública antes de gastarse 2.500 "
        "euros.</p>",
        "<p>Nordvía mantuvo su cuota, pero la pagó. Su ingreso medio por bicicleta se quedó en 1.500 euros mientras subían los costes, el margen "
        "operativo cayó del 9,0 % en 2024 al 5,2 % en 2026 y el plan de 2026, de 78.000 bicicletas, se incumplió en un 18 % (Anexo 1). La planta "
        "trabajó al 71 % de su capacidad. «No perdemos clientes frente a nadie en concreto», dijo Ane Garmendia al consejo en octubre de 2026. "
        "«Perdemos margen frente a todos».</p>",
        "<p><b>Regulación.</b> Desde febrero de 2027 el reglamento europeo de baterías exige que cada batería de bicicleta eléctrica vendida en "
        "la Unión lleve un pasaporte digital con su origen, composición y estado de salud, y hace a los productores responsables de recoger y "
        "reciclar las baterías que ponen en el mercado. A partir de 2028, unos 18.000 packs de Nordvía llegarán cada año al final de su vida, y "
        "la empresa aún no tiene socio de reciclaje. El director de ingeniería, Gorka Etxebarria, ha propuesto reacondicionar en Vitoria los "
        "packs usados con celdas nuevas y venderlos a 350 euros, frente a 650 de un pack nuevo; Nordvía Connect ya conoce el estado de cada "
        "batería conectada.</p>",
        "<p><b>Nordvía Care.</b> En febrero de 2026 Nordvía lanzó un piloto en Euskadi: por 12 euros al mes, el suscriptor recibe seguimiento "
        "de la batería, seguro antirrobo, una revisión anual en la tienda y una batería de recambio a mitad de precio cuando acaba la garantía. "
        "A los nueve meses se habían suscrito 1.800 ciclistas, de unos 9.000 usuarios activos de Connect en la región (Anexo 2). En España y "
        "Portugal, 52.000 ciclistas usan la aplicación con regularidad. Las tiendas están divididas: a algunas les gustan las visitas extra al "
        "taller; otras sospechan que Nordvía quiere venderles directamente a sus clientes.</p>",
        "<p>En junio de 2026 el consejo aprobó un nuevo objetivo: <b>que en 2030 el 35 % de los ingresos proceda de fuera de España y "
        "Portugal</b>, frente al 3 % de 2026. Josu Arana lo resumió en una frase: «O crecemos fuera, o dentro de diez años seremos el proveedor "
        "de baterías de otro».</p>",
        "<h4>3. Un piloto que salió mal y tres mercados sobre la mesa</h4>",
        "<p>Nordvía ya lo había intentado. En marzo de 2025, sin un plan formal, el director comercial, Koldo Urrutia, empezó a vender en el "
        "suroeste de Francia: dos comerciales españoles que viajaban desde Vitoria captaron 38 tiendas entre Bayona y Burdeos. En 2026 Francia compró 1.900 bicicletas, unos 2,9 millones de euros, todo el 3 % que Nordvía factura "
        "fuera. Cuando la consejera delegada revisó el piloto en noviembre de 2026, vio que los problemas tenían poco que ver con el producto.</p>",
        "<p><b>Estructura.</b> El piloto no tenía dueño. Koldo Urrutia lo llevaba en el tiempo que le dejaban España y Portugal, y los dos "
        "comerciales le reportaban a él. Las decisiones de precios, stock y servicio se tomaban en Vitoria en la reunión comercial semanal de "
        "España, donde Francia era el último punto del orden del día.</p>",
        "<p><b>Sistemas.</b> Los comerciales cobraban por unidades vendidas, como sus compañeros españoles, y daban descuentos de hasta el 15 % "
        "para captar tiendas. No había stock de baterías en Francia: cada batería en garantía viajaba a Vitoria por mensajería y volvía, y una "
        "reparación tardaba 19 días laborables en Francia frente a cuatro en España. La aplicación y los manuales estaban solo en castellano e "
        "inglés. El informe mensual mostraba unidades y facturación; nadie medía plazos de reparación ni satisfacción de las tiendas fuera de "
        "España.</p>",
        "<p><b>Personal y habilidades.</b> Las tiendas francesas fueron invitadas a las formaciones de Vitoria, impartidas en castellano; "
        "acudieron cuatro. Nadie en el equipo directivo, salvo la consejera delegada, ha trabajado fuera; solo ella y un ingeniero hablan "
        "francés, y nadie habla alemán. A finales de 2026, 11 de las 38 tiendas francesas habían dejado de hacer pedidos.</p>",
        "<p><b>Estilo y valores compartidos.</b> Nordvía es una empresa de ingenieros que confían en lo que pueden medir y deciden en Vitoria. "
        "Con las tiendas españolas funciona porque la relación es personal y la planta está a unas horas en furgoneta. «Para nosotros, Nordvía "
        "era un nombre en un albarán», le dijo a la consejera delegada un tendero de Pau.</p>",
        "<p>El equipo de estrategia, dirigido por la directora financiera, Leire Zubiaurre, seleccionó tres países para un plan en serio.</p>",
        "<p><b>Francia.</b> El gran mercado más cercano: 750.000 bicicletas eléctricas al año, con un crecimiento del 8 %, ciudades que invierten "
        "mucho en carriles bici y tiendas que funcionan de forma muy parecida a las españolas. Hay dos vías de entrada. Cyclodis, un distribuidor "
        "nacional exclusivo con sede en Lyon que ya lleva once marcas, se quedaría con las tiendas del piloto y pide un margen del 25 % y una "
        "flota de demostración pagada por Nordvía. La alternativa es abrir una filial comercial propia en Lyon, con un centro de servicio y stock "
        "de baterías, y captar tiendas una a una (Anexo 2).</p>",
        "<p><b>Alemania.</b> El mayor mercado de Europa, 2 millones de unidades al año, y el más exigente: los compradores hacen distancias "
        "largas, dominan el trekking y la carga, las tiendas son profesionales y fieles a unas pocas marcas alemanas fuertes, y el nivel de "
        "servicio es alto. Klaus Hainbach, de 67 años, dueño de Hainbach Rad, una marca familiar de bicicletas eléctricas de trekking y carga de "
        "Kassel, ha ofrecido vender el 100 % de la empresa por 14 millones de euros porque no tiene sucesor. Hainbach vende 7.300 bicicletas al "
        "año a través de 160 tiendas, con 22 millones de ventas, un EBITDA de 1,4 millones, 60 empleados y una planta de montaje para 12.000 "
        "bicicletas. Compra sus baterías a un proveedor alemán.</p>",
        "<p><b>México.</b> El favorito del fundador: el mismo idioma, una clase media creciente en Monterrey y Guadalajara y un mercado que crece "
        "un 15 % anual desde una base pequeña. Pero las bicicletas eléctricas se venden a la mitad del precio europeo, hay pocos carriles bici, "
        "el robo es una gran preocupación, la bicicleta terminada importada de la UE paga un arancel del 20 % (5 % los componentes) y el producto "
        "necesita su propia certificación. Grupo Ferraz, un ensamblador de motos de Monterrey, propone una licencia: montaría y vendería "
        "bicicletas Nordvía, pagaría un canon del 6 % sobre sus ventas y tendría acceso al software de la batería. Ferraz prevé vender 8.000 "
        "bicicletas en su tercer año a 1.100 euros cada una a sus tiendas.</p>",
        T([
            ["Mercado de bicicletas eléctricas (miles de unidades al año)", "300", "750", "2.000", "120"],
            ["Crecimiento previsto 2026–2030 (% anual)", "2 %", "8 %", "3 %", "15 %"],
            ["Precio medio de venta al público (€)", "2.400", "2.600", "3.000", "1.300"],
            ["PIB por habitante (miles de €)", "32", "41", "50", "12"],
            ["Cuota de las tres mayores marcas", "38 %", "35 %", "45 %", "30 %"],
            ["Tipo principal de bicicleta vendida", "Urbana", "Urbana", "Trekking y carga", "Urbana, precio de entrada"],
            ["Idioma", "Español", "Francés", "Alemán", "Español"],
            ["Distancia desde Vitoria", "–", "900 km, 2 días en camión", "1.700 km, 3 días en camión", "9.300 km, 5 semanas en barco"],
            ["Arancel a la bicicleta terminada desde España", "–", "0 % (UE)", "0 % (UE)", "20 % (componentes 5 %)"],
            ["Normas de producto", "Norma UE", "Norma UE", "Norma UE, exigencias de servicio", "Certificación propia, de 4 a 6 meses"],
            ["Notoriedad de la marca Nordvía", "41 %", "4 %", "1 %", "2 %"],
        ], ["", "España (casa)", "Francia", "Alemania", "México"], num=(1, 2, 3, 4)),
        "<p>Nordvía tiene 9 millones de euros en caja, y su banco, que la financia desde 2013, le prestaría hasta 15 millones más con la "
        "garantía de la planta de Vitoria.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo se reúne en Vitoria el 20 de enero de 2027. Josu Arana quiere empezar por México: «Hablan nuestro idioma y el mercado "
        "crece un 15 %. Europa está llena de marcas». Íñigo Lasa, por el fondo, prefiere comprar Hainbach y «hacerse con Alemania de un golpe», "
        "pensando en la salida del fondo en 2031. Leire Zubiaurre advierte de que la empresa tiene 9 millones en caja y un margen del 5 %. Koldo "
        "Urrutia dice que Nordvía «sabe de tiendas, pero solo de las españolas», y Gorka Etxebarria se niega a entregar el software de la "
        "batería a un ensamblador de motos. Ane Garmendia tiene que llevar una propuesta en cuatro partes:</p>",
        "<ol><li>Un diagnóstico: cuánto atractivo le queda al mercado ibérico, en qué descansa de verdad la ventaja de Nordvía y qué parte de "
        "ella puede viajar.</li>"
        "<li>Una elección de mercados, un orden de entrada y un modo de entrada para cada uno, con las cifras que lo justifican.</li>"
        "<li>Un plan para ejecutarlo: quién dirige el negocio internacional, con qué organización y qué personas, y qué papel juegan Nordvía "
        "Connect, Nordvía Care y el reglamento de baterías.</li>"
        "<li>El objetivo para 2030 y los indicadores con los que el consejo seguirá el plan trimestre a trimestre.</li></ol>",
        "<p>El objetivo del 35 % se fijó antes de que nadie hiciera las cuentas. Ane quiere llegar con una cifra que el consejo pueda creerse, y "
        "sabe que el piloto francés será lo primero que saquen los consejeros del fondo.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Nordvía en cifras, de 2024 a 2026, y su gama en 2026",
             html=T([
                 ["Bicicletas vendidas (miles)", "70", "66", "78", "64"],
                 ["Ingresos (M€)", "101,5", "97,0", "117,0", "96,0"],
                 ["Ingreso medio por bicicleta (€)", "1.450", "1.470", "1.500", "1.500"],
                 ["Margen operativo (EBIT)", "9,0 %", "6,5 %", "10,0 %", "5,2 %"],
                 ["Capacidad de la planta utilizada (de 90.000 bicicletas)", "78 %", "73 %", "87 %", "71 %"],
                 ["Ingresos de fuera de España y Portugal", "2 %", "3 %", "4 %", "3 %"],
             ], ["", "2024", "2025", "Plan 2026", "Real 2026"], num=(1, 2, 3, 4)) +
             "<p><b>La gama en 2026 (España y Portugal)</b></p>" +
             T([
                 ["Urbana", "42.000", "56,7", "−2 %", "25 %", "15 %"],
                 ["Trekking", "15.000", "24,0", "2 %", "15 %", "22 %"],
                 ["Carga", "7.000", "13,3", "12 %", "10 %", "20 %"],
                 ["Servicio de baterías y recambios", "–", "2,0", "12 %", "–", "–"],
                 ["Total", "64.000", "96,0", "2 % (todo el mercado)", "19 %", ""],
             ], ["Familia", "Bicicletas", "Ingresos (M€)", "Crecimiento del segmento 2026–2030 (% anual)", "Cuota de Nordvía en el segmento",
                 "Cuota del mayor rival"], num=(1, 2, 3, 4, 5))),
        dict(title="Anexo 2. Las opciones en cifras",
             html="<p><b>Francia: flujos de caja para Nordvía (M€) y bicicletas vendidas por año (el año 0 es el inicio de 2027; el año 1, "
                  "2027)</b></p>" +
             T([
                 ["Distribuidor exclusivo: flujo de caja", "−0,2", "0,4", "0,6", "0,7", "0,8", "0,8"],
                 ["Distribuidor exclusivo: bicicletas", "–", "3.000", "4.000", "5.000", "5.500", "6.000"],
                 ["Filial comercial propia: flujo de caja", "−2,0", "−0,4", "0,6", "1,4", "2,0", "2,4"],
                 ["Filial comercial propia: bicicletas", "–", "2.500", "4.500", "6.500", "9.000", "11.000"],
                 ["Factor de descuento al 10 %", "1,000", "0,909", "0,826", "0,751", "0,683", "0,621"],
             ], ["Año", "0", "1", "2", "3", "4", "5"], num=(1, 2, 3, 4, 5, 6)) +
             "<p><b>Alemania y México</b></p>" +
             T([
                 ["Hainbach Rad: precio pedido por el 100 %", "14 M€"],
                 ["Hainbach Rad: ventas, EBITDA, bicicletas", "22 M€, 1,4 M€, 7.300 bicicletas"],
                 ["Hainbach Rad: tiendas, plantilla, capacidad de planta", "160 tiendas, 60 empleados, 12.000 bicicletas"],
                 ["Operaciones recientes en el sector europeo de la bicicleta", "De 6 a 8 veces el EBITDA"],
                 ["Licencia a Grupo Ferraz: canon", "6 % de las ventas de bicicletas Nordvía de Ferraz"],
                 ["Grupo Ferraz: ventas previstas en el año 3", "8.000 bicicletas a 1.100 € a sus tiendas"],
             ], ["Concepto", "Cifra"]) +
             "<p><b>Piloto de Nordvía Care, Euskadi, de febrero a octubre de 2026</b></p>" +
             T([
                 ["Suscriptores a los nueve meses", "1.800"],
                 ["Usuarios activos de Connect en la región", "9.000"],
                 ["Cuota mensual por suscriptor", "12 €"],
                 ["Coste mensual de servir a un suscriptor (seguro, revisión, plataforma)", "7 €"],
                 ["Coste de captar un suscriptor (marketing e incentivo a la tienda)", "40 €"],
                 ["Suscriptores que se dan de baja cada mes", "2,5 %"],
             ], ["Concepto", "Cifra"])),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, diciembre de 2026)",
             html=T([
                 ["Íñigo Lasa, consejero nombrado por Ekialde Capital", "Hainbach nos da mañana 160 tiendas alemanas. Construir eso nosotros "
                  "lleva diez años, y no tenemos diez años."],
                 ["Gorka Etxebarria, director de ingeniería", "El software de la batería es la joya de la corona. No lo quiero en un taller de "
                  "motos de Monterrey. Y el reglamento llega, nos guste o no."],
                 ["Koldo Urrutia, director comercial", "Sabemos ganarnos a un tendero español. No sé cómo ganarme a uno alemán, y no perdonan "
                  "una bicicleta que se pasa tres semanas en el taller."],
                 ["Klaus Hainbach, dueño de Hainbach Rad", "Mis tiendas son fieles a mí y a Hainbach. Nunca han oído hablar de Nordvía. Me "
                  "quedaría dos años para el traspaso, no más."],
             ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Nordvía en España y Portugal, en 2027: <b>1.1</b> Para evaluar la "
                  "situación competitiva del sector ibérico de la bicicleta eléctrica, identifica el modelo más adecuado de los vistos en el "
                  "curso, explícalo y aplícalo, concluyendo sobre el atractivo del sector para una empresa como Nordvía (35%). <b>1.2</b> "
                  "Identifica la estrategia competitiva que sigue Nordvía desde 2013 y apóyala con evidencias y cifras del caso (30%). <b>1.3</b> "
                  "Define qué barreras de entrada protegen la posición de Nordvía en casa y cuáles puede llevarse fuera (35%).",
             answer="<h4>Estructura</h4><p>Tres partes con pesos 35/30/35: las cinco fuerzas de Porter con un veredicto; la estrategia "
                    "genérica con evidencias y la diferencia de precio que tiene que defender; las barreras, separando las que se quedan en "
                    "Iberia de las que viajan.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican la rentabilidad a largo plazo que permite "
                    "un sector: rivalidad, amenaza de entrada, sustitutivos y poder de negociación de clientes y de proveedores. Cuanto más "
                    "fuertes, menos beneficio queda. Sector: <b>bicicletas eléctricas vendidas en España y Portugal</b>, unas 300.000 al año que "
                    "crecen un 2 %.</p>" + WORK(
                        STEP("El beneficio perdido", "El beneficio operativo es el margen por los ingresos (Anexo 1).",
                             f="beneficio operativo = margen operativo × ingresos",
                             calc=["2024: 0,090 × 101,5 = 9,1 M€",
                                   "2026: 0,052 × 96 = 5,0 M€",
                                   "variación: 5,0 / 9,1 − 1 = −45%"],
                             r="Casi la mitad del beneficio operativo desapareció en dos años con la misma cuota."),
                        STEP("El precio en internet", "Las marcas asiáticas venden en internet un 30 % por debajo de los 2.500 € de Nordvía.",
                             calc=["precio en internet: 2.500 × 0,70 = 1.750 €",
                                   "prima de Nordvía: 2.500 / 1.750 − 1 = 43%"])) +
                    "<ul><li><b>Rivalidad: alta.</b> Más de sesenta marcas, las tres mayores solo el 38 %, un mercado que crece un 2 % al año, "
                    "liquidaciones de stock y descuentos desde 2023.</li>"
                    "<li><b>Amenaza de entrada: alta.</b> Las marcas asiáticas entran por internet, directas al consumidor, sin red de tiendas "
                    "y un 30 % más baratas.</li>"
                    "<li><b>Sustitutivos: media.</b> Bicicletas convencionales, patinetes eléctricos y bicicleta pública, que el comprador "
                    "compara antes de gastarse 2.500 €.</li>"
                    "<li><b>Poder de los clientes: alto.</b> Las tiendas llevan seis u ocho marcas y empujan la de mejor margen; el consumidor "
                    "compara precios en internet.</li>"
                    "<li><b>Poder de los proveedores: alto en motores</b> (dos fabricantes alemanes, +12 % en 2023), medio en celdas (precios "
                    "globales), bajo en cuadros (varios fabricantes taiwaneses).</li></ul>"
                    "<p class=\"reco\">Veredicto: un sector <b>maduro y poco atractivo</b>. Todas las fuerzas son medias o altas, y el "
                    "resultado se ve en las cuentas de Nordvía: beneficio un 45 % menor con la cuota intacta. El crecimiento tiene que venir "
                    "de otro sitio.</p>"
                    "<h4>1.2 Estrategia: diferenciación</h4><p>Nordvía sigue una estrategia de <b>diferenciación amplia</b> (ruta 4 del reloj "
                    "de Bowman): un producto mejor a un precio superior, vendido en urbana, trekking y carga.</p><ul>"
                    "<li><b>Producto único</b>: packs propios que conservan el 80 % de capacidad tras 1.000 cargas, frente a 600 o 700.</li>"
                    "<li><b>Promesa única</b>: cinco años de garantía en la batería frente a los dos habituales, respaldados por 420 tiendas "
                    "formadas y reparaciones en cuatro días.</li>"
                    "<li><b>Precio superior</b>: 2.500 € frente a 1.750 € en internet, una prima del 43 %.</li>"
                    "<li><b>Capa de servicio</b>: la aplicación Connect, con estado de la batería y localización antirrobo.</li></ul>"
                    "<p>El riesgo: el ingreso por bicicleta está estancado en 1.500 € mientras suben los costes, así que la prima ya no se cobra "
                    "entera. Si Nordvía rebaja precios, se desliza hacia el centro del reloj de Bowman, donde nadie paga por la diferencia.</p>"
                    "<h4>1.3 Barreras de entrada</h4>" + T([
                        ["420 tiendas formadas, reparaciones en cuatro días", "Alta en casa", "No: hay que reconstruirla (piloto francés: 19 días)"],
                        ["Diseño y software de la batería", "Alta", "Sí: el mismo producto en todas partes"],
                        ["Garantía de cinco años", "Alta, si hay servicio", "Solo con servicio y stock locales"],
                        ["Notoriedad del 41 % en España", "Media", "No: 4 % en Francia, 1 % en Alemania, 2 % en México"],
                        ["Parque de 240.000 bicicletas y datos de Connect", "Media, creciente", "En parte: la aplicación viaja, el parque no"],
                    ], ["Barrera", "Fuerza en Iberia", "¿Viaja?"]) +
                    "<p class=\"reco\">La tecnología viaja; la red de tiendas, la marca y el servicio, no. Fuera, Nordvía será un recién "
                    "llegado frente a las mismas barreras que la protegen en casa, así que su modo de entrada tiene que comprar o construir "
                    "deprisa el servicio y la red.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="VRIO y cadena de valor: qué puede llevarse Nordvía fuera",
             stem="Teniendo en cuenta los recursos de Nordvía y la forma en que crea valor: <b>2.1</b> Describe la cadena de valor de Nordvía e "
                  "identifica las actividades en las que crea más valor (30%). <b>2.2</b> Aplica el modelo VRIO a sus principales recursos y "
                  "capacidades y concluye cuáles le dan una ventaja competitiva sostenible (40%). <b>2.3</b> Explica cuáles de esas ventajas "
                  "pueden viajar a Francia, Alemania y México y cuáles hay que reconstruir en cada país, usando el piloto francés como "
                  "evidencia (30%).",
             answer="<h4>Estructura</h4><p>La cadena de valor actividad por actividad, después una tabla VRIO con un veredicto por recurso, "
                    "y al final qué viaja, con las cifras del piloto.</p>"
                    "<h4>2.1 Cadena de valor</h4><p>La cadena de valor de Porter divide la empresa en actividades primarias (logística de "
                    "entrada, operaciones, logística de salida, marketing y ventas, servicio) y de apoyo (infraestructura, personas, "
                    "tecnología, compras). El margen sale de las actividades que se hacen mejor o más barato que los rivales.</p><ul>"
                    "<li><b>Desarrollo tecnológico</b>: packs de batería y software de gestión diseñados en casa. <b>Más valor.</b></li>"
                    "<li><b>Compras</b>: celdas coreanas, cuadros taiwaneses, motores alemanes; sin ventaja, y débil frente a los fabricantes "
                    "de motores.</li>"
                    "<li><b>Operaciones</b>: montaje de packs y bicicletas en Vitoria, capacidad de 90.000, usada al 71 %.</li>"
                    "<li><b>Marketing y ventas</b>: 420 tiendas (85 % de las bicicletas) y la web (15 %).</li>"
                    "<li><b>Servicio</b>: garantía de cinco años, formación de tiendas dos veces al año, reparaciones en cuatro días, Connect. "
                    "<b>Más valor</b>, junto con la batería: es lo que permite cobrar un 43 % más que las marcas de internet.</li></ul>"
                    "<h4>2.2 VRIO</h4><p>Un recurso da una ventaja sostenible solo si es Valioso, Raro, difícil de Imitar y la empresa está "
                    "Organizada para explotarlo.</p>" + T([
                        ["Diseño y software de la batería", "Sí", "Sí", "Sí: doce años de saber hacer", "Sí", "Ventaja sostenible"],
                        ["Garantía de cinco años", "Sí", "Sí", "La promesa se copia, el coste de cumplirla no", "Sí en Iberia", "Sostenible mientras la batería sea mejor"],
                        ["Red de tiendas formadas", "Sí", "Sí", "Difícil: años de relación", "Sí en Iberia, no fuera", "Sostenible en casa"],
                        ["Planta de Vitoria", "Sí", "No", "No", "Sí", "Paridad competitiva"],
                        ["Datos de Connect de 52.000 ciclistas", "Sí", "Sí", "Difícil", "No: apenas se usan", "Ventaja sin explotar"],
                    ], ["Recurso", "V", "R", "I", "O", "Resultado"]) +
                    "<p class=\"reco\">La ventaja sostenible es la <b>combinación</b> de una batería mejor y una red de servicio que respalda la "
                    "garantía. Cada una por separado se puede igualar: un rival puede prometer cinco años, pero no cumplirlos sin las dos.</p>"
                    "<h4>2.3 Qué viaja</h4>" + WORK(
                        STEP("El piloto en cifras", "Tiendas perdidas y plazo de reparación en Francia frente a España.",
                             calc=["tiendas perdidas: 11 / 38 = 29%",
                                   "plazo: 19 / 4 = 4,75 veces más largo"],
                             r="Casi un tercio de las tiendas se fue y las reparaciones tardaron casi cinco veces más.")) +
                    "<ul><li><b>Viaja</b>: la batería, el software y la gama (la misma norma UE en Francia y Alemania).</li>"
                    "<li><b>Hay que reconstruir</b>: la red de tiendas, la formación, un stock local de baterías y capacidad de reparación, el "
                    "idioma de la aplicación y los manuales. En Francia la garantía se volvió una debilidad: cinco años de promesa con "
                    "reparaciones de 19 días.</li>"
                    "<li><b>México</b>: ni siquiera el producto viaja bien (mitad de precio, certificación propia, robos).</li></ul>"
                    "<p class=\"reco\">Nordvía solo debe entrar donde pueda reconstruir la mitad de servicio de su ventaja, con modos de "
                    "entrada que le den control sobre el servicio: el piloto demuestra que exportar solo la batería destruye la promesa.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Matriz BCG, ciclo de vida del sector y Ansoff",
             stem="Una buena herramienta para entender la gama de Nordvía es la matriz BCG de crecimiento y cuota de mercado, que puede "
                  "relacionarse con el ciclo de vida del sector. Con el Anexo 1: <b>3.1</b> Sitúa las tres familias de bicicletas de Nordvía en "
                  "la matriz BCG, calculando su cuota de mercado relativa, y explica qué debe hacer cada una con su caja (40%). <b>3.2</b> "
                  "Identifica la etapa del ciclo de vida del sector ibérico de la bicicleta eléctrica y qué implica para Nordvía (25%). "
                  "<b>3.3</b> Usa la matriz de Ansoff para clasificar las opciones de crecimiento de Nordvía (Francia, Alemania, México, carga, "
                  "Nordvía Care, baterías reacondicionadas) y di cuáles debe priorizar (35%).",
             answer="<h4>Estructura</h4><p>Primero las cuotas relativas, después la matriz con un papel para cada familia; la etapa del "
                    "ciclo de vida con evidencias; una tabla de Ansoff y un orden de prioridad.</p>"
                    "<h4>3.1 La matriz BCG</h4><p>La matriz BCG sitúa cada negocio según el crecimiento del mercado (eje vertical; el corte "
                    "habitual es el 10 % anual) y la cuota de mercado relativa (eje horizontal; cuota propia entre la del mayor rival, corte en "
                    "1). Las Estrellas (alto, alto) necesitan caja para mantenerse; las Vacas lecheras (crecimiento bajo, cuota alta) la "
                    "generan; los Dilemas (crecimiento alto, cuota baja) la necesitan para llegar a Estrellas o deben abandonarse; los Perros "
                    "(bajo, bajo) se mantienen o se cierran.</p>" + WORK(
                        STEP("Cuota de mercado relativa", "Cuota de Nordvía en cada segmento entre la cuota de su mayor rival (Anexo 1).",
                             f="cuota relativa = cuota propia ÷ cuota del mayor rival",
                             calc=["urbana: 25 / 15 = 1,67",
                                   "trekking: 15 / 22 = 0,68",
                                   "carga: 10 / 20 = 0,50"]),
                        STEP("Peso en los ingresos", "Ingresos de cada familia sobre el total de 96 M€.",
                             calc=["urbana: 56,7 / 96 = 59%",
                                   "trekking: 24,0 / 96 = 25%",
                                   "carga: 13,3 / 96 = 14%"])) +
                    T([
                        ["Urbana", "−2 %", "1,67", "Vaca lechera", "Ordeñar: defender cuota y margen, sin grandes inversiones; financia al resto"],
                        ["Trekking", "2 %", "0,68", "Perro", "Mantener por su caja; solo es estratégica con Alemania (Hainbach)"],
                        ["Carga", "12 %", "0,50", "Dilema", "Invertir de forma selectiva para doblar la cuota, o aliarse; aquí está el crecimiento"],
                    ], ["Familia", "Crecimiento", "Cuota relativa", "Cuadrante", "Papel de su caja"]) +
                    "<p class=\"reco\">Una cartera equilibrada pero envejecida: el 59 % de los ingresos está en una Vaca lechera cuyo mercado "
                    "se encoge. La caja de la urbana tiene que financiar la carga y la salida al exterior. El servicio de baterías (12 % de "
                    "crecimiento) no es un mercado aparte en la matriz, pero crece con el parque y merece atención.</p>"
                    "<h4>3.2 Ciclo de vida: madurez</h4><ul>"
                    "<li><b>Evidencias</b>: crecimiento del 2 % anual tras el boom; exceso de capacidad y liquidaciones de stock; competencia "
                    "en precio; compradores que conocen el producto; concentración (Hainbach no tiene sucesor y está en venta).</li>"
                    "<li><b>Implicaciones</b>: eficiencia y control de costes, defender el parque con servicios (Care, packs reacondicionados), "
                    "buscar crecimiento en mercados en una etapa anterior (Francia, carga) y considerar adquisiciones.</li></ul>"
                    "<h4>3.3 Ansoff</h4>" + T([
                        ["Penetración de mercado", "Urbana y trekking en España", "Riesgo bajo, crecimiento bajo (2 %)"],
                        ["Desarrollo de producto", "Carga, Nordvía Care y packs reacondicionados en Iberia", "Riesgo medio; se apoya en la batería"],
                        ["Desarrollo de mercado", "Francia, Alemania y México con la gama actual", "Medio a alto; Francia el menor"],
                        ["Diversificación", "Hainbach (mercado nuevo y gama de trekking y carga); servicio de baterías para otras marcas", "El más alto"],
                    ], ["Dirección", "Opciones", "Riesgo"]) +
                    "<p class=\"reco\">Prioridad: (1) desarrollo de mercado en Francia, (2) desarrollo de producto en carga y Care, que además "
                    "apoyan la salida fuera, (3) Alemania con Hainbach, por etapas, (4) México más adelante. Las cuatro están relacionadas con "
                    "la batería, el único recurso que viaja.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Marco ADDING y distancia CAGE",
             stem="Teniendo en cuenta el objetivo del consejo de que en 2030 el 35 % de los ingresos venga de fuera de España y Portugal: "
                  "<b>4.1</b> Con el modelo más adecuado del curso, explica por qué Nordvía debe salir fuera y calcula cuánto tiene que vender "
                  "fuera de Iberia para alcanzar el objetivo (35%). <b>4.2</b> Aplica el marco de distancia CAGE a Francia, Alemania y México y "
                  "ordena los tres países (40%). <b>4.3</b> Evalúa con las cifras del caso el argumento del fundador para empezar por México "
                  "(25%).",
             answer="<h4>Estructura</h4><p>El marco ADDING con las cuentas del objetivo; una tabla CAGE con un orden de países; el argumento "
                    "de México puesto a prueba con números.</p>"
                    "<h4>4.1 Por qué salir: ADDING</h4><p>El marco ADDING de Ghemawat pregunta cómo añade valor salir fuera: más volumen "
                    "(Adding volume), menores costes (Decreasing costs), diferenciación (Differentiating), mejora del atractivo del sector "
                    "(Improving industry attractiveness), reparto del riesgo (Normalising risk) y generación de conocimiento (Generating "
                    "knowledge).</p>" + WORK(
                        STEP("Capacidad ociosa", "La planta puede montar 90.000 bicicletas; en 2026 se vendieron 64.000.",
                             calc=["ociosa: 90.000 − 64.000 = 26.000 bicicletas",
                                   "parte: 26.000 / 90.000 = 29%"]),
                        STEP("Ingresos fuera para el 35 %", "Iberia plana en el 97 % de los ingresos de 2026; fuera debe ser el 35 % del total.",
                             f="total = ingresos de Iberia ÷ (1 − 0,35)",
                             calc=["Iberia: 0,97 × 96 = 93,1 M€",
                                   "total: 93,1 / 0,65 = 143,2 M€",
                                   "fuera: 143,2 − 93,1 = 50,1 M€",
                                   "bicicletas: 50.100.000 / 1.500 = 33.400"],
                             r="Unos 50 M€ y 33.400 bicicletas fuera en 2030, frente a 2,9 M€ y 1.900 hoy.")) +
                    T([
                        ["Volumen", "Fuerte", "Iberia crece un 2 %; 26.000 bicicletas de capacidad ociosa (29 %)"],
                        ["Costes", "Medio", "El volumen reparte los costes de la planta y mejora las condiciones con motores y celdas"],
                        ["Diferenciación", "Fuerte en Europa", "La garantía vale más donde los precios son más altos: 2.600 € Francia, 3.000 € Alemania"],
                        ["Atractivo del sector", "Débil", "Un recién llegado pequeño no cambia la estructura de ningún mercado"],
                        ["Riesgo", "Fuerte", "El 97 % de los ingresos de un mercado golpeado por el fin de las ayudas; euro y normas UE en Francia y Alemania"],
                        ["Conocimiento", "Fuerte en Alemania", "El mercado más exigente en trekking, carga y servicio"],
                    ], ["Componente", "Para Nordvía", "Evidencia"]) +
                    "<h4>4.2 Distancia CAGE</h4>" + T([
                        ["Cultural", "Media: otro idioma, uso y tiendas parecidos", "Media-alta: idioma, uso de larga distancia, tiendas fieles", "Baja en idioma, alta en uso y robos"],
                        ["Administrativa", "Baja: UE, sin arancel, euro", "Baja: UE, euro; exigencias de servicio", "Alta: arancel del 20 %, certificación, peso"],
                        ["Geográfica", "Baja: 900 km, 2 días", "Media-baja: 1.700 km, 3 días", "Alta: 9.300 km, 5 semanas en barco"],
                        ["Económica", "Baja: PIB de 41.000 €, precio de 2.600 €", "Media-baja: más rica, pero trekking y carga", "Alta: PIB de 12.000 €, precio de 1.300 €"],
                    ], ["Distancia", "Francia", "Alemania", "México"]) +
                    "<p class=\"reco\">Orden: Francia primero (baja en tres dimensiones), Alemania segunda (cerca, pero con otro uso y otras "
                    "tiendas) y México última (lejos en tres dimensiones).</p>"
                    "<h4>4.3 El argumento de México</h4>" + WORK(
                        STEP("Bicicletas adicionales al año", "Una tasa de crecimiento dice poco sin el tamaño del mercado.",
                             f="bicicletas adicionales = mercado × crecimiento",
                             calc=["México: 120.000 × 0,15 = 18.000",
                                   "Francia: 750.000 × 0,08 = 60.000",
                                   "Alemania: 2.000.000 × 0,03 = 60.000"]),
                        STEP("Arancel y precio", "Una bicicleta a 1.500 € paga un 20 % de arancel antes del flete y del margen de la tienda.",
                             calc=["puesta en México: 1.500 × 1,20 = 1.800 €",
                                   "precio mexicano: 1.300 / 2.500 = 52%",
                                   "PIB por habitante: 12 / 32 = 38%"])) +
                    "<p class=\"reco\">El fundador mira una dimensión (el idioma) y una tasa (15 %). México añade 18.000 bicicletas al año "
                    "frente a 60.000 en Francia o en Alemania, y solo el arancel pone la bicicleta por encima del precio medio de venta en "
                    "México. México se queda fuera del plan para 2030.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Modos de entrada, VAN y matriz de internacionalización",
             stem="Teniendo en cuenta las tres opciones sobre la mesa: <b>5.1</b> Sitúa a Nordvía en la matriz de internacionalización e "
                  "indica qué estrategia debe adoptar en Europa, qué debe estandarizar y qué debe adaptar (25%). <b>5.2</b> Calcula el valor "
                  "actual neto al 10 % y el plazo de recuperación de las dos vías de entrada en Francia (Anexo 2), recomienda una e indica qué "
                  "dejan fuera los números (45%). <b>5.3</b> Evalúa la compra de Hainbach Rad y la licencia a Grupo Ferraz en control, "
                  "compromiso de recursos, rapidez y riesgo, con el precio y los múltiplos del caso, y propón un modo de entrada para Alemania y "
                  "México (30%).",
             answer="<h4>Estructura</h4><p>La matriz y la estrategia; la tabla de VAN y plazo de recuperación; los otros dos modos con sus "
                    "cifras y una recomendación por país.</p>"
                    "<h4>5.1 Matriz de internacionalización</h4><p>La presión por costes es media-alta (marcas de internet un 30 % más "
                    "baratas, margen del 5,2 %, componentes globales); la presión por adaptación local es media-baja en Europa (una sola norma "
                    "UE; diferencias de uso y de servicio) y alta en México. Nordvía debe empezar con una estrategia <b>internacional</b> "
                    "(explotar la batería y la garantía construidas en casa) y pasar a una <b>transnacional</b> cuando entre Alemania: una "
                    "plataforma y una batería fabricadas a escala, con gamas y servicio locales.</p><ul>"
                    "<li><b>Estandarizar</b>: pack y software de la batería, garantía, marca, plataforma, compras, método de formación.</li>"
                    "<li><b>Adaptar</b>: gama (urbana en Francia, trekking y carga en Alemania), condiciones a las tiendas, idioma, un stock de "
                    "baterías y un centro de reparación en cada país.</li></ul>"
                    "<h4>5.2 Francia en cifras</h4>" + WORK(
                        STEP("VAN, distribuidor", "Cada flujo por su factor de descuento (Anexo 2).",
                             f="VAN = suma de flujo de caja × factor de descuento",
                             calc=["−0,2 + 0,4 × 0,909 + 0,6 × 0,826 = 0,660",
                                   "0,7 × 0,751 + 0,8 × 0,683 + 0,8 × 0,621 = 1,569",
                                   "VAN: 0,660 + 1,569 = 2,23 M€"]),
                        STEP("VAN, filial", "El mismo método.",
                             calc=["−2,0 − 0,4 × 0,909 + 0,6 × 0,826 = −1,868",
                                   "1,4 × 0,751 + 2,0 × 0,683 + 2,4 × 0,621 = 3,907",
                                   "VAN: −1,868 + 3,907 = 2,04 M€"]),
                        STEP("Plazo de recuperación", "Flujo acumulado sin descontar y fracción del año en que se vuelve positivo.",
                             calc=["distribuidor: 0,2 / 0,4 = 0,5 años",
                                   "filial: −2,0 − 0,4 + 0,6 + 1,4 = −0,4",
                                   "filial: 3 + 0,4 / 2,0 = 3,2 años"]),
                        STEP("Más allá del año 5", "Repetir el flujo del año 5 en los años 6 y 7 (factores 0,564 y 0,513, que suman 1,077).",
                             calc=["distribuidor: 2,23 + 0,8 × 1,077 = 3,09 M€",
                                   "filial: 2,04 + 2,4 × 1,077 = 4,62 M€"])) +
                    T([
                        ["VAN a cinco años", "2,23 M€", "2,04 M€"],
                        ["Plazo de recuperación", "0,5 años", "3,2 años"],
                        ["VAN a siete años", "3,09 M€", "4,62 M€"],
                        ["Bicicletas en el año 5", "6.000", "11.000"],
                    ], ["Medida", "Distribuidor", "Filial"]) +
                    "<p>Lo que dejan fuera los números: el control del servicio (la causa del fracaso del piloto), un distribuidor con once "
                    "marcas que empuja la que más paga, la marca construida en Francia y una base para llegar a Bélgica y Suiza.</p>"
                    "<p class=\"reco\">Elegir la <b>filial propia</b>: la diferencia a cinco años es de solo 0,19 M€, se invierte a siete años "
                    "y da el control del servicio que respalda la garantía.</p>"
                    "<h4>5.3 Hainbach y Ferraz</h4>" + WORK(
                        STEP("El precio de Hainbach", "Precio sobre EBITDA, frente a operaciones de seis a ocho veces, y frente a los 24 M€ que "
                             "puede movilizar Nordvía.",
                             calc=["múltiplo: 14 / 1,4 = 10 veces el EBITDA",
                                   "a 8 veces: 8 × 1,4 = 11,2 M€",
                                   "peso: 14 / (9 + 15) = 58%"]),
                        STEP("El canon de Ferraz", "El 6 % de 8.000 bicicletas a 1.100 € en el año 3.",
                             calc=["canon: 8.000 × 1.100 × 0,06 = 528.000 €"])) +
                    T([
                        ["Compra de Hainbach", "Total", "Alto: 14 M€, el 58 % de los fondos", "La más rápida: 160 tiendas", "Alto: se va el dueño, precio de 10 veces"],
                        ["Licencia a Ferraz", "Bajo", "Casi nulo", "Media", "Pérdida del software, garantía en manos de un socio"],
                    ], ["Modo", "Control", "Compromiso", "Rapidez", "Riesgo"]) +
                    "<p class=\"reco\">Alemania: una <b>compra por etapas</b> a un máximo de 8 veces el EBITDA (11,2 M€): el 30 % ahora y el "
                    "resto en 2029 si las tiendas se quedan, con el dueño dos años más. México: sin licencia; 0,5 M€ al año no compensan "
                    "entregar el software de la batería.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR, ESG y lean startup",
             stem="Basándote en los modelos de digitalización y sostenibilidad vistos en el curso y en Nordvía Connect, Nordvía Care y el "
                  "reglamento europeo de baterías: <b>6.1</b> Sitúa hoy a Nordvía en el marco de modelos de negocio digitales del MIT CISR y "
                  "propón hacia dónde debe evolucionar, justificándolo (40%). <b>6.2</b> ¿Es el reglamento de baterías una amenaza o una "
                  "oportunidad para Nordvía? Responde con los conceptos de ESG y de economía circular del curso (30%). <b>6.3</b> Evalúa el "
                  "piloto de Nordvía Care como experimento lean startup: qué ha validado, con su economía unitaria, y cuál debe ser la "
                  "siguiente prueba (30%).",
             answer="<h4>Estructura</h4><p>El marco y la posición de Nordvía, después el movimiento; el reglamento visto con ESG y "
                    "circularidad; las cifras del piloto y el siguiente experimento.</p>"
                    "<h4>6.1 MIT CISR</h4><p>El marco cruza dos preguntas: cuánto sabe la empresa de su cliente final (conocimiento parcial o "
                    "completo) y cómo está diseñado su negocio (una cadena de valor que controla o un ecosistema de socios). Cuatro modelos: "
                    "<b>Proveedor</b> (cadena de valor, conocimiento parcial: vende a través de otros), <b>Omnicanal</b> (cadena de valor, "
                    "conocimiento completo: es dueño de la relación con el cliente en todos los canales), <b>Productor modular</b> "
                    "(ecosistema, parcial: productos que se enchufan a plataformas ajenas) e <b>Impulsor del ecosistema</b> (ecosistema, "
                    "completo: el destino que organiza a los demás).</p>"
                    "<ul><li><b>Hoy: Proveedor</b>, empezando a moverse. El 85 % de las bicicletas pasa por tiendas que son dueñas del "
                    "cliente; Connect llega a 52.000 ciclistas de 240.000 bicicletas, y sus datos apenas se usan.</li>"
                    "<li><b>Evolucionar a Omnicanal</b>: una identidad de cliente única entre tienda, web, aplicación y Care; datos de la "
                    "batería usados para servicio, recambio y ofertas; tiendas pagadas por cada servicio que prestan, para que ganen en lugar "
                    "de perder.</li>"
                    "<li><b>Todavía no Impulsor del ecosistema</b>: una empresa de 96 M€ no puede organizar a aseguradoras, ciudades y otras "
                    "marcas; más adelante podría ser Productor modular de servicio de baterías para otras marcas.</li></ul>"
                    "<h4>6.2 El reglamento: una oportunidad</h4><p>ESG pide a las empresas gestionar los asuntos ambientales, sociales y de "
                    "gobierno que son materiales para ellas; para un fabricante de baterías, el final de vida de la batería es el más material. "
                    "La economía circular sustituye el usar y tirar por ciclos: reparar, reacondicionar, reciclar.</p><ul>"
                    "<li><b>Amenaza</b> para las marcas que compran packs hechos: tienen que trazar y recoger baterías que no entienden.</li>"
                    "<li><b>Oportunidad</b> para Nordvía: diseña el pack y Connect ya conoce su estado, así que el pasaporte es una "
                    "exportación de datos. Los packs reacondicionados a 350 € frente a 650 € nuevos crean un ciclo que retiene clientes, y "
                    "18.000 packs al final de su vida cada año son una fuente de material.</li>"
                    "<li><b>Fuera</b>: el pasaporte es europeo, así que cumplirlo es un argumento ante las tiendas francesas y alemanas, y una "
                    "razón para que las bicicletas de Hainbach lleven packs Nordvía.</li></ul>"
                    "<p class=\"reco\">Una oportunidad, si Nordvía firma un socio de reciclaje en 2027 y lanza los packs reacondicionados.</p>"
                    "<h4>6.3 Nordvía Care como experimento</h4><p>Lean startup prueba la hipótesis más arriesgada con un producto mínimo "
                    "viable, mide y aprende, y después persevera o pivota.</p>" + WORK(
                        STEP("Economía unitaria", "Contribución mensual, valor de vida del cliente y su relación con el coste de captación "
                             "(Anexo 2).",
                             f="LTV = contribución mensual ÷ bajas mensuales",
                             calc=["contribución: 12 − 7 = 5 € al mes",
                                   "LTV: 5 / 0,025 = 200 €",
                                   "LTV sobre CAC: 200 / 40 = 5"]),
                        STEP("Adopción y escala", "Adopción entre los usuarios activos de la aplicación, aplicada a los 52.000 de Iberia.",
                             calc=["adopción: 1.800 / 9.000 = 20%",
                                   "suscriptores: 52.000 × 0,20 = 10.400",
                                   "ingresos: 10.400 × 12 × 12 = 1.497.600 €"])) +
                    "<ul><li><b>Validado</b>: disposición a pagar (20 % de adopción) y una economía sana (LTV cinco veces el CAC).</li>"
                    "<li><b>Sin validar</b>: la reacción de las tiendas, la adopción fuera de Euskadi y el coste de los siniestros del seguro "
                    "antirrobo en un año completo.</li></ul>"
                    "<p class=\"reco\">Perseverar. Siguiente prueba: Care en otras dos comunidades con la tienda cobrando por cada revisión, y "
                    "en la filial francesa desde el primer día como parte de la oferta de garantía.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="7S, liderazgo y talento: lecciones del piloto francés",
             stem="Basándote en el piloto francés de 2025 y 2026 y en el plan de salir fuera: <b>7.1</b> Aplica el modelo de las 7S de McKinsey "
                  "al piloto francés, identifica qué falló en cada S y cuál fue el eslabón más débil (40%). <b>7.2</b> Propón la organización y "
                  "el liderazgo que necesita el negocio internacional: quién lo dirige, a quién reporta y qué decide Vitoria y qué decide cada "
                  "país (30%). <b>7.3</b> ¿Qué personas y habilidades necesita Nordvía contratar o desarrollar, y cómo las atraerías y "
                  "retendrías? (30%)",
             answer="<h4>Estructura</h4><p>Una línea por S con su evidencia y después el eslabón más débil; la organización explicada con un "
                    "reparto de decisiones; un plan de talento.</p>"
                    "<h4>7.1 Las 7S del piloto</h4><p>El modelo de las 7S dice que una estrategia solo funciona si encajan siete elementos: "
                    "las S duras (estrategia, estructura, sistemas) y las blandas (valores compartidos, estilo, personal, habilidades).</p><ul>"
                    "<li><b>Estrategia</b>: no la había; se entró en Francia «sin un plan formal», exportando el modelo español.</li>"
                    "<li><b>Estructura</b>: sin dueño; lo llevaba a ratos el director comercial de España; Francia era el último punto de la "
                    "reunión española.</li>"
                    "<li><b>Sistemas</b>: incentivos por unidades, de ahí los descuentos de hasta el 15 %; sin stock de baterías en Francia; "
                    "informes solo de unidades y facturación, sin plazos de reparación ni satisfacción de las tiendas.</li>"
                    "<li><b>Valores compartidos</b>: «medimos y decidimos en Vitoria» funciona con tiendas a un viaje en furgoneta, no a 900 "
                    "km.</li>"
                    "<li><b>Estilo</b>: centralizado, de ingenieros, basado en relaciones personales que en Francia no existían.</li>"
                    "<li><b>Personal</b>: dos comerciales españoles; nadie en la dirección con experiencia fuera salvo la consejera delegada; "
                    "dos personas que hablan francés.</li>"
                    "<li><b>Habilidades</b>: formación de tiendas en castellano (acudieron 4 de 38), sin capacidad de servicio en Francia.</li>"
                    "</ul>" + WORK(
                        STEP("El coste de los fallos", "Plazo de reparación, tiendas perdidas y alcance de la formación (caso, apartado 3).",
                             calc=["reparación: 19 − 4 = 15 días más",
                                   "tiendas perdidas: 11 / 38 = 29%",
                                   "formadas: 4 / 38 = 11%"])) +
                    "<p class=\"reco\">Eslabón más débil: los <b>sistemas</b>. Sin stock local de baterías y con incentivos por unidades, la "
                    "garantía, el centro de la ventaja, se convirtió en una debilidad. Detrás, la estructura: nadie era responsable de "
                    "arreglarlo.</p>"
                    "<h4>7.2 Organización y liderazgo</h4><ul>"
                    "<li><b>Un director internacional</b> a tiempo completo, que reporte a la consejera delegada y forme parte del comité de "
                    "dirección, con los directores de Francia y, después, de Alemania reportándole a él.</li>"
                    "<li><b>Vitoria decide</b>: batería y plataforma, marca, condiciones de garantía, estándares de calidad, inversiones.</li>"
                    "<li><b>Cada país decide</b>: mezcla de gama dentro de la plataforma, condiciones a las tiendas, precios dentro de una "
                    "banda, contratación local, organización del servicio.</li>"
                    "<li><b>Liderazgo</b>: la consejera delegada debe patrocinar el proyecto de forma visible (vivió en Lyon), con un estilo "
                    "participativo y transformacional; el fundador conserva la presidencia, pero no las decisiones operativas.</li></ul>"
                    "<h4>7.3 Personas y habilidades</h4>" + T([
                        ["Director de país para Francia", "Contratar: francés, del sector de la bicicleta, que conozca las tiendas", "Prima sobre el margen de la filial y las tiendas retenidas"],
                        ["Técnicos de baterías fuera", "Contratar en el país y formar cuatro semanas en Vitoria", "Carrera hasta jefe de servicio"],
                        ["Responsable de integración de Hainbach", "Contratar: germanohablante con experiencia en fusiones y adquisiciones", "Prima ligada a la retención de tiendas"],
                        ["Idiomas en Vitoria", "Desarrollar: francés y alemán en ingeniería y servicio", "Cursos pagados, estancias en Lyon"],
                    ], ["Puesto", "Contratar o desarrollar", "Cómo atraer y retener"]) +
                    "<p class=\"reco\">Cambiar los incentivos en toda la empresa: no más del 40 % por unidades, el resto por margen, plazo de "
                    "reparación y tiendas retenidas. Primero las personas con experiencia fuera, y después el dinero.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030",
             stem="Basándote en la situación empresarial descrita en el caso y en todo lo aprendido durante el curso: <b>8.1</b> ¿Cuál es tu "
                  "recomendación estratégica final a Ane Garmendia? Haz una propuesta cualitativa y cuantitativa del plan estratégico para "
                  "2027–2030, indicando si el objetivo del 35 % de ingresos de fuera es alcanzable y, si no lo es, qué objetivo propondrías "
                  "(80%). <b>8.2</b> Identifica los tres riesgos principales de tu plan y los indicadores, con sus metas, que el consejo debería "
                  "seguir cada trimestre (20%).",
             answer="<h4>Estructura</h4><p>La recomendación en una frase, después el plan en cuatro ejes, las cuentas de 2030 con sus "
                    "supuestos, la financiación y un cuadro de indicadores con los riesgos.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Llevar a Europa la batería y el servicio que la respalda: Francia ahora con "
                    "una filial propia, Alemania con una compra por etapas de Hainbach, México no antes de 2030, y proteger el margen en casa "
                    "con Care y los packs reacondicionados.</p>"
                    "<p><b>Diagnóstico</b>: un mercado doméstico maduro y poco atractivo (cinco fuerzas), una ventaja que es la batería más el "
                    "servicio (VRIO), una Vaca lechera que financia un Dilema (BCG), Francia la más cercana y México la más lejana (CAGE), y un "
                    "piloto que falló en sistemas y estructura (7S).</p><ol>"
                    "<li><b>Francia</b>: filial en Lyon en 2027 con stock de baterías y centro de reparación; 9.000 bicicletas en 2030.</li>"
                    "<li><b>Alemania</b>: el 30 % de Hainbach a 8 veces el EBITDA en 2027 y el resto en 2029 si se queda el 90 % de las "
                    "tiendas; packs Nordvía en las bicicletas Hainbach y 3.000 bicicletas Nordvía al año por sus tiendas en 2030.</li>"
                    "<li><b>Casa</b>: Care en toda Iberia, packs reacondicionados y un socio de reciclaje; ordeñar la urbana, hacer crecer la "
                    "carga.</li>"
                    "<li><b>Organización</b>: un director internacional, nuevos incentivos, contratación local (P7).</li></ol>" + WORK(
                        STEP("Ingresos fuera en 2030", "Francia en el año 4, Hainbach consolidada desde 2029 con unos 24 M€, bicicletas "
                             "Nordvía por las tiendas de Hainbach; Iberia plana en 93,1 M€.",
                             calc=["Francia: 9.000 × 1.500 = 13.500.000 €",
                                   "Alemania, Nordvía: 3.000 × 1.500 = 4.500.000 €",
                                   "fuera: 13,5 + 24,0 + 4,5 = 42,0 M€",
                                   "total: 93,1 + 42,0 = 135,1 M€",
                                   "parte de fuera: 42,0 / 135,1 = 31%"],
                             r="Un 31 % en 2030: el 35 % no es alcanzable con una entrada que respete el servicio."),
                        STEP("Capacidad en Vitoria", "Iberia, Francia y las bicicletas Nordvía vendidas en Alemania; Hainbach mantiene su "
                             "planta.",
                             calc=["bicicletas: 62.000 + 9.000 + 3.000 = 74.000",
                                   "uso: 74.000 / 90.000 = 82%"]),
                        STEP("Financiación", "Francia necesita 2,4 M€ en los años 0 y 1; Hainbach a 8 veces el EBITDA en dos etapas.",
                             calc=["Hainbach 2027: 0,30 × 11,2 = 3,36 M€",
                                   "total 2027: 2,4 + 3,36 = 5,76 M€",
                                   "Hainbach 2029: 0,70 × 11,2 = 7,84 M€"],
                             r="5,8 M€ en 2027 de los 24 M€ disponibles, y 7,8 M€ en 2029 con caja generada y deuda.")) +
                    "<p><b>Objetivo</b>: proponer <b>un 30 % en 2030 y un 35 % en 2032</b>, sumando Bélgica y Suiza desde Lyon y las ventas "
                    "alemanas de modelos con batería Nordvía. Margen operativo de vuelta al 7 % en 2030: 0,07 × 135,1, unos 9,5 M€.</p>"
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>El servicio vuelve a fallar fuera</b>: mitigarlo con stock y técnicos locales antes de vender.</li>"
                    "<li><b>Las tiendas de Hainbach se van con el dueño</b>: compra por etapas, el dueño se queda dos años y el pago va ligado "
                    "a la retención.</li>"
                    "<li><b>El margen en casa sigue cayendo</b> y deja sin recursos el plan: Care, packs reacondicionados, control de costes en "
                    "la urbana.</li></ul>" + T([
                        ["Bicicletas vendidas en Francia", "4.500 en 2028, 9.000 en 2030"],
                        ["Plazo de reparación en garantía fuera", "≤ 5 días laborables"],
                        ["Tiendas de Hainbach retenidas", "≥ 90 % de 160"],
                        ["Ingresos de fuera de Iberia", "7 % en 2028, 31 % en 2030"],
                        ["Margen operativo del grupo", "≥ 6 % en 2028, 7 % en 2030"],
                        ["Suscriptores de Care", "10.000 en 2029"],
                    ], ["Indicador", "Meta"])),
    ],
)


CASES = [NORDVIA]
