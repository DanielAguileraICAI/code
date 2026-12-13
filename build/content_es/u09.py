"""Unidad 9: salir al exterior, estrategia internacional (módulo 9: Amazon en los mercados emergentes, el caso que recorre la unidad)."""
from svg import Svg, TONES, text_width
import bilingual.u09 as B

N = 9
TITLE = "Salir al exterior: estrategia internacional"
SHORT = "Estrategia internacional"

INTRO = [
    "El módulo 9 del curso (caso: Amazon en los mercados emergentes) y el caso de clase Termoibérica tratan la misma decisión: por qué "
    "salir al exterior, adónde, con qué estrategia internacional y cómo entrar. En el examen suele llevar las preguntas de más peso: "
    "explicar la matriz de internacionalización y situar a la empresa, comparar modos de entrada, juzgar si un país merece la pena.",
    "Las herramientas encajan en secuencia. Los motivos y los riesgos dicen por qué (9.1); la matriz de presión por reducir costes frente "
    "a adaptación local dice qué estrategia (9.2); los modos de entrada dicen cómo (9.3); CAGE mide lo lejos que está de verdad cada país "
    "(9.4); ADDING comprueba si salir fuera crea valor (9.5); la visión regional y los tests RATs y CATs dicen si las capacidades viajan (9.6).",
    "El marco de entrada en mercados añade las cifras: tamaño y crecimiento del mercado, competidores y su reacción, barreras y riesgo país, "
    "recursos de la empresa y la economía de la decisión (inversión inicial, plazo de recuperación, cuota esperada), y termina en la forma "
    "de salir al mercado: crecimiento orgánico, alianza o empresa mixta, adquisición, o licencia y franquicia. Amazon en los mercados "
    "emergentes, sobre todo su entrada en China y la India, es el caso que recorre todos los capítulos; el caso de clase Termoibérica "
    "aplica las mismas herramientas a México, Chile y Marruecos.",
]

KEYWORDS = [
    ("Multinacional", "empresa que opera en dos o más países y los gestiona para maximizar el beneficio del grupo en su conjunto."),
    ("Presión por reducir costes", "la fuerza con que la competencia en precio empuja hacia productos estándar, escala y localizaciones baratas; el eje vertical de la matriz."),
    ("Presión por adaptación local", "cuánto exigen clientes, normas, canales y gobiernos una oferta distinta en cada país; el eje horizontal."),
    ("Industria global / multidoméstica", "global cuando la posición de una empresa en un país depende de su posición en otros; multidoméstica cuando cada país compite por separado."),
    ("Modo de entrada", "cómo entra la empresa en un país: exportación, licencia o franquicia, alianza o empresa mixta, filial 100%."),
    ("Deslocalización y externalización (offshoring y outsourcing)", "llevar una actividad a otro país, y contratarla con otra empresa; las dos pueden combinarse."),
    ("CAGE", "distancia cultural, administrativa, geográfica y económica entre dos países."),
    ("ADDING", "seis formas en que salir al exterior puede crear valor: aumentar el volumen, disminuir costes, diferenciar, mejorar el atractivo de la industria, normalizar el riesgo, generar conocimiento."),
]

SM_BIG = dict(
    title="La pregunta internacional en cinco pasos",
    sm=[
        "<b>Por qué</b>: motivos con una cifra (cuota nacional, diferencia de precio, concentración) y los riesgos de cada país con su solución (9.1.1); ADDING comprueba el valor (9.5.1).",
        "<b>Adónde</b>: tamaño y crecimiento del mercado, descontados por la distancia CAGE (9.4.1); región a región antes de ir a lo global (9.6.1).",
        "<b>Qué estrategia</b>: situar la industria y cada país en presión por costes × adaptación local; nombrar la estrategia, qué estandarizar y qué adaptar (9.2.1).",
        "<b>Cómo entrar</b>: exportación, licencia o franquicia, empresa mixta o filial propia, comparadas en control, compromiso, velocidad y riesgo, más el plazo de recuperación (9.3.1).",
        "<b>Con qué</b>: ¿son las capacidades relevantes, apropiables y transferibles (RATs)? ¿Qué aportan los socios y las adquisiciones (CATs)? (9.6.1)",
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
                ("Motivos: por qué salir fuera", "El crecimiento manda cuando el mercado nacional está saturado: una empresa con mucha cuota en "
                 "casa solo crece quitando clientes a sus rivales, mientras que un país nuevo añade clientes. Salir fuera también reparte los "
                 "costes fijos (investigación, una plataforma, una marca) entre más unidades y baja el coste medio; es la lógica de volumen y coste "
                 "que ADDING pone a prueba después (9.5.1). Repartir el riesgo significa depender menos de una sola economía, una sola moneda y un "
                 "solo regulador. Aprender es el motivo más sutil: la innovación inversa diseña productos más sencillos y baratos para los "
                 "mercados emergentes y luego los vende en casa. Un motivo solo convence con una cifra: el tamaño del mercado, la cuota en casa, "
                 "la diferencia de coste."),
                ("Dónde y cuándo", "Las economías de localización nacen de situar cada actividad donde mejor funciona: la investigación donde "
                 "está el talento, la producción donde es barata o cerca del cliente, el servicio junto al comprador. La respuesta puede cambiar "
                 "de una actividad a otra, y esa es la raíz de la estrategia transnacional (9.2.1). El momento también cuenta: entrar antes que un "
                 "rival permite asegurarse clientes, proveedores y los mejores socios, y las empresas siguen a menudo a sus clientes de casa. "
                 "Entrar pronto tiene un precio, porque el primero paga por crear el mercado y por aprender unas reglas que los siguientes "
                 "encuentran ya escritas."),
                ("Riesgo político y económico", "El riesgo político va de los disturbios y los cambios arbitrarios de normas a la expropiación de "
                 "activos; es mayor donde las instituciones son débiles y los gobiernos pueden reescribir las reglas para las empresas extranjeras "
                 "cuando ya han invertido. Se gestiona diversificando entre países, construyendo coaliciones con los grupos de interés locales y "
                 "tomando socios locales, y se mide con calificaciones de riesgo país e índices de corrupción. El riesgo económico amenaza los "
                 "activos de la empresa dentro del mercado, sobre todo por la piratería y las falsificaciones donde la propiedad intelectual se "
                 "protege mal; se reduce protegiendo esa propiedad y controlando el canal. Ambos crecen con el capital comprometido en el país, "
                 "y por eso pesan en el modo de entrada (9.3.1)."),
                ("Riesgo de divisa", "Las ventas cobradas en moneda local valen menos en casa cuando esa moneda cae: valor en casa = ventas "
                 "locales ÷ tipo de cambio, de modo que si el tipo sube un 20% (más unidades locales por dólar o por euro), las mismas ventas "
                 "valen un sexto menos en casa sin perder un solo cliente. El daño depende de dónde estén los costes. Si están en la misma moneda "
                 "que las ventas, el margen local no cambia y solo encoge su valor convertido, una cobertura natural; si están fijados en la "
                 "moneda de casa, una caída puede convertir un beneficio en pérdidas. Los contratos a plazo y las opciones cubren los próximos "
                 "meses, pero solo casar costes e ingresos protege una posición a largo plazo."),
                ("Riesgo de gestión", "El riesgo de gestión nace de la distancia entre la sede y el país: idioma, cultura, rentas, canales de "
                 "distribución y formas de hacer negocios que los directivos de casa no conocen. Se nota cuando las decisiones tomadas en la sede "
                 "no encajan en el mercado, como una tienda, un precio o una forma de pago copiados de casa. Se gestiona dando a los directivos "
                 "locales poder real de decisión, contratando a gente que conoce el mercado y aprendiendo antes de comprometerse; CAGE (9.4.1) es "
                 "la herramienta que mide esa distancia para cada par de países."),
                ("La deslocalización y sus costes ocultos", "Deslocalizar (offshoring) es llevar una actividad a otro país; externalizar "
                 "(outsourcing) es encargarla a otra empresa, y las dos cosas pueden combinarse. El ahorro visible es la diferencia entre la oferta "
                 "exterior y el coste en casa, pero el coste real suma transporte y aranceles, coordinación y viajes, respuestas más lentas entre "
                 "husos horarios, rotación y formación del personal, la protección de la propiedad intelectual y la subida de salarios en el país "
                 "barato. Esos costes ocultos pueden reducir el ahorro a la mitad y crecen con la complejidad de la actividad, así que la decisión "
                 "compara costes reales a varios años, no ofertas."),
            ],
            how=["En un caso, dar a cada motivo su cifra y a cada riesgo su solución, país por país; después convertir la exposición a la divisa "
                 "y cualquier deslocalización en los dos cálculos del marco. Si se alega el reparto del riesgo como motivo, comprobar que el país "
                 "nuevo no añade más riesgo del que reparte (9.5.1)."],
            case=dict(name="Amazon en la India", ctx=[
                "Amazon lanzó Amazon.in en 2013, quince años después de sus primeras tiendas fuera, como un marketplace de vendedores indios, y "
                "Jeff Bezos comprometió 2.000 M$ en 2014 y 3.000 M$ más en 2016 para construirlo. La India ofrecía unos 1.400 millones de "
                "habitantes, cientos de millones de nuevos internautas y un comercio minorista casi todo físico, mientras que la compra del 77% de "
                "Flipkart, el líder local, por Walmart por 16.000 M$ en 2018 mostró que un rival con mucho dinero corría hacia el mismo "
                "mercado. Los riesgos llegaron pronto: en febrero de 2019 nuevas normas de inversión extranjera prohibieron a los marketplaces "
                "vender productos de vendedores en los que tuvieran participación, y la rupia pasó de unas 61 a unas 84 por dólar entre 2014 y "
                "2024. Amazon tiene además en la India algunos de sus mayores centros de ingeniería. Las ventas de la diapositiva de divisa y el "
                "índice de la de deslocalización son ilustrativos, elegidos para que se vea cada punto de la teoría."]),
            figs=[
                dict(case=True, t="Motivos con una cifra: el crecimiento y el reloj de un rival hicieron de la India una apuesta de 5.000 M$",
                     fig=B.ex_motives("es"),
                     cap="Cada motivo de la entrada de Amazon en la India, con la evidencia y la cifra que lo respaldan.",
                     side=["Crecimiento, costes fijos compartidos y la compra de Flipkart por Walmart sostienen el caso; falta repartir el riesgo: "
                           "la India añade riesgo (9.5.1)."]),
                dict(case=True, t="Riesgos con su solución: las normas indias de 2019, las falsificaciones, la caída de la rupia y las "
                                  "decisiones tomadas en Seattle",
                     fig=B.ex_risks("es"),
                     cap="Las cuatro familias de riesgo tal como aparecieron en la India y en China, cada una con la respuesta de Amazon.",
                     side=["Las normas de 2019 son el riesgo político en su forma típica: el mercado sigue abierto, pero las reglas para las "
                           "empresas extranjeras cambian después de invertir."]),
                dict(case=True, t="Riesgo de divisa: una rupia más débil recortó un 27% el valor en dólares de las mismas ventas indias",
                     fig=B.ex_currency("es"),
                     cap="Las mismas ventas anuales en rupias pasadas a dólares en 2014 y en 2024, con costes en rupias y con costes fijados en "
                         "dólares (ventas ilustrativas).",
                     side=["100.000 / 61 = 1.640 M$ y 100.000 / 84 = 1.190 M$: un 27% menos sin perder clientes. Con costes en rupias "
                           "queda beneficio; con costes en dólares, pérdidas."]),
                dict(case=True, t="Deslocalización: una diferencia salarial del 60% en ingeniería en la India se queda en un ahorro del 30% "
                                  "con los costes ocultos",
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
                ("Dos presiones que se leen en el mercado", "La presión por reducir costes es alta cuando el producto se acerca a una commodity, "
                 "los rivales tienen plantas de bajo coste, los compradores comparan precios y los aranceles o el transporte pesan en el precio. "
                 "La presión por adaptación local es alta cuando difieren gustos y necesidades, cuando difieren normas técnicas, infraestructuras "
                 "y canales y cuando los gobiernos exigen contenido local. Las dos son hechos del mercado, leídos en la evidencia del caso, no "
                 "decisiones de la empresa: la estrategia es la decisión. Las presiones pueden cambiar de un país a otro, así que la misma empresa "
                 "puede estar en un cuadrante distinto en cada mercado."),
                ("Industria global o multidoméstica", "La industria fija el punto de partida. En una industria global la posición de una empresa "
                 "en un país depende de su posición en otros: unos pocos rivales grandes compiten en todas partes con productos parecidos en "
                 "mercados abiertos, y la escala decide. En una industria multidoméstica cada país es un campo de batalla aparte, con rivales "
                 "locales y mercados cerrados o distintos. Dos preguntas sitúan una industria: ¿es global la estructura de la oferta (pocos "
                 "jugadores gigantes, grandes economías de escala) y son accesibles los mercados (normas, hábitos y canales parecidos)? Cuando las "
                 "respuestas no coinciden, la industria queda en medio y la respuesta transnacional es la natural."),
                ("Estrategia internacional", "Con las dos presiones bajas, la empresa lleva fuera el producto y el saber hacer de la matriz con "
                 "pocos cambios y dirige los países desde la sede. Es barata de gestionar y mantiene intacta la competencia central, lo que "
                 "funciona mientras el producto sea lo bastante único para que los clientes lo acepten tal cual. Falla por los dos lados cuando "
                 "suben las presiones: ni busca la escala y las localizaciones más baratas de la estrategia global ni se adapta como la "
                 "multidoméstica, y los rivales locales que encajan mejor en el mercado se quedan con los clientes."),
                ("Estandarización global", "Con presión por costes alta y presión por adaptación baja, la empresa vende un producto estándar en "
                 "todo el mundo, lo fabrica en pocas plantas dimensionadas para la escala en las localizaciones más baratas y decide en el centro. "
                 "Gana en coste y en calidad uniforme. Un producto estándar no basta: sin economías de escala y de localización la estrategia es "
                 "internacional, no global. Su debilidad es la situación contraria: donde gustos, normas o canales sí difieren, un único producto "
                 "deja hueco a los rivales que se adaptan, y pocas plantas concentran la exposición a aranceles, transporte y divisa."),
                ("Estrategia multidoméstica", "Con presión por adaptación alta y presión por costes baja, cada país adapta productos, precios y "
                 "canales y decide en gran medida por sí mismo. Encaja en mercados que difieren en gustos y regulación y detecta pronto los nichos "
                 "locales. El coste es la duplicación: cada país repite actividades, la empresa pierde economías de escala y de localización, el "
                 "conocimiento circula mal entre filiales y los países pueden adaptar de más productos que no lo necesitaban. Se rompe cuando sube "
                 "la competencia en precio, y por eso las multidomésticas suelen derivar hacia el modelo transnacional."),
                ("Estrategia transnacional", "Con las dos presiones altas, la empresa decide actividad a actividad: unas se estandarizan y "
                 "centralizan para ganar escala (plataforma, tecnología central, marca), otras se adaptan a cada país (gama, canal, pago, servicio), "
                 "y el conocimiento fluye en los dos sentidos entre la sede y las filiales. Es la estrategia más difícil de coordinar, porque los "
                 "directivos tienen que aceptar una mezcla de decisiones centrales y locales. En un caso no basta con nombrar el cuadrante: la "
                 "respuesta puntúa cuando dice qué actividades se estandarizan, cuáles se adaptan y por qué."),
            ],
            how=["Situar primero la industria (global o multidoméstica), después cada país con evidencia en los dos ejes, y comparar la estrategia "
                 "que la empresa sigue de verdad con la que piden las presiones: la diferencia entre ambas explica los resultados. Terminar con el "
                 "reparto actividad a actividad."],
            case=dict(name="Amazon en China y la India", ctx=[
                "Amazon entró en China en 2004 comprando la librería online Joyo.com y la gestionó casi como su tienda de EE. UU., con las "
                "decisiones clave tomadas en Seattle. Los compradores chinos estaban acostumbrados a Taobao, donde los vendedores publicaban gratis, "
                "los compradores chateaban con ellos antes de comprar y Alipay retenía el pago hasta la entrega; Alibaba y JD.com se quedaron con el "
                "mercado, y en 2019 Amazon cerró su marketplace nacional en China con una cuota estimada inferior al 1%. En la India, donde entró "
                "en 2013, encontró las mismas dos presiones altas, compradores sensibles al precio y fuertes descuentos de Flipkart por un lado, "
                "pago contra reembolso, muchos idiomas y una ley que solo permite a las empresas extranjeras un marketplace por otro, pero mantuvo "
                "la plataforma global adaptando la tienda, y llegó a ser uno de los dos líderes del mercado. Las posiciones en la matriz se leen "
                "en el caso, no se miden."]),
            figs=[
                dict(case=True, t="Las cuatro estrategias: las mismas dos presiones altas en China y en la India, dos respuestas distintas de "
                                  "Amazon",
                     fig=B.ex_matrix("es"),
                     cap="China y la India situadas en la matriz por sus presiones, y el cuadrante desde el que respondió Amazon en cada una.",
                     side=["Ambos países piden una respuesta transnacional: en China Amazon respondió como internacional, con una tienda dirigida "
                           "desde Seattle; en la India, como transnacional."]),
                dict(case=True, t="Industria global o multidoméstica: el comercio online es global en su plataforma y local en su tienda",
                     fig=B.ex_industry("es"),
                     cap="Las dos pruebas que sitúan una industria, aplicadas al comercio online.",
                     side=["Oferta global (pocas plataformas gigantes, escala en software y logística) frente a mercados locales (normas, hábitos, "
                           "reparto): la industria queda en medio."]),
                dict(case=True, t="Transnacional en la práctica: Amazon India estandariza la plataforma y adapta la tienda, actividad a actividad",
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
               "<b>alianzas estratégicas y empresas mixtas</b> (joint ventures) y <b>filiales propias</b> (filial 100%), creadas desde cero "
               "(greenfield) o compradas. El modo se elige país por país, y las empresas suelen subir la escalera a medida que aprenden.",
            fig=B.fig_entry_frame("es"),
            ft="El marco: la escalera de modos de entrada y cómo compararlos",
            side=["Cada peldaño compra control a cambio de compromiso y riesgo; las etiquetas de arriba son los criterios para elegir, y el plazo "
                  "de recuperación pone cifra al compromiso."],
            cap="Los cuatro modos de entrada como una escalera de propiedad y control frente a inversión y riesgo, con los criterios para "
                "compararlos, dibujados sin empresa.",
            pts=[
                ("Una escalera de control y compromiso", "Los cuatro modos intercambian lo mismo: cuanto más posee la empresa, más controla su "
                 "tecnología, su marca y su calidad, y más dinero compromete y puede perder si el país sale mal. Subir también significa aprender "
                 "más sobre el terreno y poder coordinar el país con el resto del grupo, algo que necesitan las estrategias global y transnacional "
                 "(9.2.1). No hay un peldaño mejor en general, sino el mejor para lo que hay que proteger en este país, y una empresa puede estar en "
                 "peldaños distintos en países distintos a la vez."),
                ("Exportación", "Exportar es vender desde casa, directamente o a través de agentes y distribuidores locales. Necesita poca "
                 "inversión, mantiene la producción en casa con sus economías de escala y de experiencia y permite probar un mercado antes de "
                 "comprometerse; para un primer paso fuera es el modo habitual. Sus límites son el transporte y las barreras comerciales, que "
                 "pueden dejar el producto fuera de precio, y la dependencia de agentes que conocen a los clientes mejor que el exportador y pueden "
                 "servir también a sus rivales."),
                ("Licencias y franquicias", "Una licencia permite a una empresa local usar una tecnología o una marca a cambio de un canon; una "
                 "franquicia añade todo el método de negocio y unos estándares estrictos, y es habitual en servicios. Las dos son rápidas y "
                 "baratas, porque el socio invierte y asume la mayor parte del riesgo. El precio es el control: la empresa no puede coordinar el "
                 "país con el resto de su red, renuncia a las economías de escala y de localización y corre el riesgo de formar a un futuro rival; "
                 "por eso las empresas cuya ventaja es una tecnología o un sistema integrado rara vez la licencian."),
                ("Alianzas y empresas mixtas", "En una empresa mixta (joint venture) dos empresas son dueñas juntas de una sociedad nueva; una "
                 "alianza es un acuerdo de cooperación más laxo. El socio aporta conocimiento local, permisos, una red y cobertura política, y "
                 "comparte el coste y el riesgo; en algunos países la ley hace del socio local la única vía de entrada. El control se comparte por "
                 "contrato, así que los estándares no pueden imponerse de forma unilateral, y los objetivos de los socios se separan con el tiempo: "
                 "muchas empresas mixtas terminan con un socio comprando al otro o con una ruptura."),
                ("Filiales propias", "Una filial propia da el control total de la tecnología, la marca y la calidad y permite coordinar el país con "
                 "la red global. Creada desde cero (greenfield), es lenta, pero encaja exactamente con el modelo de la empresa; comprada, es rápida "
                 "y aporta clientes, plantilla y saber hacer, pero con una prima y con una cultura y unos activos que pueden no encajar. Es el modo "
                 "más caro y más arriesgado, porque todo el capital está en juego si el país falla."),
                ("Elegir, con cifras", "La elección sale de unas pocas preguntas: qué hay que proteger (tecnología, marca y calidad piden "
                 "control), con qué rapidez hay que moverse (comprar es la vía más rápida), cuánto conocimiento local falta (lo aporta un socio o "
                 "una adquisición), qué permite la ley y qué hacen los aranceles a la exportación. La distancia CAGE (9.4.1) alimenta la respuesta, "
                 "porque un país lejano aumenta el valor del conocimiento local. Después hay que poner cifras al compromiso: inversión inicial, "
                 "plazo de recuperación (payback) y el margen necesario para alcanzarlo."),
            ],
            how=["Para cada país, nombrar el modo, justificarlo con control, compromiso, rapidez, conocimiento local y riesgo, y comprobar qué "
                 "permiten la ley y los aranceles. Después añadir el plazo de recuperación de la inversión y decir si la culpa de unos malos "
                 "resultados es del modo o de la estrategia."],
            case=dict(name="Amazon en los mercados emergentes", ctx=[
                "Amazon ha usado todos los peldaños de la escalera. En China compró la librería online Joyo.com en 2004, abrió una tienda en Tmall, "
                "de Alibaba, en 2015 y, tras cerrar su marketplace nacional en 2019, siguió vendiendo productos importados a compradores chinos "
                "desde el extranjero. En la India, donde las empresas extranjeras de comercio online solo pueden operar un marketplace y no vender "
                "stock propio, creó Amazon.in desde cero en 2013 y formó una empresa mixta con Catamaran Ventures, dueña de Cloudtail, durante años "
                "su mayor vendedor, hasta que los cambios de normas llevaron a su fin en 2022. En el Golfo compró Souq.com en 2017, la relanzó como "
                "Amazon.ae en 2019 y la usó para entrar en Arabia Saudí y Egipto. Las valoraciones y las cifras de recuperación de las "
                "diapositivas son ilustrativas."]),
            figs=[
                dict(case=True, t="La escalera aplicada: Amazon ha usado todos los peldaños, de las ventas transfronterizas a la compra de Souq.com",
                     fig=B.ex_entry_ladder("es"),
                     cap="Los movimientos de Amazon en China, la India y el Golfo situados en la escalera de modos de entrada.",
                     side=["El peldaño cambia con el país: comprar donde importaban la rapidez y el saber local; una empresa mixta y una tienda "
                           "creada desde cero donde la ley india ponía límites."]),
                dict(case=True, t="Elegir el modo: la ley india marcó la entrada de Amazon; la rapidez y el saber local la llevaron a comprar en "
                                  "China y el Golfo",
                     fig=B.ex_entry_compare("es"),
                     cap="Las tres entradas principales de Amazon valoradas en los cinco criterios, con un veredicto (valoraciones leídas en el caso).",
                     side=["China muestra que el modo no es la estrategia: comprar Joyo.com dio rapidez y saber local, pero gestionarla como la "
                           "tienda de EE. UU. desperdició ambos (9.2.1)."]),
                dict(case=True, t="Inversión y recuperación: los 5.000 M$ de la India piden unos 10.000 M$ de ventas al año con un "
                                  "margen del 5% para recuperarse en diez años",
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
                ("La distancia es de un par", "CAGE no puntúa lo atractivo que es un país; mide lo lejos que está de un país de origen concreto, "
                 "así que el mismo mercado está cerca para una empresa y lejos para otra. La distancia tiene un coste: reduce el comercio y la "
                 "inversión entre países y encarece servirlos, de modo que el tamaño del mercado debe descontarse por la distancia antes de "
                 "comparar países. La puntuación es siempre para un par y siempre con evidencia: origen → destino, una fila por dimensión."),
                ("Distancia cultural", "La distancia cultural crece con idiomas, religiones, etnias y normas sociales distintos, y con la falta de "
                 "redes y de confianza entre los dos países. Perjudica a los productos con mucho contenido lingüístico (medios, interfaces de "
                 "software), a los ligados a la identidad nacional (alimentación, bebidas) y a cualquier compra que dependa de la confianza, como "
                 "pagar por adelantado a un vendedor lejano. Se reduce traduciendo y localizando, contratando directivos locales y construyendo "
                 "confianza paso a paso."),
                ("Distancia administrativa", "La distancia administrativa nace de no compartir bloque comercial, moneda, sistema jurídico ni lazos "
                 "políticos, y de instituciones hostiles o débiles. Perjudica sobre todo donde los gobiernos ven una industria como estratégica y "
                 "la protegen: energía, telecomunicaciones, finanzas, datos y plataformas. Es la distancia que menos controla la empresa, porque "
                 "las reglas pueden cambiar después de invertir, y eso la une al riesgo político (9.1.1) y a la elección del modo de entrada (9.3.1)."),
                ("Distancia geográfica", "La distancia geográfica es más que kilómetros: cuentan las fronteras, la calidad del transporte y las "
                 "comunicaciones, el tamaño del país y sus husos horarios. Perjudica a los bienes de poco valor por kilo, a los frágiles o "
                 "perecederos y a los servicios que se prestan in situ, y encarece la supervisión de las operaciones. Se supera produciendo o "
                 "almacenando en el país, construyendo redes logísticas y dirigiendo las operaciones desde dentro de la región."),
                ("Distancia económica", "La distancia económica refleja diferencias de renta por habitante, de coste y calidad de los recursos y de "
                 "infraestructuras. Perjudica a los productos cuya demanda depende de la renta y a los modelos de negocio pensados para clientes "
                 "ricos, que compran cestas mayores y pagan con tarjeta. Es la única distancia que también puede atraer: el arbitraje de costes, la "
                 "búsqueda de mano de obra y recursos más baratos, busca a propósito la distancia económica, que es la lógica de la "
                 "deslocalización (9.1.1)."),
                ("Qué distancia pesa", "Las cuatro distancias no pesan lo mismo en todas las industrias, así que el análisis termina nombrando la "
                 "una o las dos que importan para este negocio y cómo las superará la estrategia. Una empresa puede acortar una distancia (adaptar "
                 "el producto, tomar un socio, construir logística local) o elegir países donde sea pequeña, que es la lógica regional de 9.6.1. "
                 "Una cifra sostiene el argumento: los días de entrega de más, los meses de licencias, la parte de la renta que se lleva una compra."),
            ],
            how=["Puntuar el par en las cuatro filas con evidencia, decir qué distancias pesan en esta industria y poner cifra al menos a una; "
                 "después, decir qué cambia la empresa para acortar cada distancia, o por qué debería elegir un país más cercano."],
            case=dict(name="Amazon en la India y China", ctx=[
                "Vistas desde Seattle, la India y China están lejos en casi todas las distancias. La India tiene 22 lenguas oficiales y muchos "
                "compradores online primerizos que desconfían de pagar por adelantado; sus normas solo permiten a las empresas extranjeras de "
                "comercio online operar un marketplace y se endurecieron en 2019; es un país enorme, con carreteras y direcciones desiguales; y su "
                "renta por habitante es de una treintava parte de la de EE. UU., con pocas tarjetas de crédito. La distancia de China era sobre "
                "todo cultural y administrativa: compradores acostumbrados a chatear con los vendedores y a comprar como entretenimiento, normas de "
                "internet propias y fuertes campeones locales. Amazon respondió a las distancias de la India una a una, con idiomas indios, pago "
                "contra reembolso, su propia red de reparto y tiendas de barrio como puntos de recogida, mientras que en China gestionó una tienda "
                "pensada para compradores estadounidenses. Las rentas están redondeadas; las puntuaciones se leen en el caso."]),
            figs=[
                dict(case=True, t="Puntuar los pares: desde EE. UU., la India está lejos en tres distancias y China en cultura y normas",
                     fig=B.ex_cage_grid("es"),
                     cap="Puntuación CAGE de EE. UU. a la India y a China, con la evidencia de cada casilla (puntuaciones leídas en el caso).",
                     side=["En el comercio online pesan más las normas (A) y los hábitos de compra (C); la distancia económica (E) decide después "
                           "el precio, la cesta y la forma de pago."]),
                dict(case=True, t="La distancia económica en una cifra: una compra de 20 $ pesa unas 33 veces más en la renta de un comprador indio",
                     fig=B.ex_cage_econ("es"),
                     cap="Renta por habitante en 2023 y la parte de la renta de un día que se lleva la misma compra de 20 $ (cifras redondeadas).",
                     side=["82.000 / 365 = 225 $ al día en EE. UU. frente a 6,85 $ en la India: 20 / 225 = 0,09 días y 20 / 6,85 = 2,9 días, "
                           "unas 33 veces más."]),
                dict(case=True, t="Superar cada distancia: lo que cambió Amazon en la India, dimensión a dimensión", fig=B.ex_cage_fix("es"),
                     cap="Para cada distancia CAGE en la India, la brecha y el cambio que hizo Amazon para acortarla.",
                     side=["Cada cambio acorta una distancia: idiomas para la C, un marketplace que cumple la ley para la A, su red de reparto "
                           "para la G, pago contra reembolso y UPI para la E."]),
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
                ("Valor, no volumen", "Salir fuera siempre añade ventas; la pregunta es si añade valor. La ecuación lo deja claro: el volumen "
                 "multiplica el margen, así que más unidades con margen negativo multiplican una pérdida. El riesgo y el conocimiento quedan fuera "
                 "del paréntesis porque cambian el valor de los beneficios futuros, no el de los de hoy. Una ficha creíble puntúa cada letra con "
                 "evidencia, encuentra dos o tres fuertes y dice cuáles son débiles; una ficha con las seis letras altas es señal de que el "
                 "análisis no se ha hecho."),
                ("Aumentar el volumen", "Más países significan más unidades sobre las que el modelo de negocio gana su margen. La prueba es que "
                 "cada unidad extra deje un margen positivo: el volumen es valor solo cuando el precio supera el coste de servir a los nuevos "
                 "clientes, incluido el de llegar a ellos en un mercado lejano (9.4.1). Crecer deprisa en un mercado donde la empresa pierde dinero "
                 "en cada pedido suma volumen y resta valor, así que esta letra se lee siempre junto con las demás."),
                ("Disminuir costes", "El volumen baja los costes cuando los costes fijos (desarrollo, tecnología, compras, marca) se reparten entre "
                 "más países, y cuando las actividades se llevan a localizaciones más baratas (9.1.1). La prueba es un coste por unidad más bajo. "
                 "Falla cuando cada país nuevo necesita sus propios activos, como una red local, productos adaptados o equipos separados, de modo "
                 "que cada mercado carga con sus propios costes fijos y la economía de escala nunca llega."),
                ("Diferenciar", "Salir fuera puede subir la disposición a pagar cuando la marca, la calidad o la confianza de la empresa valen más "
                 "donde la oferta local es más débil, o cuando la adaptación local hace que el producto encaje mejor. La prueba es un sobreprecio o "
                 "una ganancia de cuota que los rivales no pueden igualar. Falla cuando la singularidad de la empresa no es relevante para los "
                 "compradores locales, que es la prueba RATs de 9.6.1."),
                ("Mejorar la industria y normalizar el riesgo", "Mejorar el atractivo de la industria significa más poder de negociación frente a "
                 "proveedores o compradores y menos rivalidad, por ejemplo cuando unos pocos jugadores globales se encuentran en muchos mercados y "
                 "evitan las guerras de precios; es débil cuando el movimiento solo añade un rival más a un mercado saturado. Normalizar el riesgo "
                 "significa beneficios más estables entre países cuyas economías y monedas no se mueven a la vez; es la letra que más se alega y "
                 "menos se cumple, porque un mercado emergente suele añadir riesgo al grupo."),
                ("Generar conocimiento", "Operar fuera enseña a la empresa cosas que puede usar en otros sitios: productos nuevos, procesos más "
                 "baratos, formas de servir a clientes de renta baja. La prueba es la evidencia de que lo aprendido se usa en otros países, no solo "
                 "que se adquiere; es la letra detrás de la innovación inversa (9.1.1) y de la estrategia transnacional, en la que el conocimiento "
                 "fluye en los dos sentidos (9.2.1). Es una fuente real de valor, pero lenta y difícil de medir, así que no justifica sola un "
                 "movimiento."),
            ],
            how=["Ir letra a letra con evidencia del caso y, si se puede, una cifra por letra; después decir sobre qué dos o tres letras se apoya "
                 "la estrategia. La ficha también remite a la matriz: disminuir costes inclina hacia lo global, diferenciar por ajuste local hacia "
                 "lo multidoméstico y el conocimiento en los dos sentidos hacia lo transnacional (9.2.1)."],
            case=dict(name="Amazon en la India y China", ctx=[
                "Las dos grandes apuestas de Amazon en mercados emergentes dan fichas opuestas. En la India llegó a cientos de millones de "
                "compradores potenciales, ganó confianza con productos auténticos, entregas fiables y Prime, lanzado en 2016 a un precio indio, y "
                "aprendió a servir a clientes que pagan en efectivo y hablan muchos idiomas; pero pelea con Flipkart y Reliance con fuertes "
                "descuentos, sus filiales indias han declarado grandes pérdidas y tuvo que construir el reparto y los pagos desde cero. En China "
                "nunca pasó de una cuota pequeña frente a Alibaba y JD.com y en 2019 cerró su marketplace nacional, pero mantuvo las actividades que "
                "sí creaban valor: los productos importados vendidos desde el extranjero, los vendedores chinos que abastecen sus tiendas de fuera "
                "y su negocio de nube AWS. Las puntuaciones y las cifras por pedido son ilustrativas."]),
            figs=[
                dict(case=True, t="La ficha: Amazon en la India puntúa en volumen, diferenciación y conocimiento; en China, casi en nada",
                     fig=B.ex_adding_score("es"),
                     cap="Puntuación ADDING de 1 a 5 para Amazon India y para Amazon China hasta 2019, con la evidencia (puntuaciones leídas en "
                         "el caso).",
                     side=["La India supera la A, la segunda D y la G, y es débil en coste, industria y riesgo. Las letras a medias de China vienen "
                           "de los importados y los vendedores chinos."]),
                dict(case=True, t="Aumentar el volumen no es añadir valor: a −10 ₹ por pedido, diez millones de pedidos más suman "
                                  "100 M₹ de pérdidas al mes",
                     fig=B.ex_adding_order("es"),
                     cap="Ingreso y coste de un pedido en un marketplace indio, hoy y con una cesta mayor, prepagada y en rutas más densas "
                         "(rupias ilustrativas).",
                     side=["Con 105 ₹ frente a 115 ₹ cada pedido pierde 10 ₹. Una cesta prepagada de 700 ₹ en rutas más densas "
                           "gana +40 ₹: el valor sale del margen y el volumen lo multiplica."]),
                dict(case=True, t="Valor actividad a actividad: en 2019 Amazon cerró la actividad china que destruía valor y mantuvo las que "
                                  "lo creaban",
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
                ("Lo regional antes que lo global", "Los países de una misma región comparten más idioma, cultura, sistema jurídico, "
                 "infraestructuras y nivel de renta, así que están más cerca en todas las distancias CAGE (9.4.1) y es más barato servirlos. Por "
                 "eso la mayoría de las grandes empresas vende sobre todo en su región de origen, y las empresas de verdad globales, con ventas "
                 "equilibradas entre América, Europa y Asia, son una pequeña minoría. Empezar por la región permite aprender fuera con poca "
                 "distancia antes de llevar el modelo a mercados donde todas las distancias son altas."),
                ("Bloques comerciales", "Las zonas de libre comercio y las uniones aduaneras, como la Unión Europea, el T-MEC entre EE. UU., "
                 "México y Canadá, Mercosur o la ASEAN, eliminan aranceles y armonizan estándares entre sus miembros, lo que acorta la distancia "
                 "administrativa dentro del bloque y la alarga frente a los de fuera. Una planta o un centro dentro de un bloque puede servir a "
                 "toda la región, así que los bloques deciden tanto dónde entra una empresa como en qué orden. También suben lo que está en juego "
                 "al elegir una base: una empresa fuera del bloque paga los aranceles que sus rivales regionales no pagan."),
                ("RATs: lo que la empresa lleva fuera", "Una capacidad que gana en casa solo crea valor fuera si supera tres pruebas. Relevante: "
                 "los clientes locales valoran lo que aporta. Apropiable: es la empresa, y no un socio o un imitador, la que captura el beneficio "
                 "que genera. Transferible: se puede trasladar sin perder su valor, algo fácil con el software y las marcas y difícil con las redes, "
                 "las relaciones y el saber hacer que está en las personas. Las pruebas se aplican solo a las pocas capacidades que explican la "
                 "ventaja en casa, no a todo lo que hace la empresa."),
                ("CATs: lo que la empresa obtiene fuera", "Cuando la capacidad viene de fuera, a través de un socio o de una adquisición, las "
                 "pruebas cambian. Complementaria: cubre un hueco que la empresa no puede cubrir sola, como clientes, conocimiento local o permisos. "
                 "Apropiable: la empresa puede quedarse con el valor, algo más fácil con la propiedad que con un socio que puede marcharse o una "
                 "plataforma que se queda con los clientes. Transferible: puede usarse en otros países del grupo. CATs es la prueba que hay detrás "
                 "de elegir entre alianzas y adquisiciones en la escalera de modos de entrada (9.3.1)."),
                ("Cuando una capacidad falla una prueba", "Una prueba fallida es una decisión, no un veredicto. Una capacidad que no es relevante "
                 "hay que adaptarla o evitar el mercado; una que no es apropiable hay que protegerla con propiedad o con contrato; una que no es "
                 "transferible hay que reconstruirla en el país nuevo, y el plan debe presupuestar el tiempo y el dinero que cuesta. Una adquisición "
                 "es a menudo el atajo para las capacidades que no se pueden trasladar, siempre que los activos comprados superen a su vez la "
                 "prueba CATs."),
            ],
            how=["Construir el argumento regional con la distancia y los bloques comerciales, después aplicar RATs a las dos o tres capacidades que "
                 "hacen ganar a la empresa en casa y CATs a lo que aportan socios o adquisiciones; terminar con lo que hay que adaptar, proteger o "
                 "reconstruir."],
            case=dict(name="Amazon fuera de casa", ctx=[
                "Veinticinco años después de sus primeras tiendas fuera, Amazon sigue haciendo la mayor parte de sus ventas en casa: en 2023 su "
                "segmento Norteamérica aportó en torno al 61% de las ventas netas, el segmento Internacional en torno al 23% y AWS, el negocio de "
                "nube, en torno al 16%. Primero llegaron los mercados ricos, con rentas altas y pago con tarjeta (Reino Unido y Alemania en 1998, "
                "Francia y Japón en 2000, Italia y España en 2010–11), mientras que los mercados emergentes, lejanos en todas las distancias, "
                "llegaron por otras vías: China en 2004 por adquisición, la India en 2013, el Golfo en 2017 con Souq.com, y después Arabia Saudí y "
                "Egipto en 2020–21. Su plataforma tecnológica y su promesa de productos auténticos entregados a tiempo viajaron a todas partes, "
                "pero cada país necesitó sus propios almacenes y su red de reparto, y su tienda al estilo de EE. UU. con pago con tarjeta no encajó "
                "en la India ni en China. Fuera compró Souq.com, formó una empresa mixta dueña de un gran vendedor indio y abrió una tienda en "
                "Tmall, de Alibaba. Los porcentajes por segmento están redondeados."]),
            figs=[
                dict(case=True, t="Primero la región: el segmento Norteamérica de Amazon aporta aún en torno al 61% de sus ventas, y los "
                                  "mercados ricos llegaron antes que los emergentes",
                     fig=B.ex_regional("es"),
                     cap="Las ventas netas de Amazon en 2023 por segmento y los años de sus principales entradas en el exterior.",
                     side=["Los mercados ricos fueron primero; los emergentes, lejanos en todo, llegaron después y a menudo comprando. Tras 25 años "
                           "fuera, Norteamérica sigue dominando."]),
                dict(case=True, t="RATs: la plataforma y la promesa de Amazon viajan; su red de reparto hay que reconstruirla y su tienda de "
                                  "EE. UU. no encajó en la India ni en China",
                     fig=B.ex_rats("es"),
                     cap="La prueba RATs para cuatro capacidades de Amazon, con la acción que pide cada resultado.",
                     side=["La plataforma supera las tres pruebas; la logística falla «transferible» y se reconstruye país a país; la tienda de "
                           "EE. UU. falla «relevante» y hubo que adaptarla."]),
                dict(case=True, t="CATs: Souq.com superó las tres pruebas; la empresa mixta india y la tienda en Tmall fallaron «apropiable»",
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
     "(nearshoring) o la automatización en España.</p>"),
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
