"""Unit 6, generic strategies: the framework figure and the Starbucks case figures, in English (L="en") or Spanish (L="es").
Per-cup figures are illustrative and shared by every drawing: average café 2.50/2.10, McCafé 2.30/1.70, Starbucks 3.50/2.80,
mid-market chain 2.50/2.30 (price/unit cost)."""
from svg import Svg, C
from bilingual.common import money, num, pct, rows

CUPS = [("avg", 2.50, 2.10), ("mcc", 2.30, 1.70), ("sbx", 3.50, 2.80), ("mid", 2.50, 2.30)]

W = {
    "en": dict(
        avg="Average\ncafé", mcc="McCafé", sbx="Starbucks", mid="Mid-market\nchain",
        g_t="Porter's generic strategies", src="Source of advantage", scope="Competitive scope",
        low="Lower cost", uniq="Uniqueness", broad="Broad", narrow="Narrow",
        cl="Cost leadership", df="Differentiation", cf="Cost focus", dfo="Differentiation focus",
        cl_t="the lowest cost in the whole industry, at a price near the average",
        df_t="something unique that buyers across the market pay more for",
        cf_t="the lowest cost for one segment, niche or region",
        dfo_t="uniqueness for one narrow, demanding niche",
        stuck="stuck in the middle: neither",
        lv_t="The two levers of the margin", lv_s="margin = price − unit cost (green = margin)",
        lv_a="Average", lv_c="Cost\nleader", lv_d="Differen-\ntiator", lv_cost="cost ↓", lv_price="price ↑", margin="margin",
        frame="Description: left, Porter's grid, two sources of advantage by two scopes, with stuck in the middle at the centre; right, the two levers, "
              "a cost leader lowers the grey cost part of the bar and a differentiator raises the whole bar, the price.",
        # coffee grid
        cg_t="The coffee market on Porter's grid",
        cg_cl="McCafé", cg_cl_t="espresso drinks at fast-food prices, on automatic machines in restaurants it already runs",
        cg_df="Starbucks", cg_df_t="the third place: arabica it roasts itself, baristas, its own stores, a premium price",
        cg_cf="Supermarket capsules", cg_cf_t="the cheapest decent cup for people who drink coffee at home",
        cg_dfo="Specialty roasters", cg_dfo_t="single-origin beans and slow brewing for coffee connoisseurs",
        cg_mid="mid-market chains: average price, ordinary experience",
        cg_desc="Description: Porter's grid filled with the coffee market: McCafé in cost leadership, Starbucks in differentiation, supermarket capsules "
                "in cost focus, specialty roasters in differentiation focus, and mid-market chains stuck in the middle.",
        # two levers in one cup
        cup_t="Price, unit cost and margin per cup (illustrative €)",
        below="cost %s\nbelow average", above="price %s\nabove average", avgp="average price", avgc="average cost",
        cup_desc="Description: four bars of price per cup split into unit cost and margin: average café 2.50 and 2.10, McCafé 2.30 and 1.70, Starbucks "
                 "3.50 and 2.80, mid-market chain 2.50 and 2.30. McCafé's cost is 0.40 below the average; Starbucks' price is 1.00 above it.",
        # cost leadership waterfall
        wf_t="From the average café's cost to McCafé's (€ per cup)",
        wf_a="average\ncafé", wf_1="buying\nat scale", wf_2="automatic\nmachines,\nshort menu", wf_3="premises\nand staff\nshared", wf_m="McCafé",
        wf_r=[("Price", "%s against %s: %s"), ("Unit cost", "%s against %s: %s"), ("Margin per cup", "%s against %s: %s")],
        wf_so=("So", "a lower price and **still more margin**"),
        wf_desc="Description: a waterfall from the average café's unit cost of 2.10 euros to McCafé's 1.70: buying at scale minus 0.15, automatic machines "
                "and a short menu minus 0.15, premises and staff shared with the restaurant minus 0.10; then price, cost and margin compared.",
        # differentiation premium
        pr_t="One cup at McCafé and at Starbucks (€)",
        pr_base="base\ncost", pr_s1="arabica, own roasting", pr_s2="baristas, made to order", pr_s3="third-place store",
        pr_r=[("Premium over McCafé", "3.50 − 2.30 = **+€1.20**"), ("Extra cost of uniqueness", "0.20 + 0.40 + 0.50 = **+€1.10**"),
              ("Premium > extra cost", "margin **€0.70** against €0.60"), ("The cushion", "only **€0.10 a cup**: buyers must keep paying")],
        pr_desc="Description: two stacked bars. McCafé: plain-cup cost 1.70 plus margin 0.60 equals 2.30. Starbucks: the same 1.70, plus 0.20 for arabica "
                "and own roasting, 0.40 for baristas, 0.50 for the third-place store, plus margin 0.70, equals 3.50.",
        # price war
        pw_t="Margin per cup (€), before and after a 12% price cut",
        pw_before="before", pw_after="coloured: after the cut (Starbucks: if its buyers stay loyal)",
        pw_r=[("McCafé", "2.30 × 0.88 = 2.02; − 1.70 = **€0.32**"), ("Mid-market chain", "2.50 × 0.88 = 2.20; − 2.30 = **−€0.10**"),
              ("Starbucks, loyal buyers", "keeps €3.50 and **€0.70**"), ("If Starbucks followed", "3.50 × 0.88 = 3.08; − 2.80 = **€0.28**"),
              ("So", "the mid-market chain: **cut cost or add value**")],
        pw_desc="Description: margin per cup before and after a 12 percent price cut: McCafé falls from 0.60 to 0.32 euros, the mid-market chain from 0.20 to "
                "minus 0.10, Starbucks keeps 0.70 if its buyers stay loyal.",
    ),
    "es": dict(
        avg="Cafetería\nmedia", mcc="McCafé", sbx="Starbucks", mid="Cadena\nintermedia",
        g_t="Estrategias genéricas de Porter", src="Fuente de la ventaja", scope="Ámbito competitivo",
        low="Coste más bajo", uniq="Singularidad", broad="Amplio", narrow="Reducido",
        cl="Liderazgo en costes", df="Diferenciación", cf="Enfoque en costes", dfo="Enfoque en diferenciación",
        cl_t="el menor coste de todo el sector, a un precio cercano a la media",
        df_t="algo único por lo que todo el mercado paga más",
        cf_t="el menor coste para un segmento, nicho o región",
        dfo_t="singularidad para un nicho estrecho y exigente",
        stuck="a mitad de camino: ni lo uno ni lo otro",
        lv_t="Las dos palancas del margen", lv_s="margen = precio − coste unitario (verde = margen)",
        lv_a="Media", lv_c="Líder en\ncostes", lv_d="Diferen-\nciador", lv_cost="coste ↓", lv_price="precio ↑", margin="margen",
        frame="Descripción: a la izquierda, la matriz de Porter, dos fuentes de ventaja por dos ámbitos, con la posición a mitad de camino en el centro; "
              "a la derecha, las dos palancas: el líder en costes baja la parte gris de la barra y el diferenciador sube la barra entera, el precio.",
        cg_t="El mercado del café en la matriz de Porter",
        cg_cl="McCafé", cg_cl_t="bebidas de espresso a precio de comida rápida, con máquinas automáticas en restaurantes que ya tiene",
        cg_df="Starbucks", cg_df_t="el tercer lugar: arábica que tuesta ella misma, baristas, tiendas propias, precio superior",
        cg_cf="Cápsulas de supermercado", cg_cf_t="la taza decente más barata para quien toma el café en casa",
        cg_dfo="Tostadores de especialidad", cg_dfo_t="granos de origen único y métodos lentos para entendidos",
        cg_mid="cadenas intermedias: precio medio, experiencia corriente",
        cg_desc="Descripción: la matriz de Porter con el mercado del café: McCafé en liderazgo en costes, Starbucks en diferenciación, las cápsulas de "
                "supermercado en enfoque en costes, los tostadores de especialidad en enfoque en diferenciación y las cadenas intermedias a mitad de camino.",
        cup_t="Precio, coste unitario y margen por taza (€, ilustrativo)",
        below="coste %s\nbajo la media", above="precio %s\nsobre la media", avgp="precio medio", avgc="coste medio",
        cup_desc="Descripción: cuatro barras de precio por taza divididas en coste unitario y margen: cafetería media 2,50 y 2,10; McCafé 2,30 y 1,70; "
                 "Starbucks 3,50 y 2,80; cadena intermedia 2,50 y 2,30. El coste de McCafé está 0,40 por debajo de la media y el precio de Starbucks 1,00 por encima.",
        wf_t="Del coste de la cafetería media al de McCafé (€ por taza)",
        wf_a="cafetería\nmedia", wf_1="compras\na escala", wf_2="máquinas\nautomáticas,\ncarta corta", wf_3="local y\nplantilla\ncompartidos", wf_m="McCafé",
        wf_r=[("Precio", "%s frente a %s: %s"), ("Coste unitario", "%s frente a %s: %s"), ("Margen por taza", "%s frente a %s: %s")],
        wf_so=("Por tanto", "precio más bajo y **aun así más margen**"),
        wf_desc="Descripción: una cascada desde el coste unitario de la cafetería media, 2,10 euros, hasta el de McCafé, 1,70: compras a escala menos 0,15, "
                "máquinas automáticas y carta corta menos 0,15, local y plantilla compartidos con el restaurante menos 0,10; después se comparan precio, coste y margen.",
        pr_t="Una taza en McCafé y en Starbucks (€)",
        pr_base="coste\nbásico", pr_s1="arábica, tueste propio", pr_s2="baristas, al momento", pr_s3="tienda tercer lugar",
        pr_r=[("Sobreprecio frente a McCafé", "3,50 − 2,30 = **+1,20 €**"), ("Coste extra de la singularidad", "0,20 + 0,40 + 0,50 = **+1,10 €**"),
              ("Sobreprecio > coste extra", "margen **0,70 €** frente a 0,60 €"), ("El colchón", "solo **0,10 € por taza**: debe seguir pagando")],
        pr_desc="Descripción: dos barras apiladas. McCafé: coste de una taza básica 1,70 más margen 0,60, igual a 2,30. Starbucks: el mismo 1,70, más 0,20 de "
                "arábica y tueste propio, 0,40 de baristas, 0,50 de la tienda tercer lugar, más margen 0,70, igual a 3,50.",
        pw_t="Margen por taza (€), antes y después de un recorte del 12%",
        pw_before="antes", pw_after="en color: tras el recorte (Starbucks: si sus clientes siguen fieles)",
        pw_r=[("McCafé", "2,30 × 0,88 = 2,02; − 1,70 = **0,32 €**"), ("Cadena intermedia", "2,50 × 0,88 = 2,20; − 2,30 = **−0,10 €**"),
              ("Starbucks, clientes fieles", "mantiene 3,50 € y **0,70 €**"), ("Si Starbucks lo siguiera", "3,50 × 0,88 = 3,08; − 2,80 = **0,28 €**"),
              ("Por tanto", "la intermedia: **bajar coste o añadir valor**")],
        pw_desc="Descripción: margen por taza antes y después de un recorte de precio del 12 por ciento: McCafé baja de 0,60 a 0,32 euros, la cadena intermedia "
                "de 0,20 a menos 0,10 y Starbucks mantiene 0,70 si sus clientes siguen fieles.",
    ),
}


def _grid(s, w, x, y, gw, gh, cells, titles, size=10, mid=None):
    s.matrix(x, y, gw, gh, 2, 2, cells, titles=titles, tones=[["blue", "purple"], ["blue", "purple"]], size=size, gap=22 if mid else 4,
             xticks=[w["low"], w["uniq"]], yticks=[w["broad"], w["narrow"]], xlabel=w["src"], ylabel=w["scope"])
    if mid:
        s.pill(x + gw / 2, y + gh / 2 - 9, mid, tone="red", size=9.5, anchor="middle", h=18)


def fig_frame(L):
    """The framework alone: Porter's grid (no company names) and the two levers, schematic."""
    w = W[L]
    s = Svg(640, 300, w["frame"])
    s.text(225, 18, w["g_t"], size=11.5, bold=True)
    _grid(s, w, 100, 34, 250, 200, [[w["cl_t"], w["df_t"]], [w["cf_t"], w["dfo_t"]]],
          [[w["cl"], w["df"]], [w["cf"], w["dfo"]]], mid=w["stuck"])
    s.text(515, 18, w["lv_t"], size=11, bold=True)
    s.text(515, 34, w["lv_s"], size=9.5, color="muted")
    base, k = 236, 46
    for i, (lab, p, c, note) in enumerate([(w["lv_a"], 2.5, 2.1, None), (w["lv_c"], 2.35, 1.6, w["lv_cost"]), (w["lv_d"], 3.6, 2.75, w["lv_price"])]):
        bx = 430 + i * 64
        s.rect(bx, base - c * k, 40, c * k, fill="light", stroke="line", rx=2)
        s.rect(bx, base - p * k, 40, (p - c) * k, fill=C["green"], stroke=C["green"], rx=2, opacity=0.85)
        s.text(bx + 20, base + 14, lab, size=10)
        if note:
            s.text(bx + 20, base - p * k - 7, note, size=10, bold=True, color="blue" if i == 1 else "purple")
    s.line(424, base - 2.1 * k, 616, base - 2.1 * k, color="muted", dash=True)
    s.text(420, base - 2.1 * k + 4, w["avgc"], size=9, color="muted", anchor="end")
    s.line(424, base, 616, base, color="muted")
    return s.render()


def ex_grid(L):
    """Case: the coffee market placed on Porter's grid."""
    w = W[L]
    s = Svg(640, 300, w["cg_desc"])
    s.text(370, 18, w["cg_t"], size=11.5, bold=True)
    _grid(s, w, 130, 34, 480, 210, [[w["cg_cl_t"], w["cg_df_t"]], [w["cg_cf_t"], w["cg_dfo_t"]]],
          [[w["cg_cl"], w["cg_df"]], [w["cg_cf"], w["cg_dfo"]]], size=10.5, mid=w["cg_mid"])
    return s.render()


def _cup_bars(s, w, L, x0, step, bw, base, k, show_pct=True):
    out = {}
    for i, (key, p, c) in enumerate(CUPS):
        bx = x0 + i * step
        red = key == "mid"
        s.rect(bx, base - c * k, bw, c * k, fill="light", stroke="line", rx=2)
        col = C["red"] if red else C["green"]
        s.rect(bx, base - p * k, bw, (p - c) * k, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(bx + bw / 2, base - p * k - 6, money(L, p), size=10.5, bold=True)
        s.text(bx + bw / 2, base - c * k / 2, money(L, c), size=10, color="muted", valign="middle")
        s.text(bx + bw / 2, base + 14, w[key], size=10, color="fg", bold=key in ("mcc", "sbx"))
        m = p - c
        if show_pct:
            s.text(bx + bw / 2, base + 46, money(L, m), size=10.5, bold=True, color="red" if red else "green")
            s.text(bx + bw / 2, base + 59, pct(L, 100 * m / p), size=10, color="muted")
        out[key] = (bx, p, c)
    return out


def ex_levers(L):
    """Case: price, cost and margin per cup for the four players; McCafé wins on cost, Starbucks on price."""
    w = W[L]
    s = Svg(640, 300, w["cup_desc"])
    s.text(320, 18, w["cup_t"], size=11.5, bold=True)
    base, k = 220, 52
    b = _cup_bars(s, w, L, 84, 150, 50, base, k)
    s.line(70, base, 600, base, color="muted")
    # average levels as dashed guides
    yc, yp = base - 2.10 * k, base - 2.50 * k
    s.line(70, yc, 600, yc, color="muted", dash=True, sw=1)
    s.line(70, yp, 600, yp, color="muted", dash=True, sw=1)
    s.text(66, yc + 4, w["avgc"], size=9.5, color="muted", anchor="end")
    s.text(66, yp + 4, w["avgp"], size=9.5, color="muted", anchor="end")
    bx = b["mcc"][0] + 50
    s.arrow(bx + 8, yc, bx + 8, base - 1.70 * k, color="blue", sw=1.6)
    s.text(bx + 14, (yc + base - 1.70 * k) / 2 + 4, w["below"] % money(L, 0.40), size=10, bold=True, color="blue", anchor="start")
    bx = b["sbx"][0] + 50
    s.arrow(bx + 8, yp, bx + 8, base - 3.50 * k, color="purple", sw=1.6)
    s.text(bx + 14, (yp + base - 3.50 * k) / 2 + 4, w["above"] % money(L, 1.00), size=10, bold=True, color="purple", anchor="start")
    return s.render()


def ex_cost(L):
    """Case: cost leadership, a waterfall from the average café's unit cost to McCafé's, then price, cost and margin compared."""
    w = W[L]
    s = Svg(640, 290, w["wf_desc"])
    s.text(180, 18, w["wf_t"], size=11, bold=True)
    base, k = 250, 95
    steps = [(w["wf_a"], 2.10, None), (w["wf_1"], -0.15, None), (w["wf_2"], -0.15, None), (w["wf_3"], -0.10, None), (w["wf_m"], 1.70, None)]
    lvl = 2.10
    for i, (lab, v, _) in enumerate(steps):
        x = 24 + i * 66
        if i in (0, 4):
            h = v * k
            s.rect(x, base - h, 48, h, fill=C["light"] if i == 0 else C["blue"], stroke=C["line"] if i == 0 else C["blue"], rx=2,
                   opacity=None if i == 0 else 0.85)
            s.text(x + 24, base - h - 6, money(L, v), size=10.5, bold=True, color="fg" if i == 0 else "blue")
        else:
            top = base - lvl * k
            s.rect(x, top, 48, -v * k, fill=C["green_s"], stroke=C["green"], rx=2)
            s.text(x + 24, top - 6, money(L, v), size=10, bold=True, color="green")
            s.line(x - 18, top, x, top, color="muted", dash=True, sw=1)
            lvl += v
        s.text(x + 24, base + 14, lab, size=9.5, color="fg")
    s.line(18, base, 352, base, color="muted")
    r = []
    for (h, f), (a, b) in zip(w["wf_r"], [(2.30, 2.50), (1.70, 2.10), (0.60, 0.40)]):
        d = 100 * (a - b) / b
        r.append((h, f % ("**" + money(L, a) + "**", money(L, b), ("+" if d > 0 else "−") + pct(L, abs(d)))))
    rows(s, 372, 30, 262, r + [w["wf_so"]], rh=44)
    return s.render()


def ex_premium(L):
    """Case: differentiation; Starbucks' premium over McCafé against the extra cost of its uniqueness."""
    w = W[L]
    s = Svg(640, 290, w["pr_desc"])
    s.text(150, 18, w["pr_t"], size=11, bold=True)
    base, k = 262, 64
    segs = {
        "mcc": [(1.70, w["pr_base"], "light", "line"), (0.60, w["margin"] + " " + money(L, 0.60), "green", "green")],
        "sbx": [(1.70, w["pr_base"], "light", "line"), (0.20, w["pr_s1"], "orange_s", "orange"), (0.40, w["pr_s2"], "orange_s", "orange"),
                (0.50, w["pr_s3"], "orange_s", "orange"), (0.70, w["margin"] + " " + money(L, 0.70), "green", "green")],
    }
    for x, key in [(40, "mcc"), (150, "sbx")]:
        y = base
        for v, t, f, st in segs[key]:
            h = v * k
            s.rect(x, y - h, 54, h, fill=C[f], stroke=C[st], rx=0, opacity=0.85 if f == "green" else None)
            if f == "green":
                s.text(x + 27, y - h / 2, money(L, v), size=10, bold=True, color="white", valign="middle")
            elif f != "light":
                s.text(x + 60, y - h / 2 + 4, money(L, v, sign=True) + "  " + t, size=9.5, anchor="start", color="orange")
            y -= h
        s.text(x + 27, base - 1.70 * k / 2, w["pr_base"], size=9.5, color="muted", valign="middle")
        s.text(x + 27, y - 6, money(L, sum(v for v, *_ in segs[key])), size=10.5, bold=True)
        s.text(x + 27, base + 14, w[key], size=10.5, bold=True)
    rows(s, 372, 30, 262, w["pr_r"], rh=44, tone="orange")
    return s.render()


def ex_price_war(L):
    """Case: stuck in the middle; a 12% price cut hits McCafé, the mid-market chain and Starbucks."""
    w = W[L]
    s = Svg(640, 296, w["pw_desc"])
    s.text(20, 20, w["pw_t"], size=11, bold=True, anchor="start")
    base, k = 196, 190
    py = lambda v: base - v * k
    s.line(60, base, 330, base, color="muted")
    s.text(54, base + 4, "0", size=10, color="muted", anchor="end")
    groups = [(110, w["mcc"], 0.60, 2.30 * 0.88 - 1.70, "blue"), (200, w["mid"], 0.20, 2.50 * 0.88 - 2.30, "red"),
              (290, w["sbx"], 0.70, 0.70, "purple")]
    for x, lab, a, b, c in groups:
        for j, (v, f) in enumerate([(a, "light"), (b, c)]):
            bx = x - 30 + j * 32
            top, bot = min(py(v), base), max(py(v), base)
            s.rect(bx, top, 28, max(bot - top, 1), fill=C[f], stroke=C["line"] if f == "light" else C[c], rx=2,
                   opacity=None if f == "light" else 0.85)
            ty = top - 5 if v >= 0 else bot + 13
            s.text(bx + 14, ty, num(L, v), size=10, bold=True,
                   color="fg" if j == 0 else c)
        s.text(x, 248, lab, size=10, color="muted")
    s.legend(64, 288, [("grey", w["pw_before"])], size=10)
    s.text(64 + 22 + len(w["pw_before"]) * 6 + 14, 289, w["pw_after"], size=10, color="muted", anchor="start")
    rows(s, 352, 26, 278, w["pw_r"], rh=40)
    return s.render()


# ====================================================================== 6.2 to 6.6: the other five steps
# Same pattern as above. The case slides reuse CUPS and the pilot's split of Starbucks' extra cost over McCafé's plain cup (1.70):
# arabica and own roasting 0.20, baristas and drinks made to order 0.40, third-place store 0.50 (total 1.10, price premium 1.20).
import math

W["en"].update(
    # ---- 6.2 value chain: framework
    ch_t="Each primary activity can be run for low cost (above) or for uniqueness (below)",
    ch_acts=["Inbound\nlogistics", "Operations", "Outbound\nlogistics", "Marketing\nand sales", "Service"],
    ch_cost=["Bulk buying, stable suppliers, cheaper inputs", "Scale, the experience curve, simple standard processes",
             "Dense locations, planned routes, bulk shipments", "Media bought at scale; direct online sales",
             "Self-service; preventive maintenance"],
    ch_uniq=["Better inputs raise the quality of the end product", "Few defects; features rivals lack; made to order",
             "Fast, careful delivery; the right locations", "A strong brand image; informed, attentive selling",
             "Expert, personal service before and after the sale"],
    ch_sct="Support activities that lower cost", ch_sc="flat structure, simple IT, low staff turnover, purchasing power",
    ch_sut="Support activities that add uniqueness", ch_su="R&D, training, quality incentives, customer data, a strong employer brand",
    ch_lc="lowers cost: a cost driver", ch_lu="adds uniqueness: a uniqueness driver",
    ch_desc="Description: the five primary activities of the value chain as chevrons; above each, how a cost leader lowers its cost; below, how a "
            "differentiator makes it unique; at the bottom, the support activities split the same way.",
    # ---- 6.2 case: Starbucks' chain
    sc_t="Starbucks' value chain: cost controlled above, uniqueness built below",
    sc_cost=["buys at scale, often on long-term contracts", "large roasting plants supply all stores; automatic machines",
             "stores clustered in each city share deliveries", "little paid advertising: the store does that job",
             "app orders: the customer keys in the order"],
    sc_uniq=["only arabica, bought under its own ethical-sourcing rules", "roasts its own beans to its own recipe",
             "company-run stores in busy places: the third place", "the store, the cup and the Rewards app are the brand",
             "trained baristas make each drink to order"],
    sc_tag=["beans and roasting", "the store", "no extra cost", "baristas"],
    sc_sum="Extra cost of uniqueness over McCafé's plain cup: 0.20 + 0.40 + 0.50 = **€1.10** a cup\nbelow the **€1.20** premium it charges (6.1.1): the premium pays for the uniqueness",
    sc_lc="where Starbucks controls cost", sc_lu="where it adds uniqueness (extra € a cup, illustrative)",
    sc_desc="Description: Starbucks' five primary activities; above each, where it controls cost, from buying at scale to app orders; below, where it adds "
            "uniqueness, from arabica to baristas, with the illustrative extra cost per cup: 0.20 for beans and roasting, 0.50 for the store, 0.40 for baristas.",
    # ---- 6.2 case: the linkage
    lk_t="Operations: one change, two opposite effects (2007)",
    lk_act="Operations", lk_move="automatic espresso machines; coffee in sealed bags",
    lk_cost="Cost ↓", lk_cost_t="faster service and more efficient bars",
    lk_uniq="Uniqueness ↓", lk_uniq_t="tall machines hid the barista; no coffee aroma in the store",
    lk_res="2007: Schultz's memo warns that the experience is becoming a commodity. 2008: US stores close for three hours to retrain baristas.",
    lk_r=[("A saving of €0.10 a cup", "cost 2.80 → 2.70; margin 0.70 → **€0.80**"), ("Before: 1,000 cups a day", "1,000 × 0.70 = **€700**"),
          ("If 15% of buyers leave", "850 × 0.80 = **€680**: profit falls"), ("Most it can afford to lose", "1 − 0.70 / 0.80 = **12.5%** of cups"),
          ("So", "a visible saving is tested **like a price rise**")],
    lk_desc="Description: the operations activity with one change, automatic espresso machines and sealed coffee bags, that lowers cost and also lowers "
            "uniqueness; right, an illustrative calculation: saving 0.10 euros a cup raises the margin from 0.70 to 0.80, but if 15 percent of buyers "
            "leave, daily profit falls from 700 to 680 euros.",
    # ---- 6.3 five forces: framework
    sh_heads=["Cost leadership", "Differentiation", "Focus"],
    sh_rows=[("Rivalry", ["Survives a price war that leaves rivals at a loss", "Loyal buyers care less about rivals' prices", "Serves its niche better than broad rivals"]),
             ("New entrants", ["Scale and experience are a cost barrier", "Brand loyalty is a barrier to entry", "Niche know-how, in cost or uniqueness, deters entry"]),
             ("Buyer power", ["Buyers can push price only to the next rival's cost", "No equivalent offer, so buyers have less power", "A specialised offer leaves few alternatives"]),
             ("Supplier power", ["Low cost leaves room to absorb input price rises", "High margins absorb or pass on input rises", "Margins help, but small volumes buy less"]),
             ("Substitutes", ["Low price makes switching less attractive", "Loyalty weakens the pull of substitutes", "Narrow niches are less exposed to substitutes"])],
    sh_risk_t="Main risks",
    sh_risks=["Inputs it depends on get dearer; easy to copy; new technology makes its experience useless; too rigid to see demand change",
              "Uniqueness buyers do not value; too much of it; premium too high; copies and fakes; brand diluted by line extensions",
              "Cost edge erodes in a small segment; entrants and broad rivals imitate; niche too narrow to keep paying"],
    sh_desc="Description: a grid of how cost leadership, differentiation and focus each protect the margin against the five forces, with each strategy's "
            "main risks in the bottom row.",
    # ---- 6.3 case: Starbucks force by force
    fs_head="Differentiation: Starbucks, force by force (case facts)", fs_v="Verdict",
    fs_rows=[("Rivalry", "Dunkin' and McDonald's McCafé added espresso drinks at lower prices: rivals copied the visible product", "o"),
             ("New entrants", "a global brand and thousands of stores in the best locations take years and huge capital to match", "g"),
             ("Buyer power", "millions of individual buyers, loyal through habit and the Rewards app; no equivalent experience next door", "g"),
             ("Supplier power", "arabica from many farms and traders; when bean prices rise, the margin absorbs it or loyal buyers pay more", "g"),
             ("Substitutes", "coffee at home on capsule and pod machines; Starbucks answered by selling its own (VIA instant, K-Cup pods)", "o")],
    fs_held="held back", fs_press="under pressure",
    fs_risk_t="Where it was breached",
    fs_risk="imitation and substitutes, the differentiation risks of the framework's red row; and in the 2008 recession, a premium that looked too high",
    fs_desc="Description: the five forces as rows, as in the framework; for each, a fact from the Starbucks case and a verdict: entrants, buyers and suppliers "
            "held back, rivalry and substitutes under pressure; at the bottom, the risks that breached the defence.",
    # ---- 6.3 case: imitation shrinks the premium
    im_t="Starbucks' margin per cup as copies shrink its premium (€)",
    im_x="premium over McCafé's €2.30", im_y="margin per cup",
    im_mcc="McCafé's margin", im_zone="earns less per cup\nthan McCafé", im_today="today", im_copy="copies",
    im_be="€1.10 = extra cost\nof uniqueness",
    im_r=[("Starbucks' margin per cup", "2.30 + premium − 2.80 = **premium − 0.50**"), ("Today: premium €1.20", "margin **€0.70**; McCafé €0.60"),
          ("Copies cut it to €1.00", "margin **€0.50**: −29%"), ("Level with McCafé", "premium = extra cost of uniqueness = **€1.10**"),
          ("So", "defend the gap buyers see, **not the price**")],
    im_desc="Description: Starbucks' margin per cup rises one for one with the premium it charges over McCafé's 2.30 euros and crosses McCafé's 0.60 margin "
            "at a premium of 1.10, the extra cost of its uniqueness; today the premium is 1.20 and the margin 0.70; if copies cut the premium to 1.00, the margin falls to 0.50.",
    # ---- 6.4 Bowman: framework
    bw_labels={1: "No frills", 2: "Low price", 3: "Hybrid", 4: "Differentiation", 5: "Focused\ndifferentiation", 6: "Price up,\nsame value",
               7: "Price up,\nvalue down", 8: "Less value, same price"},
    bw_fail="likely failure", bw_price="price", bw_value="perceived added value", bw_avg="market average",
    bw_list_t="Eight routes, two criteria",
    bw_rows=[("No frills", "the lowest price for a basic offer"), ("Low price", "similar value at a lower price"),
             ("Hybrid", "more value at a lower price: needs low cost"), ("Differentiation", "more value at a similar or higher price"),
             ("Focused differentiation", "much more value for one segment, at a premium"), ("Price up, same value", "works only if rivals follow"),
             ("Price up, value down", "only possible with a monopoly"), ("Less value, same price", "loses share fast")],
    bw_desc="Description: Bowman's strategy clock; eight numbered routes leave the market average at the centre, with price increasing to the right and "
            "perceived added value upwards; routes 6 to 8 sit in the shaded quarter of likely failure. The list on the right describes each route.",
    # ---- 6.4 case: the coffee market on the clock
    bc_lab={1: "capsules", 2: "McCafé", 4: "Starbucks", 5: "specialty\nroasters", 8: "mid-market chains"},
    bc_list_t="The coffee market, as the buyer sees it",
    bc_rows=[(1, "Supermarket capsules", "the cheapest cup, at home, no service"), (2, "McCafé", "espresso near the average, at a lower price"),
             (4, "Starbucks", "more perceived value, at a premium price"), (5, "Specialty roasters", "much more value, for connoisseurs"),
             (8, "Mid-market chains", "average price, value below the average")],
    bc_desc="Description: the strategy clock with the coffee market placed on it: supermarket capsules on route 1, McCafé on route 2, Starbucks on route 4, "
            "specialty roasters on route 5 and mid-market chains on route 8, in the failure quarter.",
    # ---- 6.4 case: value for money
    vf_x="Price index (average café €2.50 = 100)", vf_y="perceived value index",
    vf_good="better value: gains share", vf_bad="worse value: loses share", vf_mkt="market",
    vf_pts=["McCafé 1.03", "Starbucks 1.07", "2008: 0.93", "Mid-market 0.90"],
    vf_r=[("Value for money", "perceived value index / price index"), ("Starbucks at its best: 150 / 140", "= **1.07**: route 4, the premium pays"),
          ("Starbucks 2008: 130 / 140", "= **0.93**: drifting to route 6"), ("McCafé: 95 / 92", "= **1.03**: route 2, gains share"),
          ("Mid-market chain: 90 / 100", "= **0.90**: route 8, loses share")],
    vf_box="2008: Starbucks restored the value (baristas retrained); it did not cut its €3.50 price",
    vf_desc="Description: price index against perceived value index, average café = 100; McCafé at 92 and 95 (ratio 1.03), Starbucks at 140 and 150 (1.07), "
            "Starbucks in 2008 at 140 and 130 (0.93, below the diagonal), mid-market chain at 100 and 90 (0.90). Points above the diagonal gain share.",
)

W["es"].update(
    ch_t="Cada actividad primaria puede gestionarse para bajar el coste (arriba) o para ser única (abajo)",
    ch_acts=["Logística\ninterna", "Operaciones", "Logística\nexterna", "Marketing\ny ventas", "Servicio"],
    ch_cost=["Compras a granel, proveedores estables, insumos baratos", "Escala, curva de experiencia, procesos sencillos",
             "Ubicaciones densas, rutas planificadas, envíos a granel", "Medios comprados a escala; venta directa online",
             "Autoservicio; mantenimiento preventivo"],
    ch_uniq=["Mejores insumos elevan la calidad del producto final", "Pocos defectos; funciones que el rival no tiene; a medida",
             "Entrega rápida y cuidadosa; las ubicaciones adecuadas", "Una imagen de marca fuerte; venta informada y atenta",
             "Servicio experto y personal antes y después de la venta"],
    ch_sct="Actividades de apoyo que bajan el coste", ch_sc="estructura plana, sistemas sencillos, poca rotación de plantilla, poder de compra",
    ch_sut="Actividades de apoyo que añaden singularidad", ch_su="I+D, formación, incentivos a la calidad, datos de clientes, una marca empleadora fuerte",
    ch_lc="baja el coste: un inductor de coste", ch_lu="añade singularidad: un inductor de singularidad",
    ch_desc="Descripción: las cinco actividades primarias de la cadena de valor como flechas; encima de cada una, cómo baja su coste un líder en costes; "
            "debajo, cómo la hace única un diferenciador; abajo, las actividades de apoyo divididas del mismo modo.",
    sc_t="La cadena de valor de Starbucks: coste controlado arriba, singularidad abajo",
    sc_cost=["compra a escala, a menudo con contratos a largo plazo", "grandes plantas de tueste para todas las tiendas; cafeteras automáticas",
             "tiendas agrupadas en cada ciudad que comparten entregas", "poca publicidad pagada: la tienda hace ese trabajo",
             "pedidos por app: el cliente teclea su pedido"],
    sc_uniq=["solo arábica, comprado con sus propias normas de compra ética", "tuesta su propio café con su propia receta",
             "tiendas propias en zonas de paso: el tercer lugar", "la tienda, el vaso y la app Rewards son la marca",
             "baristas formados preparan cada bebida al momento"],
    sc_tag=["café y tueste", "la tienda", "sin coste extra", "baristas"],
    sc_sum="Coste extra de la singularidad sobre la taza básica de McCafé: 0,20 + 0,40 + 0,50 = **1,10 €**\nmenor que el sobreprecio de **1,20 €** (6.1.1): el sobreprecio paga la singularidad",
    sc_lc="donde Starbucks controla el coste", sc_lu="donde añade singularidad (€ extra por taza, ilustrativo)",
    sc_desc="Descripción: las cinco actividades primarias de Starbucks; encima de cada una, dónde controla el coste, de las compras a escala a los pedidos "
            "por app; debajo, dónde añade singularidad, del arábica a los baristas, con el coste extra ilustrativo por taza: 0,20 en café y tueste, 0,50 en "
            "la tienda, 0,40 en baristas.",
    lk_t="Operaciones: un cambio, dos efectos opuestos (2007)",
    lk_act="Operaciones", lk_move="cafeteras de espresso automáticas; café en bolsas selladas",
    lk_cost="Coste ↓", lk_cost_t="servicio más rápido y barras más eficientes",
    lk_uniq="Singularidad ↓", lk_uniq_t="las máquinas altas tapaban al barista; sin aroma a café en la tienda",
    lk_res="2007: el memorando de Schultz avisa de que la experiencia se está convirtiendo en un producto básico. 2008: las tiendas de EE. UU. cierran tres horas para volver a formar a los baristas.",
    lk_r=[("Un ahorro de 0,10 € por taza", "coste 2,80 → 2,70; margen 0,70 → **0,80 €**"), ("Antes: 1.000 tazas al día", "1.000 × 0,70 = **700 €**"),
          ("Si se va el 15% de los clientes", "850 × 0,80 = **680 €**: baja el beneficio"), ("Lo máximo que puede perder", "1 − 0,70 / 0,80 = **12,5%** de tazas"),
          ("Por tanto: un ahorro visible", "se evalúa **como una subida de precio**")],
    lk_desc="Descripción: la actividad de operaciones con un cambio, cafeteras automáticas y café en bolsas selladas, que baja el coste y también la "
            "singularidad; a la derecha, un cálculo ilustrativo: ahorrar 0,10 euros por taza sube el margen de 0,70 a 0,80, pero si se va el 15 por "
            "ciento de los clientes, el beneficio diario baja de 700 a 680 euros.",
    sh_heads=["Liderazgo en costes", "Diferenciación", "Enfoque"],
    sh_rows=[("Rivalidad", ["Aguanta guerras de precios que hunden a los rivales", "Clientes fieles, menos atentos al precio rival", "Sirve a su nicho mejor que los rivales generalistas"]),
             ("Nuevos entrantes", ["Escala y experiencia son una barrera de coste", "La fidelidad a la marca frena la entrada", "El saber del nicho, en coste o singularidad, disuade"]),
             ("Poder de los clientes", ["Solo bajan el precio hasta el coste del siguiente rival", "Sin oferta equivalente, el cliente tiene menos poder", "Una oferta especializada deja pocas alternativas"]),
             ("Poder de los proveedores", ["El bajo coste deja margen para absorber subidas", "Los márgenes altos absorben o trasladan subidas", "Los márgenes ayudan, pero poco volumen compra peor"]),
             ("Sustitutivos", ["El precio bajo resta atractivo al cambio", "La fidelidad resta atractivo a los sustitutivos", "Los nichos estrechos están menos expuestos"])],
    sh_risk_t="Riesgos principales",
    sh_risks=["Suben los insumos de los que depende; fácil de copiar; una tecnología nueva inutiliza su experiencia; rigidez ante cambios en la demanda",
              "Singularidad que el cliente no valora, o en exceso; sobreprecio excesivo; copias; marca diluida por extensiones de línea",
              "La ventaja en coste se erosiona en un segmento pequeño; entrantes y generalistas imitan; nicho demasiado estrecho"],
    sh_desc="Descripción: un cuadro de cómo protegen el margen el liderazgo en costes, la diferenciación y el enfoque frente a cada una de las cinco fuerzas, "
            "con los riesgos principales de cada estrategia en la fila inferior.",
    fs_head="Diferenciación: Starbucks, fuerza a fuerza (hechos del caso)", fs_v="Veredicto",
    fs_rows=[("Rivalidad", "Dunkin' y el McCafé de McDonald's añadieron bebidas de espresso más baratas: los rivales copiaron el producto visible", "o"),
             ("Nuevos entrantes", "una marca global y miles de tiendas en las mejores ubicaciones exigen años y mucho capital para igualarlas", "g"),
             ("Poder de los clientes", "millones de clientes individuales, fieles por costumbre y por la app Rewards; ninguna experiencia equivalente al lado", "g"),
             ("Poder de los proveedores", "arábica de muchas fincas y comerciantes; si sube el grano, el margen lo absorbe o el cliente fiel paga más", "g"),
             ("Sustitutivos", "el café en casa con máquinas de cápsulas; Starbucks respondió vendiendo el suyo (VIA soluble, cápsulas K-Cup)", "o")],
    fs_held="contenida", fs_press="presiona",
    fs_risk_t="Por dónde se rompió",
    fs_risk="la imitación y los sustitutivos, los riesgos de la diferenciación de la fila roja del marco; y en la recesión de 2008, un sobreprecio que parecía excesivo",
    fs_desc="Descripción: las cinco fuerzas en filas, como en el marco; en cada una, un hecho del caso Starbucks y un veredicto: entrantes, proveedores y "
            "clientes contenidos, rivalidad y sustitutivos presionando; abajo, los riesgos que rompieron la defensa.",
    im_t="Margen por taza de Starbucks si las copias reducen su sobreprecio (€)",
    im_x="sobreprecio sobre los 2,30 € de McCafé", im_y="margen por taza",
    im_mcc="margen de McCafé", im_zone="gana menos por taza\nque McCafé", im_today="hoy", im_copy="copias",
    im_be="1,10 € = coste extra\nde la singularidad",
    im_r=[("Margen por taza de Starbucks", "2,30 + sobreprecio − 2,80 = **sobreprecio − 0,50**"), ("Hoy: sobreprecio de 1,20 €", "margen **0,70 €**; McCafé, 0,60 €"),
          ("Las copias lo bajan a 1,00 €", "margen **0,50 €**: −29%"), ("Empate con McCafé", "sobreprecio = coste extra = **1,10 €**"),
          ("Por tanto", "defender la diferencia percibida, **no el precio**")],
    im_desc="Descripción: el margen por taza de Starbucks sube uno a uno con el sobreprecio que cobra sobre los 2,30 euros de McCafé y cruza el margen de "
            "McCafé, 0,60, con un sobreprecio de 1,10, el coste extra de su singularidad; hoy el sobreprecio es 1,20 y el margen 0,70; si las copias "
            "bajan el sobreprecio a 1,00, el margen cae a 0,50.",
    bw_labels={1: "Sin adornos", 2: "Precio bajo", 3: "Híbrida", 4: "Diferenciación", 5: "Diferenciación\nfocalizada", 6: "Más precio,\nmismo valor",
               7: "Más precio,\nmenos valor", 8: "Menos valor, mismo precio"},
    bw_fail="fracaso\nprobable", bw_price="precio", bw_value="valor añadido percibido", bw_avg="media del mercado",
    bw_list_t="Ocho rutas, dos criterios",
    bw_rows=[("Sin adornos", "el precio más bajo por una oferta básica"), ("Precio bajo", "valor similar a menor precio"),
             ("Híbrida", "más valor a menor precio: exige coste bajo"), ("Diferenciación", "más valor a un precio igual o mayor"),
             ("Diferenciación focalizada", "mucho más valor a un nicho, con sobreprecio"), ("Más precio, mismo valor", "solo funciona si los rivales también suben"),
             ("Más precio, menos valor", "solo es posible con un monopolio"), ("Menos valor, mismo precio", "pierde cuota deprisa")],
    bw_desc="Descripción: el reloj estratégico de Bowman; ocho rutas numeradas salen de la media del mercado, en el centro, con el precio creciendo hacia la "
            "derecha y el valor añadido percibido hacia arriba; las rutas 6 a 8 quedan en el cuarto sombreado de fracaso probable. La lista de la derecha describe cada ruta.",
    bc_lab={1: "cápsulas", 2: "McCafé", 4: "Starbucks", 5: "tostadores de\nespecialidad", 8: "cadenas intermedias"},
    bc_list_t="El mercado del café, visto por el cliente",
    bc_rows=[(1, "Cápsulas de supermercado", "la taza más barata, en casa, sin servicio"), (2, "McCafé", "espresso cerca de la media, a menor precio"),
             (4, "Starbucks", "más valor percibido, a un precio superior"), (5, "Tostadores de especialidad", "mucho más valor, para entendidos"),
             (8, "Cadenas intermedias", "precio medio, valor por debajo de la media")],
    bc_desc="Descripción: el reloj estratégico con el mercado del café: las cápsulas de supermercado en la ruta 1, McCafé en la 2, Starbucks en la 4, los "
            "tostadores de especialidad en la 5 y las cadenas intermedias en la 8, en el cuarto de fracaso.",
    vf_x="Índice de precio (cafetería media 2,50 € = 100)", vf_y="índice de valor percibido",
    vf_good="mejor valor: gana cuota", vf_bad="peor valor: pierde cuota", vf_mkt="mercado",
    vf_pts=["McCafé 1,03", "Starbucks 1,07", "2008: 0,93", "Intermedia 0,90"],
    vf_r=[("Relación valor-precio", "índice de valor percibido / índice de precio"), ("Starbucks en su mejor momento: 150 / 140", "= **1,07**: ruta 4, el sobreprecio se paga"),
          ("Starbucks en 2008: 130 / 140", "= **0,93**: deriva hacia la ruta 6"), ("McCafé: 95 / 92", "= **1,03**: ruta 2, gana cuota"),
          ("Cadena intermedia: 90 / 100", "= **0,90**: ruta 8, pierde cuota")],
    vf_box="2008: Starbucks recuperó el valor (baristas formados de nuevo); no bajó su precio de 3,50 €",
    vf_desc="Descripción: índice de precio frente a índice de valor percibido, cafetería media = 100; McCafé en 92 y 95 (cociente 1,03), Starbucks en 140 y "
            "150 (1,07), Starbucks en 2008 en 140 y 130 (0,93, bajo la diagonal), cadena intermedia en 100 y 90 (0,90). Los puntos sobre la diagonal ganan cuota.",
)


def _chev(s, x, y, w, h, label, first, size=10.5):
    pts = [(x, y), (x + w - 10, y), (x + w + 2, y + h / 2), (x + w - 10, y + h), (x, y + h)]
    if not first:
        pts.append((x + 12, y + h / 2))
    s.polygon(pts, fill="fg", stroke="fg")
    s.text(x + w / 2 + 3, y + h / 2, label, size=size, color="white", bold=True, valign="middle")


# ---------------------------------------------------------------- 6.2 value chain
def fig_chain(L):
    """Framework: cost drivers and uniqueness drivers in each primary activity; support activities below. No company."""
    w = W[L]
    s = Svg(640, 322, w["ch_desc"])
    s.text(320, 15, w["ch_t"], size=11, bold=True)
    for i in range(5):
        x, bw = 20 + i * 120, 116
        s.box(x, 26, bw, 62, w["ch_cost"][i], tone="blue", size=10)
        s.arrow(x + bw / 2, 89, x + bw / 2, 103, color="blue", sw=1.2)
        _chev(s, x, 106, bw, 40, w["ch_acts"][i], i == 0)
        s.arrow(x + bw / 2, 147, x + bw / 2, 161, color="purple", sw=1.2)
        s.box(x, 163, bw, 62, w["ch_uniq"][i], tone="purple", size=10)
    s.box(20, 237, 296, 52, w["ch_sc"], title=w["ch_sct"], tone="blue", size=10, title_size=10.5)
    s.box(324, 237, 296, 52, w["ch_su"], title=w["ch_sut"], tone="purple", size=10, title_size=10.5)
    s.legend(20, 312, [("blue", w["ch_lc"]), ("purple", w["ch_lu"])])
    return s.render()


def ex_chain(L):
    """Case: Starbucks' chain; where it controls cost (above) and where it builds uniqueness (below), with the extra € per cup."""
    w = W[L]
    s = Svg(640, 330, w["sc_desc"])
    s.text(320, 15, w["sc_t"], size=11, bold=True)
    for i in range(5):
        x, bw = 20 + i * 120, 116
        s.box(x, 26, bw, 58, w["sc_cost"][i], tone="blue", size=10)
        s.arrow(x + bw / 2, 85, x + bw / 2, 99, color="blue", sw=1.2)
        _chev(s, x, 102, bw, 40, w["ch_acts"][i], i == 0)
        s.arrow(x + bw / 2, 143, x + bw / 2, 157, color="purple", sw=1.2)
        s.box(x, 159, bw, 58, w["sc_uniq"][i], tone="purple", size=10)
    # extra cost per cup, under the activities that carry it (inbound + operations share the beans and roasting)
    tags = [(20 + 236 / 2 + 2, money(L, 0.20, sign=True) + " " + w["sc_tag"][0], "orange"), (260 + 58, money(L, 0.50, sign=True) + " " + w["sc_tag"][1], "orange"),
            (380 + 58, w["sc_tag"][2], "grey"), (500 + 58, money(L, 0.40, sign=True) + " " + w["sc_tag"][3], "orange")]
    s.line(26, 232, 250, 232, color="orange", sw=1.2)
    for x, t, tone in tags:
        s.pill(x, 223, t, tone=tone, size=9.5, anchor="middle", h=18)
    s.box(20, 252, 600, 40, w["sc_sum"], tone="orange", size=10.5)
    s.legend(20, 318, [("blue", w["sc_lc"]), ("purple", w["sc_lu"])])
    return s.render()


def ex_linkage(L):
    """Case: one change in operations (automatic machines, sealed bags) lowers cost and uniqueness; how many cups the saving can afford to lose."""
    w = W[L]
    s = Svg(640, 300, w["lk_desc"])
    s.text(176, 16, w["lk_t"], size=11, bold=True)
    s.box(20, 36, 124, 64, w["lk_move"], tone="grey", size=10)
    s.arrow(82, 101, 82, 115, color="muted", sw=1.2)
    _chev(s, 20, 118, 124, 46, w["lk_act"], True)
    s.arrow(148, 130, 170, 88, color="blue", sw=1.5)
    s.arrow(148, 152, 170, 194, color="red", sw=1.5)
    s.box(174, 36, 162, 80, w["lk_cost_t"], title=w["lk_cost"], tone="blue", size=10, title_size=11)
    s.box(174, 166, 162, 62, w["lk_uniq_t"], title=w["lk_uniq"], tone="red", size=10, title_size=11)
    s.box(20, 236, 316, 56, w["lk_res"], tone="orange", size=10)
    rows(s, 356, 28, 278, w["lk_r"], rh=46, tone="orange")
    return s.render()


# ---------------------------------------------------------------- 6.3 five forces and risks
def fig_shields(L):
    """Framework: each generic strategy against the five forces, with its typical risks. No company."""
    w = W[L]
    s = Svg(640, 340, w["sh_desc"])
    xs = [136, 300, 464]
    for h, tone, x in zip(w["sh_heads"], ["blue", "purple", "green"], xs):
        s.box(x, 6, 158, 30, h, tone=tone, bold=True, size=11.5)
    for i, (force, cells) in enumerate(w["sh_rows"]):
        y = 42 + i * 43
        s.box(20, y, 110, 39, force, tone="grey", bold=True, size=10.5)
        for x, c in zip(xs, cells):
            s.box(x, y, 158, 39, c, tone="white", size=10)
    s.box(20, 259, 110, 76, w["sh_risk_t"], tone="solid_red", bold=True, size=11)
    for x, r in zip(xs, w["sh_risks"]):
        s.box(x, 259, 158, 76, r, tone="red", size=9.5)
    return s.render()


def ex_forces(L):
    """Case: Starbucks' differentiation force by force, with a verdict per force and the breach in the bottom row."""
    w = W[L]
    s = Svg(640, 334, w["fs_desc"])
    s.box(136, 6, 384, 30, w["fs_head"], tone="purple", bold=True, size=11)
    s.box(528, 6, 92, 30, w["fs_v"], tone="grey", bold=True, size=11)
    for i, (force, fact, v) in enumerate(w["fs_rows"]):
        y = 42 + i * 46
        s.box(20, y, 110, 42, force, tone="grey", bold=True, size=10.5)
        s.box(136, y, 384, 42, fact, tone="white", size=10, align="start", pad=18)
        s.box(528, y, 92, 42, w["fs_held"] if v == "g" else w["fs_press"], tone="green" if v == "g" else "orange", bold=True, size=10.5)
    s.box(20, 276, 110, 52, w["fs_risk_t"], tone="solid_red", bold=True, size=10.5)
    s.box(136, 276, 484, 52, w["fs_risk"], tone="red", size=10.5, pad=16)
    return s.render()


def ex_imitation(L):
    """Case: the differentiation risk of imitation; Starbucks' margin per cup as its premium over McCafé shrinks."""
    w = W[L]
    s = Svg(640, 300, w["im_desc"])
    s.text(20, 16, w["im_t"], size=11, bold=True, anchor="start")
    X0, X1, Y0, Y1 = 62, 330, 236, 36
    pmin, pmax, mmin, mmax = 0.80, 1.30, 0.20, 0.90
    px = lambda p: X0 + (p - pmin) / (pmax - pmin) * (X1 - X0)
    py = lambda m: Y0 - (m - mmin) / (mmax - mmin) * (Y0 - Y1)
    s.rect(X0, Y1, px(1.10) - X0, Y0 - Y1, fill="red_s", stroke="red_s", rx=0, sw=0)
    s.text((X0 + px(1.10)) / 2, Y1 + 18, w["im_zone"], size=9.5, color="red", bold=True)
    for m in (0.30, 0.50, 0.70, 0.90):
        s.text(X0 - 6, py(m) + 4, num(L, m), size=9.5, color="muted", anchor="end")
    for p in (0.80, 0.90, 1.00, 1.10, 1.20, 1.30):
        s.line(px(p), Y0, px(p), Y0 + 4, color="muted")
        s.text(px(p), Y0 + 16, num(L, p), size=9.5, color="muted")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y0, X0, Y1, color="muted")
    s.text((X0 + X1) / 2, Y0 + 32, w["im_x"], size=10, bold=True)
    s.vtext(20, (Y0 + Y1) / 2, w["im_y"], size=10)
    s.line(X0, py(0.60), X1, py(0.60), color="blue", sw=1.6, dash="5 3")
    s.text(X0 + 6, py(0.60) - 6, w["im_mcc"] + " " + money(L, 0.60), size=9.5, color="blue", bold=True, anchor="start")
    s.line(px(0.80), py(0.30), px(1.30), py(0.80), color="purple", sw=2.4)
    s.text(px(1.30) - 4, py(0.80) - 8, "Starbucks", size=10, color="purple", bold=True, anchor="end")
    s.line(px(1.10), Y0, px(1.10), py(0.60), color="red", sw=1, dash=True)
    s.text(px(1.10) + 5, py(0.34), w["im_be"], size=9.5, color="red", anchor="start", bold=True)
    s.arrow(px(1.20) - 6, py(0.70) - 9, px(1.00) + 6, py(0.50) - 9, color="red", sw=1.4, curve=-8)
    s.circle(px(1.20), py(0.70), 5, tone="solid_green")
    s.text(px(1.20) + 8, py(0.70) + 4, w["im_today"] + " " + money(L, 0.70), size=9.5, color="green", bold=True, anchor="start")
    s.circle(px(1.00), py(0.50), 5, tone="solid_red")
    s.text(px(1.00) + 8, py(0.50) + 14, w["im_copy"] + "\n" + money(L, 0.50), size=9.5, color="red", bold=True, anchor="start")
    rows(s, 356, 28, 278, w["im_r"], rh=46, tone="red")
    return s.render()


# ---------------------------------------------------------------- 6.4 Bowman's clock
ROUTES = [(1, 225, "blue", "end"), (2, 180, "blue", "top"), (3, 135, "green", "end"), (4, 90, "purple", "top"), (5, 45, "purple", "start"),
          (6, 0, "red", "start"), (7, -45, "red", "start"), (8, -90, "red", "bottom")]


def _clock(s, w, labels, grey=()):
    cx, cy, R = 190, 162, 90
    s.path("M%d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z" % (cx, cy, cx + R, cy, R, R, cx, cy + R), color="red_s", fill="red_s", sw=0.5)
    s.path("M%d,%d A%d,%d 0 1 1 %d,%d A%d,%d 0 1 1 %d,%d" % (cx - R, cy, R, R, cx + R, cy, R, R, cx - R, cy), color="line", sw=1, dash="4 3")
    s.text(cx + 66, cy + 24, w["bw_fail"], size=9.5, color="red", italic=True, bold=True)
    s.arrow(30, 300, 352, 300, color="muted", sw=1.2)
    s.arrow(30, 300, 30, 30, color="muted", sw=1.2)
    s.text(352, 316, w["bw_price"], size=10.5, color="fg", bold=True, anchor="end")
    s.vtext(18, 165, w["bw_value"], size=10.5)
    s.line(cx, 296, cx, 304, color="muted")
    s.line(26, cy, 34, cy, color="muted")
    s.text(cx, 316, w["bw_avg"], size=10, color="muted")
    s.circle(cx, cy, 4, tone="solid_dark")
    for n, ang, tone, pos in ROUTES:
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        x, y = cx + R * ca, cy - R * sa
        t = "line" if n in grey else tone
        s.arrow(cx + 6 * ca, cy - 6 * sa, cx + (R - 13) * ca, cy - (R - 13) * sa, color=t, sw=1.5)
        if n in grey:
            s.circle(x, y, 12, tone="white", text=str(n), size=11, bold=True)
            continue
        _dot(s, x, y, 12, tone, str(n), 11)
        lab = labels.get(n)
        if not lab:
            continue
        if pos == "top":
            s.text(x, y - 20, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=tone)
        elif pos == "bottom":
            s.text(x, y + 26, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=tone)
        else:
            s.text(x + (16 if pos == "start" else -16), y, lab, size=10.5, anchor=pos, valign="middle", bold=True, color=tone)


def _dot(s, x, y, r, tone, t, size):
    """A solid numbered dot in the route's colour (purple has no solid tone, so it is filled by hand)."""
    if tone == "purple":
        s.circle(x, y, r, tone="solid_blue", fill="purple", stroke="purple", text=t, size=size, bold=True)
    else:
        s.circle(x, y, r, tone="solid_" + tone, text=t, size=size, bold=True)


def _tone_of(n):
    return {1: "blue", 2: "blue", 3: "green", 4: "purple", 5: "purple"}.get(n, "red")


def fig_clock(L):
    """Framework: Bowman's clock, eight routes, no examples."""
    w = W[L]
    s = Svg(640, 330, w["bw_desc"])
    _clock(s, w, w["bw_labels"])
    s.text(512, 18, w["bw_list_t"], size=11.5, bold=True)
    for i, (t, d) in enumerate(w["bw_rows"]):
        y, tone = 28 + i * 37, _tone_of(i + 1)
        _dot(s, 378, y + 15, 10, tone, str(i + 1), 10)
        s.box(394, y, 236, 31, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=7)
    return s.render()


def ex_clock(L):
    """Case: the coffee market on the clock; each player is a route from the average cup."""
    w = W[L]
    s = Svg(640, 330, w["bc_desc"])
    _clock(s, w, w["bc_lab"], grey=(3, 6, 7))
    s.text(512, 18, w["bc_list_t"], size=11.5, bold=True)
    for i, (n, t, d) in enumerate(w["bc_rows"]):
        y, tone = 32 + i * 56, _tone_of(n)
        _dot(s, 378, y + 22, 11, tone, str(n), 10.5)
        s.box(396, y, 234, 46, d, title=t, tone=tone, size=10, title_size=11, align="start", pad=8)
    return s.render()


def ex_vfm(L):
    """Case: value for money with price and perceived-value indices (average café = 100); Starbucks drifts from route 4 towards 6."""
    w = W[L]
    s = Svg(640, 300, w["vf_desc"])
    X0, X1, Y0, Y1 = 62, 330, 246, 22
    lo, hi = 70, 160
    px = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    py = lambda v: Y0 - (v - lo) / (hi - lo) * (Y0 - Y1)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X1, Y0, X1, Y1), color="red_s", fill="red_s", sw=0)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X0, Y1, X1, Y1), color="green_s", fill="green_s", sw=0)
    s.line(X0, Y0, X1, Y1, color="fg", sw=1.2, dash="5 3")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for v in (70, 100, 130, 160):
        s.text(px(v), Y0 + 14, "%d" % v, size=9.5, color="muted")
        s.text(X0 - 6, py(v) + 4, "%d" % v, size=9.5, color="muted", anchor="end")
    s.text((X0 + X1) / 2, Y0 + 32, w["vf_x"], size=10, bold=True)
    s.vtext(20, (Y0 + Y1) / 2, w["vf_y"], size=10)
    s.text(X0 + 8, py(156), w["vf_good"], size=9.5, bold=True, color="green", anchor="start")
    s.text(X1 - 4, py(77), w["vf_bad"], size=9.5, bold=True, color="red", anchor="end")
    s.circle(px(100), py(100), 3.5, tone="solid_dark")
    s.text(px(100) + 7, py(100) + 14, w["vf_mkt"], size=9.5, color="muted", anchor="start")
    s.arrow(px(140), py(150) + 7, px(140), py(130) - 8, color="red", sw=1.5)
    pts = [(w["vf_pts"][0], 92, 95, "blue", -8, 4, "end"), (w["vf_pts"][1], 140, 150, "purple", -9, 4, "end"),
           (w["vf_pts"][2], 140, 130, "red", 9, 4, "start"), (w["vf_pts"][3], 100, 90, "red", 9, 4, "start")]
    for lab, p, v, c, dx, dy, anc in pts:
        x, y = px(p), py(v)
        _dot(s, x, y, 5, c, None, 9)
        s.text(x + dx, y + dy, lab, size=9.5, bold=True, color=c, anchor=anc)
    rows(s, 352, 26, 282, w["vf_r"], rh=42, tone="blue")
    s.box(352, 240, 282, 46, w["vf_box"], tone="purple", size=10)
    return s.render()


W["en"].update(
    # ---- 6.5 blue ocean: framework
    cv_t="Strategy canvas: the industry's value curve and a new one (scores 0–5)",
    cv_f=["Price", "Factor the industry\ntakes for granted", "Factor it\nover-serves", "Standard\nfactor", "Factor buyers\nwant more of", "Factor nobody\noffers yet"],
    cv_a=["reduce", "eliminate", "reduce", "keep", "raise", "create"],
    cv_old="industry: rivals' curves look alike (red ocean)", cv_new="new value curve (blue ocean)",
    cv_errc=[("Eliminate", "Which factors the industry takes for granted should go?", "cost ↓"),
             ("Reduce", "Which should fall well below the industry standard?", "cost ↓"),
             ("Raise", "Which should rise well above the industry standard?", "value ↑"),
             ("Create", "Which has the industry never offered?", "value ↑, new demand")],
    cv_sum="Eliminate + reduce = cost ↓; raise + create = buyer value ↑; both at once = value innovation",
    cv_desc="Description: a schematic strategy canvas with six factors scored 0 to 5; the industry's curve is high on price and on the factors it takes for "
            "granted or over-serves; the new curve drops those and rises on a factor buyers want more of and on one nobody offers yet. Below, the four ERRC "
            "questions and their effect on cost and value.",
    # ---- 6.5 case: Luckin against Starbucks in China
    lc_t="Strategy canvas: coffee chains in China (illustrative scores 0–5)",
    lc_f=["Price", "Seats: the\nthird place", "Store size\nand rent", "Barista\nservice", "Coffee\nquality", "Pickup and\ndelivery",
          "Ordering by\napp, coupons", "New\nflavours"],
    lc_a=["reduce", "eliminate", "reduce", "reduce", "keep", "raise", "create", "raise"],
    lc_sb="Starbucks: the third-place curve", lc_lk="Luckin: the app-only curve",
    lc_desc="Description: strategy canvas of Starbucks and Luckin Coffee in China with illustrative scores; Starbucks is high on price, seats, store size and "
            "barista service; Luckin is low there and high on pickup and delivery, app ordering with coupons and new flavours; coffee quality is similar.",
    le_t="ERRC: Luckin's four actions against Starbucks",
    le_cells=[("Eliminate", "red", "the café to stay in: seats, the third place; cash and counter orders"),
              ("Raise", "green", "convenience: pickup in minutes, delivery, stores near offices"),
              ("Reduce", "orange", "price, through app coupons; store size and rent; barista work"),
              ("Create", "blue", "ordering only by app, with personal coupons; a stream of new drinks")],
    le_cost="cost ↓", le_val="buyer value ↑",
    le_who="New demand: office workers for whom Starbucks was too dear or too slow",
    le_wt="Cost per cup (€, illustrative)",
    le_bars=["Starbucks", "eliminate:\nthe café", "reduce:\nbaristas", "create:\napp, delivery", "Luckin"],
    le_box="At **€2.60**, 26% below Starbucks: margin **€0.50** (19%) against €0.70 (20%), on a cost 25% lower",
    le_desc="Description: left, Luckin's ERRC grid against Starbucks; right, an illustrative waterfall of cost per cup from Starbucks' 2.80 euros: "
            "eliminating the café saves 0.50, reducing barista work 0.30, and the app and delivery add 0.10, giving 2.10; at a price of 2.60 the margin is 0.50.",
    # ---- 6.6 life cycle: framework
    lf_names=["Emerging", "Growth", "Maturity", "Decline"], lf_sales="industry\nsales", lf_time="time →", lf_strat="Strategy",
    lf_feats=["high start-up costs, slow demand, uncertain technology and standards, high risk",
              "sales grow fast; new rivals arrive but there is room for all; the moment to build a brand",
              "slow growth, excess capacity, standard products, experienced and price-sensitive buyers",
              "a permanent fall in demand: substitutes, new needs, demographics; price wars, consolidation"],
    lf_strats=["shape the industry's standards; choose when to enter (first mover or follower); strict finances, flexibility",
               "a branded, differentiated offer; stimulate demand for your brand; finance the capacity to follow demand",
               "win on cost, service or a profitable segment, or redirect: go abroad, new products, buy rivals, diversify",
               "leadership, niche, harvest or quick divestment, chosen with the decline matrix (second figure)"],
    lf_desc="Description: an industry sales curve through four stages, emerging, growth, maturity and decline; under each stage, its features and the strategy that fits.",
    dm_t="Strategies in decline",
    dm_cells=[["invest to dominate what is left, or keep the best segment", "take the cash, or sell while buyers still pay"],
              ["defend a protected segment, or milk it", "sell early, before the decline is obvious"]],
    dm_titles=[["Leadership or niche", "Harvest or quick divestment"], ["Niche or harvest", "Quick divestment"]],
    dm_x=["Has strengths to stay", "Lacks strengths to stay"], dm_y=["Favourable\ndecline", "Unfavourable\ndecline"],
    dm_xl="Company's competitive position", dm_yl="Industry structure",
    dm_side=[("Favourable decline", "green", "slow, predictable fall; pockets of steady demand; low exit barriers"),
             ("Unfavourable decline", "red", "fast, uncertain fall; specialised assets keep rivals in; price wars"),
             ("Harvest or sell?", "grey", "present value of the cash still to come against the offer today (5.4.1)")],
    dm_desc="Description: the decline matrix, industry structure (favourable or unfavourable decline) against the company's strengths to stay, giving "
            "leadership or niche, harvest, and quick divestment; right, the signs of a favourable and an unfavourable decline and the harvest-or-sell test.",
    # ---- 6.6 case: Starbucks through the cycle
    sl_years=["1971–1987", "1987–2007", "US, from 2008", "some formats"], sl_sales="coffee-shop\nsales (US)",
    sl_facts=["specialty coffee is a niche; Starbucks sells beans in Seattle (1971); Schultz brings the Milan espresso bar and buys it (1987)",
              "builds the brand and the stores: listed in 1992, about 15,000 stores by 2007, outside North America from 1996",
              "about 600 US stores closed (2008); the experience restored; growth sought in China, in coffee for home, in the app",
              "not coffee shops but one format: mall tea shops; Teavana bought in 2012, its stores closed from 2017"],
    sl_fit_t="What fitted the stage",
    sl_fits=["create the category: the Italian coffee bar, adapted for the US", "grow the brand and the capacity faster than rivals",
             "defend the premium, then redirect: abroad and new channels", "exit early from the declining format (next slide)"],
    sl_desc="Description: the life-cycle curve of US coffee-shop sales with Starbucks' history under each stage: emerging 1971 to 1987, growth 1987 to 2007, "
            "maturity in the US from 2008, and decline in one format, mall tea shops; under each, the strategy that fitted the stage.",
    td_t="Teavana's mall stores in the decline matrix",
    td_pill="Teavana stores, 2017",
    td_side=[("Industry: unfavourable decline", "red", "mall traffic kept falling as shopping moved online: a permanent fall, not a recession"),
             ("Strengths to stay: lacking", "orange", "Starbucks' edge is cafés and coffee, not selling loose tea in shopping malls"),
             ("Decision: quick divestment", "blue", "close all the Teavana stores early; keep the brand for the teas sold in its cafés and in supermarkets")],
    td_desc="Description: the decline matrix with Teavana's mall stores placed in the quick-divestment cell, unfavourable decline and no strengths to stay; "
            "right, the case evidence for each axis and the decision.",
)

W["es"].update(
    cv_t="Lienzo estratégico: la curva de valor del sector y una nueva (notas 0–5)",
    cv_f=["Precio", "Factor que el\nsector da por hecho", "Factor que\nsobreatiende", "Factor\nestándar", "Factor que el\ncliente quiere más", "Factor que aún\nnadie ofrece"],
    cv_a=["reducir", "eliminar", "reducir", "mantener", "incrementar", "crear"],
    cv_old="sector: las curvas de los rivales se parecen (océano rojo)", cv_new="curva de valor nueva (océano azul)",
    cv_errc=[("Eliminar", "¿Qué factores que el sector da por sentados deben desaparecer?", "coste ↓"),
             ("Reducir", "¿Cuáles deben quedar muy por debajo del estándar del sector?", "coste ↓"),
             ("Incrementar", "¿Cuáles deben quedar muy por encima del estándar del sector?", "valor ↑"),
             ("Crear", "¿Cuáles no ha ofrecido nunca el sector?", "valor ↑, demanda nueva")],
    cv_sum="Eliminar + reducir = coste ↓; incrementar + crear = valor para el cliente ↑; las dos cosas a la vez = innovación en valor",
    cv_desc="Descripción: un lienzo estratégico esquemático con seis factores puntuados de 0 a 5; la curva del sector es alta en precio y en los factores "
            "que da por hechos o sobreatiende; la curva nueva los abandona y sube en un factor que el cliente quiere más y en otro que nadie ofrece aún. "
            "Debajo, las cuatro preguntas ERRC y su efecto en el coste y el valor.",
    lc_t="Lienzo estratégico: cadenas de café en China (notas ilustrativas 0–5)",
    lc_f=["Precio", "Asientos: el\ntercer lugar", "Tamaño de la\ntienda, alquiler", "Servicio\ndel barista", "Calidad\ndel café", "Recogida y\nreparto",
          "Pedido por\napp, cupones", "Sabores\nnuevos"],
    lc_a=["reducir", "eliminar", "reducir", "reducir", "mantener", "incrementar", "crear", "incrementar"],
    lc_sb="Starbucks: la curva del tercer lugar", lc_lk="Luckin: la curva solo app",
    lc_desc="Descripción: lienzo estratégico de Starbucks y Luckin Coffee en China con notas ilustrativas; Starbucks puntúa alto en precio, asientos, tamaño "
            "de tienda y servicio del barista; Luckin puntúa bajo ahí y alto en recogida y reparto, pedido por app con cupones y sabores nuevos; la calidad del café es similar.",
    le_t="ERRC: las cuatro acciones de Luckin frente a Starbucks",
    le_cells=[("Eliminar", "red", "la cafetería para quedarse: asientos, el tercer lugar; el efectivo y el pedido en barra"),
              ("Incrementar", "green", "la comodidad: recogida en minutos, reparto, tiendas junto a las oficinas"),
              ("Reducir", "orange", "el precio, con cupones en la app; el tamaño de tienda y el alquiler; el trabajo del barista"),
              ("Crear", "blue", "el pedido solo por app, con cupones personales; un flujo de bebidas nuevas")],
    le_cost="coste ↓", le_val="valor para el cliente ↑",
    le_who="Demanda nueva: oficinistas para quienes Starbucks era demasiado caro o lento",
    le_wt="Coste por taza (€, ilustrativo)",
    le_bars=["Starbucks", "eliminar:\nla cafetería", "reducir:\nbaristas", "crear: app,\nreparto", "Luckin"],
    le_box="A **2,60 €**, un 26% menos que Starbucks: margen de **0,50 €** (19%) frente a 0,70 € (20%), con un coste un 25% menor",
    le_desc="Descripción: a la izquierda, la matriz ERRC de Luckin frente a Starbucks; a la derecha, una cascada ilustrativa del coste por taza desde los "
            "2,80 euros de Starbucks: eliminar la cafetería ahorra 0,50, reducir el trabajo del barista 0,30, y la app y el reparto suman 0,10, hasta 2,10; "
            "a un precio de 2,60 el margen es 0,50.",
    lf_names=["Emergente", "Crecimiento", "Madurez", "Declive"], lf_sales="ventas del\nsector", lf_time="tiempo →", lf_strat="Estrategia",
    lf_feats=["costes de arranque altos, demanda lenta, tecnología y estándares inciertos, riesgo alto",
              "las ventas crecen deprisa; llegan rivales, pero hay sitio para todos; el momento de construir marca",
              "crecimiento lento, exceso de capacidad, productos estándar, clientes expertos y sensibles al precio",
              "caída permanente de la demanda: sustitutivos, nuevas necesidades, demografía; guerras de precios, concentración"],
    lf_strats=["fijar los estándares del sector; elegir cuándo entrar (pionero o seguidor); finanzas estrictas, flexibilidad",
               "una oferta de marca y diferenciada; estimular la demanda de la marca propia; financiar la capacidad",
               "ganar en coste, servicio o un segmento rentable, o reorientarse: exterior, productos nuevos, comprar rivales, diversificar",
               "liderazgo, nicho, cosecha o desinversión rápida, según la matriz del declive (segunda figura)"],
    lf_desc="Descripción: una curva de ventas del sector a lo largo de cuatro etapas, emergente, crecimiento, madurez y declive; debajo de cada etapa, sus "
            "rasgos y la estrategia que encaja.",
    dm_t="Estrategias en el declive",
    dm_cells=[["invertir para dominar lo que queda, o quedarse con el mejor segmento", "obtener la caja, o vender mientras aún se paga"],
              ["defender un segmento protegido, o exprimirlo", "vender pronto, antes de que el declive sea evidente"]],
    dm_titles=[["Liderazgo o nicho", "Cosecha o desinversión rápida"], ["Nicho o cosecha", "Desinversión rápida"]],
    dm_x=["Con fortalezas", "Sin fortalezas"], dm_y=["Declive\nfavorable", "Declive\ndesfavorable"],
    dm_xl="Fortalezas de la empresa para quedarse", dm_yl="Estructura del sector",
    dm_side=[("Declive favorable", "green", "caída lenta y previsible; bolsas de demanda estable; barreras de salida bajas"),
             ("Declive desfavorable", "red", "caída rápida e incierta; activos específicos que retienen a los rivales; guerras de precios"),
             ("¿Cosechar o vender?", "grey", "valor actual de la caja que aún queda frente a la oferta de hoy (5.4.1)")],
    dm_desc="Descripción: la matriz del declive, estructura del sector (declive favorable o desfavorable) frente a las fortalezas de la empresa para quedarse, "
            "que da liderazgo o nicho, cosecha y desinversión rápida; a la derecha, las señales de un declive favorable y de uno desfavorable y la prueba de cosechar o vender.",
    sl_years=["1971–1987", "1987–2007", "EE. UU., desde 2008", "algunos formatos"], sl_sales="ventas de\ncafeterías (EE. UU.)",
    sl_facts=["el café de especialidad es un nicho; Starbucks vende café en grano en Seattle (1971); Schultz trae el bar de espresso de Milán y la compra (1987)",
              "construye la marca y las tiendas: sale a bolsa en 1992, unas 15.000 tiendas en 2007, fuera de Norteamérica desde 1996",
              "cierra unas 600 tiendas en EE. UU. (2008); recupera la experiencia; busca crecer en China, en el café para casa, en la app",
              "no las cafeterías sino un formato: tiendas de té en centros comerciales; compra Teavana en 2012 y cierra sus tiendas desde 2017"],
    sl_fit_t="Lo que encajaba",
    sl_fits=["crear la categoría: el bar de café italiano, adaptado a EE. UU.", "hacer crecer la marca y la capacidad más deprisa que los rivales",
             "defender el sobreprecio y después reorientarse: exterior y canales nuevos", "salir pronto del formato en declive (diapositiva siguiente)"],
    sl_desc="Descripción: la curva del ciclo de vida de las ventas de cafeterías en EE. UU. con la historia de Starbucks bajo cada etapa: emergente de 1971 a "
            "1987, crecimiento de 1987 a 2007, madurez en EE. UU. desde 2008 y declive en un formato, las tiendas de té en centros comerciales; debajo, la "
            "estrategia que encajaba en cada etapa.",
    td_t="Las tiendas de Teavana en la matriz del declive",
    td_pill="tiendas Teavana, 2017",
    td_side=[("Sector: declive desfavorable", "red", "cada vez menos gente en los centros comerciales, con las compras pasando a internet: una caída permanente, no una recesión"),
             ("Fortalezas para quedarse: ninguna", "orange", "la ventaja de Starbucks está en las cafeterías y el café, no en vender té a granel en centros comerciales"),
             ("Decisión: desinversión rápida", "blue", "cerrar pronto todas las tiendas Teavana y conservar la marca para los tés de sus cafeterías y de los supermercados")],
    td_desc="Descripción: la matriz del declive con las tiendas de Teavana en la celda de desinversión rápida, declive desfavorable y sin fortalezas para "
            "quedarse; a la derecha, la evidencia del caso para cada eje y la decisión.",
)


# ---------------------------------------------------------------- 6.5 blue ocean
def _canvas(s, w, factors, actions, curves, x0, x1, y0, k, lab_size=9.5):
    """Value curves on the same factors; factor labels coloured by the ERRC action they receive."""
    acol = {0: "orange", 1: "red", 2: "green", 3: "blue", 4: "muted"}
    kinds = {"reduce": 0, "reducir": 0, "eliminate": 1, "eliminar": 1, "raise": 2, "incrementar": 2, "create": 3, "crear": 3, "keep": 4, "mantener": 4}
    for lv in range(6):
        y = y0 - lv * k
        s.line(x0, y, x1, y, color="light" if lv else "muted", sw=1 if lv else 1.2)
        s.text(x0 - 8, y + 4, str(lv), size=9.5, color="muted", anchor="end")
    step = (x1 - x0) / len(factors)
    xs = [x0 + (i + 0.5) * step for i in range(len(factors))]
    for x, f, a in zip(xs, factors, actions):
        c = acol[kinds[a]]
        s.text(x, y0 + 15, f, size=lab_size, bold=True, color="fg")
        s.text(x, y0 + 15 + 2 * lab_size * 1.25 + 2, a, size=lab_size, bold=True, color=c, italic=True)
    for scores, color, dash, sw, dot in curves:
        pts = [(x, y0 - v * k) for x, v in zip(xs, scores)]
        s.path(" ".join(("M" if i == 0 else "L") + "%.1f,%.1f" % p for i, p in enumerate(pts)), color=color, sw=sw, dash=dash)
        for x, y in pts:
            if dot:
                s.circle(x, y, 4.5, tone="solid_blue")
            else:
                s.circle(x, y, 4, tone="white", stroke=color, sw=1.6)


def fig_canvas(L):
    """Framework: a schematic strategy canvas (industry curve and a new curve) and the four ERRC questions. No company."""
    w = W[L]
    s = Svg(640, 340, w["cv_desc"])
    s.text(330, 16, w["cv_t"], size=11, bold=True)
    s.line(70, 34, 94, 34, color="red", sw=2, dash="6 4")
    s.text(100, 38, w["cv_old"], size=10, color="red", anchor="start", bold=True)
    s.line(410, 34, 434, 34, color="blue", sw=2.6)
    s.text(440, 38, w["cv_new"], size=10, color="blue", anchor="start", bold=True)
    _canvas(s, w, w["cv_f"], w["cv_a"], [([4, 4, 4.5, 3, 2, 0], "red", "6 4", 2, False), ([2, 0, 1.5, 3, 4.5, 4.5], "blue", None, 2.6, True)],
            70, 620, 178, 24)
    tones = ["red", "orange", "green", "blue"]
    for i, ((t, q, e), tone) in enumerate(zip(w["cv_errc"], tones)):
        x = 20 + i * 152
        s.box(x, 236, 146, 64, q, title=t, tone=tone, size=10, title_size=11)
        s.text(x + 73, 314, e, size=10, bold=True, color=tone)
    s.text(320, 334, w["cv_sum"], size=10, color="fg", bold=True)
    return s.render()


def ex_canvas(L):
    """Case: Starbucks' and Luckin's value curves in China; Luckin diverges where Starbucks invests most."""
    w = W[L]
    s = Svg(640, 276, w["lc_desc"])
    s.text(330, 16, w["lc_t"], size=11, bold=True)
    s.line(64, 36, 88, 36, color="red", sw=2, dash="6 4")
    s.text(94, 40, w["lc_sb"], size=10, color="red", anchor="start", bold=True)
    s.line(380, 36, 404, 36, color="blue", sw=2.6)
    s.text(410, 40, w["lc_lk"], size=10, color="blue", anchor="start", bold=True)
    _canvas(s, w, w["lc_f"], w["lc_a"], [([4.5, 5, 4.5, 4, 4, 1.5, 2.5, 2.5], "red", "6 4", 2, False),
                                         ([2, 0.5, 1, 1.5, 3.5, 5, 5, 4.5], "blue", None, 2.6, True)], 52, 628, 202, 28)
    return s.render()


def ex_errc(L):
    """Case: Luckin's ERRC grid against Starbucks and the cost per cup it gives (illustrative, from the pilot's split of Starbucks' cost)."""
    w = W[L]
    s = Svg(640, 330, w["le_desc"])
    s.text(170, 16, w["le_t"], size=11, bold=True)
    for i, (t, tone, d) in enumerate(w["le_cells"]):
        x, y = 20 + (i % 2) * 156, 28 + (i // 2) * 98
        s.box(x, y, 150, 92, d, title=t, tone=tone, size=10, title_size=11)
    s.text(95, 238, w["le_cost"], size=10.5, bold=True, color="orange")
    s.text(251, 238, w["le_val"], size=10.5, bold=True, color="green")
    s.box(20, 250, 306, 44, w["le_who"], tone="grey", size=10)
    s.text(490, 16, w["le_wt"], size=11, bold=True)
    base, k = 218, 60
    bars = [(2.80, "tot", "purple"), (-0.50, "d", "red"), (-0.30, "d", "orange"), (0.10, "d", "blue"), (2.10, "tot", "blue")]
    lvl = 0
    for i, ((v, kind, c), lab) in enumerate(zip(bars, w["le_bars"])):
        x = 350 + i * 56
        a, b = (0, v) if kind == "tot" else (lvl, lvl + v)
        lvl = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        if kind == "tot":
            s.rect(x, top, 42, bot - top, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(x + 21, top - 6, money(L, v), size=10.5, bold=True, color=c)
        else:
            s.rect(x, top, 42, bot - top, fill=c + "_s", stroke=c, rx=2)
            s.text(x + 21, top - 6, money(L, v, sign=True), size=10, bold=True, color=c)
        if i < len(bars) - 1:
            s.line(x + 42, base - lvl * k, x + 56, base - lvl * k, color="muted", sw=1, dash="2 2")
        s.text(x + 21, base + 14, lab, size=9.5, color="fg", bold=kind == "tot")
    s.line(344, base, 630, base, color="muted")
    s.box(344, 262, 286, 54, w["le_box"], tone="blue", size=10)
    return s.render()


# ---------------------------------------------------------------- 6.6 life cycle
LIFE = "M20,128 C90,126 130,120 166,111 C226,90 270,58 315,52 C365,43 420,41 464,52 C515,65 565,86 610,104"


def _life_curve(s, label, lab_xy=(30, 92)):
    s.path(LIFE + " L610,130 L20,130 Z", color="blue_s", fill="blue_s", sw=0.5)
    s.path(LIFE, color="blue", sw=2.4)
    s.line(20, 130, 616, 130, color="muted")
    for x in (166, 315, 464):
        s.line(x, 12, x, 130, color="line", dash="4 3")
    s.text(lab_xy[0], lab_xy[1], label, size=10, color="blue", anchor="start", italic=True)


def fig_cycle(L):
    """Framework: the four stages of the industry life cycle, with features and strategy. No company."""
    w = W[L]
    s = Svg(640, 338, w["lf_desc"])
    xs = [20, 169, 318, 467, 610]
    _life_curve(s, w["lf_sales"])
    for i, nm in enumerate(w["lf_names"]):
        s.text((xs[i] + xs[i + 1] - 6) / 2 + 3, 26, nm, size=12, bold=True)
    s.text(616, 144, w["lf_time"], size=10, color="muted", anchor="end")
    for i in range(4):
        x = xs[i]
        s.box(x, 152, 143, 80, w["lf_feats"][i], tone="grey", size=9.5)
        s.box(x, 240, 143, 94, w["lf_strats"][i], title=w["lf_strat"], tone="blue", size=9.5, title_size=10.5)
    return s.render()


def _decline_matrix(s, w, x, y, gw, gh, cells, size=10):
    s.matrix(x, y, gw, gh, 2, 2, cells, titles=w["dm_titles"], tones=[["green", "orange"], ["orange", "red"]], size=size,
             xticks=w["dm_x"], yticks=w["dm_y"], xlabel=w["dm_xl"])
    s.vtext(26, y + gh / 2, w["dm_yl"], size=11, color="fg")
    s.arrow(40, y + gh, 40, y, color="muted", sw=1.2)


def fig_decline_fw(L):
    """Framework: the decline matrix and the signs of a favourable or unfavourable decline. No company, no figures."""
    w = W[L]
    s = Svg(640, 268, w["dm_desc"])
    s.text(270, 20, w["dm_t"], size=11.5, bold=True)
    _decline_matrix(s, w, 130, 32, 290, 180, w["dm_cells"])
    for i, (t, tone, d) in enumerate(w["dm_side"]):
        s.box(440, 32 + i * 76, 190, 68, d, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


def ex_cycle(L):
    """Case: Starbucks' history on the life-cycle curve; facts and the strategy that fitted each stage."""
    w = W[L]
    s = Svg(640, 338, w["sl_desc"])
    xs = [20, 169, 318, 467, 610]
    _life_curve(s, w["sl_sales"], (28, 86))
    for i, nm in enumerate(w["lf_names"]):
        cx = (xs[i] + xs[i + 1] - 6) / 2 + 3
        s.text(cx, 22, nm, size=12, bold=True)
        s.text(cx, 36, w["sl_years"][i], size=10, color="muted")
    s.text(616, 144, w["lf_time"], size=10, color="muted", anchor="end")
    for i in range(4):
        x = xs[i]
        s.box(x, 152, 143, 98, w["sl_facts"][i], tone="orange", size=9.5)
        s.box(x, 258, 143, 76, w["sl_fits"][i], title=w["sl_fit_t"], tone="blue", size=9.5, title_size=10)
    return s.render()


def ex_decline(L):
    """Case: Teavana's mall stores placed in the decline matrix, with the evidence for each axis and the decision."""
    w = W[L]
    s = Svg(640, 304, w["td_desc"])
    s.text(270, 20, w["td_t"], size=11.5, bold=True)
    _decline_matrix(s, w, 130, 32, 290, 200, [["", ""], ["", ""]], size=10.5)
    s.pill(130 + 290 * 0.75 + 1, 32 + 200 - 32, w["td_pill"], tone="solid_red", size=10, anchor="middle", h=20)
    for i, (t, tone, d) in enumerate(w["td_side"]):
        s.box(440, 32 + i * 90, 190, 84, d, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()
