"""Material del curso: el caso de clase del profesor (Termoibérica), los casos de clase con sus preguntas de debate, las preguntas de las
diapositivas y un repaso rápido de teoría (nuevo). Los enunciados están resumidos; las respuestas modelo se han escrito para esta página."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

BULLI = dict(
    id="qz-c03", kind="course", order=3,
    title="elBulli: propósito, niveles de estrategia y grupos de interés",
    toc="elBulli (caso de clase)",
    top=[2, 1],
    meta="Fundamentos de estrategia, misión y grupos de interés, 10 puntos",
    card=dict(sector="Alta cocina", type="Fundamentos de estrategia y grupos de interés",
              brief="El restaurante de Ferran Adrià, cinco veces el mejor del mundo, servía a unos 8.000 comensales por temporada, vivía de libros, productos y alianzas, y debía decidir su futuro.",
              ask="¿Es elBulli un negocio, qué estrategia sigue en cada nivel y adónde debería ir?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso elBulli, caso de clase",
             title="elBulli: el mejor restaurante del mundo, pero ¿es un negocio?",
             sub="Caso sobre propósito, niveles de la estrategia y grupos de interés"),
    source="El caso de clase del módulo 1: las preguntas son las que plantea sobre elBulli la presentación de introducción; los puntos se han "
           "añadido aquí para practicar. No hay texto del caso: el enunciado está redactado en el formato del curso a partir de hechos públicos "
           "ampliamente difundidos y se sitúa a finales de 2009; las cifras son aproximadas, tal como las publicó la prensa.",
    context=[
        "<h4>1. elBulli: de un minigolf al mejor restaurante del mundo</h4>",
        "<p>A finales de 2009 elBulli acababa de ser elegido mejor restaurante del mundo por cuarto año consecutivo y por quinta vez en ocho años. "
        "Tenía tres estrellas Michelin desde 1997, su chef había salido en la portada de The New York Times Magazine y había sido invitado a la "
        "documenta, la gran exposición de arte contemporáneo de Kassel. Sin embargo, el restaurante que estaba en el centro de todo servía a unos "
        "cincuenta comensales por noche, solo abría medio año y, según casi todas las fuentes, no ganaba dinero. Su chef, Ferran Adrià, y su socio, "
        "Juli Soler, tenían que decidir en qué debía convertirse elBulli.</p>",
        "<p><b>Orígenes.</b> En 1961 un matrimonio alemán, Hans y Marketa Schilling, abrió un minigolf en Cala Montjoi, una pequeña cala cerca de "
        "Roses, en la Costa Brava, a la que se llega por una carretera estrecha y llena de curvas. Le pusieron el nombre de sus bulldogs franceses. "
        "Con los años se convirtió en un chiringuito con parrilla y después en un restaurante de cocina de estilo francés, que obtuvo su primera "
        "estrella Michelin en 1976. En 1981 llegó Juli Soler como director; él llevaría la sala y la gestión mientras la cocina encontraba su propia "
        "voz.</p>",
        "<p><b>El chef.</b> Ferran Adrià nació en 1962 en L'Hospitalet de Llobregat, junto a Barcelona. Empezó fregando platos en un hotel de Ibiza, "
        "aprendió cocina clásica en cocinas profesionales y, en 1983, durante el servicio militar, pasó un mes en prácticas en elBulli. Entró en la "
        "cocina en 1984 y en 1987 ya era su único jefe de cocina. En 1990, el año de la segunda estrella Michelin, Adrià y Soler compraron el "
        "restaurante a los Schilling. La tercera estrella llegó en 1997.</p>",
        "<p>En sus primeros años con Adrià la cocina trabajaba como otros grandes restaurantes de la época, reproduciendo y afinando la alta cocina "
        "francesa. El giro llegó cuando Adrià decidió que elBulli no debía copiar, sino crear: un plato se juzgaría por si era nuevo, y el restaurante "
        "existiría para explorar lo que podía llegar a ser la cocina.</p>",
        "<h4>2. Un método para crear</h4>",
        "<p><b>Técnicas y conceptos.</b> Desde los años noventa la cocina desarrolló una corriente de técnicas e ideas que se extendieron por todo el "
        "mundo: espumas hechas con sifón, gelatinas calientes, esferificaciones (líquidos servidos en esferas de piel finísima que estallan en la "
        "boca), versiones deconstruidas de platos conocidos y un juego constante con las temperaturas, las texturas y el orden de la comida. La cena "
        "pasó a ser un menú degustación de unos treinta platos pequeños o más, pensados para sorprender, divertir y hacer pensar al comensal sobre lo "
        "que comía. La prensa lo llamó gastronomía molecular; en 2006 Adrià firmó, con los chefs Heston Blumenthal y Thomas Keller y el escritor "
        "gastronómico Harold McGee, una declaración pública que rechazaba la etiqueta y explicaba que su objetivo era la excelencia y la creatividad, "
        "no la ciencia por sí misma.</p>",
        "<p><b>El taller.</b> Para proteger la creatividad de la presión diaria del servicio, elBulli separó ambas cosas. En 1998 abrió elBulliTaller, "
        "un taller en el centro de Barcelona donde Ferran Adrià, su hermano Albert Adrià y Oriol Castro pasaban los meses en que el restaurante "
        "estaba cerrado experimentando con productos y técnicas. Se probaban ideas, se anotaban los fracasos y cada plato se fotografiaba, se "
        "describía y se numeraba en un catálogo general, publicado en sucesivos volúmenes. El menú se renovaba cada temporada.</p>",
        "<p><b>La temporada.</b> El restaurante solo abría unos seis meses al año, solo para cenas, para unos cincuenta comensales por noche: unos "
        "8.000 por temporada. Las solicitudes de reserva superaban, según se publicó, el millón al año, y algunas fuentes hablaban de dos millones, "
        "así que la gran mayoría de quienes lo pedían nunca conseguían mesa. Había comensales que cruzaban el mundo para llegar a una cala al final de "
        "una carretera de montaña y cenar una sola vez.</p>",
        "<p><b>El equipo.</b> En la cocina trabajaban muchos cocineros jóvenes de todo el mundo que pasaban una temporada en prácticas sin cobrar "
        "para aprender el método; haber pasado por elBulli se convirtió en una de las líneas más valoradas de un currículum, y muchos de aquellos "
        "jóvenes acabaron dirigiendo sus propios restaurantes. Soler dirigía la sala, donde el papel de los camareros era explicar y marcar el ritmo "
        "de una comida larga y poco habitual.</p>",
        "<p><b>Compartir.</b> A diferencia de los chefs que guardan sus recetas, elBulli publicaba su trabajo. Los catálogos describían platos y "
        "técnicas con detalle, y restaurantes de todo el mundo adoptaron las espumas, las esferas y los menús degustación de muchos platos pequeños. "
        "La cocina española, vista durante mucho tiempo como seguidora de la francesa, pasó a ser una referencia; en 2003 The New York Times Magazine "
        "llevó a Adrià a su portada en un reportaje sobre España como nuevo centro de la cocina creativa.</p>",
        "<h4>3. El negocio alrededor del restaurante</h4>",
        "<p>El restaurante no estaba pensado para maximizar ingresos. Tenía muy pocas plazas, cerraba medio año, mantenía un equipo numeroso en "
        "cocina y sala y pagaba un taller que no generaba ingresos directos. Adrià dijo públicamente que el restaurante en sí no ganaba dinero; lo "
        "que generaba ingresos era la reputación que creaba, aprovechada por un conjunto de actividades a su alrededor.</p>",
        "<p><b>Libros.</b> Además de los catálogos generales, dirigidos a profesionales, elBulli publicó libros para un público más amplio, como Un "
        "día en elBulli (2008), que seguía una jornada completa del restaurante. <b>Productos.</b> Con Albert Adrià, el grupo lanzó Texturas, una gama "
        "de ingredientes, como gelificantes y productos para esferificar, que permitía a cocineros profesionales y aficionados usar las técnicas de "
        "elBulli. <b>Alianzas.</b> En 2004 Adrià y el grupo hotelero NH Hoteles lanzaron Fast Good, un concepto de comida rápida con ingredientes de "
        "calidad; elBulli se encargó además de la cocina de la Hacienda Benazuza, un hotel cerca de Sevilla, y trabajó con empresas de alimentación y "
        "bebidas en productos nuevos. <b>Catering.</b> Un negocio de catering de elBulli atendía eventos.</p>",
        T([
            ["Restaurante de Cala Montjoi", "Unos cincuenta comensales por noche, solo cenas, unos seis meses al año", "Escaparate: crea la experiencia, la reputación y los premios; según casi todas las fuentes, pierde dinero"],
            ["Taller elBulliTaller (Barcelona, desde 1998)", "Creación durante los meses en que el restaurante está cerrado", "La fuente de platos y técnicas nuevos; un coste puro"],
            ["Catálogos y libros", "Documentan cada plato; libros para profesionales y para el público", "Comparten conocimiento, dan autoridad, aportan ingresos"],
            ["Productos Texturas", "Ingredientes para las técnicas de elBulli, vendidos a cocineros profesionales y aficionados", "Convierten las técnicas en un producto que otros pueden comprar"],
            ["Alianzas y catering", "Fast Good con NH Hoteles (2004), el hotel Hacienda Benazuza, trabajos para empresas de alimentación y bebidas, eventos", "Aportan ingresos a partir de la marca y el saber hacer"],
        ], ["Actividad", "Qué hace", "Papel en el modelo"]),
        "<p><b>Reconocimiento.</b> En la clasificación de los cincuenta mejores restaurantes del mundo que publica la revista Restaurant, votada por "
        "un jurado de chefs, críticos y periodistas gastronómicos, elBulli quedó primero en 2002 y de nuevo todos los años de 2006 a 2009. En 2007 la "
        "participación de Adrià en la documenta 12 llevó la cocina a una de las grandes exposiciones de arte del mundo, señal de hasta dónde había "
        "llegado su trabajo más allá de los restaurantes.</p>",
        "<h4>4. Las tensiones</h4>",
        "<p><b>Economía.</b> Con más de cien solicitudes por cada plaza disponible en una temporada, elBulli podría haber abierto más noches, añadido "
        "mesas o subido mucho los precios. No hizo nada de eso, porque cualquiera de esas medidas habría restado tiempo y atención a la creación. El "
        "valor que creaba era enorme, pero el restaurante capturaba poco; el resto de actividades pagaba la diferencia.</p>",
        "<p><b>Creatividad.</b> El método exigía que cada temporada sorprendiera más que la anterior. Un plato que había asombrado a los comensales unos "
        "años antes podía servirse ya en restaurantes de varios continentes, así que elBulli tenía que ir siempre por delante de sus propios "
        "imitadores. La creación dependía mucho de un grupo pequeño de personas y, sobre todo, del propio Adrià.</p>",
        "<p><b>Personas.</b> El modelo se apoyaba en una corriente de cocineros jóvenes con talento dispuestos a trabajar una temporada sin cobrar, en "
        "un núcleo fiel de colaboradores y en una sala capaz de ofrecer, noche tras noche, una experiencia larga y exigente. Soler y Adrià llevaban más "
        "de veinte años construyendo juntos el restaurante.</p>",
        "<p><b>Identidad.</b> A elBulli se le describía a la vez como restaurante, laboratorio, escuela y marca creativa. Cada descripción apuntaba a "
        "un futuro distinto, a prioridades distintas y a una forma distinta de pagarlo.</p>",
        "<h4>5. La decisión</h4>",
        "<p>A finales de 2009 Adrià y Soler tenían que decidir qué debía ser elBulli en la década siguiente. Las opciones eran amplias: mantener el "
        "restaurante como estaba, financiado por las actividades de su alrededor; convertirlo en un negocio convencional, con más cubiertos y precios "
        "más altos; o transformar elBulli en algo que ya no fuera, ante todo, un restaurante. Mantenerlo todo igual suponía aceptar que la parte más "
        "famosa de elBulli dependería siempre de las demás para sobrevivir. Hacer crecer el restaurante suponía más servicios, más personal y menos "
        "tiempo para el taller. Transformarlo suponía renunciar al lugar que había hecho famoso a elBulli y encontrar otra forma de crear, compartir y "
        "pagar su trabajo. Cada opción afectaría al equipo, a los jóvenes que venían a aprender, a los comensales y críticos que hacían la "
        "reputación, a las empresas socias y al entorno de Cala Montjoi. Antes de decidir, necesitan una respuesta clara a cuatro preguntas:</p>",
        "<ol><li>Dónde está elBulli hoy: por qué se le considera el mejor restaurante del mundo y qué retos tiene.</li>"
        "<li>Si elBulli es un negocio, si podría serlo y si debería serlo, y qué estrategia sigue en los niveles corporativo, competitivo y "
        "funcional.</li>"
        "<li>Cuáles deberían ser su misión y su visión, si va primero la creatividad o el cliente, y qué grupos de interés importan.</li>"
        "<li>Adónde debería ir elBulli y cómo llegaría.</li></ol>",
        "<p>Lo que decidan lo mirarán cocineros y críticos de todo el mundo. Lo más difícil no es encontrar dinero, que la marca puede atraer, sino "
        "decidir para qué existe elBulli.</p>",
    ],
    exhibits=[
        dict(title="Anexo 1. Hitos, 1961 a 2009", html=T([
            ["1961", "Hans y Marketa Schilling abren un minigolf en Cala Montjoi, cerca de Roses"],
            ["1976", "Primera estrella Michelin"],
            ["1981", "Juli Soler llega como director"],
            ["1983 y 1984", "Ferran Adrià pasa un mes en prácticas y después entra en la cocina"],
            ["1987", "Adrià pasa a ser el único jefe de cocina"],
            ["1990", "Segunda estrella Michelin; Adrià y Soler compran el restaurante"],
            ["1997", "Tercera estrella Michelin"],
            ["1998", "Abre en Barcelona el taller elBulliTaller"],
            ["2002", "Primer puesto entre los cincuenta mejores restaurantes del mundo"],
            ["2003", "Portada de The New York Times Magazine"],
            ["2004", "Lanzamiento de Fast Good con NH Hoteles"],
            ["2006", "Declaración pública con otros chefs sobre la nueva cocina; de nuevo primer puesto"],
            ["2007", "Adrià participa en la documenta 12 de Kassel; primer puesto"],
            ["2008", "Se publica Un día en elBulli; primer puesto"],
            ["2009", "Primer puesto por quinta vez"],
        ], ["Año", "Hecho"])),
        dict(title="Anexo 2. El restaurante en cifras (aproximadas, según se publicó ampliamente)", html=T([
            ["Comensales por noche", "Unos 50"],
            ["Meses abierto al año", "Unos 6, solo cenas"],
            ["Comensales por temporada", "Unos 8.000"],
            ["Solicitudes de reserva al año", "Más de 1 millón (algunas fuentes: 2 millones)"],
            ["Platos del menú degustación", "Unos 30 o más"],
            ["Meses al año en el taller", "Unos 6"],
            ["Estrellas Michelin", "3, desde 1997"],
            ["Primer puesto entre los cincuenta mejores restaurantes del mundo", "5 veces: 2002 y de 2006 a 2009"],
        ], ["Concepto", "Cifra"])),
    ],
    questions=[
        dict(pts=2, topic="¿Dónde estamos ahora?",
             stem="¿Dónde está elBulli ahora? ¿Por qué es el mejor restaurante del mundo y cuáles son sus retos?",
             answer="<h4>Estructura</h4><p>Análisis de la situación: interno (qué lo hace único) y externo (qué está cambiando), para terminar en los retos.</p>"
                    "<h4>Análisis</h4><ul><li><b>Por qué es el mejor</b>: una capacidad de innovación culinaria radical (técnicas nuevas, un menú nuevo cada "
                    "temporada), un proceso creativo separado del servicio (seis meses de taller), un equipo y un chef con una reputación sin igual, y una "
                    "experiencia única. En términos VRIO, la capacidad creativa es valiosa, rara, difícil de imitar (tácita, dependiente de la trayectoria, "
                    "socialmente compleja) y el taller la organiza.</li>"
                    "<li><b>Retos</b>: el restaurante pierde dinero (8.000 cubiertos por temporada no pagan un gran equipo creativo); la dependencia de un solo "
                    "chef; la presión de sorprender cada año; la imitación de sus técnicas por otros restaurantes.</li></ul>"
                    "<p class=\"reco\">Conclusión: elBulli es un laboratorio creativo de primer nivel mundial cuyo restaurante no es, por sí solo, un negocio "
                    "sostenible.</p>"),
        dict(pts=1.5, topic="¿Es elBulli un negocio?",
             stem="¿Es elBulli un negocio? ¿Podría serlo? ¿Debería serlo?",
             answer="<p><b>Como restaurante, no</b>: crea un valor enorme (más de un millón de solicitudes para unas 8.000 plazas por temporada indica una disposición a pagar muy "
                    "por encima del precio), pero captura poco, porque la capacidad es mínima y los precios se mantienen asequibles para tratarse de alta cocina.</p>"
                    "<p><b>Podría serlo</b> si capturara más valor: más cubiertos, precios más altos o subastas, o rentabilizando el conocimiento que crea "
                    "(libros, productos como Texturas, alianzas), que es lo que hizo el grupo en su conjunto.</p>"
                    "<p class=\"reco\"><b>¿Debería serlo?</b> Solo si eso no destruye lo que crea el valor: el propósito es la creatividad, no el beneficio. "
                    "La respuesta correcta mantiene protegido el núcleo creativo (una fundación o un laboratorio) y deja que negocios separados capturen el "
                    "valor de la marca y del conocimiento.</p>"),
        dict(pts=2, topic="Los tres niveles de la estrategia",
             stem="¿Qué estrategia sigue elBulli? Responde en los tres niveles: corporativo (qué otros negocios, y por qué), competitivo y funcional (qué "
                  "equipos necesita y en qué deben destacar).",
             answer="<ul><li><b>Corporativo</b>: el grupo se diversifica hacia negocios relacionados que rentabilizan la marca y el conocimiento creativo: "
                    "libros, los productos Texturas, trabajos para empresas de alimentación y bebidas, catering, un hotel y el concepto de comida rápida Fast Good. Es diversificación relacionada: "
                    "comparten la marca y el saber hacer, y financian el laboratorio.</li>"
                    "<li><b>Competitivo</b>: <b>enfoque en diferenciación</b>: una experiencia única e innovadora para un nicho global diminuto de gastrónomos; "
                    "el precio no es la palanca.</li>"
                    "<li><b>Funcional</b>: un equipo creativo (taller) que debe destacar en innovación y documentación; un equipo de cocina que debe destacar en "
                    "la ejecución precisa y constante de platos complejos; un equipo de sala que debe destacar en la experiencia. Los RR. HH. son clave: los "
                    "cocineros jóvenes vienen a aprender.</li></ul>"),
        dict(pts=1.5, topic="Misión, visión y creatividad",
             stem="¿Qué opinas del proceso creativo de elBulli? ¿Debe ir primero la creatividad o el cliente? Redacta una misión y una visión para elBulli.",
             answer="<p>El proceso creativo es la capacidad central: cerrar medio año para crear es lo que hace imposible copiar la experiencia. La "
                    "creatividad va primero <b>en elBulli</b> porque su propuesta de valor es la sorpresa; los clientes vienen a que les sorprendan, así que "
                    "servirles significa innovar. Un restaurante de masas pondría primero la opinión del cliente.</p>"
                    "<p><b>Misión</b>: crear experiencias culinarias nuevas mediante una creatividad constante y compartir el conocimiento con el mundo de la "
                    "gastronomía. <b>Visión</b>: ser el laboratorio de referencia de la innovación culinaria. <b>Valores</b>: creatividad, libertad, rigor, "
                    "generosidad para compartir.</p>"),
        dict(pts=1.5, topic="Grupos de interés",
             stem="¿Qué grupos de interés importan para elBulli y cómo los clasificarías?",
             answer="<p>Usar los atributos de Mitchell (poder, legitimidad, urgencia):</p><ul>"
                    "<li><b>Definitivos</b> (los tres): el chef y los socios (propietarios), el equipo creativo y de cocina.</li>"
                    "<li><b>Dominantes</b> (poder y legitimidad): los comensales y los críticos y guías gastronómicos que hacen la reputación; las empresas "
                    "socias que financian el laboratorio.</li>"
                    "<li><b>Dependientes o latentes</b>: los proveedores de productos raros, la comunidad local de Roses y el entorno de Cala Montjoi, los cocineros "
                    "jóvenes que quieren formarse allí.</li></ul>"
                    "<p class=\"reco\">Implicación: el modelo de negocio debe mantener a bordo al equipo y a quienes hacen la reputación; el dinero viene de "
                    "los negocios relacionados, no de los comensales.</p>"),
        dict(pts=1.5, topic="Adónde ir y cómo",
             stem="¿Adónde debería ir elBulli, en qué podría convertirse y cómo llegaría?",
             answer="<p>Dos caminos coherentes: (a) <b>mantener el restaurante</b> pero capturar más valor (más cubiertos o precios más altos) y proteger "
                    "la temporada creativa; (b) <b>convertirse en una fundación y un laboratorio</b> que cree y comparta conocimiento, financiado con libros, productos y alianzas. El camino (b) encaja con el propósito y con las cuentas (el restaurante perdía dinero), y es lo que "
                    "ocurrió en 2011.</p>"
                    "<p class=\"reco\">Cómo: separar el núcleo creativo (un laboratorio sin ánimo de lucro) de los negocios que lo rentabilizan, firmar "
                    "alianzas con empresas de alimentación y de tecnología, y medir el éxito por la innovación que produce y su alcance, no por los cubiertos.</p>"),
    ],
)


CASES = [BULLI]
