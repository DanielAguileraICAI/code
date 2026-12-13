"""Unit 11, industries: the case figures and the rewritten framework figures, in English (L="en") or Spanish (L="es").
One section per industry, each with its own dict of words (W_AIR, W_LOG, ...) keyed "en" and "es". Company figures are rounded
or illustrative, as each step's case context says."""
import math

from svg import Svg, C, text_width, wrap
from bilingual.common import money, num, pct, rows


# ------------------------------------------------------------------ shared helpers
def n(L, v, dec=0):
    """1,400.5 in English, 1.400,5 in Spanish; a typographic minus."""
    t = "{:,.{}f}".format(abs(v), dec)
    if L == "es":
        t = t.replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 else "") + t


def eur(L, v, dec=0, sign=False):
    """€1,400 / 1.400 €."""
    t = n(L, abs(v), dec)
    sg = "−" if v < 0 else ("+" if sign and v > 0 else "")
    return sg + (t + " €" if L == "es" else "€" + t)


def meur(L, v, dec=0, sign=False):
    """€1,440m / 1.440 M€."""
    t = n(L, abs(v), dec)
    sg = "−" if v < 0 else ("+" if sign and v > 0 else "")
    return sg + (t + " M€" if L == "es" else "€" + t + "m")


def beur(L, v, dec=1):
    """€13.9bn / 13,9 mil M€."""
    t = n(L, v, dec)
    return t + " mil M€" if L == "es" else "€" + t + "bn"


def usd(L, v, dec=0, sign=False):
    """$80 / 80 $."""
    t = n(L, abs(v), dec)
    sg = "−" if v < 0 else ("+" if sign and v > 0 else "")
    return sg + (t + " $" if L == "es" else "$" + t)


def hseg(s, x, y, w, h, parts, size=10, total=None):
    """Horizontal stacked bar. parts = [(label, value, colour)]; a label is drawn inside only if it fits. Returns the x edges."""
    total = total or sum(p[1] for p in parts)
    cx, edges = x, [x]
    for lab, v, c in parts:
        ww = w * v / total
        s.rect(cx, y, ww, h, fill=c, stroke="white", rx=0, sw=1, opacity=0.9)
        if lab and text_width(lab, size, True) + 6 < ww:
            s.text(cx + ww / 2, y + h / 2, lab, size=size, color="white", bold=True, valign="middle")
        cx += ww
        edges.append(cx)
    return edges


def vstack(s, x, base, bw, k, parts, size=10):
    """Vertical stacked bar growing up from base. parts = [(value, colour, label inside or None)]. Returns the top y of each part."""
    tops, y = [], base
    for v, c, lab in parts:
        hh = v * k
        y -= hh
        s.rect(x, y, bw, hh, fill=c, stroke="white", rx=0, sw=1, opacity=0.9)
        if lab and hh >= size + 4 and text_width(lab, size, True) + 6 < bw:
            s.text(x + bw / 2, y + hh / 2, lab, size=size, color="white", bold=True, valign="middle")
        tops.append(y)
    return tops


def brace(s, x1, x2, y, text, color="muted", size=10, up=False):
    """A bracket under (or over) a span with a label."""
    d = -6 if up else 6
    s.path("M%s,%s L%s,%s L%s,%s L%s,%s" % (x1, y, x1, y + d, x2, y + d, x2, y), color=color, sw=1.2)
    s.text((x1 + x2) / 2, y + d + (-5 if up else 14), text, size=size, color=color, bold=True)


def nrows(s, x, y, w, items, rh=40, tone="blue", size=10.5, start=1, cols=1, colgap=16):
    """Numbered rows like common.rows, but numbering from start, laid out in cols columns, and an optional tone per item:
    items = [(heading, line)] or [(heading, line, tone)]. Raises if a line would not fit."""
    cw = (w - colgap * (cols - 1)) / cols
    for i, it in enumerate(items):
        h, f = it[0], it[1]
        tn = it[2] if len(it) > 2 else tone
        xx, yy = x + (i % cols) * (cw + colgap), y + (i // cols) * rh
        if i >= cols:
            s.line(xx, yy - 6, xx + cw, yy - 6, color="light", sw=1)
        s.circle(xx + 9, yy + 8, 9, tone="solid_" + tn, text=str(start + i), size=10, bold=True)
        s.text(xx + 25, yy + 12, h, size=size, bold=True, color=tn, anchor="start")
        s.text(xx + 25, yy + 28, f, size=size, anchor="start")
        for tt in (h, f):
            if text_width(tt, size, True) > cw - 28:
                raise ValueError("row too wide: " + tt)
    return y + ((len(items) + cols - 1) // cols) * rh


# ------------------------------------------------------------------ 1 airlines: Ryanair
# Rounded, illustrative figures in the order of Ryanair's recent annual results: about 200m passengers, a load factor of about 93%,
# a fare of about €46 plus about €24 of ancillaries per passenger, cost about €57 per seat flown (fuel about €27).
W_AIR = {
    "en": dict(
        c_desc="Description: cost of one seat on a short-haul flight. A network carrier spends 95 euros, 27 of them on fuel; Ryanair 57, with the same "
               "27 of fuel. The 38-euro gap is built in four activities: cabin and fleet, turnarounds, airports, sales and overheads.",
        c_t="Cost of one seat on a short-haul flight (€, illustrative)",
        c_net="Network\ncarrier", c_ryr="Ryanair", c_fuel="fuel", c_rest="other costs", c_save="saving",
        c_steps=["one 737 type,\ndense cabin", "25-minute\nturnarounds", "secondary\nairports", "web sales,\nlean HQ"],
        c_r=[("Fuel per seat", "about **€27** for both: world prices"), ("Everything else", "€68 against €30: **−€38** a seat"),
             ("Cost per seat", "€95 against €57: **−40%**"), ("So", "fuel is **47%** of Ryanair's cost")],
        y_desc="Description: revenue per Ryanair passenger, about 70 euros: a fare of about 46 euros and about 24 euros of ancillaries, "
               "a third of the total, from bags, priority boarding and reserved seats, food on board, and commissions on car hire, hotels and insurance.",
        y_t="What one Ryanair passenger pays on average (€, rounded, illustrative)",
        y_fare="fare €46", y_anc="extras €24", y_tot="= €70 a passenger",
        y_items=["checked and\ncabin bags", "priority boarding,\nreserved seats", "food and\ndrinks on board", "car hire, hotels,\ninsurance"],
        y_items_t="Where the extras come from",
        y_r=[("Revenue per passenger", "€46 fare + €24 extras = **€70**"), ("Share of the extras", "24 / 70 = **34%** of revenue"),
             ("A year", "× about 200m passengers ≈ **€14bn**")],
        y_note="The fare is what buyers compare on search sites; the extras are bought later, one by one, out of the comparison.",
        b_desc="Description: break-even load factor as the fuel price rises from 0 to plus 40 percent. The framework's typical airline starts at "
               "82.5 percent and passes the 86 percent it sells at about plus 17 percent; Ryanair starts at about 81 percent and passes the 93 percent "
               "it sells only at about plus 30 percent.",
        b_t="Break-even load factor as the fuel price rises (illustrative)",
        b_x="fuel price change", b_typ="typical", b_ryr="Ryanair", b_sold="sold",
        b_r=[("Cushion today", "3.5 points typical, **12** at Ryanair", "blue"),
             ("Fuel +20%: typical airline", "break-even **86.6%**, above 86% sold", "red"),
             ("Fuel +20%: Ryanair", "break-even **89%**, below 93% sold", "green"),
             ("Breaking point", "typical **+17%**, Ryanair **+30%**", "blue")],
        b_note="Fuel is 47% of Ryanair's cost, so its line climbs faster, but it starts 12 points lower.",
    ),
    "es": dict(
        c_desc="Descripción: coste de un asiento en un vuelo de corto radio. Una aerolínea de red gasta 95 euros, 27 de ellos en combustible; Ryanair 57, "
               "con los mismos 27 de combustible. La diferencia de 38 euros se construye en cuatro actividades: cabina y flota, escalas, aeropuertos, "
               "ventas y estructura.",
        c_t="Coste de un asiento en un vuelo de corto radio (€, ilustrativo)",
        c_net="Aerolínea\nde red", c_ryr="Ryanair", c_fuel="combustible", c_rest="resto de costes", c_save="ahorro",
        c_steps=["un solo 737,\ncabina densa", "escalas de\n25 minutos", "aeropuertos\nsecundarios", "venta web,\nsede ligera"],
        c_r=[("Combustible por asiento", "unos **27 €** en las dos: precio mundial"), ("Todo lo demás", "68 € frente a 30 €: **−38 €** por asiento"),
             ("Coste por asiento", "95 € frente a 57 €: **−40%**"), ("Por tanto", "el combustible es el **47%** del coste")],
        y_desc="Descripción: ingreso por pasajero de Ryanair, unos 70 euros: una tarifa de unos 46 euros y unos 24 euros de ingresos complementarios, "
               "un tercio del total, que salen del equipaje, el embarque prioritario y los asientos reservados, la comida a bordo y las comisiones "
               "por alquiler de coches, hoteles y seguros.",
        y_t="Lo que paga de media un pasajero de Ryanair (€, redondeado, ilustrativo)",
        y_fare="tarifa 46 €", y_anc="extras 24 €", y_tot="= 70 € por pasajero",
        y_items=["equipaje\nfacturado y de cabina", "embarque prioritario,\nasiento reservado", "comida y\nbebida a bordo", "coches, hoteles,\nseguros"],
        y_items_t="De dónde salen los extras",
        y_r=[("Ingreso por pasajero", "46 € de tarifa + 24 € de extras = **70 €**"), ("Peso de los extras", "24 / 70 = **34%** del ingreso"),
             ("En un año", "× unos 200 M de pasajeros ≈ **14 mil M€**")],
        y_note="La tarifa es lo que se compara en los buscadores; los extras se compran después, uno a uno, fuera de la comparación.",
        b_desc="Descripción: ocupación de equilibrio a medida que el precio del combustible sube de 0 a más 40 por ciento. La aerolínea típica del "
               "marco parte del 82,5 por ciento y supera el 86 por ciento que vende con un alza de un 17 por ciento; Ryanair parte de cerca del 81 "
               "por ciento y solo supera el 93 por ciento que vende con un alza de un 30 por ciento.",
        b_t="Ocupación de equilibrio cuando sube el combustible (ilustrativo)",
        b_x="variación del precio del combustible", b_typ="típica", b_ryr="Ryanair", b_sold="vende",
        b_r=[("Colchón hoy", "3,5 puntos la típica, **12** Ryanair", "blue"),
             ("Combustible +20%: la típica", "equilibrio **86,6%**, sobre el 86%", "red"),
             ("Combustible +20%: Ryanair", "equilibrio **89%**, bajo el 93%", "green"),
             ("Punto de ruptura", "la típica **+17%**, Ryanair **+30%**", "blue")],
        b_note="El combustible es el 47% del coste de Ryanair: su línea sube más rápido, pero parte 12 puntos más abajo.",
    ),
}


def air_cost(L):
    """Ryanair: cost per seat against a network carrier, a waterfall of the four activities where the gap is built."""
    w = W_AIR[L]
    s = Svg(640, 300, w["c_desc"])
    s.text(20, 18, w["c_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 248, 2.0, 46
    xs = [30 + i * 62 for i in range(6)]
    # network carrier: fuel + rest
    vstack(s, xs[0], base, bw, k, [(27, C["orange"], None), (68, C["blue"], None)])
    s.text(xs[0] + bw / 2, base - 95 * k - 6, eur(L, 95), size=10.5, bold=True)
    s.text(xs[0] + bw / 2, base - 13.5 * k + 4, "27", size=10, color="white", bold=True)
    s.text(xs[0] + bw / 2, base - 61 * k + 4, "68", size=10, color="white", bold=True)
    lvl = 95
    for i, (v, lab) in enumerate(zip([13, 10, 9, 6], w["c_steps"])):
        x = xs[i + 1]
        top, bot = lvl, lvl - v
        s.rect(x, base - top * k, bw, v * k, fill=C["green_s"], stroke=C["green"], rx=2)
        s.text(x + bw / 2, base - top * k - 6, eur(L, -v), size=10, bold=True, color="green")
        s.line(x - 16, base - top * k, x, base - top * k, color="muted", dash=True, sw=1)
        s.text(x + bw / 2, base + 14, lab, size=9, color="muted")
        lvl = bot
    x = xs[5]
    s.line(x - 16, base - lvl * k, x, base - lvl * k, color="muted", dash=True, sw=1)
    vstack(s, x, base, bw, k, [(27, C["orange"], None), (30, C["blue"], None)])
    s.text(x + bw / 2, base - 57 * k - 6, eur(L, 57), size=10.5, bold=True)
    s.text(x + bw / 2, base - 13.5 * k + 4, "27", size=10, color="white", bold=True)
    s.text(x + bw / 2, base - 42 * k + 4, "30", size=10, color="white", bold=True)
    s.text(xs[0] + bw / 2, base + 14, w["c_net"], size=10, bold=True)
    s.text(x + bw / 2, base + 14, w["c_ryr"], size=10, bold=True)
    s.line(20, base, 390, base, color="muted")
    s.legend(30, 292, [("orange", w["c_fuel"]), ("blue", w["c_rest"]), ("green", w["c_save"])], size=10)
    nrows(s, 405, 40, 225, w["c_r"], rh=46, size=10)
    return s.render()


def air_yield(L):
    """Ryanair: revenue per passenger split into fare and ancillaries, and where the ancillaries come from."""
    w = W_AIR[L]
    s = Svg(640, 300, w["y_desc"])
    s.text(20, 18, w["y_t"], size=11.5, bold=True, anchor="start")
    x0, wb = 20, 460
    e = hseg(s, x0, 34, wb, 34, [(w["y_fare"], 46, C["blue"]), (w["y_anc"], 24, C["purple"])], size=11)
    s.text(x0 + wb + 8, 51, w["y_tot"], size=11, bold=True, anchor="start", valign="middle")
    brace(s, e[1], e[2], 74, "34%", color="purple")
    s.text(e[1] + (e[2] - e[1]) / 2, 112, w["y_items_t"], size=10.5, bold=True, color="purple")
    bw = 96
    for i, t in enumerate(w["y_items"]):
        bx = 210 + i * (bw + 8)
        s.box(bx, 122, bw, 40, t, tone="purple", size=9.5)
    nrows(s, 20, 186, 340, w["y_r"], rh=36, size=10.5)
    for i, ln in enumerate(wrap(w["y_note"], 230, 10.5)):
        s.text(390, 200 + i * 15, ln, size=10.5, color="muted", anchor="start")
    return s.render()


def air_be(L):
    """Ryanair: a sensitivity line, break-even load factor against a rise in the fuel price, for the framework's typical airline
    (CASK 6.6 c, fuel 25% of it, yield 8.0 c, 86% sold) and for Ryanair (€57 a seat, €27 of fuel, €70 a passenger, 93% sold)."""
    w = W_AIR[L]
    s = Svg(640, 300, w["b_desc"])
    s.text(20, 18, w["b_t"], size=11.5, bold=True, anchor="start")
    x0, x1, yb, yt = 62, 336, 250, 48          # plot: fuel +0% to +40%, load factor 78% to 98%

    def X(f):
        return x0 + (x1 - x0) * f / 0.40

    def Y(v):
        return yb - (yb - yt) * (v - 78) / 20.0
    for v in (80, 85, 90, 95):
        s.line(x0, Y(v), x1, Y(v), color="light", sw=1)
        s.text(x0 - 6, Y(v) + 4, "%d%%" % v, size=9.5, color="muted", anchor="end")
    for f in (0, 0.1, 0.2, 0.3, 0.4):
        s.text(X(f), yb + 15, "0" if not f else "+%d%%" % round(f * 100), size=9.5, color="muted")
    s.line(x0, yb, x1, yb, color="muted")
    s.text((x0 + x1) / 2, yb + 31, w["b_x"] + " →", size=10, color="muted")
    grey = "#8d99ab"
    lines = [(w["b_typ"], grey, lambda f: (6.6 + 1.65 * f) / 8.0 * 100, 86, 0.17),
             (w["b_ryr"], C["blue"], lambda f: (57 + 27 * f) / 70.0 * 100, 93, 0.30)]
    for lab, c, be, sold, cross in lines:
        s.line(x0, Y(sold), x1, Y(sold), color=c, sw=1.3, dash=True)
        pts = " L".join("%.1f,%.1f" % (X(f / 100.0), Y(be(f / 100.0))) for f in range(0, 41, 2))
        s.path("M" + pts, color=c, sw=2.6)
        s.circle(X(0), Y(be(0)), 3.5, fill=c, stroke=c)
        s.circle(X(cross), Y(sold), 5, fill="white", stroke=C["red"], sw=2)
        s.text(X(cross) + 7, Y(sold) + 15, "+%d%%" % round(cross * 100), size=10, color="red", bold=True, anchor="start")
        # right of the plot: the name at the end of each line and the load factor it sells on its dashed line
        s.text(x1 + 5, Y(be(0.4)) + 4, lab, size=9.5, color=c, anchor="start", bold=True)
        s.text(x1 + 5, Y(sold) + 4, "%s %d%%" % (w["b_sold"], sold), size=9.5, color=c, anchor="start")
    # where each one starts today
    s.text(x0 - 6, Y(82.5) + 4, n(L, 82.5, 1) + "%", size=9.5, color=grey, anchor="end", bold=True)
    s.text(X(0) + 8, Y(81.4) + 15, "81%", size=9.5, color="blue", anchor="start", bold=True)
    nrows(s, 420, 42, 210, w["b_r"], rh=50, size=10)
    for i, ln in enumerate(wrap(w["b_note"], 200, 10)):
        s.text(420, 248 + i * 14, ln, size=10, color="muted", anchor="start")
    return s.render()


# @@PART p1
# ------------------------------------------------------------------ 2 logistics: Amazon's own delivery network
# Stage shares of the delivery cost are the framework's typical ones; the route economics are illustrative: a route-day costs €300
# (van, driver, share of the delivery station) plus €0.30 per parcel.
W_LOG = {
    "en": dict(
        m_desc="Description: a timeline of Amazon's moves into its own delivery network. 2013: carriers miss Christmas deliveries at the peak. "
               "2014: its own sort centres. 2016: its own trailers and Amazon Air cargo planes. 2018: Delivery Service Partners, small firms that "
               "drive Amazon vans on its routes. 2019: 100,000 electric vans ordered from Rivian. 2023: the US network split into regions. Under "
               "each move, the five legs of a parcel's journey and which ones Amazon runs itself: by 2018 the warehouse, the sorting and the last "
               "mile, about 70 percent of the typical cost of a delivery, plus part of the line haul.",
        m_t="Amazon's moves into its own delivery network",
        m_ev=[("2013", "Christmas peak", "carriers miss deliveries", "red"),
              ("2014", "Sort centres", "it sorts its own parcels", "blue"),
              ("2016", "Trailers, Amazon Air", "own line haul; peaks still bought", "purple"),
              ("2018", "Delivery partners", "small firms drive Amazon vans", "blue"),
              ("2019", "Rivian vans", "100,000 electric vans ordered", "green"),
              ("2023", "Regional network", "US split into regions: shorter trips", "blue")],
        m_pct=["10%", "25%", "25% +", "70% +", "70% +", "70% +"],
        m_sq="Each square, left to right: first mile, line haul, sorting, warehouse, last mile",
        m_key=[("solid_blue", "run by Amazon"), ("blue", "own + bought"), ("white", "bought")],
        m_pl="share of the typical delivery cost run in-house (+ = part of the line haul)",
        m_r=[("Integrate", "warehouse, sorting, last mile: ≈ **70%** of the cost"),
             ("Keep it flexible", "partner firms drive; first mile and peaks bought")],
        d_desc="Description: cost per parcel on one delivery route that costs 300 euros a day plus 30 cents a parcel. A scattered route with "
               "120 parcels costs 2.80 euros a parcel, a denser route with 200 parcels 1.80, and a route with locker stops and 300 parcels 1.30.",
        d_t="Cost per parcel on one delivery route (€, illustrative)",
        d_fix="route-day €300 / parcels", d_var="€0.30 per parcel",
        d_bars=["scattered\n120 parcels", "denser\n200 parcels", "+ locker stops\n300 parcels"],
        d_r=[("A route-day costs", "**€300**: van, driver, station (fixed)"), ("Per parcel", "€300 / parcels + €0.30"),
             ("Denser route", "120 → 300 parcels: **€2.80 → €1.30**"), ("Amazon's levers", "regional network, lockers, volume")],
    ),
    "es": dict(
        m_desc="Descripción: cronología de los pasos de Amazon hacia su propia red de reparto. 2013: los transportistas no entregan a tiempo en el "
               "pico de Navidad. 2014: sus propios centros de clasificación. 2016: sus propios remolques y los aviones de carga de Amazon Air. 2018: "
               "empresas colaboradoras de reparto, pymes que conducen furgonetas de Amazon en sus rutas. 2019: 100.000 furgonetas eléctricas "
               "encargadas a Rivian. 2023: la red de EE. UU. dividida en regiones. Bajo cada paso, las cinco etapas del recorrido de un paquete y "
               "cuáles hace Amazon: desde 2018 el almacén, la clasificación y la última milla, cerca del 70 por ciento del coste típico de una "
               "entrega, más parte del largo recorrido.",
        m_t="Los pasos de Amazon hacia su propia red de reparto",
        m_ev=[("2013", "Pico de Navidad", "los transportistas no llegan", "red"),
              ("2014", "Clasificación propia", "clasifica sus propios paquetes", "blue"),
              ("2016", "Remolques, Amazon Air", "largo recorrido propio; los picos, comprados", "purple"),
              ("2018", "Empresas de reparto", "pymes conducen furgonetas de Amazon", "blue"),
              ("2019", "Furgonetas Rivian", "100.000 eléctricas encargadas", "green"),
              ("2023", "Red regional", "EE. UU. en regiones: viajes más cortos", "blue")],
        m_pct=["10%", "25%", "25% +", "70% +", "70% +", "70% +"],
        m_sq="Cada cuadro, de izquierda a derecha: primera milla, largo recorrido, clasificación, almacén, última milla",
        m_key=[("solid_blue", "lo hace Amazon"), ("blue", "propio + comprado"), ("white", "comprado")],
        m_pl="parte del coste típico de una entrega hecha en casa (+ = parte del largo recorrido)",
        m_r=[("Integrar", "almacén, clasificación, última milla: ≈ **70%** del coste"),
             ("Mantener flexibilidad", "conducen socios; primera milla y picos, comprados")],
        d_desc="Descripción: coste por paquete en una ruta de reparto que cuesta 300 euros al día más 30 céntimos por paquete. Una ruta dispersa con "
               "120 paquetes cuesta 2,80 euros por paquete, una más densa con 200 paquetes 1,80 y una ruta con paradas en taquillas y 300 paquetes 1,30.",
        d_t="Coste por paquete en una ruta de reparto (€, ilustrativo)",
        d_fix="300 € de ruta al día / paquetes", d_var="0,30 € por paquete",
        d_bars=["dispersa\n120 paquetes", "más densa\n200 paquetes", "+ taquillas\n300 paquetes"],
        d_r=[("Una ruta al día cuesta", "**300 €**: furgoneta, conductor, estación (fijo)"), ("Por paquete", "300 € / paquetes + 0,30 €"),
             ("Ruta más densa", "de 120 a 300 paquetes: **2,80 € → 1,30 €**"), ("Palancas de Amazon", "red regional, taquillas, volumen")],
    ),
}


LOG_LEGS = [  # who runs each leg after each move: first mile, line haul, sorting, warehouse, last mile (2 own, 1 own + bought, 0 bought)
    [0, 0, 0, 2, 0], [0, 0, 2, 2, 0], [0, 1, 2, 2, 0], [0, 1, 2, 2, 2], [0, 1, 2, 2, 2], [0, 1, 2, 2, 2]]


def _leg_sq(s, x, y, state, k=14):
    """One leg as a small square: solid (run by Amazon), half (own + bought) or empty (bought)."""
    if state == 2:
        s.rect(x, y, k, k, fill=C["blue"], stroke=C["blue"], rx=2)
    elif state == 1:
        s.rect(x, y, k, k, fill=C["blue_s"], stroke=C["blue"], rx=2)
        s.polygon([(x, y + k), (x + k, y), (x + k, y + k)], fill=C["blue"], stroke=C["blue"], sw=0.6)
    else:
        s.rect(x, y, k, k, fill="white", stroke=C["line"], rx=2)


def lg_make(L):
    """Amazon: a timeline of its moves into its own delivery network, with the legs of a parcel's journey it runs after each move."""
    w = W_LOG[L]
    s = Svg(640, 300, w["m_desc"])
    s.text(20, 18, w["m_t"], size=11.5, bold=True, anchor="start")
    bw, gap, x0 = 94, 7.2, 20
    xs = [x0 + i * (bw + gap) for i in range(6)]
    s.line(x0, 52, x0 + 6 * bw + 5 * gap, 52, color="muted", sw=1.6)
    for i, ((yr, t, b, tone), x) in enumerate(zip(w["m_ev"], xs)):
        cx = x + bw / 2
        s.text(cx, 42, yr, size=12, bold=True, color=tone)
        s.circle(cx, 52, 5, fill=C[tone], stroke=C[tone])
        s.box(x, 64, bw, 80, b, title=t, tone=tone, size=9.5, title_size=10.5)
        for j, st in enumerate(LOG_LEGS[i]):
            _leg_sq(s, x + 6 + j * 17, 154, st)
        s.text(cx, 186, w["m_pct"][i], size=10.5, bold=True, color="blue" if i >= 3 else "fg")
    s.text(x0, 206, w["m_pl"], size=9.5, color="muted", anchor="start")
    s.text(x0, 222, w["m_sq"], size=9.5, color="muted", anchor="start")
    kx = x0
    for tone, lab in w["m_key"]:
        _leg_sq(s, kx, 230, {"solid_blue": 2, "blue": 1, "white": 0}[tone], k=11)
        s.text(kx + 15, 240, lab, size=9.5, color="muted", anchor="start")
        kx += 15 + text_width(lab, 9.5) + 16
    nrows(s, 20, 256, 600, w["m_r"], rh=40, cols=2, size=10)
    return s.render()


def lg_density(L):
    """Amazon: cost per parcel on one delivery route as the route gets denser (fixed route-day spread over more parcels)."""
    w = W_LOG[L]
    s = Svg(640, 300, w["d_desc"])
    s.text(20, 18, w["d_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 236, 62, 58
    for i, (p, lab) in enumerate(zip([120, 200, 300], w["d_bars"])):
        x = 40 + i * 110
        fx = 300.0 / p
        vstack(s, x, base, bw, k, [(0.30, C["orange"], None), (fx, C["blue"], None)])
        s.text(x + bw / 2, base - (fx + 0.3) * k - 6, eur(L, fx + 0.3, 2), size=11, bold=True, color="red" if i == 0 else "green" if i == 2 else "fg")
        s.text(x + bw / 2, base - (0.3 + fx / 2) * k + 4, eur(L, fx, 2), size=10, color="white", bold=True)
        s.text(x + bw / 2, base + 14, lab, size=9.5, color="muted")
    s.line(25, base, 350, base, color="muted")
    s.legend(30, 292, [("blue", w["d_fix"]), ("orange", w["d_var"])], size=9.5)
    nrows(s, 372, 40, 258, w["d_r"], rh=50, size=10)
    return s.render()


# ------------------------------------------------------------------ 3 banking: BBVA
# Bridge: worked example 3 as an illustrative Spanish loan book. Revenue per €100: approximate, rounded from BBVA's recent results.
# Spain against Mexico per €100 of loans: illustrative, direction from the public data (wider spread and higher cost of risk in Mexico).
W_BNK = {
    "en": dict(
        r_desc="Description: a bridge of profit before tax for an illustrative Spanish loan book after ECB rate cuts: 700 million euros, minus 280 "
               "because loans reprice from 4.5 to 3.8 percent, plus 108 because deposits reprice from 1.0 to 0.7 percent, leaves 528 million, 25 percent less.",
        r_t="Profit before tax of an illustrative €40bn Spanish book (€m)",
        r_cols=["profit\nbefore", "loans\n4.5% → 3.8%", "deposits\n1.0% → 0.7%", "profit\nafter"],
        r_r=[("NII before", "40,000 × 4.5% − 36,000 × 1.0% = **€1,440m**"), ("NII after", "40,000 × 3.8% − 36,000 × 0.7% = **€1,268m**"),
             ("Profit", "€700m → €528m: **−25%**"), ("Cost-to-income", "50% → **54.7%**, same costs")],
        h_desc="Description: BBVA's cost-to-income ratio, about 40 percent, against about 50 percent at a typical retail bank, and three things "
               "that keep it low: most retail sales made in the app and on the web, branches closed in Spain as customers moved to the app, and "
               "Mexico's wide spreads that lift revenue over the cost base. Ten points less are 10 euros more profit per 100 euros of revenue.",
        h_t="BBVA's cost-to-income and what keeps it low (approximate)",
        h_dr=[("Digital sales", "most retail sales made in the app and on the web"),
              ("Fewer branches", "closures in Spain as customers moved to the app"),
              ("Mexico's revenue", "wide spreads lift revenue over the cost base")],
        h_big="≈ 40%", h_bigl="cost-to-income", h_typn="≈ 50%", h_typl="typical\nretail bank",
        h_cmp="Operating costs per €100 of revenue", h_bars=["BBVA", "typical bank"],
        h_gain="+€10 of profit\nper €100 of revenue",
        m_desc="Description: per 100 euros of loans, illustrative. Spain: interest 4.0, of which deposits 1.0, costs 1.2, credit losses 0.3, profit 1.5. "
               "Mexico: interest 13.0, of which deposits 5.0, costs 2.8, credit losses 3.0, profit 2.2.",
        m_t="Per €100 of loans a year (€, illustrative)",
        m_cty=["Spain", "Mexico"], m_seg=["deposits", "costs", "credit losses", "profit"], m_int="interest",
        m_r=[("NII (the spread)", "Spain **3.0**, Mexico **8.0**: 2.7×"), ("Credit losses", "0.3 against **3.0**: 10×"),
             ("Profit before tax", "1.5 against **2.2**: only 1.5×"), ("So", "the spread **pays for the risk**")],
    ),
    "es": dict(
        r_desc="Descripción: puente del beneficio antes de impuestos de una cartera española ilustrativa tras las bajadas de tipos del BCE: 700 "
               "millones de euros, menos 280 porque los préstamos pasan del 4,5 al 3,8 por ciento, más 108 porque los depósitos pasan del 1,0 al "
               "0,7 por ciento, dejan 528 millones, un 25 por ciento menos.",
        r_t="Beneficio antes de impuestos de una cartera española de 40.000 M€ (M€)",
        r_cols=["beneficio\nantes", "préstamos\n4,5% → 3,8%", "depósitos\n1,0% → 0,7%", "beneficio\ndespués"],
        r_r=[("Margen de intereses antes", "40.000 × 4,5% − 36.000 × 1,0% = **1.440 M€**"),
             ("Margen de intereses después", "40.000 × 3,8% − 36.000 × 0,7% = **1.268 M€**"),
             ("Beneficio", "700 M€ → 528 M€: **−25%**"), ("Ratio de eficiencia", "50% → **54,7%**, mismos costes")],
        h_desc="Descripción: el ratio de eficiencia de BBVA, cerca del 40 por ciento, frente a cerca del 50 por ciento en un banco minorista típico, "
               "y tres cosas que lo mantienen bajo: la mayoría de las ventas minoristas se hacen en la app y la web, se cerraron oficinas en España "
               "al pasar los clientes a la app, y los amplios diferenciales de México suben los ingresos sobre la misma base de costes. Diez puntos "
               "menos son 10 euros más de beneficio por cada 100 euros de ingresos.",
        h_t="El ratio de eficiencia de BBVA y lo que lo mantiene bajo (aprox.)",
        h_dr=[("Ventas digitales", "la mayoría de las ventas minoristas, en la app y la web"),
              ("Menos oficinas", "cierres en España al pasar los clientes a la app"),
              ("Ingresos de México", "diferenciales amplios suben los ingresos sobre los costes")],
        h_big="≈ 40%", h_bigl="ratio de eficiencia", h_typn="≈ 50%", h_typl="banco minorista\ntípico",
        h_cmp="Costes operativos por cada 100 € de ingresos", h_bars=["BBVA", "banco típico"],
        h_gain="+10 € de beneficio\npor cada 100 € de ingresos",
        m_desc="Descripción: por cada 100 euros de préstamos, ilustrativo. España: intereses 4,0, de los que depósitos 1,0, costes 1,2, pérdidas "
               "crediticias 0,3 y beneficio 1,5. México: intereses 13,0, de los que depósitos 5,0, costes 2,8, pérdidas crediticias 3,0 y beneficio 2,2.",
        m_t="Por cada 100 € de préstamos al año (€, ilustrativo)",
        m_cty=["España", "México"], m_seg=["depósitos", "costes", "pérdidas crediticias", "beneficio"], m_int="intereses",
        m_r=[("Margen de intereses", "España **3,0**, México **8,0**: 2,7×"), ("Pérdidas crediticias", "0,3 frente a **3,0**: 10×"),
             ("Beneficio antes de impuestos", "1,5 frente a **2,2**: solo 1,5×"), ("Por tanto", "el diferencial **paga el riesgo**")],
    ),
}


def bk_rates(L):
    """BBVA in Spain: worked example 3 as a profit bridge after ECB rate cuts (illustrative book)."""
    w = W_BNK[L]
    s = Svg(640, 300, w["r_desc"])
    s.text(20, 18, w["r_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 236, 0.26, 54
    xs = [30 + i * 76 for i in range(4)]
    s.rect(xs[0], base - 700 * k, bw, 700 * k, fill=C["blue"], stroke=C["blue"], rx=2, opacity=0.9)
    s.text(xs[0] + bw / 2, base - 700 * k - 6, n(L, 700), size=10.5, bold=True)
    s.rect(xs[1], base - 700 * k, bw, 280 * k, fill=C["red"], stroke=C["red"], rx=2, opacity=0.9)
    s.text(xs[1] + bw / 2, base - 700 * k - 6, n(L, -280), size=10.5, bold=True, color="red")
    s.rect(xs[2], base - 528 * k, bw, 108 * k, fill=C["green"], stroke=C["green"], rx=2, opacity=0.9)
    s.text(xs[2] + bw / 2, base - 528 * k - 6, "+" + n(L, 108), size=10.5, bold=True, color="green")
    s.rect(xs[3], base - 528 * k, bw, 528 * k, fill=C["blue"], stroke=C["blue"], rx=2, opacity=0.9)
    s.text(xs[3] + bw / 2, base - 528 * k - 6, n(L, 528), size=10.5, bold=True)
    for a, b, v in [(0, 1, 700), (1, 2, 420), (2, 3, 528)]:
        s.line(xs[a] + bw, base - v * k, xs[b], base - v * k, color="muted", dash=True, sw=1)
    for x, lab in zip(xs, w["r_cols"]):
        s.text(x + bw / 2, base + 14, lab, size=9.5, color="muted")
    s.line(20, base, 330, base, color="muted")
    nrows(s, 345, 40, 285, w["r_r"], rh=52, size=9.5)
    return s.render()


def bk_hundred(L):
    """BBVA: one big number, its cost-to-income ratio, with the three drivers that keep it low, and against the typical retail bank."""
    w = W_BNK[L]
    s = Svg(640, 300, w["h_desc"])
    s.text(20, 18, w["h_t"], size=11.5, bold=True, anchor="start")
    bx, by, bw_, bh = 330, 58, 150, 112          # the big number
    for i, (t, b) in enumerate(w["h_dr"]):
        y = 32 + i * 56
        s.box(20, y, 236, 48, b, title=t, tone="blue", size=10, title_size=10.5)
        s.arrow(258, y + 24, bx - 4, by + 28 + i * 28, color="blue", sw=1.4)
    s.rect(bx, by, bw_, bh, fill=C["blue"], stroke=C["blue"], rx=10)
    s.text(bx + bw_ / 2, by + 58, w["h_big"], size=38, bold=True, color="white")
    s.text(bx + bw_ / 2, by + 86, w["h_bigl"], size=12, bold=True, color="white")
    s.text(560, by + 52, w["h_typn"], size=24, bold=True, color="muted")
    s.text(560, by + 74, w["h_typl"], size=10, color="muted")
    s.text(500, by + 58, "vs", size=11, color="muted")
    # the comparison: operating costs per €100 of revenue
    s.text(20, 214, w["h_cmp"], size=10.5, bold=True, anchor="start")
    x0, k = 120, 7.0
    for j, (lab, v, c) in enumerate([(w["h_bars"][0], 40, C["blue"]), (w["h_bars"][1], 50, "#8d99ab")]):
        y = 224 + j * 28
        s.text(x0 - 8, y + 14, lab, size=10, bold=j == 0, anchor="end")
        s.rect(x0, y, v * k, 20, fill=c, stroke=c, rx=2, opacity=0.9)
        s.text(x0 + v * k - 6, y + 14, eur(L, v), size=10.5, bold=True, anchor="end", color="white")
    s.rect(x0 + 40 * k, 224, 10 * k, 20, fill=C["green_s"], stroke=C["green"], rx=2, dash=True)
    s.text(x0 + 50 * k + 12, 248, w["h_gain"], size=10, bold=True, color="green", anchor="start", valign="middle")
    return s.render()


def bk_mexico(L):
    """BBVA: per €100 of loans in Spain and in Mexico, the spread against the cost of risk (illustrative)."""
    w = W_BNK[L]
    s = Svg(640, 300, w["m_desc"])
    s.text(20, 18, w["m_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 262, 16, 60
    cols = [C["light"], C["blue"], C["red"], C["green"]]
    data = [[1.0, 1.2, 0.3, 1.5], [5.0, 2.8, 3.0, 2.2]]
    for j, vals in enumerate(data):
        x = 70 + j * 150
        tops = vstack(s, x, base, bw, k, [(v, c, None) for v, c in zip(vals, cols)])
        tot = sum(vals)
        s.text(x + bw / 2, base - tot * k - 6, "%s %s" % (w["m_int"], n(L, tot, 1)), size=10.5, bold=True)
        s.text(x + bw / 2, base + 14, w["m_cty"][j], size=10.5, bold=True)
        prev = base
        for v, t, c in zip(vals, tops, ["muted", "blue", "red", "green"]):
            mid = (prev + t) / 2
            if j == 1 or v >= 1.0:
                s.text(x + bw + 6, mid + 4, n(L, v, 1), size=10, bold=True, color=c, anchor="start")
            prev = t
    # Spain's thin segments labelled on the left
    s.text(64, base - 2.35 * k + 4, n(L, 0.3, 1), size=10, bold=True, color="red", anchor="end")
    s.line(40, base, 300, base, color="muted")
    s.legend(318, 292, [("grey", w["m_seg"][0]), ("blue", w["m_seg"][1]), ("red", w["m_seg"][2]), ("green", w["m_seg"][3])], size=9.5, gap=8)
    nrows(s, 330, 40, 290, [(a, b, "red" if i == 1 else "green" if i == 3 else "blue") for i, (a, b) in enumerate(w["m_r"])], rh=50, size=10)
    return s.render()


# ------------------------------------------------------------------ 4 insurance: Mapfre
# Worked example 2's figures used as an illustrative Mapfre non-life book in one country: premiums €800m, claims €536m, commissions and
# reinsurance €80m, staff, IT and administration €144m, a float of €1,200m earning 3%.
W_INS = {
    "en": dict(
        c_desc="Description: the combined ratio of the illustrative Mapfre book quarter by quarter. Claim costs rise 8 percent over a year while "
               "premiums stay at last year's price, so the combined ratio climbs from 95 to about 100 percent; premiums then rise 6 percent as "
               "policies renew and bring it back to about 95 percent.",
        c_t="Combined ratio of the illustrative book, quarter by quarter (%)",
        c_q="Q%d", c_up="claim costs +8% in a year", c_down="premiums +6% at renewal", c_zone="underwriting loss",
        c_r=[("Claims first", "repair costs +8%: loss ratio 67% → **72%**", "red"),
             ("Premiums later", "repriced only at renewal: **a year's lag**", "orange"),
             ("Worst quarter", "combined ratio **100.4%**: no profit", "red"),
             ("After +6% at renewal", "back to **94.7%**", "green")],
        f_desc="Description: two bars for the same illustrative Mapfre book. Revenue 836 million euros: premiums 800 and investment income 36, "
               "4 percent. Profit 76 million: underwriting 40 and investment income on the float 36, 47 percent.",
        f_t="The same book: revenue and profit, split (€m)",
        f_rev="Revenue €836m", f_prof="Profit €76m", f_prem="premiums €800m", f_inv="float", f_uw="underwriting €40m", f_inv2="float €36m",
        f_r=[("Underwriting", "800 − 536 − 224 = **€40m**"), ("Float", "€1,200m × 3% = **€36m**"),
             ("Profit", "40 + 36 = **€76m**, 9.5% of premiums")],
        f_note="Investment income is 4% of revenue but 47% of profit: the float is the second engine.",
        p_desc="Description: the same book when a rival forces a 5 percent cut in premiums with the same claims and costs. Premiums fall from 800 to "
               "760 million euros, the combined ratio rises from 95 to 100 percent, the underwriting result falls from 40 to zero and profit from 76 to 36.",
        p_t="Premiums −5% with the same claims and costs (€m)",
        p_cols=["today", "premiums −5%"], p_seg=["claims 536", "costs 224"],
        p_r=[("Premiums", "800 → **€760m**"), ("Combined ratio", "(536 + 224) / 760 = **100%**"),
             ("Profit", "€76m → **€36m** (−53%)"), ("Better", "price by risk, cut the expense ratio")],
        p_cr="combined", p_uw="underwriting",
    ),
    "es": dict(
        c_desc="Descripción: el ratio combinado de la cartera ilustrativa de Mapfre, trimestre a trimestre. El coste de los siniestros sube un 8 "
               "por ciento en un año mientras las primas siguen al precio del año anterior, así que el ratio combinado sube del 95 a cerca del 100 "
               "por ciento; después las primas suben un 6 por ciento al renovarse las pólizas y lo devuelven a cerca del 95 por ciento.",
        c_t="Ratio combinado de la cartera ilustrativa, trimestre a trimestre (%)",
        c_q="T%d", c_up="siniestros +8% en un año", c_down="primas +6% al renovar", c_zone="pérdida técnica",
        c_r=[("Primero los siniestros", "reparaciones +8%: siniestralidad **72%**", "red"),
             ("Después las primas", "se revisan al renovar: **un año de retraso**", "orange"),
             ("Peor trimestre", "ratio combinado **100,4%**: sin beneficio", "red"),
             ("Tras el +6% al renovar", "vuelve al **94,7%**", "green")],
        f_desc="Descripción: dos barras de la misma cartera ilustrativa de Mapfre. Ingresos de 836 millones de euros: primas 800 e ingresos "
               "financieros 36, un 4 por ciento. Beneficio de 76 millones: resultado técnico 40 e ingresos financieros del float 36, un 47 por ciento.",
        f_t="La misma cartera: ingresos y beneficio, desglosados (M€)",
        f_rev="Ingresos 836 M€", f_prof="Beneficio 76 M€", f_prem="primas 800 M€", f_inv="float", f_uw="técnico 40 M€", f_inv2="float 36 M€",
        f_r=[("Resultado técnico", "800 − 536 − 224 = **40 M€**"), ("Float", "1.200 M€ × 3% = **36 M€**"),
             ("Beneficio", "40 + 36 = **76 M€**, 9,5% de las primas")],
        f_note="Los ingresos financieros son el 4% de los ingresos pero el 47% del beneficio: el float es el segundo motor.",
        p_desc="Descripción: la misma cartera cuando un rival obliga a bajar las primas un 5 por ciento con los mismos siniestros y costes. Las primas "
               "bajan de 800 a 760 millones de euros, el ratio combinado sube del 95 al 100 por ciento, el resultado técnico cae de 40 a cero y el "
               "beneficio de 76 a 36.",
        p_t="Primas −5% con los mismos siniestros y costes (M€)",
        p_cols=["hoy", "primas −5%"], p_seg=["siniestros 536", "costes 224"],
        p_r=[("Primas", "800 → **760 M€**"), ("Ratio combinado", "(536 + 224) / 760 = **100%**"),
             ("Beneficio", "76 M€ → **36 M€** (−53%)"), ("Mejor", "precio por riesgo, bajar el ratio de gastos")],
        p_cr="combinado", p_uw="técnico",
    ),
}


def ins_ratio(L):
    """Mapfre: the combined ratio quarter by quarter when claim costs rise 8% in a year and premiums are repriced only at renewal,
    then rise 6% (worked example 2's book: claims 67, costs 28 per 100 of premium; costs held flat)."""
    w = W_INS[L]
    s = Svg(640, 300, w["c_desc"])
    s.text(20, 18, w["c_t"], size=11.5, bold=True, anchor="start")
    claims = [1.00, 1.02, 1.04, 1.06, 1.08, 1.08, 1.08, 1.08]
    prem = [1.00, 1.00, 1.00, 1.00, 1.00, 1.02, 1.04, 1.06]
    cr = [(0.67 * c + 0.28) / p * 100 for c, p in zip(claims, prem)]
    x0, x1, yb, yt = 58, 358, 230, 44           # 8 quarters; 92% to 102%

    def X(i):
        return x0 + (x1 - x0) * i / 7.0

    def Y(v):
        return yb - (yb - yt) * (v - 92) / 10.0
    s.rect(x0, yt, x1 - x0, Y(100) - yt, fill=C["red_s"], stroke="none", rx=0)
    s.text(x1 - 4, yt + 14, w["c_zone"], size=9.5, color="red", anchor="end", bold=True)
    for v in (92, 94, 96, 98, 100, 102):
        s.line(x0, Y(v), x1, Y(v), color="red" if v == 100 else "light", sw=1.4 if v == 100 else 1, dash=v == 100)
        s.text(x0 - 6, Y(v) + 4, "%d%%" % v, size=9.5, color="red" if v == 100 else "muted", anchor="end", bold=v == 100)
    s.line(x0, yb, x1, yb, color="muted")
    for i in range(8):
        s.text(X(i), yb + 15, w["c_q"] % (i + 1), size=9.5, color="muted")
    s.path("M" + " L".join("%.1f,%.1f" % (X(i), Y(v)) for i, v in enumerate(cr)), color=C["blue"], sw=2.6)
    for i, v in enumerate(cr):
        hi = v > 100
        s.circle(X(i), Y(v), 4.5 if hi else 3.5, fill=C["red"] if hi else C["blue"], stroke=C["red"] if hi else C["blue"])
        if i in (0, 4, 7):
            dx, anc = {0: (6, "start"), 4: (0, "middle"), 7: (-6, "end")}[i]
            s.text(X(i) + dx, Y(v) - 10 if i == 4 else Y(v) + 17, n(L, v, 1) + "%", size=10, bold=True, anchor=anc,
                   color="red" if hi else "blue")
    # the two phases under the axis
    s.arrow(X(0), yb + 32, X(4), yb + 32, color="red", sw=1.6)
    s.text((X(0) + X(4)) / 2, yb + 48, w["c_up"], size=9.5, color="red", bold=True)
    s.arrow(X(4), yb + 32, X(7), yb + 32, color="green", sw=1.6)
    s.text((X(4) + X(7)) / 2, yb + 48, w["c_down"], size=9.5, color="green", bold=True)
    nrows(s, 385, 42, 240, w["c_r"], rh=54, size=10)
    return s.render()


def ins_float(L):
    """Mapfre: the same book's revenue and profit split into underwriting and investment income on the float (worked example 2)."""
    w = W_INS[L]
    s = Svg(640, 300, w["f_desc"])
    s.text(20, 18, w["f_t"], size=11.5, bold=True, anchor="start")
    x0, wb = 130, 490
    s.text(x0 - 10, 52, w["f_rev"], size=10.5, bold=True, anchor="end", valign="middle")
    hseg(s, x0, 36, wb, 32, [(w["f_prem"], 800, C["blue"]), ("", 36, C["green"])], size=10.5)
    s.text(x0 + wb, 82, "%s 4%%" % w["f_inv"], size=10, bold=True, color="green", anchor="end")
    s.text(x0 - 10, 118, w["f_prof"], size=10.5, bold=True, anchor="end", valign="middle")
    hseg(s, x0, 102, wb, 32, [(w["f_uw"], 40, C["blue"]), (w["f_inv2"], 36, C["green"])], size=10.5)
    s.text(x0 + wb, 148, "%s 47%%" % w["f_inv"], size=10, bold=True, color="green", anchor="end")
    nrows(s, 20, 172, 340, w["f_r"], rh=40, size=10.5)
    for i, ln in enumerate(wrap(w["f_note"], 230, 10.5)):
        s.text(390, 190 + i * 15, ln, size=10.5, color="muted", anchor="start")
    return s.render()


def ins_war(L):
    """Mapfre: a 5% price war on the same book takes the combined ratio to 100% and halves profit (worked example 2 c)."""
    w = W_INS[L]
    s = Svg(640, 300, w["p_desc"])
    s.text(20, 18, w["p_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 236, 0.24, 80
    for j, (prem, lab) in enumerate(zip([800, 760], w["p_cols"])):
        x = 60 + j * 160
        s.rect(x - 6, base - prem * k, bw + 12, prem * k, fill="none", stroke=C["fg"], rx=2, sw=1.4, dash=True)
        vstack(s, x, base, bw, k, [(536, C["red"], None), (224, C["blue"], None)] + ([(40, C["green"], None)] if j == 0 else []))
        s.text(x + bw / 2, base - prem * k - 8, meur(L, prem), size=10.5, bold=True)
        s.text(x + bw / 2, base - 268 * k + 4, w["p_seg"][0], size=9.5, color="white", bold=True)
        s.text(x + bw / 2, base - 648 * k + 4, w["p_seg"][1], size=9.5, color="white", bold=True)
        if j == 0:
            s.text(x + bw + 10, base - 780 * k + 4, "40", size=10, bold=True, color="green", anchor="start")
        s.text(x + bw / 2, base + 14, lab, size=10, bold=True)
        cr = 95 if j == 0 else 100
        s.text(x + bw / 2, base + 30, "%s %d%%" % (w["p_cr"], cr), size=10, bold=True, color="red" if j else "fg")
        s.text(x + bw / 2, base + 45, "%s %s" % (w["p_uw"], meur(L, 40 if j == 0 else 0)), size=10, color="green" if j == 0 else "red")
    s.line(30, base, 330, base, color="muted")
    nrows(s, 360, 40, 270, [(a, b, "green" if i == 3 else "blue") for i, (a, b) in enumerate(w["p_r"])], rh=52, size=10)
    return s.render()


# the banking framework figure, ported from the content files' fig_banking() and cut to 336 px
W_BKF = {
    "en": dict(
        desc="Bank economics: deposits at about 1% fund loans at about 4.5%, the spread is net interest income. Waterfall per 100 of revenue: "
             "NII 70, fees 20, insurance 5, trading 5, costs minus 50, credit losses minus 15, profit 35. Right: a card payment and how its fee is split.",
        dep=("Depositors", "savers, companies"), bank=("Bank", "keeps the spread:\n4.5 − 1.0 = 3.5 points"), bor=("Borrowers", "mortgages, consumer, firms"),
        a_dep="€ deposits", a_loan="€ loans", i_loan="interest ≈ 4.5%", i_dep="interest ≈ 1%",
        nii="net interest income (NII) = loans × 4.5% − deposits × 1%",
        wf_t="Per €100 of revenue (typical retail bank)", wf_k="KPIs: NIM; cost-to-income; cost of risk; ROE; CET1",
        wf=["NII", "Fees", "Insur.", "Trading", "Revenue", "Costs", "Credit\nlosses", "Profit"],
        p_t="Payments: a fee business", p_card="**Cardholder** pays €100", p_fee="merchant fee ≈ 1–2%", p_merch="**Merchant** keeps ≈ €98–99",
        p_split="fee split", p_parts=[("Issuer", "interchange"), ("Network", "scheme fee"), ("Acquirer", "margin")],
        p_cap=["EU cap on consumer-card interchange:", "0.2% debit, 0.3% credit"], p_kpi="KPI: payment volume × take rate",
    ),
    "es": dict(
        desc="Economía bancaria: los depósitos a cerca del 1% financian préstamos a cerca del 4,5%; el diferencial es el margen de intereses. "
             "Cascada por cada 100 de ingresos: margen de intereses 70, comisiones 20, seguros 5, mercados 5, costes menos 50, pérdidas "
             "crediticias menos 15, beneficio 35. A la derecha, un pago con tarjeta y cómo se reparte su comisión.",
        dep=("Depositantes", "ahorradores, empresas"), bank=("Banco", "gana el diferencial:\n4,5 − 1,0 = 3,5 puntos"),
        bor=("Prestatarios", "hipotecas, consumo, empresas"),
        a_dep="€ en depósitos", a_loan="€ en préstamos", i_loan="interés ≈ 4,5%", i_dep="interés ≈ 1%",
        nii="margen de intereses (NII) = préstamos × 4,5% − depósitos × 1%",
        wf_t="Por cada 100 € de ingresos (banca minorista típica)", wf_k="KPI: NIM; ratio de eficiencia; coste del riesgo; ROE; CET1",
        wf=["NII", "Comis.", "Seguros", "Mercados", "Ingresos", "Costes", "Pérdidas\ncrediticias", "Beneficio"],
        p_t="Pagos: un negocio de comisiones", p_card="El **titular** paga 100 €", p_fee="tasa de descuento ≈ 1–2%",
        p_merch="El **comercio** recibe ≈ 98–99 €", p_split="reparto de la tasa",
        p_parts=[("Emisor", "intercambio"), ("Red", "tasa de marca"), ("Adquirente", "margen")],
        p_cap=["Límite UE al intercambio en tarjetas", "de consumo: 0,2% débito, 0,3% crédito"], p_kpi="KPI: volumen de pagos × comisión",
    ),
}


def bk_frame(L):
    """Framework: the spread, the waterfall per €100 of revenue of a typical retail bank, and the card-payment fee split."""
    w = W_BKF[L]
    s = Svg(640, 336, w["desc"])
    s.box(20, 22, 140, 48, w["dep"][1], title=w["dep"][0], tone="grey", size=10.5)
    s.box(250, 16, 140, 60, w["bank"][1], title=w["bank"][0], tone="solid_blue", size=10.5)
    s.box(480, 22, 140, 48, w["bor"][1], title=w["bor"][0], tone="grey", size=10.5)
    s.arrow(161, 35, 249, 35, color="blue", label=w["a_dep"], lsize=10)
    s.arrow(391, 35, 479, 35, color="blue", label=w["a_loan"], lsize=10)
    s.arrow(479, 58, 391, 58, color="green", label=w["i_loan"], lsize=10, loff=(0, 14))
    s.arrow(249, 58, 161, 58, color="orange", label=w["i_dep"], lsize=10, loff=(0, 14))
    s.text(320, 94, w["nii"], size=10, color="muted")
    s.text(20, 116, w["wf_t"], size=11, bold=True, anchor="start")
    s.text(20, 131, w["wf_k"], size=10, color="muted", anchor="start")
    base, k = 300, 1.42
    vals = [(0, 70, C["blue"], "70"), (70, 90, C["blue"], "+20"), (90, 95, C["blue"], "+5"), (95, 100, C["blue"], "+5"),
            (0, 100, C["fg"], "100"), (50, 100, C["red"], "−50"), (35, 50, C["red"], "−15"), (0, 35, C["green"], "35")]
    levels = [70, 90, 95, 100, 100, 50, 35]
    for i, ((lo, hi, c, v), lab) in enumerate(zip(vals, w["wf"])):
        x = 24 + i * 49
        s.rect(x, base - hi * k, 32, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, base - hi * k - 4, v, size=10, bold=True)
        s.text(x + 16, base + 13, lab, size=9.5, color="muted")
        if i < 7:
            s.line(x + 32, base - levels[i] * k, x + 49, base - levels[i] * k, color="line", dash="2 2")
    s.line(20, base, 400, base, color="muted")
    s.text(525, 116, w["p_t"], size=11, bold=True)
    s.box(430, 126, 190, 30, w["p_card"], tone="white", size=10.5)
    s.arrow(525, 157, 525, 180, color="orange", label=w["p_fee"], loff=(-6, 4), lanchor="end", lsize=10)
    s.box(430, 181, 190, 30, w["p_merch"], tone="white", size=10.5)
    s.arrow(525, 212, 525, 233, color="orange", label=w["p_split"], loff=(-6, 4), lanchor="end", lsize=10)
    for j, (t, b) in enumerate(w["p_parts"]):
        s.box(430 + j * 64, 234, 62, 40, b, title=t, tone="orange", size=9, title_size=9.5, pad=3)
    s.text(525, 290, w["p_cap"][0], size=9.5, color="muted")
    s.text(525, 303, w["p_cap"][1], size=9.5, color="muted")
    s.text(525, 324, w["p_kpi"], size=10, color="orange", bold=True)
    return s.render()
# @@END p1


# @@PART p2
# ------------------------------------------------------------------ 5 energy: Repsol
# Framework figure ported from content/u11.py fig_energy() (shortened to 336 px). Case figures: one illustrative barrel through Repsol's
# segments, its refining margin indicator for Spain (approximate) and the two break-evens of an illustrative field ($25 cash, $50 full cycle).
W_NRG = {
    "en": dict(
        f_desc="Description: oil and gas in three segments: upstream earns the oil price minus lifting cost and swings with it; midstream earns tariffs "
               "on volume and is stable; downstream earns the refining margin. Crude is about 85% of a refinery's costs. Below: the power chain "
               "from generation to retail.",
        f_heads=["Upstream: find and extract", "Midstream: move and store", "Downstream: refine and sell"],
        f_earns=["**(oil price − lifting cost) × barrels**\ncapex-heavy, dry-well risk, price taker",
                 "**tariff × volume moved or stored**\nregulated or take-or-pay contracts",
                 "**refining margin × throughput**\n(products − crude), plus fuel stations"],
        f_cycle="profit through a price cycle",
        f_kpis=[["KPIs: break-even oil price, lifting", "cost per barrel, reserve replacement"],
                ["KPIs: throughput, utilisation,", "share of capacity under contract"],
                ["KPIs: refining margin per barrel,", "utilisation, retail volumes"]],
        f_cost_t="Downstream cost structure (typical refinery, approx.)", f_crude="crude oil 85%",
        f_leg=["energy 6%", "other opex 5%", "logistics, retail 4%"],
        f_pw=[("Power generation", "sells MWh at market price"), ("Grids (transmission, distribution)", "regulated return on assets"),
              ("Retail supply", "thin margin, customer churn")],
        b_desc="Description: one illustrative barrel through Repsol's segments at an oil price of 80 dollars. Upstream sells it at 80, pays 25 of "
               "lifting cost and 25 of field investment and keeps 30. Refining buys crude at 80, sells products at 92, spends 4 and keeps 8. The "
               "service stations buy products at 92, sell at 100 before taxes, spend 5 and keep 3.",
        b_t="One barrel through Repsol's chain at $80 oil ($ per barrel, illustrative)",
        b_heads=["Upstream: (oil price − lifting cost) × barrels", "Refining: (products − crude) × throughput",
                 "Customer (service stations): fuel margin × litres sold"],
        b_parts=[[("lifting $25", 25, "o"), ("field investment $25", 25, "o2"), ("profit $30", 30, "g")],
                 [("crude bought $80", 80, "m"), ("", 4, "o"), ("$8", 8, "g")],
                 [("products bought $92", 92, "m"), ("", 5, "o"), ("", 3, "g")]],
        b_tot=["= $80", "= $92", "= $100"],
        b_notes=["lifting is the cash cost of each barrel; the investment is the field's capex spread over its barrels",
                 "refining costs $4 + margin $8 = the $12 spread of products over crude",
                 "station costs $5 + margin $3 a barrel: a few cents a litre, earned on volume"],
        b_r=[("Profit per barrel", "**$30** upstream, **$8** refining, **$3** stations"), ("What moves it", "the crude price, the spread, the litres sold")],
        m_desc="Description: Repsol's refining margin indicator in Spain, in dollars per barrel, approximate: 5.6 in 2019, 2.0 in 2020, 2.4 in 2021, "
               "15.4 in 2022 and 11.6 in 2023. With about 0.9 million barrels a day, each dollar of margin is worth about 300 million dollars a year.",
        m_t="Refining margin, Spain ($ per barrel, approximate)",
        m_ann=["", "pandemic", "", "war in Ukraine:\ndiesel shortage", ""],
        m_r=[("Spanish refineries", "about **0.9m barrels a day**, five sites"), ("$1 of margin a barrel", "0.9m × 365 × 90% used ≈ **$300m** a year"),
             ("2021 → 2022", "+$13 a barrel ≈ **+$4bn** of margin"), ("So", "profit = **margin × throughput**", "green")],
        p_desc="Description: profit per barrel of an illustrative Repsol field against the oil price. The cash margin, oil price minus a lifting cost "
               "of 25 dollars, crosses zero at 25 dollars; the full-cycle profit, after 50 dollars of total cost, crosses zero at 50. At 40 dollars "
               "the field earns 15 in cash and loses 10 after investment; at 80 dollars it earns 55 in cash and 30 after investment.",
        p_t="Profit per barrel of an illustrative field ($)",
        p_cash="cash margin", p_full="after investment", p_x="oil price ($ a barrel)",
        p_r=[("Cash break-even $25", "lifting cost: below it, **stop pumping**", "red"),
             ("Full-cycle break-even $50", "lifting + capex: below it, **no new field**", "orange"),
             ("At $40", "+$15 cash, −$10 full cycle: **pump, do not invest**"),
             ("At $80", "**+$30** a barrel after investment: invest", "green")],
    ),
    "es": dict(
        f_desc="Descripción: petróleo y gas en tres segmentos: el upstream gana el precio del crudo menos el coste de extracción y oscila con él; el "
               "midstream cobra tarifas por volumen y es estable; el downstream gana el margen de refino. El crudo es cerca del 85% de los costes de "
               "una refinería. Debajo: la cadena eléctrica, de la generación a la comercialización.",
        f_heads=["Upstream\nexploración y producción", "Midstream\ntransporte y almacenamiento", "Downstream\nrefino y venta"],
        f_earns=["**(precio del crudo − coste de extracción) × barriles**\nmucho capex, riesgo de pozo seco, precio de mercado",
                 "**tarifa × volumen transportado o almacenado**\ncontratos regulados o take-or-pay",
                 "**margen de refino × volumen procesado**\n(productos − crudo), más las gasolineras"],
        f_cycle="beneficio en un ciclo de precios",
        f_kpis=[["KPI: precio de equilibrio del crudo,", "coste de extracción por barril,", "reposición de reservas"],
                ["KPI: volumen transportado,", "utilización, % de la capacidad", "bajo contrato"],
                ["KPI: margen de refino por barril,", "utilización, volumen minorista"]],
        f_cost_t="Estructura de costes del downstream (refinería típica, aprox.)", f_crude="crudo 85%",
        f_leg=["energía 6%", "otros gastos 5%", "logística, venta 4%"],
        f_pw=[("Generación eléctrica", "vende MWh a precio de mercado"), ("Redes (transporte y distribución)", "retribución regulada"),
              ("Comercialización", "margen estrecho, abandono de clientes")],
        b_desc="Descripción: un barril ilustrativo a través de los segmentos de Repsol con el crudo a 80 dólares. El upstream lo vende a 80, paga 25 de "
               "extracción y 25 de inversión del yacimiento y se queda 30. El refino compra el crudo a 80, vende los productos a 92, gasta 4 y se "
               "queda 8. Las estaciones de servicio compran los productos a 92, venden a 100 antes de impuestos, gastan 5 y se quedan 3.",
        b_t="Un barril por la cadena de Repsol con el crudo a 80 $ ($ por barril, ilustrativo)",
        b_heads=["Upstream: (precio del crudo − coste de extracción) × barriles", "Refino: (productos − crudo) × volumen procesado",
                 "Cliente (estaciones de servicio): margen × litros vendidos"],
        b_parts=[[("extracción 25 $", 25, "o"), ("inversión 25 $", 25, "o2"), ("beneficio 30 $", 30, "g")],
                 [("crudo comprado 80 $", 80, "m"), ("", 4, "o"), ("8 $", 8, "g")],
                 [("productos comprados 92 $", 92, "m"), ("", 5, "o"), ("", 3, "g")]],
        b_tot=["= 80 $", "= 92 $", "= 100 $"],
        b_notes=["la extracción es el coste de caja de cada barril; la inversión es el capex del yacimiento repartido entre sus barriles",
                 "costes de refino 4 $ + margen 8 $ = el diferencial de 12 $ de los productos sobre el crudo",
                 "costes de la estación 5 $ + margen 3 $ por barril: céntimos por litro, ganados con volumen"],
        b_r=[("Beneficio por barril", "**30 $** upstream, **8 $** refino, **3 $** estaciones"),
             ("Qué lo mueve", "el precio del crudo, el diferencial, los litros")],
        m_desc="Descripción: indicador de margen de refino de Repsol en España, en dólares por barril, aproximado: 5,6 en 2019, 2,0 en 2020, 2,4 en "
               "2021, 15,4 en 2022 y 11,6 en 2023. Con unos 0,9 millones de barriles al día, cada dólar de margen vale unos 300 millones de "
               "dólares al año.",
        m_t="Margen de refino en España ($ por barril, aproximado)",
        m_ann=["", "pandemia", "", "guerra de Ucrania:\nfalta de gasóleo", ""],
        m_r=[("Refinerías en España", "unos **0,9 M de barriles al día**, cinco"), ("1 $ de margen por barril", "0,9 M × 365 × 90% ≈ **300 M$** al año"),
             ("De 2021 a 2022", "+13 $ por barril ≈ **+4.000 M$** de margen"), ("Por tanto", "beneficio = **margen × volumen**", "green")],
        p_desc="Descripción: beneficio por barril de un yacimiento ilustrativo de Repsol según el precio del crudo. El margen de caja, precio menos un "
               "coste de extracción de 25 dólares, cruza el cero en 25 dólares; el beneficio de ciclo completo, tras 50 dólares de coste total, lo "
               "cruza en 50. A 40 dólares el yacimiento gana 15 en caja y pierde 10 tras la inversión; a 80 dólares gana 55 en caja y 30 tras la "
               "inversión.",
        p_t="Beneficio por barril de un yacimiento ilustrativo ($)",
        p_cash="margen de caja", p_full="tras la inversión", p_x="precio del crudo ($ por barril)",
        p_r=[("Equilibrio de caja: 25 $", "extracción: por debajo, **cerrar el pozo**", "red"),
             ("Equilibrio de ciclo completo: 50 $", "con capex: por debajo, **ningún pozo nuevo**", "orange"),
             ("A 40 $", "+15 $ caja, −10 $ ciclo: **bombear sin invertir**"),
             ("A 80 $", "**+30 $** por barril tras la inversión: invertir", "green")],
    ),
}


def nrg_frame(L):
    """Framework: the three oil and gas segments with their profit formulas, cycles and KPIs; refinery costs; the power chain."""
    w = W_NRG[L]
    s = Svg(640, 338, w["f_desc"])
    xs, bw = [20, 228, 436], 184
    cols = [C["orange"], C["blue"], C["green"]]
    lines = [[0, 14, -10, 16, -14, 6, 18, -8, 12, -16, 4, 15, -6], [12, 12, 13, 12, 12, 13, 12, 12, 13, 12, 12, 13, 12],
             [6, 10, 4, -2, 8, 12, 5, 0, 9, 11, 3, 7, 10]]
    for i, x in enumerate(xs):
        c = cols[i]
        pts = [(x, 12), (x + bw - 10, 12), (x + bw + 8, 31), (x + bw - 10, 50), (x, 50)]
        if i:
            pts.append((x + 12, 31))
        s.polygon(pts, fill=c, stroke=c)
        s.text(x + bw / 2 + (5 if i else 0), 31, w["f_heads"][i], size=10.5, color="white", bold=True, valign="middle")
        s.box(x, 60, bw, 58, w["f_earns"][i], tone="white", size=10)
        s.rect(x, 126, bw, 58, fill="grey", stroke="light", rx=5)
        s.text(x + 6, 137, w["f_cycle"], size=9, color="muted", anchor="start")
        s.line(x + 6, 164, x + bw - 6, 164, color="line", dash="3 2")
        s.path("M" + " L".join("%.1f,%.1f" % (x + 10 + j * 13.7, 164 - v) for j, v in enumerate(lines[i])), color=c, sw=1.8)
        for j, kt in enumerate(w["f_kpis"][i]):
            s.text(x + 4, 200 + j * 12, kt, size=9.5, anchor="start")
    s.text(20, 244, w["f_cost_t"], size=10.5, bold=True, anchor="start")
    hseg(s, 20, 252, 450, 22, [(w["f_crude"], 85, C["green"]), ("", 6, C["orange"]), ("", 5, C["purple"]), ("", 4, C["muted"])])
    for j, (c, t) in enumerate(zip([C["orange"], C["purple"], C["muted"]], w["f_leg"])):
        s.rect(482, 240 + j * 14, 9, 9, fill=c, stroke=c, rx=2)
        s.text(496, 248 + j * 14, t, size=9.5, anchor="start")
    for (t, b), x in zip(w["f_pw"], [20, 235, 450]):
        s.box(x, 288, 170, 46, b, title=t, tone="grey", size=10, title_size=10.5)
    s.arrow(191, 311, 234, 311, color="fg", label="MWh", lsize=10)
    s.arrow(406, 311, 449, 311, color="fg", label="MWh", lsize=10)
    return s.render()


def nrg_barrel(L):
    """Case: one illustrative barrel through Repsol's upstream, refining and service stations, with the profit each keeps."""
    w = W_NRG[L]
    s = Svg(640, 300, w["b_desc"])
    s.text(20, 18, w["b_t"], size=11.5, bold=True, anchor="start")
    col = {"o": C["orange"], "o2": "#d9824f", "g": C["green"], "m": C["muted"]}
    k = 5.4
    for i in range(3):
        y = 40 + i * 66
        s.text(20, y, w["b_heads"][i], size=10.5, bold=True, anchor="start", color=["orange", "blue", "green"][i])
        parts = [(lab, v, col[c]) for lab, v, c in w["b_parts"][i]]
        tot = sum(p[1] for p in parts)
        hseg(s, 20, y + 7, tot * k, 26, parts, size=10, total=tot)
        s.text(20 + tot * k + 6, y + 20, w["b_tot"][i], size=10.5, bold=True, anchor="start", valign="middle")
        s.text(20, y + 47, w["b_notes"][i], size=9.5, color="muted", anchor="start")
    nrows(s, 20, 240, 600, w["b_r"], rh=40, cols=2, size=10.5)
    return s.render()


def nrg_margin(L):
    """Case: Repsol's refining margin indicator in Spain by year (approximate) and what each dollar of margin is worth."""
    w = W_NRG[L]
    s = Svg(640, 300, w["m_desc"])
    s.text(20, 18, w["m_t"], size=11.5, bold=True, anchor="start")
    vals = [(2019, 5.6), (2020, 2.0), (2021, 2.4), (2022, 15.4), (2023, 11.6)]
    base, k, x0, bw, step = 262, 12.5, 48, 40, 58
    for m in (0, 5, 10, 15):
        y = base - m * k
        s.line(x0 - 6, y, x0 + 5 * step, y, color="light" if m else "muted", sw=1)
        s.text(x0 - 10, y + 4, str(m), size=9.5, color="muted", anchor="end")
    for i, ((yr, v), ann) in enumerate(zip(vals, w["m_ann"])):
        bx = x0 + 9 + i * step
        hot = v > 10
        c = C["green"] if hot else (C["red"] if v < 3 else C["blue"])
        s.rect(bx, base - v * k, bw, v * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, base - v * k - 6, n(L, v, 1), size=10.5, bold=True)
        s.text(bx + bw / 2, base + 15, str(yr), size=10, color="muted")
        if ann and hot:
            s.text(bx - 6, base - 12.5 * k, ann, size=9.5, color="green", bold=True, anchor="end")
        elif ann:
            s.text(bx + bw / 2, base - v * k - 22, ann, size=9.5, color="red", bold=True)
    nrows(s, 360, 40, 270, w["m_r"], rh=54, size=10)
    return s.render()


def nrg_field(L):
    """Case: profit per barrel of an illustrative Repsol field against the oil price, with its cash and full-cycle break-evens."""
    w = W_NRG[L]
    s = Svg(640, 300, w["p_desc"])
    s.text(20, 18, w["p_t"], size=11.5, bold=True, anchor="start")
    X = lambda p: 50 + (p - 20) * 3.5
    Y = lambda v: 160 - v * 1.6
    for v in (-25, 0, 25, 50, 75):
        s.line(X(20), Y(v), X(100), Y(v), color="muted" if v == 0 else "light", sw=1.2 if v == 0 else 1)
        s.text(X(20) - 6, Y(v) + 4, n(L, v), size=9.5, color="muted", anchor="end")
    for p in (20, 40, 60, 80, 100):
        s.text(X(p), Y(-30) + 14, n(L, p), size=9.5, color="muted")
    s.text(X(60), Y(-30) + 30, w["p_x"], size=10, color="muted")
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-5), X(100), Y(75)), color="green", sw=2.2)
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-30), X(100), Y(50)), color="blue", sw=2.2)
    s.legend(X(20), Y(-30) + 50, [("green", w["p_cash"]), ("blue", w["p_full"])], size=10)
    for p, c in ((25, "red"), (50, "orange")):
        s.circle(X(p), Y(0), 4.5, tone="solid_" + c)
    for p in (40, 80):
        s.line(X(p), Y(-30), X(p), Y(75), color="muted", dash="3 3", sw=1)
        for v, c in ((p - 25, "green"), (p - 50, "blue")):
            s.circle(X(p), Y(v), 3.5, tone="solid_" + c)
            s.text(X(p) + 7, Y(v) + 4, usd(L, v, sign=True), size=9.5, bold=True, color=c, anchor="start")
    nrows(s, 360, 40, 270, w["p_r"], rh=56, size=10)
    return s.render()


# ------------------------------------------------------------------ 6 automotive: Volkswagen Group
# Framework figure ported from content/u11.py fig_automotive() (340 px). Case figures: platform scale (an illustrative €5bn platform bill)
# and the utilisation of an illustrative plant (300,000 cars, €10,000 contribution a car, cut to 200,000).
W_AUT = {
    "en": dict(
        f_desc="Description: automotive is an hourglass from many Tier 2 and Tier 1 suppliers to a few carmakers and then many dealers and drivers, "
               "with aftersales and finance flowing back. Right: an illustrative profit pool, new vehicles 75% of revenue at a 4% margin, aftersales "
               "15% and finance 10% at 15%. Bottom: fixed 55%, variable 45% of costs.",
        f_tiers=["**Tier 2**: steel, chemicals, chips, cells", "**Tier 1**: brakes, seats, electronics", "**OEM**: design, assemble, brand",
                 "**Dealers**: franchise or agency", "**Drivers and fleets**"],
        f_flows=["materials, parts", "complete systems", "cars at wholesale", "car, loan, service"],
        f_back="aftersales + finance: high margin",
        f_pool_t=["Profit pool per €100 of revenue (illustrative)"],
        f_new="New vehicles: 75% × 4% = 3.0", f_v=["2.25", "1.5"],
        f_lines=["Aftersales: 15% × 15% margin = 2.25", "Finance: 10% × 15% margin = 1.5", "Total profit = 3.0 + 2.25 + 1.5 = 6.75"],
        f_shares=["75% of revenue", "15%", "10%", "share of revenue →"],
        f_fixed="Fixed 55%: plants, machinery, R&D, staff, marketing", f_var="Variable 45%: parts, materials, labour",
        f_kpi="KPIs: plant utilisation (break-even ≈ 75–80%), profit per vehicle, R&D % of sales, dealer stock days",
        s_desc="Description: four compact cars of four Volkswagen Group brands, the Volkswagen Golf, Audi A3, SEAT León and Skoda Octavia, built on "
               "one shared platform, the MQB. An illustrative platform bill of 5 billion euros costs 10,000 euros a car over 500,000 cars, 2,500 over "
               "2 million and 500 over 10 million.",
        s_t="One platform under many brands", s_cars=["Volkswagen\nGolf", "Audi\nA3", "SEAT\nLeón", "Skoda\nOctavia"],
        s_plat="MQB platform (2012)", s_plat2="shared floor, axles, engine mounts, electronics",
        s_mart="Martorell builds the SEAT León and the Cupra Formentor on it",
        s_bars_t="Platform bill per car (illustrative €5bn)", s_bars=[("0.5m cars", 10000), ("2m cars", 2500), ("10m cars", 500)],
        s_r=[("One development bill", "about **€5bn** a platform (illustrative)"), ("Spread over the group", "**€500** a car at 10m cars"),
             ("Against one model alone", "€10,000 a car at 0.5m cars"), ("So", "the **platform** is the unit of scale", "green")],
        p_desc="Description: an illustrative car plant. Before: capacity 300,000 cars, break-even at 225,000 (75%), demand 180,000 (60%): 45,000 "
               "cars short, a loss of 450 million euros. After closing a line: capacity 200,000, break-even 160,000 (80%), the same 180,000 cars "
               "(90%): a profit of 200 million euros.",
        p_t="An illustrative plant before and after a capacity cut (cars a year)",
        p_before="Before\ncapacity 300,000", p_after="After\ncapacity 200,000",
        p_be="break-even %s (%s)", p_sold="sold %s (%s)",
        p_r=[("Contribution per car", "**€10,000** (illustrative)"), ("Before: fixed costs €2.25bn", "break-even 225,000 cars = **75%**"),
             ("After: fixed costs €1.6bn", "break-even 160,000 cars = **80%**"), ("Same 180,000 cars", "**−€450m → +€200m**", "green")],
    ),
    "es": dict(
        f_desc="Descripción: la automoción es un reloj de arena que va de muchos proveedores Tier 2 y Tier 1 a pocos fabricantes y después a muchos "
               "concesionarios y conductores, con la posventa y la financiación de vuelta. A la derecha, un reparto del beneficio ilustrativo: "
               "vehículos nuevos, 75% de los ingresos con un 4% de margen; posventa, 15%, y financiación, 10%, con un 15%. Abajo: costes 55% fijos "
               "y 45% variables.",
        f_tiers=["**Tier 2**: acero, química, chips, celdas", "**Tier 1**: frenos, asientos, electrónica", "**OEM**: diseño, montaje, marca",
                 "**Concesionarios**: franquicia o agencia", "**Conductores y flotas**"],
        f_flows=["materiales, piezas", "sistemas completos", "coches al por mayor", "coche, crédito, servicio"],
        f_back="posventa y financiación: alto margen",
        f_pool_t=["Reparto del beneficio (profit pool)", "por cada 100 € de ingresos (ilustrativo)"],
        f_new="Vehículos nuevos: 75% × 4% = 3,0", f_v=["2,25", "1,5"],
        f_lines=["Posventa: 15% × 15% de margen = 2,25", "Financiación: 10% × 15% = 1,5", "Beneficio total = 3,0 + 2,25 + 1,5 = 6,75"],
        f_shares=["75% de los ingresos", "15%", "10%", "peso en los ingresos →"],
        f_fixed="Fijos 55%: plantas, maquinaria, I+D, personal, marketing", f_var="Variables 45%: piezas, materiales, mano de obra",
        f_kpi="KPI: utilización de planta (equilibrio ≈ 75–80%), beneficio por vehículo, I+D/ventas, días de stock en concesionario",
        s_desc="Descripción: cuatro compactos de cuatro marcas del grupo Volkswagen, el Volkswagen Golf, el Audi A3, el SEAT León y el Skoda Octavia, "
               "hechos sobre una plataforma común, la MQB. Una factura ilustrativa de 5.000 millones de euros por plataforma cuesta 10.000 euros por "
               "coche con 500.000 coches, 2.500 con 2 millones y 500 con 10 millones.",
        s_t="Una plataforma bajo muchas marcas", s_cars=["Volkswagen\nGolf", "Audi\nA3", "SEAT\nLeón", "Skoda\nOctavia"],
        s_plat="Plataforma MQB (2012)", s_plat2="suelo, ejes, anclajes de motor y electrónica comunes",
        s_mart="Martorell fabrica sobre ella el SEAT León y el Cupra Formentor",
        s_bars_t="Plataforma por coche (5.000 M€, ilustrativo)", s_bars=[("0,5 M de coches", 10000), ("2 M de coches", 2500),
                                                                                       ("10 M de coches", 500)],
        s_r=[("Una sola factura de desarrollo", "unos **5.000 M€** por plataforma (ilustrativo)"), ("Repartida en el grupo", "**500 €** por coche con 10 M"),
             ("Frente a un solo modelo", "10.000 € por coche con 0,5 M"), ("Por tanto", "la **plataforma** es la unidad de escala", "green")],
        p_desc="Descripción: una planta de coches ilustrativa. Antes: capacidad de 300.000 coches, equilibrio en 225.000 (75%), demanda de 180.000 "
               "(60%): faltan 45.000 coches, una pérdida de 450 millones de euros. Tras cerrar una línea: capacidad de 200.000, equilibrio en 160.000 "
               "(80%), los mismos 180.000 coches (90%): un beneficio de 200 millones de euros.",
        p_t="Una planta ilustrativa antes y después de recortar capacidad (coches al año)",
        p_before="Antes\ncapacidad 300.000", p_after="Después\ncapacidad 200.000",
        p_be="equilibrio %s (%s)", p_sold="vendidos %s (%s)",
        p_r=[("Contribución por coche", "**10.000 €** (ilustrativo)"), ("Antes: fijos 2.250 M€", "equilibrio en 225.000 coches = **75%**"),
             ("Después: fijos 1.600 M€", "equilibrio en 160.000 coches = **80%**"), ("Los mismos 180.000 coches", "**−450 M€ → +200 M€**", "green")],
    ),
}


def au_frame(L):
    """Framework: the industry hourglass, an illustrative profit pool per €100 of revenue and the fixed/variable split."""
    w = W_AUT[L]
    s = Svg(640, 340, w["f_desc"])
    cx = 140
    tiers = [(24, 230, 34, "grey"), (80, 180, 34, "grey"), (136, 120, 40, "solid_blue"), (196, 180, 34, "grey"), (252, 230, 34, "white")]
    for (y, bw, h, tone), t in zip(tiers, w["f_tiers"]):
        s.box(cx - bw / 2, y, bw, h, t, tone=tone, size=10.5)
    for i in range(4):
        s.arrow(cx, tiers[i][0] + tiers[i][2] + 1, cx, tiers[i + 1][0] - 1, color="fg", sw=1.3, label=w["f_flows"][i], lsize=10)
    s.path("M256,269 Q280,269 280,247 L280,178 Q280,156 258,156 L201,156", color="green", sw=1.6, head="end")
    s.vtext(292, 204, w["f_back"], size=9.5, color="green")
    for j, t in enumerate(w["f_pool_t"]):
        s.text(475, 18 + 14 * j, t, size=10.5, bold=True)
    x0, y0, W_, k = 330, 270, 290, 8.0
    s.line(x0, y0, x0 + W_ + 2, y0, color="fg")
    s.line(x0, y0, x0, 122, color="fg")
    for m in (5, 10, 15):
        s.line(x0 - 3, y0 - m * k, x0, y0 - m * k, color="fg")
        s.text(x0 - 5, y0 - m * k + 3.5, "%d%%" % m, size=9.5, color="muted", anchor="end")
    xx = x0
    for share, m, c in [(0.75, 4, C["blue"]), (0.15, 15, C["green"]), (0.10, 15, C["purple"])]:
        s.rect(xx, y0 - m * k, W_ * share, m * k, fill=c, stroke="white", rx=0, sw=1, opacity=0.85)
        xx += W_ * share
    s.text(x0 + W_ * 0.375, y0 - 16, w["f_new"], size=10, color="white", bold=True, valign="middle")
    s.text(x0 + W_ * 0.825, y0 - 15 * k - 5, w["f_v"][0], size=10, bold=True, color="green")
    s.text(x0 + W_ * 0.95, y0 - 15 * k - 5, w["f_v"][1], size=10, bold=True, color="purple")
    for j, (t, c) in enumerate(zip(w["f_lines"], ["green", "purple", "fg"])):
        s.text(340, 168 + j * 16 + (8 if j == 2 else 0), t, size=10, color=c, bold=True, anchor="start")
    for t, xf in zip(w["f_shares"][:3], (0.375, 0.825, 0.95)):
        s.text(x0 + W_ * xf, 283, t, size=9.5, color="muted")
    s.text(475, 296, w["f_shares"][3], size=9.5, color="muted")
    hseg(s, 20, 302, 600, 20, [(w["f_fixed"], 55, C["blue"]), (w["f_var"], 45, C["orange"])], size=9.5)
    s.text(20, 336, w["f_kpi"], size=10, color="muted", anchor="start")
    return s.render()


def au_platform(L):
    """Case: Volkswagen's MQB platform under four brands, and an illustrative platform bill per car at three volumes."""
    w = W_AUT[L]
    s = Svg(640, 300, w["s_desc"])
    s.text(20, 18, w["s_t"], size=11.5, bold=True, anchor="start")
    for i, t in enumerate(w["s_cars"]):
        s.box(24 + i * 70, 34, 64, 42, t, tone="blue", size=10)
        s.line(56 + i * 70, 76, 56 + i * 70, 92, color="blue", sw=1.4)
    s.box(20, 92, 284, 48, w["s_plat2"], title=w["s_plat"], tone="solid_blue", size=10, title_size=11)
    s.text(20, 158, w["s_mart"], size=9.5, color="muted", anchor="start")
    s.text(330, 18, w["s_bars_t"], size=11, bold=True, anchor="start")
    for i, (lab, v) in enumerate(w["s_bars"]):
        y = 40 + i * 36
        bw = 120 * v / 10000
        s.text(422, y + 13, lab, size=10, anchor="end", valign="middle")
        c = C["green"] if i == 2 else C["orange"] if i == 0 else C["blue"]
        s.rect(430, y, max(bw, 2), 24, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(430 + bw + 6, y + 13, eur(L, v), size=10.5, bold=True, anchor="start", valign="middle")
    nrows(s, 20, 180, 600, w["s_r"], rh=50, cols=2, size=10.5)
    return s.render()


def au_plant(L):
    """Case: an illustrative car plant at 60% utilisation loses money; after a capacity cut the same demand is above break-even."""
    w = W_AUT[L]
    s = Svg(640, 300, w["p_desc"])
    s.text(20, 18, w["p_t"], size=11.5, bold=True, anchor="start")
    x0, k = 160, 1.5
    for j, (lab, cap, be, sold) in enumerate([(w["p_before"], 300, 225, 180), (w["p_after"], 200, 160, 180)]):
        y = 56 + j * 78
        s.text(x0 - 10, y + 15, lab, size=10, bold=True, anchor="end", valign="middle")
        s.rect(x0, y, cap * k, 30, fill="grey", stroke="line", rx=0)
        s.rect(x0, y, min(sold, be) * k, 30, fill=C["blue"], stroke="white", rx=0, opacity=0.9)
        lo, hi = sorted((sold, be))
        c = C["red"] if sold < be else C["green"]
        s.rect(x0 + lo * k, y, (hi - lo) * k, 30, fill=c, stroke="white", rx=0, opacity=0.9)
        s.line(x0 + be * k, y - 4, x0 + be * k, y + 34, color="fg", sw=1.6)
        s.text(x0 + be * k, y - 8, w["p_be"] % (n(L, be * 1000), pct(L, 100 * be / cap)), size=9.5, bold=True)
        s.text(x0 + sold * k, y + 46, w["p_sold"] % (n(L, sold * 1000), pct(L, 100 * sold / cap)), size=9.5, color="blue", bold=True)
        res = (sold - be) * 10
        if res < 0:
            s.text(x0 + (lo + hi) / 2 * k, y + 15, meur(L, res), size=11, bold=True, color="white", valign="middle")
        else:
            s.text(x0 + cap * k + 8, y + 15, meur(L, res, sign=True), size=11, bold=True, color="green", anchor="start", valign="middle")
    nrows(s, 20, 206, 600, w["p_r"], rh=46, cols=2, size=10.5)
    return s.render()


# ------------------------------------------------------------------ 7 pharma: Pfizer
# Framework figure ported from content/u11.py fig_pharma() (shortened to 340 px). Case figures, approximate public figures in $bn:
# Lipitor sales 2006 12.9, 2008 12.4, 2010 10.7, 2011 9.6, 2012 3.9, 2013 2.3; Pfizer revenue 2020-2024 with its COVID products;
# about $17bn of sales losing exclusivity by 2030 against Seagen (about $43bn) and its expected $10bn+ of risk-adjusted 2030 sales.
W_PHA = {
    "en": dict(
        f_desc="Description: a drug's timeline from discovery (3 to 6 years), preclinical (1 to 2) and three clinical phases (6 to 8) to approval, with "
               "about 10,000 molecules for one approved drug; then sales under patent and a cliff when generics enter. Illustrative annual cash "
               "flows. Bottom: fixed 75%, variable 25% of costs.",
        f_t="From molecule to patent cliff (typical timeline; cash flows illustrative)",
        f_ph=["Discovery 3–6 y", "Pre-\nclin.", "Ph. I", "Ph. II", "Phase III", "", "sales under patent ≈ 10–11 y", "generics"],
        f_att=["≈10,000 molecules", "≈250", "≈5 in trials", "1 approved"], f_years=" years",
        f_cf="annual cash flow", f_peak="peak sales under patent", f_burn="cash burn: R&D and clinical trials", f_launch="launch",
        f_exp=["patent expiry ≈ 20 y from filing:", "generics take ≈ 80% of sales"],
        f_fixed="Fixed 75%", f_var="Variable 25%",
        f_fx=["R&D and clinical trials; regulatory; sales force and medical liaison", "GMP-certified plants and quality control; G&A"],
        f_vx=["APIs and excipients", "distribution, cold chain", "batch testing"],
        f_kpi="KPIs: R&D ≈ 15–20% of sales, pipeline by phase, peak sales, years of exclusivity left",
        l_desc="Description: Lipitor's worldwide sales in billions of dollars, approximate: 12.9 in 2006, 12.4 in 2008, 10.7 in 2010, 9.6 in 2011, "
               "then 3.9 in 2012 and 2.3 in 2013, after its US exclusivity ended in November 2011.",
        l_t="Lipitor's worldwide sales ($bn, approximate)", l_end="US exclusivity ends\n(November 2011)",
        l_r=[("Launched in 1997", "about **14 years** of US exclusivity"), ("Peak", "about **$13bn** a year (2006)"),
             ("First year of generics", "$9.6bn → $3.9bn: **−60%**", "red"), ("So", "the patent years are the drug's value", "green")],
        c_desc="Description: Pfizer's revenue in billions of dollars, approximate, split into its COVID products, the vaccine made with BioNTech and "
               "the Paxlovid pill, and everything else: 2020 about 42, almost none from COVID; 2021 about 81, 37 from COVID; 2022 about 100, 57 from "
               "COVID; 2023 about 58, 12 from COVID; 2024 about 64, 11 from COVID.",
        c_t="Pfizer's revenue ($bn, approximate)", c_covid="COVID vaccine and pill", c_rest="rest of Pfizer",
        c_r=[("Partners", "BioNTech's mRNA, Pfizer's trials, plants"), ("Shared", "costs and gross profit, **about half each**"),
             ("Time to market", "**under a year**, not ten or more"), ("So", "a peak, not a franchise: **$58bn** in 2023", "green")],
        g_desc="Description: sales at stake by 2030, in billions of dollars a year, approximate: about 17 of Pfizer's sales lose exclusivity between "
               "2025 and 2030; Seagen, bought for about 43, was expected to bring more than 10 of risk-adjusted sales in 2030; about 7 are left for "
               "new launches and other deals.",
        g_t="Sales at stake by 2030 ($bn a year, approximate)",
        g_bars=[("Sales losing exclusivity, 2025–2030", 17, "red", "−17"), ("Seagen: risk-adjusted 2030 sales", 10, "green", "+10 or more"),
                ("Left for launches and other deals", 7, "orange", "≈ 7")],
        g_r=[("Price paid for Seagen", "about **$43bn** (2023)"), ("Risk-adjusted sales", "probability of success × sales"),
             ("Why buy, not build", "a pipeline now, not in ten years"), ("So", "the gap is filled by **buying**", "green")],
    ),
    "es": dict(
        f_desc="Descripción: la cronología de un fármaco desde el descubrimiento (3 a 6 años), la fase preclínica (1 a 2) y tres fases clínicas (6 a 8) "
               "hasta la aprobación, con unas 10.000 moléculas por cada fármaco aprobado; después, ventas bajo patente y una caída cuando entran los "
               "genéricos. Flujos de caja anuales ilustrativos. Abajo: costes 75% fijos y 25% variables.",
        f_t="De la molécula a la caída de patente (cronología típica; flujos de caja ilustrativos)",
        f_ph=["Descubrimiento\n3–6 años", "Pre-\nclín.", "F. I", "F. II", "Fase III", "", "ventas bajo patente ≈ 10–11 años", "genéricos"],
        f_att=["≈10.000 moléculas", "≈250", "≈5 en ensayos", "1 aprobado"], f_years=" años",
        f_cf="flujo de caja anual", f_peak="ventas máximas bajo patente", f_burn="consumo de caja: I+D y ensayos clínicos", f_launch="lanzamiento",
        f_exp=["patente: ≈ 20 años desde la solicitud;", "los genéricos captan ≈ 80% de las ventas"],
        f_fixed="Fijos 75%", f_var="Variables 25%",
        f_fx=["I+D y ensayos clínicos; asuntos regulatorios; red de ventas y enlace médico",
              "plantas con certificación GMP y control de calidad; gastos generales"],
        f_vx=["API y excipientes", "distribución, cadena de frío", "análisis de lotes"],
        f_kpi="KPI: I+D ≈ 15–20% de las ventas, cartera (pipeline) por fase, ventas máximas, años de exclusividad restantes",
        l_desc="Descripción: ventas mundiales de Lipitor en miles de millones de dólares, aproximadas: 12,9 en 2006, 12,4 en 2008, 10,7 en 2010, 9,6 "
               "en 2011, y después 3,9 en 2012 y 2,3 en 2013, tras acabar su exclusividad en EE. UU. en noviembre de 2011.",
        l_t="Ventas mundiales de Lipitor (miles de M$, aproximadas)", l_end="fin de la exclusividad\nen EE. UU. (nov. 2011)",
        l_r=[("Lanzado en 1997", "unos **14 años** de exclusividad en EE. UU."), ("Máximo", "unos **13.000 M$** al año (2006)"),
             ("Primer año de genéricos", "de 9.600 a 3.900 M$: **−60%**", "red"), ("Por tanto", "los años de patente son su valor", "green")],
        c_desc="Descripción: ingresos de Pfizer en miles de millones de dólares, aproximados, divididos entre sus productos COVID, la vacuna hecha con "
               "BioNTech y la píldora Paxlovid, y todo lo demás: 2020, unos 42, casi nada de COVID; 2021, unos 81, 37 de COVID; 2022, unos 100, 57 de "
               "COVID; 2023, unos 58, 12 de COVID; 2024, unos 64, 11 de COVID.",
        c_t="Ingresos de Pfizer (miles de M$, aproximados)", c_covid="vacuna y píldora COVID", c_rest="resto de Pfizer",
        c_r=[("Socios", "ARNm de BioNTech; ensayos y plantas de Pfizer"), ("Reparto", "costes y beneficio bruto, **a medias**"),
             ("Llegada al mercado", "**menos de un año**, no diez o más"), ("Por tanto", "un pico, no un negocio: **58.500 M$** en 2023", "green")],
        g_desc="Descripción: ventas en juego hasta 2030, en miles de millones de dólares al año, aproximadas: unos 17 de las ventas de Pfizer pierden la "
               "exclusividad entre 2025 y 2030; Seagen, comprada por unos 43, debía aportar más de 10 de ventas ajustadas por riesgo en 2030; quedan "
               "unos 7 para nuevos lanzamientos y otras compras.",
        g_t="Ventas en juego hasta 2030 (miles de M$ al año, aproximadas)",
        g_bars=[("Ventas que pierden la exclusividad, 2025–2030", 17, "red", "−17"), ("Seagen: ventas de 2030 ajustadas por riesgo", 10, "green",
                 "+10 o más"), ("Lo que queda para lanzamientos y otras compras", 7, "orange", "≈ 7")],
        g_r=[("Precio pagado por Seagen", "unos **43.000 M$** (2023)"), ("Ventas ajustadas por riesgo", "probabilidad de éxito × ventas"),
             ("Por qué comprar y no crear", "una cartera hoy, no dentro de diez años"), ("Por tanto", "el hueco se llena **comprando**", "green")],
    ),
}


def ph_frame(L):
    """Framework: a drug's timeline with attrition, its illustrative annual cash flows to the patent cliff, and the fixed/variable split."""
    w = W_PHA[L]
    s = Svg(640, 340, w["f_desc"])
    X = lambda yr: 40 + yr * 20.5
    s.text(20, 16, w["f_t"], size=11.5, bold=True, anchor="start")
    spans = [(0, 4.5, C["purple"]), (4.5, 6, C["purple"]), (6, 7.5, C["blue"]), (7.5, 9.5, C["blue"]), (9.5, 12.5, C["blue"]),
             (12.5, 13.5, C["orange"]), (13.5, 25, C["green"]), (25, 28, "#c3ccd9")]
    for (a, b, c), t in zip(spans, w["f_ph"]):
        s.rect(X(a), 40, X(b) - X(a), 26, fill=c, stroke="white", rx=0, sw=1)
        if t:
            s.text((X(a) + X(b)) / 2, 53, t, size=9 if "\n" in t else 9.5, color="fg" if c == "#c3ccd9" else "white", bold=True, valign="middle")
    for yr, t in zip((2.25, 5.25, 9.25, 13), w["f_att"]):
        s.text(X(yr), 34, t, size=9.5, bold=True, color="fg")
    s.line(X(0), 74, X(28), 74, color="muted")
    for yr in range(0, 28, 5):
        s.line(X(yr), 72, X(yr), 76, color="muted")
        s.text(X(yr), 87, "%d" % yr + (w["f_years"] if yr == 25 else ""), size=9, color="muted")
    zero, k = 192, 8.0
    cf = [-1, -1, -1, -1, -1, -1.5, -2, -2, -3, -3, -4.5, -4.5, -4.5, -3, 1, 4, 7, 9, 10, 10, 10, 10, 10, 10, 10, 2, 1.5, 1.5]
    for yr, v in enumerate(cf):
        c = C["red"] if v < 0 else C["green"]
        s.rect(X(yr) + 3, zero - v * k if v > 0 else zero, 14.5, abs(v) * k, fill=c, stroke=c, rx=1, opacity=0.8)
    s.line(X(0), zero, X(28), zero, color="fg")
    s.text(X(0), 104, w["f_cf"], size=9.5, color="muted", anchor="start")
    s.text(X(21), 104, w["f_peak"], size=10, color="green", bold=True)
    s.text(X(6.5), 246, w["f_burn"], size=10, color="red", bold=True)
    s.line(X(25), 96, X(25), zero, color="red", dash="4 3")
    s.arrow(X(14) + 10, 212, X(14) + 10, zero + 1, color="green", sw=1.3)
    s.text(X(14) + 16, 214, w["f_launch"], size=10, color="green", bold=True, anchor="start")
    s.arrow(X(25) + 10, 204, X(25) + 10, zero + 1, color="red", sw=1.3)
    s.text(614, 216, w["f_exp"][0], size=10, color="red", anchor="end")
    s.text(614, 229, w["f_exp"][1], size=10, color="red", anchor="end", bold=True)
    hseg(s, 20, 258, 600, 22, [(w["f_fixed"], 75, C["blue"]), (w["f_var"], 25, C["orange"])], size=10.5)
    for j, t in enumerate(w["f_fx"]):
        s.text(24, 294 + j * 13, t, size=9.5, anchor="start")
    for j, t in enumerate(w["f_vx"]):
        s.text(474, 294 + j * 13, t, size=9.5, anchor="start")
    s.text(24, 334, w["f_kpi"], size=10, color="muted", anchor="start", bold=True)
    return s.render()


def ph_lipitor(L):
    """Case: Lipitor's worldwide sales before and after its US exclusivity ended (approximate)."""
    w = W_PHA[L]
    s = Svg(640, 300, w["l_desc"])
    s.text(20, 18, w["l_t"], size=11.5, bold=True, anchor="start")
    vals = [(2006, 12.9), (2008, 12.4), (2010, 10.7), (2011, 9.6), (2012, 3.9), (2013, 2.3)]
    base, k, x0, bw, step = 262, 13.0, 30, 34, 50
    s.line(x0, base, x0 + 6 * step, base, color="muted")
    for i, (yr, v) in enumerate(vals):
        bx = x0 + 8 + i * step
        c = C["green"] if yr <= 2011 else C["red"]
        s.rect(bx, base - v * k, bw, v * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, base - v * k - 6, n(L, v, 1), size=10.5, bold=True)
        s.text(bx + bw / 2, base + 15, str(yr), size=10, color="muted")
    xl = x0 + 8 + 4 * step - 8
    s.line(xl, 60, xl, base, color="red", dash="4 3", sw=1.4)
    s.text(xl + 6, 70, w["l_end"], size=9.5, color="red", bold=True, anchor="start")
    y1, y2 = base - 9.6 * k, base - 3.9 * k
    s.arrow(xl + 30, y1 + 8, xl + 30, y2 - 18, color="red", sw=1.6)
    s.text(xl + 36, (y1 + y2) / 2 + 4, "−60%", size=11, bold=True, color="red", anchor="start")
    nrows(s, 362, 40, 268, w["l_r"], rh=56, size=10)
    return s.render()


def ph_covid(L):
    """Case: Pfizer's revenue by year split into its COVID products (with BioNTech) and the rest (approximate)."""
    w = W_PHA[L]
    s = Svg(640, 300, w["c_desc"])
    s.text(20, 18, w["c_t"], size=11.5, bold=True, anchor="start")
    vals = [(2020, 41.7, 0.2), (2021, 44.4, 36.9), (2022, 43.6, 56.7), (2023, 46.0, 12.5), (2024, 52.5, 11.1)]
    base, k, x0, bw, step = 252, 1.8, 26, 40, 62
    s.line(x0, base, x0 + 5 * step, base, color="muted")
    for i, (yr, rest, cov) in enumerate(vals):
        bx = x0 + 10 + i * step
        tops = vstack(s, bx, base, bw, k, [(rest, C["blue"], None), (cov, C["purple"], None)])
        s.text(bx + bw / 2, tops[1] - 6, n(L, rest + cov), size=10.5, bold=True)
        if cov > 8:
            s.text(bx + bw / 2, (tops[0] + tops[1]) / 2 + 4, n(L, cov), size=10, bold=True, color="white")
        s.text(bx + bw / 2, base + 15, str(yr), size=10, color="muted")
    s.legend(x0, 290, [("purple", w["c_covid"]), ("blue", w["c_rest"])], size=10)
    nrows(s, 350, 40, 280, w["c_r"], rh=56, size=10)
    return s.render()


def ph_gap(L):
    """Case: Pfizer's sales losing exclusivity by 2030 against Seagen's expected risk-adjusted sales (approximate)."""
    w = W_PHA[L]
    s = Svg(640, 300, w["g_desc"])
    s.text(20, 18, w["g_t"], size=11.5, bold=True, anchor="start")
    for i, (lab, v, tone, val) in enumerate(w["g_bars"]):
        y = 40 + i * 50
        s.text(20, y, lab, size=10.5, bold=True, anchor="start", color=tone)
        s.rect(20, y + 7, v * 25, 24, fill=C[tone], stroke=C[tone], rx=2, opacity=0.85)
        s.text(20 + v * 25 + 8, y + 20, val, size=11, bold=True, color=tone, anchor="start", valign="middle")
    nrows(s, 20, 200, 600, w["g_r"], rh=48, cols=2, size=10.5)
    return s.render()
# @@END p2


# @@PART p3
# ------------------------------------------------------------------ 8 retail: Mercadona
# Framework: store sales tree and where €100 of sales go in three formats (typical, approximate). Case figures for Mercadona are
# rounded and illustrative: about 1,600 stores, 3,000 visitors a day, 95% buy, €27 ticket, €3.50 of profit per €100, about 20 stock turns.
W_RET = {
    "en": dict(
        f_desc="Description: left, the sales tree of a store: sales per store equal footfall times conversion times average ticket, times the "
               "number of stores plus online. Right, where 100 euros of sales typically go in a supermarket (product 75, staff 11, rent 4, other 6, "
               "margin 4), a fashion store (45, 13, 13, 17, 12) and a restaurant (30, 30, 9, 21, 10). Bottom: own stores, franchise and marketplace.",
        f_tree="What drives sales per store", f_root="Sales per store",
        f_kids=[("Footfall", "location, brand, opening hours"), ("Conversion", "staff, stock on the shelf, queues"),
                ("Average ticket", "basket, upselling, bundles")],
        f_stores="× number of stores", f_online="+ online and delivery",
        f_bars="Where €100 of sales go (typical, approx.)",
        f_fmt=["Supermarket", "Fashion store", "Restaurant"], f_margin="margin %s",
        f_leg=["product", "staff", "rent", "other", "margin"], f_prime="prime\ncost\n60",
        f_models=[("Own stores", "the chain keeps the whole store margin and carries the rent, staff and stock risk"),
                  ("Franchise", "the franchisor earns a royalty on sales plus rent or fees; the franchisee runs the store and its risk"),
                  ("Marketplace", "the platform sells other sellers' goods for a commission and logistics fees, with no stock of its own")],
        t_desc="Description: a fashion store and a Mercadona store as funnels, illustrative. Fashion: 1,000 visitors a day, 20 percent buy, 200 "
               "buyers at 30 euros, 6,000 euros a day; one more point of conversion adds 300 euros, 5 percent. Mercadona: 3,000 visitors, 95 percent "
               "buy, 2,850 buyers at 27 euros, about 77,000 euros a day; one more point of conversion adds about 810 euros, 1 percent, with 5 points "
               "left. Mercadona grows on visits, the basket and new stores.",
        t_t="Visitors, buyers and sales a day in two formats (illustrative)",
        t_fmt=[("A fashion store", 1000, 0.20, 30, "orange"), ("A Mercadona store", 3000, 0.95, 27, "blue")],
        t_vis="%s visitors", t_buy="%s buyers (%s%%)", t_lost="%s leave without buying", t_sales="× %s ticket = **%s** a day",
        t_lev=[("Its lever: conversion", "+1 point = +€300 a day: **+5%**"),
               ("Its levers: visits and the basket", "+1 point of conversion = +€810: **+1%**")],
        t_note="Almost everyone who walks into Mercadona buys: it grows with the weekly visit, the basket and new stores.",
        t_year="× about 310 days × about 1,600 stores ≈ €38bn a year",
        e_desc="Description: profit a year on 100 euros of stock drawn as the area of a rectangle: the margin per 100 euros of sales (height) times "
               "the stock turns a year (width). A fashion chain: 12 euros × 4 turns = 48 euros, a tall, narrow rectangle. Mercadona: 3.50 euros × 20 "
               "turns = 70 euros, a flat, wide one.",
        e_t="Profit a year on €100 of stock = margin × turns (illustrative)",
        e_x="stock turns a year →", e_y="↑ margin per €100 of sales (€)", e_fash="fashion", e_merc="Mercadona",
        e_r=[("Profit per €100 of sales", "Mercadona ≈ **€3.50**; a fashion chain ≈ €12", "blue"),
             ("Stock turns a year", "Mercadona ≈ **20**; a fashion chain ≈ 4", "blue"),
             ("Profit a year per €100 of stock", "the area: **€70** against €48", "green"),
             ("And the cash", "shoppers pay before suppliers are paid", "green")],
        d_desc="Description: three choices of Mercadona and the costs they remove: everyday low prices without promotions give steady demand, less "
               "waste and no promotion leaflets; own brands from long-term suppliers remove brand advertising and give suppliers secure volume; a "
               "narrower assortment means more sales per item and faster stock turns. Together: lower cost per 100 euros, lower prices, more visits.",
        d_t="How Mercadona's three choices take cost out of the chain",
        d_ch=[("Everyday low prices", "since 1993: no promotions, the same low price all year"),
              ("Own brands", "Hacendado, Deliplus, Bosque Verde, made by long-term “totaler” suppliers"),
              ("Narrower assortment", "fewer items than rivals on the same shelf space")],
        d_ef=["steady, predictable demand: suppliers plan production, fewer stock-outs, less waste; no leaflets or promotion staff",
              "no brand advertising in the price; suppliers invest beside it because the volume is secure",
              "more sales per item: faster stock turns, simpler stores and logistics, buying in bigger lots"],
        d_res=("Lower cost per €100", "funds low prices, which bring the weekly shop back: more visits and bigger baskets"),
        d_note="Cost leadership built activity by activity in the value chain: each choice removes a cost the shopper does not value.",
    ),
    "es": dict(
        f_desc="Descripción: a la izquierda, el árbol de ventas de una tienda: ventas por tienda igual a afluencia por conversión por ticket medio, por "
               "el número de tiendas más el canal online. A la derecha, a dónde van normalmente 100 euros de ventas en un supermercado (producto 75, "
               "personal 11, alquiler 4, otros 6, margen 4), una tienda de moda (45, 13, 13, 17, 12) y un restaurante (30, 30, 9, 21, 10). Abajo: "
               "tiendas propias, franquicia y marketplace.",
        f_tree="Qué mueve las ventas de una tienda", f_root="Ventas por tienda",
        f_kids=[("Afluencia", "ubicación, marca, horario"), ("Conversión", "personal, stock en el lineal, colas"),
                ("Ticket medio", "cesta, venta cruzada, packs")],
        f_stores="× número de tiendas", f_online="+ online y reparto",
        f_bars="A dónde van 100 € de ventas (típico, aprox.)",
        f_fmt=["Supermercado", "Tienda de moda", "Restaurante"], f_margin="margen %s",
        f_leg=["producto", "personal", "alquiler", "otros", "margen"], f_prime="coste\nprimo\n60",
        f_models=[("Tiendas propias", "la cadena se queda todo el margen de la tienda y asume el riesgo de alquiler, personal y stock"),
                  ("Franquicia", "el franquiciador cobra un royalty sobre las ventas más alquiler o cuotas; el franquiciado gestiona la tienda y su riesgo"),
                  ("Marketplace", "la plataforma vende productos de otros a cambio de una comisión y tarifas logísticas, sin stock propio")],
        t_desc="Descripción: una tienda de moda y una tienda de Mercadona como embudos, ilustrativo. Moda: 1.000 visitas al día, compra el 20 por "
               "ciento, 200 compradores a 30 euros, 6.000 euros al día; un punto más de conversión suma 300 euros, un 5 por ciento. Mercadona: 3.000 "
               "visitas, compra el 95 por ciento, 2.850 compradores a 27 euros, unos 77.000 euros al día; un punto más de conversión suma unos 810 "
               "euros, un 1 por ciento, y solo quedan 5 puntos. Mercadona crece con visitas, cesta y tiendas nuevas.",
        t_t="Visitas, compradores y ventas al día en dos formatos (ilustrativo)",
        t_fmt=[("Una tienda de moda", 1000, 0.20, 30, "orange"), ("Una tienda de Mercadona", 3000, 0.95, 27, "blue")],
        t_vis="%s visitas", t_buy="%s compran (%s%%)", t_lost="%s se van sin comprar", t_sales="× %s de ticket = **%s** al día",
        t_lev=[("Su palanca: la conversión", "+1 punto = +300 € al día: **+5%**"),
               ("Sus palancas: visitas y cesta", "+1 punto de conversión = +810 €: **+1%**")],
        t_note="Casi todo el que entra en Mercadona compra: crece con la visita semanal, la cesta y las tiendas nuevas.",
        t_year="× unos 310 días × unas 1.600 tiendas ≈ 38 mil M€ al año",
        e_desc="Descripción: el beneficio anual sobre 100 euros de stock dibujado como el área de un rectángulo: el margen por cada 100 euros de "
               "ventas (altura) por las rotaciones del stock al año (anchura). Una cadena de moda: 12 euros × 4 rotaciones = 48 euros, un rectángulo "
               "alto y estrecho. Mercadona: 3,50 euros × 20 rotaciones = 70 euros, uno bajo y ancho.",
        e_t="Beneficio anual sobre 100 € de stock = margen × rotaciones (ilustrativo)",
        e_x="rotaciones del stock al año →", e_y="↑ margen por cada 100 € de ventas (€)", e_fash="moda", e_merc="Mercadona",
        e_r=[("Beneficio por 100 € de ventas", "Mercadona ≈ **3,50 €**; moda ≈ 12 €", "blue"),
             ("Rotaciones del stock al año", "Mercadona ≈ **20**; moda ≈ 4", "blue"),
             ("Beneficio anual por 100 € de stock", "el área: **70 €** frente a 48 €", "green"),
             ("Y la caja", "el cliente paga antes de que cobre el proveedor", "green")],
        d_desc="Descripción: tres decisiones de Mercadona y los costes que eliminan: precios siempre bajos sin promociones dan una demanda estable, menos "
               "mermas y ningún folleto; las marcas propias de proveedores a largo plazo eliminan la publicidad de marca y aseguran el volumen al "
               "proveedor; un surtido más corto da más ventas por artículo y rotaciones más rápidas. Juntas: menor coste por 100 euros, precios más "
               "bajos y más visitas.",
        d_t="Cómo las tres decisiones de Mercadona sacan coste de la cadena",
        d_ch=[("Siempre precios bajos", "desde 1993: sin promociones, el mismo precio bajo todo el año"),
              ("Marcas propias", "Hacendado, Deliplus, Bosque Verde, de proveedores «totaler» a largo plazo"),
              ("Surtido más corto", "menos artículos que los rivales en el mismo lineal")],
        d_ef=["demanda estable y previsible: el proveedor planifica, menos roturas de stock y mermas; sin folletos ni personal de promociones",
              "sin publicidad de marca en el precio; el proveedor invierte a su lado porque tiene el volumen asegurado",
              "más ventas por artículo: rotación más rápida, tiendas y logística más simples, compras en lotes mayores"],
        d_res=("Menor coste por 100 €", "paga precios bajos, que traen de vuelta la compra semanal: más visitas y cestas mayores"),
        d_note="Liderazgo en costes construido actividad a actividad en la cadena de valor: cada decisión quita un coste que el cliente no valora.",
    ),
}

RET_COLS = [C["orange"], C["blue"], C["purple"], "#9aa5b4", C["green"]]
RET_FMT = [(75, 11, 4, 6, 4), (45, 13, 13, 17, 12), (30, 30, 9, 21, 10)]


def rt_frame(L):
    """Framework: the sales tree of a store, where €100 of sales go in three formats, and the three ways to organise the business."""
    w = W_RET[L]
    s = Svg(640, 334, w["f_desc"])
    s.text(20, 16, w["f_tree"], size=11.5, bold=True, anchor="start")
    s.box(20, 92, 100, 52, w["f_root"], tone="solid_blue", size=11.5, bold=True)
    jx = 134
    s.line(120, 118, jx, 118, color="blue")
    s.line(jx, 50, jx, 186, color="blue")
    for (t, b), y in zip(w["f_kids"], [26, 94, 162]):
        s.box(148, y, 150, 48, b, title=t, tone="blue", size=10, title_size=11)
        s.line(jx, y + 24, 148, y + 24, color="blue")
    for y in (84, 152):
        s.text(223, y, "×", size=14, bold=True, color="blue", valign="middle")
    s.text(70, 162, w["f_stores"], size=10, color="muted")
    s.text(70, 176, w["f_online"], size=10, color="muted")
    # where €100 goes
    s.text(322, 16, w["f_bars"], size=11.5, bold=True, anchor="start")
    base, k, bw = 198, 1.5, 56
    for i, (vals, lab) in enumerate(zip(RET_FMT, w["f_fmt"])):
        x = 340 + i * 90
        parts = [(v, c, str(v)) for v, c in zip(vals, RET_COLS)]
        tops = vstack(s, x, base, bw, k, parts, size=9.5)
        s.text(x + bw / 2, tops[-1] - 6, w["f_margin"] % vals[-1], size=10, bold=True, color="green")
        s.text(x + bw / 2, base + 13, lab, size=10, bold=True)
    x3 = 340 + 2 * 90 + bw
    s.path("M%s,%s L%s,%s L%s,%s L%s,%s" % (x3 + 3, base, x3 + 8, base, x3 + 8, base - 60 * k, x3 + 3, base - 60 * k), color="red", sw=1.2)
    s.text(x3 + 11, base - 30 * k, w["f_prime"], size=9.5, bold=True, color="red", anchor="start", valign="middle")
    lx = 330
    for t, c in zip(w["f_leg"], RET_COLS):
        s.rect(lx, 220, 11, 11, fill=c, stroke=c, rx=2)
        s.text(lx + 15, 230, t, size=9.5, color="muted", anchor="start")
        lx += 15 + text_width(t, 9.5) + 12
    for i, ((t, b), tone) in enumerate(zip(w["f_models"], ["blue", "orange", "purple"])):
        s.box(20 + i * 205, 244, 195, 84, b, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


def rt_tree(L):
    """Mercadona against a fashion store: two funnels from visitors to buyers to sales a day, and what one more point of conversion
    is worth in each (illustrative)."""
    w = W_RET[L]
    s = Svg(640, 276, w["t_desc"])
    s.text(20, 18, w["t_t"], size=11.5, bold=True, anchor="start")
    for j, ((name, vis, conv, tk, tone), (lt, lb)) in enumerate(zip(w["t_fmt"], w["t_lev"])):
        x0, W = 20 + j * 310, 290
        cx = x0 + W / 2
        c = C[tone]
        s.text(x0, 42, name, size=11, bold=True, color=tone, anchor="start")
        s.rect(x0, 50, W, 26, fill="#8d99ab", stroke="#8d99ab", rx=3)
        s.text(cx, 63, w["t_vis"] % n(L, vis), size=10.5, bold=True, color="white", valign="middle")
        bw = W * conv
        s.polygon([(x0, 76), (x0 + W, 76), (cx + bw / 2, 104), (cx - bw / 2, 104)], fill=C["light"], stroke="none")
        s.rect(cx - bw / 2, 104, bw, 26, fill=c, stroke=c, rx=3)
        buy = w["t_buy"] % (n(L, vis * conv), n(L, conv * 100))
        if text_width(buy, 10.5, True) + 10 < bw:
            s.text(cx, 117, buy, size=10.5, bold=True, color="white", valign="middle")
        else:
            s.text(cx + bw / 2 + 8, 117, buy, size=10.5, bold=True, color=tone, anchor="start", valign="middle")
        lost = w["t_lost"] % n(L, vis * (1 - conv))
        s.text(x0 + W - 4, 90, lost, size=9.5, color="red", anchor="end", bold=True, valign="middle")
        s.text(cx, 152, w["t_sales"] % (eur(L, tk), eur(L, round(vis * conv * tk, -3) if j else vis * conv * tk)), size=10.5)
        s.box(x0, 164, W, 50, lb, title=lt, tone=tone, size=10, title_size=10.5)
    for i, ln in enumerate(wrap(w["t_note"], 600, 10.5, True)):
        s.text(20, 240 + i * 15, ln, size=10.5, bold=True, anchor="start")
    s.text(620, 264, w["t_year"], size=10, color="muted", anchor="end")
    return s.render()


def rt_euro(L):
    """Mercadona against a fashion chain: profit a year on €100 of stock as the area of margin (height) × stock turns (width)."""
    w = W_RET[L]
    s = Svg(640, 300, w["e_desc"])
    s.text(20, 18, w["e_t"], size=11.5, bold=True, anchor="start")
    x0, yb, kx, ky = 56, 250, 13.6, 13.4         # 0–22 turns, 0–14 € of margin

    def X(t):
        return x0 + t * kx

    def Y(m):
        return yb - m * ky
    s.rect(X(0), Y(3.5), 20 * kx, 3.5 * ky, fill=C["green"], stroke=C["green"], rx=0, opacity=0.8)
    s.rect(X(0), Y(12), 4 * kx, 12 * ky, fill=C["orange"], stroke=C["orange"], rx=0, opacity=0.7)
    s.line(x0, yb, X(22), yb, color="muted")
    s.line(x0, yb, x0, Y(14), color="muted")
    for t in (4, 10, 20):
        s.line(X(t), yb, X(t), yb + 4, color="muted")
        s.text(X(t), yb + 15, str(t), size=9.5, color="muted")
    for m, lab in ((3.5, n(L, 3.5, 2)), (12, "12")):
        s.line(x0 - 4, Y(m), x0, Y(m), color="muted")
        s.text(x0 - 6, Y(m) + 4, lab, size=9.5, color="muted", anchor="end")
    s.text(X(22), yb + 31, w["e_x"], size=10, color="muted", anchor="end")
    s.text(x0 - 30, Y(14) - 6, w["e_y"], size=10, color="muted", anchor="start")
    s.text(X(2), Y(9.6), w["e_fash"], size=10, bold=True, color="white")
    s.text(X(2), Y(8.2), "12 × 4", size=10.5, bold=True, color="white")
    s.text(X(2), Y(6.8), "= " + eur(L, 48), size=11, bold=True, color="white")
    s.text(X(12.5), Y(1.75) + 4, "%s: %s × 20 = %s" % (w["e_merc"], n(L, 3.5, 2), eur(L, 70)), size=10.5, bold=True, color="white")
    nrows(s, 362, 44, 262, w["e_r"], rh=56, size=10)
    return s.render()


def rt_edlp(L):
    """Mercadona: three choices, the costs each removes from the value chain, and the result."""
    w = W_RET[L]
    s = Svg(640, 300, w["d_desc"])
    s.text(20, 18, w["d_t"], size=11.5, bold=True, anchor="start")
    for i, ((t, b), ef) in enumerate(zip(w["d_ch"], w["d_ef"])):
        y = 34 + i * 74
        s.box(20, y, 176, 64, b, title=t, tone="blue", size=10, title_size=10.5)
        s.arrow(198, y + 32, 216, y + 32, color="muted", sw=1.4)
        s.box(218, y, 222, 64, ef, tone="green", size=10)
        s.arrow(442, y + 32, 466, 34 + 111, color="muted", sw=1.2)
    s.box(468, 88, 152, 116, w["d_res"][1], title=w["d_res"][0], tone="solid_green", size=10, title_size=11)
    for i, ln in enumerate(wrap(w["d_note"], 570, 10.5)):
        s.text(20, 268 + i * 15, ln, size=10.5, color="muted", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 9 media: Netflix
# Approximate figures rounded from Netflix's annual reports: revenue $20.2bn (2019), $29.7bn (2021), $39.0bn (2024); content cash spend
# about $13.9bn, $17.7bn and $17bn; paid memberships 167m, 222m and 302m at year end; operating margin about 13%, 21% and 27%.
NFX = [("2019", 20.2, 13.9, 167, 13), ("2021", 29.7, 17.7, 222, 21), ("2024", 39.0, 17.0, 302, 27)]
W_MED = {
    "en": dict(
        s_desc="Description: Netflix's revenue and content cash spend, approximate: 2019 revenue 20.2 billion dollars and content 13.9 (69 percent); "
               "2021, 29.7 and 17.7 (60 percent); 2024, 39.0 and 17 (44 percent). Content per member a year fell from about 83 to 56 dollars and the "
               "operating margin rose from about 13 to 27 percent.",
        s_t="Netflix: revenue and content cash spend, $bn (approximate)",
        s_rev="revenue", s_cont="content cash spend", s_pct="%s of revenue",
        s_r=[("Content per member a year", "≈ $83 (2019) → ≈ $56 (2024)", "blue"),
             ("Content / revenue", "≈ 69% → ≈ 44%: the fixed cost is diluted", "orange"),
             ("Operating margin", "≈ 13% → ≈ 21% → ≈ 27%", "green"),
             ("So", "each new member is almost all margin", "green")],
        r_desc="Description: Netflix's revenue as paid members, about 300 million, times ARPU, about 11 dollars a month, times 12, about 39 billion "
               "dollars in 2024. Levers on members: paid sharing from 2023, the ad-supported plan from November 2022; churn is the leak. Levers on "
               "ARPU: price rises, advertising, the extra-member fee.",
        r_t="Netflix's revenue tree and the levers it pulled (approximate)",
        r_box=[("Paid members", "≈ 300m (end of 2024)"), ("ARPU", "≈ $11 a month"), ("Months", "12"), ("Revenue", "≈ $39bn in 2024")],
        r_m=[("Paid sharing (from 2023)", "people using an account outside the home now pay for it", "green"),
             ("Ad-supported plan (Nov 2022)", "a cheaper way in for price-sensitive viewers", "green"),
             ("Churn, the leak", "cancel in one click: new shows, local hits and live events keep members", "red")],
        r_a=[("Price rises", "on the plans without ads, market by market", "blue"),
             ("Advertising", "advertisers pay on the ad plan: a second payer", "blue"),
             ("Extra-member fee", "paid on top of the main plan", "blue")],
        r_ml="More members", r_al="More revenue per member",
        r_note="Since 2025 Netflix no longer reports member numbers: it asks to be judged on revenue and operating margin.",
    ),
    "es": dict(
        s_desc="Descripción: ingresos y gasto en contenido de Netflix, aproximados: en 2019, ingresos de 20,2 mil millones de dólares y contenido de "
               "13,9 (69 por ciento); en 2021, 29,7 y 17,7 (60 por ciento); en 2024, 39,0 y 17 (44 por ciento). El contenido por suscriptor y año bajó "
               "de unos 83 a 56 dólares y el margen operativo subió de un 13 a un 27 por ciento.",
        s_t="Netflix: ingresos y gasto en contenido, mil M$ (aproximado)",
        s_rev="ingresos", s_cont="gasto en contenido", s_pct="%s de los ingresos",
        s_r=[("Contenido por suscriptor y año", "≈ 83 $ (2019) → ≈ 56 $ (2024)", "blue"),
             ("Contenido / ingresos", "≈ 69% → ≈ 44%: el coste fijo se diluye", "orange"),
             ("Margen operativo", "≈ 13% → ≈ 21% → ≈ 27%", "green"),
             ("Por tanto", "cada nuevo suscriptor es casi todo margen", "green")],
        r_desc="Descripción: los ingresos de Netflix como suscriptores de pago, unos 300 millones, por ARPU, unos 11 dólares al mes, por 12, unos 39.000 "
               "millones de dólares en 2024. Palancas sobre los suscriptores: las cuentas compartidas de pago desde 2023 y el plan con anuncios desde "
               "noviembre de 2022; la tasa de abandono es la fuga. Palancas sobre el ARPU: subidas de precio, publicidad y la cuota de miembro extra.",
        r_t="El árbol de ingresos de Netflix y las palancas que movió (aproximado)",
        r_box=[("Suscriptores", "≈ 300 M (final de 2024)"), ("ARPU", "≈ 11 $ al mes"), ("Meses", "12"), ("Ingresos", "≈ 39 mil M$ en 2024")],
        r_m=[("Cuentas compartidas (desde 2023)", "quien usa una cuenta fuera de casa ahora paga por ella", "green"),
             ("Plan con anuncios (nov. 2022)", "una entrada más barata para quien mira el precio", "green"),
             ("Abandono (churn), la fuga", "se cancela con un clic: series, éxitos locales y directos retienen", "red")],
        r_a=[("Subidas de precio", "en los planes sin anuncios, mercado a mercado", "blue"),
             ("Publicidad", "pagan los anunciantes: un segundo pagador", "blue"),
             ("Cuota de miembro extra", "se paga encima del plan principal", "blue")],
        r_ml="Más suscriptores", r_al="Más ingreso por suscriptor",
        r_note="Desde 2025 Netflix ya no publica su número de suscriptores: pide que se la juzgue por ingresos y margen operativo.",
    ),
}


def md_scale(L):
    """Netflix: revenue against content cash spend in 2019, 2021 and 2024; the fixed content bill diluted by more members."""
    w = W_MED[L]
    s = Svg(640, 300, w["s_desc"])
    s.text(20, 18, w["s_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 248, 4.8, 54
    for i, (yr, rev, cont, mem, om) in enumerate(NFX):
        x = 40 + i * 92
        s.rect(x, base - rev * k, bw, rev * k, fill=C["blue_s"], stroke=C["blue"], rx=2)
        s.rect(x + 8, base - cont * k, bw - 16, cont * k, fill=C["orange"], stroke=C["orange"], rx=1, opacity=0.9)
        s.text(x + bw / 2, base - rev * k - 6, n(L, rev, 1), size=10.5, bold=True, color="blue")
        s.text(x + bw / 2, base - cont * k / 2 - 3, n(L, cont, 1), size=10, bold=True, color="white")
        s.text(x + bw / 2, base - cont * k / 2 + 11, pct(L, 100 * cont / rev), size=9.5, color="white")
        s.text(x + bw / 2, base + 14, yr, size=10.5, bold=True)
    s.line(30, base, 310, base, color="muted")
    s.legend(30, 290, [("blue", w["s_rev"]), ("orange", w["s_cont"])], size=10)
    nrows(s, 330, 44, 290, w["s_r"], rh=56, size=10.5)
    return s.render()


def md_rev(L):
    """Netflix: revenue = paid members × ARPU × 12, with the levers on each branch and churn as the leak."""
    w = W_MED[L]
    s = Svg(640, 320, w["r_desc"])
    s.text(20, 18, w["r_t"], size=11.5, bold=True, anchor="start")
    xs, ws = [20, 182, 344, 446], [138, 138, 78, 174]
    ops = ["×", "×", "="]
    for i, ((t, b), x, bw) in enumerate(zip(w["r_box"], xs, ws)):
        s.box(x, 32, bw, 50, b, title=t, tone="solid_blue" if i == 3 else ("green" if i == 0 else ("blue" if i == 1 else "grey")),
              size=10, title_size=10.5)
        if i < 3:
            s.text(x + bw + 12, 57, ops[i], size=14, bold=True, color="blue", valign="middle")
    s.arrow(89, 84, 89, 104, color="green", sw=1.4)
    s.arrow(251, 84, 400, 104, color="blue", sw=1.4)
    s.text(20, 118, w["r_ml"], size=10.5, bold=True, color="green", anchor="start")
    s.text(330, 118, w["r_al"], size=10.5, bold=True, color="blue", anchor="start")
    for col, (x, items) in enumerate([(20, w["r_m"]), (330, w["r_a"])]):
        for j, (t, b, tone) in enumerate(items):
            s.box(x, 126 + j * 52, 290, 46, b, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=12)
    s.text(20, 306, w["r_note"], size=10.5, color="muted", anchor="start")
    return s.render()
# @@END p3


# @@PART p4
# ------------------------------------------------------------------ 10 industrial B2B: Termoibérica (the teacher's fictional class case)
# Case figures from the class case (sales, staff, margin, installers, Exhibit 1 KPIs); the unit price and costs of ind_price are the
# assumptions of worked example 5 (€4,000 a unit, 70% variable, 40,000 units).
W_IND = {
    "en": dict(
        f_desc="Description: the value system of an industrial maker that sells through professionals: component suppliers, the plant, distributors, "
               "installers who choose and fit the brand, and the end customer; low-cost rivals press on price and subsidies pull demand. Bottom: where "
               "100 euros of sales typically go, about 70 variable, 20 fixed and a 10 margin.",
        f_t="The value system: the channel chooses the brand",
        boxes=[("Component suppliers", "compressors, exchangers, electronics"), ("Plant", "assembly, quality, R&D"),
               ("Distributors", "stock, credit, delivery"), ("Installers", "recommend, fit and service: choose the brand"),
               ("End customer", "buys comfort and a low bill, rarely a brand")],
        f_rival="low-cost rivals: lower prices", f_subs="subsidies, rules: pull demand",
        loop1="training, certification, loyalty points", loop2="warranty, spare parts, service",
        f_cost="Where €100 of sales go (typical maker)",
        segs=["components 55", "labour 10", "5", "plant 8", "4", "sales 8", "margin 10"],
        var="variable ≈ 70", fix="fixed ≈ 20",
        f_leg1="5 = logistics and warranty; plant = overheads and depreciation; 4 = R&D;",
        f_leg2="sales = sales, marketing and the installer programme",
        f_kpi="KPIs: lead time, warranty claims per 100 units, certified installers, plant OEE, service revenue",
        # case: one big number, who chooses the brand, and what keeps the installers loyal
        c_desc="Description: 92 percent of Termoibérica's sales go through installers and professional distributors, who choose the brand; the "
               "other 8 percent go through other channels. Four things keep its 1,400 certified installers recommending it: training and "
               "certification, a points programme, service with spare parts and short lead times, and a reliable product designed for the "
               "Mediterranean climate. Result in 2023: 23 percent of the Iberian market, 184 million euros of sales and a 9.8 percent operating margin.",
        c_t="Who chooses the brand at Termoibérica (the class case, 2023)",
        c_big="92%", c_bigl="of sales go through\ninstallers and distributors", c_via="via the channel", c_other="other 8%",
        c_why="What keeps 1,400 installers recommending it",
        c_dr=[("Training and certification", "the company trains and certifies them"), ("Points programme", "rewards their loyalty"),
              ("Service", "spare parts, warranty, short lead times"), ("A product they trust", "reliable, built for the Mediterranean climate")],
        c_res="Result: 23% of the Iberian market, €184m of sales, 9.8% operating margin, while homeowners hardly know the brand",
        # case: matching the price
        p_desc="Description: worked example 5. A heat pump at 4,000 euros with 2,800 of variable cost leaves 1,200 of contribution; at 3,200 it leaves 400. "
               "Earning today's 48 million euros would then take 120,000 units instead of 40,000.",
        p_t="One heat pump, today and at the rivals' price (€, worked example 5)",
        p_today="today", p_cut="price −20%", p_var="variable cost", p_contr="contribution",
        p_vol="Units for the same €48m", p_u1="40,000\ntoday", p_u2="120,000\nneeded",
        p_r=[("Today", "€1,200 × 40,000 = **€48m**"), ("Price −20%", "3,200 − 2,800 = **€400** a unit"),
             ("To stand still", "48m / 400 = **120,000** units (×3)"), ("So", "**differentiate** on the channel")],
        # case: the KPIs by country
        k_desc="Description: Exhibit 1 of the class case for 2026. Spain and Portugal: 1,400 certified installers, lead time 2 weeks, 1.1 warranty claims "
               "per 100 units, operating margin 10.1 percent. Mexico: 35, 6 weeks, 4.8, minus 8.5 percent. Chile: 22, 12 weeks, 2.6, minus 3.2 "
               "percent. Morocco: 0 installers, 5 weeks, no data, minus 21 percent.",
        k_t="The KPIs that decide, by market (Exhibit 1 of the case, 2026)",
        mk=["Iberia", "Mexico", "Chile", "Morocco"],
        k_p=["Certified installers", "Lead time (weeks)", "Warranty claims per 100 units", "Operating margin"],
        k_na="n/a",
    ),
    "es": dict(
        f_desc="Descripción: el sistema de valor de un fabricante industrial que vende a través de profesionales: proveedores de componentes, la planta, "
               "los distribuidores, los instaladores que eligen e instalan la marca y el cliente final; los rivales de bajo coste presionan el precio y "
               "las subvenciones tiran de la demanda. Abajo: a dónde van normalmente 100 euros de ventas, unos 70 variables, 20 fijos y 10 de margen.",
        f_t="El sistema de valor: el canal elige la marca",
        boxes=[("Proveedores de componentes", "compresores, intercambiadores, electrónica"), ("Planta", "montaje, calidad, I+D"),
               ("Distribuidores", "stock, crédito, reparto"), ("Instaladores", "recomiendan, instalan y mantienen: eligen la marca"),
               ("Cliente final", "compra confort y una factura baja, rara vez una marca")],
        f_rival="rivales baratos: precios más bajos", f_subs="subvenciones, normas",
        loop1="formación, certificación, puntos de fidelidad", loop2="garantía, recambios, servicio",
        f_cost="A dónde van 100 € de ventas (fabricante típico)",
        segs=["componentes 55", "personal 10", "5", "planta 8", "4", "ventas 8", "margen 10"],
        var="variables ≈ 70", fix="fijos ≈ 20",
        f_leg1="personal = mano de obra directa; 5 = logística y garantías; planta = gastos generales y amortización;",
        f_leg2="4 = I+D; ventas = ventas, marketing y el programa de instaladores",
        f_kpi="KPI: plazo de entrega, reclamaciones por 100 equipos, instaladores certificados, OEE, ingresos de servicio",
        c_desc="Descripción: el 92 por ciento de las ventas de Termoibérica pasa por instaladores y distribuidores profesionales, que eligen la "
               "marca; el otro 8 por ciento va por otros canales. Cuatro cosas hacen que sus 1.400 instaladores certificados la recomienden: la "
               "formación y la certificación, un programa de puntos, el servicio con recambios y plazos cortos, y un producto fiable diseñado para el "
               "clima mediterráneo. Resultado en 2023: el 23 por ciento del mercado ibérico, 184 millones de euros de ventas y un margen operativo "
               "del 9,8 por ciento.",
        c_t="Quién elige la marca en Termoibérica (el caso de clase, 2023)",
        c_big="92%", c_bigl="de las ventas pasa por\ninstaladores y distribuidores", c_via="por el canal", c_other="otros 8%",
        c_why="Qué hace que 1.400 instaladores la recomienden",
        c_dr=[("Formación y certificación", "la empresa los forma y certifica"), ("Programa de puntos", "premia su fidelidad"),
              ("Servicio", "recambios, garantía, plazos cortos"), ("Un producto de confianza", "fiable, pensado para el clima mediterráneo")],
        c_res="Resultado: 23% del mercado ibérico, 184 M€ de ventas y 9,8% de margen operativo, aunque los hogares apenas conocen la marca",
        p_desc="Descripción: ejemplo resuelto 5. Una bomba de calor a 4.000 euros con 2.800 de coste variable deja 1.200 de contribución; a 3.200 deja 400. "
               "Ganar los 48 millones de euros de hoy exigiría entonces 120.000 equipos en lugar de 40.000.",
        p_t="Una bomba de calor, hoy y al precio de los rivales (€, ejemplo resuelto 5)",
        p_today="hoy", p_cut="precio −20%", p_var="coste variable", p_contr="contribución",
        p_vol="Equipos para los mismos 48 M€", p_u1="40.000\nhoy", p_u2="120.000\nnecesarios",
        p_r=[("Hoy", "1.200 € × 40.000 = **48 M€**"), ("Precio −20%", "3.200 − 2.800 = **400 €** por equipo"),
             ("Para quedarse igual", "48 M€ / 400 € = **120.000** (×3)"), ("Por tanto", "**diferenciarse** con el canal")],
        k_desc="Descripción: anexo 1 del caso de clase, 2026. España y Portugal: 1.400 instaladores certificados, plazo de entrega de 2 semanas, 1,1 "
               "reclamaciones en garantía por cada 100 equipos, margen operativo del 10,1 por ciento. México: 35, 6 semanas, 4,8, menos 8,5 por ciento. "
               "Chile: 22, 12 semanas, 2,6, menos 3,2 por ciento. Marruecos: 0 instaladores, 5 semanas, sin dato, menos 21 por ciento.",
        k_t="Los KPI que deciden, por mercado (anexo 1 del caso, 2026)",
        mk=["Iberia", "México", "Chile", "Marruecos"],
        k_p=["Instaladores certificados", "Plazo de entrega (sem.)", "Reclamaciones por 100 equipos", "Margen operativo"],
        k_na="s. d.",
    ),
}

_IND_TONES = ["grey", "solid_blue", "grey", "solid_orange", "white"]


def _ind_system(s, boxes, rival, subs, loop1, loop2, y0=58, bh=74):
    """The B2B2C chain: five boxes, pressures above, the plant-installer loop below. Returns the bottom y of the loop label."""
    bw, gap, x0 = 108, 20, 10
    xs = [x0 + i * (bw + gap) for i in range(5)]
    for i, ((ti, tx), x) in enumerate(zip(boxes, xs)):
        s.box(x, y0, bw, bh, tx, title=ti, tone=_IND_TONES[i], size=9.5, title_size=10.5)
        if i:
            s.arrow(x - gap + 1, y0 + bh / 2, x - 2, y0 + bh / 2, color="fg", sw=1.4)
    # pressures above
    cx_r = (xs[2] + xs[3] + bw) / 2
    s.pill(cx_r, 24, rival, tone="red", size=9.5, anchor="middle", h=20)
    s.arrow(cx_r, 45, cx_r, y0 - 2, color="red", sw=1.3, dash="4 3")
    cx_s = xs[4] + bw / 2
    wsub = text_width(subs, 9.5, True) + 18
    s.pill(min(cx_s, 630 - wsub / 2), 24, subs, tone="green", size=9.5, anchor="middle", h=20)
    s.arrow(cx_s, 45, cx_s, y0 - 2, color="green", sw=1.3)
    # the loop between plant and installers
    a, b, yb = xs[1] + bw / 2, xs[3] + bw / 2, y0 + bh
    s.path("M%s,%s L%s,%s L%s,%s L%s,%s" % (a, yb + 2, a, yb + 18, b, yb + 18, b, yb + 2), color="blue", sw=1.5, head="both")
    s.text((a + b) / 2, yb + 32, loop1 + "  →", size=9.5, color="blue", bold=True)
    s.text((a + b) / 2, yb + 45, "←  " + loop2, size=9.5, color="green", bold=True)
    return yb + 45


def ind_frame(L):
    """Framework: the value system of a B2B2C industrial maker and where €100 of its sales go, with no company."""
    w = W_IND[L]
    s = Svg(640, 310, w["f_desc"])
    s.text(10, 16, w["f_t"], size=11.5, bold=True, anchor="start")
    yb = _ind_system(s, w["boxes"], w["f_rival"], w["f_subs"], w["loop1"], w["loop2"])
    y = yb + 22
    s.text(10, y, w["f_cost"], size=10.5, bold=True, anchor="start")
    vals = [55, 10, 5, 8, 4, 8, 10]
    cols = [C["blue"], "#5b7fe0", "#8fa6ea", C["orange"], "#d27a45", "#e0a07a", C["green"]]
    e = hseg(s, 10, y + 30, 620, 24, list(zip(w["segs"], vals, cols)), size=9.5)
    brace(s, e[0], e[3], y + 28, w["var"], color="blue", up=True)
    brace(s, e[3], e[6], y + 28, w["fix"], color="orange", up=True)
    s.text(10, y + 70, w["f_leg1"], size=9.5, color="muted", anchor="start")
    s.text(10, y + 83, w["f_leg2"], size=9.5, color="muted", anchor="start")
    s.text(10, y + 100, w["f_kpi"], size=10, anchor="start", bold=True)
    return s.render()


def ind_chain(L):
    """Case: one big number, 92% of Termoibérica's sales chosen by a professional, with the four things that keep its installers loyal."""
    w = W_IND[L]
    s = Svg(640, 272, w["c_desc"])
    s.text(10, 16, w["c_t"], size=11.5, bold=True, anchor="start")
    s.text(125, 92, w["c_big"], size=56, bold=True, color="orange")
    s.text(125, 116, w["c_bigl"], size=10.5, color="fg")
    e = hseg(s, 20, 156, 210, 22, [(w["c_via"], 92, C["orange"]), ("", 8, "#8d99ab")], size=10)
    s.text(230, 194, w["c_other"], size=9.5, color="muted", anchor="end")
    s.text(268, 42, w["c_why"], size=11, bold=True, anchor="start")
    for i, (t, b) in enumerate(w["c_dr"]):
        x, y = 268 + (i % 2) * 182, 52 + (i // 2) * 70
        s.box(x, y, 172, 60, b, title=t, tone="blue", size=10, title_size=10.5)
    s.arrow(264, 117, 236, 117, color="blue", sw=1.6)
    s.box(10, 212, 620, 44, w["c_res"], tone="green", size=10.5, bold=True)
    return s.render()


def ind_price(L):
    """Case: worked example 5, matching a 20% price cut needs three times the volume."""
    w = W_IND[L]
    s = Svg(640, 300, w["p_desc"])
    s.text(10, 18, w["p_t"], size=11.5, bold=True, anchor="start")
    base, k, bw = 236, 0.045, 64
    for i, (lab, p) in enumerate([(w["p_today"], 4000), (w["p_cut"], 3200)]):
        x = 40 + i * 100
        vstack(s, x, base, bw, k, [(2800, "#8d99ab", None), (p - 2800, C["green"] if i == 0 else C["red"], None)])
        s.text(x + bw / 2, base - 2800 * k / 2, eur(L, 2800), size=10, color="white", bold=True, valign="middle")
        s.text(x + bw / 2, base - (2800 + (p - 2800) / 2) * k, eur(L, p - 2800), size=10, color="white", bold=True, valign="middle")
        s.text(x + bw / 2, base - p * k - 6, eur(L, p), size=10.5, bold=True)
        s.text(x + bw / 2, base + 14, lab, size=10, bold=True)
    s.line(30, base, 214, base, color="muted")
    s.legend(30, 270, [("grey", w["p_var"]), ("green", w["p_contr"])], size=10)
    # volume needed
    s.text(300, 50, w["p_vol"], size=10.5, bold=True)
    kv = 0.0014
    for i, (u, lab, c) in enumerate([(40000, w["p_u1"], C["blue"]), (120000, w["p_u2"], C["red"])]):
        x = 250 + i * 70
        s.rect(x, base - u * kv, 46, u * kv, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 23, base + 14, lab, size=9.5, bold=True, color="blue" if i == 0 else "red")
    s.line(240, base, 370, base, color="muted")
    nrows(s, 395, 44, 235, [w["p_r"][0], w["p_r"][1], w["p_r"][2] + ("red",), w["p_r"][3] + ("green",)], rh=50, size=10)
    return s.render()


def ind_kpi(L):
    """Case: Exhibit 1 KPIs by market; where the installer network and short lead times exist, the margin is positive."""
    w = W_IND[L]
    s = Svg(640, 300, w["k_desc"])
    s.text(10, 18, w["k_t"], size=11.5, bold=True, anchor="start")
    data = [[1400, 35, 22, 0], [2, 6, 12, 5], [1.1, 4.8, 2.6, None], [10.1, -8.5, -3.2, -21.0]]
    good = [True, False, False, True]   # higher is better?
    fmt = [lambda v: n(L, v), lambda v: n(L, v), lambda v: n(L, v, 1), lambda v: n(L, v, 1) + "%"]
    pw, ph = 300, 118
    for p in range(4):
        px, py = 10 + (p % 2) * (pw + 20), 34 + (p // 2) * (ph + 12)
        s.rect(px, py, pw, ph, fill="grey", stroke="light", rx=6)
        s.text(px + 10, py + 16, w["k_p"][p], size=10.5, bold=True, anchor="start")
        vals = data[p]
        top = max(abs(v) for v in vals if v is not None)
        if p == 3:
            zero, k = py + 54, 28 / 21.0
        else:
            zero, k = py + 92, 58.0 / top
        s.line(px + 10, zero, px + pw - 10, zero, color="muted")
        for j, v in enumerate(vals):
            bx = px + 22 + j * 70
            s.text(bx + 18, py + ph - 6 if p != 3 else py + ph - 6, w["mk"][j], size=9.5, color="muted")
            if v is None:
                s.text(bx + 18, zero - 6, w["k_na"], size=9.5, color="muted")
                continue
            iber = j == 0
            c = C["green"] if (iber if p < 3 else v > 0) else C["red"]
            if p == 3:
                hh = abs(v) * k
                y = zero - hh if v > 0 else zero
                s.rect(bx, y, 36, max(hh, 1.5), fill=c, stroke=c, rx=2, opacity=0.85)
                s.text(bx + 18, (y - 4) if v > 0 else (y + hh + 11), fmt[p](v), size=9.5, bold=True, color="green" if v > 0 else "red")
            else:
                hh = max(abs(v) * k, 1.5)
                s.rect(bx, zero - hh, 36, hh, fill=c, stroke=c, rx=2, opacity=0.85)
                s.text(bx + 18, zero - hh - 4, fmt[p](v), size=9.5, bold=True, color="green" if iber else "red")
    return s.render()


# ------------------------------------------------------------------ 11 construction: Ferrovial
# Approximate or illustrative: the revenue and profit split per €100 of revenue, the fixed-price contract and the concession cash flows.
W_CON = {
    "en": dict(
        f_desc="Description: the contract web of a building project: banks lend to the developer, buyers pay it, the town hall grants permits, the "
               "developer pays a fixed price to the general contractor and a fee to architects; the contractor buys materials and pays subcontractors "
               "last. Right: a new home's price, land 30, construction 45, soft costs 8, finance and sales 5, developer margin 12 percent. Bottom: the "
               "frame for public-sector cases, from objective to outcome per euro.",
        web=[("Banks", "debt", "grey"), ("Developer", "buys land, funds, sells or leases", "solid_blue"), ("Buyers", "pay price or rent", "grey"),
             ("Town hall", "permits, zoning", "grey"), ("General contractor", "fixed price; carries the execution risk", "orange"),
             ("Architects, engineers", "2–10% of cost", "purple"), ("Materials, machinery", "cement, rental", "grey"),
             ("Subcontractors", "trades, paid at the end", "grey"), ("Risk", "flows down the chain", "red")],
        lk=["loans", "€ price, rent", "permits", "fixed price", "design fee", "supplies", "trades, paid last"],
        hp_t="Where a new home's price goes", hp=["Land 30%", "Construction 45%", "(GC margin only 3–5%)", "Soft costs 8%", "Finance, sales 5%",
                                                  "Developer margin 12%"],
        pub_t="Public-sector case: scarce money, policy outcomes",
        pub=[("Objective", "e.g. cut waiting times, access, decarbonise", "blue"), ("Funding constraint", "taxes, EU funds, user fees, debt", "orange"),
             ("Delivery", "direct, tender or PPP; outcome-based pay", "grey"), ("Outcome per €", "waiting days, cost per patient, utilisation", "green")],
        pub_lk=["within", "via", "yields"], pub_back="benchmark with other regions and reset the objective",
        v_desc="Description: per 100 euros of Ferrovial's revenue, illustrative: construction 85, toll roads 8, airports and other 7. Of about 8.5 euros "
               "of operating profit, construction earns about 3.0, toll roads about 4.8, the rest about 0.7.",
        v_t="Per €100 of Ferrovial's revenue: who brings the sales, who earns (illustrative)",
        v_rev="Revenue", v_prof="Operating\nprofit",
        v_seg=["construction 85", "toll roads 8", "7"], v_pseg=["construction ≈ 35%", "toll roads ≈ 56%", ""],
        v_lab8="toll roads", v_lab7="airports, other",
        v_r=[("Construction", "€85 × 3.5% margin ≈ **€3.0**", "blue"), ("Toll roads", "€8 × 60% margin ≈ **€4.8**", "green"),
             ("Airports, other", "€7 × 10% margin ≈ **€0.7**", "blue"), ("So", "8% of revenue, **over half the profit**", "green")],
        x_desc="Description: margin on an illustrative 100-million-euro fixed-price contract. As budgeted, cost 96.5 and margin 3.5 million; if cost runs "
               "2 percent over, the margin falls to 1.6; at 4 percent over, it becomes a loss of 0.4 million.",
        x_t="A €100m fixed-price contract: the margin when costs overrun (€m, illustrative)",
        x_rows=["as budgeted:\ncost €96.5m", "cost +2%:\n€98.4m", "cost +4%:\n€100.4m"],
        x_r=[("Price fixed at signing", "**€100m** for the whole works", "blue"), ("Budgeted cost", "€96.5m: margin **€3.5m (3.5%)**", "blue"),
             ("Cost +4%", "+€3.9m: margin **−€0.4m**", "red"), ("Who pays the overrun", "the **contractor**, not the client", "orange")],
        x_note="Protections: contingency in the bid, price-revision clauses, joint ventures that share the risk.",
        t_desc="Description: illustrative cash flows of a toll-road concession: minus 25 million euros a year in years 1 to 4 to build it, then tolls of 6 "
               "million in year 5 growing 3 percent a year to year 40. IRR about 7 percent and NPV at 6 percent about plus 15 million; with 20 percent "
               "less traffic, IRR about 5.6 percent and NPV about minus 5 million.",
        t_t="A toll-road concession: build, then collect for decades (€m, illustrative)",
        t_build="build", t_op="operate: tolls grow with traffic and toll rates", t_yr="years",
        t_r=[("Build, years 1–4", "**−€100m** of equity and debt", "orange"), ("Operate, years 5–40", "tolls **€6m** a year, +3% a year", "green"),
             ("Return", "IRR ≈ **7%**; NPV at 6% ≈ **+€15m**", "blue"), ("Traffic −20%", "IRR ≈ 5.6%; NPV ≈ **−€5m**", "red")],
    ),
    "es": dict(
        f_desc="Descripción: la red de contratos de un proyecto de edificación: los bancos prestan a la promotora, los compradores le pagan, el "
               "ayuntamiento concede las licencias, la promotora paga un precio cerrado a la constructora y unos honorarios a los arquitectos; la "
               "constructora compra materiales y paga a los subcontratistas al final. A la derecha, el precio de una vivienda nueva: suelo 30, "
               "construcción 45, costes indirectos 8, financiación y comercialización 5, margen de la promotora 12 por ciento. Abajo: el marco de los "
               "casos del sector público, del objetivo al resultado por euro.",
        web=[("Bancos", "deuda", "grey"), ("Promotora", "compra suelo, financia, vende o alquila", "solid_blue"), ("Compradores", "pagan precio o renta", "grey"),
             ("Ayuntamiento", "licencias, urbanismo", "grey"), ("Constructora", "precio cerrado; asume el riesgo de ejecución", "orange"),
             ("Arquitectos, ingenieros", "2–10% del coste", "purple"), ("Materiales", "cemento, maquinaria", "grey"),
             ("Subcontratistas", "gremios, cobran al final", "grey"), ("Riesgo", "baja por la cadena", "red")],
        lk=["préstamos", "€ precio, renta", "licencias", "precio cerrado", "honorarios", "suministros", "gremios, cobran los últimos"],
        hp_t="Precio de una vivienda nueva", hp=["Suelo 30%", "Construcción 45%", "(la constructora solo\ngana un 3–5%)",
                                                              "Costes indirectos 8%", "Financiación, venta 5%", "Promotora: margen 12%"],
        pub_t="Caso del sector público: dinero escaso, resultados de política pública",
        pub=[("Objetivo", "p. ej., reducir listas de espera, acceso, descarbonizar", "blue"),
             ("Restricción presupuestaria", "impuestos, fondos UE, tasas, deuda", "orange"),
             ("Prestación", "directa, licitación o CPP; pago por resultados", "grey"),
             ("Resultado por €", "días de espera, coste por paciente, utilización", "green")],
        pub_lk=["con", "vía", "da"], pub_back="compara con otras regiones y redefine el objetivo",
        v_desc="Descripción: por cada 100 euros de ingresos de Ferrovial, ilustrativo: construcción 85, autopistas 8, aeropuertos y otros 7. De unos 8,5 "
               "euros de beneficio operativo, la construcción gana unos 3,0, las autopistas unos 4,8 y el resto unos 0,7.",
        v_t="Por cada 100 € de ingresos de Ferrovial: quién vende y quién gana (ilustrativo)",
        v_rev="Ingresos", v_prof="Beneficio\noperativo",
        v_seg=["construcción 85", "autopistas 8", "7"], v_pseg=["construcción ≈ 35%", "autopistas ≈ 56%", ""],
        v_lab8="autopistas", v_lab7="aeropuertos, otros",
        v_r=[("Construcción", "85 € × 3,5% de margen ≈ **3,0 €**", "blue"), ("Autopistas", "8 € × 60% de margen ≈ **4,8 €**", "green"),
             ("Aeropuertos, otros", "7 € × 10% de margen ≈ **0,7 €**", "blue"), ("Por tanto", "8% de los ingresos, **más de la mitad del beneficio**", "green")],
        x_desc="Descripción: margen de un contrato ilustrativo a precio cerrado de 100 millones de euros. Según presupuesto, coste de 96,5 y margen de 3,5 "
               "millones; si el coste se desvía un 2 por ciento, el margen baja a 1,6; con un 4 por ciento, se convierte en una pérdida de 0,4 millones.",
        x_t="Un contrato de 100 M€ a precio cerrado: el margen si hay sobrecostes (M€, ilustrativo)",
        x_rows=["según presupuesto:\ncoste 96,5 M€", "coste +2%:\n98,4 M€", "coste +4%:\n100,4 M€"],
        x_r=[("Precio cerrado al firmar", "**100 M€** por toda la obra", "blue"), ("Coste presupuestado", "96,5 M€: margen **3,5 M€ (3,5%)**", "blue"),
             ("Coste +4%", "+3,9 M€: margen **−0,4 M€**", "red"), ("Quién paga el sobrecoste", "la **constructora**, no el cliente", "orange")],
        x_note="Protecciones: imprevistos en la oferta, cláusulas de revisión de precios, uniones temporales que reparten el riesgo.",
        t_desc="Descripción: flujos de caja ilustrativos de una concesión de autopista: menos 25 millones de euros al año entre los años 1 y 4 para "
               "construirla y después peajes de 6 millones en el año 5 que crecen un 3 por ciento al año hasta el año 40. TIR de cerca del 7 por ciento "
               "y VAN al 6 por ciento de unos más 15 millones; con un 20 por ciento menos de tráfico, TIR de cerca del 5,6 por ciento y VAN de unos menos 5 millones.",
        t_t="Una concesión de autopista: construir y cobrar durante décadas (M€, ilustrativo)",
        t_build="obra", t_op="explotación: los peajes crecen con el tráfico y las tarifas", t_yr="años",
        t_r=[("Obra, años 1–4", "**−100 M€** de capital y deuda", "orange"), ("Explotación, años 5–40", "peajes de **6 M€** al año, +3% anual", "green"),
             ("Rentabilidad", "TIR ≈ **7%**; VAN al 6% ≈ **+15 M€**", "blue"), ("Tráfico −20%", "TIR ≈ 5,6%; VAN ≈ **−5 M€**", "red")],
    ),
}


def con_frame(L):
    """Framework: the contract web of a building project, where a new home's price goes, and the public-sector frame (no company)."""
    w = W_CON[L]
    s = Svg(640, 336, w["f_desc"])
    rows_y, xs, ws = [24, 98, 172], [20, 150, 320], [90, 130, 90]
    for i, (ti, tx, tone) in enumerate(w["web"]):
        r, c = divmod(i, 3)
        s.box(xs[c], rows_y[r], ws[c], 46, tx, title=ti, tone=tone, size=9.5, title_size=10 if c != 1 else 10.5)
    lk = w["lk"]
    s.arrow(111, 47, 149, 47, color="muted", label=lk[0], lsize=9.5, loff=(0, -27))
    s.arrow(319, 47, 281, 47, color="green", label=lk[1], lsize=9.5, loff=(0, -27))
    s.path("M65,97 L65,84 L170,84 L170,71", color="muted", sw=1.3, head="end")
    s.text(112, 80, lk[2], size=9.5, color="muted")
    s.arrow(215, 71, 215, 97, color="orange", sw=1.3, label=lk[3], lsize=9.5, lpos=0.73, loff=(-6, 4), lanchor="end")
    s.path("M265,71 L265,82 L365,82 L365,97", color="purple", sw=1.3, head="end")
    s.text(318, 78, lk[4], size=9.5, color="purple")
    s.path("M65,171 L65,158 L170,158 L170,145", color="muted", sw=1.3, head="end")
    s.text(112, 154, lk[5], size=9.5, color="muted")
    s.arrow(215, 145, 215, 171, color="orange", sw=1.3, label=lk[6], lsize=9.5)
    s.text(536, 16, w["hp_t"], size=10.5, bold=True)
    hp = w["hp"]
    y, mids = 24, []
    for v, c in [(30, C["orange"]), (45, C["blue"]), (8, C["purple"]), (5, "#576274"), (12, C["green"])]:
        hh = 194 * v / 100
        s.rect(444, y, 48, hh, fill=c, stroke="white", rx=0, sw=1, opacity=0.9)
        mids.append(y + hh / 2)
        y += hh
    s.text(500, mids[0] + 4, hp[0], size=10, anchor="start", bold=True)
    s.text(500, mids[1] - 6, hp[1], size=10, anchor="start", bold=True)
    s.text(500, mids[1] + 8, hp[2], size=9.5, anchor="start", color="muted")
    s.text(500, mids[2] + 2, hp[3], size=10, anchor="start")
    s.text(500, mids[3] + 6, hp[4], size=10, anchor="start")
    s.text(500, mids[4] + 4, hp[5], size=10, anchor="start", bold=True, color="green")
    s.text(10, 242, w["pub_t"], size=11, bold=True, anchor="start")
    bw, gap = 130, 37
    for i, (ti, tx, tone) in enumerate(w["pub"]):
        s.box(8 + i * (bw + gap), 250, bw, 54, tx, title=ti, tone=tone, size=9.5, title_size=10.5)
        if i:
            x1 = 8 + i * (bw + gap) - gap
            s.arrow(x1 + 1, 277, x1 + gap - 2, 277, color="fg", sw=1.3, label=w["pub_lk"][i - 1], lsize=9.5)
    a, b = 8 + 3 * (bw + gap) + bw / 2, 8 + bw / 2
    # the loop back: down from the result, along under the chain, up into the objective
    s.path("M%s,305 V312 Q%s,316 %s,316 H%s Q%s,316 %s,312 V307" % (a, a, a - 4, b + 4, b, b), color="blue", sw=1.3, head="end", dash="4 3")
    s.text((a + b) / 2, 330, w["pub_back"], size=9.5, color="blue")
    return s.render()


def con_pool(L):
    """Case: Ferrovial, construction brings most of the revenue, toll roads most of the profit (illustrative per €100 of revenue)."""
    w = W_CON[L]
    s = Svg(640, 300, w["v_desc"])
    s.text(10, 18, w["v_t"], size=11.5, bold=True, anchor="start")
    x0, wb = 110, 520
    cols = [C["blue"], C["green"], "#8d99ab"]
    s.text(x0 - 10, 56, w["v_rev"], size=10.5, bold=True, anchor="end", valign="middle")
    e = hseg(s, x0, 42, wb, 28, list(zip(w["v_seg"], [85, 8, 7], cols)), size=10)
    s.text(e[3], 86, w["v_lab8"] + " 8  |  " + w["v_lab7"] + " 7", size=9.5, color="muted", anchor="end")
    s.text(x0 - 10, 132, w["v_prof"], size=10.5, bold=True, anchor="end", valign="middle")
    e2 = hseg(s, x0, 118, wb, 28, list(zip(w["v_pseg"], [3.0, 4.8, 0.7], cols)), size=10)
    nrows(s, 10, 172, 620, w["v_r"], rh=46, cols=2, size=10.5)
    return s.render()


def con_fixed(L):
    """Case: Ferrovial's construction arm, a fixed-price contract where a 4% cost overrun wipes out the margin (illustrative)."""
    w = W_CON[L]
    s = Svg(640, 300, w["x_desc"])
    s.text(10, 18, w["x_t"], size=11.5, bold=True, anchor="start")
    zero, k = 190, 26
    s.line(zero, 40, zero, 210, color="fg", sw=1.2)
    s.text(zero, 224, "0", size=10, color="muted")
    for i, (lab, m) in enumerate(zip(w["x_rows"], [3.5, 1.6, -0.4])):
        y = 52 + i * 54
        s.text(zero - 12, y + 14, lab, size=9.5, anchor="end", valign="middle")
        c = C["green"] if m > 0 else C["red"]
        x = zero if m > 0 else zero + m * k
        s.rect(x, y, abs(m) * k, 28, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(zero + max(m, 0) * k + 6, y + 14, ("+" if m > 0 else "") + n(L, m, 1), size=10.5, bold=True,
               color="green" if m > 0 else "red", anchor="start", valign="middle")
    nrows(s, 350, 40, 280, w["x_r"], rh=44, size=10)
    for i, ln in enumerate(wrap(w["x_note"], 610, 10)):
        s.text(10, 262 + i * 14, ln, size=10, color="muted", anchor="start")
    return s.render()


def con_toll(L):
    """Case: the cash-flow profile of a toll-road concession like Ferrovial's (illustrative): build, then decades of tolls."""
    w = W_CON[L]
    s = Svg(640, 300, w["t_desc"])
    s.text(10, 18, w["t_t"], size=11.5, bold=True, anchor="start")
    cf = [-25] * 4 + [6 * 1.03 ** j for j in range(36)]
    x0, zero, k, bw = 24, 150, 3.4, 7.4
    for i, v in enumerate(cf):
        x = x0 + i * 9
        c = C["orange"] if v < 0 else C["green"]
        s.rect(x, zero - v * k if v > 0 else zero, bw, abs(v) * k, fill=c, stroke=c, rx=1, opacity=0.85)
    s.line(x0 - 4, zero, x0 + 40 * 9, zero, color="fg", sw=1.2)
    for yr in (1, 5, 10, 20, 30, 40):
        x = x0 + (yr - 1) * 9 + bw / 2
        s.line(x, zero, x, zero + 4, color="muted")
    for yr in (10, 20, 30, 40):
        s.text(x0 + (yr - 1) * 9 + bw / 2, zero + 16, n(L, yr), size=9.5, color="muted")
    s.text(x0 + 18, zero + 25 * k + 30, w["t_build"], size=10, bold=True, color="orange")
    s.text(x0 + 40 * 9, zero + 32, w["t_yr"], size=9.5, color="muted", anchor="end")
    s.text(x0 + 4 * 9, 46, w["t_op"], size=10, bold=True, color="green", anchor="start")
    s.text(x0 + 39 * 9 + bw / 2, zero - 6 - cf[-1] * k, n(L, cf[-1], 1), size=9.5, bold=True, color="green")
    s.text(x0 + 4 * 9 + bw / 2, zero - 6 - 6 * k, n(L, 6), size=9.5, bold=True, color="green")
    s.text(x0 + 1.5 * 9 + bw / 2, zero + 25 * k + 14, n(L, -25), size=9.5, bold=True, color="orange")
    nrows(s, 400, 40, 230, w["t_r"], rh=48, size=10)
    return s.render()
# @@END p4
