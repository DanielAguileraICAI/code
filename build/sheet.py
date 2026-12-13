"""The course study sheet (ficha de estudio) as the cheat sheet that opens the Summary view.

Source: the study sheet handed out for the final exam, translated to English with the Spanish course terms in brackets.
Each tool links to the theory step that develops it (the link is checked against the units at build time).
"""
import re

HOW = ("For each tool learn three things: the one-line definition, the question it answers and the phase where it fits. "
       "Then apply it to the module's case and to a company you know.")

# phase: (number, title, question, line, modules); module: (label, title, case, line, tools)
# tool: (name, spanish term or "", definition, question, step id)
PHASES = [
    (1, "Introduction to strategy", "What is strategy and what is it for?",
     "Strategy is choosing a unique, sustainable position, not doing the same thing better (Porter).",
     [("Module 1", "Introduction to strategy", "elBulli", "", [
         ("Vision", "visión", "The picture of the future the company wants to reach in the long run", "Where do we want to get to?", "u2-mvv"),
         ("Mission", "misión", "Why the company exists: what it does, for whom and how", "What do we exist for?", "u2-mvv"),
         ("Values", "valores", "The principles that guide behaviour and decisions", "How do we behave?", "u2-mvv"),
         ("Purpose", "propósito", "A contribution beyond profit that gives the organisation its meaning", "Why does what we do matter?", "u2-mvv"),
         ("Value", "valor", "The benefit the customer perceives against the cost of getting it", "What do we bring?", "u2-value"),
         ("Stakeholders", "grupos de interés", "The people or groups the company affects or that affect it", "Whom must we answer to?", "u2-stakeholders"),
         ("Lean Startup", "", "Build, measure and learn with minimum viable products", "How do we validate a business model quickly and cheaply?", "u2-lean"),
     ])]),
    (2, "Strategic analysis", "Where are we, outside and inside the company?",
     "The environment first (external), then the company itself (internal); the SWOT joins the two views.",
     [("Module 2", "External factors", "McDonald's", "", [
         ("PESTEL analysis", "", "A review of the political, economic, social, technological, ecological and legal factors of the macro-environment", "Which trends in the environment affect us?", "u3-pestel"),
         ("Porter's five forces", "cinco fuerzas", "Rivalry, new entrants, substitutes, buyer power and supplier power set an industry's profitability", "Is this industry worth competing in?", "u3-five-forces"),
         ("Porter's Diamond", "diamante", "Four factors (factor conditions, demand, related industries, rivalry) explain why a country or region wins in an industry", "Why is this territory competitive in this industry?", "u3-diamond"),
     ]),
      ("Module 3", "Internal factors", "Inditex", "", [
         ("SWOT", "DAFO", "Internal strengths and weaknesses crossed with external opportunities and threats", "What is our starting position?", "u4-swot"),
         ("Value chain", "cadena de valor", "Primary and support activities that create value for the customer and margin for the company", "Where do we create (or lose) value?", "u4-value-chain"),
         ("Resource-based view", "RBV, VRIO", "A sustained advantage comes from resources and capabilities that are valuable, rare, inimitable and organised", "What do we have that others cannot copy?", "u4-vrio"),
         ("BCG matrix", "matriz BCG", "Businesses by relative share and market growth: stars, cash cows, question marks and dogs", "Which businesses do we invest in or divest?", "u4-bcg"),
         ("McKinsey (GE) matrix", "", "Industry attractiveness crossed with competitive strength in nine cells", "Where do we put resources first?", "u4-ge"),
         ("A.D. Little matrix", "", "Each business placed by life-cycle stage and competitive position", "Which strategy does each business need given its maturity?", "u4-adl"),
     ])]),
    (3, "Strategic design", "How do we win the market?",
     "Six modules: two on how to compete and grow (competitive and corporate), four on today's levers: technology, sustainability, talent and globalisation.",
     [("Module 4", "Competitive strategies", "Starbucks", "", [
         ("Competitive advantage", "ventaja competitiva", "A feature that lets the company earn above the industry average, and keep doing it", "Why do customers choose us?", "u6-generic"),
         ("Cost leadership", "liderazgo en costes", "Being the lowest-cost producer in the industry, to compete on price or on margin", "Can we be the cheapest?", "u6-sources"),
         ("Differentiation", "diferenciación", "Offering something unique the customer pays more for", "Can we be different and valuable?", "u6-sources"),
         ("Blue ocean (Kim and Mauborgne)", "océano azul", "Creating a new market space with no competition by eliminating, reducing, raising and creating attributes", "How do we make the competition irrelevant?", "u6-blue-ocean"),
     ]),
      ("Module 5", "Corporate strategies", "The Walt Disney Company", "", [
         ("Ansoff matrix", "", "Four growth paths by product and market: penetration, product development, market development, diversification", "Where do we grow?", "u7-ansoff"),
         ("Integration", "integración", "Taking on the activities of suppliers or customers (vertical) or of competitors (horizontal)", "Do we make, buy or ally?", "u7-integration"),
         ("Diversification", "diversificación", "Entering new businesses, related or not to the current one", "Should we widen the portfolio?", "u7-diversification"),
         ("Restructuring", "reestructuración", "Reshaping the portfolio or the organisation by selling, closing or reorganising businesses", "What do we stop doing?", "u7-restructuring"),
     ]),
      ("Module 6", "Competing through technology", "Netflix",
       "The core tool is the DBM framework (MIT CISR; Weill and Woerner): knowledge of the end customer crossed with business design (value chain or ecosystem) gives four digital business models. Ecosystem drivers do best on growth, margin, customer experience and time to market; suppliers come last.",
       "dbm"),
      ("Module 7", "Competing through sustainability", "IKEA", "", [
         ("ESG", "ASG", "Environmental, social and governance criteria that investors and regulators use to judge the company", "How are we measured beyond the financials?", "u8-esg"),
         ("SDGs", "ODS", "The UN's 17 Sustainable Development Goals for 2030, the reference for setting commitments", "Which global challenges do we contribute to?", "u8-esg"),
         ("Materiality", "materialidad", "Finding the sustainability topics that matter most to the company and its stakeholders", "Which sustainability topics should we focus on?", "u8-esg"),
         ("Circular economy", "economía circular", "Designing to reuse, repair and recycle, closing the materials loop", "How do we cut waste and dependence on resources?", "u8-circular"),
         ("Decarbonised economy", "economía descarbonizada", "A business model that cuts or removes carbon emissions", "How do we compete in a world with CO₂ limits?", "u8-circular"),
     ]),
      ("Module 8", "Competing through talent", "Glovo", "", [
         ("From-hire-to-retire model", "", "Managing the whole employee cycle: attraction, selection, development, appraisal, pay, promotion and retention", "How do we turn talent into a competitive advantage?", "u8-hr-cycle"),
     ]),
      ("Module 9", "Competing through globalisation", "Amazon in emerging markets", "", [
         ("Internationalisation matrix", "matriz de internacionalización", "Pressure to cut costs crossed with pressure to adapt locally: global, multidomestic, transnational and international strategies", "Do we standardise or adapt when we go abroad?", "u9-matrix"),
     ])]),
    (4, "Strategic implementation", "How do we execute and measure the strategy?",
     "A strategy is only worth something if it is executed: leadership, an aligned organisation and a control system that measures progress.",
     [("Module 10", "Implementation", "Mapfre adapting its strategy to Latin America", "", [
         ("McKinsey 7S", "7S", "Seven elements that must line up: strategy, structure, systems, style, staff, skills and shared values", "Is the organisation ready to execute the strategy?", "u10-7s"),
         ("Balanced Scorecard (Kaplan and Norton)", "cuadro de mando integral", "Turns the strategy into objectives and indicators in four perspectives: financial, customer, internal processes, learning", "How do we know whether the strategy works?", "u10-bsc"),
         ("Leadership", "liderazgo", "The ability to move the organisation towards the chosen strategy", "Who drives the change, and how?", "u10-leadership"),
         ("Planning and control systems", "sistemas de planificación y control", "Processes that set objectives, allocate resources and compare results with the plan to correct course", "What deviations are there and what do we correct?", "u10-control"),
     ])]),
]

# the four digital business models (DBM), module 6
DBM = [
    ("Supplier", "proveedor", "Makes and sells through other companies; knows the end customer only in part",
     "Best product at the best cost, and good access to the intermediary; content is the advantage",
     "Loses power and is pushed to cut prices as everything goes digital; the industry consolidates",
     "How do we avoid becoming a commodity with no tie to the customer?", "Sony, Vanguard, P&amp;G, Flex"),
    ("Omnichannel", "omnicanal", "An integrated value chain giving a multi-product, multi-channel experience; aims to own the customer relationship",
     "Solves life events with bundles of products; customer experience is the advantage",
     "Keeps pushing products in silos instead of joining up the channels",
     "How do we know the customer better and serve them in any channel?", "USAA, BBVA, Walmart, Dunkin' Donuts"),
    ("Modular producer", "productor modular", "A plug-and-play product or service that fits into anyone's ecosystem through APIs",
     "Among the best at its core activity and keeps innovating; the platform is the advantage",
     "Hyper-competitive, commoditised market where only the top three or four make money; sees only part of the customer data",
     "How do we become the piece every ecosystem wants to plug in?", "PayPal, Kabbage, Amazon Web Services"),
    ("Ecosystem driver", "impulsor de ecosistema", "Runs a coordinated network of companies, devices and customers and becomes the go-to destination in a domain",
     "Strong brand, a two-sided platform and data from every interaction; charges rents to participants; needs all three advantages (content, experience, platform)",
     "The hardest to reach: needs every capability of the other models plus strong digital governance; only one or two fit per domain",
     "How do we become where the customer goes for a whole domain?", "Amazon, Fidelity, WeChat, Aetna, Netflix"),
]
DBM_MORE = ("Also in the module: platform (the processes, data and infrastructure that deliver the content), ecosystem "
            "(a coordinated network of companies, devices and customers), D2C and subscription models, and digitising the value chain.")


W_EN = {"h": 'The study sheet <span class="ss-es">(ficha de estudio)</span>', "case": "Case:", "wins": "Wins by", "risk": "Main risk", "open": "Open", "go": "Theory"}
W_ES = {"h": 'La ficha de estudio', "case": "Caso:", "wins": "Cómo gana dinero y compite:", "risk": "Riesgo principal:", "open": "Abrir", "go": "Teoría"}
W = W_EN

# ---- Spanish edition: the study sheet as the course handed it out (the "·" separators replaced)
HOW_ES = ("Para cada herramienta, aprende la definición, la pregunta que responde y en qué fase del curso encaja. "
          "Después intenta aplicarla al caso de su módulo y a una empresa que conozcas.")
PHASES_ES = [
    (1, "Introducción a la estrategia", "¿Qué es la estrategia y para qué sirve?",
     "La estrategia es elegir una posición única y sostenible, no hacer lo mismo mejor (Porter).",
     [("Módulo 1", "Introducción a la estrategia", "El Bulli", "", [
         ("Visión", "", "Imagen del futuro que la empresa quiere alcanzar a largo plazo", "¿Dónde queremos llegar?", "u2-mvv"),
         ("Misión", "", "Razón de ser de la empresa: qué hace, para quién y cómo", "¿Para qué existimos?", "u2-mvv"),
         ("Valores", "", "Principios que guían el comportamiento y las decisiones", "¿Cómo nos comportamos?", "u2-mvv"),
         ("Propósito", "", "Contribución más allá del beneficio que da sentido a la organización", "¿Por qué importa lo que hacemos?", "u2-mvv"),
         ("Valor", "", "Beneficio percibido por el cliente frente al coste de obtenerlo", "¿Qué aportamos?", "u2-value"),
         ("Grupos de interés", "stakeholders", "Personas o colectivos afectados por la empresa o que la afectan", "¿A quién debemos responder?", "u2-stakeholders"),
         ("Lean Startup", "", "Método de emprendimiento basado en construir, medir y aprender con productos mínimos viables", "¿Cómo validar un modelo de negocio rápido y barato?", "u2-lean"),
     ])]),
    (2, "Análisis estratégico", "¿Dónde estamos, fuera y dentro de la empresa?",
     "Primero el entorno (externo) y después la propia empresa (interno); el DAFO une las dos miradas.",
     [("Módulo 2", "Factores externos", "McDonald's", "", [
         ("Análisis PESTEL", "", "Revisión de los factores político, económico, social, tecnológico, ecológico y legal del macroentorno", "¿Qué tendencias del entorno nos afectan?", "u3-pestel"),
         ("Cinco fuerzas de Porter", "", "Rivalidad, nuevos entrantes, sustitutivos, poder de clientes y poder de proveedores determinan la rentabilidad de una industria", "¿Es atractivo competir en este sector?", "u3-five-forces"),
         ("Diamante de Porter", "", "Cuatro factores (condiciones de factores, demanda, sectores afines y rivalidad) explican la ventaja competitiva de un país o región", "¿Por qué un territorio es competitivo en una industria?", "u3-diamond"),
     ]),
      ("Módulo 3", "Factores internos", "Inditex", "", [
         ("DAFO", "SWOT", "Cruce de debilidades y fortalezas internas con amenazas y oportunidades externas", "¿Cuál es nuestra posición de partida?", "u4-swot"),
         ("Cadena de valor", "", "Actividades primarias y de apoyo que crean valor para el cliente y margen para la empresa", "¿Dónde creamos (o perdemos) valor?", "u4-value-chain"),
         ("RBV (visión basada en recursos)", "VRIO", "La ventaja sostenible nace de recursos y capacidades valiosos, raros, inimitables y organizados (VRIO)", "¿Qué tenemos que otros no puedan copiar?", "u4-vrio"),
         ("Matriz BCG", "", "Clasifica negocios por cuota relativa y crecimiento del mercado: estrellas, vacas, interrogantes y perros", "¿En qué negocios invertir o desinvertir?", "u4-bcg"),
         ("Matriz McKinsey (GE)", "", "Cruza atractivo del sector con fortaleza competitiva en nueve celdas", "¿Dónde priorizar recursos?", "u4-ge"),
         ("Matriz A.D. Little", "", "Posiciona cada negocio según su fase del ciclo de vida y su posición competitiva", "¿Qué estrategia pide cada negocio según su madurez?", "u4-adl"),
     ])]),
    (3, "Diseño estratégico", "¿Cómo ganamos mercado?",
     "Seis módulos: dos sobre cómo competir y crecer (competitivas y corporativas) y cuatro palancas actuales (tecnología, sostenibilidad, talento y globalización).",
     [("Módulo 4", "Estrategias competitivas", "Starbucks", "", [
         ("Ventaja competitiva", "", "Característica que permite obtener rentabilidad superior a la media del sector de forma sostenida", "¿Por qué nos eligen a nosotros?", "u6-generic"),
         ("Liderazgo en costes", "", "Ser el productor de menor coste del sector para competir en precio o margen", "¿Podemos ser los más baratos?", "u6-sources"),
         ("Diferenciación", "", "Ofrecer algo único por lo que el cliente paga más", "¿Podemos ser distintos y valiosos?", "u6-sources"),
         ("Océano azul (Kim y Mauborgne)", "", "Crear un espacio de mercado nuevo sin competencia eliminando, reduciendo, aumentando y creando atributos", "¿Cómo hacer irrelevante a la competencia?", "u6-blue-ocean"),
     ]),
      ("Módulo 5", "Estrategias corporativas", "The Walt Disney Company", "", [
         ("Matriz de Ansoff", "", "Cuatro vías de crecimiento según producto y mercado: penetración, desarrollo de producto, desarrollo de mercado y diversificación", "¿Por dónde crecemos?", "u7-ansoff"),
         ("Integración", "", "Incorporar actividades de proveedores o clientes (vertical) o de competidores (horizontal)", "¿Hacemos, compramos o nos aliamos?", "u7-integration"),
         ("Diversificación", "", "Entrar en negocios nuevos, relacionados o no con el actual", "¿Conviene ampliar la cartera de negocios?", "u7-diversification"),
         ("Reestructuración", "", "Reordenar la cartera o la organización vendiendo, cerrando o reorganizando negocios", "¿Qué dejamos de hacer?", "u7-restructuring"),
     ]),
      ("Módulo 6", "Compitiendo desde la tecnología", "Netflix",
       "Herramienta central: el marco DBM (MIT CISR; Weill y Woerner), que cruza el conocimiento del cliente final con el diseño de negocio (cadena de valor o ecosistema) y da cuatro modelos de negocio digital. El impulsor de ecosistema rinde mejor en crecimiento, margen, experiencia y tiempo al mercado; el proveedor queda último.",
       "dbm"),
      ("Módulo 7", "Compitiendo desde la sostenibilidad", "Ikea", "", [
         ("ESG", "ASG", "Criterios ambientales, sociales y de gobernanza con los que inversores y reguladores evalúan a la empresa", "¿Cómo nos miden más allá de lo financiero?", "u8-esg"),
         ("ODS", "", "Los 17 objetivos de desarrollo sostenible de la ONU para 2030, referencia para fijar compromisos", "¿A qué retos globales contribuimos?", "u8-esg"),
         ("Materialidad", "", "Identificación de los asuntos de sostenibilidad más relevantes para la empresa y sus grupos de interés", "¿En qué temas de sostenibilidad debemos centrarnos?", "u8-esg"),
         ("Economía circular", "", "Diseñar para reutilizar, reparar y reciclar, cerrando el ciclo de materiales", "¿Cómo reducir residuos y dependencia de recursos?", "u8-circular"),
         ("Economía descarbonizada", "", "Modelo de negocio que reduce o elimina las emisiones de carbono", "¿Cómo competimos en un mundo con restricciones de CO₂?", "u8-circular"),
     ]),
      ("Módulo 8", "Compitiendo desde el talento", "Glovo", "", [
         ("Modelo from-hire-to-retire", "", "Gestión del ciclo completo del empleado: atracción, selección, desarrollo, evaluación, compensación, promoción y retención", "¿Cómo convertimos el talento en ventaja competitiva?", "u8-hr-cycle"),
     ]),
      ("Módulo 9", "Compitiendo desde la globalización", "Amazon en mercados emergentes", "", [
         ("Matriz de internacionalización", "", "Cruza la presión por reducir costes con la presión por adaptarse localmente: estrategias global, multidoméstica, transnacional e internacional", "¿Estandarizamos o adaptamos al salir fuera?", "u9-matrix"),
     ])]),
    (4, "Implantación estratégica", "¿Cómo ejecutamos y medimos la estrategia?",
     "Una estrategia solo vale si se ejecuta: liderazgo, organización alineada y un sistema de control que mida el avance.",
     [("Módulo 10", "Implantación", "Mapfre y la adaptación de su estrategia al mercado latinoamericano", "", [
         ("Modelo de las 7S (McKinsey)", "", "Siete elementos que deben estar alineados: estrategia, estructura, sistemas, estilo, personal (staff), habilidades (skills) y valores compartidos", "¿Está la organización preparada para ejecutar la estrategia?", "u10-7s"),
         ("Balanced Scorecard (Kaplan y Norton)", "cuadro de mando integral", "Cuadro de mando que traduce la estrategia en objetivos e indicadores en cuatro perspectivas: financiera, clientes, procesos internos y aprendizaje", "¿Cómo medimos si la estrategia funciona?", "u10-bsc"),
         ("Liderazgo", "", "Capacidad de movilizar a la organización hacia la estrategia definida", "¿Quién impulsa el cambio y cómo?", "u10-leadership"),
         ("Sistemas de planificación y control", "", "Procesos que fijan objetivos, asignan recursos y comparan resultados con lo previsto para corregir", "¿Qué desviaciones hay y qué corregimos?", "u10-control"),
     ])]),
]
DBM_ES = [
    ("Proveedor", "supplier", "Produce y vende a través de otras empresas; conoce solo parcialmente al cliente final",
     "Ser el mejor producto al mejor coste y tener buen acceso al intermediario; contenido como ventaja",
     "Perder poder y verse forzado a bajar precios a medida que todo se digitaliza; consolidación del sector",
     "¿Cómo evitar quedar relegado a commodity sin relación con el cliente?", "Sony, Vanguard, P&amp;G, Flex"),
    ("Omnicanal", "omnichannel", "Cadena de valor integrada que ofrece una experiencia multiproducto y multicanal; aspira a poseer la relación con el cliente",
     "Resolver eventos vitales con paquetes de productos; experiencia de cliente como ventaja",
     "Seguir empujando producto en silos en lugar de integrar canales",
     "¿Cómo conocer mejor al cliente y servirle de forma integrada en cualquier canal?", "USAA, BBVA, Walmart, Dunkin' Donuts"),
    ("Productor modular", "modular producer", "Producto o servicio plug-and-play que encaja en cualquier ecosistema ajeno, vía APIs",
     "Ser de los mejores en su actividad núcleo e innovar sin parar; plataforma como ventaja",
     "Mercado hipercompetitivo y commoditizado: solo los tres o cuatro primeros ganan dinero; ve solo parte de los datos del cliente",
     "¿Cómo ser la pieza que todos los ecosistemas quieren conectar?", "PayPal, Kabbage, Amazon Web Services"),
    ("Impulsor de ecosistema", "ecosystem driver", "Organiza una red coordinada de empresas, dispositivos y clientes y se convierte en el destino de referencia de un dominio",
     "Marca fuerte, plataforma de doble cara, datos de todas las interacciones; cobra rentas a los participantes; necesita las tres ventajas (contenido, experiencia, plataforma)",
     "El más difícil de lograr: exige todas las capacidades de los otros modelos y gobernanza digital robusta; solo cabe uno o dos por dominio",
     "¿Cómo convertirse en el destino al que acude el cliente para todo un dominio?", "Amazon, Fidelity, WeChat, Aetna, Netflix"),
]
DBM_MORE_ES = ("Otros conceptos del módulo: plataforma (procesos, datos e infraestructura con los que se entrega el contenido), ecosistema "
               "(red coordinada de empresas, dispositivos y clientes), modelos D2C y de suscripción, y digitalización de la cadena de valor.")


def use(lang):
    """Switch the module's data to one language before building (sheetquiz reads the same globals)."""
    global HOW, PHASES, DBM, DBM_MORE, W
    if lang == "es":
        HOW, PHASES, DBM, DBM_MORE, W = HOW_ES, PHASES_ES, DBM_ES, DBM_MORE_ES, W_ES


def _numbers(units):
    out = {}
    for u in units:
        for ci, ch in enumerate(u.CHAPTERS, 1):
            for si, st in enumerate(ch["steps"], 1):
                out[st["id"]] = "%d.%d" % (u.N, ci) if len(ch["steps"]) == 1 else "%d.%d.%d" % (u.N, ci, si)
    return out


def check(units):
    num = _numbers(units)
    ids = [t[4] for p in PHASES for m in p[4] if isinstance(m[4], list) for t in m[4]] + ["u8-dbm", "u8-platforms"]
    bad = [i for i in ids if i not in num]
    if bad:
        raise SystemExit("sheet.py: unknown step ids %s" % bad)
    blob = repr(PHASES) + repr(DBM) + HOW + DBM_MORE + repr(PHASES_ES) + repr(DBM_ES) + HOW_ES + DBM_MORE_ES
    if "·" in blob:
        raise SystemExit("sheet.py: middle dot found")


def html(units):
    if len(units) < 12:          # a partial build (--only): the sheet links every unit, so leave it out
        return ""
    check(units)
    num = _numbers(units)

    def go(sid):
        return '<a class="ss-go" href="#%s" title="%s %s">%s ↗</a>' % (sid, W["open"], num[sid], W["go"])

    o = ['<div class="ss" id="sm-sheet"><h2>%s</h2>' % W["h"],
         '<p class="ss-how">%s</p>' % HOW, '<ol class="ss-phases">']
    for n, title, q, line, mods in PHASES:
        o.append('<li><a href="#ss-p%d"><b>%d</b><span>%s</span><i>%s</i></a></li>' % (n, n, title, q))
    o.append("</ol>")
    for n, title, q, line, mods in PHASES:
        o.append('<div class="ss-phase" id="ss-p%d"><h3><b>%d</b>%s<i>%s</i></h3><p class="ss-line">%s</p>' % (n, n, title, q, line))
        for label, mt, case, mline, tools in mods:
            o.append('<div class="ss-mod"><h4><span class="ss-m">%s</span>%s<span class="ss-case">%s %s</span></h4>' % (label, mt, W["case"], case))
            if mline:
                o.append('<p class="ss-line">%s</p>' % mline)
            if tools == "dbm":
                o.append('<div class="ss-dbm">')
                for name, es, what, wins, risk, qq, ex in DBM:
                    o.append('<div class="ss-dbm-c"><p class="ss-t">%s <span class="ss-es">(%s)</span></p><p>%s</p>'
                             '<p><b>%s</b> %s</p><p><b>%s</b> %s</p><p class="ss-q">%s</p><p class="ss-ex">%s</p></div>'
                             % (name, es, what, W["wins"], wins, W["risk"], risk, qq, ex))
                o.append('</div><p class="ss-more">%s %s %s</p>' % (DBM_MORE, go("u8-dbm"), go("u8-platforms")))
            else:
                o.append('<div class="ss-rows">')
                for name, es, d, qq, sid in tools:
                    o.append('<div class="ss-row"><p class="ss-t">%s%s</p><p class="ss-d">%s</p><p class="ss-q">%s</p>%s</div>'
                             % (name, ' <span class="ss-es">(%s)</span>' % es if es else "", d, qq, go(sid)))
                o.append("</div>")
            o.append("</div>")
        o.append("</div>")
    o.append("</div>")
    return "".join(o)


def plain_count():
    return sum(len(m[4]) if isinstance(m[4], list) else len(DBM) for p in PHASES for m in p[4])


if __name__ == "__main__":
    print(plain_count(), "tools;", re.sub(r"\s+", " ", HOW)[:60])
