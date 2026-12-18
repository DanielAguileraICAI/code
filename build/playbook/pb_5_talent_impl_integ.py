ENTRIES = [
    # ------------------------------------------------------------------ talent
    dict(id="hr-cycle", group="talent", step="u8-hr-cycle",
         en=dict(
             name="Hire to retire: the HR cycle and the five HR decisions",
             ask=["Does [company]'s people management, from hiring to exit, serve its strategy? Propose the changes it needs.",
                  "Analyse how [company] selected, trained and paid its [country managers / key staff], and what it should do differently.",
                  "Should [company] develop its talent inside or hire it from outside for [key jobs]?"],
             tool="The HR cycle, from hire to retire: plan, recruit or decruit, select, orient and train, appraise, pay and retain until exit, "
                  "steered by five strategic HR decisions (selection and promotion, appraisal, incentives, management development, labour relations) "
                  "that must fit the strategy and each other.",
             first="[Company]'s HR cycle does not serve its [strategy]: [stage or decision] pulls against it because [fact with a figure], so it "
                   "needs [a mix of making and buying talent] for [key jobs] and [the first change].",
             grid=dict(head=["Decision", "Choice in the case", "Fits the strategy? Evidence with a figure"],
                       rows=[["Planning: recruit or decruit", "[how many people, which skills; shortage or surplus]",
                              "[cost of the option: severance at 33 or 20 days a year against attrition]"],
                             ["Selection and promotion: the make and buy mix", "[which jobs are filled inside, which hired outside; method]",
                              "[is the method valid and reliable? who was hired and why]"],
                             ["Appraisal", "[process or results; who appraises]", "[what is judged against what the strategy needs]"],
                             ["Incentives", "[pay for the job or for performance; bonus weights]", "[the behaviour it buys: a % or a figure]"],
                             ["Management development", "[orientation, training, rotation, mentoring]", "[people trained or certified; turnover in %]"],
                             ["Labour relations", "[contracts, unions, participation]", "[a legal or union fact that limits the choice]"]]),
             close="Conclusion: [company] should [build inside] its [jobs that carry the advantage] and [hire outside] the [jobs the market "
                   "supplies], fixing [stage] first at a cost of [figure].",
             ex="Termoibérica: its country managers came by default (the distributor's former owner, an expatriate with no experience abroad, a "
                "partner appointee), none was trained in the factory or the installer programme, and 80% of their bonus rode on units: turnover "
                "reached 31% in Mexico and Chile's manager resigned.",
             trap="Calling recruitment selection (recruitment builds the pool, selection screens it); treating HR as administration rather than "
                  "strategy; framing make or buy as either/or, when it is usually a mix by job; leaving out the cost of the people decision."),
         es=dict(
             name="De la contratación a la jubilación: el ciclo de RR. HH. y las cinco decisiones",
             ask=["¿Sirve a la estrategia la gestión de personas de [empresa], de la contratación a la salida? Propón los cambios que necesita.",
                  "Analiza cómo seleccionó, formó y retribuyó [empresa] a sus [directores de país / personas clave] y qué debería hacer de otra manera.",
                  "¿Debe [empresa] formar su talento dentro o contratarlo fuera para [puestos clave]?"],
             tool="El ciclo de RR. HH., de la contratación a la jubilación: planificar, reclutar o reducir plantilla, seleccionar, acoger y formar, "
                  "evaluar, retribuir y retener hasta la salida, dirigido por cinco decisiones estratégicas de RR. HH. (selección y promoción, "
                  "evaluación, incentivos, desarrollo directivo y relaciones laborales) que deben encajar con la estrategia y entre sí.",
             first="El ciclo de RR. HH. de [empresa] no sirve a su [estrategia]: [etapa o decisión] tira en contra porque [hecho con cifra], así "
                   "que necesita [una mezcla de hacer y comprar talento] para [puestos clave] y [el primer cambio].",
             grid=dict(head=["Decisión", "Elección en el caso", "¿Encaja con la estrategia? Evidencia con cifra"],
                       rows=[["Planificación: reclutar o reducir plantilla", "[cuántas personas, qué capacidades; déficit o exceso]",
                              "[coste de la opción: indemnización de 33 o 20 días por año frente a desgaste natural]"],
                             ["Selección y promoción: la mezcla de hacer y comprar", "[qué puestos se cubren dentro, cuáles se contratan fuera; método]",
                              "[¿es el método válido y fiable? a quién se contrató y por qué]"],
                             ["Evaluación", "[proceso o resultados; quién evalúa]", "[qué se juzga frente a lo que pide la estrategia]"],
                             ["Incentivos", "[pagar el puesto o el rendimiento; pesos del bonus]", "[la conducta que compra: un % o una cifra]"],
                             ["Desarrollo directivo", "[acogida, formación, rotación, mentoría]", "[personas formadas o certificadas; rotación en %]"],
                             ["Relaciones laborales", "[contratos, sindicatos, participación]", "[un hecho legal o sindical que limita la elección]"]]),
             close="Conclusión: [empresa] debe [formar dentro] sus [puestos que sostienen la ventaja] y [contratar fuera] los [puestos que ofrece "
                   "el mercado], corrigiendo primero [etapa] con un coste de [cifra].",
             ex="Termoibérica: sus directores de país llegaron por defecto (el antiguo dueño del distribuidor, un expatriado sin experiencia fuera, "
                "una persona nombrada por el socio), ninguno se formó en la fábrica ni en el programa de instaladores y el 80% de su bonus dependía "
                "de las unidades: la rotación llegó al 31% en México y el director de Chile dimitió.",
             trap="Confundir reclutar con seleccionar (el reclutamiento forma el grupo de candidatos y la selección lo filtra); tratar RR. HH. como "
                  "administración y no como estrategia; plantear hacer o comprar como un dilema, cuando suele ser una mezcla según el puesto; "
                  "olvidar el coste de la decisión sobre personas.")),

    dict(id="performance-pay", group="talent", step="u8-performance",
         en=dict(
             name="Performance appraisal and pay",
             ask=["How should [company] appraise and pay its [country managers / sales staff] so that they pursue the strategy?",
                  "Which problem does [company]'s current incentive system create, and how would you redesign it?",
                  "Propose an appraisal method and a bonus formula for [job], with SMART goals."],
             tool="Performance appraisal and pay: the appraisal method (from the written essay and rating scale to BARS, MBO and 360°), SMART and "
                  "FAST goals and the weights of the bonus decide what people actually do, because what you measure and pay for is what you get.",
             first="[Company] pays [job] on [current weights], which rewards [behaviour] against the strategy; it should appraise [job] with "
                   "[method] and weight the bonus on [the strategy's drivers].",
             grid=dict(head=["Element", "Today in the case", "Proposal (with a figure)"],
                       rows=[["Appraisal method", "[what is judged: impression, behaviour or results]",
                              "[MBO if the job controls measurable results; BARS if they depend on others; 360° for managers]"],
                             ["Goals", "[the current goal as written]",
                              "[rewritten SMART: specific, measurable, achievable, realistic, time-bound; discussed often during the year (FAST)]"],
                             ["Pay mix", "[fixed, variable, shares, benefits, emotional salary]", "[the mix the strategy needs, and why]"],
                             ["Bonus weights", "[e.g. most of the bonus on one volume figure]", "[few weights on the strategy's drivers, with floors and caps]"],
                             ["Bonus formula", "[what the scheme pays today]", "[target bonus × Σ (weight × attainment) = amount]"],
                             ["Retention", "[turnover in %, resignations]", "[appraisal, pay and career together]"]]),
             close="Conclusion: pay [job] [weights on the drivers] so that [the behaviour the strategy needs] is rewarded, and check by [date] "
                   "that [KPI] moves.",
             ex="Termoibérica paid its country managers 80% on units, which bought volume with 30% discounts in Mexico (margin −8.5%) and "
                "penalised Chile's manager for refusing orders he could not deliver; it should appraise them by MBO and pay 30% on margin, 20% on "
                "sales, 25% on certified installers and claims and 25% on lead time and customer satisfaction.",
             trap="Paying only for what is easy to count (a volume bonus buys volume with discounts); one appraisal method for every job; goals "
                  "with no number or date; forgetting that an algorithm that scores people is still an appraisal, whose criteria must be valid "
                  "and known."),
         es=dict(
             name="Evaluación del desempeño y retribución",
             ask=["¿Cómo debería [empresa] evaluar y retribuir a sus [directores de país / comerciales] para que persigan la estrategia?",
                  "¿Qué problema crea el sistema de incentivos actual de [empresa] y cómo lo rediseñarías?",
                  "Propón un método de evaluación y una fórmula de bonus para [puesto], con objetivos SMART."],
             tool="Evaluación del desempeño y retribución: el método de evaluación (del ensayo escrito y la escala gráfica a las BARS, la APO y el "
                  "360°), los objetivos SMART y FAST y los pesos del bonus deciden lo que la gente hace de verdad, porque lo que se mide y se paga "
                  "es lo que se obtiene.",
             first="[Empresa] paga a [puesto] por [pesos actuales], lo que premia [conducta] contraria a la estrategia; debe evaluar a [puesto] "
                   "con [método] y ponderar el bonus según [los inductores de la estrategia].",
             grid=dict(head=["Elemento", "Hoy en el caso", "Propuesta (con cifra)"],
                       rows=[["Método de evaluación", "[qué se juzga: impresión, conducta o resultados]",
                              "[APO si el puesto controla resultados medibles; BARS si dependen de otros; 360° para directivos]"],
                             ["Objetivos", "[el objetivo actual tal como está escrito]",
                              "[reescrito SMART: específico, medible, alcanzable, realista, con plazo; tratado a menudo durante el año (FAST)]"],
                             ["Mix retributivo", "[fijo, variable, acciones, beneficios sociales, salario emocional]", "[el mix que pide la estrategia, y por qué]"],
                             ["Pesos del bonus", "[p. ej. casi todo el bonus en una cifra de volumen]",
                              "[pocos pesos en los inductores de la estrategia, con mínimos y topes]"],
                             ["Fórmula del bonus", "[lo que paga hoy el esquema]", "[bonus objetivo × Σ (peso × logro) = importe]"],
                             ["Retención", "[rotación en %, dimisiones]", "[evaluación, retribución y carrera juntas]"]]),
             close="Conclusión: hay que pagar a [puesto] [pesos en los inductores] para que se premie [la conducta que pide la estrategia], y "
                   "comprobar antes de [fecha] que [KPI] se mueve.",
             ex="Termoibérica pagaba a sus directores de país el 80% por unidades, lo que compró volumen con descuentos del 30% en México (margen "
                "−8,5%) y penalizó al director de Chile por rechazar pedidos que no podía entregar; debe evaluarlos por APO y pagar un 30% por "
                "margen, un 20% por ventas, un 25% por instaladores certificados y reclamaciones y un 25% por plazo de entrega y satisfacción del "
                "cliente.",
             trap="Pagar solo lo fácil de contar (un bonus por volumen compra volumen con descuentos); un único método de evaluación para todos "
                  "los puestos; objetivos sin cifra ni fecha; olvidar que un algoritmo que puntúa a personas sigue siendo una evaluación, cuyos "
                  "criterios deben ser válidos y conocidos.")),

    # ------------------------------------------------------------------ implementation
    dict(id="impl-matrix", group="impl", step="u10-matrix",
         en=dict(
             name="Strategy implementation: the formulation × implementation matrix",
             ask=["Is [company]'s problem one of strategy or of execution? Justify it with evidence on both.",
                  "The founder argues that the problem is one of people and not of strategy. Do you agree?",
                  "Explain the difference between formulating and implementing a strategy, and diagnose [company] with it."],
             tool="The formulation × implementation matrix: it judges separately whether the strategy suits its market (strategic fit) and "
                  "whether the organisation delivers it (organisational fit), giving four outcomes, success, trouble, rescue or ruin, and failure, "
                  "each with its own remedy.",
             first="[Company or unit] is in [success / trouble / rescue or ruin / failure]: its strategy is [appropriate / inappropriate] because "
                   "[market fact], and its execution is [excellent / poor] because [organisation fact].",
             grid=dict(head=["Axis", "Verdict", "Evidence from the case (with a figure)"],
                       rows=[["Formulation: strategic fit with market, rivals and regulation", "[appropriate / inappropriate]",
                              "[what the market demands against what the firm offers: a price, share or demand figure]"],
                             ["Implementation: organisational fit with structure, systems, people and culture", "[excellent / poor]",
                              "[a structure, KPI or skills fact; plan attainment in %]"],
                             ["Cell", "[success / trouble / rescue or ruin / failure]",
                              "[test: would fixing execution alone bring it back to plan or to profit?]"],
                             ["Unit by unit", "[a cell for each country or business]", "[one market fact and one organisation fact per unit]"],
                             ["Why execution failed", "[which of the six causes]",
                              "[longer than planned, tasks not defined, skills lacking, outside events, weak leadership, no tracking]"]]),
             close="Conclusion: it is [a strategy / an execution / a strategy and execution] problem, so [company] should first [decide the "
                   "strategy / fix execution / check the plan's premises] and then [align the organisation with the 7S].",
             ex="Termoibérica is in failure, not just trouble: it never chose an international strategy (a heating product sent to a Mexico that "
                "buys cooling from rivals 35% cheaper) and it executed poorly (a part-time project head, 80% of the bonus on units), so the problem "
                "is not only people, as the founder claims.",
             trap="Concluding “the strategy failed” from the results alone; one verdict for the whole firm when units differ (one country in "
                  "trouble, another in failure); blaming people while structure, incentives and decision rights stay the same."),
         es=dict(
             name="Implantación estratégica: la matriz formulación × implantación",
             ask=["¿El problema de [empresa] es de estrategia o de ejecución? Justifícalo con evidencias de las dos.",
                  "El fundador sostiene que el problema es de personas y no de estrategia. ¿Estás de acuerdo?",
                  "Explica la diferencia entre formular e implantar una estrategia y diagnostica con ella a [empresa]."],
             tool="La matriz formulación × implantación: juzga por separado si la estrategia encaja con su mercado (ajuste estratégico) y si la "
                  "organización la lleva a cabo (ajuste organizativo), y da cuatro resultados, éxito, problema, rescate o ruina y fracaso, cada uno "
                  "con su remedio.",
             first="[Empresa o unidad] está en [éxito / problema / rescate o ruina / fracaso]: su estrategia es [apropiada / inapropiada] porque "
                   "[hecho del mercado], y su ejecución es [excelente / mala] porque [hecho de la organización].",
             grid=dict(head=["Eje", "Veredicto", "Evidencia del caso (con cifra)"],
                       rows=[["Formulación: ajuste estratégico con el mercado, los rivales y la regulación", "[apropiada / inapropiada]",
                              "[lo que pide el mercado frente a lo que ofrece la empresa: una cifra de precio, cuota o demanda]"],
                             ["Implantación: ajuste organizativo con la estructura, los sistemas, las personas y la cultura", "[excelente / mala]",
                              "[un hecho de estructura, KPI o habilidades; cumplimiento del plan en %]"],
                             ["Celda", "[éxito / problema / rescate o ruina / fracaso]",
                              "[prueba: ¿bastaría arreglar la ejecución para volver al plan o al beneficio?]"],
                             ["Unidad por unidad", "[una celda por país o negocio]", "[un hecho del mercado y uno de la organización por unidad]"],
                             ["Por qué falló la ejecución", "[cuál de las seis causas]",
                              "[más tiempo del previsto, tareas sin definir, falta de habilidades, hechos externos, liderazgo débil, sin seguimiento]"]]),
             close="Conclusión: es un problema de [estrategia / ejecución / estrategia y ejecución], así que [empresa] debe primero [decidir la "
                   "estrategia / arreglar la ejecución / revisar las premisas del plan] y después [alinear la organización con las 7S].",
             ex="Termoibérica está en fracaso, no solo en problema: nunca eligió una estrategia internacional (un equipo de calefacción enviado a "
                "un México que compra frío a rivales un 35% más baratos) y ejecutó mal (un responsable a tiempo parcial, el 80% del bonus por "
                "unidades), así que el problema no es solo de personas, como sostiene el fundador.",
             trap="Concluir «la estrategia ha fallado» solo por los resultados; un único veredicto para toda la empresa cuando las unidades "
                  "difieren (un país en problema, otro en fracaso); culpar a las personas mientras la estructura, los incentivos y los derechos "
                  "de decisión siguen igual.")),

    dict(id="seven-s", group="impl", step="u10-7s",
         en=dict(
             name="McKinsey 7S",
             ask=["Apply the McKinsey 7S model to [company]'s project: for each S, state what is failing or misaligned with the strategy, with "
                  "evidence, and say which S is the weakest link and why.",
                  "Is [company]'s organisation ready to execute its new strategy?",
                  "Which changes in structure, systems, staff, skills, style and values does the strategy need?"],
             tool="The McKinsey 7S: seven interconnected elements, three hard (strategy, structure, systems) and four soft (style, staff, skills "
                  "and, at the centre, shared values), that must all pull the same way for a strategy to work.",
             first="[Company]'s 7S do not fit its [strategy in one phrase]: [S] and [S] pull against it, and the weakest link is [S], because "
                   "[reason].",
             grid=dict(head=["S", "Fits the strategy?", "Evidence from the case (a figure or a quote)"],
                       rows=[["Strategy", "[explicit / vague]", "[one sentence: the yardstick for the other six]"],
                             ["Structure", "[fits / pulls against]", "[who decides, who reports to whom, how long a request takes]"],
                             ["Systems", "[fits / pulls against]", "[what KPIs and bonuses reward: % of the bonus on volume, what the board reads]"],
                             ["Shared values", "[fits / pulls against]", "[a value that turned into rigidity: a quote]"],
                             ["Style", "[fits / pulls against]", "[how top managers decide: centralised, top-down, with dialogue]"],
                             ["Staff", "[fits / pulls against]", "[who the people are: profiles, turnover in %]"],
                             ["Skills", "[fits / pulls against]", "[what the organisation can do: a core skill not transferred, with a figure]"]]),
             close="Weakest link: [S], because [why it drags the others]; change [hard S] first, in months, then [soft S], in years.",
             ex="Termoibérica's 7S were copied from Spain: the weakest link is strategy, never decided, and systems are the most urgent fix, since "
                "80% of the bonus on units pushed 30% discounts in Mexico (margin −8.5%).",
             trap="Seven definitions with no verdict; confusing staff (the people) with skills (what the organisation as a whole can do); no "
                  "weakest link; fixing one S and leaving the others that pull it back."),
         es=dict(
             name="Las 7S de McKinsey",
             ask=["Aplica el modelo de las 7S de McKinsey al proyecto de [empresa]: para cada S, indica qué falla o qué está desalineado con la "
                  "estrategia, con evidencias, y señala cuál es el eslabón más débil y por qué.",
                  "¿Está preparada la organización de [empresa] para ejecutar su nueva estrategia?",
                  "¿Qué cambios en estructura, sistemas, personal, habilidades, estilo y valores necesita la estrategia?"],
             tool="Las 7S de McKinsey: siete elementos interconectados, tres duros (estrategia, estructura, sistemas) y cuatro blandos (estilo, "
                  "personal, habilidades y, en el centro, valores compartidos), que deben tirar todos en la misma dirección para que la estrategia "
                  "funcione.",
             first="Las 7S de [empresa] no encajan con su [estrategia en una frase]: [S] y [S] tiran en contra, y el eslabón más débil es [S], "
                   "porque [razón].",
             grid=dict(head=["S", "¿Encaja con la estrategia?", "Evidencia del caso (una cifra o una cita)"],
                       rows=[["Estrategia", "[explícita / vaga]", "[una frase: la vara para juzgar las otras seis]"],
                             ["Estructura", "[encaja / tira en contra]", "[quién decide, quién depende de quién, cuánto tarda una petición]"],
                             ["Sistemas", "[encaja / tira en contra]", "[qué premian los KPI y el bonus: % del bonus por volumen, qué lee el consejo]"],
                             ["Valores compartidos", "[encaja / tira en contra]", "[un valor convertido en rigidez: una cita]"],
                             ["Estilo", "[encaja / tira en contra]", "[cómo deciden los altos directivos: centralizado, de arriba abajo, con diálogo]"],
                             ["Personal", "[encaja / tira en contra]", "[quiénes son las personas: perfiles, rotación en %]"],
                             ["Habilidades", "[encaja / tira en contra]", "[lo que sabe hacer la organización: una habilidad clave no transferida, con cifra]"]]),
             close="Eslabón más débil: [S], porque [por qué arrastra a las demás]; se cambia primero [S dura], en meses, y después [S blanda], "
                   "en años.",
             ex="Las 7S de Termoibérica se copiaron de España: el eslabón más débil es la estrategia, que nunca se decidió, y los sistemas son lo "
                "más urgente, porque el 80% del bonus por unidades empujó a descuentos del 30% en México (margen −8,5%).",
             trap="Siete definiciones sin veredicto; confundir personal (las personas) con habilidades (lo que sabe hacer la organización en su "
                  "conjunto); no nombrar el eslabón más débil; arreglar una S y dejar las que tiran de ella hacia atrás.")),

    dict(id="structure-strategy", group="impl", step="u10-structure",
         en=dict(
             name="Structure follows strategy",
             ask=["Propose an organisational structure for [company]'s [international business / new strategy]: who leads it, who it reports "
                  "to, what headquarters decides and what each unit decides.",
                  "Does [company]'s structure fit its strategy? Justify it.",
                  "How should [company]'s structure change as it [diversifies / goes abroad]?"],
             tool="Chandler's rule, structure follows strategy: when a firm grows, integrates, diversifies or goes abroad, the old structure stops "
                  "working and it needs the one that fits the new strategy, functional, divisional, holding, international division, product "
                  "divisions, country companies or a matrix.",
             first="[Company]'s [current structure] does not fit its [strategy]; it needs [structure], with [who] reporting to [whom], [what] "
                   "decided at headquarters and [what] decided in each unit.",
             grid=dict(head=["Step", "What to write", "Evidence from the case"],
                       rows=[["Strategy", "[growth path: size, integration, related or unrelated diversification, abroad; international strategy]",
                              "[the fact that shows it]"],
                             ["Current structure", "[simple / functional / divisional / holding / international division / matrix]",
                              "[who decides and how far from the market]"],
                             ["Mismatch", "[what the structure blocks]", "[a delay, an overloaded manager, a unit with no voice: a figure]"],
                             ["Structure that follows",
                              "[the one that fits: global ↔ product divisions; multidomestic ↔ country companies; transnational ↔ matrix]",
                              "[why it fits this strategy]"],
                             ["Reporting lines and decision rights", "[who reports to whom]",
                              "[headquarters: brand, capital, standards; units: products, price, channel, local hiring]"]]),
             close="Recommendation: move to [structure] by [date] and change [systems and incentives] with it, because a new organisation chart "
                   "alone does not implement the strategy.",
             ex="Termoibérica's international project, run part-time by Spain's commercial director with every product decision in Paterna "
                "committees (seven months to refuse a cooling-only unit), does not fit a strategy of local adaptation; it needs an international "
                "division under a full-time director reporting to the CEO, with headquarters deciding platform, brand and quality and each country "
                "deciding range variants, price and service.",
             trap="Recommending a matrix by reflex (two bosses, slower decisions; it pays only when product and country both matter); a new chart "
                  "with the same systems and incentives; describing structures without naming the strategy they follow."),
         es=dict(
             name="La estructura sigue a la estrategia",
             ask=["Propón una estructura organizativa para [el negocio internacional / la nueva estrategia] de [empresa]: quién lo dirige, a "
                  "quién reporta, qué decide la central y qué decide cada unidad.",
                  "¿Encaja la estructura de [empresa] con su estrategia? Justifícalo.",
                  "¿Cómo debe cambiar la estructura de [empresa] a medida que [se diversifica / sale al exterior]?"],
             tool="La regla de Chandler, la estructura sigue a la estrategia: cuando una empresa crece, se integra, se diversifica o sale al "
                  "exterior, la estructura anterior deja de funcionar y necesita la que encaja con la nueva estrategia, funcional, divisional, "
                  "holding, división internacional, divisiones de producto, compañías por país o una matriz.",
             first="La [estructura actual] de [empresa] no encaja con su [estrategia]; necesita [estructura], con [quién] reportando a [quién], "
                   "[qué] decidido en la central y [qué] decidido en cada unidad.",
             grid=dict(head=["Paso", "Qué escribir", "Evidencia del caso"],
                       rows=[["Estrategia", "[vía de crecimiento: tamaño, integración, diversificación relacionada o no, exterior; estrategia internacional]",
                              "[el hecho que lo muestra]"],
                             ["Estructura actual", "[simple / funcional / divisional / holding / división internacional / matriz]",
                              "[quién decide y a qué distancia del mercado]"],
                             ["Desajuste", "[lo que bloquea la estructura]", "[un retraso, un directivo saturado, una unidad sin voz: una cifra]"],
                             ["Estructura que sigue a la estrategia",
                              "[la que encaja: global ↔ divisiones de producto; multidoméstica ↔ compañías por país; transnacional ↔ matriz]",
                              "[por qué encaja con esta estrategia]"],
                             ["Líneas de dependencia y derechos de decisión", "[quién reporta a quién]",
                              "[la central: marca, capital, estándares; las unidades: productos, precio, canal, contratación local]"]]),
             close="Recomendación: pasar a [estructura] antes de [fecha] y cambiar con ella [los sistemas y los incentivos], porque un organigrama "
                   "nuevo no implanta por sí solo la estrategia.",
             ex="El proyecto internacional de Termoibérica, llevado a tiempo parcial por el director comercial de España y con cada decisión de "
                "producto en comités de Paterna (siete meses para rechazar un equipo solo frío), no encaja con una estrategia de adaptación local; "
                "necesita una división internacional con un director a tiempo completo que reporte a la consejera delegada, en la que la central "
                "decida plataforma, marca y calidad y cada país decida variantes de gama, precio y servicio.",
             trap="Recomendar una matriz por reflejo (dos jefes, decisiones más lentas; solo compensa cuando importan a la vez el producto y el "
                  "país); un organigrama nuevo con los mismos sistemas e incentivos; describir estructuras sin nombrar la estrategia a la que "
                  "siguen.")),

    dict(id="lewin-change", group="impl", step="u10-change",
         en=dict(
             name="Change management: Lewin",
             ask=["How should [company] manage the change the new strategy needs? Which resistance will it meet, and how would you reduce it?",
                  "Propose a change plan for integrating [the acquired company / the new system], with its phases and dates.",
                  "Who will resist [the change] and why? Propose a tactic for each."],
             tool="Lewin's model of change: unfreeze (make the need for change felt, with numbers), change (move structure, systems and "
                  "behaviour) and refreeze (lock the new way in with incentives, KPIs and routines), handling each resister, individual, group or "
                  "organisational, with the tactic that fits it.",
             first="[Company] must [change] in three phases: unfreeze with [the gap in numbers], change [what] by [date], and refreeze with [new "
                   "incentive or KPI]; the key resister is [group], handled by [tactic].",
             grid=dict(head=["Phase or resister", "Action or tactic", "Evidence and sign of progress"],
                       rows=[["Trigger and agent", "[the symptom; who leads the change]", "[a falling result: a figure]"],
                             ["Unfreeze", "[show the gap and the cost of doing nothing; say what stays]", "[plan against actual, in %]"],
                             ["Change", "[hard S first, a pilot, an early win, the people affected in the design]", "[a dated action and a measurable sign]"],
                             ["Refreeze", "[new incentives, KPIs, routines, training, leaders who model it]", "[the new bonus or scorecard, and from when]"],
                             ["Resister: [who], [individual / group / organisational]",
                              "[information / participation / negotiation and incentives / rapid diffusion / key people]",
                              "[what it loses, and the concrete offer]"],
                             ["Resister: [who], [level]", "[tactic]", "[what it loses, and the concrete offer]"]]),
             close="Conclusion: unfreeze with [figure], change [first hard S] by [date], and refreeze with [incentive or KPI], or the organisation "
                   "slides back within months.",
             ex="Termoibérica must unfreeze with the gap (52%, 68% and 28% of plan abroad, €1.8m lost a year), give the engineering director, who "
                "sees the subsidiaries' requests as nuisances, participation and a dedicated cell of four engineers, and negotiate with the "
                "Moroccan partner, who holds the exit clause.",
             trap="Skipping unfreezing (announcing a new structure to people who see no problem); stopping at the change with no refreezing; one "
                  "tactic for everybody; naming resisters without saying what each one loses."),
         es=dict(
             name="Gestión del cambio: Lewin",
             ask=["¿Cómo debería gestionar [empresa] el cambio que necesita la nueva estrategia? ¿Qué resistencias encontrará y cómo las reducirías?",
                  "Propón un plan de cambio para integrar [la empresa adquirida / el nuevo sistema], con sus fases y fechas.",
                  "¿Quién se resistirá a [el cambio] y por qué? Propón una táctica para cada resistencia."],
             tool="El modelo de cambio de Lewin: descongelar (hacer sentir la necesidad del cambio, con cifras), cambiar (mover estructura, "
                  "sistemas y conducta) y recongelar (fijar la nueva forma de trabajar con incentivos, KPI y rutinas), tratando cada resistencia, "
                  "individual, de grupo u organizativa, con la táctica que le encaja.",
             first="[Empresa] debe [cambiar] en tres fases: descongelar con [la brecha en cifras], cambiar [qué] antes de [fecha] y recongelar con "
                   "[nuevo incentivo o KPI]; la resistencia clave es [grupo], que se trata con [táctica].",
             grid=dict(head=["Fase o resistencia", "Acción o táctica", "Evidencia y señal de avance"],
                       rows=[["Detonante y agente", "[el síntoma; quién lidera el cambio]", "[un resultado que cae: una cifra]"],
                             ["Descongelación", "[mostrar la brecha y el coste de no hacer nada; decir qué se mantiene]", "[plan frente a real, en %]"],
                             ["Cambio", "[primero las S duras, un piloto, una victoria rápida, los afectados en el diseño]",
                              "[una acción con fecha y una señal medible]"],
                             ["Recongelación", "[nuevos incentivos, KPI, rutinas, formación, directivos que dan ejemplo]",
                              "[el nuevo bonus o cuadro de mando, y desde cuándo]"],
                             ["Resistencia: [quién], [individual / de grupo / organizativa]",
                              "[información / participación / negociación e incentivos / difusión rápida / personas clave]",
                              "[lo que pierde y la oferta concreta]"],
                             ["Resistencia: [quién], [nivel]", "[táctica]", "[lo que pierde y la oferta concreta]"]]),
             close="Conclusión: descongelar con [cifra], cambiar [primera S dura] antes de [fecha] y recongelar con [incentivo o KPI], o la "
                   "organización volverá atrás en pocos meses.",
             ex="Termoibérica debe descongelar con la brecha (el 52%, el 68% y el 28% del plan fuera de España, 1,8 M€ perdidos al año), dar al "
                "director de ingeniería, que ve las peticiones de las filiales como molestias, participación y una célula de cuatro ingenieros "
                "dedicados, y negociar con el socio marroquí, que tiene la cláusula de salida.",
             trap="Saltarse la descongelación (anunciar una estructura nueva a quien no ve ningún problema); pararse en el cambio sin recongelar; "
                  "una misma táctica para todos; nombrar resistencias sin decir qué pierde cada una.")),

    dict(id="leadership-governance", group="impl", step="u10-leadership",
         en=dict(
             name="Leadership and governance",
             ask=["What failed in the leadership of the project (CEO, project director, unit managers, board)? Propose a governance structure "
                  "and justify the profile of the person who should lead it.",
                  "What leadership does [company]'s new strategy need?",
                  "What should headquarters decide and what should each [country / business] decide?"],
             tool="Leadership and governance: leadership moves the organisation towards its strategy through four activities (set the direction, "
                  "design the organisation, build a culture of excellence and ethics, manage political pressure), with a style that follows the "
                  "strategic direction, and governance fixes roles, reporting lines and who decides what.",
             first="[Company]'s leadership failed at [activity], because [fact]; [the unit] needs a [profile] leading it full time and reporting "
                   "to [whom], with headquarters deciding [what] and [the units] deciding [what].",
             grid=dict(head=["Actor or element", "Verdict", "Evidence or proposal"],
                       rows=[["[CEO]", "[the activity that failed: direction, organisation, culture and ethics, political pressure]", "[a fact or a quote]"],
                             ["[Project or unit leader]", "[time, authority, profile]", "[a quote or a figure]"],
                             ["Board", "[what it approved; what it controls]", "[what it reads each quarter]"],
                             ["Style and power the direction needs",
                              "[entrepreneur for growth / professional for harvest / caretaker for stability / visionary for survival]; "
                              "[power of the post and of the person]",
                              "[why it fits the business's direction]"],
                             ["Governance: roles and decision rights", "[who leads, who reports to whom]",
                              "[headquarters: brand, capital, standards, entry and exit; units: products, prices, channels, local hiring]"]]),
             close="Proposal: a [profile] leads [the unit] full time and reports to [whom]; the board controls it through [KPIs] every [quarter].",
             ex="Termoibérica: the CEO handed a strategic bet to a part-time manager (“10% of the business, 50% of my time”) and the board reads "
                "only sales and margin; a full-time international director should report to the CEO, with headquarters deciding platform, brand, "
                "quality and capital and each country deciding range variants, price, channel and service.",
             trap="“The problem is people” is half an answer: new leaders under the same structure, incentives and decision rights fall into the "
                  "same trap; talking only about the CEO; governance with no decision rights; a style not tied to the strategic direction."),
         es=dict(
             name="Liderazgo y gobierno corporativo",
             ask=["¿Qué ha fallado en el liderazgo del proyecto (consejero delegado, director del proyecto, directores de unidad, consejo)? "
                  "Propón una estructura de gobierno y justifica el perfil de quien debería dirigirlo.",
                  "¿Qué liderazgo necesita la nueva estrategia de [empresa]?",
                  "¿Qué debe decidir la central y qué debe decidir cada [país / negocio]?"],
             tool="Liderazgo y gobierno corporativo: el liderazgo mueve la organización hacia su estrategia con cuatro actividades (marcar la "
                  "dirección, diseñar la organización, crear una cultura de excelencia y ética, gestionar la presión política) y con un estilo que "
                  "sigue a la dirección estratégica, y el gobierno fija roles, líneas de dependencia y quién decide qué.",
             first="El liderazgo de [empresa] falló en [actividad], porque [hecho]; [la unidad] necesita un [perfil] que la dirija a tiempo "
                   "completo y reporte a [quién], con la central decidiendo [qué] y [las unidades] decidiendo [qué].",
             grid=dict(head=["Actor o elemento", "Veredicto", "Evidencia o propuesta"],
                       rows=[["[Consejero delegado]", "[la actividad que falló: dirección, organización, cultura y ética, presión política]",
                              "[un hecho o una cita]"],
                             ["[Responsable del proyecto o de la unidad]", "[tiempo, autoridad, perfil]", "[una cita o una cifra]"],
                             ["Consejo", "[qué aprobó; qué controla]", "[qué lee cada trimestre]"],
                             ["Estilo y poder que pide la dirección",
                              "[emprendedor para crecer / profesional para cosechar / conservador para la estabilidad / visionario para sobrevivir]; "
                              "[poder del puesto y de la persona]",
                              "[por qué encaja con la dirección del negocio]"],
                             ["Gobierno: roles y derechos de decisión", "[quién dirige, quién depende de quién]",
                              "[la central: marca, capital, estándares, entrar o salir; las unidades: productos, precios, canales, contratación local]"]]),
             close="Propuesta: un [perfil] dirige [la unidad] a tiempo completo y reporta a [quién]; el consejo lo controla con [KPI] cada "
                   "[trimestre].",
             ex="Termoibérica: la consejera delegada dejó una apuesta estratégica en manos de un directivo a tiempo parcial («el 10% del negocio, "
                "el 50% de mi tiempo») y el consejo solo lee ventas y margen; un director internacional a tiempo completo debe reportar a la "
                "consejera delegada, con la central decidiendo plataforma, marca, calidad y capital y cada país decidiendo variantes de gama, "
                "precio, canal y servicio.",
             trap="«El problema son las personas» es media respuesta: nuevos líderes con la misma estructura, los mismos incentivos y los mismos "
                  "derechos de decisión caen en la misma trampa; hablar solo del consejero delegado; un gobierno sin derechos de decisión; un "
                  "estilo que no se liga a la dirección estratégica.")),

    dict(id="control-systems", group="impl", step="u10-control",
         en=dict(
             name="Planning and control systems",
             ask=["Define planning and control systems and explain, with an example from the case, how a badly designed control system can push "
                  "the organisation into behaviour against the strategy.",
                  "With which indicators will the board know, quarter by quarter, whether implementation is progressing, and when should a unit "
                  "be corrected or abandoned?",
                  "On what should [unit manager] be measured and paid?"],
             tool="Planning and control systems: plan, execute, measure, compare with the plan and correct, with each unit run as a responsibility "
                  "centre (cost, revenue, profit, investment or discretionary expense) and measured on what its manager controls, because what "
                  "you measure is what you get.",
             first="[Company]'s control system pushes [unit] against the strategy: it measures [current KPI], so managers [behaviour], while the "
                   "strategy needs [driver]; it should measure [new KPI] instead.",
             grid=dict(head=["Step", "In the case", "Evidence (with a figure)"],
                       rows=[["Responsibility centre", "[cost / revenue / profit / investment / discretionary expense]",
                              "[what the manager controls: prices, costs, capital]"],
                             ["Current KPI and bonus", "[what is measured, and its weight in the bonus]", "[the figure, e.g. a % of the bonus on volume]"],
                             ["Behaviour it rewards", "[discounts, refused orders, cut investment]", "[the effect: a margin %, a resignation, turnover]"],
                             ["Pitfall", "[wrong measure / wrong level / too much internal competition]", "[why it is that one]"],
                             ["Implementation or strategy control", "[is the plan executed? do its premises still hold?]", "[a premise that changed]"],
                             ["Corrected measure", "[KPIs that fit the centre and the strategy, with weights]", "[today → target, date]"]]),
             close="Conclusion: measure [unit] as a [type of centre] on [KPIs with weights], and add [leading indicator] to what the board reads "
                   "every [quarter].",
             ex="Termoibérica measured its subsidiaries on units, with 80% of the bonus on volume, while the strategy needed margin, service and "
                "installers: Mexico hit the figure with 30% discounts (margin −8.5%), Chile's manager was penalised for refusing orders he could "
                "not deliver, and the board's two-page report had no service or installer indicator.",
             trap="A KPI easy to count (units, premiums written, accounts opened) instead of the one that matters; measuring a manager on what he "
                  "or she does not control, such as the exchange rate; only looking back at execution, never checking whether the plan's "
                  "premises still hold."),
         es=dict(
             name="Sistemas de planificación y control",
             ask=["Define el concepto de sistemas de planificación y control y explica, con un ejemplo del caso, cómo un sistema de control mal "
                  "diseñado puede empujar a la organización a comportamientos contrarios a la estrategia.",
                  "¿Con qué indicadores sabrá el consejo, trimestre a trimestre, si avanza la implantación, y cuándo habría que corregir o "
                  "abandonar una unidad?",
                  "¿Con qué indicadores debería medirse y retribuirse a [directivo de la unidad]?"],
             tool="Los sistemas de planificación y control: planificar, ejecutar, medir, comparar con el plan y corregir, dirigiendo cada unidad "
                  "como un centro de responsabilidad (costes, ingresos, beneficios, inversión o gasto discrecional) medido por lo que controla su "
                  "directivo, porque se obtiene lo que se mide.",
             first="El sistema de control de [empresa] empuja a [unidad] contra la estrategia: mide [KPI actual], así que los directivos "
                   "[conducta], cuando la estrategia necesita [inductor]; debería medir [nuevo KPI].",
             grid=dict(head=["Paso", "En el caso", "Evidencia (con cifra)"],
                       rows=[["Centro de responsabilidad", "[costes / ingresos / beneficios / inversión / gasto discrecional]",
                              "[lo que controla el directivo: precios, costes, capital]"],
                             ["KPI y bonus actuales", "[qué se mide y su peso en el bonus]", "[la cifra, p. ej. un % del bonus por volumen]"],
                             ["Conducta que premia", "[descuentos, pedidos rechazados, inversión recortada]",
                              "[el efecto: un margen en %, una dimisión, la rotación]"],
                             ["Error", "[medida inadecuada / nivel inadecuado / competencia interna excesiva]", "[por qué es ese]"],
                             ["Control de la implantación o control estratégico", "[¿se ejecuta el plan? ¿siguen valiendo sus premisas?]",
                              "[una premisa que ha cambiado]"],
                             ["Medida corregida", "[KPI que encajan con el centro y la estrategia, con pesos]", "[hoy → meta, fecha]"]]),
             close="Conclusión: medir [unidad] como centro de [tipo] por [KPI con pesos] y añadir [indicador adelantado] a lo que lee el consejo "
                   "cada [trimestre].",
             ex="Termoibérica medía a sus filiales en unidades, con el 80% del bonus ligado al volumen, cuando la estrategia necesitaba margen, "
                "servicio e instaladores: México llegó a la cifra con descuentos del 30% (margen −8,5%), el director de Chile fue penalizado por "
                "rechazar pedidos que no podía entregar y el informe de dos páginas del consejo no tenía ningún indicador de servicio ni de "
                "instaladores.",
             trap="Un KPI fácil de contar (unidades, primas emitidas, cuentas abiertas) en lugar del que importa; medir a un directivo por lo que "
                  "no controla, como el tipo de cambio; mirar solo atrás, a la ejecución, sin comprobar si siguen valiendo las premisas del plan.")),

    dict(id="bsc-map", group="impl", step="u10-bsc",
         en=dict(
             name="Balanced Scorecard and strategy map",
             ask=["Design a Balanced Scorecard for [company]: for each of the four perspectives, one strategic objective and two indicators with "
                  "their [year] target. Explain how the perspectives are causally linked and which problem of the current incentive system it "
                  "fixes.",
                  "With which indicators will the board know whether the strategy works, before the accounts show it?",
                  "Propose the KPIs with which you would follow [company]'s plan."],
             tool="The Balanced Scorecard (Kaplan and Norton): the strategy turned into objectives, indicators, targets and actions in four "
                  "perspectives, financial, customer, internal processes, and learning and growth, linked bottom-up by cause and effect in a "
                  "strategy map.",
             first="[Company]'s scorecard links [learning objective] → [process objective] → [customer objective] → [financial objective], and "
                   "replaces [current KPI] as the measure managers are paid on.",
             grid=dict(head=["Perspective", "Objective", "Indicator: today → target, date", "Action"],
                       rows=[["Financial", "[e.g. profitable growth]", "[sales or margin: today from the case → target, year]", "[what moves it]"],
                             ["Customer", "[what the target segments must see]", "[share, retention, satisfaction or claims: today → target]",
                              "[what moves it]"],
                             ["Internal processes", "[the few processes to excel at]", "[lead time, defects, new products: today → target]",
                              "[what moves it]"],
                             ["Learning and growth", "[skills, systems, culture]", "[turnover, training, people certified: today → target]",
                              "[what moves it]"]]),
             close="Strategy map: [learning] → [processes] → [customers] → [financial]; it fixes [the current incentive problem] by paying on "
                   "[new weights].",
             ex="Termoibérica 2027: local staff turnover ≤ 15% (Mexico 31%) → lead time in Chile ≤ 4 weeks (12) → certified installers abroad ≥ "
                "150 (57) → operating margin abroad ≥ −2% (−8.4%), replacing a bonus 80% on units.",
             trap="Indicators in four boxes with no targets, dates or arrows (a dashboard, not a strategy); only financial indicators, which lag; "
                  "an empty learning perspective; more than two objectives per perspective."),
         es=dict(
             name="Cuadro de mando integral y mapa estratégico",
             ask=["Diseña un cuadro de mando integral para [empresa]: para cada una de las cuatro perspectivas, un objetivo estratégico y dos "
                  "indicadores con su meta para [año]. Explica cómo se relacionan causalmente las perspectivas y qué problema del sistema de "
                  "incentivos actual corrige.",
                  "¿Con qué indicadores sabrá el consejo si la estrategia funciona, antes de verlo en las cuentas?",
                  "Propón los KPI con los que seguirías el plan de [empresa]."],
             tool="El cuadro de mando integral (Kaplan y Norton): la estrategia traducida en objetivos, indicadores, metas y acciones en cuatro "
                  "perspectivas, financiera, clientes, procesos internos y aprendizaje y crecimiento, unidas de abajo arriba por causa y efecto en "
                  "un mapa estratégico.",
             first="El cuadro de mando de [empresa] une [objetivo de aprendizaje] → [objetivo de procesos] → [objetivo de clientes] → [objetivo "
                   "financiero] y sustituye a [KPI actual] como la medida por la que se paga a los directivos.",
             grid=dict(head=["Perspectiva", "Objetivo", "Indicador: hoy → meta, fecha", "Acción"],
                       rows=[["Financiera", "[p. ej. crecimiento rentable]", "[ventas o margen: hoy según el caso → meta, año]", "[qué lo mueve]"],
                             ["Clientes", "[lo que deben percibir los segmentos objetivo]",
                              "[cuota, retención, satisfacción o reclamaciones: hoy → meta]", "[qué lo mueve]"],
                             ["Procesos internos", "[los pocos procesos en que hay que destacar]",
                              "[plazo de entrega, defectos, productos nuevos: hoy → meta]", "[qué lo mueve]"],
                             ["Aprendizaje y crecimiento", "[habilidades, sistemas, cultura]",
                              "[rotación, formación, personas certificadas: hoy → meta]", "[qué lo mueve]"]]),
             close="Mapa estratégico: [aprendizaje] → [procesos] → [clientes] → [financiera]; corrige [el problema actual de incentivos] pagando "
                   "por [nuevos pesos].",
             ex="Termoibérica 2027: rotación del personal local ≤ 15% (México 31%) → plazo de entrega en Chile ≤ 4 semanas (12) → instaladores "
                "certificados fuera ≥ 150 (57) → margen operativo fuera ≥ −2% (−8,4%), en lugar de un bonus con el 80% por unidades.",
             trap="Indicadores en cuatro cajas sin metas, fechas ni flechas (un panel, no una estrategia); solo indicadores financieros, que llegan "
                  "tarde; la perspectiva de aprendizaje vacía; más de dos objetivos por perspectiva.")),

    # ------------------------------------------------------------------ integrating question and theory
    dict(id="integrating-plan", group="integ", step="u1-answer",
         en=dict(
             name="Integrating question: the strategic plan",
             ask=["What is your final strategic recommendation to [CEO] for the future of [company]? Make a qualitative and quantitative "
                  "proposal for the strategic plan for [period] (80%).",
                  "You are [CEO]. Write, in one page, the proposal you will take to the board: strategy, three immediate decisions, a revenue "
                  "target and the indicators on which the board will assess you each quarter.",
                  "Identify the main risks of your plan and the indicators with which you would follow it (20%)."],
             tool="The answer pyramid applied to the whole course: one recommendation on top, the diagnosis behind it, a plan on a few axes with "
                  "numbers and stated assumptions, and targets, risks and milestones that let the board check it.",
             first="[Company] should [how it competes and where it grows] to reach [sales and margin target] by [year], from [today's figure], "
                   "with [investment] and judged on [two or three KPIs].",
             grid=dict(head=["Block", "What to write", "From the case (with a figure)"],
                       rows=[["1. Recommendation", "[one sentence: how it competes, where it grows, by when]",
                              "[the figure that makes it urgent: a loss, a gap to plan]"],
                             ["2. Diagnosis", "[industry verdict, position, core problem], one line from earlier answers",
                              "[two figures: share, margin, plan attainment]"],
                             ["3. Plan on three or four axes",
                              "[offer], [channels and digital], [operations or suppliers], [organisation: the S to change]",
                              "[one dated action per axis, each tied to a course tool]"],
                             ["4. The numbers", "[sales, investment and margin in the final year]", "[base × growth = target, every assumption stated]"],
                             ["5. KPIs", "[one indicator per scorecard perspective]", "[today from the exhibits → target, date]"],
                             ["6. Risks and milestones", "[two or three risks]", "[if the indicator misses the target by the date, stop or review]"]]),
             close="Conclusion: [company] reaches [target] by [year] if [the key condition holds]; the board reviews it every [quarter] and [stops "
                   "openings / changes course] if [trigger].",
             ex="Veritas should differentiate on verified impact and expertise, not on the organic label, and grow selectively in Spain (three "
                "openings a year) to go from €106m of sales in 2020 and a loss in 2021 to about €141m and a 3% operating margin in 2029.",
             trap="Repeating earlier answers instead of choosing; numbers without stated assumptions; KPIs with no current value, target or date; "
                  "no risks or milestones; and spending the 20% part on the plan when it asks something else (Veritas asked for three lessons "
                  "from a guest speaker, each tied to a case fact)."),
         es=dict(
             name="Pregunta integradora: el plan estratégico",
             ask=["¿Cuál es tu recomendación estratégica final a [consejero delegado] para el futuro de [empresa]? Haz una propuesta cualitativa "
                  "y cuantitativa del plan estratégico para [periodo] (80%).",
                  "Eres [consejero delegado]. Redacta en una página la propuesta que llevarás al consejo: estrategia, tres decisiones inmediatas, "
                  "un objetivo de ingresos y los indicadores con los que el consejo te evaluará cada trimestre.",
                  "Identifica los principales riesgos de tu plan y los indicadores con los que lo seguirías (20%)."],
             tool="La pirámide de la respuesta aplicada a toda la asignatura: una recomendación arriba, el diagnóstico que la sostiene, un plan en "
                  "pocos ejes con cifras y supuestos explícitos, y metas, riesgos e hitos que permitan al consejo comprobarlo.",
             first="[Empresa] debe [cómo compite y dónde crece] para llegar a [ventas y margen objetivo] en [año], desde [cifra de hoy], con "
                   "[inversión] y medida por [dos o tres KPI].",
             grid=dict(head=["Bloque", "Qué escribir", "Del caso (con cifra)"],
                       rows=[["1. Recomendación", "[una frase: cómo compite, dónde crece, para cuándo]",
                              "[la cifra que lo hace urgente: una pérdida, una brecha con el plan]"],
                             ["2. Diagnóstico", "[veredicto del sector, posición, problema central], una línea de las respuestas anteriores",
                              "[dos cifras: cuota, margen, cumplimiento del plan]"],
                             ["3. Plan en tres o cuatro ejes",
                              "[oferta], [canales y digital], [operaciones o proveedores], [organización: la S que cambiar]",
                              "[una acción con fecha por eje, cada una ligada a una herramienta]"],
                             ["4. Las cifras", "[ventas, inversión y margen del último año]", "[base × crecimiento = objetivo, con cada supuesto explícito]"],
                             ["5. KPI", "[un indicador por perspectiva del cuadro de mando]", "[hoy según los anexos → meta, fecha]"],
                             ["6. Riesgos e hitos", "[dos o tres riesgos]", "[si el indicador no llega a la meta en la fecha, parar o revisar]"]]),
             close="Conclusión: [empresa] llega a [objetivo] en [año] si [se cumple la condición clave]; el consejo lo revisa cada [trimestre] y "
                   "[frena las aperturas / cambia el rumbo] si [detonante].",
             ex="Veritas debe diferenciarse por el impacto verificado y el conocimiento, no por la etiqueta ecológica, y crecer de forma selectiva "
                "en España (tres aperturas al año) para pasar de 106 M€ de ventas en 2020 y una pérdida en 2021 a unos 141 M€ y un margen "
                "operativo del 3% en 2029.",
             trap="Repetir las respuestas anteriores en lugar de elegir; cifras sin supuestos explícitos; KPI sin valor actual, meta ni fecha; sin "
                  "riesgos ni hitos; y gastar el 20% en el plan cuando pide otra cosa (Veritas pedía tres lecciones de un ponente invitado, cada "
                  "una ligada a un hecho del caso).")),

    dict(id="theory-define", group="integ",
         en=dict(
             name="Theory questions: define and give an example from the case",
             ask=["Define the concept of [concept] and explain, with an example from the case, how [it works / it can go wrong].",
                  "Explain what the [model] is and analyse whether [company]'s situation fits it.",
                  "Explain the purpose of the [matrix], what its axes measure and each of its quadrants."],
             tool="Definition plus example: what the concept is and what it is for, its parts as the course names them, and one case fact that "
                  "shows it, so the marker sees that you know it and can use it.",
             first="[Concept] is [what kind of thing: a tool, a process or a strategy] that [what it does] so that [purpose]; in [company] it "
                   "shows in [case fact with a figure].",
             steps=["Definition in one sentence: [concept] is [what kind of thing] that [what it does] so that [purpose].",
                    "Its parts, named as in the course: [axes, phases, types or elements], one line each.",
                    "Example from the case: [case fact with a figure] shows [concept] because [the link].",
                    "So what: [what it means for the company, or what it should change].",
                    "Size it by its weight: about [weight in % × 4] words, so a 20% sub-part is about 80 words."],
             close="So, for [company], [concept] means [implication], and it should [action].",
             ex="Planning and control systems are the formal processes that turn the strategy into targets for each responsibility centre, "
                "measure results against them and correct; at Termoibérica, with 80% of the bonus on units, Mexico sold at 30% discounts (margin "
                "−8.5%).",
             trap="A definition with no example, or a textbook example instead of one from the case; listing the parts without saying what the "
                  "concept is for; writing a 2-point answer for a 0.5-point question."),
         es=dict(
             name="Preguntas de teoría: definir y poner un ejemplo del caso",
             ask=["Define el concepto de [concepto] y explica, con un ejemplo del caso, cómo [funciona / puede fallar].",
                  "Explica qué es el [modelo] y analiza si la situación de [empresa] encaja en él.",
                  "Explica el propósito de la [matriz], qué miden sus ejes y cada uno de sus cuadrantes."],
             tool="Definición más ejemplo: qué es el concepto y para qué sirve, sus partes tal como las nombra la asignatura y un hecho del caso "
                  "que lo muestra, para que el corrector vea que lo conoces y sabes usarlo.",
             first="[Concepto] es [qué tipo de cosa: una herramienta, un proceso o una estrategia] que [qué hace] para [propósito]; en [empresa] "
                   "se ve en [hecho del caso con cifra].",
             steps=["Definición en una frase: [concepto] es [qué tipo de cosa] que [qué hace] para [propósito].",
                    "Sus partes, con los nombres de la asignatura: [ejes, fases, tipos o elementos], una línea cada una.",
                    "Ejemplo del caso: [hecho del caso con cifra] muestra [concepto] porque [el vínculo].",
                    "Por tanto: [lo que significa para la empresa o lo que debería cambiar].",
                    "Ajusta la extensión al peso: unas [peso en % × 4] palabras, así que un apartado del 20% son unas 80."],
             close="Por tanto, para [empresa], [concepto] significa [implicación], y debe [acción].",
             ex="Los sistemas de planificación y control son los procesos formales que traducen la estrategia en metas para cada centro de "
                "responsabilidad, miden los resultados frente a ellas y corrigen; en Termoibérica, con el 80% del bonus por unidades, México vendió "
                "con descuentos del 30% (margen −8,5%).",
             trap="Una definición sin ejemplo, o un ejemplo de manual en lugar de uno del caso; enumerar las partes sin decir para qué sirve el "
                  "concepto; escribir una respuesta de 2 puntos para una pregunta de 0,5.")),

    dict(id="options-decide", group="integ", step="u1-process",
         en=dict(
             name="Choosing between options and recommending",
             ask=["One director proposes closing [units A and B] and keeping only [C]; another wants to reconsider the whole project. Assess the "
                  "options and recommend one.",
                  "Identify arguments for and against [option] for [company] in the future, and make a recommendation.",
                  "Which of the [three] alternatives should [company] choose? Support it with the case's figures."],
             tool="A decision matrix: the options in columns and the same weighted criteria in rows (fit with the strategy, the numbers, fit with "
                  "the organisation, mission and stakeholders, risk), so that the recommendation comes out of a comparison, not an opinion.",
             first="[Company] should choose [option], because it [wins on criterion] and on [criterion], at the cost of [what it gives up]; [the "
                   "other options] fail on [criterion].",
             grid=dict(head=["Criterion (weight)", "Option A: [name]", "Option B: [name]", "Option C: [name]"],
                       rows=[["Strategic fit: uses a strength, answers a threat ([weight])", "[score 1 to 5: one fact]", "[score: one fact]",
                              "[score: one fact]"],
                             ["Numbers: NPV, margin or break-even ([weight])", "[figure]", "[figure]", "[figure]"],
                             ["Organisational fit: can the 7S deliver it? ([weight])", "[score: one fact]", "[score: one fact]", "[score: one fact]"],
                             ["Mission and stakeholders ([weight])", "[score: who wins, who loses]", "[score]", "[score]"],
                             ["Risk and reversibility ([weight])", "[score: what can go wrong, can it be undone]", "[score]", "[score]"],
                             ["Weighted score", "[Σ weight × score]", "[Σ weight × score]", "[Σ weight × score]"]]),
             close="Recommendation: [option], starting with [first action] by [date]; fall back to [other option] if [indicator] misses [target] "
                   "by [date].",
             ex="Termoibérica should neither close Mexico and Morocco nor restart the whole project, but keep Mexico and Chile under a "
                "transnational strategy and restructure Morocco: closing saves about €1.6m a year of losses (1.05 + 0.53) but writes off the €11m "
                "acquisition and the growth target, while most losses come from execution it can fix (an 80% volume bonus, 12-week lead times).",
             trap="Recommending without comparing, or comparing without recommending; different criteria for each option; ignoring a mixed or "
                  "staged option, often the best one (Veritas: deeper quasi-integration with suppliers, not farms of its own); no trigger to "
                  "change course."),
         es=dict(
             name="Elegir entre opciones y recomendar",
             ask=["Un consejero propone cerrar [unidades A y B] y quedarse solo con [C]; otro quiere replantear todo el proyecto. Valora las "
                  "opciones y recomienda una.",
                  "Identifica argumentos a favor y en contra de [opción] para [empresa] en el futuro y haz una recomendación.",
                  "¿Cuál de las [tres] alternativas debería elegir [empresa]? Apóyalo en las cifras del caso."],
             tool="Una matriz de decisión: las opciones en columnas y los mismos criterios ponderados en filas (encaje con la estrategia, las "
                  "cifras, encaje con la organización, misión y grupos de interés, riesgo), para que la recomendación salga de una comparación y "
                  "no de una opinión.",
             first="[Empresa] debe elegir [opción], porque [gana en un criterio] y en [otro criterio], a costa de [lo que deja]; [las otras "
                   "opciones] fallan en [criterio].",
             grid=dict(head=["Criterio (peso)", "Opción A: [nombre]", "Opción B: [nombre]", "Opción C: [nombre]"],
                       rows=[["Ajuste estratégico: usa una fortaleza, responde a una amenaza ([peso])", "[nota de 1 a 5: un hecho]",
                              "[nota: un hecho]", "[nota: un hecho]"],
                             ["Cifras: VAN, margen o punto muerto ([peso])", "[cifra]", "[cifra]", "[cifra]"],
                             ["Ajuste organizativo: ¿pueden llevarla a cabo las 7S? ([peso])", "[nota: un hecho]", "[nota: un hecho]",
                              "[nota: un hecho]"],
                             ["Misión y grupos de interés ([peso])", "[nota: quién gana, quién pierde]", "[nota]", "[nota]"],
                             ["Riesgo y reversibilidad ([peso])", "[nota: qué puede salir mal, ¿se puede deshacer?]", "[nota]", "[nota]"],
                             ["Puntuación ponderada", "[Σ peso × nota]", "[Σ peso × nota]", "[Σ peso × nota]"]]),
             close="Recomendación: [opción], empezando por [primera acción] antes de [fecha]; pasar a [otra opción] si [indicador] no llega a "
                   "[meta] en [fecha].",
             ex="Termoibérica no debe cerrar México y Marruecos ni replantear todo el proyecto, sino mantener México y Chile con una estrategia "
                "transnacional y reestructurar Marruecos: cerrar ahorra unos 1,6 M€ al año de pérdidas (1,05 + 0,53), pero da por perdida la "
                "adquisición de 11 M€ y el objetivo de crecimiento, mientras que la mayor parte de las pérdidas viene de una ejecución que puede "
                "corregir (un bonus del 80% por volumen, plazos de 12 semanas).",
             trap="Recomendar sin comparar o comparar sin recomendar; criterios distintos para cada opción; olvidar una opción mixta o por etapas, "
                  "a menudo la mejor (Veritas: más cuasi integración con proveedores, no fincas propias); ningún detonante para cambiar de rumbo.")),
]
