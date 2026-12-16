"""How to use each case tool: a small page shown next to its diagram in the summary's tool slides.

One entry per tool in tools_sheet.TOOLS, keyed by its figure function (`fn`), in both languages:
    q      the question the tool answers in a case (one line)
    steps  3-5 imperative steps to apply it to a case, in order, each using the output of the one before
    out    what the last step gives: the conclusion it lets you write
    trap   the typical exam mistake
Plain text; <b>...</b> marks at most one key word per step. Paraphrased from the theory steps and the final-exam
study sheet; no company examples, people's names or references to other parts of the site.
"""

HOW = {
    "tool_mvv": {
        "es": {
            "q": "¿Por qué existe la empresa, adónde va y concuerdan con ello sus decisiones?",
            "steps": [
                "Extrae del caso el <b>propósito</b> y la visión y comprueba que descartan algo: una frase que cualquier rival firmaría no orienta.",
                "Comprueba que la <b>misión</b> concreta esa visión con tres elementos: qué hace hoy la empresa, para quién y sobre qué ventaja.",
                "Contrasta cada <b>valor</b> con una decisión del caso que le costó algo a la empresa; un valor que ninguna decisión refleja es decoración.",
                "Recorre la <b>cadena</b> hacia abajo: cada objetivo, con cifra y fecha, debe remontar a la misión; el primer hueco es el diagnóstico.",
            ],
            "out": "Qué nivel rompe la coherencia y una misión reformulada que nombre qué, para quién y con qué ventaja.",
            "trap": "Confundir visión y misión: la visión es el destino; la misión, lo que la empresa hace hoy y para quién.",
        },
        "en": {
            "q": "Why does the firm exist, where is it going, and do its decisions agree?",
            "steps": [
                "Take the <b>purpose</b> and vision from the case and check that they rule something out; a line any rival could sign steers nothing.",
                "Check that the <b>mission</b> makes that vision concrete with three elements: what the firm does today, for whom, and on what advantage.",
                "Match each <b>value</b> to a decision in the case that cost the firm something; a value no decision shows is decoration.",
                "Walk the <b>chain</b> down: each objective, with figure and date, must trace back to the mission; the first gap is the diagnosis.",
            ],
            "out": "Which level breaks the chain, and a rewritten mission naming what, for whom and on what advantage.",
            "trap": "Confusing vision and mission: the vision is the destination; the mission is what the firm does today, and for whom.",
        },
    },
    "tool_stakeholders": {
        "es": {
            "q": "¿Qué grupos pueden frenar o impulsar la estrategia y cómo tratar a cada uno?",
            "steps": [
                "Enumera los <b>grupos de interés</b> del caso, dentro (accionistas, directivos, trabajadores) y fuera (clientes, proveedores, financiadores, Estado, comunidad).",
                "Marca en cada grupo su <b>poder</b>, su legitimidad y su urgencia, con un hecho del caso detrás de cada atributo que le asignes.",
                "Nombra su <b>clase</b> según los atributos que reúne: definitivo con los tres, expectante con dos, latente con uno.",
                "Sitúa cada grupo en la <b>matriz poder-interés</b> y dale su acción: gestionar de cerca, mantener satisfecho, mantener informado o vigilar.",
                "Anticipa el <b>conflicto</b> que muestra el mapa y quién lo ganará; si el caso avanza por etapas, redibújalo en cada una.",
            ],
            "out": "A quién atender primero, qué conflicto viene y quién lo ganará, con una acción concreta para cada grupo.",
            "trap": "Clasificar un grupo para siempre: poder y urgencia cambian con los hechos, y la legitimidad sin poder no gana conflictos.",
        },
        "en": {
            "q": "Which groups can block or push the strategy, and how should each be handled?",
            "steps": [
                "List the case's <b>stakeholders</b>, inside (shareholders, managers, workers) and outside (customers, suppliers, lenders, the state, the community).",
                "Mark each group's <b>power</b>, legitimacy and urgency, with a fact from the case behind every attribute you grant.",
                "Name its <b>class</b> from the attributes it holds: definitive with all three, expectant with two, latent with one.",
                "Place each group on the <b>power-interest grid</b> and give it its action: manage closely, keep satisfied, keep informed or monitor.",
                "Predict the <b>conflict</b> the map shows and who will win it; if the case moves in stages, redraw the map for each one.",
            ],
            "out": "Whom to attend to first, which conflict is coming and who will win it, with one concrete action per group.",
            "trap": "Classifying a group for good: power and urgency shift with events, and legitimacy without power wins no conflict.",
        },
    },
    "tool_pestel": {
        "es": {
            "q": "¿Qué tendencias del entorno general ayudan o amenazan a esta empresa, y cuánto?",
            "steps": [
                "Fija el <b>ámbito</b>, geografía y horizonte temporal, porque una misma tendencia ayuda en un mercado y perjudica en otro.",
                "Elige una o dos <b>variables clave</b> por dimensión (política, económica, sociocultural, tecnológica, ecológica, legal) que muevan ingresos o costes.",
                "<b>Puntúa</b> cada variable para la empresa en cinco niveles, de muy negativa (−2) a muy positiva (+2), con un hecho por nota.",
                "Une las notas en el <b>perfil</b>: suma por separado oportunidades y amenazas y señala los dos extremos.",
            ],
            "out": "La oportunidad más fuerte que aprovechar y la amenaza más fuerte que neutralizar, ordenadas por puntuación.",
            "trap": "Puntuar para el sector y no para la empresa, o meter a rivales y clientes, que pertenecen a las cinco fuerzas.",
        },
        "en": {
            "q": "Which general-environment trends help or threaten this company, and how much?",
            "steps": [
                "Fix the <b>scope</b>, geography and time horizon, because the same trend helps in one market and hurts in another.",
                "Pick one or two <b>key variables</b> per dimension (political, economic, socio-cultural, technological, ecological, legal) that move revenue or cost.",
                "<b>Score</b> each variable for the company on five levels, from very negative (−2) to very positive (+2), with a fact behind each score.",
                "Join the scores into the <b>profile</b>: total the opportunities and the threats separately and mark the two extremes.",
            ],
            "out": "The strongest opportunity to seize and the strongest threat to neutralise, ranked by score.",
            "trap": "Scoring for the industry instead of the company, or listing rivals and buyers, which belong in the five forces.",
        },
    },
    "tool_five_forces": {
        "es": {
            "q": "¿Qué fuerzas se llevan el beneficio del sector y cuánto queda para las empresas?",
            "steps": [
                "Define el <b>sector</b> en una línea, producto, clientes y geografía: esa frontera decide quién es rival y qué es sustitutivo.",
                "Puntúa de 1 (débil) a 5 (fuerte) cada fuerza: <b>nuevos entrantes</b>, poder de proveedores, poder de clientes, productos sustitutivos y rivalidad.",
                "Justifica cada nota con su <b>causa</b> y un hecho del caso: barreras de entrada, concentración, costes de cambio, calidad-precio, crecimiento.",
                "Promedia las notas para el <b>atractivo</b> del sector y señala la fuerza más alta: por ahí se escapa el beneficio.",
                "Cierra con los <b>factores clave de éxito</b>: lo que una empresa debe dominar para ganar dinero pese a esas fuerzas.",
            ],
            "out": "Si el sector es atractivo, por dónde se escapa el beneficio y qué debe dominar la empresa para retenerlo.",
            "trap": "Meter un golpe macro (una sequía, un impuesto) como poder de proveedores, o valorar a la empresa en vez del sector.",
        },
        "en": {
            "q": "Which forces take the industry's profit, and how much is left for the firms?",
            "steps": [
                "Define the <b>industry</b> in one line, product, buyers and geography: that boundary decides who is a rival and what is a substitute.",
                "Score each force from 1 (weak) to 5 (strong): <b>new entrants</b>, supplier power, buyer power, substitutes and rivalry.",
                "Back each score with its <b>driver</b> and a fact from the case: entry barriers, concentration, switching costs, price-performance, growth.",
                "Average the scores for the industry's <b>attractiveness</b> and mark the highest force: that is where the profit leaks out.",
                "Close with the <b>key success factors</b>: what a firm must master to make money despite those forces.",
            ],
            "out": "Whether the industry is attractive, where its profit leaks out, and what the firm must master to keep it.",
            "trap": "Filing a macro shock (a drought, a tax) as supplier power, or rating the firm instead of the industry.",
        },
    },
    "tool_diamond": {
        "es": {
            "q": "¿Por qué un país o una región genera empresas líderes en este sector?",
            "steps": [
                "Fija el <b>lugar</b> y el sector: el Diamante juzga lo competitivo que es ese país o región en esa actividad, no una empresa.",
                "Valora las <b>condiciones de los factores</b> (solo los avanzados, creados invirtiendo, dan ventaja duradera) y las de la demanda: ¿exigente y adelantada?",
                "Valora los <b>sectores relacionados</b> y de apoyo (¿proveedores competitivos en el exterior?) y la estrategia, estructura y rivalidad de las empresas locales.",
                "Muestra cómo se <b>alimentan</b> los vértices entre sí y añade el gobierno y el azar, que actúan sobre los cuatro desde fuera.",
                "Señala el <b>vértice más débil</b>: es donde una empresa o el gobierno deben actuar primero.",
            ],
            "out": "Si el lugar tiene una ventaja duradera en el sector, si forma un clúster y qué vértice reforzar.",
            "trap": "Contar como ventaja factores básicos baratos, como salarios bajos, o usar el Diamante para el beneficio de un sector.",
        },
        "en": {
            "q": "Why does this country or region breed leading firms in this industry?",
            "steps": [
                "Fix the <b>place</b> and the industry: the Diamond judges how competitive that country or region is in that activity, not one firm.",
                "Assess <b>factor conditions</b> (only advanced ones, built by investing, give a lasting advantage) and demand conditions: demanding and ahead of others?",
                "Assess <b>related and supporting industries</b> (are suppliers competitive abroad?) and the strategy, structure and rivalry of local firms.",
                "Show how the corners <b>feed</b> each other, and add government and chance, which act on all four from outside.",
                "Name the <b>weakest corner</b>: that is where a firm or the government should act first.",
            ],
            "out": "Whether the place holds a lasting advantage in the industry, whether it forms a cluster, and which corner to strengthen.",
            "trap": "Counting cheap basic factors such as low wages as the advantage, or using the Diamond for an industry's profits.",
        },
    },
    "tool_value_chain": {
        "es": {
            "q": "¿En qué actividades gana o pierde margen la empresa frente a sus rivales?",
            "steps": [
                "Rellena las cinco <b>actividades primarias</b> (logística interna, operaciones, logística externa, marketing y ventas, servicio) con hechos del caso.",
                "Rellena las cuatro <b>de apoyo</b> (aprovisionamiento, desarrollo tecnológico, gestión de recursos humanos, infraestructura), sin mezclarlas con las primarias.",
                "En cada actividad, compara con un rival su <b>coste</b> y lo que añade a lo que paga el comprador; si hay cifras, costéala.",
                "Busca la <b>interrelación</b> entre actividades que baja el coste o sube el valor en conjunto: un rival no puede copiarla por partes.",
            ],
            "out": "Dónde nace el margen de la empresa y qué interrelación protege su ventaja frente a la imitación.",
            "trap": "Rellenar las nueve casillas con definiciones genéricas, o mezclar grupos: formar al personal es recursos humanos, no servicio.",
        },
        "en": {
            "q": "In which activities does the firm make or lose margin against its rivals?",
            "steps": [
                "Fill the five <b>primary activities</b> (inbound logistics, operations, outbound logistics, marketing and sales, service) with facts from the case.",
                "Fill the four <b>support activities</b> (procurement, technology development, human resource management, firm infrastructure), keeping them apart from the primary ones.",
                "Compare each activity's <b>cost</b> with a rival's, and what it adds to what the buyer pays; cost it if figures exist.",
                "Find the <b>link</b> between activities that lowers cost or raises value together: a rival cannot copy it piece by piece.",
            ],
            "out": "Where the firm's margin comes from, and which link protects its advantage from imitation.",
            "trap": "Filling the nine boxes with generic definitions, or mixing the groups: training staff is human resources, not service.",
        },
    },
    "tool_vrio": {
        "es": {
            "q": "¿Qué recurso o capacidad sostiene la ventaja de la empresa y cuánto durará?",
            "steps": [
                "Enumera los <b>recursos</b> clave, tangibles (plantas, tiendas, caja) e intangibles (marca, saber hacer, relaciones), con evidencia del caso.",
                "Nombra la <b>capacidad</b> que los combina para dar un resultado, como lanzar rápido u operar barato: suele ser la que supera la prueba.",
                "Pasa cada uno por cuatro preguntas: ¿<b>valioso</b>?, ¿raro?, ¿difícil de imitar?, ¿lo aprovecha la organización? Para en el primer no.",
                "Lee el resultado del <b>primer no</b>: desventaja, paridad, ventaja temporal o ventaja sin explotar; cuatro síes dan una ventaja sostenible.",
                "Nombra la fuente de <b>inimitabilidad</b> que la protege: singularidad física, trayectoria, ambigüedad causal o complejidad social.",
            ],
            "out": "Qué recurso o capacidad da una ventaja sostenible, cuál solo paridad y qué impide a los rivales copiarla.",
            "trap": "Confundir una capacidad con un recurso, o creer que patentado es difícil de imitar: las patentes caducan y se sortean.",
        },
        "en": {
            "q": "Which resource or capability sustains the firm's advantage, and how long will it last?",
            "steps": [
                "List the key <b>resources</b>, tangible (plants, stores, cash) and intangible (brand, know-how, relationships), with evidence from the case.",
                "Name the <b>capability</b> that combines them into a result, such as launching fast or running cheaply: it is usually what passes the test.",
                "Run each one through four questions: <b>valuable</b>? rare? hard to imitate? exploited by the organisation? Stop at the first no.",
                "Read the outcome at the <b>first no</b>: disadvantage, parity, temporary advantage or unexploited advantage; four yeses give a sustained advantage.",
                "Name the source of <b>inimitability</b> that protects it: physical uniqueness, path dependence, causal ambiguity or social complexity.",
            ],
            "out": "Which resource or capability gives a sustained advantage, which only parity, and what stops rivals copying it.",
            "trap": "Mistaking a capability for a resource, or treating patented as hard to imitate: patents expire and can be invented around.",
        },
    },
    "tool_swot": {
        "es": {
            "q": "¿Qué opciones estratégicas salen de cruzar la situación interna con el entorno?",
            "steps": [
                "Anota como <b>fortalezas</b> (F) y debilidades (D) lo que la empresa hace mejor o peor que sus rivales, con cifras del caso.",
                "Anota como <b>oportunidades</b> (O) y amenazas (A) las tendencias externas que ya puntuaste en el entorno general y en el sector.",
                "<b>Cruza</b> cada casilla interna con cada externa: FO ofensiva, FA defensiva, DO de reorientación, DA de supervivencia.",
                "Escribe una <b>opción</b> por cruce, como frase completa que nombre sus dos casillas, y di cuál respaldan las cifras.",
            ],
            "out": "Una opción concreta por cruce y la recomendada: la que respaldan las cifras del caso.",
            "trap": "Poner hechos externos en casillas internas: «el mercado crece» es una oportunidad, nunca una fortaleza.",
        },
        "en": {
            "q": "Which strategic options come from crossing the firm's inside with its environment?",
            "steps": [
                "Record as <b>strengths</b> (S) and weaknesses (W) what the firm does better or worse than its rivals, with case figures.",
                "Record as <b>opportunities</b> (O) and threats (T) the external trends already scored in the general environment and the industry.",
                "<b>Cross</b> each inside box with each outside box: SO offensive, ST defensive, WO reorientation, WT survival.",
                "Write one <b>option</b> per crossing, as a full sentence naming its two boxes, and say which one the figures support.",
            ],
            "out": "One concrete option per crossing, and the recommended one: the option the case figures support.",
            "trap": "Putting external facts in internal boxes: “the market is growing” is an opportunity, never a strength.",
        },
    },
    "tool_generic": {
        "es": {
            "q": "¿Gana la empresa por coste más bajo, por precio más alto, o por ninguno?",
            "steps": [
                "Compara el <b>precio</b> de la empresa con el de sus rivales y su coste unitario con el de ellos, con cifras del caso.",
                "Nombra la estrategia: <b>liderazgo en costes</b> si gana por coste, diferenciación si su sobreprecio supera el coste extra de ser única.",
                "Fija el <b>ámbito</b>, todo el mercado o un segmento; en un nicho es enfoque en costes o enfoque en diferenciación.",
                "Localiza en la <b>cadena de valor</b> dónde se construye esa diferencia y comprueba si resiste las cinco fuerzas.",
            ],
            "out": "Una de las cuatro estrategias genéricas, demostrada con precio y coste, o el diagnóstico de atrapada a mitad de camino.",
            "trap": "Llamar diferenciación a un precio alto que el cliente no valora, o tratar el enfoque como una tercera fuente de beneficio.",
        },
        "en": {
            "q": "Does the firm win by lower cost, by higher price, or by neither?",
            "steps": [
                "Compare the firm's <b>price</b> with its rivals' and its unit cost with theirs, using figures from the case.",
                "Name the strategy: <b>cost leadership</b> if it wins on cost, differentiation if its price premium exceeds the extra cost of being unique.",
                "Set the <b>scope</b>, the whole market or one segment; in a niche it is cost focus or differentiation focus.",
                "Locate in the <b>value chain</b> where that gap is built, and check whether it survives the five forces.",
            ],
            "out": "One of the four generic strategies, proved with price and cost, or a stuck-in-the-middle diagnosis.",
            "trap": "Calling a high price that buyers do not value differentiation, or treating focus as a third source of profit.",
        },
    },
    "tool_bowman": {
        "es": {
            "q": "¿Qué ruta sigue la empresa según el precio y el valor que percibe el cliente?",
            "steps": [
                "Construye dos <b>índices</b> con la media del mercado en 100, precio y valor añadido percibido, con datos del caso como precios y valoraciones.",
                "Sitúa a la empresa y a dos o tres rivales en su <b>ruta</b>: 1–2 precio, 3 híbrida, 4–5 diferenciación, 6–8 fracaso.",
                "Calcula la <b>relación valor-precio</b> (índice de valor entre índice de precio): por encima de 1, el cliente recibe más de lo que paga.",
                "Mira la <b>deriva</b> en el tiempo: perder cuota sin cambiar el precio suele indicar una caída hacia la ruta 6 u 8.",
            ],
            "out": "La ruta de cada empresa, su relación valor-precio y si debe recuperar valor percibido o bajar el precio.",
            "trap": "Usar la calidad real o el coste en vez del valor percibido, o tomar la ruta 1 por un fracaso.",
        },
        "en": {
            "q": "Which route is the firm on, given its price and the value buyers perceive?",
            "steps": [
                "Build two <b>indices</b> with the market average at 100, price and perceived added value, from case data such as price lists and ratings.",
                "Place the firm and two or three rivals on their <b>route</b>: 1–2 price, 3 hybrid, 4–5 differentiation, 6–8 failure.",
                "Compute <b>value for money</b> (value index over price index): above 1, buyers get more than they pay for.",
                "Track the <b>drift</b> over time: losing share at an unchanged price usually means sliding towards route 6 or 8.",
            ],
            "out": "Each firm's route, its value for money, and whether it must restore perceived value or cut its price.",
            "trap": "Using real quality or cost instead of perceived value, or taking route 1 for a failure.",
        },
    },
    "tool_bcg": {
        "es": {
            "q": "¿Qué negocios del grupo generan caja, cuáles la consumen y adónde debe ir?",
            "steps": [
                "Calcula la <b>cuota relativa</b> de cada negocio: ventas propias entre las del mayor rival (el segundo, si lidera); solo el líder supera 1.",
                "Toma el <b>crecimiento del mercado</b>, no el de las ventas propias, con el corte cerca del 10% anual.",
                "Sitúa cada negocio, con un círculo proporcional a sus ventas, en su casilla: <b>estrella</b>, dilema, vaca lechera o perro.",
                "Traza la <b>caja</b>: las vacas lecheras financian las estrellas y los pocos dilemas elegidos; los perros se cosechan, se reenfocan o se venden.",
                "Añade una frase sobre lo que la matriz <b>deja fuera</b>: el margen real, las sinergias y cómo se definió el mercado.",
            ],
            "out": "Qué negocio financia a cuál, en qué dilemas invertir y qué perros cosechar o vender.",
            "trap": "Usar la cuota de mercado en vez de la relativa, o el crecimiento de la empresa en vez del mercado.",
        },
        "en": {
            "q": "Which of the group's businesses earn cash, which consume it, and where should it go?",
            "steps": [
                "Compute each business's <b>relative share</b>: its sales over the largest rival's (the second's, if it leads); only the leader exceeds 1.",
                "Take the <b>market growth</b>, not the firm's own sales growth, with the cut near 10% a year.",
                "Place each business, as a circle sized by its sales, in its box: <b>star</b>, question mark, cash cow or dog.",
                "Trace the <b>cash</b>: cash cows fund the stars and the few chosen question marks; dogs are harvested, refocused or sold.",
                "Add one sentence on what the matrix <b>leaves out</b>: actual margins, synergies and how the market was defined.",
            ],
            "out": "Which business funds which, which question marks to back, and which dogs to harvest or sell.",
            "trap": "Using market share instead of relative share, or the firm's growth instead of the market's.",
        },
    },
    "tool_ge": {
        "es": {
            "q": "¿En qué negocios invertir, en cuáles ser selectivo y cuáles cosechar o vender?",
            "steps": [
                "Elige los factores del <b>atractivo de la industria</b> (tamaño, crecimiento, márgenes, rivalidad, barreras, riesgo) y dales pesos que sumen 1.",
                "Haz lo mismo con la <b>posición competitiva</b> (cuota relativa, marca, calidad, costes, distribución, tecnología), un eje interno y separado.",
                "Puntúa el negocio de 1 a 5 en cada factor con datos del caso y suma <b>peso por nota</b> en cada eje.",
                "Corta cada suma en tercios, sitúa el negocio en su <b>celda</b> y nombra la zona: invertir y crecer, selectiva, o cosechar o desinvertir.",
            ],
            "out": "Una estrategia de inversión para cada negocio, con factores y pesos explícitos que cualquiera puede revisar.",
            "trap": "Ocultar los factores y los pesos, o mezclar los ejes: el atractivo es externo y la posición, interna.",
        },
        "en": {
            "q": "Which businesses to invest in, which to treat selectively, and which to harvest?",
            "steps": [
                "Choose the <b>industry attractiveness</b> factors (size, growth, margins, rivalry, barriers, risk) and give them weights that add up to 1.",
                "Do the same for <b>competitive position</b> (relative share, brand, quality, cost, distribution, technology), an internal axis kept separate.",
                "Score the business from 1 to 5 on each factor with case data and add up <b>weight times score</b> on each axis.",
                "Cut each sum into thirds, place the business in its <b>cell</b> and name the zone: invest and grow, selective, or harvest or divest.",
            ],
            "out": "An investment strategy for each business, with explicit factors and weights that anyone can check.",
            "trap": "Hiding the factors and weights, or mixing the axes: attractiveness is external, position is internal.",
        },
    },
    "tool_adl": {
        "es": {
            "q": "¿Cuánto riesgo puede asumir cada negocio según la madurez de su sector?",
            "steps": [
                "Sitúa el sector de cada negocio en su etapa de <b>madurez</b>, nuevo, crecimiento, madurez o declive, por crecimiento, tecnología y estabilidad de cuotas.",
                "Juzga su <b>posición competitiva</b> en cinco niveles, dominante, fuerte, favorable, débil o marginal, con la cuota y las fortalezas del caso.",
                "Lee en la celda los dos <b>riesgos</b>: el sectorial, alto en sectores nuevos, y el competitivo, alto en posiciones débiles o marginales.",
                "Nombra la <b>zona</b> y su estrategia: desarrollo natural, desarrollo selectivo con un plazo, o retirada.",
            ],
            "out": "Una estrategia por negocio acorde al riesgo que puede permitirse: invertir, probar con plazo, o cosechar y salir.",
            "trap": "Confundir la madurez del sector con el crecimiento del mercado, o creer que un sector maduro es arriesgado.",
        },
        "en": {
            "q": "How much risk can each business afford, given how mature its industry is?",
            "steps": [
                "Place each business's industry in its <b>maturity</b> stage, embryonic, growth, maturity or ageing, by its growth, technology and share stability.",
                "Judge its <b>competitive position</b> on five levels, dominant, strong, favourable, weak or marginal, with share and strengths from the case.",
                "Read the two <b>risks</b> in its cell: industry risk, high in young industries, and competitive risk, high in weak or marginal positions.",
                "Name the <b>zone</b> and its strategy: natural development, selective development with a deadline, or withdrawal.",
            ],
            "out": "A strategy per business matched to the risk it can afford: invest, prove it by a deadline, or harvest and exit.",
            "trap": "Confusing industry maturity with market growth, or thinking a mature industry is risky.",
        },
    },
    "tool_ansoff": {
        "es": {
            "q": "¿En qué dirección crecer, con cuánto riesgo, y alcanzan las opciones seguras el objetivo?",
            "steps": [
                "Clasifica cada opción de crecimiento del caso: ¿producto existente o nuevo?, ¿<b>mercado</b> existente o nuevo?",
                "Asígnale su celda: <b>penetración</b> en el mercado, desarrollo de productos, desarrollo de mercados o diversificación, de menor a mayor riesgo.",
                "Mide lo que aporta cada opción con datos del caso y súmalas desde hoy, empezando por las celdas de <b>menos riesgo</b>.",
                "Calcula la <b>brecha de crecimiento</b>, objetivo menos hoy menos lo aportado; lo que falta exige diversificar, comprar o rebajar el objetivo.",
            ],
            "out": "Las opciones de crecimiento ordenadas por riesgo y la brecha que solo cubre el movimiento más arriesgado.",
            "trap": "Llamar diversificación a llevar el mismo producto a otro país: es desarrollo de mercados; la matriz dice dónde crecer, no cómo.",
        },
        "en": {
            "q": "Which way to grow, at what risk, and do the safe options reach the target?",
            "steps": [
                "Classify each growth option in the case: existing or new product? existing or new <b>market</b>?",
                "Give it its cell: market <b>penetration</b>, product development, market development or diversification, from lowest to highest risk.",
                "Size what each option brings with case data and add them up from today, starting with the <b>lowest-risk</b> cells.",
                "Compute the <b>growth gap</b>, target minus today minus what was added; what remains needs diversification, an acquisition or a lower target.",
            ],
            "out": "The growth options ranked by risk, and the gap that only the riskiest move can close.",
            "trap": "Calling the same product in a new country diversification: it is market development; the matrix says where to grow, not how.",
        },
    },
    "tool_integration": {
        "es": {
            "q": "¿Debe la empresa hacer esta actividad dentro o comprarla en el mercado?",
            "steps": [
                "Sitúa la actividad en el sistema de valor: integrarla sería hacia <b>atrás</b> (proveedor) o hacia delante (distribución, cliente).",
                "Enumera los <b>costes de transacción</b> de comprarla, con pruebas del caso: pocos proveedores, activos específicos, incertidumbre, conflictos o retrasos.",
                "Compara los dos costes completos: precio de mercado más costes de transacción frente a coste propio más <b>costes de administración</b>.",
                "Integra si los de transacción son mayores; si no, compra o usa una <b>fórmula intermedia</b>: contrato a largo plazo, licencia o participación minoritaria.",
                "Añade la parte <b>estratégica</b>: ¿poseer la actividad protege una fuente de ventaja o solo inmoviliza capital?",
            ],
            "out": "Hacer, comprar o una fórmula intermedia, justificada por los costes y por lo que protege de la ventaja.",
            "trap": "Comparar solo precios: un proveedor con escala puede ser más barato y aun así convenir integrarse por costes de transacción altos.",
        },
        "en": {
            "q": "Should the firm do this activity in-house or buy it from the market?",
            "steps": [
                "Place the activity in the value system: integrating it would be <b>backward</b> (supplier) or forward (distribution, customer).",
                "List the <b>transaction costs</b> of buying it, with case evidence: few suppliers, specific assets, uncertainty, disputes or late deliveries.",
                "Compare the two full costs: market price plus transaction costs against own cost plus <b>administration costs</b>.",
                "Integrate if transaction costs are higher; otherwise buy, or use an <b>in-between form</b>: long-term contract, licence or minority stake.",
                "Add the <b>strategic</b> side: does owning the activity protect a source of advantage, or only tie up capital?",
            ],
            "out": "Make, buy or an in-between form, justified by cost and by what it protects of the advantage.",
            "trap": "Comparing only prices: a supplier with scale can be cheaper, yet high transaction costs can still favour integrating.",
        },
    },
    "tool_diversification": {
        "es": {
            "q": "¿Vale más el negocio nuevo dentro del grupo que fuera de él?",
            "steps": [
                "Clasifica el negocio nuevo: <b>relacionado</b>, nombrando el recurso o la actividad que comparte, o no relacionado, sin vínculos operativos.",
                "Si es relacionado, nombra la <b>sinergia</b> (economías de alcance o poder de mercado) y ponle un número en costes o ingresos.",
                "Si no lo es, di qué aporta el <b>centro corporativo</b>: funciones centrales, reestructuración o repartir la caja mejor que el mercado de capitales.",
                "Aplica las tres <b>pruebas</b>: sector atractivo, coste de entrada menor que el valor creado y un negocio que esté mejor dentro.",
            ],
            "out": "Si la diversificación crea valor, gracias a qué recurso compartido o papel del centro, y cuánto.",
            "trap": "Llamar sinergia a compartir clientes o nombre sin efecto en costes o ingresos, o diversificar por caja ociosa o prestigio.",
        },
        "en": {
            "q": "Is the new business worth more inside the group than outside it?",
            "steps": [
                "Classify the new business: <b>related</b>, naming the resource or activity it shares, or unrelated, with no operating links.",
                "If related, name the <b>synergy</b> (economies of scope or market power) and put a number on it in cost or revenue.",
                "If unrelated, say what the <b>corporate parent</b> adds: central functions, restructuring, or allocating cash better than the capital market.",
                "Run the three <b>tests</b>: an attractive industry, an entry cost below the value created, and a business better off inside.",
            ],
            "out": "Whether the diversification creates value, through which shared resource or parent role, and how much.",
            "trap": "Calling shared customers or names synergy when cost and revenue stay unchanged, or diversifying for spare cash or prestige.",
        },
    },
    "tool_intl_matrix": {
        "es": {
            "q": "¿Qué estrategia internacional piden las presiones del mercado y cuál sigue la empresa?",
            "steps": [
                "Mide la <b>presión por reducir costes</b> con evidencia: producto cercano a commodity, rivales de bajo coste, compradores que comparan precios.",
                "Mide la <b>presión por adaptación local</b>: gustos, normas técnicas o canales distintos, o gobiernos que exigen contenido local.",
                "Cruza ambas en el <b>cuadrante</b>: ambas bajas, internacional; solo la de costes, estandarización global; solo la de adaptación, multidoméstica; ambas altas, transnacional.",
                "Compara esa estrategia con la que la empresa sigue de verdad: el <b>desajuste</b> explica sus resultados.",
                "Reparte actividad a actividad qué se <b>estandariza</b> en la sede y qué adapta cada país.",
            ],
            "out": "La estrategia que encaja en cada mercado y qué actividades centralizar o adaptar para cerrar el desajuste.",
            "trap": "Llamar global a exportar un producto estándar sin escala ni localizaciones baratas: eso es la estrategia internacional.",
        },
        "en": {
            "q": "Which international strategy do the market's pressures call for, and which does the firm follow?",
            "steps": [
                "Gauge the <b>pressure to cut costs</b> with evidence: a near-commodity product, low-cost rivals, buyers who compare prices.",
                "Gauge the <b>pressure to adapt locally</b>: different tastes, technical standards or channels, or governments demanding local content.",
                "Cross them into the <b>quadrant</b>: both low, international; only cost, global standardisation; only adaptation, multidomestic; both high, transnational.",
                "Compare that strategy with the one the firm actually follows: the <b>mismatch</b> explains its results.",
                "Split activity by activity what is <b>standardised</b> at head office and what each country adapts.",
            ],
            "out": "The strategy that fits each market, and which activities to centralise or adapt to close the mismatch.",
            "trap": "Calling the export of a standard product global without scale or cheap locations: that is the international strategy.",
        },
    },
    "tool_platform": {
        "es": {
            "q": "¿Funciona la empresa como plataforma y gana dinero con cada encuentro?",
            "steps": [
                "Aplica la <b>prueba</b>: una plataforma apenas posee lo que se intercambia; si compra stock y lo revende, es un modelo lineal.",
                "Identifica los <b>lados</b> que empareja (clientes, vendedores, proveedores) y la comisión que cobra por cada encuentro.",
                "Comprueba el <b>efecto de red</b> cruzado: qué lado subvenciona para arrancar el bucle y si la red que importa es local.",
                "Calcula la <b>contribución por pedido</b> (comisión y tarifas menos pagos a proveedores, promociones y cobros) y el punto muerto: costes fijos entre contribución.",
            ],
            "out": "Si la plataforma gana dinero por pedido, cuántos pedidos necesita y qué palanca lo mueve: densidad o promociones.",
            "trap": "Confundir volumen con beneficio: los pedidos comprados con promociones pueden tener contribución negativa.",
        },
        "en": {
            "q": "Does the firm work as a platform, and does it earn money on each match?",
            "steps": [
                "Apply the <b>test</b>: a platform owns little of what changes hands; if it buys stock and resells it, it is a pipeline.",
                "Identify the <b>sides</b> it matches (customers, sellers, providers) and the commission it takes on each match.",
                "Check the cross-side <b>network effect</b>: which side it subsidises to start the loop, and whether the network that matters is local.",
                "Compute the <b>contribution per order</b> (commission and fees minus payouts, promotions and payment costs) and break-even: fixed costs over contribution.",
            ],
            "out": "Whether the platform makes money per order, how many orders it needs, and which lever moves it: density or promotions.",
            "trap": "Confusing volume with profit: orders bought with promotions can carry a negative contribution.",
        },
    },
    "tool_dbm": {
        "es": {
            "q": "¿Qué modelo de negocio digital tiene la empresa y hacia cuál debe moverse?",
            "steps": [
                "Sitúa su <b>conocimiento del cliente final</b>: parcial si vende por intermediarios, completo si es dueña de la relación.",
                "Sitúa su <b>diseño del negocio</b>: cadena de valor propia, o ecosistema si terceros, incluso rivales, venden a través de ella.",
                "Nombra el <b>modelo</b> y su ventaja digital: proveedor (contenido), omnicanal (experiencia de cliente), productor modular (plataforma) o impulsor del ecosistema (las tres).",
                "Propón un <b>movimiento</b> a otro modelo con un número (margen, ingresos o datos ganados) y su riesgo, casi siempre un conflicto de canal.",
            ],
            "out": "El cuadrante con evidencia, el riesgo de quedarse donde está y un movimiento cuantificado que la empresa puede alcanzar.",
            "trap": "Creer que vender en internet convierte a la empresa en impulsora del ecosistema, o recomendarlo sin contenido, experiencia ni plataforma.",
        },
        "en": {
            "q": "Which digital business model does the firm have, and which should it move to?",
            "steps": [
                "Place its <b>knowledge of the end customer</b>: partial if it sells through intermediaries, complete if it owns the relationship.",
                "Place its <b>business design</b>: its own value chain, or an ecosystem if third parties, even rivals, sell through it.",
                "Name the <b>model</b> and its digital advantage: supplier (content), omnichannel (customer experience), modular producer (platform) or ecosystem driver (all three).",
                "Propose one <b>move</b> to another model, with a number (margin, revenue or data gained) and its main risk, usually channel conflict.",
            ],
            "out": "The quadrant with evidence, the risk of staying put, and a sized move the firm can actually reach.",
            "trap": "Believing that selling online makes a firm an ecosystem driver, or recommending it without content, experience and platform.",
        },
    },
    "tool_esg": {
        "es": {
            "q": "¿Qué temas ambientales, sociales y de gobierno importan a la empresa, y con qué objetivo?",
            "steps": [
                "Enumera los temas propios de la empresa en cada pilar: <b>ambiental</b> (clima, residuos, agua), social (personas, proveedores) y gobierno corporativo (consejo, ética).",
                "Puntúa cada tema en la <b>matriz de materialidad</b>: importancia para los grupos de interés e impacto en el negocio, cada nota razonada.",
                "Quédate con los dos o tres <b>materiales</b>, altos en los dos ejes; el resto se gestiona, se informa o se vigila.",
                "Fija para cada uno un <b>objetivo</b> con indicador, fecha y responsable, y di si mueve ingresos, costes, riesgo o coste del capital.",
            ],
            "out": "Pocos temas materiales convertidos en objetivos medibles, con su efecto en el valor y en la nota de los inversores.",
            "trap": "Declarar todo material, o dejar temas materiales sin objetivo ni indicador: eso es greenwashing, no estrategia.",
        },
        "en": {
            "q": "Which environmental, social and governance topics matter to the firm, and with what target?",
            "steps": [
                "List the firm's own topics under each pillar: <b>environmental</b> (climate, waste, water), social (people, suppliers) and governance (board, ethics).",
                "Score each topic on the <b>materiality matrix</b>: importance to stakeholders and impact on the business, with a reason for each score.",
                "Keep the two or three <b>material</b> ones, high on both axes; the rest are managed, reported or monitored.",
                "Give each a <b>target</b> with indicator, date and owner, and say whether it moves revenue, cost, risk or the cost of capital.",
            ],
            "out": "A few material topics turned into measurable targets, with their effect on value and on investors' rating.",
            "trap": "Declaring everything material, or leaving material topics without a target or indicator: that is greenwashing, not strategy.",
        },
    },
    "tool_circular": {
        "es": {
            "q": "¿Cuánto valor de sus productos y materiales tira la empresa, y cómo conservarlo?",
            "steps": [
                "Traza el recorrido <b>lineal</b> del producto (materias primas, fabricar, usar, tirar) y señala dónde se pierde valor como desecho.",
                "Sitúa cada iniciativa en la <b>escalera de las R</b>: diseño (rechazar, repensar, reducir), alargar la vida (reutilizar a readaptar), reciclar o recuperar energía.",
                "Mide por <b>unidad de servicio</b>, material por año de uso o por kilómetro, para comparar alargar la vida con reciclar.",
                "Propón subir un <b>peldaño</b>: el bucle más corto que permita el negocio, con su modelo de ingresos (alquiler, recompra, repuestos).",
            ],
            "out": "El peldaño en que está la empresa, el siguiente que debe subir y el valor que conserva al hacerlo.",
            "trap": "Tomar el reciclaje por la mejor opción circular: es el bucle más largo y el que menos valor conserva.",
        },
        "en": {
            "q": "How much product and material value does the firm discard, and how to keep it?",
            "steps": [
                "Trace the product's <b>linear</b> path (raw materials, make, use, dispose) and mark where value is lost as waste.",
                "Place each initiative on the <b>R-ladder</b>: design (refuse, rethink, reduce), longer life (reuse to repurpose), recycle, or recover energy.",
                "Measure per <b>unit of service</b>, material per year of use or per kilometre, so a longer life can be compared with recycling.",
                "Propose climbing one <b>rung</b>: the tightest loop the business allows, with its revenue model (renting, buy-back, spare parts).",
            ],
            "out": "The rung the firm stands on, the next one to climb, and the value it keeps by doing so.",
            "trap": "Taking recycling as the best circular option: it is the loosest loop and keeps the least value.",
        },
    },
    "tool_hire_to_retire": {
        "es": {
            "q": "¿Sirve a la estrategia la gestión de personas, de la contratación a la salida?",
            "steps": [
                "Deduce de la estrategia qué <b>personas</b> necesita la empresa: cuántas, con qué habilidades y con qué facilidad se sustituyen.",
                "Recorre el <b>ciclo</b> con hechos del caso: planificar, reclutar o reducir, seleccionar, acoger y formar, evaluar, retribuir, carrera y salida.",
                "Recorre las cinco <b>decisiones estratégicas</b>: selección, promoción y colocación (la mezcla de hacer y comprar), evaluación, incentivos, desarrollo directivo y relaciones laborales.",
                "Contrasta cada decisión con la estrategia y entre sí; con cifras, compara el <b>coste</b> de las opciones, como despidos frente a desgaste natural.",
            ],
            "out": "Qué etapa del ciclo o decisión no encaja con la estrategia y qué opción, con su coste, la corrige.",
            "trap": "Confundir reclutar con seleccionar: el reclutamiento forma el grupo de candidatos y la selección lo filtra.",
        },
        "en": {
            "q": "Does people management, from hiring to exit, serve the strategy?",
            "steps": [
                "Derive from the strategy which <b>people</b> the firm needs: how many, with which skills, and how easily they can be replaced.",
                "Walk the <b>cycle</b> with case facts: plan, recruit or cut, select, onboard and train, appraise, pay, career and exit.",
                "Go through the five <b>strategic decisions</b>: selection, promotion and placement (the make-or-buy mix), appraisal, incentives, management development and labour relations.",
                "Test each decision against the strategy and the others; with figures, compare the <b>cost</b> of the options, such as layoffs against natural attrition.",
            ],
            "out": "Which stage of the cycle or decision does not fit the strategy, and which option, with its cost, fixes it.",
            "trap": "Confusing recruitment with selection: recruitment builds the pool of candidates, selection screens it.",
        },
    },
    "tool_lean_cycle": {
        "es": {
            "q": "¿Qué hipótesis del negocio hay que probar primero, y cómo, con el menor coste?",
            "steps": [
                "Nombra la <b>hipótesis</b> más arriesgada, de valor (¿lo quieren?) o de crecimiento (¿cómo llegarán clientes nuevos?), cuya falsedad hundiría el negocio.",
                "Crear: diseña el <b>producto mínimo viable</b>, la prueba más barata que pueda demostrar que esa hipótesis es falsa.",
                "Medir: elige una <b>métrica accionable</b>, como la conversión o la retención por cohorte, y fija su umbral antes de ver los datos.",
                "Aprender: si supera el umbral, <b>persevera</b> con la siguiente hipótesis; si no, pivota un bloque del modelo manteniendo la visión.",
            ],
            "out": "Perseverar o pivotar, y qué bloque cambiar: segmento de clientes, canal, modelo de ingresos o producto.",
            "trap": "Tomar el producto mínimo viable por una versión barata del producto final, o pivotar como si fuera empezar de cero.",
        },
        "en": {
            "q": "Which business hypothesis must be tested first, and how, at the lowest cost?",
            "steps": [
                "Name the riskiest <b>hypothesis</b>, about value (do they want it?) or growth (how will new customers arrive?), whose failure would sink the business.",
                "Build: design the <b>minimum viable product</b>, the cheapest test that could prove that hypothesis wrong.",
                "Measure: choose one <b>actionable metric</b>, such as conversion or cohort retention, and set its threshold before seeing the data.",
                "Learn: if it clears the threshold, <b>persevere</b> with the next hypothesis; if not, pivot one block of the model and keep the vision.",
            ],
            "out": "Persevere or pivot, and which block to change: customer segment, channel, revenue model or product.",
            "trap": "Taking the minimum viable product for a cheap version of the final product, or treating a pivot as starting over.",
        },
    },
    "tool_7s": {
        "es": {
            "q": "¿Está la organización preparada para ejecutar la estrategia, y qué pieza falla?",
            "steps": [
                "Fija la <b>estrategia</b> en una frase: es la vara con la que se juzgan las otras seis S.",
                "Juzga las S duras, <b>estructura</b> y sistemas: quién decide, y qué miden y premian los indicadores y los incentivos.",
                "Juzga las S blandas, <b>estilo</b>, personal y habilidades, y los valores compartidos del centro, cada una con evidencia: ¿encaja o tira en contra?",
                "Nombra el <b>eslabón más débil</b> y qué cambiar primero: las S duras cambian en meses; las blandas, en años.",
            ],
            "out": "Un veredicto: qué S rompe el ajuste con la estrategia y un plan que empieza por ella.",
            "trap": "Dar siete definiciones sin juzgarlas frente a la estrategia, o confundir personal (quiénes son) con habilidades (qué sabe hacer la organización).",
        },
        "en": {
            "q": "Is the organisation ready to execute the strategy, and which piece is failing?",
            "steps": [
                "State the <b>strategy</b> in one sentence: it is the yardstick for judging the other six S.",
                "Judge the hard S, <b>structure</b> and systems: who decides, and what the indicators and incentives measure and reward.",
                "Judge the soft S, <b>style</b>, staff and skills, and the shared values at the centre, with evidence: fit or pull against?",
                "Name the <b>weakest link</b> and what to change first: hard S change in months, soft S in years.",
            ],
            "out": "A verdict: which S breaks the fit with the strategy, and a plan that starts with it.",
            "trap": "Giving seven definitions without judging them against the strategy, or confusing staff (the people) with skills (what the organisation can do).",
        },
    },
    "tool_bsc": {
        "es": {
            "q": "¿Cómo saber si la estrategia funciona, y por qué, antes de verlo en las cuentas?",
            "steps": [
                "Empieza por la base, <b>aprendizaje y crecimiento</b>: qué habilidades, sistemas y cultura necesitan las personas para ejecutar la estrategia.",
                "Sube a <b>procesos internos</b>, los pocos en que hay que destacar, y a clientes, lo que deben percibir los segmentos objetivo.",
                "Remata con la perspectiva <b>financiera</b> y une los objetivos con flechas de causa y efecto: así se dibuja el mapa estratégico.",
                "Completa cada objetivo con su <b>indicador</b>, su valor actual según el caso, una meta con fecha y la acción que la moverá.",
            ],
            "out": "Un mapa estratégico corto, de causa y efecto, con indicadores adelantados que avisan antes que los resultados financieros.",
            "trap": "Poner indicadores en cuatro cajas sin metas, fechas ni flechas de causa y efecto: eso es un panel, no una estrategia.",
        },
        "en": {
            "q": "How can we tell whether the strategy works, and why, before the accounts show it?",
            "steps": [
                "Start at the base, <b>learning and growth</b>: which skills, systems and culture people need to carry out the strategy.",
                "Move up to <b>internal processes</b>, the few the firm must excel at, and to customers, what the target segments must see.",
                "Top it with the <b>financial</b> perspective and link the objectives with cause-and-effect arrows: that draws the strategy map.",
                "Complete each objective with its <b>indicator</b>, its current value from the case, a target with a date and the action to move it.",
            ],
            "out": "A short cause-and-effect strategy map, with leading indicators that warn before the financial results do.",
            "trap": "Putting indicators in four boxes without targets, dates or cause-and-effect arrows: that is a dashboard, not a strategy.",
        },
    },
}
