"""Unidad 2: propósito y punto de partida: misión, grupos de interés y lean startup (módulo 1, El Bulli)."""
from svg import Svg, C, TONES
import bilingual.u02 as B

N = 2
TITLE = "Propósito y punto de partida: misión, grupos de interés y Lean Startup"
SHORT = "Propósito y grupos de interés"

INTRO = [
    "El módulo 1 abre el proceso estratégico por arriba: para qué existe la empresa (misión, visión, valores y propósito), qué quiere "
    "conseguir (objetivos) y ante quién debe responder (grupos de interés). También trata cómo nacen y se ponen a prueba los negocios "
    "nuevos: el método Lean Startup, la innovación y el lienzo de modelo de negocio (Business Model Canvas). El caso de clase es "
    "<b>El Bulli</b>, el restaurante elegido cinco veces el mejor del mundo que, aun así, cerró como restaurante en 2011. "
    "Termoibérica, el caso de bombas de calor del curso, sostiene el capítulo de objetivos, y dos startups con una historia inicial "
    "pública, Dropbox y Airbnb, sostienen el Lean Startup y el lienzo.",
    "Las preguntas de El Bulli enmarcan toda la asignatura: <i>¿dónde estamos?</i> (por qué es el mejor, cuáles son sus retos), "
    "<i>¿adónde queremos ir?</i> (en qué podría convertirse) y <i>¿cómo llegamos?</i> Esta unidad responde a la segunda pregunta y fija "
    "la vara de medir para el resto: toda estrategia que recomiendes después debe servir a la misión, respetar a los grupos de interés "
    "clave y cumplir los objetivos.",
    "En el examen te da la pregunta de arranque de muchos casos («¿Está bien formulada la misión?», «¿Son SMART los objetivos?», «¿Quiénes "
    "son los grupos de interés clave y cómo deben gestionarse?») y el vocabulario de los casos de startups (producto mínimo viable (MVP), "
    "pivotar, Lean Canvas).",
]

KEYWORDS = [
    ("Misión", "por qué existe hoy la empresa: qué hace, para quién y sobre qué ventaja."),
    ("Visión", "la imagen inspiradora del futuro que la empresa quiere alcanzar; a largo plazo y amplia."),
    ("Valores", "los pocos principios innegociables que guían el comportamiento y dan forma a la cultura."),
    ("Propósito", "la contribución más allá del beneficio que da sentido a la organización."),
    ("Objetivos SMART y OKR", "metas específicas, medibles, alcanzables, relevantes y con plazo (temporales); "
     "un OKR une un objetivo cualitativo con 2–5 resultados clave medibles."),
    ("Grupos de interés (stakeholders)", "colectivos con fines propios que afectan a la empresa o se ven afectados por ella; se ordenan por poder, legitimidad y urgencia."),
    ("Creación de valor", "disposición a pagar menos coste; para los accionistas, beneficio por encima del coste del capital empleado."),
    ("Producto mínimo viable (MVP)", "el producto más barato que genera aprendizaje validado; el centro del ciclo crear–medir–aprender."),
]

SM_BIG = dict(
    title="El punto de partida de un caso: cuatro comprobaciones",
    sm=[
        "<b>Misión</b>: ¿dice qué, para quién y sobre qué ventaja? ¿Lo que hace la empresa en el caso la sirve?",
        "<b>Objetivos</b>: pasa la prueba SMART y <b>calcula</b> la A con las cifras del caso.",
        "<b>Grupos de interés</b>: clasifícalos por poder, legitimidad y urgencia; di quién es definitivo y una acción para cada grupo.",
        "<b>Negocio nuevo</b>: hipótesis más arriesgada → MVP que la pone a prueba → métrica → umbral de pivotar o perseverar fijado de antemano.",
    ],
    rule="La misión marca el rumbo, los objetivos lo hacen medible y los grupos de interés ponen los límites.",
)


# ------------------------------------------------------------------ 2.1 mission, vision, values
def mini_mvv():
    s = Svg(200, 110, "Pirámide pequeña de cuatro capas: la visión arriba y después la misión, los valores y los objetivos en la base.")
    labels = [("Visión", "solid_blue"), ("Misión", "blue"), ("Valores", "purple"), ("Objetivos", "green")]
    cx, top, lh = 100, 6, 24.5

    def hw(y):
        return 22 + 68 * (y - top) / (4 * lh)
    for i, (t, tone) in enumerate(labels):
        y1, y2 = top + i * lh + 1, top + (i + 1) * lh - 1
        f, st, tc = {"solid_blue": (C["blue"], C["blue"], "#fff"), "blue": (C["blue_s"], C["blue"], C["fg"]),
                     "purple": (C["purple_s"], C["purple"], C["fg"]), "green": (C["green_s"], C["green"], C["fg"])}[tone]
        s.polygon([(cx - hw(y1), y1), (cx + hw(y1), y1), (cx + hw(y2), y2), (cx - hw(y2), y2)], fill=f, stroke=st)
        s.text(cx, (y1 + y2) / 2, t, size=9.5, color=tc, bold=True, valign="middle")
    return s.render()


# ------------------------------------------------------------------ 2.2 objectives
def mini_objectives():
    s = Svg(200, 110, "Las cinco letras SMART comprobadas una a una, con la A fallando; debajo, una barra de resultado clave de un OKR puntuada 0,7.")
    for i, l in enumerate("SMART"):
        x = 8 + i * 38
        bad = l == "A"
        s.box(x, 6, 32, 30, l, tone="solid_red" if bad else "solid_blue", size=13, bold=True, rx=6, pad=2)
        s.text(x + 16, 54, "✗" if bad else "✓", size=13, bold=True, color="red" if bad else "green")
    s.text(8, 80, "OKR", size=9.5, bold=True, color="blue", anchor="start")
    s.rect(36, 71, 120, 11, fill="grey", stroke="light", rx=3)
    s.rect(36, 71, 84, 11, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.text(162, 80, "0,7", size=10, bold=True, color="green", anchor="start")
    s.text(100, 102, "revisa cada letra, puntúa cada KR", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 2.3 stakeholders
def _venn_circle(s, cx, cy, r, color):
    s.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C[color], C[color]))


def mini_stakeholders():
    s = Svg(200, 110, "Tres círculos pequeños que se solapan, poder, legitimidad y urgencia; donde se cruzan los tres, el grupo de interés es definitivo.")
    _venn_circle(s, 62, 42, 28, "blue")
    _venn_circle(s, 98, 42, 28, "green")
    _venn_circle(s, 80, 72, 28, "orange")
    s.text(48, 38, "P", size=10.5, bold=True, color="blue")
    s.text(112, 38, "L", size=10.5, bold=True, color="green")
    s.text(80, 92, "U", size=10.5, bold=True, color="orange")
    s.circle(80, 52, 7, tone="solid_green")
    s.arrow(87, 52, 132, 52, color="green", sw=1.2)
    s.text(136, 48, "los tres:", size=9.5, anchor="start", color="green", bold=True)
    s.text(136, 60, "definitivo", size=9.5, anchor="start", color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.4 value
def mini_value():
    s = Svg(200, 110, "Dos piezas de puzle, sector y empresa, que encajan.")
    s.polygon([(10, 22), (90, 22), (90, 42), (104, 42), (104, 66), (90, 66), (90, 86), (10, 86)], fill=C["grey"], stroke=C["muted"])
    s.polygon([(96, 22), (190, 22), (190, 86), (96, 86), (96, 70), (110, 70), (110, 38), (96, 38)], fill=C["blue_s"], stroke=C["blue"])
    s.text(50, 58, "Sector", size=10.5, bold=True)
    s.text(152, 58, "Empresa", size=10.5, bold=True, color="blue")
    s.text(100, 104, "el valor exige encaje", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.5 lean startup
def mini_lean():
    s = Svg(200, 110, "Tres círculos, crear, medir y aprender, unidos en un ciclo alrededor del MVP.")
    c = [(100, 24, "Crear"), (154, 82, "Medir"), (46, 82, "Aprender")]
    for x, y, t in c:
        s.circle(x, y, 23, tone="solid_blue", text=t, size=9, bold=True)
    s.arrow(121, 30, 148, 58, color="blue", sw=1.3, curve=-8)
    s.arrow(132, 88, 72, 88, color="blue", sw=1.3, curve=-8)
    s.arrow(52, 60, 79, 30, color="blue", sw=1.3, curve=-8)
    s.text(100, 66, "MVP", size=10.5, bold=True, color="orange")
    return s.render()


# ------------------------------------------------------------------ 2.6 canvas
def mini_bmc():
    s = Svg(200, 110, "Esquema del lienzo de nueve bloques con la propuesta de valor destacada en el centro.")
    x, y, w = 6, 6, 188
    cw, g = (w - 4 * 3) / 5, 3
    top = 66
    labs = [("Soc.", None), ("Act.", "Rec."), ("PV", None), ("Rel.", "Can."), ("Seg.", None)]
    for i, (a, b) in enumerate(labs):
        bx = x + i * (cw + g)
        if b:
            s.box(bx, y, cw, (top - g) / 2, a, tone="white", size=9, bold=True, rx=3, pad=2)
            s.box(bx, y + (top + g) / 2, cw, (top - g) / 2, b, tone="white", size=9, bold=True, rx=3, pad=2)
        else:
            s.box(bx, y, cw, top, a, tone="solid_blue" if a == "PV" else "white", size=9.5, bold=True, rx=3, pad=2)
    s.box(x, y + top + g, (w - g) / 2, 28, "Costes", tone="grey", size=9.5, bold=True, rx=3, pad=2)
    s.box(x + (w + g) / 2, y + top + g, (w - g) / 2, 28, "Ingresos", tone="green", size=9.5, bold=True, rx=3, pad=2)
    return s.render()


CHAPTERS = [
    dict(
        title="Misión, visión, valores y propósito",
        lead="La jerarquía de objetivos va de lo inspirador y a largo plazo a lo específico y medible; cada nivel concreta el de arriba.",
        mini=mini_mvv(),
        gl="Visión = adónde; misión = qué, para quién, cómo; valores = cómo nos comportamos; objetivos = qué medimos.",
        steps=[dict(
            id="u2-mvv",
            title="La jerarquía de objetivos, del propósito a los objetivos",
            kp="Una empresa expresa su dirección como una <b>jerarquía de objetivos</b>. Arriba, el <b>propósito</b> y la <b>visión</b> dicen por qué "
               "importa más allá del beneficio y adónde quiere llegar; la <b>misión</b> dice qué hace hoy, para quién y sobre qué ventaja; los "
               "<b>valores</b> dicen cómo se comporta; y los <b>objetivos estratégicos</b> dicen qué medirá y para cuándo. Cada nivel concreta el de "
               "arriba, y juntos son la vara de medir con la que se juzga después cualquier estrategia.",
            rule="La visión inspira, la misión define, los valores guían y los objetivos miden.",
            fig=B.fig_mvv_frame("es"),
            ft="El marco: cuatro niveles, la pregunta de cada uno y su prueba",
            side=["En horizontal, cada nivel responde una pregunta y debe superar una prueba. En vertical, los objetivos se vuelven más específicos, más medibles y de más corto plazo."],
            cap="La jerarquía de objetivos dibujada sin empresa: el caso de abajo llena cada nivel y lo contrasta con lo que la empresa hace de verdad.",
            pts=[
                ("Propósito y visión", "El propósito es la contribución más allá del beneficio que da sentido a la organización; la visión es la imagen "
                 "de dónde quiere estar dentro de diez años o más. Las dos buscan inspirar y mantenerse estables mucho tiempo, por eso muchas empresas "
                 "las funden en una sola declaración. Su prueba es que todavía descarten algo: una visión que cualquier empresa podría firmar, como ser "
                 "la mejor o la líder, no orienta nada. La visión es un destino, no una descripción del presente, y confundirla con la misión es el "
                 "error más frecuente en una respuesta de examen."),
                ("Misión", "La misión es la razón de ser de hoy, y una buena misión nombra tres elementos: qué hace la empresa, para quién (los clientes "
                 "o necesidades que atiende) y sobre qué ventaja gana, es decir, los recursos y capacidades que la unidad 4 pone a prueba con el VRIO "
                 "(4.3.1). También debe hablar a los grupos de interés clave (2.3.1). Una misión que nombra un resultado en lugar de una actividad, o "
                 "que podría ser de cualquier rival, no supera la prueba. Tampoco está grabada en piedra: debe cambiar cuando cambian las condiciones "
                 "competitivas."),
                ("Valores", "Los valores son los pocos principios que guían el comportamiento cuando ninguna regla dice qué hacer, y a través de ellos la "
                 "cultura decide cómo se ejecuta de verdad la estrategia; las 7S los revisan como valores compartidos (10.2.1). Una lista de virtudes no "
                 "es un conjunto de valores: un valor es real solo cuando explica decisiones, a ser posible decisiones que le cuestan algo a la empresa. "
                 "Un valor que ninguna decisión refleja es decoración, y uno que contradice la misión avisa de que chocarán en la primera elección difícil."),
                ("Objetivos estratégicos", "Los objetivos traducen la misión en lo que se va a medir: el indicador, la cifra y la fecha. Pueden ser "
                 "financieros o no, deben ser exigentes y se convierten en la referencia de los incentivos y del control, por eso necesitan la prueba "
                 "SMART (2.2.1). La condición clave aquí es la trazabilidad: cada objetivo debe servir a un elemento de la misión, o la organización "
                 "acabará esforzándose por resultados que nadie eligió."),
                ("Coherencia", "La jerarquía funciona como una cadena, así que la prueba de verdad es la coherencia. Hacia abajo, comprueba que cada nivel "
                 "concreta el de arriba; hacia arriba, que cada objetivo y cada decisión del caso remontan a la misión. Un hueco en cualquier punto ya es "
                 "un diagnóstico, por ejemplo una misión que promete innovación con objetivos que solo cuentan ventas. Cuando el entorno cambia lo "
                 "suficiente, los niveles de abajo se reescriben; lo que debe sobrevivir son el propósito y los valores."),
            ],
            how=["En un caso, redacta o evalúa cada nivel por orden y después comprueba la cadena: ¿nombra la misión qué, para quién y la ventaja?, "
                 "¿demuestran los valores las decisiones?, ¿remontan los objetivos a la misión? Responde a «Evalúa la misión» en tres pasos: los tres "
                 "elementos, la coherencia con lo que hace la empresa en el caso y una reformulación."],
            case=dict(name="El Bulli", ctx=[
                "El Bulli, el restaurante de Ferran Adrià en cala Montjoi, cerca de Roses, tenía tres estrellas Michelin y fue elegido mejor "
                "restaurante del mundo cinco veces (2002 y de 2006 a 2009). Abría solo unos seis meses al año y servía a unos 8.000 comensales por "
                "temporada, elegidos entre unos dos millones de peticiones, mientras el equipo creativo dedicaba el resto del año a inventar el menú "
                "siguiente en un taller en Barcelona. Cada plato se catalogaba y se publicaba: en 2011 el repertorio sumaba 1.846 platos. El "
                "restaurante en sí perdía dinero y se sostenía con libros, conferencias y consultoría para empresas de alimentación. El 30 de julio "
                "de 2011 cerró como restaurante para convertirse en una fundación dedicada a la creatividad. El Bulli nunca publicó sus declaraciones "
                "en esta forma: los niveles de abajo están redactados a partir de los hechos del caso, como los redactaría una respuesta de examen."]),
            figs=[
                dict(case=True, t="La jerarquía de objetivos: en El Bulli todos los niveles apuntan a la creatividad, no a los cubiertos", fig=B.ex_mvv_chain("es"),
                     cap="Los cuatro niveles de El Bulli redactados a partir del caso, cada uno con la prueba que lo respalda.",
                     side=["Propósito, misión, valores y objetivos nombran la creatividad, y los objetivos cuentan platos nuevos, no comensales: eso hace coherente la cadena."]),
                dict(case=True, t="Misión: «el mejor restaurante del mundo» falla en los tres elementos, y el caso los aporta", fig=B.ex_mission("es"),
                     cap="Una misión candidata tentadora revisada elemento a elemento y reformulada con hechos del caso.",
                     side=["«El mejor del mundo» es un ranking que otorgaron las guías, así que como mucho es una visión; la reformulación nombra la actividad, los clientes y la ventaja creativa."]),
                dict(case=True, t="Valores: «la creatividad antes que el cliente» se demuestra con una decisión que le cuesta a El Bulli medio año", fig=B.ex_values("es"),
                     cap="Dos valores de El Bulli con la decisión que explica cada uno, lo que cuesta y lo que compra (los cubiertos de más son ilustrativos).",
                     side=["Un valor merece el nombre cuando cuesta algo: cerrar medio año renuncia a cubiertos, y publicar cada técnica deja que los rivales la copien."]),
                dict(case=True, t="Coherencia en el tiempo: en 2011 El Bulli mantuvo su propósito y sus valores y reescribió su misión", fig=B.ex_mvv_2011("es"),
                     cap="Los cuatro niveles antes y después de que el restaurante se convirtiera en fundación.",
                     side=["Cuando el restaurante dejó de cubrir sus costes (2.4.1), cambiaron la misión y los objetivos; el propósito y los valores son lo que se mantuvo."]),
            ],
            trap="No confundas visión y misión: la visión es el destino; la misión, la razón de ser de hoy (qué, para quién, sobre qué ventaja). Y la "
                 "misión no es permanente: debe cambiar cuando cambian las condiciones, como cambió la de El Bulli en 2011.",
            sm=["<b>Propósito y visión</b> = por qué y adónde; <b>misión</b> = qué, para quién, sobre qué ventaja; <b>valores</b> = cómo nos "
                "comportamos, demostrado con decisiones; <b>objetivos</b> = cifras y fechas.",
                "Evalúa una misión en tres pasos: los tres elementos, la coherencia con lo que hace la empresa en el caso y, después, una reformulación."],
        )],
    ),
    dict(
        title="Objetivos SMART y OKR",
        lead="Los objetivos hacen operativa la misión; SMART es el control de calidad, y los OKR son el formato que muchas empresas usan para gestionarlos trimestre a trimestre.",
        mini=mini_objectives(),
        gl="SMART comprueba una meta; un OKR une un objetivo inspirador con 2–5 resultados clave puntuados de 0 a 1.",
        steps=[dict(
            id="u2-objectives",
            title="De un deseo a una meta: la prueba SMART y la cascada OKR",
            kp="Los <b>objetivos estratégicos</b> cuantifican la misión: qué, cuánto y para cuándo. Un buen objetivo es <b>SMART</b>: específico, "
               "medible, alcanzable, relevante y temporal (con plazo). Para gestionar los objetivos en periodos más cortos, muchas empresas usan los "
               "<b>OKR</b> (objetivos y resultados clave): un objetivo cualitativo para el trimestre con dos a cinco resultados clave medibles, cada uno "
               "puntuado al final. Como los objetivos se convierten en la referencia de los incentivos, la forma de fijarlos decide lo que la gente "
               "hace de verdad.",
            rule="Sin cifra y sin fecha no hay objetivo; comprueba las cuentas antes de llamarlo alcanzable.",
            fig=B.fig_obj_frame("es"),
            ft="El marco: la prueba SMART y la cascada OKR",
            side=["Tres letras se comprueban leyendo la meta; alcanzable y relevante (en naranja) exigen análisis. La cascada baja un objetivo plurianual a resultados clave trimestrales."],
            cap="Las letras SMART con la prueba de cada una, y los niveles desde el objetivo estratégico hasta las tareas, dibujados sin empresa.",
            pts=[
                ("Objetivos estratégicos", "Los objetivos están en la base de la jerarquía de objetivos (2.1.1): convierten la misión en cifras y fechas. "
                 "Pueden ser financieros, como la facturación o el margen, o no, como la cuota de mercado, la calidad o las personas, y deben exigir a la "
                 "organización en lugar de describir lo que haría de todos modos. Además se convierten en la referencia de los incentivos y del control "
                 "(10.6.1), lo que les da un poder que la misión no tiene: la gente persigue aquello por lo que se la mide."),
                ("La prueba SMART", "Específico significa una variable y un ámbito; medible, una unidad y una fuente; y temporal, una fecha y otra para "
                 "la revisión. Esas tres se comprueban leyendo el enunciado. Alcanzable y relevante no: alcanzable exige cuentas, el crecimiento que "
                 "implica la meta frente al histórico y la capacidad, y relevante exige remontar el objetivo hasta un elemento de la misión. Alcanzable "
                 "no significa fácil, pero una meta en la que nadie cree deja de guiar el comportamiento y se ignora en silencio."),
                ("OKR", "Un OKR separa la dirección de la medida. El objetivo es cualitativo e inspirador y cubre un trimestre; los resultados clave, de "
                 "dos a cinco, van cada uno de un valor inicial a una meta y se puntúan de 0 a 1 como (alcanzado − inicio) / (meta − inicio). Una media "
                 "en torno a 0,6–0,7 indica metas bien exigentes, mientras que un 1,0 cada trimestre indica que eran demasiado fáciles. Las "
                 "diapositivas del curso contrastan también SMART con los objetivos FAST: frecuentes, ambiciosos, específicos y transparentes."),
                ("Resultados clave, iniciativas y KPI", "Tres cosas se confunden a menudo. Un resultado clave es un logro que demuestra que se cumple el "
                 "objetivo; una iniciativa es el trabajo que se hace para mover un resultado clave y simplemente está hecha o no; un KPI es un indicador "
                 "que se vigila siempre, con o sin meta, y que el cuadro de mando integral (Balanced Scorecard) enlaza en un mapa estratégico (10.7.1). "
                 "Escribir tareas como resultados clave es el error clásico: un equipo puede terminar todas las tareas sin mover ningún resultado."),
                ("Lo que se mide es lo que se hace", "Como las recompensas siguen a los objetivos, una sola cifra invita a cumplirla a costa de todo lo "
                 "que deja fuera: volumen a costa del margen, rapidez a costa de la calidad. La defensa es un conjunto de resultados clave que se "
                 "protegen entre sí, de modo que ninguna cifra pueda alcanzarse sacrificando otra, con incentivos ligados al conjunto y no a un solo "
                 "número. Aquí se unen los objetivos con los sistemas de control de la unidad 10 (10.6.1)."),
            ],
            how=["Pasa las cinco letras a cada meta del caso y calcula siempre la A con las cifras del caso: el crecimiento que exige la meta frente a "
                 "lo que la empresa ha conseguido. Después reformula la meta para que la supere y añade los resultados clave e indicadores que la impulsarán."],
            case=dict(name="Termoibérica", ctx=[
                "Termoibérica es el caso de clase del curso, una empresa ficticia: un fabricante de bombas de calor de Paterna (Valencia) que vende a "
                "través de unos 1.400 instaladores en España y Portugal. En diciembre de 2022 su consejo fijó la meta de obtener el 30% de la "
                "facturación fuera de Iberia en 2027, y en 2024 entró en México, Chile y Marruecos. A finales de 2026 las ventas fuera eran de 21 M€, "
                "en torno al 10% del grupo frente al 18% previsto, y las tres operaciones perdían dinero. Las metas se fijaban en unidades vendidas, "
                "el 80% del bonus de cada director de país dependía del volumen y el consejo solo veía ventas y margen. El Anexo 1 da las ventas de "
                "Iberia (192 M€) y, para México, un margen operativo del −8,5%, 35 instaladores certificados, 4,8 reclamaciones por 100 equipos y un "
                "plazo de entrega de seis semanas; el crecimiento del 2% para Iberia es un supuesto."]),
            figs=[
                dict(case=True, t="SMART: «30% de la facturación fuera en 2027» cumple cuatro letras y falla la A", fig=B.ex_smart("es"),
                     cap="La meta del consejo revisada letra a letra, junto a una reformulación que cumple las cinco.",
                     side=["Específico, medible, relevante y temporal se leen en el enunciado; solo las cuentas de la diapositiva siguiente muestran que la meta está fuera de alcance."]),
                dict(case=True, t="Alcanzable: la meta de 2027 exige multiplicar por cuatro las ventas fuera en un año", fig=B.ex_achievable("es"),
                     cap="Datos, las cuentas de la A y la reformulación al 15% a finales de 2028.",
                     side=["El peso del 70% de Iberia fija el total, así que fuera hay que llegar a 84 M€; el 15% en 2028 exige un +30% anual, exigente pero posible si México deja de perder dinero."]),
                dict(case=True, t="OKR: «ganar la confianza del instalador mexicano» puntúa 0,73 en tres resultados clave", fig=B.ex_okr("es"),
                     cap="La cascada desde el objetivo reformulado hasta un OKR trimestral para México, con cada resultado clave puntuado (resultados ilustrativos).",
                     side=["Cada puntuación es (alcanzado − inicio) / (meta − inicio); una media de 0,73 es buena exigencia. El curso de Monterrey es una iniciativa y no puntúa."]),
                dict(case=True, t="Lo que se mide es lo que se hace: un bonus solo por unidades llevó a México a vender con descuentos del 30%", fig=B.ex_incentives("es"),
                     cap="A la izquierda, las metas y el bonus tal como los describe el caso, y sus efectos; a la derecha, un conjunto propuesto de resultados clave que se protegen entre sí.",
                     side=["Una cifra se cumplió a costa del margen y del servicio; con margen, instaladores y reclamaciones junto a las ventas, ningún resultado se compra sacrificando otro."]),
            ],
            trap="Un resultado clave es un logro, no una tarea: «impartir un curso de certificación» es una iniciativa; «200 instaladores "
                 "certificados», un resultado clave. Y alcanzable no significa fácil: la meta debe exigir, pero las cuentas deben mostrar que es posible.",
            sm=["Pasa SMART a cada meta y <b>calcula</b> la A: el 30% fuera en 2027 exige 84 M€ frente a 21 M€ hoy, cuatro veces más en un año.",
                "OKR = un objetivo cualitativo + 2–5 resultados clave puntuados (alcanzado − inicio) / (meta − inicio); 0,6–0,7 es buena exigencia; protege cada cifra con otra."],
        )],
    ),
    dict(
        title="El mapa de grupos de interés: poder, legitimidad y urgencia",
        lead="Los grupos de interés persiguen sus propios fines; cuando esos fines chocan, el conflicto se resuelve a favor de quien tiene más poder.",
        mini=mini_stakeholders(),
        gl="Poder + legitimidad + urgencia = grupo de interés definitivo; después, gestiona cada grupo según su poder y su interés.",
        steps=[dict(
            id="u2-stakeholders",
            title="Quién puede influir en la empresa: tres atributos y la matriz poder-interés",
            kp="Los grupos de interés (stakeholders) son los grupos con fines propios que influyen en lo que hace la empresa o se ven afectados por "
               "ello: accionistas, directivos y trabajadores dentro; clientes, proveedores, bancos, el Estado, la comunidad local y la sociedad fuera. "
               "Mitchell, Agle y Wood los ordenan por tres atributos, el <b>poder</b> para imponer su voluntad, la <b>legitimidad</b> de su "
               "reclamación y la <b>urgencia</b> de su demanda: con los tres un grupo es <b>definitivo</b>; con dos, <b>expectante</b>; con uno, "
               "<b>latente</b>. La <b>matriz poder-interés</b> de Mendelow convierte después el mapa en una acción para cada grupo.",
            rule="Los conflictos los resuelve el poder: averigua quién lo tiene y quién podría ganarlo.",
            fig=B.fig_stk_frame("es"),
            ft="El marco: tres atributos, siete clases y una matriz",
            side=["Cuantos más círculos ocupa un grupo, más atención recibe; la matriz fija después la acción según poder e interés, de vigilar a gestionar de cerca."],
            cap="Las clases de Mitchell, numeradas del 1 al 7, y la matriz poder-interés de Mendelow, dibujadas sin empresa.",
            pts=[
                ("Quiénes son los grupos de interés", "Un grupo de interés es cualquier grupo cuyos fines dependen de la empresa o que puede influir en "
                 "los fines de la empresa: dentro, accionistas, directivos y trabajadores; fuera, clientes, proveedores, prestamistas, el Estado, la "
                 "comunidad y la sociedad. Sus fines solo coinciden en parte, así que en la práctica la empresa es una coalición cuya dirección se "
                 "negocia. La misión (2.1.1) debe hablar a los grupos clave, y una estrategia que ignora a uno poderoso se lo encontrará en la "
                 "implantación, casi siempre como resistencia al cambio (10.4.1)."),
                ("Poder", "El poder es la capacidad de imponer la propia voluntad a la empresa, mediante la propiedad, el control de un recurso escaso, la "
                 "ley o la capacidad de bloquear. Es el atributo que resuelve los conflictos: cuando los fines chocan, gana el grupo con más poder, y por "
                 "eso las cinco fuerzas (3.3.1) hablan del poder de clientes y proveedores. El poder no es fijo: un grupo que se organiza, encuentra "
                 "alternativas o gana una palanca lo adquiere, y el que pierde su palanca queda al margen."),
                ("Legitimidad", "La legitimidad es la percepción de que la reclamación de un grupo es apropiada, por un contrato, un derecho, un motivo "
                 "moral o el riesgo que asume. Un grupo legítimo sin poder puede ser desoído, pero ignorarlo daña la reputación y puede dar poder a otros "
                 "que hagan suya su causa. Sin legitimidad, el poder por sí solo produce un grupo durmiente o peligroso, al que la empresa debe vigilar "
                 "más que atender."),
                ("Urgencia", "La urgencia es el grado en que una reclamación exige atención inmediata, porque esperar es costoso o el asunto es crítico "
                 "para el grupo. Es el atributo más volátil: aparece con un acontecimiento, como un cierre, una crisis o un plazo, y se desvanece cuando "
                 "este pasa. Como la urgencia se mueve, las clases también se mueven, así que el mapa es una foto que hay que volver a dibujar en cada "
                 "etapa de un cambio."),
                ("Siete clases", "Los tres atributos se combinan en siete clases. Con un atributo el grupo es latente: durmiente (poder), discrecional "
                 "(legitimidad) o exigente (urgencia). Con dos es expectante: dominante (poder y legitimidad), peligroso (poder y urgencia) o dependiente "
                 "(legitimidad y urgencia, de modo que necesita que otros actúen por él). Con los tres es definitivo y hay que atenderlo primero. No "
                 "todas las clases tienen miembros en cada caso, y decirlo forma parte de una buena respuesta."),
                ("Matriz poder-interés", "La matriz de Mendelow sitúa cada grupo según su poder sobre la empresa y su interés en lo que hace, y lee una "
                 "acción por cuadrante: gestionar de cerca (poder alto, interés alto), mantener satisfecho (poder alto, interés bajo), mantener "
                 "informado (poder bajo, interés alto) y vigilar (bajos en los dos). Complementa las clases: las clases dicen quién importa y la matriz "
                 "dice cómo tratar a cada grupo. Los movimientos que hay que vigilar son los de grupos que ganan poder, como un equipo que se organiza."),
            ],
            how=["En un caso, enumera los grupos, marca el poder, la legitimidad y la urgencia de cada uno, nombra la clase y da una acción concreta de "
                 "la matriz; después di qué conflicto anticipa el mapa y quién lo ganará. Si el caso describe un cambio, vuelve a dibujar el mapa en cada etapa."],
            case=dict(name="El Bulli", ctx=[
                "Los grupos de El Bulli son fáciles de enumerar y difíciles de contentar a la vez. Los propietarios, Ferran Adrià y su socio Juli Soler, "
                "decidían qué era el restaurante y cuándo abría. Un equipo creativo tenía el saber hacer; los críticos y las guías lo eligieron mejor "
                "restaurante del mundo cinco veces; las empresas pagaban su consultoría y sus libros, que financiaban el resto; cocineros en prácticas "
                "llegaban de todo el mundo para aprender; unos 8.000 comensales por temporada se elegían entre unos dos millones de peticiones; y "
                "cocinas de todas partes copiaban sus técnicas. Cuando el restaurante cerró en 2011 para convertirse en fundación, los mismos grupos se "
                "encontraron en otra situación. Las puntuaciones de poder e interés de abajo, de 1 a 5, son juicios ilustrativos sacados del caso."]),
            figs=[
                dict(case=True, t="Los tres atributos: los propietarios de El Bulli son definitivos; sus comensales, solo discrecionales", fig=B.ex_stk_classes("es"),
                     cap="Siete grupos de El Bulli situados en los tres círculos, con el motivo de cada clase.",
                     side=["Los comensales tenían una reclamación legítima pero ni poder ni urgencia: con dos millones de peticiones para 8.000 plazas, cualquiera era sustituible."]),
                dict(case=True, t="Matriz poder-interés: a los propietarios y al equipo creativo se les gestiona de cerca, y el poder decidió el calendario", fig=B.ex_stk_grid("es"),
                     cap="Los siete grupos situados con puntuaciones ilustrativas de 1 a 5, con la acción para cada uno.",
                     side=["El conflicto del calendario es la matriz en acción: los comensales querían más fechas, los propietarios eligieron seis meses de creación y ganó el grupo con más poder."]),
                dict(case=True, t="La urgencia va y viene: el cambio de 2011 deja fuera a los comensales y vuelve definitivos a los patrocinadores", fig=B.ex_stk_2011("es"),
                     cap="Cuatro grupos antes y después de que el restaurante se convirtiera en fundación, con la nueva acción para cada uno.",
                     side=["Las clases se movieron porque se movió la situación: sin comedor los comensales no tienen reclamación, y las empresas que financian la fundación ganan urgencia."]),
            ],
            trap="No clasifiques un grupo de una vez para siempre: la urgencia y el poder aparecen y desaparecen con los acontecimientos, así que un "
                 "grupo puede pasar de discrecional a definitivo en semanas. Y la legitimidad sin poder no basta para ganar un conflicto.",
            sm=["Poder + legitimidad + urgencia = <b>definitivo</b>; dos = expectante (dominante, peligroso, dependiente); uno = latente (durmiente, "
                "discrecional, exigente).",
                "Después, una acción por grupo según la matriz: gestionar de cerca, mantener satisfecho, mantener informado, vigilar; vuelve a dibujar el mapa cuando cambie la situación."],
        )],
    ),
    dict(
        title="Creación de valor y encaje empresa-sector",
        lead="Una empresa crea valor cuando sus clientes pagarían más de lo que cuesta atenderlos, y solo crea valor para el accionista cuando el beneficio supera el coste del capital.",
        mini=mini_value(),
        gl="Valor creado = disposición a pagar − coste; beneficio económico = beneficio − coste del capital; la empresa debe encajar en su sector.",
        steps=[dict(
            id="u2-value",
            title="Valor creado, valor capturado y el encaje entre empresa y sector",
            kp="Una empresa <b>crea valor</b> cuando sus clientes pagarían por lo que ofrece más de lo que cuesta producirlo: el valor creado es la "
               "distancia entre su <b>disposición a pagar</b> (DAP) y lo que necesitan recibir los proveedores. El precio y el coste reparten después "
               "ese valor entre los clientes, la empresa y sus proveedores. Para el accionista, una empresa solo crea valor cuando su beneficio supera "
               "el coste del capital que emplea, su <b>beneficio económico</b>. Y el valor solo dura cuando los objetivos, recursos y estructura de la "
               "empresa <b>encajan</b> con su sector (encaje empresa-sector).",
            rule="Una empresa solo crea valor si gana más que el coste del capital que emplea.",
            fig=B.fig_val_frame("es"),
            ft="El marco: el value stick, el beneficio económico y el encaje",
            side=["El value stick reparte el valor creado entre las partes; el beneficio económico pregunta si la parte de la empresa paga su capital, y el encaje, si casa con su sector."],
            cap="Las tres pruebas de la creación de valor dibujadas sin cifras: el caso de abajo pone euros ilustrativos en cada una.",
            pts=[
                ("Valor creado", "El valor que crea una empresa es lo que sus clientes estarían dispuestos a pagar por la oferta menos el mínimo que "
                 "aceptarían sus proveedores de insumos, trabajo y capital. Solo se mueve con dos líneas: la diferenciación sube la disposición a pagar "
                 "y la eficiencia en costes baja el coste. Una empresa puede crear mucho valor y no quedarse con nada, por eso la pregunta siguiente es "
                 "siempre quién lo captura."),
                ("Valor capturado", "El precio y el coste reparten el valor creado en tres partes: el cliente se queda la disposición a pagar menos el "
                 "precio, la empresa se queda el precio menos el coste y los proveedores reciben el coste menos su propio mínimo. Quién se lleva más "
                 "depende del poder de negociación, las fuerzas de 3.3.1: los clientes poderosos bajan el precio y los proveedores poderosos suben el "
                 "coste. Las estrategias genéricas (6.1.1) son las dos formas de ensanchar la parte de la empresa: subir la disposición a pagar o bajar "
                 "el coste."),
                ("Beneficio económico", "El beneficio contable no basta, porque el capital inmovilizado en el negocio tiene un coste: la rentabilidad que "
                 "sus dueños podrían obtener en otra parte con un riesgo parecido. El beneficio económico es el beneficio después de impuestos menos el "
                 "coste del capital por el capital empleado, y solo cuando es positivo la empresa crea valor para sus accionistas. Un negocio puede dar "
                 "beneficios en la contabilidad y aun así destruir valor, y el precio que remunera el capital es la referencia honesta para juzgar si un "
                 "negocio podría sostenerse."),
                ("Encaje empresa-sector", "Los objetivos y valores, los recursos y capacidades y la estructura y sistemas de la empresa deben encajar con "
                 "los clientes, competidores y proveedores de su sector. El encaje es lo que convierte el valor creado en valor que la empresa puede "
                 "conservar en el tiempo: una empresa construida para un entorno pierde su ventaja cuando el entorno cambia o cuando sus propios "
                 "objetivos se alejan de él. Un desajuste es un diagnóstico, y el remedio es cambiar la empresa o llevarla adonde encaje, como trata la "
                 "unidad 10 para la estructura (10.3.1)."),
            ],
            how=["En un caso, pon cifras al value stick, disposición a pagar, precio, coste y mínimo del proveedor, y di quién se queda qué. Después "
                 "calcula el beneficio económico con el capital y su coste, y cierra con el encaje: ¿casa la organización de la empresa con su sector y, "
                 "si no, qué debe cambiar?"],
            case=dict(name="El Bulli", ctx=[
                "El Bulli es el caso más claro de una empresa que creó un valor enorme y no capturó nada. Los comensales habrían pagado mucho más que "
                "el precio del menú: unos dos millones de peticiones competían por unas 8.000 plazas por temporada. Aun así, el restaurante perdía "
                "dinero y se mantenía con los libros, las conferencias y la consultoría que salían de su reputación, y en 2011 cerró como restaurante "
                "y se convirtió en fundación. Los euros de abajo son ilustrativos, elegidos para que se vea cada punto de la teoría: una disposición a "
                "pagar de 1.000 €, un precio de 250 € y un coste de 300 € por comensal, un mínimo del proveedor de 200 € y 5 M€ de capital al 8%."]),
            figs=[
                dict(case=True, t="Valor creado y capturado: El Bulli creaba unos 800 € por comensal y los comensales se lo quedaban todo", fig=B.ex_val_stick("es"),
                     cap="El value stick de un comensal (euros ilustrativos).",
                     side=["El precio estaba por debajo del coste, así que la parte de la empresa era negativa: El Bulli perdía 50 € por comensal y los comensales se quedaban 750 € del valor creado."]),
                dict(case=True, t="Beneficio económico: a 250 € por comensal el restaurante destruía valor; 350 € habrían pagado su capital", fig=B.ex_val_econ("es"),
                     cap="Los ingresos de una temporada frente a los costes operativos y el cargo por capital, al precio real y al precio que remunera el capital (ilustrativo).",
                     side=["A 250 € el beneficio económico es de −0,8 M€ por temporada; a 350 € los ingresos cubren costes y capital. Los comensales pagarían mucho más: la pérdida era una elección."]),
                dict(case=True, t="Encaje empresa-sector: El Bulli encajaba con sus comensales y sus objetivos creativos, no con sus propias cuentas", fig=B.ex_val_fit("es"),
                     cap="Los tres grupos del sector frente a los tres elementos de la empresa, con el desajuste que llevó a 2011.",
                     side=["El encaje funcionaba en todo salvo en el dinero; el cambio de 2011 reconstruyó la empresa en torno a la creatividad, donde encajaban sus objetivos y recursos."]),
            ],
            trap="No confundas valor creado con beneficio: una empresa puede crear mucho valor y no quedarse con nada, como El Bulli. Y un "
                 "beneficio contable no es creación de valor hasta que supera el coste del capital empleado.",
            sm=["<b>Valor creado</b> = disposición a pagar − mínimo del proveedor; el precio y el coste lo reparten entre clientes, empresa y proveedores.",
                "<b>Beneficio económico</b> = beneficio después de impuestos − coste del capital × capital; después comprueba el encaje entre empresa y sector."],
        )],
    ),
    dict(
        title="Lean Startup: crear, medir, aprender",
        lead="Una startup busca un modelo de negocio en condiciones de incertidumbre extrema; el Lean Startup sustituye el largo plan de negocio por experimentos rápidos y baratos.",
        mini=mini_lean(),
        gl="Hipótesis → MVP → medir → aprender → pivotar o perseverar; la innovación es de producto, de proceso o de gestión.",
        steps=[dict(
            id="u2-lean",
            title="El ciclo crear-medir-aprender, el MVP y la decisión de pivotar",
            kp="Una <b>startup</b> es una organización que busca un modelo de negocio en condiciones de incertidumbre extrema. El método <b>Lean "
               "Startup</b> sustituye el largo plan de negocio por un ciclo de experimentos rápidos: formular la hipótesis más arriesgada, construir "
               "un <b>producto mínimo viable</b> (MVP) que pueda ponerla a prueba, medir el resultado frente a un umbral fijado de antemano y aprender "
               "si hay que <b>perseverar</b> o <b>pivotar</b>. La meta es dar la vuelta al ciclo lo más rápido y barato posible, porque lo que una "
               "startup produce al principio es aprendizaje validado.",
            rule="Pon a prueba primero la hipótesis más arriesgada, con el experimento más barato que pueda demostrar que es falsa.",
            fig=B.fig_lean_frame("es"),
            ft="El marco: el ciclo, la decisión y los tipos de innovación",
            side=["Cada vuelta del ciclo termina en una decisión, perseverar o pivotar; la tabla de la derecha clasifica qué se está cambiando y cuánto."],
            cap="El ciclo crear-medir-aprender, la decisión de pivotar o perseverar y los tipos de innovación, dibujados sin empresa.",
            pts=[
                ("Startup e hipótesis", "Una startup aún no sabe quiénes son sus clientes ni por qué pagarán, así que su plan es un conjunto de "
                 "hipótesis, no de hechos. El método pide dos en particular: la hipótesis de valor (¿lo quieren los clientes?) y la hipótesis de "
                 "crecimiento (¿cómo lo encontrarán los clientes nuevos?). El orden importa: primero se prueba la suposición que, si fuera falsa, "
                 "acabaría con el negocio, porque cada euro gastado en construir encima de ella está en riesgo."),
                ("Producto mínimo viable", "El MVP es el producto más barato que genera aprendizaje validado sobre la hipótesis más arriesgada. Puede "
                 "ser un vídeo, una página de aterrizaje, un servicio hecho a mano detrás de una web o un prototipo; lo que lo hace viable es que pone a "
                 "prueba la hipótesis, no que esté terminado. El error habitual es construir demasiado antes de la primera prueba, lo que convierte un "
                 "experimento barato en un lanzamiento caro."),
                ("Medir: métricas accionables", "Una prueba necesita una métrica que una causa y efecto y un umbral fijado antes de que lleguen los "
                 "datos. Las métricas accionables, como la conversión por canal, el coste de adquirir un cliente o la retención por cohorte, le dicen "
                 "al equipo qué cambiar; las métricas de vanidad, como las visitas totales o las altas acumuladas, solo suben y no enseñan nada. Un "
                 "test A/B prueba dos versiones a la vez para poder atribuir la diferencia al cambio."),
                ("Pivotar o perseverar", "Si el resultado supera el umbral, la startup persevera y prueba la siguiente hipótesis más arriesgada; si no, "
                 "pivota. Un pivote es un cambio estructurado de un bloque del modelo de negocio, como el segmento de clientes, el canal, el modelo de "
                 "ingresos o el producto, manteniendo la visión. No es empezar de nuevo: lo aprendido se queda, y solo se sustituye la hipótesis que falló."),
                ("Innovación", "La innovación puede ser de producto, de proceso o de gestión, e incremental o radical. La innovación de producto domina "
                 "al principio del ciclo de vida de un sector y la de proceso más tarde, cuando ya existe un diseño dominante (6.6.1). El Lean Startup "
                 "es un método para gestionar la innovación de producto y de modelo de negocio en condiciones de incertidumbre, y también lo usan las "
                 "empresas establecidas para negocios nuevos que su planificación habitual no sabe evaluar."),
                ("Financiar la búsqueda", "La financiación sigue a las pruebas. En la primera etapa, los fundadores, la familia y los amigos, las "
                 "aceleradoras y los business angels pagan la idea y las primeras pruebas; en la semilla y las primeras rondas, el capital riesgo paga "
                 "cuando hay pruebas de demanda; las rondas de crecimiento y escala y, al final, una salida mediante venta o salida a bolsa llegan cuando "
                 "el modelo funciona. Cada etapa capta más dinero con menos incertidumbre, y lo que la startup puede enseñar decide quién financiará la siguiente."),
            ],
            how=["En un caso, nombra la hipótesis más arriesgada, diseña el MVP más barato que pueda demostrar que es falsa, elige una métrica "
                 "accionable con un umbral fijado de antemano y di qué harías si falla: qué bloque del modelo de negocio pivotarías."],
            case=dict(name="Dropbox", ctx=[
                "Dropbox es la historia clásica del Lean Startup. Drew Houston y Arash Ferdowsi la fundaron en 2007, con la ayuda de la aceleradora Y "
                "Combinator, para mantener los archivos sincronizados entre ordenadores. Una sincronización fiable era difícil y lenta de construir, "
                "así que antes de terminarla Houston publicó un vídeo corto que mostraba cómo funcionaría el producto, y la lista de espera de la beta "
                "saltó de unas 5.000 a 75.000 personas en una noche. Tras el lanzamiento, los anuncios en buscadores resultaron costar de 233 a 388 $ "
                "por cliente ganado para un producto de 99 $ al año, así que Dropbox pasó a un programa de recomendación que daba espacio gratis extra "
                "tanto a quien invitaba como al amigo que se daba de alta, y que subió las altas un 60% de forma permanente. Los usuarios registrados "
                "pasaron de 100.000 en septiembre de 2008 a 4 millones en enero de 2010, y la empresa salió a bolsa en el Nasdaq en 2018. Las cifras "
                "proceden de las charlas públicas de Houston; los umbrales de las diapositivas son ilustrativos."]),
            figs=[
                dict(case=True, t="El ciclo y el MVP: Dropbox probó la demanda con un vídeo antes de construir el producto", fig=B.ex_lean_loop("es"),
                     cap="La primera vuelta del ciclo de Dropbox, de la hipótesis a la decisión, y la lista de espera frente a un umbral ilustrativo.",
                     side=["El vídeo era un MVP porque probaba la hipótesis de valor sin construir la parte cara; 75.000 altas superaban cualquier umbral razonable."]),
                dict(case=True, t="Medir y pivotar: los anuncios costaban 233–388 $ por cliente para un producto de 99 $, y Dropbox cambió de canal", fig=B.ex_lean_channel("es"),
                     cap="El coste de adquirir un cliente con anuncios en buscadores frente a un año de ingresos de un cliente de pago.",
                     side=["El coste por cliente es una métrica accionable: recuperarlo en 2,4 a 3,9 años no superaba el umbral, así que se cambió la hipótesis de crecimiento, no el producto."]),
                dict(case=True, t="Perseverar: la recomendación con premio para las dos partes subió las altas un 60%, y los usuarios pasaron de 100.000 a 4 millones", fig=B.ex_lean_referral("es"),
                     cap="Los usuarios registrados antes y después del programa de recomendación, con el razonamiento de la decisión.",
                     side=["El nuevo canal superó la prueba, así que Dropbox perseveró y lo escaló: el espacio gratis le cuesta poco y quien comparte archivos atrae a otros."]),
                dict(case=True, t="Financiar la búsqueda: cada etapa de la financiación de Dropbox llegó después de una prueba", fig=B.ex_lean_funding("es"),
                     cap="La financiación de Dropbox por etapas, tal como las define la asignatura: quién pagó y qué se había demostrado.",
                     side=["El dinero creció al bajar la incertidumbre: una aceleradora para la idea, una semilla y una primera ronda con la demanda demostrada, y luego rondas mayores y la bolsa."]),
            ],
            trap="Un MVP no es una versión barata del producto final: es la prueba más barata de la hipótesis más arriesgada. Y pivotar no es "
                 "rendirse: cambia un bloque del modelo y mantiene la visión y lo aprendido.",
            sm=["Hipótesis más arriesgada → MVP → una métrica accionable con un umbral fijado de antemano → perseverar, o pivotar un bloque.",
                "La financiación sigue a las pruebas: fundadores y aceleradoras, después semilla y primeras rondas de capital riesgo, después rondas de crecimiento y una salida."],
        )],
    ),
    dict(
        title="Lienzo de modelo de negocio y Lean Canvas",
        lead="Nueve bloques describen cómo una empresa crea, entrega y captura valor; el Lean Canvas cambia cuatro de ellos para una startup que todavía está buscando.",
        mini=mini_bmc(),
        gl="Lienzo: valor a la derecha y eficiencia a la izquierda; el Lean Canvas incorpora problema, solución, métricas y ventaja injusta.",
        steps=[dict(
            id="u2-bmc",
            title="Los nueve bloques de un modelo de negocio, y el Lean Canvas",
            kp="El <b>lienzo de modelo de negocio</b> (Business Model Canvas) de Osterwalder y Pigneur describe en una página, en nueve bloques, cómo "
               "una empresa crea, entrega y captura valor. La derecha es el <b>lado del valor</b>: segmentos de clientes, propuesta de valor, canales, "
               "relación con clientes y fuentes de ingresos. La izquierda es el <b>lado de la eficiencia</b>: actividades clave, recursos clave, socios "
               "clave y estructura de costes. El <b>Lean Canvas</b> lo adapta a una startup que todavía busca su modelo y sustituye cuatro bloques por "
               "problema, solución, métricas clave y ventaja injusta.",
            rule="Describe el modelo de negocio bloque a bloque; en una comparación, escribe solo los bloques que difieren.",
            fig=B.fig_bmc_frame("es"),
            ft="El marco: nueve bloques, y los cuatro que cambia el Lean Canvas",
            side=["Se lee de derecha a izquierda: quién paga y por qué, y después lo que hace falta para entregarlo. En naranja, los bloques que una startup sustituye por hipótesis."],
            cap="Los nueve bloques y la pregunta que responde cada uno, dibujados sin empresa.",
            pts=[
                ("El lado del valor", "La mitad derecha parte de los segmentos de clientes, los grupos para los que la empresa crea valor y que pagan, y "
                 "de la propuesta de valor, la necesidad que la empresa cubre a cada segmento y por qué ella y no un rival. Los canales y la relación "
                 "con clientes dicen cómo se llega a cada segmento, cómo se le atiende y cómo se le retiene, y las fuentes de ingresos dicen por qué "
                 "pagan los clientes, cómo y cuánto. Un negocio puede servir a más de un segmento; en una plataforma, dos segmentos se necesitan entre "
                 "sí y cada uno necesita su propia propuesta."),
                ("El lado de la eficiencia", "La mitad izquierda enumera lo que hace falta para entregar la propuesta: las actividades clave que la "
                 "empresa debe hacer bien, los recursos clave que necesita, los socios clave que suministran o hacen parte del trabajo y la estructura de "
                 "costes que resulta. Aquí se aplican la cadena de valor (4.2.1) y la prueba VRIO (4.3.1): las actividades y recursos escasos y "
                 "difíciles de copiar son donde vive la ventaja del modelo."),
                ("Leer el lienzo", "El lienzo se lee como un sistema, no como nueve listas: las fuentes de ingresos deben superar la estructura de costes, "
                 "y cada bloque debe apoyar la propuesta de valor. Su uso principal en un caso es la comparación: escribe dos modelos uno al lado del "
                 "otro, y los bloques que difieren son los que explican la diferencia de resultados. Un lienzo que podría describir a cualquier empresa "
                 "del sector todavía no ha encontrado lo que esta tiene de particular."),
                ("El Lean Canvas", "El Lean Canvas de Ash Maurya mantiene los segmentos, la propuesta de valor (como propuesta única de valor), los "
                 "canales, los costes y los ingresos, y cambia cuatro bloques para una startup que aún no conoce su modelo: el problema sustituye a los "
                 "socios clave, la solución a las actividades clave, las métricas clave a los recursos clave y la ventaja injusta a la relación con "
                 "clientes. Cada bloque es una hipótesis que se prueba con el ciclo de 2.5.1, y «ninguna todavía» es una respuesta honesta para la "
                 "ventaja injusta al principio."),
            ],
            how=["En un caso, llena los nueve bloques con hechos del caso y di después qué bloques sostienen la ventaja y cómo cubren los ingresos los "
                 "costes. Para comparar dos modelos, escribe solo los bloques que difieren; para una startup, usa el Lean Canvas y nombra su bloque más arriesgado."],
            case=dict(name="Airbnb", ctx=[
                "Airbnb nació en 2007, cuando sus fundadores, apurados para pagar el alquiler, pusieron colchones hinchables en su piso de San "
                "Francisco y los alquilaron a visitantes de un congreso de diseño con los hoteles llenos. En 2008 lanzaron AirBed & Breakfast, una web "
                "para alquilar una cama o una habitación libre, que pasó a llamarse Airbnb en 2009 y creció hasta ser un mercado de millones de "
                "viviendas en todo el mundo. Airbnb no es dueña de ninguna habitación: los anfitriones las anuncian, los huéspedes las reservan y Airbnb "
                "cobra una tarifa de servicio por cada reserva, durante años dividida en torno a un 3% al anfitrión y un 14% al huésped, aunque las "
                "tasas varían por mercado y la empresa ha ido pasando muchos anuncios a una tarifa única que paga el anfitrión. Los lienzos de abajo "
                "están redactados a partir de esta historia pública, no sacados de documentos de Airbnb."]),
            figs=[
                dict(case=True, t="Los nueve bloques: Airbnb gestiona un negocio de alojamiento sin ser dueña de una sola habitación", fig=B.ex_bmc_airbnb("es"),
                     cap="El lienzo de Airbnb, redactado a partir de información pública.",
                     side=["Los anfitriones aparecen dos veces, como socio clave que aporta las habitaciones y como segmento que paga una tarifa: la marca de una plataforma de dos lados."]),
                dict(case=True, t="Comparar dos modelos: Airbnb y una cadena hotelera difieren en cuatro bloques, y esos bloques explican su crecimiento", fig=B.ex_bmc_compare("es"),
                     cap="Una cadena hotelera típica y Airbnb, bloque a bloque; solo se escriben los bloques que difieren.",
                     side=["Las dos venden noches a viajeros; la diferencia está en la eficiencia, donde una plataforma sustituye a los edificios y la capacidad crece dando de alta anfitriones."]),
                dict(case=True, t="Fuentes de ingresos: de los 114 € que paga un huésped por una noche de 100 €, Airbnb se queda 17 € sin ser dueña de la habitación", fig=B.ex_bmc_take("es"),
                     cap="Una reserva con el modelo de tarifa dividida (tasas ilustrativas).",
                     side=["Los ingresos crecen con las reservas, no con las habitaciones, y los costes apenas crecen con ellas: así encajan las fuentes de ingresos con la estructura de costes."]),
                dict(case=True, t="El Lean Canvas: AirBed & Breakfast en 2008, cada bloque una hipótesis y todavía sin ventaja injusta", fig=B.ex_bmc_lean("es"),
                     cap="Un Lean Canvas de la startup de 2008, redactado a partir de su historia pública.",
                     side=["El bloque más arriesgado era el problema: ¿pagarían unos desconocidos por dormir en casa de alguien? La red de anfitriones y reseñas fue la ventaja injusta solo después."]),
            ],
            trap="El lienzo describe un modelo, no demuestra que funcione: comprueba que los ingresos cubren los costes y que los bloques se apoyan "
                 "entre sí. Y en el Lean Canvas una ventaja injusta es algo que los rivales no pueden copiar ni comprar fácilmente, no una prestación.",
            sm=["Derecha = valor (segmentos, propuesta, canales, relación, ingresos); izquierda = eficiencia (actividades, recursos, socios, costes).",
                "Compara modelos por los bloques que difieren; para una startup, el Lean Canvas incorpora problema, solución, métricas clave y ventaja injusta."],
        )],
    ),
]

EXS = [
    ("Un grupo de alimentación ficticio declara: «Nuestra misión es ser la mejor empresa de alimentación del mundo mediante la excelencia y la "
     "innovación». Fabrica platos preparados refrigerados que se venden en supermercados españoles, el 70% con la marca propia del distribuidor. "
     "Valora la misión y reformúlala.",
     "<p><b>Valoración.</b> No cumple los tres elementos: <i>qué</i> («alimentación» no es lo que hace: platos preparados refrigerados), "
     "<i>para quién</i> (no nombra al cliente; en realidad sirve a dos, los distribuidores y el consumidor final) y <i>ventaja</i> («excelencia "
     "e innovación» podría ser de cualquiera). «Ser la mejor del mundo» es una visión, y poco creíble para una empresa que vende el 70% con "
     "marcas ajenas.</p>"
     "<p><b>Reformulación.</b> Misión: «Elaboramos platos preparados frescos y saludables para hogares españoles con poco tiempo, y somos el socio "
     "más fiable de los distribuidores que los venden, con recetas que cambian cada temporada y entrega en menos de 24 horas». Visión: «Que una "
     "comida casera y saludable sea la opción más fácil un día laborable». Después, añade un objetivo SMART que la mida (p. ej., entregas a "
     "tiempo ≥ 98,5% en 2027).</p>"),
    ("Una instaladora solar ficticia vendió 4 M€ en Portugal en 2026, un 2% de cuota en un mercado que crece un 10% al año. El objetivo del "
     "consejo es «crecer mucho en Portugal». Conviértelo en un objetivo SMART para 2028 y en un OKR para el próximo trimestre.",
     "<p>Mercado 2026 = 4 / 0,02 = 200 M€; 2028 = 200 × 1,1² = 242 M€. Solo con mantener el 2% de cuota se venden 242 × 0,02 = 4,8 M€; con un 3% "
     "de cuota, <b>7,3 M€</b>.</p><p><b>SMART:</b> «Alcanzar 7,3 M€ de ventas en Portugal (3% de cuota) en diciembre de 2028, con un margen "
     "operativo de al menos el 8%». Específico (Portugal, ventas), medible (€, cuota), alcanzable (ventas +35% al año: un 10% del mercado y en "
     "torno a un 22% anual de ganancia de cuota), relevante (crecimiento fuera) y con plazo (2028).</p>"
     "<p><b>OKR:</b> Objetivo «Ser la instaladora que recomiendan los hogares de Lisboa». KR1: de 40 a 70 instalaciones al mes; KR2: de 2 a 4 "
     "electricistas asociados; KR3: valoración de clientes de 4,1 a 4,6. Si al cierre del trimestre llega a 61, 3 y 4,4: puntuaciones 21/30 = 0,7, "
     "1/2 = 0,5, 0,3/0,5 = 0,6, media <b>0,6</b>.</p>"),
    ("Una empresa textil ficticia va a cerrar una planta con 300 trabajadores en un pueblo de 12.000 habitantes. Clasifica a los grupos de "
     "interés por poder, legitimidad y urgencia y propón una acción para los clave.",
     "<ul><li><b>Trabajadores y sindicatos</b>: legitimidad y urgencia, y poder cuando pueden ir a la huelga u ocupar la planta: <b>definitivos</b>. "
     "Acción: negociar pronto (indemnizaciones, recolocación, un plan de recualificación).</li><li><b>Accionistas de control</b>: poder y "
     "legitimidad, y urgencia si la planta pierde dinero: <b>definitivos</b>. Acción: presentar el cierre con su coste y el riesgo reputacional.</li>"
     "<li><b>Gobierno regional</b>: poder (licencias, ayudas) y legitimidad: <b>dominante</b>. Acción: ofrecer un plan para reindustrializar el "
     "emplazamiento.</li><li><b>Pueblo y comercio local</b>: legitimidad y urgencia, poco poder: <b>dependientes</b>. Acción: mantenerlos "
     "informados y financiar una oficina local de empleo.</li><li><b>Activistas que bloquean la puerta</b> sin reclamación directa: poder y "
     "urgencia: <b>peligrosos</b>. Acción: seguridad, y diálogo a través de los sindicatos.</li>"
     "<li><b>Clientes</b>: legitimidad, sin urgencia si el suministro está garantizado: <b>discrecionales</b>. Acción: asegurar el suministro desde "
     "la otra planta.</li></ul>"),
    ("Un grupo ficticio tiene dos divisiones. División A: beneficio después de impuestos de 6 M€ con 40 M€ de capital. División B: 9 M€ con "
     "120 M€. El coste del capital es del 8%. ¿Qué división crea valor? ¿Cuál debe recibir los próximos 20 M€ de inversión?",
     "<p>Rentabilidad del capital: A = 6 / 40 = <b>15%</b>; B = 9 / 120 = <b>7,5%</b>.</p><p>Beneficio económico: A = 6 − 0,08 × 40 = "
     "<b>+2,8 M€</b>; B = 9 − 0,08 × 120 = <b>−0,6 M€</b>.</p><p>B tiene más beneficio contable pero destruye valor, porque rinde menos del 8% "
     "que exigen los accionistas. Los próximos 20 M€ deben ir a A si pueden invertirse con una rentabilidad superior al 8%; B necesita un plan "
     "para subir su rentabilidad (reducir capital o mejorar el margen) antes de recibir más dinero.</p>"),
    ("Una app ficticia de reserva de pistas de pádel lanza dos MVP. Jugadores: una web de prueba con 1.500 visitantes y 45 registros (umbral "
     "fijado de antemano: 4%). Clubes: 30 clubes contactados, 9 firman una carta de intención para pagar 49 € al mes (umbral: 20%). ¿Qué deben "
     "hacer los fundadores?",
     "<p>Jugadores: 45 / 1.500 = <b>3,0%</b> &lt; 4%: falla la hipótesis de que los jugadores se registrarán por su cuenta. Clubes: 9 / 30 = "
     "<b>30%</b> &gt; 20%: se cumple la hipótesis de que los clubes pagarán.</p><p><b>Pivotar</b> el segmento de clientes: mantener la visión "
     "(llenar pistas de pádel con menos fricción) pero vender a los clubes como herramienta de reservas y que los jugadores lleguen a través de "
     "sus clubes. Ingresos potenciales si el 30% se mantiene en los 400 clubes de la región: 400 × 0,3 × 49 × 12 = <b>70.600 € al año</b>; el "
     "siguiente ciclo debe comprobar si los clubes siguen pagando a los tres meses (tasa de abandono o churn).</p>"),
    ("En 2011 El Bulli dejó de servir cenas y se convirtió en una fundación dedicada a la creatividad. ¿Qué bloques de su lienzo de modelo de "
     "negocio cambian?",
     "<p><b>Propuesta de valor</b>: de un menú degustación único a conocimiento creativo (investigación, archivos, ideas compartidas con el mundo "
     "culinario). <b>Segmentos de clientes</b>: de los comensales a chefs, investigadores, empresas y público. <b>Fuentes de ingresos</b>: de los "
     "menús (que no cubrían costes) a patrocinios, alianzas, libros y exposiciones. <b>Actividades clave</b>: de cocinar el menú de una temporada "
     "a investigar, catalogar y comunicar la creatividad. <b>Estructura de costes</b>: sin costes de servicio del restaurante; en su lugar, costes "
     "de investigación y de contenidos.</p><p>Sin cambios: los recursos clave (el equipo creativo y la reputación) y el valor de la creatividad "
     "primero. El cambio es un nuevo ajuste entre fines y estructura (2.4.1).</p>"),
]
