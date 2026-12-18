"""Material del curso: el caso de clase del profesor (Termoibérica), los casos de clase con sus preguntas de debate, las preguntas de las
diapositivas y un repaso rápido de teoría (nuevo). Los enunciados están resumidos; las respuestas modelo se han escrito para esta página."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

MCD = dict(
    id="qz-c02", kind="course", order=2,
    title="McDonald's: el entorno externo y su estrategia internacional",
    toc="McDonald's (caso de clase)",
    top=[3, 9, 6],
    meta="Análisis externo, posición competitiva, estrategia internacional, 10 puntos",
    card=dict(sector="Comida rápida", type="Análisis externo y estrategia internacional",
              brief="En 2015 la mayor empresa de restauración del mundo había pasado de mejor a peor valor del Dow, perdía milenials frente a la comida informal rápida y era última en satisfacción.",
              ask="¿Qué tendencias amenazan su ventaja, cómo se sitúa frente a sus rivales y funciona su estrategia internacional?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso McDonald's, caso de clase",
             title="McDonald's: el gigante de la hamburguesa busca el camino de vuelta",
             sub="Caso sobre el entorno externo, la posición competitiva y la estrategia internacional"),
    source="El caso de clase del módulo 2, con las tres preguntas de debate del curso; los puntos se han añadido aquí para practicar. El "
           "enunciado resume el caso de clase (un caso publicado de escuela de negocios, situado en septiembre de 2015) en el formato del curso y "
           "con redacción propia; las cifras y los anexos son los del caso.",
    context=[
        "<h4>1. McDonald's: de San Bernardino al mundo</h4>",
        "<p>El 1 de septiembre de 2015 Steve Easterbrook llevaba seis meses como consejero delegado de McDonald's, la mayor empresa de restauración "
        "del mundo. Había sustituido en marzo a Don Thompson, un compañero con el que había ido subiendo peldaños durante años y que dimitió en "
        "enero. Había soñado con heredar la empresa en su mejor momento; se encontró un gigante que necesitaba levantarse.</p>",
        "<p>La caída fue rápida: en 2011 McDonald's fue el mejor de los 30 valores del índice Dow Jones, con una rentabilidad total para el "
        "accionista del 34,7 %; en 2012 fue el peor, con un 10,75 % negativo. En octubre de 2012 las ventas mensuales cayeron un 1,8 %, la primera "
        "caída mensual desde 2003, y ese año el beneficio operativo solo creció un 1 % frente a un objetivo del 6 al 7 %. En 2014 el beneficio neto cayó "
        "casi un 15 %, hasta 4.760 millones de dólares, y las ventas comparables bajaron en un año completo por primera vez desde 2002 (Anexo 1).</p>",
        "<p><b>Orígenes.</b> Dick y Mac McDonald abrieron su restaurante en San Bernardino (California) en 1940, con una carta reducida a "
        "hamburguesas, patatas fritas y bebidas para centrarse en la calidad y la rapidez. Ray Kroc se unió a "
        "ellos en 1954; juntos fundaron McDonald's Corporation en 1955 para franquiciar la fórmula por todo el país, y en 1961 Kroc compró la parte "
        "de los hermanos y abrió la Universidad de la Hamburguesa. Describía el negocio como un taburete de tres patas: la empresa, los "
        "franquiciados y los proveedores. Los franquiciados llevaban sus propios restaurantes dentro de un sistema común y tenían libertad para "
        "innovar (el Big Mac y el Egg McMuffin fueron idea suya) siempre que respetaran cuatro principios: calidad, servicio, limpieza y valor. El "
        "volumen del sistema hacía que los proveedores aceptaran sus exigentes estándares.</p>",
        "<p><b>Crecimiento.</b> La cadena salió al exterior en 1967 (Canadá) y 1971 (Japón y Europa), añadió el Big Mac (1968), el desayuno (1977), el "
        "Happy Meal (1979) y el servicio para coches (1975), y superó los 7.500 restaurantes cuando murió Kroc, en 1984. Entre 1991 y 1998 el número de "
        "países casi se duplicó, hasta 114, con adaptaciones como menús kosher en Israel, halal en los países árabes y hamburguesas de cordero en la "
        "India.</p>",
        "<p><b>El Plan to Win.</b> Tras cuatro consejeros delegados en dos años, Jim Skinner lanzó en 2004 el «Plan to Win». La empresa había llegado a abrir un restaurante en algún lugar del mundo "
        "cada 4,5 horas; ahora redujo las aperturas en EE. UU. a entre 50 y 100 al año y se dedicó a vender más en los existentes: horarios más "
        "largos, más de 1.000 millones de dólares en reformas y un proceso de pruebas para los productos nuevos "
        "del que salió la gama de cafés McCafé. Don Thompson, un ingeniero que había dirigido McCafé, fue nombrado consejero delegado en 2012, cuando "
        "las mejoras fáciles ya estaban hechas. Añadió productos como el McWrap, eliminó los que se vendían poco y dio más autonomía a las regiones de "
        "EE. UU., pero los clientes seguían encontrando la carta confusa, desconfiaban de los ingredientes, esperaban demasiado y criticaban el trato "
        "a los trabajadores.</p>",
        "<p>Easterbrook había reflotado el negocio del Reino Unido y de Europa y había vuelto "
        "en 2013 para encargarse de la estrategia corporativa. Algunos dudaban de que otro directivo de la casa pudiera sacudir la empresa; otros "
        "valoraban su experiencia en marca y su atención a la carta. Él se definió como un «activista interno» y prometió una «empresa de "
        "hamburguesas moderna y progresista».</p>",
        "<h4>2. Un mercado en movimiento</h4>",
        "<p>Se esperaba que el mercado estadounidense de servicio rápido creciera un 22 %, de unos 183.000 millones de dólares a "
        "224.000 millones en 2017 (Anexo 3). Pero varias tendencias anunciaban problemas para una empresa construida sobre la hamburguesa.</p>",
        "<p><b>Economía.</b> El paro se había reducido a la mitad, del 10,0 % de 2009 al 5,1 % de 2015, y la renta disponible real por habitante "
        "estaba cerca de máximos. Se comía más fuera de casa, y en abril de 2015 los estadounidenses gastaron por primera vez más en restaurantes "
        "que en tiendas de alimentación, pero quien tiene más dinero sube de gama hacia una comida mejor. El aumento venía de los milenials, que ven "
        "comer fuera como una actividad social y están dispuestos a pagar más.</p>",
        "<p><b>Salud.</b> Se estimaba que la obesidad costaba al mundo unos 2 billones de dólares al año y a la sanidad estadounidense 663.000 "
        "millones. La ternera seguía siendo el 58 % de la carne que comían los estadounidenses, "
        "pero los más preocupados por la salud se pasaban al pollo. Desde 2010 las cadenas con 20 o más locales debían mostrar las calorías en sus "
        "cartas. Presionada por el uso de antibióticos en las granjas, McDonald's, que decía ser el mayor vendedor de pollo de la "
        "restauración del país, se comprometió a dejar de comprar pollo criado con antibióticos importantes para la medicina humana.</p>",
        "<p><b>Costes de aprovisionamiento.</b> Una sequía en Texas disparó el precio de la ternera desde finales de 2012; en enero de 2014 la cabaña "
        "estadounidense era de 87,7 millones de cabezas, la menor desde 1951, y una cabaña tarda años en recuperarse. El cereal, el combustible y el "
        "huevo también se habían encarecido. Los menús más sanos cuestan más y los clientes "
        "seguían mirando el precio, lo que estrechaba unos márgenes ya ajustados.</p>",
        "<p><b>Clientes.</b> El estadounidense medio comía fuera cinco veces por semana, y McDonald's servía entre el 11 y el 12 % de esas comidas. En un restaurante típico el desayuno aportaba el 30 % de las ventas, el almuerzo el 24 % y la tarde, la cena y la madrugada entre el 15 y el 16 % "
        "cada una. Un restaurante medio vendía unos 1,7 millones de dólares al año, con un beneficio operativo de unos 150.000. Los segmentos "
        "objetivo eran las madres, los niños y los jóvenes adultos. Con un 17 % de los jóvenes estadounidenses obesos, McDonald's redujo un 20 % las "
        "calorías del Happy Meal y un 15 % la sal. Sin embargo, McDonald's no estaba entre los diez restaurantes favoritos de los jóvenes de 18 a "
        "32 años, que preferían cadenas transparentes sobre el origen de sus productos, como Chipotle y Panera Bread. A McDonald's, en cambio, le "
        "habían dañado las revelaciones sobre el sebo de vacuno de sus patatas y los recortes de carne tratados de sus hamburguesas.</p>",
        "<h4>3. Rivales en todos los frentes</h4>",
        "<p>McDonald's duplicaba aproximadamente el tamaño de su mayor rival global, las tres cadenas de Yum! Brands juntas, y tenía casi la mitad del "
        "mercado estadounidense de hamburguesas, más del triple que Wendy's o Burger King. Aun así, todas ellas le superaron en bolsa en 2015.</p>",
        "<p><b>Burger King</b> se fusionó en 2014 con Tim Hortons para formar Restaurant Brands International, con 23.000 millones de dólares de "
        "ventas, más de 18.000 restaurantes en unos 100 países y un tipo impositivo canadiense más bajo. Apostaba por la sencillez: productos nuevos hechos con los mismos ingredientes, ofertas por tiempo limitado y promociones agresivas que no ralentizaban el "
        "servicio. <b>Wendy's</b>, con más de 6.500 restaurantes en 28 países, vendía comida fresca hecha al momento, combinaba hamburguesas baratas "
        "con sándwiches de gama alta y reformó sus restaurantes por hasta 700.000 dólares cada uno, tras lo cual vendían entre un 5 y un 25 % más. "
        "<b>Taco Bell</b>, con unos 6.000 restaurantes en EE. UU., lanzaba de ocho a diez productos al año; el desayuno ya aportaba el 7 % de las "
        "ventas y los pedidos por su app eran un 20 % mayores que en el mostrador.</p>",
        "<p><b>Subway</b>, con 44.000 restaurantes y una imagen más fresca y sana, vio caer sus ventas por primera vez en 2014, un 3,3 %, hasta 11.900 "
        "millones de dólares. Las cadenas de <b>comida informal "
        "rápida</b>, con mejor comida, sin servicio de mesa y con precios suficientemente bajos, crecieron un 10,5 % en 2014, frente al 6,1 % de la "
        "comida rápida tradicional, y las de hamburguesas de gama alta, como Five Guys y Shake Shack, crecieron diez veces más deprisa que la comida "
        "rápida entre 2008 y 2013. McDonald's retiró en 2013, tras cuatro años, sus hamburguesas Angus de gama alta: pocos pagaban de 4 a 5 dólares "
        "teniendo al lado el menú de un dólar. Por último, McCafé había metido a McDonald's en el <b>café</b>, frente a Starbucks y Dunkin' Donuts, que "
        "añadían comida y desayunos.</p>",
        T([
            ["Tamaño", "14.300 restaurantes en EE. UU.; casi la mitad del mercado estadounidense de hamburguesas",
             "Más de 18.000 restaurantes en unos 100 países (con Tim Hortons); 23.000 M$ de ventas", "Más de 6.500 restaurantes en 28 países",
             "Unos 6.000 restaurantes en EE. UU., el 80 % franquiciados", "44.000 restaurantes, 27.000 en EE. UU.; 11.900 M$ de ventas"],
            ["Cómo compite", "Rapidez, precio y comodidad; una carta de más de 120 productos", "Carta sencilla con ingredientes comunes, promociones",
             "Comida fresca hecha al momento; productos baratos y de gama alta", "Productos nuevos constantes, desayuno, app", "Bocadillos sanos y frescos"],
            ["Evolución reciente", "Beneficio neto casi un 15 % menor en 2014", "Mejor en bolsa que McDonald's; menos impuestos tras la fusión",
             "Los locales reformados venden entre un 5 y un 25 % más", "Quiere duplicar sus ingresos en diez años", "Primera caída de ventas de su historia, un 3,3 % en 2014"],
            ["Satisfacción del cliente 2015 (ACSI)", "67", "72", "73", "72", "77"],
        ], ["", "McDonald's", "Burger King", "Wendy's", "Taco Bell", "Subway"]),
        "<h4>4. Lo que se rompió</h4>",
        "<p><b>Carta y rapidez.</b> La carta había pasado de 33 productos en 1990 a 121 en 2014, pero cinco productos (Big Mac, hamburguesa, "
        "hamburguesa con queso, McNuggets y patatas fritas) seguían sumando el 30 % de las ventas. La complejidad frenaba cada pedido: el tiempo "
        "medio en el servicio para coches era de 189,49 segundos, casi un minuto más que en Wendy's. La primera gran decisión de Easterbrook fue el "
        "desayuno todo el día en los 14.300 restaurantes de EE. UU., previsto para el otoño de 2015: las cocinas necesitaban planchas y tostadores "
        "separados, de 500 a 5.000 dólares por restaurante, y una estimación interna cifraba la ganancia en un 2,5 % de ventas al año. Los franquiciados podrían además elegir productos locales del catálogo de novedades de la empresa. Frente a las cadenas de "
        "gama alta, la empresa probaba hamburguesas «a la carta» pedidas en tabletas: 1,50 dólares más caras que un Big Mac, de 7 a 8 minutos de "
        "preparación y unos 100.000 dólares de inversión por restaurante, en una cadena que ingresaba dos tercios de su facturación en el servicio "
        "para coches.</p>",
        "<p><b>Calidad e imagen.</b> Tras años de mala prensa, una revista de consumidores situó en 2014 al Big Mac en el último lugar de 21 "
        "hamburguesas estadounidenses, y en 2015 McDonald's quedó última en el índice estadounidense de satisfacción del cliente, con 67 puntos, un "
        "6 % menos (Anexo 2). Easterbrook hizo de la calidad una prioridad: pollo sin los antibióticos clave, lácteos sin hormonas de crecimiento, "
        "menos conservantes. Las patatas fritas de EE. UU. aún tenían 19 ingredientes, frente a cinco en el Reino Unido.</p>",
        "<p><b>Milenials y digital.</b> Entre 2011 y 2014 las visitas de los jóvenes de 19 a 21 años a la comida informal rápida subieron un 2,3 %, "
        "mientras sus visitas a McDonald's caían un 12,9 % (Anexo 3). Preferían lo fresco y sano a lo rápido y cómodo. La respuesta de Easterbrook "
        "fue digital: un antiguo directivo de Google dirigiría un programa llamado «Experience of the Future», con redes sociales, una app para el "
        "móvil y pago desde el teléfono.</p>",
        "<p><b>Personal.</b> Una de cada cinco quejas de clientes se refería a empleados maleducados, y McDonald's era la penúltima en amabilidad; "
        "la rotación en la comida rápida llegaba al 60 % anual. La empresa subió el sueldo a al menos un dólar "
        "por encima del salario mínimo local y añadió vacaciones pagadas, pero solo para los 90.000 empleados de sus restaurantes propios, lo que "
        "presionaba a los franquiciados a igualarlo. Los activistas pedían 15 dólares la hora, y el asesor jurídico del regulador laboral sostenía "
        "que McDonald's debía considerarse empleador conjunto del personal de sus franquiciados.</p>",
        "<p><b>Fuera de EE. UU.</b> Casi el 70 % de los ingresos venía de otros países. Un dólar fuerte encarecía ahora los productos para los "
        "clientes extranjeros; las ventas en Asia aún se recuperaban de un escándalo de 2014 en el que un proveedor chino fue acusado de vender carne "
        "caducada; y en Rusia se cerraron varios restaurantes tras inspecciones fallidas, vistas como represalia por las sanciones estadounidenses. "
        "El negocio del Reino Unido y Europa, en cambio, estaba entre los más fuertes del grupo.</p>",
        "<h4>5. La decisión</h4>",
        "<p>Easterbrook había prometido disciplina financiera, decisiones más rápidas y responsabilidades claras, pero eso eran medios, no una estrategia. McDonald's vivía la peor crisis de identidad de su historia: por querer ser todo para todos, había perdido terreno en todos "
        "los frentes. La comida informal rápida ganaba en sabor e imagen, y alcanzarla parecía exigir renunciar a la rapidez, uno de los puntos "
        "fuertes de McDonald's. Los milenials pagarían más por una comida mejor, pero la empresa no podía perder a sus clientes que buscan precio. "
        "La variedad atraía gente, pero la complejidad subía los costes y frenaba el servicio. Los franquiciados temían las subidas de sueldo que "
        "tendrían que igualar, y los inversores veían una acción que había subido un 5 % desde 2013, frente al 36 % del mercado.</p>",
        "<p>Antes de que el desayuno todo el día llegue a los restaurantes este otoño, Easterbrook debe presentar al consejo y a los franquiciados su visión sobre tres cuestiones:</p>",
        "<ol><li>Qué tendencias del entorno externo tendrán mayor impacto en la capacidad de McDonald's para mantener su ventaja competitiva, y "
        "cuáles son amenazas y cuáles oportunidades.</li>"
        "<li>Cómo está posicionada McDonald's frente a sus principales competidores, de Burger King y Wendy's a las cadenas de comida informal "
        "rápida y de café, y qué posición debe defender.</li>"
        "<li>Qué estrategia internacional sigue McDonald's, que ingresa casi el 70 % fuera de EE. UU., si es eficaz y qué debe estandarizarse y qué adaptarse en cada país.</li></ol>",
        "<p>El 2,5 % que podría aportar el desayuno todo el día no bastará por sí solo. Sin una identidad estratégica clara, cada iniciativa nueva puede acabar siendo un producto más en una carta ya demasiado larga.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Datos financieros de McDonald's, 2010 a 2014 (millones de dólares, salvo datos por acción)", html=T([
            ["Ventas", "24.075", "27.006", "27.567", "28.106", "27.441"],
            ["Coste de las ventas", "13.237", "14.990", "15.349", "15.704", "15.446"],
            ["Gastos comerciales, generales y de administración", "2.333", "2.394", "2.455", "2.386", "2.488"],
            ["Impuesto sobre beneficios", "2.054", "2.509", "2.614", "2.619", "2.614"],
            ["Beneficio neto", "4.946", "5.503", "5.465", "5.586", "4.758"],
            ["Beneficio por acción diluido (dólares)", "4,58", "5,27", "5,36", "5,55", "4,82"],
            ["Activo total", "31.975", "32.990", "35.387", "36.626", "34.281"],
            ["Deuda a largo plazo", "11.497", "12.134", "13.633", "14.130", "14.990"],
            ["Patrimonio neto", "14.634", "14.390", "15.294", "16.010", "12.853"],
        ], ["", "2010", "2011", "2012", "2013", "2014"], num=(1, 2, 3, 4, 5)) +
            "<p>Cotización, de enero de 2013 al 1 de septiembre de 2015: McDonald's sube un 4,96 %, el índice S&amp;P 500 un 36,22 %. Rentabilidad "
            "total para el accionista: 34,7 % en 2011 (primer valor de los 30 del Dow Jones), 10,75 % negativo en 2012 (último).</p>"),
        dict(title="Anexo 2. Satisfacción del cliente con los restaurantes de servicio limitado (puntuación ACSI sobre 100)", html=T([
            ["Restaurantes de servicio limitado, media", "80", "77", "-3,8 %"],
            ["Chick-fil-A", "n. m.", "86", "n. d."],
            ["Chipotle Mexican Grill", "n. m.", "83", "n. d."],
            ["Dunkin' Donuts", "75", "78", "+4 %"],
            ["Subway", "78", "77", "-1 %"],
            ["Wendy's", "78", "73", "-6 %"],
            ["KFC", "74", "73", "-1 %"],
            ["Burger King", "76", "72", "-5 %"],
            ["Taco Bell", "72", "72", "0 %"],
            ["McDonald's", "71", "67", "-6 %"],
        ], ["Cadena", "2014", "2015", "Variación"], num=(1, 2, 3)) + "<p>n. m.: no medido en 2014.</p>"),
        dict(title="Anexo 3. El mercado, la carta y el restaurante medio", html=T([
            ["Mercado de servicio rápido de EE. UU.", "Unos 183.000 M$; previsión de 224.000 M$ en 2017 (horquilla de 217.000 a 230.000 M$)"],
            ["Crecimiento de las ventas en 2014", "Comida informal rápida 10,5 %; comida rápida tradicional 6,1 %"],
            ["Productos en la carta de McDonald's", "9 en 1948; 33 en 1990; 121 en 2014"],
            ["Tiempo medio del servicio para coches, McDonald's", "189,49 segundos, casi un minuto más que Wendy's"],
            ["Restaurante medio", "Ventas de unos 1,7 M$ al año; beneficio operativo de unos 150.000 $"],
            ["Desayuno todo el día", "De 500 a 5.000 $ por cocina; estimación interna de un 2,5 % más de ventas al año"],
            ["Hamburguesas «a la carta»", "Unos 100.000 $ por restaurante; 1,50 $ más caras que un Big Mac; de 7 a 8 minutos"],
            ["Visitas mensuales, de 2011 a 2014, jóvenes de 19 a 21 años", "Comida informal rápida +2,3 %; McDonald's -12,9 %"],
            ["Visitas mensuales, de 2011 a 2014, jóvenes de 22 a 37 años", "Comida informal rápida +5,2 %; McDonald's sin cambios"],
        ], ["Concepto", "Cifra"])),
    ],
    questions=[
        dict(pts=3.5, topic="PESTEL: las tendencias que importan",
             stem="¿Qué tendencias del entorno externo de McDonald's tendrán mayor impacto en su capacidad para mantener su ventaja competitiva?",
             answer="<h4>Estructura</h4><p>Nombrar primero la ventaja (escala, rapidez, precio, un sistema estándar gestionado con franquiciados y "
                    "proveedores, una marca muy conocida) y después un PESTEL limitado a los factores que la tocan, cada uno con su signo (oportunidad "
                    "o amenaza), su impacto y la evidencia del caso. Cerrar con los dos o tres que más importan.</p>"
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Crecimiento del mercado", "El mercado estadounidense de servicio rápido (Anexo 3, miles de millones de dólares).",
                             calc=["Crecimiento hasta 2017: 224 ÷ 183 = 1,22"],
                             r="El mercado crece un 22 %: el problema no es la demanda, sino la parte que se lleva McDonald's."),
                        STEP("Caída del beneficio", "Beneficio neto de 2013 y 2014 (Anexo 1, millones de dólares).",
                             calc=["Variación en 2014: (4.758 − 5.586) ÷ 5.586 = −14,8 %"]),
                        STEP("Desayuno todo el día por restaurante", "Ventas medias de 1,7 millones, la estimación interna de un 2,5 % más de "
                             "ventas y el beneficio operativo medio (Anexo 3).",
                             calc=["Margen: 150.000 ÷ 1.700.000 = 8,8 %",
                                   "Ventas adicionales: 1.700.000 × 2,5 % = 42.500",
                                   "Beneficio adicional con ese margen: 42.500 × 8,8 % = 3.740"],
                             r="Una adaptación de 500 a 5.000 dólares se recupera en menos de año y medio incluso en lo alto de la horquilla: "
                               "una respuesta barata a una tendencia, no una estrategia.")) +
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Sociocultural (amenaza, alto)</b>: la preocupación por la salud (la obesidad cuesta 2 billones de dólares al año en el "
                    "mundo; el 17 % de los jóvenes estadounidenses es obeso; se pasa de la ternera, el 58 % de la carne consumida, al pollo) y unos "
                    "milenials que quieren comida fresca, transparente y socialmente responsable. Sus visitas a McDonald's cayeron un 12,9 % (de 19 a "
                    "21 años) mientras subían las de la comida informal rápida, y McDonald's no está entre sus diez favoritos. Ataca a la marca y a la "
                    "carta básica, que aún concentra el 30 % de las ventas en cinco productos.</li>"
                    "<li><b>Económico (mixto, alto)</b>: un paro que baja del 10,0 % al 5,1 % y una renta en máximos suponen más comidas fuera "
                    "(oportunidad), pero los clientes suben de gama hacia la comida informal rápida, que crece un 10,5 % frente al 6,1 % (amenaza). "
                    "El coste de la ternera, el cereal y el huevo estrecha un margen de un 8,8 % en el restaurante medio. Fuera, un dólar fuerte "
                    "encarece los productos donde se gana casi el 70 % de los ingresos.</li>"
                    "<li><b>Tecnológico (oportunidad, medio a alto)</b>: pedidos por app, pago por móvil y reparto. La app de Taco Bell aumenta el "
                    "pedido medio un 20 %; la escala de McDonald's puede financiar su propio «Experience of the Future», pero parte con retraso.</li>"
                    "<li><b>Legal y político (amenaza, medio)</b>: el etiquetado de calorías en cadenas de 20 o más locales, la presión sobre los "
                    "antibióticos, la campaña por un salario mínimo de 15 dólares y la reclamación de empleador conjunto, que haría a McDonald's "
                    "responsable de las condiciones de los restaurantes franquiciados; fuera, el riesgo político, como los cierres en Rusia.</li>"
                    "<li><b>Ecológico (amenaza, medio)</b>: la sequía de Texas redujo la cabaña a 87,7 millones de cabezas, la menor desde 1951, y una "
                    "cabaña tarda años en recuperarse, así que la ternera seguirá cara.</li></ul>"
                    "<p class=\"reco\">Conclusión: las tendencias de mayor impacto son el giro <b>sociocultural</b> hacia una comida fresca, sana y "
                    "transparente, liderado por los milenials, y la subida de gama <b>económica</b> hacia la comida informal rápida unida al "
                    "encarecimiento de las materias primas; ambas golpean el núcleo de la ventaja (una carta barata, rápida y estándar). La tecnología "
                    "es la gran oportunidad. McDonald's debe mejorar la calidad y la confianza sin perder rapidez ni precio, y controlar su propia "
                    "relación digital con el cliente.</p>"),
        dict(pts=3, topic="Posición competitiva",
             stem="¿Cómo está posicionado McDonald's frente a sus principales competidores?",
             answer="<h4>Estructura</h4><p>Agrupar a los rivales en grupos estratégicos, situar a McDonald's en precio y calidad percibida con las "
                    "cifras del caso, juzgar su estrategia genérica y cerrar con la presión de las cinco fuerzas.</p>"
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Brecha de satisfacción", "Puntuaciones ACSI de 2015 (Anexo 2).",
                             calc=["Frente a la media: 67 − 77 = −10",
                                   "Frente a Wendy's: 67 − 73 = −6",
                                   "Frente a Chick-fil-A: 67 − 86 = −19"]),
                        STEP("Coste de la prueba de gama alta", "Inversión en las hamburguesas «a la carta» frente al beneficio operativo del "
                             "restaurante medio (Anexo 3).",
                             calc=["Años de beneficio: 100.000 ÷ 150.000 = 0,67"],
                             r="Ocho meses de beneficio de un restaurante para un producto que solo se vende dentro, cuando dos tercios de los "
                               "ingresos llegan por el servicio para coches.")) +
                    "<h4>Análisis</h4><ul>"
                    "<li><b>Grupos estratégicos</b>: cadenas tradicionales de hamburguesas (Burger King, Wendy's); otras cadenas de servicio rápido "
                    "(Taco Bell, Subway, KFC); comida informal rápida y hamburguesas de gama alta (Chipotle, Panera, Five Guys, Shake Shack), con "
                    "precios y calidad percibida más altos; cadenas de café (Starbucks, Dunkin' Donuts), que compiten por el desayuno.</li>"
                    "<li><b>Posición</b>: líder por tamaño (el doble que su mayor rival global, casi la mitad del mercado estadounidense de "
                    "hamburguesas, más del triple que Wendy's o Burger King) y <b>líder en costes</b> por escala, precio y comodidad. Pero se está "
                    "quedando en tierra de nadie: última en satisfacción (67), casi un minuto más lenta que Wendy's, y sus intentos de gama alta "
                    "(Angus, hamburguesas «a la carta») chocan con el menú de un dólar y con la rapidez. Burger King gana en sencillez, Wendy's en "
                    "comida fresca y en una carta de dos niveles, Taco Bell en innovación y digital, y la comida informal rápida en calidad e imagen. "
                    "Subway demuestra que una imagen sana no basta: sus ventas cayeron un 3,3 % en 2014.</li>"
                    "<li><b>Cinco fuerzas</b>: rivalidad alta (promociones, rivales mejor en bolsa en 2015); sustitutivos altos (comida informal "
                    "rápida que crece un 10,5 %, cafeterías que venden comida, comer en casa); clientes débiles uno a uno pero sensibles al precio y "
                    "sin costes de cambio; proveedores débiles frente a su volumen, aunque las materias primas suben; entrar en la comida informal "
                    "rápida es fácil, entrar a la escala de McDonald's no.</li></ul>"
                    "<p class=\"reco\">Conclusión: fuerte en escala, coste y alcance, débil en calidad percibida, servicio e imagen. McDonald's debe "
                    "defender el liderazgo en costes con paridad en calidad (una carta más corta que recupere la rapidez, mejores ingredientes, un "
                    "servicio más amable) en lugar de perseguir la gama alta, donde la comida informal rápida es más fuerte.</p>"),
        dict(pts=3.5, topic="Estrategia internacional",
             stem="¿Qué estrategia internacional sigue McDonald's? ¿Es eficaz? ¿Cómo?",
             answer="<h4>Estructura</h4><p>Situar a McDonald's en la matriz de internacionalización con evidencia en cada eje y después juzgar su "
                    "eficacia con resultados y límites del caso.</p>"
                    "<h4>Cálculos paso a paso</h4>" + WORK(
                        STEP("Ingresos fuera de EE. UU.", "Ventas de 2014 (Anexo 1, millones de dólares) y peso de los ingresos de fuera de EE. UU. "
                             "(casi el 70 %).",
                             calc=["Ingresos en el exterior: 27.441 × 70 % = 19.209"],
                             r="Unos 19.000 millones de dólares al año dependen de lo bien que viaje el sistema.")) +
                    "<h4>Las dos presiones</h4><ul>"
                    "<li><b>Presión en costes: alta.</b> Un negocio de margen bajo que compite en precio (un 8,8 % en el restaurante medio), donde la "
                    "escala en compras, los procesos estándar, la Universidad de la Hamburguesa y una red de proveedores apoyada en el volumen del "
                    "sistema mantienen bajos los costes.</li>"
                    "<li><b>Adaptación local: media.</b> Los productos básicos y los cuatro principios (calidad, servicio, limpieza, valor) son iguales "
                    "en todas partes, pero la carta cambia donde la cultura lo exige: kosher en Israel, halal en los países árabes, hamburguesas de "
                    "cordero en la India; hasta las patatas fritas son distintas (cinco ingredientes en el Reino Unido, 19 en EE. UU.). Franquiciados y "
                    "proveedores locales llevan el sistema en cada país.</li></ul>"
                    "<p>Por tanto, McDonald's sigue una estrategia <b>transnacional</b>: una plataforma global (marca, sistema operativo, carta básica, "
                    "el taburete de tres patas de empresa, franquiciados y proveedores) con adaptación local en los márgenes e ideas que viajan, como "
                    "viajaron los inventos de los franquiciados como el Big Mac y como viajan ahora los productos locales elegidos de un catálogo "
                    "global de novedades. No es estandarización global, porque la carta y las recetas cambian según el país, ni multidoméstica, porque "
                    "ningún país reinventa la marca, el sistema ni la carta básica.</p>"
                    "<h4>Eficacia</h4><ul>"
                    "<li><b>Sí</b>: de Canadá en 1967 a 114 países en 1998, creciendo con franquiciados locales; casi el 70 % de los ingresos viene ya "
                    "del exterior; el negocio del Reino Unido y Europa, reflotado por Easterbrook, está entre los mejores.</li>"
                    "<li><b>Límites</b>: exposición a la divisa (un dólar fuerte encarece los productos fuera), a los fallos de proveedores (el "
                    "escándalo de la carne caducada en China en 2014) y a la política (los cierres en Rusia); y una plataforma estándar hace que todo "
                    "el sistema reaccione despacio a la tendencia de la salud.</li></ul>"
                    "<p class=\"reco\">Veredicto: eficaz, porque estandariza lo que crea escala y adapta solo lo que nota el cliente. Para que siga "
                    "funcionando, hay que controlar mejor las cadenas de suministro locales, gestionar el riesgo de divisa y difundir más deprisa las "
                    "ideas entre países, como las recetas más sencillas del Reino Unido.</p>"),
    ],
)


CASES = [MCD]
