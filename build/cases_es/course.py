"""Material del curso: el caso de clase del profesor (Termoibérica), los casos de clase con sus preguntas de debate, las preguntas de las
diapositivas y un repaso rápido de teoría (nuevo). Los enunciados están resumidos; las respuestas modelo se han escrito para esta página."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

SLIDES = dict(
    id="qz-c04", kind="course", order=4,
    title="Preguntas de las diapositivas",
    toc="Preguntas de las diapositivas",
    top=[3, 4],
    meta="Las preguntas tipo test y de debate que aparecen en las presentaciones, 4 puntos",
    card=dict(type="Banco de preguntas",
              brief="Las preguntas de test y de debate de las diapositivas de clase, cada una con su respuesta."),
    source="Preguntas que aparecen en las diapositivas del curso (unidades 2 y 3 del curso), con redacción propia. Respuestas escritas para esta página.",
    questions=[
        dict(pts=1, topic="Cadena de valor: actividades primarias",
             stem="Al evaluar sus actividades primarias, una aerolínea analizaría:",
             opts=[("Sus programas de formación para empleados", False), ("La gestión de equipajes", True),
                   ("Sus criterios para decidir si compra o arrienda aviones", False), ("La eficacia de su actividad de lobby", False)],
             why="<p>La gestión de equipajes forma parte de las <b>operaciones y el servicio</b>, una actividad primaria. La formación es gestión de RR. HH., "
                 "comprar o arrendar es aprovisionamiento y el lobby es infraestructura de la empresa: todas son actividades de apoyo.</p>"),
        dict(pts=1, topic="Recursos y capacidades",
             stem="Gillette combina varias tecnologías para lograr un éxito sin precedentes en el sector del afeitado. Es un ejemplo de sus…",
             opts=[("recursos tangibles", False), ("recursos intangibles", False), ("capacidades organizativas", True), ("actividades primarias sólidas", False)],
             why="<p>Combinar recursos (aquí, varias tecnologías) para obtener un resultado es una <b>capacidad</b>: la habilidad organizativa de coordinar "
                 "recursos. Las tecnologías en sí son recursos; la habilidad de combinarlas es la capacidad.</p>"),
        dict(pts=2, topic="Cinco fuerzas: una nueva pizzería",
             stem="Si te plantearas abrir una nueva pizzería en tu barrio, ¿cuál sería la amenaza de nuevos entrantes? ¿Cómo valorarías las demás fuerzas de "
                  "Porter en este sector? Explícalo.",
             answer="<h4>Análisis</h4><ul><li><b>Amenaza de nuevos entrantes: alta.</b> Poco capital (un local pequeño y un horno), ninguna economía de "
                    "escala relevante a nivel local, fácil acceso a los proveedores y apps de reparto que dan a cualquier recién llegado un alcance inmediato. "
                    "La fidelidad a la marca es débil.</li>"
                    "<li><b>Rivalidad: alta.</b> Muchas pizzerías locales y cadenas, productos parecidos, promociones de precio y comparación directa en la "
                    "misma app de reparto.</li>"
                    "<li><b>Sustitutivos: altos.</b> Cualquier otra comida para llevar, la pizza congelada, cocinar en casa.</li>"
                    "<li><b>Clientes: poder medio-alto.</b> Pequeños uno a uno, pero sin costes de cambio y con los precios a la vista en las apps; los propios "
                    "agregadores son compradores poderosos de tu capacidad (comisión del 15–30%).</li>"
                    "<li><b>Proveedores: poder bajo a medio.</b> Ingredientes genéricos con muchos proveedores; la excepción es la plataforma de reparto si "
                    "por ella llega la mayoría de los pedidos.</li></ul>"
                    "<p class=\"reco\">Conclusión: un sector poco atractivo en promedio. Solo conviene entrar con una diferenciación clara (calidad, un nicho, "
                    "una ubicación con poca competencia) o una ventaja en costes, y con un canal de pedidos propio para limitar la dependencia de los agregadores.</p>"),
    ],
)


THEORY = dict(
    id="qz-n12", kind="new", order=12,
    title="Repaso rápido de teoría: definiciones y distinciones",
    toc="Repaso rápido de teoría",
    top=[2, 3, 4, 6, 7, 9, 10],
    meta="Preguntas cortas de teoría como las que el examen añade al caso, 10 puntos",
    card=dict(type="Banco de preguntas",
              brief="Diez preguntas cortas de definiciones y distinciones, como las de teoría que el examen añade al caso."),
    source="Preguntas nuevas escritas para esta página, basadas en las definiciones que espera el curso (misión, visión, cinco fuerzas, VRIO, estrategias "
           "genéricas, Ansoff, las cuatro estrategias internacionales, 7S, cuadro de mando integral).",
    questions=[
        dict(pts=1, topic="Misión y visión",
             stem="¿Qué afirmación es una visión y no una misión?",
             opts=[("«Diseñamos, fabricamos y vendemos bombas de calor eficientes a través de instaladores certificados en la península ibérica.»", False),
                   ("«Ser la referencia en climatización limpia del hogar allí donde brille el sol.»", True),
                   ("«Calidad, confianza y relaciones duraderas.»", False),
                   ("«Alcanzar el 30% de los ingresos en el extranjero en 2027.»", False)],
             why="<p>Una <b>visión</b> es una imagen inspiradora del futuro que quiere la empresa. La primera es una <b>misión</b> (qué hace, para quién y "
                 "cómo), la tercera son <b>valores</b> y la cuarta un <b>objetivo</b>.</p>"),
        dict(pts=1, topic="Grupos de interés (Mitchell)",
             stem="Un grupo de vecinos protesta con urgencia contra una nueva planta; su reclamación es legítima, pero no tiene poder sobre la empresa. En la "
                  "tipología de Mitchell es un grupo de interés…",
             opts=[("definitivo", False), ("dependiente", True), ("dominante", False), ("durmiente", False)],
             why="<p>Legitimidad + urgencia sin poder = <b>dependiente</b>: depende de otros con poder (reguladores, medios) para hacerse oír. Poder + "
                 "legitimidad = dominante; los tres = definitivo; solo poder = durmiente.</p>"),
        dict(pts=1, topic="Cinco fuerzas",
             stem="¿Qué factor aumenta la amenaza de nuevos entrantes?",
             opts=[("Fuertes economías de escala en la producción", False), ("Costes de cambio altos para los clientes", False),
                   ("Fácil acceso a la distribución a través de marketplaces online", True), ("El control de las mejores ubicaciones por parte de las empresas establecidas", False)],
             why="<p>El fácil acceso a la distribución rebaja una <b>barrera de entrada</b>, así que la amenaza aumenta. Las otras tres son barreras que "
                 "protegen a las empresas establecidas.</p>"),
        dict(pts=1, topic="VRIO",
             stem="Un recurso es valioso y raro, pero fácil de imitar. Según el VRIO da…",
             opts=[("una desventaja competitiva", False), ("paridad competitiva", False), ("una ventaja competitiva temporal", True), ("una ventaja competitiva sostenible", False)],
             why="<p>Valioso + raro pero imitable = <b>ventaja temporal</b> (hasta que los rivales lo copian). Si además es costoso de imitar y la empresa "
                 "está organizada para explotarlo, la ventaja pasa a ser sostenible.</p>"),
        dict(pts=1, topic="Estrategias genéricas",
             stem="¿Cuál es el principal riesgo de quedar «atrapado a mitad de camino»?",
             answer="<p>Intentar ser a la vez más barato y más diferenciado sin lograr ninguna de las dos cosas: los costes son más altos que los del líder "
                    "en costes y la oferta es menos distintiva que la del diferenciador, así que la empresa pierde a los clientes sensibles al precio frente "
                    "al primero y a los que buscan calidad frente al segundo, y obtiene una rentabilidad inferior a la media. (Excepción: un movimiento de "
                    "océano azul que rompe la disyuntiva eliminando y reduciendo factores costosos mientras incrementa y crea otros.)</p>"),
        dict(pts=1, topic="Ansoff",
             stem="Un fabricante de bombas de calor empieza a vender sus equipos actuales a hoteles de Marruecos. En la matriz de Ansoff, esto es…",
             opts=[("penetración en el mercado", False), ("desarrollo de productos", False), ("desarrollo de mercados", True), ("diversificación", False)],
             why="<p>Producto actual, mercado nuevo (un país y un segmento nuevos) = <b>desarrollo de mercados</b>.</p>"),
        dict(pts=1, topic="Integración vertical",
             stem="Según la lógica de los costes de transacción, ¿cuándo debe una empresa integrar una actividad en lugar de comprarla en el mercado?",
             answer="<p>Cuando el <b>coste de usar el mercado</b> (buscar, negociar, redactar y hacer cumplir contratos, el riesgo de oportunismo cuando "
                    "los activos son específicos o el suministro es incierto) es <b>mayor que el coste de organizarla dentro</b> (administración, pérdida de "
                    "foco y de flexibilidad). Si los costes de transacción del mercado son menores, se externaliza (como hace McDonald's con sus proveedores "
                    "de carne).</p>"),
        dict(pts=1, topic="Estrategias internacionales",
             stem="¿Qué estrategia encaja en un sector con baja presión por reducir costes y alta presión por adaptación local?",
             opts=[("Internacional", False), ("Multidoméstica", True), ("Estandarización global", False), ("Transnacional", False)],
             why="<p>Baja presión en costes + alta capacidad de respuesta local = <b>multidoméstica</b>: descentralizada, con productos adaptados país a país.</p>"),
        dict(pts=1, topic="7S",
             stem="¿Cuáles son las S duras y cuáles las blandas en las 7S de McKinsey, y por qué importa la distinción?",
             answer="<p><b>Duras</b>: estrategia, estructura, sistemas (fáciles de poner por escrito y de cambiar por decisión). <b>Blandas</b>: valores "
                    "compartidos, estilo, personal, habilidades (cultura y personas, lentas de cambiar). Importa porque la implantación suele fallar en las "
                    "S blandas: cambiar el organigrama es rápido, cambiar los valores y las habilidades lleva años, y las siete deben estar alineadas, con los "
                    "valores compartidos en el centro.</p>"),
        dict(pts=1, topic="Cuadro de mando integral",
             stem="Nombra las cuatro perspectivas del cuadro de mando integral en su orden causal y da un indicador de cada una.",
             answer="<p><b>Aprendizaje y crecimiento</b> (rotación de personal, horas de formación) → <b>procesos internos</b> (plazo de entrega, tasa de "
                    "defectos) → <b>clientes</b> (satisfacción, retención, cuota de mercado) → <b>financiera</b> (crecimiento de los ingresos, margen, ROI). "
                    "Las mejoras en la base impulsan los resultados de arriba; el mapa estratégico dibuja estas flechas de causa y efecto.</p>"),
    ],
)


CASES = [SLIDES, THEORY]
