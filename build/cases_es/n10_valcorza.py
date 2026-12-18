"""Caso nuevo tipo examen qz-n10 (kind="new"): Aceites Valcorza, escrito con el formato del caso de clase Termoibérica y con ocho
preguntas con el formato del examen final del curso pasado (Veritas). La empresa, las personas y todas las cifras son ficticias; cada
número de una respuesta modelo se deriva del caso y de sus anexos."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

VALCORZA = dict(
    id="qz-n10", kind="new", order=10,
    title="Aceites Valcorza: ¿integrarse, crecer o diversificar?",
    toc="Aceites Valcorza",
    top=[7, 3, 4, 6, 8, 10],
    meta="Estrategia corporativa, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Aceite de oliva", type="Estrategia corporativa: integración, cartera y crecimiento",
              brief="Una envasadora familiar de aceite de Jaén, con más de la mitad del volumen en marca blanca y sin olivar propio, casi "
                    "perdió su beneficio cuando dos años de sequía triplicaron el precio del granel.",
              ask="¿Debe Valcorza comprar olivar o firmar contratos, qué negocios debe hacer crecer y cómo debe ejecutar el plan?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Aceites Valcorza, caso docente ficticio",
             title="Aceites Valcorza: ¿integrarse, crecer o diversificar?",
             sub="Caso sobre estrategia corporativa: integración vertical, cartera y crecimiento"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Aceites Valcorza: del granel a la botella</h4>",
        "<p>Aceites Valcorza S.L. compra, mezcla y envasa aceite de oliva en su planta de Mengíbar (Jaén), en el centro de la mayor zona olivarera "
        "del mundo. Antonio Valcorza fundó la empresa en 1962 como corredor de aceite a granel: compraba a las almazaras de la provincia y "
        "vendía a refinerías de Cataluña e Italia. En 1984 su hijo Manuel, que entonces tenía 19 años, le convenció de envasar con el "
        "apellido de la familia, y la botella de Valcorza se hizo habitual en los "
        "supermercados de Andalucía y Madrid. En 2026 la empresa vendió 62.000 toneladas de aceite, facturó 310 millones de euros, obtuvo un "
        "EBITDA de 17,0 millones (el 5,5 % de las ventas) y empleó a 410 personas. Manuel Valcorza, que hoy tiene 61 años, es consejero delegado "
        "desde 1998.</p>",
        "<p>Valcorza nunca ha tenido un olivo. Su fuerza ha estado siempre en comprar y mezclar. Compra a unas 40 almazaras cooperativas de Jaén "
        "y Córdoba con las que trabaja desde hace décadas; un panel de seis catadores acreditados, dirigido por la maestra de mezclas Lucía "
        "Ortega, califica cada depósito; y la planta, con una refinería y tres líneas de envasado, puede procesar 80.000 toneladas al año. "
        "Valcorza compra el 85 % de su aceite en el mercado al contado, depósito a depósito, cuando el precio y la calidad le convienen. «Compramos "
        "el aceite que otros no saben vender y lo convertimos en una mezcla que sabe igual todos los años», suele decir Manuel. Ese modelo hizo de "
        "Valcorza una de las envasadoras más baratas y fiables de España, y en 2008 ganó los contratos de marca blanca de dos de las mayores "
        "cadenas de supermercados del país, que hoy se llevan el 55 % de su volumen.</p>",
        "<p>En 2020 la hija de Manuel, Inés Valcorza, ingeniera agrónoma que había pasado cinco años en un importador de alimentación gourmet en "
        "California, volvió para montar un departamento de exportación. Lanzó el aceite de oliva virgen extra (AOVE) Valcorza en Estados Unidos, "
        "México y China, y en 2026 la exportación llegó a 56 millones de euros. Inés tiene 34 años y la familia da por hecho que sucederá a su "
        "padre. El director financiero, Rafael Moya, llegó en 2021 desde una multinacional de alimentación e introdujo resultados mensuales por "
        "negocio.</p>",
        "<p>Manuel y su hermano Joaquín tienen cada uno la mitad de las acciones. Joaquín no trabaja en la empresa: dirige Valcorza Patrimonial, "
        "dueña de 600 hectáreas de secano de la familia cerca de Bailén. El consejo tiene cinco miembros: los dos "
        "hermanos, Inés, el director financiero y, desde 2022, una consejera independiente, Carmen Lozano, antigua directora general de una gran "
        "cooperativa láctea. Hasta 2023 las reuniones del consejo duraban una hora y aprobaban lo que proponía Manuel.</p>",
        "<h4>2. Después de la sequía: cuatro negocios, cuatro mercados</h4>",
        "<p>En 2023 y 2024 la sequía redujo a la mitad la cosecha española de aceituna. El precio del AOVE a granel en origen, 2,4 euros por kilo "
        "en 2019, llegó a 7,9 en 2024 (Anexo 1). Valcorza pagó los nuevos precios de inmediato, porque compra al contado, pero sus contratos de "
        "marca blanca solo revisaban precios cada trimestre y las dos cadenas se resistieron a cada subida. Durante un trimestre entero de 2024 "
        "Valcorza absorbió casi toda la subida. Varias cooperativas vendieron por adelantado toda su cosecha a grupos integrados con "
        "olivar y almazara, y durante seis semanas de la primavera de 2024 una línea de envasado se paró por falta de aceite. El EBITDA "
        "cayó de 15,2 millones en 2022 a 4,0 millones en 2024. Ese año Valcorza perdió además el concurso de la gama de cinco litros de una de "
        "las cadenas frente a un grupo cooperativo cordobés con olivar propio. Los hogares españoles se pasaron al aceite de girasol: el consumo "
        "bajó de 400.000 toneladas en 2019 a 300.000 en 2024.</p>",
        "<p>En 2026 el precio había vuelto a 4,1 euros por kilo, el consumo se había recuperado en parte y el EBITDA volvía a ser de 17,0 "
        "millones. Pero la familia había aprendido que el precio y el suministro del aceite son el centro del negocio, no un detalle de compras. "
        "La exportación dejó una segunda lección. En 2025 un importador de Chicago retiró la línea premium de Valcorza porque la empresa no podía "
        "certificar el olivar y la campaña de cada lote: comprando a 40 cooperativas, el aceite de un depósito viene de miles de agricultores. "
        "Inés puso como piloto un código QR en 200.000 botellas de exportación, pero el ERP registra depósitos, no olivares. Cada uno de los "
        "cuatro negocios se enfrenta hoy a un mercado distinto.</p>",
        "<p><b>La marca Valcorza en España.</b> 16.000 toneladas y 96 millones de euros de ventas, con un margen bruto del 18 %. Valcorza es la "
        "marca líder en Andalucía y Madrid y, por poco, la primera marca de aceite de oliva del país en volumen, justo por delante de la marca de "
        "una multinacional (14.000 toneladas). Pero su volumen cae un 4 % al año: los hogares compran menos aceite y las cadenas dan más lineal a "
        "sus propias marcas. Los 3 millones de presupuesto de marketing se van sobre todo en promociones pactadas con las cadenas. Sus "
        "compradores pasan de los cincuenta; los hogares jóvenes apenas la conocen.</p>",
        "<p><b>Marca blanca.</b> 34.000 toneladas y 150 millones de euros de ventas, con un margen bruto del 6 %. Valcorza envasa para dos cadenas "
        "con contratos de tres años y precios revisados cada trimestre. Las cadenas fijan especificación, precio y plazos, "
        "y pueden cambiar a otras envasadoras, la mayor de ellas un grupo cooperativo que envasa 52.000 toneladas. A partir de 2028 las dos "
        "pedirán a sus proveedores la huella de carbono de cada producto. La marca blanca mantiene ocupada la planta: sin ella las líneas "
        "trabajarían a un tercio de su capacidad.</p>",
        "<p><b>Exportación.</b> 8.000 toneladas y 56 millones de euros, con un margen bruto del 26 %: el 60 % en Estados Unidos, el 25 % en México "
        "y el 15 % en China. Valcorza vende a través de importadores, dueños de la relación con tiendas y restaurantes y "
        "del precio final. Sus rivales son las marcas italianas y los grandes exportadores españoles; el mayor exportador español de AOVE "
        "envasado vende 60.000 toneladas. El comprador estadounidense paga por el origen, la fecha de cosecha, los premios y una historia. Una "
        "pequeña tienda en línea, abierta en 2025, vendió 1,2 millones.</p>",
        "<p><b>Granel y subproductos.</b> 4.000 toneladas y 8 millones de euros, con un margen bruto del 9 %: aceite sobrante, y el orujo y las "
        "hojas de la refinería, que se venden a una extractora a precios bajos. Mientras tanto, los extractos de hoja de olivo y de residuos de "
        "almazara ricos en polifenoles se venden como cosméticos y complementos alimenticios en farmacias, un mercado español que pasó de 40 "
        "millones de euros en 2019 a 110 millones en 2026. En 2026 una empresa de biotecnología de Granada ofreció a Valcorza desarrollar una "
        "gama a partir de sus propios residuos.</p>",
        T([
            ["Quién compra", "Hogares, a través de supermercados", "Dos cadenas de supermercados", "Importadores, y después tiendas y restaurantes", "Extractoras y refinerías"],
            ["Qué valora el comprador", "Sabor, confianza, promociones de precio", "Precio, especificación, entrega", "Origen, trazabilidad, premios, historia", "Precio"],
            ["Crecimiento del volumen 2024–2026, anual", "−4 %", "+1 %", "+14 %", "0 %"],
            ["Poder del comprador", "Medio (la cadena controla el lineal)", "Muy alto", "Medio (el importador tiene el cliente)", "Alto"],
            ["Principal amenaza en 2027", "Marcas de la cadena y caída del consumo", "Presión en precio, perder un concurso", "Falta de aceite trazable", "Ninguna; poco valor"],
        ], ["", "Marca Valcorza, España", "Marca blanca", "Exportación", "Granel y subproductos"]),
        "<h4>3. Siete propuestas y un límite de deuda</h4>",
        "<p>El consejo ha recibido siete propuestas: dos para asegurar el aceite y cinco para crecer (Anexo 2).</p>",
        "<p><b>Olivar propio.</b> Manuel quiere comprar por 52 millones de euros una finca de 2.400 hectáreas de olivar en seto de regadío con "
        "almazara propia cerca de Úbeda. En plena producción, en 2029, daría 14.000 toneladas de "
        "aceite al año a un coste total de 3,9 euros por kilo, con trazabilidad completa del árbol a la botella. «Un Valcorza debería tener "
        "olivos. En 2024 los que los tenían ganaron dinero y nosotros lo perdimos», dijo en el consejo. La finca viene con un equipo de 25 "
        "personas, pero Valcorza nunca ha cultivado, y las dotaciones de agua de la zona se recortaron a la mitad en 2023.</p>",
        "<p><b>Contratos con cooperativas.</b> Inés propone contratos a cinco años con cuatro cooperativas de segundo grado por 25.000 toneladas "
        "al año desde 2027, a precio de mercado en origen pero dentro de un suelo de 3,2 y un techo de 5,6 euros por kilo, más una prima de 0,10 "
        "euros por kilo por el aceite trazable hasta el olivar. Seis agrónomos de Valcorza trabajarían con los agricultores en el riego; "
        "con el programa de trazabilidad costarían 1,2 millones al año. A las cooperativas les gusta el suelo; Rafael Moya "
        "teme que en un año como 2024 alguna rompa el contrato y venda por encima del techo, pese a las penalizaciones.</p>",
        "<p><b>Crecer en aceite.</b> El director comercial, Álvaro Rus, quiere presentarse al concurso de marca blanca de una tercera cadena: 55 "
        "millones de euros de ventas con un margen bruto del 5 % y sin inversión, que llenarían la planta. Inés quiere una marca premium de AOVE "
        "de finca única para Estados Unidos, con oficina de importación propia en Nueva Jersey y un distribuidor nacional (9 millones en "
        "2027–2029). El equipo de marketing propone nuevos formatos en España: espray, aromatizados, ecológico y monodosis para hoteles (3 "
        "millones).</p>",
        "<p><b>Más allá del aceite.</b> La empresa de Granada desarrollaría con Valcorza una gama de cosméticos y complementos a partir de hojas "
        "y residuos, vendida en farmacias (6 millones). Necesita nuevas autorizaciones sanitarias, investigación y una red de ventas que no "
        "existe. Joaquín propone un parque solar de 40 MW en las tierras de la familia en Bailén (28 millones), que aportaría 2,4 "
        "millones de caja al año: «Ingresos que no dependen de la lluvia».</p>",
        "<p><b>Organización.</b> Valcorza tiene una estructura funcional y todas las decisiones pasan por Manuel. Las compras dependen de Paco "
        "Jiménez, de 64 años, comprador desde hace 38, cuya relación con las cooperativas no está escrita en ningún sitio y que no tiene sucesor. "
        "El equipo de exportación, siete personas, trabaja en un rincón del departamento comercial. Los incentivos comerciales se pagan por "
        "toneladas, y los mayores los genera la marca blanca. Nadie en la empresa ha lanzado nunca un "
        "producto que no sea aceite.</p>",
        "<p><b>Finanzas.</b> La deuda neta es de 40 millones de euros. Los bancos no prestarán por encima de 3,5 veces el EBITDA, y miran el "
        "EBITDA del último año, no el del plan. Mantener la planta exige 5 millones al año y la familia cobra 3 millones en dividendos. «No "
        "podemos hacerlo todo, y no podemos hacer la finca y además otra cosa», advirtió el director financiero.</p>",
        "<h4>4. La decisión</h4>",
        "<p>El consejo se reúne en Mengíbar el 18 de febrero de 2027. Manuel quiere la finca y cree que lo demás puede esperar. Joaquín solo "
        "votará un plan que incluya el parque solar. Álvaro Rus dice que rechazar un concurso de 55 millones es un lujo para una empresa que "
        "ganó 4 millones hace dos años. Carmen Lozano ha pedido otra cosa: «Esta familia nunca ha decidido en qué "
        "negocio está. Antes de elegir proyectos, decidme qué papel tiene cada negocio y qué dejamos de hacer». Manuel ha pedido a Inés que "
        "presente un plan en tres partes:</p>",
        "<ol><li>Una estrategia de suministro: si Valcorza debe tener olivar propio, firmar contratos a largo plazo o seguir comprando al "
        "contado, con las cifras de cada opción.</li>"
        "<li>Un plan de cartera y crecimiento: qué papel debe tener cada uno de los cuatro negocios, qué hacer con la marca blanca y qué opciones "
        "de crecimiento financiar dentro del límite de los bancos.</li>"
        "<li>Una forma de ejecutarlo: la organización, las personas y capacidades que Valcorza debe construir y los indicadores que el consejo "
        "seguirá cada trimestre.</li></ol>",
        "<p>Es la primera vez que Manuel pide a su hija que lleve al consejo un plan que puede contradecir el suyo. Los dos saben que el consejo "
        "lo leerá también como una prueba de la sucesión.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. El mercado y los negocios de Valcorza",
             html=T([
                 ["Consumo de aceite de oliva de los hogares españoles (miles de t)", "400", "390", "300", "345"],
                 ["Cuota de la marca blanca en el aceite de oliva vendido en supermercados", "52 %", "58 %", "63 %", "61 %"],
                 ["Importaciones de aceite de oliva de EE. UU., índice (2019 = 100)", "100", "118", "112", "131"],
                 ["Exportaciones mundiales de AOVE envasado, índice (2019 = 100)", "100", "121", "118", "140"],
                 ["Cosméticos y complementos del olivo vendidos en España (M€)", "40", "62", "85", "110"],
                 ["EBITDA de Valcorza (M€)", "14,1", "15,2", "4,0", "17,0"],
             ], ["Datos de mercado", "2019", "2022", "2024", "2026"], num=(1, 2, 3, 4)) +
             T([
                 ["Media anual", "2,4", "2,6", "3,1", "3,6", "6,2", "7,9", "5,3", "4,1", "4,4"],
             ], ["Precio del AOVE a granel en origen (€/kg)", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "Media"],
                 num=(1, 2, 3, 4, 5, 6, 7, 8, 9)) +
             T([
                 ["Marca Valcorza, España", "16", "96", "18 %", "17,3", "−4 %", "14"],
                 ["Marca blanca, España", "34", "150", "6 %", "9,0", "+1 %", "52"],
                 ["Exportación de AOVE (EE. UU., México, China)", "8", "56", "26 %", "14,6", "+14 %", "60"],
                 ["Granel y subproductos", "4", "8", "9 %", "0,7", "0 %", "n. d."],
                 ["<b>Total</b>", "<b>62</b>", "<b>310</b>", "<b>13,4 %</b>", "<b>41,6</b>", "", ""],
             ], ["Valcorza por negocio, 2026", "Volumen (miles de t)", "Ventas (M€)", "Margen bruto", "Beneficio bruto (M€)",
                 "Crecimiento del volumen 2024–2026, anual", "Volumen del mayor rival (miles de t)"], num=(1, 2, 3, 4, 5, 6)) +
             "<p>Gastos generales (ventas, marketing, estructura): 24,6 M€. EBITDA 2026: 17,0 M€. Deuda neta: 40 M€; el límite de los bancos es "
             "3,5 veces el EBITDA. Inversión de mantenimiento: 5 M€ al año; dividendos: 3 M€ al año. Capacidad de la planta: 80.000 t al año.</p>"),
        dict(title="Anexo 2. Opciones de suministro y de crecimiento",
             html=T([
                 ["Inversión (M€)", "52", "Ninguna; 1,2 M€ al año para seis agrónomos y el programa de trazabilidad"],
                 ["Volumen cubierto", "14.000 t al año en plena producción (2029)", "25.000 t al año desde 2027"],
                 ["Coste o precio del aceite", "Coste total de producción 3,9 €/kg", "Precio de mercado en origen con un suelo de 3,2 €/kg y un "
                  "techo de 5,6 €/kg, más una prima de 0,10 €/kg por aceite trazable"],
                 ["Trazabilidad", "Completa, del árbol a la botella", "Alta (agrónomos en los olivares)"],
                 ["Flexibilidad", "Baja: los olivos duran 50 años; dotaciones de agua recortadas a la mitad en 2023", "Media: se renegocia cada cinco años"],
             ], ["Opción de suministro", "A. Comprar una finca de regadío con almazara", "B. Contratos a cinco años con cuatro cooperativas"]) +
             T([
                 ["G0. Marca blanca para una tercera cadena", "0", "55", "5 %", "Contrato a tres años, precio revisado cada trimestre"],
                 ["G1. Marca premium de AOVE de finca única en Estados Unidos", "9", "40", "26 %", "3 M€ al año en 2027–2029; oficina de importación propia"],
                 ["G2. Nuevos formatos en España", "3", "12", "22 %", "Canales actuales de supermercados y hoteles"],
                 ["G3. Cosméticos y complementos del olivo con la empresa de Granada", "6", "10", "45 %", "Canal farmacia; autorizaciones e investigación"],
                 ["G4. Parque solar de 40 MW en las tierras de la familia", "28", "n. d.", "n. d.", "2,4 M€ de caja al año; sin relación con el aceite"],
             ], ["Opción de crecimiento", "Inversión (M€)", "Ventas adicionales en 2029 (M€)", "Margen bruto", "Notas"], num=(1, 2, 3))),
        dict(title="Anexo 3. Voces de la organización (entrevistas, enero de 2027)", html=T([
            ["Manuel Valcorza, consejero delegado", "Mi padre compraba aceite y yo lo envasé. Si mi hija quiere vender aceite premium en Nueva York, "
             "necesitará olivos propios."],
            ["Inés Valcorza, directora de exportación", "Los americanos no compran una mezcla, compran un olivar. No necesito ser dueña del "
             "olivar; necesito conocerlo y poder demostrarlo."],
            ["Joaquín Valcorza, consejero", "El aceite ha hecho rica y pobre a esta familia tres veces. El sol nunca nos ha fallado."],
            ["Rafael Moya, director financiero", "En 2024 perdimos tres cuartas partes del EBITDA en doce meses. Un plan que no aguante otro 2024 "
             "no es un plan."],
            ["Carmen Lozano, consejera independiente", "La marca blanca es la mitad de las ventas y una quinta parte del beneficio. Alguien tendría "
             "que preguntar si somos una marca o una fábrica."],
            ["Paco Jiménez, jefe de compras", "Sé qué cooperativa tendrá buen aceite en marzo antes que su presidente. Nada de eso está en el "
             "ordenador."],
            ["Comprador de una de las dos cadenas", "Valcorza es un buen proveedor. Otros cuatro también."],
            ["Presidente de una cooperativa de segundo grado", "Dadnos un suelo y un agrónomo y os daremos nuestro mejor aceite. En 2024 vendimos "
             "al que más pagaba, porque en 2019 nadie nos había prometido nada."],
        ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Valcorza, en el año 2027: <b>1.1</b> Para evaluar la situación "
                  "competitiva del envasado de aceite de oliva en España, identifica el modelo más adecuado de los vistos en el curso, explícalo "
                  "y aplícalo, concluyendo sobre el atractivo del sector para una empresa como Valcorza (35%). <b>1.2</b> Identifica la "
                  "estrategia competitiva que sigue cada uno de los tres negocios principales de Valcorza y apóyala con evidencias del caso, "
                  "incluidas las ventas y el beneficio bruto por kilo (35%). <b>1.3</b> Define qué barreras de entrada protegen cada uno de esos "
                  "negocios y cuál está más expuesto (30%).",
             answer="<h4>Estructura</h4><p>Tres partes, con pesos 35/35/30: las cinco fuerzas de Porter del envasado de aceite con un "
                    "veredicto; la estrategia genérica de cada negocio, demostrada con euros por kilo; las barreras de cada negocio y el más "
                    "débil.</p>"
                    "<h4>1.1 El modelo: las cinco fuerzas de Porter</h4><p>Las cinco fuerzas explican el beneficio que permite un sector a "
                    "largo plazo: rivalidad, amenaza de entrada, sustitutos y poder de negociación de clientes y de proveedores. Cuanto más "
                    "fuertes son, menos beneficio queda. El sector es <b>el envasado y la venta de aceite de oliva en España</b>, sobre todo a "
                    "través de supermercados.</p><ul>"
                    "<li><b>Clientes: muy alto.</b> Dos cadenas se llevan el 55% del volumen de Valcorza, fijan precio y especificación y pueden "
                    "cambiar a «otros cuatro»; la marca blanca pasó del 52% al 61% del aceite vendido en supermercados.</li>"
                    "<li><b>Proveedores: medio, muy alto en sequía.</b> Unas 40 cooperativas fragmentadas en un año normal; en 2024 vendieron por "
                    "adelantado a grupos integrados y una línea estuvo parada seis semanas.</li>"
                    "<li><b>Rivalidad: alta.</b> Muchas envasadoras con un producto indiferenciado, grupos cooperativos con olivar propio (el "
                    "concurso perdido de cinco litros), una marca multinacional de 14.000 t.</li>"
                    "<li><b>Sustitutos: medio a alto.</b> Girasol y aceites de semillas: el consumo bajó de 400.000 a 300.000 t cuando el precio "
                    "se triplicó.</li>"
                    "<li><b>Entrada: media.</b> Envasar exige poca tecnología, pero una marca, la referencia en las cadenas y un suministro "
                    "seguro llevan años.</li></ul>"
                    "<p class=\"reco\">Veredicto: un sector <b>poco atractivo</b> en España. Las cadenas se quedan el valor aguas abajo y la "
                    "cosecha decide los costes aguas arriba; el 5,5% de margen EBITDA de Valcorza, y los 4,0 M€ de 2024, son el síntoma.</p>"
                    "<h4>1.2 La estrategia de cada negocio</h4>" + WORK(
                        STEP("Ventas y beneficio bruto por kilo", "Ventas y beneficio bruto de cada negocio entre su volumen (Anexo 1); "
                             "millones de euros entre miles de toneladas da euros por kilo.",
                             f="€ por kilo = millones de € ÷ miles de toneladas",
                             calc=["Marca España, ventas: 96 / 16 = 6,00 €/kg",
                                   "Marca blanca, ventas: 150 / 34 = 4,41 €/kg",
                                   "Exportación, ventas: 56 / 8 = 7,00 €/kg",
                                   "Marca España, beneficio bruto: 17,3 / 16 = 1,08 €/kg",
                                   "Marca blanca, beneficio bruto: 9,0 / 34 = 0,26 €/kg",
                                   "Exportación, beneficio bruto: 14,6 / 8 = 1,83 €/kg"],
                             r="Un kilo exportado deja siete veces el beneficio bruto de un kilo de marca blanca.")) +
                    "<ul><li><b>Marca blanca: liderazgo en costes.</b> La envasadora fiable más barata, compra al contado, planta llena, 0,26 "
                    "€/kg de beneficio bruto: el volumen es la única palanca.</li>"
                    "<li><b>Marca Valcorza en España: diferenciación amplia basada en la confianza,</b> debilitada: 6,00 €/kg frente a 4,41 "
                    "€/kg del mismo aceite en la botella de la cadena, pero su marketing se ha convertido en promociones. En el reloj de Bowman "
                    "se desliza de la diferenciación hacia la estrategia híbrida.</li>"
                    "<li><b>Exportación: diferenciación enfocada.</b> Un segmento premium estrecho (origen, premios, historia) que paga 7,00 "
                    "€/kg.</li></ul>"
                    "<p class=\"reco\">El riesgo es quedarse <b>atrapada en el medio</b>: una planta y un modelo de compras al servicio de una "
                    "estrategia de costes y de dos de diferenciación; la mezcla que sirve para la marca blanca es justo lo que rechaza el "
                    "comprador estadounidense.</p>"
                    "<h4>1.3 Barreras de entrada</h4><ul>"
                    "<li><b>Marca blanca: bajas.</b> Cualquier envasadora con capacidad puede presentarse; las cadenas cambian de proveedor en "
                    "cada concurso. Las únicas barreras son la escala y la fiabilidad.</li>"
                    "<li><b>Marca en España: medias.</b> 60 años de marca, liderazgo regional y referencias; pero las cadenas controlan el "
                    "lineal.</li>"
                    "<li><b>Exportación: medias y en aumento.</b> Importadores, premios y reconocimiento; la barrera de verdad es el aceite "
                    "trazable de finca única, que la propia Valcorza no tiene.</li></ul>"
                    "<p class=\"reco\">El negocio más expuesto es la <b>marca blanca</b>: el 48% de las ventas sin barreras y con un cliente "
                    "poderoso. Valcorza debe protegerlo con precios indexados, no con más volumen, y levantar barreras donde gana dinero: "
                    "suministro trazable y marca en el exterior.</p>"),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL y DAFO",
             stem="Teniendo en cuenta el entorno general del sector del aceite y la posición de Valcorza a comienzos de 2027: <b>2.1</b> "
                  "Identifica el modelo más adecuado de los vistos en el curso para analizar el entorno general, explícalo y aplícalo a "
                  "Valcorza, señalando los tres factores de mayor impacto (40%). <b>2.2</b> Elabora un análisis DAFO de Valcorza con evidencias "
                  "del caso (35%). <b>2.3</b> Deriva del DAFO dos opciones estratégicas que crucen factores internos y externos e indica cuál "
                  "priorizarías (25%).",
             answer="<h4>Estructura</h4><p>El PESTEL en una tabla con un hecho por factor y su efecto, y después los tres factores que más "
                    "pesan; una tabla DAFO; dos opciones cruzadas y una elección.</p>"
                    "<h4>2.1 El modelo: PESTEL</h4><p>El PESTEL recorre el macroentorno en seis grupos de factores (políticos, económicos, "
                    "sociales, tecnológicos, ecológicos y legales) para encontrar las oportunidades y amenazas que la empresa no controla. Lo "
                    "valioso no es la lista sino ordenarla por impacto.</p>" + WORK(
                        STEP("Lo violento que fue el entorno", "Oscilación del precio y caída del consumo (Anexo 1).",
                             calc=["Precio 2024 sobre 2019: 7,9 / 2,4 = 3,3 veces",
                                   "Consumo de 2019 a 2024: 300 / 400 − 1 = −25%"],
                             r="El precio se triplicó y los hogares compraron una cuarta parte menos de aceite en cinco años.")) + T([
                        ["Políticos", "Política agraria europea; aranceles de EE. UU. y China a la alimentación europea", "Medio: el margen de exportación depende de la política comercial"],
                        ["Económicos", "Granel de 2,4 a 7,9 €/kg y vuelta a 4,1; inflación; los hogares se pasan al girasol", "Muy alto"],
                        ["Sociales", "Dieta mediterránea y tendencia a la salud fuera; los hogares jóvenes españoles cocinan menos", "Alto: crecimiento fuera, declive en casa"],
                        ["Tecnológicos", "El olivar en seto abarata el cultivo; trazabilidad digital, códigos QR, venta en línea", "Alto: la trazabilidad es un criterio de compra"],
                        ["Ecológicos", "Sequía de 2023–2024, dotaciones de agua a la mitad, cambio climático", "Muy alto: decide el suministro y el precio"],
                        ["Legales", "Normas de etiquetado y origen del AOVE; autorizaciones de complementos; huella de carbono exigida por las cadenas desde 2028", "Medio"],
                    ], ["Factor", "Evidencia del caso", "Impacto en Valcorza"]) +
                    "<p class=\"reco\">Los tres factores de mayor impacto: <b>ecológico</b> (sequía y agua), <b>económico</b> (volatilidad del "
                    "precio) y <b>social</b> (el consumo baja en casa y sube fuera). Los tres alejan a Valcorza de la compra al contado y del "
                    "lineal español.</p>"
                    "<h4>2.2 DAFO</h4>" + T([
                        ["Fortalezas", "Saber comprar y mezclar; 40 cooperativas; panel de cata; primera marca de aceite de oliva de España en "
                         "volumen; 26% de margen en exportación; planta de 80.000 t"],
                        ["Debilidades", "85% de compra al contado; 55% del volumen con dos cadenas; sin trazabilidad; decisiones en una "
                         "persona; el conocimiento de compras en Paco Jiménez; incentivos por toneladas"],
                        ["Oportunidades", "Importaciones de EE. UU. en índice 131 y exportación de AOVE envasado en 140; cosmética del olivo de "
                         "40 a 110 M€; cooperativas que quieren un suelo; subproductos con valor"],
                        ["Amenazas", "Nuevas sequías; rivales integrados; marcas de las cadenas (61%); sustitutos; huella de carbono desde 2028; "
                         "límite de deuda"],
                    ], ["", "Evidencia"]) +
                    "<h4>2.3 Opciones cruzadas</h4><ul>"
                    "<li><b>Fortalezas con oportunidades</b>: usar la relación con las cooperativas y el panel de cata para asegurar aceite "
                    "trazable de las cooperativas que quieren un suelo, y venderlo como AOVE premium de finca única en Estados Unidos.</li>"
                    "<li><b>Debilidades frente a amenazas</b>: reducir la dependencia de la compra al contado y de dos cadenas: suministro "
                    "contratado y precios indexados en la marca blanca.</li></ul>"
                    "<p class=\"reco\">Priorizar <b>primero la opción defensiva y después la ofensiva</b>: la sequía demostró que la debilidad "
                    "puede llevarse tres cuartas partes del EBITDA en un año; los mismos contratos que la cubren dan el aceite trazable que "
                    "necesita la exportación, así que un solo movimiento sirve para las dos.</p>"),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Cadena de valor y VRIO",
             stem="Teniendo en cuenta los recursos y capacidades que Valcorza ha construido desde 1962: <b>3.1</b> Describe la cadena de valor "
                  "de Valcorza, identificando las actividades en las que crea más valor y en las que es más débil (35%). <b>3.2</b> Identifica "
                  "el modelo más adecuado de los vistos en el curso para valorar si un recurso da una ventaja sostenible, explícalo y aplícalo "
                  "a cinco recursos o capacidades de Valcorza (40%). <b>3.3</b> Identifica la capacidad que le falta a Valcorza para crecer en "
                  "exportación premium y explica cómo debería construirla (25%).",
             answer="<h4>Estructura</h4><p>La cadena de valor de Porter, primero las actividades primarias y después las de apoyo, cada una "
                    "marcada como fuerte o débil; una tabla VRIO de cinco recursos; la capacidad que falta y cómo construirla.</p>"
                    "<h4>3.1 La cadena de valor</h4><p>La cadena de valor divide la empresa en actividades primarias (logística de entrada, "
                    "operaciones, logística de salida, marketing y ventas, servicio) y de apoyo (aprovisionamiento, tecnología, recursos "
                    "humanos, infraestructura) para ver dónde nacen el valor y el coste.</p>" + WORK(
                        STEP("Lo llena que está la planta y por qué importa la marca blanca", "Volumen entre capacidad, con y sin marca blanca.",
                             calc=["Utilización: 62 / 80 = 78%",
                                   "Sin marca blanca: (62 − 34) / 80 = 35%"],
                             r="La marca blanca es lo que reparte el coste fijo de la planta.")) +
                    "<ul><li><b>Aprovisionamiento y logística de entrada: el núcleo y el riesgo.</b> 40 cooperativas, compra al contado, panel "
                    "de cata: fuerte en un año normal, expuesto en una sequía.</li>"
                    "<li><b>Operaciones: fuertes.</b> Mezclas de sabor estable, refinería y tres líneas al 78% de su capacidad.</li>"
                    "<li><b>Logística de salida: suficiente</b> para las plataformas de los supermercados.</li>"
                    "<li><b>Marketing y ventas: débiles en España, prometedores fuera.</b> 3 M€ casi todo en promociones; el importador es "
                    "dueño del cliente de exportación; tienda en línea de 1,2 M€.</li>"
                    "<li><b>Tecnología: débil.</b> El ERP registra depósitos, no olivares; no hay trazabilidad.</li>"
                    "<li><b>Recursos humanos e infraestructura: débiles.</b> Incentivos por toneladas, el conocimiento en un comprador, las "
                    "decisiones en el consejero delegado.</li></ul>"
                    "<p class=\"reco\">El valor se crea comprando y mezclando; los eslabones débiles son la tecnología, los sistemas de personas "
                    "y el lado del cliente.</p>"
                    "<h4>3.2 VRIO</h4><p>Un recurso da una ventaja sostenible solo si es Valioso, Raro, difícil de Imitar y la Organización está "
                    "preparada para explotarlo.</p>" + T([
                        ["Relación con 40 cooperativas", "Sí", "Sí", "Sí (décadas, confianza)", "No (en la cabeza de una persona)", "Ventaja sin explotar"],
                        ["Mezcla y panel de cata", "Sí", "En parte", "En parte", "Sí", "Ventaja temporal"],
                        ["Planta de 80.000 t", "Sí", "No", "No", "Sí", "Paridad"],
                        ["Marca Valcorza en España", "Sí", "Sí", "Sí (60 años)", "En parte (promociones)", "Ventaja que se erosiona"],
                        ["Saber exportar e Inés", "Sí", "Sí", "En parte", "No (equipo de siete, sin suministro propio)", "Ventaja sin explotar"],
                    ], ["Recurso", "V", "R", "I", "O", "Resultado"]) +
                    "<p class=\"reco\">Los mejores recursos son relacionales e intangibles, y el hueco está en la O: la empresa no está "
                    "organizada para explotarlos.</p>"
                    "<h4>3.3 La capacidad que falta: el suministro trazable</h4><p>La exportación premium necesita aceite trazable hasta el "
                    "olivar y la campaña; por eso Valcorza perdió al importador de Chicago.</p><ul>"
                    "<li><b>Construirla con socios</b>: contratos con cuatro cooperativas, seis agrónomos en los olivares, una prima de "
                    "trazabilidad de 0,10 €/kg.</li>"
                    "<li><b>Sistemas</b>: programa de trazabilidad conectado al ERP y el QR en cada botella de exportación.</li>"
                    "<li><b>Personas</b>: poner por escrito y transmitir lo que sabe Paco Jiménez, y nombrar un sucesor antes de que se "
                    "jubile.</li></ul>"
                    "<p class=\"reco\">Es una capacidad que se construye con contratos, no comprando tierra: convierte la relación con las "
                    "cooperativas, la ventaja sin explotar de Valcorza, en una fuente de ventaja sostenible.</p>"),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Grupos de interés, materialidad ESG y economía circular",
             stem="Teniendo en cuenta la sequía de 2023–2024 y lo que ahora piden a Valcorza las cadenas, los importadores y las cooperativas: "
                  "<b>4.1</b> Identifica los principales grupos de interés de Valcorza, sitúalos según su poder y su interés y explica qué "
                  "espera cada uno de la empresa en sostenibilidad (30%). <b>4.2</b> Realiza un análisis de materialidad y justifica los tres "
                  "asuntos ESG más materiales para Valcorza (35%). <b>4.3</b> Propón cómo puede Valcorza convertir la economía circular y sus "
                  "compromisos de sostenibilidad en una fuente de diferenciación y no solo en un coste, con iniciativas y metas concretas (35%).",
             answer="<h4>Estructura</h4><p>Un mapa de grupos de interés en cuatro cuadrantes con sus expectativas; un análisis de "
                    "materialidad en dos ejes con tres asuntos; tres iniciativas con metas y cómo crea valor cada una.</p>"
                    "<h4>4.1 Grupos de interés</h4><p>El mapa de poder e interés sitúa a cada grupo en uno de cuatro cuadrantes: gestionar de "
                    "cerca (mucho poder, mucho interés), mantener satisfecho, mantener informado y vigilar.</p>" + T([
                        ["Cadenas de supermercados", "Gestionar de cerca", "Huella de carbono desde 2028, suministro estable, precio"],
                        ["Cooperativas y agricultores", "Gestionar de cerca", "Un precio suelo, ayuda técnica, un comprador que cumpla su palabra"],
                        ["Accionistas familiares", "Gestionar de cerca", "Supervivencia, dividendos, sucesión; Joaquín quiere ingresos estables"],
                        ["Bancos", "Mantener satisfecho", "Deuda por debajo de 3,5 veces el EBITDA"],
                        ["Importadores y consumidores de EE. UU.", "Mantener satisfecho", "Origen, trazabilidad, mensajes de sostenibilidad creíbles"],
                        ["Empleados", "Mantener informado", "Empleo en Mengíbar, incentivos justos"],
                        ["Comunidad local y confederación hidrográfica", "Vigilar", "Uso del agua, empleo rural"],
                    ], ["Grupo de interés", "Cuadrante", "Qué espera"]) +
                    "<h4>4.2 Materialidad</h4><p>El análisis de materialidad cruza la importancia de cada asunto para los grupos de interés con "
                    "su impacto en el negocio (doble materialidad: el impacto de la empresa en el mundo y el del mundo en la empresa). Los tres "
                    "asuntos más materiales:</p><ol>"
                    "<li><b>Agua y resiliencia climática del suministro</b>: la sequía bajó el EBITDA de 15,2 a 4,0 M€; las dotaciones de agua "
                    "se recortaron a la mitad.</li>"
                    "<li><b>Trazabilidad y compra responsable</b>: por falta de ella se perdió al importador de Chicago; la renta de los "
                    "agricultores decide si cumplen su palabra.</li>"
                    "<li><b>Carbono y envases</b>: las cadenas pedirán la huella de cada producto desde 2028; sin datos, Valcorza pierde "
                    "concursos.</li></ol>"
                    "<p>Menos material: el parque solar (reduce las emisiones de la familia, pero no tiene que ver con el negocio del "
                    "aceite).</p>"
                    "<h4>4.3 La sostenibilidad como diferenciación</h4><ul>"
                    "<li><b>Economía circular: los residuos se convierten en negocio.</b> Las hojas y el orujo que hoy se venden baratos pasan a "
                    "ser extractos de polifenoles con la empresa de Granada (45% de margen). Meta: el 100% de las hojas y el orujo con un uso de "
                    "valor en 2029.</li>"
                    "<li><b>Olivares trazables y eficientes en agua.</b> Los agrónomos de la opción B ayudan a las cuatro cooperativas a "
                    "gastar menos agua y a certificar el origen; el aceite se vende en Estados Unidos con una historia de olivar y agua "
                    "verificada. Meta: 25.000 t trazables desde 2027 y un 20% menos de agua por kilo de aceite en 2030.</li>"
                    "<li><b>Huella de carbono antes de que la pidan.</b> Medir la huella de cada producto en 2027, un año antes de que la exijan "
                    "las cadenas: un motivo para ganar el próximo concurso, no para perderlo.</li></ul>"
                    "<p class=\"reco\">La sostenibilidad rinde cuando está ligada a la ventaja: aquí asegura el suministro, cobra una prima fuera "
                    "y protege los contratos de marca blanca. Hay que comunicarla con datos verificados, o se convierte en greenwashing.</p>"),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Integración vertical y costes de transacción",
             stem="Teniendo en cuenta la sequía y las dos propuestas de suministro que hay sobre la mesa: <b>5.1</b> Identifica el modelo de "
                  "los vistos en el curso que explica cuándo debe una empresa integrar verticalmente una actividad, explícalo junto con las "
                  "opciones entre mercado y jerarquía (30%). <b>5.2</b> Evalúa las opciones A y B con las cifras del Anexo 2: para A, el ahorro "
                  "anual al precio medio de 2019–2026, el plazo de recuperación, el resultado en 2019 y en 2024 y el efecto sobre el límite de "
                  "los bancos; para B, su coste anual y el efecto del techo en 2024 y del suelo en 2019 (45%). <b>5.3</b> Recomienda una "
                  "estrategia de suministro y explica qué compra de verdad Valcorza con cada opción (25%).",
             answer="<h4>Estructura</h4><p>La teoría de los costes de transacción y la gama de opciones entre mercado e integración; la opción "
                    "A en cifras y la opción B en cifras; una recomendación que diga qué se está comprando.</p>"
                    "<h4>5.1 El modelo: los costes de transacción</h4><p>Toda transacción de mercado tiene costes: buscar, negociar, contratar, "
                    "vigilar y hacer cumplir. Una empresa debe integrar una actividad cuando esos costes superan los costes internos de hacerla "
                    "ella misma, lo que ocurre cuando los activos son específicos, la incertidumbre es alta y las transacciones son frecuentes. "
                    "Entre el mercado al contado y la integración completa hay formas híbridas: contratos a largo plazo, alianzas, "
                    "participaciones minoritarias y empresas conjuntas. Tener olivar propio sería integración vertical <b>hacia atrás</b>.</p>"
                    "<p>En Valcorza la incertidumbre es extrema (el precio se multiplicó por 3,3 en cinco años), las transacciones son "
                    "constantes y el activo específico es el aceite trazable de finca única. Los dos argumentos piden salir del mercado al "
                    "contado puro; la pregunta es hasta dónde.</p>"
                    "<h4>5.2 Las dos opciones en cifras</h4>" + WORK(
                        STEP("Opción A: ahorro y plazo de recuperación", "Aceite propio a 3,9 €/kg frente a comprarlo al precio medio de "
                             "2019–2026, 4,4 €/kg, sobre 14.000 t (14 millones de kilos).",
                             calc=["Ahorro anual: (4,4 − 3,9) × 14 = 7,0 M€",
                                   "Recuperación: 52 / 7,0 = 7,4 años"]),
                        STEP("Opción A en un año barato y en uno caro", "La misma comparación a los precios de 2019 y de 2024.",
                             calc=["2019: (2,4 − 3,9) × 14 = −21,0 M€",
                                   "2024: (7,9 − 3,9) × 14 = 56,0 M€",
                                   "Parte de las necesidades cubierta: 14 / 62 = 23%"]),
                        STEP("Opción A y el límite de los bancos", "Deuda después de pagar 52 M€, sobre el EBITDA de 2026.",
                             calc=["Deuda permitida: 3,5 × 17,0 = 59,5 M€",
                                   "Deuda neta con A: 40 + 52 = 92 M€",
                                   "Ratio con A: 92 / 17,0 = 5,4 veces"],
                             r="A rompe con mucho el límite de los bancos: 92 M€ frente a 59,5 M€ permitidos."),
                        STEP("Opción B: coste y efecto", "Prima de 0,10 €/kg sobre 25.000 t más 1,2 M€ de agrónomos y programa; techo y suelo "
                             "frente a los precios de 2024 y de 2019.",
                             calc=["Coste anual: 0,10 × 25 + 1,2 = 3,7 M€",
                                   "Techo en 2024: (7,9 − 5,6) × 25 = 57,5 M€ ahorrados",
                                   "Suelo en 2019: (3,2 − 2,4) × 25 = 20,0 M€ pagados de más",
                                   "Parte de las necesidades cubierta: 25 / 62 = 40%"],
                             r="B cubre el 40% de las necesidades sin capital y en un año como 2024 habría ahorrado 57,5 M€, más de tres "
                               "años de EBITDA.")) +
                    "<ul><li><b>A</b> ahorra 7,0 M€ en un año medio y se recupera en 7,4 años, pero pierde 21,0 M€ en un año barato, cubre el "
                    "23% de las necesidades y una sequía también golpea a sus propios olivos de regadío. Cultivar es una capacidad nueva con "
                    "costes internos altos, y unos olivos que duran 50 años son el activo menos reversible que existe.</li>"
                    "<li><b>B</b> cuesta 3,7 M€ al año: un seguro con una banda de precios, casi el doble de volumen que A y trazabilidad. Su "
                    "riesgo es el oportunismo: cooperativas que rompan el techo en un año como 2024, algo que el suelo, los agrónomos y las "
                    "penalizaciones reducen.</li></ul>"
                    "<h4>5.3 Recomendación</h4><p class=\"reco\">Elegir <b>B</b>, una forma híbrida, ya. Las dos opciones compran <b>un seguro "
                    "contra el riesgo de precio y de suministro</b>, no beneficio: A compra propiedad y rigidez con una deuda que Valcorza no "
                    "puede soportar (5,4 veces frente a 3,5); B compra una banda de precios para el 40% de las necesidades, el aceite trazable "
                    "que necesita la exportación y la lealtad de los agricultores. El 60% restante puede seguir en parte al contado para "
                    "aprovechar los años baratos. Volver a A solo más adelante, como participación minoritaria en una almazara cooperativa, y "
                    "nunca por encima del límite de deuda.</p>"),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Matriz BCG, ciclo de vida de la industria y Ansoff",
             stem="Teniendo en cuenta la cartera de negocios de Valcorza y las opciones de crecimiento que hay sobre la mesa: <b>6.1</b> Sitúa "
                  "los cuatro negocios de Valcorza en la matriz BCG, calculando el crecimiento del mercado y la cuota relativa con los datos del "
                  "Anexo 1, y explica el papel que debe tener cada uno (35%). <b>6.2</b> Identifica la etapa del ciclo de vida de la industria "
                  "del mercado español del aceite, del mercado de exportación y de la cosmética del olivo, con evidencias (25%). <b>6.3</b> "
                  "Clasifica las cinco opciones de crecimiento del Anexo 2 en la matriz de Ansoff, distinguiendo la diversificación "
                  "relacionada de la no relacionada, y ordénalas por beneficio bruto añadido por euro invertido dentro del límite de los "
                  "bancos (40%).",
             answer="<h4>Estructura</h4><p>Crecimiento del mercado y cuota relativa calculados, y después los cuatro negocios en la matriz con "
                    "un papel para cada uno; la etapa del ciclo de vida de tres mercados; Ansoff con una ordenación en cifras y el límite de "
                    "deuda.</p>"
                    "<h4>6.1 La matriz BCG</h4><p>La matriz BCG sitúa cada negocio según el crecimiento de su mercado (eje vertical) y su cuota "
                    "relativa, su cuota entre la del mayor rival (eje horizontal, con el corte en 1): Estrellas, Vacas lecheras, Dilemas y "
                    "Perros. Muestra dónde se genera la caja y dónde conviene invertirla.</p>" + WORK(
                        STEP("Tamaño de los mercados de marca y de marca blanca", "Consumo de los hogares por la cuota de cada uno (Anexo 1).",
                             calc=["Marcas 2019: 400 × 48% = 192,0 miles de t",
                                   "Marcas 2026: 345 × 39% = 134,6 miles de t",
                                   "Variación de las marcas: 134,6 / 192 − 1 = −30%",
                                   "Marca blanca 2019: 400 × 52% = 208,0 miles de t",
                                   "Marca blanca 2026: 345 × 61% = 210,5 miles de t"],
                             r="El mercado de marcas se encoge en torno a un 5% al año; la marca blanca está estancada. La exportación "
                               "mundial de AOVE envasado creció un 40% en siete años, en torno a un 5% al año."),
                        STEP("Cuota relativa", "Volumen de Valcorza entre el del mayor rival (Anexo 1).",
                             calc=["Marca España: 16 / 14 = 1,14",
                                   "Marca blanca: 34 / 52 = 0,65",
                                   "Exportación: 8 / 60 = 0,13"])) +
                    "<ul><li><b>Marca Valcorza en España: Vaca lechera</b> (líder, 1,14; mercado que cae en torno a un 5% al año). Papel: "
                    "mantener, recortar promociones y generar caja (17,3 M€ de beneficio bruto).</li>"
                    "<li><b>Marca blanca: Perro</b> (0,65; mercado estancado). Papel: mantenerla mientras llene la planta, cambiar su precio y "
                    "no hacerla crecer.</li>"
                    "<li><b>Exportación: Dilema</b> (0,13; mercado que crece en torno a un 5% al año, Valcorza +14%). Papel: invertir de forma "
                    "selectiva para convertirse en Estrella en un nicho.</li>"
                    "<li><b>Granel y subproductos: Perro</b>, salvo que los residuos alimenten la cosmética.</li></ul>"
                    "<p class=\"reco\">Una cartera equilibrada usaría la vaca lechera para financiar el dilema de la exportación; hoy el perro "
                    "se lleva la mayor parte de la planta y de los incentivos.</p>"
                    "<h4>6.2 Ciclo de vida</h4><ul>"
                    "<li><b>Aceite de oliva en España: madurez que pasa a declive</b>: consumo de 400 a 345 miles de t, marcas de la cadena en "
                    "el 61%, competencia en precio.</li>"
                    "<li><b>Exportación de AOVE premium: crecimiento</b>: importaciones de EE. UU. en índice 131, exportación mundial envasada "
                    "en 140, Valcorza +14% al año.</li>"
                    "<li><b>Cosmética del olivo: de la introducción al crecimiento</b>: de 40 a 110 M€, todavía pequeña y sin un diseño "
                    "dominante.</li></ul>"
                    "<h4>6.3 Ansoff y la ordenación</h4><ul>"
                    "<li><b>G0</b>, marca blanca para una tercera cadena: <b>penetración de mercado</b>.</li>"
                    "<li><b>G1</b>, marca premium en Estados Unidos: <b>desarrollo de producto</b> en un mercado donde Valcorza ya vende, con "
                    "integración hacia delante en la importación.</li>"
                    "<li><b>G2</b>, nuevos formatos en España: <b>desarrollo de producto</b>.</li>"
                    "<li><b>G3</b>, cosméticos y complementos: <b>diversificación relacionada</b> (la misma materia prima y los mismos "
                    "residuos, con producto y canal nuevos).</li>"
                    "<li><b>G4</b>, parque solar: <b>diversificación no relacionada</b> (no comparte más recurso que la tierra).</li></ul>" + WORK(
                        STEP("Beneficio bruto añadido y rendimiento por euro", "Ventas adicionales en 2029 por margen bruto, entre la "
                             "inversión.",
                             calc=["G1: 40 × 26% = 10,4 M€; 10,4 / 9 = 1,16 por €",
                                   "G2: 12 × 22% = 2,64 M€; 2,64 / 3 = 0,88 por €",
                                   "G3: 10 × 45% = 4,5 M€; 4,5 / 6 = 0,75 por €",
                                   "G4: 2,4 / 28 = 0,09 por €",
                                   "G0: 55 × 5% = 2,75 M€, sin inversión"]),
                        STEP("El límite de los bancos", "Margen que queda por debajo de 3,5 veces el EBITDA.",
                             calc=["Margen disponible: 3,5 × 17,0 − 40 = 19,5 M€",
                                   "G1 + G2 + G3: 9 + 3 + 6 = 18 M€"])) +
                    "<p class=\"reco\">Orden: G1, G2, G3 y después G0; G4 fuera. G1 a G3 caben en los 19,5 M€ disponibles; G4 por sí solo (28 "
                    "M€) rompe el límite. G0 añade 2,75 M€ pero aumenta la dependencia de las cadenas: solo si viene con precios "
                    "indexados.</p>"),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Modelos de negocio digitales del MIT CISR",
             stem="Partiendo de los modelos de digitalización vistos en el curso y de la situación de Valcorza en 2027: <b>7.1</b> Explica en "
                  "detalle el marco de digitalización del MIT y las opciones que contempla (25%). <b>7.2</b> Diagnostica dónde se sitúa hoy "
                  "cada negocio de Valcorza en las dimensiones del modelo y justifícalo (35%). <b>7.3</b> Propón una evolución digital para "
                  "Valcorza coherente con la estrategia competitiva que recomiendas y los cambios de estructura, sistemas y habilidades que "
                  "exige (40%).",
             answer="<h4>Estructura</h4><p>La matriz y sus cuatro modelos; cada negocio situado con evidencias; un camino en dos pasos y lo que "
                    "debe cambiar la organización, con las 7S como lista de control.</p>"
                    "<h4>7.1 El marco del MIT CISR</h4><p>Dos dimensiones. <b>Conocimiento del cliente final</b>: parcial (otro es dueño de "
                    "la relación) o completo. <b>Diseño del negocio</b>: cadena de valor (la empresa controla su propia cadena) o ecosistema "
                    "(coordina socios que sirven al cliente). Cuatro modelos:</p><ul>"
                    "<li><b>Proveedor</b> (cadena de valor, conocimiento parcial): vende a través de otros; presión para competir en coste.</li>"
                    "<li><b>Omnicanal</b> (cadena de valor, conocimiento completo): es dueño de la relación en canales físicos y digitales.</li>"
                    "<li><b>Productor modular</b> (ecosistema, conocimiento parcial): un producto que se conecta a muchos ecosistemas.</li>"
                    "<li><b>Impulsor del ecosistema</b> (ecosistema, conocimiento completo): el destino para una necesidad del cliente, que "
                    "selecciona la oferta de terceros.</li></ul><p>Los modelos con conocimiento completo del cliente tienden a crecer más y a "
                    "tener más margen.</p>"
                    "<h4>7.2 Diagnóstico: proveedor casi en todo</h4>" + WORK(
                        STEP("Cuánto vende Valcorza a clientes que conoce", "Ventas de la tienda en línea entre las ventas totales, 2026.",
                             calc=["Parte en línea: 1,2 / 310 = 0,4%"],
                             r="El 99,6% de las ventas pasa por alguien que es dueño del cliente.")) +
                    "<ul><li><b>Marca blanca: Proveedor puro.</b> La cadena es dueña de la marca, del lineal y de los datos de la tarjeta de "
                    "fidelización.</li>"
                    "<li><b>Marca en España: Proveedor con marca.</b> El consumidor conoce Valcorza, pero las cadenas tienen los datos y "
                    "deciden las promociones.</li>"
                    "<li><b>Exportación: Proveedor a través de importadores</b>, con un primer paso hacia lo omnicanal: la tienda en línea y "
                    "el QR piloto en 200.000 botellas.</li>"
                    "<li><b>Diseño del negocio: cadena de valor</b>, con un eslabón débil: el ERP registra depósitos, no olivares.</li></ul>"
                    "<p class=\"reco\">Valcorza es un Proveedor, el modelo que acaba compitiendo en coste, justo donde gana 0,26 €/kg.</p>"
                    "<h4>7.3 La evolución</h4><p>Estrategia competitiva: <b>diferenciación enfocada en el origen trazable</b> en la exportación "
                    "y en los formatos premium, manteniendo eficiente la marca blanca.</p><ol>"
                    "<li><b>2027–2028, de Proveedor a Omnicanal en el negocio premium</b>: trazabilidad del olivar a la botella, un QR en cada "
                    "botella de exportación que muestre el olivar, la campaña y el agricultor; oficina de importación propia en Estados Unidos; "
                    "tienda en línea y suscripciones; una base de datos de clientes. Indicadores: parte de las ventas a clientes conocidos, "
                    "tasa de repetición.</li>"
                    "<li><b>La marca blanca sigue siendo Proveedor, pero eficiente</b>: datos de carbono y de origen enviados en formato digital "
                    "a los sistemas de las cadenas, para que Valcorza sea la envasadora con la que es más fácil trabajar. Sin aspirar a ser "
                    "Impulsor del ecosistema: le faltan la escala y el cliente.</li></ol>"
                    "<p><b>Lo que debe cambiar la organización (7S)</b>:</p><ul>"
                    "<li><b>Estructura</b>: una unidad de exportación y premium con su propia cuenta de resultados, no un rincón del "
                    "departamento comercial.</li>"
                    "<li><b>Sistemas</b>: programa de trazabilidad conectado al ERP; incentivos por beneficio bruto, no por toneladas.</li>"
                    "<li><b>Habilidades y personal</b>: marketing digital en Nueva Jersey, datos, agronomía; un sucesor para el jefe de "
                    "compras.</li>"
                    "<li><b>Estilo</b>: Manuel delega las decisiones en los responsables de cada negocio.</li></ul>"
                    "<p class=\"reco\">La tecnología es barata; el cambio es organizativo, y es la verdadera prueba del plan.</p>"),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2030",
             stem="Partiendo de la situación empresarial descrita en el caso y de todo lo aprendido a lo largo del curso: <b>8.1</b> ¿Cuál es "
                  "tu recomendación estratégica final a Inés Valcorza para el consejo del 18 de febrero de 2027? Haz una propuesta cualitativa "
                  "y cuantitativa del plan estratégico que Valcorza debería abordar en el periodo 2027–2030, que cubra el suministro, la cartera "
                  "y el crecimiento, y la organización (80%). <b>8.2</b> Identifica los tres riesgos principales de tu plan y los indicadores, "
                  "con sus metas, que el consejo debería seguir cada trimestre (20%).",
             answer="<h4>Estructura</h4><p>Recomendación en una frase; diagnóstico; el plan en tres ejes; las cifras con sus supuestos; riesgos y "
                    "cuadro de mando.</p>"
                    "<h4>8.1 Recomendación</h4><p class=\"reco\">Asegurar el aceite con <b>contratos, no con tierra</b>; hacer de Valcorza una "
                    "<b>marca de origen trazable</b> que crece fuera, financiada por la marca española; mantener eficiente la marca blanca pero "
                    "cambiar su precio; decir no a la finca y al parque solar; y dar a la empresa la organización de una compañía que dirigirá "
                    "Inés.</p>"
                    "<p><b>Diagnóstico</b>: un sector poco atractivo en casa (cadenas poderosas, costes que decide la cosecha), una cartera en "
                    "la que un perro aporta la mitad de las ventas y un dilema gana el mejor margen, recursos valiosos que la organización no "
                    "explota y un límite de deuda que impide hacerlo todo.</p><ol>"
                    "<li><b>Suministro</b>: opción B en 2027 (25.000 t, el 40% de las necesidades, con suelo y techo); el resto al contado; lo "
                    "que sabe Paco Jiménez, por escrito, y un sucesor contratado.</li>"
                    "<li><b>Cartera y crecimiento</b>: G1 marca premium en Estados Unidos, G2 nuevos formatos, G3 cosmética como prueba por "
                    "etapas (2 M€ primero y el resto solo si funciona el canal farmacia). Marca blanca: ninguna tercera cadena salvo que el "
                    "contrato indexe el precio al del granel. Ni finca ni parque solar (no relacionado, y rompe el límite).</li>"
                    "<li><b>Organización</b>: tres unidades de negocio (marca España, marca blanca, exportación y premium) con su propia cuenta "
                    "de resultados; incentivos por beneficio bruto; un protocolo familiar y un segundo consejero independiente; Inés como "
                    "directora general en 2028 y Manuel como presidente.</li></ol>"
                    "<h4>Las cifras</h4><p>Supuestos: las opciones alcanzan las ventas del Anexo 2 en 2029; la marca española sigue perdiendo un "
                    "4% al año; 4 M€ al año de nuevos gastos generales (oficina de importación, red de ventas en farmacia); 4 M€ al año de flujo "
                    "de caja libre para reducir deuda.</p>" +
                    WORK(
                        STEP("Beneficio bruto ganado y perdido hasta 2029", "Las tres opciones a su margen; la marca pierde un 4% al año "
                             "durante tres años, en torno a un 12%.",
                             calc=["Opciones: 10,4 + 2,6 + 4,5 = 17,5 M€",
                                   "Beneficio bruto perdido por la marca: 17,3 × 12% = 2,1 M€",
                                   "Ventas perdidas por la marca: 96 × 12% = 11,5 M€"]),
                        STEP("EBITDA y ventas en 2029", "EBITDA de 2026 más las opciones, menos la pérdida de la marca, el coste de B y "
                             "los nuevos gastos generales.",
                             calc=["EBITDA 2029: 17,0 + 17,5 − 2,1 − 3,7 − 4,0 = 24,7 M€",
                                   "Ventas 2029: 310 + 40 + 12 + 10 − 11,5 = 360,5 M€",
                                   "Margen EBITDA: 24,7 / 360,5 = 6,9%",
                                   "Exportación 2026: 56 / 310 = 18%",
                                   "Exportación 2029: (56 + 40) / 360,5 = 27%"]),
                        STEP("Deuda en el pico y en 2029", "Inversiones de 18 M€ frente al límite de los bancos.",
                             calc=["Ratio en el pico: (40 + 18) / 17,0 = 3,4 veces",
                                   "Deuda neta 2029: 40 + 18 − 12 = 46 M€",
                                   "Ratio 2029: 46 / 24,7 = 1,9 veces"],
                             r="El plan cabe, pero muy justo en el pico: hay que escalonar las inversiones (G2 primero, G1 a 3 M€ al año, "
                               "G3 en dos etapas).")) +
                    ""
                    "<h4>8.2 Riesgos e indicadores</h4><ul>"
                    "<li><b>Otra sequía y cooperativas que rompan el techo</b>: las penalizaciones, el suelo en los años baratos y los "
                    "agrónomos crean lealtad; mantener flexible el 60% de las necesidades.</li>"
                    "<li><b>Fracaso del lanzamiento premium en EE. UU. o subida de aranceles</b>: liberar 3 M€ al año y parar si las ventas no "
                    "alcanzan el hito.</li>"
                    "<li><b>Sucesión y personas clave</b>: el papel de Manuel y lo que sabe Paco Jiménez; protocolo familiar y un sucesor en "
                    "compras en 2027.</li></ul>" + T([
                        ["Financiera", "EBITDA; deuda neta sobre EBITDA", "24,7 M€ en 2029; nunca por encima de 3,2 veces después de 2027"],
                        ["Clientes", "Peso de la exportación en las ventas", "Del 18% al 27%"],
                        ["Procesos", "Aceite contratado y trazable", "40% de las necesidades desde 2027; el 100% de las botellas de exportación con QR"],
                        ["Aprendizaje", "Incentivos por beneficio bruto; sucesor en compras", "En marcha a finales de 2027"],
                    ], ["Perspectiva", "Indicador", "Meta"]) +
                    "<p class=\"reco\">El consejo debería revisar los indicadores cada trimestre y parar G1 o G3 si fallan dos hitos "
                    "seguidos.</p>"),
    ],
)

CASES = [VALCORZA]
