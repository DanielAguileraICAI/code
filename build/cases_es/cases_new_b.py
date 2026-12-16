"""Casos nuevos tipo examen qz-n06 a qz-n11 (kind="new"), escritos al estilo del caso de clase Termoibérica.

Todas las empresas, personas y cifras son ficticias. Cada número de una respuesta modelo se deriva de los anexos del caso.
"""
from working import WORK, STEP


SOURCE = "Caso nuevo escrito para esta página al estilo del caso de clase Termoibérica. Empresa y datos ficticios."


# ------------------------------------------------------------------ helpers
def sec(n, title, text):
    """Una sección numerada del relato del caso."""
    return "<p><b>%d. %s.</b> %s</p>" % (n, title, text)


def tbl(head, rows, num=None):
    """Tabla HTML con el estilo del sitio. `num` = índices de las columnas numéricas alineadas a la derecha (por defecto: todas menos la primera)."""
    if num is None:
        num = set(range(1, len(head)))
    th = "".join('<th class="num">%s</th>' % h if i in num else "<th>%s</th>" % h for i, h in enumerate(head))
    body = "".join("<tr>%s</tr>" % "".join('<td class="num">%s</td>' % c if i in num else "<td>%s</td>" % c
                                           for i, c in enumerate(r)) for r in rows)
    return '<div class="tbl"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, body)


def voices(rows):
    """Anexo de citas: quién dijo qué."""
    return tbl(["Quién", "Qué dijo"], [(w, "«%s»" % q) for w, q in rows], num=set())


def ans(structure, items, reco=None, analysis="Análisis", work=None):
    """Respuesta modelo con la forma del SPEC: Estructura / (Cálculos paso a paso) / Análisis / Recomendación.
    `work` = WORK(STEP(...), ...) de working.py, para cada número que calcula la respuesta."""
    s = "<h4>Estructura</h4><p>%s</p>" % structure
    if work:
        s += "<h4>Cálculos paso a paso</h4>" + work
    if items:
        s += "<h4>%s</h4><ul>%s</ul>" % (analysis, "".join("<li>%s</li>" % i for i in items))
    if reco:
        s += '<h4>Recomendación</h4><p class="reco">%s</p>' % reco
    return s


# ======================================================================
# qz-n06  Banco Valdemora: la transformación digital de un banco regional
# ======================================================================
N06 = dict(
    id="qz-n06",
    kind="new",
    order=6,
    title="Banco Valdemora: un banco regional se hace digital",
    toc="Banco Valdemora",
    top=[8, 10],
    meta="Estrategia digital e implantación, 10 puntos, unas 3 horas",
    card=dict(sector="Banca", type="Estrategia digital e implantación",
              brief="Un banco regional de clientes mayores lanzó una app, cerró oficinas y creó una plataforma agraria: la app funciona, pero la plataforma no despega.",
              ask="¿Ampliar la plataforma, llevar su crédito agrario a las apps de terceros o volver a sus propios clientes?"),
    source=SOURCE,
    context=[
        sec(1, "Una caja de ahorros que se convirtió en banco regional",
            "Banco Valdemora nació en 1904 como caja de ahorros provincial en Castilla y León y se convirtió en banco comercial en 2013, "
            "cuando una fundación vinculada a la antigua caja conservó el 62% de las acciones y colocó el resto entre inversores locales. "
            "A finales de 2023 tenía 21.000 M€ de activos, 1,1 millones de clientes activos, 310 oficinas y 2.450 empleados. Su fortaleza es "
            "la cercanía: en 180 pueblos es el único banco con oficina, y financia una de cada tres explotaciones agrarias de la región. La "
            "agricultura y las pymes agroalimentarias suponen el 34% de su cartera de préstamos. Su debilidad es la edad. El cliente medio "
            "tiene 58 años, solo el 19% de las nuevas cuentas corrientes las abrieron menores de 35 años, y su ratio de eficiencia del 61% "
            "contrastaba con el 45–50% de los grandes bancos nacionales. Además, el 38% de los nuevos préstamos agrarios llegó a través de "
            "cooperativas y concesionarios de maquinaria que enviaban a sus socios al banco: Valdemora conocía a esos agricultores por un "
            "expediente de préstamo, no por una relación."),
        sec(2, "El plan «Valdemora 2027»",
            "En noviembre de 2023 el consejo aprobó el plan de la nueva consejera delegada, Lucía Arroyo, que había dirigido la unidad digital "
            "de un banco nacional. Tenía tres pilares y un presupuesto de TI y digital de 95 M€ para 2024–2026. Primero, una nueva app móvil "
            "con alta de clientes totalmente digital y una única plataforma de datos de clientes. Segundo, una red más ligera: cerrar 90 "
            "oficinas (de 310 a 220), convertir 40 de las restantes en «centros agro» con gestores especializados y añadir asesoramiento por "
            "vídeo. Tercero, y más ambicioso, <i>Campo Abierto</i>: una plataforma digital desde la que los agricultores gestionarían su "
            "explotación. Terceros (distribuidores de insumos, concesionarios de maquinaria, una aseguradora agraria, una start-up "
            "agrotecnológica que vendía datos meteorológicos y de suelo, agrónomos independientes) venderían a través de ella, mientras el "
            "banco aportaba pagos, financiación del circulante y ayuda con la solicitud de las ayudas de la PAC. Valdemora cobraría una "
            "comisión del 4% sobre las ventas de los socios y 15 € al mes a las explotaciones que contrataran el servicio de datos prémium. "
            "Las metas para 2026 eran 18.000 explotaciones, 60 socios y 9 M€ de ingresos de la plataforma. El lema de la presentación al "
            "consejo era «el lugar donde se gestiona la explotación»."),
        sec(3, "Dos años después",
            "A finales de 2026 los resultados eran desiguales (Anexo 1). La app funcionaba: el 58% de los clientes tenía actividad digital y "
            "su valoración había mejorado. Campo Abierto no había despegado. Los agricultores se registraban para presentar la solicitud de "
            "la PAC, que Valdemora ofrecía gratis, y el 70% no usaba nada más. Los grandes distribuidores de insumos se negaron a entrar: la "
            "plataforma mostraría sus precios junto a los de sus competidores y el banco sería dueño de los datos de sus clientes. En 2025 "
            "las dos mayores cooperativas de la región lanzaron su propia app para socios, con un banco rival dentro. La plataforma también "
            "dejó al descubierto la tecnología del banco: el sistema central databa de 1998, el equipo digital tardó nueve "
            "meses en obtener acceso a los datos de clientes y se retrasaron tres lanzamientos. El gasto en TI y digital llegó a 118 M€."),
        sec(4, "Dos bancos bajo un mismo techo",
            "El equipo digital, 140 personas dirigidas por el director digital (CDO), Martín Ochoa, fichado de un neobanco, depende de la "
            "consejera delegada; muchos trabajan desde Madrid. La red de oficinas, con 1.900 personas, depende del director de banca "
            "minorista, Ramón Gil, que lleva 31 años en Valdemora. Campo Abierto es un proyecto dentro del equipo digital, mientras que los "
            "especialistas agrarios del banco están en las oficinas. Los directores de oficina se miden y cobran por los préstamos, seguros "
            "y fondos vendidos en su oficina; un producto que un cliente de la oficina compra en la app se atribuye a «digital». La edad media "
            "de la plantilla de oficinas es de 52 años, el 35% ha recibido formación digital (el plan decía el 80%) y el equipo digital, que "
            "cobra en torno a un 40% más que un director de oficina, pierde cada año al 22% de su gente. La cultura del banco es prudente y "
            "personal («el director de la oficina conoce al abuelo del cliente»); el equipo digital habla de sprints y de productos mínimos "
            "viables (MVP). Los cierres de oficinas se anunciaron desde la sede central sin negociar el calendario: el sindicato mayoritario "
            "convocó dos huelgas en 2025, los alcaldes de 30 pueblos protestaron y el gobierno autonómico amenazó con llevarse sus cuentas. "
            "El banco respondió con oficinas móviles que visitan 60 pueblos a la semana."),
        sec(5, "La decisión",
            "El consejo se reúne el 15 de enero de 2027. La fundación, dueña del 62%, quiere dividendos estables y ningún conflicto más con "
            "los alcaldes; los consejeros independientes quieren una elección clara. El equipo de estrategia ha preparado tres opciones para "
            "2027–2029 (Anexo 2): (A) hacer crecer Campo Abierto abriéndolo a muchos más socios y comprando la start-up agrotecnológica; "
            "(B) convertir el crédito agrario de Valdemora y su anticipo de las ayudas de la PAC en productos conectables que "
            "cooperativas y concesionarios puedan ofrecer dentro de sus propias apps mediante API; (C) cerrar el marketplace, mantener el "
            "módulo de la PAC dentro de la app del banco e invertir en integrar oficinas, centros agro y app en torno a los clientes propios "
            "de Valdemora. Lucía Arroyo sabe que, proponga lo que proponga, el consejo también preguntará por qué los dos primeros años "
            "salieron como salieron."),
    ],
    exhibits=[
        dict(title="Anexo 1. «Valdemora 2027»: punto de partida, plan y cifras reales",
             html=tbl(["Indicador", "2023", "Plan 2026", "Real 2026"], [
                 ("Clientes activos (miles)", "1.100", "1.150", "1.060"),
                 ("Clientes con actividad digital (% de los activos)", "41%", "65%", "58%"),
                 ("Cuentas nuevas abiertas por menores de 35 años (%)", "19%", "35%", "27%"),
                 ("Productos vendidos por canales digitales (% de las ventas)", "12%", "40%", "31%"),
                 ("Índice de recomendación neta de la app (NPS)", "+4", "+30", "+22"),
                 ("Oficinas", "310", "220", "236"),
                 ("Empleados", "2.450", "2.150", "2.290"),
                 ("Ratio de eficiencia", "61%", "52%", "57%"),
                 ("Ingresos netos por comisiones (M€)", "118", "140", "126"),
                 ("Campo Abierto: explotaciones registradas", "–", "18.000", "6.300"),
                 ("Campo Abierto: socios que venden en la plataforma", "–", "60", "14"),
                 ("Campo Abierto: explotaciones que compraron a un socio en el año", "–", "50%", "12%"),
                 ("Campo Abierto: ingresos (M€)", "–", "9,0", "1,8"),
                 ("Gasto en TI y digital, acumulado 2024–2026 (M€)", "–", "95", "118"),
                 ("Plantilla con formación digital (%)", "8%", "80%", "35%"),
                 ("Rotación del equipo digital (% anual)", "–", "10%", "22%"),
             ])),
        dict(title="Anexo 2. Opciones para 2027–2029 (estimaciones del equipo de estrategia)",
             html=tbl(["", "A. Hacer crecer Campo Abierto", "B. Productos conectables (API)", "C. Integrar oficinas y app"], [
                 ("Inversión 2027–2029 (M€)", "38", "12", "15"),
                 ("Contribución anual a velocidad de crucero, desde 2030 (M€)", "9,0", "4,0", "5,0"),
                 ("Condición para llegar a la velocidad de crucero", "25.000 explotaciones y 120 socios",
                  "9 cooperativas y 3 plataformas de concesionarios conectadas", "45% de los productos vendidos por canales digitales"),
                 ("Probabilidad de cumplir la condición (estimación del equipo)", "35%", "60%", "75%"),
                 ("Quién es dueño de la relación con el agricultor", "Valdemora", "La cooperativa o el concesionario", "Valdemora"),
                 ("Riesgo principal", "Los socios no entran; sobreviven una o dos plataformas por ámbito",
                  "Margen escaso por préstamo; los socios pueden conectar otro banco",
                  "Poco crecimiento entre los agricultores que no son clientes"),
             ], num=set())),
        dict(title="Anexo 3. Voces de la organización (entrevistas de la consejera delegada, noviembre de 2026)",
             html=voices([
                 ("Director de oficina, pueblo de Zamora", "Si un cliente mío firma un préstamo en la app, la venta se va a Madrid. ¿Por qué iba a decirle que se la descargue?"),
                 ("Director digital", "Construimos la plataforma en catorce meses. El banco tardó nueve de ellos en darnos acceso a los datos de clientes."),
                 ("Responsable de agronegocio", "Los agricultores vienen por el formulario de la PAC, no por un marketplace. Lo que quieren de nosotros es crédito cuando la ayuda se retrasa."),
                 ("Director comercial, gran distribuidor de insumos", "¿Por qué iba a poner mis precios en la web de un banco junto a los de mis competidores y regalarle los datos de mis clientes?"),
                 ("Representante sindical", "Cerrar la oficina de un pueblo de 400 habitantes es cerrar el pueblo. Nadie nos preguntó cómo hacerlo."),
                 ("Presidente de una cooperativa de 3.000 agricultores", "Nuestros socios ya usan nuestra app. Si Valdemora nos diera un botón para ofrecer su crédito dentro, hablaríamos mañana mismo."),
                 ("Consejero independiente", "Cada trimestre me enseñan el NPS de la app. No sé si estamos construyendo un negocio."),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Modelos de negocio digitales del MIT CISR",
             stem="Explica el marco de modelos de negocio digitales del MIT CISR (sus dos ejes y sus cuatro modelos). Sitúa en el marco a "
                  "Banco Valdemora en 2023, el plan «Valdemora 2027» y cada una de las tres opciones del Anexo 2, con evidencias del caso. "
                  "¿Por qué el movimiento que intentó el plan es el más difícil?",
             answer=ans(
                 "Dibuja los dos ejes, nombra los cuatro modelos y sitúa cinco puntos en la matriz (Valdemora 2023, el plan, A, B, C). "
                 "Termina con por qué el salto en diagonal es el más difícil y qué implica.",
                 ["<b>El marco.</b> La matriz de modelos de negocio digitales del MIT CISR cruza el <i>conocimiento del cliente final</i> "
                  "(parcial o completo) con el <i>diseño del negocio</i> (una cadena de valor que controla la empresa o un ecosistema de "
                  "socios). Salen cuatro modelos: proveedor (cadena de valor, conocimiento parcial), omnicanal (cadena de valor, conocimiento "
                  "completo), productor modular (producto plug-and-play dentro de los ecosistemas de otras empresas, conocimiento parcial) e "
                  "impulsor del ecosistema (organiza a los socios y es dueño del cliente). En la investigación, los impulsores del ecosistema "
                  "obtienen los mejores resultados en crecimiento y margen, y los proveedores, los peores.",
                  "<b>Valdemora en 2023: entre proveedor y omnicanal.</b> Vende sus propios productos a través de sus propias oficinas "
                  "(cadena de valor) y es dueño de la relación en los pueblos, pero su conocimiento es parcial: solo el 41% de los clientes "
                  "tenía actividad digital, los datos estaban en un sistema central de 1998 y el 38% de los nuevos préstamos agrarios llegaba "
                  "a través de cooperativas y concesionarios, donde Valdemora es en la práctica un proveedor dentro de la cadena de otro.",
                  "<b>El plan: impulsor del ecosistema de un solo salto.</b> Campo Abierto pedía a terceros que vendieran a través de "
                  "Valdemora (comisión del 4%) y quería ser «el lugar donde se gestiona la explotación», el destino de todo un ámbito.",
                  "<b>Las opciones.</b> A = impulsor del ecosistema (más socios, comprar la start-up agrotecnológica). B = productor modular: "
                  "crédito y anticipos de la PAC conectados a las apps de cooperativas y concesionarios mediante API; la cooperativa se queda "
                  "con el cliente. C = omnicanal: una única cadena de valor integrada (oficinas, centros agro, app) en torno a los clientes "
                  "propios de Valdemora.",
                  "<b>Por qué el salto es el más difícil.</b> Un impulsor del ecosistema necesita lo que necesitan los otros modelos (buenos "
                  "productos, una experiencia que los clientes eligen, una plataforma sólida con datos) más unas reglas que hagan que los "
                  "socios quieran entrar. A Valdemora le faltaban la plataforma (nueve meses para llegar a los datos de clientes), los socios "
                  "(14 de 60) y la marca de destino (las cooperativas lanzaron su propia app), y solo sobreviven uno o dos impulsores por "
                  "ámbito."],
                 "Valdemora debería convertirse primero en un verdadero banco omnicanal para sus propios clientes (C) y actuar como productor "
                 "modular allí donde ya están los agricultores, dentro de las apps de las cooperativas (B). Impulsor del ecosistema es una "
                 "opción posterior, no un punto de partida.")),
        dict(pts=1.5, topic="Plataformas y ecosistemas",
             stem="Con la lógica de las plataformas y los ecosistemas, explica por qué Campo Abierto no ha despegado. Cuantifica la brecha con "
                  "el Anexo 1 (al menos tres ratios) y di qué condiciones de un impulsor del ecosistema le faltan a Valdemora.",
             answer=ans(
                 "Primero los números (real frente a plan), después el mecanismo (dos lados que se necesitan) y luego las condiciones que "
                 "faltan. Cierra con lo que hay que conservar.",
                 work=WORK(
                     STEP("Plataforma frente al plan", "El Anexo 1 da las cifras reales de 2026 y el plan de explotaciones registradas, socios "
                          "e ingresos; la parte del plan alcanzada mide el tamaño de la brecha.",
                          f="parte del plan = real ÷ plan",
                          calc=["explotaciones  = 6.300 / 18.000 = 35%",
                                "socios          = 14 / 60 = 23%",
                                "ingresos        = 1,8 / 9,0 = 20%"],
                          r="Las explotaciones están al 35% del plan, los socios al 23% y los ingresos al 20%."),
                     STEP("Explotaciones que compraron a un socio", "El plan suponía que la mitad de las explotaciones registradas compraría; "
                          "solo lo hizo el 12%.",
                          f="explotaciones compradoras = parte que compró × explotaciones registradas",
                          calc=["real            = 12% × 6.300 = 756 explotaciones",
                                "plan            = 50% × 18.000 = 9.000 explotaciones",
                                "parte del plan  = 756 / 9.000 = 8%"],
                          r="Solo existe el 8% de las explotaciones compradoras previstas."),
                     STEP("Ingresos por explotación registrada", "Los ingresos divididos entre las explotaciones registradas muestran lo poco "
                          "que aporta cada una.",
                          f="ingresos por explotación = ingresos de la plataforma ÷ explotaciones registradas",
                          calc=["real  = 1.800.000 / 6.300 = 286 €",
                                "plan  = 9.000.000 / 18.000 = 500 €"],
                          r="Cada explotación registrada aporta 286 € frente a los 500 € previstos."),
                     STEP("Sobrecoste de la plataforma", "La plataforma costó 118 M€ frente a un presupuesto de 95 M€ (Anexo 1).",
                          f="sobrecoste = coste real ÷ presupuesto − 1",
                          calc=["118 / 95 − 1 = 24%"],
                          r="La plataforma superó el presupuesto en un 24%."),
                 ),
                 items=["<b>La brecha.</b> La plataforma alcanza solo una fracción del plan en todas las medidas: explotaciones registradas, "
                  "socios, explotaciones que compraron a través de un socio, ingresos totales e ingresos por explotación (pasos 1 a 3).",
                  "<b>Los dos lados nunca se encontraron.</b> Una plataforma vale más para cada lado cuanto más hay en el otro (efectos de "
                  "red). Los agricultores llegaron por un módulo gratuito (el 70% solo usa el formulario de la PAC) y los socios no llegaron "
                  "porque no había compradores; los compradores no compraban porque había pocos socios. La propuesta a los socios era pobre: "
                  "mostrar sus precios junto a los de sus rivales y dar al banco los datos de sus clientes (cita del distribuidor).",
                  "<b>Un ecosistema rival llegó antes.</b> Las dos mayores cooperativas ya son dueñas de la relación con el agricultor y "
                  "lanzaron una app con otro banco. En un ámbito solo sobreviven uno o dos impulsores.",
                  "<b>Condiciones que faltan.</b> (1) Una marca de destino para la explotación, que la cooperativa tiene y el banco no; "
                  "(2) una plataforma digital sólida (un sistema central de 1998, nueve meses para llegar a los datos, 118 M€ gastados frente "
                  "a 95 M€ presupuestados); (3) datos de todas las interacciones (la mayoría de las explotaciones usa un solo módulo); "
                  "(4) gobernanza de los socios: reglas de precios, de datos compartidos y de neutralidad; (5) talento para gestionarla "
                  "(rotación del 22% en el equipo digital)."],
                 reco="Dejar de intentar escalar el marketplace. Conservar lo que los agricultores usan y valoran (el módulo de la PAC y el crédito "
                 "cuando la ayuda se retrasa, como dice el responsable de agronegocio) y ofrecerlo donde ya están los agricultores: dentro de "
                 "las apps de las cooperativas.")),
        dict(pts=2.0, topic="Las 7S de McKinsey",
             stem="Aplica el modelo de las 7S de McKinsey a la transformación digital de Valdemora. Para cada S, di qué está desalineado con "
                  "la estrategia, con evidencias del caso, e indica qué S es el eslabón más débil y por qué.",
             answer=ans(
                 "Una línea por S con evidencias; separa las S duras (estrategia, estructura, sistemas) de las blandas; después elige el "
                 "eslabón más débil y justifícalo.",
                 ["<b>Estrategia.</b> Poco clara: el plan intentó convertir al banco en impulsor del ecosistema sin dejar el modelo de "
                  "oficinas, con tres pilares y ninguna prioridad. El gasto superó el presupuesto en un 24% (118 frente a 95).",
                  "<b>Estructura.</b> Dos bancos: un equipo digital de 140 personas bajo la consejera delegada y una red de 1.900 bajo el "
                  "director de banca minorista. Campo Abierto vive en el equipo digital; los especialistas agrarios, en las oficinas. Nadie "
                  "es dueño del agricultor como cliente en todos los canales.",
                  "<b>Sistemas.</b> A los directores de oficina se les paga por las ventas de su oficina y las ventas de la app van a "
                  "«digital», así que las oficinas desaconsejan la app (cita del director de oficina). Al consejo no llega ningún indicador "
                  "de socios, uso de datos o ingresos de la plataforma (consejero independiente). El sistema central de 1998 lo frenó todo.",
                  "<b>Valores compartidos.</b> Prudencia y relación personal frente a velocidad y datos. También son un activo: la confianza "
                  "en 180 pueblos es lo que una fintech no tiene.",
                  "<b>Estilo.</b> De arriba abajo: cierres anunciados sin negociar el calendario, dos huelgas, protestas de 30 alcaldes.",
                  "<b>Personal.</b> La plantilla de oficinas tiene 52 años de media; el equipo digital cobra un 40% más y pierde al 22% de su "
                  "gente cada año: dos tribus.",
                  "<b>Habilidades.</b> El 35% de la plantilla formada frente al 80% previsto; ninguna habilidad en gestión de socios ni en "
                  "fijación de precios de una plataforma; el conocimiento agrario está en las oficinas, lejos del equipo de la plataforma.",
                  "<b>Eslabón más débil: los sistemas (incentivos).</b> Ponen activamente a 1.900 personas en contra de la estrategia, "
                  "explican por qué las ventas digitales se quedaron en el 31% frente al 40% y son la S más rápida de cambiar. La estructura "
                  "va muy cerca, en segundo lugar."],
                 "Corregir primero los sistemas (atribuir a la oficina las ventas digitales de sus clientes), después la estructura (un único "
                 "responsable del cliente agricultor) y las habilidades (formación hasta el 80%).")),
        dict(pts=1.0, topic="Gestión del cambio: Lewin y la resistencia",
             stem="¿Qué resistencias al cambio (individuales, de grupo, organizativas) aparecen en el caso? Con el modelo de Lewin "
                  "(descongelación, cambio, recongelación), propón cómo debería gestionar Valdemora la siguiente fase.",
             answer=ans(
                 "Clasifica las resistencias con evidencias y después propón una o dos acciones concretas por fase de Lewin.",
                 ["<b>Individual:</b> miedo por el empleo y hábitos; la plantilla tiene 52 años de media y solo el 35% está formada.",
                  "<b>De grupo:</b> el sindicato (dos huelgas), los directores de oficina, que pierden atribución de ventas y poder, y, fuera "
                  "del banco, los alcaldes y el gobierno autonómico.",
                  "<b>Organizativa:</b> estructuras separadas, incentivos que solo premian las ventas en oficina, un sistema central de 1998, "
                  "una cultura prudente.",
                  "<b>Descongelación:</b> compartir los datos que hacen necesario el cambio: ratio de eficiencia del 57% frente al 45–50% de "
                  "los grandes bancos, solo el 27% de las cuentas nuevas abiertas por menores de 35 años. Pactar el calendario de cierres con "
                  "el sindicato y los alcaldes (participación, no anuncio).",
                  "<b>Cambio:</b> equipos mixtos por zona (especialista agrario + digital); atribuir a las oficinas las ventas en la app de sus "
                  "clientes; formación hasta el 80%; victorias rápidas (crédito aprobado en la app cuando la ayuda se retrasa).",
                  "<b>Recongelación:</b> nuevos incentivos y cuadro de mando integral, promoción de directores de oficina respetados que "
                  "lideren el cambio y mantenimiento de las oficinas móviles como compromiso visible con los pueblos."],
                 "Tácticas del curso: información y comunicación, participación, negociación e incentivos, y apoyo de personas clave "
                 "(directores de oficina respetados y el sindicato).")),
        dict(pts=0.5, topic="Teoría: modelos de negocio digitales",
             stem="Según la investigación del MIT CISR presentada en el curso, ¿qué afirmación es correcta?",
             opts=[("Un productor modular es dueño de la relación con el cliente final y vende a través de sus propios canales.", False),
                   ("El modelo de impulsor del ecosistema muestra los mejores resultados en crecimiento de ingresos y margen, pero es el más "
                    "difícil de construir porque necesita las capacidades de los otros modelos más la gobernanza de los socios.", True),
                   ("Una empresa omnicanal organiza una red de terceros, incluidos competidores, en torno a sus clientes y les cobra rentas.", False),
                   ("Pasar de proveedor a impulsor del ecosistema es sobre todo una inversión en tecnología.", False)],
             why="El productor modular solo ve parte de los datos del cliente y se conecta a los ecosistemas de otras empresas; organizar a "
                 "terceros y cobrarles rentas describe al impulsor del ecosistema, no al modelo omnicanal; y el curso insiste en que la "
                 "transformación digital tiene que ver más con las personas y el cambio que con la tecnología, como muestran los 118 M€ de "
                 "Valdemora con malos resultados."),
        dict(pts=1.5, topic="Cuadro de mando integral",
             stem="Diseña un cuadro de mando integral para la transformación de Valdemora: para cada perspectiva, un "
                  "objetivo y dos indicadores con una meta para 2028, enlazados en un mapa estratégico. ¿Qué problema del sistema de control "
                  "actual corrige?",
             answer=ans(
                 "Cuatro perspectivas, causa y efecto de abajo arriba (mapa estratégico), metas ancladas en el Anexo 1 y, al final, el "
                 "problema que corrige.",
                 ["<b>Aprendizaje y crecimiento:</b> objetivo, una organización con capacidades digitales. Plantilla con formación digital "
                  "35% → 80%; rotación del equipo digital 22% → 12%.",
                  "<b>Procesos internos:</b> objetivo, vender y atender en todos los canales. Productos vendidos por canales digitales "
                  "31% → 45%; cooperativas y plataformas de concesionarios conectadas mediante API 0 → 12 (9 + 3); crédito agrario aprobado "
                  "en menos de 48 horas.",
                  "<b>Clientes:</b> objetivo, ganar clientes jóvenes y retener a los agricultores. Cuentas nuevas de menores de 35 años "
                  "27% → 33%; clientes con actividad digital 58% → 68%; NPS de la app +22 → +30.",
                  "<b>Financiera:</b> objetivo, eficiencia y crecimiento de las comisiones. Ratio de eficiencia 57% → 53%; ingresos netos "
                  "por comisiones 126 M€ → 138 M€.",
                  "<b>Mapa estratégico:</b> personas formadas y datos → procesos más rápidos e integrados y productos por API → más clientes "
                  "jóvenes y digitales, más agricultores alcanzados a través de las cooperativas → suben las comisiones y baja el ratio de "
                  "eficiencia.",
                  "<b>Qué corrige:</b> hoy las oficinas se juzgan solo por las ventas en oficina y el consejo ve un único número (el NPS de "
                  "la app), así que nadie sabe si se está construyendo un negocio. El CMI combina indicadores adelantados (formación, API) "
                  "con indicadores de resultado (comisiones, eficiencia), y los bonus de las oficinas deben incluir las ventas digitales de "
                  "sus clientes."],
                 "Ligar al menos el 30% de la retribución variable de las oficinas y del equipo digital a indicadores compartidos del CMI, "
                 "para que las dos tribus ganen o pierdan juntas.")),
        dict(pts=2.0, topic="Pregunta integradora",
             stem="Eres Lucía Arroyo. Redacta la propuesta de una página para el consejo del 15 de enero de 2027: qué opción (A, B, C o una "
                  "combinación) con los números del Anexo 2, tres decisiones de implantación para los primeros 100 días, cómo gestionarás la "
                  "red, el sindicato y los alcaldes, y los cinco indicadores con los que el consejo debería juzgarte cada trimestre.",
             answer=ans(
                 "Primero la decisión, después los números que la justifican y luego la implantación (100 días), los grupos de interés y "
                 "los indicadores trimestrales.",
                 work=WORK(
                     STEP("Plazo de recuperación con éxito total", "El Anexo 2 da la inversión de cada opción y su beneficio anual si todo "
                          "sale según el plan.",
                          f="plazo de recuperación = inversión ÷ beneficio anual",
                          calc=["A  = 38 / 9,0 = 4,2 años",
                                "B  = 12 / 4,0 = 3,0 años",
                                "C  = 15 / 5,0 = 3,0 años"],
                          r="Si todo sale bien, A se recupera en 4,2 años y B y C en 3,0."),
                     STEP("Plazo de recuperación esperado", "Cada beneficio se pondera por la probabilidad de que se cumpla la condición de "
                          "la opción; después se recalcula el plazo con el beneficio esperado.",
                          f=["beneficio esperado = beneficio × probabilidad de cumplir la condición",
                             "plazo esperado = inversión ÷ beneficio esperado"],
                          calc=["beneficio A  = 9,0 × 35% = 3,15 M€ al año",
                                "plazo A       = 38 / 3,15 = 12,1 años",
                                "",
                                "beneficio B  = 4,0 × 60% = 2,4 M€ al año",
                                "plazo B       = 12 / 2,4 = 5,0 años",
                                "",
                                "beneficio C  = 5,0 × 75% = 3,75 M€ al año",
                                "plazo C       = 15 / 3,75 = 4,0 años"],
                          r="Una vez contado el riesgo, A necesita 12,1 años, B 5,0 y C 4,0."),
                     STEP("B y C juntas", "Se suman las dos inversiones y los dos beneficios esperados.",
                          calc=["inversión           = 12 + 15 = 27 M€",
                                "beneficio esperado  = 2,4 + 3,75 = 6,15 M€ al año",
                                "plazo               = 27 / 6,15 = 4,4 años",
                                "frente a A          = 4,4 / 12,1 = 36%"],
                          r="B + C se recuperan en 4,4 años, alrededor de un tercio del plazo esperado de A."),
                 ),
                 items=["<b>Decisión: C + B, congelar A.</b> Omnicanal para los clientes propios de Valdemora y productor modular para los "
                  "agricultores que viven en las apps de las cooperativas (el presidente de la cooperativa está dispuesto a hablar). Mantener "
                  "el módulo de la PAC dentro de la app del banco; dejar de captar socios para el marketplace.",
                  "<b>100 días, tres decisiones.</b> (1) Incentivos: la venta digital de un cliente cuenta para su oficina. (2) Estructura: "
                  "un único responsable del negocio agrario, dueño del agricultor en oficinas, centros agro, app y canal API, con equipos "
                  "mixtos. (3) TI: construir la capa de API y de datos sobre el viejo sistema central antes de cualquier funcionalidad nueva.",
                  "<b>Red, sindicato y alcaldes.</b> Negociar con el sindicato los 16 cierres pendientes (236 → 220): calendario, "
                  "prejubilaciones y reciclaje profesional en lugar de despidos; mantener las oficinas móviles en 60 pueblos y firmarlas con "
                  "los alcaldes como compromiso de servicio.",
                  "<b>Cinco indicadores trimestrales.</b> Ratio de eficiencia (57% → 53%); clientes con actividad digital (58% → 68%); "
                  "cuentas nuevas de menores de 35 años (27% → 33%); cooperativas y concesionarios conectados y crédito agrario originado a "
                  "través de ellos; plantilla con formación digital (35% → 80%)."],
                 reco="Proponer C + B por 27 M€, congelar A y pedir al consejo que juzgue el plan por cinco indicadores que cubren eficiencia, "
                 "clientes, el nuevo canal y personas, no solo por el NPS de la app.")),
    ],
)


# ======================================================================
# qz-n07  Ondaval Packaging: un transformador de plástico bajo presión ASG
# ======================================================================
N07 = dict(
    id="qz-n07",
    kind="new",
    order=7,
    title="Ondaval Packaging: el plástico bajo presión ASG",
    toc="Ondaval Packaging",
    top=[8, 3],
    meta="Sostenibilidad y medio ambiente, 10 puntos, unas 3 horas",
    card=dict(sector="Envases de plástico", type="Sostenibilidad y medio ambiente",
              brief="Un fabricante familiar aragonés de envases de plástico afronta impuestos, normas europeas de reciclado y clientes que exigen material reciclado, mientras el plástico reciclado escasea y cuesta más.",
              ask="¿Comprar plástico reciclado, montar una planta de reciclaje o pasar a bandejas de fibra?"),
    source=SOURCE,
    context=[
        sec(1, "Un fabricante familiar de envases",
            "Ondaval Packaging se fundó en 1971 en el valle del Jalón, cerca de Zaragoza, para fabricar cajas de plástico para los "
            "fruticultores de la zona. Cincuenta y cinco años después es una empresa familiar de tercera generación que fabrica envases "
            "rígidos de plástico para alimentación y cuidado personal: bandejas de PET para carne y pescado, tarrinas de polipropileno para "
            "yogures y postres, y botellas de polietileno de alta densidad (HDPE) para champús y detergentes. En 2026 facturó 240 M€, tenía "
            "1.150 empleados y cinco plantas (tres en Aragón y Navarra, una en Portugal y otra en el sur de Francia), y transformó 96.000 "
            "toneladas de plástico. Sus clientes son grandes marcas de alimentación y de cuidado personal y los fabricantes de las marcas "
            "blancas de los supermercados; los cinco primeros suponen el 58% de las ventas. Ondaval compite en coste y servicio: una muestra "
            "en 48 horas, plantas cerca de las fábricas de sus clientes y una tecnología de pared fina que usa en torno a un 12% menos de "
            "material que el competidor medio. Sin embargo, su margen EBITDA cayó del 13,8% en 2023 al 12,6% en 2026. Desde 2021 la "
            "consejera delegada es Elena Barrachina, nieta del fundador."),
        sec(2, "Presión por todos los lados",
            "Primero llegó la regulación. Desde 2023 España grava los envases de plástico no reutilizables con 0,45 € por kg de plástico no "
            "reciclado; Ondaval repercute el impuesto a sus clientes españoles (40.000 de sus 96.000 toneladas), que ahora la presionan para "
            "reducir la factura. El nuevo reglamento europeo de envases exige que todos los envases sean reciclables y fija un contenido "
            "reciclado mínimo para los envases de plástico a partir de 2030, y los clientes quieren que sus proveedores lleguen antes. En "
            "segundo lugar, los clientes: los tres mayores se han comprometido públicamente a un 30% de contenido reciclado en 2028, piden la "
            "huella de carbono de cada producto, y uno de ellos pasó en 2025 el 9% de su volumen de bandejas a un fabricante de bandejas de "
            "cartón. En tercer lugar, los proveedores: el PET reciclado de grado alimentario (rPET) escasea, cuesta unos 400 € por tonelada "
            "más que la resina virgen, y la mayoría de los contratos a largo plazo se los han quedado los fabricantes de botellas. En cuarto "
            "lugar, el dinero: el préstamo sindicado de 80 M€ de Ondaval se renueva en 2027 y los bancos ofrecen un préstamo ligado a la "
            "sostenibilidad cuyo diferencial baja 0,15 puntos porcentuales si, en 2029, el contenido reciclado "
            "llega al 25% y las emisiones de alcance 1+2 bajan a 30.000 toneladas de CO2e. En quinto lugar, la propiedad: la familia negocia "
            "la venta del 30% a un fondo de capital riesgo especializado en industria sostenible, que exige un comité ASG "
            "en el consejo, un análisis de doble materialidad y una retribución de los directivos ligada a objetivos ASG. Por último, "
            "en octubre de 2026 una ONG ambiental publicó fotos de granza de plástico encontrada en un arroyo junto a la planta de "
            "Navarra, y la prensa local siguió la historia durante una semana."),
        sec(3, "Un plan que se quedó corto",
            "En 2022 la familia aprobó «Ondaval Circular 2030», con metas para 2026 y 2030 (Anexo 1). Cuatro años después, la mayoría de los "
            "indicadores van con retraso. El contenido reciclado subió del 9% al 14% frente al 20% previsto, porque Ondaval no logró "
            "asegurarse suficiente rPET. La electricidad renovable llegó al 31% frente al 50%, porque el consejo familiar dudó durante un año "
            "antes de firmar un contrato de compraventa de energía a largo plazo (PPA) a doce años. Los bonus de los directores de planta "
            "siguen dependiendo solo de la producción y de las tasas de merma, y el único responsable de sostenibilidad de la empresa depende "
            "del director de calidad. El plan no tenía meta para las emisiones de alcance 3, que proceden sobre todo de la producción de la "
            "resina virgen que compra Ondaval, ni para la seguridad alimentaria del material reciclado. En 2026, por primera vez, Ondaval "
            "hizo un análisis de materialidad con 140 clientes, empleados, proveedores, bancos, ONG y vecinos (Anexo 2)."),
        sec(4, "Tres opciones",
            "La dirección ha presentado tres opciones al consejo (Anexo 3). La primera es seguir comprando resina reciclada en el mercado y "
            "pagar la prima; los proveedores pueden garantizar como máximo un 22% de contenido reciclado en 2028. La segunda es una planta de "
            "reciclaje en una empresa mixta con un grupo de gestión de residuos que explota plantas de clasificación en "
            "Aragón y Navarra, con un 60% para Ondaval y un 40% para el socio: 42 M€ de inversión y 25.000 toneladas al año de escamas de "
            "rPET de grado alimentario desde 2029, obtenidas de bandejas usadas recogidas en la región, a un coste 300 € por tonelada inferior "
            "al precio de mercado del rPET. La tercera es una línea de bandejas de fibra moldeada para carne: 30 M€ para sustituir 8.000 "
            "toneladas de bandejas de PET; a los clientes les interesa, pero el margen es desconocido."),
        sec(5, "El consejo",
            "El consejo se reúne el 25 de enero de 2027. El director financiero, Javier Lahoz, desconfía de la planta: «nosotros fabricamos "
            "envases, no residuos». El director comercial quiere la línea de fibra antes de que más clientes se pasen al cartón. Dos miembros "
            "de la familia preguntan si todo esto es necesario o si Ondaval podría limitarse a cumplir la ley y repercutir los costes. Elena "
            "Barrachina debe proponer una estrategia de sostenibilidad que resulte creíble para los bancos, el fondo y los clientes."),
    ],
    exhibits=[
        dict(title="Anexo 1. «Ondaval Circular 2030»: indicadores, plan y real",
             html=tbl(["Indicador", "2023", "Plan 2026", "Real 2026", "Meta 2030"], [
                 ("Ingresos (M€)", "221", "250", "240", "–"),
                 ("Margen EBITDA", "13,8%", "14,0%", "12,6%", "–"),
                 ("Plástico transformado (miles de t)", "94", "98", "96", "–"),
                 ("del cual, vendido en España (miles de t)", "39", "41", "40", "–"),
                 ("Contenido reciclado (% de las toneladas)", "9%", "20%", "14%", "35%"),
                 ("Productos diseñados para el reciclaje (% de las referencias)", "71%", "85%", "78%", "100%"),
                 ("Emisiones de alcance 1+2 (miles de t CO2e)", "41", "34", "37", "20"),
                 ("Electricidad renovable (%)", "22%", "50%", "31%", "100%"),
                 ("Emisiones de alcance 3 (miles de t CO2e)", "270", "sin meta", "262", "sin meta"),
                 ("Impuesto al plástico repercutido en España (M€)", "16,0", "–", "15,5", "–"),
                 ("Incidentes de pérdida de granza notificados", "3", "0", "5", "0"),
                 ("Índice de frecuencia de accidentes (por millón de horas trabajadas)", "14,2", "10,0", "12,8", "5,0"),
                 ("Mujeres en puestos directivos", "18%", "25%", "21%", "35%"),
             ])),
        dict(title="Anexo 2. Análisis de materialidad 2026 (puntuaciones medias de 1 a 5)",
             html=tbl(["Tema", "Importancia para los grupos de interés (impacto en las personas y el planeta)", "Impacto en el negocio de Ondaval (financiero)"], [
                 ("A. Contenido reciclado de los envases", "4,7", "4,6"),
                 ("B. Diseño para el reciclaje", "4,5", "4,2"),
                 ("C. Seguridad alimentaria del material reciclado", "4,4", "4,5"),
                 ("D. Emisiones de alcance 3 (producción de resina)", "4,2", "3,6"),
                 ("E. Energía y emisiones de alcance 1+2", "3,6", "3,9"),
                 ("F. Pérdida de granza de plástico (microplásticos)", "3,8", "2,4"),
                 ("G. Salud y seguridad en las plantas", "3,9", "3,2"),
                 ("H. Gobernanza ASG (consejo, retribución de los directivos)", "3,0", "3,4"),
                 ("I. Diversidad en la dirección", "2,8", "2,1"),
                 ("J. Relación con las comunidades vecinas", "2,2", "1,9"),
                 ("K. Uso del agua", "1,8", "1,6"),
             ]) + "<p>Regla de la empresa: un tema es «material» si puntúa 3,5 o más en los dos ejes.</p>"),
        dict(title="Anexo 3. Opciones y datos de referencia",
             html=tbl(["", "1. Comprar resina reciclada", "2. Planta de reciclaje (empresa mixta 60/40)", "3. Bandejas de fibra moldeada"], [
                 ("Inversión (M€)", "0", "42 (parte de Ondaval: 25,2)", "30"),
                 ("Disponible desde", "2027", "2029", "2028"),
                 ("Contenido reciclado alcanzable", "22% en 2028", "40% desde 2029 (25.000 t de la planta más las compras actuales)", "– (sustituye 8.000 t de bandejas de PET)"),
                 ("Coste de la resina reciclada", "400 €/t por encima de la virgen", "300 €/t por debajo del rPET de mercado", "–"),
                 ("Ahorro anual frente a comprar rPET en el mercado", "–", "25.000 t × 300 € = 7,5 M€ para la empresa mixta", "–"),
                 ("Riesgo principal", "suministro y precio del rPET", "tecnología, recogida de bandejas usadas, gobernanza de la empresa mixta", "margen no probado; la fibra no sirve para todos los alimentos"),
             ], num=set()) +
             "<p>Datos de referencia: la resina virgen emite 2,2 t de CO2e por tonelada producida; la reciclada, 0,6 t. Impuesto español al "
             "plástico: 450 € por tonelada de plástico no reciclado. Préstamo ligado a la sostenibilidad: 80 M€, diferencial −0,15 puntos "
             "porcentuales si se cumplen las dos metas de 2029.</p>"),
    ],
    questions=[
        dict(pts=1.5, topic="PESTEL y perfil estratégico",
             stem="Aplica el PESTEL al entorno de Ondaval. Para cada factor, da la evidencia del caso y puntúalo de muy negativo a muy "
                  "positivo (perfil estratégico), y nombra los dos factores que más importan al consejo. ¿Cómo alteran estas tendencias el "
                  "poder de negociación de los proveedores y de los clientes de Ondaval (cinco fuerzas)?",
             answer=ans(
                 "Seis líneas breves (factor, evidencia, puntuación), después el perfil en una frase, los dos factores clave y el vínculo "
                 "con dos de las cinco fuerzas.",
                 ["<b>Político:</b> impulso de la UE contra los residuos plásticos; el reglamento de envases hace obligatoria la reciclabilidad "
                  "y fija un contenido reciclado mínimo desde 2030. Negativo para los rezagados, positivo para quien llegue primero (−/+).",
                  "<b>Económico:</b> impuesto español: 40.000 t × 86% no reciclado × 450 €/t = 15,5 M€ repercutidos en 2026; el rPET cuesta "
                  "400 €/t más que la resina virgen; los bancos ponen precio a lo ASG (−0,15 p. p.) y un fondo aporta capital con condiciones "
                  "ASG (−).",
                  "<b>Sociocultural:</b> los consumidores rechazan el plástico; los tres mayores clientes prometen un 30% de contenido "
                  "reciclado en 2028; un cliente pasó el 9% de sus bandejas al cartón; campaña de una ONG sobre la granza (−−).",
                  "<b>Tecnológico:</b> el reciclaje de bandejas con grado alimentario y la fibra moldeada están madurando; la tecnología de "
                  "pared fina de Ondaval ya ahorra un 12% de material (+/−).",
                  "<b>Ecológico:</b> la huella está sobre todo en el alcance 3 (la resina); los microplásticos son una preocupación creciente (−).",
                  "<b>Legal:</b> ley del impuesto, reglamento de la UE, normas de contacto alimentario para el plástico reciclado, información "
                  "ASG y doble materialidad que pide el fondo (−).",
                  "<b>Perfil estratégico:</b> hoy la mayoría de los factores son negativos. Los dos que más importan son el político-legal (la "
                  "regulación fija las fechas) y el sociocultural (los compromisos de los clientes convierten el contenido reciclado en una "
                  "condición para conservar los contratos).",
                  "<b>Cinco fuerzas.</b> Los proveedores de rPET ganan poder: insumo escaso, contratos en manos de los fabricantes de "
                  "botellas, una prima de 400 €/t; ese es el motivo para integrarse hacia atrás. Los clientes ganan poder: están concentrados "
                  "(los cinco primeros = 58% de las ventas) y pueden pasarse a un sustitutivo (el cartón), así que también sube la amenaza de "
                  "productos sustitutivos."],
                 "El entorno premia al primer fabricante de envases que se asegure resina reciclada y castiga a los que solo cumplen. "
                 "Ondaval debería tratar el contenido reciclado como una variable competitiva, no como un coste de cumplimiento.")),
        dict(pts=2.0, topic="Matriz de materialidad",
             stem="Construye la matriz de materialidad con el Anexo 2: ejes, el umbral de 3,5 y los temas de cada cuadrante. ¿Qué temas son "
                  "materiales? Compara con el plan de 2022: ¿qué temas materiales no tenían meta y qué tema es una trampa si solo se mira el "
                  "eje del negocio? Explica la doble materialidad.",
             answer=ans(
                 "Dibuja la matriz (x = impacto en el negocio, y = importancia para los grupos de interés), sitúa los once temas y después "
                 "compara con el plan y aplica la doble materialidad.",
                 work=WORK(
                     STEP("Peso del alcance 3 en la huella", "El Anexo 1 da el alcance 1+2 (37.000 t de CO2e) y el alcance 3 (262.000 t); la "
                          "parte que representa explica por qué es material aunque el plan lo ignorara.",
                          f=["huella = alcance 1+2 + alcance 3",
                             "peso del alcance 3 = alcance 3 ÷ huella"],
                          calc=["huella            = 37 + 262 = 299 miles de t",
                                "peso del alcance 3 = 262 / 299 = 87,6%"],
                          r="El alcance 3 es el 87,6% de la huella."),
                 ),
                 items=["<b>Materiales (los dos ≥ 3,5):</b> A contenido reciclado (4,7 / 4,6), C seguridad alimentaria del material reciclado "
                  "(4,4 / 4,5), B diseño para el reciclaje (4,5 / 4,2), D alcance 3 (4,2 / 3,6), E energía y alcance 1+2 (3,6 / 3,9).",
                  "<b>Altos solo para los grupos de interés:</b> F pérdida de granza (3,8 / 2,4) y G salud y seguridad (3,9 / 3,2).",
                  "<b>Altos solo para el negocio:</b> ninguno; H gobernanza ASG (3,0 / 3,4) se queda justo por debajo en los dos ejes.",
                  "<b>Bajos:</b> I diversidad (2,8 / 2,1), J comunidades (2,2 / 1,9), K agua (1,8 / 1,6).",
                  "<b>Huecos del plan.</b> Dos temas materiales no tenían meta: el alcance 3 (el 87,6% de la "
                  "huella, paso 1) y la seguridad alimentaria del material reciclado, que es la licencia para poder vender bandejas de rPET para "
                  "alimentos.",
                  "<b>La trampa: la pérdida de granza.</b> Con 2,4 en el eje del negocio queda fuera según la regla de la empresa; sin "
                  "embargo, los incidentes subieron de 3 a 5 frente a una meta de 0, una ONG y la prensa están encima, y estos temas suelen "
                  "acabar en regulación, multas y auditorías de clientes. La salud y la seguridad son un caso parecido: 12,8 accidentes por "
                  "millón de horas frente a una meta de 10,0.",
                  "<b>Doble materialidad.</b> Un tema es material si importa por el impacto de la empresa en las personas y el planeta (de "
                  "dentro afuera) o por el valor financiero de la empresa (de fuera adentro). La regla de «los dos ejes» es demasiado "
                  "estrecha: con la doble materialidad, F y G también son materiales."],
                 reco="Lista de temas materiales para la estrategia y el fondo: A, B, C, D, E más F y G. Fijar metas para los tres que no la "
                 "tienen: alcance 3, seguridad alimentaria del material reciclado y pérdida de granza.")),
        dict(pts=0.5, topic="Teoría: alcances de emisiones",
             stem="El CO2 que emiten las plantas petroquímicas que producen la resina virgen que compra Ondaval es, en la huella de carbono "
                  "de Ondaval:",
             opts=[("Alcance 1, porque la resina es la principal materia prima de Ondaval.", False),
                   ("Alcance 2, porque procede de la energía usada para fabricar la resina.", False),
                   ("Alcance 3, porque se produce en la cadena de valor de Ondaval, fuera de la empresa.", True),
                   ("No se cuenta, porque Ondaval no controla esas plantas.", False)],
             why="El alcance 1 recoge las emisiones directas de fuentes propiedad de la empresa (quemadores de gas, vehículos); el alcance 2, "
                 "las emisiones de la electricidad y el calor que compra; el alcance 3, todas las demás emisiones de su cadena de valor, aguas "
                 "arriba (materiales comprados como la resina, transporte) y aguas abajo (uso y fin de vida del producto). Sí se cuentan: para "
                 "Ondaval son el 87,6% de la huella."),
        dict(pts=1.5, topic="Economía circular y descarbonización",
             stem="Con los Anexos 1 y 3, calcula: (a) el peso del alcance 3 en la huella de Ondaval; (b) cuánto bajaría el alcance 3 si el "
                  "contenido reciclado subiera del 14% al 35%; (c) cuánto impuesto al plástico se ahorrarían los clientes españoles de "
                  "Ondaval y si ese ahorro paga la compra del rPET adicional en el mercado. Después propón un plan de economía circular y "
                  "descarbonización con al menos cuatro palancas.",
             answer=ans(
                 "Tres cálculos y una conclusión a partir de ellos; después, las palancas ordenadas según la jerarquía de residuos (reducir, "
                 "reutilizar, reciclar) y por alcance de emisiones.",
                 work=WORK(
                     STEP("(a) Peso del alcance 3", "El Anexo 1 da el alcance 1+2 (37.000 t de CO2e) y el alcance 3 (262.000 t).",
                          f="peso del alcance 3 = alcance 3 ÷ (alcance 1+2 + alcance 3)",
                          calc=["huella              = 37 + 262 = 299 miles de t",
                                "peso del alcance 3  = 262 / 299 = 87,6%",
                                "Alcance 1+2:          37 / 299 = 12,4%"],
                          r="El alcance 3 es el 87,6% de la huella; el alcance 1+2, el 12,4%."),
                     STEP("(b) Alcance 3 que ahorra un 35% de contenido reciclado", "El Anexo 3 da el volumen (96.000 t) y las emisiones de la "
                          "resina virgen y de la reciclada; cada tonelada que pasa de virgen a reciclada ahorra la diferencia.",
                          f=["toneladas recicladas adicionales = volumen × (cuota nueva − cuota actual)",
                             "ahorro = toneladas recicladas adicionales × (emisiones de virgen − emisiones de reciclada por tonelada)"],
                          calc=["toneladas recicladas adicionales = 96.000 × (35% − 14%) = 20.160 t",
                                "ahorro por tonelada              = 2,2 − 0,6 = 1,6 t de CO2e",
                                "alcance 3 ahorrado               = 20.160 × 1,6 = 32.256 t",
                                "parte del alcance 3              = 32,3 / 262 = 12,3%"],
                          r="Unas 32.000 t menos de alcance 3, el 12,3% de este."),
                     STEP("(c) Impuesto al plástico que se ahorra", "El impuesto al plástico se paga por el plástico no reciclado que reciben "
                          "los clientes españoles (40.000 t a 450 € por tonelada); más contenido reciclado reduce la parte gravada.",
                          f="impuesto = toneladas en España × (1 − cuota reciclada) × impuesto por tonelada",
                          calc=["impuesto con 35%     = 40.000 × 65% × 450 = 11.700.000 €",
                                "impuesto hoy (14%)   = 40.000 × 86% × 450 = 15.480.000 €",
                                "ahorro               = 15,48 − 11,7 = 3,78 M€ al año",
                                "por punto            = 400 × 450 = 180.000 €"],
                          r="Los clientes españoles ahorran unos 3,8 M€ al año, 180.000 € por punto porcentual."),
                     STEP("(c) Coste del rPET adicional", "Comprar en el mercado las toneladas recicladas adicionales cuesta una prima sobre "
                          "la resina virgen; se compara con el impuesto ahorrado.",
                          f="prima = toneladas recicladas adicionales × prima por tonelada",
                          calc=["prima                = 20.160 × 400 = 8.064.000 €",
                                "parte en España      = 40 / 96 = 42%",
                                "parte cubierta       = 3,78 / 8,064 = 47%"],
                          r="El ahorro de impuesto cubre el 47% de la prima de 8,1 M€: por sí solo no la paga."),
                 ),
                 items=["<b>(a) Peso del alcance 3.</b> El alcance 3 es casi nueve décimas de la huella y el alcance 1+2 solo el resto: el "
                  "problema climático es la resina, no las plantas.",
                  "<b>(b) Efecto de un 35% de contenido reciclado.</b> Subir el contenido reciclado al 35% recorta unas 32.000 t de alcance 3, "
                  "casi tanto como todo el alcance 1+2 (37.000 t).",
                  "<b>(c) Ahorro de impuesto.</b> El impuesto baja 3,8 M€ al año para los clientes españoles, pero comprar el rPET adicional "
                  "cuesta 8,1 M€: el impuesto solo se aplica al 42% de las toneladas, las vendidas en España, así que no paga la prima por "
                  "sí solo. El contenido reciclado necesita un rPET más barato o un precio mejor, no solo el impuesto.",
                  "<b>Palancas de economía circular.</b> Reducir: extender la pared fina a todas las líneas (12% menos de material). Diseñar "
                  "para el reciclaje: envases monomaterial, del 78% al 100% de las referencias. Reciclar en circuito cerrado: recoger bandejas "
                  "usadas y convertirlas en escamas de grado alimentario (opción 2). Reutilizar: cajas de transporte retornables para los "
                  "clientes B2B. Sustituir donde encaje: fibra para algunas bandejas de carne.",
                  "<b>Palancas de descarbonización.</b> Alcance 2: firmar el PPA (del 31% al 100% renovable). Alcance 1: electrificar el "
                  "calor y sustituir las extrusoras antiguas. Alcance 3: contenido reciclado, resina baja en carbono de los proveedores, "
                  "logística. Medir cada producto con un análisis del ciclo de vida (ACV, LCA) para que los clientes obtengan la huella de "
                  "producto que piden."],
                 reco="La mayor palanca individual, tanto en circularidad como en carbono, es el contenido reciclado; el PPA es la victoria más "
                 "rápida para la meta de alcance 1+2 del banco.")),
        dict(pts=1.5, topic="Métricas y metas ASG",
             stem="Evalúa el plan de 2022 frente a los resultados de 2026 (Anexo 1): calcula qué parte del avance previsto se logró en al "
                  "menos cuatro indicadores y explica por qué el plan se quedó corto. Después propón un cuadro de indicadores ASG (dos "
                  "indicadores por cada pilar, A, S y G, con metas para 2029) que también satisfaga a los bancos y al fondo de capital riesgo.",
             answer=ans(
                 "Avance logrado = (real − 2023) / (plan − 2023). Después, las causas (responsable, incentivos, gobernanza, suministro) y el "
                 "cuadro de indicadores.",
                 work=WORK(
                     STEP("Parte del avance previsto", "Para cada indicador, el Anexo 1 da el valor de partida de 2023, la meta del plan para "
                          "2026 y el resultado de 2026; la parte es la fracción de la distancia prevista que se recorrió.",
                          f="avance logrado = (resultado − valor de 2023) ÷ (meta − valor de 2023)",
                          calc=["contenido reciclado:    (14 − 9) / (20 − 9) = 45%",
                                "electricidad renovable: (31 − 22) / (50 − 22) = 32%",
                                "alcance 1+2:            (41 − 37) / (41 − 34) = 57%",
                                "diseño para reciclaje:  (78 − 71) / (85 − 71) = 50%",
                                "frecuencia accidentes:  (14,2 − 12,8) / (14,2 − 10,0) = 33%",
                                "mujeres directivas:     (21 − 18) / (25 − 18) = 43%"],
                          r="Seis indicadores lograron entre el 32% y el 57% del avance previsto; los incidentes de granza fueron a peor."),
                     STEP("Intensidad del alcance 3", "Emisiones del alcance 3 por tonelada de producto, base de una meta de alcance 3.",
                          f="intensidad = emisiones del alcance 3 ÷ toneladas vendidas",
                          calc=["intensidad = 262 / 96 = 2,73 t de CO2e por tonelada de producto"],
                          r="Hoy 2,73 t de CO2e por tonelada; la meta es 2,4 o menos."),
                     STEP("Valor de las metas del préstamo", "El descuento de diferencial del préstamo ligado a la sostenibilidad si se cumplen "
                          "las metas.",
                          f="ahorro anual = descuento de diferencial × importe del préstamo",
                          calc=["ahorro = 0,15% × 80.000.000 = 120.000 € al año"],
                          r="Unos 120.000 € al año: poco."),
                 ),
                 items=["<b>Avance.</b> Los incidentes de granza fueron a peor (de 3 a 5, con una meta de 0) y los otros seis indicadores "
                  "lograron solo entre un tercio y algo más de la mitad del avance previsto (paso 1).",
                  "<b>Por qué.</b> Ningún responsable con poder (una sola persona bajo el director de calidad); incentivos solo de producción "
                  "y merma; el consejo familiar retrasó un año el PPA; nunca se aseguró el suministro de rPET; ningún plan de inversión detrás "
                  "de las metas; el alcance 3 y la seguridad alimentaria no tenían ninguna meta.",
                  "<b>Ambiental (A).</b> Contenido reciclado ≥ 30% (el banco pide el 25%; los clientes, el 30%); alcance 1+2 ≤ 30.000 t (la "
                  "meta del banco); intensidad del alcance 3 de 2,73 t de CO2e por tonelada de producto (paso 2) a ≤ 2,4; incidentes de "
                  "granza 0, con un programa de manipulación de granza auditado.",
                  "<b>Social (S).</b> Índice de frecuencia de accidentes ≤ 6 por millón de horas; un 30% de mujeres en puestos directivos.",
                  "<b>Gobernanza (G).</b> Un comité ASG del consejo con presidencia independiente; al menos el 20% de la retribución variable "
                  "de directivos y directores de planta ligado a indicadores ASG; análisis anual de doble materialidad e informe verificado "
                  "externamente.",
                  "<b>Dinero en juego.</b> Cumplir las metas del préstamo ahorra unos 120.000 € al año (paso 3): poco. El valor real es el "
                  "capital del fondo y conservar a los clientes que suponen el 58% de las ventas."],
                 reco="Menos indicadores, cada uno con dueño y con dinero detrás: una meta, un responsable y un peso en el bonus de alguien.")),
        dict(pts=1.5, topic="Opciones: comprar, integrar o sustituir",
             stem="Compara las tres opciones del Anexo 3 con los números (coste del contenido reciclado, ahorros, plazo de recuperación, "
                  "contenido reciclado alcanzado, emisiones) y sus riesgos. ¿Cuál eliges y qué relación tiene la opción 2 con la integración "
                  "vertical?",
             answer=ans(
                 "Un bloque por opción con sus números, después la lógica de la integración vertical y, por último, la elección.",
                 work=WORK(
                     STEP("Opción 1: comprar en el mercado", "Anexo 3: el contenido reciclado pasa del 14% al 22% comprando rPET con una prima "
                          "de 400 € por tonelada; el impuesto al plástico que pagan los clientes españoles (450 € por tonelada sobre 40.000 t) "
                          "baja con él.",
                          f=["toneladas recicladas adicionales = volumen × (cuota nueva − cuota actual)",
                             "coste neto = toneladas adicionales × prima − impuesto ahorrado"],
                          calc=["toneladas recicladas adicionales = 96.000 × 8% = 7.680 t",
                                "coste adicional      = 7.680 × 400 = 3.072.000 € al año",
                                "impuesto ahorrado    = 40.000 × 8% × 450 = 1.440.000 €",
                                "coste neto           = 3,07 − 1,44 = 1,63 M€ al año"],
                          r="Coste neto de unos 1,6 M€ al año, sin inversión, pero se queda en el 22%."),
                     STEP("Opción 2: planta de reciclaje", "Anexo 3: la empresa mixta ahorra 300 € por tonelada en 25.000 t; Ondaval tiene el "
                          "60% y aporta 25,2 M€.",
                          f=["ahorro de Ondaval = ahorro de la empresa mixta × parte de Ondaval",
                             "plazo de recuperación = inversión de Ondaval ÷ ahorro anual de Ondaval"],
                          calc=["ahorro empresa mixta  = 25.000 × 300 = 7.500.000 € al año",
                                "parte de Ondaval      = 7,5 × 60% = 4,5 M€ al año",
                                "plazo de recuperación = 25,2 / 4,5 = 5,6 años"],
                          r="El ahorro de Ondaval es de 4,5 M€ al año, con un plazo de recuperación de 5,6 años."),
                     STEP("Opción 2: alcance 3 evitado", "Con un 40% de contenido reciclado desde 2029, las toneladas recicladas adicionales "
                          "frente a hoy evitan la diferencia de emisiones entre resina virgen y reciclada (1,6 t de CO2e por tonelada, Anexo 3).",
                          calc=["toneladas recicladas adicionales = 96.000 × (40% − 14%) = 24.960 t",
                                "alcance 3 evitado    = 24.960 × 1,6 = 39.936 t de CO2e"],
                          r="Unas 40.000 t de CO2e menos en el alcance 3."),
                     STEP("Opción 3: parte del volumen", "Las bandejas de fibra cubren 8.000 t de las 96.000 t vendidas.",
                          f="parte del volumen = toneladas de fibra ÷ toneladas totales",
                          calc=["parte de fibra    = 8.000 / 96.000 = 8,3%",
                                "sigue siendo plástico = 100% − 8,3% = 91,7%"],
                          r="La opción 3 toca el 8,3% del volumen; el 92% del negocio sigue siendo plástico."),
                 ),
                 items=["<b>Opción 1, comprar en el mercado.</b> No requiere inversión, pero se queda en el 22%: por debajo del 30% de los "
                  "clientes y del 35% de 2030.",
                  "<b>Opción 2, planta de reciclaje.</b> El contenido reciclado llega al 40% desde 2029 y el alcance 3 baja unas 40.000 t "
                  "de CO2e. Riesgos: tecnología, recoger suficientes bandejas usadas, gobernanza de la empresa mixta.",
                  "<b>Opción 3, bandejas de fibra.</b> 30 M€ para 8.000 t, margen desconocido, una capacidad "
                  "nueva. Cubre la amenaza del cartón, pero no resuelve el 92% del negocio que sigue siendo plástico.",
                  "<b>Integración vertical.</b> La opción 2 es una integración vertical hacia atrás en una actividad de proveedor. La teoría "
                  "de los costes de transacción la apoya: el insumo es escaso, específico en calidad (grado alimentario) e incierto en precio "
                  "y suministro, así que usar el mercado es caro y arriesgado. La empresa mixta reparte la inversión y aporta el saber hacer "
                  "del socio en recogida, del que Ondaval carece."],
                 reco="La opción 1 ya, como puente hasta el 22% en 2028; la opción 2 para el 40% desde 2029; y la opción 3 solo como pequeño "
                 "piloto cofinanciado con un cliente cárnico interesado.")),
        dict(pts=1.5, topic="Pregunta integradora",
             stem="Eres Elena Barrachina. Redacta la nota de una página para el consejo familiar del 25 de enero de 2027: la estrategia de "
                  "sostenibilidad de Ondaval y cómo se convierte en una ventaja competitiva en lugar de un coste de cumplimiento, la "
                  "decisión de inversión, dos cambios de gobernanza y los cinco indicadores ASG que seguirán el consejo y el fondo.",
             answer=ans(
                 "El posicionamiento en una frase, la decisión con números, la gobernanza y los indicadores. Responde de forma explícita a "
                 "la pregunta de la familia («¿por qué no limitarse a cumplir?»).",
                 ["<b>Estrategia.</b> Convertirse en el proveedor de envases alimentarios de circuito cerrado de la península ibérica: el "
                  "contenido reciclado y la reciclabilidad como motivo por el que los clientes eligen a Ondaval, respaldados por una ventaja "
                  "en costes (rPET propio 300 €/t por debajo del mercado) y por el impuesto que se ahorran los clientes (unos 180.000 € por "
                  "punto de contenido reciclado en España).",
                  "<b>Por qué no limitarse a cumplir.</b> Los clientes quieren un 30% en 2028 y uno ya trasladó el 9% de sus bandejas; el "
                  "rPET escasea, así que quien llegue tarde pagará más o no lo conseguirá; el fondo y los bancos ponen precio a lo ASG. "
                  "Cumplir sin más significa perder volumen y margen.",
                  "<b>Decisión.</b> Opciones 1 + 2 (25,2 M€ de Ondaval en la empresa mixta, plazo de recuperación de 5,6 años, 40% de "
                  "contenido reciclado desde 2029) y un piloto de fibra con un cliente. Firmar ya el PPA a doce años.",
                  "<b>Gobernanza.</b> (1) Un comité ASG del consejo con presidencia independiente y un director de sostenibilidad con equipo "
                  "que dependa de la consejera delegada; (2) entre el 20% y el 30% de los bonus de directivos y directores de planta ligado a "
                  "los indicadores ASG siguientes.",
                  "<b>Cinco indicadores.</b> Contenido reciclado (14% → 30% en 2029); alcance 1+2 (37.000 → 30.000 t); intensidad del "
                  "alcance 3 (2,73 → 2,4 t de CO2e por t); incidentes de granza (5 → 0); índice de frecuencia de accidentes (12,8 → 6)."],
                 "Aprobar en esta reunión las opciones 1 + 2, el PPA y el comité ASG: responden a la vez a los clientes, a los bancos y al "
                 "fondo.")),
    ],
)


# ======================================================================
# qz-n08  Recadia: una plataforma de reparto y sus repartidores
# ======================================================================
N08 = dict(
    id="qz-n08",
    kind="new",
    order=8,
    title="Recadia: una plataforma de reparto y sus repartidores",
    toc="Recadia",
    top=[8, 2],
    meta="Talento, grupos de interés y regulación, 10 puntos, unas 3 horas",
    card=dict(sector="Plataformas de reparto", type="Talento, grupos de interés y regulación",
              brief="Una plataforma valenciana de reparto con pérdidas combina repartidores asalariados y de flotas subcontratadas; tras la Ley Rider llegan una multa, una huelga y quejas de restaurantes.",
              ask="¿Contratar a todos los repartidores, mantener el modelo híbrido o dejar las ciudades pequeñas?"),
    source=SOURCE,
    context=[
        sec(1, "De una app a 3.900 repartidores",
            "Recadia nació en Valencia en 2017 de la mano de dos ingenieros de telecomunicaciones, Pablo Ferrándiz (hoy consejero delegado) "
            "y Sara Llopis (hoy directora de operaciones). Empezó repartiendo comida de restaurantes y desde 2021 también reparte compras de "
            "supermercado desde 40 dark stores, pequeños almacenes cerrados al público. En 2026 operaba en 34 ciudades españolas, entregó "
            "9,96 millones de pedidos y tuvo unos ingresos de 89 M€ y una pérdida operativa de 11 M€. Dos fondos de capital riesgo tienen el "
            "55% de las acciones y quieren que la empresa alcance el punto muerto en 2028. Recadia cobra una comisión del 28% sobre la cuenta "
            "del restaurante (el pedido medio es de 24 €) más una tarifa de entrega de 2,20 € que paga el cliente. Su web abre con su "
            "propósito: «Tu ciudad, a domicilio en 30 minutos, de forma justa para todos los que lo hacen posible»."),
        sec(2, "La Ley Rider y el modelo híbrido",
            "Hasta 2021 los repartidores de Recadia eran autónomos. Ese año la Ley Rider presumió la relación laboral de los repartidores "
            "organizados a través de una plataforma digital y dio a los representantes de los trabajadores el derecho a ser informados sobre "
            "los algoritmos que afectan a sus condiciones de trabajo. Recadia eligió un modelo híbrido. Contrató a 1.400 repartidores como "
            "empleados a tiempo parcial, con contratos de 25 horas, y compró el resto de su capacidad a 23 empresas subcontratadas, las "
            "flotas, que aportan 2.500 repartidores y cobran 13,20 € por hora de repartidor. Un repartidor asalariado le cuesta a Recadia "
            "15,80 € por hora, incluidos la seguridad social, el equipo y el seguro. Los repartidores de flota llevan la chaqueta y la caja "
            "de Recadia, usan su app y reciben los pedidos de su algoritmo, pero son las flotas las que los contratan, les pagan y los despiden."),
        sec(3, "Cómo se gestiona a los repartidores",
            "Contratar a un empleado se hace en línea y cuesta unos 420 €; las flotas reclutan por el boca a boca, a menudo entre inmigrantes "
            "recién llegados, y una inspección en Valencia encontró repartidores sin permiso de trabajo. Los empleados reciben 12 horas de "
            "inducción (seguridad vial, higiene alimentaria, la app, atención al cliente); los repartidores de flota, dos. El algoritmo asigna "
            "los turnos según una «puntuación de excelencia» de 0 a 100: 40% tasa de aceptación de los pedidos ofrecidos, 40% velocidad y 20% "
            "valoración del cliente. Los repartidores con mejor puntuación eligen turno primero y se quedan las noches de fin de semana con más "
            "trabajo, cuando las propinas son más altas; quienes rechazan pedidos o van despacio bajan en el ranking. Los empleados cobran el "
            "salario por hora de su convenio colectivo más 0,40 € por pedido por encima de dos pedidos por hora; lo que las flotas pagan a sus "
            "repartidores, Recadia no lo sabe. Seis coordinadores supervisan a 3.900 repartidores y no hay plan de carrera. Los sindicatos "
            "dicen que la puntuación castiga la enfermedad, la lluvia y conducir con prudencia. La rotación mensual es del 4,5% entre los "
            "empleados y del 11,8% entre los repartidores de flota."),
        sec(4, "Otoño de 2026",
            "En septiembre la Inspección de Trabajo concluyó que los repartidores de flota eran en realidad trabajadores de Recadia y que las "
            "flotas incurrían en cesión ilegal de trabajadores, y propuso una multa de 9,6 M€ más 21 M€ de cotizaciones a la seguridad social "
            "no pagadas en 2022–2025. Recadia puede recurrir; no se espera sentencia antes de 2028. El sindicato principal exige la "
            "contratación directa de todos los repartidores, la información sobre el algoritmo que reconoce la ley y el fin de la puntuación "
            "de excelencia, y ha convocado una huelga para la semana anterior a Navidad. Las tres mayores flotas dependen de Recadia para el 90% "
            "de sus ingresos, y una ha amenazado con demandarla si se cancela su contrato. Una asociación de repartidores autónomos, en cambio, "
            "defiende la libertad de trabajar cuando quieran. Los 6.800 restaurantes asociados se quejan de entregas tardías y frías, y su "
            "asociación pide una comisión del 22%. La valoración de la app ha caído de 4,5 a 4,1 estrellas, y los ayuntamientos de Madrid y "
            "Barcelona están restringiendo las nuevas dark stores. Dos plataformas globales ya trabajan solo con repartidores asalariados en "
            "las grandes ciudades."),
        sec(5, "La decisión",
            "El consejo se reúne el 20 de diciembre de 2026. Pablo Ferrándiz tiene tres opciones: (A) contratar directamente a todos los "
            "repartidores de flota durante 2027, con un nuevo sistema de evaluación y retribución; (B) mantener el modelo híbrido, recurrir la "
            "multa y auditar a las flotas con más rigor; (C) dejar de repartir en las 20 ciudades más pequeñas, donde Recadia actuaría solo "
            "como marketplace y los restaurantes repartirían con su propio personal, y concentrar a sus repartidores en las 14 más grandes. "
            "Los inversores ponen una condición: el plan no debe retrasar el punto muerto más allá de 2028."),
    ],
    exhibits=[
        dict(title="Anexo 1. Repartidores por modelo, 2026",
             html=tbl(["", "Empleados propios", "Flotas subcontratadas"], [
                 ("Repartidores (media)", "1.400", "2.500"),
                 ("Horas de repartidor en el año (millones)", "1,85", "3,00"),
                 ("Pedidos entregados (millones)", "4,26", "5,70"),
                 ("Pedidos por hora de repartidor", "2,3", "1,9"),
                 ("Coste para Recadia por hora de repartidor (€)", "15,80", "13,20"),
                 ("Rotación mensual", "4,5%", "11,8%"),
                 ("Formación de inducción (horas)", "12", "2"),
                 ("Entregas tardías (más de 40 minutos, % de pedidos)", "6%", "13%"),
                 ("Reclamaciones de clientes por 1.000 pedidos", "3,1", "7,4"),
                 ("Accidentes por 100 repartidores al año", "4,0", "9,5"),
                 ("Coste de reclutamiento por contratación (€)", "420", "lo paga la flota"),
             ])),
        dict(title="Anexo 2. Economía del negocio y factura regulatoria, 2026",
             html=tbl(["Partida", "Valor"], [
                 ("Pedidos entregados (millones)", "9,96"),
                 ("Valor medio del pedido (€)", "24,00"),
                 ("Comisión cobrada a los restaurantes", "28%"),
                 ("Tarifa de entrega que paga el cliente (€ por pedido)", "2,20"),
                 ("Ingreso por pedido (€): 24,00 × 28% + 2,20", "8,92"),
                 ("Coste de reparto: repartidores propios y flotas (M€)", "68,8"),
                 ("Otros costes variables: pagos, atención al cliente, reembolsos (€ por pedido)", "1,10"),
                 ("Costes fijos: tecnología, oficinas, dark stores, marketing (M€)", "20,0"),
                 ("Resultado operativo (M€)", "−11,0"),
                 ("Inspección: multa propuesta (M€)", "9,6"),
                 ("Inspección: cotizaciones a la seguridad social no pagadas 2022–2025 (M€)", "21,0"),
                 ("Opción A: coste único de transición: contratación, formación, equipo, asesoría jurídica (M€)", "4,0"),
             ])),
        dict(title="Anexo 3. Voces (noviembre y diciembre de 2026)",
             html=voices([
                 ("Repartidor asalariado, Valencia, tres años en Recadia", "El salario por hora está bien. Lo que me mata es la puntuación: si paro en un semáforo en rojo, pierdo puntos frente a los repartidores de flota, que no paran."),
                 ("Repartidor de flota, Madrid", "No sé quién es mi jefe. Me paga la flota, la app me dice qué hacer y el cliente me puntúa."),
                 ("Dueño de una flota", "El noventa por ciento de mis ingresos es Recadia. Si contratan a mis repartidores, mi empresa desaparece."),
                 ("Delegado sindical", "La ley dice que tenemos derecho a saber cómo decide el algoritmo. Lo hemos pedido tres veces."),
                 ("Responsable de operaciones", "Las flotas me dan flexibilidad para los viernes por la noche y los días de lluvia. Con empleados pago horas muertas los martes por la tarde."),
                 ("Dueño de un restaurante", "Una pizza fría es mi mala reseña, no la de Recadia."),
                 ("Consejero, fondo de capital riesgo", "Arreglad esto, pero no rompáis el camino hacia el punto muerto en 2028."),
                 ("Director de RRHH", "No evaluamos a los repartidores: el algoritmo los ordena. Para 3.900 personas tenemos seis coordinadores."),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Grupos de interés: Mitchell y la matriz poder-interés",
             stem="Identifica los principales grupos de interés de Recadia y clasifícalos con el modelo de Mitchell (poder, legitimidad, "
                  "urgencia) y con la matriz poder-interés. ¿Quiénes son hoy los grupos de interés definitivos y cómo debería gestionar "
                  "Recadia a cada grupo?",
             answer=ans(
                 "Define los tres atributos, clasifica cada grupo de interés con evidencias y después sitúalos en la matriz poder-interés, "
                 "con una línea de acción por cuadrante.",
                 ["<b>Atributos de Mitchell:</b> poder para imponer su voluntad, legitimidad de su reclamación, urgencia de su reclamación. Un "
                  "grupo con los tres es un grupo de interés definitivo; con dos es dominante (poder + legitimidad), dependiente (legitimidad + "
                  "urgencia) o peligroso (poder + urgencia).",
                  "<b>Inspección de Trabajo y tribunales: definitivos.</b> Poder (30,6 M€ de exposición, 2,8 veces la pérdida operativa de "
                  "2026), legitimidad (la ley), urgencia (la multa propuesta está sobre la mesa).",
                  "<b>Sindicatos: definitivos.</b> Poder (una huelga en el pico de Navidad), legitimidad (la ley les reconoce la información "
                  "sobre el algoritmo), urgencia (la han pedido tres veces).",
                  "<b>Inversores (55%): definitivos.</b> Puestos en el consejo y financiación, una reclamación legítima y una fecha límite "
                  "(punto muerto en 2028).",
                  "<b>Repartidores: dependientes</b> por sí solos (legitimidad, urgencia: 9,5 accidentes por 100 repartidores de flota al "
                  "año), definitivos cuando actúan a través del sindicato.",
                  "<b>Flotas: dependientes.</b> Se juegan sus contratos y su supervivencia (90% de los ingresos), pero tienen poco poder, "
                  "salvo demandar.",
                  "<b>Restaurantes y clientes: dominantes.</b> Poder para cambiar de plataforma (valoración 4,5 → 4,1, petición de una comisión "
                  "del 22%) y reclamaciones legítimas, pero menos urgencia en la cuestión de los repartidores. Ayuntamientos: dominantes en lo "
                  "que toca a las dark stores.",
                  "<b>Matriz poder-interés.</b> Gestionar de cerca: Inspección, sindicatos, inversores, restaurantes. Mantener satisfechos: "
                  "clientes y ayuntamientos. Mantener informados: flotas, la asociación de repartidores autónomos, los repartidores uno a uno."],
                 "Antes del 20 de diciembre: negociar con el sindicato para parar la huelga (calendario de contratación y una comisión sobre "
                 "el algoritmo), abrir conversaciones con la Inspección sobre la regularización y enseñar a los inversores las cifras de coste "
                 "por pedido de la pregunta 5.",
                 work=WORK(
                     STEP("Exposición ante la Inspección", "La multa propuesta más las cotizaciones sociales no pagadas, comparadas con la "
                          "pérdida operativa de 2026, de 11 M€.",
                          calc=["exposición          = 9,6 + 21,0 = 30,6 M€",
                                "frente a la pérdida = 30,6 / 11 = 2,8 veces"])))),
        dict(pts=2.0, topic="Ciclo de RRHH: de la contratación a la jubilación",
             stem="Aplica el ciclo de RRHH «de la contratación a la jubilación» (planificación, reclutamiento y selección, inducción y "
                  "formación, evaluación del desempeño, retribución, desarrollo y retención, relaciones laborales y salida) a los repartidores "
                  "de Recadia. En cada etapa, compara a los repartidores asalariados con los de flota con las evidencias del Anexo 1 y di qué "
                  "falla.",
             answer=ans(
                 "Una línea por etapa del ciclo de RRHH, cada una con una cifra del caso; después, el diagnóstico de conjunto.",
                 ["<b>Planificación.</b> Las flotas se usan como colchón para los picos: el "
                  "62% de las horas de repartidor vienen de las flotas. No hay un plan de plantilla por ciudad y hora que permita cubrir los picos con empleados.",
                  "<b>Reclutamiento y selección.</b> Empleados: en línea, 420 € por contratación. Flotas: boca a boca, repartidores sin permiso "
                  "encontrados en Valencia (riesgo legal). La plantilla de las flotas se renueva 1,4 veces al año, "
                  "frente a 0,54 de los empleados.",
                  "<b>Inducción y formación.</b> 12 horas frente a 2, y se nota: accidentes 4,0 frente a 9,5 por 100 repartidores, entregas "
                  "tardías 6% frente a 13%, reclamaciones 3,1 frente a 7,4 por 1.000 pedidos.",
                  "<b>Evaluación del desempeño.</b> Nadie evalúa a los repartidores: el algoritmo los ordena. Seis coordinadores para 3.900 "
                  "repartidores, uno por cada 650 (véanse los pasos anteriores).",
                  "<b>Retribución.</b> Empleados: salario por hora más 0,40 € por pedido por encima de dos por hora. Repartidores de flota: "
                  "pago por pedido desconocido. La puntuación premia la velocidad y la aceptación, no la seguridad ni el cuidado.",
                  "<b>Desarrollo y retención.</b> Sin plan de carrera (repartidor, jefe de equipo, coordinador) y sin salario emocional más "
                  "allá de elegir turnos, así que la rotación sigue alta.",
                  "<b>Relaciones laborales y salida.</b> La petición legal del sindicato de información sobre el algoritmo se ignoró tres "
                  "veces; las salidas no se gestionan."],
                 "Recadia gestiona dos plantillas. El tramo de las flotas concentra la rotación, los accidentes, las reclamaciones y el riesgo "
                 "legal: el ciclo de RRHH debe ser uno solo para todos los repartidores, sea cual sea el modelo de contrato elegido.",
                 work=WORK(
                     STEP("Peso de las flotas en las horas", "El Anexo 1 da las horas de repartidor de cada plantilla; el peso de las flotas "
                          "muestra cuánta capacidad está fuera de la empresa.",
                          f="peso de las flotas = horas de flotas ÷ (horas de empleados + horas de flotas)",
                          calc=["horas totales  = 1,85 + 3,00 = 4,85 millones",
                                "peso de flotas = 3,00 / 4,85 = 62%"],
                          r="El 62% de las horas de repartidor vienen de las flotas."),
                     STEP("Contrataciones de reposición", "La rotación mensual a lo largo de doce meses da los repartidores que hay que "
                          "reponer en un año; a 420 € por contratación, sale el coste de los empleados.",
                          f=["contrataciones de reposición = repartidores × rotación mensual × 12",
                             "veces que se renueva = contrataciones de reposición ÷ repartidores"],
                          calc=["empleados  = 1.400 × 4,5% × 12 = 756 contrataciones",
                                "coste      = 756 × 420 = 317.520 €  (0,32 M€)",
                                "veces      = 756 / 1.400 = 0,54 al año",
                                "",
                                "flotas     = 2.500 × 11,8% × 12 = 3.540 contrataciones",
                                "veces      = 3.540 / 2.500 = 1,4 al año"],
                          r="La plantilla de las flotas se renueva 1,4 veces al año; la de empleados, 0,54."),
                     STEP("Repartidores por coordinador", "El caso da 3.900 repartidores y seis coordinadores.",
                          calc=["repartidores por coordinador = 3.900 / 6 = 650"],
                          r="Un coordinador por cada 650 repartidores."),
                 ))),
        dict(pts=1.5, topic="Evaluación del desempeño y retribución",
             stem="Evalúa la puntuación de excelencia como sistema de evaluación del desempeño (qué mide, a qué método se parece, sus efectos "
                  "secundarios). Propón un método de evaluación y un esquema de retribución para los repartidores, y usa el Anexo 1 para "
                  "calcular la productividad que deben alcanzar los repartidores de flota que pasen a ser empleados para que la contratación "
                  "directa no cueste más por pedido que las flotas.",
             answer=ans(
                 "Crítica de la puntuación, después la propuesta (evaluación + retribución) y, por último, la productividad de equilibrio.",
                 ["<b>Qué es la puntuación.</b> Una comparación multipersonal construida solo con resultados fáciles de medir: "
                  "aceptación 40%, velocidad 40%, valoración 20%. Tiene un efecto directo en la retribución, porque decide quién se queda los "
                  "turnos con propinas.",
                  "<b>Efectos secundarios.</b> Mide lo que no debe (un repartidor que para en un semáforo en rojo pierde puntos), castiga la "
                  "enfermedad y la lluvia, empuja al riesgo (9,5 accidentes por 100 repartidores de flota), crea competencia interna y es "
                  "opaca, en contra de la regla de transparencia de la ley. El curso lo llama una medida inadecuada: fácil de contar, "
                  "comportamiento equivocado.",
                  "<b>Propuesta de evaluación.</b> Una escala de calificación anclada en conductas (BARS) sobre cuatro o cinco conductas "
                  "(conducción segura, puntualidad, manipulación de alimentos, atención al cliente), más indicadores objetivos ajustados por "
                  "zona y meteorología (pedidos por hora, entregas tardías) y valoraciones de clientes filtradas. Feedback mensual de los "
                  "jefes de equipo (uno por cada 40 repartidores, unos 100 jefes, que además son un escalón de carrera). Publicar la fórmula "
                  "ante los representantes de los trabajadores.",
                  "<b>Propuesta de retribución.</b> Salario fijo por hora (convenio colectivo) + variable por pedido por encima de un umbral + "
                  "un bonus de calidad y seguridad (sin accidentes, reclamaciones por debajo de 3 por 1.000) + pago basado en habilidades por "
                  "certificaciones (bicicleta de carga, supermercado) + elección de turno por antigüedad como salario emocional.",
                  "<b>Productividad de equilibrio.</b> Un repartidor que pasa a empleado debe entregar alrededor de un 20% más de pedidos "
                  "por hora que los repartidores de flota de hoy. Los repartidores asalariados ya entregan 2,3, así "
                  "que es alcanzable con formación y menos rotación, pero no automático."],
                 "Sustituir el ranking por una evaluación transparente que premie el reparto seguro y fiable, y fijar 2,3 pedidos por hora "
                 "como objetivo de productividad del nuevo sistema.",
                 work=WORK(
                     STEP("Productividad de equilibrio", "El Anexo 1 da el coste por hora de repartidor de las flotas y sus pedidos por hora; "
                          "un empleado cuesta 15,80 € la hora, así que la pregunta es cuántos pedidos por hora hacen esa hora tan barata por "
                          "pedido como una hora de flota.",
                          f=["coste por pedido de la flota = coste por hora de la flota ÷ pedidos por hora de la flota",
                             "pedidos por hora de equilibrio = coste por hora del empleado ÷ coste por pedido de la flota"],
                          calc=["coste por pedido de flota = 13,20 / 1,9 = 6,95 €",
                                "pedidos por hora de equilibrio = 15,80 / 6,95 = 2,27",
                                "aumento sobre hoy = 2,27 / 1,9 − 1 = 20%"],
                          r="Los que pasan a empleados deben llegar a 2,27 pedidos por hora, un 20% más que los 1,9 de las flotas hoy; los "
                            "empleados ya llegan a 2,3."),
                     STEP("Jefes de equipo", "Un jefe por cada 40 repartidores, como se propone arriba, aplicado a los 3.900 repartidores.",
                          calc=["jefes = 3.900 / 40 = 97,5, unos 100"]),
                 ))),
        dict(pts=0.5, topic="Teoría: métodos de evaluación",
             stem="¿Qué método de evaluación del desempeño combina elementos del método del incidente crítico y de la escala de calificación "
                  "gráfica, y puntúa al empleado sobre ejemplos de conductas reales en el puesto?",
             opts=[("Evaluación de 360 grados.", False),
                   ("Escala de calificación anclada en conductas (BARS).", True),
                   ("Administración por objetivos (APO).", False),
                   ("Ensayo escrito.", False)],
             why="La BARS usa una escala de calificación cuyos puntos están anclados en conductas concretas del puesto, tomadas de incidentes "
                 "críticos: es específica y cuantificable, pero lenta de construir. La evaluación de 360 grados recoge las opiniones de todos "
                 "los que rodean al empleado; la APO juzga el logro de objetivos pactados; el ensayo escrito es una descripción libre del "
                 "evaluador."),
        dict(pts=1.5, topic="Regulación y números",
             stem="Con los Anexos 1 y 2, compara la opción A (contratar a todos los repartidores de flota) con la opción B (mantener el "
                  "modelo híbrido y recurrir). Calcula el coste por pedido de cada modelo y el efecto anual de la opción A si los repartidores "
                  "que pasan a empleados entregan 1,9 o 2,3 pedidos por hora, y compáralo con la exposición regulatoria. ¿Qué dice la "
                  "comparación?",
             answer=ans(
                 "Primero el coste por pedido, después la opción A en dos escenarios (incluido el coste de reclutamiento que asumiría "
                 "Recadia), luego la exposición de la opción B y, por último, la conclusión.",
                 ["<b>Coste por pedido.</b> Los repartidores asalariados cuestan un 20% más por hora, pero ya son más baratos por pedido, "
                  "porque entregan un 21% más de pedidos por hora.",
                  "<b>Opción A a 2,3 pedidos por hora.</b> Ahorra un poco en horas, pero Recadia asume además el reclutamiento. Neto: unos "
                  "0,1 M€ al año de coste adicional, más o menos neutro, más 4,0 M€ una sola vez.",
                  "<b>Opción A a 1,9 pedidos por hora.</b> La productividad decide el caso: con la productividad actual de las flotas, la "
                  "conversión cuesta unos 8 M€ más al año.",
                  "<b>Opción B.</b> Mantiene el coste actual, pero deja sobre la mesa 30,6 M€ por 2022–2025, y la "
                  "reclamación de cotizaciones sigue creciendo unos 5 M€ por cada año más si el tribunal da la razón a la Inspección.",
                  "<b>Tamaño del problema.</b> La contribución por pedido solo cubre una parte de los 20 M€ de costes fijos, de ahí la "
                  "pérdida de unos 11 M€. Cada 10 céntimos de coste de reparto por pedido equivalen a alrededor de 1 M€.",
                  "<b>Calidad.</b> Si los pedidos de las flotas alcanzaran la calidad de los empleados, las reclamaciones bajarían en unas "
                  "24.500 al año."],
                 "La opción A es casi neutra en costes si los repartidores que pasan a empleados llegan a 2,27–2,3 pedidos por hora, y elimina "
                 "un pasivo que crece unos 5 M€ al año. La opción B es una apuesta por los tribunales con la marca y la huelga como garantía.",
                 work=WORK(
                     STEP("Coste por pedido de cada modelo", "El Anexo 1 da el coste por hora de repartidor y los pedidos por hora de cada "
                          "plantilla; dividir uno entre otro da el coste de reparto de un pedido.",
                          f="coste por pedido = coste por hora de repartidor ÷ pedidos por hora de repartidor",
                          calc=["empleados  = 15,80 / 2,3 = 6,87 €",
                                "flotas     = 13,20 / 1,9 = 6,95 €",
                                "",
                                "coste por hora, empleados frente a flotas = 15,80 / 13,20 − 1 = 20%",
                                "pedidos por hora, empleados frente a flotas = 2,3 / 1,9 − 1 = 21%"],
                          r="Los empleados cuestan un 20% más por hora, pero 0,08 € menos por pedido."),
                     STEP("Opción A a 2,3 pedidos por hora", "Contratar a los repartidores de flota y que alcancen la productividad de los "
                          "empleados de hoy: los 5,70 millones de pedidos de las flotas necesitan entonces menos horas, al coste por hora del "
                          "empleado. Recadia asume además el reclutamiento que hoy pagan las flotas.",
                          f=["horas necesarias = pedidos de las flotas ÷ pedidos por hora",
                             "ahorro = coste actual de las flotas − coste de los mismos pedidos con empleados"],
                          calc=["horas necesarias = 5,70 / 2,3 = 2,478 millones",
                                "coste con A      = 2,478 × 15,80 = 39,15 M€",
                                "coste hoy        = 3,00 × 13,20 = 39,60 M€",
                                "ahorro           = 39,60 − 39,15 = 0,45 M€",
                                "",
                                "contrataciones   = 2.500 × 4,5% × 12 = 1.350 al año",
                                "coste reclutam.  = 1.350 × 420 = 567.000 €  (0,57 M€)",
                                "coste neto extra = 0,57 − 0,45 = 0,12 M€"],
                          r="Unos 0,1 M€ al año de coste adicional, más o menos neutro, más 4,0 M€ una sola vez."),
                     STEP("Opción A a 1,9 pedidos por hora", "La misma conversión, pero con la productividad actual: las 3,00 millones de "
                          "horas se pagan al coste del empleado.",
                          calc=["coste con A      = 3,00 × 15,80 = 47,40 M€",
                                "coste extra      = 47,40 − 39,60 = 7,80 M€",
                                "con reclutamiento = 7,80 + 0,57 = 8,37 M€"],
                          r="7,8 M€ más al año (8,4 M€ con el reclutamiento): la productividad decide el caso."),
                     STEP("Exposición regulatoria de la opción B", "La opción B mantiene el coste, pero no el pasivo: la multa y las "
                          "cotizaciones impagadas del Anexo 2, y las cotizaciones que siguen devengándose, repartidas en los cuatro años "
                          "2022–2025.",
                          calc=["exposición       = 9,6 + 21 = 30,6 M€",
                                "por año adicional = 21 / 4 = 5,25 M€"],
                          r="30,6 M€ sobre la mesa, que crecen unos 5 M€ por cada año más."),
                     STEP("Tamaño del problema", "El Anexo 2 da el ingreso por pedido, el coste de reparto, otros costes variables y los "
                          "costes fijos: la contribución por pedido muestra por qué Recadia pierde dinero.",
                          f=["contribución por pedido = ingreso por pedido − coste de reparto por pedido − otros costes variables por pedido",
                             "resultado operativo = pedidos × contribución por pedido − costes fijos"],
                          calc=["ingreso por pedido  = 24,00 × 28% + 2,20 = 8,92 €",
                                "reparto por pedido  = 68,8 / 9,96 = 6,91 €",
                                "contribución        = 8,92 − 6,91 − 1,10 = 0,91 €",
                                "contribución total  = 9,96 × 0,91 = 9,06 M€",
                                "resultado operativo = 9,06 − 20,0 = −10,94 M€",
                                "10 céntimos/pedido  = 9,96 × 0,10 = 1,0 M€"],
                          r="La contribución de unos 9,1 M€ no cubre los 20 M€ de costes fijos: una pérdida de unos 11 M€."),
                     STEP("Mejora de calidad", "Si los pedidos de las flotas tuvieran la tasa de reclamaciones de los de empleados (Anexo 1), "
                          "las reclamaciones bajarían la diferencia por 1.000 pedidos multiplicada por los pedidos de las flotas.",
                          calc=["menos reclamaciones = 5.700.000 × (7,4 − 3,1) / 1.000 = 24.510 al año"]),
                 ))),
        dict(pts=1.0, topic="Propósito y valores",
             stem="El propósito de Recadia promete entregas «de forma justa para todos los que lo hacen posible». ¿Es coherente con la forma "
                  "en que Recadia gestiona a sus repartidores y con su estrategia? ¿Qué lo haría creíble?",
             answer=ans(
                 "Define propósito y valores, contrástalos con las evidencias y, después, di qué convierte un eslogan en un compromiso.",
                 ["<b>Conceptos.</b> La misión dice qué hace la empresa, para quién y cómo; los valores guían el comportamiento y las "
                  "decisiones; el propósito es la contribución más allá del beneficio que da sentido al trabajo. Solo cuentan si guían las "
                  "decisiones difíciles.",
                  "<b>La prueba falla.</b> Dos clases de repartidores con distinta formación (12 frente a 2 horas) y distinta seguridad (4,0 "
                  "frente a 9,5 accidentes); una puntuación opaca; información negada al sindicato tres veces; repartidores sin permiso en las "
                  "flotas; un repartidor de flota que no sabe quién es su jefe. Los grupos de interés leen el propósito a la luz de estos "
                  "hechos, así que hoy daña la confianza.",
                  "<b>Qué lo hace creíble.</b> Pruebas concretas: un mismo estándar de formación, seguridad y retribución para todo repartidor "
                  "que lleve la chaqueta; un algoritmo transparente revisado con los representantes de los trabajadores; indicadores publicados "
                  "(accidentes, rotación, reclamaciones); un consejo de repartidores que se reúna con la dirección cada trimestre."],
                 "Mantener el propósito, pero solo con tres compromisos visibles detrás en 2027; si no, suprimir las palabras «de forma "
                 "justa».")),
        dict(pts=2.0, topic="Pregunta integradora",
             stem="Eres Pablo Ferrándiz. Redacta la propuesta para el consejo del 20 de diciembre de 2026: el modelo de repartidores que "
                  "eliges (A, B, C o una combinación) con las cifras, los cambios a lo largo del ciclo de RRHH, cómo tratarás con el sindicato, "
                  "la Inspección, las flotas y los inversores, y los cinco indicadores que reportarás en 2027.",
             answer=ans(
                 "Decisión y cifras, cambios de RRHH, plan para los grupos de interés, indicadores. Mantén a la vista la condición de los "
                 "inversores (punto muerto en 2028).",
                 ["<b>Decisión: A, escalonada a lo largo de 2027, revisando C.</b> Contratar directamente a los repartidores de flota ciudad "
                  "a ciudad, empezando por las más grandes. Es casi neutra en costes a 2,3 pedidos por hora (unos +0,1 M€ al año, 4,0 M€ una "
                  "sola vez) y elimina un pasivo de 30,6 M€ que crece unos 5 M€ al año. Revisar las 20 ciudades más pequeñas con sus propias "
                  "cifras antes de decidir sobre C. Cubrir los picos con contratos a tiempo parcial y de horario flexible o con una empresa de "
                  "trabajo temporal autorizada, no con flotas.",
                  "<b>Ciclo de RRHH.</b> Plan de plantilla por ciudad y hora; reclutamiento con comprobaciones legales; 12 horas de inducción "
                  "para todos; jefes de equipo (uno por cada 40 repartidores); evaluación BARS e indicadores transparentes en lugar del "
                  "ranking; retribución = salario por hora + variable por pedido + bonus de seguridad y calidad; un plan de carrera repartidor "
                  "→ jefe de equipo → coordinador.",
                  "<b>Sindicato.</b> Un acuerdo antes de la huelga: calendario de contratación, una comisión sobre el algoritmo con los "
                  "representantes de los trabajadores, el fin del ranking a partir de marzo de 2027.",
                  "<b>Inspección.</b> Regularizar a los repartidores y negociar la factura de 2022–2025 en lugar de esperar a 2028.",
                  "<b>Flotas.</b> Seis meses de transición; ofrecer a los mejores dueños de flotas puestos de responsable de zona; ningún "
                  "contrato nuevo.",
                  "<b>Inversores.</b> El punto muerto depende de la contribución por pedido (0,91 € hoy): cada 10 céntimos ahorrados son "
                  "1 M€. El nuevo modelo debe mantener el coste de reparto en 6,87 € por pedido o menos.",
                  "<b>Cinco indicadores para 2027.</b> Pedidos por hora de repartidor (≥ 2,3); coste de reparto por pedido (≤ 6,87 €); "
                  "rotación mensual (≤ 4,5%); accidentes por 100 repartidores (≤ 4,0); reclamaciones por 1.000 pedidos (≤ 3,5)."],
                 "Elegir el empleo directo, escalonado y ligado a un objetivo de productividad, y firmarlo con el sindicato antes de Navidad: "
                 "resuelve el riesgo legal, la marca y la situación de los repartidores casi sin coste adicional por pedido.")),
    ],
)


# ======================================================================
# qz-n09  Orvalia Hotels: una adquisición para vencer la estacionalidad
# ======================================================================
N09 = dict(
    id="qz-n09",
    kind="new",
    order=9,
    title="Orvalia Hotels: ¿comprar para entrar en la ciudad?",
    toc="Orvalia Hotels",
    top=[7, 5],
    meta="Fusiones y adquisiciones y crecimiento corporativo, 10 puntos, unas 3 horas",
    card=dict(sector="Hoteles", type="Adquisiciones y crecimiento corporativo",
              brief="Una cadena alicantina de resorts de playa, medio vacía en invierno, estudia comprar una cadena urbana de 19 hoteles que un fondo vende por 530 M€.",
              ask="¿Pujar por la cadena urbana, a qué precio y qué hacer si no?"),
    source=SOURCE,
    context=[
        sec(1, "Una familia de resorts",
            "Orvalia Hotels nació en 1979 en Alicante de la mano de Tomás Orts, que convirtió una pensión familiar en una cadena de resorts "
            "de playa. Su hijo, también Tomás Orts, es presidente ejecutivo desde 2015; la directora financiera, Nuria Sempere, llegó desde "
            "una firma de auditoría en 2019. En 2026 Orvalia gestionaba 28 hoteles vacacionales (de cuatro y cinco estrellas) en la Costa "
            "Blanca, la Costa del Sol y Canarias, con 9.800 habitaciones, unos ingresos de 410 M€ y un EBITDA de 98 M€. La deuda neta era de "
            "180 M€, 1,8 veces el EBITDA. Sus clientes son familias y parejas de vacaciones: el 35% de las noches de habitación se vende a "
            "través de turoperadores, el 40% a través de agencias de viajes online (OTA) y el 25% de forma directa, en buena parte a los "
            "1,2 millones de socios de su club de fidelización, Orvalia Club. Su problema es el calendario. Los hoteles peninsulares están "
            "llenos al 92% en julio y agosto, pero solo al 48% entre noviembre y febrero, y nueve de ellos cierran tres meses cada invierno; "
            "solo los hoteles canarios trabajan todo el año. Crecer en la costa también es difícil: quedan pocos solares en primera línea de "
            "playa y dos comunidades autónomas han congelado las nuevas plazas turísticas."),
        sec(2, "Una cadena urbana en venta",
            "En septiembre de 2026 un fondo de capital privado puso a la venta Plazuela Urban Hotels, siete años después de "
            "comprarla. Plazuela tiene 19 hoteles de cuatro estrellas con 3.100 habitaciones en Madrid, Barcelona, Valencia, Sevilla, Málaga, "
            "Bilbao, Lisboa y Oporto: 5 en propiedad, 11 en alquiler y 3 con contrato de gestión. En 2026 tuvo unos ingresos de 165 M€ y un "
            "EBITDA de 38 M€. Sus clientes son viajeros de negocios (el 45% de las noches de habitación), turistas de escapada urbana y "
            "eventos: reuniones, viajes de incentivo, congresos y ferias (MICE). La ocupación es del 81% en el conjunto del año, con picos en "
            "primavera y otoño y un valle en agosto. Plazuela es conocida por un equipo muy sólido de gestión de ingresos "
            "que cambia los precios cientos de veces al día, un moderno sistema de gestión hotelera (PMS) en la nube y una marca lifestyle "
            "que funciona bien con los clientes de menos de 40 años. El fondo pide 530 M€ por la empresa, libre de deuda. El consejero "
            "delegado, Andrés Villalba, y 14 directores de hotel recibirán un bonus de retención si se quedan 18 meses después de la venta."),
        sec(3, "Los argumentos a favor de la operación",
            "Tomás Orts ve la operación como la respuesta a la estacionalidad: las ciudades se llenan en invierno, cuando sus resorts están "
            "vacíos. El equipo de Nuria Sempere y sus asesores han valorado Plazuela por sí sola (valor independiente o standalone) en "
            "430 M€ con un modelo de descuento de flujos de caja y han estimado las sinergias de juntar las dos cadenas (Anexo 2). Las "
            "sinergias de costes vendrían de comprar para 12.900 habitaciones, de compartir servicios centrales y de pasar reservas de las "
            "OTA al canal directo. Las sinergias de ingresos vendrían de ofrecer estancias urbanas a los socios de Orvalia Club, de vender a "
            "los clientes corporativos de Plazuela viajes de incentivo y congresos de invierno en los resorts, y de reabrir tres resorts "
            "peninsulares en invierno para eventos. La operación se financiaría con 350 M€ de nueva deuda bancaria y 180 M€ de capital del "
            "holding familiar. Los préstamos bancarios de Orvalia llevan un covenant: la deuda neta debe mantenerse en cuatro veces el EBITDA "
            "o menos."),
        sec(4, "Las dudas",
            "No todo el mundo está convencido (Anexo 3). Las dos cadenas venden de forma distinta: un resort vende con meses de antelación, "
            "en buena parte a turoperadores, mientras que un hotel urbano vende en el último minuto a través del móvil. Seis de los once "
            "contratos de alquiler de Plazuela contienen una cláusula de cambio de control que exige el consentimiento del propietario. Los "
            "revenue managers de Plazuela temen que los pasen a los sistemas de Orvalia. La integración costaría 20 M€ después de impuestos "
            "(migración informática, cambio de marca, indemnizaciones), y Orvalia nunca ha gestionado un hotel urbano. Una cadena rival de "
            "resorts también puja, lo que empuja el precio al alza. El equipo de estrategia ha valorado además dos alternativas: una alianza "
            "comercial con una cadena urbana (un programa de fidelización compartido y venta conjunta de eventos) y un crecimiento orgánico "
            "con una marca nueva, «Orvalia City», que abriría seis hoteles en alquiler hasta 2031."),
        sec(5, "La decisión",
            "Las ofertas vinculantes deben presentarse el 31 de enero de 2027. Dos miembros de la familia temen la deuda; un consejero "
            "independiente pregunta qué sabe Orvalia de hoteles urbanos que no sepa el fondo. El consejo ha pedido a Nuria Sempere una "
            "recomendación: pujar o no, a qué precio y qué hacer en caso contrario."),
    ],
    exhibits=[
        dict(title="Anexo 1. Orvalia y Plazuela en 2026",
             html=tbl(["", "Orvalia Hotels", "Plazuela Urban Hotels"], [
                 ("Hoteles", "28", "19"),
                 ("Habitaciones", "9.800", "3.100"),
                 ("Ingresos (M€)", "410", "165"),
                 ("EBITDA (M€)", "98", "38"),
                 ("Margen EBITDA", "23,9%", "23,0%"),
                 ("Ocupación media del año", "71%", "81%"),
                 ("Ocupación noviembre–febrero (en Orvalia, hoteles peninsulares)", "48%", "79%"),
                 ("Ocupación julio–agosto", "92%", "66%"),
                 ("Tarifa media diaria (€)", "132", "148"),
                 ("Noches de habitación por canal: turoperadores / OTA / directo", "35% / 40% / 25%", "5% / 55% / 40%"),
                 ("Hoteles en propiedad / alquiler / gestión", "24 / 4 / 0", "5 / 11 / 3"),
                 ("Deuda neta (M€)", "180", "se vende libre de deuda"),
                 ("Empleados", "4.600", "1.750"),
             ])),
        dict(title="Anexo 2. La operación y las alternativas (estimaciones de los asesores y del equipo de estrategia)",
             html=tbl(["Partida de la operación", "Valor"], [
                 ("Precio pedido, valor de empresa, libre de deuda (M€)", "530"),
                 ("Valor independiente de Plazuela, descuento de flujos de caja (M€)", "430"),
                 ("Operaciones recientes de hoteles urbanos en España y Portugal, EV/EBITDA", "11,0x–12,5x"),
                 ("Sinergias de costes, EBITDA en régimen (M€): compras 4,0, servicios centrales 3,5, comisiones de OTA ahorradas 2,5", "10,0"),
                 ("Sinergias de ingresos, EBITDA en régimen (M€): estancias urbanas del Club, eventos de invierno en los resorts, viajes de incentivo", "6,0"),
                 ("Tipo impositivo sobre las sinergias", "25%"),
                 ("Calendario", "año 1: 50% de las sinergias de costes, ninguna de ingresos; 100% de ambas desde el año 2"),
                 ("Costes únicos de integración, después de impuestos, pagados al cierre (M€)", "20"),
                 ("Tasa de descuento", "10%"),
                 ("Financiación (M€)", "350 de deuda bancaria + 180 de capital familiar"),
                 ("Covenant bancario", "deuda neta / EBITDA ≤ 4,0x"),
             ]) +
             "<p>Valor de las sinergias como renta perpetua sin crecimiento: importe anual después de impuestos / tasa de descuento.</p>" +
             tbl(["Alternativa", "Comprar Plazuela", "Alianza con una cadena urbana", "Orgánico: «Orvalia City»"], [
                 ("Capital necesario (M€)", "530 + 20 de integración", "ninguno", "60 (acondicionamiento de 6 hoteles en alquiler)"),
                 ("EBITDA añadido en régimen (M€)", "38 + 16 de sinergias", "3,0, menos 0,5 al año de coste de funcionamiento", "12,0 (6 hoteles × 2,0)"),
                 ("Plazo hasta el efecto pleno", "2 años", "1 año", "5–6 años (2032)"),
                 ("Control", "total", "bajo (contrato)", "total"),
                 ("Reversibilidad", "baja", "alta", "media (alquileres de 15–20 años)"),
                 ("Riesgo principal", "pagar de más, integración, deuda", "dependencia del socio, sinergias limitadas", "sin know-how urbano, lentitud, alquileres"),
             ], num=set())),
        dict(title="Anexo 3. Voces (diciembre de 2026)",
             html=voices([
                 ("Tomás Orts, presidente ejecutivo", "Cada invierno cerramos nueve hoteles y mandamos a 1.200 personas a casa. Las ciudades se llenan en invierno. No volveremos a ver una operación así en esta década."),
                 ("Nuria Sempere, directora financiera", "A 530 pagamos hoy por sinergias que todavía no hemos conseguido. Y con casi cuatro veces el EBITDA, un mal verano rompe el covenant."),
                 ("Andrés Villalba, consejero delegado de Plazuela", "Nuestros clientes reservan el martes desde el móvil para el jueves. Un resort vende con un año de antelación a un turoperador. Son dos negocios distintos."),
                 ("Responsable de Orvalia Club", "El cuarenta por ciento de nuestros socios vive en Madrid, Barcelona o Valencia, y no les ofrecemos nada entre octubre y mayo."),
                 ("Revenue manager, Plazuela", "Cambiamos los precios cientos de veces al día. Si nos pasan al sistema de los resorts, se irá la mitad de mi equipo."),
                 ("Propietario de seis hoteles de Plazuela", "Un cambio de control necesita mi consentimiento. Mis alquileres están por debajo del mercado. Hablaremos."),
                 ("Consejero independiente", "¿Qué sabemos nosotros de gestionar hoteles urbanos que no sepa el fondo?"),
             ])),
    ],
    questions=[
        dict(pts=1.5, topic="Lógica del crecimiento: Ansoff y crecimiento relacionado",
             stem="¿Qué tipo de crecimiento sería comprar Plazuela, en la matriz de Ansoff y en los términos del curso (integración horizontal, "
                  "diversificación relacionada o no relacionada, desarrollo interno o externo)? Usa el Anexo 1 para dar al menos tres "
                  "argumentos con cifras sobre la lógica estratégica de la operación, y señala su principal duda estratégica.",
             answer=ans(
                 "Primero clasifica el movimiento, después los argumentos a favor con cifras y, por último, la duda que podría hacer errónea "
                 "la clasificación.",
                 ["<b>Clasificación.</b> Mismo sector, comprado en lugar de construido: crecimiento horizontal mediante desarrollo externo. En "
                  "la matriz de Ansoff es desarrollo de mercados (nuevos segmentos: viajes de negocios, eventos, escapadas urbanas; nuevos "
                  "lugares: ciudades y Portugal) con un producto distinto, el hotel urbano, así que está en la frontera con la diversificación "
                  "relacionada: el valor debe venir de recursos compartidos (club de fidelización, compras, distribución, know-how).",
                  "<b>Contraestacionalidad.</b> Plazuela está llena al 79% en noviembre–febrero, cuando los hoteles peninsulares de Orvalia "
                  "están al 48%, y al 66% en julio–agosto, cuando Orvalia está al 92%. Juntas: ingresos de 575 M€, EBITDA de 136 M€; Plazuela "
                  "sería el 28,7% de los ingresos, ganados sobre todo en los meses vacíos de Orvalia.",
                  "<b>Clientes y canales.</b> 1,2 millones de socios del Club, el 40% de ellos en las ciudades donde opera Plazuela. Plazuela "
                  "vende el 40% en directo frente al 25% de Orvalia, y las dos pagan mucho a las OTA (40% y 55% de las noches de habitación), "
                  "así que pasar reservas al canal directo ahorra comisiones.",
                  "<b>Capacidades que le faltan a Orvalia.</b> Revenue management, un sistema de gestión hotelera en la nube y una marca que "
                  "funciona con los menores de 40 años.",
                  "<b>Sin espacio para crecer en casa.</b> Pocos solares en primera línea y plazas turísticas congeladas: el crecimiento tiene "
                  "que venir de otro sitio.",
                  "<b>La duda: ¿hasta qué punto es relacionada?</b> Plazuela vende el 5% a través de turoperadores frente al 35% de Orvalia, "
                  "reserva en el último minuto y atiende a viajeros de negocios. Si de verdad se pueden compartir pocas actividades, la "
                  "operación se comporta como una diversificación no relacionada, en la que el valor solo viene de las capacidades de gestión "
                  "de la matriz, y Orvalia no tiene ninguna en ciudades (consejero independiente)."],
                 "La lógica estratégica es real (estacionalidad, Club, canales), pero descansa en sinergias de ingresos entre dos formas "
                 "distintas de vender una habitación. Con eso hay que contrastar el precio.",
                 work=WORK(
                     STEP("Tamaño del grupo conjunto", "Se suman los ingresos y el EBITDA de Orvalia y Plazuela del Anexo 1, y se ve qué parte "
                          "del grupo sería Plazuela.",
                          f="peso de Plazuela = ingresos de Plazuela ÷ ingresos conjuntos",
                          calc=["ingresos = 410 + 165 = 575 M€",
                                "EBITDA   = 98 + 38 = 136 M€",
                                "peso     = 165 / 575 = 28,7%"],
                          r="Plazuela sería el 28,7% de los ingresos conjuntos."),
                 ))),
        dict(pts=2.0, topic="Sinergias, prima y VAN",
             stem="Clasifica las sinergias del Anexo 2 (de costes, de ingresos, otras). Calcula la prima de adquisición y el valor actual "
                  "neto de las sinergias (después de impuestos, renta perpetua al 10%, con el calendario y los costes de integración). Repite "
                  "el cálculo con un recorte del 50% en las sinergias de ingresos. ¿Está justificada la prima? ¿Cuánto ofrecerías como máximo?",
             answer=ans(
                 "Clasificación, prima, VAN de las sinergias paso a paso en dos escenarios, comparación con la prima y precio máximo (de "
                 "abandono).",
                 ["<b>Clasificación.</b> De costes (economías de escala): compras 4,0 M€, servicios centrales 3,5 M€, comisiones de OTA "
                  "2,5 M€. De ingresos: estancias urbanas del Club, eventos de invierno y viajes de incentivo (6,0 M€). Otras, que no están en "
                  "las cifras: flujos de caja más estables a lo largo del año, diversificación, talento, tecnología y una "
                  "marca más joven.",
                  "<b>Prima de adquisición.</b> 100 M€, un 23,3% sobre el valor independiente.",
                  "<b>Calendario.</b> En el año 1 Orvalia pierde la mitad de las sinergias de costes y todas las de ingresos; ese déficit se "
                  "descuenta un año y se resta de la renta perpetua.",
                  "<b>VAN de las sinergias.</b> 92,5 M€ tras los costes de integración. Frente a una prima de 100 M€, la operación destruye "
                  "7,5 M€ de valor aunque se consigan todas las sinergias.",
                  "<b>Con un recorte del 50% en las sinergias de ingresos</b> (prudente, porque son las menos seguras): el VAN baja a "
                  "72,0 M€ y la operación destruye unos 28 M€.",
                  "<b>Precio máximo (de abandono).</b> Valor independiente + VAN de las sinergias: 522,5 M€ si todo sale bien, 502 M€ en el "
                  "caso prudente y 481,6 M€ solo con las sinergias de costes."],
                 "A 530 M€ la prima no está justificada: paga al vendedor más de lo que valen las sinergias incluso en el mejor caso. Ofrecer "
                 "unos 480 M€ (solo sinergias de costes) y retirarse por encima de 500 M€.",
                 work=WORK(
                     STEP("Prima de adquisición", "La prima es lo que el precio pedido del Anexo 2 paga por encima del valor independiente de "
                          "Plazuela.",
                          f=["prima = precio pedido − valor independiente",
                             "prima % = prima ÷ valor independiente"],
                          calc=["prima   = 530 − 430 = 100 M€",
                                "prima % = 100 / 430 = 23,3%"],
                          r="Orvalia pagaría 100 M€, un 23,3%, por encima del valor independiente."),
                     STEP("Sinergias después de impuestos, como rentas perpetuas", "El Anexo 2 da el EBITDA en régimen de las sinergias; el "
                          "impuesto del 25% deja la caja anual, y una renta perpetua sin crecimiento la convierte en un valor de hoy.",
                          f=["sinergia después de impuestos = EBITDA en régimen × (1 − tipo impositivo)",
                             "valor de una renta perpetua = importe anual ÷ tasa de descuento"],
                          calc=["costes     = 10,0 × (1 − 25%) = 7,5 M€ al año",
                                "ingresos   = 6,0 × (1 − 25%) = 4,5 M€ al año",
                                "",
                                "valor costes    = 7,5 / 0,10 = 75 M€",
                                "valor ingresos  = 4,5 / 0,10 = 45 M€",
                                "valor total     = 75 + 45 = 120 M€"]),
                     STEP("Calendario del año 1", "En el año 1 llega solo la mitad de las sinergias de costes y ninguna de ingresos; la renta "
                          "perpetua suponía el importe completo desde el año 1, así que la caja que falta se descuenta un año y se resta.",
                          f="valor actual del déficit = caja que falta en el año 1 ÷ (1 + tasa de descuento)",
                          calc=["sinergias de costes que faltan = 7,5 × 50% = 3,75 M€",
                                "falta en el año 1             = 3,75 + 4,5 = 8,25 M€",
                                "valor actual del déficit      = 8,25 / 1,10 = 7,5 M€"]),
                     STEP("VAN de las sinergias", "Valor de las sinergias, menos el déficit del año 1, menos los 20 M€ de costes de "
                          "integración pagados al cierre.",
                          f=["VAN = valor de las sinergias − valor actual del déficit − costes de integración",
                             "valor creado o destruido = VAN − prima"],
                          calc=["VAN       = 120 − 7,5 − 20 = 92,5 M€",
                                "resultado = 92,5 − 100 = −7,5 M€"],
                          r="VAN de 92,5 M€ frente a una prima de 100 M€: 7,5 M€ de valor destruido aunque se consigan todas las sinergias."),
                     STEP("Con un recorte del 50% en las sinergias de ingresos", "Las sinergias de ingresos son las menos seguras, así que se "
                          "reducen a la mitad: cambian la renta perpetua y el déficit del año 1.",
                          calc=["ingresos al año    = 4,5 × 50% = 2,25 M€",
                                "valor ingresos     = 2,25 / 0,10 = 22,5 M€",
                                "déficit del año 1  = 3,75 + 2,25 = 6,0 M€",
                                "valor actual       = 6,0 / 1,10 = 5,5 M€",
                                "VAN                = 75 + 22,5 − 5,5 − 20 = 72,0 M€",
                                "resultado          = 72,0 − 100 = −28,0 M€"],
                          r="VAN de 72,0 M€: la operación destruye unos 28 M€."),
                     STEP("Precio máximo (de abandono)", "Lo máximo que Orvalia puede pagar sin destruir valor es el valor independiente más el "
                          "VAN de las sinergias que espera conseguir. El caso cauto cuenta solo las sinergias de costes.",
                          f="precio máximo = valor independiente + VAN de las sinergias",
                          calc=["todas las sinergias = 430 + 92,5 = 522,5 M€",
                                "recorte del 50%     = 430 + 72,0 = 502,0 M€",
                                "",
                                "valor actual del déficit = 3,75 / 1,10 = 3,41 M€",
                                "VAN, solo costes   = 75 − 3,41 − 20 = 51,6 M€",
                                "precio solo costes = 430 + 51,6 = 481,6 M€"],
                          r="Precio máximo entre 500 y 522 M€; ofrecer unos 480 M€ solo con las sinergias de costes."),
                 ))),
        dict(pts=1.0, topic="Múltiplo de valoración y apalancamiento",
             stem="Con los Anexos 1 y 2, calcula el múltiplo EV/EBITDA del precio pedido y del valor independiente y compáralos con las "
                  "operaciones recientes. Después calcula el apalancamiento de Orvalia tras la operación y su margen frente al covenant. ¿Qué "
                  "implica para la oferta?",
             answer=ans(
                 "Dos múltiplos, comparación con el rango del mercado, apalancamiento y margen, implicación.",
                 ["<b>Múltiplos.</b> El precio pedido es 13,9x EBITDA y el valor independiente 11,3x, frente a 11,0x–12,5x de las "
                  "operaciones recientes. El precio pedido está por encima del máximo del rango, que valdría 475 M€.",
                  "<b>Apalancamiento tras la operación.</b> Una deuda neta de 530 M€ sobre un EBITDA de 136 M€ es 3,9x, frente a "
                  "un covenant de 4,0x.",
                  "<b>Margen.</b> El covenant permite 544 M€ de deuda neta: solo 14 M€ de margen. Dicho de otro modo, el EBITDA "
                  "solo podría caer 3,5 M€, un 2,6%, antes de romper el covenant: un mal verano, "
                  "como dice la directora financiera."],
                 "A 530 M€ la oferta es cara por múltiplos y peligrosa por deuda. Harían falta un precio más bajo, más capital o una venta con "
                 "arrendamiento posterior de algunos de los cinco hoteles en propiedad de Plazuela para mantener el "
                 "apalancamiento cerca de 3,5x.",
                 work=WORK(
                     STEP("Múltiplos EV/EBITDA", "Se divide el precio pedido y el valor independiente del Anexo 2 entre el EBITDA de Plazuela "
                          "del Anexo 1, y se compara con el 11,0x–12,5x de las operaciones recientes.",
                          f="EV/EBITDA = valor de empresa ÷ EBITDA",
                          calc=["precio pedido      = 530 / 38 = 13,9x",
                                "valor independiente = 430 / 38 = 11,3x",
                                "máximo del rango   = 12,5 × 38 = 475 M€"],
                          r="El precio pedido está por encima del máximo del mercado, que daría 475 M€."),
                     STEP("Apalancamiento tras la operación", "La operación suma 350 M€ de deuda bancaria nueva a la deuda neta de 180 M€ de "
                          "Orvalia y el EBITDA de Plazuela al de Orvalia.",
                          f="apalancamiento = deuda neta ÷ EBITDA",
                          calc=["deuda neta      = 180 + 350 = 530 M€",
                                "EBITDA          = 98 + 38 = 136 M€",
                                "apalancamiento  = 530 / 136 = 3,9x"],
                          r="Apalancamiento de 3,9x frente a un covenant de 4,0x."),
                     STEP("Margen frente al covenant", "Cuánta deuda más permite el covenant y cuánto puede caer el EBITDA antes de "
                          "incumplirlo.",
                          f=["deuda neta máxima = covenant × EBITDA",
                             "EBITDA mínimo = deuda neta ÷ covenant"],
                          calc=["deuda neta máxima = 4,0 × 136 = 544 M€",
                                "margen            = 544 − 530 = 14 M€",
                                "EBITDA mínimo     = 530 / 4,0 = 132,5 M€",
                                "caída posible     = 136 − 132,5 = 3,5 M€",
                                "caída en %        = 3,5 / 136 = 2,6%"],
                          r="Solo 14 M€ de margen de deuda: el EBITDA puede caer apenas un 2,6% antes de romper el covenant."),
                 ))),
        dict(pts=1.5, topic="Riesgos de integración",
             stem="Identifica los principales riesgos de integración de la operación (financieros, legales, operativos, culturales y de "
                  "personas, de clientes y marca, de competidores) con evidencias del caso, y propón cómo reducir cada uno en los primeros "
                  "100 días.",
             answer=ans(
                 "Una línea por familia de riesgos con la evidencia y la mitigación; después, el enfoque de integración en una frase.",
                 ["<b>Financieros.</b> Pagar más de lo que valen las sinergias (pregunta 2) y un apalancamiento de 3,9x (pregunta 3). "
                  "Mitigación: precio máximo, más capital, seguimiento trimestral de las sinergias frente al plan.",
                  "<b>Legales.</b> Seis alquileres con cláusulas de cambio de control y propietarios con rentas por debajo del mercado que "
                  "pedirán más. Mitigación: hacer del consentimiento de los propietarios una condición antes de firmar e incluir en el precio "
                  "de la oferta cualquier subida de renta.",
                  "<b>Operativos.</b> Dos sistemas de gestión hotelera y de revenue management; el de Plazuela es más nuevo. Mitigación: "
                  "mantener los sistemas de Plazuela y llevar hacia ellos el canal directo de Orvalia, no al revés.",
                  "<b>Culturales y de personas.</b> Una cultura familiar de resorts frente a una cadena urbana gestionada por un fondo; el "
                  "consejero delegado y 14 directores de hotel solo están atados durante 18 meses; el equipo de revenue amenaza con irse. "
                  "Mitigación: planes de retención de 36 meses ligados a objetivos de sinergias, Villalba al frente de la división urbana, "
                  "ningún traslado forzoso a los procesos de los resorts.",
                  "<b>Clientes y marca.</b> Cambiar el nombre de una marca lifestyle que gusta a los menores de 40 años podría hacer que se "
                  "fueran; las OTA pueden bajar a Plazuela en sus rankings si las reservas pasan al canal directo. Mitigación: mantener la "
                  "marca Plazuela, vincularla a Orvalia Club, mover los canales poco a poco.",
                  "<b>Competidores.</b> Un rival que puja (riesgo de pagar de más: la maldición del ganador) y cadenas urbanas que reaccionan "
                  "con ofertas a los clientes corporativos de Plazuela. Mitigación: disciplina en el precio; llamadas tempranas a las "
                  "principales cuentas corporativas."],
                 "Integrar el back office (compras, servicios centrales, fidelización) y preservar el front office (marca, revenue "
                 "management, directores de hotel) bajo una oficina de integración que informe al consejo cada mes.")),
        dict(pts=0.5, topic="Teoría: prima de adquisición",
             stem="¿Qué afirmación sobre las primas de adquisición es correcta?",
             opts=[("Una prima está justificada siempre que la empresa objetivo esté bien gestionada y tenga una marca fuerte.", False),
                   ("Una prima solo está justificada si el valor actual de las sinergias, neto de los costes de integración, es al menos igual "
                    "a la prima; como las primas superan a menudo el 30% y la mayoría de las adquisiciones destruyen valor para el comprador, "
                    "este debe fijar un precio máximo antes de pujar.", True),
                   ("Las sinergias de ingresos son más seguras que las de costes, así que deben soportar la mayor parte de la prima.", False),
                   ("La prima es la diferencia entre el precio pagado y el valor contable de los activos de la empresa objetivo.", False)],
             why="Los accionistas del comprador solo ganan si las sinergias que este crea valen más de lo que paga por encima del valor "
                 "independiente. Que la empresa esté bien gestionada ya está recogido en el valor independiente; las sinergias de ingresos son "
                 "las menos seguras; y la prima se mide frente al valor independiente (o al valor de mercado antes de la oferta), no frente "
                 "al valor contable."),
        dict(pts=1.5, topic="Alternativas: alianza o crecimiento orgánico",
             stem="Compara la adquisición con la alianza y con el crecimiento orgánico (Anexo 2) en control, rapidez, capital, riesgo, "
                  "reversibilidad y EBITDA por euro invertido. ¿En qué condiciones sería cada una la mejor opción?",
             answer=ans(
                 "Una comparación breve con cifras y, después, la condición en la que gana cada opción.",
                 ["<b>Adquisición.</b> 550 M€ por 54 M€ de EBITDA en régimen (10,2 veces), en unos "
                  "dos años. Control total, reversibilidad baja, el riesgo más alto (precio, deuda, integración).",
                  "<b>Alianza estratégica.</b> Un contrato comercial a largo plazo: 2,5 M€ al año sin capital, en un año, "
                  "totalmente reversible, poco control. Pone a prueba casi sin coste el supuesto más arriesgado de la operación: las sinergias "
                  "de ingresos de los socios del Club y de los eventos.",
                  "<b>Crecimiento orgánico (desarrollo interno).</b> 60 M€ por 12 M€ de EBITDA (5,0 veces), lo más barato por euro, pero solo "
                  "a partir de 2032, y necesita un know-how urbano que Orvalia no tiene; los alquileres la atan durante 15–20 años. Sin "
                  "repartir beneficios ni fusionar culturas, como señala el curso, pero lento.",
                  "<b>Cuándo gana cada una.</b> Adquisición: solo a un precio por debajo del precio máximo (unos 500 M€) y reteniendo al "
                  "equipo de Plazuela. Alianza: cuando el encaje es incierto, como ahora, o el precio es demasiado alto. Orgánico: una vez que "
                  "Orvalia haya aprendido el negocio urbano, por ejemplo tras dos o tres años de alianza."],
                 "Si el precio se queda en 530 M€, el mejor camino es la alianza ahora y el crecimiento orgánico después, abriendo primero en "
                 "Madrid y Valencia, donde viven muchos socios del Club.",
                 work=WORK(
                     STEP("Capital por euro de EBITDA", "Para cada opción, el capital necesario y el EBITDA que añade en régimen (Anexo 2); el "
                          "cociente muestra lo que cuesta cada euro de EBITDA.",
                          f="capital por euro de EBITDA = capital necesario ÷ EBITDA añadido",
                          calc=["capital de la adquisición = 530 + 20 = 550 M€",
                                "EBITDA de la adquisición  = 38 + 16 = 54 M€",
                                "cociente adquisición      = 550 / 54 = 10,2x",
                                "",
                                "EBITDA de la alianza      = 3,0 − 0,5 = 2,5 M€ al año, sin capital",
                                "",
                                "EBITDA orgánico           = 6 × 2,0 = 12 M€",
                                "cociente orgánico         = 60 / 12 = 5,0x"],
                          r="El crecimiento orgánico es lo más barato por euro (5,0x) pero llega en 2032; la alianza no necesita capital; la "
                            "adquisición cuesta 10,2x."),
                 ))),
        dict(pts=2.0, topic="Pregunta integradora",
             stem="Eres Nuria Sempere. Redacta la recomendación para el consejo antes de la oferta vinculante del 31 de enero de 2027: pujar "
                  "o no, a qué precio máximo y con qué condiciones; cómo financiarías e integrarías Plazuela si Orvalia gana; y qué debería "
                  "hacer Orvalia si pierde o se retira.",
             answer=ans(
                 "Decisión y precio, condiciones, financiación, modelo de integración con indicadores, plan B. Usa las cifras de las "
                 "preguntas 2 y 3.",
                 ["<b>Decisión.</b> Pujar, con disciplina: primera oferta de 480 M€ (430 + 51,6 del valor de las sinergias de costes), precio "
                  "máximo de 500 M€ (el valor prudente de las sinergias, 72,0, da 502). No seguir al rival por encima de esa cifra: a 530 M€ "
                  "Orvalia destruiría entre 7,5 y 28 M€.",
                  "<b>Condiciones.</b> Consentimiento de los propietarios de los seis alquileres; retención de Villalba y del equipo de "
                  "revenue durante 36 meses; Plazuela mantiene su marca y sus sistemas.",
                  "<b>Financiación.</b> A 500 M€ con los mismos 180 M€ de capital, la deuda es de 320 M€ y el apalancamiento de "
                  "3,7x, por debajo de 4,0x y con margen para una mala temporada; un sale and leaseback de algunos hoteles en "
                  "propiedad daría más margen.",
                  "<b>Integración.</b> Plazuela como división urbana, dirigida por su consejero delegado; integrar compras, servicios "
                  "centrales, el Club y la venta de eventos; una oficina de integración que siga las sinergias cada trimestre. Indicadores: "
                  "sinergias de costes conseguidas (5 M€ en el año 1, la mitad del nivel en régimen), ocupación invernal de los resorts "
                  "peninsulares (48% → 55%), peso de la reserva directa, estancias urbanas de los socios del Club, retención de los directores "
                  "de hotel, apalancamiento (≤ 3,75x).",
                  "<b>Plan B si Orvalia pierde o se retira.</b> Una alianza comercial con una cadena urbana (quizá con el nuevo dueño de "
                  "Plazuela) por 2,5 M€ al año sin capital, y un piloto de «Orvalia City» con dos hoteles en alquiler en Madrid y Valencia."],
                 "Pujar hasta 500 M€ y ni un euro más: la lógica estratégica es sólida, pero a 530 M€ Orvalia pagaría al vendedor por "
                 "sinergias que solo Orvalia puede crear.",
                 work=WORK(
                     STEP("Financiación al precio máximo", "A un precio de 500 M€, con los mismos 180 M€ de capital de la sociedad familiar, "
                          "el resto es deuda bancaria nueva; el apalancamiento es la deuda neta entre el EBITDA conjunto del Anexo 1.",
                          f=["deuda nueva = precio − capital",
                             "apalancamiento = (deuda neta de Orvalia + deuda nueva) ÷ EBITDA conjunto"],
                          calc=["deuda nueva     = 500 − 180 = 320 M€",
                                "deuda neta      = 180 + 320 = 500 M€",
                                "apalancamiento  = 500 / 136 = 3,7x"],
                          r="Apalancamiento de 3,7x, por debajo del covenant de 4,0x."),
                     STEP("Sinergias de costes del año 1", "El indicador del año 1 es la mitad de las sinergias de costes en régimen del "
                          "Anexo 2.",
                          calc=["objetivo del año 1 = 10,0 × 50% = 5,0 M€"]),
                 ))),
    ],
)


# ======================================================================
# qz-n10  Aceites Valcorza: ¿integrarse, crecer o diversificar?
# ======================================================================
N10 = dict(
    id="qz-n10",
    kind="new",
    order=10,
    title="Aceites Valcorza: ¿integrarse, crecer o diversificar?",
    toc="Aceites Valcorza",
    top=[7, 6],
    meta="Estrategia corporativa y ciclo de vida del sector, 10 puntos, unas 3 horas",
    card=dict(sector="Aceite de oliva", type="Estrategia corporativa y ciclo de vida",
              brief="Una envasadora familiar de aceite de Jaén, con más de la mitad del volumen en marca blanca, quedó expuesta cuando la sequía disparó el precio a granel.",
              ask="¿Comprar olivar o firmar contratos con cooperativas, y dónde crecer?"),
    source=SOURCE,
    context=[
        sec(1, "Una envasadora en Jaén",
            "Aceites Valcorza nació en 1962 de la mano de Manuel Valcorza como comerciante de aceite de oliva a granel y se convirtió en "
            "envasadora con marca propia en los años ochenta. Hoy compra aceite a granel a unas 40 almazaras cooperativas de Jaén y Córdoba, "
            "lo mezcla, refina una parte y lo envasa en su planta cerca de Jaén. En 2026 vendió 62.000 toneladas, con unos ingresos de "
            "310 M€, un EBITDA de 17,0 M€ (el 5,5% de los ingresos) y 410 empleados. Tiene cuatro negocios (Anexo 2): la marca Valcorza en "
            "los supermercados españoles, muy conocida en Andalucía y Madrid; aceite de marca blanca para dos de las mayores cadenas de "
            "supermercados de España, que supone el 55% de su volumen; aceite de oliva virgen extra (AOVE) de marca exportado a Estados "
            "Unidos, México y China; y ventas a granel y subproductos. El consejero delegado es Manuel Valcorza, hijo del fundador, de 61 "
            "años. Su hija Inés, de 34, dirige la exportación y se espera que le suceda; el director financiero, Rafael Moya, viene de una "
            "multinacional de alimentación."),
        sec(2, "Dos años de sequía",
            "En 2023 y 2024 la sequía redujo a la mitad la cosecha española de aceituna. El precio del AOVE a granel en origen, 2,4 €/kg en "
            "2019, llegó a 7,9 €/kg en 2024 (Anexo 1). Valcorza compra el 85% de su aceite en el mercado al contado, así que pagó los "
            "nuevos precios de inmediato, pero sus contratos de marca blanca solo revisaban los precios cada trimestre y los supermercados se "
            "resistían a cada subida. El EBITDA cayó a 4 M€ en 2024, Valcorza perdió un concurso de marca blanca y muchos hogares se pasaron "
            "al aceite de girasol. En 2026 el precio había vuelto a 4,1 €/kg y los volúmenes se habían recuperado en parte, pero la familia "
            "había aprendido que el riesgo de suministro y de precio es el núcleo de su negocio. La exportación dejó una segunda lección: los "
            "importadores estadounidenses piden aceite de una sola finca, trazable hasta el olivar y la cosecha, algo que Valcorza, que compra "
            "a 40 cooperativas, tiene difícil garantizar."),
        sec(3, "Un mercado maduro en casa, crecimiento fuera",
            "Los hogares españoles compran menos aceite de oliva que antes, y los supermercados venden una parte creciente con su propia "
            "marca. Las ventas de marca de Valcorza en España caen un 4% al año, su marca blanca crece un 1% y sus exportaciones un 14%. "
            "Mientras tanto aparecen nuevos usos de la aceituna: los extractos de hoja de olivo y de residuos de almazara se venden en "
            "farmacias como cosméticos y complementos alimenticios (nutracéuticos), un mercado pequeño que crece deprisa en España. Las dos "
            "cadenas de supermercados que compran la marca blanca de Valcorza negocian con dureza: pueden cambiar a varios otros envasadores, "
            "deciden qué marcas tienen espacio en el lineal y en 2024 obligaron a Valcorza a absorber la mayor parte de la subida del precio "
            "durante un trimestre entero."),
        sec(4, "Propuestas sobre la mesa",
            "Dos propuestas tratan del suministro (Anexo 3). Manuel quiere comprar por 52 M€ una finca de 2.400 hectáreas de olivar en seto "
            "de regadío, con almazara propia, cerca de Úbeda: «un Valcorza debe tener olivos». En plena producción daría 14.000 toneladas de "
            "aceite al año a un coste total de 3,9 €/kg. Inés prefiere contratos a cinco años con cuatro cooperativas de segundo grado por "
            "25.000 toneladas al año, a precio de mercado pero dentro de un suelo y un techo, con una prima por aceite trazable y un equipo de "
            "agrónomos de Valcorza trabajando con los agricultores. Otras cinco propuestas tratan del crecimiento: un concurso de marca blanca "
            "con una tercera cadena de supermercados, una marca premium de AOVE en Estados Unidos, nuevos formatos en España, cosméticos y "
            "nutracéuticos a base de aceituna, y un parque solar de 40 MW en terrenos de la familia, propuesto por el hermano de Manuel, que "
            "se sienta en el consejo. El director financiero recuerda a todos que la deuda neta es de 40 M€ y que los bancos no prestarán más "
            "allá de 3,5 veces el EBITDA."),
        sec(5, "La decisión",
            "El consejo familiar (Manuel, su hermano, Inés, el director financiero y un consejero independiente) se reúne en febrero de 2027. "
            "Manuel ha pedido a Inés que prepare el plan: cómo asegurar el suministro, dónde crecer y qué hacer con la marca blanca."),
    ],
    exhibits=[
        dict(title="Anexo 1. Datos de mercado (simplificados)",
             html=tbl(["", "2019", "2022", "2024", "2026"], [
                 ("Consumo de aceite de oliva de los hogares españoles (miles de t)", "400", "390", "300", "345"),
                 ("Cuota de la marca blanca en el aceite de oliva vendido en los supermercados españoles", "52%", "58%", "63%", "61%"),
                 ("Importaciones de aceite de oliva de EE. UU., índice (2019 = 100)", "100", "118", "112", "131"),
                 ("Exportaciones mundiales de AOVE envasado, índice (2019 = 100)", "100", "121", "118", "140"),
                 ("Cosméticos y nutracéuticos a base de aceituna vendidos en España (M€)", "40", "62", "85", "110"),
             ]) +
             tbl(["Precio del AOVE a granel en origen (€/kg)", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "Media"], [
                 ("Media anual", "2,4", "2,6", "3,1", "3,6", "6,2", "7,9", "5,3", "4,1", "4,4"),
             ])),
        dict(title="Anexo 2. Valcorza por negocio, 2026",
             html=tbl(["Negocio", "Volumen (miles de t)", "Ingresos (M€)", "Margen bruto", "Beneficio bruto (M€)", "Crecimiento del volumen 2024–2026 (anual)"], [
                 ("Aceite de marca, España", "16", "96", "18%", "17,3", "−4%"),
                 ("Marca blanca, España", "34", "150", "6%", "9,0", "+1%"),
                 ("Exportación de AOVE de marca (EE. UU., México, China)", "8", "56", "26%", "14,6", "+14%"),
                 ("Granel y subproductos", "4", "8", "9%", "0,7", "0%"),
                 ("<b>Total</b>", "<b>62</b>", "<b>310</b>", "<b>13,4%</b>", "<b>41,6</b>", ""),
             ]) +
             "<p>Gastos generales (ventas, marketing, estructura): 24,6 M€. EBITDA: 17,0 M€. Deuda neta: 40 M€. Límite de los bancos: deuda "
             "neta de 3,5 veces el EBITDA. El 85% del aceite se compra en el mercado spot a unas 40 cooperativas.</p>"),
        dict(title="Anexo 3. Opciones de suministro y de crecimiento",
             html=tbl(["Opción de suministro", "A. Comprar una finca de olivar con almazara", "B. Contratos a cinco años con cuatro cooperativas"], [
                 ("Inversión (M€)", "52", "ninguna; 1,2 M€ al año para agrónomos y software de trazabilidad"),
                 ("Volumen cubierto", "14.000 t al año en plena producción (2029)", "25.000 t al año desde 2027"),
                 ("Coste o precio del aceite", "coste total de producción de 3,9 €/kg", "precio de mercado en origen con un suelo de 3,2 €/kg y un techo de 5,6 €/kg, más una prima de calidad de 0,10 €/kg"),
                 ("Calidad y trazabilidad", "total", "alta (agrónomos de Valcorza en los olivares)"),
                 ("Flexibilidad", "baja: los olivos duran 50 años; los derechos de agua se redujeron a la mitad en 2023", "media: se renegocia cada cinco años"),
             ], num=set()) +
             tbl(["Opción de crecimiento", "Inversión (M€)", "Ingresos adicionales en 2029 (M€)", "Margen bruto", "Notas"], [
                 ("G0. Concurso de marca blanca con una tercera cadena de supermercados", "0", "55", "5%", "contrato a tres años, precio revisado cada trimestre"),
                 ("G1. Marca premium de AOVE en Estados Unidos", "9 (2027–2029, 3 M€ al año)", "40", "26%", "oficina de importación propia y un distribuidor nacional"),
                 ("G2. Nuevos formatos en España: spray, aromatizados, ecológicos, monodosis para hoteles", "3", "12", "22%", "canales actuales de supermercados y hoteles"),
                 ("G3. Cosméticos y nutracéuticos a base de aceituna", "6", "10", "45%", "canal farmacia, nueva regulación e I+D"),
                 ("G4. Parque solar de 40 MW en terrenos de la familia", "28", "–", "–", "2,4 M€ de caja al año; sin relación con el aceite"),
             ], num={1, 2, 3})),
    ],
    questions=[
        dict(pts=1.5, topic="Ciclo de vida del sector",
             stem="Usa el ciclo de vida del sector (emergente, crecimiento, madurez, declive) para situar los mercados de Valcorza, con "
                  "evidencias de los Anexos 1 y 2 (calcula las tasas de crecimiento). ¿Qué estrategia pide cada etapa y qué implica para la "
                  "cartera de Valcorza?",
             answer=ans(
                 "Una línea por mercado con su tasa de crecimiento y su etapa, la estrategia que pide esa etapa y, después, la conclusión "
                 "sobre la cartera.",
                 ["<b>Aceite de oliva en España: madurez que se desliza hacia el declive.</b> El consumo de los hogares cae un 13,8% "
                  "de 2019 a 2026, alrededor del 2,1% al año; la marca blanca sube del 52% al 61% del volumen de los supermercados "
                  "(commoditización); la marca de Valcorza, −4% al año. Estrategia: eficiencia, defender un segmento o nicho rentable, cosechar "
                  "lo que no compensa. En el declive, las opciones del curso son liderazgo, nicho, cosecha o desinversión.",
                  "<b>AOVE de marca en el exterior: crecimiento.</b> Índice de importaciones de EE. UU. 131, alrededor del 3,9% al año; "
                  "exportaciones mundiales de AOVE envasado 140, alrededor del 4,9% al año; exportaciones de Valcorza +14% al año. Estrategia: "
                  "invertir en marca, distribución y suministro trazable para ganar cuota mientras el mercado crece.",
                  "<b>Cosméticos y nutracéuticos de la aceituna: de la fase emergente al primer crecimiento.</b> De 40 M€ a 110 M€ "
                  "en siete años, alrededor del 15,5% al año, desde una base pequeña. Estrategia: apuestas pequeñas, aprender, "
                  "buscar socios; el diseño dominante y el canal aún no están definidos.",
                  "<b>Granel y subproductos: commodity madura</b> (crecimiento del 0%, margen del 9%).",
                  "<b>Cartera.</b> Los negocios nacionales maduros generan la caja (marca en España: 17,3 M€ de beneficio bruto), el negocio "
                  "en crecimiento gana el mejor margen (exportación, 26%) y la marca blanca es el 48% de los ingresos, pero solo "
                  "el 22% del beneficio bruto."],
                 "Usar la caja de la marca española madura para financiar la exportación, tratar la marca blanca como un negocio que cosechar "
                 "o al que subir el precio, y entrar en cosmética solo con una apuesta pequeña.",
                 work=WORK(
                     STEP("Crecimiento de los mercados", "En qué punto del ciclo de vida está cada mercado. El consumo de los hogares y el "
                          "mercado de cosmética salen del Anexo 1 (de 2019 a 2026, siete años); los índices de EE. UU. y del mundo parten de "
                          "100 en 2019.",
                          f=["variación = valor 2026 ÷ valor 2019 − 1",
                             "tasa anual = (valor 2026 ÷ valor 2019) elevado a 1/7, menos 1"],
                          calc=["consumo en España      = 345 / 400 − 1 = −13,8%",
                                "   por año            = −2,1%",
                                "importaciones EE. UU. = 131 / 100 = 1,31; por año +3,9%",
                                "export. mundiales     = 140 / 100 = 1,40; por año +4,9%",
                                "cosmética de oliva    = 110 / 40 = 2,75; por año +15,5%"],
                          r="España es un mercado maduro y a la baja; la exportación y el mercado de EE. UU. crecen; la cosmética es "
                            "pequeña y crece deprisa."),
                     STEP("Peso de la marca blanca", "Qué parte de los ingresos y del beneficio bruto de Valcorza viene de la marca blanca "
                          "(Anexo 2).",
                          f="peso = marca blanca ÷ total",
                          calc=["peso en ingresos           = 150 / 310 = 48%",
                                "peso en beneficio bruto    = 9,0 / 41,6 = 22%"],
                          r="La marca blanca es casi la mitad de los ingresos, pero una quinta parte del beneficio bruto."),
                 ))),
        dict(pts=2.0, topic="Integración vertical y costes de transacción",
             stem="Explica el enfoque de costes de transacción de la integración vertical. Úsalo para evaluar las opciones A (comprar la "
                  "finca) y B (contratos a largo plazo): para A calcula el ahorro anual al precio medio de 2019–2026, el plazo de recuperación "
                  "y el resultado en un año barato (2019) y en uno caro (2024); para B calcula su coste anual y el efecto del techo "
                  "en 2024 y del suelo en 2019. ¿Qué compra de verdad Valcorza con cada opción y puede permitírsela?",
             answer=ans(
                 "La teoría en tres líneas, la opción A con cifras, la opción B con cifras y, después, la comparación (qué se compra, con qué "
                 "riesgo, con qué deuda).",
                 ["<b>Enfoque de costes de transacción.</b> Toda transacción de mercado tiene costes: buscar, negociar, contratar, supervisar, "
                  "hacer cumplir y hacer inversiones específicas para el socio. Una empresa debe integrarse cuando estos costes superan los "
                  "costes administrativos internos de hacer ella misma la actividad (Ct &gt; Cadm), algo probable cuando el activo es "
                  "específico, la incertidumbre es alta y las transacciones son frecuentes. Los contratos a largo plazo y las alianzas son "
                  "híbridos intermedios.",
                  "<b>A: ahorro.</b> Al precio medio la finca ahorra 7,0 M€ al año y se recupera en 7,4 años. Cubre el 23% de las "
                  "necesidades.",
                  "<b>A: volatilidad.</b> En 2019 el aceite propio habría costado 21,0 M€ más que "
                  "comprarlo; en 2024 habría ahorrado 56,0 M€. Y una sequía también golpea a los olivos "
                  "propios de Valcorza (los derechos de agua se redujeron a la mitad en 2023).",
                  "<b>A: capacidad para asumirla.</b> La deuda neta sería de 92 M€ frente a un EBITDA de 17,0 M€, es decir, 5,4x, por "
                  "encima del 3,5x de los bancos. Además, la agricultura es una capacidad nueva con costes administrativos altos, y unos olivos de 50 años son el "
                  "activo más específico y menos reversible que cabe imaginar.",
                  "<b>B: coste.</b> 3,7 M€ al año (prima de calidad más agrónomos y software). Cubre "
                  "el 40% de las necesidades, sin capital.",
                  "<b>B: efecto.</b> En 2024 el techo habría ahorrado 57,5 M€; en 2019 el suelo habría costado "
                  "20,0 M€. En 2019–2026 el techo ahorra 2,9 €/kg y el suelo cuesta "
                  "1,5 €/kg: un neto de 1,4 €/kg en ocho años, unos 4,4 M€ al año sobre 25.000 t, más o menos lo que cuesta B.",
                  "<b>Qué compra cada opción.</b> Las dos son un seguro frente al riesgo de precio y de suministro, no un motor de beneficios. "
                  "A compra propiedad y rigidez con una deuda que Valcorza no puede soportar; B compra una banda de precios, casi el doble de "
                  "volumen y la trazabilidad que necesita la exportación (el activo específico es el aceite trazable de una sola finca, que un "
                  "contrato híbrido con agrónomos puede asegurar)."],
                 "Elegir B ahora. Volver a A más adelante solo como participación minoritaria o empresa mixta con una almazara "
                 "cooperativa, nunca con una deuda por encima de 3,5x.",
                 work=WORK(
                     STEP("Opción A: ahorro y recuperación", "Lo que ahorra al año ser dueño de la finca frente a comprar al precio medio de "
                          "2019–2026 (Anexo 1), cuánto tarda en volver la inversión de 52 M€ y qué parte de las 62.000 t cubre.",
                          f=["ahorro por kg = precio medio de mercado − coste propio por kg",
                             "ahorro al año = ahorro por kg × toneladas ÷ 1.000 (€/kg × t = miles de €)",
                             "plazo de recuperación = inversión ÷ ahorro al año"],
                          calc=["primeros cuatro años      = 2,4 + 2,6 + 3,1 + 3,6 = 11,7",
                                "últimos cuatro años       = 6,2 + 7,9 + 5,3 + 4,1 = 23,5",
                                "precio medio              = (11,7 + 23,5) / 8 = 4,4 €/kg",
                                "ahorro por kg             = 4,4 − 3,9 = 0,5 €/kg",
                                "ahorro al año             = 0,5 × 14.000 / 1.000 = 7,0 M€",
                                "plazo de recuperación     = 52 / 7,0 = 7,4 años",
                                "parte de las necesidades  = 14 / 62 = 23%"],
                          r="A ahorra 7,0 M€ al año de media, se recupera en 7,4 años y cubre el 23% de las necesidades."),
                     STEP("Opción A: año barato y año caro", "La misma comparación con el precio más bajo (2019) y con el máximo (2024): "
                          "una cifra negativa es un coste de ser dueño.",
                          f="resultado = (precio de mercado − coste propio) × toneladas ÷ 1.000",
                          calc=["2019   = (2,4 − 3,9) × 14.000 / 1.000 = −21,0 M€",
                                "2024   = (7,9 − 3,9) × 14.000 / 1.000 = 56,0 M€"],
                          r="Ser dueño pierde 21,0 M€ en un año barato y ahorra 56,0 M€ en uno caro: es un seguro, no un ahorro estable."),
                     STEP("Opción A: capacidad para asumirla", "Deuda neta tras pagar 52 M€ por la finca, sobre el EBITDA, frente al límite "
                          "de 3,5x de los bancos.",
                          f="apalancamiento = (deuda neta + inversión) ÷ EBITDA",
                          calc=["deuda neta         = 40 + 52 = 92 M€",
                                "apalancamiento     = 92 / 17,0 = 5,4x"],
                          r="5,4x supera el 3,5x que aceptan los bancos."),
                     STEP("Opción B: coste anual", "La prima de calidad de 0,10 €/kg sobre 25.000 t, más los 1,2 M€ al año de agrónomos y "
                          "software de trazabilidad (Anexo 3).",
                          f="coste = prima × toneladas ÷ 1.000 + agrónomos y software",
                          calc=["prima                = 0,10 × 25.000 / 1.000 = 2,5 M€",
                                "coste anual          = 2,5 + 1,2 = 3,7 M€",
                                "parte de necesidades = 25 / 62 = 40%"],
                          r="B cuesta 3,7 M€ al año, no necesita capital y cubre el 40% de las necesidades."),
                     STEP("Opción B: efecto del techo y del suelo", "El techo de 5,6 €/kg protege en los años por encima de él y el suelo de "
                          "3,2 €/kg cuesta en los años por debajo. Primero los dos años extremos y después todos los años del Anexo 1.",
                          f=["ahorro del techo = (precio − techo) × toneladas ÷ 1.000",
                             "coste del suelo = (suelo − precio) × toneladas ÷ 1.000"],
                          calc=["techo en 2024        = (7,9 − 5,6) × 25.000 / 1.000 = 57,5 M€",
                                "suelo en 2019        = (3,2 − 2,4) × 25.000 / 1.000 = 20,0 M€",
                                "techo, todos los años = 0,6 + 2,3 = 2,9 €/kg (2023 y 2024)",
                                "suelo, todos los años = 0,8 + 0,6 + 0,1 = 1,5 €/kg (2019 a 2021)",
                                "neto por kg          = 2,9 − 1,5 = 1,4 €/kg en ocho años",
                                "neto por año         = 1,4 / 8 = 0,175 €/kg",
                                "en dinero            = 0,175 × 25.000 / 1.000 = 4,4 M€ al año"],
                          r="El techo y el suelo valen unos 4,4 M€ al año de media, más o menos lo que cuesta B (3,7 M€)."),
                 ))),
        dict(pts=1.5, topic="Matriz de Ansoff",
             stem="Clasifica las cinco opciones de crecimiento del Anexo 3 en la matriz de Ansoff y ordénalas con cifras (beneficio bruto "
                  "añadido al año y por euro invertido). ¿A qué dos darías prioridad y por qué?",
             answer=ans(
                 "Clasifica cada opción, calcula el beneficio bruto y el beneficio bruto por euro, ordena y elige dos.",
                 ["<b>G0, penetración en el mercado:</b> mismo producto, mismo mercado. 2,75 M€ de beneficio bruto sin inversión, "
                  "pero con un margen del 5%, revisión trimestral del precio (el problema de 2024) y más dependencia de los supermercados.",
                  "<b>G1, desarrollo de mercados:</b> mismo producto, mercado nuevo. 10,4 M€ al año por 9 M€: 1,16 € de "
                  "beneficio bruto al año por euro invertido.",
                  "<b>G2, desarrollo de productos:</b> nuevos formatos, mismo mercado. 2,64 M€ por 3 M€: 0,88 € por euro.",
                  "<b>G3, diversificación relacionada:</b> producto nuevo, mercado nuevo (farmacias). 4,5 M€ por 6 M€: 0,75 € por "
                  "euro.",
                  "<b>G4, diversificación no relacionada:</b> 2,4 M€ de caja por 28 M€: 0,09 € por euro, alrededor de una décima parte que "
                  "las demás.",
                  "<b>Orden por rentabilidad:</b> G1 (1,16) &gt; G2 (0,88) &gt; G3 (0,75) &gt; G4 (0,09); G0 no necesita capital, pero añade "
                  "el mayor riesgo por euro de beneficio bruto."],
                 "Priorizar G1 (un mercado en crecimiento, la mayor rentabilidad, y aprovecha la marca y el suministro trazable de la opción "
                 "B) y G2 (barata, defiende la marca española madura a través de los canales actuales). Dejar G3 como piloto posterior; "
                 "rechazar G4.",
                 work=WORK(
                     STEP("Beneficio bruto añadido y rentabilidad por euro", "Para cada opción de crecimiento del Anexo 3: los ingresos "
                          "adicionales en 2029 por su margen bruto y, después, ese beneficio bruto entre la inversión. G0 no necesita "
                          "inversión y G4 se juzga por su caja, no por el beneficio bruto.",
                          f=["beneficio bruto añadido = ingresos adicionales × margen bruto",
                             "rentabilidad por euro = beneficio bruto añadido ÷ inversión"],
                          calc=["G0   = 55 × 5% = 2,75 M€ (sin inversión)",
                                "G1   = 40 × 26% = 10,4 M€;  10,4 / 9 = 1,16 por euro",
                                "G2   = 12 × 22% = 2,64 M€;  2,64 / 3 = 0,88 por euro",
                                "G3   = 10 × 45% = 4,5 M€;   4,5 / 6 = 0,75 por euro",
                                "G4   = 2,4 / 28 = 0,09 por euro (caja al año)"],
                          r="Orden por rentabilidad: G1 (1,16), G2 (0,88), G3 (0,75), G4 (0,09)."),
                 ))),
        dict(pts=1.0, topic="Diversificación relacionada y no relacionada",
             stem="¿Es la cosmética a base de aceituna una diversificación relacionada y el parque solar una no relacionada? Con los "
                  "conceptos del curso (economías de alcance, recursos compartidos, parenting, poder de mercado), explica si alguna de las "
                  "dos puede crear sinergia (1 + 1 &gt; 2) para Valcorza.",
             answer=ans(
                 "Contrasta cada opción con las fuentes de sinergia de la diversificación relacionada y de la no relacionada.",
                 ["<b>Cosmética: relacionada, pero solo en parte.</b> Puede compartir recursos: la materia prima (hojas de olivo y residuos "
                  "de almazara, accesibles a través de las cooperativas de la opción B), la imagen de calidad del olivar andaluz y algo de I+D "
                  "sobre compuestos de la aceituna: economías de alcance. Pero el canal (farmacias), el cliente y la regulación son nuevos, así "
                  "que la sinergia es real pero pequeña; una alianza con un laboratorio cosmético la capturaría con menos riesgo.",
                  "<b>Parque solar: no relacionada.</b> No comparte nada con el aceite: ni clientes, ni canales, ni habilidades, ni poder de "
                  "mercado. En la diversificación no relacionada el valor solo puede venir de la matriz (parenting, reestructuración, gestión "
                  "de la cartera), y Valcorza no sabe de energía. Además consume 28 M€, lo que llevaría la deuda neta a 68 M€, 4,0x el EBITDA, por "
                  "encima del 3,5x de los bancos.",
                  "<b>Conclusión.</b> 1 + 1 &gt; 2 es posible, modestamente, con la cosmética; con la solar, 1 + 1 = 2 en el mejor caso, y la "
                  "familia puede invertir en ella desde su propio holding sin cargar a la empresa."],
                 "Mantener la empresa centrada en el aceite de oliva; si la familia lo desea, que invierta en solar fuera de ella.",
                 work=WORK(
                     STEP("Deuda tras el parque solar", "Deuda neta si la empresa paga los 28 M€ del parque solar, sobre el EBITDA, frente "
                          "al límite de 3,5x de los bancos (Anexo 2).",
                          f="apalancamiento = (deuda neta + inversión) ÷ EBITDA",
                          calc=["deuda neta       = 40 + 28 = 68 M€",
                                "apalancamiento   = 68 / 17,0 = 4,0x"],
                          r="4,0x supera el 3,5x que aceptan los bancos."),
                 ))),
        dict(pts=0.5, topic="Teoría: costes de transacción",
             stem="Desde la perspectiva de los costes de transacción, una empresa debe integrar verticalmente una actividad cuando:",
             opts=[("la actividad forma parte de su cadena de valor.", False),
                   ("los costes de usar el mercado (búsqueda, negociación, contratación, supervisión, inversiones específicas) superan los "
                    "costes administrativos internos de hacerla dentro.", True),
                   ("el proveedor gana un margen mayor que la empresa.", False),
                   ("la empresa tiene caja sobrante para invertir.", False)],
             why="Toda actividad está en alguna cadena de valor, y ni el margen de un proveedor ni la caja sobrante son razones por sí solos. "
                 "La prueba compara las dos formas de organizar la transacción: el mercado cuando Ct &lt; Cadm (el ejemplo del curso de una "
                 "cadena de comida rápida que compra su carne), la jerarquía cuando Ct &gt; Cadm (los fabricantes de coches que fabrican sus "
                 "motores)."),
        dict(pts=1.5, topic="Estrategia competitiva por negocio",
             stem="¿Qué estrategia genérica (liderazgo en costes, diferenciación o enfoque) sigue, o debería seguir, cada negocio de "
                  "Valcorza? ¿Corre Valcorza el riesgo de quedarse atrapada a mitad de camino? Usa el Anexo 2.",
             answer=ans(
                 "Por negocio: la estrategia que necesita y si Valcorza tiene la ventaja para jugarla; después, la prueba de atrapado a "
                 "mitad de camino.",
                 ["<b>Marca blanca: necesita liderazgo en costes.</b> Ingreso por kg de 4,41 € frente a un precio a granel de 4,1 € "
                  "en 2026: unos 0,3 €/kg para cubrir envasado, logística y beneficio. Valcorza no tiene ventaja en costes en el aceite "
                  "(compras spot) y se enfrenta a dos compradores muy poderosos (la marca blanca es el 61% del volumen de los supermercados). "
                  "Margen del 6%: acepta los precios que le imponen.",
                  "<b>Marca en España: diferenciación.</b> 6,0 €/kg, margen del 18%, pero volumen −4% al año en un mercado "
                  "maduro.",
                  "<b>Exportación: diferenciación con enfoque</b> en AOVE premium trazable: 7,0 €/kg, margen del 26%, +14% al "
                  "año. El 18% de los ingresos, pero el 35% del beneficio bruto.",
                  "<b>Granel: commodity</b>, sin más estrategia que vender a precio de mercado.",
                  "<b>Atrapado a mitad de camino.</b> Sí, el riesgo es real: el 55% del volumen es un negocio de costes "
                  "en el que Valcorza no tiene ventaja en costes, gestionado en la misma planta y con las mismas compras spot que una marca "
                  "premium. Las botellas de marca blanca compiten con la propia marca de Valcorza en el mismo lineal, y la crisis de 2024 "
                  "mostró quién carga con el riesgo de precio."],
                 "Hacer de la diferenciación la estrategia: aceite premium y trazable para la marca y la exportación. Mantener la marca "
                 "blanca solo con precios indexados al precio en origen, como volumen para llenar la planta, y dejar que baje por debajo del "
                 "45% del volumen.",
                 work=WORK(
                     STEP("Ingreso por kilo de cada negocio", "El precio medio de venta de cada negocio, para ver cuál es una commodity y "
                          "cuál gana una prima (Anexo 2; ingresos en M€ entre volumen en miles de t dan €/kg).",
                          f="ingreso por kg = ingresos ÷ volumen",
                          calc=["marca blanca        = 150 / 34 = 4,41 €/kg",
                                "marca en España     = 96 / 16 = 6,0 €/kg",
                                "exportación de marca = 56 / 8 = 7,0 €/kg"],
                          r="La exportación se vende a 7,0 €/kg y la marca blanca a 4,41 €/kg, apenas por encima del precio a granel."),
                     STEP("Marca blanca frente al precio a granel", "Lo que queda por kilo tras pagar el precio a granel de 2026, 4,1 €/kg.",
                          f="margen por kg = ingreso por kg − precio a granel",
                          calc=["marca blanca   = 4,41 − 4,1 = 0,31 €/kg"],
                          r="Unos 0,3 €/kg para cubrir envasado, logística y beneficio."),
                     STEP("Peso de la exportación", "La parte de los ingresos y del beneficio bruto que viene de la exportación de marca "
                          "(Anexo 2).",
                          f="peso = exportación ÷ total",
                          calc=["peso en ingresos           = 56 / 310 = 18%",
                                "peso en beneficio bruto    = 14,6 / 41,6 = 35%"],
                          r="La exportación es el 18% de los ingresos, pero el 35% del beneficio bruto."),
                 ))),
        dict(pts=2.0, topic="Pregunta integradora",
             stem="Eres Inés Valcorza. Redacta el plan para el consejo familiar: estrategia de suministro, prioridades de crecimiento con las "
                  "cifras, qué hacer con la marca blanca, el efecto sobre la deuda y los indicadores que seguirás durante tres años.",
             answer=ans(
                 "Suministro, crecimiento, marca blanca, comprobación de la deuda, indicadores; responde al deseo de tu padre de tener "
                 "olivos.",
                 ["<b>Suministro: opción B.</b> El 40% de las necesidades con contratos a cinco años por 3,7 M€ al año, sin capital, con "
                  "aceite trazable para la exportación. Sin compra de la finca: llevaría la deuda a 5,4x. Para responder al deseo de tener "
                  "olivos, ofrecer más adelante una participación minoritaria en una almazara cooperativa o el arrendamiento de una finca "
                  "pequeña, dentro del límite de deuda.",
                  "<b>Crecimiento: G1 + G2.</b> 12 M€ por 13,04 M€ de beneficio bruto adicional al año en 2029; "
                  "exportación de 56 M€ a 96 M€. G3 como piloto con un laboratorio cosmético, sin inversión hasta que demuestre su valor. Nada "
                  "de G4 dentro de la empresa.",
                  "<b>Comprobación de la deuda.</b> En un año de precios tranquilos, los 3,7 M€ de B reducen el EBITDA a "
                  "13,3 M€. Gastar los 12 M€ de golpe daría 3,9x, por encima de 3,5x; así que hay que escalonarlo: los "
                  "3 M€ de G2 y los primeros 3 M€ de G1 en 2027 dan 3,5x, en el límite, y los siguientes tramos de G1 se "
                  "pagan con el nuevo beneficio bruto. Sin el coste de B, los mismos 12 M€ darían 3,1x.",
                  "<b>Marca blanca.</b> Solo contratos con precios indexados al precio en origen; no pujar por G0 con precios trimestrales; "
                  "reducirla del 55% a menos del 45% del volumen a medida que crece la exportación.",
                  "<b>Indicadores 2027–2029.</b> Peso del aceite comprado en el mercado spot (85% → 45%); margen bruto (13,4% → "
                  "16%); ingresos de exportación (56 M€ → 96 M€); peso del beneficio bruto de los negocios en crecimiento (35% → 45%); deuda "
                  "neta / EBITDA (≤ 3,5x)."],
                 "Asegurar el aceite por contrato, crecer fuera con la marca, reducir el negocio de commodity y mantener las ambiciones de la "
                 "familia dentro de la deuda que aceptan los bancos.",
                 work=WORK(
                     STEP("Crecimiento de G1 y G2", "La inversión, el beneficio bruto adicional y la exportación en 2029 si salen las dos "
                          "opciones (Anexo 3; los beneficios brutos son los calculados en la pregunta de Ansoff).",
                          calc=["inversión              = 9 + 3 = 12 M€",
                                "beneficio bruto extra  = 10,4 + 2,64 = 13,04 M€ al año",
                                "exportación en 2029    = 56 + 40 = 96 M€"],
                          r="12 M€ compran 13,04 M€ de beneficio bruto adicional al año y llevan la exportación de 56 M€ a 96 M€."),
                     STEP("Comprobación de la deuda", "Deuda neta sobre EBITDA tras el coste de la opción B, con toda la inversión de golpe y "
                          "después escalonada, frente al límite de 3,5x de los bancos. En un año de precios tranquilos, los 3,7 M€ al año de B "
                          "reducen el EBITDA.",
                          f=["EBITDA tras B = EBITDA − coste de B",
                             "apalancamiento = (deuda neta + inversión) ÷ EBITDA"],
                          calc=["EBITDA tras B           = 17,0 − 3,7 = 13,3 M€",
                                "12 M€ de golpe en 2027  = (40 + 12) / 13,3 = 3,9x",
                                "escalonado, G2 más G1   = 3 + 3 = 6 M€",
                                "apal. escalonado        = (40 + 6) / 13,3 = 3,5x",
                                "sin el coste de B       = (40 + 12) / 17,0 = 3,1x"],
                          r="De golpe da 3,9x, por encima del límite; escalonado, 3,5x, en el límite."),
                     STEP("Compras en el mercado spot tras la opción B", "Parte del aceite que sigue comprándose en el mercado spot cuando B "
                          "cubre el 40% de las necesidades.",
                          calc=["peso del spot   = 85% − 40% = 45%"],
                          r="Las compras spot bajan del 85% al 45%."),
                 ))),
    ],
)


# ======================================================================
# qz-n11  Alcotán Seguros: un plan latinoamericano que no da resultados
# ======================================================================
N11 = dict(
    id="qz-n11",
    kind="new",
    order=11,
    title="Alcotán Seguros: un plan latinoamericano que no da resultados",
    toc="Alcotán Seguros",
    top=[10, 9],
    meta="Implantación y control, 10 puntos, unas 3 horas",
    card=dict(sector="Seguros", type="Implantación y control",
              brief="Una mutua de seguros vallisoletana entró en Colombia, Perú y Panamá con tres modos distintos, y su plan latinoamericano pierde dinero y no cumple sus objetivos.",
              ask="¿Salir, relanzar o concentrarse, y cómo organizar, dirigir y controlar la región?"),
    source=SOURCE,
    context=[
        sec(1, "Una mutua que cruzó el Atlántico",
            "Alcotán Seguros es una mutua de seguros española fundada en Valladolid en 1932 por cooperativas de transporte. No tiene "
            "accionistas: pertenece a sus 1,9 millones de mutualistas, que eligen a la mayor parte de su consejo en su asamblea, y solo "
            "puede aumentar su capital con beneficios retenidos o deuda subordinada. Vende seguros de no vida (automóvil, el 46% de las "
            "primas; hogar, el 28%; pequeña empresa, el 16%; salud, el 10%) a través de 2.600 agentes exclusivos que son el corazón de su "
            "cultura: «el agente es el asesor del cliente». En 2023 emitió 2.000 M€ de primas brutas con 4.100 empleados y un ratio "
            "combinado (siniestros más gastos sobre primas) del 94%. Con el mercado español del automóvil en plena guerra de precios, el "
            "consejero delegado, Ignacio Larrauri, antiguo director financiero, lanzó en 2022 el plan «Alcotán América»: en 2027, el 25% de "
            "las primas debía venir de Latinoamérica."),
        sec(2, "Tres países, tres formas de entrar",
            "<i>Colombia (2023).</i> Alcotán pagó 210 M€ por el 70% de Tequendal Seguros, una aseguradora de Bogotá de automóviles y "
            "pequeñas empresas con 1.100 empleados que vende a través de 900 corredores y agentes independientes. La familia fundadora "
            "conservó el 30% y un puesto en el consejo. En 2025 el supervisor colombiano elevó los requisitos de capital y Alcotán tuvo que "
            "inyectar 60 M€ más. <i>Perú (2024).</i> Alcotán creó una nueva aseguradora con licencia propia y firmó un acuerdo exclusivo de "
            "bancaseguros a diez años con Banco Costandina, un banco mediano con 380 oficinas y 2,4 millones de clientes, que vende el seguro "
            "de hogar de Alcotán y el seguro de vida vinculado a sus préstamos. Alcotán pagó al banco 45 M€ por adelantado por el acceso y le "
            "paga el 28% de las primas como comisión; la nueva aseguradora necesitó 30 M€ de capital. <i>Panamá (2024).</i> Un centro "
            "regional de 40 personas que suscribe grandes riesgos de empresas y reaseguro para Centroamérica, con 12 M€ de capital."),
        sec(3, "Tres años después",
            "En 2026 el plan iba muy por detrás (Anexo 1). Los tres países tuvieron pérdidas técnicas. En Colombia las primas superaron el "
            "plan, pero porque el equipo local había bajado un 12% los precios de automóviles para alcanzar su objetivo; la siniestralidad "
            "subió al 79% y los mejores suscriptores se habían marchado en el año siguiente a la compra. En Perú el personal del banco, "
            "retribuido por préstamos, añadía el seguro de vida vinculado a casi todos los préstamos y apenas vendía seguros de hogar; el 31% "
            "de las pólizas se anularon en su primer año, las reclamaciones ante el supervisor se multiplicaron y en octubre de 2026 el "
            "supervisor abrió una investigación sobre la venta de seguros vinculados a préstamos. Banco Costandina quiere ahora que su "
            "comisión suba al 35% o el derecho a incorporar una segunda aseguradora. Panamá fue pequeño y lento: cada gran riesgo necesitaba "
            "la aprobación del comité de reaseguro de Madrid, que se reúne una vez al mes."),
        sec(4, "Madrid decide",
            "Alcotán está organizada por funciones (actuarial y suscripción, siniestros, la red de agentes, sistemas, finanzas), todas en "
            "Madrid y Valladolid. Un Departamento Internacional de seis personas, dirigido por Pedro Azcona, antiguo responsable de la red de "
            "agentes, depende del director financiero, y los tres directores generales de país dependen de él (Anexo 2). Los productos, las "
            "tarifas, las normas de siniestros, el reaseguro y los sistemas los deciden los comités funcionales de Madrid, así que un producto "
            "nuevo tarda siete u ocho meses en Latinoamérica frente a tres en España. Los directores generales de país se evalúan por el "
            "crecimiento de las primas, el 70% de su bonus; el capital y el ratio combinado no están entre sus objetivos. El informe mensual "
            "al comité de dirección muestra las primas y el número de pólizas, y el consejo de la mutua revisa Latinoamérica una vez al año. "
            "Dos de los tres directores generales de país son expatriados españoles: en Colombia, un antiguo director regional de agencias de "
            "Galicia; en Perú, un actuario de Madrid sin experiencia en banca. El sistema informático central español no puede gestionar la "
            "facturación electrónica de Perú, y Tequendal sigue usando su propio sistema en paralelo. La rotación del personal local es del "
            "19% en Colombia y del 24% en Perú, donde la competencia se lleva a los pocos actuarios locales. El consejero delegado visita la "
            "región dos veces al año."),
        sec(5, "El consejo del 22 de enero de 2027",
            "Los consejeros elegidos por los mutualistas preguntan por qué el excedente de los mutualistas españoles paga las pérdidas de "
            "Lima. Hay tres opciones sobre la mesa: <i>salir</i> (vender el 70% de Tequendal, por el que la familia fundadora ha ofrecido "
            "190 M€, rescindir el acuerdo peruano pagando una penalización de 15 M€, mantener Panamá); <i>relanzar</i> (crear una división "
            "latinoamericana en Bogotá con su propio director general, y tarificación y siniestros locales); o <i>concentrar</i> (mantener "
            "Colombia, renegociar Perú, integrar Panamá en Colombia). Ignacio Larrauri sabe que el consejo no aceptará otro objetivo de "
            "volumen. Debe explicar qué salió mal y cómo organizará, dirigirá y controlará Alcotán su negocio en la región."),
    ],
    exhibits=[
        dict(title="Anexo 1. Resultados por país, 2026",
             html=tbl(["", "España", "Colombia", "Perú", "Panamá"], [
                 ("Primas brutas emitidas 2026, real (M€)", "2.060", "238", "74", "18"),
                 ("Primas brutas emitidas 2026, plan (M€)", "2.050", "220", "160", "40"),
                 ("Siniestralidad (siniestros / primas)", "64%", "79%", "41%", "58%"),
                 ("Ratio de gastos, comisiones incluidas", "30%", "30%", "66%", "45%"),
                 ("Ratio combinado", "94%", "109%", "107%", "103%"),
                 ("Resultado técnico (M€)*", "123,6", "−21,4", "−5,2", "−0,5"),
                 ("Capital invertido 2023–2026 (M€)", "–", "270 (210 de compra + 60 de inyección)", "75 (45 de pago por el acceso + 30 de capital)", "12"),
                 ("Pólizas anuladas en su primer año", "9%", "14%", "31%", "–"),
                 ("Reclamaciones ante el supervisor por 10.000 pólizas", "1,2", "3,5", "9,8", "0,4"),
                 ("Rotación del personal local", "5%", "19%", "24%", "11%"),
                 ("Actuarios y suscriptores locales", "–", "14", "2", "1"),
                 ("Meses para lanzar un producto nuevo", "3", "7", "8", "5"),
                 ("Peso del crecimiento de las primas en el bonus del director general de país", "–", "70%", "70%", "70%"),
             ]) +
             "<p>* Resultado técnico ≈ primas × (100% − ratio combinado); simplificado, antes de los ingresos financieros.</p>"),
        dict(title="Anexo 2. Quién decide qué hoy",
             html="<p>Línea jerárquica: consejo de la mutua → consejero delegado → director financiero → Departamento Internacional "
                  "(6 personas) → directores generales de Colombia, Perú y Panamá.</p>" +
                  tbl(["Decisión", "Quién decide hoy", "Plazo habitual"], [
                      ("Producto nuevo y tarifa", "comité actuarial, Madrid", "7–8 meses"),
                      ("Siniestros de más de 20.000 €", "director de siniestros, Madrid", "3 semanas por siniestro"),
                      ("Reaseguro de grandes riesgos", "comité de reaseguro, Madrid (mensual)", "4–6 semanas"),
                      ("Cambios informáticos", "departamento de sistemas, Madrid (sistema central español)", "siguiente versión anual"),
                      ("Contratación de directivos locales", "director general de país, con la aprobación de RRHH en Madrid", "2–3 meses"),
                      ("Objetivos y bonus de cada país", "director financiero y Departamento Internacional", "anual, según las primas"),
                      ("Relación con Banco Costandina", "Departamento Internacional", "una reunión al trimestre"),
                  ], num=set())),
        dict(title="Anexo 3. Voces de la organización (entrevistas, diciembre de 2026)",
             html=voices([
                 ("Director general de Colombia (expatriado)", "Madrid me dio un objetivo de crecimiento y nada más. Entregué el 108% del plan de primas. Nadie me dijo que la tarifa de automóviles era demasiado barata hasta que llegaron los siniestros."),
                 ("Familia fundadora, Tequendal (30%)", "Compraron una aseguradora colombiana y la dirigen como una sucursal española. Nuestros mejores suscriptores se fueron el primer año."),
                 ("Responsable de bancaseguros, Banco Costandina", "Sus productos están diseñados para agentes que visitan casas. Nuestros clientes compran por teléfono en cinco minutos. Y ustedes tardan ocho meses en cambiar un formulario."),
                 ("Actuario en Lima (dimitió)", "Tarifiqué el seguro de hogar para el riesgo sísmico de Lima con tablas españolas. Me fui."),
                 ("Director actuarial, Madrid", "Aprobamos cada tarifa porque está en juego la solvencia de toda la mutua. Descentralizar la tarificación es descentralizar el riesgo."),
                 ("Pedro Azcona, Departamento Internacional", "Seis personas en Madrid no pueden dirigir tres aseguradoras. Dependo del director financiero, que nos ve como una línea de coste."),
                 ("Consejero elegido por los mutualistas", "Nuestros mutualistas de Valladolid preguntan por qué su excedente paga las pérdidas de Lima."),
             ])),
    ],
    questions=[
        dict(pts=1.0, topic="Estrategia internacional y modos de entrada",
             stem="¿Qué estrategia internacional (global, multidoméstica, transnacional, internacional) ha seguido Alcotán en la práctica y "
                  "cuál piden las presiones del seguro en Latinoamérica? Comenta brevemente los tres modos de entrada.",
             answer=ans(
                 "Sitúa la estrategia seguida con evidencias; después, las presiones (costes frente a adaptación local), la estrategia que "
                 "piden y una línea sobre los modos de entrada.",
                 ["<b>Seguida en la práctica: internacional (replicar el país de origen).</b> Los productos, las tarifas, las normas de "
                  "siniestros, los sistemas y los valores son españoles y se deciden en Madrid; los países ejecutan. Evidencias: tablas "
                  "españolas para el riesgo sísmico de Lima, productos diseñados para agentes, el sistema central español.",
                  "<b>Presiones.</b> La presión por adaptación local es alta: cada país tiene su supervisor y sus normas de capital, riesgos "
                  "locales, canales distintos (corredores en Colombia, un banco en Perú) y normas de protección del consumidor. La presión por "
                  "integrar costes es moderada: el capital, el reaseguro, los modelos de riesgo y las plataformas informáticas ganan con la "
                  "escala.",
                  "<b>La que piden: multidoméstica, con elementos transnacionales.</b> Productos, tarificación, siniestros y canales locales; "
                  "reaseguro, gestión del capital y estándares de riesgo compartidos desde el grupo.",
                  "<b>Modos de entrada.</b> Colombia, adquisición: rápida y con licencia y equipo locales, pero el equipo se fue cuando Madrid "
                  "tomó el control. Perú, nueva aseguradora más una alianza exclusiva: acceso a 2,4 millones de clientes, pero dependencia "
                  "total de un socio con incentivos distintos. Panamá, un pequeño centro creado desde cero: poco riesgo, poco "
                  "impacto."],
                 "Pasar de replicar España a un modelo multidoméstico con límites fijados por el grupo sobre capital y riesgo.")),
        dict(pts=2.0, topic="Las 7S de McKinsey",
             stem="Aplica las 7S de McKinsey a «Alcotán América», con evidencias del caso para cada S. ¿Qué S son duras y cuáles blandas, y "
                  "cuál es el eslabón más débil?",
             answer=ans(
                 "Una línea por S con evidencias; agrupa las duras y las blandas; elige y justifica el eslabón más débil.",
                 ["<b>Estrategia.</b> Un objetivo de volumen (25% de las primas en 2027) sin decir qué tipo de aseguradora quiere ser Alcotán "
                  "en la región; tres modelos distintos a la vez (adquisición, bancaseguros, hub). Resultado: el 13,8% de "
                  "las primas viene de Latinoamérica frente al 17,0% previsto, y hay pérdidas en los tres países.",
                  "<b>Estructura.</b> Funcional y centralizada; un departamento de seis personas bajo el director financiero, sin autoridad "
                  "sobre las funciones que deciden; los productos tardan 7–8 meses frente a 3 en España.",
                  "<b>Sistemas.</b> Bonus ligados en un 70% al crecimiento de las primas; ningún indicador de ratio combinado, capital ni "
                  "conducta; un informe mensual de primas y pólizas; un sistema central español que no puede gestionar la facturación "
                  "peruana; dos sistemas en Colombia.",
                  "<b>Valores compartidos.</b> «El agente es el asesor del cliente» no encaja con un banco que es dueño del cliente; la "
                  "prudencia de una mutua choca con el empuje del crecimiento; los mutualistas cuestionan pagar por Lima.",
                  "<b>Estilo.</b> Centrado en Madrid y lento: el consejero delegado visita la región dos veces al año y el consejo la revisa "
                  "una vez al año.",
                  "<b>Personal.</b> Directores generales expatriados sin experiencia local ni bancaria; rotación del 19% y del 24%; Perú tiene "
                  "2 actuarios locales.",
                  "<b>Habilidades.</b> Alcotán sabe gestionar agentes exclusivos; le faltan bancaseguros, gestión de corredores y tarificación "
                  "de riesgos locales.",
                  "<b>Duras y blandas.</b> Duras: estrategia, estructura, sistemas. Blandas: valores compartidos, estilo, personal, "
                  "habilidades.",
                  "<b>Eslabón más débil: los sistemas.</b> El bonus basado en primas explica los dos grandes fracasos: Colombia llegó al "
                  "108% del plan bajando precios y acabó con un ratio combinado del 109%; Perú empujó el seguro de vida vinculado y "
                  "obtuvo un 31% de anulaciones y 9,8 reclamaciones por 10.000 pólizas, unas 8 veces España."],
                 "Cambiar primero el sistema de control (mueve el comportamiento), después la estructura (marca la velocidad) y luego el "
                 "personal y las habilidades.",
                 work=WORK(
                     STEP("Peso de Latinoamérica en las primas", "Las primas reales de los tres países frente al plan, como parte del total "
                          "del grupo con España (Anexo 1, 2026).",
                          f="peso de Latinoamérica = primas de Latinoamérica ÷ (España + Latinoamérica)",
                          calc=["Latinoamérica real   = 238 + 74 + 18 = 330 M€",
                                "peso real            = 330 / (2.060 + 330) = 13,8%",
                                "Latinoamérica plan   = 220 + 160 + 40 = 420 M€",
                                "peso previsto        = 420 / (2.050 + 420) = 17,0%"],
                          r="Latinoamérica es el 13,8% de las primas frente al 17,0% del plan."),
                     STEP("Colombia frente a su plan de primas", "Cuánto superó Colombia el objetivo de volumen que premiaba el bonus.",
                          f="cumplimiento = primas reales ÷ primas del plan",
                          calc=["Colombia   = 238 / 220 = 108%"],
                          r="El 108% del plan, logrado bajando precios, con un ratio combinado del 109%."),
                     STEP("Reclamaciones de Perú frente a España", "Reclamaciones ante el supervisor por 10.000 pólizas, Perú entre España.",
                          f="proporción = reclamaciones de Perú ÷ reclamaciones de España",
                          calc=["Perú / España   = 9,8 / 1,2 = 8,2 veces"],
                          r="Perú tiene unas 8 veces las reclamaciones de España."),
                 ))),
        dict(pts=1.5, topic="La estructura sigue a la estrategia",
             stem="Explica la idea de que la estructura sigue a la estrategia y la secuencia típica de estructuras a medida que una empresa "
                  "crece y sale al exterior. ¿Es coherente la estructura de Alcotán con su estrategia internacional? Propón la estructura que "
                  "adoptarías, con las líneas jerárquicas y qué se decide de forma central y qué localmente, usando el Anexo 2.",
             answer=ans(
                 "La idea y la secuencia, el diagnóstico del desajuste actual y, después, la propuesta (organigrama en palabras y reparto de "
                 "decisiones).",
                 ["<b>La idea (Chandler).</b> Una nueva estrategia crea nuevas necesidades administrativas; si la estructura no cambia, los "
                  "resultados caen hasta que cambia. Camino típico: simple → funcional → multidivisional u holding a medida que la empresa se "
                  "diversifica → división internacional → estructuras globales (funcional global, por áreas o divisiones multinacionales, "
                  "matricial) a medida que crece el negocio exterior. El cambio no es ni instantáneo ni automático.",
                  "<b>Diagnóstico.</b> Alcotán añadió una división internacional, pero diminuta (6 personas) y enterrada bajo el director "
                  "financiero, mientras todas las decisiones reales siguen en las funciones de Madrid (Anexo 2): tarifas, 7–8 meses; "
                  "siniestros de más de 20.000 €, tres semanas cada uno; reaseguro, una vez al mes; sistemas, una vez al año. Una estrategia "
                  "multidoméstica con una estructura funcional centralizada es un desajuste.",
                  "<b>Propuesta: una división de área latinoamericana.</b> Un director general regional en Bogotá que depende del consejero "
                  "delegado del grupo y se sienta en el comité de dirección; los directores generales de país dependen del director general "
                  "regional; equipos regionales de tarificación actuarial, siniestros, bancaseguros y gestión de corredores, y un equipo de "
                  "adaptación de sistemas.",
                  "<b>Se decide localmente:</b> productos, tarifas dentro del apetito de riesgo, siniestros, canales y socios, contrataciones.",
                  "<b>Lo decide el grupo:</b> el apetito de riesgo y la asignación de capital, el programa de reaseguro, los estándares "
                  "actuariales y la solvencia, la auditoría, la marca. Los directores de riesgos locales dependen funcionalmente (línea de "
                  "puntos) de riesgos del grupo, lo que responde a la preocupación del director actuarial."],
                 "Pasar de una estructura funcional con un pequeño departamento internacional a una división de área con derechos de "
                 "decisión locales dentro de los límites del grupo.")),
        dict(pts=1.5, topic="Sistemas de control y centros de responsabilidad",
             stem="¿Qué tipo de centro de responsabilidad es hoy cada país, a juzgar por cómo se mide, y qué debería ser? Usa el Anexo 1 para "
                  "calcular el resultado técnico y la rentabilidad sobre el capital invertido de cada país, y explica cómo el sistema de "
                  "control empujó a los directivos a comportamientos contrarios a la estrategia.",
             answer=ans(
                 "El tipo actual, las cifras, el tipo que debería ser cada unidad, los comportamientos disfuncionales.",
                 ["<b>Hoy: centros de ingresos.</b> Los países se juzgan por las primas (70% del bonus), no por los costes, los siniestros ni "
                  "el capital.",
                  "<b>Resultado técnico</b> (primas × (100% − ratio combinado)): Colombia −21,4 M€, Perú −5,2 M€, Panamá −0,5 M€; "
                  "Latinoamérica −27,1 M€, frente a +123,6 M€ en España.",
                  "<b>Rentabilidad sobre el capital invertido</b> (resultado técnico / capital): Colombia −7,9%, Perú −6,9%, Panamá "
                  "alrededor del −4%; región −7,6%.",
                  "<b>Qué deberían ser.</b> Colombia y Perú: centros de inversión, juzgados por la rentabilidad del capital que consumen, "
                  "porque el capital es el recurso escaso de una mutua. Panamá: un centro de beneficios.",
                  "<b>Comportamientos contrarios a la estrategia.</b> Colombia bajó los precios un 12% para llegar al 108% del plan de primas "
                  "y perdió 21,4 M€. Perú dejó que el banco empujara el seguro de vida vinculado: 31% de anulaciones, 9,8 reclamaciones por "
                  "10.000 pólizas y una investigación del supervisor. Nadie respondía del capital («el capital es problema de Madrid»). El "
                  "curso lo llama una medida inadecuada: fácil de contar, comportamiento equivocado.",
                  "<b>La petición del banco.</b> Una comisión del 35% añade 7 puntos de gastos, lo que lleva el ratio combinado de Perú al "
                  "114% y su pérdida técnica a 10,4 M€ al año con las primas actuales."],
                 "Convertir los países en centros de inversión con objetivos de ratio combinado y de rentabilidad sobre el capital, más "
                 "indicadores de conducta, y limitar el peso del crecimiento de las primas en los bonus.",
                 work=WORK(
                     STEP("Resultado técnico por país", "Lo que gana cada país con el seguro antes de los ingresos financieros (Anexo 1, "
                          "2026): las primas por la diferencia entre 100% y el ratio combinado.",
                          f="resultado técnico = primas × (100% − ratio combinado)",
                          calc=["España         = 2.060 × (100% − 94%)  = 123,6 M€",
                                "Colombia       = 238 × (100% − 109%)   = −21,4 M€",
                                "Perú           = 74 × (100% − 107%)    = −5,2 M€",
                                "Panamá         = 18 × (100% − 103%)    = −0,5 M€",
                                "Latinoamérica  = −21,4 − 5,2 − 0,5     = −27,1 M€"],
                          r="Latinoamérica pierde 27,1 M€ al año frente a un beneficio de 123,6 M€ en España."),
                     STEP("Rentabilidad sobre el capital invertido", "El resultado técnico entre el capital puesto en cada país (Anexo 1), "
                          "porque el capital es el recurso escaso de una mutua.",
                          f=["rentabilidad sobre el capital = resultado técnico ÷ capital invertido",
                             "capital invertido = compra + inyección, o pago de acceso + capital"],
                          calc=["capital de la región = 270 + 75 + 12 = 357 M€",
                                "Colombia            = −21,4 / 270 = −7,9%",
                                "Perú                = −5,2 / 75 = −6,9%",
                                "Panamá              = −0,5 / 12 = −4,2%",
                                "región              = −27,1 / 357 = −7,6%"],
                          r="Todos los países destruyen capital: −7,9%, −6,9% y −4,2%, y −7,6% para la región."),
                     STEP("Efecto de la comisión del 35% del banco", "Perú paga hoy el 28% de las primas como comisión; con el 35% el "
                          "ratio de gastos sube la diferencia y, con él, el ratio combinado y la pérdida.",
                          f=["nuevo ratio de gastos = ratio de gastos + (35% − 28%)",
                             "nuevo ratio combinado = siniestralidad + nuevo ratio de gastos"],
                          calc=["gastos añadidos      = 35% − 28% = 7%",
                                "ratio de gastos      = 66% + 7% = 73%",
                                "ratio combinado      = 41% + 73% = 114%",
                                "pérdida técnica      = 74 × (100% − 114%) = −10,4 M€"],
                          r="Perú perdería 10,4 M€ al año con las primas actuales."),
                 ))),
        dict(pts=0.5, topic="Teoría: centros de responsabilidad",
             stem="Una unidad cuyo responsable se evalúa por la rentabilidad obtenida sobre el capital que tiene asignado es un:",
             opts=[("centro de costes.", False), ("centro de ingresos.", False), ("centro de beneficios.", False), ("centro de inversión.", True)],
             why="Un centro de costes se juzga por el uso de los recursos, un centro de ingresos por las ventas, un centro de beneficios por el "
                 "beneficio (ingresos menos costes) y un centro de inversión por la rentabilidad de la inversión que utiliza. En una "
                 "aseguradora, cuyo recurso escaso es el capital regulatorio, las unidades de país que consumen capital deben ser centros de "
                 "inversión."),
        dict(pts=1.0, topic="Liderazgo y gobierno corporativo",
             stem="¿Qué ha fallado en el liderazgo y el gobierno de «Alcotán América» (consejero delegado, consejo de la mutua, Departamento "
                  "Internacional, directores generales de país, socios)? Propón un modelo de gobierno y el perfil de la persona que debería "
                  "dirigir Latinoamérica.",
             answer=ans(
                 "Fallo por actor; después, gobierno y perfil.",
                 ["<b>Consejero delegado.</b> Fijó un objetivo de volumen, delegó la región en un departamento bajo el director financiero y "
                  "la visita dos veces al año: ni dirección ni presencia.",
                  "<b>Consejo de la mutua.</b> Revisa la región una vez al año, sin consejeros que conozcan el seguro latinoamericano y con "
                  "mutualistas preocupados por su excedente.",
                  "<b>Departamento Internacional.</b> Seis personas con responsabilidad, pero sin autoridad sobre las funciones.",
                  "<b>Directores generales de país.</b> Expatriados sin experiencia local, de corredores ni de banca; el talento local se va "
                  "(19% y 24%).",
                  "<b>Socios.</b> Una reunión al trimestre con el banco; la familia fundadora de Tequendal, dueña del 30%, apartada.",
                  "<b>Propuesta de gobierno.</b> Un director general regional en el comité de dirección del grupo; una comisión de "
                  "Latinoamérica del consejo con dos consejeros independientes con experiencia en seguros en la región, que se reúna cada "
                  "trimestre sobre un cuadro de mando; consejos locales con consejeros independientes (los supervisores los valoran); un "
                  "comité de seguimiento mensual con el banco que incluya indicadores de conducta; la familia fundadora de Tequendal preside "
                  "el consejo colombiano.",
                  "<b>Perfil.</b> Un directivo de seguros latinoamericano con experiencia en bancaseguros y corredores, creíble ante los "
                  "supervisores, capaz de liderar un reflotamiento (el perfil visionario del curso para situaciones de supervivencia) y que "
                  "domine el lenguaje de riesgo y capital del grupo."],
                 "Liderazgo desde la región, con el consejo vigilando cada trimestre, no cada año.")),
        dict(pts=1.5, topic="Cuadro de mando integral",
             stem="Diseña un cuadro de mando integral para el negocio latinoamericano de Alcotán en 2028: para cada perspectiva, un objetivo "
                  "y dos indicadores con metas, enlazados en un mapa estratégico. Muestra cómo corrige los problemas del sistema actual basado "
                  "en las primas.",
             answer=ans(
                 "Cuatro perspectivas construidas de abajo arriba, metas ancladas en el Anexo 1, el mapa estratégico en una línea y, "
                 "después, la corrección.",
                 ["<b>Aprendizaje y crecimiento:</b> capacidad local. Actuarios locales en Perú 2 → 8; rotación del personal local 24% → 12% "
                  "en Perú y 19% → 10% en Colombia; personal del banco formado en la venta de seguros.",
                  "<b>Procesos internos:</b> productos locales rápidos y justos. Meses para lanzar un producto 8 → 3; 100% de las tarifas "
                  "calculadas con datos locales; 100% de las ventas de seguros de vida vinculados con información y libre elección de "
                  "aseguradora.",
                  "<b>Clientes:</b> retener clientes y socios. Anulaciones en el primer año en Perú 31% → 15%; reclamaciones por 10.000 "
                  "pólizas 9,8 → 3,0; satisfacción de los corredores y del banco.",
                  "<b>Financiera:</b> crecimiento rentable. Ratio combinado ≤ 99% en Colombia (109% hoy) y ≤ 100% en Perú (107%); "
                  "rentabilidad sobre el capital de −7,6% a positiva; primas de 420 M€ (el plan de 2026) solo como tercer indicador.",
                  "<b>Mapa estratégico:</b> talento y sistemas locales → productos locales rápidos y venta justa → clientes fieles, socios y "
                  "supervisor satisfechos → primas rentables y una rentabilidad positiva sobre el capital.",
                  "<b>Qué corrige.</b> Hoy el 70% del bonus premia las primas y nada mide el capital, los siniestros ni la conducta. Pesos "
                  "propuestos del bonus: 40% ratio combinado y rentabilidad sobre el capital, 30% clientes y conducta, 30% crecimiento de las "
                  "primas."],
                 "El cuadro de mando convierte «vender más» en «vender bien, a un precio que pague el capital», y da al consejo algo que "
                 "revisar cada trimestre.")),
        dict(pts=1.0, topic="Pregunta integradora",
             stem="Eres Ignacio Larrauri. Redacta la propuesta de una página para el consejo del 22 de enero de 2027: qué opción (salir, "
                  "relanzar, concentrar o una combinación) con las cifras, tres decisiones de implantación para los primeros 100 días "
                  "(incluida tu respuesta a Banco Costandina), un objetivo nuevo y realista para 2029 y los cinco indicadores que el consejo "
                  "debería revisar cada trimestre.",
             answer=ans(
                 "Opción con cifras, tres decisiones, el nuevo objetivo, los indicadores.",
                 ["<b>Opción: concentrar + relanzar.</b> Vender Tequendal por 190 M€ frente a los 270 M€ invertidos materializa una pérdida "
                  "de 80 M€, mientras que llevar el ratio combinado de Colombia al 98% convertiría −21,4 M€ en +4,8 M€ al año. "
                  "Arreglar Colombia con un equipo local, dirigir la región desde Bogotá e integrar Panamá en ella.",
                  "<b>Respuesta al banco.</b> No al 35%: llevaría el ratio combinado de Perú al 114% y la pérdida a 10,4 M€ al año. Ofrecer el "
                  "28% más un bonus ligado a pocas anulaciones y reclamaciones, y aceptar un acuerdo no exclusivo si hace falta. Si el banco "
                  "insiste en el 35%, salir: la penalización de 15 M€ equivale a unos 1,4 años de pérdida.",
                  "<b>100 días.</b> (1) Nombrar un director general regional en Bogotá que dependa del consejero delegado, con tarificación "
                  "local dentro de los límites de riesgo del grupo. (2) Nuevos bonus desde 2027: como máximo un 30% por primas, un 40% por "
                  "ratio combinado y rentabilidad sobre el capital, un 30% por clientes y conducta. (3) Perú: parar la venta automática de "
                  "seguros de vida vinculados y cooperar con el supervisor; Colombia: revisar la tarifa de automóviles, volver a contratar "
                  "suscriptores y dar a la familia fundadora de Tequendal la presidencia del consejo local.",
                  "<b>Nuevo objetivo para 2029.</b> Abandonar el 25% de las primas. Primas latinoamericanas de unos 400 M€ con un ratio "
                  "combinado del 98% o mejor y una rentabilidad positiva sobre el capital en todos los países.",
                  "<b>Cinco indicadores trimestrales.</b> Ratio combinado por país; rentabilidad sobre el capital por país; anulaciones en el "
                  "primer año y reclamaciones por 10.000 pólizas; meses para lanzar un producto; rotación del personal local."],
                 "Pedir al consejo que juzgue Alcotán América por el beneficio y la conducta, no por el volumen, y que lo revise cada "
                 "trimestre.",
                 work=WORK(
                     STEP("Venta de Tequendal", "La pérdida de vender el 70% de Tequendal a la oferta de la familia, frente al capital que "
                          "Alcotán puso en Colombia (Anexo 1).",
                          f="pérdida de la venta = capital invertido − precio de venta",
                          calc=["pérdida de la venta   = 270 − 190 = 80 M€"],
                          r="La venta materializa una pérdida de 80 M€."),
                     STEP("Arreglar Colombia", "Lo que ganaría Colombia si su ratio combinado bajara al 98% con las primas actuales de "
                          "238 M€.",
                          f="resultado técnico = primas × (100% − ratio combinado)",
                          calc=["Colombia al 98%   = 238 × (100% − 98%) = 4,8 M€ al año"],
                          r="De −21,4 M€ a +4,8 M€ al año."),
                     STEP("Coste de salir de Perú", "La penalización por rescindir el acuerdo con el banco, en años de la pérdida que tendría "
                          "Perú con una comisión del 35% (calculada en la pregunta de control: 10,4 M€).",
                          f="años de pérdida = penalización ÷ pérdida anual",
                          calc=["penalización en años   = 15 / 10,4 = 1,4 años"],
                          r="La penalización de 15 M€ equivale a unos 1,4 años de esa pérdida."),
                 ))),
    ],
)


CASES = [N06, N07, N08, N09, N10, N11]
