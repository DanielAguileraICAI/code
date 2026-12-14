"""Unidad 9: salir al exterior, estrategia internacional (módulo 9: Amazon en los mercados emergentes, el caso que recorre la unidad)."""
from svg import Svg, TONES, text_width
import bilingual.u09 as B

N = 9
TITLE = "Salir al exterior: estrategia internacional"
SHORT = "Estrategia internacional"

INTRO = [
    'La unidad 9 trata de salir al exterior: por qué (motivos y riesgos), con qué estrategia internacional (presión de costes frente a adaptación local), cómo entrar (de exportar a filial), a qué distancia está cada país (CAGE) y si crea valor (ADDING, RATs y CATs).',
    'Lleva las preguntas más pesadas del examen: situar la empresa en la matriz, comparar modos de entrada y juzgar si un país merece la pena.',
    'Casos: Amazon en mercados emergentes y Termoibérica.',
]

KEYWORDS = [
    ("Multinacional", "empresa que opera en dos o más países y los gestiona para maximizar el beneficio del grupo en su conjunto."),
    ("Presión por reducir costes", "la fuerza con que la competencia en precio empuja hacia productos estándar, escala y localizaciones baratas; el eje vertical de la matriz."),
    ("Presión por adaptación local", "cuánto exigen clientes, normas, canales y gobiernos una oferta distinta en cada país; el eje horizontal."),
    ("Industria global / multidoméstica", "global cuando la posición de una empresa en un país depende de su posición en otros; multidoméstica cuando cada país compite por separado."),
    ("Modo de entrada", "cómo entra la empresa en un país: exportación, licencia o franquicia, alianza o empresa mixta, filial 100%."),
    ("Deslocalización y externalización", "llevar una actividad a otro país, y contratarla con otra empresa; las dos pueden combinarse."),
    ("CAGE", "distancia cultural, administrativa, geográfica y económica entre dos países."),
    ("ADDING", "seis formas en que salir al exterior puede crear valor: aumentar el volumen, disminuir costes, diferenciar, mejorar el atractivo de la industria, normalizar el riesgo, generar conocimiento."),
]

SM_BIG = dict(
    title="La pregunta internacional en cinco pasos",
    sm=[
        "<b>Por qué</b>: motivos con una cifra (cuota nacional, diferencia de precio, concentración) y los riesgos de cada país con su solución; ADDING comprueba el valor.",
        "<b>Adónde</b>: tamaño y crecimiento del mercado, descontados por la distancia CAGE; región a región antes de ir a lo global.",
        "<b>Qué estrategia</b>: situar la industria y cada país en presión por costes × adaptación local; nombrar la estrategia, qué estandarizar y qué adaptar.",
        "<b>Cómo entrar</b>: exportación, licencia o franquicia, empresa mixta o filial propia, comparadas en control, compromiso, velocidad y riesgo, más el plazo de recuperación.",
        "<b>Con qué</b>: ¿son las capacidades relevantes, apropiables y transferibles (RATs)? ¿Qué aportan los socios y las adquisiciones (CATs)?",
    ],
    rule="Por qué → adónde → qué estrategia → cómo entrar → con qué capacidades.",
)


# ------------------------------------------------------------------ 9.1 motives and risks
def mini_motives():
    s = Svg(200, 110, "Una balanza con los motivos en el platillo izquierdo, más pesado, y los riesgos en el derecho.")
    s.polygon([(100, 50), (88, 96), (112, 96)], fill="light", stroke="muted")
    s.line(30, 58, 170, 42, color="fg", sw=2.2)
    s.line(30, 58, 30, 70, color="muted")
    s.line(170, 42, 170, 54, color="muted")
    s.path("M8,70 Q30,86 52,70 Z", color="green", fill="green_s", sw=1.4)
    s.path("M148,54 Q170,70 192,54 Z", color="red", fill="red_s", sw=1.4)
    s.text(30, 100, "motivos", size=10, color="green", bold=True)
    s.text(170, 84, "riesgos", size=10, color="red", bold=True)
    s.text(6, 22, "escala, coste,", size=9, color="green", anchor="start")
    s.text(6, 33, "reparto del riesgo", size=9, color="green", anchor="start")
    s.text(196, 12, "políticos,", size=9, color="red", anchor="end")
    s.text(196, 23, "divisa, cultura", size=9, color="red", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 9.2 matrix
def mini_matrix():
    s = Svg(200, 110, "Dos flechas cruzadas para la presión por costes y la adaptación local, con los nombres de las cuatro estrategias en los "
                      "cuadrantes y una flecha curva de internacional a transnacional.")
    s.arrow(100, 104, 100, 6, color="muted", sw=1.3)
    s.arrow(24, 56, 192, 56, color="muted", sw=1.3)
    s.text(106, 14, "coste", size=9, color="muted", anchor="start")
    s.text(190, 68, "adaptación", size=9, color="muted", anchor="end")
    for x, y, t, c in [(58, 34, "Global", "fg"), (146, 34, "Transnac.", "green"), (58, 86, "Internacional", "orange"), (146, 92, "Multidom.", "fg")]:
        s.text(x, y, t, size=9.5, color=c, bold=True)
    s.path("M62,76 Q66,44 118,30", color="green", sw=1.6, head="end", dash="4 2")
    return s.render()


# ------------------------------------------------------------------ 9.3 entry modes
def mini_entry():
    s = Svg(200, 110, "Cuatro barras crecientes: exportación, licencia, empresa mixta y filial propia; más control significa más riesgo.")
    for i, (t, h) in enumerate([("exportar", 16), ("licencia", 32), ("mixta", 50), ("propia", 70)]):
        x = 18 + i * 44
        s.rect(x, 88 - h, 34, h, fill="#2f5bd3", stroke="#2f5bd3", rx=3, opacity=0.35 + 0.18 * i)
        s.text(x + 17, 101, t, size=9, color="fg")
    s.text(10, 14, "más control = más", size=9.5, color="muted", anchor="start")
    s.text(10, 26, "dinero y riesgo", size=9.5, color="muted", anchor="start")
    s.line(8, 88, 192, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.4 CAGE
def mini_cage():
    s = Svg(200, 110, "Cuatro barras de España a Marruecos: cultural alta, administrativa media, geográfica baja, económica alta.")
    s.text(100, 14, "España → Marruecos", size=9.5, bold=True)
    for i, (l, h, c) in enumerate([("C", 60, "#b03a3a"), ("A", 36, "#b8460f"), ("G", 14, "#1f7a4d"), ("E", 54, "#b03a3a")]):
        x = 30 + i * 38
        s.rect(x, 88 - h, 28, h, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 14, 102, l, size=10.5, bold=True)
    s.line(22, 88, 178, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.5 ADDING
def mini_adding():
    s = Svg(200, 110, "Seis fichas con las letras A D D I N G; bajo la A, un aviso de que volumen no es valor.")
    for k, l in enumerate("ADDING"):
        x = 10 + k * 31
        s.rect(x, 22, 27, 34, fill="#2f5bd3" if k else "#b8460f", stroke="#2f5bd3" if k else "#b8460f", rx=4, opacity=0.9)
        s.text(x + 13.5, 45, l, size=14, color="#ffffff", bold=True)
    s.text(23, 74, "volumen ≠ valor", size=9.5, color="orange", bold=True, anchor="start")
    s.text(100, 96, "seis formas de crear valor fuera", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.6 regional, RATs and CATs
def mini_regional():
    s = Svg(200, 110, "Tres regiones como círculos; la mayoría de los puntos, las ventas de la empresa, están en la región de origen.")
    s.circle(60, 48, 34, fill="blue_s", stroke="blue")
    s.circle(150, 32, 23, fill="white", stroke="line")
    s.circle(152, 84, 18, fill="white", stroke="line")
    for x, y in [(46, 36), (62, 28), (74, 44), (52, 56), (66, 64), (40, 50), (78, 30)]:
        s.circle(x, y, 3, tone="solid_blue")
    s.circle(150, 44, 3, tone="solid_blue")
    s.text(60, 100, "región de origen", size=9.5, color="blue", bold=True)
    s.text(150, 32, "América", size=8.5, color="muted")
    s.text(152, 87, "Asia", size=8.5, color="muted")
    return s.render()


CHAPTERS = [
    dict(
        title="Por qué salir al exterior y qué puede fallar",
        lead="Una buena respuesta da el motivo con una cifra y los riesgos país por país, cada uno con la forma de gestionarlo.",
        mini=mini_motives(),
        gl="Motivos: localización, escala, reparto del riesgo, innovación inversa. Riesgos: políticos, económicos, de divisa, de gestión.",
        steps=[dict(
            id="u9-motives",
            title="Motivos, riesgos y costes ocultos de la deslocalización",
            kp="Una empresa sale al exterior por cuatro tipos de <b>motivo</b>: crecer más allá de un mercado nacional saturado y repartir sus "
               "costes fijos entre más unidades, <b>optimizar la localización</b> de cada actividad de la cadena de valor (por desempeño, coste o "
               "riesgo), repartir el riesgo entre economías y aprender, como cuando la <b>innovación inversa</b> trae a casa productos diseñados "
               "fuera. Frente a ellos hay cuatro familias de <b>riesgo</b>: político, económico, de divisa y de gestión. La deslocalización, "
               "llevar una actividad a un país más barato, ahorra salarios, pero tiene costes ocultos que hay que descontar antes de anunciar el ahorro.",
            fig=B.fig_motives_frame("es"),
            ft="El marco: motivos que empujan, riesgos que frenan y su solución",
            side=["Se lee de izquierda a derecha: cada motivo necesita una cifra y cada riesgo una solución; los dos cálculos de abajo son los "
                  "que piden las preguntas de examen."],
            cap="Motivos y riesgos de salir al exterior, la solución de cada riesgo y los dos cálculos que les ponen cifras, dibujados sin empresa.",
            pts=[
                ("Motivos: por qué salir fuera", "El crecimiento manda cuando el mercado nacional está saturado: una empresa con mucha cuota en casa solo crece quitando "
                                                 "clientes a sus rivales, mientras que un país nuevo añade clientes. Salir fuera también reparte los costes fijos entre "
                                                 "más unidades y reduce la dependencia de una sola economía y una sola moneda. Aprender es el motivo más sutil: la "
                                                 "innovación inversa diseña productos más baratos para los mercados emergentes y luego los vende en casa."),
                ("Dónde y cuándo", "Las economías de localización nacen de situar cada actividad donde mejor funciona: la investigación donde está el "
                                   "talento, la producción donde es barata o cerca del cliente, la raíz de la estrategia transnacional. Entrar antes que "
                                   "un rival permite asegurarse clientes y socios, pero el primero paga por crear el mercado."),
                ("Riesgo político y económico", "El riesgo político va de los disturbios y los cambios arbitrarios de normas a la expropiación, y es mayor donde las "
                                                "instituciones son débiles; se gestiona diversificando entre países y tomando socios locales, y se mide con "
                                                "calificaciones de riesgo país e índices de corrupción. El riesgo económico amenaza los activos dentro del mercado, "
                                                "sobre todo por la piratería y las falsificaciones donde la propiedad intelectual se protege mal."),
                ("Riesgo de divisa", "Las ventas en moneda local valen menos en casa cuando esa moneda cae: valor en casa = ventas locales ÷ tipo de cambio, "
                                     "de modo que si el tipo sube un 20%, las mismas ventas valen un sexto menos. Los costes en la misma moneda que las "
                                     "ventas son una cobertura natural; los costes fijados en la moneda de casa pueden convertir un beneficio en pérdidas. "
                                     "Los contratos a plazo y las opciones cubren meses; casar costes e ingresos protege el largo plazo."),
                ("Riesgo de gestión", "El riesgo de gestión nace de la distancia entre la sede y el país: idioma, cultura, rentas, canales y formas de hacer "
                                      "negocios que los directivos de casa no conocen. Se gestiona dando a los directivos locales poder real de decisión, "
                                      "contratando a gente que conoce el mercado y aprendiendo antes de comprometerse; CAGE mide esa distancia."),
                ("La deslocalización y sus costes ocultos", "Deslocalizar es llevar una actividad a otro país; externalizar es encargarla a otra empresa. El coste real suma "
                                                            "transporte y aranceles, coordinación, husos horarios, rotación y formación, protección de la propiedad intelectual y "
                                                            "subida de salarios. Esos costes ocultos pueden reducir el ahorro a la mitad, así que se comparan costes reales a "
                                                            "varios años, no ofertas."),
            ],
            how=["Da a cada motivo su cifra y a cada riesgo su solución, país por país; convierte la exposición a la divisa y cualquier "
                 "deslocalización en los dos cálculos. Comprueba que un motivo de repartir el riesgo no añade más riesgo del que "
                 "reparte."],
            case=dict(name="Amazon en la India", ctx=[
                "Amazon lanzó Amazon.in en 2013, quince años después de sus primeras tiendas fuera, como un marketplace de vendedores "
                "indios; Jeff Bezos comprometió 2.000 M$ en 2014 y 3.000 M$ más en 2016. La India ofrecía unos 1.400 millones de "
                "habitantes, cientos de millones de nuevos internautas y un comercio minorista casi todo físico, mientras que la compra "
                "del 77% de Flipkart por Walmart por 16.000 M$ en 2018 mostró a un rival corriendo hacia el mismo mercado. En febrero "
                "de 2019 nuevas normas prohibieron a los marketplaces vender productos de vendedores en los que tuvieran participación, "
                "y la rupia pasó de unas 61 a unas 84 por dólar entre 2014 y 2024. Amazon tiene además en la India algunos de sus "
                "mayores centros de ingeniería. Las ventas de la diapositiva de divisa y el índice de la de deslocalización son "
                "ilustrativos, elegidos para que se vea cada punto de la teoría."]),
            figs=[
                dict(case=True, t="Motivos: crecimiento y el reloj de un rival, una apuesta de 5.000 M$",
                     fig=B.ex_motives("es"),
                     cap="Cada motivo de la entrada de Amazon en la India, con la evidencia y la cifra que lo respaldan.",
                     side=["Crecimiento, costes fijos compartidos y la compra de Flipkart por Walmart sostienen el caso; falta repartir el riesgo: "
                           "la India añade riesgo."]),
                dict(case=True, t="Riesgos con su solución: normas de 2019, falsificaciones, rupia y Seattle",
                     fig=B.ex_risks("es"),
                     cap="Las cuatro familias de riesgo tal como aparecieron en la India y en China, cada una con la respuesta de Amazon.",
                     side=["Las normas de 2019 son el riesgo político en su forma típica: el mercado sigue abierto, pero las reglas para las "
                           "empresas extranjeras cambian después de invertir."]),
                dict(case=True, t="Riesgo de divisa: la rupia recortó un 27% las mismas ventas en dólares",
                     fig=B.ex_currency("es"),
                     cap="Las mismas ventas anuales en rupias pasadas a dólares en 2014 y en 2024, con costes en rupias y con costes fijados en "
                         "dólares (ventas ilustrativas).",
                     side=["100.000 / 61 = 1.640 M$ y 100.000 / 84 = 1.190 M$: un 27% menos sin perder clientes. Con costes en rupias "
                           "queda beneficio; con costes en dólares, pérdidas."]),
                dict(case=True, t="Deslocalización: una brecha salarial del 60% deja un ahorro real del 30%",
                     fig=B.ex_offshore("es"),
                     cap="Una hora de ingeniería de software, Seattle = 100, llevada a la India: la oferta y los costes ocultos que se le suman "
                         "(índice ilustrativo).",
                     side=["La oferta ahorra 60; coordinación, husos horarios, rotación, protección de la PI y subidas de salario devuelven 30. "
                           "La decisión se basa en el 30, no en el 60."]),
            ],
            trap="Externalizar y deslocalizar son decisiones distintas: externalizar entrega la actividad a otra empresa; deslocalizar la lleva a "
                 "otro país. Y crecer no es por sí solo un motivo: hay que decir qué hace la salida al coste, al riesgo o al aprendizaje, con una cifra.",
            sm=["Motivos: crecimiento y costes fijos repartidos, localización, reparto del riesgo, aprendizaje; cada uno con su cifra.",
                "Riesgos: político, económico, de divisa, de gestión, cada uno con su solución; deslocalización neta de costes ocultos."],
            rule="Motivo con una cifra, riesgo con su solución, deslocalización neta de costes ocultos.",
        )],
    ),
    dict(
        title="La matriz de internacionalización: cuatro estrategias",
        lead="Dos presiones tiran en direcciones opuestas; dónde se sitúan la industria y cada país decide qué estrategia internacional encaja.",
        mini=mini_matrix(),
        gl="Presión por costes × adaptación local: global, multidoméstica, transnacional, internacional. Amazon: plataforma global, tienda local.",
        steps=[dict(
            id="u9-matrix",
            title="Presión por reducir costes frente a adaptación local",
            kp="Una empresa en el exterior sufre dos <b>presiones</b> opuestas del mercado: <b>reducir costes</b> (productos estándar, escala, "
               "localizaciones baratas) y <b>adaptarse a cada país</b> (gustos, normas, canales, gobiernos). Al cruzarlas salen cuatro estrategias "
               "internacionales: <b>internacional</b> (ambas bajas: el producto y el saber hacer de la matriz llevados fuera con pocos cambios), "
               "<b>estandarización global</b> (presión por costes alta), <b>multidoméstica</b> (presión por adaptación alta) y <b>transnacional</b> "
               "(ambas altas: cada actividad donde mejor funciona, unas centrales y otras locales).",
            fig=B.fig_matrix_frame("es"),
            ft="El marco: presión por reducir costes × presión por adaptación local",
            side=["Los ejes son presiones leídas en el mercado; el cuadrante es la estrategia que encaja. Los recuadros de la derecha "
                  "recogen lo que sube cada presión."],
            cap="La matriz de internacionalización: cuatro estrategias situadas por las dos presiones del mercado y las señales que elevan cada "
                "una, dibujadas sin empresa.",
            pts=[
                ("Dos presiones que se leen en el mercado", "La presión por reducir costes es alta cuando el producto se acerca a una commodity, los rivales tienen plantas de bajo "
                                                            "coste, los compradores comparan precios y los aranceles o el transporte pesan en el precio. La presión por adaptación "
                                                            "local es alta cuando difieren gustos, normas, infraestructuras y canales y los gobiernos exigen contenido local. Las "
                                                            "dos son hechos leídos en el caso; la estrategia es la decisión."),
                ("Industria global o multidoméstica", "En una industria global unos pocos rivales grandes compiten en todas partes con productos parecidos, la posición de "
                                                      "una empresa en un país depende de su posición en otros y la escala decide. En una industria multidoméstica cada país "
                                                      "es un campo de batalla aparte, con rivales locales. Dos preguntas sitúan una industria: ¿es global la estructura de la "
                                                      "oferta y son accesibles los mercados?"),
                ("Estrategia internacional", "Con las dos presiones bajas, la empresa lleva fuera el producto y el saber hacer de la matriz con pocos cambios y "
                                             "dirige los países desde la sede. Es barata y mantiene intacta la competencia central, pero cuando suben las presiones "
                                             "no tiene ni escala global ni adaptación local."),
                ("Estandarización global", "Con presión por costes alta y presión por adaptación baja, la empresa vende un producto estándar en todo el mundo, lo "
                                           "fabrica en pocas plantas dimensionadas para la escala en las localizaciones más baratas y decide en el centro. Gana en "
                                           "coste; sin economías de escala y de localización es internacional, no global. Donde difieren gustos o normas, ganan "
                                           "los rivales que se adaptan."),
                ("Estrategia multidoméstica", "Con presión por adaptación alta y presión por costes baja, cada país adapta productos, precios y canales y decide en "
                                              "gran medida por sí mismo. Detecta pronto los nichos locales, pero duplica actividades, pierde escala y transfiere mal "
                                              "el conocimiento. Se rompe cuando sube la competencia en precio."),
                ("Estrategia transnacional", "Con las dos presiones altas, la empresa decide actividad a actividad: unas se estandarizan y centralizan para ganar "
                                             "escala (plataforma, tecnología central, marca), otras se adaptan a cada país (gama, canal, pago, servicio), y el "
                                             "conocimiento fluye en los dos sentidos. Es la más difícil de coordinar. Di qué actividades son cuáles y por qué."),
            ],
            how=["Sitúa primero la industria (global o multidoméstica), después cada país en los dos ejes con evidencia, y compara la "
                 "estrategia que sigue la empresa con la que piden las presiones. Termina con el reparto actividad a actividad."],
            case=dict(name="Amazon en China y la India", ctx=[
                "Amazon entró en China en 2004 comprando la librería online Joyo.com y la gestionó casi como su tienda de EE. UU., con "
                "las decisiones clave tomadas en Seattle. Los compradores chinos estaban acostumbrados a Taobao, donde los vendedores "
                "publicaban gratis, los compradores chateaban con ellos y Alipay retenía el pago hasta la entrega; Alibaba y JD.com se "
                "quedaron con el mercado, y en 2019 Amazon cerró su marketplace nacional en China con una cuota estimada inferior al "
                "1%. En la India, donde entró en 2013, encontró las mismas dos presiones altas (compradores sensibles al precio, "
                "descuentos de Flipkart, pago contra reembolso, muchos idiomas, una ley que solo permite a las empresas extranjeras un "
                "marketplace), pero mantuvo la plataforma global adaptando la tienda, y llegó a ser uno de los dos líderes del mercado."]),
            figs=[
                dict(case=True, t="Estrategia internacional: fracasó en China; adaptarse ganó en la India",
                     fig=B.ex_matrix("es"),
                     cap="Las mismas dos presiones altas en China y en la India, la estrategia con la que respondió Amazon en cada una y el resultado.",
                     side=["Los dos países pedían una respuesta transnacional. En China Amazon respondió como internacional, con una tienda de EE. UU. "
                           "dirigida desde Seattle; en la India se adaptó."]),
                dict(case=True, t="Industria global o multidoméstica: el comercio online queda en medio",
                     fig=B.ex_industry("es"),
                     cap="Las dos pruebas que sitúan una industria, aplicadas al comercio online.",
                     side=["Oferta global (pocas plataformas gigantes, escala en software y logística) frente a mercados locales (normas, hábitos, "
                           "reparto): la industria queda en medio."]),
                dict(case=True, t="Estrategia transnacional: plataforma común y tienda india en Amazon India",
                     fig=B.ex_split("es"),
                     cap="Siete actividades de Amazon India situadas entre estandarizar global y adaptar local, con la evidencia de cada una.",
                     side=["Plataforma, sistemas logísticos y promesa de marca se comparten en todo el mundo; modelo de negocio, reparto, idioma "
                           "y pagos son indios. Ese reparto es la estrategia."]),
            ],
            trap="Un producto estándar no hace global una estrategia: sin escala ni las localizaciones más baratas, exportar sin cambios el modelo "
                 "de casa es la estrategia internacional. Y los ejes son presiones del mercado, no decisiones: la estrategia es la respuesta de la "
                 "empresa a ellas.",
            sm=["Presión por costes × adaptación local: internacional, estandarización global, multidoméstica, transnacional.",
                "Situar las presiones con evidencia y decir qué se estandariza y qué se adapta. Amazon India = transnacional."],
            rule="Situar las presiones con evidencia y decir qué se estandariza y qué se adapta.",
        )],
    ),
    dict(
        title="Modos de entrada: de la exportación a la filial 100%",
        lead="Más control cuesta más dinero y más riesgo; el modo adecuado depende de qué hay que proteger, con qué rapidez y con el "
             "conocimiento de quién.",
        mini=mini_entry(),
        gl="Exportación → licencia o franquicia → alianza o empresa mixta → filial propia: más control, más compromiso, más riesgo.",
        steps=[dict(
            id="u9-entry",
            title="Exportación, licencia, empresa mixta o filial propia",
            kp="Un <b>modo de entrada</b> es la forma en que una empresa sirve un mercado exterior. El curso ordena cuatro de menos a más "
               "propiedad, control, inversión y riesgo: <b>exportación</b>, <b>acuerdos contractuales</b> (licencias y franquicias), "
               "<b>alianzas estratégicas y empresas mixtas</b> y <b>filiales propias</b> (filial 100%), creadas desde cero "
               "o compradas. El modo se elige país por país, y las empresas suelen subir la escalera a medida que aprenden.",
            fig=B.fig_entry_frame("es"),
            ft="El marco: la escalera de modos de entrada y cómo compararlos",
            side=["Cada peldaño compra control a cambio de compromiso y riesgo; las etiquetas de arriba son los criterios para elegir, y el plazo "
                  "de recuperación pone cifra al compromiso."],
            cap="Los cuatro modos de entrada como una escalera de propiedad y control frente a inversión y riesgo, con los criterios para "
                "compararlos, dibujados sin empresa.",
            pts=[
                ("Una escalera de control y compromiso", "Los cuatro modos intercambian lo mismo: cuanto más posee la empresa, más controla su tecnología, su marca y su "
                                                         "calidad, y más dinero compromete y puede perder. No hay un peldaño mejor en general, sino el mejor para lo que hay que "
                                                         "proteger en este país."),
                ("Exportación", "Exportar es vender desde casa, directamente o a través de agentes y distribuidores locales. Necesita poca inversión y "
                                "permite probar un mercado: el primer paso habitual. Sus límites son el transporte, las barreras comerciales y la "
                                "dependencia de agentes que pueden servir también a sus rivales."),
                ("Licencias y franquicias", "Una licencia permite a una empresa local usar una tecnología o una marca a cambio de un canon; una franquicia añade "
                                            "todo el método de negocio y unos estándares estrictos, y es habitual en servicios. Las dos son rápidas y baratas, "
                                            "porque el socio invierte y asume el riesgo. El precio es el control y el riesgo de formar a un futuro rival."),
                ("Alianzas y empresas mixtas", "En una empresa mixta dos empresas son dueñas juntas de una sociedad nueva; una alianza es un acuerdo más laxo. El "
                                               "socio aporta conocimiento local, permisos, una red y cobertura política, y comparte coste y riesgo; en algunos países "
                                               "la ley hace del socio la única vía de entrada. El control se comparte y los objetivos se separan: muchas terminan con "
                                               "una compra o una ruptura."),
                ("Filiales propias", "Una filial propia da el control total de la tecnología, la marca y la calidad. Creada desde cero, es lenta pero encaja "
                                     "con el modelo de la empresa; comprada, es rápida y aporta clientes y saber hacer, pero con una prima y con una cultura "
                                     "que puede no encajar. Es el modo más caro y más arriesgado."),
                ("Elegir, con cifras", "Se elige según lo que hay que proteger (tecnología, marca y calidad piden control), la rapidez (comprar es lo más "
                                       "rápido), el conocimiento local que falta, lo que permite la ley y lo que hacen los aranceles a la exportación. Una "
                                       "distancia CAGE grande aumenta el valor del conocimiento local. Después, cifras del compromiso: inversión, plazo de "
                                       "recuperación y margen necesario."),
            ],
            how=["Para cada país, nombra el modo y justifícalo con control, compromiso, rapidez, conocimiento local y riesgo, "
                 "comprobando ley y aranceles. Añade el plazo de recuperación y di si la culpa de unos malos resultados es del modo o de "
                 "la estrategia."],
            case=dict(name="Amazon en los mercados emergentes", ctx=[
                "Amazon ha usado todos los peldaños. En China compró la librería online Joyo.com en 2004, abrió una tienda en Tmall, de "
                "Alibaba, en 2015 y, tras cerrar su marketplace nacional en 2019, siguió vendiendo productos importados desde el "
                "extranjero. En la India, donde las empresas extranjeras de comercio online solo pueden operar un marketplace, creó "
                "Amazon.in desde cero en 2013 y formó una empresa mixta con Catamaran Ventures, dueña de Cloudtail, durante años su "
                "mayor vendedor, hasta que los cambios de normas la acabaron en 2022. En el Golfo compró Souq.com en 2017, la relanzó "
                "como Amazon.ae en 2019 y la usó para entrar en Arabia Saudí y Egipto. Las valoraciones y las cifras de recuperación de "
                "las diapositivas son ilustrativas."]),
            figs=[
                dict(case=True, t="Una escalera de control y compromiso: un peldaño distinto en cada país",
                     fig=B.ex_entry_ladder("es"),
                     cap="Las entradas de Amazon en China, la India y el Golfo en una línea de tiempo, cada movimiento con el color de su peldaño.",
                     side=["China pasó de una adquisición a una tienda en Tmall y a la venta transfronteriza; la India se creó bajo su ley, con una "
                           "empresa mixta; el Golfo se compró y se amplió."]),
                dict(case=True, t="Elegir el modo: la ley india fijó el modelo; la rapidez llevó a comprar",
                     fig=B.ex_entry_compare("es"),
                     cap="Las tres entradas principales de Amazon valoradas en los cinco criterios, con un veredicto (valoraciones leídas en el caso).",
                     side=["China muestra que el modo no es la estrategia: comprar Joyo.com dio rapidez y saber local, pero gestionarla como la "
                           "tienda de EE. UU. desperdició ambos."]),
                dict(case=True, t="Recuperación: los 5.000 M$ de la India piden 10.000 M$ de ventas al 5%",
                     fig=B.ex_payback("es"),
                     cap="Beneficio acumulado sobre los 5.000 M$ comprometidos en la India con dos márgenes sobre 10.000 M$ de "
                         "ventas al año (ilustrativo).",
                     side=["5.000 / 10 = 500 M$ al año, que con un margen del 5% exigen 10.000 M$ de ventas y con el 2%, 25.000 M$. "
                           "El margen, no las ventas, decide la recuperación."]),
            ],
            trap="Una empresa que sale fuera por primera vez empieza normalmente exportando, que es barato y mantiene el control, no con una filial "
                 "ni con una empresa mixta. Y el modo correcto no salva una estrategia equivocada: una adquisición rápida gestionada como el negocio "
                 "de casa desperdicia la rapidez y el conocimiento local que compró.",
            sm=["Exportación → licencia o franquicia → alianza o empresa mixta → filial propia: más control, compromiso y riesgo.",
                "Elegir por lo que hay que proteger, la rapidez, el conocimiento local y la ley; después, el plazo de recuperación."],
            rule="Comparar los modos en control, compromiso, rapidez y riesgo, y añadir el plazo de recuperación.",
        )],
    ),
    dict(
        title="CAGE: ¿a qué distancia está el nuevo país?",
        lead="La distancia entre dos países es cultural, administrativa, geográfica y económica; un mapa solo muestra una de las cuatro.",
        mini=mini_cage(),
        gl="Distancia cultural, administrativa, geográfica y económica entre dos países; cuál pesa más depende de la industria.",
        steps=[dict(
            id="u9-cage",
            title="Las cuatro distancias de CAGE",
            kp="<b>CAGE</b> mide la distancia entre el país de origen y el de destino en cuatro dimensiones: <b>cultural</b> (idioma, religión, "
               "normas sociales, confianza), <b>administrativa</b> (bloques comerciales, moneda, sistema jurídico, lazos políticos u hostilidad), "
               "<b>geográfica</b> (distancia física, fronteras, transporte, husos horarios) y <b>económica</b> (renta, coste y calidad de los "
               "recursos, infraestructuras). Un mercado grande pero lejano en la dimensión que importa a la industria puede valer menos que uno "
               "pequeño y cercano.",
            fig=B.fig_cage_frame("es"),
            ft="El marco: cuatro distancias entre un par de países",
            side=["Cada fila se lee dos veces: qué hace crecer la distancia y a qué industrias perjudica más. El mismo par puede estar cerca en "
                  "una fila y lejos en otra."],
            cap="El marco CAGE: las cuatro distancias, qué hace crecer cada una y las industrias a las que más perjudica, dibujado sin empresa.",
            pts=[
                ("La distancia es de un par", "CAGE mide lo lejos que está un país de un país de origen concreto, no lo atractivo que es, así que el mismo mercado "
                                              "está cerca para una empresa y lejos para otra. La distancia reduce el comercio y encarece servir, así que el tamaño "
                                              "del mercado se descuenta por la distancia. Puntúa cada par con evidencia: origen → destino, una fila por dimensión."),
                ("Distancia cultural", "La distancia cultural crece con idiomas, religiones, etnias y normas sociales distintos, y con la falta de confianza. "
                                       "Perjudica a los productos con mucho contenido lingüístico, a los ligados a la identidad nacional (alimentación, "
                                       "bebidas) y a las compras que dependen de la confianza. Se reduce localizando y contratando directivos locales."),
                ("Distancia administrativa", "La distancia administrativa nace de no compartir bloque comercial, moneda, sistema jurídico ni lazos políticos, y de "
                                             "instituciones hostiles o débiles. Perjudica sobre todo en industrias estratégicas: energía, telecomunicaciones, "
                                             "finanzas, datos y plataformas. Es la que menos controla la empresa, porque las reglas pueden cambiar después de "
                                             "invertir."),
                ("Distancia geográfica", "La distancia geográfica es más que kilómetros: cuentan las fronteras, la calidad del transporte y las comunicaciones, "
                                         "el tamaño del país y los husos horarios. Perjudica a los bienes de poco valor por kilo, a los frágiles o perecederos y "
                                         "a los servicios que se prestan in situ. Se supera produciendo o almacenando en el país."),
                ("Distancia económica", "La distancia económica refleja diferencias de renta por habitante, de coste y calidad de los recursos y de "
                                        "infraestructuras. Perjudica a los productos cuya demanda depende de la renta y a los modelos pensados para clientes "
                                        "ricos que pagan con tarjeta. También puede atraer: el arbitraje de costes la busca a propósito, la lógica de la "
                                        "deslocalización."),
                ("Qué distancia pesa", "Las cuatro distancias no pesan lo mismo en todas las industrias, así que nombra la una o las dos que importan y cómo "
                                       "las supera la estrategia: adaptar el producto, tomar un socio, construir logística local o elegir países donde la "
                                       "distancia es pequeña. Ponle cifra: días de entrega de más, meses de licencias, parte de la renta que se lleva una "
                                       "compra."),
            ],
            how=["Puntúa el par en las cuatro filas con evidencia, di qué distancias pesan y pon cifra al menos a una; después di qué "
                 "cambia la empresa para acortar cada una, o por qué debería elegir un país más cercano."],
            case=dict(name="Amazon en la India y China", ctx=[
                "Vistas desde Seattle, la India y China están lejos en casi todas las distancias. La India tiene 22 lenguas oficiales y "
                "muchos compradores online primerizos que desconfían de pagar por adelantado; sus normas solo permiten a las empresas "
                "extranjeras de comercio online operar un marketplace y se endurecieron en 2019; sus carreteras y direcciones son "
                "desiguales; su renta por habitante es de una treintava parte de la de EE. UU., con pocas tarjetas de crédito. La "
                "distancia de China era sobre todo cultural y administrativa: compradores acostumbrados a chatear con los vendedores, "
                "normas de internet propias y fuertes campeones locales. Amazon respondió a las distancias de la India una a una, con "
                "idiomas indios, pago contra reembolso, su propia red de reparto y tiendas de barrio como puntos de recogida, mientras "
                "que en China gestionó una tienda pensada para compradores estadounidenses. Las rentas están redondeadas; las "
                "puntuaciones se leen en el caso."]),
            figs=[
                dict(case=True, t="La distancia es de un par: EE. UU. → India, lejos en tres; → China, en dos",
                     fig=B.ex_cage_grid("es"),
                     cap="Perfiles CAGE de los pares EE. UU. → India y EE. UU. → China: cuanto más lejos del centro, mayor la distancia (puntuaciones "
                         "leídas en el caso).",
                     side=["En el comercio online pesan más las normas (A) y los hábitos (C) en los dos; la distancia económica (E) separa a la India: "
                           "precio, cesta y forma de pago."]),
                dict(case=True, t="Distancia económica: una compra de 20 $ pesa 33 veces más en la India",
                     fig=B.ex_cage_econ("es"),
                     cap="Renta por habitante en 2023 y la parte de la renta de un día que se lleva la misma compra de 20 $ (cifras redondeadas).",
                     side=["82.000 / 365 = 225 $ al día en EE. UU. frente a 6,85 $ en la India: 20 / 225 = 0,09 días y 20 / 6,85 = 2,9 días, "
                           "unas 33 veces más."]),
                dict(case=True, t="Qué distancia pesa: Amazon acortó cada una en la India, paso a paso", fig=B.ex_cage_fix("es"),
                     cap="Los principales cambios de Amazon India entre 2013 y 2020, cada uno en el carril de la distancia CAGE que acortó.",
                     side=["Cada distancia pidió su propio cambio, a lo largo de siete años: idiomas para la C, un marketplace legal para la A, tiendas de "
                           "barrio para la G, pagos y precio para la E."]),
            ],
            trap="CAGE mide la distancia entre dos países, no lo atractivo que es uno: hay que nombrar siempre el par. Y la distancia económica no "
                 "siempre es un coste: la deslocalización la busca a propósito.",
            sm=["Distancia cultural, administrativa, geográfica y económica, puntuada para un par de países.",
                "Decir qué distancia pesa en la industria y cómo se acorta; poner cifra a una."],
            rule="Puntuar las cuatro distancias del par y decir cuáles importan en esta industria.",
        )],
    ),
    dict(
        title="ADDING: ¿crea valor salir al exterior?",
        lead="Vender más fuera no es lo mismo que crear valor; la ficha ADDING revisa las seis formas en que un movimiento internacional "
             "puede ser rentable.",
        mini=mini_adding(),
        gl="Aumentar volumen, Disminuir costes, Diferenciar, mejorar la Industria, Normalizar el riesgo, Generar conocimiento.",
        steps=[dict(
            id="u9-adding",
            title="La ficha de valor ADDING",
            kp="<b>ADDING</b> comprueba si salir al exterior crea valor, no solo ventas. Valor = volumen × (disposición a pagar − coste), "
               "ajustado por el riesgo y por lo que aprende la empresa, y cada letra mueve un término: <b>A</b>umentar el volumen, "
               "<b>D</b>isminuir costes, <b>D</b>iferenciar (más disposición a pagar), mejorar el atractivo de la <b>I</b>ndustria, "
               "<b>N</b>ormalizar el riesgo y <b>G</b>enerar conocimiento. Un movimiento que solo añade volumen con margen negativo destruye valor.",
            fig=B.fig_adding_frame("es"),
            ft="El marco: seis letras, cada una mueve un término del valor",
            side=["La ecuación dice qué término mueve cada letra; la columna de la derecha es la prueba que demuestra la letra en un caso. Una "
                  "letra sin su prueba no puntúa."],
            cap="La ficha de valor ADDING: la ecuación del valor, las seis letras, el término que mueve cada una y la prueba que la demuestra, "
                "dibujada sin empresa.",
            pts=[
                ("Valor, no volumen", "Salir fuera siempre añade ventas; la pregunta es si añade valor. El volumen multiplica el margen, así que más unidades "
                                      "con margen negativo multiplican una pérdida. El riesgo y el conocimiento quedan fuera del paréntesis porque cambian el "
                                      "valor de los beneficios futuros. Puntúa cada letra con evidencia y di cuáles son débiles: con las seis altas, el "
                                      "análisis no se ha hecho."),
                ("Aumentar el volumen", "Más países significan más unidades sobre las que el modelo de negocio gana su margen. La prueba es que cada unidad "
                                        "extra deje un margen positivo: el volumen es valor solo cuando el precio supera el coste de servir a los nuevos "
                                        "clientes, incluido el de llegar a ellos."),
                ("Disminuir costes", "El volumen baja los costes cuando los costes fijos (desarrollo, tecnología, compras, marca) se reparten entre más "
                                     "países, y cuando las actividades se llevan a localizaciones más baratas. La prueba es un coste por unidad más bajo; "
                                     "falla cuando cada país nuevo necesita sus propios activos."),
                ("Diferenciar", "Salir fuera puede subir la disposición a pagar cuando la marca, la calidad o la confianza de la empresa valen más "
                                "donde la oferta local es más débil, o cuando la adaptación hace que el producto encaje mejor. La prueba es un "
                                "sobreprecio o una ganancia de cuota que los rivales no pueden igualar; RATs comprueba si la singularidad es relevante."),
                ("Mejorar el atractivo de la industria", "Salir fuera puede mejorar la propia industria: más poder de negociación frente a proveedores o compradores y menos "
                                                         "rivalidad, por ejemplo cuando unos pocos jugadores globales coinciden en muchos mercados y evitan las guerras de "
                                                         "precios. La prueba es la evidencia de menos rivalidad o de mejores condiciones."),
                ("Normalizar el riesgo", "Normalizar el riesgo significa beneficios más estables para el grupo, porque las economías y las monedas no se mueven "
                                         "a la vez. La prueba son unos beneficios del grupo que varían menos que los de cualquier país por separado. Es la letra "
                                         "que más se alega y menos se cumple: un mercado emergente suele añadir riesgo."),
                ("Generar conocimiento", "Operar fuera enseña a la empresa cosas que puede usar en otros sitios: productos nuevos, procesos más baratos, formas "
                                         "de servir a clientes de renta baja. La prueba es la evidencia de que lo aprendido se usa en otros países; es la letra "
                                         "detrás de la innovación inversa y de la estrategia transnacional, pero es lenta y difícil de medir."),
            ],
            how=["Ve letra a letra con evidencia del caso y, si puedes, una cifra por letra; después di sobre qué dos o tres letras se "
                 "apoya la estrategia. Disminuir costes inclina hacia lo global, diferenciar por ajuste local hacia lo multidoméstico y "
                 "el conocimiento en los dos sentidos hacia lo transnacional."],
            case=dict(name="Amazon en la India y China", ctx=[
                "Las dos grandes apuestas de Amazon en mercados emergentes dan fichas opuestas. En la India llegó a cientos de millones "
                "de compradores potenciales, ganó confianza con productos auténticos, entregas fiables y Prime, lanzado en 2016 a un "
                "precio indio, y aprendió a servir a clientes que pagan en efectivo y hablan muchos idiomas; pero pelea con Flipkart y "
                "Reliance con fuertes descuentos, sus filiales indias han declarado grandes pérdidas y construyó el reparto y los pagos "
                "desde cero. En China nunca pasó de una cuota pequeña frente a Alibaba y JD.com y en 2019 cerró su marketplace "
                "nacional, pero mantuvo lo que sí creaba valor: productos importados vendidos desde el extranjero, vendedores chinos "
                "que abastecen sus tiendas de fuera y su negocio de nube AWS. Las puntuaciones y las cifras por pedido son "
                "ilustrativas."]),
            figs=[
                dict(case=True, t="La ficha: la India se apoya en tres letras fuertes; China, en ninguna",
                     fig=B.ex_adding_score("es"),
                     cap="Puntuación ADDING de 1 a 5 para Amazon India y para Amazon China hasta 2019; la línea discontinua marca una letra fuerte "
                         "(puntuaciones leídas en el caso).",
                     side=["El caso indio se apoya en volumen, confianza y aprendizaje, y es débil en coste, industria y riesgo. China no tiene "
                           "ninguna letra fuerte: cerró su marketplace en 2019."]),
                dict(case=True, t="Aumentar el volumen: a −10 ₹ por pedido, más pedidos solo suman pérdidas",
                     fig=B.ex_adding_order("es"),
                     cap="Ingreso y coste de un pedido en un marketplace indio, hoy y con una cesta mayor, prepagada y en rutas más densas "
                         "(rupias ilustrativas).",
                     side=["Con 105 ₹ frente a 115 ₹ cada pedido pierde 10 ₹. Una cesta prepagada de 700 ₹ en rutas más densas "
                           "gana +40 ₹: el valor sale del margen y el volumen lo multiplica."]),
                dict(case=True, t="Valor, no volumen: en China Amazon cerró una actividad y mantuvo tres",
                     fig=B.ex_adding_china("es"),
                     cap="Las cuatro actividades de Amazon en China, la lectura ADDING de cada una y la decisión de 2019.",
                     side=["ADDING se aplica también a cada actividad: el marketplace nacional suspendía la A, la D y la I; el comercio "
                           "transfronterizo y los vendedores chinos seguían sumando."]),
            ],
            trap="Aumentar el volumen no es añadir valor: crecer con margen negativo lo destruye. Y normalizar el riesgo rara vez es cierto en un "
                 "mercado emergente, que añade riesgo al grupo en lugar de repartirlo.",
            sm=["A volumen, D coste, D disposición a pagar, I industria, N riesgo, G conocimiento; valor = volumen × (DAP − coste), ± riesgo, "
                "+ conocimiento.",
                "Puntuar cada letra con evidencia; Amazon India se apoya en la A, la D (confianza) y la G."],
            rule="Puntuar cada letra con evidencia; el valor necesita margen, no solo volumen.",
        )],
    ),
    dict(
        title="¿Regional o global? RATs, CATs y quedarse cerca",
        lead="La distancia sigue importando: la mayoría de las empresas gana región a región, y solo las capacidades que viajan "
             "justifican ir lejos.",
        mini=mini_regional(),
        gl="Primero lo regional; llevar fuera lo relevante, apropiable y transferible; comprar lo complementario.",
        steps=[dict(
            id="u9-regional",
            title="Regional frente a global, y si las capacidades viajan",
            kp="Hacerse global deprisa rara vez es sensato: la distancia sigue importando y los <b>bloques comerciales</b> rebajan aranceles y "
               "armonizan normas dentro de una región, así que la mayoría de las grandes empresas hace la mayor parte de sus ventas en su "
               "<b>región de origen</b>. Antes de ir lejos, la empresa pone a prueba lo que lleva fuera (¿son sus capacidades <b>Relevantes, "
               "Apropiables y Transferibles</b>, RATs, en el nuevo mercado?) y lo que obtiene allí mediante un socio o una adquisición (¿es "
               "<b>Complementario, Apropiable y Transferible</b>, CATs?).",
            fig=B.fig_regional_frame("es"),
            ft="El marco: primero la región, después RATs y CATs",
            side=["Los círculos muestran dónde suelen estar las ventas; las dos pruebas deciden si una capacidad justifica ir más lejos, y las "
                  "etiquetas rojas, qué hacer si falla una."],
            cap="Regional frente a global, con la prueba RATs para lo que la empresa lleva fuera y la prueba CATs para lo que obtiene allí, "
                "dibujado sin empresa.",
            pts=[
                ("Lo regional antes que lo global", "Los países de una misma región comparten más idioma, cultura, sistema jurídico, infraestructuras y renta, así que "
                                                    "están más cerca en todas las distancias CAGE y es más barato servirlos. La mayoría de las grandes empresas vende sobre "
                                                    "todo en su región de origen; las verdaderamente globales son una pequeña minoría. Empezar por la región permite "
                                                    "aprender con poca distancia."),
                ("Bloques comerciales", "Las zonas de libre comercio y las uniones aduaneras, como la Unión Europea, el T-MEC entre EE. UU., México y Canadá, "
                                        "Mercosur o la ASEAN, eliminan aranceles y armonizan estándares, lo que acorta la distancia administrativa dentro del "
                                        "bloque y la alarga frente a los de fuera. Una planta o un centro dentro de un bloque puede servir a toda la región."),
                ("RATs: lo que la empresa lleva fuera", "Una capacidad que gana en casa solo crea valor fuera si supera tres pruebas. Relevante: los clientes locales valoran "
                                                        "lo que aporta. Apropiable: es la empresa, y no un socio o un imitador, la que captura el beneficio. Transferible: se "
                                                        "puede trasladar sin perder valor, algo fácil con el software y las marcas y difícil con el saber hacer que está en las "
                                                        "personas."),
                ("CATs: lo que la empresa obtiene fuera", "Cuando la capacidad viene de fuera, a través de un socio o una adquisición, las pruebas cambian. Complementaria: cubre "
                                                          "un hueco que la empresa no puede cubrir sola, como clientes, conocimiento local o permisos. Apropiable: la empresa "
                                                          "puede quedarse con el valor, más fácil con la propiedad que con un socio que puede marcharse. Transferible: usable en "
                                                          "otros países del grupo. CATs está detrás de elegir entre alianzas y adquisiciones."),
                ("Cuando una capacidad falla una prueba", "Una prueba fallida es una decisión, no un veredicto. No relevante: adaptar o evitar el mercado. No apropiable: "
                                                          "protegerla con propiedad o con contrato. No transferible: reconstruirla en el país nuevo, presupuestando tiempo y "
                                                          "dinero; una adquisición suele ser el atajo, si los activos comprados superan a su vez la prueba CATs."),
            ],
            how=["Construye el argumento regional con la distancia y los bloques comerciales, aplica RATs a las capacidades que hacen "
                 "ganar en casa y CATs a lo que aportan socios o adquisiciones; termina con lo que hay que adaptar, proteger o "
                 "reconstruir."],
            case=dict(name="Amazon fuera de casa", ctx=[
                "Veinticinco años después de sus primeras tiendas fuera, Amazon sigue haciendo la mayor parte de sus ventas en casa: en "
                "2023 su segmento Norteamérica aportó en torno al 61% de las ventas netas, el segmento Internacional en torno al 23% y "
                "AWS en torno al 16%. Primero llegaron los mercados ricos con pago con tarjeta (Reino Unido y Alemania en 1998, Francia "
                "y Japón en 2000, Italia y España en 2010–11); los mercados emergentes, lejanos en todas las distancias, llegaron por "
                "otras vías: China en 2004 por adquisición, la India en 2013, el Golfo en 2017 con Souq.com, y después Arabia Saudí y "
                "Egipto en 2020–21. Su plataforma tecnológica y su promesa de productos auténticos entregados a tiempo viajaron a todas "
                "partes, pero cada país necesitó sus propios almacenes y su red de reparto, y su tienda al estilo de EE. UU. con pago "
                "con tarjeta no encajó en la India ni en China. Los porcentajes por segmento están redondeados."]),
            figs=[
                dict(case=True, t="Lo regional antes que lo global: Norteamérica aún da el 61% de las ventas",
                     fig=B.ex_regional("es"),
                     cap="Las ventas netas de Amazon en 2023 por segmento y los años de sus principales entradas en el exterior.",
                     side=["Los mercados ricos fueron primero; los emergentes, lejanos en todo, llegaron después y a menudo comprando. Tras 25 años "
                           "fuera, Norteamérica sigue dominando."]),
                dict(case=True, t="RATs: la plataforma viaja; el reparto se reconstruye y la tienda se adapta",
                     fig=B.ex_rats("es"),
                     cap="La prueba RATs para cuatro capacidades de Amazon, con la acción que pide cada resultado.",
                     side=["La plataforma supera las tres pruebas; la logística falla «transferible» y se reconstruye país a país; la tienda de "
                           "EE. UU. falla «relevante» y hubo que adaptarla."]),
                dict(case=True, t="CATs: Souq.com superó las tres; empresa mixta y Tmall fallaron «apropiable»",
                     fig=B.ex_cats("es"),
                     cap="La prueba CATs para tres cosas que Amazon obtuvo fuera, con el resultado de cada una.",
                     side=["La propiedad hizo de Amazon los clientes y vendedores de Souq; en la empresa mixta y en Tmall el socio retuvo el "
                           "control o los clientes, y el valor no se pudo retener."]),
            ],
            trap="No hay que aplicar las pruebas a todas las capacidades, solo a las pocas que explican la ventaja en casa. Y una capacidad que "
                 "falla «transferible» no es inútil fuera: hay que reconstruirla en el país, y el plan debe presupuestarlo.",
            sm=["Primero la región: la distancia y los bloques comerciales abaratan servir la región de origen; las empresas de verdad globales "
                "son pocas.",
                "RATs para lo que la empresa lleva fuera, CATs para lo que obtiene allí; adaptar, proteger o reconstruir lo que falla."],
            rule="Llevar fuera solo lo que supera RATs; presupuestar la reconstrucción de lo que no.",
        )],
    ),
]

EXS = [
    ("Cantábrica Conservas (ficticia) vende conservas de pescado en México por 180 M MXN al año, a 21 pesos por euro; todos sus costes "
     "son en euros (7,2 M€). ¿Qué pasa con su beneficio si el euro sube a 24 pesos y cómo podría protegerse?",
     "<p>Hoy: 180 / 21 = 8,57 M€ de ventas; beneficio = 8,57 − 7,2 = <b>1,37 M€</b>.</p><p>A 24 pesos: 180 / 24 = 7,50 M€; beneficio = "
     "7,50 − 7,2 = <b>0,30 M€</b>, una caída del 78% con los mismos clientes y volúmenes.</p><p>Protección: seguros de cambio (contratos a "
     "plazo) para los próximos 12 meses; una cobertura natural, llevando parte de los costes a pesos (envases locales, un distribuidor local "
     "pagado en pesos); precios revisados en pesos cuando se mueve la divisa.</p>"),
    ("Lumen Óptica (ficticia) fabrica una carcasa de lente por 40 € en España. Un proveedor asiático la ofrece a 26 €, la mitad mano de "
     "obra. El flete y los aranceles añaden 4 €, el inventario extra por un plazo 8 semanas más largo 1,20 €, las auditorías de calidad y la "
     "protección de la PI 1,50 € y la coordinación 1,00 €. Los salarios locales suben un 12% al año. ¿Compensa deslocalizar a tres años?",
     "<p>Año 1: 26 + 4 + 1,20 + 1,50 + 1,00 = <b>33,70 €</b>, un ahorro de 6,30 € (16%), no el 35% que sugiere la oferta (14 / 40).</p>"
     "<p>Año 3: mano de obra 13 × 1,12² = 16,31 €, así que la oferta pasa a 29,31 € y el total a <b>37,01 €</b>: el ahorro cae a 2,99 € (7%).</p>"
     "<p>Conclusión: un ahorro escaso y menguante que añade una respuesta más lenta y riesgo para la PI. Mirar antes la producción cercana "
     "o la automatización en España.</p>"),
    ("Hidrovalle (ficticia) fabrica bombas de agua industriales (70% de las ventas: productos estándar, rivales alemanes y chinos, "
     "compradores que comparan por precio) y una gama de jardín para consumidores (30%: gustos, enchufes y canales minoristas distintos en "
     "cada país). ¿Qué estrategia internacional encaja en cada negocio?",
     "<p><b>Bombas industriales</b>: presión por costes alta, adaptación local baja → <b>estandarización global</b>: una gama, dos plantas "
     "dimensionadas para la escala, compras globales, decisiones centrales.</p><p><b>Gama de jardín</b>: adaptación alta, presión por costes "
     "media → <b>multidoméstica</b>, o transnacional si se pueden compartir motores y electrónica: módulos comunes de la planta central y "
     "diseño, envase y canales locales.</p><p>La estrategia se elige por negocio, no para todo el grupo: las dos pueden convivir.</p>"),
    ("Alba Moda (ficticia) quiere entrar en Colombia, con unas ventas esperadas de 10 M€ el tercer año y un margen operativo del 12% en "
     "tiendas propias. Opciones: (a) franquicia, con un canon del 6% sobre ventas y sin inversión; (b) una empresa mixta al 50% con un "
     "minorista local, 3 M€ de inversión por su mitad; (c) una filial propia, 8 M€. Compara el beneficio anual del tercer año y el plazo de "
     "recuperación.",
     "<p>(a) Franquicia: 6% × 10 M€ = <b>0,6 M€</b> al año sin capital en riesgo.</p><p>(b) Empresa mixta: 50% × 12% × 10 M€ = "
     "<b>0,6 M€</b>; plazo de recuperación 3 / 0,6 = 5 años.</p><p>(c) Filial propia: 12% × 10 M€ = <b>1,2 M€</b>; plazo de recuperación "
     "8 / 1,2 = 6,7 años.</p><p>La franquicia gana lo mismo que la empresa mixta sin poner capital, pero cede el control de la marca y de "
     "la experiencia en tienda; la filial duplica el beneficio con el mayor riesgo. Para una marca de moda encaja una ruta por etapas: "
     "empresa mixta o franquicia para aprender el mercado, con una opción de compra del control el cuarto o el quinto año.</p>"),
    ("Un supermercado online español (ficticio) duda entre Portugal y México. Usa CAGE para compararlos en este negocio.",
     "<p><b>Cultural</b>: México, más cerca en idioma; Portugal, cerca en hábitos; más o menos empate. <b>Administrativa</b>: Portugal "
     "comparte el mercado único de la UE y el euro; México tiene sus propias normas y su moneda. <b>Geográfica</b>: Lisboa está a unos "
     "500 km de Madrid frente a unos 9.000 km de Ciudad de México, algo decisivo para productos perecederos y para gestionar una red de "
     "reparto. <b>Económica</b>: rentas e infraestructuras parecidas con Portugal; diferencias mayores con México.</p><p>Para un "
     "supermercado online dominan la distancia geográfica y la administrativa: <b>primero Portugal</b>, aunque México sea un mercado mayor.</p>"),
    ("Respuesta única (pregunta del curso): una empresa nacional que sale al exterior por primera vez normalmente (a) crea una filial en el "
     "extranjero para mantener sus estándares de casa; (b) empieza con licencias o franquicias; (c) empieza con una exportación controlada y "
     "de bajo riesgo; (d) forma una empresa mixta con un productor extranjero conocido.",
     "<p><b>(c)</b>. La exportación requiere poca inversión, mantiene la producción y el control en casa y enseña a la empresa cómo es el "
     "mercado antes de comprometer más. Las filiales y las empresas mixtas llegan después, a medida que crecen el conocimiento y el volumen; "
     "las licencias ceden desde el principio el control de la tecnología.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u9-motives': 'Una empresa sale al exterior para crecer y repartir costes fijos, optimizar dónde hace cada actividad, repartir el riesgo y aprender. Enfrente están los riesgos político, económico, de divisa y de gestión; el ahorro de la deslocalización debe descontar los costes ocultos.',
    'u9-matrix': 'En el exterior la empresa sufre presión para reducir costes y presión para adaptarse localmente. Al cruzarlas salen cuatro estrategias: internacional (ambas bajas), estandarización global, multidoméstica y transnacional (ambas altas).',
    'u9-entry': 'Un modo de entrada es cómo sirve la empresa un mercado extranjero. De menor a mayor propiedad, control, inversión y riesgo: exportación, acuerdos contractuales (licencia, franquicia), alianzas y empresas conjuntas, y filiales propias (nuevas o adquiridas).',
    'u9-cage': 'CAGE mide la distancia entre el país de origen y el de destino en cuatro dimensiones: cultural, administrativa, geográfica y económica. Un mercado grande y lejano en la dimensión que importa puede valer menos que uno pequeño y cercano.',
    'u9-adding': 'ADDING comprueba si salir al exterior crea valor, no solo ventas: valor = volumen × (disposición a pagar − coste), ajustado por riesgo y aprendizaje. Cada letra mueve un término; volumen con margen negativo destruye valor.',
    'u9-regional': 'La distancia sigue importando y los bloques comerciales favorecen la región, por lo que la mayoría de las grandes empresas vende sobre todo en su casa. Antes de ir lejos se prueba lo que se lleva (RATs: relevante, apropiable, transferible) y lo que se obtiene allí (CATs: complementario, apropiable, transferible).',
}
