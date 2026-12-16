"""Unit 8, technology, sustainability and talent: the framework figures (no company, no case figures) and the case figures, in English
(L="en") or Spanish (L="es"). Cases: Netflix (8.1, 8.2, with Glovo as the platform), Ikea (8.3, 8.4), Glovo (8.5, 8.6).
Every euro figure in a case slide is illustrative unless the slide says otherwise; dates and public goals are the companies' own.
Shared illustrative numbers: one Glovo order of €40 leaves €3.60 (worked example 3); an employed courier costs €1,560 a month
(€1,200 gross × 1.30); a Netflix member pays €12 a month at a 40% gross margin; the Glovo city manager has a €20k target bonus."""
import math

from svg import Svg, C, TONES, text_width, wrap, matrix_axes, axes_room, AX_FOOT
from bilingual.common import money, num, pct, rows


def nf(L, v, dec=0, sign=False):
    """1,234.5 in English, 1.234,5 in Spanish; a typographic minus."""
    t = "{:,.{d}f}".format(abs(v), d=dec)
    if L == "es":
        t = t.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t


def _soft(tone):
    return TONES[tone][0], TONES[tone][1]


HEX = {"grey": "#c3ccd9", "blue": "#2f5bd3", "green": "#1f7a4d", "red": "#b03a3a", "orange": "#b8460f", "purple": "#6b3fb3"}

W = {"en": {}, "es": {}}

# ====================================================================== 8.1 the DBM grid
W["en"].update(
    dbm_desc="Description: the MIT CISR grid crosses knowledge of the end customer, partial or complete, with business design, value chain or "
             "ecosystem: supplier bottom left, omnichannel top left, modular producer bottom right, ecosystem driver top right, each with its "
             "digital advantage; arrows around the grid are the usual moves between models.",
    dbm_cells=[("Omnichannel", "blue", "Owns the customer relationship across physical and digital channels, in its own value chain; bundles "
                "products around the customer's needs.", "customer experience"),
               ("Ecosystem driver", "green", "The destination for a whole domain: adds partners' and even rivals' offers and takes a rent "
                "on each match.", "all three"),
               ("Supplier", "orange", "Sells through someone else's channel and competes on product and cost; loses power as channels "
                "go digital.", "content (the product)"),
               ("Modular producer", "purple", "A plug-and-play product that any ecosystem connects through APIs; must stay among the "
                "best few.", "platform")],
    dbm_adv="Digital advantage",
    dbm_top="open the platform to third parties, even rivals", dbm_bot="expose the product through APIs",
    dbm_left="go direct (D2C), capture customer data", dbm_right="add the customer relationship",
    dbm_y="Knowledge of the end customer", dbm_yt=["Complete", "Partial"], dbm_xt=["Value chain", "Ecosystem"],
    dbm_x="Business design: who controls brand, price, contracts, data and IP",
    # calc: Brisamar goes direct (worked example 1)
    br_desc="Description: Brisamar, a fictional insurer that sells through 300 agents: premiums of 128 million euros, a 15 percent commission, "
            "25 percent of renewals moved to an app served at 5 percent saves 3.2 million euros a year; on a small grid the app moves it from "
            "supplier towards omnichannel, at the risk of a conflict with its agents.",
    br_t="A supplier goes direct: Brisamar, fictional insurer (€)",
    br_r=[("Premiums today", "400,000 policies × €320 = **€128m**"), ("Agents' commission", "15% × €128m = **€19.2m** a year"),
          ("Renewals moved to the app", "25% × €128m = €32m, served at 5%"), ("Saving", "(15% − 5%) × €32m = **€3.2m** a year"),
          ("So", "worth it, if the agents stay on side")],
    br_cells=["Omnichannel", "Ecosystem\ndriver", "Supplier", "Modular\nproducer"], br_today="today", br_app="with the app",
    br_risk=("Risk: channel conflict", "the agents sell 100% today: keep them for advice and pay a smaller commission on online renewals"),
    # case: the video market on the grid
    mk_desc="Description: the video market around Netflix as a network: film studios, suppliers, license content to Netflix for a fee "
            "and never see the viewer; Amazon Web Services, a modular producer, rents it cloud capacity; telecom operators such as Movistar, "
            "omnichannel, bundle Netflix and see only their own bill; Netflix, the ecosystem driver, holds the membership and every view and "
            "sets the rules the partners follow.",
    mk_nodes=[("Film studios", "orange", "supplier", "license series and films to whoever pays, as Sony Pictures does", 0),
              ("Amazon Web Services", "purple", "modular producer", "the cloud Netflix runs on, plugged into many other firms", 0),
              ("Telecom operators", "blue", "omnichannel", "Movistar in Spain bundles Netflix into its fibre and TV packages", 1),
              ("Viewers", "grey", "", "more than 300 million paid memberships, direct or through an operator", -1)],
    mk_hub=("Netflix: ecosystem driver", "owns the membership, the viewing data and the rules partners follow"),
    mk_flows=["content, for a licence fee", "cloud capacity, paid by use", "Netflix inside their bundles", "membership in, viewing data back"],
    mk_meter="sees the viewer:", mk_lv=["never", "its own bill", "every view"],
    # case: Netflix's path
    np_desc="Description: Netflix on a timeline: 1999 DVD-by-mail subscription, 2007 streaming, 2013 its own series, 2022 and 2023 an "
            "ad-supported plan and paid sharing, end of 2024 more than 300 million paid memberships.",
    np_ev=[(1999, "1999: DVD by mail", "a monthly subscription that owns the customer relationship (experience)", "blue"),
           (2007, "2007: streaming", "the service on every screen, its own delivery network (platform)", "blue"),
           (2013, "2013: its own series", "content nobody else has, from House of Cards on (content)", "blue"),
           (2022.5, "2022 and 2023", "an ad-supported plan, then paid sharing: more revenue per member", "orange"),
           (2024.9, "End of 2024", "more than 300 million paid memberships", "green")],
    np_foot="Each step added a digital advantage and more partners around the service: from omnichannel to ecosystem driver.",
    # case: three advantages
    av_desc="Description: three columns, content, customer experience and platform, each with Netflix's evidence and the model it would "
            "make on its own; together they make Netflix an ecosystem driver.",
    av_cols=[("Content", "orange", "alone: a supplier", ["its own series and films since House of Cards (2013)", "a catalogue licensed from studios",
                                                         "local productions in many countries"]),
             ("Customer experience", "blue", "alone: omnichannel", ["one subscription, every screen, cancel any month",
                                                                    "profiles and recommendations for each member", "a Netflix button on many TV remotes"]),
             ("Platform", "purple", "alone: a modular producer", ["streaming technology and its own delivery network (Open Connect)",
                                                                  "recommendation algorithms fed by viewing data", "runs on the AWS cloud"])],
    av_res="Ecosystem driver: the three together, with partners on every side",
)
W["es"].update(
    dbm_desc="Descripción: la matriz del MIT CISR cruza el conocimiento del cliente final, parcial o completo, con el diseño del negocio, cadena "
             "de valor o ecosistema: proveedor abajo a la izquierda, omnicanal arriba a la izquierda, productor modular abajo a la derecha e "
             "impulsor del ecosistema arriba a la derecha, cada uno con su ventaja digital; las flechas alrededor son los movimientos habituales.",
    dbm_cells=[("Omnicanal", "blue", "Es dueño de la relación con el cliente en canales físicos y digitales, dentro de su propia cadena; "
                "agrupa productos según lo que necesita el cliente.", "experiencia de cliente"),
               ("Impulsor del ecosistema", "green", "El destino de todo un ámbito: añade ofertas de socios e incluso de rivales y "
                "cobra una renta por cada encuentro.", "las tres"),
               ("Proveedor", "orange", "Vende a través del canal de otro y compite en producto y coste; pierde poder a medida que los "
                "canales se digitalizan.", "contenido (el producto)"),
               ("Productor modular", "purple", "Un producto listo para conectar que cualquier ecosistema integra mediante API; debe "
                "estar entre los mejores.", "plataforma")],
    dbm_adv="Ventaja digital",
    dbm_top="abrir la plataforma a terceros, incluso rivales", dbm_bot="ofrecer el producto mediante API",
    dbm_left="ir directo (D2C), captar datos", dbm_right="añadir la relación con el cliente",
    dbm_y="Conocimiento del cliente final", dbm_yt=["Completo", "Parcial"], dbm_xt=["Cadena de valor", "Ecosistema"],
    dbm_x="Diseño del negocio: quién controla marca, precio, contratos, datos y PI",
    br_desc="Descripción: Brisamar, una aseguradora ficticia que vende a través de 300 agentes: primas de 128 millones de euros, una comisión "
            "del 15 por ciento; pasar el 25 por ciento de las renovaciones a una app con un coste del 5 por ciento ahorra 3,2 millones al año; "
            "en una matriz pequeña la app la lleva de proveedor hacia omnicanal, con el riesgo de un conflicto con sus agentes.",
    br_t="Un proveedor va directo: Brisamar, aseguradora ficticia (€)",
    br_r=[("Primas hoy", "400.000 pólizas × 320 € = **128 M€**"), ("Comisión de los agentes", "15% × 128 M€ = **19,2 M€** al año"),
          ("Renovaciones que pasan a la app", "25% × 128 M€ = 32 M€, servidas al 5%"), ("Ahorro", "(15% − 5%) × 32 M€ = **3,2 M€** al año"),
          ("Por tanto", "compensa si los agentes no se oponen")],
    br_cells=["Omnicanal", "Impulsor del\necosistema", "Proveedor", "Productor\nmodular"], br_today="hoy", br_app="con la app",
    br_risk=("Riesgo: conflicto de canal", "los agentes venden hoy el 100%: mantenerlos para asesorar y pagarles menos comisión por las renovaciones online"),
    mk_desc="Descripción: el mercado del vídeo alrededor de Netflix como una red: los estudios de cine, proveedores, licencian contenido a "
            "Netflix por una cuota y nunca ven al espectador; Amazon Web Services, productor modular, le alquila capacidad en la nube; las "
            "operadoras como Movistar, omnicanal, incluyen Netflix en sus paquetes y solo ven su propia factura; Netflix, impulsor del "
            "ecosistema, tiene la suscripción y cada visionado y fija las reglas que siguen los socios.",
    mk_nodes=[("Estudios de cine", "orange", "proveedor", "licencian series y películas a quien pague, como Sony Pictures", 0),
              ("Amazon Web Services", "purple", "productor modular", "la nube sobre la que funciona Netflix, conectada a muchas empresas", 0),
              ("Operadoras", "blue", "omnicanal", "Movistar en España incluye Netflix en sus paquetes de fibra y televisión", 1),
              ("Espectadores", "grey", "", "más de 300 millones de suscripciones de pago, directas o a través de una operadora", -1)],
    mk_hub=("Netflix: impulsor del ecosistema", "dueño de la suscripción, de los datos de visionado y de las reglas"),
    mk_flows=["contenido, por una cuota de licencia", "capacidad en la nube, pago por uso", "Netflix dentro de sus paquetes", "suscripción y datos de visionado"],
    mk_meter="ve al espectador:", mk_lv=["nunca", "su factura", "cada visionado"],
    np_desc="Descripción: Netflix en una cronología: 1999 suscripción de DVD por correo, 2007 streaming, 2013 series propias, 2022 y 2023 un "
            "plan con anuncios y el cobro por compartir cuenta, finales de 2024 más de 300 millones de suscripciones de pago.",
    np_ev=[(1999, "1999: DVD por correo", "una suscripción mensual dueña de la relación con el cliente (experiencia)", "blue"),
           (2007, "2007: streaming", "el servicio en todas las pantallas, con su propia red de distribución (plataforma)", "blue"),
           (2013, "2013: series propias", "contenido que nadie más tiene, desde House of Cards (contenido)", "blue"),
           (2022.5, "2022 y 2023", "un plan con anuncios y el cobro por compartir cuenta: más ingreso por miembro", "orange"),
           (2024.9, "Finales de 2024", "más de 300 millones de suscripciones de pago", "green")],
    np_foot="Cada paso añadió una ventaja digital y más socios alrededor del servicio: de omnicanal a impulsor del ecosistema.",
    av_desc="Descripción: tres columnas, contenido, experiencia de cliente y plataforma, cada una con las evidencias de Netflix y el modelo que "
            "daría por sí sola; juntas hacen de Netflix un impulsor del ecosistema.",
    av_cols=[("Contenido", "orange", "por sí solo: un proveedor", ["series y películas propias desde House of Cards (2013)",
                                                                   "un catálogo licenciado a los estudios", "producciones locales en muchos países"]),
             ("Experiencia de cliente", "blue", "por sí sola: omnicanal", ["una suscripción, todas las pantallas, se cancela cualquier mes",
                                                                           "perfiles y recomendaciones para cada miembro", "un botón de Netflix en muchos mandos de TV"]),
             ("Plataforma", "purple", "por sí sola: un productor modular", ["tecnología de streaming y red de distribución propia (Open Connect)",
                                                                             "algoritmos de recomendación alimentados con datos de visionado",
                                                                             "funciona sobre la nube de AWS"])],
    av_res="Impulsor del ecosistema: las tres a la vez, con socios en todos los lados",
)


def fig_dbm_frame(L):
    """The framework alone: the DBM grid, its four models, their digital advantage and the usual moves. No companies."""
    w = W[L]
    s = Svg(640, 340, w["dbm_desc"])
    X0, Y0, CW, CH, G = 84, 30, 236, 122, 6
    for k, (title, tone, body, adv) in enumerate(w["dbm_cells"]):
        c, r = k % 2, k // 2
        x, y = X0 + c * (CW + G), Y0 + r * (CH + G)
        f, st = _soft(tone)
        s.rect(x, y, CW, CH, fill=f, stroke=st, rx=8)
        s.text(x + 12, y + 20, title, size=13, color=st, anchor="start", bold=True)
        s.box(x + 4, y + 25, CW - 16, 56, body, tone="none", size=10, align="start", valign="top", pad=8)
        s.text(x + 12, y + CH - 12, w["dbm_adv"] + ":", size=9.5, color="muted", anchor="start")
        s.pill(x + 20 + text_width(w["dbm_adv"] + ":", 9.5) * 1.12, y + CH - 25, adv, tone=tone, size=9.5, h=17, pad=7)
    xm1, xm2 = X0 + CW * 0.62, X0 + CW + G + CW * 0.38
    ym1, ym2 = Y0 + CH + G + CH * 0.5, Y0 + CH * 0.5
    s.arrow(xm1, 22, xm2, 22, color="green", label=w["dbm_top"], lsize=10, loff=(0, -7), sw=1.6)
    s.arrow(xm1, 306, xm2, 306, color="purple", label=w["dbm_bot"], lsize=10, loff=(0, 14), sw=1.6)
    s.arrow(56, ym1, 56, ym2, color="blue", sw=1.6)
    s.vtext(68, Y0 + CH + G / 2, w["dbm_left"], size=10, color="blue", bold=False)
    s.arrow(578, ym1, 578, ym2, color="green", sw=1.6)
    s.vtext(592, Y0 + CH + G / 2, w["dbm_right"], size=10, color="green", bold=False)
    s.vtext(14, Y0 + CH + G / 2, w["dbm_y"], size=11)
    s.vtext(36, Y0 + CH / 2, w["dbm_yt"][0], size=10.5, color="muted", bold=False)
    s.vtext(36, Y0 + CH + G + CH / 2, w["dbm_yt"][1], size=10.5, color="muted", bold=False)
    s.text(X0 + CW / 2, 294, w["dbm_xt"][0], size=10.5, color="muted")
    s.text(X0 + CW + G + CW / 2, 294, w["dbm_xt"][1], size=10.5, color="muted")
    s.text(X0 + CW + G / 2, 336, w["dbm_x"], size=11, bold=True)
    return s.render()


def calc_brisamar(L):
    """Worked example 1: a supplier (an insurer selling through agents) goes direct with an app."""
    w = W[L]
    s = Svg(640, 250, w["br_desc"])
    s.text(20, 18, w["br_t"], size=11.5, bold=True, anchor="start")
    rows(s, 20, 32, 330, w["br_r"], rh=42)
    # small grid: the move from supplier to omnichannel
    x0, y0, cw, ch, g = 400, 30, 108, 56, 6
    tones = ["blue", "grey", "orange", "grey"]
    for k, t in enumerate(w["br_cells"]):
        c, r = k % 2, k // 2
        x, y = x0 + c * (cw + g), y0 + r * (ch + g)
        f, st = _soft(tones[k])
        s.rect(x, y, cw, ch, fill=f, stroke=st, rx=6)
        s.text(x + cw / 2, y + 20, t, size=10, bold=True, color=st if tones[k] != "grey" else "muted")
    s.text(x0 + cw / 2, y0 + ch + g + 40, w["br_today"], size=10, color="orange", italic=True)
    s.text(x0 + cw / 2, y0 + 40, w["br_app"], size=10, color="blue", italic=True)
    s.arrow(x0 - 10, y0 + ch + g + ch / 2, x0 - 10, y0 + ch / 2, color="blue", sw=1.8)
    s.box(380, 166, 250, 70, w["br_risk"][1], title=w["br_risk"][0], tone="red", size=10, title_size=10.5, align="start", pad=12)
    return s.render()


def ex_dbm_market(L):
    """Case: the video market around Netflix as a network, each partner with how much of the viewer it sees and the way it plugs in."""
    w = W[L]
    s = Svg(640, 310, w["mk_desc"])

    def meter(x, y, lv, light=False):
        fg = "#ffffff" if light else C["fg"]
        s.text(x, y + 3.5, w["mk_meter"], size=9.5, color="#ffffff" if light else "muted", anchor="start")
        x0 = x + text_width(w["mk_meter"], 9.5) * 1.12 + 10
        for k in range(3):
            on = k < [0, 1, 3][lv]
            s.circle(x0 + k * 12, y, 4.2, fill=fg if on else ("none" if light else "white"), stroke=fg, sw=1.2)
        s.text(x0 + 32, y + 3.5, w["mk_lv"][lv], size=9.5, color=fg, anchor="start", bold=True)

    boxes = [(10, 8), (330, 8), (10, 222), (330, 222)]
    for (x, y), (t, tone, model, body, lv) in zip(boxes, w["mk_nodes"]):
        bw, bh = 300, 80
        f, st = _soft(tone)
        s.rect(x, y, bw, bh, fill=f, stroke=st, rx=8)
        s.text(x + 12, y + 20, t, size=11.5, color=st if tone != "grey" else "fg", anchor="start", bold=True)
        if model:
            s.pill(x + bw - 10, y + 8, model, tone=tone, size=9.5, h=17, pad=7, anchor="end")
        s.box(x + 4, y + 24, bw - 34, 34, body, tone="none", size=10, align="start", valign="top", pad=8)
        if lv >= 0:
            meter(x + 12, y + 68, lv)
    s.rect(130, 122, 380, 66, fill=C["green"], stroke=C["green"], rx=8)
    s.text(320, 141, w["mk_hub"][0], size=12.5, bold=True, color="#ffffff")
    s.text(320, 158, w["mk_hub"][1], size=10, color="#ffffff")
    meter(258, 175, 2, light=True)
    for (x, y1, y2, head), lab in zip([(200, 89, 121, "end"), (440, 89, 121, "end"), (200, 189, 221, "end"), (440, 189, 221, "both")], w["mk_flows"]):
        s.arrow(x, y1, x, y2, color="muted", sw=1.5, head=head)
        s.text(x + 8, (y1 + y2) / 2 + 4, lab, size=9.5, color="muted", anchor="start", italic=True)
    return s.render()


def _leader(s, x, y_axis, bx, w, y_box):
    """Dashed leader from a dot on a time axis to its box: straight if the dot is under the box, else an elbow to the box centre."""
    if bx + 6 < x < bx + w - 6:
        s.line(x, y_axis, x, y_box, color="muted", dash="2 2")
    else:
        ym = (y_axis + y_box) / 2
        s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (x, y_axis, x, ym, bx + w / 2, ym, bx + w / 2, y_box), color="muted", dash="2 2")


def ex_netflix_path(L):
    """Case: Netflix's moves on a timeline, each adding a digital advantage."""
    w = W[L]
    s = Svg(640, 270, w["np_desc"])
    Y = 132

    def px(yr):
        return 40 + (yr - 1997) * 20.4
    s.line(px(1997), Y, px(2025.5), Y, color="muted", sw=1.4)
    for yr in (2000, 2005, 2010, 2015, 2020, 2025):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=9.5, color="muted")
    centres = [92, 250, 372, 506, 560]
    sides = ["up", "down", "up", "down", "up"]
    bw, bh = 142, 66
    for (yr, t, d, tone), c, side in zip(w["np_ev"], centres, sides):
        x = px(yr)
        bx = min(max(c - bw / 2, 8), 632 - bw)
        by = 24 if side == "up" else 172
        _leader(s, x, Y - 5 if side == "up" else Y + 5, bx, bw, by + bh + 1 if side == "up" else by - 1)
        s.circle(x, Y, 4, fill=HEX[tone], stroke=HEX[tone])
        s.box(bx, by, bw, bh, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.text(20, 262, w["np_foot"], size=10, color="muted", anchor="start", italic=True)
    return s.render()


def ex_netflix_adv(L):
    """Case: the three digital advantages, each with Netflix's evidence, converging on the ecosystem driver."""
    w = W[L]
    s = Svg(640, 300, w["av_desc"])
    for i, (h, tone, alone, ev) in enumerate(w["av_cols"]):
        x, cw = 20 + i * 206, 190
        s.rect(x, 10, cw, 30, fill=C[tone], stroke=C[tone], rx=7)
        s.text(x + cw / 2, 25, h, size=11.5, bold=True, color="white", valign="middle")
        s.text(x + cw / 2, 56, alone, size=10, color=tone, italic=True)
        for j, e in enumerate(ev):
            s.box(x, 64 + j * 44, cw, 38, e, tone="white", size=10, pad=12)
        s.arrow(x + cw / 2, 197, 320 + (i - 1) * 90, 233, color="muted", sw=1.4)
    s.box(130, 236, 380, 50, w["av_res"], tone="solid_green", size=11.5, bold=True)
    return s.render()


# ====================================================================== 8.2 platforms, D2C, subscriptions
W["en"].update(
    pf_desc="Description: left, a pipeline (suppliers, the firm that owns the stock, customers) above a platform that matches customers, "
            "sellers and providers and takes a commission, with the cross-side network effect; right, the contribution of one order as a "
            "waterfall, commission and fees minus provider pay, promotions and payments, and the break-even and density rules.",
    pf_pipe="Pipeline: value flows one way", pf_plat="Platform: it matches sides and takes a cut",
    pf_sup="Suppliers", pf_firm="The firm\nbuys or makes,\nowns the stock", pf_cus="Customers",
    pf_margin="earns a margin on what it sells",
    pf_hub="Platform\nmatching, payments,\ndata, rules", pf_sides=["Customers", "Sellers", "Providers"],
    pf_ne="cross-side network effect: each side attracts the other", pf_take="earns a commission (take rate) on each match",
    pf_ct="Contribution per order", pf_bars=["commis-\nsion", "fees", "provider\npay", "promo-\ntions", "pay-\nments", "contri-\nbution"],
    pf_r=["Break-even orders = fixed costs ÷ contribution", "Density: more orders per provider hour and per km² lowers the cost of each order"],
    p2_desc="Description: left, the same sale through a retailer and direct to the consumer: direct, the brand keeps the retailer's margin "
            "but pays fulfilment, payments and customer acquisition, and gains the data; right, the subscription chain: fee times gross margin "
            "gives the monthly margin, divided by monthly churn it gives LTV, tested against CAC.",
    p2_t1="Selling direct (D2C)", p2_ret="Through a retailer", p2_d2c="Direct to the consumer",
    p2_segs_r=[("retailer", 50, "grey"), ("product cost", 30, "white"), ("margin", 20, "green")],
    p2_segs_d=[("fulfil.", 15, "grey"), ("CAC", 20, "orange"), ("product cost", 30, "white"), ("margin", 35, "green")],
    p2_note_r="the retailer owns the customer and the data", p2_note_d="+ the customer data, if acquisition stays cheap",
    p2_leg="fulfil. = fulfilment and payments\nCAC = cost of winning the customer",
    p2_t2="Subscription", p2_fee=("Fee", "a month"), p2_gm=("Gross margin", "% of the fee"), p2_mm=("Margin", "a month"),
    p2_ch=("Churn", "% lost a month"), p2_ltv=("LTV", "margin ÷ churn"), p2_life="average life = 1 ÷ churn",
    p2_test="Test: LTV ÷ CAC above 3; payback = CAC ÷ monthly margin. Churn is the lever that moves LTV most.",
    # case: Glovo's network effects
    gl_desc="Description: Glovo's loops in one city: more partner restaurants and shops attract more customers and the reverse; more "
            "customers give more orders per courier hour, which makes delivery faster and cheaper and attracts more customers. Right: the "
            "chicken-and-egg problem, the city as the unit of the network, and the barrier to entry.",
    gl_t="One Glovo city: two loops that feed each other",
    gl_nodes=["More partners:\nrestaurants, shops", "More customers\nand orders", "More orders per\ncourier hour", "Faster, cheaper\ndelivery"],
    gl_cross="cross-side", gl_dens="density",
    gl_boxes=[("Chicken and egg", "a new city starts with no partners and no customers: the platform pays for the start with low commissions and delivery promotions"),
              ("Each city is its own network", "a restaurant in Madrid adds nothing for a customer in Lisbon: density is won city by city, against Uber Eats and Just Eat"),
              ("Winner takes most", "one or two apps per city keep most orders: the loop is a barrier to entry")],
    # case: one Glovo order
    go_desc="Description: one Glovo order with a 40 euro basket, illustrative, leaves 3.60 euros: 8.00 of commission and a 2.90 delivery "
            "fee, minus 5.00 of courier pay, 1.50 of promotions and 0.80 of card fees. A large city with 900,000 euros of fixed costs a month "
            "breaks even at 250,000 orders; at 2.60 euros an order it would need 346,000, at 4.60 euros 196,000 and at 5.60 euros 161,000.",
    go_t="One Glovo order, €40 basket", go_big="€3.60", go_bigl="contribution per order",
    go_lines=[("+€8.00", "commission, 20% × €40", "green"), ("+€2.90", "delivery fee", "green"), ("−€5.00", "courier pay", "red"),
              ("−€1.50", "promotions", "red"), ("−€0.80", "card fees, 2% × €40", "red")],
    go_bt=("Break-even of one large city", "€900k of fixed costs a month ÷ contribution per order"),
    go_bars=[("promotions +€1", "€2.60 an order", 346000, "red"), ("today", "€3.60 an order", 250000, "blue"),
             ("density or promotions −€1", "€4.60 an order", 196000, "green"), ("both levers, −€1 each", "€5.60 an order", 161000, "green")],
    go_unit="orders a month", go_day="Today: 250,000 orders a month, about 8,300 a day.",
    # case: a studio, license or go direct
    sd_desc="Description: a studio's catalogue, illustrative millions of euros a year: licensed to Netflix it earns a fee of 100 with no costs "
            "and no data; sold direct at 2.5 million subscribers it earns 240, minus 40 of delivery and payments, 40 of technology and 60 of "
            "marketing, leaving the same 100 plus the data.",
    sd_t="A studio's catalogue: license it to Netflix or sell it direct? (illustrative €m a year)",
    sd_lic="Licence\nto Netflix", sd_dir="Direct, 2.5m\nsubscribers",
    sd_segs=[("delivery,\npayments", 40, "grey"), ("technology", 40, "purple"), ("marketing\n(CAC)", 60, "orange"), ("margin", 100, "green")],
    sd_fee="licence fee", sd_data="+ viewer data",
    sd_r=[("Licence to Netflix", "**€100m** a year: no costs, **no viewer data**"), ("Direct, per subscriber", "8 × 12 = €96; − €16 delivery = **€80**"),
          ("Direct, fixed costs", "technology 40 + marketing 60 = **€100m**"), ("To beat the licence", "(100 + 100) ÷ 80 = **2.5m** subscribers"),
          ("So", "direct pays only at scale, but owns the data")],
    # case: Netflix LTV
    nl_desc="Description: one Netflix member, illustrative: 4.80 euros of monthly margin; LTV is 120 at 4 percent monthly churn, 240 at 2 "
            "percent and 320 at 1.5 percent, against a CAC of 60 and the healthy line of three times CAC, 180.",
    nl_t="LTV of one member at three churn rates (illustrative €)",
    nl_cac="CAC €60", nl_3="3 × CAC = €180",
    nl_bars=[("churn 4%", 0.04, "orange"), ("churn 2%", 0.02, "blue"), ("churn 1.5%", 0.015, "green")],
    nl_boxes=[("Monthly margin", "€12 × 40% = **€4.80**", "grey"), ("LTV = margin ÷ churn", "4.80 ÷ 0.02 = **€240**; 240 ÷ 60 = **4.0**", "blue"),
              ("For LTV ÷ CAC = 3", "churn ≤ 4.80 ÷ 180 = **2.7%** a month", "orange"),
              ("2022 and 2023", "an ad plan keeps price-sensitive members; paid sharing turns borrowers into payers", "green")],
)
W["es"].update(
    pf_desc="Descripción: a la izquierda, un modelo lineal (proveedores, la empresa dueña de las existencias, clientes) sobre una plataforma "
            "que une clientes, vendedores y proveedores de servicio y cobra una comisión, con el efecto de red cruzado; a la derecha, la "
            "contribución de un pedido en cascada, comisión y tarifas menos pago al proveedor, promociones y cobros, y las reglas del punto "
            "muerto y la densidad.",
    pf_pipe="Modelo lineal: el valor va en un sentido", pf_plat="Plataforma: une lados y cobra una parte",
    pf_sup="Proveedores", pf_firm="La empresa\ncompra o fabrica,\nes dueña del stock", pf_cus="Clientes",
    pf_margin="gana un margen sobre lo que vende",
    pf_hub="Plataforma\nemparejamiento,\ncobros, datos, reglas", pf_sides=["Clientes", "Vendedores", "Proveedores"],
    pf_ne="efecto de red cruzado: cada lado atrae al otro", pf_take="cobra una comisión por cada encuentro",
    pf_ct="Contribución por pedido", pf_bars=["comi-\nsión", "tarifas", "pago al\nprov.", "promo-\nciones", "cobros", "contri-\nbución"],
    pf_r=["Pedidos de equilibrio = costes fijos ÷ contribución", "Densidad: más pedidos por hora de proveedor y por km² abaratan cada pedido"],
    p2_desc="Descripción: a la izquierda, la misma venta a través de un minorista y directa al consumidor: en directo la marca se queda el "
            "margen del minorista, pero paga logística, cobros y captación, y gana los datos; a la derecha, la cadena de la suscripción: cuota "
            "por margen bruto da el margen mensual, dividido por el abandono mensual da el LTV, que se compara con el CAC.",
    p2_t1="Vender directo (D2C)", p2_ret="A través de un minorista", p2_d2c="Directo al consumidor",
    p2_segs_r=[("minorista", 50, "grey"), ("coste producto", 30, "white"), ("margen", 20, "green")],
    p2_segs_d=[("logíst.", 15, "grey"), ("CAC", 20, "orange"), ("coste producto", 30, "white"), ("margen", 35, "green")],
    p2_note_r="el minorista es dueño del cliente y de los datos", p2_note_d="+ los datos del cliente, si captar sigue siendo barato",
    p2_leg="logíst. = logística y cobros\nCAC = coste de captar al cliente",
    p2_t2="Suscripción", p2_fee=("Cuota", "al mes"), p2_gm=("Margen bruto", "% de la cuota"), p2_mm=("Margen", "al mes"),
    p2_ch=("Abandono", "% que se va al mes"), p2_ltv=("LTV", "margen ÷ abandono"), p2_life="vida media = 1 ÷ abandono",
    p2_test="Prueba: LTV ÷ CAC por encima de 3; recuperación = CAC ÷ margen mensual. El abandono es la palanca que más mueve el LTV.",
    gl_desc="Descripción: los bucles de Glovo en una ciudad: más restaurantes y tiendas asociados atraen a más clientes y al revés; más clientes "
            "dan más pedidos por hora de repartidor, lo que hace la entrega más rápida y barata y atrae a más clientes. A la derecha: el problema "
            "del huevo y la gallina, la ciudad como unidad de la red y la barrera de entrada.",
    gl_t="Una ciudad de Glovo: dos bucles que se alimentan",
    gl_nodes=["Más socios:\nrestaurantes, tiendas", "Más clientes\ny pedidos", "Más pedidos por\nhora de repartidor", "Entrega más\nrápida y barata"],
    gl_cross="cruzado", gl_dens="densidad",
    gl_boxes=[("El huevo y la gallina", "una ciudad nueva empieza sin socios ni clientes: la plataforma paga el arranque con comisiones bajas y promociones de envío"),
              ("Cada ciudad es su propia red", "un restaurante de Madrid no aporta nada a un cliente de Lisboa: la densidad se gana ciudad a ciudad, ante Uber Eats y Just Eat"),
              ("El ganador se lleva casi todo", "una o dos apps por ciudad se quedan la mayoría de los pedidos: el bucle es una barrera de entrada")],
    go_desc="Descripción: un pedido de Glovo con una cesta de 40 euros, ilustrativo, deja 3,60 euros: 8,00 de comisión y 2,90 de tarifa de "
            "envío, menos 5,00 de pago al repartidor, 1,50 de promociones y 0,80 de comisiones de tarjeta. Una gran ciudad con 900.000 euros de "
            "costes fijos al mes llega al punto muerto con 250.000 pedidos; con 2,60 euros por pedido necesitaría 346.000, con 4,60 euros "
            "196.000 y con 5,60 euros 161.000.",
    go_t="Un pedido de Glovo, cesta de 40 €", go_big="3,60 €", go_bigl="contribución por pedido",
    go_lines=[("+8,00 €", "comisión, 20% × 40 €", "green"), ("+2,90 €", "tarifa de envío", "green"), ("−5,00 €", "pago al repartidor", "red"),
              ("−1,50 €", "promociones", "red"), ("−0,80 €", "tarjeta, 2% × 40 €", "red")],
    go_bt=("Punto muerto de una gran ciudad", "900.000 € de costes fijos al mes ÷ contribución por pedido"),
    go_bars=[("promociones +1 €", "2,60 € por pedido", 346000, "red"), ("hoy", "3,60 € por pedido", 250000, "blue"),
             ("densidad o promociones −1 €", "4,60 € por pedido", 196000, "green"), ("las dos palancas, −1 € cada una", "5,60 € por pedido", 161000, "green")],
    go_unit="pedidos al mes", go_day="Hoy: 250.000 pedidos al mes, unos 8.300 al día.",
    sd_desc="Descripción: el catálogo de un estudio, en millones de euros al año, ilustrativo: licenciado a Netflix gana una cuota de 100 sin "
            "costes y sin datos; vendido directo con 2,5 millones de suscriptores ingresa 240, menos 40 de distribución y cobros, 40 de tecnología "
            "y 60 de marketing, y le quedan los mismos 100 más los datos.",
    sd_t="El catálogo de un estudio: ¿licenciarlo a Netflix o venderlo directo? (M€ al año, ilustrativo)",
    sd_lic="Licencia\na Netflix", sd_dir="Directo, 2,5 M\nsuscriptores",
    sd_segs=[("distribución,\ncobros", 40, "grey"), ("tecnología", 40, "purple"), ("marketing\n(CAC)", 60, "orange"), ("margen", 100, "green")],
    sd_fee="cuota de licencia", sd_data="+ datos del público",
    sd_r=[("Licencia a Netflix", "**100 M€** al año: sin costes, **sin datos**"), ("Directo, por suscriptor", "8 × 12 = 96 €; − 16 € distribución = **80 €**"),
          ("Directo, costes fijos", "tecnología 40 + marketing 60 = **100 M€**"), ("Para superar la licencia", "(100 + 100) ÷ 80 = **2,5 M** de suscriptores"),
          ("Por tanto", "el directo compensa solo a escala, con datos")],
    nl_desc="Descripción: un miembro de Netflix, ilustrativo: 4,80 euros de margen mensual; el LTV es 120 con un abandono mensual del 4 por "
            "ciento, 240 con el 2 por ciento y 320 con el 1,5 por ciento, frente a un CAC de 60 y la línea sana de tres veces el CAC, 180.",
    nl_t="LTV de un miembro con tres tasas de abandono (€, ilustrativo)",
    nl_cac="CAC 60 €", nl_3="3 × CAC = 180 €",
    nl_bars=[("abandono 4%", 0.04, "orange"), ("abandono 2%", 0.02, "blue"), ("abandono 1,5%", 0.015, "green")],
    nl_boxes=[("Margen mensual", "12 € × 40% = **4,80 €**", "grey"), ("LTV = margen ÷ abandono", "4,80 ÷ 0,02 = **240 €**; 240 ÷ 60 = **4,0**", "blue"),
              ("Para LTV ÷ CAC = 3", "abandono ≤ 4,80 ÷ 180 = **2,7%** al mes", "orange"),
              ("2022 y 2023", "el plan con anuncios retiene a quien mira el precio; cobrar por compartir hace pagar a quien usaba otra cuenta", "green")],
)


def fig_plat_frame(L):
    """The framework: pipeline against platform, the network effect, and the contribution of one order (schematic)."""
    w = W[L]
    s = Svg(640, 320, w["pf_desc"])
    # pipeline
    s.pill(14, 8, w["pf_pipe"], tone="grey", size=10.5)
    for x, bw, t, tone in [(14, 92, w["pf_sup"], "grey"), (132, 116, w["pf_firm"], "blue"), (274, 92, w["pf_cus"], "grey")]:
        s.box(x, 36, bw, 48, t, tone=tone, size=10)
    s.arrow(107, 60, 131, 60, color="muted", sw=1.4)
    s.arrow(249, 60, 273, 60, color="muted", sw=1.4)
    s.text(190, 100, w["pf_margin"], size=10, color="muted", italic=True)
    # platform
    s.pill(14, 116, w["pf_plat"], tone="blue", size=10.5)
    s.path("M60,197 C60,152 320,152 320,197", color="green", dash="5 3", head="both", sw=1.5)
    s.text(190, 154, w["pf_ne"], size=9.5, color="green", bold=True)
    s.box(14, 198, 92, 40, w["pf_sides"][0], tone="blue", size=10.5, bold=True)
    s.box(274, 198, 92, 40, w["pf_sides"][1], tone="orange", size=10.5, bold=True)
    s.box(132, 186, 116, 64, w["pf_hub"], tone="solid_blue", size=10)
    s.box(146, 270, 88, 32, w["pf_sides"][2], tone="grey", size=10.5, bold=True)
    s.arrow(107, 218, 131, 218, color="muted", sw=1.4, head="both")
    s.arrow(249, 218, 273, 218, color="muted", sw=1.4, head="both")
    s.arrow(190, 251, 190, 269, color="muted", sw=1.4, head="both")
    s.text(190, 316, w["pf_take"], size=10, color="blue", italic=True)
    s.line(384, 10, 384, 310, color="light")
    # contribution waterfall, schematic
    s.text(510, 22, w["pf_ct"], size=11.5, bold=True)
    base, k = 196, 13
    bars = [(0, 8.0, "green"), (8.0, 10.9, "green"), (5.9, 10.9, "red"), (4.4, 5.9, "red"), (3.6, 4.4, "red"), (0, 3.6, "blue")]
    level = None
    for i, (lo, hi, tone) in enumerate(bars):
        x = 400 + i * 38
        s.rect(x, base - hi * k, 26, (hi - lo) * k, fill=HEX[tone], stroke=HEX[tone], rx=2, opacity=0.85)
        s.text(x + 13, base - hi * k - 5, "+" if tone == "green" else ("−" if tone == "red" else "="), size=11, bold=True,
               color="green" if tone == "green" else ("red" if tone == "red" else "blue"))
        s.text(x + 13, base + 13, w["pf_bars"][i], size=9, color="muted")
        if level is not None:
            s.line(x - 12, base - level * k, x, base - level * k, color="muted", dash="2 2")
        level = hi if tone == "green" else lo
    s.line(394, base, 630, base, color="muted")
    for j, t in enumerate(w["pf_r"]):
        s.box(398, 238 + j * 38, 232, 34, t, tone="grey" if j == 0 else "green", size=9.5, align="start", pad=14)
    return s.render()


def fig_plat_frame2(L):
    """The framework, second figure: the D2C trade and the subscription chain (schematic, proportions only)."""
    w = W[L]
    s = Svg(640, 270, w["p2_desc"])
    s.text(150, 18, w["p2_t1"], size=11.5, bold=True)
    sc = 2.7
    for i, (lab, segs, note) in enumerate([(w["p2_ret"], w["p2_segs_r"], w["p2_note_r"]), (w["p2_d2c"], w["p2_segs_d"], w["p2_note_d"])]):
        y = 50 + i * 86
        s.text(16, y - 7, lab, size=11, anchor="start", bold=True)
        x = 16
        for t, v, tone in segs:
            f, st = _soft(tone)
            green = tone == "green"
            s.rect(x, y, v * sc, 30, fill=C["green"] if green else f, stroke=st, rx=3, opacity=0.9 if green else None)
            s.text(x + v * sc / 2, y + 19, t, size=9.5, color="white" if green else "fg", bold=green)
            x += v * sc
        s.text(16, y + 47, note, size=10, anchor="start", color="green" if i else "muted", bold=bool(i))
    s.text(16, 220, w["p2_leg"], size=9.5, anchor="start", color="muted")
    s.line(304, 10, 304, 260, color="light")
    x0 = 318
    s.text(474, 18, w["p2_t2"], size=11.5, bold=True)
    s.box(x0, 32, 92, 44, w["p2_fee"][1], title=w["p2_fee"][0], tone="blue", size=10, title_size=10.5)
    s.text(x0 + 101, 59, "×", size=13, bold=True, color="blue")
    s.box(x0 + 110, 32, 92, 44, w["p2_gm"][1], title=w["p2_gm"][0], tone="blue", size=10, title_size=10.5)
    s.text(x0 + 211, 59, "=", size=13, bold=True, color="blue")
    s.box(x0 + 220, 32, 92, 44, w["p2_mm"][1], title=w["p2_mm"][0], tone="blue", size=10, title_size=10.5)
    s.arrow(x0 + 266, 77, x0 + 266, 99, color="blue", sw=1.4)
    s.box(x0 + 110, 100, 92, 44, w["p2_ch"][1], title=w["p2_ch"][0], tone="orange", size=10, title_size=10.5)
    s.text(x0 + 211, 127, "→", size=13, bold=True, color="green")
    s.box(x0 + 220, 100, 92, 44, w["p2_ltv"][1], title=w["p2_ltv"][0], tone="solid_green", size=10, title_size=11)
    s.text(x0 + 156, 162, w["p2_life"], size=10, color="muted")
    s.box(x0, 176, 312, 64, w["p2_test"], tone="grey", size=10, align="start")
    return s.render()


def ex_glovo_loop(L):
    """Case: Glovo's two loops in one city, cross-side and density."""
    w = W[L]
    s = Svg(640, 300, w["gl_desc"])
    s.text(196, 18, w["gl_t"], size=11.5, bold=True)
    P = [(20, 118), (150, 40), (264, 118), (150, 196)]
    bw, bh = 128, 48
    tones = ["orange", "blue", "green", "green"]
    for (x, y), t, tone in zip(P, w["gl_nodes"], tones):
        s.box(x, y, bw, bh, t, tone=tone, size=10)
    # cross-side loop: partners <-> customers
    s.arrow(84, 117, 149, 66, color="orange", sw=1.6, head="both")
    s.text(92, 90, w["gl_cross"], size=10, color="orange", bold=True, anchor="end")
    # density loop: customers -> orders per hour -> faster delivery -> customers
    s.arrow(278, 80, 318, 117, color="green", sw=1.6)
    s.arrow(318, 167, 280, 214, color="green", sw=1.6)
    s.arrow(214, 195, 214, 89, color="green", sw=1.6)
    s.text(204, 146, w["gl_dens"], size=10, color="green", bold=True, anchor="end")
    rx, rw = 406, 224
    for i, (t, d) in enumerate(w["gl_boxes"]):
        s.box(rx, 26 + i * 90, rw, 82, d, title=t, tone=["orange", "blue", "green"][i], size=9.5, title_size=10.5, align="start", pad=14)
    return s.render()


def ex_glovo_order(L):
    """Case: the contribution of one illustrative Glovo order as one number with its drivers, and how break-even moves with it
    (worked example 3's numbers)."""
    w = W[L]
    s = Svg(640, 270, w["go_desc"])
    s.text(16, 20, w["go_t"], size=11.5, bold=True, anchor="start")
    s.text(16, 66, w["go_big"], size=38, bold=True, color="blue", anchor="start")
    s.text(16, 86, w["go_bigl"], size=10.5, color="muted", anchor="start")
    for i, (v, t, tone) in enumerate(w["go_lines"]):
        y = 118 + i * 25
        if i:
            s.line(16, y - 16, 220, y - 16, color="light", sw=1)
        s.text(78, y, v, size=11, bold=True, color=tone, anchor="end")
        s.text(88, y, t, size=10, anchor="start")
    s.line(16, 228, 220, 228, color="muted", sw=1.2)
    s.text(78, 245, w["go_big"], size=11, bold=True, color="blue", anchor="end")
    s.text(88, 245, w["go_bigl"], size=10, color="blue", anchor="start", bold=True)
    s.line(240, 12, 240, 258, color="light")
    s.text(258, 20, w["go_bt"][0], size=11.5, bold=True, anchor="start")
    s.text(258, 36, w["go_bt"][1], size=10, color="muted", anchor="start")
    X, MAXW, vmax = 438, 120, 346000
    for i, (lab, sub, v, tone) in enumerate(w["go_bars"]):
        y = 56 + i * 46
        s.text(258, y + 12, lab, size=10.5, bold=True, anchor="start", color="fg" if tone != "blue" else "blue")
        s.text(258, y + 27, sub, size=10, color="muted", anchor="start")
        bw = MAXW * v / vmax
        s.rect(X, y + 4, bw, 26, fill=C[tone], stroke=C[tone], rx=3, opacity=0.9 if tone == "blue" else 0.75)
        s.text(X + bw + 6, y + 21, nf(L, v), size=11, bold=True, anchor="start")
    s.text(X, 248, w["go_unit"], size=9.5, color="muted", anchor="start", italic=True)
    s.text(258, 262, w["go_day"], size=10, color="blue", anchor="start", bold=True)
    s.line(X, 56, X, 238, color="muted", sw=1)
    return s.render()


def ex_studio_d2c(L):
    """Case: a studio's catalogue licensed to Netflix against sold direct (the D2C trade, illustrative €m a year)."""
    w = W[L]
    s = Svg(640, 300, w["sd_desc"])
    s.text(320, 18, w["sd_t"], size=11.5, bold=True)
    base, k = 262, 0.88
    # licence bar
    x1, x2, bw = 36, 160, 64
    s.rect(x1, base - 100 * k, bw, 100 * k, fill=C["green"], stroke=C["green"], rx=2, opacity=0.9)
    s.text(x1 + bw / 2, base - 50 * k, "100", size=11, bold=True, color="white", valign="middle")
    s.text(x1 + bw / 2, base - 100 * k - 6, w["sd_fee"], size=9.5, color="muted")
    s.text(x1 + bw / 2, base + 14, w["sd_lic"], size=10, bold=True)
    # direct bar
    y = base
    for t, v, tone in w["sd_segs"]:
        h = v * k
        f, st = _soft(tone)
        green = tone == "green"
        s.rect(x2, y - h, bw, h, fill=C["green"] if green else f, stroke=st, rx=0, opacity=0.9 if green else None)
        s.text(x2 + bw / 2, y - h / 2, str(v), size=11 if green else 10, bold=True, color="white" if green else "fg", valign="middle")
        s.text(x2 + bw + 6, y - h / 2, t, size=9.5, color={"grey": "muted"}.get(tone, st) if not green else "green", anchor="start", valign="middle")
        y -= h
    s.text(x2 + bw / 2, y - 6, "240", size=10.5, bold=True)
    s.text(x2 + bw / 2, base + 14, w["sd_dir"], size=10, bold=True)
    s.text(x2 + bw + 6, base - 190 * k + 14, w["sd_data"], size=9.5, color="green", bold=True, anchor="start")
    s.line(24, base, 330, base, color="muted")
    rows(s, 352, 30, 278, w["sd_r"], rh=46, tone="blue")
    return s.render()


def ex_netflix_ltv(L):
    """Case: what one Netflix member is worth at three churn rates, against CAC (illustrative)."""
    w = W[L]
    s = Svg(640, 290, w["nl_desc"])
    s.text(206, 18, w["nl_t"], size=11.5, bold=True)
    base, k, m = 250, 0.62, 4.80
    for v, lab, tone in [(60, w["nl_cac"], "red"), (180, w["nl_3"], "green")]:
        s.line(104, base - v * k, 398, base - v * k, color=tone, dash="5 3", sw=1.4)
        s.text(98, base - v * k + 4, lab, size=10, color=tone, bold=True, anchor="end")
    for i, (lab, ch, tone) in enumerate(w["nl_bars"]):
        v = m / ch
        x = 124 + i * 96
        s.rect(x, base - v * k, 60, v * k, fill=HEX[tone], stroke=HEX[tone], rx=2, opacity=0.85)
        s.text(x + 30, base - v * k + 16, money(L, v, 0), size=11, bold=True, color="white")
        s.text(x + 30, base - v * k + 30, num(L, v / 60, 1) + " × CAC", size=9.5, color="white")
        s.text(x + 30, base + 15, lab, size=10, color="fg", bold=True)
    s.line(104, base, 398, base, color="muted")
    rx, rw = 424, 206
    y = 30
    for t, d, tone in w["nl_boxes"]:
        h = 76 if tone == "green" else 52
        s.box(rx, y, rw, h, d, title=t, tone=tone, size=10, title_size=10.5, align="start" if tone == "green" else "middle", pad=12)
        y += h + 6
    return s.render()



# ====================================================================== 8.3 ESG, the SDGs and materiality
W["en"].update(
    ef_desc="Description: left, a materiality matrix: importance to stakeholders against impact on the business, a threshold on each axis "
            "and four zones, material, manage and report, business risk and monitor; right, the three ESG pillars with their typical "
            "topics, the 17 SDGs, and the chain from a material topic to a target, an indicator and an owner.",
    ef_x="Impact on the business (revenue, cost, risk) →", ef_y="Importance to stakeholders →", ef_thr="threshold",
    ef_z=[("Stakeholder concern", "manage and report"), ("Material", "target, KPI, owner, budget"),
          ("Monitor", "watch for changes"), ("Business risk", "manage as a cost or a risk")],
    ef_pil_t="Three ESG pillars",
    ef_pil=[("E: environmental", "climate, pollution and waste, water, scarce resources", "green"),
            ("S: social", "human rights, working conditions, safety, equality, data", "orange"),
            ("G: governance", "board independence, executive pay, ethics", "purple")],
    ef_sdg="17 SDGs (UN, 2030): pick the few the business moves",
    ef_chain=["Material\ntopic", "Target\nand date", "KPI", "Owner,\nbudget"],
    # case: Ikea's matrix
    im_desc="Description: Ikea's nine sustainability topics, illustrative scores from 1 to 5, each as a row with its importance to "
            "stakeholders and its impact on the business. With a 3.5 threshold on both, climate footprint, wood and forests, product safety and "
            "circular products are material; working conditions at suppliers and customer travel are managed and reported; store energy cost "
            "is a business risk; anti-corruption and board diversity are monitored.",
    im_leg=[("blue", "importance to stakeholders"), ("orange", "impact on the business")], im_thr="threshold 3.5",
    im_rows=[("E", "Climate footprint", 4.8, 4.5, 0), ("E", "Wood and forests", 4.35, 4.8, 0), ("S", "Product safety", 4.1, 3.8, 0),
             ("E", "Circular products", 3.65, 4.3, 0), ("S", "Suppliers' workers", 4.5, 2.5, 1), ("E", "Customer travel", 3.75, 1.6, 1),
             ("E", "Store energy cost", 2.4, 4.1, 2), ("G", "Anti-corruption", 2.9, 3.0, 3), ("G", "Board diversity", 1.9, 1.9, 3)],
    im_zones=[("Material", "both at 3.5 or more: a target, a KPI, an owner", "green"), ("Manage and report", "stakeholders only", "orange"),
              ("Business risk", "", "blue"), ("Monitor", "both below 3.5", "grey")],
    # case: Ikea's targets
    it_desc="Description: Ikea's material topics turned into goals: climate positive by 2030, all wood from more sustainable sources, only "
            "renewable or recycled materials by 2030, each with an indicator and the SDG it moves; product safety has no headline goal yet.",
    it_head=["Material topic", "Public goal", "Indicator (KPI)", "SDG"],
    it_rows=[("Climate footprint", "climate positive by 2030", "t CO2e of the value chain, by scope", "13", "green"),
             ("Wood and forests", "all wood from more sustainable sources: FSC-certified or recycled", "% of wood certified or recycled", "15", "green"),
             ("Circular products", "only renewable or recycled materials by 2030", "% renewable or recycled material; items resold", "12", "green"),
             ("Product safety", "no headline goal: the test asks for one, with an owner and a date", "e.g. incidents per million products sold", "3", "red")],
    it_foot="Three SDGs, 12, 13 and 15, are the few that Ikea's business really moves; every row still needs an owner and a budget.",
    # case: value
    iv_desc="Description: how Ikea's sustainability creates value: revenue from products that cut energy bills, lower cost from flat packs "
            "and its own wind and solar farms, a secure wood supply from forests its owner holds, and a cheaper cost of capital from a green "
            "bond, illustrative.",
    iv_root="Value from Ikea's sustainability",
    iv_br=[("Revenue", "price and volume", "products that cut customers' energy bills: an LED-only lighting range since 2015, home solar in some markets"),
           ("Cost", "per unit sold", "flat packs fit more products in each truck; wind and solar farms owned by its parent, Ingka"),
           ("Risk", "a secure supply", "wood is its main raw material: Ingka owns forests in Europe and the US"),
           ("Cost of capital", "cheaper money", "if a green bond saves 0.2 points on €500m: 0.002 × 500m = **€1m a year** (illustrative)")],
    iv_foot="Each branch ends in the profit tree: price, volume, cost or the cost of capital.",
)
W["es"].update(
    ef_desc="Descripción: a la izquierda, una matriz de materialidad: importancia para los grupos de interés frente a impacto en el negocio, un "
            "umbral en cada eje y cuatro zonas, material, gestionar e informar, riesgo de negocio y vigilar; a la derecha, los tres pilares ASG "
            "con sus temas típicos, los 17 ODS y la cadena que va de un tema material a un objetivo, un indicador y un responsable.",
    ef_x="Impacto en el negocio (ingresos, costes, riesgo) →", ef_y="Importancia para los grupos de interés →", ef_thr="umbral",
    ef_z=[("Preocupación de los grupos", "gestionar e informar"), ("Material", "objetivo, KPI, responsable, presupuesto"),
          ("Vigilar", "atentos a los cambios"), ("Riesgo de negocio", "gestionar como coste o riesgo")],
    ef_pil_t="Tres pilares ASG",
    ef_pil=[("A: ambiental", "clima, contaminación y residuos, agua, recursos escasos", "green"),
            ("S: social", "derechos humanos, condiciones laborales, seguridad, igualdad, datos", "orange"),
            ("G: gobernanza", "independencia del consejo, retribución, cuentas, ética", "purple")],
    ef_sdg="17 ODS: elegir los pocos que mueve el negocio",
    ef_chain=["Tema\nmaterial", "Objetivo\ny fecha", "KPI", "Respon-\nsable"],
    im_desc="Descripción: los nueve temas de sostenibilidad de Ikea, puntuaciones ilustrativas de 1 a 5, cada uno en una fila con su "
            "importancia para los grupos de interés y su impacto en el negocio. Con un umbral de 3,5 en los dos, huella climática, madera y "
            "bosques, seguridad del producto y productos circulares son materiales; las condiciones laborales en proveedores y los "
            "desplazamientos de clientes se gestionan e informan; el coste energético de las tiendas es un riesgo de negocio; la "
            "anticorrupción y la diversidad del consejo se vigilan.",
    im_leg=[("blue", "importancia para los grupos de interés"), ("orange", "impacto en el negocio")], im_thr="umbral 3,5",
    im_rows=[("A", "Huella climática", 4.8, 4.5, 0), ("A", "Madera y bosques", 4.35, 4.8, 0), ("S", "Seguridad del producto", 4.1, 3.8, 0),
             ("A", "Productos circulares", 3.65, 4.3, 0), ("S", "Trabajo en proveedores", 4.5, 2.5, 1), ("A", "Viajes de clientes", 3.75, 1.6, 1),
             ("A", "Energía de tiendas", 2.4, 4.1, 2), ("G", "Anticorrupción", 2.9, 3.0, 3), ("G", "Diversidad del consejo", 1.9, 1.9, 3)],
    im_zones=[("Material", "los dos en 3,5 o más: objetivo, KPI y responsable", "green"), ("Gestionar e informar", "solo los grupos de interés", "orange"),
              ("Riesgo de negocio", "", "blue"), ("Vigilar", "los dos por debajo de 3,5", "grey")],
    it_desc="Descripción: los temas materiales de Ikea convertidos en metas: clima positivo en 2030, toda la madera de fuentes más sostenibles, "
            "solo materiales renovables o reciclados en 2030, cada uno con un indicador y el ODS que mueve; la seguridad del producto aún no "
            "tiene una meta principal.",
    it_head=["Tema material", "Meta pública", "Indicador (KPI)", "ODS"],
    it_rows=[("Huella climática", "clima positivo en 2030", "t CO2e de la cadena de valor, por alcance", "13", "green"),
             ("Madera y bosques", "toda la madera de fuentes más sostenibles: certificada FSC o reciclada", "% de madera certificada o reciclada", "15", "green"),
             ("Productos circulares", "solo materiales renovables o reciclados en 2030", "% de material renovable o reciclado; artículos revendidos", "12", "green"),
             ("Seguridad del producto", "sin meta principal: la prueba pide una, con responsable y fecha", "p. ej., incidentes por millón de productos vendidos", "3", "red")],
    it_foot="Tres ODS, el 12, el 13 y el 15, son los pocos que mueve el negocio de Ikea; cada fila necesita aún un responsable y un presupuesto.",
    iv_desc="Descripción: cómo crea valor la sostenibilidad de Ikea: ingresos por productos que bajan la factura energética, menos coste por el "
            "embalaje plano y sus propios parques eólicos y solares, un suministro de madera seguro gracias a los bosques de su propietaria y "
            "un coste del capital menor con un bono verde, ilustrativo.",
    iv_root="Valor de la sostenibilidad de Ikea",
    iv_br=[("Ingresos", "precio y volumen", "productos que bajan la factura de energía del cliente: iluminación solo LED desde 2015, placas solares en algunos mercados"),
           ("Coste", "por unidad vendida", "el embalaje plano mete más productos por camión; parques eólicos y solares de su matriz, Ingka"),
           ("Riesgo", "suministro seguro", "la madera es su principal materia prima: Ingka es dueña de bosques en Europa y EE. UU."),
           ("Coste del capital", "dinero más barato", "si un bono verde ahorra 0,2 puntos sobre 500 M€: 0,002 × 500 M€ = **1 M€ al año** (ilustrativo)")],
    iv_foot="Cada rama acaba en el árbol del beneficio: precio, volumen, coste o coste del capital.",
)


def fig_esg_frame(L):
    """The framework: the materiality matrix with its four zones, the three ESG pillars, the SDGs and the topic-to-target chain."""
    w = W[L]
    s = Svg(640, 330, w["ef_desc"])
    X0, Y0, WW, H = 58, 22, 300, 250
    tx = X0 + 0.625 * WW
    ty = Y0 + 0.375 * H
    s.rect(X0, Y0, WW, H, fill="white", stroke="line", rx=4)
    s.rect(tx, Y0, X0 + WW - tx, ty - Y0, fill="green_s", stroke="green", rx=0, sw=1)
    s.line(tx, Y0, tx, Y0 + H, color="muted", dash="4 3")
    s.line(X0, ty, X0 + WW, ty, color="muted", dash="4 3")
    s.text(tx + 3, Y0 + H - 6, w["ef_thr"], size=9, color="muted", anchor="start", italic=True)
    zones = [((X0 + tx) / 2, (Y0 + ty) / 2, "orange"), ((tx + X0 + WW) / 2, (Y0 + ty) / 2, "green"),
             ((X0 + tx) / 2, (ty + Y0 + H) / 2, "grey"), ((tx + X0 + WW) / 2, (ty + Y0 + H) / 2, "blue")]
    for (cx, cy, tone), (t, d) in zip(zones, w["ef_z"]):
        zw = 170 if cx < tx else 104
        s.box(cx - zw / 2, cy - 26, zw, 52, d, title=t, tone="none", size=9.5, title_size=10.5,
              color="muted")
        s.text(cx, cy - 12, "", size=1)
    s.text(X0 + WW / 2, Y0 + H + 18, w["ef_x"], size=10.5, bold=True)
    s.vtext(22, Y0 + H / 2, w["ef_y"], size=10.5)
    s.arrow(X0, Y0 + H + 4, X0 + WW, Y0 + H + 4, color="muted", sw=1)
    s.arrow(X0 - 4, Y0 + H, X0 - 4, Y0, color="muted", sw=1)
    # right: pillars, SDGs, chain
    rx, rw = 380, 250
    s.text(rx + rw / 2, 18, w["ef_pil_t"], size=11.5, bold=True)
    for i, (t, d, tone) in enumerate(w["ef_pil"]):
        s.box(rx, 28 + i * 56, rw, 50, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=10)
    s.text(rx, 212, w["ef_sdg"], size=9.5, color="fg", anchor="start")
    for k in range(17):
        x = rx + k * 14.6
        hl = k in (6, 11, 12)
        s.rect(x, 220, 12, 12, fill=C["green"] if hl else C["grey"], stroke=C["green"] if hl else C["line"], rx=2)
    n = len(w["ef_chain"])
    cw = 48
    g = (rw - n * cw) / (n - 1)
    for i, t in enumerate(w["ef_chain"]):
        x = rx + i * (cw + g)
        s.box(x, 248, cw, 40, t, tone="green" if i else "solid_green", size=9.5, pad=3)
        if i:
            s.arrow(x - g + 2, 268, x - 2, 268, color="green", sw=1.4)
    return s.render()


def ex_ikea_matrix(L):
    """Case: Ikea's topics ranked by their two materiality scores and grouped by the zone of the matrix they fall in (illustrative)."""
    w = W[L]
    s = Svg(640, 306, w["im_desc"])
    X0, U = 196, 62          # scale: value 1 at X0, U px per point

    def px(v):
        return X0 + (v - 1) * U

    def diamond(x, y, d, sw=1.2):
        s.polygon([(x, y - d), (x + d, y), (x, y + d), (x - d, y)], fill=C["orange"], stroke="#ffffff", sw=sw)
    s.circle(22, 14, 5.5, fill=C["blue"], stroke="#ffffff")
    s.text(32, 17.5, w["im_leg"][0][1], size=10, color="muted", anchor="start")
    x2 = 32 + text_width(w["im_leg"][0][1], 10) * 1.1 + 28
    diamond(x2, 14, 6)
    s.text(x2 + 10, 17.5, w["im_leg"][1][1], size=10, color="muted", anchor="start")
    for v in (1, 2, 3, 4, 5):
        s.text(px(v), 38, str(v), size=9.5, color="muted")
    rh, gap, y = 24, 7, 46
    ys, zone_y = [], {}
    for i, (pil, lab, st, bz, z) in enumerate(w["im_rows"]):
        if i and z != w["im_rows"][i - 1][4]:
            y += gap
        ys.append(y)
        zone_y.setdefault(z, [y, y])[1] = y + rh
        y += rh
    y_end = y
    s.rect(10, zone_y[0][0] - 2, px(5) + 4, zone_y[0][1] - zone_y[0][0] + 4, fill="green_s", stroke="green_s", rx=5)
    for v in (1, 2, 3, 4, 5):
        s.line(px(v), 44, px(v), y_end, color="light", sw=1)
    s.line(px(3.5), 42, px(3.5), y_end + 2, color="muted", dash="4 3", sw=1.2)
    s.text(px(3.5), y_end + 14, w["im_thr"], size=9.5, color="muted", italic=True)
    ptone = {"E": "green", "A": "green", "S": "orange", "G": "purple"}
    for yy, (pil, lab, st, bz, z) in zip(ys, w["im_rows"]):
        c = yy + rh / 2
        s.circle(22, c, 8, fill=C[ptone[pil]], stroke=C[ptone[pil]])
        s.text(22, c + 3.5, pil, size=9, bold=True, color="#ffffff")
        s.text(36, c + 3.5, lab, size=10.5, anchor="start", bold=z == 0)
        s.line(px(st), c, px(bz), c, color="muted", sw=2)
        s.circle(px(st), c, 6.5 if abs(st - bz) < 0.15 else 5.5, fill=C["blue"], stroke="#ffffff", sw=1.2)
        diamond(px(bz), c, 5 if abs(st - bz) < 0.15 else 6)
    for z, (t, d, tone) in enumerate(w["im_zones"]):
        y0, y1 = zone_y[z]
        s.box(470, y0 + 1, 160, y1 - y0 - 2, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=9)
    return s.render()


def ex_ikea_targets(L):
    """Case: Ikea's material topics turned into public goals with an indicator and an SDG."""
    w = W[L]
    s = Svg(640, 300, w["it_desc"])
    xs, ws = [16, 148, 364, 566], [112, 196, 204, 58]
    for x, wd, h in zip(xs, ws, w["it_head"]):
        s.text(x + 4, 20, h, size=10.5, bold=True, color="muted", anchor="start")
    for i, (t, goal, kpi, sdg, tone) in enumerate(w["it_rows"]):
        y = 30 + i * 58
        s.box(xs[0], y, ws[0], 50, t, tone="solid_green" if tone == "green" else "red", size=10.5, bold=True)
        s.box(xs[1], y, ws[1], 50, goal, tone="green" if tone == "green" else "red", size=10, align="start")
        s.box(xs[2], y, ws[2], 50, kpi, tone="white", size=9.5, align="start", pad=9)
        s.circle(xs[3] + 26, y + 25, 17, tone="solid_green" if tone == "green" else "grey", text=sdg, size=12, bold=True)
        s.arrow(xs[0] + ws[0] + 2, y + 25, xs[1] - 2, y + 25, color="muted", sw=1.2)
        s.arrow(xs[1] + ws[1] + 2, y + 25, xs[2] - 2, y + 25, color="muted", sw=1.2)
    s.box(16, 260, 608, 38, w["it_foot"], tone="grey", size=10)
    return s.render()


def ex_ikea_value(L):
    """Case: the value levers of Ikea's sustainability as a tree."""
    w = W[L]
    s = Svg(640, 290, w["iv_desc"])
    s.box(10, 104, 124, 64, w["iv_root"], tone="solid_green", size=11, bold=True)
    ys = [14 + i * 62 for i in range(4)]
    s.line(135, 136, 150, 136, color="muted")
    s.line(150, ys[0] + 25, 150, ys[-1] + 25, color="muted")
    for y, (t, d, d2) in zip(ys, w["iv_br"]):
        s.line(150, y + 25, 165, y + 25, color="muted")
        s.box(166, y, 128, 50, d, title=t, tone="green", size=10, title_size=11)
        s.arrow(295, y + 25, 315, y + 25, color="muted", sw=1.3)
        s.box(316, y, 314, 50, d2, tone="white", size=9.5, align="start", pad=13)
    s.text(10, 278, w["iv_foot"], size=10, color="muted", anchor="start", italic=True)
    return s.render()


# ====================================================================== 8.4 circular economy and carbon
W["en"].update(
    cf_desc="Description: the linear chain from raw materials to disposal with the circular loops of the R-ladder: design (refuse, rethink, "
            "reduce) feeds manufacturing, reuse and repair loop around use, refurbish, remanufacture and repurpose return to manufacturing, "
            "recycling returns material to the start, and energy recovery ends the chain; the tighter the loop, the more value is kept.",
    cf_chain=["Raw materials", "Manufacture", "Product in use", "Disposal"], cf_lin="linear economy: take, make, use, dispose",
    cf_l1="R3, R4 reuse, repair", cf_l2a="R5 to R7 refurbish,", cf_l2b="remanufacture, repurpose",
    cf_l3="R8 recycle: material back into production, least value kept", cf_l4a="R9 recover", cf_l4b="energy",
    cf_des=("Design", "R0 to R2: refuse, rethink, reduce material"), cf_tight="tighter loop = more value kept",
    cf_meas=("Measure", "MIPS = material over the life ÷ units of service; LCA adds the impacts of every stage"),
    cb_desc="Description: top, the value chain with the three scopes: upstream suppliers, materials and transport are scope 3, the "
            "company's own fuel is scope 1 and the electricity it buys scope 2, the use and end of life of its products scope 3 again. "
            "Bottom, a schematic path: baseline by scope, cuts in scopes 1 and 2 and in scope 3, a residual, offsets or removals and net.",
    cb_chain=[("Upstream", "suppliers, materials, transport", "Scope 3", "grey"), ("Own operations", "fuel it burns, electricity it buys",
               "Scopes 1 and 2", "blue"), ("Downstream", "use of the products, end of life", "Scope 3", "grey")],
    cb_cols=["Baseline", "Cut\nscopes 1, 2", "Cut\nscope 3", "Residual", "Offsets or\nremovals", "Net"],
    cb_seg=["S1", "S2", "S3"],
    cb_neu=("Carbon neutral", "offsets may cover whatever is left, even a large residual"),
    cb_nz=("Net zero", "about 90% cut first; removals only for the small residual"),
    cb_rule="Measure by scope, cut first, offset last", cb_nzl="net zero: about 10 left",
    # case: Ikea on the ladder
    il_desc="Description: the R-ladder from R0 refuse to R9 recover, grouped into design, longer life and materials and energy, with Ikea's "
            "moves: flat packs reduce, buy-back is reuse, spare parts are repair, recycled materials are recycling.",
    il_t="Ikea on the R-ladder", il_rungs=["R0 Refuse", "R1 Rethink", "R2 Reduce", "R3 Reuse", "R4 Repair", "R5 Refurbish",
                                            "R6 Remanufacture", "R7 Repurpose", "R8 Recycle", "R9 Recover"],
    il_groups=["design: use less", "longer life of the product", "materials and energy"], il_axis="more of the product's value kept",
    il_moves=[(2, "Flat packs: less volume to ship"), (3, "Buy-back: used furniture resold"), (4, "Spare parts: furniture kept in use"),
              (8, "Recycled PET bottles in kitchen fronts")],
    il_goal=("Ikea's goals for 2030", "only renewable or recycled materials, and climate positive"),
    # case: MIPS
    ip_desc="Description: one bookcase, illustrative: 30 kilograms of material over a 10-year life is 3 kilograms a year; bought back and "
            "resold with 1 kilogram of new parts it serves 20 years, 31 divided by 20 is 1.55 kilograms a year, 48 percent less.",
    ip_t="One bookcase, one life or two (MIPS, illustrative)",
    ip_bars=[("One life", "30 kg ÷ 10 years", 3.0, "grey"), ("Bought back,\nresold", "31 kg ÷ 20 years", 1.55, "green")],
    ip_unit="kg of material a year of use",
    ip_r=[("MIPS, one life", "30 kg ÷ 10 years = **3.0 kg** a year"), ("Bought back and resold", "+1 kg of new parts, 10 more years"),
          ("MIPS, two lives", "31 ÷ 20 = **1.55 kg** a year: **−48%**"), ("For Ikea", "a second sale from the same material"),
          ("So", "reuse keeps the product, not just its kilos")],
    # case: Ikea carbon
    ic_desc="Description: Ikea's climate footprint as 100 squares, illustrative split: 5 are scopes 1 and 2, 65 scope 3 upstream and 30 "
            "scope 3 downstream. The pale squares are the 40 its main levers cut, 4 in its own stores and trucks and 36 in scope 3, which "
            "leaves 60, far above the roughly 10 that net zero allows.",
    ic_t="Ikea's footprint as 100 squares (illustrative split)",
    ic_seg=[("5", "scopes 1 and 2", "#6b3fb3", 4), ("65", "scope 3 upstream", "#576274", 24), ("30", "scope 3 downstream", "#2f5bd3", 12)],
    ic_cut=("40", "pale: cut by\nits levers"),
    ic_r=[("Where the tonnes are", "scope 3 = **95** of every 100"), ("Own stores and trucks", "renewables, electric: only **−4**"),
          ("The big levers", "materials, suppliers, product use: **−36**"), ("What is left", "**60**, against about 10 for net zero")],
)
W["es"].update(
    cf_desc="Descripción: la cadena lineal de las materias primas al desecho con los bucles circulares de la escalera de las R: el diseño "
            "(rechazar, repensar, reducir) alimenta la fabricación, la reutilización y la reparación giran alrededor del uso, restaurar, "
            "refabricar y readaptar vuelven a la fabricación, el reciclaje devuelve el material al inicio y la recuperación de energía cierra "
            "la cadena; cuanto más corto el bucle, más valor se conserva.",
    cf_chain=["Materias primas", "Fabricación", "Producto en uso", "Desecho"], cf_lin="economía lineal: extraer, fabricar, usar, tirar",
    cf_l1="R3, R4 reutilizar, reparar", cf_l2a="R5 a R7 restaurar,", cf_l2b="refabricar, readaptar",
    cf_l3="R8 reciclar: el material vuelve a producción, se conserva poco valor", cf_l4a="R9 recuperar", cf_l4b="energía",
    cf_des=("Diseño", "R0 a R2: rechazar, repensar, reducir material"), cf_tight="bucle más corto = más valor conservado",
    cf_meas=("Medir", "MIPS = material en toda la vida ÷ unidades de servicio; el ACV suma los impactos de cada etapa"),
    cb_desc="Descripción: arriba, la cadena de valor con los tres alcances: los proveedores, materiales y transporte de origen son alcance 3, el "
            "combustible propio alcance 1 y la electricidad comprada alcance 2, el uso y el fin de vida de los productos de nuevo alcance 3. "
            "Abajo, un recorrido esquemático: la base por alcance, recortes en los alcances 1 y 2 y en el alcance 3, un residual, "
            "compensaciones o absorciones y el neto.",
    cb_chain=[("Aguas arriba", "proveedores, materiales, transporte", "Alcance 3", "grey"), ("Operaciones propias", "combustible que quema, electricidad que compra",
               "Alcances 1 y 2", "blue"), ("Aguas abajo", "uso de los productos, fin de vida", "Alcance 3", "grey")],
    cb_cols=["Base", "Recorte\nalcances 1, 2", "Recorte\nalcance 3", "Residual", "Compensar\no absorber", "Neto"],
    cb_seg=["A1", "A2", "A3"],
    cb_neu=("Neutro en carbono", "las compensaciones pueden cubrir lo que quede, aunque el residual sea grande"),
    cb_nz=("Cero neto", "primero recortes de en torno al 90%; absorciones solo para el pequeño residual"),
    cb_rule="Medir por alcance, recortar primero, compensar al final", cb_nzl="cero neto: quedan unos 10",
    il_desc="Descripción: la escalera de las R de R0 rechazar a R9 recuperar, agrupada en diseño, vida más larga y materiales y energía, con "
            "los movimientos de Ikea: el embalaje plano reduce, la recompra es reutilización, las piezas de repuesto son reparación y los "
            "materiales reciclados son reciclaje.",
    il_t="Ikea en la escalera de las R", il_rungs=["R0 Rechazar", "R1 Repensar", "R2 Reducir", "R3 Reutilizar", "R4 Reparar", "R5 Restaurar",
                                                    "R6 Refabricar", "R7 Readaptar", "R8 Reciclar", "R9 Recuperar"],
    il_groups=["diseño: usar menos", "vida más larga del producto", "materiales y energía"], il_axis="más valor del producto conservado",
    il_moves=[(2, "Embalaje plano: menos volumen"), (3, "Recompra: muebles usados revendidos"), (4, "Repuestos: muebles que siguen en uso"),
              (8, "PET reciclado en frentes de cocina")],
    il_goal=("Metas de Ikea para 2030", "solo materiales renovables o reciclados, y clima positivo"),
    ip_desc="Descripción: una estantería, ilustrativo: 30 kilos de material en una vida de 10 años son 3 kilos al año; recomprada y revendida "
            "con 1 kilo de piezas nuevas sirve 20 años, 31 entre 20 son 1,55 kilos al año, un 48 por ciento menos.",
    ip_t="Una estantería, una vida o dos (MIPS, ilustrativo)",
    ip_bars=[("Una vida", "30 kg ÷ 10 años", 3.0, "grey"), ("Recomprada\ny revendida", "31 kg ÷ 20 años", 1.55, "green")],
    ip_unit="kg de material por año de uso",
    ip_r=[("MIPS, una vida", "30 kg ÷ 10 años = **3,0 kg** al año"), ("Recomprada y revendida", "+1 kg de piezas nuevas, 10 años más"),
          ("MIPS, dos vidas", "31 ÷ 20 = **1,55 kg** al año: **−48%**"), ("Para Ikea", "una segunda venta del mismo material"),
          ("Por tanto", "reutilizar conserva el producto, no solo los kilos")],
    ic_desc="Descripción: la huella climática de Ikea en 100 cuadros, reparto ilustrativo: 5 son de los alcances 1 y 2, 65 del alcance 3 "
            "aguas arriba y 30 del alcance 3 aguas abajo. Los cuadros pálidos son los 40 que recortan sus palancas principales, 4 en sus "
            "tiendas y camiones y 36 en el alcance 3, y quedan 60, muy por encima de los 10 o así que permite el cero neto.",
    ic_t="La huella de Ikea en 100 cuadros (reparto ilustrativo)",
    ic_seg=[("5", "alcances 1 y 2", "#6b3fb3", 4), ("65", "alcance 3 arriba", "#576274", 24), ("30", "alcance 3 abajo", "#2f5bd3", 12)],
    ic_cut=("40", "pálidos: los\nrecortan sus\npalancas"),
    ic_r=[("Dónde están las toneladas", "alcance 3 = **95** de cada 100"), ("Tiendas y camiones propios", "renovables, eléctricos: solo **−4**"),
          ("Las grandes palancas", "materiales, proveedores, uso: **−36**"), ("Lo que queda", "**60**, frente a unos 10 para el cero neto")],
)


def fig_circ_frame(L):
    """The framework: the linear chain and the loops of the R-ladder (schematic)."""
    w = W[L]
    s = Svg(640, 320, w["cf_desc"])
    y, h = 168, 42
    xs = [14, 164, 314, 464]
    tones = ["grey", "grey", "solid_blue", "red"]
    for x, t, tone in zip(xs, w["cf_chain"], tones):
        s.box(x, y, 110, h, t, tone=tone, size=11, bold=True)
    for x in (124, 274, 424):
        s.arrow(x, y + h / 2, x + 39, y + h / 2, color="muted", sw=1.6)
    s.text(294, y + h + 16, w["cf_lin"], size=10, color="muted", italic=True)
    t = y - 1
    s.path("M346,%s C346,112 402,112 402,%s" % (t, t), color="green", sw=2.2, head="end")
    s.text(352, 107, w["cf_l1"], size=10, color="green", bold=True, anchor="start")
    s.path("M330,%s C330,66 240,66 240,%s" % (t, t), color="green", sw=1.8, head="end")
    s.text(262, 60, w["cf_l2a"], size=10, color="green", bold=True, anchor="start")
    s.text(262, 73, w["cf_l2b"], size=10, color="green", bold=True, anchor="start")
    b = y + h + 1
    s.path("M519,%s C519,300 69,300 69,%s" % (b, b), color="orange", sw=1.6, head="end")
    s.text(294, 290, w["cf_l3"], size=10, color="orange", bold=True)
    s.arrow(556, b, 556, b + 28, color="red", sw=1.4)
    s.text(548, b + 42, w["cf_l4a"], size=10, color="red", anchor="start", bold=True)
    s.text(548, b + 54, w["cf_l4b"], size=10, color="red", anchor="start")
    s.box(70, 16, 160, 52, w["cf_des"][1], tone="purple", title=w["cf_des"][0], size=10, title_size=10.5)
    s.arrow(150, 69, 200, t, color="purple", sw=1.6)
    s.text(534, 146, w["cf_tight"], size=10, color="muted", italic=True)
    s.box(440, 12, 190, 80, w["cf_meas"][1], tone="blue", title=w["cf_meas"][0], size=10, title_size=10.5, align="start")
    return s.render()


def fig_carbon_frame(L):
    """The framework, second figure: the three scopes along the value chain and the path from baseline to net (schematic)."""
    w = W[L]
    s = Svg(640, 300, w["cb_desc"])
    for i, (t, d, sc, tone) in enumerate(w["cb_chain"]):
        x = 14 + i * 210
        s.box(x, 12, 190, 52, d, title=t, tone=tone, size=10, title_size=10.5)
        s.pill(x + 95, 68, sc, tone="purple" if tone == "blue" else "grey", size=10, anchor="middle")
        if i:
            s.arrow(x - 19, 38, x - 1, 38, color="muted", sw=1.5)
    base, k = 268, 1.35
    cols = w["cb_cols"]
    seg = [(10, "#6b3fb3"), (15, "#2f5bd3"), (75, "#576274")]
    lvl = [(None, None), (100, 85), (85, 50), (None, None), (50, 0), (None, None)]
    for i, lab in enumerate(cols):
        x = 24 + i * 62
        if i == 0:
            yy = base
            for (v, c), tt in zip(seg, w["cb_seg"]):
                s.rect(x, yy - v * k, 42, v * k, fill=c, stroke=c, rx=2, opacity=0.85)
                s.text(x + 21, yy - v * k / 2 + 4, tt, size=9.5, color="white", bold=True)
                yy -= v * k
        elif i == 3:
            s.rect(x, base - 50 * k, 42, 50 * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.85)
        elif i == 5:
            s.line(x, base - 1, x + 42, base - 1, color="green", sw=3)
            s.text(x + 21, base - 8, "0", size=11, bold=True, color="green")
        else:
            hi, lo = lvl[i]
            c = C["green"] if i < 3 else C["red"]
            s.rect(x, base - hi * k, 42, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.8)
            s.line(x - 20, base - hi * k, x, base - hi * k, color="muted", dash="3 2")
        for j, ln in enumerate(lab.split("\n")):
            s.text(x + 21, base + 13 + j * 11, ln, size=9, color="muted")
    s.line(14, base, 390, base, color="muted")
    s.line(14, base - 10 * k, 390, base - 10 * k, color="green", dash="5 3", sw=1.2)
    s.text(138, base - 10 * k - 4, w["cb_nzl"], size=9.5, color="green", bold=True)
    s.box(404, 110, 226, 56, w["cb_neu"][1], title=w["cb_neu"][0], tone="orange", size=10, title_size=10.5, align="start")
    s.box(404, 172, 226, 56, w["cb_nz"][1], title=w["cb_nz"][0], tone="green", size=10, title_size=10.5, align="start")
    s.box(404, 236, 226, 40, w["cb_rule"], tone="solid_green", size=10.5, bold=True)
    return s.render()


def ex_ikea_ladder(L):
    """Case: Ikea's moves placed on the R-ladder."""
    w = W[L]
    s = Svg(640, 306, w["il_desc"])
    s.text(320, 14, w["il_t"], size=11.5, bold=True)
    tone_of = lambda i: "purple" if i < 3 else ("green" if i < 8 else ("orange" if i == 8 else "red"))
    Y0, H, X, WW = 26, 27, 236, 150
    for i, r in enumerate(w["il_rungs"]):
        s.box(X, Y0 + i * H, WW, 23, r, tone=tone_of(i), size=10.5, bold=True)
    for (i0, i1, tone), lab in zip([(0, 2, "purple"), (3, 7, "green"), (8, 9, "orange")], w["il_groups"]):
        y0, y1 = Y0 + i0 * H + 2, Y0 + i1 * H + 21
        s.line(X - 12, y0, X - 12, y1, color=tone, sw=2)
        s.text(X - 20, (y0 + y1) / 2 + 4, lab, size=10, color=tone, bold=True, anchor="end")
    s.arrow(30, Y0 + 9 * H + 22, 30, Y0 + 1, color="muted", sw=1.4)
    s.vtext(18, Y0 + 4.5 * H + 11, w["il_axis"], size=10, color="muted", bold=False)
    for i, t in w["il_moves"]:
        y = Y0 + i * H
        s.box(410, y, 220, 23, t, tone="orange", size=9.5)
        s.arrow(409, y + 11.5, X + WW + 1, y + 11.5, color="orange", sw=1.3)
    s.box(410, 168, 220, 60, w["il_goal"][1], title=w["il_goal"][0], tone="grey", size=10, title_size=10.5, align="start")
    return s.render()


def ex_ikea_mips(L):
    """Case: MIPS of one bookcase with one life and with a second life through buy-back (illustrative)."""
    w = W[L]
    s = Svg(640, 260, w["ip_desc"])
    s.text(20, 18, w["ip_t"], size=11.5, bold=True, anchor="start")
    base, k = 214, 52
    for i, (lab, f, v, tone) in enumerate(w["ip_bars"]):
        x = 60 + i * 140
        col = C["green"] if tone == "green" else C["line"]
        s.rect(x, base - v * k, 70, v * k, fill=col, stroke=col, rx=2, opacity=0.9)
        s.text(x + 35, base - v * k - 22, num(L, v, 2 if v != 3.0 else 1) + " kg", size=12, bold=True, color="green" if tone == "green" else "fg")
        s.text(x + 35, base - v * k - 8, f, size=9.5, color="muted")
        s.text(x + 35, base + 14, lab, size=10, bold=True)
    s.line(30, base, 330, base, color="muted")
    s.text(180, base + 42, w["ip_unit"], size=9.5, color="muted", italic=True)
    rows(s, 350, 30, 280, w["ip_r"], rh=44, tone="green")
    return s.render()


def ex_ikea_carbon(L):
    """Case: Ikea's footprint as 100 squares by scope, the squares its main levers cut drawn pale (illustrative split)."""
    w = W[L]
    s = Svg(640, 270, w["ic_desc"])
    s.text(16, 18, w["ic_t"], size=11, bold=True, anchor="start")
    X0, Y0, c, g = 16, 32, 19, 3
    cells = []
    for num_, lab, col, cut in w["ic_seg"]:
        n = int(num_)
        cells += [(col, False)] * (n - cut) + [(col, True)] * cut
    for k, (col, pale) in enumerate(cells):
        r, q = divmod(k, 10)
        x, y = X0 + q * (c + g), Y0 + r * (c + g)
        if pale:
            s.rect(x + 0.6, y + 0.6, c - 1.2, c - 1.2, fill=col, stroke=col, rx=3, sw=1.2, opacity=0.16)
        else:
            s.rect(x, y, c, c, fill=col, stroke=col, rx=3, sw=0, opacity=0.9)
    lx = X0 + 10 * (c + g) + 10
    y = Y0 + 4
    for num_, lab, col, cut in w["ic_seg"]:
        s.rect(lx, y, 14, 14, fill=col, stroke=col, rx=3, opacity=0.9)
        s.text(lx + 20, y + 12, num_, size=12, bold=True, anchor="start")
        s.text(lx + 20, y + 27, lab, size=9.5, color="muted", anchor="start")
        y += 46
    s.rect(lx + 0.6, y + 0.6, 13, 13, fill="#576274", stroke="#576274", rx=3, sw=1.2, opacity=0.16)
    s.text(lx + 20, y + 12, w["ic_cut"][0], size=12, bold=True, anchor="start", color="green")
    s.text(lx + 20, y + 27, w["ic_cut"][1], size=9.5, color="muted", anchor="start")
    rows(s, 368, 30, 262, w["ic_r"], rh=50, tone="green")
    return s.render()


# ====================================================================== 8.5 the HR cycle
W["en"].update(
    hr_desc="Description: the HR cycle in three bands inside the external environment: attract and select (planning, recruitment or "
            "decruitment, selection), develop (orientation, training, management development) and retain (performance, pay and benefits, "
            "career), then exit; on the right, the five strategic HR decisions.",
    hr_env="External environment: the labour market, labour law and unions, technology",
    hr_bands=["1. Attract\nand select", "2. Develop", "3. Retain"],
    hr_plan=("Planning", "job analysis, description, specification"), hr_rec=("Recruitment", "job sites, referrals, campus, headhunters"),
    hr_dec=("Decruitment", "attrition, early retirement, dismissals"), hr_sel=("Selection", "tests, work samples, interviews"),
    hr_short="shortage", hr_surp="surplus",
    hr_r2=[("Orientation", "the job and the company"), ("Training", "on the job, rotation, mentoring, e-learning"), ("Managers", "development, formal or informal")],
    hr_r3=[("Performance", "appraisal against standards"), ("Pay and benefits", "fixed, variable, benefits"), ("Career", "promotion, then exit")],
    hr_exit="Exit: resignation, retirement or dismissal; planning starts the cycle again",
    hr_dt="Five strategic decisions",
    hr_dl=[("1 Selection, promotion", "inside and outside"), ("2 Appraisal", "process and results"), ("3 Incentives", "post and performance"),
           ("4 Management dev.", "formal and informal"), ("5 Labour relations", "unions, participation")],
    hr_fit="All five must fit the strategy and each other",
    # selection outcomes, framework
    sl_desc="Description: the four outcomes of a selection decision: accepted and later successful, a correct decision; rejected but would "
            "have succeeded, a reject error; accepted but unsuccessful, an accept error; rejected and would have failed, a correct decision. "
            "Right: hit rate, talent missed, validity and reliability, and the funnel yield.",
    sl_cols=["Accept", "Reject"], sl_top="Selection decision", sl_rows=["Later successful", "Later unsuccessful"],
    sl_cells=[("Correct decision", "a good hire", "green"), ("Reject error", "talent missed", "orange"),
              ("Accept error", "a bad hire", "red"), ("Correct decision", "rightly rejected", "green")],
    sl_boxes=[("Hit rate", "good hires ÷ everyone hired", "green"), ("Talent missed", "good candidates rejected ÷ all good candidates", "orange"),
              ("Valid and reliable", "valid: predicts job performance; reliable: same result every time; both shrink the two errors", "blue"),
              ("Funnel yield", "hires ÷ applicants: how many to source", "grey")],
    # calc: cutting 60 jobs (worked example 6)
    cu_desc="Description: cutting 60 jobs at a fictional plant: unfair dismissal 27.1 thousand euros per person, 1.63 million; fair objective "
            "dismissal 0.99 million; attrition of 54 people in 18 months plus 6 early retirements, about 0.16 million.",
    cu_t="600 employees, €30,000 average salary, 10 years of seniority (fictional)",
    cu_rows=[("Unfair dismissal", "€82.2 a day (30,000 ÷ 365) × 33 days × 10 years\n= **€27.1k** each; × 60 people = **€1.63m**", "red"),
             ("Fair objective dismissal", "€82.2 × 20 days × 10 years = **€16.4k** each\n× 60 people = **€0.99m**", "orange"),
             ("Attrition and early retirement", "600 × 6% × 1.5 years = **54** leavers; 6 more by\nearly retirement, about 6 × €27k = **€0.16m**", "green")],
    cu_caps=["Caps not reached: 33 × 10 = 330 days, under 24 months;", "20 × 10 = 200 days, under 12 months."],
    cu_bt="Cost of cutting 60 jobs (€m)", cu_bars=["Unfair", "Fair objective", "Soft plan"],
    cu_box="The soft plan is ten times cheaper and kinder to the working climate, but slower; the best people often leave first, so add "
           "retention bonuses.",
    # case: Glovo's cycle
    gc_desc="Description: Glovo's HR cycle for couriers, before and after the move to employment: attract and select, develop, retain and "
            "exit, each stage as it worked with self-employed couriers and as it works with employees.",
    gc_heads=["", "Self-employed couriers (until 2024)", "Employed couriers"],
    gc_rows=[("Attract and select", "sign up in the app; documents and vehicle checked", "hire to a headcount plan per city; contract and trial period"),
             ("Develop", "the app guides each order; little formal training", "induction and the health and safety training an employer must give"),
             ("Retain", "pay per order; a score decided who booked hours first", "pay per hour, shifts, holidays: turnover becomes a cost"),
             ("Exit", "the account is deactivated", "dismissal rules and severance apply")],
    gc_foot="Same people, same app: the contract changes every stage of the cycle.",
    # case: five decisions
    gd_desc="Description: the five strategic HR decisions at Glovo with self-employed couriers and with employees: selection and placement, "
            "appraisal, incentives, management development and labour relations.",
    gd_heads=["Decision", "Self-employed couriers", "Employed couriers"],
    gd_rows=[("1 Selection, placement", "buy capacity: whoever qualifies signs up and picks hours", "plan headcount and shifts to each city's demand"),
             ("2 Appraisal", "an algorithm score: ratings, busy hours, reliability", "supervisors and data; the algorithm's rules shared with worker representatives"),
             ("3 Incentives", "pay per order", "pay per hour, plus any variable part it designs"),
             ("4 Management dev.", "few managers: the app runs the work", "team leads in each city to plan shifts and coach"),
             ("5 Labour relations", "self-employed: no collective bargaining; court cases", "employees: worker representatives, collective bargaining")],
    # case: cost per order
    gk_desc="Description: Glovo courier as an employee, illustrative: 1,200 euros gross a month times 1.30 for social security is 1,560; to "
            "match the 5 euros paid per order the courier must deliver 312 orders a month, about 2 an hour. Right: cost per order falls as "
            "orders per hour rise.",
    gk_t="From couriers paid per order to employees (illustrative numbers)",
    gk_b=[("Self-employed courier", "paid **€5** per order: a variable cost, nothing when idle", "orange"),
          ("Employed courier", "€1,200 gross a month × 1.30 social security\n= **€1,560**: a fixed cost, paid even when idle", "blue"),
          ("Orders needed to stay at €5 an order", "1,560 ÷ 5 = **312** orders a month; over 160 paid\nhours, 9.75 an hour ÷ 5 = **1.95 orders an hour**", "green"),
          ("How the platform recovers it", "higher fees, more density (orders per hour), better routing", "grey")],
    gk_ct="Cost per order of an employed courier (€)", gk_x="orders per paid hour", gk_drop="€5 per order", gk_f="9.75 ÷ orders per hour",
)
W["es"].update(
    hr_desc="Descripción: el ciclo de RR. HH. en tres franjas dentro del entorno externo: atraer y seleccionar (planificación, reclutamiento o "
            "reducción de plantilla, selección), desarrollar (acogida, formación, desarrollo directivo) y retener (desempeño, retribución y "
            "beneficios, carrera), y la salida; a la derecha, las cinco decisiones estratégicas de RR. HH.",
    hr_env="Entorno externo: mercado laboral, legislación laboral y sindicatos, tecnología",
    hr_bands=["1. Atraer y\nseleccionar", "2. Desarrollar", "3. Retener"],
    hr_plan=("Planificación", "análisis, descripción y perfil del puesto"), hr_rec=("Reclutamiento", "portales, referencias, universidades, headhunters"),
    hr_dec=("Reducción", "desgaste, jubilación anticipada, despidos"), hr_sel=("Selección", "pruebas y entrevistas"),
    hr_short="déficit", hr_surp="exceso",
    hr_r2=[("Acogida", "el puesto y la empresa"), ("Formación", "en el puesto, rotación, mentoría, e-learning"), ("Directivos", "desarrollo formal o informal")],
    hr_r3=[("Desempeño", "evaluación frente a estándares"), ("Retribución", "fijo, variable, beneficios"), ("Carrera", "promoción y salida")],
    hr_exit="Salida: baja voluntaria, jubilación o despido; la planificación reinicia el ciclo",
    hr_dt="Decisiones estratégicas",
    hr_dl=[("1 Selección, promoción", "dentro y fuera"), ("2 Evaluación", "proceso y resultados"), ("3 Incentivos", "puesto y rendimiento"),
           ("4 Desarrollo directivo", "formal e informal"), ("5 Relaciones laborales", "sindicatos, participación")],
    hr_fit="Las cinco deben encajar con la estrategia y entre sí",
    sl_desc="Descripción: los cuatro resultados de una decisión de selección: aceptado y con éxito después, una decisión correcta; rechazado "
            "pero habría tenido éxito, un error de rechazo; aceptado sin éxito, un error de aceptación; rechazado y habría fracasado, una decisión "
            "correcta. A la derecha: tasa de acierto, talento perdido, validez y fiabilidad, y el rendimiento del embudo.",
    sl_cols=["Aceptar", "Rechazar"], sl_top="Decisión de selección", sl_rows=["Con éxito después", "Sin éxito después"],
    sl_cells=[("Decisión correcta", "una buena contratación", "green"), ("Error de rechazo", "talento perdido", "orange"),
              ("Error de aceptación", "una mala contratación", "red"), ("Decisión correcta", "bien rechazado", "green")],
    sl_boxes=[("Tasa de acierto", "buenas contrataciones ÷ todos los contratados", "green"), ("Talento perdido", "buenos candidatos rechazados ÷ todos los buenos", "orange"),
              ("Válida y fiable", "válida: predice el desempeño; fiable: mismo resultado cada vez; ambas reducen los dos errores", "blue"),
              ("Rendimiento del embudo", "contratados ÷ candidatos: cuántos buscar", "grey")],
    cu_desc="Descripción: suprimir 60 puestos en una planta ficticia: despido improcedente de 27.100 euros por persona, 1,63 millones; despido "
            "objetivo procedente, 0,99 millones; desgaste de 54 personas en 18 meses más 6 jubilaciones anticipadas, unos 0,16 millones.",
    cu_t="600 empleados, salario medio de 30.000 €, 10 años de antigüedad (ficticio)",
    cu_rows=[("Despido improcedente", "82,2 € al día (30.000 ÷ 365) × 33 días × 10 años\n= **27.100 €** cada uno; × 60 personas = **1,63 M€**", "red"),
             ("Despido objetivo procedente", "82,2 € × 20 días × 10 años = **16.400 €** cada uno\n× 60 personas = **0,99 M€**", "orange"),
             ("Desgaste y jubilación anticipada", "600 × 6% × 1,5 años = **54** salidas; 6 más por\njubilación anticipada, unos 6 × 27.000 € = **0,16 M€**", "green")],
    cu_caps=["Topes no alcanzados: 33 × 10 = 330 días, menos de 24 meses;", "20 × 10 = 200 días, menos de 12 meses."],
    cu_bt="Coste de suprimir 60 puestos (M€)", cu_bars=["Improcedente", "Objetivo", "Plan suave"],
    cu_box="El plan suave es diez veces más barato y cuida el clima laboral, pero es más lento; los mejores suelen irse primero, así que añade "
           "bonus de retención.",
    gc_desc="Descripción: el ciclo de RR. HH. de los repartidores de Glovo antes y después del paso a asalariados: atraer y seleccionar, "
            "desarrollar, retener y salida, cada etapa como funcionaba con autónomos y como funciona con asalariados.",
    gc_heads=["", "Repartidores autónomos (hasta 2024)", "Repartidores asalariados"],
    gc_rows=[("Atraer y seleccionar", "alta en la app; documentos y vehículo revisados", "contratar según una plantilla por ciudad; contrato y periodo de prueba"),
             ("Desarrollar", "la app guía cada pedido; poca formación formal", "acogida y la formación en prevención de riesgos que debe dar el empleador"),
             ("Retener", "pago por pedido; una puntuación decidía quién reservaba horas antes", "pago por hora, turnos, vacaciones: la rotación pasa a ser un coste"),
             ("Salida", "se desactiva la cuenta", "rigen las normas de despido y la indemnización")],
    gc_foot="Las mismas personas y la misma app: el contrato cambia todas las etapas del ciclo.",
    gd_desc="Descripción: las cinco decisiones estratégicas de RR. HH. en Glovo con repartidores autónomos y con asalariados: selección y "
            "colocación, evaluación, incentivos, desarrollo directivo y relaciones laborales.",
    gd_heads=["Decisión", "Repartidores autónomos", "Repartidores asalariados"],
    gd_rows=[("1 Selección, colocación", "comprar capacidad: quien cumple se da de alta y elige horas", "planificar plantilla y turnos según la demanda de cada ciudad"),
             ("2 Evaluación", "una puntuación algorítmica: valoraciones, horas punta, fiabilidad", "supervisores y datos; reglas del algoritmo compartidas con los representantes"),
             ("3 Incentivos", "pago por pedido", "pago por hora, más la parte variable que diseñe"),
             ("4 Desarrollo directivo", "pocos mandos: la app organiza el trabajo", "jefes de equipo por ciudad que planifican turnos y forman"),
             ("5 Relaciones laborales", "autónomos: sin negociación colectiva; pleitos", "asalariados: representantes de los trabajadores, negociación colectiva")],
    gk_desc="Descripción: un repartidor de Glovo asalariado, ilustrativo: 1.200 euros brutos al mes por 1,30 de Seguridad Social son 1.560; para "
            "igualar los 5 euros que se pagaban por pedido debe entregar 312 pedidos al mes, unos 2 por hora. A la derecha: el coste por pedido "
            "baja al subir los pedidos por hora.",
    gk_t="De repartidores pagados por pedido a asalariados (cifras ilustrativas)",
    gk_b=[("Repartidor autónomo", "cobra **5 €** por pedido: un coste variable, nada si está parado", "orange"),
          ("Repartidor asalariado", "1.200 € brutos al mes × 1,30 de Seguridad Social\n= **1.560 €**: un coste fijo, se paga aunque esté parado", "blue"),
          ("Pedidos para seguir en 5 € por pedido", "1.560 ÷ 5 = **312** pedidos al mes; en 160 horas pagadas,\n9,75 € la hora ÷ 5 = **1,95 pedidos por hora**", "green"),
          ("Cómo lo recupera la plataforma", "tarifas más altas, más densidad (pedidos por hora), mejores rutas", "grey")],
    gk_ct="Coste por pedido de un repartidor asalariado (€)", gk_x="pedidos por hora pagada", gk_drop="5 € por pedido", gk_f="9,75 ÷ pedidos por hora",
)


def fig_hr_frame(L):
    """The framework: the HR cycle in three bands, exit, and the five strategic decisions (no figures)."""
    w = W[L]
    s = Svg(640, 312, w["hr_desc"])
    s.rect(6, 6, 628, 24, fill="grey", stroke="line", rx=6)
    s.text(320, 22, w["hr_env"], size=10.5, color="muted")
    bands = [(38, 110, "blue"), (154, 58, "green"), (218, 58, "orange")]
    for (y, h, tone), lab in zip(bands, w["hr_bands"]):
        f, st = _soft(tone)
        s.rect(8, y, 470, h, fill=f, stroke=st, rx=6, sw=1)
        s.text(16, y + h / 2 - (6 if "\n" in lab else -4), lab, size=10.5, color=st, anchor="start", bold=True)
    s.box(96, 66, 108, 52, w["hr_plan"][1], tone="white", title=w["hr_plan"][0], size=9.5, title_size=10.5)
    s.box(240, 42, 124, 48, w["hr_rec"][1], tone="white", title=w["hr_rec"][0], size=9.5, title_size=10.5)
    s.box(240, 96, 124, 48, w["hr_dec"][1], tone="red", title=w["hr_dec"][0], size=9.5, title_size=10.5)
    s.box(386, 62, 88, 60, w["hr_sel"][1], tone="white", title=w["hr_sel"][0], size=9.5, title_size=10.5)
    s.line(204, 92, 222, 92, color="muted", sw=1.4)
    s.path("M222,92 L222,66 L239,66", color="blue", sw=1.4, head="end")
    s.path("M222,92 L222,120 L239,120", color="red", sw=1.4, head="end")
    s.text(218, 60, w["hr_short"], size=9, color="blue", anchor="end")
    s.text(218, 132, w["hr_surp"], size=9, color="red", anchor="end")
    s.path("M364,66 L374,66 L374,92 L385,92", color="blue", sw=1.4, head="end")
    xs, bw = [96, 236, 376], 98
    for y, row in ((161, w["hr_r2"]), (225, w["hr_r3"])):
        for i, (t, d) in enumerate(row):
            s.box(xs[i], y, bw + (18 if i == 1 else 0), 44, d, tone="white", title=t, size=9.5, title_size=10.5)
        s.arrow(xs[0] + bw, y + 22, xs[1] - 1, y + 22, color="muted")
        s.arrow(xs[1] + bw + 18, y + 22, xs[2] - 1, y + 22, color="muted")
    s.box(8, 284, 470, 24, w["hr_exit"], tone="grey", size=10)
    rx = 494
    s.text(rx + 70, 48, w["hr_dt"], size=10.5, bold=True)
    for i, (t, d) in enumerate(w["hr_dl"]):
        s.box(rx, 56 + i * 44, 140, 38, d, tone="blue", title=t, size=9.5, title_size=10)
    s.box(rx, 280, 140, 28, w["hr_fit"], tone="solid_blue", size=9, bold=True)
    return s.render()


def fig_sel_frame(L):
    """The framework, second figure: the four outcomes of a selection decision and the measures built on them (no figures)."""
    w = W[L]
    s = Svg(640, 246, w["sl_desc"])
    X0, Y0, cw, ch = 150, 42, 130, 72
    s.text(X0 + cw / 2, 34, w["sl_cols"][0], size=11.5, bold=True)
    s.text(X0 + cw + 6 + cw / 2, 34, w["sl_cols"][1], size=11.5, bold=True)
    s.text(X0 + cw + 3, 16, w["sl_top"], size=10.5, color="muted")
    s.text(X0 - 10, Y0 + ch / 2 + 4, w["sl_rows"][0], size=10.5, anchor="end")
    s.text(X0 - 10, Y0 + ch + 6 + ch / 2 + 4, w["sl_rows"][1], size=10.5, anchor="end")
    for k, (t, d, tone) in enumerate(w["sl_cells"]):
        c, r = k % 2, k // 2
        x, y = X0 + c * (cw + 6), Y0 + r * (ch + 6)
        s.box(x, y, cw, ch, d, title=t, tone=tone, size=10.5, title_size=11)
    rx, rw = 432, 198
    y = 14
    for t, d, tone in w["sl_boxes"]:
        h = 66 if tone == "blue" else 48
        s.box(rx, y, rw, h, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=11)
        y += h + 6
    return s.render()


def calc_cut(L):
    """Worked example 6: severance against attrition for cutting 60 jobs (fictional plant)."""
    w = W[L]
    s = Svg(640, 290, w["cu_desc"])
    s.text(20, 18, w["cu_t"], size=11.5, bold=True, anchor="start")
    for i, (t, d, tone) in enumerate(w["cu_rows"]):
        s.box(20, 30 + i * 66, 340, 58, d, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 246, w["cu_caps"][0], size=10, color="muted", anchor="start")
    s.text(20, 260, w["cu_caps"][1], size=10, color="muted", anchor="start")
    rx = 384
    s.text(rx + 122, 40, w["cu_bt"], size=11, bold=True)
    data = [(w["cu_bars"][0], 1.63, "red"), (w["cu_bars"][1], 0.99, "orange"), (w["cu_bars"][2], 0.16, "green")]
    for i, (lab, v, tone) in enumerate(data):
        y = 54 + i * 30
        s.text(rx + 86 - 8, y + 10, lab, size=10.5, anchor="end", valign="middle")
        bw = (244 - 86 - 50) * v / 1.63
        s.rect(rx + 86, y, max(bw, 1), 20, fill=C[tone], stroke=C[tone], rx=3, opacity=0.85)
        s.text(rx + 86 + bw + 6, y + 10, num(L, v, 2), size=10.5, anchor="start", valign="middle", bold=True)
    s.box(rx, 156, 244, 84, w["cu_box"], tone="green", size=10, align="start", pad=16)
    return s.render()


def _table(s, heads, rows_, xs, ws, top, rh, tones=("grey", "orange", "blue"), size=9.5, hsize=10.5):
    for x, h in zip(xs, heads):
        if h:
            s.text(x + 4, top - 8, h, size=hsize, bold=True, color="muted", anchor="start")
    for i, r in enumerate(rows_):
        y = top + i * rh
        for j, (x, wd, t) in enumerate(zip(xs, ws, r)):
            if j == 0:
                s.box(x, y, wd, rh - 6, t, tone="grey", size=10, bold=True, align="start", pad=9)
            else:
                s.box(x, y, wd, rh - 6, t, tone=tones[j], size=size, align="start", pad=16)


def ex_glovo_cycle(L):
    """Case: Glovo's HR cycle for couriers, self-employed against employed."""
    w = W[L]
    s = Svg(640, 300, w["gc_desc"])
    xs, ws = [12, 144, 392], [124, 226, 236]
    _table(s, w["gc_heads"], w["gc_rows"], xs, ws, 28, 62)
    for i in range(len(w["gc_rows"])):
        y = 28 + i * 62 + 28
        s.arrow(xs[1] + ws[1] + 2, y, xs[2] - 2, y, color="blue", sw=1.4)
    s.text(320, 290, w["gc_foot"], size=10, color="muted", italic=True)
    return s.render()


def ex_glovo_decisions(L):
    """Case: the five strategic HR decisions at Glovo, self-employed against employed couriers."""
    w = W[L]
    s = Svg(640, 300, w["gd_desc"])
    xs, ws = [12, 168, 406], [150, 216, 222]
    _table(s, w["gd_heads"], w["gd_rows"], xs, ws, 28, 54)
    for i in range(len(w["gd_rows"])):
        y = 28 + i * 54 + 24
        s.arrow(xs[1] + ws[1] + 2, y, xs[2] - 2, y, color="blue", sw=1.3)
    return s.render()


def ex_glovo_cost(L):
    """Case: what an employed courier costs per order, against the €5 paid per order (illustrative)."""
    w = W[L]
    s = Svg(640, 290, w["gk_desc"])
    s.text(20, 18, w["gk_t"], size=11.5, bold=True, anchor="start")
    ys = [32, 94, 156, 228]
    hs = [56, 56, 66, 52]
    for (t, d, tone), y, h in zip(w["gk_b"], ys, hs):
        s.box(20, y, 330, h, d, title=t, tone=tone, size=10, title_size=10.5, align="start")
    X0, X1, base, k = 400, 614, 246, 16

    def px(o):
        return X0 + (o - 1) * (X1 - X0) / 2.5

    def py(v):
        return base - v * k
    s.text(507, 40, w["gk_ct"], size=10.5, bold=True)
    s.line(X0, base, X1, base, color="muted")
    s.line(X0, base, X0, py(10.4), color="muted")
    for v in (0, 5, 10):
        s.text(X0 - 6, py(v) + 3.5, str(v), size=9.5, color="muted", anchor="end")
    for o in (1, 2, 3):
        s.text(px(o), base + 14, str(o), size=9.5, color="muted")
    s.text(507, base + 30, w["gk_x"], size=10, color="muted")
    pts = [(1 + j * 0.1, 9.75 / (1 + j * 0.1)) for j in range(26)]
    s.path("M" + " L".join("%.1f,%.1f" % (px(o), py(c)) for o, c in pts), color="blue", sw=2)
    s.line(X0, py(5), X1, py(5), color="orange", dash="5 3", sw=1.3)
    s.text(X1, py(5) - 6, w["gk_drop"], size=10, color="orange", bold=True, anchor="end")
    oe = 9.75 / 5
    s.line(px(oe), py(5), px(oe), base, color="muted", dash="2 2")
    s.circle(px(oe), py(5), 4, tone="solid_blue")
    s.text(px(oe) + 6, base - 8, num(L, 1.95, 2), size=10, bold=True, color="blue", anchor="start")
    s.text(px(1.1) + 8, py(9.75 / 1.1) + 4, w["gk_f"], size=9.5, color="blue", anchor="start")
    return s.render()


# ====================================================================== 8.6 appraisal and pay
W["en"].update(
    pe_desc="Description: seven appraisal methods placed by time and cost to run against how specific their evidence is, coloured by what they "
            "judge: overall judgement, behaviour or results; right, SMART goals against FAST goals.",
    pe_pts=[(1.0, 1.2, "Written essay", "easy, says more about the writer", "grey", "start"),
            (1.5, 2.6, "Graphic rating scale", "numbers, little depth", "grey", "start"),
            (2.3, 3.6, "Multiperson comparison", "ranks people; legal risk", "grey", "start"),
            (3.0, 2.0, "Critical incident", "vivid, hard to quantify", "blue", "start"),
            (4.1, 4.1, "BARS", "scale anchored in real behaviours", "blue", "end"),
            (3.4, 4.75, "MBO", "results against agreed goals", "green", "end"),
            (4.6, 3.05, "360°", "boss, peers, reports, clients", "blue", "end")],
    pe_x="Time and cost to run →", pe_y="How specific and comparable the evidence",
    pe_leg=[("solid_dark", "overall judgement"), ("solid_blue", "behaviour"), ("solid_green", "results")],
    pe_smart=[("S", "Specific"), ("M", "Measurable"), ("A", "Achievable"), ("R", "Realistic"), ("T", "Time-bound")],
    pe_fast=[("F", "Frequently discussed"), ("A", "Ambitious"), ("S", "Specific"), ("T", "Transparent")],
    pe_box="SMART checks how each goal is written; FAST keeps goals alive during the year: reviewed often, stretching and visible to everyone.",
    # pay framework
    py_desc="Description: left, the pay mix as a stacked bar: fixed salary, variable pay, shares, benefits and emotional salary, with what each "
            "rewards; right, the incentive chain from a goal to the appraisal, its weight, the points earned and the pay, and the bonus formula.",
    py_t1="The pay mix", py_segs=[("fixed", 90, "#2f5bd3"), ("variable", 50, "#1f7a4d"), ("shares", 26, "#6b3fb3"), ("benefits", 40, "#576274"),
                                  ("emotional", 44, "#b8460f")],
    py_what=[("Fixed salary", "the job, skills, market, tenure"), ("Variable pay", "results this year"), ("Shares", "long-term value"),
             ("Benefits", "health, meals, transport"), ("Emotional salary", "flexibility, training, climate")],
    py_t2="The incentive chain", py_chain=["Goal", "Appraisal", "Weight", "Points", "Pay"],
    py_chain_d=["SMART, FAST", "attainment %", "share of\nthe bonus", "weight ×\nattainment", "points ×\ntarget"],
    py_f=("Bonus", "target bonus × Σ (weight × attainment)"),
    py_rule="You get what you pay for: few weights, on the strategy's drivers; floors and caps limit gaming.",
    # case: Glovo's excellence score
    gs_desc="Description: how Glovo's excellence score worked with self-employed couriers: customer and partner ratings, work in the "
            "busiest hours and showing up to booked hours fed one score, which gave priority to book the next hours and so more orders and "
            "income. Right: the score tested as an appraisal: cheap to run and specific, only partly a measure of service, and with rules "
            "couriers could not check.",
    gs_t="How the score worked", gs_in=["Customer and partner ratings", "Work in the busiest hours", "Showing up to booked hours"],
    gs_pt=("Excellence score", "one number per courier"), gs_out=("Priority to book the next hours", "more hours, more orders, more income"),
    gs_ct="Tested as an appraisal",
    gs_checks=[("yes", "Cheap to run", "an algorithm scored every courier, every week"),
               ("yes", "Specific and comparable", "one number on the same scale for everyone"),
               ("part", "Judges the service", "ratings did; availability in busy hours counted as much"),
               ("no", "Rules known", "couriers could not check them; the Rider Law (2021) made platforms share them")],
    # case: method to job
    gm_desc="Description: three Glovo jobs and the appraisal method that fits each: a city manager with MBO on results, a support agent with "
            "BARS on behaviours, an engineering team lead with 360-degree feedback.",
    gm_t="Match the method to what the job controls (Glovo jobs, illustrative)",
    gm_cols=[("City manager", "MBO", "results against goals agreed in advance", "solid_green",
              "orders per courier hour, delivery time, contribution per order", "time-consuming"),
             ("Support agent", "BARS", "each point of the scale is a real behaviour of the job", "solid_blue",
              "e.g. solves a courier's or a customer's problem in the first chat", "slow to build"),
             ("Engineering team lead", "360°", "feedback from boss, peers, reports and clients", "solid_blue",
              "how the lead decides, coaches and communicates, seen from every side", "thorough, but slow")],
    gm_minus="minus: ", gm_leg=[("solid_green", "judges results"), ("solid_blue", "judges behaviour")],
    # case: one goal to euros
    gg_desc="Description: one goal of a Glovo city manager, illustrative: raise orders per courier hour from 1.8 to 2.2 by December, reviewed "
            "weekly, checked letter by letter against SMART and FAST. Right: what the goal pays, 30 percent of a 20,000 euro target bonus, from "
            "0 euros at 1.8 to 6,000 euros at 2.2 with a floor and a cap; reaching 2.0 pays 3,000 euros.",
    gg_goal=("The goal", "raise orders per courier hour from 1.8 to 2.2 by December"),
    gg_smart=[("S", "orders per courier hour"), ("M", "counted by the app"), ("A", "+0.4 in a year"), ("R", "denser zones, better routes"),
              ("T", "by December")],
    gg_fast=[("F", "reviewed weekly"), ("A", "+22% productivity"), ("S", "one number a city"), ("T", "seen by the city team")],
    gg_ct="What it pays: 30% of a €20k target bonus", gg_x="orders per courier hour (December)", gg_floor="floor", gg_cap="cap",
    gg_pt=("2.0 reached", "50% × €6,000", "= **€3,000**"),
    # case: bonus design
    gb_desc="Description: a Glovo city manager's bonus, illustrative: an old scheme with 80 percent on orders pays 108 percent of target, 21,600 "
            "euros, for orders bought with promotions; a balanced scheme pays 57 percent, 11,400 euros.",
    gb_wt="Weights of the bonus",
    gb_schemes=[("Old", [("Orders 80%", 80, "#b8460f"), ("other 20%", 20, "#c3ccd9")]),
                ("New", [("Orders 20%", 20, "#b8460f"), ("Per hour 30%", 30, "#2f5bd3"), ("On time 25%", 25, "#6b3fb3"), ("Contrib. 25%", 25, "#1f7a4d")])],
    gb_tt="One city, one year (illustrative attainment)", gb_hdr=["Driver", "Attained", "Old", "New"],
    gb_rows=[("Orders (with promotions)", "110%", "88", "22"), ("Orders per courier hour", "50%", "", "15"), ("Delivered on time", "80%", "", "20"),
             ("Contribution per order", "0%", "", "0"), ("Other (discretionary)", "100%", "20", "")],
    gb_tot=("Total, % of target", "108", "57"),
    gb_bt="Bonus paid (target €20k)", gb_bars=[("Old scheme", 21.6, "orange"), ("New scheme", 11.4, "green")],
    gb_pct=["108% of target", "57% of target"],
)
W["es"].update(
    pe_desc="Descripción: siete métodos de evaluación situados según el tiempo y el coste de aplicarlos frente a lo específica que es su "
            "evidencia, coloreados por lo que juzgan: juicio global, comportamiento o resultados; a la derecha, objetivos SMART frente a FAST.",
    pe_pts=[(1.0, 1.2, "Ensayo escrito", "fácil, dice más del evaluador", "grey", "start"),
            (1.5, 2.6, "Escala gráfica", "números, poca profundidad", "grey", "start"),
            (2.3, 3.6, "Comparación multipersonal", "ordena personas; riesgo legal", "grey", "start"),
            (3.0, 2.0, "Incidente crítico", "vívido, difícil de cuantificar", "blue", "start"),
            (4.1, 4.1, "BARS", "escala anclada en conductas reales", "blue", "end"),
            (3.4, 4.75, "APO", "resultados frente a objetivos pactados", "green", "end"),
            (4.6, 3.05, "360°", "jefe, compañeros, colaboradores, clientes", "blue", "end")],
    pe_x="Tiempo y coste de aplicarlo →", pe_y="Lo específica y comparable que es la evidencia",
    pe_leg=[("solid_dark", "juicio global"), ("solid_blue", "comportamiento"), ("solid_green", "resultados")],
    pe_smart=[("S", "eSpecífico"), ("M", "Medible"), ("A", "Alcanzable"), ("R", "Realista"), ("T", "con plazo (Time)")],
    pe_fast=[("F", "tratado a menudo"), ("A", "Ambicioso"), ("S", "eSpecífico"), ("T", "Transparente")],
    pe_box="SMART comprueba cómo se redacta cada objetivo; FAST mantiene vivos los objetivos durante el año: revisados a menudo, exigentes y visibles para todos.",
    py_desc="Descripción: a la izquierda, el mix retributivo en una barra apilada: salario fijo, variable, acciones, beneficios sociales y salario "
            "emocional, con lo que premia cada uno; a la derecha, la cadena del incentivo del objetivo a la evaluación, su peso, los puntos "
            "obtenidos y el pago, y la fórmula del bonus.",
    py_t1="El mix retributivo", py_segs=[("fijo", 90, "#2f5bd3"), ("variable", 50, "#1f7a4d"), ("acciones", 26, "#6b3fb3"), ("beneficios", 40, "#576274"),
                                        ("emocional", 44, "#b8460f")],
    py_what=[("Salario fijo", "puesto, capacidades, mercado, antigüedad"), ("Variable", "los resultados del año"), ("Acciones", "el valor a largo plazo"),
             ("Beneficios sociales", "salud, comida, transporte"), ("Salario emocional", "flexibilidad, formación, clima")],
    py_t2="La cadena del incentivo", py_chain=["Objetivo", "Evaluación", "Peso", "Puntos", "Pago"],
    py_chain_d=["SMART, FAST", "% de logro", "parte del\nbonus", "peso ×\nlogro", "puntos ×\nobjetivo"],
    py_f=("Bonus", "bonus objetivo × Σ (peso × logro)"),
    py_rule="Obtienes lo que pagas: pocos pesos, sobre los inductores de la estrategia; mínimos y topes limitan las trampas.",
    gs_desc="Descripción: cómo funcionaba la puntuación de excelencia de Glovo con repartidores autónomos: las valoraciones de clientes y "
            "socios, el trabajo en las horas punta y presentarse a las horas reservadas formaban una puntuación que daba prioridad para "
            "reservar las horas siguientes, y con ella más pedidos e ingresos. A la derecha: la puntuación examinada como evaluación: barata y "
            "específica, solo en parte una medida del servicio y con reglas que los repartidores no podían comprobar.",
    gs_t="Cómo funcionaba la puntuación", gs_in=["Valoraciones de clientes y socios", "Trabajo en las horas punta", "Presentarse a las horas reservadas"],
    gs_pt=("Puntuación de excelencia", "un número por repartidor"), gs_out=("Prioridad para reservar las horas siguientes", "más horas, más pedidos, más ingresos"),
    gs_ct="Examinada como evaluación",
    gs_checks=[("yes", "Barata de aplicar", "un algoritmo puntuaba a cada repartidor cada semana"),
               ("yes", "Específica y comparable", "un número en la misma escala para todos"),
               ("part", "Juzga el servicio", "las valoraciones sí; la disponibilidad en horas punta pesaba igual"),
               ("no", "Reglas conocidas", "los repartidores no podían comprobarlas; la Ley Rider (2021) obligó a compartirlas")],
    gm_desc="Descripción: tres puestos de Glovo y el método de evaluación que encaja con cada uno: un director de ciudad con APO sobre resultados, "
            "un agente de soporte con BARS sobre conductas, un jefe de equipo de ingeniería con evaluación de 360 grados.",
    gm_t="Ajustar el método a lo que controla el puesto (puestos de Glovo, ilustrativo)",
    gm_cols=[("Director de ciudad", "APO", "resultados frente a objetivos pactados de antemano", "solid_green",
              "pedidos por hora de repartidor, tiempo de entrega, contribución por pedido", "lleva tiempo"),
             ("Agente de soporte", "BARS", "cada punto de la escala es una conducta real del puesto", "solid_blue",
              "p. ej., resuelve el problema de un repartidor o cliente en el primer chat", "lenta de construir"),
             ("Jefe de equipo de ingeniería", "360°", "feedback del jefe, compañeros, colaboradores y clientes", "solid_blue",
              "cómo decide, forma y comunica, visto desde todos los lados", "minuciosa, pero lenta")],
    gm_minus="contra: ", gm_leg=[("solid_green", "juzga resultados"), ("solid_blue", "juzga comportamiento")],
    gg_desc="Descripción: un objetivo de un director de ciudad de Glovo, ilustrativo: subir los pedidos por hora de repartidor de 1,8 a 2,2 "
            "en diciembre, con revisión semanal, comprobado letra a letra con SMART y FAST. A la derecha: lo que paga el objetivo, el 30 por "
            "ciento de un bonus objetivo de 20.000 euros, de 0 euros con 1,8 a 6.000 euros con 2,2, con mínimo y tope; llegar a 2,0 paga "
            "3.000 euros.",
    gg_goal=("El objetivo", "subir los pedidos por hora de repartidor de 1,8 a 2,2 en diciembre"),
    gg_smart=[("S", "pedidos por hora de repartidor"), ("M", "los cuenta la app"), ("A", "+0,4 en un año"), ("R", "zonas más densas, mejores rutas"),
              ("T", "en diciembre")],
    gg_fast=[("F", "revisión semanal"), ("A", "+22% de productividad"), ("S", "un número por ciudad"), ("T", "lo ve el equipo de la ciudad")],
    gg_ct="Lo que paga: el 30% de un bonus objetivo de 20.000 €", gg_x="pedidos por hora de repartidor (diciembre)", gg_floor="mínimo", gg_cap="tope",
    gg_pt=("Llega a 2,0", "50% × 6.000 €", "= **3.000 €**"),
    gb_desc="Descripción: el bonus de un director de ciudad de Glovo, ilustrativo: un esquema antiguo con el 80 por ciento en pedidos paga el 108 "
            "por ciento del objetivo, 21.600 euros, por pedidos comprados con promociones; un esquema equilibrado paga el 57 por ciento, 11.400 euros.",
    gb_wt="Pesos del bonus",
    gb_schemes=[("Antiguo", [("Pedidos 80%", 80, "#b8460f"), ("otros 20%", 20, "#c3ccd9")]),
                ("Nuevo", [("Pedidos 20%", 20, "#b8460f"), ("Por hora 30%", 30, "#2f5bd3"), ("A tiempo 25%", 25, "#6b3fb3"), ("Contrib. 25%", 25, "#1f7a4d")])],
    gb_tt="Una ciudad, un año (logro ilustrativo)", gb_hdr=["Inductor", "Logro", "Antiguo", "Nuevo"],
    gb_rows=[("Pedidos (con promociones)", "110%", "88", "22"), ("Pedidos por hora de repartidor", "50%", "", "15"), ("Entregados a tiempo", "80%", "", "20"),
             ("Contribución por pedido", "0%", "", "0"), ("Otros (discrecional)", "100%", "20", "")],
    gb_tot=("Total, % del objetivo", "108", "57"),
    gb_bt="Bonus pagado (objetivo 20.000 €)", gb_bars=[("Esquema antiguo", 21.6, "orange"), ("Esquema nuevo", 11.4, "green")],
    gb_pct=["108% del objetivo", "57% del objetivo"],
)


def _methods_map(s, w, X0, Y0, WW, H, labels=True, size=10.5):
    def px(v):
        return X0 + (v - 0.5) / 4.5 * WW

    def py(v):
        return Y0 + H - (v - 0.5) / 4.5 * H
    s.rect(X0, Y0, WW, H, fill="white", stroke="line", rx=4)
    for a, b, t, d, tone, side in w["pe_pts"]:
        x, y = px(a), py(b)
        st = HEX[tone] if tone != "grey" else C["fg"]
        s.circle(x, y, 6 if labels else 5, fill=st, stroke="#ffffff", sw=1.5)
        dx = 10 if side == "start" else -10
        s.text(x + dx, y - 1 if labels else y + 3.5, t, size=size if labels else 9.5, anchor=side, bold=labels, color="fg" if labels else "muted")
        if labels:
            s.text(x + dx, y + 12, d, size=9.5, anchor=side, color="muted")
    s.arrow(X0, Y0 + H + 12, X0 + WW, Y0 + H + 12, color="muted", sw=1.2)
    s.text(X0 + WW / 2, Y0 + H + 27, w["pe_x"], size=10.5, bold=True)
    s.arrow(X0 - 12, Y0 + H, X0 - 12, Y0, color="muted", sw=1.2)
    s.vtext(X0 - 23, Y0 + H / 2, w["pe_y"], size=10.5)
    return px, py


def fig_perf_frame(L):
    """The framework: seven appraisal methods by cost and specificity, and SMART against FAST goals."""
    w = W[L]
    s = Svg(640, 334, w["pe_desc"])
    _methods_map(s, w, 58, 16, 346, 250)
    s.legend(58, 326, w["pe_leg"], size=10)
    rx = 430
    s.text(rx + 48, 26, "SMART", size=12, bold=True, color="blue")
    s.text(rx + 152, 26, "FAST", size=12, bold=True, color="green")
    for i, (l, t) in enumerate(w["pe_smart"]):
        y = 36 + i * 34
        s.rect(rx, y, 26, 26, fill=C["blue"], stroke=C["blue"], rx=4)
        s.text(rx + 13, y + 18, l, size=12, color="white", bold=True)
        s.text(rx + 32, y + 17, t, size=10, anchor="start")
    for i, (l, t) in enumerate(w["pe_fast"]):
        y = 36 + i * 34
        s.rect(rx + 110, y, 26, 26, fill=C["green"], stroke=C["green"], rx=4)
        s.text(rx + 123, y + 18, l, size=12, color="white", bold=True)
        s.box(rx + 138, y - 2, 70, 30, t, tone="none", size=10, align="start", pad=4)
    s.box(rx, 214, 204, 90, w["pe_box"], tone="grey", size=10, align="start", pad=11)
    return s.render()


def fig_pay_frame(L):
    """The framework, second figure: the pay mix and the incentive chain with the bonus formula (no figures)."""
    w = W[L]
    s = Svg(640, 268, w["py_desc"])
    s.text(130, 18, w["py_t1"], size=11.5, bold=True)
    x = 14
    for (t, v, c) in w["py_segs"]:
        s.rect(x, 30, v, 30, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
        x += v
    for i, ((t, d), (_, _, c)) in enumerate(zip(w["py_what"], w["py_segs"])):
        y = 76 + i * 36
        s.rect(14, y, 6, 30, fill=c, stroke=c, rx=2)
        s.text(28, y + 12, t, size=10.5, bold=True, anchor="start")
        s.text(28, y + 26, d, size=10, color="muted", anchor="start")
    s.line(270, 10, 270, 258, color="light")
    s.text(452, 18, w["py_t2"], size=11.5, bold=True)
    bws = [max(text_width(t, 10.5, True) + 16, 46) for t in w["py_chain"]]
    g = (346 - sum(bws)) / (len(bws) - 1)
    xx = 284
    for i, (t, d, cw) in enumerate(zip(w["py_chain"], w["py_chain_d"], bws)):
        s.box(xx, 30, cw, 30, t, tone="solid_green" if i == 4 else "blue", size=10.5, bold=True, pad=4)
        s.text(xx + cw / 2, 76, d, size=9.5, color="muted")
        if i:
            s.arrow(xx - g + 2, 45, xx - 2, 45, color="muted", sw=1.3)
        xx += cw + g
    s.box(284, 116, 346, 50, w["py_f"][1], title=w["py_f"][0], tone="green", size=11, title_size=11)
    s.box(284, 178, 346, 56, w["py_rule"], tone="grey", size=10, align="start", pad=12)
    return s.render()


def ex_glovo_score(L):
    """Case: how Glovo's excellence score worked (inputs, score, reward) and how it fares against the tests of a good appraisal."""
    w = W[L]
    s = Svg(640, 272, w["gs_desc"])
    s.text(16, 18, w["gs_t"], size=11.5, bold=True, anchor="start")
    for i, t in enumerate(w["gs_in"]):
        y = 30 + i * 50
        s.box(16, y, 150, 42, t, tone="orange", size=10)
        s.arrow(167, y + 21, 191, 100, color="muted", sw=1.3)
    s.box(192, 74, 106, 52, w["gs_pt"][1], title=w["gs_pt"][0], tone="solid_orange", size=9.5, title_size=10.5)
    s.arrow(245, 127, 245, 185, color="muted", sw=1.5)
    s.box(16, 186, 282, 52, w["gs_out"][1], title=w["gs_out"][0], tone="blue", size=10, title_size=10.5)
    s.line(318, 12, 318, 262, color="light")
    s.text(336, 18, w["gs_ct"], size=11.5, bold=True, anchor="start")
    mark = {"yes": ("✓", "green"), "part": ("~", "orange"), "no": ("✗", "red")}
    for i, (k, t, d) in enumerate(w["gs_checks"]):
        y = 32 + i * 58
        sym, tone = mark[k]
        s.circle(348, y + 14, 11, tone="solid_" + tone)
        s.text(348, y + 18.5, sym, size=12.5, bold=True, color="#ffffff")
        s.text(368, y + 12, t, size=10.5, bold=True, color=tone, anchor="start")
        s.box(360, y + 16, 270, 34, d, tone="none", size=10, align="start", valign="top", pad=8)
    return s.render()


def ex_glovo_match(L):
    """Case: three Glovo jobs and the appraisal method that fits each (illustrative)."""
    w = W[L]
    s = Svg(640, 278, w["gm_desc"])
    s.text(320, 18, w["gm_t"], size=11.5, bold=True)
    for i, (job, m, md, tone, ev, minus) in enumerate(w["gm_cols"]):
        x, cw = 20 + i * 208, 184
        s.box(x, 30, cw, 36, job, tone="grey", size=11, bold=True)
        s.arrow(x + cw / 2, 67, x + cw / 2, 87, color="muted", sw=1.3)
        s.box(x, 88, cw, 58, md, title=m, tone=tone, size=10, title_size=11.5)
        s.arrow(x + cw / 2, 147, x + cw / 2, 167, color="muted", sw=1.3)
        s.box(x, 168, cw, 58, ev, tone="white", size=10)
        s.text(x + cw / 2, 244, w["gm_minus"] + minus, size=10, color="red", italic=True)
    s.legend(20, 268, w["gm_leg"], size=10)
    return s.render()


def ex_glovo_goal(L):
    """Case: one goal of a Glovo city manager checked against SMART and FAST, and the line that turns its result into euros
    (illustrative)."""
    w = W[L]
    s = Svg(640, 262, w["gg_desc"])
    s.box(14, 8, 292, 46, w["gg_goal"][1], title=w["gg_goal"][0], tone="blue", size=10, title_size=10.5, align="start", pad=10)
    for j, (head, items, tone) in enumerate([("SMART", w["gg_smart"], "blue"), ("FAST", w["gg_fast"], "green")]):
        x = 14 + j * 152
        s.text(x, 76, head + " ✓", size=11.5, bold=True, color=tone, anchor="start")
        for i, (l, t) in enumerate(items):
            y = 86 + i * 34
            s.rect(x, y, 22, 22, fill=C[tone], stroke=C[tone], rx=4)
            s.text(x + 11, y + 15.5, l, size=11, bold=True, color="#ffffff")
            s.box(x + 24, y - 5, 118, 32, t, tone="none", size=9.5, align="start", pad=4)
    s.line(318, 10, 318, 252, color="light")
    s.text(476, 20, w["gg_ct"], size=11, bold=True)
    X0, X1, Yb, Yt = 368, 620, 206, 56

    def px(v):
        return X0 + (v - 1.7) / 0.6 * (X1 - X0)

    def py(e):
        return Yb - e / 6000 * (Yb - Yt)
    s.line(X0, Yb, X1, Yb, color="muted")
    s.line(X0, Yb, X0, Yt - 6, color="muted")
    for e in (0, 3000, 6000):
        s.text(X0 - 6, py(e) + 3.5, ("€" + nf(L, e)) if L == "en" else nf(L, e) + " €", size=9.5, color="muted", anchor="end")
        if e:
            s.line(X0, py(e), X1, py(e), color="light", sw=1)
    for v in (1.8, 2.0, 2.2):
        s.text(px(v), Yb + 14, num(L, v, 1), size=9.5, color="muted")
    s.text((X0 + X1) / 2, Yb + 30, w["gg_x"], size=10, color="muted")
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (px(1.7), py(0), px(1.8), py(0), px(2.2), py(6000), px(2.3), py(6000)), color="blue", sw=2.4)
    s.text(px(1.8) - 4, py(0) - 7, w["gg_floor"], size=9.5, color="blue", italic=True, anchor="end")
    s.text(px(2.2), py(6000) - 8, w["gg_cap"], size=9.5, color="blue", italic=True)
    s.line(px(2.0), py(3000), px(2.0), Yb, color="orange", dash="3 2")
    s.line(X0, py(3000), px(2.0), py(3000), color="orange", dash="3 2")
    s.circle(px(2.0), py(3000), 5.5, tone="solid_orange")
    for k, t in enumerate(w["gg_pt"]):
        s.text(px(2.0) + 16, py(3000) + 24 + k * 14, t, size=10, bold=k == 0, color="orange" if k == 0 else "fg", anchor="start")
    return s.render()


def ex_glovo_bonus(L):
    """Case: a Glovo city manager's bonus, old scheme against balanced (illustrative)."""
    w = W[L]
    s = Svg(640, 290, w["gb_desc"])
    s.text(20, 20, w["gb_wt"], size=11.5, anchor="start", bold=True)
    sc = 2.6
    for i, (lab, segs) in enumerate(w["gb_schemes"]):
        y = 32 + i * 44
        s.text(20, y + 20, lab, size=10.5, anchor="start", bold=True)
        x = 76
        for t, v, c in segs:
            s.rect(x, y, v * sc, 30, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
            name, pc = t.rsplit(" ", 1)
            col = "#ffffff" if c != "#c3ccd9" else "fg"
            s.text(x + v * sc / 2, y + 13, name, size=9, color=col, bold=True)
            s.text(x + v * sc / 2, y + 25, pc, size=9, color=col)
            x += v * sc
    s.text(20, 142, w["gb_tt"], size=11, anchor="start", bold=True)
    xs = [20, 192, 254, 304]
    for x, h in zip(xs, w["gb_hdr"]):
        s.text(x, 162, h, size=10, anchor="start", color="muted", bold=True)
    for i, r in enumerate(w["gb_rows"]):
        y = 180 + i * 17
        for x, v in zip(xs, r):
            s.text(x, y, v, size=10, anchor="start")
    s.line(20, 260, 346, 260, color="line")
    s.text(xs[0], 276, w["gb_tot"][0], size=10, anchor="start", bold=True)
    s.text(xs[2], 276, w["gb_tot"][1], size=10, anchor="start", bold=True, color="orange")
    s.text(xs[3], 276, w["gb_tot"][2], size=10, anchor="start", bold=True, color="green")
    bx = 384
    s.text(bx + 120, 20, w["gb_bt"], size=11.5, bold=True)
    vmax, top, hh = 24, 40, 196
    for i, (lab, v, tone) in enumerate(w["gb_bars"]):
        x = bx + 30 + i * 120
        h = hh * v / vmax
        s.rect(x, top + hh - h, 70, h, fill=C[tone], stroke=C[tone], rx=2, opacity=0.85)
        s.text(x + 35, top + hh - h - 6, (nf(L, v * 1000) + " €") if L == "es" else "€" + nf(L, v * 1000), size=11, bold=True)
        s.text(x + 35, top + hh + 16, lab, size=10.5, color="muted")
        s.text(x + 35, top + hh + 34, w["gb_pct"][i], size=10, color=tone, bold=True)
    s.line(bx, top + hh, bx + 240, top + hh, color="muted")
    yt = top + hh - hh * 20 / vmax
    s.line(bx, yt, bx + 240, yt, color="muted", dash="4 3", sw=1)
    s.text(bx + 240, yt - 4, "target" if L == "en" else "objetivo", size=9.5, color="muted", anchor="end")
    return s.render()


ORDER = ["fig_dbm_frame", "calc_brisamar", "ex_dbm_market", "ex_netflix_path", "ex_netflix_adv",
         "fig_plat_frame", "fig_plat_frame2", "ex_glovo_loop", "ex_glovo_order", "ex_studio_d2c", "ex_netflix_ltv",
         "fig_esg_frame", "ex_ikea_matrix", "ex_ikea_targets", "ex_ikea_value",
         "fig_circ_frame", "fig_carbon_frame", "ex_ikea_ladder", "ex_ikea_mips", "ex_ikea_carbon",
         "fig_hr_frame", "fig_sel_frame", "calc_cut", "ex_glovo_cycle", "ex_glovo_decisions", "ex_glovo_cost",
         "fig_perf_frame", "fig_pay_frame", "ex_glovo_score", "ex_glovo_match", "ex_glovo_goal", "ex_glovo_bonus"]


# ====================================================================== tool slides: the study sheet's tools for topics 6 to 8
# One slide per tool, no company, in the unified tool style: margins 20 and 16, headings 12 bold in the block's tone, body 10.5,
# secondary 10 muted, boxes rx 7 in tone_s with a 1.2 stroke, one solid box at most, grey 1.4 arrows for flow, no title or footer.
W["en"].update(
    tp_desc="Description: three sides, customers, providers and sellers, plug into one shared base, the platform: matching, payments, "
            "data and rules. A green arc shows that each side attracts the other. From the base, an arrow leads to the contribution per "
            "order: commission and fees minus payouts, promotions and payment costs; break-even is fixed costs divided by it. The "
            "test: a platform owns little of what changes hands.",
    tp_ne="Cross-side network effect: each side attracts the other",
    tp_sides=[("Customers", "bring demand", "people"), ("Providers", "plug in services", "puzzle"), ("Sellers", "bring offers", "store")],
    tp_chips=["matching", "payments", "data", "rules"],
    tp_base="Platform: the shared base",
    tp_ct="Contribution per order",
    tp_rows=["commission, fees", "payouts", "promotions", "payment costs", "contribution"],
    tp_be="Break-even orders = fixed costs ÷ contribution",
    tp_test="**Test:** it owns little of what changes hands",
    td_desc="Description: a two-by-two. Up, knowledge of the end customer, partial or complete; right, business design, own value chain or "
            "ecosystem. Supplier bottom left, omnichannel top left, modular producer bottom right, ecosystem driver top right, each with what "
            "it does and its digital advantage. Arrows between the cells are the usual moves.",
    td_cells=[("Omnichannel", "blue", None, "Owns the customer relationship in its own chain, across all channels.", "customer experience"),
              ("Ecosystem driver", "green", "network", "The destination for a whole need: hosts partners, even rivals, and takes a rent "
               "on each match.", "all three"),
              ("Supplier", "orange", None, "Sells through other firms' channels; competes on product and cost.", "content"),
              ("Modular producer", "blue", "puzzle", "A plug-and-play product for any ecosystem; only the best few make money.", "platform")],
    td_adv="Digital advantage:", td_src="Example: Netflix (unit 8)",
    td_moves=["open to third\nparties, even\nrivals", "plug into any\necosystem", "go direct, capture the data", "add the customer relationship"],
    td_y="Knowledge of the end customer", td_yt=["partial", "complete"],
    td_x="Business design: who controls brand, price, contracts and data", td_xt=["own value chain", "ecosystem"],
    tg_desc="Description: three pillars, E environmental, S social and G governance, each with its typical topics. An arrow takes the "
            "company's topics into the materiality matrix: importance to stakeholders against impact on the business; high on both is "
            "material, the rest is reported, managed or monitored. Each material topic gets a target with an indicator, a date and an owner, "
            "and the question whether it moves revenue, cost, risk or the cost of capital.",
    tg_pil=[("E", "Environmental", ["climate", "pollution, waste", "water, resources"], "leaf"),
            ("S", "Social", ["human rights", "working conditions", "suppliers, safety"], "people"),
            ("G", "Governance", ["independent board", "executive pay", "accounts, ethics"], "scale")],
    tg_topics="the company's topics",
    tg_mm="Materiality matrix",
    tg_src="Example: Ikea (unit 8)", tg_cells=[("Report", "grey"), ("Material", "green"), ("Monitor", "grey"), ("Manage", "orange")],
    tg_y="Importance to stakeholders", tg_x="Impact on the business", tg_lh=["low", "high"],
    tg_target=("Target", "indicator, date, owner"),
    tg_moves="Does it move revenue, cost, risk or the cost of capital?",
    tc_desc="Description: the R-ladder from R0 at the top to R9 at the bottom; the higher the rung, the more value is kept. Design: R0 refuse, "
            "R1 rethink, R2 reduce. The product kept whole: R3 reuse, R4 repair. The parts kept: R5 refurbish, R6 remanufacture, R7 repurpose. "
            "Only the material: R8 recycle. Only the energy: R9 recover.",
    tc_rungs=[("Refuse", "deliver the function without the product"), ("Rethink", "use it more intensively, for example shared"),
              ("Reduce", "less material and energy to make and use it"), ("Reuse", "a second user takes it as it is"),
              ("Repair", "fix it so it keeps working"), ("Refurbish", "restore and update an old product"),
              ("Remanufacture", "its parts go into a new product, same function"), ("Repurpose", "it or its parts serve a new function"),
              ("Recycle", "process the material to use it again"), ("Recover", "burn the material to get energy")],
    tc_groups=[(0, 2, "green", "Design", "less product needed"), (3, 4, "blue", "Product", "kept whole"),
               (5, 7, "purple", "Parts", "kept and rebuilt"), (8, 8, "orange", "Material", "only the material kept"),
               (9, 9, "red", "Energy", "only the energy kept")],
    tc_up="more value kept",
    th_desc="Description: the five categories of strategic HR decisions, as rows: selection, promotion and placement; appraisal; incentives; "
            "management development; labour relations. Selection and management development hang on the make-or-buy mix, most firms do both. "
            "Kept consistent with each other and with the strategy, they set the policy for the whole process from hire to retire: plan, "
            "recruit or cut, select, onboard, train, appraise, pay, career, exit; the exit starts planning again. Around it: the labour "
            "market, labour law and unions, technology.",
    th_dec=[("Selection, promotion, placement", "who fills each post: promoted from inside or hired from outside"),
            ("Appraisal", "what is measured: process and results, individual, team and company"),
            ("Incentives", "the mix of pay for the post and pay for performance, money and other rewards"),
            ("Management development", "formal and informal programmes that grow and find future managers"),
            ("Labour relations", "a climate of cooperation: unions, leadership style, staff participation")],
    th_mob=("Make or buy", [("Make", "hire at entry level, train and promote: builds capabilities over the long run"),
                            ("Buy", "select people from outside for the post"),
                            ("Usually both", "the strategy sets the mix")]),
    th_fit="consistent with each other and with the strategy, they set the policy of every stage",
    th_st=["Plan", "Recruit or cut", "Select", "Onboard", "Train", "Appraise", "Pay", "Career", "Exit"],
    th_again="the exit starts planning again",
    th_env="Around the process: labour market, labour law and unions, technology",
)
W["es"].update(
    tp_desc="Descripción: tres lados, clientes, proveedores y vendedores, se conectan a una base común, la plataforma: emparejamiento, "
            "cobros, datos y reglas. Un arco verde indica que cada lado atrae al otro. De la base, una flecha lleva a la contribución por "
            "pedido: comisión y tarifas menos pagos a proveedores, promociones y cobros; el punto muerto son los costes fijos entre ella. "
            "La prueba: una plataforma apenas posee lo que se intercambia.",
    tp_ne="Efecto de red cruzado: cada lado atrae al otro",
    tp_sides=[("Clientes", "aportan demanda", "people"), ("Proveedores", "conectan servicios", "puzzle"),
              ("Vendedores", "aportan oferta", "store")],
    tp_chips=["emparejamiento", "cobros", "datos", "reglas"],
    tp_base="Plataforma: la base común",
    tp_ct="Contribución por pedido",
    tp_rows=["comisión, tarifas", "pago a proveedores", "promociones", "cobros", "contribución"],
    tp_be="Punto muerto = costes fijos ÷ contribución",
    tp_test="**Prueba:** apenas posee lo que se intercambia",
    td_desc="Descripción: una matriz de dos por dos. Hacia arriba, conocimiento del cliente final, parcial o completo; hacia la derecha, "
            "diseño del negocio, cadena de valor propia o ecosistema. Proveedor abajo a la izquierda, omnicanal arriba a la izquierda, "
            "productor modular abajo a la derecha e impulsor del ecosistema arriba a la derecha, cada uno con lo que hace y su ventaja "
            "digital. Las flechas entre casillas son los movimientos habituales.",
    td_cells=[("Omnicanal", "blue", None, "Dueño de la relación con el cliente en su propia cadena y en todos los canales.",
               "experiencia de cliente"),
              ("Impulsor del ecosistema", "green", "network", "El destino para toda una necesidad: acoge a socios, incluso rivales, "
               "y cobra por cada encuentro.", "las tres"),
              ("Proveedor", "orange", None, "Vende por canales de otras empresas; compite en producto y coste.", "contenido"),
              ("Productor modular", "blue", "puzzle", "Un producto listo para cualquier ecosistema; solo ganan los pocos mejores.",
               "plataforma")],
    td_adv="Ventaja digital:", td_src="Ejemplo: Netflix (unidad 8)",
    td_moves=["abrirse a\nterceros,\nincluso rivales", "conectarse a\ncualquier\necosistema", "ir directo, captar los datos",
              "añadir la relación con el cliente"],
    td_y="Conocimiento del cliente final", td_yt=["parcial", "completo"],
    td_x="Diseño del negocio: quién controla marca, precio, contratos y datos", td_xt=["cadena de valor propia", "ecosistema"],
    tg_desc="Descripción: tres pilares, E ambiental, S social y G gobierno corporativo, cada uno con sus temas típicos. Una flecha lleva "
            "los temas de la empresa a la matriz de materialidad: importancia para los grupos de interés frente a impacto en el negocio; lo "
            "alto en los dos es material, el resto se informa, se gestiona o se vigila. Cada tema material recibe un objetivo con "
            "indicador, fecha y responsable, y la pregunta de si mueve ingresos, costes, riesgo o coste del capital.",
    tg_pil=[("E", "Ambiental", ["clima", "contaminación, residuos", "agua, recursos"], "leaf"),
            ("S", "Social", ["derechos humanos", "condiciones de trabajo", "proveedores, seguridad"], "people"),
            ("G", "Gobierno corporativo", ["consejo independiente", "retribución directiva", "cuentas, ética"], "scale")],
    tg_topics="los temas de la empresa",
    tg_mm="Matriz de materialidad",
    tg_src="Ejemplo: Ikea (unidad 8)", tg_cells=[("Informar", "grey"), ("Material", "green"), ("Vigilar", "grey"), ("Gestionar", "orange")],
    tg_y="Importancia para los grupos de interés", tg_x="Impacto en el negocio", tg_lh=["baja", "alta"],
    tg_target=("Objetivo", "indicador, fecha, responsable"),
    tg_moves="¿Mueve ingresos, costes, riesgo o coste del capital?",
    tc_desc="Descripción: la escalera de las R, de R0 arriba a R9 abajo; cuanto más arriba, más valor se conserva. Diseño: R0 rechazar, "
            "R1 repensar, R2 reducir. El producto entero: R3 reutilizar, R4 reparar. Las piezas: R5 restaurar, R6 refabricar, R7 readaptar. "
            "Solo el material: R8 reciclar. Solo la energía: R9 recuperar.",
    tc_rungs=[("Rechazar", "cubrir la función sin el producto"), ("Repensar", "usarlo más intensamente, por ejemplo compartido"),
              ("Reducir", "menos material y energía al fabricarlo y usarlo"), ("Reutilizar", "otro usuario lo usa tal cual"),
              ("Reparar", "arreglarlo para que siga funcionando"), ("Restaurar", "renovar y actualizar un producto viejo"),
              ("Refabricar", "sus piezas van a un producto nuevo, misma función"), ("Readaptar", "él o sus piezas sirven a otra función"),
              ("Reciclar", "procesar el material para volver a usarlo"), ("Recuperar", "quemar el material para obtener energía")],
    tc_groups=[(0, 2, "green", "Diseño", "se necesita menos producto"), (3, 4, "blue", "Producto", "se conserva entero"),
               (5, 7, "purple", "Piezas", "se conservan y rehacen"), (8, 8, "orange", "Material", "solo queda el material"),
               (9, 9, "red", "Energía", "solo queda la energía")],
    tc_up="más valor conservado",
    th_desc="Descripción: las cinco categorías de decisiones estratégicas de RR. HH., en filas: selección, promoción y colocación; evaluación; "
            "incentivos; desarrollo directivo; relaciones laborales. La selección y el desarrollo directivo dependen de la mezcla de hacer y "
            "comprar, casi todas las empresas hacen las dos. Coherentes entre sí y con la estrategia, fijan la política de todo el proceso: "
            "planificar, reclutar o reducir, seleccionar, acoger, formar, evaluar, retribuir, carrera, salida; la salida vuelve a la "
            "planificación. Alrededor: mercado laboral, legislación laboral y sindicatos, tecnología.",
    th_dec=[("Selección, promoción, colocación", "quién ocupa cada puesto: promocionado dentro o contratado fuera"),
            ("Evaluación", "qué se mide: proceso y resultados, individuo, equipo y empresa"),
            ("Incentivos", "la mezcla de pago por puesto y por rendimiento, dinero y otras recompensas"),
            ("Desarrollo directivo", "programas formales e informales que forman y detectan futuros directivos"),
            ("Relaciones laborales", "un clima de cooperación: sindicatos, estilo de liderazgo, participación")],
    th_mob=("Hacer o comprar", [("Hacer", "contratar en la base, formar y promocionar: crea capacidades a largo plazo"),
                                ("Comprar", "seleccionar fuera a la persona para el puesto"),
                                ("Casi siempre, las dos", "la estrategia fija la mezcla")]),
    th_fit="coherentes entre sí y con la estrategia, fijan la política de cada etapa",
    th_st=["Planificar", "Reclutar o reducir", "Seleccionar", "Acoger", "Formar", "Evaluar", "Retribuir", "Carrera", "Salida"],
    th_again="la salida vuelve a la planificación",
    th_env="Alrededor del proceso: mercado laboral, legislación laboral y sindicatos, tecnología",
)

ML, MR, MT = 20, 620, 16          # the unified margins: 20 left and right, 16 top and bottom
HEAD, BODY, SEC = 12, 10.5, 10    # heading, body and secondary type sizes


def _bp(cx, cy, w, h, tx, ty, gap=4):
    """Point on the border of a w x h box centred at (cx, cy), towards (tx, ty), pushed `gap` px outside the box."""
    dx, dy = tx - cx, ty - cy
    d = math.hypot(dx, dy) or 1
    k = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
    return cx + dx * k + dx / d * gap, cy + dy * k + dy / d * gap


def _lines(s, x, y, t, width, size=BODY, color="fg", anchor="start", lh=1.28, bold=False):
    """Wrapped text from the baseline y; returns the baseline of the last line."""
    ls = wrap(t, width * 0.93, size, bold)
    for i, ln in enumerate(ls):
        s.text(x, y + i * size * lh, ln, size=size, color=color, anchor=anchor, bold=bold)
    return y + (len(ls) - 1) * size * lh


def _tbox(s, x, y, w, h, tone, solid=False):
    """The unified box: rx 7, tone_s fill with a 1.2 tone stroke (solid tone for the one core or result box)."""
    f, st = _soft(tone)
    s.rect(x, y, w, h, fill=st if solid else f, stroke=st, rx=7, sw=1.2)
    return st


def tool_platform(L):
    """Plataforma: the sides plug into one shared base; cross-side network effect; the take rate feeds the contribution per order
    and break-even; the test that tells a platform from a pipeline."""
    w = W[L]
    s = Svg(640, 262, w["tp_desc"])
    # the sides, standing on the base
    CT, CH, CW, SY = 70, 58, 106, 160
    xs = [48, 160, 272]
    for x, (t, d, ic) in zip(xs, w["tp_sides"]):
        _tbox(s, x, CT, CW, CH, "blue")
        s.icon(ic, x + CW / 2, CT, size=20, color="blue", badge="blue")
        s.text(x + CW / 2, CT + 31, t, size=HEAD, color="blue", bold=True)
        s.text(x + CW / 2, CT + 47, d, size=SEC, color="muted")
        s.arrow(x + CW / 2, CT + CH + 4, x + CW / 2, SY - 4, color="muted", sw=1.4, head="both")
    # cross-side network effect, customers <-> sellers
    s.arrow(xs[0] + CW / 2 + 22, CT - 4, xs[2] + CW / 2 - 22, CT - 4, color="green", sw=1.4, curve=-56, head="both")
    s.text(212, MT + 12, w["tp_ne"], size=HEAD, color="green", bold=True)
    # the base: the one solid box, with what it runs
    s.rect(ML, SY, 372, 50, fill="blue", stroke="blue", rx=7, sw=1.2)
    s.text(ML + 186, SY + 21, w["tp_base"], size=HEAD, color="white", bold=True)
    s.text(ML + 186, SY + 38, ", ".join(w["tp_chips"]), size=BODY, color="white")
    # the test, under the base
    s.icon("warning", ML + 9, SY + 72, size=18, color="orange")
    _lines(s, ML + 24, SY + 76, w["tp_test"], 360)
    # take rate -> contribution per order
    PX, PY, PW, PH = 444, 70, MR - 444, 176
    _tbox(s, PX, PY, PW, PH, "blue")
    s.arrow(ML + 376, SY + 25, PX - 4, SY + 25, color="muted", sw=1.4)
    s.text(PX + 10, PY + 22, w["tp_ct"], size=HEAD, color="blue", bold=True, anchor="start")
    k, bx = 4.8, MR - 12 - 10.9 * 4.8
    steps = [(0, 10.9, "green"), (10.9, 5.9, "orange"), (5.9, 4.4, "orange"), (4.4, 3.6, "orange"), (0, 3.6, "blue")]
    for i, ((a, b), lab) in enumerate(zip([(p[0], p[1]) for p in steps], w["tp_rows"])):
        y = PY + 36 + i * 19
        lo, hi = min(a, b), max(a, b)
        s.rect(bx + lo * k, y, max((hi - lo) * k, 1.5), 13, fill=steps[i][2], stroke=steps[i][2], rx=2, sw=0)
        s.text(bx - 6, y + 10.5, lab, size=SEC, color="fg" if i == 4 else "muted", anchor="end", bold=i == 4)
        if i:
            xc = bx + steps[i - 1][1] * k
            s.line(xc, y - 6, xc, y, color="muted", sw=0.8, dash="2 2")
    _lines(s, PX + 10, PY + 146, w["tp_be"], PW - 20)
    return s.render()


def tool_dbm(L):
    """MIT-Harvard Digital Business Model: the two-by-two, what each model does, its digital advantage and the moves between cells."""
    w = W[L]
    X0, GX, Y0, CH, GY = ML + axes_room(*w["td_yt"]), 76, MT, 108, 44
    CW = (MR - X0 - GX) / 2
    yb1 = Y0 + 2 * CH + GY
    s = Svg(640, yb1 + AX_FOOT, w["td_desc"])
    s.src = w["td_src"]
    # the example: who plays each model around Netflix, the ecosystem driver
    ex = {m.lower(): (n, b) for n, _, m, b, _ in w["mk_nodes"] if m}
    ex[w["td_cells"][1][0].lower()] = (w["mk_hub"][0].split(":")[0], w["mk_hub"][1])
    pos = [(X0, Y0), (X0 + CW + GX, Y0), (X0, Y0 + CH + GY), (X0 + CW + GX, Y0 + CH + GY)]
    for (x, y), (t, tone, ic, d, adv) in zip(pos, w["td_cells"]):
        st = _tbox(s, x, y, CW, CH, tone)
        s.text(x + 12, y + 22, t, size=HEAD, color=st, anchor="start", bold=True)
        if ic:
            s.icon(ic, x + CW - 20, y + 18, size=18, color=tone)
        s.group("tpl off")
        yb = _lines(s, x + 12, y + 42, d, CW - 24)
        _lines(s, x + 12, yb + 18, "**%s** %s" % (w["td_adv"], adv), CW - 24)
        s.end().group("tex")
        name, body = ex[t.lower()]
        s.tag(x + 16.5, y + 38, name, tone=tone)
        if _lines(s, x + 12, y + 58, body, CW - 24) > y + CH - 8:
            raise ValueError("DBM example overflows: " + t)
        s.end()
    # the usual moves, each from one cell's border to the next one's
    ym1, ym2 = Y0 + CH * 0.68, Y0 + CH + GY + CH * 0.68
    xg1, xg2 = X0 + CW + 4, X0 + CW + GX - 4
    for ym, lab in ((ym1, w["td_moves"][0]), (ym2, w["td_moves"][1])):
        s.arrow(xg1, ym, xg2, ym, color="muted", sw=1.4)
        s.text((xg1 + xg2) / 2, ym - 8 - SEC * 1.25 * lab.count("\n"), lab, size=SEC, color="muted")
    for xv, lab in ((X0 + CW * 0.3, w["td_moves"][2]), (X0 + CW + GX + CW * 0.3, w["td_moves"][3])):
        s.arrow(xv, Y0 + CH + GY - 4, xv, Y0 + CH + 4, color="muted", sw=1.4)
        s.text(xv + 8, Y0 + CH + GY / 2 + 4, lab, size=SEC, color="muted", anchor="start")
    matrix_axes(s, X0, Y0, MR, yb1, w["td_y"], w["td_x"], w["td_yt"][0], w["td_yt"][1], w["td_xt"][0], w["td_xt"][1])
    return s.render()


def tool_esg(L):
    """ESG: the three pillars with their topics; the company's topics go into the materiality matrix; the material corner
    gets a target with an indicator, a date and an owner."""
    w = W[L]
    PH, G = 92, 10
    PW = (MR - ML - 2 * G) / 3
    Y0, MW, MH, g = 154, 300, 150, 4
    X0 = ML + axes_room(*w["tg_lh"], ytitle=w["tg_y"], span=MH)
    s = Svg(640, Y0 + MH + AX_FOOT, w["tg_desc"])
    for i, (letter, name, topics, ic) in enumerate(w["tg_pil"]):
        x = ML + i * (PW + G)
        _tbox(s, x, MT, PW, PH, "blue")
        s.icon(ic, x + PW - 24, MT + PH - 24, size=20, color="blue")
        s.text(x + 12, MT + 24, "%s  %s" % (letter, name), size=HEAD, color="blue", bold=True, anchor="start")
        for j, tp in enumerate(topics):
            s.text(x + 12, MT + 46 + j * 14, tp, size=BODY, anchor="start")
    # the materiality matrix
    cw, ch = (MW - g) / 2, (MH - g) / 2
    s.text(X0, Y0 - 10, w["tg_mm"], size=HEAD, color="blue", bold=True, anchor="start")
    s.src = w["tg_src"]
    for k, (t, tone) in enumerate(w["tg_cells"]):
        c, r = k % 2, k // 2
        x, y = X0 + c * (cw + g), Y0 + r * (ch + g)
        st = _tbox(s, x, y, cw, ch, tone)
        s.group("tpl off").text(x + cw / 2, y + ch / 2 + 4, t, size=HEAD, color=st if tone != "grey" else "muted", bold=True)
        # the example: Ikea's topics in the cell their two scores put them (3.5 or more counts as high)
        s.end().group("tex")
        tops = [lab for _, lab, st_, bz, _ in w["im_rows"] if k == (0 if st_ >= 3.5 else 2) + (1 if bz >= 3.5 else 0)]
        if 14 * len(tops) > ch - 6:
            raise ValueError("ESG example overflows its cell: " + t)
        for j, lab in enumerate(tops):
            s.tag(x + 12, y + ch / 2 - 7 * (len(tops) - 1) + j * 14, lab, tone=tone if tone != "grey" else "muted", r=4)
        s.end()
    matrix_axes(s, X0, Y0, X0 + MW, Y0 + MH, w["tg_y"], w["tg_x"], *w["tg_lh"], *w["tg_lh"])
    # pillars -> matrix, material -> target
    ax, yj = X0 + MW * 0.75, MT + PH + 14
    cxs = [ML + PW / 2 + i * (PW + G) for i in range(3)]
    for c in cxs:
        s.line(c, MT + PH + 4, c, yj, color="muted", sw=1.4)
    s.line(cxs[0], yj, cxs[2], yj, color="muted", sw=1.4)
    s.arrow(ax, yj, ax, Y0 - 4, color="muted", sw=1.4)
    s.text(ax + 8, (yj + Y0) / 2 + 6, w["tg_topics"], size=SEC, color="muted", anchor="start")
    TX, TY, TW, TH = 420, Y0 + ch / 2 - 30, MR - 420, 60
    s.rect(TX, TY, TW, TH, fill="green", stroke="green", rx=7, sw=1.2)
    s.text(TX + TW / 2, TY + 25, w["tg_target"][0], size=HEAD, color="white", bold=True)
    s.text(TX + TW / 2, TY + 43, w["tg_target"][1], size=BODY, color="white")
    s.arrow(X0 + MW + 4, Y0 + ch / 2, TX - 4, Y0 + ch / 2, color="muted", sw=1.4)
    _lines(s, TX + TW / 2, TY + TH + 20, w["tg_moves"], TW - 10, size=SEC, color="muted", anchor="middle")
    return s.render()


def tool_circular(L):
    """Economía circular: the whole R-ladder, R0 to R9, each rung named with what it does; on the right what each group of rungs keeps.
    Top rungs keep the most value (Daniel: complete, every R)."""
    w = W[L]
    RH, RG, BG = 24, 4, 9                     # rung height, gap inside a group, extra gap between groups
    groups = w["tc_groups"]                   # (first, last, tone, name, what it keeps)
    X0, X1, NX, DX = 52, 452, 96, 190         # ladder from X0 to X1: badge, name column, description column
    ys, y = [], MT
    for g, (a, b, *_rest) in enumerate(groups):
        for r in range(a, b + 1):
            ys.append(y)
            y += RH + RG
        y += BG
    H = y - RG - BG + MT
    s = Svg(640, H, w["tc_desc"])
    tone_of = {r: g[2] for g in groups for r in range(g[0], g[1] + 1)}
    for r, (name, d) in enumerate(w["tc_rungs"]):
        yy, tone = ys[r], tone_of[r]
        f, st = _soft(tone)
        s.rect(X0, yy, X1 - X0, RH, fill=f, stroke=st, rx=6, sw=1)
        s.rect(X0, yy, 36, RH, fill=st, stroke=st, rx=6, sw=1)
        s.text(X0 + 18, yy + RH / 2 + 3.6, "R%d" % r, size=SEC, color="white", bold=True)
        s.text(NX - 2, yy + RH / 2 + 3.8, name, size=BODY, color=st, bold=True, anchor="start")
        s.text(DX, yy + RH / 2 + 3.5, d, size=SEC, color="fg", anchor="start")
        if text_width(d, SEC) > X1 - DX - 8 or text_width(name, BODY, True) > DX - NX - 4:
            raise ValueError("circular rung too long: R%d" % r)
    # what each group keeps: a bracket on the right of its rungs
    BX = X1 + 12
    for a, b, tone, gname, keeps in groups:
        st = _soft(tone)[1]
        y0, y1 = ys[a] + 3, ys[b] + RH - 3
        s.path("M%s,%s H%s V%s H%s" % (BX - 6, y0, BX, y1, BX - 6), color=st, sw=1.4)
        ym = (y0 + y1) / 2
        s.text(BX + 10, ym - 2, gname, size=HEAD, color=st, bold=True, anchor="start")
        s.text(BX + 10, ym + 11, keeps, size=SEC, color="muted", anchor="start")
    # the direction of the ladder: up keeps more value
    s.arrow(ML + 10, ys[-1] + RH, ML + 10, ys[0], color="muted", sw=1.4)
    s.vtext(ML + 1, (ys[0] + ys[-1] + RH) / 2, w["tc_up"], size=SEC, color="muted", bold=True)
    return s.render()


def tool_hire_to_retire(L):
    """Modelo from-hire-to-retire, as the course gives it: the five categories of strategic HR decisions (each with what it settles;
    selection and management development hang on the make-or-buy mix), set consistently, then the process they shape from planning
    to exit, inside the labour environment."""
    w = W[L]
    RH, RG = 40, 6
    X0, TX, BX, X1 = ML, ML + 30, ML + 186, 428
    ys = [MT + i * (RH + RG) for i in range(5)]
    s = Svg(640, 10, w["th_desc"])          # height set at the end
    # the five decision categories, one row each
    for i, (t, d) in enumerate(w["th_dec"]):
        y = ys[i]
        _tbox(s, X0, y, X1 - X0, RH, "purple")
        s.circle(X0 + 14, y + RH / 2, 8, tone="solid_blue", fill="purple", stroke="purple")
        s.text(X0 + 14, y + RH / 2 + 3.4, str(i + 1), size=9.5, color="white", bold=True)
        tl = wrap(t, BX - TX - 10, BODY, True)
        for k, ln in enumerate(tl):
            s.text(TX, y + RH / 2 + 4 - (len(tl) - 1) * 6.5 + k * 13, ln, size=BODY, color="purple", bold=True, anchor="start")
        dl = wrap(d, X1 - BX - 10, SEC)
        if len(dl) > 2 or len(tl) > 2:
            raise ValueError("hire-to-retire row too long: %s" % t)
        for k, ln in enumerate(dl):
            s.text(BX, y + RH / 2 + 3.5 - (len(dl) - 1) * 6.5 + k * 13, ln, size=SEC, color="fg", anchor="start")
    # make or buy: the mix behind decisions 1 and 4
    MX = X1 + 24
    my0, my1 = ys[0], ys[4] + RH
    s.rect(MX, my0, MR - MX, my1 - my0, fill="purple", stroke="purple", rx=7, sw=1.2)
    s.text((MX + MR) / 2, my0 + 22, w["th_mob"][0], size=HEAD, color="white", bold=True)
    yy = my0 + 42
    for head, body in w["th_mob"][1]:
        s.text(MX + 10, yy, head, size=SEC, color="white", bold=True, anchor="start")
        yy += 13
        for ln in wrap(body, MR - MX - 20, SEC):
            s.text(MX + 10, yy, ln, size=SEC, color="white", anchor="start")
            yy += 13
        yy += 6
    if yy > my1:
        raise ValueError("make-or-buy box overflows")
    for i in (0, 3):
        s.line(X1, ys[i] + RH / 2, MX, ys[i] + RH / 2, color="purple", sw=1.6)
    # the five set the policy of the whole process
    py = ys[4] + RH + 36
    s.arrow((X0 + X1) / 2, ys[4] + RH + 4, (X0 + X1) / 2, py - 4, color="muted", sw=1.4)
    s.text((X0 + X1) / 2 + 10, ys[4] + RH + 23, w["th_fit"], size=SEC, color="muted", anchor="start")
    # the process from hire to retire, as one chevron strip; the exit restarts planning
    st = w["th_st"]
    tw = [text_width(t, SEC, True) for t in st]
    pad = (MR - ML - sum(tw)) / len(st)
    if pad < 16:
        raise ValueError("hire-to-retire stages too wide")
    PH, N = 30, 7
    x, cxs = ML, []
    for k, (t, wd) in enumerate(zip(st, tw)):
        cw = wd + pad
        last, first = k == len(st) - 1, k == 0
        tone = "red" if last else "purple"
        f, sc = _soft(tone)
        pts = [(x, py), (x + cw - (0 if last else N / 2), py), (x + cw + (0 if last else N / 2), py + PH / 2),
               (x + cw - (0 if last else N / 2), py + PH), (x, py + PH)]
        if not first:
            pts.append((x + N, py + PH / 2))
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts) + " Z", color=sc, fill=f, sw=1.1)
        tx = x + cw / 2 + (N / 2 if not first else 0) - (0 if last else N / 4)
        s.text(tx, py + PH / 2 + 3.5, t, size=SEC, color=sc, bold=True)
        cxs.append(tx)
        x += cw + 2
    ry = py + PH + 14
    s.path("M%.1f,%s V%s H%.1f V%s" % (cxs[-1], py + PH + 3, ry, cxs[0], py + PH + 3), color="red", sw=1.3, head="end")
    s.text((cxs[0] + cxs[-1]) / 2, ry + 14, w["th_again"], size=SEC, color="red")
    s.text((ML + MR) / 2, ry + 36, w["th_env"], size=SEC, color="muted")
    s.h = ry + 36 + MT
    return s.render()


TOOLS = ["tool_platform", "tool_dbm", "tool_esg", "tool_circular", "tool_hire_to_retire"]
