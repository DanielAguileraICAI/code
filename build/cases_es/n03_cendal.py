"""qz-n03 Grupo Cendal: un grupo familiar de moda que decide qué conservar y qué vender.

Un caso nuevo escrito para esta página con el formato del caso de clase (Termoibérica); las ocho preguntas siguen el examen final
del curso pasado (Veritas), cada una de 1,25 puntos. Todas las empresas, personas y cifras son ficticias.
"""
from working import WORK, STEP


# ------------------------------------------------------------------ ayudas html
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


# ================================================================== Grupo Cendal
CENDAL = dict(
    id="qz-n03", kind="new", order=3,
    title="Grupo Cendal: qué conservar y qué vender",
    toc="Grupo Cendal",
    top=[4, 7, 3, 6, 8, 9],
    meta="Estrategia corporativa y cartera, todo el curso, 10 puntos, unas 3 horas",
    card=dict(sector="Moda y textil hogar", type="Estrategia corporativa y cartera",
              brief="Un grupo familiar de moda de Sabadell con cinco negocios recibe peticiones por 93 M€, pero un bono que vence en 2028 deja "
                    "unos 55 M€ y un fondo quiere vender en 2029.",
              ask="¿Qué negocios debe hacer crecer Cendal, cuáles mantener para generar caja, cuáles reestructurar o vender, y cómo debe Brezo entrar en Francia?"),
    doc=dict(run="Creación, organización y dirección de empresas, 2026-2027", tag="Caso Grupo Cendal, caso docente ficticio",
             title="Grupo Cendal: qué conservar y qué vender", sub="Caso sobre estrategia corporativa y gestión de la cartera de negocios"),
    source="Un caso nuevo escrito para esta página con el formato del caso de clase (empresa ficticia); las preguntas siguen el examen final del curso pasado.",
    context=[
        "<h4>1. Grupo Cendal: de una fábrica de Sabadell a cinco negocios</h4>",
        P("Grupo Cendal S.A. diseña y vende ropa y textil para el hogar en 360 tiendas en España y online. Josep Roura "
          "fundó la empresa en 1968 como una fábrica de tejidos de lana en Sabadell, la ciudad textil al norte de Barcelona, y durante veinticinco "
          "años vendió tela a confeccionistas catalanes. Cuando las importaciones asiáticas vaciaron las fábricas a principios de los noventa, "
          "su hijo Jordi Roura paró los telares y abrió en 1993 la primera tienda Cendal en Sabadell, con moda femenina de precio medio diseñada "
          "en casa. En 2026 el grupo facturó 522 millones de euros, obtuvo un beneficio operativo (EBIT) de 40,7 millones, un margen del 7,8 %, "
          "y daba empleo a 4.100 personas."),
        P("El corazón del grupo ha sido siempre Cendal Mujer, y su ventaja tiene nombre dentro de la casa: «las cinco semanas». Un estudio de "
          "diseño de 60 personas en Sabadell trabaja con una red de 35 talleres socios en el norte de Portugal y en los alrededores de Tánger, la "
          "mayoría con Cendal desde hace más de quince años. Una prenda dibujada un lunes puede "
          "estar en tienda cinco semanas después, frente a unas veinte para los rivales que compran prenda terminada en Asia. Cendal paga a los "
          "talleres a 30 días y les da trabajo todos los meses del año. Cada tienda se repone dos veces por semana desde el centro logístico de "
          "Sabadell, y las compras de los 3,1 millones de socios del Club Cendal llegan al equipo de diseño cada lunes. El resultado son primeros "
          "pedidos pequeños que solo se repiten si se venden, y menos rebajas: Mujer vende el 78 % de sus prendas a precio completo, frente a una "
          "media de alrededor del 60 % en la moda española de precio medio."),
        P("En la última década la familia usó la caja de Mujer para sumar negocios. En 2015 compró Lino Casa, una cadena de textil hogar, para "
          "diversificar fuera de la moda. En 2019 creó Brezo, una marca de ropa outdoor y athleisure, y en 2024 lanzó Cendal Re, una plataforma de "
          "reventa de prendas Cendal usadas. Cendal Kids, la marca infantil, es de 1996. Para financiar ese crecimiento y comprar su parte a dos "
          "primos, la familia vendió en 2021 el 30 % del grupo a Lluerna Capital, un fondo de capital riesgo de Barcelona. El pacto de socios da a "
          "Lluerna dos de los siete puestos del consejo y el derecho a pedir la venta de su participación a partir de 2029. La familia Roura "
          "conserva el 70 % restante."),
        P("En enero de 2024 Jordi Roura pasó a la presidencia y su hija Clara Roura, economista que había dirigido Cendal Mujer durante cuatro "
          "años, se convirtió en consejera delegada. Conoce el negocio principal mejor que nadie, y sabe que el grupo que ahora dirige ya no es "
          "el que construyó su padre."),
        "<h4>2. Cinco negocios, una misma red</h4>",
        P("Cada negocio tiene su director general, sus propias cuentas y, desde 2022, su propio presupuesto de inversión."),
        P("<b>Cendal Mujer.</b> Moda de precio medio para mujeres de 30 a 55 años, en 190 tiendas en centros urbanos y centros comerciales "
          "españoles y online (18 % de las ventas). Con el 14 % de su segmento es la líder, por delante de una cadena nacional con el 10 %; los "
          "grandes grupos españoles de moda y las cadenas internacionales compiten en las mismas calles, con clientas más jóvenes y precios más "
          "bajos. Las ventas bajaron de 330 millones en 2024 a 320 millones en 2026, en un mercado que crece en torno al 1 % anual, pero el "
          "margen EBIT se mantuvo en el 11 %."),
        P("<b>Brezo.</b> Creada en 2019 por Pau Gironella, antiguo jefe de producto de Mujer, Brezo vende ropa outdoor y athleisure a clientes "
          "de 25 a 45 años. Usa el mismo estudio, los mismos talleres y el mismo club que Mujer, y vende el 60 % online y el 40 % en 40 tiendas. "
          "Sus ventas pasaron de 58 millones en 2024 a 85 millones en 2026 en un mercado que crece un 14 % anual, y con el 12 % del segmento ya "
          "supera ligeramente a la cadena especialista que va segunda, con el 10 %. El margen EBIT es del 9 %, frenado por el marketing que "
          "necesita para crecer."),
        P("<b>Cendal Re.</b> Lanzada en 2024 por Laia Puig, Cendal Re recoge prendas Cendal usadas en cualquier tienda Mujer a cambio de un "
          "vale de 3 euros por prenda, y después las limpia, las clasifica y las revende online a un precio medio de 8 euros. En 2026 revendió "
          "1,5 millones de prendas y facturó 12 millones, pero perdió 2,2 millones. El mercado de ropa de segunda mano crece en torno al 25 % "
          "anual, impulsado por las aplicaciones de reventa entre particulares, que tienen cerca del 18 % frente al 5 % de Cendal Re. Lo que "
          "distingue a Cendal Re es de dónde salen sus prendas: 420.000 clientes llevaron prendas a una tienda Mujer en 2026, y el 38 % de "
          "ellos compró algo nuevo ese mismo día, con un tique medio de 45 euros."),
        P("<b>Lino Casa.</b> Comprada en 2015 por 26 millones, Lino Casa vende ropa de cama, toallas y cortinas en 60 tiendas. Compra producto "
          "terminado a proveedores de Pakistán y la India con ciclos de seis meses, tiene tarjeta de fidelización propia y solo comparte "
          "con el resto del grupo el centro logístico. Sus ventas bajaron de 47 a 45 millones entre 2024 y 2026 en un mercado que crece un 3 % "
          "anual, donde tiene el 6 % frente al 15 % del líder, una cadena de muebles y hogar. Su margen EBIT es del 4 %."),
        P("<b>Cendal Kids.</b> La marca más antigua después de Mujer y la favorita de la familia: la madre de Jordi Roura dibujó su primera "
          "colección. Kids vende ropa para niños de 0 a 12 años en 70 tiendas y online. El mercado se reduce un 2 % al año por la caída de la "
          "natalidad, y los especialistas online y los grandes grupos de moda venden básicos más baratos. Kids tiene el 4 % de su mercado frente "
          "al 16 % del líder, sus ventas cayeron de 68 a 60 millones en dos años y ha perdido dinero en ambos: un margen EBIT del −3 % en 2026. "
          "Aún supone cerca del 15 % de los pedidos que el grupo hace a los talleres socios."),
        T([
            ["Cliente y oferta", "Mujeres de 30 a 55, moda de precio medio", "De 25 a 45, outdoor y athleisure", "Compradores de prendas Cendal usadas",
             "Hogares, textil hogar", "Padres de niños de 0 a 12"],
            ["Diseño y aprovisionamiento", "Estudio de Sabadell, 35 talleres cercanos (5 semanas)", "Mismo estudio y talleres",
             "Prendas recogidas en tiendas Mujer", "Proveedores asiáticos, ciclos de seis meses", "Mismo estudio y talleres"],
            ["Canal", "190 tiendas, 18 % online", "40 tiendas, 60 % online", "100 % online, recogida en tiendas Mujer", "60 tiendas, 8 % online",
             "70 tiendas, 15 % online"],
            ["Club Cendal", "Sí", "Sí", "Sí (vale por devolución)", "No, tarjeta propia", "Sí"],
            ["Principal problema en 2026", "Mercado plano, rivales de precio bajo", "Necesita dinero para seguir creciendo",
             "Pierde dinero mientras gana escala", "Ventas a la baja, pocos vínculos con el grupo", "Mercado en contracción, pérdidas"],
        ], ["", "Cendal Mujer", "Brezo", "Cendal Re", "Lino Casa", "Cendal Kids"]),
        "<h4>3. 2026: el año en que faltó caja</h4>",
        P("<b>El mercado.</b> Los clientes se volvieron más prudentes tras la inflación de 2022 y 2023. Las plataformas online asiáticas de "
          "precio ultrabajo, que venden un vestido por menos de 10 euros, alcanzaron el 9 % de las ventas online de moda en España en 2026, y las "
          "aplicaciones de segunda mano se hicieron normales entre los menores de 35 años. Al mismo tiempo subieron los costes: el salario mínimo "
          "en Portugal creció más de un 30 % entre 2022 y 2026, y los talleres subieron sus precios un 6 % en dos años. Cendal absorbió parte de "
          "la subida para protegerlos."),
        P("<b>Las normas.</b> Desde 2025 los municipios españoles deben recoger por separado los residuos textiles, y la Unión Europea ha "
          "acordado que cada Estado miembro implante un sistema de responsabilidad ampliada del productor para el textil: las marcas pagarán una "
          "tasa por cada prenda que pongan en el mercado. El borrador español, previsto para 2028, reduce la tasa a "
          "la mitad para las marcas que recojan y reutilicen (Anexo 2). Las nuevas normas europeas "
          "sobre alegaciones ecológicas obligarán además a demostrar lo que se dice sobre durabilidad."),
        P("<b>La caja.</b> En 2021 el grupo emitió un bono de 60 millones para reformar Lino Casa y abrir las primeras tiendas de Brezo; vence en "
          "junio de 2028. Los bancos han dicho al director financiero, Ramon Batlle, que refinanciarán como mucho 40 millones, a un tipo más alto "
          "y solo mientras la deuda no supere 1,5 veces el EBITDA. Con un flujo de caja libre de unos 25 millones al año antes de inversiones de "
          "crecimiento, y tras devolver los 20 millones no refinanciados, Batlle cuenta con unos 55 millones para 2027 a 2029."),
        P("<b>Las peticiones.</b> En la ronda de presupuestos de octubre de 2026 los cinco negocios pidieron 93 millones para 2027 a 2029 "
          "(Anexo 1). Brezo pidió 40 millones para abrir 20 tiendas en España y entrar en Francia con otras 20. Dos marcas francesas de outdoor "
          "abrieron tiendas en España en 2026, y Gironella teme que el hueco para una marca española en Francia se cierre si Brezo espera. Cendal "
          "Re pidió 20 millones para una planta de clasificación en Sabadell y una nueva plataforma. Mujer pidió 15 millones para reformar 120 "
          "tiendas, Kids 10 millones para un nuevo concepto de tienda y Lino Casa 8 millones."),
        P("<b>Dos propuestas fuera del presupuesto.</b> En noviembre una cadena de muebles y hogar, Mobles Duran, ofreció 30 millones por el "
          "100 % de Lino Casa, cuyos productos ya conocen sus compradores en la India. Pocos días después el equipo de Kids, con su directora "
          "general, Elena Riba, presentó una alternativa a su propia petición: cerrar las 40 tiendas más débiles de las 70, que pierden 3,0 "
          "millones al año a nivel de tienda, y vender la colección en córneres dentro de 120 tiendas Mujer y online. Para Brezo en Francia, el "
          "equipo financiero ha valorado dos alternativas a las tiendas propias: vender online y en córneres de una cadena francesa de grandes "
          "almacenes, Maison Lefort, y una oferta de franquicia de Cimes, una cadena francesa de outdoor (Anexo 2)."),
        P("<b>Los talleres.</b> En diciembre dos de los talleres socios cercanos a Tánger comunicaron a la directora de compras de Cendal, Núria "
          "Serra, que una plataforma online les había ofrecido pedidos todo el año y con más volumen. Serra advierte que cerrar Kids quitaría "
          "cerca del 15 % de sus pedidos, y que un taller sin trabajo «lo buscará en otra parte»."),
        "<h4>4. La decisión</h4>",
        P("El consejo se reúne el 28 de enero de 2027. Andrea Solé, la socia de Lluerna Capital que se sienta en el consejo, quiere «un grupo "
          "enfocado» antes de que el fondo pueda vender en 2029: vender Lino Casa, cerrar Kids y financiar Brezo entera. Jordi Roura, el "
          "presidente, sostiene que Kids «es donde empezó la familia», que un mal ciclo no es motivo para cerrarla y que Cendal Re «quema caja "
          "para contentar al regulador». Gironella insiste en que Brezo perderá su oportunidad en Francia si espera un año. Laia Puig responde "
          "que Cendal Re lleva clientes a las tiendas cuando el tráfico cae. Batlle repite que el grupo no puede financiar 93 millones."),
        P("Clara Roura tiene que presentar al consejo una propuesta en tres partes:"),
        "<ol><li>Una decisión de cartera: el papel de cada uno de los cinco negocios (invertir para crecer, mantener para generar caja, "
        "reestructurar o vender), apoyada en un análisis del sector y de las verdaderas fuentes de ventaja del grupo.</li>"
        "<li>Un reparto del dinero: cuánto de los 55 millones, más lo que se obtenga de las desinversiones, va a cada petición, y cómo debe "
        "entrar Brezo en Francia.</li>"
        "<li>Un plan para 2027 a 2029 con objetivos en cifras, sus principales riesgos y los indicadores con los que el consejo lo seguirá.</li></ol>",
        P("Clara sabe que los números no dan para todos. Sabe también que su propuesta tendrá que convencer a su padre, que preside el consejo, y "
          "a un fondo que quiere vender dentro de dos años, y que los talleres que hacen posibles las cinco semanas están mirando qué hace Cendal "
          "con Kids."),
    ],
    exhibits=[
        dict(title="Anexo 1. Grupo Cendal: unidades de negocio, 2024 y 2026",
             html=T([
                 ["Cendal Mujer", "330", "320", "11 %", "190", "18 %", "1 %", "14 %", "10 %", "15"],
                 ["Brezo", "58", "85", "9 %", "40", "60 %", "14 %", "12 %", "10 %", "40"],
                 ["Cendal Re", "4", "12", "−18 %", "0", "100 %", "25 %", "5 %", "18 %", "20"],
                 ["Lino Casa", "47", "45", "4 %", "60", "8 %", "3 %", "6 %", "15 %", "8"],
                 ["Cendal Kids", "68", "60", "−3 %", "70", "15 %", "−2 %", "4 %", "16 %", "10"],
                 ["<b>Grupo</b>", "<b>507</b>", "<b>522</b>", "<b>7,8 %</b>", "<b>360</b>", "", "", "", "", "<b>93</b>"],
             ], ["Negocio", "Ventas 2024 (M€)", "Ventas 2026 (M€)", "Margen EBIT 2026", "Tiendas", "Peso online en ventas",
                 "Crecimiento del mercado 2027 a 2029 (% anual)", "Cuota de Cendal", "Cuota del mayor rival",
                 "Inversión pedida 2027 a 2029 (M€)"], num=(1, 2, 3, 4, 5, 6, 7, 8, 9)) +
             P("Cuotas en el segmento de cada negocio en España; para Cendal Re el mayor rival son las aplicaciones de reventa. Margen de "
               "contribución sobre las ventas de Mujer, tras costes variables: 35 %.")),
        dict(title="Anexo 2. La caja y las opciones sobre la mesa (dirección financiera, enero de 2027)",
             html=T([
                 ["Flujo de caja libre antes de inversiones de crecimiento", "Unos 25 M€ al año"],
                 ["Bono con vencimiento en junio de 2028", "60 M€, 40 M€ refinanciados"],
                 ["Disponible para invertir, 2027 a 2029", "Unos 55 M€"],
                 ["Oferta por el 100 % de Lino Casa", "30 M€ (comprada por 26 M€ en 2015)"],
             ], ["Concepto", "Importe"]) +
             T([
                 ["Brezo España: 20 tiendas y logística online", "18 (tiendas 12, a 0,6 cada una; logística 6)",
                  "Cada tienda vende 0,85 M€ al año con una contribución de tienda del 20 %"],
                 ["Brezo Francia A: 20 tiendas propias y campaña de lanzamiento", "22 (tiendas 16, a 0,8 cada una; campaña 6)",
                  "Cada tienda vende 0,9 M€ al año en madurez con una contribución de tienda del 15 %"],
                 ["Brezo Francia B: online y 25 córneres en Maison Lefort", "5",
                  "Ventas de 12 M€ el tercer año con una contribución del 12 %; personal y cajas de Brezo en los córneres"],
                 ["Brezo Francia C: franquicia a Cimes, 15 tiendas", "1",
                  "Canon del 8 % sobre unas ventas franquiciadas de unos 10 M€ al año; Cimes fija precios y gestiona las tiendas"],
                 ["Cendal Re hoy", "", "Precio 8,00 €, coste variable 5,20 € por prenda (vale de 3,00 € incluido), costes fijos 6,4 M€ al año; "
                  "1,5 millones de prendas en 2026"],
                 ["Cendal Re con planta de clasificación y nueva plataforma", "20 (planta 12, plataforma 8)",
                  "Coste variable 4,40 € por prenda, costes fijos 8,6 M€ al año (amortización incluida); plan de 3,2 millones de prendas en 2029"],
                 ["Cendal Kids, plan del equipo", "4, más 6 de coste único de cierre",
                  "Cerrar 40 tiendas (ventas 22 M€, pérdida a nivel de tienda 3,0 M€ al año); córneres en 120 tiendas Mujer y online, 8 M€ de "
                  "ventas, contribución del 15 %"],
                 ["Cendal Kids, cierre total", "14 de coste único de cierre", "Acaba con la pérdida; quita cerca del 15 % de los pedidos de los talleres"],
             ], ["Opción", "Inversión (M€)", "Resultado esperado"]) +
             P("Normas sobre residuos textiles: una tasa de unos 0,05 € por prenda puesta en el mercado español desde 2028, reducida a la mitad "
               "para las marcas con un sistema aprobado de recogida y reutilización. El grupo pone en el mercado unos 40 millones de prendas al año.")),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, enero de 2027)",
             html=T([
                 ["Jordi Roura, presidente", "Kids es donde empezó la familia. No se cierra la tienda de la abuela por dos malos años."],
                 ["Andrea Solé, Lluerna Capital", "Cinco negocios, y uno de ellos gana casi todo el beneficio. Un grupo enfocado vale más, para "
                  "nosotros y para cualquier comprador en 2029."],
                 ["Pau Gironella, Brezo", "Dos marcas francesas han abierto en Barcelona este año. Si esperamos un año, la ventana en Francia se cierra."],
                 ["Laia Puig, Cendal Re", "Cada prenda que recogemos trae una clienta a una tienda Mujer. Júzguennos por lo que aportamos, no solo "
                  "por lo que perdemos."],
                 ["Núria Serra, directora de compras", "Nuestros talleres son nuestro verdadero activo. Si quitamos Kids, algunos buscarán trabajo en otra parte."],
                 ["Óscar Medina, encargado de tienda de Lino Casa", "No nos sentimos parte de Cendal. Nuestros proveedores, nuestra tarjeta y "
                  "nuestros clientes son distintos."],
             ], ["Quién", "Qué dijo"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Cinco fuerzas, estrategia competitiva y barreras de entrada",
             stem="Teniendo en cuenta el entorno competitivo en el que opera Grupo Cendal, en 2027: <b>1.1</b> Identifica el modelo del curso "
                  "más adecuado para evaluar el atractivo de la distribución de moda femenina de precio medio en España, explícalo y aplícalo, "
                  "concluyendo sobre el atractivo del sector para Cendal Mujer (35 %). <b>1.2</b> Identifica la estrategia competitiva que sigue "
                  "Cendal Mujer, con las estrategias genéricas de Porter y el reloj estratégico de Bowman, y apóyala con evidencias del caso (30 %). "
                  "<b>1.3</b> Define qué barreras de entrada protegen a Cendal Mujer y cómo puede elevarlas el grupo (35 %).",
             answer=H("Estructura") + P("Tres partes, con pesos 35/30/35: las cinco fuerzas con un veredicto sobre el atractivo; la estrategia "
                                        "genérica de Mujer y su ruta en el reloj de Bowman, con evidencias; las barreras que protegen a Mujer y "
                                        "cómo elevarlas.") +
             H("1.1 El modelo: las cinco fuerzas de Porter") +
             P("Las cinco fuerzas explican cuánto beneficio deja un sector a sus empresas: rivalidad entre competidores, amenaza de nuevos "
               "entrantes, amenaza de sustitutivos y poder de negociación de clientes y de proveedores. Cuanto más fuertes, menor es la "
               "rentabilidad media. Sector: <b>distribución de moda femenina de precio medio en España</b>, el mercado de Cendal Mujer.") +
             UL([
                 "<b>Rivalidad: alta.</b> El mercado crece en torno al 1 % anual, así que una empresa solo crece quitando ventas a otra. Los "
                 "grandes grupos españoles y las cadenas internacionales venden en las mismas calles; las ventas de Mujer bajaron de 330 a 320 M€. "
                 "La moda caduca deprisa y empuja a rebajar.",
                 "<b>Amenaza de entrada: alta online, menor en tienda.</b> Las plataformas asiáticas de precio ultrabajo llegaron al 9 % de las "
                 "ventas online de moda sin una sola tienda. Una red de tiendas exige años y capital.",
                 "<b>Sustitutivos: media y en aumento.</b> Las aplicaciones de segunda mano, normales entre los menores de 35, y comprar menos prendas.",
                 "<b>Poder de los clientes: alto.</b> Sin costes de cambio, compara precios online y la inflación le "
                 "enseñó a buscar descuentos.",
                 "<b>Poder de los proveedores: bajo en general, medio para Cendal.</b> Los confeccionistas asiáticos son muchos e intercambiables; "
                 "los 35 talleres cercanos de Cendal no lo son, las plataformas los cortejan y han subido precios un 6 % en dos años.",
             ]) +
             RECO("Veredicto: un <b>sector poco atractivo en promedio</b> (demanda plana, muchos rivales, clientes con poder), atractivo solo para "
                  "quien tenga una diferencia que las fuerzas no puedan erosionar. El margen EBIT del 11 % de Mujer en un mercado donde el cliente "
                  "busca precio demuestra que la tiene.") +
             H("1.2 La estrategia de Mujer: diferenciación enfocada, híbrida en el reloj de Bowman") +
             P("En términos de Porter, Mujer sigue una <b>diferenciación con ámbito enfocado</b>: una oferta distinta para un segmento, mujeres de "
               "30 a 55 años en moda de precio medio, no todo el mercado. Evidencias:") +
             UL([
                 "<b>Una oferta distinta</b>: «las cinco semanas», frente a unas veinte de los rivales que compran en Asia, con colecciones más "
                 "frescas que siguen lo que se vende.",
                 "<b>El cliente lo valora</b>: el 78 % de las prendas se vende a precio completo frente a alrededor del 60 % del sector; líder "
                 "del segmento con el 14 % frente al 10 %.",
                 "<b>Conocimiento del cliente</b>: los 3,1 millones de socios del Club alimentan al equipo de diseño cada lunes.",
             ]) +
             P("En el reloj de Bowman se sitúa en la <b>ruta híbrida</b> (ruta 3): precio moderado con alto valor percibido. No es liderazgo en "
               "costes: los talleres cercanos son más caros que Asia y Cendal absorbe parte de sus subidas.") +
             H("1.3 Barreras de entrada y cómo elevarlas") +
             UL([
                 "<b>La red de talleres</b>: quince años de confianza, pago puntual y trabajo todo el año; un rival no puede comprarla.",
                 "<b>Datos de clientes</b>: 3,1 millones de socios del Club y datos de compra semanales que dan forma a la colección.",
                 "<b>Red de tiendas y logística</b>: 190 tiendas repuestas dos veces por semana desde un solo centro.",
             ]) +
             P("Son altas para una nueva cadena de tiendas pero <b>bajas frente a las plataformas online</b>, que no necesitan superarlas: "
               "compiten en precio, no en frescura. Para elevarlas:") +
             UL([
                 "Mantener los talleres llenos todo el año, lo que pesa en la decisión sobre Kids (15 % de sus pedidos).",
                 "Convertir el Club en un coste de cambio: ofertas personalizadas y vales de Cendal Re pagados en puntos del Club.",
                 "Reformar las tiendas (la petición de 15 M€) para que sigan siendo el lugar donde se ven las cinco semanas.",
                 "Demostrar durabilidad y origen con las nuevas normas sobre alegaciones ecológicas.",
             ]) +
             RECO("Las barreras de Mujer viven en su cadena de suministro y en sus datos de clientes, no en sus tiendas; el grupo debe protegerlas "
                  "antes de financiar cualquier otra cosa.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL y DAFO del grupo",
             stem="Teniendo en cuenta el entorno en el que opera Grupo Cendal: <b>2.1</b> Aplica el modelo PESTEL al entorno del grupo en 2027 e "
                  "indica, para cada factor, a cuál de los cinco negocios afecta más y si es una oportunidad o una amenaza (50 %). <b>2.2</b> "
                  "Elabora un diagnóstico DAFO del grupo en su conjunto y extrae de él las dos prioridades estratégicas que se derivan (50 %).",
             answer=H("Estructura") + P("Una tabla PESTEL con el efecto en cada negocio y, después, un DAFO cuyas fortalezas y debilidades son "
                                        "internas y cuyas oportunidades y amenazas salen del PESTEL y de las cinco fuerzas, con dos prioridades "
                                        "que resultan de cruzarlos.") +
             H("2.1 PESTEL en 2027") + P("El PESTEL ordena el macroentorno en seis familias de factores que la empresa no controla pero debe "
                                          "anticipar.") +
             T([
                 ["Político", "Estrategia textil de la UE; España debe implantar la responsabilidad ampliada del productor; las tensiones "
                  "comerciales hacen más atractivo producir cerca.", "Cendal Re, Mujer", "Oportunidad"],
                 ["Económico", "Hogares todavía sensibles al precio tras la inflación de 2022 y 2023; salario mínimo portugués más de un 30 % "
                  "más alto; tipos de interés más altos en la refinanciación del bono.", "Mujer, Kids, la caja del grupo", "Amenaza"],
                 ["Social", "Caída de la natalidad; outdoor y athleisure como ropa de diario; segunda mano normal entre los menores de 35.",
                  "Kids (amenaza), Brezo y Cendal Re (oportunidad)", "Ambas"],
                 ["Tecnológico", "Comercio electrónico, aplicaciones y datos; plataformas de precio ultrabajo que venden desde Asia.",
                  "Brezo (60 % online), Mujer", "Ambas"],
                 ["Ecológico", "Residuos textiles y coste climático de la moda rápida; clientes que piden prendas duraderas.",
                  "Cendal Re, Mujer", "Oportunidad"],
                 ["Legal", "Recogida separada de textil desde 2025; tasa de unos 0,05 € por prenda desde 2028, reducida a la mitad con recogida; "
                  "normas sobre alegaciones ecológicas.", "Todos; Cendal Re reduce el coste", "Oportunidad con coste de cumplimiento"],
             ], ["Factor", "En 2027", "Negocios más afectados", "Para Cendal"]) +
             RECO("El entorno favorece lo cercano, duradero y circular (Brezo, Cendal Re, los talleres) y castiga la ropa infantil y la moda de "
                  "precio medio que compite en precio.") +
             H("2.2 DAFO de Grupo Cendal") +
             T([
                 ["<b>Fortalezas</b>: ciclo de cinco semanas con 35 talleres cercanos y fieles; 3,1 millones de socios del Club y datos semanales; "
                  "Mujer lidera su segmento (14 % frente al 10 %) con un margen del 11 %; Brezo lidera un segmento que crece un 14 %; red de "
                  "recogida en 190 tiendas.",
                  "<b>Debilidades</b>: el 86 % del EBIT sale de un solo negocio en un mercado que crece un 1 %; dos unidades con pérdidas (Cendal "
                  "Re, Kids); Lino Casa desconectada del grupo; bono de 60 M€ con solo 40 M€ refinanciados; 93 M€ de peticiones frente a 55 M€."],
                 ["<b>Oportunidades</b>: crecimiento del athleisure y una ventana en Francia; segunda mano creciendo un 25 %; tasa reducida a la "
                  "mitad para quien recoge; producción de cercanía en la moda; un comprador para Lino Casa a 30 M€.",
                  "<b>Amenazas</b>: plataformas de precio ultrabajo (9 % de la moda online); caída de la natalidad; inflación de costes en los "
                  "talleres; plataformas que cortejan a los talleres; marcas francesas que entran en España; un fondo que quiere salir en 2029."],
             ], ["Favorable", "Desfavorable"]) +
             P("Cruzar los cuadrantes da las dos prioridades:") +
             UL([
                 "<b>Fortalezas con oportunidades</b>: poner el dinero donde los talleres y el Club se encuentran con el crecimiento, Brezo y "
                 "Cendal Re, y usar la red de recogida para convertir las nuevas normas en ventaja.",
                 "<b>Debilidades frente a amenazas</b>: reducir la dependencia y el consumo de caja: vender lo que no tiene vínculo con el grupo "
                 "(Lino Casa) y reducir Kids a un tamaño rentable sin vaciar los talleres.",
             ]) +
             RECO("El DAFO dice que el problema del grupo no es el entorno sino la cartera: capacidades fuertes repartidas entre negocios que no "
                  "todos aprovechan.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Cadena de valor y VRIO: la verdadera ventaja del grupo",
             stem="Para entender dónde crea valor Grupo Cendal: <b>3.1</b> Explica el modelo de la cadena de valor y úsalo para localizar las "
                  "actividades en las que Cendal Mujer crea su ventaja (30 %). <b>3.2</b> Aplica el test VRIO a al menos tres recursos o "
                  "capacidades del grupo y concluye cuáles dan una ventaja competitiva sostenible (40 %). <b>3.3</b> Muestra cuáles de los cinco "
                  "negocios usan esos recursos y qué implica para la composición de la cartera (30 %).",
             answer=H("Estructura") + P("La cadena de valor para localizar dónde se crea valor; las cuatro preguntas VRIO sobre los recursos "
                                        "clave; después, recursos frente a negocios, que es la prueba de encaje de la cartera.") +
             H("3.1 La cadena de valor") +
             P("La cadena de valor de Porter divide la empresa en actividades primarias (logística de entrada, operaciones, logística de salida, "
               "marketing y ventas, servicio) y de apoyo (infraestructura, recursos humanos, tecnología, aprovisionamiento). La ventaja nace de "
               "actividades hechas mejor o más baratas que los rivales, y de los vínculos entre ellas. En Mujer:") +
             UL([
                 "<b>Aprovisionamiento y operaciones</b>: 35 talleres cercanos pagados a 30 días y con trabajo todo el año: el ciclo de cinco semanas.",
                 "<b>Tecnología</b>: el estudio de diseño de 60 personas y los datos del Club que le llegan cada lunes.",
                 "<b>Logística de salida</b>: un centro que repone 190 tiendas dos veces por semana; primeros pedidos pequeños que solo se repiten "
                 "si se venden.",
                 "<b>Marketing y ventas</b>: tiendas en centros urbanos y el Club; el 78 % de las prendas vendidas a precio completo.",
                 "<b>Servicio</b>: recogida de prendas usadas en tienda, el origen de Cendal Re.",
             ]) +
             RECO("La ventaja es un <b>vínculo</b>: datos, diseño, talleres y logística funcionando como un solo circuito.") +
             H("3.2 VRIO") +
             T([
                 ["Red de talleres y ciclo de cinco semanas", "Sí: colecciones más frescas, menos rebajas", "Sí: los rivales necesitan 20 semanas",
                  "Sí: quince años de confianza, difícil de comprar", "Sí: estudio, centro logístico y datos organizados en torno a ella",
                  "<b>Ventaja sostenible</b>"],
                 ["Club Cendal y sus datos semanales", "Sí", "En parte: otras cadenas tienen club", "En parte", "Sí, en cuatro de cinco negocios",
                  "Ventaja temporal"],
                 ["Recogida en tienda y reventa", "Sí: tráfico y nuevas normas", "Sí, hoy", "No: copiable en pocos años",
                  "En parte: aún pierde dinero", "Ventaja temporal"],
                 ["Centro logístico y red de tiendas", "Sí", "No", "No", "Sí", "Paridad competitiva"],
             ], ["Recurso", "Valioso", "Raro", "Difícil de imitar", "Organizado", "Resultado"]) +
             RECO("Solo la red de talleres, con el estudio y el centro logístico organizados en torno a ella, supera las cuatro pruebas. Depende "
                  "del volumen: los talleres son fieles porque Cendal los llena todo el año.") +
             H("3.3 Qué negocios los usan y qué significa para la cartera") +
             T([
                 ["Cendal Mujer", "Sí", "Sí", "Sí", "Núcleo"],
                 ["Brezo", "Sí", "Sí", "Sí", "Encaje fuerte"],
                 ["Cendal Re", "No (usa prendas de Mujer)", "Sí", "Sí (recogida en Mujer)", "Encaje a través de Mujer"],
                 ["Cendal Kids", "Sí (15 % de los pedidos)", "Sí", "Sí", "Encaja, pero pierde dinero"],
                 ["Lino Casa", "No: Asia, seis meses", "No: tarjeta propia", "Solo el centro logístico", "Sin encaje"],
             ], ["Negocio", "Talleres y estudio", "Club", "Logística y tiendas", "Encaje"]) +
             UL([
                 "Cuatro negocios usan la ventaja sostenible o la alimentan. Brezo es el caso más claro de un negocio que gana por ser parte de "
                 "Cendal.",
                 "Kids es débil como mercado pero útil como fuente de volumen para los talleres: reducirla es más seguro que cerrarla.",
                 "Lino Casa solo usa el centro logístico; el grupo no le aporta nada, como dice su encargado. Una matriz que vende muebles y ya "
                 "compra en la India le aportaría más.",
             ]) +
             RECO("La ventaja corporativa de Cendal es la rapidez de cercanía más el Club. La cartera debe conservar los negocios que la usan y "
                  "vender el que no la usa.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="Matriz BCG y ciclo de vida del sector",
             stem="Una buena herramienta para entender el equilibrio de la cartera de Grupo Cendal es la matriz BCG de crecimiento y cuota, que "
                  "puede relacionarse con el ciclo de vida del sector. Con los datos del Anexo 1: <b>4.1</b> Calcula la cuota de mercado relativa "
                  "de cada negocio, sitúa los cinco en la matriz e indica el peso de cada uno en las ventas y el EBIT del grupo (40 %). <b>4.2</b> "
                  "Indica la etapa del ciclo de vida del sector en la que compite cada negocio, con sus razones (30 %). <b>4.3</b> Explica qué "
                  "recomienda la matriz para cada negocio y cómo debe circular la caja entre ellos, y señala una limitación de la matriz en el "
                  "caso de Cendal (30 %).",
             answer=H("Estructura") + P("Primero los ejes y los números, después la situación en una tabla; la etapa del ciclo de vida de cada "
                                        "mercado; la estrategia y los flujos de caja que sugiere la matriz, y su límite.") +
             H("4.1 Situar los negocios") +
             P("La matriz BCG sitúa cada negocio según el <b>crecimiento del mercado</b> (vertical, corte cerca del 10 %) y la <b>cuota de mercado "
               "relativa</b> (horizontal, cuota propia dividida por la del mayor rival, corte en 1). El tamaño de la burbuja indica las ventas.") +
             WORK(
                 STEP("Cuota de mercado relativa", "Cuota de Cendal entre la cuota del mayor rival (Anexo 1).",
                      f="cuota relativa = cuota de Cendal ÷ cuota del mayor rival",
                      calc=["Cendal Mujer  = 14 / 10 = 1,40",
                            "Brezo         = 12 / 10 = 1,20",
                            "Cendal Re     = 5 / 18 = 0,28",
                            "Lino Casa     = 6 / 15 = 0,40",
                            "Cendal Kids   = 4 / 16 = 0,25"],
                      r="Solo Mujer y Brezo lideran sus segmentos."),
                 STEP("EBIT por negocio", "Ventas de 2026 por el margen EBIT.",
                      f="EBIT = ventas 2026 × margen EBIT",
                      calc=["Cendal Mujer  = 320 × 11% = 35,2 M€",
                            "Brezo         = 85 × 9% = 7,65 M€",
                            "Cendal Re     = 12 × −18% = −2,16 M€",
                            "Lino Casa     = 45 × 4% = 1,8 M€",
                            "Cendal Kids   = 60 × −3% = −1,8 M€",
                            "EBIT grupo    = 35,2 + 7,65 − 2,16 + 1,8 − 1,8 = 40,7 M€"]),
                 STEP("Pesos", "Peso en ventas y en EBIT del grupo, y crecimiento de Brezo.",
                      calc=["Mujer ventas  = 320 / 522 = 61%",
                            "Mujer EBIT    = 35,2 / 40,7 = 86%",
                            "Brezo ventas  = 85 / 522 = 16%",
                            "Brezo EBIT    = 7,65 / 40,7 = 19%",
                            "Brezo crec.   = 85 / 58 = 1,47; +47% en dos años",
                            "estrella y dilema = (85 + 12) / 522 = 19%",
                            "los dos perros = (45 + 60) / 522 = 20%"],
                      r="El 86 % del beneficio sale de un negocio en un mercado que crece un 1 %.")) +
             T([
                 ["Cendal Mujer", "1,40", "1 %", "Vaca lechera", "61 %", "35,2"],
                 ["Brezo", "1,20", "14 %", "Estrella", "16 %", "7,65"],
                 ["Cendal Re", "0,28", "25 %", "Dilema", "2 %", "−2,16"],
                 ["Lino Casa", "0,40", "3 %", "Perro", "9 %", "1,8"],
                 ["Cendal Kids", "0,25", "−2 %", "Perro", "11 %", "−1,8"],
             ], ["Negocio", "Cuota relativa", "Crecimiento del mercado", "Cuadrante", "Peso en ventas", "EBIT 2026 (M€)"], num=(1, 2, 4, 5)) +
             H("4.2 Ciclo de vida del sector") +
             UL([
                 "<b>Mujer, madurez</b>: crecimiento del 1 %, muchos rivales, competencia en precio y rebajas.",
                 "<b>Brezo, crecimiento</b>: mercado que sube un 14 % anual, nuevos rivales que entran (marcas francesas), ventas +47 % en dos años.",
                 "<b>Cendal Re, introducción pasando a crecimiento</b>: mercado que sube un 25 %, sin modelo dominante, normas aún por escribir, "
                 "pérdidas.",
                 "<b>Lino Casa, madurez</b>: crecimiento del 3 %, un líder con el 15 % y ventas a la baja para Lino Casa.",
                 "<b>Kids, declive</b>: mercado que se reduce un 2 % anual con la natalidad; las empresas salen o cosechan.",
             ]) +
             RECO("Las dos herramientas coinciden: la vaca lechera está en madurez, la estrella en crecimiento, el dilema es joven y los dos perros "
                  "están en madurez y declive.") +
             H("4.3 Qué recomienda la matriz, y su límite") +
             UL([
                 "<b>Mujer, vaca lechera</b>: mantener con inversión de mantenimiento (la reforma) y usar su caja para financiar a los demás.",
                 "<b>Brezo, estrella</b>: invertir para conservar el liderazgo; será la próxima vaca lechera cuando su mercado se frene.",
                 "<b>Cendal Re, dilema</b>: elegir: invertir de forma selectiva para ganar cuota o salir.",
                 "<b>Lino Casa y Kids, perros</b>: sin inversión de crecimiento; cosechar, reestructurar o desinvertir.",
                 "<b>Flujo de caja</b>: de Mujer a Brezo primero, después por etapas a Cendal Re; los 18 M€ que piden los perros son el primer "
                 "recorte.",
             ]) +
             P("<b>Limitación</b>: la matriz trata cada negocio como independiente. Parte del valor de Cendal Re está dentro de Mujer (el 38 % "
               "de quienes devuelven compra algo nuevo ese día), y Kids mantiene el 15 % de los pedidos de los talleres. Un perro puede seguir "
               "importando a la estrella.") +
             RECO("Financiar la estrella, alimentar el dilema por etapas y decidir sobre los perros uno a uno, mirando sus vínculos y no solo su "
                  "cuadrante.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Diversificación y reestructuración: Lino Casa y Cendal Kids",
             stem="Teniendo en cuenta cómo se construyó el grupo: <b>5.1</b> Explica la diferencia entre diversificación relacionada y no "
                  "relacionada, clasifica cada negocio de Cendal y concluye si la compra de Lino Casa tuvo sentido (30 %). <b>5.2</b> Evalúa la "
                  "oferta de 30 millones por Lino Casa: qué múltiplo de su beneficio y de sus ventas representa, y si Cendal es el mejor dueño del "
                  "negocio (30 %). <b>5.3</b> Compara en cifras tres opciones para Cendal Kids (la petición de 10 millones, el cierre total y el "
                  "plan del equipo), recomienda una y explica cómo responde a las posiciones del presidente y de Lluerna Capital (40 %).",
             answer=H("Estructura") + P("La teoría de la diversificación y la clasificación; los números de la oferta por Lino Casa y la prueba "
                                        "del mejor dueño; las tres opciones de Kids lado a lado y la recomendación.") +
             H("5.1 Diversificación relacionada y no relacionada") +
             P("La diversificación <b>relacionada</b> entra en negocios que comparten recursos, capacidades o clientes con los existentes, de modo "
               "que la matriz aporta valor mediante sinergias. La <b>no relacionada</b> entra en negocios sin esos vínculos; reparte el riesgo, "
               "pero los accionistas pueden hacerlo por su cuenta, así que rara vez crea valor.") +
             UL([
                 "<b>Brezo</b>: relacionada; mismo estudio, talleres, Club y centro logístico.",
                 "<b>Cendal Kids</b>: relacionada; mismo estudio, talleres y Club.",
                 "<b>Cendal Re</b>: relacionada, y hacia delante en la vida de la prenda; vive de las tiendas y clientas de Mujer.",
                 "<b>Lino Casa</b>: relacionada solo de nombre («textil»); compra en Asia con ciclos de seis meses, tiene tarjeta propia y solo "
                 "comparte el centro logístico.",
             ]) +
             RECO("En la práctica Lino Casa fue una compra no relacionada: repartió el riesgo pero no usó nada de las cinco semanas.") +
             H("5.2 La oferta por Lino Casa") +
             WORK(STEP("Precio de la oferta", "Los 30 M€ frente a lo que Lino Casa gana y vende (Anexo 1).",
                       calc=["EBIT               = 45 × 4% = 1,8 M€",
                             "múltiplo del EBIT  = 30 / 1,8 = 16,7 veces",
                             "múltiplo de ventas = 30 / 45 = 0,67 veces",
                             "variación ventas   = 45 / 47 − 1 = −4%",
                             "frente a 2015      = 30 / 26 = 1,15"],
                       r="16,7 veces el EBIT por un negocio cuyas ventas caen un 4 %, y un 15 % más de lo que pagó Cendal.")) +
             UL([
                 "Si la conserva, Cendal necesitaría casi 17 años del beneficio actual para ganar lo que Mobles Duran paga hoy, y además tendría "
                 "que financiar la petición de 8 M€.",
                 "<b>Mejor dueño</b>: Mobles Duran vende camas y sofás junto a la ropa de cama y las cortinas, y sus compradores ya trabajan en la "
                 "India: aporta a Lino Casa más que Cendal, que solo comparte un almacén.",
             ]) +
             H("5.3 Tres opciones para Kids") +
             WORK(STEP("Plan del equipo", "Cerrar 40 tiendas y abrir córneres (Anexo 2).",
                       calc=["EBIT tras cierres   = −1,8 + 3,0 = 1,2 M€",
                             "córneres            = 8 × 15% = 1,2 M€",
                             "EBIT de Kids        = 1,2 + 1,2 = 2,4 M€",
                             "ventas de Kids      = 60 − 22 + 8 = 46 M€",
                             "margen              = 2,4 / 46 = 5,2%",
                             "recuperación cierre = 6 / 3,0 = 2 años"]),
                  STEP("Cierre total", "Acaba con la pérdida de 1,8 M€ con un coste único de 14 M€.",
                       calc=["recuperación        = 14 / 1,8 = 7,8 años"])) +
             T([
                 ["Petición de 10 M€", "10", "−1,8, sin previsión", "Mantiene el 15 % de los pedidos", "Dinero en un mercado en declive"],
                 ["Cierre total", "14", "0", "Los talleres pierden el 15 % de los pedidos", "Recuperación en 7,8 años; daña la ventaja central"],
                 ["Plan del equipo", "10 (4 + 6)", "+2,4 (5,2 %)", "Mantiene casi todo el volumen", "Recuperación en 2 años"],
             ], ["Opción", "Caja (M€)", "EBIT de Kids (M€)", "Talleres", "Valoración"]) +
             UL([
                 "<b>Al presidente</b>: Kids sobrevive, más pequeña y rentable; el declive es estructural, no un mal ciclo.",
                 "<b>A Lluerna</b>: la pérdida se acaba en dos años, y el enfoque llega vendiendo Lino Casa, no debilitando a los talleres.",
             ]) +
             RECO("Vender Lino Casa por 30 M€ (desinversión) y reestructurar Kids con el plan del equipo (repliegue): la misma caja que la "
                  "petición, un beneficio en lugar de una pérdida.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Economía circular, ESG y grupos de interés: Cendal Re",
             stem="A partir de la realidad actual de las empresas de moda y de sus grupos de interés: <b>6.1</b> ¿Es Cendal Re un coste de "
                  "cumplir con la normativa o una posible fuente de ventaja competitiva? Explícalo con los conceptos de economía circular y valor "
                  "compartido (30 %). <b>6.2</b> Calcula el punto muerto de Cendal Re hoy y con la planta de clasificación, el volumen a partir del "
                  "cual la planta compensa y el valor que Cendal Re aporta al resto del grupo, y recomienda cómo financiarla (40 %). <b>6.3</b> "
                  "Identifica los principales grupos de interés de la decisión de cartera, clasifícalos por poder e interés y propón cómo "
                  "gestionar cada uno (30 %).",
             answer=H("Estructura") + P("Una respuesta clara a 6.1 con su condición; la economía unitaria de Cendal Re sola y para el grupo; "
                                        "después, una matriz de poder e interés con una acción por grupo de interés.") +
             H("6.1 ¿Coste de cumplimiento o ventaja?") +
             P("La <b>economía circular</b> mantiene productos y materiales en uso el mayor tiempo posible (reutilizar, reparar, reciclar) en "
               "lugar del modelo lineal de extraer, fabricar y tirar. El <b>valor compartido</b> consiste en crear valor económico resolviendo un "
               "problema social o ambiental. Cendal Re puede ser un coste o una ventaja; es una ventaja si se cumplen tres condiciones:") +
             UL([
                 "<b>Forma parte del modelo de negocio</b>: la recogida ocurre en las tiendas Mujer y el vale se gasta allí.",
                 "<b>Reduce un coste que impondrán las normas</b>: la tasa se reduce a la mitad para las marcas con un sistema de reutilización.",
                 "<b>Su prueba es difícil de copiar</b>: prendas duraderas hechas cerca que se revenden a 8 €, mientras las prendas de precio "
                 "ultrabajo no tienen segunda vida que vender.",
             ]) +
             RECO("Una fuente de ventaja, si se gestiona como parte de Mujer y no como una plataforma independiente.") +
             H("6.2 Los números") +
             WORK(
                 STEP("Hoy", "Precio 8,00 €, coste variable 5,20 €, costes fijos 6,4 M€ (Anexo 2).",
                      calc=["contribución   = 8,00 − 5,20 = 2,80 € por prenda",
                            "EBIT 2026      = 1,5 × 2,80 − 6,4 = −2,2 M€",
                            "punto muerto   = 6,4 / 2,80 = 2,29 millones de prendas"]),
                 STEP("Con la planta", "Coste variable 4,40 €, costes fijos 8,6 M€.",
                      calc=["contribución   = 8,00 − 4,40 = 3,60 € por prenda",
                            "punto muerto   = 8,6 / 3,60 = 2,39 millones de prendas",
                            "con 1,5 mill.  = 1,5 × 3,60 − 8,6 = −3,2 M€",
                            "con 3,2 mill.  = 3,2 × 3,60 − 8,6 = 2,9 M€"]),
                 STEP("Cuándo compensa la planta", "Coste fijo adicional frente a margen adicional por prenda.",
                      calc=["fijo adicional   = 8,6 − 6,4 = 2,2 M€",
                            "margen adicional = 3,60 − 2,80 = 0,80 € por prenda",
                            "compensa desde   = 2,2 / 0,80 = 2,75 millones de prendas"]),
                 STEP("Valor para el grupo", "Compras nuevas de quienes devuelven, con la contribución del 35 % de Mujer, más la tasa ahorrada.",
                      calc=["ventas Mujer   = 420.000 × 38% × 45 = 7.182.000 €",
                            "contribución   = 7,18 × 35% = 2,5 M€",
                            "tasa           = 40 × 0,05 = 2,0 M€ al año",
                            "tasa ahorrada  = 2,0 × 50% = 1,0 M€",
                            "neto grupo     = −2,2 + 2,5 + 1,0 = 1,3 M€"],
                      r="Sola pierde 2,2 M€; para el grupo aporta unos 1,3 M€ al año.")) +
             RECO("Financiarla por etapas: los 8 M€ de la plataforma ahora para ganar volumen; los 12 M€ de la planta solo cuando el volumen "
                  "supere 2,75 millones de prendas, porque por debajo agranda la pérdida.") +
             H("6.3 Grupos de interés") +
             T([
                 ["Familia Roura y el presidente", "Alto", "Alto", "Gestionar de cerca: Kids se mantiene y se explica el papel de la familia"],
                 ["Lluerna Capital", "Alto", "Alto", "Gestionar de cerca: senda de margen y valor de salida para 2029"],
                 ["Bancos", "Alto", "Medio", "Mantener satisfechos: deuda por debajo de 1,5 veces el EBITDA, un colchón de caja"],
                 ["Talleres socios", "Medio (recurso crítico)", "Alto", "Implicar: plan de volumen a tres años"],
                 ["Plantilla de Kids y Lino Casa", "Bajo a medio", "Alto", "Mantener informada: traslados a córneres y tiendas Brezo; el "
                  "equipo de Lino se va con el negocio"],
                 ["Reguladores", "Alto", "Bajo", "Mantener satisfechos: un sistema de recogida aprobado antes de 2028"],
             ], ["Grupo de interés", "Poder", "Interés", "Cómo gestionarlo"]) +
             RECO("Los talleres tienen poco poder formal pero sostienen la ventaja sostenible: son el grupo de interés que el consejo tiene más "
                  "riesgo de olvidar.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="Expansión internacional: distancia CAGE y modo de entrada de Brezo",
             stem="Brezo quiere entrar en Francia en 2027. <b>7.1</b> Aplica el marco CAGE para medir la distancia entre España y Francia para "
                  "Brezo y concluye si Francia es un buen primer mercado (30 %). <b>7.2</b> Compara las tres opciones de entrada del Anexo 2 "
                  "(tiendas propias, online con córneres en Maison Lefort, franquicia a Cimes) en inversión, contribución anual, plazo de "
                  "recuperación, control y riesgo (40 %). <b>7.3</b> Con los modelos de negocio digital del MIT CISR, explica qué modelo sigue Brezo "
                  "hoy y qué opción de entrada lo preserva, y recomienda cómo debe entrar Brezo en Francia (30 %).",
             answer=H("Estructura") + P("CAGE dimensión a dimensión con un veredicto; las tres opciones en números y en control y riesgo; "
                                        "después, el modelo digital como criterio decisivo.") +
             H("7.1 Distancia CAGE") +
             P("El marco CAGE de Ghemawat mide la distancia entre dos países en cuatro dimensiones: cultural, administrativa, geográfica y "
               "económica. Cuanto menor es la distancia, más fácil es trasladar el modelo de negocio.") +
             T([
                 ["Cultural", "Idioma distinto, estilo de vida parecido; deportes de montaña populares en ambos; las marcas francesas son fuertes "
                  "en casa", "Baja a media"],
                 ["Administrativa", "Mercado único de la UE y el euro; mismas normas de consumo y textil", "Baja"],
                 ["Geográfica", "Los camiones salen de Sabadell y llegan a Toulouse y Lyon en un día; los talleres de Portugal y Marruecos sirven "
                  "a ambos", "Baja"],
                 ["Económica", "Rentas más altas y alquileres y salarios más caros; un mercado de outdoor mayor", "Baja a media"],
             ], ["Dimensión", "España y Francia para Brezo", "Distancia"]) +
             RECO("Francia es un primer mercado natural: cercano en todas las dimensiones y con el ciclo de cinco semanas intacto. El riesgo no es "
                  "la distancia sino la competencia de marcas locales fuertes.") +
             H("7.2 Las tres opciones") +
             WORK(
                 STEP("Opción A, tiendas propias", "20 tiendas a 0,8 M€ más una campaña de 6 M€; 0,9 M€ de ventas cada una al 15 %.",
                      calc=["inversión      = 20 × 0,8 + 6 = 22 M€",
                            "contribución   = 20 × 0,9 × 15% = 2,7 M€ al año",
                            "recuperación   = 22 / 2,7 = 8,1 años"]),
                 STEP("Opción B, online y córneres", "5 M€; 12 M€ de ventas el tercer año al 12 %.",
                      calc=["contribución   = 12 × 12% = 1,44 M€ al año",
                            "recuperación   = 5 / 1,44 = 3,5 años"]),
                 STEP("Opción C, franquicia", "1 M€; canon del 8 % sobre 10 M€ de ventas franquiciadas.",
                      calc=["canon          = 10 × 8% = 0,8 M€ al año",
                            "recuperación   = 1 / 0,8 = 1,25 años"])) +
             T([
                 ["A: tiendas propias", "22", "2,7", "8,1 años", "Total", "Alto: costes fijos en un mercado sin probar"],
                 ["B: online y córneres", "5", "1,44", "3,5 años", "Alto: personal, cajas y datos propios", "Medio: depende del tráfico de Lefort"],
                 ["C: franquicia a Cimes", "1", "0,8", "1,25 años", "Bajo: Cimes fija los precios", "Riesgo de marca; Cimes aprende el negocio"],
             ], ["Opción", "Inversión (M€)", "Contribución (M€ al año)", "Recuperación", "Control", "Riesgo"], num=(1, 2)) +
             H("7.3 El modelo digital y la recomendación") +
             P("El marco del MIT CISR cruza el <b>conocimiento del cliente final</b> (parcial o completo) con el <b>diseño del negocio</b> (cadena "
               "de valor o ecosistema): Proveedor, Omnicanal, Productor modular e Impulsor del ecosistema.") +
             UL([
                 "Brezo es hoy <b>Omnicanal</b>: controla su cadena de valor (estudio, talleres, centro logístico) y conoce por completo a su cliente "
                 "(60 % online, datos del Club).",
                 "La opción B lo mantiene: Brezo vende online y con su propio personal y sus cajas, así que los clientes franceses entran en el Club.",
                 "La opción C la acerca a <b>Proveedor</b> en Francia: Cimes es dueña del cliente, del precio y de los datos.",
                 "La opción A también lo mantiene, pero paga cuatro veces más por aprender lo mismo.",
             ]) +
             RECO("Entrar con la opción B: 5 M€, recuperación en 3,5 años y los datos del cliente en casa. Abrir tiendas insignia propias en París "
                  "y Lyon solo si las ventas del tercer año alcanzan el objetivo de 12 M€. Usar los 17 M€ ahorrados frente a los 22 M€ pedidos "
                  "para proteger la caja del grupo.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Pregunta integradora: plan estratégico 2027-2029",
             stem="A partir de la situación empresarial descrita en el caso y de todos los conocimientos adquiridos durante el curso: <b>8.1</b> "
                  "¿Cuál es tu recomendación estratégica final a Clara Roura para el consejo del 28 de enero? Haz una propuesta cualitativa y "
                  "cuantitativa para 2027 a 2029: el papel de cada negocio, el reparto del dinero disponible y los objetivos en cifras (80 %). "
                  "<b>8.2</b> Identifica los tres principales riesgos de tu plan y los indicadores, con sus metas, que el consejo debería seguir "
                  "cada trimestre (20 %).",
             answer=H("Estructura") + P("La recomendación en una frase; el diagnóstico que la sostiene; papeles y dinero en una tabla; los "
                                        "números con sus supuestos; después, los riesgos y un cuadro de mando breve.") +
             H("8.1 Recomendación") +
             RECO("Concentrar Cendal en los negocios que usan las cinco semanas y el Club: vender Lino Casa, integrar Kids dentro de Mujer, hacer "
                  "crecer Brezo en España y entrar en Francia de forma ligera, y financiar Cendal Re por etapas.") +
             P("<b>Diagnóstico</b>: un sector poco atractivo en el que Mujer gana con una ventaja sostenible (talleres más datos); el 86 % del "
               "beneficio en una sola vaca lechera; una estrella (Brezo), un dilema que vale más para el grupo que solo (Cendal Re), un perro no "
               "relacionado (Lino Casa) y un perro relacionado en declive (Kids); 93 M€ de peticiones frente a 55 M€.") +
             WORK(
                 STEP("Dinero", "Tres años de flujo de caja libre menos el bono no refinanciado, más la venta.",
                      calc=["de la operación  = 3 × 25 − (60 − 40) = 55 M€",
                            "con Lino Casa    = 55 + 30 = 85 M€",
                            "comprometido     = 15 + 23 + 8 + 10 = 56 M€",
                            "con la planta    = 56 + 12 = 68 M€",
                            "colchón          = 85 − 68 = 17 M€"]),
                 STEP("Proforma 2026", "Sin Lino Casa y sin las 40 tiendas de Kids.",
                      calc=["EBIT   = 40,7 − 1,8 + 3,0 = 41,9 M€",
                            "ventas = 522 − 45 − 22 = 455 M€",
                            "margen = 41,9 / 455 = 9,2%"]),
                 STEP("Aportaciones hasta 2029", "Cifras del Anexo 2; Mujer se mantiene plana.",
                      calc=["Brezo España   = 20 × 0,85 × 20% = 3,4 M€",
                            "Brezo Francia  = 12 × 12% = 1,44 M€",
                            "Cendal Re      = 2,9 + 2,2 = 5,1 M€",
                            "córneres Kids  = 8 × 15% = 1,2 M€",
                            "EBIT 2029      = 41,9 + 3,4 + 1,4 + 5,1 + 1,2 = 53,0 M€",
                            "ventas Re 2029 = 3,2 × 8 = 25,6 M€",
                            "ventas 2029    = 455 + 17 + 12 + 13,6 + 8 = 505,6 M€",
                            "margen 2029    = 53,0 / 505,6 = 10,5%"],
                      r="Unos 506 M€ de ventas y 53 M€ de EBIT (10,5 %) en 2029, sin contar el crecimiento online de Brezo.")) +
             T([
                 ["Cendal Mujer", "Vaca lechera: defender y financiar el grupo", "15", "15"],
                 ["Brezo", "Estrella: 20 tiendas en España, Francia online y córneres", "40", "23 (18 + 5)"],
                 ["Cendal Re", "Dilema: apuesta por etapas", "20", "8 ahora, 12 cuando el volumen supere 2,75 millones"],
                 ["Cendal Kids", "Reestructurar: 30 tiendas, córneres, online", "10", "10 (4 + 6)"],
                 ["Lino Casa", "Vender por 30 M€", "8", "0"],
             ], ["Negocio", "Papel", "Pedido (M€)", "Propuesto (M€)"], num=(2,)) +
             UL([
                 "<b>Al presidente</b>: Kids se queda y los talleres conservan su volumen.",
                 "<b>A Lluerna</b>: margen del 7,8 % a cerca del 10,5 %, un grupo centrado en una ventaja y una historia más sólida para 2029.",
                 "<b>A los bancos</b>: 17 M€ de colchón y ninguna deuda nueva.",
             ]) +
             H("8.2 Riesgos e indicadores") +
             T([
                 ["Mujer pierde terreno frente a las plataformas de precio bajo", "Venta a precio completo y margen EBIT de Mujer", "≥ 75 % y ≥ 11 %"],
                 ["Los talleres se van", "Talleres activos y meses con pedidos", "35 talleres, 12 meses al año"],
                 ["Francia o Cendal Re no cumplen su plan", "Ventas de Brezo en Francia; prendas de Cendal Re",
                  "12 M€ el tercer año; 2,75 millones antes de la planta"],
                 ["Resultados del grupo", "Margen EBIT del grupo y deuda sobre EBITDA", "≥ 10 % en 2029; por debajo de 1,5 veces"],
             ], ["Riesgo", "Indicador", "Meta"]) +
             RECO("Si Francia no llega a 6 M€ el segundo año o Cendal Re sigue por debajo de 2 millones de prendas en 2028, parar el siguiente "
                  "tramo y volver al consejo.")),
    ],
)


CASES = [CENDAL]
