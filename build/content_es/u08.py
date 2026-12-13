"""Unidad 8: competir desde la tecnología, la sostenibilidad y el talento (módulos 6, 7 y 8: Netflix, Ikea, Glovo)."""
from svg import Svg
import bilingual.u08 as B

N = 8
TITLE = "Competir desde la tecnología, la sostenibilidad y el talento"
SHORT = "Tecnología, ASG, talento"



INTRO = [
    'La unidad 8 añade tres palancas a las estrategias de las Unidades 6 y 7: tecnología (Netflix), sostenibilidad (Ikea) y talento (Glovo). Cada una reduce costes, sube la disposición a pagar o abre crecimiento, y el examen pide la cifra.',
    'Herramientas: modelos de negocio digitales de MIT CISR, economía de plataformas y suscripciones, ESG y matriz de materialidad, economía circular y carbono, ciclo de RR. HH., evaluación y retribución.',
    'En el examen: sitúa la empresa en la matriz, nombra los temas materiales y sus objetivos, y alinea selección, evaluación y pago con la estrategia.',
]

KEYWORDS = [
    ("Modelo de negocio digital (DBM)", "matriz del MIT CISR que cruza el conocimiento del cliente final con el diseño del negocio (cadena de valor o ecosistema): proveedor, omnicanal, productor modular, impulsor del ecosistema."),
    ("Plataforma y ecosistema", "una plataforma pone en contacto a dos o más grupos y crece con los efectos de red; el ecosistema es la red coordinada de empresas, dispositivos y clientes que la rodea."),
    ("ASG", "criterios ambientales, sociales y de gobernanza que usan inversores y reguladores para juzgar a una empresa más allá de sus resultados financieros."),
    ("ODS", "los 17 Objetivos de Desarrollo Sostenible de la ONU, adoptados en 2015 para 2030; una empresa elige los pocos a los que más contribuye."),
    ("Materialidad", "los temas de sostenibilidad que importan a la vez al negocio y a sus grupos de interés; entran en la estrategia, los objetivos y la memoria."),
    ("Economía circular", "mantener productos y materiales en uso mediante la reutilización, la reparación, la refabricación y el reciclaje, en lugar de extraer, fabricar y tirar."),
    ("Ciclo de RRHH", "todo el ciclo del empleado: planificación, reclutamiento, selección, inducción, formación, evaluación, retribución, carrera y salida."),
    ("Evaluación del desempeño", "juzgar cómo trabajan las personas frente a estándares de comportamiento o de resultados, para formarlas, pagarlas y promocionarlas."),
]

SM_BIG = dict(
    title="Tres palancas, una prueba",
    sm=[
        "<b>Tecnología</b>: sitúa a la empresa en la matriz DBM (conocimiento del cliente × diseño del negocio), nombra su ventaja digital y el movimiento que debe hacer.",
        "<b>Plataformas y suscripciones</b>: muestra el efecto de red y calcula la economía unitaria: contribución por pedido, LTV / CAC.",
        "<b>Sostenibilidad</b>: construye la matriz de materialidad con temas del caso y convierte los tres primeros en objetivos; cuenta las emisiones por alcance.",
        "<b>Talento</b>: recorre el ciclo de RRHH y comprueba que las cinco decisiones de RRHH encajan con la estrategia; corrige lo que premia el bonus.",
        "Cierra cada respuesta con el vínculo a la ventaja: menor coste, mayor disposición a pagar o nuevo crecimiento.",
    ],
    rule="Una palanca solo cuenta si mueve el coste, la disposición a pagar o el crecimiento: di cuál, con un número.",
)



# ------------------------------------------------------------------ 8.1 DBM
def mini_dbm():
    s = Svg(200, 110, "Pequeña matriz de dos por dos con Netflix pasando de la columna de cadena de valor a la de ecosistema en la fila superior.")
    x0, y0, cw, ch, g, gx = 30, 6, 72, 40, 3, 22
    names = [["Omnicanal", "Impulsor"], ["Proveedor", "Modular"]]
    for r in range(2):
        for c in range(2):
            x, y = x0 + c * (cw + gx), y0 + r * (ch + g)
            s.rect(x, y, cw, ch, fill="grey", stroke="line", rx=4)
            s.text(x + 4, y + 12, names[r][c], size=9, color="muted", anchor="start")
    s.circle(92, 32, 4.5, tone="solid_orange")
    s.circle(134, 32, 4.5, tone="solid_green")
    # el movimiento cruza el hueco entre las dos columnas y se detiene 1 px antes de la celda derecha
    s.arrow(x0 + cw + 1, 32, x0 + cw + gx - 1, 32, color="orange", sw=1.4)
    s.text(85, 35.5, "Netflix '99", size=9, color="orange", bold=True, anchor="end")
    s.text(141, 35.5, "hoy", size=9, color="green", bold=True, anchor="start")
    s.vtext(16, 49, "datos del cliente", size=9, color="muted", bold=False)
    s.text(115, 104, "cadena de valor → ecosistema", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.2 plataformas
def mini_platform():
    s = Svg(200, 110, "Un centro con tres lados y una flecha circular de efecto de red.")
    nodes = [(46, 30, "clientes", 0, -10), (154, 30, "tiendas", 0, -10), (100, 96, "repartidores", 9, 3.5)]
    for x, y, t, dx, dy in nodes:
        s.line(x, y, 100, 52, color="blue", sw=1.3)
    s.circle(100, 52, 17, tone="solid_blue", text="App", size=9.5, bold=True)
    for x, y, t, dx, dy in nodes:
        s.circle(x, y, 5.5, tone="blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx else "middle")
    s.path("M129.5,57.2 A30,30 0 0 1 107.8,81", color="green", dash="3 2", head="end", sw=1.4)
    s.text(140, 78, "efecto", size=9, color="green", anchor="start", bold=True)
    s.text(140, 89, "de red", size=9, color="green", anchor="start", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.3 ASG y materialidad
def mini_esg():
    s = Svg(200, 110, "Los 17 ODS como pequeños cuadrados, con los objetivos 7, 12 y 13 destacados como aquellos en los que más influye un fabricante de bombas de calor.")
    hi = {7: "7", 12: "12", 13: "13"}
    for k in range(17):
        r, c = divmod(k, 6)
        x, y = 22 + c * 27, 8 + r * 27
        n = k + 1
        if n in hi:
            s.rect(x, y, 23, 23, fill="#1f7a4d", stroke="#1f7a4d", rx=3)
            s.text(x + 11.5, y + 15.5, hi[n], size=10, color="#ffffff", bold=True)
        else:
            s.rect(x, y, 23, 23, fill="grey", stroke="line", rx=3)
            s.text(x + 11.5, y + 15.5, str(n), size=9, color="muted")
    s.text(100, 103, "17 ODS: elige los pocos que mueves", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.4 economía circular y carbono
def mini_circular():
    s = Svg(200, 110, "Izquierda: una flecha recta de extraer, fabricar y tirar que acaba en una cruz. Derecha: una flecha en bucle cerrado.")
    s.arrow(10, 40, 80, 40, color="muted", sw=1.8)
    s.line(84, 34, 94, 46, color="red", sw=2)
    s.line(94, 34, 84, 46, color="red", sw=2)
    s.text(50, 62, "lineal", size=9.5, color="muted", bold=True)
    s.text(50, 76, "usar y tirar", size=9, color="muted")
    s.path("M150,18 A24,24 0 1 1 127,40", color="green", sw=2.4, head="end")
    s.text(150, 46, "R", size=12, color="green", bold=True)
    s.text(150, 80, "circular", size=9.5, color="green", bold=True)
    s.text(150, 92, "reutilizar, reparar,", size=9, color="green")
    s.text(150, 103, "reciclar", size=9, color="green")
    return s.render()


# ------------------------------------------------------------------ 8.5 ciclo de RRHH
def mini_hr():
    s = Svg(200, 110, "Un ciclo circular con cuatro paradas: contratar, desarrollar, retener, jubilar.")
    cx, cy, r = 100, 55, 34
    s.path("M%s,%s A%s,%s 0 1 1 %s,%s" % (cx, cy - r, r, r, cx - 1, cy - r), color="blue", sw=1.8)
    pts = [(cx, cy - r, "contratar", 0, -6), (cx + r, cy, "desarrollar", 8, 4), (cx, cy + r, "retener", 0, 16), (cx - r, cy, "jubilar", -8, 4)]
    for x, y, t, dx, dy in pts:
        s.circle(x, y, 5, tone="solid_blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx > 0 else ("end" if dx < 0 else "middle"), bold=True)
    s.text(cx, cy + 4, "estrategia", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.6 evaluación y retribución
def mini_perf():
    s = Svg(200, 110, "Barra apilada de la retribución: salario fijo, variable, beneficios sociales y salario emocional.")
    segs = [("fijo", 80, "#2f5bd3"), ("variable", 40, "#1f7a4d"), ("beneficios", 32, "#6b3fb3"), ("emocional", 28, "#b8460f")]
    x = 10
    mids = []
    for t, w, c in segs:
        s.rect(x, 26, w, 28, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
        mids.append(x + w / 2)
        x += w
    s.text(mids[0], 20, "fijo", size=9, color="muted")
    s.text(mids[2], 20, "beneficios", size=9, color="muted")
    s.text(mids[1], 66, "variable", size=9, color="muted")
    s.text(190, 66, "emocional", size=9, color="muted", anchor="end")
    s.text(100, 88, "objetivo → evaluación → pago", size=10, color="fg", bold=True)
    s.text(100, 103, "lo que pagas es lo que obtienes", size=9.5, color="orange", italic=True)
    return s.render()


# ------------------------------------------------------------------ capítulos
CHAPTERS = [
    dict(
        title="La matriz DBM: cuatro modelos de negocio digitales",
        lead="Dos preguntas sitúan a cualquier empresa en la matriz del MIT CISR: ¿cuánto conoce al cliente final? y ¿gestiona una cadena de valor o un ecosistema?",
        mini=mini_dbm(),
        gl="¿Conoce al cliente final? ¿Lleva una cadena u orquesta un ecosistema? Cuatro modelos; los impulsores ganan más, los proveedores menos.",
        steps=[dict(
            id="u8-dbm",
            title="Proveedor, omnicanal, productor modular, impulsor del ecosistema",
            kp="El marco de modelos de negocio digitales (marco DBM) del MIT CISR (Weill y Woerner) hace dos preguntas a cualquier empresa: "
               "¿cuánto sabe de su <b>cliente final</b>? y ¿gestiona su propia <b>cadena de valor</b> u orquesta un <b>ecosistema</b> de socios? Al "
               "cruzar las respuestas salen cuatro modelos, proveedor, omnicanal, productor modular e impulsor del ecosistema, y cada uno gana con "
               "una ventaja digital distinta. En las encuestas del MIT los impulsores del ecosistema encabezan el crecimiento de ingresos y el "
               "margen, y los proveedores van a la cola; por eso el marco sirve para decir dónde está una empresa y hacia dónde debe moverse.",
            fig=B.fig_dbm_frame("es"),
            ft="El marco: conocimiento del cliente × diseño del negocio",
            side=["Hacia arriba, más conocimiento del cliente final; hacia la derecha, un ecosistema en lugar de una cadena propia; las flechas "
                  "son los movimientos habituales entre modelos."],
            cap="La matriz del MIT CISR: cuatro modelos, la ventaja digital en que se apoya cada uno y los movimientos entre ellos, sin empresas: el "
                "caso sitúa en ella a Netflix y a sus socios.",
            pts=[
                ("Dos ejes", "El eje vertical mide el conocimiento del cliente final: una empresa que vende a través de agentes, minoristas o "
                 "instaladores solo sabe en parte quién compra, qué usa y por qué, mientras que la que es dueña de la relación lo ve todo. El eje "
                 "horizontal es el diseño del negocio, leído a través del control: en una cadena de valor la empresa fija la marca, el precio, los "
                 "contratos y los datos de sus propios productos; en un ecosistema abre su oferta a terceros, incluso rivales, y cobra una renta por "
                 "cada encuentro. Los dos ejes se argumentan con evidencias del caso, porque una empresa puede parecer digital sin haberse movido en "
                 "ninguno."),
                ("Proveedor", "El proveedor vende a través del canal de otro y compite en producto y coste; su ventaja digital es el "
                 "<b>contenido</b>, el propio producto. A medida que los canales se digitalizan, el intermediario se queda con los datos del cliente "
                 "y compara proveedores uno al lado de otro, así que la presión sobre el precio crece y el sector se concentra: es el modelo en el "
                 "que se pierde poder. Sigue funcionando para una empresa cuyo producto es tan bueno que todos los canales deben tenerlo, lo que lo "
                 "une a la diferenciación y al poder de negociación del canal."),
                ("Omnicanal", "La empresa omnicanal es dueña de la relación con el cliente final en canales físicos y digitales, pero sigue "
                 "gestionando su propia cadena de valor. Su ventaja es la <b>experiencia de cliente</b>: conoce su historial y sus necesidades y "
                 "agrupa los productos en torno a ellas en lugar de venderlos por separado. Fracasa cuando los canales siguen aislados, de modo que el "
                 "cliente es un desconocido en cada uno, o cuando empuja solo sus propios productos mientras el cliente quiere elegir, que es el "
                 "hueco que aprovecha un ecosistema."),
                ("Productor modular", "El productor modular hace un producto o servicio listo para conectar que cualquier ecosistema puede integrar "
                 "mediante API, sin ser dueño del cliente final. Su ventaja es la <b>plataforma</b>: procesos, datos e infraestructura lo bastante "
                 "buenos y baratos como para que lo elijan una y otra vez. El mercado es muy competitivo y solo los tres o cuatro mejores de cada "
                 "categoría ganan dinero, así que es un juego de escala y coste, y la mayor parte de los datos del cliente se queda en el "
                 "socio que lo integra."),
                ("Impulsor del ecosistema", "El impulsor del ecosistema es el destino de todo un ámbito de necesidades del cliente: es dueño de la "
                 "relación, añade ofertas de socios e incluso de rivales, y cobra una renta por cada interacción además de quedarse con los datos de "
                 "todas ellas. Necesita las tres ventajas a la vez, contenido, experiencia y plataforma, y una gobernanza que mantenga a los socios "
                 "dentro. Para el MIT es el modelo más rentable, pero en cada ámbito solo caben uno o dos, así que es un destino que hay que ganarse, "
                 "no una recomendación por defecto."),
                ("Moverse entre modelos", "Las flechas son los caminos habituales. Un proveedor va directo para captar la relación y los datos "
                 "(hacia omnicanal) u ofrece su producto mediante API (hacia productor modular); una empresa omnicanal se convierte en impulsora "
                 "abriendo su plataforma a terceros; un productor modular añade la relación con el cliente. Cada movimiento tiene un coste y un "
                 "riesgo, normalmente un conflicto con el canal que vende hoy, así que se justifica con un número: el margen recuperado, los ingresos "
                 "añadidos o los datos ganados."),
            ],
            how=["En un caso, sitúa la empresa con evidencias en los dos ejes (quién conoce al cliente, quién controla marca, precio, contratos y "
                 "datos), nombra la ventaja digital en que se apoya y el riesgo de quedarse donde está, y propón un movimiento con un número y su "
                 "riesgo principal. No saltes a «convertirse en impulsor del ecosistema» salvo que la empresa ya tenga el contenido, la experiencia "
                 "y la plataforma para llegar."],
            case=dict(name="Netflix", ctx=[
                "Netflix se fundó en 1997 y en 1999 lanzó una suscripción de DVD por correo: los miembros pagaban una cuota mensual y era la "
                "empresa, no un videoclub, la dueña de la relación y del historial de alquileres. Añadió el streaming en 2007 y sus propias series "
                "con House of Cards en 2013, y en enero de 2016 se lanzó a la vez en 130 países más. Construyó su propia red de distribución de "
                "contenidos (Open Connect) y tiene la mayoría de sus sistemas en Amazon Web Services, mientras que operadoras como Movistar en España "
                "la incluyen en sus paquetes de fibra y televisión. Cuando estudios como Disney recuperaron sus catálogos para lanzar sus propios "
                "servicios, Netflix se apoyó en sus producciones; en 2022 añadió un plan más barato con anuncios, en 2023 empezó a cobrar por "
                "compartir cuenta y cerró 2024 con más de 300 millones de suscripciones de pago. El caso gira en torno a cómo una suscripción por "
                "correo se convirtió en el impulsor del ecosistema del entretenimiento en vídeo, y qué es cada socio a su alrededor. La aseguradora "
                "de la diapositiva de cálculo es ficticia."]),
            figs=[
                dict(t="Moverse entre modelos: lo que vale ir directo (ejemplo resuelto 1)", fig=B.calc_brisamar("es"),
                     cap="Una aseguradora ficticia que vende a través de agentes estudia una app: el paso de proveedor hacia omnicanal, con números.",
                     side=["El ahorro solo compensa si los agentes no se oponen: todo paso hacia omnicanal choca con el canal que vende hoy."]),
                dict(case=True, t="Dos ejes: solo Netflix ve a cada espectador y fija las reglas de los socios", fig=B.ex_dbm_market("es"),
                     cap="El mercado del vídeo alrededor de Netflix como una red: cuánto ve del espectador cada actor y quién se conecta a quién.",
                     side=["Los estudios y AWS nunca ven al espectador y las operadoras solo su factura: un cuadrante cada uno. Netflix ve cada "
                           "visionado y acoge a los demás: arriba a la derecha."]),
                dict(case=True, t="Moverse entre modelos: Netflix, del DVD por correo a impulsor del ecosistema", fig=B.ex_netflix_path("es"),
                     cap="El recorrido de Netflix en una línea de tiempo: cada paso añadió una ventaja digital y más socios alrededor del servicio.",
                     side=["El DVD por correo ya era dueño del cliente, así que Netflix empezó como omnicanal, no como proveedor; el streaming y sus "
                           "series añadieron plataforma y contenido."]),
                dict(case=True, t="Impulsor del ecosistema: contenido, experiencia y plataforma a la vez", fig=B.ex_netflix_adv("es"),
                     cap="Las tres ventajas digitales con las evidencias de Netflix, y el modelo que daría cada una por separado.",
                     side=["Cada columna por sí sola haría de Netflix un proveedor, una empresa omnicanal o un productor modular; las tres juntas, con "
                           "socios, hacen al impulsor."]),
            ],
            trap="Estar en internet no convierte a una empresa en impulsora del ecosistema: un minorista que solo vende sus productos en su propia "
                 "app sigue siendo una cadena de valor (omnicanal). La prueba es si terceros, incluso rivales, llegan a los clientes a través de "
                 "ella mientras cobra una renta.",
            sm=["Dos ejes: conocimiento del cliente final × diseño del negocio (cadena de valor o ecosistema); cuatro modelos, cada uno con una ventaja digital.",
                "Respuesta = cuadrante con evidencias + ventaja + un movimiento con un número. Netflix = impulsor del ecosistema, paso a paso."],
            rule="Sitúala en los dos ejes con evidencias y después nombra el movimiento y su número.",
        )],
    ),
    dict(
        title="Plataformas, ecosistemas, D2C y suscripción",
        lead="Los modelos digitales ganan dinero de formas nuevas: emparejando lados de un mercado, vendiendo directo y cobrando cada mes. Cada uno tiene su aritmética.",
        mini=mini_platform(),
        gl="Las plataformas crecen por efectos de red; el D2C cambia el margen del minorista por datos y logística; la suscripción vive del abandono.",
        steps=[dict(
            id="u8-platforms",
            title="Cómo ganan dinero las plataformas, el D2C y las suscripciones",
            kp="Los modelos de negocio digitales ganan dinero de tres formas que las empresas tradicionales no usan. Una <b>plataforma</b> empareja "
               "a dos o más grupos, clientes y vendedores o proveedores, y cobra una comisión por cada encuentro; la <b>venta directa al "
               "consumidor</b> (D2C) prescinde del minorista y se queda con su margen a cambio de la logística, el coste de captar clientes y los "
               "datos del cliente; una <b>suscripción</b> cobra cada mes y vive o muere según cuánto tiempo se quedan los clientes. Cada modelo "
               "tiene su aritmética, y el examen la espera con números.",
            fig=B.fig_plat_frame("es"),
            ft="El marco: modelo lineal o plataforma, y la contribución por pedido",
            side=["Un modelo lineal compra o fabrica y revende; una plataforma solo empareja lados, y su prueba es una contribución por pedido "
                  "que la densidad debe volver positiva."],
            cap="Modelo lineal frente a plataforma, el efecto de red cruzado y la contribución de un pedido, en esquema: el caso pone en él los "
                "números de Glovo.",
            fig2=B.fig_plat_frame2("es"),
            ft2="El marco: el margen del D2C y el LTV de la suscripción",
            side2=["Ir directo cambia el margen del minorista por costes de logística y de captación; una suscripción vale su margen mensual "
                   "dividido por el abandono."],
            cap2="Vender a través de un minorista frente a vender directo, y la cadena de la suscripción de la cuota al LTV, sin cifras.",
            pts=[
                ("Modelo lineal o plataforma", "Un modelo lineal crea valor en línea: compra o fabrica un producto, es dueño del stock y "
                 "lo revende con margen, así que crece añadiendo capacidad. Una plataforma apenas posee lo que cambia de manos; pone el "
                 "emparejamiento, los cobros, los datos y las reglas que permiten a lados independientes comerciar, y cobra una comisión "
                 "por cada encuentro. Por eso puede crecer más deprisa que cualquier modelo lineal, y por eso sus riesgos son otros: los lados pueden "
                 "irse o usar plataformas rivales a la vez, y los reguladores pueden preguntar quién responde de las personas que trabajan a través "
                 "de ella."),
                ("Efectos de red", "En una plataforma cada lado atrae al otro: más clientes atraen más vendedores, y más vendedores atraen más "
                 "clientes. Este efecto de red cruzado crea el problema del huevo y la gallina, porque al principio ningún lado tiene motivos para "
                 "entrar, así que las plataformas subvencionan a un lado con precios bajos o promociones hasta que el bucle funciona solo. Cuando "
                 "funciona, es una barrera de entrada y el mercado tiende a uno o dos ganadores. El efecto llega hasta donde llega la red que "
                 "importa: si el valor viene de la densidad local, cada ciudad es una batalla aparte."),
                ("La economía unitaria de la plataforma", "La prueba de una plataforma es la contribución por pedido: comisión y tarifas menos lo "
                 "que se paga a los proveedores, las promociones y los costes de cobro. Los costes fijos, tecnología, marketing y equipos locales, "
                 "se cubren luego con volumen, de modo que pedidos de equilibrio = costes fijos ÷ contribución. La densidad une las dos "
                 "cosas: más pedidos por hora de proveedor y por kilómetro cuadrado bajan el coste de cada pedido, mientras que las promociones "
                 "compradas para crecer pueden hacer que cada pedido adicional pierda dinero."),
                ("D2C", "Vender directo al consumidor elimina al minorista y su margen, a menudo la mayor parte del precio final, pero la marca pasa "
                 "a pagar la logística, los cobros y el coste de captar a cada cliente (CAC), que antes soportaba el minorista. El premio es la "
                 "relación y los datos, qué compran, usan y abandonan los clientes, que alimentan los precios y los nuevos productos. El D2C compensa "
                 "cuando captar clientes sigue siendo barato y hay escala suficiente para diluir los costes fijos; a poca escala, una licencia o un "
                 "minorista suelen valer más."),
                ("Suscripción", "Una suscripción convierte una venta en un flujo: la cuota mensual × el margen bruto da el margen mensual, y al "
                 "dividirlo por la tasa de abandono mensual sale el valor del cliente en su vida (LTV), porque la vida media es 1 ÷ abandono. "
                 "El modelo está sano cuando el LTV es al menos tres veces el coste de captar al suscriptor y el plazo de recuperación, CAC ÷ margen "
                 "mensual, es corto. El abandono es la palanca con más efecto: reducirlo a la mitad duplica el LTV, por eso las empresas de "
                 "suscripción gastan en retención, niveles de plan y costes de cambio antes que en captación."),
            ],
            how=["En un caso, di primero qué modelo usa la empresa (lineal, plataforma, D2C o suscripción; muchas los mezclan) y calcula después su "
                 "número clave: contribución por pedido y punto muerto para una plataforma, el margen que se queda y el CAC para el D2C, LTV ÷ CAC "
                 "y plazo de recuperación para una suscripción. Cierra con la palanca que más mueve ese número."],
            case=dict(name="Netflix y Glovo", ctx=[
                "Glovo, fundada en Barcelona en 2015, es una plataforma de reparto: los clientes piden comida, compra y otros productos a "
                "restaurantes y tiendas asociados, y los repartidores los llevan. Cobra una comisión a los socios y una tarifa de envío al cliente, "
                "compite con Uber Eats y Just Eat ciudad a ciudad, y desde 2022 su accionista mayoritario es el grupo alemán Delivery Hero. Netflix "
                "es el lado de la suscripción: una cuota mensual por miembro, un plan más barato con anuncios desde 2022 y un cobro por "
                "compartir cuenta desde 2023, mientras que estudios que antes le licenciaban sus catálogos, como Disney con Disney+, ahora también "
                "venden directo. El caso pregunta cómo gana dinero cada modelo: la economía de un pedido de Glovo y sus efectos de red, y la "
                "aritmética de una suscripción o de un servicio directo. Todas las cifras en euros de las diapositivas son ilustrativas; el pedido de "
                "Glovo usa los números del ejemplo resuelto 3."]),
            figs=[
                dict(case=True, t="Efectos de red: en cada ciudad de Glovo, socios y pedidos se alimentan", fig=B.ex_glovo_loop("es"),
                     cap="Los dos bucles de una ciudad de Glovo: el cruzado (socios y clientes) y el de densidad (pedidos por hora de repartidor).",
                     side=["Como el bucle es local, Glovo gana o pierde ciudad a ciudad: una red fuerte en Madrid no aporta nada en una ciudad nueva."]),
                dict(case=True, t="Economía unitaria de la plataforma: 250.000 pedidos a 3,60 € cada uno", fig=B.ex_glovo_order("es"),
                     cap="La contribución de un pedido con sus inductores, y el punto muerto de una gran ciudad con cuatro contribuciones "
                         "(ilustrativo; el ejemplo resuelto 3 usa las mismas cifras).",
                     side=["Un euro más por pedido, por densidad o por menos promociones, baja el punto muerto en 54.000 pedidos al mes; un euro "
                           "más de promociones lo sube en 96.000."]),
                dict(case=True, t="D2C: ir directo solo supera a licenciar a Netflix desde 2,5 M de clientes",
                     fig=B.ex_studio_d2c("es"),
                     cap="El catálogo de un estudio licenciado a Netflix o vendido directo (M€ al año, ilustrativo).",
                     side=["Con 2,5 millones de suscriptores ir directo solo iguala a la licencia; lo que inclina la decisión son los datos del público "
                           "y la relación, la lógica de Disney+."]),
                dict(case=True, t="Suscripción: con la mitad de abandono, un miembro de Netflix vale el doble", fig=B.ex_netflix_ltv("es"),
                     cap="LTV de un miembro de Netflix con tres tasas de abandono mensual, frente al CAC (€, ilustrativo).",
                     side=["Con un 4% de abandono un miembro vale 2 veces el CAC, con un 2% 4 veces; el plan con anuncios y el cobro por compartir "
                           "actúan sobre la misma fórmula."]),
            ],
            trap="Una plataforma no es dueña de lo que vende: si la empresa compra stock y lo revende, es un modelo lineal con app. Y el volumen no "
                 "es beneficio: los pedidos comprados con promociones pueden tener una contribución negativa.",
            sm=["Plataforma: contribución por pedido × densidad; punto muerto = costes fijos ÷ contribución; los efectos de red dejan uno o dos ganadores.",
                "El D2C se queda el margen del minorista pero paga CAC y logística; LTV de la suscripción = margen mensual ÷ abandono, prueba LTV ÷ CAC ≥ 3."],
            rule="Plataformas: contribución por pedido × densidad. Suscripciones: LTV ÷ CAC, impulsado por el abandono.",
        )],
    ),
    dict(
        title="ASG, los ODS y la matriz de materialidad",
        lead="La sostenibilidad entra en la estrategia a través de una lista corta de temas materiales, no de una lista de buenas intenciones.",
        mini=mini_esg(),
        gl="ASG es cómo te juzgan los inversores; los ODS dicen dónde contribuyes; la materialidad elige los pocos temas que importan.",
        steps=[dict(
            id="u8-esg",
            title="De ASG y los ODS a los temas que importan",
            kp="La sostenibilidad entra en la estrategia por tres vías. <b>ASG</b> (ambiental, social y de gobernanza) es como "
               "inversores, financiadores y reguladores juzgan a una empresa más allá de sus cuentas; los 17 <b>Objetivos de Desarrollo "
               "Sostenible</b> (ODS) de la ONU, fijados en 2015 para 2030, dicen dónde puede contribuir; y la <b>matriz de materialidad</b> elige "
               "los pocos temas que importan a la vez a los grupos de interés y al negocio. Solo los temas materiales se convierten "
               "en objetivos con un indicador, un responsable y un presupuesto, que es lo que separa una estrategia de una lista de buenas "
               "intenciones.",
            fig=B.fig_esg_frame("es"),
            ft="El marco: matriz de materialidad, pilares ASG y ODS",
            side=["Los temas altos en los dos ejes son materiales y reciben un objetivo, un indicador y un responsable; los pilares dicen dónde "
                  "buscar temas y los ODS a qué metas sirven."],
            cap="La matriz de materialidad con sus cuatro zonas, los tres pilares ASG y la cadena de un tema material a un objetivo, sin empresas: el "
                "caso la llena con los temas de Ikea.",
            pts=[
                ("Los tres pilares ASG", "ASG agrupa las preguntas que hacen los inversores externos: <b>ambiental</b> (clima, contaminación y "
                 "residuos, agua, recursos escasos), <b>social</b> (derechos humanos, condiciones laborales en la empresa y en sus proveedores, "
                 "seguridad del producto, igualdad, datos) y <b>gobernanza</b> (un consejo independiente, la retribución de los directivos, cuentas "
                 "fiables, ética y anticorrupción). Las calificaciones y las normas de información, como las de la UE, empujan a las empresas a "
                 "informar de los tres, así que ASG es ante todo un lenguaje de riesgo y de acceso al capital. No dice qué temas importan más a una "
                 "empresa concreta: eso es tarea de la materialidad."),
                ("Los ODS", "Los 17 ODS son las metas de la ONU para 2030, desde la pobreza y la salud hasta el clima, los océanos y el consumo "
                 "responsable. Están escritos para países, así que una empresa no adopta los diecisiete: elige los dos o tres que su negocio mueve de "
                 "verdad, a través de sus productos, sus operaciones o su cadena de suministro, y muestra su contribución con indicadores. Marcar "
                 "muchos objetivos sin un vínculo medible con el negocio es señal de greenwashing más que de estrategia."),
                ("La matriz de materialidad", "La matriz puntúa cada tema por su importancia para los grupos de interés (clientes, empleados, "
                 "inversores, reguladores, comunidades) y por su impacto en el negocio (ingresos, costes, riesgo, capital). Los temas por encima del "
                 "umbral en los dos ejes son <b>materiales</b> y entran en la estrategia; los que importan a los grupos de interés pero menos al "
                 "negocio se gestionan e informan; los que afectan al negocio pero preocupan a pocos se tratan como costes o riesgos ordinarios; el "
                 "resto se vigila. Las puntuaciones salen de encuestas, entrevistas y datos, y la matriz debe actualizarse, porque una ley nueva o un "
                 "escándalo pueden mover un tema al otro lado de la línea."),
                ("De los temas a los objetivos", "Un tema material solo cuenta cuando se convierte en un objetivo con fecha, un indicador (KPI) "
                 "medible, un responsable y un presupuesto: la misma lógica SMART que cualquier objetivo de negocio. Los objetivos se "
                 "fijan mejor sobre toda la cadena de valor, no solo sobre los centros propios, y se ligan al ODS al que sirven. Una matriz cuya "
                 "esquina material no tiene objetivos, u objetivos sin indicador, es la forma más común de greenwashing en la práctica."),
                ("Por qué crea valor", "La sostenibilidad crea valor cuando mueve una rama del árbol del beneficio: más ingresos por "
                 "productos que el cliente prefiere o que bajan sus propios costes, menos coste por usar menos energía y material, menos riesgo por un "
                 "suministro seguro o menos multas y escándalos, y un coste del capital más bajo por financiadores e inversores que premian una buena "
                 "calificación ASG. Si no se mueve ninguna rama, es un coste que la empresa debe justificar por otras razones; por eso el examen pide "
                 "el número."),
            ],
            how=["En un caso, enumera los temas candidatos bajo A, S y G, puntúalos en los dos ejes con una razón para cada puntuación y dibuja la "
                 "matriz. Después convierte los dos o tres temas materiales en objetivos con un KPI, una fecha y un responsable, nombra el ODS al que "
                 "sirve cada uno y di qué rama del árbol del beneficio mueve."],
            case=dict(name="Ikea", ctx=[
                "Ikea se fundó en Suecia en 1943 y vende muebles baratos en embalaje plano que el cliente lleva a casa y monta él mismo. Su tamaño "
                "hace grandes sus temas de sostenibilidad: es uno de los mayores usuarios de madera del mundo, compra a proveedores de muchos países "
                "y la mayor parte de su huella climática viene de los materiales que compra y de la energía que usan sus productos en casa de los "
                "clientes, no de sus tiendas. Su estrategia, People & Planet Positive, la compromete a ser clima positivo en 2030, a usar solo "
                "materiales renovables o reciclados en 2030 y a obtener la madera de fuentes más sostenibles, certificada FSC o reciclada; sus "
                "proveedores deben cumplir un código de conducta llamado IWAY. La seguridad del producto también es un tema: en 2016 retiró en "
                "Norteamérica millones de cómodas, entre ellas la Malm, tras accidentes por vuelco. El caso pregunta qué temas son materiales y cómo "
                "se convierten en objetivos y en valor. Las puntuaciones de la matriz y las cifras en euros son ilustrativas."]),
            figs=[
                dict(case=True, t="La matriz de materialidad: cuatro temas de Ikea superan 3,5 en los dos ejes",
                     fig=B.ex_ikea_matrix("es"),
                     cap="Los temas de Ikea con sus dos puntuaciones, agrupados por la zona de la matriz en la que caen (puntuaciones "
                         "ilustrativas; los temas salen del caso).",
                     side=["Las condiciones laborales en proveedores importan mucho a los grupos de interés pero quedan bajo el umbral del negocio: se "
                           "gestionan e informan con IWAY, no se ignoran."]),
                dict(case=True, t="De los temas a los objetivos: tres de los cuatro temas tienen meta", fig=B.ex_ikea_targets("es"),
                     cap="Los temas materiales de Ikea convertidos en metas con un indicador y el ODS al que sirven; la fila roja es la brecha.",
                     side=["Tres temas tienen metas públicas con fecha; la seguridad del producto, material desde la retirada de 2016, aún necesita un "
                           "objetivo con responsable y fecha."]),
                dict(case=True, t="Por qué crea valor: Ikea mueve ingresos, coste, riesgo y coste del capital", fig=B.ex_ikea_value("es"),
                     cap="Las palancas de valor de la sostenibilidad de Ikea como un árbol (el ahorro del bono verde es ilustrativo).",
                     side=["El embalaje plano se diseñó para bajar costes y además reduce emisiones: los mejores movimientos ASG son los que también "
                           "pagan en el árbol del beneficio."]),
            ],
            trap="Una matriz en la que todo es material, o cuyos temas materiales no tienen objetivo, KPI ni responsable, es greenwashing. Y ASG no "
                 "es caridad: cada tema material debe mover ingresos, costes, riesgo o el coste del capital.",
            sm=["ASG = pilares A, S y G; ODS: elegir los dos o tres que mueve el negocio; material = alto para los grupos de interés y para el negocio.",
                "Tema material → objetivo, KPI, responsable, presupuesto → valor en el árbol del beneficio. Ikea: clima, madera, productos circulares, seguridad."],
            rule="Material = importa a los grupos de interés y al negocio; todo tema material necesita un objetivo.",
        )],
    ),
    dict(
        title="Economía circular y el camino a la neutralidad de carbono",
        lead="Dos preguntas prácticas: ¿cuánto tiempo podemos mantener en uso productos y materiales? y ¿cuántas toneladas de CO2 emitimos, recortamos y compensamos?",
        mini=mini_circular(),
        gl="Los bucles más cortos conservan más valor; neutro en carbono = emisiones por alcance, menos recortes, menos compensaciones del resto.",
        steps=[dict(
            id="u8-circular",
            title="Cerrar el bucle y contar el carbono",
            kp="La <b>economía circular</b> sustituye la cadena lineal de extraer, fabricar, usar y tirar por bucles que mantienen en uso productos "
               "y materiales, y la <b>escalera de las R</b> ordena esos bucles desde rechazar y reducir material hasta reciclar y recuperar energía. "
               "El carbono se cuenta con la misma lógica de cadena de valor: emisiones por <b>alcance</b>, recortes primero donde son mayores y "
               "compensaciones solo para lo que no se puede recortar. Juntos convierten los dos grandes temas ambientales de casi cualquier empresa "
               "en números que una estrategia puede fijarse como objetivo.",
            fig=B.fig_circ_frame("es"),
            ft="El marco: la cadena lineal y los bucles de la escalera de las R",
            side=["Cuanto más corto el bucle, más valor del producto se conserva: reutilizar y reparar conservan el producto, reciclar solo el "
                  "material, recuperar solo la energía."],
            cap="La economía lineal con los bucles circulares de la escalera de las R y cómo se mide la circularidad, en esquema: el caso sitúa en "
                "ella los movimientos de Ikea.",
            fig2=B.fig_carbon_frame("es"),
            ft2="El marco: emisiones por alcance, recortar primero, compensar al final",
            side2=["El alcance 3 está fuera de la empresa y suele ser el mayor; el neutro en carbono puede compensar un residual grande, el cero neto "
                   "exige recortar antes en torno al 90%."],
            cap2="Los tres alcances a lo largo de la cadena de valor y el recorrido de la base al neto, sin cifras.",
            pts=[
                ("De lineal a circular", "La economía lineal extrae materias primas, fabrica un producto, lo usa y lo tira, así que se pierde valor "
                 "en cada desecho y los costes de la empresa siguen a los precios de las materias primas. La economía circular diseña productos y "
                 "modelos de negocio para que productos, piezas y materiales vuelvan a circular: los productos duran más, se comparten, se reparan o "
                 "se revenden, y los materiales vuelven a producción. Cambia el modelo de negocio, no solo la fábrica: vender el uso en lugar de la "
                 "propiedad, recomprar productos usados o vender piezas de repuesto son decisiones estratégicas con sus propios ingresos y costes."),
                ("La escalera de las R", "La escalera ordena las opciones según cuánto valor conservan. Arriba está el diseño: rechazar (R0) lo que "
                 "no hace falta, repensar (R1) cómo se usa el producto, reducir (R2) material y energía. Después vienen los bucles que alargan la vida "
                 "del producto: reutilizar (R3), reparar (R4), restaurar (R5), refabricar (R6) y readaptar (R7). Abajo están los bucles que solo "
                 "conservan el material o su energía: reciclar (R8) y recuperar (R9). La regla es subir tan alto como permita el negocio, porque "
                 "reciclar, por donde empiezan casi todas las empresas, es el bucle más largo."),
                ("Medirlo", "La circularidad se mide por unidad de servicio, no por producto. El MIPS (material por unidad de servicio) divide todo "
                 "el material usado en la vida del producto entre el servicio que da, como años de uso o kilómetros, de modo que una vida más larga o "
                 "una segunda vida lo bajan aunque el producto pese más. El análisis de ciclo de vida (ACV) suma los impactos ambientales de cada "
                 "etapa, de la extracción al desecho, y muestra dónde está el mayor impacto, que es donde conviene cerrar el siguiente bucle."),
                ("El carbono por alcance", "El GHG Protocol divide las emisiones en tres alcances. El alcance 1 es lo que quema la propia empresa, "
                 "el combustible de sus calderas y vehículos; el alcance 2, la electricidad y el calor que compra; el alcance 3, todo lo demás de su "
                 "cadena de valor, aguas arriba en materiales y transporte comprados y aguas abajo en el uso y el fin de vida de sus productos. En "
                 "casi todas las empresas el alcance 3 es con diferencia el mayor, así que un plan que solo cubre sus centros propios deja fuera la "
                 "mayor parte del problema, y las palancas están en compras, diseño del producto y proveedores."),
                ("Neutro en carbono o cero neto", "Una empresa puede llamarse neutra en carbono cuando compensa todo lo que sigue emitiendo, por "
                 "grande que sea el residual, y por eso la afirmación es débil. Las normas de cero neto piden recortar primero, en torno al 90% en "
                 "todos los alcances, y solo admiten absorciones para el pequeño residual. El orden es fijo: medir por alcance, recortar donde están "
                 "las toneladas y después compensar o absorber el resto; las compensaciones compradas en lugar de recortes son un coste sin ventaja "
                 "duradera y un riesgo para la reputación."),
            ],
            how=["En un caso, sitúa cada movimiento circular de la empresa en la escalera de las R y di qué peldaño debería subir después; calcula un "
                 "MIPS o un coste por unidad de servicio si hay números. Para el carbono, divide las emisiones por alcance, muestra qué alcance "
                 "domina y construye el plan recortando primero con las palancas mayores, con las compensaciones al final."],
            case=dict(name="Ikea", ctx=[
                "Ikea ha hecho de la economía circular parte de su modelo de negocio. Sus muebles en embalaje plano usan menos material y "
                "viajan muy compactos, vende piezas de repuesto para que los muebles duren más y desde alrededor de 2020 tiene en muchos países un "
                "servicio de recompra que compra a los clientes muebles de Ikea usados y los revende en sus tiendas. Algunos de sus frentes de "
                "cocina están hechos con botellas de PET recicladas. Sus metas para 2030 son usar solo materiales renovables o reciclados y ser clima "
                "positivo, reduciendo más gases de efecto invernadero en su cadena de valor de los que esa cadena emite. La mayor parte de esas "
                "emisiones está fuera de sus tiendas y camiones, en los materiales que compra, las fábricas de sus proveedores y la energía que "
                "usan sus productos en casa de los clientes; por eso pasó toda su iluminación a LED e invierte en energía eólica y solar. El caso "
                "pregunta dónde está Ikea en la escalera de las R y dónde está de verdad su carbono. Los kilos de la estantería y el reparto de la "
                "huella en las diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="La escalera de las R: Ikea ocupa cuatro peldaños, de R2 a R8",
                     fig=B.ex_ikea_ladder("es"),
                     cap="Los movimientos circulares de Ikea en la escalera de las R: diseño arriba, vida más larga en medio, materiales abajo.",
                     side=["La recompra y los repuestos mantienen en uso el producto entero, que vale más que reciclar su material; restaurar y "
                           "refabricar son los peldaños por subir."]),
                dict(case=True, t="Medirlo: con una segunda vida, el MIPS de una estantería baja un 48%", fig=B.ex_ikea_mips("es"),
                     cap="MIPS de una estantería con una vida y con una segunda vida (kilos y años ilustrativos).",
                     side=["La segunda vida añade 1 kg de piezas y 10 años de uso: el material por año de servicio cae casi a la mitad, e Ikea vende "
                           "dos veces la misma pieza."]),
                dict(case=True, t="El carbono por alcance: 95 de cada 100 toneladas de Ikea son de alcance 3", fig=B.ex_ikea_carbon("es"),
                     cap="La huella de Ikea en 100 cuadros por alcance, los pálidos recortados por sus palancas principales (reparto ilustrativo).",
                     side=["La electricidad renovable y el reparto eléctrico solo recortan 4 puntos; materiales, proveedores y productos en uso llevan "
                           "el plan, y 60 aún queda lejos del cero neto."]),
            ],
            trap="Reciclar no es la mejor opción circular: es el bucle más largo y el que menos valor conserva. Y un «neutro en carbono» comprado "
                 "sobre todo con compensaciones, sin contar el alcance 3, no es una estrategia climática.",
            sm=["Escalera de las R: diseño (rechazar, repensar, reducir) → vida más larga (reutilizar a readaptar) → reciclar, recuperar; MIPS por unidad de servicio.",
                "Alcances 1, 2 y 3; el 3 suele ser el mayor; recortar primero (cero neto ≈ 90%), compensar al final. El carbono de Ikea está sobre todo en el alcance 3."],
            rule="Recorta por alcance antes de compensar; mantén los productos en uso antes de reciclar.",
        )],
    ),
    dict(
        title="De la contratación a la jubilación: el ciclo de RRHH",
        lead="El talento solo es una ventaja si la contratación, la formación, la evaluación y la retribución funcionan como un único sistema al servicio de la estrategia.",
        mini=mini_hr(),
        gl="Planificar, reclutar o despedir, seleccionar, inducir, formar, evaluar, retribuir; cinco decisiones de RRHH alineadas con la estrategia.",
        steps=[dict(
            id="u8-hr-cycle",
            title="El ciclo de RRHH y las cinco decisiones estratégicas de RRHH",
            kp="El talento solo es una fuente de ventaja cuando todo el <b>ciclo de RR. HH.</b>, de la contratación a la jubilación, funciona como "
               "un único sistema al servicio de la estrategia: planificar cuántas personas y qué capacidades hacen falta, reclutar o reducir "
               "plantilla, seleccionar, desarrollar, evaluar, retribuir y retener a las personas hasta que se van. Por encima del ciclo están las "
               "<b>cinco decisiones estratégicas de RR. HH.</b>, sobre selección, evaluación, incentivos, desarrollo directivo y relaciones "
               "laborales, que deben encajar con la estrategia y entre sí.",
            fig=B.fig_hr_frame("es"),
            ft="El marco: el ciclo de RR. HH. y las cinco decisiones estratégicas",
            side=["El ciclo sigue a cada empleado de la planificación a la salida, dentro de un mercado y unas leyes laborales; las cinco "
                  "decisiones fijan la política de cada etapa."],
            cap="El ciclo de RR. HH. en tres franjas, atraer y seleccionar, desarrollar y retener, con la salida y las cinco decisiones estratégicas, "
                "sin empresas: el caso lo aplica a los repartidores de Glovo.",
            fig2=B.fig_sel_frame("es"),
            ft2="El marco: los cuatro resultados de una decisión de selección",
            side2=["Dos de los cuatro resultados son errores; un método válido y fiable reduce los dos, y la tasa de acierto y el talento perdido "
                   "miden lo bien que funciona."],
            cap2="La decisión de selección como una matriz de dos por dos y las medidas que se construyen sobre ella, sin cifras.",
            pts=[
                ("El ciclo sigue al empleado", "El ciclo tiene tres franjas. <b>Atraer y seleccionar</b> convierte la estrategia en un plan de "
                 "puestos (análisis, descripción y perfil del puesto), recluta candidatos o reduce plantilla y elige entre ellos. <b>Desarrollar</b> "
                 "incorpora a las personas al puesto mediante la acogida, la formación y el desarrollo directivo. <b>Retener</b> evalúa el "
                 "desempeño, retribuye y recompensa y ofrece una carrera, hasta que la salida, por baja voluntaria, jubilación o despido, reinicia la "
                 "planificación. Todo ocurre dentro de un entorno externo de mercado laboral, legislación laboral, sindicatos y tecnología que la "
                 "empresa no controla."),
                ("Planificar: reclutar o reducir plantilla", "La planificación compara las personas que necesita la estrategia con las que tiene la "
                 "empresa. Un déficit se cubre con reclutamiento, interno o externo, mediante portales de empleo, referencias, universidades o "
                 "headhunters; un exceso, con una reducción de plantilla que va del desgaste natural y la jubilación anticipada a los despidos. "
                 "Reducir plantilla es caro y visible: en España un despido improcedente cuesta 33 días de salario por año trabajado y uno objetivo "
                 "procedente 20, así que los planes basados en el desgaste y la jubilación anticipada son más baratos pero más lentos, y los mejores "
                 "suelen irse primero."),
                ("Selección: válida y fiable", "La selección filtra el grupo de candidatos que formó el reclutamiento. Cada decisión tiene cuatro "
                 "resultados: dos correctos, contratar a quien tendrá éxito y rechazar a quien fracasaría, y dos errores, aceptar a quien fracasa y "
                 "rechazar a quien habría tenido éxito. Un método es <b>válido</b> si sus resultados predicen el desempeño en el puesto y "
                 "<b>fiable</b> si da el mismo resultado cada vez; las muestras de trabajo y las entrevistas estructuradas suelen ser las más "
                 "válidas. La tasa de acierto (buenas contrataciones ÷ todos los contratados) mide el método, y el rendimiento del embudo dice "
                 "cuántos candidatos hay que atraer por cada contratación."),
                ("Desarrollar y retener", "La acogida presenta a los nuevos el puesto y la empresa; la formación crea capacidades dentro y fuera del "
                 "puesto (rotación, mentoría, e-learning); el desarrollo directivo prepara a los futuros directivos de forma formal o informal. La "
                 "retención depende de que la evaluación, la retribución y la carrera funcionen juntas. La rotación es un coste, "
                 "reclutamiento, formación y productividad perdida, así que una empresa cuya estrategia depende de personas con experiencia debe "
                 "invertir más en esta franja que una que puede sustituirlas con facilidad."),
                ("Cinco decisiones estratégicas", "El ciclo se dirige con cinco decisiones de política: <b>selección y promoción</b> (formar el "
                 "talento dentro o comprarlo fuera), <b>evaluación</b> (juzgar el proceso o los resultados), <b>incentivos</b> (pagar el puesto o el "
                 "rendimiento), <b>desarrollo directivo</b> (formar capacidades o detectarlas) y <b>relaciones laborales</b> (cómo trata la empresa "
                 "con los sindicatos y la participación de los empleados). No hay una única respuesta correcta: deben encajar con la estrategia "
                 "competitiva, un líder en costes que estandariza puestos, un diferenciador que invierte en capacidades escasas, y ser coherentes "
                 "entre sí."),
            ],
            how=["En un caso, recorre el ciclo etapa por etapa con los hechos del caso, enuncia después las cinco decisiones estratégicas tal como las "
                 "toma la empresa y contrasta cada una con la estrategia. Si hay números, calcula el coste de la decisión sobre personas, "
                 "indemnizaciones frente a desgaste o el coste por unidad de un contrato nuevo, y di qué opción encaja."],
            case=dict(name="Glovo", ctx=[
                "Glovo construyó su red de reparto con repartidores que trabajaban como autónomos: se daban de alta en la app, elegían sus "
                "horas y cobraban por pedido. El modelo se cuestionó en los tribunales y después en la ley. En septiembre de 2020 el Tribunal "
                "Supremo declaró que un repartidor de Glovo era trabajador por cuenta ajena, no autónomo, y la Ley Rider de 2021 presumió la "
                "relación laboral de los repartidores que trabajan a través de plataformas digitales y obligó a informar a los representantes de los "
                "trabajadores sobre los algoritmos que afectan a las condiciones de trabajo. En 2024 Glovo anunció que pasaría a sus repartidores en "
                "España a contratos laborales. El caso pregunta cómo cambia el contrato cada etapa del ciclo de RR. HH. y cada decisión estratégica, "
                "y cuánto cuesta. La planta de la diapositiva de cálculo es ficticia y las cifras en euros son ilustrativas."]),
            figs=[
                dict(t="Planificar: suprimir 60 puestos, despidos o desgaste (ejemplo resuelto 6)", fig=B.calc_cut("es"),
                     cap="Indemnizaciones frente a un plan suave en una planta ficticia, con los números del ejemplo resuelto 6.",
                     side=["Reducir plantilla con desgaste y jubilación anticipada cuesta una décima parte que los despidos improcedentes, pero lleva "
                           "18 meses y exige bonus de retención."]),
                dict(case=True, t="El ciclo sigue al empleado: el contrato cambia todas las etapas en Glovo", fig=B.ex_glovo_cycle("es"),
                     cap="El ciclo de RR. HH. de los repartidores de Glovo, con autónomos y con asalariados.",
                     side=["Con autónomos casi todo el ciclo pasaba por la app; el contrato laboral trae planificación, obligaciones de formación, "
                           "pago por hora y normas de despido."]),
                dict(case=True, t="Cinco decisiones estratégicas: de comprar capacidad a dirigir personas",
                     fig=B.ex_glovo_decisions("es"),
                     cap="Las cinco decisiones estratégicas de RR. HH. en Glovo antes y después del cambio de contrato.",
                     side=["Las decisiones se mueven juntas: los turnos piden jefes de equipo, el pago por hora pide evaluación por supervisores y "
                           "los asalariados traen la negociación colectiva."]),
                dict(case=True, t="Relaciones laborales: un asalariado debe hacer 1,95 pedidos por hora",
                     fig=B.ex_glovo_cost("es"),
                     cap="Coste por pedido de un repartidor asalariado frente a los 5 € que se pagaban por pedido (euros ilustrativos).",
                     side=["Un coste fijo por hora hace de la densidad el número clave: por debajo de 1,95 pedidos por hora cada pedido cuesta más "
                           "que antes; por encima, menos."]),
            ],
            trap="Reclutar no es seleccionar: el reclutamiento forma el grupo de candidatos y la selección lo filtra. Y la política de talento es "
                 "estrategia, no administración: las cinco decisiones deben cambiar cuando cambian la estrategia o la ley, como en Glovo.",
            sm=["Ciclo: planificar → reclutar o reducir plantilla → seleccionar → acoger, formar, desarrollar → evaluar, retribuir, retener → salida.",
                "Selección: los métodos válidos y fiables reducen los dos errores. Glovo: el contrato convierte capacidad comprada en personas dirigidas."],
            rule="Decide primero hacer o comprar; después orienta cada práctica de RR. HH. a la misma estrategia.",
        )],
    ),
    dict(
        title="Evaluación del desempeño y retribución",
        lead="Lo que se mide y se paga es lo que se obtiene: el método de evaluación y la fórmula del bonus son estrategia disfrazada.",
        mini=mini_perf(),
        gl="Siete métodos de evaluación, objetivos SMART o FAST, un mix retributivo; Glovo puntuaba por algoritmo, con una visión estrecha.",
        steps=[dict(
            id="u8-performance",
            title="Métodos de evaluación, objetivos y diseño de incentivos",
            kp="La <b>evaluación del desempeño</b> juzga cómo trabajan las personas frente a estándares de comportamiento o de resultados, para "
               "que la empresa pueda formarlas, retribuirlas y promoverlas; la <b>retribución</b> convierte después ese juicio en dinero y otras "
               "recompensas. El método, los objetivos y los pesos del bonus deciden lo que la gente hace de verdad, y por eso son estrategia "
               "disfrazada: lo que se mide y se paga es lo que se obtiene.",
            fig=B.fig_perf_frame("es"),
            ft="El marco: siete métodos de evaluación, objetivos SMART y FAST",
            side=["Los métodos más a la derecha cuestan más tiempo; los más altos dan una evidencia más específica y comparable. SMART revisa "
                  "cada objetivo; FAST lo mantiene vivo."],
            cap="Siete métodos de evaluación según su coste y lo específica que es su evidencia, y las dos listas de control de los objetivos, sin "
                "empresas: el caso sitúa en él los puestos de Glovo.",
            fig2=B.fig_pay_frame("es"),
            ft2="El marco: el mix retributivo y la cadena del incentivo",
            side2=["Cada parte del mix retributivo premia algo distinto; el bonus sigue una cadena del objetivo al pago, y un eslabón vago impide "
                   "calcularlo."],
            cap2="El mix retributivo y la cadena del objetivo al bonus con su fórmula, sin cifras.",
            pts=[
                ("Evaluación: qué se juzga", "Una evaluación puede juzgar una impresión global, comportamientos o resultados. El <b>ensayo "
                 "escrito</b> y la <b>escala gráfica</b> son baratos pero vagos; la <b>comparación multipersonal</b> ordena a las personas entre sí "
                 "y tiene riesgos legales y de clima; el <b>incidente crítico</b> recoge ejemplos reales de buenas y malas conductas; las <b>BARS</b> "
                 "(escalas de calificación ancladas en conductas) anclan cada punto de la escala en una conducta real del puesto; la <b>APO</b> "
                 "(dirección por objetivos, MBO) juzga resultados frente a objetivos pactados de antemano; y el <b>360°</b> reúne las opiniones del "
                 "jefe, los compañeros, los colaboradores y los clientes. Cuanto más específica es la evidencia, más tiempo cuesta el método."),
                ("Ajustar el método al puesto", "El método adecuado depende de lo que controla el puesto. Cuando la persona controla resultados "
                 "medibles, la APO juzga lo que importa; cuando los resultados dependen de otros o llegan tarde, los métodos de conducta como las "
                 "BARS juzgan lo que la persona puede influir; para directivos cuyo trabajo se ve desde muchos lados, el 360° añade las opiniones que "
                 "un jefe solo no ve. Un único método para todos es más barato, pero juzga algunos puestos por cosas que no controlan, lo que parece "
                 "injusto y lleva a conductas equivocadas."),
                ("Objetivos: SMART y FAST", "Los objetivos unen la evaluación con la estrategia. <b>SMART</b> revisa cómo se redacta cada "
                 "objetivo: específico, medible, alcanzable, realista y con plazo. <b>FAST</b> (tratado a menudo, ambicioso, específico, "
                 "transparente) añade cómo se usan los objetivos durante el año: revisados a menudo y no una sola vez, exigentes y no cómodos, y "
                 "visibles para que los equipos se alineen. Un objetivo que no pasa una de las dos pruebas no se puede evaluar con justicia, y por "
                 "tanto tampoco pagar con justicia."),
                ("El mix retributivo", "La retribución total mezcla varias partes, y cada una premia algo distinto: el <b>salario fijo</b> paga el "
                 "puesto, las capacidades, el mercado y la antigüedad; el <b>variable</b> premia los resultados del año; las <b>acciones</b> atan a "
                 "las personas al valor a largo plazo; los <b>beneficios sociales</b>, como el seguro médico, la comida o el transporte, aportan "
                 "valor fiscal y de retención; y el <b>salario emocional</b>, flexibilidad, formación y clima, premia sin dinero. El mix sigue a la "
                 "estrategia: más variable donde los resultados son medibles e individuales, más fijo y largo plazo donde importan la cooperación y la "
                 "paciencia."),
                ("Diseño de incentivos", "Un bonus sigue una cadena, objetivo, evaluación del logro, peso, puntos obtenidos y pago, de modo que "
                 "bonus = bonus objetivo × Σ (peso × logro). La gente optimiza lo que pesa, así que los pesos deben estar en los inductores de la "
                 "estrategia, pocos para que importen, con mínimos y topes que limiten las trampas. Un bonus solo sobre volumen compra volumen, a "
                 "menudo con descuentos o promociones; uno solo sobre el beneficio a corto plazo recorta la inversión. Unos pesos equilibrados pagan "
                 "menos por el crecimiento equivocado y más por el correcto."),
            ],
            how=["En un caso, asigna un método de evaluación a cada puesto clave con una razón, reescribe un objetivo para que pase SMART y FAST y "
                 "calcula el bonus a partir del objetivo, los pesos y el logro. Después muestra qué premia el esquema actual y lleva los pesos a los "
                 "inductores de la estrategia."],
            case=dict(name="Glovo", ctx=[
                "Con repartidores autónomos, Glovo evaluaba y recompensaba a través de su app: una puntuación de excelencia hecha con las "
                "valoraciones de clientes y socios, el trabajo en las horas de más demanda y la fiabilidad decidía qué repartidores podían reservar "
                "antes las siguientes franjas, y el pago era por pedido. Cuando el Tribunal Supremo declaró en 2020 que un repartidor era trabajador "
                "por cuenta ajena, este tipo de puntuación formó parte de las pruebas de que la plataforma dirigía el trabajo, y la Ley Rider de 2021 "
                "obligó a las plataformas a compartir con los representantes de los trabajadores las reglas de los algoritmos que afectan a las "
                "condiciones de trabajo. Con repartidores asalariados y una gran plantilla de directores de ciudad, agentes de soporte e "
                "ingenieros, Glovo necesita métodos de evaluación e incentivos para puestos muy distintos. El caso pregunta cómo evaluar cada puesto "
                "y qué debe premiar el bonus de un director de ciudad. Los objetivos, los pesos y las cifras en euros de las diapositivas son "
                "ilustrativos."]),
            figs=[
                dict(case=True, t="Evaluación: la puntuación de Glovo, barata y específica, medía disponibilidad",
                     fig=B.ex_glovo_score("es"),
                     cap="Cómo funcionaba la puntuación de los repartidores de Glovo y cómo sale ante las pruebas de una buena evaluación.",
                     side=["Un algoritmo la hacía barata y específica; su fallo era lo que medía, tanto la disponibilidad como el servicio, y que "
                           "los repartidores no podían revisar las reglas."]),
                dict(case=True, t="Ajustar el método al puesto: tres puestos de Glovo, tres métodos",
                     fig=B.ex_glovo_match("es"),
                     cap="Tres puestos de Glovo y el método que encaja con lo que controla cada uno (ilustrativo).",
                     side=["El director de ciudad controla resultados medibles, el agente de soporte su conducta en cada chat y al jefe de equipo lo "
                           "ven muchas personas: tres puestos, tres métodos."]),
                dict(case=True, t="Objetivos: un objetivo FAST da 3.000 € del bonus de un director de ciudad", fig=B.ex_glovo_goal("es"),
                     cap="Un objetivo de un director de ciudad de Glovo comprobado con SMART y FAST, y lo que paga cada resultado (ilustrativo).",
                     side=["Llegar a medio camino de 1,8 a 2,2 pedidos por hora de repartidor es un 50% de logro; con un peso del 30% gana el 15% de "
                           "un bonus objetivo de 20.000 €."]),
                dict(case=True, t="Diseño de incentivos: 80% en pedidos paga el 108%; el equilibrado, el 57%",
                     fig=B.ex_glovo_bonus("es"),
                     cap="El bonus de un director de ciudad con un esquema antiguo centrado en pedidos y con uno equilibrado (logro y euros ilustrativos).",
                     side=["Los pedidos subieron un 10% gracias a las promociones y la contribución por pedido no: el esquema equilibrado paga la "
                           "productividad y el servicio, no el volumen comprado."]),
            ],
            trap="No pagues solo lo fácil de contar: un bonus solo sobre volumen compra volumen con descuentos y promociones, y uno solo sobre el "
                 "beneficio a corto plazo recorta la inversión. Y un algoritmo que puntúa a personas sigue siendo una evaluación: sus criterios "
                 "deben ser válidos y conocidos.",
            sm=["Siete métodos del ensayo al 360°: más evidencia específica cuesta más tiempo; ajustar el método a lo que controla el puesto; objetivos SMART y FAST.",
                "Bonus = objetivo × Σ (peso × logro); pesos en los inductores de la estrategia. Glovo: el 80% en pedidos pagaba volumen comprado."],
            rule="Obtienes lo que pagas: pondera el bonus según los inductores de la estrategia.",
        )],
    ),
]

EXS = [
    ("Brisamar Seguros (ficticia) vende seguros de hogar solo a través de 300 agentes independientes: 400.000 pólizas con una prima media de 320 €, "
     "con una comisión del 15% para el agente. El consejo quiere una app en la que los clientes gestionen su póliza y den partes de siniestros. ¿En qué "
     "modelo de negocio digital está, hacia dónde la movería la app y qué está en juego?",
     "<p><b>Hoy: proveedor</b> (conocimiento parcial del cliente final, cadena de valor gestionada a través de agentes), como las aseguradoras que venden "
     "por agentes independientes en el curso.</p><p><b>La app la mueve hacia omnicanal</b>: sería dueña de la relación y de los datos de siniestros. "
     "Primas = 400.000 × 320 € = 128 M€; comisiones = 15% = 19,2 M€. Si el 25% de las renovaciones pasa a la app con un coste de servicio del 5%, el "
     "ahorro es (15% − 5%) × 25% × 128 M€ = <b>3,2 M€ al año</b>.</p><p><b>Riesgo:</b> conflicto de canal con los agentes, que hoy venden el 100%. "
     "Mantenerlos para el asesoramiento y las ventas nuevas, y pagarles una comisión menor por las renovaciones online para que no luchen contra la app.</p>"),
    ("Una suscripción ficticia de kits de comida cobra 60 € al mes con un margen bruto del 35%, pierde el 10% de sus suscriptores cada mes y gasta 90 € "
     "en captar a cada nuevo suscriptor. ¿Es sano el modelo? ¿Qué tasa de abandono, o qué CAC, darían un LTV / CAC = 3?",
     "<p>LTV = 60 × 35% / 10% = 21 / 0,10 = <b>210 €</b>; LTV / CAC = 210 / 90 = <b>2,3</b>, por debajo de 3: cada nuevo suscriptor apenas se amortiza.</p>"
     "<p>Para un ratio de 3 con un CAC de 90 €, el LTV debe ser 270 €, así que abandono = 21 / 270 = <b>7,8%</b>. O, con el abandono sin cambios, el CAC "
     "debe bajar a 210 / 3 = <b>70 €</b>.</p><p>La retención es la palanca más barata: la opción de saltarse una semana y la variedad del menú atacan "
     "directamente el abandono.</p>"),
    ("Una app ficticia de reparto de supermercado tiene una cesta media de 40 €, cobra una comisión del 20% y una tarifa de envío de 2,90 €, paga a los "
     "repartidores 5 € por pedido, gasta 1,50 € por pedido en promociones y paga un 2% de la cesta en comisiones de tarjeta. ¿Cuál es la contribución "
     "por pedido y cuántos pedidos al mes cubren 900.000 € de costes fijos?",
     "<p>Contribución = 40 × 20% + 2,90 − 5 − 1,50 − 40 × 2% = 8 + 2,90 − 5 − 1,50 − 0,80 = <b>3,60 €</b> por pedido.</p>"
     "<p>Punto muerto = 900.000 / 3,60 = <b>250.000 pedidos al mes</b>, unos 8.300 al día. Las palancas son la densidad (más pedidos por hora de "
     "repartidor bajan los 5 €) y menos promociones cuando el efecto de red ya retiene a los clientes.</p>"),
    ("Una empresa de alimentación ficticia puntúa sus temas (grupos de interés, negocio) de 1 a 5: residuos de envases (4,5; 4,2), agua en las granjas "
     "(3,8; 4,4), sal y azúcar (4,6; 3,2), renta de los agricultores (4,0; 2,9), energía de las plantas (3,0; 3,8), diversidad del consejo (2,8; 2,0). "
     "Con un umbral de 3,5 en los dos ejes, ¿qué temas son materiales y qué debe hacer?",
     "<p><b>Materiales</b> (los dos ≥ 3,5): residuos de envases y agua en las granjas. Cada uno necesita un objetivo y un indicador, p. ej., envases 100% "
     "reciclables en 2028 (% de toneladas) y −20% de litros por kg de producto en 2030.</p><p><b>Preocupaciones de los grupos de interés</b> (grupos de "
     "interés alto, negocio más bajo): sal y azúcar y renta de los agricultores: gestionar e informar; la sal y el azúcar están cerca de la línea y "
     "podrían volverse materiales con impuestos sobre el azúcar. <b>Riesgo de negocio</b>: energía de las plantas (3,8 negocio): gestionarla como un "
     "coste. <b>Vigilar</b>: diversidad del consejo.</p>"),
    ("Un fabricante ficticio emite 20 kt de CO2e en el alcance 1, 30 kt en el alcance 2 y 150 kt en el alcance 3. Sus objetivos para 2030 son −50% en "
     "los alcances 1 y 2 y −30% en el alcance 3. ¿Cuántas toneladas debe recortar, qué parte del total es el alcance 3 y cuánto le costaría declararse "
     "neutro en carbono comprando compensaciones a un supuesto de 15 € por tonelada tras los recortes?",
     "<p>Recortes: alcances 1 + 2 = 50 kt × 50% = 25 kt; alcance 3 = 150 × 30% = 45 kt; total <b>70 kt</b> de 200 kt = 35%.</p>"
     "<p>El alcance 3 es 150 / 200 = <b>75%</b> del total: el plan depende de los proveedores y del uso de sus productos, no de sus propias plantas.</p>"
     "<p>Residual = 130 kt × 15 € = <b>1,95 M€ al año</b> en compensaciones: caro y débil, porque los estándares de cero neto esperan antes recortes "
     "de en torno al 90%.</p>"),
    ("Una planta ficticia de 600 empleados debe suprimir 60 puestos en 18 meses. Las bajas naturales son del 6% al año, el salario medio es de 30.000 € "
     "y la antigüedad media, de 10 años. Compara despidos improcedentes ahora con un plan basado en el desgaste natural y la jubilación anticipada.",
     "<p>Despido improcedente: 30.000 / 365 × 33 × 10 = 27.100 € por persona; 60 personas = <b>1,63 M€</b> (despido objetivo procedente: 20 días, "
     "16.400 € cada uno, 0,99 M€).</p><p>Desgaste: 600 × 6% × 1,5 años = <b>54 salidas</b> en 18 meses; las otras 6 pueden venir de jubilaciones "
     "anticipadas o bajas voluntarias, unos 6 × 27.000 € = 0,16 M€.</p><p>El plan suave es diez veces más barato y protege el clima laboral, pero es "
     "más lento, y quienes se van voluntariamente suelen ser los mejores: añade bonus de retención para los puestos clave.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u8-dbm': 'MIT CISR cruza dos preguntas: cuánto sabe la empresa de su cliente final y si gestiona su propia cadena u orquesta un ecosistema. Los cuatro modelos son proveedor, omnicanal, productor modular y conductor de ecosistema; este último lidera en crecimiento y margen.',
    'u8-platforms': 'Una plataforma conecta grupos y cobra una comisión; el D2C vende sin minorista y conserva su margen a cambio de logística, adquisición y datos del cliente; una suscripción cobra cada mes y depende de cuánto permanecen los clientes. Cada una tiene su aritmética.',
    'u8-esg': 'ESG es cómo juzgan inversores y reguladores a una empresa más allá de sus cuentas; los 17 ODS de la ONU (2015, para 2030) muestran dónde puede contribuir; la matriz de materialidad elige los temas que importan a los grupos de interés y al negocio. Solo los temas materiales tienen objetivo con indicador, responsable y presupuesto.',
    'u8-circular': 'La economía circular sustituye el tomar-fabricar-usar-tirar por bucles, ordenados en la escalera de las R desde rechazar y reducir hasta reciclar y valorizar energía. El carbono se cuenta por alcance, se recorta donde es mayor y solo se compensa lo que no se puede recortar.',
    'u8-hr-cycle': 'El talento es ventaja cuando el ciclo de RR. HH., de la incorporación a la salida (planificar, reclutar o recortar, seleccionar, desarrollar, evaluar, pagar, retener), funciona como un sistema. Cinco decisiones estratégicas (selección, evaluación, incentivos, desarrollo directivo, relaciones laborales) deben encajar con la estrategia y entre sí.',
    'u8-performance': 'La evaluación juzga el desempeño frente a estándares de conducta o resultados para formar, pagar y promover; la retribución lo convierte en recompensas. Método, objetivos y pesos del bonus deciden lo que hace la gente: se obtiene lo que se mide y se paga.',
}
