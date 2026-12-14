"""Unidad 5: las cifras detrás de una respuesta de estrategia (la rama de rentabilidad del mapa del caso): árbol de rentabilidad, punto muerto,
GAO, VAN, economía unitaria y los KPI de los anexos, con Starbucks como el caso que recorre la unidad. Las figuras de los pasos se dibujan en
bilingual/u05.py; cada cifra se comprobó con un pequeño script."""
from svg import Svg, C, text_width
import bilingual.u05 as B

N = 5
TITLE = "Las cifras: árbol de rentabilidad, punto muerto y VAN"
SHORT = "Las cifras"

INTRO = [
    'La unidad 5 convierte las cifras de un caso en un argumento: árbol de beneficios, punto muerto, apalancamiento operativo, plazo de recuperación, VAN y TIR, economía unitaria (CAC, LTV, abandono) y márgenes y rentabilidades (EBITDA, ROE, ROI, OEE).',
    'En el examen responde dónde se pierde el beneficio, si compensa una tienda, una rebaja o una inversión y qué riesgo tiene la estructura de costes.',
    'Un caso la recorre: Starbucks, con sus cifras publicadas.',
]

KEYWORDS = [
    ("Margen de contribución", "precio menos coste variable por unidad: lo que cada venta adicional aporta para cubrir los costes fijos."),
    ("Punto muerto (umbral de rentabilidad)", "el volumen con el que los ingresos igualan el coste total: costes fijos / contribución unitaria."),
    ("Grado de apalancamiento operativo (GAO)", "contribución / EBIT: la variación en % del EBIT por cada 1% de variación de las ventas."),
    ("VAN", "valor actual de los flujos de caja futuros al coste de capital, menos la inversión; si es positivo, crea valor."),
    ("TIR", "la tasa de descuento con la que el VAN es cero; se compara con el coste de capital."),
    ("LTV / CAC", "el margen que aporta un cliente durante su vida frente a lo que costó captarlo; objetivo, por encima de 3."),
    ("EBITDA", "resultado de explotación antes de amortizaciones; una medida aproximada de la generación de caja operativa."),
    ("ROE (rentabilidad financiera)", "beneficio neto / fondos propios; DuPont lo descompone en margen neto × rotación de activos × apalancamiento."),
]

SM_BIG = dict(
    title="Las fórmulas que hay que tener listas en el examen",
    sm=[
        "<b>Ingresos</b> = clientes × frecuencia de compra × ticket medio; <b>beneficio</b> = ingresos − costes fijos − costes variables.",
        "<b>Punto muerto en unidades</b> = costes fijos / (precio − coste variable); en ingresos = costes fijos / ratio de contribución; "
        "<b>margen de seguridad</b> = (previsto − punto muerto) / previsto.",
        "<b>GAO</b> = contribución / EBIT = %ΔEBIT / %Δventas; el EBIT se vuelve negativo si las ventas caen más de 1 / GAO.",
        "<b>VAN</b> = Σ FC<sub>t</sub> / (1 + r)<sup>t</sup> − I<sub>0</sub>; <b>TIR</b>: la r que hace VAN = 0; <b>plazo de recuperación</b>: "
        "años hasta que la caja acumulada se vuelve positiva.",
        "<b>LTV</b> = margen mensual por cliente / abandono mensual; <b>LTV / CAC</b> por encima de 3; <b>recuperación del CAC</b> = CAC / margen mensual.",
        "<b>ROE</b> = margen neto × rotación de activos × activos / fondos propios; <b>OEE</b> = disponibilidad × rendimiento × calidad.",
    ],
    rule="Cada cifra acaba en «por tanto…»: lo que significa para la decisión.",
)


def _d(v, dec):
    """Decimal con coma: 0.909, 3 -> '0,909'."""
    return ("%.*f" % (dec, v)).replace(".", ",")


def mini_profit_tree():
    s = Svg(200, 110, "El beneficio se divide en ingresos (clientes por visitas por ticket) y costes (fijos más variables).")
    s.box(68, 4, 64, 20, "Beneficio", tone="solid_dark", size=10, bold=True, rx=5, pad=2)
    s.line(100, 24, 58, 36, color="muted")
    s.line(100, 24, 158, 36, color="muted")
    s.box(10, 36, 96, 20, "Ingresos", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(124, 36, 70, 20, "Costes", tone="grey", size=10, bold=True, rx=5, pad=2)
    for x, t in [(2, "clien."), (42, "visit."), (82, "ticket")]:
        s.box(x, 66, 30, 20, t, tone="white", size=9, rx=4, pad=1)
    s.text(37, 80, "×", size=10, bold=True)
    s.text(77, 80, "×", size=10, bold=True)
    s.box(122, 66, 32, 20, "fijos", tone="white", size=9, rx=4, pad=1)
    s.text(159, 80, "+", size=10, bold=True)
    s.box(164, 66, 32, 20, "var.", tone="white", size=9, rx=4, pad=1)
    s.line(57, 56, 57, 65, color="muted")
    s.line(159, 56, 159, 62, color="muted")
    s.text(100, 104, "sigue la rama que se movió", size=9.5, color="orange", bold=True)
    return s.render()


def mini_breakeven():
    s = Svg(200, 110, "El ticket de una visita, 4,50 euros, dividido en 1,35 de coste variable y 3,15 de contribución; 420.000 euros de costes fijos entre 3,15 dan 133.000 visitas.")
    s.text(100, 12, "una visita = 4,50 €", size=9.5, bold=True)
    s.rect(10, 18, 54, 24, fill="red_s", stroke="red", rx=3)
    s.text(37, 34, "var. 1,35", size=9, color="red", bold=True)
    s.rect(64, 18, 126, 24, fill="green_s", stroke="green", rx=3)
    s.text(127, 34, "contribución 3,15 €", size=9, color="green", bold=True)
    s.text(100, 66, "420.000 € fijos ÷ 3,15 €", size=10)
    s.text(100, 86, "= 133.000 visitas", size=10.5, bold=True)
    s.text(100, 102, "punto muerto: 365 al día", size=9.5, color="muted")
    return s.render()


def mini_dol():
    s = Svg(200, 110, "Una palanca con el punto de apoyo cerca del extremo izquierdo: un pequeño empujón en las ventas mueve mucho el EBIT en el extremo largo.")
    x1, y1, x2, y2 = 14, 76, 188, 36
    fx = 50
    fy = y1 + (y2 - y1) * (fx - x1) / (x2 - x1)
    s.line(x1, y1, x2, y2, color="fg", sw=3)
    s.polygon([(fx - 9, fy + 16), (fx + 9, fy + 16), (fx, fy + 1)], fill="blue", stroke="blue")
    s.arrow(22, 50, 22, 68, color="orange", sw=2)
    s.text(8, 44, "ventas −1%", size=9.5, color="orange", bold=True, anchor="start")
    s.arrow(180, 30, 180, 4, color="red", sw=2.4)
    s.text(172, 22, "EBIT ±7%", size=9.5, color="red", bold=True, anchor="end")
    s.text(fx, fy + 28, "costes fijos", size=9, color="blue", bold=True)
    s.text(140, 92, "palanca larga =", size=9.5, color="fg")
    s.text(140, 105, "GAO alto", size=9.5, color="fg", bold=True)
    return s.render()


def mini_npv():
    s = Svg(200, 110, "Cinco monedas que encogen a lo largo de cinco años: un euro futuro vale menos hoy con una tasa de descuento del 10 por ciento.")
    vals = [1 / 1.1 ** t for t in range(5)]
    x = 20
    for t, v in enumerate(vals):
        r = 17 * v
        s.circle(x, 52, r, tone="blue" if t else "solid_blue", text=_d(v, 2), size=9, bold=True)
        s.text(x, 86, "hoy" if t == 0 else "año %d" % t, size=9, color="muted")
        x += 2 * r + 9 if t < 4 else 0
    s.text(100, 14, "1 € futuro vale menos hoy", size=9.5, bold=True)
    s.text(100, 104, "÷ (1 + 10%) cada año", size=9.5, color="blue", bold=True)
    return s.render()


def mini_unit_economics():
    s = Svg(200, 110, "Un cubo que pierde agua: la captación mete clientes con un coste y las bajas los dejan escapar por el fondo.")
    s.polygon([(62, 30), (138, 30), (128, 92), (72, 92)], fill="white", stroke="fg", sw=1.6)
    s.polygon([(66, 52), (134, 52), (128, 92), (72, 92)], fill="blue_s", stroke="none", sw=0)
    s.arrow(30, 8, 86, 29, color="green", sw=1.6, curve=-12)
    s.text(4, 18, "CAC", size=10, color="green", bold=True, anchor="start")
    s.arrow(118, 93, 150, 106, color="red", sw=1.6)
    s.text(154, 100, "bajas", size=10, color="red", bold=True, anchor="start")
    s.text(100, 76, "LTV", size=10, color="blue", bold=True)
    s.text(168, 40, "LTV / CAC", size=9.5, bold=True)
    s.text(168, 54, "> 3", size=10, bold=True, color="green")
    return s.render()


def mini_kpis():
    s = Svg(200, 110, "DuPont como tres círculos: margen por rotación de activos por apalancamiento es igual al ROE.")
    items = [(26, "margen", "6%"), (82, "rota-\nción", "1,25×"), (138, "apa-\nlanca-\nmiento", "2,0×")]
    for x, t, v in items:
        s.circle(x, 44, 21, tone="blue", text=t, size=9, bold=True)
        s.text(x, 84, v, size=10, bold=True, color="blue")
    s.text(54, 48, "×", size=12, bold=True)
    s.text(110, 48, "×", size=12, bold=True)
    s.text(176, 40, "=", size=12, bold=True)
    s.text(178, 58, "ROE", size=10, bold=True, color="green")
    s.text(178, 84, "15%", size=10, bold=True, color="green")
    s.text(100, 104, "¿qué palanca movió la rentabilidad?", size=9.5, color="fg")
    return s.render()


CHAPTERS = [
    dict(
        title="El árbol de rentabilidad",
        lead="Dividir el beneficio en ingresos y costes, y los ingresos en clientes, frecuencia y ticket, hasta que una hoja explique el cambio.",
        mini=mini_profit_tree(),
        gl="Beneficio = clientes × frecuencia × ticket − costes fijos − variables; hay que seguir la rama que se movió.",
        steps=[dict(
            id="u5-profit-tree",
            title="¿Adónde fue el beneficio? Bajar por el árbol de rentabilidad",
            kp="El <b>árbol de rentabilidad</b> descompone el beneficio en los factores sobre los que un directivo puede actuar. El beneficio son "
               "los <b>ingresos</b> menos los <b>costes</b>; los ingresos son <b>número de clientes × frecuencia de compra × ticket medio</b>; los "
               "costes son <b>variables</b>, que suben con cada unidad vendida, más <b>fijos</b>, que no se mueven sea cual sea el volumen. "
               "Comparar cada nodo con el año anterior, el plan o un rival y seguir la rama que se movió convierte «el beneficio bajó» en un solo "
               "factor que se puede explicar y valorar.",
            rule="Seguir la rama que se movió, hasta un solo factor, y poner precio a la solución.",
            fig=B.fig_tree_frame("es"),
            ft="El marco: el beneficio dividido en los factores sobre los que actuar",
            side=["Se lee de izquierda a derecha: cada nodo se calcula con los de su derecha, así que todo cambio del beneficio está en alguna "
                  "hoja, y cada hoja tiene sus palancas."],
            cap="El árbol de rentabilidad sin cifras: el beneficio en ingresos y costes, los ingresos en tres factores que se multiplican, los "
                "costes en variables y fijos, y las palancas que actúan sobre cada hoja.",
            pts=[
                ("Ingresos o costes",
                 "La primera división separa dos problemas. Una caída de los ingresos es un problema de mercado (los clientes se fueron, "
                 "vinieron menos o gastaron menos), que explican los rivales, los sustitutivos o los compradores; una subida de los "
                 "costes es un problema de operaciones, que se explica en la cadena de valor. Se dice primero qué lado se movió, con "
                 "cifras."),
                ("Clientes × frecuencia × ticket",
                 "Los ingresos son tres factores que se multiplican, con causas distintas: clientes (alcance, segmentos, canales, "
                 "conversión), frecuencia (hábito, fidelidad, suscripciones) y ticket medio (precio, mix, venta adicional). Una caída "
                 "del 10% en uno es una caída del 10% de los ingresos, y la subida de uno puede esconder la caída de otro."),
                ("Costes variables y fijos",
                 "Los costes variables (materiales, envases, distribución, comisiones de tarjeta, energía por unidad) suben con cada "
                 "unidad vendida; los fijos (alquiler, salarios, seguros, amortizaciones, estructura) no cambian dentro de un rango de "
                 "volumen. Precio menos coste variable es la contribución unitaria, que une el árbol con el punto muerto y el "
                 "apalancamiento operativo."),
                ("Seguir la rama que se movió",
                 "Se ponen los dos periodos uno junto a otro y se baja solo donde la cifra cambió. Se valora cada hoja que se movió: un "
                 "efecto volumen (variación de unidades × contribución anterior) y un efecto ticket (variación del ticket × unidades "
                 "nuevas). Deben sumar la variación del beneficio, así que el árbol tiene que ser MECE, mutuamente excluyente y "
                 "colectivamente exhaustivo."),
                ("De la hoja a la palanca",
                 "El árbol acaba en una recomendación: las palancas junto a la hoja que se movió son las opciones, cada una valorada en "
                 "beneficio al año (una visita más, un cliente más, diez céntimos más de ticket). Una palanca que no toca esa hoja rara "
                 "vez resuelve el problema."),
            ],
            how=["Se abre con la rama que se movió y su tamaño, después la hoja y por qué, y al final la palanca con su valor en euros. "
                 "La hoja dice la herramienta: las cinco fuerzas para los clientes, la cadena de valor para los costes."],
            case=dict(name="Starbucks", ctx=[
                "En 2024 Starbucks tenía un problema de tráfico. En el último trimestre de su ejercicio, las ventas de las tiendas de "
                "Estados Unidos abiertas más de un año cayeron un 6%: las transacciones bajaron un 10% mientras el ticket medio subía "
                "un 4%, tras años de subidas de precio y largas esperas en horas punta. En septiembre de 2024 fichó como consejero "
                "delegado a Brian Niccol, que había reflotado Chipotle; su plan «Back to Starbucks» buscaba recuperar visitas con una "
                "carta más sencilla, un servicio más rápido y menos descuentos. Las cifras siguen esos porcentajes en un mercado "
                "ilustrativo de 2,0 millones de clientes."]),
            figs=[
                dict(case=True, t="Ingresos o costes: la caída vino de los ingresos, y ningún coste subió",
                     fig=B.ex_rev_costs("es"),
                     cap="Los factores del beneficio de Starbucks en un mercado ilustrativo, cada uno como variación del año 1 al año 2.",
                     side=["Los variables bajaron solo con las visitas y los fijos no se movieron: el problema es de mercado, las visitas por "
                           "cliente pasaron de 30 a 27 al año."]),
                dict(case=True, t="Seguir la rama que se movió: −19,8 M€ por visitas, +10,8 M€ por ticket",
                     fig=B.ex_bridge("es"),
                     cap="El mismo mercado línea a línea en millones de euros, y el puente del beneficio del año 1 al del año 2.",
                     side=["Cada visita perdida se lleva su contribución, 4,80 € − 1,50 € = 3,30 €, no su ticket: el coste variable que ahorra "
                           "ya está restado, y los efectos suman −9,0 M€."]),
                dict(case=True, t="De la hoja a la palanca: recuperar una visita al año vale 7,0 M€",
                     fig=B.ex_levers("es"),
                     cap="Cinco palancas valoradas con las cifras del año 2, en millones de euros de beneficio al año, frente a la caída de 9,0 M€.",
                     side=["Recuperar visitas actúa sobre la hoja que se movió, que es lo que busca Back to Starbucks; las dos palancas de costes "
                           "suman 6,1 M€ y no cierran la brecha solas."]),
            ],
            trap="El árbol tiene que ser MECE: el ticket ya incluye el precio, así que el precio no es una rama aparte, y el «marketing» es una "
                 "palanca, no un factor. Una visita perdida se valora por su contribución, no por su ticket, o el coste variable que ahorra se "
                 "cuenta dos veces.",
            sm=["Beneficio = clientes × frecuencia × ticket − costes variables − fijos; seguir la rama que se movió y valorar cada hoja.",
                "Starbucks (euros ilustrativos): las visitas −10% costaron 19,8 M€, el ticket +4% sumó 10,8 M€; recuperar una visita al año "
                "vale 7,0 M€."],
        )],
    ),
    dict(
        title="Costes fijos y variables, punto muerto",
        lead="Contribución por unidad, costes fijos y el volumen que los cubre: la primera prueba de cualquier plan, tienda o cambio de precio.",
        mini=mini_breakeven(),
        gl="Punto muerto = costes fijos / (precio − coste variable); se compara con el volumen previsto: eso es el margen de seguridad.",
        steps=[dict(
            id="u5-breakeven",
            title="El punto muerto de una tienda nueva",
            kp="Los costes son <b>fijos</b>, que no cambian con el volumen a corto plazo, o <b>variables</b>, que suben con cada unidad. Cada "
               "unidad vendida aporta un <b>margen de contribución</b>, precio menos coste variable, que primero cubre los costes fijos y después "
               "se convierte en beneficio. El <b>punto muerto</b> es el volumen con el que los ingresos igualan el coste total, y el "
               "<b>margen de seguridad</b> es cuánto queda el volumen previsto por encima de él.",
            rule="Punto muerto = fijos / (precio − variable), siempre frente al volumen realista.",
            fig=B.fig_be_frame("es"),
            ft="El marco: donde los ingresos alcanzan al coste total",
            side=["Los ingresos parten de cero y el coste total de los fijos; la diferencia entre sus pendientes es la contribución unitaria: "
                  "cuanto mayor, antes se cruzan."],
            cap="El gráfico del punto muerto sin cifras, con las cuatro fórmulas que lo leen.",
            pts=[
                ("Costes fijos y variables",
                 "La división depende del horizonte y de la decisión. En un año, el alquiler de una tienda, su encargado y sus equipos "
                 "son fijos; el café, la leche, los vasos y las comisiones de tarjeta de cada pedido son variables; las horas de "
                 "plantilla quedan en medio. Se clasifica para la decisión concreta: qué cambia si se vende una unidad más, o si la "
                 "tienda no abre."),
                ("Margen de contribución",
                 "Precio menos coste variable es lo que cada unidad aporta para cubrir los costes fijos; dividido por el precio es el "
                 "ratio de contribución. La contribución es lo que vale una venta: una venta perdida la cuesta y un descuento sale "
                 "directamente de ella, así que las bajadas de precio hacen más daño donde es pequeña."),
                ("Punto muerto",
                 "Punto muerto en volumen = costes fijos ÷ contribución unitaria; en ingresos = costes fijos ÷ ratio de contribución. Es "
                 "la primera prueba de una tienda, un producto o una planta nuevos. Supone precio, coste variable unitario y costes "
                 "fijos constantes: se dicen los supuestos y se recalcula si hace falta más capacidad."),
                ("Margen de seguridad",
                 "El margen de seguridad, (volumen previsto − punto muerto) ÷ volumen previsto, es cuánto puede caer el volumen antes de "
                 "que el beneficio se convierta en pérdida: un 5% es frágil, un 30% holgado. Es la inversa del apalancamiento operativo "
                 "en ese volumen (GAO = 1 ÷ margen de seguridad)."),
                ("Probar un cambio de precio",
                 "Una bajada de precio reduce la contribución de cada unidad y sube el punto muerto: volumen necesario = volumen "
                 "anterior × contribución anterior ÷ contribución nueva. El volumen necesario sube más, en porcentaje, que lo que baja "
                 "el precio, porque la bajada sale entera de la contribución. Así se explican las guerras de precios (el reloj de "
                 "Bowman)."),
            ],
            how=["Se calcula el punto muerto en la unidad del propio caso (visitas al día, habitaciones por noche), se compara con el "
                 "volumen previsto, se convierte la diferencia en margen de seguridad y se juzga frente al riesgo de la demanda."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks cerró su ejercicio 2024 con 40.199 tiendas en el mundo: un 52% gestionadas por la propia empresa y un 48% "
                "con licencia, en manos de socios como operadores de aeropuertos, supermercados y librerías. Una tienda propia soporta "
                "sus propios costes fijos, sobre todo alquiler, plantilla y equipos, así que cada local nuevo plantea cuántas visitas "
                "al día los cubren. Desde finales de 2024 la nueva dirección se apoya además menos en los descuentos para recuperar "
                "tráfico, lo que cambia la contribución de cada visita. Las cifras de la tienda (5,00 € por visita, 1,50 € de coste "
                "variable, 511.000 € de costes fijos al año) son ilustrativas."]),
            figs=[
                dict(case=True, t="Margen de seguridad: punto muerto en 400 visitas al día, previstas 500",
                     fig=B.ex_store_day("es"),
                     cap="Un día en una tienda nueva ilustrativa abierta los 365 días del año: lo que paga cada tramo de visitas.",
                     side=["Con 400 visitas al día las contribuciones cubren justo los 1.400 € de fijos diarios, 730.000 € de ingresos al año; las "
                           "500 previstas dejan un margen de seguridad del 20%."]),
                dict(case=True, t="Contribución: un descuento del 10% exige un 17% más de visitas",
                     fig=B.ex_discount("es"),
                     cap="La misma tienda con todos los tickets un 10% más baratos: contribución, punto muerto y visitas necesarias para "
                         "mantener el beneficio.",
                     side=["La bajada quita 0,50 € de una contribución de 3,50 €, así que cada objetivo de volumen sube 3,50 ÷ 3,00 − 1 = 17%: "
                           "el descuento solo compensa si trae ese tráfico."]),
            ],
            trap="El punto muerto divide los costes fijos por la contribución unitaria, no por el precio; y un margen de seguridad no significa "
                 "nada sin un volumen previsto realista con el que medirlo.",
            sm=["Punto muerto = costes fijos ÷ (precio − coste variable); margen de seguridad = (previsto − punto muerto) ÷ previsto.",
                "Tienda de Starbucks (ilustrativa): 400 visitas al día frente a 500 previstas, un margen del 20%; un descuento del 10% exige un "
                "17% más de visitas."],
        )],
    ),
    dict(
        title="Apalancamiento operativo",
        lead="La mezcla de costes fijos y variables decide con qué violencia reacciona el beneficio cuando se mueven las ventas.",
        mini=mini_dol(),
        gl="GAO = contribución / EBIT: con un GAO de 7, una caída del 10% de las ventas recorta el EBIT un 70%.",
        steps=[dict(
            id="u5-dol",
            title="Mismas ventas, mismo beneficio, distinto riesgo",
            kp="El <b>grado de apalancamiento operativo</b> (GAO), contribución ÷ EBIT, mide con qué fuerza reacciona el resultado de explotación "
               "a una variación de las ventas: con un GAO de 5, una caída del 10% de las ventas recorta el EBIT un 50%. Es alto cuando los costes "
               "fijos pesan mucho en el coste total, porque no bajan cuando caen las ventas, y se dispara cuando las ventas se acercan al punto "
               "muerto. Dos empresas pueden tener las mismas ventas y el mismo beneficio y un riesgo muy distinto.",
            rule="GAO = contribución / EBIT; un GAO alto significa llenar la capacidad y temer la recesión.",
            fig=B.fig_dol_frame("es"),
            ft="El marco: la mezcla de costes decide cuánto oscila el beneficio",
            side=["Las dos empresas ganan hoy el mismo EBIT; la de más costes fijos tiene la recta más empinada: gana más cuando suben las "
                  "ventas y llega a cero antes."],
            cap="El apalancamiento operativo sin cifras: dos estructuras de costes con las mismas ventas y el mismo EBIT, y su EBIT cuando cambian "
                "las ventas.",
            pts=[
                ("GAO = contribución ÷ EBIT",
                 "Cuando las ventas varían un porcentaje, la contribución varía lo mismo, pero el EBIT (contribución menos costes fijos) "
                 "varía más. El multiplicador es contribución ÷ EBIT, el GAO, igual a %ΔEBIT ÷ %Δventas. Se calcula con la estructura de "
                 "costes o se estima con dos años de cifras publicadas."),
                ("Los costes fijos crean la palanca",
                 "Cuanto mayor es la parte fija de los costes, más alto el GAO. Las aerolíneas, los hoteles, la siderurgia, el software "
                 "y las tiendas con alquileres largos tienen mucho apalancamiento operativo; los distribuidores, las consultoras que "
                 "cobran por hora y los franquiciadores, poco. Multiplica tanto el crecimiento como la caída, así que la escala compensa "
                 "cuando hay volumen."),
                ("El colchón: 1 ÷ GAO",
                 "El EBIT cae GAO × la caída de las ventas, así que llega a cero cuando las ventas caen 1 ÷ GAO, el margen de seguridad "
                 "visto desde el otro lado: con un GAO de 5, las ventas pueden caer un 20% antes de que desaparezca el resultado de "
                 "explotación. Se dan las dos cifras."),
                ("Distancia al punto muerto",
                 "El GAO depende de cuánto por encima del punto muerto esté el volumen: justo por encima el EBIT es mínimo y el GAO se "
                 "dispara; muy por encima tiende a 1. Se dice con qué volumen se calculó, y se espera que se dispare en una recesión."),
                ("Bajar el GAO",
                 "Una empresa puede cambiar margen por seguridad convirtiendo costes fijos en variables: externalizar, alquilar en vez "
                 "de comprar, pagar por horas, contratos de reparto de ingresos, franquiciar o dar licencias. El precio es una parte "
                 "menor de las subidas; la elección depende de lo volátil que sea la demanda y lo sólido que sea el balance."),
            ],
            how=["Se calcula el GAO con la estructura de costes del caso o con dos años de resultados y se dice: «una caída del 10% de "
                 "las ventas recorta el EBIT un X%» y «el EBIT desaparece si las ventas caen un Y%». Después se juzga una estrategia que "
                 "añade costes fijos o una previsión incierta."],
            case=dict(name="Starbucks", ctx=[
                "Gestionar tiendas es un negocio de costes fijos: en el ejercicio 2024 los gastos de explotación de las tiendas de "
                "Starbucks, sobre todo plantilla y locales, fueron el 42% de sus ingresos. La pandemia mostró el efecto. En el "
                "ejercicio 2020 las transacciones comparables cayeron un 22% mientras el ticket medio subía un 10%; los ingresos "
                "bajaron un 11% y el resultado de explotación un 62%, lo que la empresa atribuyó sobre todo al desapalancamiento de las "
                "ventas. Una parte de la red soporta menos riesgo: el 48% de las tiendas son con licencia, en manos de socios que "
                "compran sus productos a Starbucks y le pagan royalties. Las cifras de una tienda son ilustrativas."]),
            figs=[
                dict(case=True, t="Los costes fijos crean la palanca: ejercicio 2020, ventas −11%, EBIT −62%",
                     fig=B.ex_fy2020("es"),
                     cap="Ingresos y resultado de explotación publicados por Starbucks, ejercicios 2019 y 2020, en índice con el ejercicio "
                         "2019 = 100.",
                     side=["El GAO implícito de 5,5 mezcla el apalancamiento operativo con los costes de la pandemia, pero el mecanismo es el "
                           "de la teoría: el tráfico cayó y los costes no."]),
                dict(case=True, t="GAO = contribución ÷ EBIT: cada 10% de visitas mueve el EBIT un 50%",
                     fig=B.ex_store_sens("es"),
                     cap="EBIT de la tienda nueva ilustrativa cuando sus 500 visitas al día se mueven un 10% y un 20%, en miles de euros al año.",
                     side=["Un 10% menos de visitas quita un 10% de la contribución y nada de los 511.000 € de fijos, así que el EBIT se reduce "
                           "a la mitad: de 127.750 € a 63.875 €."]),
                dict(case=True, t="Distancia al punto muerto: GAO de 21 con 420 visitas al día y de 2 con 800",
                     fig=B.ex_dol_curve("es"),
                     cap="GAO de la tienda ilustrativa con distintos volúmenes; el punto muerto está en 400 visitas al día.",
                     side=["Con 511.000 € de fijos y 3,50 € por visita, GAO = visitas ÷ (visitas − 400): una tienda floja cerca del punto "
                           "muerto arriesga más de lo que dicen sus ventas."]),
                dict(case=True, t="Bajar el GAO: con licencia, el local gana lo mismo con un GAO de 1",
                     fig=B.ex_lic_range("es"),
                     cap="El beneficio de Starbucks en un local cuando las visitas se mueven un 20% arriba o abajo, como tienda propia o con licencia "
                         "por unos ilustrativos 0,70 € por visita.",
                     side=["La licencia renuncia a casi toda la subida (+20% en vez de +100% si las visitas suben un 20%) a cambio de no tener "
                           "fijos ni pérdidas si cae el tráfico."]),
            ],
            trap="El GAO no es un rasgo fijo de una empresa: depende del volumen con el que se mide. Y solo recoge el riesgo operativo; la deuda "
                 "añade apalancamiento financiero, que vuelve a multiplicar la oscilación por debajo del EBIT.",
            sm=["GAO = contribución ÷ EBIT = %ΔEBIT ÷ %Δventas; el EBIT llega a cero tras una caída de las ventas de 1 ÷ GAO.",
                "Starbucks: ingresos −11% y resultado de explotación −62% en el ejercicio 2020 (GAO de unos 5,5); una tienda con licencia "
                "tiene un GAO de 1."],
        )],
    ),
    dict(
        title="Plazo de recuperación, VAN y TIR",
        lead="Tres formas de juzgar una inversión: lo rápido que vuelve el dinero, cuánto valor crea y qué rentabilidad obtiene.",
        mini=mini_npv(),
        gl="Un VAN positivo al coste de capital crea valor; la TIR es la tasa que hace cero el VAN; el payback mide riesgo, no valor.",
        steps=[dict(
            id="u5-npv",
            title="Juzgar una inversión de 10 M€",
            kp="Una inversión se juzga por sus <b>flujos de caja</b>, no por su beneficio contable. El <b>plazo de recuperación</b> "
               "cuenta los años hasta que la caja acumulada se vuelve positiva; el <b>valor actual neto</b> (VAN) descuenta cada flujo al coste "
               "de capital y resta la inversión, así que un VAN positivo significa que el proyecto crea valor; la <b>tasa interna de rentabilidad</b> "
               "(TIR) es la tasa de descuento con la que el VAN es cero. Decide el VAN; la TIR y el plazo de recuperación añaden rentabilidad y "
               "riesgo.",
            rule="Decide un VAN positivo a la tasa de descuento adecuada; el plazo de recuperación y la TIR añaden rapidez y rentabilidad.",
            fig=B.fig_npv_frame("es"),
            ft="El marco: flujos de caja, su valor hoy, VAN y TIR",
            side=["Un flujo de caja vale menos hoy cuanto más tarde llega; el VAN suma esos valores de hoy y resta la inversión, y la TIR es la "
                  "tasa con la que el resultado es cero."],
            cap="Plazo de recuperación, VAN y TIR sin cifras: a la izquierda, los flujos de caja, su valor hoy y la caja acumulada; a la derecha, "
                "el VAN frente a la tasa de descuento.",
            pts=[
                ("Flujos de caja, no beneficios",
                 "Se parte de la caja de cada año: la inversión al principio, después el flujo de caja de explotación (beneficio después "
                 "de impuestos antes de amortizaciones), menos el circulante adicional y las inversiones posteriores, más el valor "
                 "residual. Solo cuentan los flujos incrementales: los costes hundidos se ignoran y las ventas que un producto nuevo "
                 "quita a los existentes cuentan en su contra."),
                ("Plazo de recuperación",
                 "El plazo de recuperación cuenta los años hasta que la caja acumulada se vuelve positiva, interpolando dentro del año: "
                 "años anteriores + lo que falta por recuperar ÷ el flujo de ese año. Mide la exposición, pero ignora el valor temporal "
                 "del dinero y todo lo posterior, así que por sí solo favorece los proyectos rápidos y pequeños."),
                ("VAN",
                 "VAN = Σ FC<sub>t</sub> ÷ (1 + r)<sup>t</sup> − I<sub>0</sub>, donde r es el coste de capital, la rentabilidad "
                 "disponible en otra parte con el mismo riesgo. Se acepta un VAN positivo y, entre proyectos excluyentes, el mayor. "
                 "Depende mucho de la tasa y de las previsiones: se prueba con una tasa más alta y flujos más bajos."),
                ("TIR",
                 "La TIR es la tasa de descuento con la que el VAN es cero; se acepta si supera el coste de capital. Se halla "
                 "interpolando entre dos tasas a cada lado del VAN cero, o con una hoja de cálculo. Mide la seguridad, no el tamaño, así "
                 "que entre proyectos excluyentes decide el VAN."),
                ("Lo que las cifras no ven",
                 "Las cifras descansan en previsiones, así que se presentan con su sensibilidad: la caída de los flujos que lleva el VAN "
                 "a cero, la tasa con la que cambia la decisión. Dejan fuera el valor estratégico (opciones de crecer, aprendizaje, el "
                 "coste de no invertir mientras un rival sí lo hace). El VAN es un argumento, que se pesa con el encaje y el riesgo."),
            ],
            how=["Se ponen los flujos de caja en una tabla, se descuentan a la tasa del caso (o se fija una), se da el VAN y su "
                 "significado, y se añade el plazo de recuperación para el riesgo y la TIR o una sensibilidad para la seguridad. Si "
                 "compiten opciones, se ordenan por VAN, sea cual sea la recuperación."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks tuesta la mayor parte de su propio café: el grano verde comprado a los caficultores se tuesta y se envasa en "
                "plantas propias en Estados Unidos y en Ámsterdam, que abastece a las tiendas de Europa, Oriente Medio y África. Tostar "
                "en casa protege la regularidad en la que se apoya su precio premium y exige capital: una línea de tueste nueva es una "
                "decisión de inversión clásica, que se juzga por la caja que genera o ahorra. En 2024, con el tráfico a la baja, la "
                "misma aritmética decidía dónde gastar para recuperar clientes. La línea de 10 M€ y las dos opciones de 5 M€ son "
                "ilustrativas."]),
            figs=[
                dict(case=True, t="VAN: la línea de tueste de 10 M€ crea 3,8 M€ de valor al 10%",
                     fig=B.ex_npv_bridge("es"),
                     cap="Una línea de tueste ilustrativa: 10 M€ hoy y después 3 M€, 3,5 M€ y 4 M€ al año durante tres años; de su caja a su VAN "
                         "al 10%.",
                     side=["La línea devuelve 8,5 M€ de caja más de lo que costó, pero solo 3,84 M€ son valor hoy: cuanto más tarde llega un "
                           "flujo, menos vale."]),
                dict(case=True, t="TIR: la línea rinde un 23%, 13 puntos sobre su coste de capital del 10%",
                     fig=B.ex_irr_rulers("es"),
                     cap="Cuánto pueden moverse la tasa de descuento y los flujos de la misma línea antes de que su VAN sea negativo.",
                     side=["Los 13 puntos entre la TIR y el coste de capital son el margen de seguridad del proyecto: sus flujos pueden caer un "
                           "28% antes de que el VAN al 10% se vuelva negativo."]),
                dict(case=True, t="Plazo de recuperación: la opción más rápida (1,7 años) crea menos valor",
                     fig=B.ex_payback("es"),
                     cap="Dos opciones ilustrativas de 5 M€ para recuperar tráfico: una campaña de descuentos que rinde dos años o equipos para un "
                         "servicio más rápido que rinden cinco.",
                     side=["El plazo de recuperación deja de contar cuando vuelve el dinero, así que ignora los tres últimos años de B; el VAN "
                           "los cuenta, y B crea unas 18 veces el valor de A."]),
            ],
            trap="El plazo de recuperación no mide el valor, y una TIR más alta no hace mejor un proyecto: entre opciones excluyentes de distinto "
                 "tamaño o duración, se elige el mayor VAN.",
            sm=["VAN = Σ FC<sub>t</sub> ÷ (1 + r)<sup>t</sup> − I<sub>0</sub>; se acepta si es positivo; la TIR es la r que lo hace cero; el "
                "plazo de recuperación mide el riesgo.",
                "Línea de tueste (ilustrativa): VAN de 3,84 M€ al 10%, TIR del 23,3%, recuperación en 2,9 años."],
        )],
    ),
    dict(
        title="Economía unitaria: CAC, LTV y abandono",
        lead="En los negocios de suscripción, plataforma y online el beneficio se decide cliente a cliente: lo que cuesta captar uno y lo que aporta antes de irse.",
        mini=mini_unit_economics(),
        gl="LTV = margen mensual / abandono; LTV / CAC por encima de 3 y el CAC recuperado en menos de un año son los listones habituales.",
        steps=[dict(
            id="u5-unit-economics",
            title="¿Vale cada cliente nuevo lo que cuesta captarlo?",
            kp="La <b>economía unitaria</b> juzga un negocio cliente a cliente. El <b>coste de captación</b> (CAC) es lo que cuesta ganar uno; la "
               "<b>tasa de abandono</b> es la parte de los clientes que se pierde en cada periodo, así que la vida media es 1 ÷ abandono; "
               "el <b>valor del cliente</b> (LTV) es el margen que aporta durante esa vida. Crecer solo crea valor mientras el LTV supere con "
               "holgura al CAC.",
            rule="LTV = margen mensual / abandono; crecer solo mientras el LTV / CAC siga por encima de 3.",
            fig=B.fig_ue_frame("es"),
            ft="El marco: lo que aporta un cliente frente a lo que cuesta",
            side=["La cohorte se reduce cada mes según el abandono, así que el área bajo su curva, la vida media, es 1 ÷ abandono; margen × "
                  "vida da el LTV, frente al CAC."],
            cap="La economía unitaria sin cifras: una cohorte de clientes nuevos que se reduce mes a mes, y las fórmulas que la convierten en "
                "LTV ÷ CAC.",
            pts=[
                ("CAC",
                 "CAC = gasto de captación ÷ clientes nuevos captados, en el mismo periodo. El gasto incluye publicidad, equipo "
                 "comercial, premios por recomendación, descuentos de bienvenida y productos gratis. Una cifra mezclada que incluye "
                 "clientes que habrían llegado igualmente la embellece; se usan los canales de pago y los clientes que trajeron."),
                ("Abandono y vida media",
                 "La tasa de abandono es la parte de los clientes que se va o deja de estar activa en un periodo. Si es constante, la "
                 "vida media es 1 ÷ abandono: un 5% al mes son 20 meses, y un 4% la alarga una cuarta parte. El abandono es mayor en los "
                 "primeros meses, así que se miran cohortes, no la base entera."),
                ("LTV",
                 "LTV = margen por periodo ÷ abandono por periodo, donde el margen son los ingresos menos los costes variables de servir "
                 "y recompensar al cliente. Usar los ingresos es el error más común: sobrestima el LTV en todo el coste del producto. "
                 "Con vidas largas se descuentan los márgenes, como en el VAN."),
                ("LTV ÷ CAC y recuperación del CAC",
                 "LTV ÷ CAC por encima de 3 es el listón habitual. La recuperación del CAC, CAC ÷ margen mensual, dice cuánto tiempo "
                 "está en riesgo la caja gastada; menos de un año es el listón habitual. Un ratio por debajo de 1 significa que cada "
                 "cliente nuevo destruye valor, y crecer más rápido agranda la pérdida."),
                ("Palancas",
                 "Cuatro palancas mejoran el ratio: menos abandono (producto, hábito, fidelización, costes de cambio), más margen "
                 "(precio, mix, frecuencia), un CAC más bajo (recomendaciones, canales más baratos, conversión) y un coste de servir más "
                 "bajo. Como la vida es 1 ÷ abandono, la retención suele ser la más fuerte; el crecimiento comprado con grandes "
                 "descuentos sube el CAC y atrae a los clientes que antes se van."),
            ],
            how=["Se calculan el margen mensual, la vida a partir del abandono, el LTV y su ratio con el CAC, y se dice qué palanca lo "
                 "mueve más. El mismo razonamiento sirve para suscripciones, plataformas, programas de fidelización y métricas de "
                 "start-up."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks Rewards, el programa de fidelización que funciona a través de la aplicación de Starbucks, tenía al cierre "
                "del ejercicio 2024 33,8 millones de socios activos en los 90 días anteriores en Estados Unidos, y sus compras eran en "
                "torno al 60% de lo que se gastaba en las tiendas propias del país. Los socios acumulan «estrellas» que se convierten "
                "en bebidas y comida gratis, reciben ofertas personalizadas y pueden pedir y pagar por adelantado. Starbucks paga por "
                "captar a cada socio, y las estrellas que canjea reducen el margen de cada visita. Las cifras por socio son "
                "ilustrativas."]),
            figs=[
                dict(case=True, t="LTV ÷ CAC: un socio de Rewards aporta 180 € de margen por 60 € de CAC",
                     fig=B.ex_member("es"),
                     cap="Lo que gasta un socio nuevo ilustrativo durante una vida media de 20 meses, y adónde va.",
                     side=["Tres visitas al mes con 3,00 € de margen, durante una vida media de 20 meses, dan un LTV de 180 €, tres veces el CAC "
                           "de 60 €, que se recupera en menos de siete meses."]),
                dict(case=True, t="Palancas: un punto menos de abandono supera a subir el precio un 10%",
                     fig=B.ex_ue_levers("es"),
                     cap="LTV ÷ CAC de un socio cuando cambia un solo dato cada vez (ilustrativo).",
                     side=["Bajar el abandono del 5% al 4% añade cinco meses de vida y sube el LTV ÷ CAC a 3,75; los grandes descuentos suben "
                           "el CAC y el abandono y lo dejan cerca de 1."]),
            ],
            trap="El LTV usa el margen, no los ingresos: con 5,00 € por visita, el LTV calculado con ingresos sería de 300 €, dos tercios más que "
                 "los 180 € reales, y un ratio hecho con él escondería una pérdida.",
            sm=["LTV = margen mensual ÷ abandono mensual; LTV ÷ CAC por encima de 3; recuperación del CAC = CAC ÷ margen mensual, en menos de un año.",
                "Socio de Rewards (ilustrativo): 9 € al mes × 20 meses = 180 € frente a un CAC de 60 €, un ratio de 3,0."],
        )],
    ),
    dict(
        title="Márgenes, rentabilidades y los KPI de los anexos",
        lead="Leer la cuenta de resultados de los ingresos al beneficio neto, las rentabilidades que dicen si el capital se usa bien y el OEE en la planta.",
        mini=mini_kpis(),
        gl="Bruto → EBITDA → EBIT → margen neto; ROE = margen neto × rotación de activos × apalancamiento; OEE = D × R × C.",
        steps=[dict(
            id="u5-kpis",
            title="De la cuenta de resultados al ROE, y el OEE en la planta",
            kp="Los anexos de un caso hablan de <b>márgenes</b> y <b>rentabilidades</b>. Los márgenes siguen la cuenta de resultados hacia abajo "
               "desde los ingresos: <b>margen bruto</b>, <b>EBITDA</b>, <b>EBIT</b> (de explotación) y <b>margen neto</b>, cada uno un subtotal ÷ "
               "ingresos. Las rentabilidades relacionan el beneficio con el capital usado: el <b>ROA</b> con los activos totales, el <b>ROE</b> con "
               "los fondos propios, que <b>DuPont</b> divide en margen neto × rotación de activos × apalancamiento. En la planta, el <b>OEE</b> = "
               "disponibilidad × rendimiento × calidad mide cuánto del tiempo de una planta produce piezas buenas.",
            rule="Margen = beneficio / ingresos; rentabilidad = beneficio / capital; DuPont dice qué palanca movió el ROE.",
            fig=B.fig_kpi_frame("es"),
            ft="El marco: márgenes, rentabilidades y OEE",
            side=["La escalera se lee desde arriba: cada escalón quita un bloque de costes y cada subtotal azul ÷ ingresos es un margen; DuPont "
                  "y el OEE lo dividen en factores."],
            cap="La escalera de márgenes, DuPont y el OEE sin cifras.",
            pts=[
                ("La escalera de márgenes",
                 "El margen bruto (ingresos − coste de ventas) mide el producto y las compras; el EBITDA resta además los gastos de "
                 "explotación; el EBIT resta las amortizaciones; el beneficio neto resta intereses e impuestos. El escalón donde se "
                 "pierde el margen dice dónde mirar. Se compara con la historia y los rivales, porque los niveles cambian entre "
                 "sectores."),
                ("EBITDA",
                 "El EBITDA, resultado antes de intereses, impuestos, depreciaciones y amortizaciones, es una aproximación a la "
                 "generación de caja operativa. Deja fuera el capital que el negocio necesita: una empresa que tiene que reinvertir "
                 "mucho puede mostrar un EBITDA fuerte y poca caja libre. Se lee junto a la inversión."),
                ("Rentabilidades sobre el capital",
                 "Un margen dice cuánto de cada euro de ventas es beneficio; una rentabilidad dice cuánto beneficio gana cada euro de "
                 "capital. ROA = beneficio neto ÷ activos totales (EBIT ÷ activos en su versión operativa), ROE = beneficio neto ÷ "
                 "fondos propios, ROI = beneficio de una inversión ÷ la inversión. Una rentabilidad por debajo del coste del capital "
                 "destruye valor."),
                ("DuPont",
                 "DuPont divide el ROE en margen neto (beneficio neto ÷ ingresos) × rotación de activos (ingresos ÷ activos) × "
                 "apalancamiento (activos ÷ fondos propios). Los dos primeros dan el ROA; el apalancamiento muestra cuánta rentabilidad "
                 "viene de la deuda. El mismo ROE puede venir de una marca de lujo de margen alto y rotación lenta, de un discount de "
                 "margen estrecho y rotación rápida o de una empresa inflada por la deuda."),
                ("OEE",
                 "La eficiencia global del equipo = disponibilidad (parte del tiempo planificado en que la línea funciona) × rendimiento "
                 "(velocidad real ÷ velocidad nominal) × calidad (producción buena ÷ producción total). Muestra dónde se pierde "
                 "capacidad: averías y cambios de formato, marcha lenta y microparadas, defectos. Un OEE más alto es capacidad extra sin "
                 "inversión nueva."),
            ],
            how=["Se calculan los márgenes con la cuenta de resultados del caso, se busca el escalón donde la empresa se queda atrás y "
                 "se usa DuPont para decir si una rentabilidad viene del margen, de la rotación o de la deuda. En una planta, se "
                 "descompone el OEE antes de recomendar capacidad nueva."],
            case=dict(name="Starbucks", ctx=[
                "Las cuentas del ejercicio 2024 de Starbucks dan las cifras reales: 36,2 mil millones de dólares de ingresos, 5,4 mil "
                "millones de resultado de explotación (un 15,0% de los ingresos) y 3,8 mil millones de beneficio neto (un 10,4%). Su "
                "balance tiene una cifra poco habitual: los fondos propios son negativos, −7,4 mil millones de dólares, porque años de "
                "recompras de acciones y dividendos, financiados en parte con deuda, devolvieron más caja que el beneficio retenido. "
                "Detrás de las tiendas están las plantas de tueste, donde el uso de la capacidad de cada línea decide cuánto café "
                "entrega. Las cifras de la línea de tueste son ilustrativas."]),
            figs=[
                dict(case=True, t="La escalera de márgenes: las tiendas se llevan 42 céntimos de cada dólar",
                     fig=B.ex_dollar("es"),
                     cap="La cuenta de resultados del ejercicio 2024 de Starbucks tal como se publicó, en céntimos de cada dólar de ventas; el "
                         "EBITDA se calcula como resultado de explotación más amortizaciones.",
                     side=["El escalón mayor son los gastos de las tiendas, el 42% de los ingresos: el peso de costes fijos detrás del "
                           "apalancamiento operativo de Starbucks, y lo primero que mirar."]),
                dict(case=True, t="DuPont: con fondos propios negativos el ROE no dice nada; el ROA, un 12%",
                     fig=B.ex_balance("es"),
                     cap="El balance de Starbucks al cierre del ejercicio 2024 tal como se publicó, en miles de millones de dólares, y las dos "
                         "rentabilidades que permite.",
                     side=["Margen neto × rotación de activos da un ROA del 12,0%; el término de apalancamiento es negativo, así que el ROE del "
                           "−50% es un efecto del balance, no una pérdida."]),
                dict(case=True, t="OEE: llegar al 80% añade 656 toneladas al año sin comprar la línea de 10 M€",
                     fig=B.ex_oee_losses("es"),
                     cap="Las toneladas que pierde al año una línea de tueste ilustrativa, ordenadas por causa.",
                     side=["La marcha lenta es la que más pierde, 1.350 toneladas: tuestes lentos y microparadas son el primer objetivo, y un OEE "
                           "del 80% podría retrasar la línea nueva de 10 M€."]),
            ],
            trap="Los márgenes y las rentabilidades solo significan algo frente a una referencia (la historia de la empresa, sus rivales, el coste "
                 "de capital), y el ROE no significa nada si los fondos propios son negativos o muy pequeños: hay que usar el ROA o la "
                 "rentabilidad del capital empleado.",
            sm=["Márgenes: bruto → EBITDA → EBIT → neto, cada uno ÷ ingresos; ROE = margen neto × rotación de activos × apalancamiento; "
                "OEE = D × R × C.",
                "Starbucks, ejercicio 2024: margen de explotación del 15,0%, neto del 10,4%, ROA del 12,0%; los fondos propios negativos "
                "dejan su ROE sin lectura."],
        )],
    ),
]

EXS = [
    ("Una cadena de gimnasios (ficticia) ganó 4,0 M€ en 2025 y 2,6 M€ en 2026. Los socios bajaron de 40.000 a 38.000; la cuota se mantuvo en 40 € al "
     "mes; el coste variable es de 5 € por socio al mes; los costes fijos subieron de 12,8 M€ a 13,2 M€. ¿Adónde fue el beneficio?",
     "<p>2025: ingresos 40.000 × 40 × 12 = 19,2 M€; variables 40.000 × 5 × 12 = 2,4 M€; beneficio = 19,2 − 2,4 − 12,8 = <b>4,0 M€</b>.</p>"
     "<p>2026: ingresos 38.000 × 480 = 18,24 M€; variables 2,28 M€; beneficio = 18,24 − 2,28 − 13,2 = <b>2,76 M€</b>. Caída: 1,24 M€.</p>"
     "<p>Socios: −2.000 × (40 − 5) × 12 = <b>−0,84 M€</b> (68% de la caída). Costes fijos: <b>−0,4 M€</b> (32%). La cuota y el coste unitario no se movieron.</p>"
     "<p>Por tanto, el problema principal es el abandono o la captación (¿por qué se fueron 2.000 socios? ¿un rival low cost cerca? cinco fuerzas), "
     "y el segundo es el aumento progresivo de los costes. Recomendación: un plan de retención con el objetivo de volver a 40.000 socios y una "
     "congelación de los costes fijos.</p>"),
    ("Un producto se vende a 80 € con un coste variable de 50 €; los costes fijos son de 1,2 M€ al año y la empresa espera vender 50.000 unidades. (a) Punto "
     "muerto y margen de seguridad. (b) Un rival baja precios; tu director comercial quiere una bajada del 10%. ¿Cuántas unidades hay que vender para mantener el mismo beneficio?",
     "<p>(a) Contribución = 80 − 50 = 30 €. Punto muerto = 1.200.000 / 30 = <b>40.000 unidades</b>. Margen de seguridad = (50.000 − 40.000) / 50.000 = "
     "<b>20%</b>. Beneficio = 10.000 × 30 = 300.000 €.</p>"
     "<p>(b) A 72 € la contribución es de 22 €. El punto muerto sube a 1.200.000 / 22 = 54.545 unidades. Para mantener 300.000 € de beneficio: "
     "(1.200.000 + 300.000) / 22 = <b>68.182 unidades, +36%</b>.</p>"
     "<p>Una bajada del 10% exige un 36% más de volumen. Salvo que la demanda sea muy elástica al precio, no hay que seguir la bajada: hay que "
     "defenderse con diferenciación o servicio.</p>"),
    ("Un hotel tiene unas ventas de 50 M€, costes variables de 10 M€ y costes fijos de 32 M€. Se espera que el turismo caiga un 12% el año que viene. "
     "¿Qué pasa con el EBIT y qué recomendarías?",
     "<p>Contribución = 50 − 10 = 40 M€; EBIT = 40 − 32 = 8 M€; <b>GAO = 40 / 8 = 5</b>.</p>"
     "<p>Ventas −12% → EBIT −5 × 12% = <b>−60%</b>. Comprobación: ventas 44, variables 8,8, fijos 32 → EBIT de 3,2 M€. El EBIT llega a cero si las "
     "ventas caen 1 / 5 = 20%.</p>"
     "<p>Recomendación: proteger el volumen (contratos con empresas y grupos, una gestión de ingresos que llene habitaciones a un precio más bajo "
     "siempre que cubra el coste variable) y convertir parte de los costes fijos en variables (lavandería externalizada, plantilla flexible) antes "
     "de la caída.</p>"),
    ("Dos proyectos cuestan 5 M€ cada uno. A devuelve 3 M€ en cada uno de los años 1 y 2. B devuelve 1 M€, 2 M€ y después 3 M€ al año en los años 3 "
     "a 5. El coste de capital es del 10%. Compara el plazo de recuperación y el VAN, y elige.",
     "<p>Plazo de recuperación: A = 1 + 2 / 3 = <b>1,7 años</b>; B: acumulado −4, −2 y +1, así que 2 + 2 / 3 = <b>2,7 años</b>.</p>"
     "<p>VAN de A = 3 / 1,1 + 3 / 1,21 − 5 = 2,73 + 2,48 − 5 = <b>0,2 M€</b>. VAN de B = 0,91 + 1,65 + 2,25 + 2,05 + 1,86 − 5 = <b>3,7 M€</b>.</p>"
     "<p>Se elige <b>B</b>: crea mucho más valor. A solo gana si la empresa anda escasa de caja o el mercado es tan incierto que la caja posterior "
     "al año 2 es improbable; hay que decirlo de forma explícita si el caso lo sugiere.</p>"),
    ("Una app para aprender idiomas cobra 12 € al mes; el coste variable es de 3 € al mes (comisiones de pago, servidores, derechos de contenido); el "
     "abandono mensual es del 8% y el CAC es de 90 €. ¿Debería duplicar su presupuesto de marketing?",
     "<p>Margen mensual = 12 − 3 = 9 €. Vida = 1 / 8% = 12,5 meses. LTV = 9 / 0,08 = <b>112,5 €</b>. LTV / CAC = 112,5 / 90 = <b>1,25</b>; "
     "recuperación del CAC = 90 / 9 = 10 meses.</p>"
     "<p>Todavía no: cada cliente apenas devuelve lo que cuesta. Primero hay que arreglar la retención: con un 5% de abandono, LTV = 9 / 0,05 = "
     "180 € (ratio 2,0); con una captación más barata mediante recomendaciones (CAC de 60 €) el ratio llega a 180 / 60 = <b>3,0</b>. Después, "
     "escalar el marketing.</p>"),
    ("Dos minoristas tienen un ROE del 15%. A: margen neto del 4%, rotación de activos de 2,5, activos / fondos propios de 1,5. B: margen neto del 10%, "
     "rotación de activos de 0,75, activos / fondos propios de 2,0. ¿Son negocios igual de buenos?",
     "<p>A: 4% × 2,5 × 1,5 = <b>15%</b>. B: 10% × 0,75 × 2,0 = <b>15%</b>.</p>"
     "<p>Mismo ROE, estrategias distintas. A gana márgenes estrechos con activos que rotan deprisa y poca deuda: un modelo de liderazgo en costes "
     "(precios bajos, volumen alto). B gana márgenes altos con activos que rotan despacio y usa más deuda: un modelo diferenciado e intensivo en "
     "activos, con más riesgo financiero. La pregunta para el caso es qué modelo premia el mercado y qué riesgo puede asumir la empresa; el ROE por "
     "sí solo no lo dice.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u5-profit-tree': 'El árbol de beneficios descompone el beneficio en factores sobre los que se puede actuar: ingresos (clientes × frecuencia × ticket) menos costes fijos y variables. Se sigue la rama que se movió frente al año anterior, el plan o un rival hasta un factor que se pueda explicar y valorar.',
    'u5-breakeven': 'Cada unidad aporta un margen de contribución (precio menos coste variable) que primero cubre los fijos y después es beneficio. El punto muerto es el volumen en que los ingresos igualan el coste total; el margen de seguridad es cuánto lo supera el volumen esperado.',
    'u5-dol': 'El grado de apalancamiento operativo, contribución ÷ EBIT, mide cuánto reacciona el EBIT a las ventas: un GAO de 5 convierte un 10% menos de ventas en un 50% menos de EBIT. Es alto con costes fijos grandes y cerca del punto muerto, así que el mismo beneficio puede ocultar riesgos muy distintos.',
    'u5-npv': 'Una inversión se juzga por sus flujos de caja, no por el beneficio contable. El VAN los descuenta al coste del capital y resta la inversión (positivo: crea valor); la TIR es la tasa que anula el VAN; el plazo de recuperación son los años en recuperar la caja.',
    'u5-unit-economics': 'La economía unitaria juzga el negocio cliente a cliente: el CAC es el coste de ganar uno, el abandono la parte que se pierde por periodo (vida = 1 ÷ abandono) y el LTV el margen durante esa vida. Crecer crea valor solo mientras el LTV supere con holgura al CAC.',
    'u5-kpis': 'Los márgenes son subtotales sobre ingresos (bruto, EBITDA, EBIT, neto); las rentabilidades relacionan beneficio y capital (ROA con el activo, ROE con los fondos propios, que DuPont descompone en margen × rotación × apalancamiento). En planta, OEE = disponibilidad × rendimiento × calidad.',
}
