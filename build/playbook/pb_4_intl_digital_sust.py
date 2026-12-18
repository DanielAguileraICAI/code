ENTRIES = [
    # ================================================================== intl
    dict(id="intl-motives", group="intl", step="u9-motives",
         en=dict(
             name="Motives and risks of going abroad",
             ask=["Why did [company] decide to go abroad? Assess its motives and the risks it took on.",
                  "Which risks does [company] face in [country], and how should it manage them?",
                  "Is offshoring [activity] to [country] worth it?"],
             tool="Motives and risks of internationalisation: a firm goes abroad to grow and spread fixed costs, to place each activity where it "
                  "works best, to spread risk and to learn, and must net those gains of political, economic, currency and management risk.",
             first="[Company] went abroad mainly to [grow beyond a home share of X% / cut costs / spread risk / learn], and the risk that bites "
                   "hardest is [political / economic / currency / management] risk in [country].",
             grid=dict(head=["Motive or risk", "Evidence from the case (with a figure)", "Verdict or fix"],
                       rows=[["Growth and shared fixed costs", "[home share, saturation, size of the new market: a figure]", "[strong / weak]"],
                             ["Location (each activity where it works best)", "[a cheaper or better place for an activity: a wage or cost gap]", "[...]"],
                             ["Spreading risk", "[dependence on one market or currency: share of sales at home]", "[does the new country spread risk or add it?]"],
                             ["Learning", "[what the firm learns abroad and can use at home]", "[...]"],
                             ["Political and economic risk", "[rule changes, expropriation, piracy]", "[fix: local partner, several countries, IP protection]"],
                             ["Currency risk", "[sales in local currency, costs at home: value at home = local sales ÷ exchange rate]", "[fix: costs in the same currency, forwards]"],
                             ["Management risk", "[distance between headquarters and the country: decisions, culture, time zones]", "[fix: local managers with real decision rights]"]]),
             close="Conclusion: [main motive] justifies going abroad only if [company] manages [key risk] through [fix]; otherwise [recommendation].",
             ex="Termoibérica went abroad to grow and spread risk: it already held 23% of the Iberian market while Japanese and Chinese groups "
                "entered 20% cheaper; the risk that bit hardest was management risk, with product decisions taken in Paterna committees where no "
                "subsidiary had a voice.",
             trap="Giving growth as a motive without a number; claiming risk spreading when the new country adds risk; confusing offshoring (another "
                  "country) with outsourcing (another firm), or quoting the offshore wage saving before the hidden costs."),
         es=dict(
             name="Motivos y riesgos de salir al exterior",
             ask=["¿Por qué decidió [empresa] salir al exterior? Valora sus motivos y los riesgos que asumió.",
                  "¿Qué riesgos afronta [empresa] en [país] y cómo debería gestionarlos?",
                  "¿Compensa deslocalizar [actividad] a [país]?"],
             tool="Motivos y riesgos de la internacionalización: una empresa sale fuera para crecer y repartir costes fijos, situar cada actividad "
                  "donde mejor funciona, repartir el riesgo y aprender, y debe descontar de esas ganancias los riesgos político, económico, de divisa "
                  "y de gestión.",
             first="[Empresa] salió al exterior sobre todo para [crecer más allá de una cuota nacional del X% / reducir costes / repartir el riesgo / "
                   "aprender], y el riesgo que más pesa es el [político / económico / de divisa / de gestión] en [país].",
             grid=dict(head=["Motivo o riesgo", "Evidencia del caso (con una cifra)", "Veredicto o solución"],
                       rows=[["Crecer y repartir costes fijos", "[cuota en casa, saturación, tamaño del nuevo mercado: una cifra]", "[fuerte / débil]"],
                             ["Localización (cada actividad donde mejor funciona)", "[un lugar más barato o mejor para una actividad: una diferencia de salario o de coste]", "[...]"],
                             ["Repartir el riesgo", "[dependencia de un mercado o una divisa: peso de las ventas en casa]", "[¿el nuevo país reparte el riesgo o lo añade?]"],
                             ["Aprender", "[lo que la empresa aprende fuera y puede usar en casa]", "[...]"],
                             ["Riesgo político y económico", "[cambios de normas, expropiación, piratería]", "[solución: socio local, varios países, protección de la propiedad intelectual]"],
                             ["Riesgo de divisa", "[ventas en moneda local, costes en casa: valor en casa = ventas locales ÷ tipo de cambio]", "[solución: costes en la misma moneda, seguros de cambio]"],
                             ["Riesgo de gestión", "[distancia entre la sede y el país: decisiones, cultura, husos horarios]", "[solución: directivos locales con capacidad real de decisión]"]]),
             close="Conclusión: [motivo principal] justifica salir fuera solo si [empresa] gestiona [riesgo clave] mediante [solución]; si no, [recomendación].",
             ex="Termoibérica salió fuera para crecer y repartir el riesgo: ya tenía el 23% del mercado ibérico mientras grupos japoneses y chinos "
                "entraban con precios un 20% más bajos; el riesgo que más pesó fue el de gestión, con las decisiones de producto tomadas en comités "
                "de Paterna donde ninguna filial tenía voz.",
             trap="Dar el crecimiento como motivo sin una cifra; alegar que se reparte el riesgo cuando el nuevo país lo añade; confundir deslocalizar "
                  "(otro país) con externalizar (otra empresa), o anunciar el ahorro salarial antes de descontar los costes ocultos.")),

    dict(id="cage-distance", group="intl", step="u9-cage",
         en=dict(
             name="CAGE distance",
             ask=["Use the CAGE framework to compare [country A] and [country B] as destinations for [company].",
                  "How far is [country] from [home country] for a business like [company], and what should it change to shorten the distance?"],
             tool="CAGE: the distance between a home and a host country on four dimensions, cultural, administrative, geographic and economic, "
                  "which lowers trade and raises the cost of serving the market.",
             first="From [home country], [host country] is [close / far] for [company]: [one or two distances] bite hardest in this industry, "
                   "while [another distance] is small.",
             grid=dict(head=["Distance", "Level", "Evidence from the case (with a figure)", "How the firm shortens it"],
                       rows=[["Cultural", "[high / medium / low]", "[language, habits, trust; what customers buy and why]", "[localise the offer, hire local managers]"],
                             ["Administrative", "[...]", "[trade bloc, currency, certification, tariffs, rules for foreign firms: months or %]", "[local partner, a model that complies]"],
                             ["Geographic", "[...]", "[km, weeks of delivery, time zones]", "[local stock, assembly or production]"],
                             ["Economic", "[...]", "[income per head, infrastructure, price sensitivity: a price gap]", "[cheaper range, other ways to pay]"]]),
             close="Conclusion: [company] should [enter / enter later / avoid] [country], because [the distance that bites] costs [figure] and "
                   "[can / cannot] be shortened by [move].",
             ex="Termoibérica: from Spain, Mexico is close culturally (same language) but far administratively (NOM certification took nine months) "
                "and geographically (six-hour time difference, 6 weeks of delivery against 2 at home); Morocco, two hours' flight away, is close "
                "geographically, but its tariffs on finished products make it far administratively.",
             trap="Scoring one country instead of a pair; listing the four distances without saying which ones bite in this industry; treating "
                  "economic distance only as a cost, when offshoring seeks it on purpose."),
         es=dict(
             name="Distancia CAGE",
             ask=["Usa el marco CAGE para comparar [país A] y [país B] como destinos para [empresa].",
                  "¿A qué distancia está [país] de [país de origen] para un negocio como el de [empresa], y qué debería cambiar para acortarla?"],
             tool="CAGE: la distancia entre el país de origen y el de destino en cuatro dimensiones, cultural, administrativa, geográfica y "
                  "económica, que reduce el comercio y encarece servir el mercado.",
             first="Desde [país de origen], [país de destino] está [cerca / lejos] para [empresa]: [una o dos distancias] pesan más en este sector, "
                   "mientras que [otra distancia] es pequeña.",
             grid=dict(head=["Distancia", "Nivel", "Evidencia del caso (con una cifra)", "Cómo la acorta la empresa"],
                       rows=[["Cultural", "[alta / media / baja]", "[idioma, hábitos, confianza; qué compra el cliente y por qué]", "[adaptar la oferta, contratar directivos locales]"],
                             ["Administrativa", "[...]", "[bloque comercial, moneda, certificaciones, aranceles, normas para empresas extranjeras: meses o %]", "[socio local, un modelo que cumpla las normas]"],
                             ["Geográfica", "[...]", "[km, semanas de entrega, husos horarios]", "[stock, montaje o producción locales]"],
                             ["Económica", "[...]", "[renta por habitante, infraestructuras, sensibilidad al precio: una diferencia de precio]", "[gama más barata, otros medios de pago]"]]),
             close="Conclusión: a [empresa] le conviene [entrar / entrar más tarde / no entrar] en [país], porque [la distancia que pesa] cuesta "
                   "[cifra] y [se puede / no se puede] acortar con [medida].",
             ex="Termoibérica: desde España, México está cerca en lo cultural (el mismo idioma) pero lejos en lo administrativo (la certificación NOM "
                "tardó nueve meses) y en lo geográfico (seis horas de diferencia horaria, 6 semanas de entrega frente a 2 en casa); Marruecos, a dos "
                "horas de vuelo, está cerca en lo geográfico, pero sus aranceles al producto terminado lo alejan en lo administrativo.",
             trap="Puntuar un solo país en lugar de un par; enumerar las cuatro distancias sin decir cuáles pesan en este sector; tratar la distancia "
                  "económica solo como un coste, cuando la deslocalización la busca a propósito.")),

    dict(id="adding-scorecard", group="intl", step="u9-adding",
         en=dict(
             name="ADDING value scorecard",
             ask=["Does [company]'s international expansion create value, or only sales?",
                  "Assess with the ADDING scorecard whether entering [country] creates value for [company]."],
             tool="ADDING value scorecard: six ways going abroad can create value (adding volume, decreasing costs, differentiating, improving "
                  "industry attractiveness, normalising risk, generating knowledge), each moving one term of value = volume × (willingness to pay − cost).",
             first="Going abroad [creates / does not create] value for [company]: it rests on [two or three strong letters], while [weak letters] "
                   "add nothing or destroy value.",
             grid=dict(head=["Letter", "Score", "Evidence from the case (with a figure)"],
                       rows=[["Adding volume", "[high / medium / low]", "[extra units or sales, and the margin on each: positive or negative?]"],
                             ["Decreasing costs", "[...]", "[fixed costs shared, cheaper locations: cost per unit before and after]"],
                             ["Differentiating", "[...]", "[premium price or share gain from brand, trust or local fit]"],
                             ["Improving industry attractiveness", "[...]", "[more bargaining power, softer rivalry]"],
                             ["Normalising risk", "[...]", "[group profits steadier than any one country's? an emerging market usually adds risk]"],
                             ["Generating knowledge", "[...]", "[learning used in other countries or at home]"]]),
             close="Conclusion: [company]'s move creates value only through [strong letters]; to fix [weak letter], it should [action, with a margin "
                   "or cost target].",
             ex="Termoibérica: the move adds volume (€21m of international sales in 2026) but destroys value, because all three countries lose money "
                "(operating margins of −8.5%, −3.2% and −21.0%) and costs did not fall (everything made in Paterna, 35% dearer than regional rivals "
                "in Mexico).",
             trap="Taking volume for value: growth at a negative margin destroys it; scoring all six letters high; claiming that an emerging market "
                  "normalises risk, when it usually adds risk."),
         es=dict(
             name="ADDING: la tarjeta de valor",
             ask=["¿Crea valor la expansión internacional de [empresa], o solo ventas?",
                  "Valora con ADDING si entrar en [país] crea valor para [empresa]."],
             tool="ADDING: seis formas en que salir al exterior puede crear valor (aumentar el volumen, disminuir costes, diferenciar, mejorar el "
                  "atractivo de la industria, normalizar el riesgo, generar conocimiento), cada una moviendo un término de valor = volumen × "
                  "(disposición a pagar − coste).",
             first="Salir al exterior [crea / no crea] valor para [empresa]: se apoya en [dos o tres letras fuertes], mientras que [letras débiles] "
                   "no aportan nada o destruyen valor.",
             grid=dict(head=["Letra", "Nota", "Evidencia del caso (con una cifra)"],
                       rows=[["Aumentar el volumen", "[alta / media / baja]", "[unidades o ventas añadidas y el margen de cada una: ¿positivo o negativo?]"],
                             ["Disminuir costes", "[...]", "[costes fijos repartidos, ubicaciones más baratas: coste por unidad antes y después]"],
                             ["Diferenciar", "[...]", "[precio superior o cuota ganada por la marca, la confianza o la adaptación]"],
                             ["Mejorar el atractivo de la industria", "[...]", "[más poder de negociación, menos rivalidad]"],
                             ["Normalizar el riesgo", "[...]", "[¿beneficios del grupo más estables que los de cada país? un mercado emergente suele añadir riesgo]"],
                             ["Generar conocimiento", "[...]", "[aprendizaje usado en otros países o en casa]"]]),
             close="Conclusión: el movimiento de [empresa] crea valor solo por [letras fuertes]; para corregir [letra débil], debería [acción, con un "
                   "margen o un coste objetivo].",
             ex="Termoibérica: la expansión añade volumen (21 M€ de ventas internacionales en 2026) pero destruye valor, porque los tres países pierden "
                "dinero (márgenes operativos de −8,5%, −3,2% y −21,0%) y los costes no bajaron (todo se fabrica en Paterna, un 35% más caro que los "
                "rivales regionales en México).",
             trap="Confundir volumen con valor: crecer con margen negativo lo destruye; poner nota alta a las seis letras; alegar que un mercado "
                  "emergente normaliza el riesgo, cuando suele añadirlo.")),

    dict(id="intl-matrix", group="intl", step="u9-matrix",
         en=dict(
             name="Internationalisation matrix: four strategies",
             ask=["Explain the internationalisation matrix and its four strategies. Which strategy has [company] actually followed? Justify it with evidence from the case.",
                  "Place each country in the matrix and argue which strategy [company] should adopt; say what you would standardise and what you would adapt.",
                  "What international strategy does [company] employ? Is it effective?"],
             tool="Internationalisation matrix: two opposing market pressures, to reduce costs and to adapt locally, give four strategies: "
                  "international (both low), global standardisation (cost high), multidomestic (adaptation high) and transnational (both high).",
             first="[Company] follows [an international / a global / a multidomestic / a transnational] strategy, while [the industry / the country] "
                   "shows [high / low] cost pressure and [high / low] adaptation pressure, so it should [keep it / move to another strategy].",
             grid=dict(head=["Element", "Evidence from the case (with a figure)", "Reading"],
                       rows=[["Pressure for cost reduction", "[near-commodity product, low-cost rivals, buyers who compare on price: a price gap]", "[high / medium / low]"],
                             ["Pressure for local adaptation", "[tastes, technical standards, channels, local-content rules]", "[high / medium / low]"],
                             ["Strategy the pressures call for", "[the quadrant where the two pressures meet]", "[strategy]"],
                             ["Strategy the firm actually follows", "[same product everywhere? decisions at headquarters? systems copied?]", "[strategy]"],
                             ["Standardise centrally", "[platform, brand, core technology, method]", "[why: scale]"],
                             ["Adapt in each country", "[range, price, channel, service, sourcing]", "[why: local fit]"]]),
             close="Conclusion: the mismatch between [strategy followed] and [strategy called for] explains [result with a figure]; [company] should "
                   "adopt [strategy], standardising [elements] and adapting [elements].",
             ex="Termoibérica followed an international strategy (the same catalogue, manual and installer programme sent from Paterna, with decisions "
                "in Paterna committees) while Mexico and Morocco show high pressure on both axes, which explains plan attainment of 52% and 28%; from "
                "2027 it should go transnational.",
             trap="Calling the unchanged export of a standard product global: without scale and cheap locations it is the international strategy; "
                  "treating the axes as choices rather than market pressures; recommending transnational without the split of what to standardise "
                  "and what to adapt."),
         es=dict(
             name="Matriz de internacionalización: cuatro estrategias",
             ask=["Explica la matriz de internacionalización y sus cuatro estrategias. ¿Qué estrategia ha seguido [empresa] de hecho? Justifícalo con evidencias del caso.",
                  "Sitúa cada país en la matriz y argumenta qué estrategia debería adoptar [empresa]; indica qué propondrías estandarizar y qué adaptar.",
                  "¿Qué estrategia internacional sigue [empresa]? ¿Es eficaz?"],
             tool="Matriz de internacionalización: dos presiones opuestas del mercado, reducir costes y adaptarse localmente, dan cuatro estrategias: "
                  "internacional (ambas bajas), estandarización global (costes alta), multidoméstica (adaptación alta) y transnacional (ambas altas).",
             first="[Empresa] sigue una estrategia [internacional / global / multidoméstica / transnacional], mientras [el sector / el país] muestra "
                   "presión [alta / baja] por reducir costes y [alta / baja] por adaptarse, así que debería [mantenerla / pasar a otra estrategia].",
             grid=dict(head=["Elemento", "Evidencia del caso (con una cifra)", "Lectura"],
                       rows=[["Presión por reducir costes", "[producto casi commodity, rivales de bajo coste, compradores que comparan precios: una diferencia de precio]", "[alta / media / baja]"],
                             ["Presión por adaptación local", "[gustos, normas técnicas, canales, exigencias de contenido local]", "[alta / media / baja]"],
                             ["Estrategia que piden las presiones", "[el cuadrante donde se cruzan las dos presiones]", "[estrategia]"],
                             ["Estrategia que sigue de hecho la empresa", "[¿el mismo producto en todas partes? ¿decisiones en la sede? ¿sistemas copiados?]", "[estrategia]"],
                             ["Estandarizar en la sede", "[plataforma, marca, tecnología clave, método]", "[por qué: escala]"],
                             ["Adaptar en cada país", "[gama, precio, canal, servicio, aprovisionamiento]", "[por qué: encaje local]"]]),
             close="Conclusión: el desajuste entre [estrategia seguida] y [estrategia que piden las presiones] explica [resultado con una cifra]; "
                   "[empresa] debería adoptar la [estrategia], estandarizando [elementos] y adaptando [elementos].",
             ex="Termoibérica siguió una estrategia internacional (el mismo catálogo, el mismo manual y el mismo programa de instaladores enviados "
                "desde Paterna, con las decisiones en sus comités) mientras México y Marruecos muestran presión alta en los dos ejes, lo que explica "
                "un cumplimiento del plan del 52% y del 28%; desde 2027 debería ser transnacional.",
             trap="Llamar global a exportar sin cambios un producto estándar: sin escala ni ubicaciones baratas es la estrategia internacional; tratar "
                  "los ejes como decisiones y no como presiones del mercado; recomendar la transnacional sin el reparto de qué estandarizar y qué adaptar.")),

    dict(id="entry-modes", group="intl", step="u9-entry",
         en=dict(
             name="Entry modes",
             ask=["Compare the entry modes chosen in terms of control, resource commitment, speed and risk. Was each one right?",
                  "Which entry mode would you recommend for [company] in [country]? Propose an alternative if appropriate, and justify it."],
             tool="Entry modes: the ladder from exporting to licences and franchises, alliances and joint ventures and wholly owned subsidiaries "
                  "(greenfield or acquired), where each rung buys control at the price of commitment and risk.",
             first="[Mode] [was / was not] the right way into [country]: it [buys / gives up] control of [what must be protected], with [low / high] "
                   "commitment and [speed].",
             grid=dict(head=["Mode (country)", "Control", "Commitment", "Speed", "Risk"],
                       rows=[["Exporting ([country])", "[production stays at home]", "[low]", "[fast to start]", "[tariffs, transport, agents]"],
                             ["Licence or franchise ([country])", "[low: the partner runs it]", "[low: the partner invests]", "[fast]", "[training a future rival]"],
                             ["Joint venture or alliance ([country])", "[shared: risk of deadlock]", "[medium: €m]", "[fairly fast: the partner's plant and permits]", "[goals drift apart; know-how leaks]"],
                             ["Own subsidiary, built or bought ([country])", "[total]", "[high: €m]", "[slow if built, fast if bought]", "[the highest: a premium, a culture that may not fit]"]]),
             close="Conclusion: keep [mode] in [country] and move [country] to [alternative mode] because [reason]; payback = investment ÷ yearly "
                   "profit = [years].",
             ex="Termoibérica: the €11m acquisition in Mexico bought speed (a network of developers on day one) but a channel without a product that "
                "fits; the own subsidiary suits small, regulated Chile; the 50/50 joint venture in Morocco built in deadlock and could become a supply "
                "and licence agreement.",
             trap="Blaming the mode for a strategy problem (in Mexico the product fails, not the acquisition); starting a first move abroad with a "
                  "subsidiary or a joint venture instead of exporting; comparing modes without putting a number on the commitment."),
         es=dict(
             name="Modos de entrada",
             ask=["Compara los modos de entrada elegidos en términos de control, compromiso de recursos, velocidad y riesgo. ¿Fue acertado cada uno?",
                  "¿Qué modo de entrada recomendarías a [empresa] en [país]? Propón una alternativa si procede y justifícala."],
             tool="Modos de entrada: la escalera que va de la exportación a las licencias y franquicias, las alianzas y empresas mixtas y las filiales "
                  "propias (creadas desde cero o compradas), en la que cada peldaño compra control a cambio de compromiso y riesgo.",
             first="[Modo] [fue / no fue] la forma adecuada de entrar en [país]: [compra / cede] el control de [lo que hay que proteger], con un "
                   "compromiso [bajo / alto] y [rapidez].",
             grid=dict(head=["Modo (país)", "Control", "Compromiso", "Rapidez", "Riesgo"],
                       rows=[["Exportación ([país])", "[la producción sigue en casa]", "[bajo]", "[rápida de arrancar]", "[aranceles, transporte, agentes]"],
                             ["Licencia o franquicia ([país])", "[bajo: lo gestiona el socio]", "[bajo: invierte el socio]", "[rápida]", "[formar a un futuro rival]"],
                             ["Empresa mixta o alianza ([país])", "[compartido: riesgo de bloqueo]", "[medio: M€]", "[bastante rápida: planta y permisos del socio]", "[objetivos que se separan; fuga de saber hacer]"],
                             ["Filial propia, creada o comprada ([país])", "[total]", "[alto: M€]", "[lenta si se crea, rápida si se compra]", "[el mayor: una prima, una cultura que quizá no encaje]"]]),
             close="Conclusión: mantener [modo] en [país] y pasar [país] a [modo alternativo] porque [razón]; plazo de recuperación = inversión ÷ "
                   "beneficio anual = [años].",
             ex="Termoibérica: la adquisición de 11 M€ en México compró rapidez (una red de promotoras desde el primer día), pero un canal sin un "
                "producto que encaje; la filial propia encaja en un Chile pequeño y regulado; la empresa mixta 50/50 en Marruecos llevaba el bloqueo "
                "incorporado y podría convertirse en un acuerdo de suministro y licencia.",
             trap="Culpar al modo de un problema de estrategia (en México falla el producto, no la adquisición); empezar la primera salida al exterior "
                  "con una filial o una empresa mixta en lugar de exportar; comparar modos sin poner cifra al compromiso.")),

    dict(id="regional-rats-cats", group="intl", step="u9-regional",
         en=dict(
             name="Regional strategy, RATs and CATs",
             ask=["Should [company] grow region by region or go global? Justify it with distance and trade blocs.",
                  "Are [company]'s capabilities transferable to [country]? What should it obtain through partners or acquisitions?"],
             tool="Regional strategy with RATs and CATs: most firms win in their home region, because distance still matters and trade blocs favour "
                  "it, and a capability justifies going far only if it is relevant, appropriable and transferable (RATs), while what is obtained "
                  "abroad must be complementary, appropriable and transferable (CATs).",
             first="[Company] should [grow first in its home region / go further, to new countries], because [capability] [passes / fails] RATs in "
                   "[country]: there it is [not relevant / not appropriable / not transferable].",
             grid=dict(head=["Test", "Capability or asset", "Evidence from the case (with a figure)", "Passes? If not, what to do"],
                       rows=[["Regional first", "[home region and trade bloc]", "[share of sales at home; CAGE distance to the new countries]", "[stay close / go far]"],
                             ["Relevant (RATs)", "[the capability behind the home win]", "[do local customers value it?]", "[yes / no: adapt, or avoid the market]"],
                             ["Appropriable (RATs)", "[...]", "[does the firm, not a partner or a copycat, keep the profit?]", "[yes / no: protect it by ownership or contract]"],
                             ["Transferable (RATs)", "[...]", "[can it move without losing value?]", "[yes / no: rebuild it locally, with a budget]"],
                             ["CATs: what partners or acquisitions bring", "[partner or acquired asset]", "[complementary, appropriable, transferable?]", "[keep / restructure / buy control]"]]),
             close="Conclusion: [company] should [regional or global choice], take abroad [capabilities that pass] and budget [€ / months] to rebuild "
                   "[the capability that fails].",
             ex="Termoibérica's home advantage, 1,400 trained installers and a product for the Mediterranean climate, failed RATs abroad: not relevant "
                "in Mexico, which buys cooling, and not transferable (35 certified installers in Mexico, 22 in Chile, none in Morocco), so it must be "
                "rebuilt, best from an Americas hub serving Mexico and Chile.",
             trap="Running the tests on every capability instead of the few behind the home win; treating a capability that fails “transferable” as "
                  "useless instead of one to rebuild and budget for; going global at once when the home region is closer on every distance."),
         es=dict(
             name="Estrategia regional, RATs y CATs",
             ask=["¿Debería [empresa] crecer región a región o hacerse global? Justifícalo con la distancia y los bloques comerciales.",
                  "¿Son transferibles a [país] las capacidades de [empresa]? ¿Qué debería obtener mediante socios o adquisiciones?"],
             tool="Estrategia regional con RATs y CATs: la mayoría de las empresas gana en su región de origen, porque la distancia sigue importando y "
                  "los bloques comerciales la favorecen, y una capacidad justifica ir lejos solo si es relevante, apropiable y transferible (RATs), "
                  "mientras que lo que se obtiene fuera debe ser complementario, apropiable y transferible (CATs).",
             first="[Empresa] debería [crecer primero en su región / ir más lejos, a nuevos países], porque [capacidad] [supera / no supera] la "
                   "prueba RATs en [país]: allí [no es relevante / no es apropiable / no es transferible].",
             grid=dict(head=["Prueba", "Capacidad o activo", "Evidencia del caso (con una cifra)", "¿La supera? Si no, qué hacer"],
                       rows=[["Primero la región", "[región de origen y bloque comercial]", "[peso de las ventas en casa; distancia CAGE a los nuevos países]", "[quedarse cerca / ir lejos]"],
                             ["Relevante (RATs)", "[la capacidad detrás del éxito en casa]", "[¿la valoran los clientes locales?]", "[sí / no: adaptar, o evitar el mercado]"],
                             ["Apropiable (RATs)", "[...]", "[¿se queda el beneficio la empresa, y no un socio o un imitador?]", "[sí / no: protegerla con propiedad o contrato]"],
                             ["Transferible (RATs)", "[...]", "[¿se puede llevar sin perder valor?]", "[sí / no: reconstruirla allí, con presupuesto]"],
                             ["CATs: lo que aportan socios o adquisiciones", "[socio o activo comprado]", "[¿complementario, apropiable, transferible?]", "[mantener / reestructurar / comprar el control]"]]),
             close="Conclusión: [empresa] debería [elección regional o global], llevar fuera [capacidades que superan la prueba] y presupuestar "
                   "[€ / meses] para reconstruir [la capacidad que no la supera].",
             ex="La ventaja de Termoibérica en casa, 1.400 instaladores formados y un producto para el clima mediterráneo, no superó la prueba RATs "
                "fuera: no es relevante en México, que compra frío, ni transferible (35 instaladores certificados en México, 22 en Chile, ninguno en "
                "Marruecos), así que hay que reconstruirla, mejor desde un centro regional para América que atienda a México y Chile.",
             trap="Pasar las pruebas a todas las capacidades en lugar de a las pocas que explican el éxito en casa; dar por inútil una capacidad que no "
                  "es transferible, cuando hay que reconstruirla y presupuestarla; hacerse global de golpe cuando la región de origen está más cerca "
                  "en todas las distancias.")),

    # ================================================================== digital
    dict(id="lean-startup", group="digital", step="u2-lean",
         en=dict(
             name="Lean Startup: MVP, validated learning, pivot or persevere",
             ask=["How should [company] test [new business or product] before investing in it?",
                  "Explain the Lean Startup method and say whether [company] should persevere or pivot."],
             tool="Lean Startup: a startup searches for a business model under extreme uncertainty, so it replaces the long plan with a "
                  "build-measure-learn loop that tests the riskiest hypothesis with a minimum viable product and ends in one decision, persevere or pivot.",
             first="[Company] should first test [the riskiest hypothesis, about value or growth] with [the cheapest MVP], and [persevere / pivot the "
                   "segment, channel, revenue model or product] if [metric] stays below [threshold set beforehand].",
             grid=dict(head=["Step", "What to fill in", "Evidence or figure from the case"],
                       rows=[["Riskiest hypothesis", "[value: do they want it? / growth: how will new customers arrive?]", "[the assumption that would sink the business if false]"],
                             ["Build: the MVP", "[landing page, video, service run by hand, pilot in a few stores]", "[cost and time of the test]"],
                             ["Measure: one actionable metric", "[conversion, cost to acquire a customer, retention by cohort]", "[threshold set beforehand: X%]"],
                             ["Learn: persevere or pivot", "[the result against the threshold]", "[persevere, or pivot one block: segment, channel, revenue model, product]"],
                             ["Validated learning", "[what the test proved or disproved]", "[the next hypothesis to test]"]]),
             close="Conclusion: [persevere / pivot the block that failed] and keep the vision of [vision]; the next loop tests [next hypothesis] "
                   "against [threshold].",
             ex="Veritas: its first seven stores (2002–03) tested “organic products” and drew only believers who bought a few items, so it pivoted "
                "the proposition to “healthy food for everyone”, kept the vision of making organic food normal, and from 2005 sales grew 15% to 25% a year.",
             trap="Taking the MVP for a cheap version of the final product (it is the cheapest test of the riskiest hypothesis); measuring with vanity "
                  "metrics such as total visits; treating a pivot as starting over instead of changing one block."),
         es=dict(
             name="Lean Startup: MVP, aprendizaje validado, pivotar o perseverar",
             ask=["¿Cómo debería [empresa] probar [nuevo negocio o producto] antes de invertir en él?",
                  "Explica el método Lean Startup y di si [empresa] debería perseverar o pivotar."],
             tool="Lean Startup: una startup busca un modelo de negocio en incertidumbre extrema, así que sustituye el largo plan por un ciclo "
                  "crear-medir-aprender que prueba la hipótesis más arriesgada con un producto mínimo viable y termina en una decisión, perseverar o pivotar.",
             first="[Empresa] debería probar primero [la hipótesis más arriesgada, de valor o de crecimiento] con [el MVP más barato], y [perseverar / "
                   "pivotar el segmento, el canal, el modelo de ingresos o el producto] si [métrica] queda por debajo de [umbral fijado antes].",
             grid=dict(head=["Paso", "Qué rellenar", "Evidencia o cifra del caso"],
                       rows=[["Hipótesis más arriesgada", "[de valor: ¿lo quieren? / de crecimiento: ¿cómo llegarán clientes nuevos?]", "[el supuesto que hundiría el negocio si fuera falso]"],
                             ["Crear: el MVP", "[página de aterrizaje, vídeo, servicio hecho a mano, piloto en unas pocas tiendas]", "[coste y plazo de la prueba]"],
                             ["Medir: una métrica accionable", "[conversión, coste de captar un cliente, retención por cohorte]", "[umbral fijado antes: X%]"],
                             ["Aprender: perseverar o pivotar", "[el resultado frente al umbral]", "[perseverar, o pivotar un bloque: segmento, canal, modelo de ingresos, producto]"],
                             ["Aprendizaje validado", "[lo que la prueba demostró o desmintió]", "[la siguiente hipótesis que probar]"]]),
             close="Conclusión: [perseverar / pivotar el bloque que falló] y mantener la visión de [visión]; la siguiente vuelta prueba [siguiente "
                   "hipótesis] frente a [umbral].",
             ex="Veritas: sus siete primeras tiendas (2002–03) probaron «productos ecológicos» y solo atrajeron a los convencidos, que compraban algún "
                "artículo suelto; pivotó la propuesta a «alimentación saludable para todos», mantuvo la visión de normalizar la compra ecológica y "
                "desde 2005 las ventas crecieron entre un 15% y un 25% al año.",
             trap="Tomar el MVP por una versión barata del producto final (es la prueba más barata de la hipótesis más arriesgada); medir con métricas "
                  "de vanidad como las visitas totales; tratar un pivote como empezar de cero en lugar de cambiar un bloque.")),

    dict(id="business-model-canvas", group="digital", step="u2-bmc",
         en=dict(
             name="Business Model Canvas",
             ask=["Describe [company]'s business model with the Business Model Canvas.",
                  "Compare the business models of [company] and [rival]: which blocks explain the difference in results?",
                  "Which blocks of [company]'s canvas change with [the new strategy]?"],
             tool="Business Model Canvas (Osterwalder and Pigneur): nine blocks that show on one page how a company creates, delivers and captures "
                  "value, with the value side on the right and the efficiency side on the left.",
             first="[Company]'s model creates value through [value proposition] for [segment], and what sets it apart lies in [the two blocks that "
                   "differ from rivals].",
             grid=dict(head=["Block", "The firm today (evidence with a figure)", "Rival or new model (only if it differs)"],
                       rows=[["Customer segments and value proposition", "[who pays, and the job done for each]", "[...]"],
                             ["Channels and customer relationships", "[how each segment is reached and kept]", "[...]"],
                             ["Revenue streams", "[what, how and how much customers pay: a price or fee]", "[...]"],
                             ["Key activities and key resources", "[what is hard to copy: VRIO]", "[...]"],
                             ["Key partners", "[suppliers, alliances]", "[...]"],
                             ["Cost structure", "[the main costs: revenue must exceed them]", "[...]"]]),
             close="Conclusion: the model [works / is at risk] because [revenue covers / does not cover cost]; the difference with [rival] lies in "
                   "[blocks], so [company] should [change a block].",
             ex="Veritas: its value side (organic food for everyone in 77 stores and online) is easy to copy, as the generalists' organic ranges show; "
                "the blocks that set it apart are key resources and partners: 530 suppliers moving to regenerative farming, 550 own-brand references "
                "and 20 years of trust as the pioneer and a B Corp.",
             trap="Filling nine lists without reading them as a system (revenue must cover cost, and every block must support the proposition); in a "
                  "comparison, writing all nine blocks instead of only those that differ."),
         es=dict(
             name="Lienzo de modelo de negocio",
             ask=["Describe el modelo de negocio de [empresa] con el lienzo de modelo de negocio.",
                  "Compara los modelos de negocio de [empresa] y [rival]: ¿qué bloques explican la diferencia de resultados?",
                  "¿Qué bloques del lienzo de [empresa] cambian con [la nueva estrategia]?"],
             tool="Lienzo de modelo de negocio (Osterwalder y Pigneur): nueve bloques que muestran en una página cómo una empresa crea, entrega y "
                  "captura valor, con el lado del valor a la derecha y el de la eficiencia a la izquierda.",
             first="El modelo de [empresa] crea valor con [propuesta de valor] para [segmento], y lo que la distingue está en [los dos bloques que "
                   "difieren de los rivales].",
             grid=dict(head=["Bloque", "La empresa hoy (evidencia con una cifra)", "Rival o nuevo modelo (solo si difiere)"],
                       rows=[["Segmentos de clientes y propuesta de valor", "[quién paga y qué problema le resuelve]", "[...]"],
                             ["Canales y relación con clientes", "[cómo llega a cada segmento y cómo lo mantiene]", "[...]"],
                             ["Fuentes de ingresos", "[qué, cómo y cuánto paga el cliente: un precio o una comisión]", "[...]"],
                             ["Actividades clave y recursos clave", "[lo difícil de copiar: VRIO]", "[...]"],
                             ["Socios clave", "[proveedores, alianzas]", "[...]"],
                             ["Estructura de costes", "[los costes principales: los ingresos deben superarlos]", "[...]"]]),
             close="Conclusión: el modelo [funciona / está en riesgo] porque [los ingresos cubren / no cubren los costes]; la diferencia con [rival] "
                   "está en [bloques], así que [empresa] debería [cambiar un bloque].",
             ex="Veritas: su lado del valor (alimentación ecológica para todos en 77 tiendas y online) es fácil de copiar, como muestran las gamas "
                "ecológicas de los generalistas; los bloques que la distinguen son los recursos y socios clave: 530 proveedores en camino a la "
                "agricultura regenerativa, 550 referencias de marca propia y 20 años de confianza como pionera y B Corp.",
             trap="Rellenar nueve listas sin leerlas como un sistema (los ingresos deben cubrir los costes y cada bloque debe sostener la propuesta); "
                  "en una comparación, escribir los nueve bloques en lugar de solo los que difieren.")),

    dict(id="platforms-d2c-subscription", group="digital", step="u8-platforms",
         en=dict(
             name="Platforms, D2C and subscriptions",
             ask=["Does [company] work as a platform? How does it make money on each order, and when does it break even?",
                  "Should [company] sell direct or launch a subscription? Is the model healthy?"],
             tool="Platforms, D2C and subscriptions: a platform matches two or more sides and takes a commission on each match, D2C keeps the "
                  "retailer's margin but pays for logistics and customer acquisition, and a subscription is worth its monthly margin divided by churn.",
             first="[Company] is [a pipeline / a platform / a D2C brand / a subscription business], and it [makes / loses] money on each [order / "
                   "customer]: [key number: contribution per order, or LTV ÷ CAC].",
             grid=dict(head=["Check", "What to compute or show", "Figure from the case"],
                       rows=[["Pipeline or platform", "[does it own what changes hands? if it buys stock and resells it, it is a pipeline]", "[...]"],
                             ["Sides and network effect", "[sides matched, the side subsidised to start the loop, local or global network]", "[...]"],
                             ["Platform: contribution per order", "[commission + fees − payouts − promotions − payment costs]", "[€ per order]"],
                             ["Platform: break-even", "[fixed costs ÷ contribution per order]", "[orders a month]"],
                             ["D2C", "[retailer margin kept − fulfilment − CAC]", "[€ per customer]"],
                             ["Subscription", "[LTV = fee × gross margin ÷ monthly churn; test LTV ÷ CAC ≥ 3]", "[ratio]"]]),
             close="Conclusion: the model [is / is not] healthy; the lever is [density / fewer promotions / lower churn / lower CAC], which moves "
                   "[key number] from [X] to [Y].",
             ex="Veritas is a pipeline, not a platform: it buys more than 6,000 references from 530 suppliers and resells them; opening its app to "
                "local producers and nutritionists under its curation would add a platform, and a weekly organic box by subscription would make churn "
                "the number to watch.",
             trap="Calling a firm that buys stock and resells it through an app a platform; taking volume for profit, since orders bought with "
                  "promotions can carry a negative contribution; computing LTV with revenue instead of margin."),
         es=dict(
             name="Plataformas, D2C y suscripciones",
             ask=["¿Funciona [empresa] como plataforma? ¿Cómo gana dinero con cada pedido y cuándo alcanza el punto muerto?",
                  "¿Debería [empresa] vender directamente o lanzar una suscripción? ¿Es sano el modelo?"],
             tool="Plataformas, D2C y suscripciones: una plataforma empareja dos o más lados y cobra una comisión por cada encuentro, el D2C se queda "
                  "el margen del minorista a cambio de pagar la logística y la captación de clientes, y una suscripción vale su margen mensual "
                  "dividido entre la tasa de abandono.",
             first="[Empresa] es [un modelo lineal / una plataforma / una marca D2C / un negocio de suscripción], y [gana / pierde] dinero con cada "
                   "[pedido / cliente]: [número clave: contribución por pedido, o LTV ÷ CAC].",
             grid=dict(head=["Comprobación", "Qué calcular o mostrar", "Cifra del caso"],
                       rows=[["Modelo lineal o plataforma", "[¿posee lo que se intercambia? si compra stock y lo revende, es un modelo lineal]", "[...]"],
                             ["Lados y efecto de red", "[lados que empareja, el lado subvencionado para arrancar, red local o global]", "[...]"],
                             ["Plataforma: contribución por pedido", "[comisión + tarifas − pagos a proveedores − promociones − costes de cobro]", "[€ por pedido]"],
                             ["Plataforma: punto muerto", "[costes fijos ÷ contribución por pedido]", "[pedidos al mes]"],
                             ["D2C", "[margen del minorista que se queda − logística − CAC]", "[€ por cliente]"],
                             ["Suscripción", "[LTV = cuota × margen bruto ÷ abandono mensual; prueba LTV ÷ CAC ≥ 3]", "[ratio]"]]),
             close="Conclusión: el modelo [es / no es] sano; la palanca es [densidad / menos promociones / menos abandono / menor CAC], que lleva "
                   "[número clave] de [X] a [Y].",
             ex="Veritas es un modelo lineal, no una plataforma: compra más de 6.000 referencias a 530 proveedores y las revende; abrir su aplicación "
                "a productores locales y nutricionistas bajo su selección le añadiría una plataforma, y una caja ecológica semanal por suscripción "
                "haría del abandono el número que vigilar.",
             trap="Llamar plataforma a una empresa que compra stock y lo revende por una aplicación; confundir volumen con beneficio, porque los pedidos "
                  "comprados con promociones pueden tener contribución negativa; calcular el LTV con ingresos en lugar de con margen.")),

    dict(id="mit-cisr-dbm", group="digital", step="u8-dbm",
         en=dict(
             name="MIT CISR digital business models",
             ask=["Explain the MIT digitalisation framework and the options it contemplates.",
                  "Diagnose [company]'s current situation with the dimensions of the model, and justify the reasoning.",
                  "Propose a strategic evolution for [company] within this model, consistent with the competitive strategy it should adopt."],
             tool="MIT CISR digital business models (Weill and Woerner): two questions, how much the firm knows about its end customer and whether it "
                  "runs its own value chain or orchestrates an ecosystem, give four models: supplier, omnichannel, modular producer and ecosystem driver.",
             first="[Company] is [a supplier / omnichannel / a modular producer / an ecosystem driver] today, because it has [partial / complete] "
                   "knowledge of the end customer and runs [a value chain / an ecosystem]; it should move towards [model].",
             grid=dict(head=["Dimension or step", "Evidence from the case (with a figure)", "Reading"],
                       rows=[["Knowledge of the end customer", "[sells direct or through intermediaries? data, loyalty programme, app]", "[partial / complete]"],
                             ["Business design", "[its own chain, or third parties, even rivals, selling through it for a rent]", "[value chain / ecosystem]"],
                             ["Model and digital advantage", "[content / customer experience / platform / all three]", "[quadrant]"],
                             ["Risk of staying put", "[intermediaries owning the data, price pressure]", "[...]"],
                             ["Move, with a number", "[towards which model: margin, revenue or data gained]", "[main risk: channel conflict]"]]),
             close="Conclusion: [company] should move from [model] to [model] in [steps with dates], measured by [indicator], because it fits its "
                   "[competitive strategy].",
             ex="Veritas is omnichannel by position but not yet by capability: it sells direct in 77 stores and online (+200% in 2020) and runs its "
                "own chain, but shows no loyalty programme or single customer view; it should complete omnichannel, then grow towards an ecosystem "
                "driver for healthy, sustainable eating.",
             trap="Calling a firm an ecosystem driver because it sells online, when it sells only its own products (that is omnichannel); recommending "
                  "a move without the number and the channel conflict it brings."),
         es=dict(
             name="Modelos de negocio digitales del MIT CISR",
             ask=["Explica el marco de digitalización del MIT y las distintas opciones que contempla.",
                  "Haz un diagnóstico de la situación actual de [empresa] con las dimensiones del modelo y justifica el razonamiento.",
                  "Propón una evolución estratégica de [empresa] dentro de este modelo, coherente con la estrategia competitiva que debería adoptar."],
             tool="Modelos de negocio digitales del MIT CISR (Weill y Woerner): dos preguntas, cuánto sabe la empresa de su cliente final y si "
                  "gestiona su propia cadena de valor u orquesta un ecosistema, dan cuatro modelos: proveedor, omnicanal, productor modular e "
                  "impulsor del ecosistema.",
             first="Hoy [empresa] es [proveedor / omnicanal / productor modular / impulsor del ecosistema], porque tiene un conocimiento [parcial / "
                   "completo] del cliente final y gestiona [una cadena de valor / un ecosistema]; debería moverse hacia [modelo].",
             grid=dict(head=["Dimensión o paso", "Evidencia del caso (con una cifra)", "Lectura"],
                       rows=[["Conocimiento del cliente final", "[¿vende directamente o por intermediarios? datos, programa de fidelización, aplicación]", "[parcial / completo]"],
                             ["Diseño del negocio", "[su propia cadena, o terceros, incluso rivales, que venden a través de ella a cambio de una comisión]", "[cadena de valor / ecosistema]"],
                             ["Modelo y ventaja digital", "[contenido / experiencia de cliente / plataforma / las tres]", "[cuadrante]"],
                             ["Riesgo de quedarse donde está", "[intermediarios dueños de los datos, presión en precios]", "[...]"],
                             ["Movimiento, con un número", "[hacia qué modelo: margen, ingresos o datos ganados]", "[riesgo principal: conflicto de canal]"]]),
             close="Conclusión: [empresa] debería pasar de [modelo] a [modelo] en [etapas con fechas], medido con [indicador], porque encaja con su "
                   "[estrategia competitiva].",
             ex="Veritas es omnicanal por posición, pero todavía no por capacidad: vende directamente en 77 tiendas y online (+200% en 2020) y "
                "gestiona su propia cadena, pero no tiene programa de fidelización ni una visión única del cliente; debería completar el omnicanal y "
                "después crecer hacia impulsor del ecosistema de la alimentación saludable y sostenible.",
             trap="Llamar impulsor del ecosistema a una empresa porque vende en internet, cuando solo vende sus propios productos (eso es omnicanal); "
                  "recomendar un movimiento sin el número y sin el conflicto de canal que trae.")),

    # ================================================================== sust
    dict(id="esg-double-materiality", group="sust", step="u8-esg",
         en=dict(
             name="ESG and double materiality",
             ask=["Build the materiality matrix, explain double materiality and conclude which issues should be material for [company].",
                  "Is ESG a compliance cost or a source of competitive advantage for [company]?"],
             tool="ESG and double materiality: ESG is how investors and regulators judge a company beyond its accounts, and materiality keeps the few "
                  "topics that matter for the firm's impact on people and the planet (inside out) or for its financial value (outside in).",
             first="The material topics for [company] are [two or three topics], high on both impact and financial value; [topic] is material on "
                   "[one side] only and is managed and reported.",
             grid=dict(head=["Topic (E, S or G)", "Stakeholders and impact (1 to 5)", "Business and financial value (1 to 5)", "Verdict, target and value lever"],
                       rows=[["[Environmental topic: climate, waste, water]", "[score: why]", "[score: why]", "[material: target, KPI, date, owner; moves cost]"],
                             ["[Social topic: workers, suppliers, product safety]", "[...]", "[...]", "[...]"],
                             ["[Governance topic: board, ethics, pay]", "[...]", "[...]", "[...]"],
                             ["[Topic high on one axis only]", "[...]", "[...]", "[manage and report; it may become material]"]]),
             close="Conclusion: ESG is [a source of advantage / a compliance cost] for [company], because its material topics move [revenue / cost / "
                   "risk / cost of capital] by [figure]; each gets a target with KPI, date and owner.",
             ex="Veritas: toxin reduction and soil (its impact business model and the main reason customers buy organic), the practices of its 530 "
                "suppliers, and packaging and waste are material; each still needs a dated target before the 2023 recertification.",
             trap="Declaring every topic material, or leaving material topics without target, KPI and owner (that is greenwashing); dropping a "
                  "high-impact topic because it scores low on the business today, when rules, fines and audits can move it; treating ESG as charity "
                  "without naming the profit-tree branch it moves."),
         es=dict(
             name="ESG y doble materialidad",
             ask=["Construye la matriz de materialidad, explica la doble materialidad y concluye qué asuntos deberían ser materiales para [empresa].",
                  "¿Es el ESG un coste de cumplimiento o una fuente de ventaja competitiva para [empresa]?"],
             tool="ESG y doble materialidad: el ESG es cómo juzgan inversores y reguladores a una empresa más allá de sus cuentas, y la materialidad "
                  "se queda con los pocos temas que importan por el impacto de la empresa en las personas y el planeta (de dentro afuera) o por su "
                  "efecto en el valor financiero (de fuera adentro).",
             first="Los temas materiales para [empresa] son [dos o tres temas], altos en impacto y en valor financiero; [tema] solo es material por "
                   "[un lado] y se gestiona e informa.",
             grid=dict(head=["Tema (E, S o G)", "Grupos de interés e impacto (1 a 5)", "Negocio y valor financiero (1 a 5)", "Veredicto, objetivo y palanca de valor"],
                       rows=[["[Tema ambiental: clima, residuos, agua]", "[nota: por qué]", "[nota: por qué]", "[material: objetivo, indicador, fecha, responsable; mueve costes]"],
                             ["[Tema social: trabajadores, proveedores, seguridad del producto]", "[...]", "[...]", "[...]"],
                             ["[Tema de gobierno: consejo, ética, retribución]", "[...]", "[...]", "[...]"],
                             ["[Tema alto en un solo eje]", "[...]", "[...]", "[gestionar e informar; puede volverse material]"]]),
             close="Conclusión: el ESG es [una fuente de ventaja / un coste de cumplimiento] para [empresa], porque sus temas materiales mueven "
                   "[ingresos / costes / riesgo / coste del capital] en [cifra]; cada uno lleva un objetivo con indicador, fecha y responsable.",
             ex="Veritas: son materiales la reducción de tóxicos y el suelo (su modelo de negocio de impacto y el principal motivo de compra "
                "ecológica), las prácticas de sus 530 proveedores y los envases y residuos; a cada uno le falta un objetivo con fecha antes de la "
                "recertificación de 2023.",
             trap="Declarar material todo, o dejar temas materiales sin objetivo, indicador ni responsable (eso es greenwashing); descartar un tema de "
                  "gran impacto porque hoy puntúa bajo en el negocio, cuando las normas, las multas y las auditorías pueden moverlo; tratar el ESG "
                  "como caridad sin nombrar la rama del árbol de beneficio que mueve.")),

    dict(id="greenwashing", group="sust", step="u8-esg",
         en=dict(
             name="Greenwashing: purpose against appearance",
             ask=["Is greenwashing a real threat to companies that want to differentiate by being more sustainable and generating a positive impact?",
                  "What difference exists between competing with purpose and competing through appearance?",
                  "What would you recommend [company] do to combat greenwashing practices?"],
             tool="Greenwashing: claiming an environmental or social benefit that practice does not back, through vague words, a few green products "
                  "that colour the whole offer, or own labels.",
             first="Yes, greenwashing is a real threat to [company]: it [erases the difference / pushes prices down / breeds distrust] because "
                   "[evidence from the case], and the answer is to prove, not claim.",
             grid=dict(head=["Criterion", "Purpose: the genuine firm (case evidence)", "Appearance: the greenwasher (case evidence)"],
                       rows=[["Where it lives", "In the business model and supply chain: [evidence]", "In marketing and packaging: [evidence]"],
                             ["Scope", "The whole offer: [a share]", "A few products or one line: [a figure]"],
                             ["Evidence", "Measured and verified by a third party: [seal, report]", "Vague claims and own labels: [example]"],
                             ["Trade-offs", "Accepts costs and lower margins: [a figure]", "Avoids any cost"],
                             ["Horizon and risk", "Years, a durable reputation: [evidence]", "A campaign; backlash and fines when exposed"]]),
             close="Recommendation: [company] should prove, not claim: [traceability / verified figures], raise the bar with [the next standard] and "
                   "govern its own claims, measured by [indicator].",
             ex="Yes: a chain can print “bio” on its bags with a hundred organic products out of ten thousand and look like Veritas to a buyer who "
                "does not check, and the farmers' union says such claims push down the prices paid to organic farmers.",
             trap="Defining greenwashing without saying how it hurts the genuine firm; recommending more communication instead of proof (traceability, "
                  "verified figures, a third-party audit); forgetting that rules against vague green claims also make it an opportunity for whoever "
                  "can prove."),
         es=dict(
             name="Greenwashing: propósito frente a apariencia",
             ask=["¿Es el greenwashing una amenaza real para las empresas que quieren diferenciarse por ser más sostenibles y generar un impacto positivo?",
                  "¿Qué diferencia hay entre competir con propósito y competir por apariencia?",
                  "¿Qué recomendarías a [empresa] para combatir las prácticas de greenwashing?"],
             tool="Greenwashing: atribuirse un beneficio ambiental o social que la práctica no respalda, con palabras vagas, unos pocos productos "
                  "verdes que tiñen toda la oferta o sellos propios.",
             first="Sí, el greenwashing es una amenaza real para [empresa]: [borra la diferencia / baja los precios / genera desconfianza] porque "
                   "[evidencia del caso], y la respuesta es demostrar, no afirmar.",
             grid=dict(head=["Criterio", "Propósito: la empresa auténtica (evidencia del caso)", "Apariencia: quien hace greenwashing (evidencia del caso)"],
                       rows=[["Dónde vive", "En el modelo de negocio y la cadena de suministro: [evidencia]", "En el marketing y el envase: [evidencia]"],
                             ["Alcance", "Toda la oferta: [un porcentaje]", "Unos pocos productos o una línea: [una cifra]"],
                             ["Prueba", "Medido y verificado por un tercero: [sello, memoria]", "Afirmaciones vagas y sellos propios: [ejemplo]"],
                             ["Renuncias", "Acepta costes y menos margen: [una cifra]", "Evita cualquier coste"],
                             ["Horizonte y riesgo", "Años, una reputación duradera: [evidencia]", "Una campaña; rechazo y multas cuando se descubre"]]),
             close="Recomendación: [empresa] debe demostrar, no afirmar: [trazabilidad / cifras verificadas], subir el listón con [el siguiente "
                   "estándar] y controlar sus propias afirmaciones, medido con [indicador].",
             ex="Sí: una cadena puede poner “bio” en sus bolsas con cien productos ecológicos de diez mil y parecer igual que Veritas a un cliente que "
                "no lo comprueba, y el sindicato agrario denuncia que eso baja los precios que cobran los agricultores ecológicos.",
             trap="Definir el greenwashing sin decir cómo perjudica a la empresa auténtica; recomendar más comunicación en lugar de pruebas "
                  "(trazabilidad, cifras verificadas, una auditoría externa); olvidar que las normas contra las alegaciones ecológicas vagas lo "
                  "convierten también en una oportunidad para quien puede demostrar.")),

    dict(id="purpose-b-corp", group="sust", step="u8-esg",
         en=dict(
             name="Competing through purpose, B Corp and certifications",
             ask=["Can a company compete through purpose and by generating a positive impact?",
                  "Can a company like [company] create a sustainable competitive advantage over time?",
                  "Does having a B Corp certification make [company] a more competitive company?"],
             tool="Competing through purpose: purpose, the contribution beyond profit that gives a firm its meaning, becomes a way to compete when it "
                  "creates value customers pay for while it creates value for other stakeholders, and a certification such as B Corp verifies it "
                  "from outside.",
             first="Yes, [company] can compete through purpose because it is built into [what it sells], customers value it ([evidence]) and it is "
                   "verified ([seal, score]); the seal adds credibility, not an advantage by itself.",
             grid=dict(head=["Condition or test", "Evidence from the case (with a figure)", "Met?"],
                       rows=[["Built into what is sold", "[the purpose is the product or the business model, not a campaign]", "[yes / no]"],
                             ["Customers value it and pay", "[reason to buy, premium accepted: a %]", "[...]"],
                             ["It pays its way", "[growth and profit, or projects that cost margin]", "[...]"],
                             ["Credible: measured and verified", "[a third-party score against its threshold and the average; integrated report]", "[...]"],
                             ["Sustainable advantage (VRIO)", "[resources that are valuable, rare, hard to imitate and organised: trust, supplier ties, culture]", "[sustained / temporary / parity]"],
                             ["B Corp: for and against", "[verification, roadmap, talent, investors / few shoppers know it, any rival can certify, cost]", "[more competitive only if used and explained]"]]),
             close="Conclusion: purpose is a source of differentiation, not a substitute for it: [company] keeps an advantage only in [hard-to-copy "
                   "resources] and by raising the bar towards [the next standard].",
             ex="Veritas: yes, its purpose is the product (toxin reduction, 100% organic) and it is verified (B Corp, 97.6 points against an average "
                "of 50.9), but the seal alone does not sell more: few shoppers know it and any rival can certify, so its lasting advantage lies in "
                "trust, supplier ties and culture.",
             trap="Answering yes or no without the condition that makes it true; claiming the organic product or the seal as a sustainable advantage "
                  "when rivals can copy them; forgetting that B Corp certifies the company, not each product."),
         es=dict(
             name="Competir con propósito, B Corp y certificaciones",
             ask=["¿Puede una empresa competir a través del propósito y generando un impacto positivo?",
                  "¿Puede una empresa como [empresa] crear una ventaja competitiva sostenible en el tiempo?",
                  "¿Tener la certificación B Corp hace a [empresa] una empresa más competitiva?"],
             tool="Competir con propósito: el propósito, la contribución más allá del beneficio que da sentido a la empresa, se convierte en una forma "
                  "de competir cuando crea un valor por el que el cliente paga a la vez que crea valor para otros grupos de interés, y una "
                  "certificación como B Corp lo verifica desde fuera.",
             first="Sí, [empresa] puede competir con propósito porque está dentro de [lo que vende], el cliente lo valora ([evidencia]) y está "
                   "verificado ([sello, puntuación]); el sello aporta credibilidad, no una ventaja por sí mismo.",
             grid=dict(head=["Condición o prueba", "Evidencia del caso (con una cifra)", "¿Se cumple?"],
                       rows=[["Está dentro de lo que se vende", "[el propósito es el producto o el modelo de negocio, no una campaña]", "[sí / no]"],
                             ["El cliente lo valora y lo paga", "[motivo de compra, sobreprecio aceptado: un %]", "[...]"],
                             ["Se paga a sí mismo", "[crecimiento y beneficio, o proyectos que restan margen]", "[...]"],
                             ["Es creíble: medido y verificado", "[una puntuación externa frente a su umbral y la media; memoria integrada]", "[...]"],
                             ["Ventaja sostenible (VRIO)", "[recursos valiosos, raros, difíciles de imitar y organizados: confianza, relación con proveedores, cultura]", "[sostenible / temporal / paridad]"],
                             ["B Corp: a favor y en contra", "[verificación, hoja de ruta, talento, inversores / pocos clientes lo conocen, cualquier rival puede certificarse, coste]", "[más competitiva solo si lo usa y lo explica]"]]),
             close="Conclusión: el propósito es una fuente de diferenciación, no un sustituto de ella: [empresa] mantiene la ventaja solo en [recursos "
                   "difíciles de copiar] y subiendo el listón hacia [el siguiente estándar].",
             ex="Veritas: sí, su propósito es el producto (reducción de tóxicos, 100% ecológico) y está verificado (B Corp, 97,6 puntos frente a una "
                "media de 50,9), pero el sello por sí solo no vende más: pocos clientes lo conocen y cualquier rival puede certificarse, así que su "
                "ventaja duradera está en la confianza, la relación con los proveedores y la cultura.",
             trap="Responder sí o no sin la condición que lo hace cierto; presentar el producto ecológico o el sello como ventaja sostenible cuando los "
                  "rivales pueden copiarlos; olvidar que B Corp certifica la empresa, no cada producto.")),

    dict(id="circular-r-ladder", group="sust", step="u8-circular",
         en=dict(
             name="Circular economy and the R-ladder",
             ask=["Which circular economy initiatives should [company] take, and how much value do they keep?",
                  "Assess [company]'s circular initiatives and its carbon footprint: where should it act first?"],
             tool="Circular economy and the R-ladder: loops that keep products and materials in use replace take, make, use and dispose, ranked from "
                  "refuse, rethink and reduce down to recycle and recover, and the tighter the loop, the more value is kept.",
             first="[Company]'s circular moves sit on [rungs], mostly [design / longer life / recycling]; it should climb to [the next rung] with "
                   "[a revenue model: buy-back, repair, spare parts, renting].",
             grid=dict(head=["Rung or step", "The firm's move (evidence with a figure)", "Value kept and what it costs"],
                       rows=[["Design: refuse, rethink, reduce (R0 to R2)", "[less material or packaging per unit]", "[keeps the most value]"],
                             ["Longer life: reuse, repair, refurbish, remanufacture, repurpose (R3 to R7)", "[returnables, repairs, buy-back, waste turned into a new product: a rate]", "[keeps the product; logistics cost]"],
                             ["Recycle and recover (R8, R9)", "[material or energy recovered: tonnes]", "[keeps only the material or the energy]"],
                             ["Measure per unit of service", "[MIPS = material over the whole life ÷ years of service, before and after]", "[% less material]"],
                             ["Carbon by scope", "[scope 1, 2 and 3 tonnes; scope 3 share]", "[cut first where the tonnes are; offset only the rest]"]]),
             close="Conclusion: [company] should climb from [rung] to [rung] through [move], which keeps [value or material saved] and pays through "
                   "[revenue model]; on carbon, cut [the largest scope] first.",
             ex="Veritas: returnable water bottles are reuse (R3, an 80% return rate but a lower margin), unsold bread brewed into Segunda Vida beer "
                "is repurpose (R7, 477,172 units in 2020 and 2021), and the organic waste it still pays to have collected could become compost sold "
                "back to farms (R8).",
             trap="Taking recycling as the best circular option, when it is the loosest loop; ignoring the logistics cost that can sink a loop; "
                  "claiming carbon neutral mostly with offsets and with scope 3 left out."),
         es=dict(
             name="Economía circular y la escalera de las R",
             ask=["¿Qué iniciativas de economía circular debería emprender [empresa] y cuánto valor conservan?",
                  "Valora las iniciativas circulares y la huella de carbono de [empresa]: ¿dónde debería actuar primero?"],
             tool="Economía circular y escalera de las R: bucles que mantienen en uso productos y materiales sustituyen al extraer, fabricar, usar y "
                  "tirar, ordenados de rechazar, repensar y reducir hasta reciclar y recuperar, y cuanto más corto el bucle, más valor se conserva.",
             first="Las iniciativas circulares de [empresa] están en [peldaños], sobre todo en [diseño / vida más larga / reciclaje]; debería subir a "
                   "[el siguiente peldaño] con [un modelo de ingresos: recompra, reparación, repuestos, alquiler].",
             grid=dict(head=["Peldaño o paso", "Lo que hace la empresa (evidencia con una cifra)", "Valor que conserva y lo que cuesta"],
                       rows=[["Diseño: rechazar, repensar, reducir (R0 a R2)", "[menos material o envase por unidad]", "[conserva el máximo valor]"],
                             ["Vida más larga: reutilizar, reparar, restaurar, refabricar, readaptar (R3 a R7)", "[retornables, reparaciones, recompra, residuos convertidos en un producto nuevo: una tasa]", "[conserva el producto; coste logístico]"],
                             ["Reciclar y recuperar (R8, R9)", "[material o energía recuperados: toneladas]", "[solo conserva el material o la energía]"],
                             ["Medir por unidad de servicio", "[MIPS = material de toda la vida ÷ años de servicio, antes y después]", "[% menos material]"],
                             ["Carbono por alcance", "[toneladas de alcance 1, 2 y 3; peso del alcance 3]", "[recortar primero donde están las toneladas; compensar solo el resto]"]]),
             close="Conclusión: [empresa] debería subir de [peldaño] a [peldaño] con [iniciativa], que conserva [valor o material ahorrado] y se paga "
                   "con [modelo de ingresos]; en carbono, recortar primero [el alcance mayor].",
             ex="Veritas: las botellas de agua retornables son reutilizar (R3, un 80% de retorno pero menos margen), el pan no vendido convertido en "
                "cerveza Segunda Vida es readaptar (R7, 477.172 unidades en 2020 y 2021) y los residuos orgánicos que aún paga por retirar podrían "
                "ser compost vendido a las fincas (R8).",
             trap="Tomar el reciclaje por la mejor opción circular, cuando es el bucle más largo; ignorar el coste logístico que puede hundir un bucle; "
                  "llamarse neutral en carbono sobre todo con compensaciones y sin contar el alcance 3.")),
]
