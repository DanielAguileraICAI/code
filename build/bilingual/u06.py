"""Unit 6, generic strategies: the framework figure and the Starbucks case figures, in English (L="en") or Spanish (L="es").
Per-cup figures are illustrative and shared by every drawing: average café 2.50/2.10, McCafé 2.30/1.70, Starbucks 3.50/2.80,
mid-market chain 2.50/2.30 (price/unit cost)."""
from svg import Svg, C, wrap
from bilingual.common import money, num, pct, rows

W = {
    "en": dict(
        mcc="McCafé", sbx="Starbucks", mid="Mid-market\nchain",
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
        avgc="average cost",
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
        mcc="McCafé", sbx="Starbucks", mid="Cadena\nintermedia",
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
        avgc="coste medio",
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
# Same pattern as above. The case slides reuse the per-cup figures above and the pilot's split of Starbucks' extra cost over McCafé's plain cup (1.70):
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
    bw_labels={1: "No frills", 2: "Low\nprice", 3: "Hybrid", 4: "Differentiation", 5: "Focused\ndifferentiation", 6: "Price up,\nsame value",
               7: "Price up,\nvalue down", 8: "Less value, same price"},
    bw_fail="likely failure", bw_price="price", bw_value="perceived added value", bw_avg="market average",
    bw_list_t="Eight routes, two criteria",
    bw_rows=[("No frills", "the lowest price for a basic offer"), ("Low price", "similar value at a lower price"),
             ("Hybrid", "more value at a lower price: needs low cost"), ("Differentiation", "more value at a similar or higher price"),
             ("Focused differentiation", "much more value for one segment, at a premium"), ("Price up, same value", "works only if rivals follow"),
             ("Price up, value down", "only possible with a monopoly"), ("Less value, same price", "loses share fast")],
    bw_desc="Description: Bowman's strategy clock; eight numbered routes leave the market average at the centre, with price increasing to the right and "
            "perceived added value upwards; routes 6 to 8 sit in the shaded quarter of likely failure. The list on the right describes each route.",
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
    bw_labels={1: "Sin adornos", 2: "Precio\nbajo", 3: "Híbrida", 4: "Diferenciación", 5: "Diferenciación\nfocalizada", 6: "Más precio,\nmismo valor",
               7: "Más precio,\nmenos valor", 8: "Menos valor, mismo precio"},
    bw_fail="fracaso\nprobable", bw_price="precio", bw_value="valor añadido percibido", bw_avg="media del mercado",
    bw_list_t="Ocho rutas, dos criterios",
    bw_rows=[("Sin adornos", "el precio más bajo por una oferta básica"), ("Precio bajo", "valor similar a menor precio"),
             ("Híbrida", "más valor a menor precio: exige coste bajo"), ("Diferenciación", "más valor a un precio igual o mayor"),
             ("Diferenciación focalizada", "mucho más valor a un nicho, con sobreprecio"), ("Más precio, mismo valor", "solo funciona si los rivales también suben"),
             ("Más precio, menos valor", "solo es posible con un monopolio"), ("Menos valor, mismo precio", "pierde cuota deprisa")],
    bw_desc="Descripción: el reloj estratégico de Bowman; ocho rutas numeradas salen de la media del mercado, en el centro, con el precio creciendo hacia la "
            "derecha y el valor añadido percibido hacia arriba; las rutas 6 a 8 quedan en el cuarto sombreado de fracaso probable. La lista de la derecha describe cada ruta.",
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
    s.arrow(px(1.20) - 6, py(0.70) - 13, px(1.00) + 6, py(0.50) - 13, color="red", sw=1.4)
    s.circle(px(1.20), py(0.70), 5, tone="solid_green")
    s.text(px(1.20) + 8, py(0.70) + 4, w["im_today"] + " " + money(L, 0.70), size=9.5, color="green", bold=True, anchor="start")
    s.circle(px(1.00), py(0.50), 5, tone="solid_red")
    s.text(px(1.00) + 8, py(0.50) + 14, w["im_copy"] + "\n" + money(L, 0.50), size=9.5, color="red", bold=True, anchor="start")
    rows(s, 356, 28, 278, w["im_r"], rh=46, tone="red")
    return s.render()


# ---------------------------------------------------------------- 6.4 Bowman's clock
ROUTES = [(1, 225, "blue", "end"), (2, 180, "blue", "end"), (3, 135, "green", "end"), (4, 90, "purple", "top"), (5, 45, "purple", "start"),
          (6, 0, "red", "start"), (7, -45, "red", "start"), (8, -90, "red", "bottom")]


def _clock(s, w, labels, grey=()):
    cx, cy, R, RC = 190, 162, 82, 104     # R: the numbered routes, inside the circle; RC: the circle (Daniel)
    s.path("M%d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z" % (cx, cy, cx + RC, cy, RC, RC, cx, cy + RC), color="red_s", fill="red_s", sw=0.5)
    s.path("M%d,%d A%d,%d 0 1 1 %d,%d A%d,%d 0 1 1 %d,%d" % (cx - RC, cy, RC, RC, cx + RC, cy, RC, RC, cx - RC, cy), color="line", sw=1.6)
    s.text(cx + 66, cy + 24, w["bw_fail"], size=9.5, color="red", bold=True)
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
        lx, ly = cx + RC * ca, cy - RC * sa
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
            s.text(lx, ly - 11, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=tone)
        elif pos == "bottom":
            s.text(lx, ly + 14, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=tone)
        else:
            s.text(lx + (7 if pos == "start" else -7), ly, lab, size=10.5, anchor=pos, valign="middle", bold=True, color=tone)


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
    cv_y="Offering level", cv_x="Factors the industry competes on",
    cv_errc=[("Eliminate", "Which factors the industry takes for granted should go?", "cost ↓"),
             ("Reduce", "Which should fall well below the industry standard?", "cost ↓"),
             ("Raise", "Which should rise well above the industry standard?", "value ↑"),
             ("Create", "Which has the industry never offered?", "value ↑, new demand")],
    cv_sum="Eliminate + reduce = cost ↓; raise + create = buyer value ↑; both at once = value innovation",
    cv_desc="Description: a schematic strategy canvas with six factors scored 0 to 5; the industry's curve is high on price and on the factors it takes for "
            "granted or over-serves; the new curve drops those and rises on a factor buyers want more of and on one nobody offers yet. Below, the four ERRC "
            "questions and their effect on cost and value.",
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
)

W["es"].update(
    cv_t="Lienzo estratégico: la curva de valor del sector y una nueva (notas 0–5)",
    cv_f=["Precio", "Factor que el\nsector da por hecho", "Factor que\nsobreatiende", "Factor\nestándar", "Factor que el\ncliente quiere más", "Factor que aún\nnadie ofrece"],
    cv_a=["reducir", "eliminar", "reducir", "mantener", "incrementar", "crear"],
    cv_old="sector: las curvas de los rivales se parecen (océano rojo)", cv_new="curva de valor nueva (océano azul)",
    cv_y="Nivel de oferta", cv_x="Factores en los que compite el sector",
    cv_errc=[("Eliminar", "¿Qué factores que el sector da por sentados deben desaparecer?", "coste ↓"),
             ("Reducir", "¿Cuáles deben quedar muy por debajo del estándar del sector?", "coste ↓"),
             ("Incrementar", "¿Cuáles deben quedar muy por encima del estándar del sector?", "valor ↑"),
             ("Crear", "¿Cuáles no ha ofrecido nunca el sector?", "valor ↑, demanda nueva")],
    cv_sum="Eliminar + reducir = coste ↓; incrementar + crear = valor para el cliente ↑; las dos cosas a la vez = innovación en valor",
    cv_desc="Descripción: un lienzo estratégico esquemático con seis factores puntuados de 0 a 5; la curva del sector es alta en precio y en los factores "
            "que da por hechos o sobreatiende; la curva nueva los abandona y sube en un factor que el cliente quiere más y en otro que nadie ofrece aún. "
            "Debajo, las cuatro preguntas ERRC y su efecto en el coste y el valor.",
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
    s = Svg(640, 358, w["cv_desc"])
    s.text(330, 16, w["cv_t"], size=11, bold=True)
    s.line(70, 34, 94, 34, color="red", sw=2, dash="6 4")
    s.text(100, 38, w["cv_old"], size=10, color="red", anchor="start", bold=True)
    s.line(410, 34, 434, 34, color="blue", sw=2.6)
    s.text(440, 38, w["cv_new"], size=10, color="blue", anchor="start", bold=True)
    _canvas(s, w, w["cv_f"], w["cv_a"], [([4, 4, 4.5, 3, 2, 0], "red", "6 4", 2, False), ([2, 0, 1.5, 3, 4.5, 4.5], "blue", None, 2.6, True)],
            70, 620, 178, 24)
    s.arrow(70, 178, 70, 46, color="fg", sw=1.2)
    s.vtext(30, 118, w["cv_y"], size=10, color="fg")
    s.text(345, 241, w["cv_x"], size=10, bold=True, color="fg")
    tones = ["red", "orange", "green", "blue"]
    for i, ((t, q, e), tone) in enumerate(zip(w["cv_errc"], tones)):
        x = 20 + i * 152
        s.box(x, 254, 146, 64, q, title=t, tone=tone, size=10, title_size=11)
        s.text(x + 73, 332, e, size=10, bold=True, color=tone)
    s.text(320, 352, w["cv_sum"], size=10, color="fg", bold=True)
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
    # the columns run from no strengths to strengths, low to high like the arrow under them: the best cell is the top right
    s.matrix(x, y, gw, gh, 2, 2, [r[::-1] for r in cells], titles=[r[::-1] for r in w["dm_titles"]], tones=[["orange", "green"], ["red", "orange"]],
             size=size, xticks=w["dm_x"][::-1], yticks=w["dm_y"], xlabel=w["dm_xl"])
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


# ====================================================================== case slides that show the case in another visual form
# (the framework figure of each step stays the only drawing in the framework's own layout)
W["en"].update(
    # ---- 6.1 placing the case: a two-question tree
    tr_root="How does it win buyers?", tr_h=["1. Source of the advantage", "2. Scope", "Who sits there"],
    tr_src=["Lower cost", "Uniqueness", "Neither"],
    tr_scope=[("Whole market", "cost leadership"), ("One segment", "cost focus"), ("Whole market", "differentiation"),
              ("One segment", "differentiation focus")],
    tr_leaves=[("McCafé", "espresso drinks at fast-food prices, on machines in restaurants it already runs"),
               ("Supermarket capsules", "the cheapest decent cup, for people who drink coffee at home"),
               ("Starbucks", "the third place, beans it roasts itself, baristas, a premium price"),
               ("Specialty roasters", "single-origin beans and slow brewing for connoisseurs")],
    tr_mid=("Mid-market chains: stuck in the middle", "an average price for an ordinary experience: no cost gap and no premium"),
    tr_desc="Description: a tree that places each coffee player with two questions. Lower cost and the whole market: McCafé, cost leadership. "
            "Lower cost and one segment: supermarket capsules, cost focus. Uniqueness and the whole market: Starbucks, differentiation. Uniqueness "
            "and one segment: specialty roasters, differentiation focus. Neither: mid-market chains, stuck in the middle.",
    # ---- 6.1 two levers: gaps against the average café
    gp_t="Price and unit cost against the average café (€ per cup)",
    gp_rows=[("McCafé", "lever: cost"), ("Starbucks", "lever: price"), ("Mid-market chain", "no lever")],
    gp_price="price", gp_cost="unit cost", gp_zero="average café", gp_mh="Margin per cup",
    gp_m="%s against %s", gp_f="price gap − cost gap",
    gp_desc="Description: for each player, two bars measured from the average café (price 2.50, unit cost 2.10 euros): McCafé's price is 0.20 lower "
            "and its cost 0.40 lower, so its margin is 0.20 higher; Starbucks' price is 1.00 higher and its cost 0.70 higher, margin 0.30 higher; the "
            "mid-market chain's price is the same and its cost 0.20 higher, margin 0.20 lower.",
    # ---- 6.2 uniqueness drivers: the buyer's line of sight
    si_t="Starbucks' cup: what the buyer sees, and what runs out of sight",
    si_up="In sight: where Starbucks spends (uniqueness drivers)",
    si_spend=[("the coffee", "only arabica, bought under its own sourcing rules and roasted to its recipe"),
              ("the store", "company-run cafés in busy places: the third place"),
              ("the barista", "trained baristas make each drink to order")],
    si_sum=("= %s a cup", "paid by a %s premium over McCafé's plain cup"),
    si_line="the buyer's line of sight",
    si_down="Out of sight: where it saves (cost drivers)",
    si_save=[("Inbound logistics", "buys at scale, often on long-term contracts"), ("Operations", "large roasting plants supply all the stores"),
             ("Outbound logistics", "stores clustered in each city share deliveries"),
             ("Marketing", "little paid advertising: the store and the cup do that job")],
    si_rule="Spend where the buyer looks, save where the buyer does not",
    si_desc="Description: a line of sight splits Starbucks' activities in two. Above it, where the buyer sees the uniqueness, the extra cost per cup over "
            "McCafé's plain cup: 0.20 euros for the coffee, 0.50 for the store, 0.40 for the barista, 1.10 in all, paid by a 1.20 premium. Below it, "
            "run for cost: buying at scale, large roasting plants, shared deliveries, little paid advertising.",
    # ---- 6.3 the five forces pressing on the premium
    pf_core=("Starbucks' premium", "+%s a cup over McCafé"), pf_shield="loyalty",
    pf_forces=[("New entrants", "a global brand and thousands of prime stores take years and capital to match", "g"),
               ("Suppliers", "arabica from many farms and traders; the margin absorbs bean price rises", "g"),
               ("Buyers", "millions of single buyers, loyal through habit and the Rewards app", "g"),
               ("Rivals", "Dunkin' and McCafé added espresso drinks at lower prices: the visible product copied", "r"),
               ("Substitutes", "capsule and pod machines at home; Starbucks answered with its own, VIA and K-Cups", "r")],
    pf_held="held back", pf_thru="got through",
    pf_leg=[("green", "held back by loyalty"), ("red", "reached the premium")],
    pf_desc="Description: Starbucks' premium in the centre, ringed by buyer loyalty, with the five forces around it. New entrants, suppliers and "
            "buyers are stopped at the ring; rivals that copied the espresso drinks and home substitutes such as capsules break through to the premium.",
    # ---- 6.4 price against value, player by player
    db_t="Price index and perceived value index (average café = 100)",
    db_price="price", db_value="perceived value", db_avg="market average",
    db_rows=[(2, "McCafé", 92, 95, "Route 2", "similar value, a lower price"),
             (8, "Mid-market chain", 100, 90, "Route 8", "the same price, less value"),
             (4, "Starbucks", 140, 150, "Route 4", "more value, a higher price"),
             (5, "Specialty roasters", 180, 200, "Route 5", "much more value, for one niche")],
    db_desc="Description: for four coffee players, a dot for the price index and a dot for the perceived value index, average café = 100. McCafé 92 "
            "and 95, route 2; mid-market chain 100 and 90, route 8; Starbucks 140 and 150, route 4; specialty roasters 180 and 200, route 5. Green "
            "links: more value than price; red: less.",
    # ---- 6.5 the canvas as gaps
    dv_t="Luckin's score minus Starbucks' on each factor (illustrative, 0 to 5)",
    dv_sb="Starbucks", dv_less="Luckin invests less", dv_more="Luckin invests more",
    dv_rows=[("Seats: the third place", 5, 0.5, "eliminate"), ("Store size and rent", 4.5, 1, "reduce"), ("Price", 4.5, 2, "reduce"),
             ("Barista service", 4, 1.5, "reduce"), ("Coffee quality", 4, 3.5, "keep"), ("New flavours", 2.5, 4.5, "raise"),
             ("Ordering by app, coupons", 2.5, 5, "create"), ("Pickup and delivery", 1.5, 5, "raise")],
    dv_desc="Description: for eight factors, Starbucks' score on the left and the gap between Luckin's score and Starbucks' as a bar. Luckin is far "
            "below on seats, store size, price and barista service, where Starbucks scores highest, about level on coffee quality, and far above on "
            "new flavours, app ordering and pickup and delivery.",
    # ---- 6.5 ERRC as a cost bridge
    br_t="Cost per cup, from Starbucks' café to Luckin's app (€, illustrative)",
    br_rows=[("Starbucks' cup", "the third-place café: seats, large stores, baristas", "tot", "purple"),
             ("Eliminate", "the café to stay in: seats, the third place; cash and counter orders", "d", "red"),
             ("Reduce", "store size and rent; barista work", "d", "orange"),
             ("Raise and create", "pickup in minutes, delivery, app-only ordering, new drinks", "d", "green"),
             ("Luckin's cup", "a cost 25% lower", "tot", "blue")],
    br_box="At **%s**, 26%% below Starbucks' %s, Luckin keeps **%s** a cup (19%%) against Starbucks' %s (20%%): new demand from office workers "
           "who found Starbucks too dear or too slow",
    br_desc="Description: a horizontal bridge of cost per cup: Starbucks 2.80 euros; eliminating the café saves 0.50; reducing stores and barista work "
            "saves 0.30; raising and creating convenience, the app and delivery adds 0.10; Luckin 2.10, 25 percent lower. At a price of 2.60 Luckin "
            "keeps 0.50 a cup.",
    # ---- 6.6 Starbucks' moves through the stages
    tl_t="Starbucks, 1971 to 2017: the move that fitted each stage", tl_fit="What fitted",
    tl_stages=[("Emerging", "blue", "create the category: the Italian coffee bar"),
               ("Growth", "green", "build the brand and the stores faster than rivals"),
               ("Maturity (US)", "orange", "defend the premium, then redirect: abroad, home, the app"),
               ("Decline: one format", "red", "leave the declining format early")],
    tl_rows=[(0, "1971", "a seller of coffee beans in Seattle"),
             (1, "1987", "Schultz buys it and turns it into a chain of espresso cafés"),
             (1, "1992", "listed on the stock market"),
             (1, "1996", "first stores outside North America"),
             (1, "2007", "about 15,000 stores; Schultz warns the experience is diluted"),
             (2, "2008", "about 600 US stores closed; baristas retrained"),
             (2, "2008 on", "growth sought in China, in coffee for home, in the app"),
             (3, "2012 to 2017", "buys Teavana for $620m, then closes its mall stores")],
    tl_desc="Description: a timeline of Starbucks from 1971 to 2017 grouped by stage: emerging, a seller of beans in Seattle; growth, from Schultz's "
            "espresso cafés in 1987 to about 15,000 stores in 2007; maturity in the US from 2008, stores closed and growth sought in China, at home "
            "and in the app; decline in one format, Teavana's mall stores. Right, the move that fitted each stage.",
    # ---- 6.6 Teavana: one business, two answers
    fk_root=("Teavana", "a tea retailer Starbucks bought in 2012 for $620 million"),
    fk_a=("Its mall stores", [("Industry: unfavourable decline", "mall traffic falling for good, not a recession", "red"),
                              ("Strengths to stay: lacking", "Starbucks' edge is cafés, not loose tea in malls", "orange")],
          ("Quick divestment", "all the stores closed from 2017, early", "solid_red")),
    fk_b=("Its tea brand", [("Fits the cafés", "teas sold with the drinks in every Starbucks", "green"),
                            ("Fits the shelves", "packaged teas sold in supermarkets", "green")],
          ("Kept", "the brand lives on where Starbucks is strong", "solid_green")),
    fk_note="The decline matrix judges each business or format, not the whole company",
    fk_desc="Description: Teavana splits in two. Its mall stores face an unfavourable decline, mall traffic falling for good, and Starbucks lacks the "
            "strengths to stay, so they are divested quickly, closed from 2017. Its tea brand fits Starbucks' cafés and supermarket shelves, so it is kept.",
)

W["es"].update(
    tr_root="¿Cómo gana clientes?", tr_h=["1. Fuente de la ventaja", "2. Ámbito", "Quién está ahí"],
    tr_src=["Coste más bajo", "Singularidad", "Ninguna"],
    tr_scope=[("Todo el mercado", "liderazgo en costes"), ("Un segmento", "enfoque en costes"), ("Todo el mercado", "diferenciación"),
              ("Un segmento", "enfoque en diferenciación")],
    tr_leaves=[("McCafé", "espresso a precio de comida rápida, con máquinas en restaurantes que ya tiene"),
               ("Cápsulas de supermercado", "la taza decente más barata, para quien toma el café en casa"),
               ("Starbucks", "el tercer lugar, café que tuesta ella misma, baristas, un precio superior"),
               ("Tostadores de especialidad", "granos de origen único y métodos lentos para entendidos")],
    tr_mid=("Cadenas intermedias: a mitad de camino", "precio medio por una experiencia corriente: ni ventaja de coste ni sobreprecio"),
    tr_desc="Descripción: un árbol que sitúa a cada competidor del café con dos preguntas. Coste más bajo y todo el mercado: McCafé, liderazgo en "
            "costes. Coste más bajo y un segmento: las cápsulas de supermercado, enfoque en costes. Singularidad y todo el mercado: Starbucks, "
            "diferenciación. Singularidad y un segmento: los tostadores de especialidad, enfoque en diferenciación. Ninguna: las cadenas intermedias, "
            "a mitad de camino.",
    gp_t="Precio y coste unitario frente a la cafetería media (€ por taza)",
    gp_rows=[("McCafé", "palanca: coste"), ("Starbucks", "palanca: precio"), ("Cadena intermedia", "sin palanca")],
    gp_price="precio", gp_cost="coste unitario", gp_zero="cafetería media", gp_mh="Margen por taza",
    gp_m="%s frente a %s", gp_f="dif. de precio − dif. de coste",
    gp_desc="Descripción: para cada competidor, dos barras medidas desde la cafetería media (precio 2,50 y coste unitario 2,10 euros): McCafé tiene "
            "un precio 0,20 menor y un coste 0,40 menor, así que su margen es 0,20 mayor; Starbucks, un precio 1,00 mayor y un coste 0,70 mayor, "
            "margen 0,30 mayor; la cadena intermedia, el mismo precio y un coste 0,20 mayor, margen 0,20 menor.",
    si_t="La taza de Starbucks: lo que ve el cliente y lo que queda fuera de su vista",
    si_up="A la vista: donde Starbucks gasta (inductores de singularidad)",
    si_spend=[("el café", "solo arábica, comprado con sus propias normas y tostado con su receta"),
              ("la tienda", "cafeterías propias en zonas de paso: el tercer lugar"),
              ("el barista", "baristas formados preparan cada bebida al momento")],
    si_sum=("= %s por taza", "lo paga un sobreprecio de %s sobre la taza básica de McCafé"),
    si_line="la línea de visión del cliente",
    si_down="Fuera de la vista: donde ahorra (inductores de coste)",
    si_save=[("Logística interna", "compra a escala, a menudo con contratos a largo plazo"), ("Operaciones", "grandes plantas de tueste para todas las tiendas"),
             ("Logística externa", "tiendas agrupadas en cada ciudad que comparten entregas"),
             ("Marketing", "poca publicidad pagada: la tienda y el vaso hacen ese trabajo")],
    si_rule="Gastar donde el cliente mira, ahorrar donde no mira",
    si_desc="Descripción: una línea de visión divide en dos las actividades de Starbucks. Arriba, donde el cliente ve la singularidad, el coste extra por "
            "taza sobre la taza básica de McCafé: 0,20 euros del café, 0,50 de la tienda, 0,40 del barista, 1,10 en total, que paga un sobreprecio de "
            "1,20. Abajo, gestionado para el coste: compras a escala, grandes plantas de tueste, entregas compartidas, poca publicidad pagada.",
    pf_core=("El sobreprecio de Starbucks", "+%s por taza sobre McCafé"), pf_shield="fidelidad",
    pf_forces=[("Nuevos entrantes", "una marca global y miles de tiendas en las mejores zonas exigen años y capital para igualarlas", "g"),
               ("Proveedores", "arábica de muchas fincas y comerciantes; el margen absorbe las subidas del grano", "g"),
               ("Clientes", "millones de clientes individuales, fieles por costumbre y por la app Rewards", "g"),
               ("Rivales", "Dunkin' y McCafé añadieron espresso más barato: copiaron el producto visible", "r"),
               ("Sustitutivos", "máquinas de cápsulas en casa; Starbucks respondió con las suyas, VIA y K-Cup", "r")],
    pf_held="contenidos", pf_thru="lo atraviesan",
    pf_leg=[("green", "contenidas por la fidelidad"), ("red", "llegan al sobreprecio")],
    pf_desc="Descripción: el sobreprecio de Starbucks en el centro, rodeado por la fidelidad de sus clientes, con las cinco fuerzas alrededor. Los "
            "nuevos entrantes, los proveedores y los clientes se detienen en el anillo; los rivales que copiaron el espresso y los sustitutivos para "
            "casa, como las cápsulas, lo atraviesan y llegan al sobreprecio.",
    db_t="Índice de precio e índice de valor percibido (cafetería media = 100)",
    db_price="precio", db_value="valor percibido", db_avg="media del mercado",
    db_rows=[(2, "McCafé", 92, 95, "Ruta 2", "valor similar, precio menor"),
             (8, "Cadena intermedia", 100, 90, "Ruta 8", "el mismo precio, menos valor"),
             (4, "Starbucks", 140, 150, "Ruta 4", "más valor, precio mayor"),
             (5, "Tostadores de especialidad", 180, 200, "Ruta 5", "mucho más valor, para un nicho")],
    db_desc="Descripción: para cuatro competidores del café, un punto para el índice de precio y otro para el de valor percibido, cafetería media = "
            "100. McCafé 92 y 95, ruta 2; cadena intermedia 100 y 90, ruta 8; Starbucks 140 y 150, ruta 4; tostadores de especialidad 180 y 200, "
            "ruta 5. Enlace verde: más valor que precio; rojo: menos.",
    dv_t="Nota de Luckin menos nota de Starbucks en cada factor (ilustrativo, 0 a 5)",
    dv_sb="Starbucks", dv_less="Luckin invierte menos", dv_more="Luckin invierte más",
    dv_rows=[("Asientos: el tercer lugar", 5, 0.5, "eliminar"), ("Tamaño de tienda, alquiler", 4.5, 1, "reducir"), ("Precio", 4.5, 2, "reducir"),
             ("Servicio del barista", 4, 1.5, "reducir"), ("Calidad del café", 4, 3.5, "mantener"), ("Sabores nuevos", 2.5, 4.5, "incrementar"),
             ("Pedido por app, cupones", 2.5, 5, "crear"), ("Recogida y reparto", 1.5, 5, "incrementar")],
    dv_desc="Descripción: para ocho factores, la nota de Starbucks a la izquierda y la diferencia entre la nota de Luckin y la de Starbucks como barra. "
            "Luckin queda muy por debajo en asientos, tamaño de tienda, precio y servicio del barista, donde Starbucks puntúa más alto, casi igual en "
            "calidad del café, y muy por encima en sabores nuevos, pedido por app y recogida y reparto.",
    br_t="Coste por taza, de la cafetería de Starbucks a la app de Luckin (€, ilustrativo)",
    br_rows=[("Taza de Starbucks", "la cafetería tercer lugar: asientos, tiendas grandes, baristas", "tot", "purple"),
             ("Eliminar", "la cafetería para quedarse: asientos, el tercer lugar; efectivo y pedido en barra", "d", "red"),
             ("Reducir", "tamaño de tienda y alquiler; trabajo del barista", "d", "orange"),
             ("Incrementar y crear", "recogida en minutos, reparto, pedido solo por app, bebidas nuevas", "d", "green"),
             ("Taza de Luckin", "un coste un 25% menor", "tot", "blue")],
    br_box="A **%s**, un 26%% menos que los %s de Starbucks, Luckin gana **%s** por taza (19%%) frente a %s (20%%): demanda nueva de oficinistas "
           "para quienes Starbucks era demasiado caro o lento",
    br_desc="Descripción: un puente horizontal del coste por taza: Starbucks 2,80 euros; eliminar la cafetería ahorra 0,50; reducir tiendas y trabajo "
            "del barista ahorra 0,30; incrementar y crear comodidad, la app y el reparto suma 0,10; Luckin 2,10, un 25 por ciento menos. A un precio "
            "de 2,60, Luckin gana 0,50 por taza.",
    tl_t="Starbucks, de 1971 a 2017: el movimiento que encajaba en cada etapa", tl_fit="Lo que encajaba",
    tl_stages=[("Emergente", "blue", "crear la categoría: el bar de café italiano"),
               ("Crecimiento", "green", "construir la marca y las tiendas más deprisa que los rivales"),
               ("Madurez (EE. UU.)", "orange", "defender el sobreprecio y reorientarse: exterior, casa, la app"),
               ("Declive: un formato", "red", "salir pronto del formato en declive")],
    tl_rows=[(0, "1971", "vende café en grano en Seattle"),
             (1, "1987", "Schultz la compra y la convierte en una cadena de cafeterías"),
             (1, "1992", "sale a bolsa"),
             (1, "1996", "primeras tiendas fuera de Norteamérica"),
             (1, "2007", "unas 15.000 tiendas; Schultz avisa de que la experiencia se diluye"),
             (2, "2008", "cierra unas 600 tiendas en EE. UU.; vuelve a formar a los baristas"),
             (2, "desde 2008", "busca crecer en China, en el café para casa, en la app"),
             (3, "2012 a 2017", "compra Teavana por 620 millones de dólares y cierra sus tiendas")],
    tl_desc="Descripción: una línea de tiempo de Starbucks de 1971 a 2017 agrupada por etapas: emergente, vende café en grano en Seattle; "
            "crecimiento, de las cafeterías de espresso de Schultz en 1987 a unas 15.000 tiendas en 2007; madurez en EE. UU. desde 2008, cierre de "
            "tiendas y crecimiento buscado en China, en casa y en la app; declive de un formato, las tiendas de Teavana. A la derecha, el movimiento "
            "que encajaba en cada etapa.",
    fk_root=("Teavana", "cadena de tiendas de té que Starbucks compró en 2012 por 620 millones de dólares"),
    fk_a=("Sus tiendas en centros comerciales", [("Sector: declive desfavorable", "cada vez menos gente en los centros comerciales, para siempre", "red"),
                                              ("Fortalezas: ninguna", "la ventaja de Starbucks son las cafeterías, no el té a granel", "orange")],
          ("Desinversión rápida", "cierra todas las tiendas desde 2017, pronto", "solid_red")),
    fk_b=("Su marca de té", [("Encaja en las cafeterías", "tés vendidos con las bebidas en cada Starbucks", "green"),
                             ("Encaja en los lineales", "tés envasados en los supermercados", "green")],
          ("Se queda", "la marca vive donde Starbucks es fuerte", "solid_green")),
    fk_note="La matriz del declive juzga cada negocio o formato, no la empresa entera",
    fk_desc="Descripción: Teavana se divide en dos. Sus tiendas en centros comerciales sufren un declive desfavorable, con cada vez menos visitantes "
            "para siempre, y Starbucks no tiene fortalezas para quedarse, así que se desinvierte deprisa: cierran desde 2017. Su marca de té encaja en "
            "las cafeterías y en los lineales del supermercado, así que se queda.",
)


def _elbow(s, x1, y1, x2, y2, color="muted", sw=1.3):
    xm = (x1 + x2) / 2
    s.path("M%.1f,%.1f H%.1f V%.1f H%.1f" % (x1, y1, xm, y2, x2 - 2), color=color, sw=sw, head="end")


def ex_tree(L):
    """Case: two questions (source of the advantage, then scope) place each coffee player; Starbucks' path in purple."""
    w = W[L]
    s = Svg(640, 330, w["tr_desc"])
    for x, h in zip((170, 309, 514), w["tr_h"]):
        s.text(x, 16, h, size=10.5, bold=True, color="muted")
    ys = [52, 112, 182, 242]                       # leaves and scope nodes
    ysrc = [(ys[0] + ys[1]) / 2, (ys[2] + ys[3]) / 2, 302]
    yroot = 182
    s.box(12, yroot - 30, 92, 60, w["tr_root"], tone="grey", bold=True, size=10.5)
    tones = ["blue", "purple", "red"]
    for i, (lab, y) in enumerate(zip(w["tr_src"], ysrc)):
        hi = i == 1
        _elbow(s, 104, yroot, 122, y, color="purple" if hi else "muted", sw=2 if hi else 1.3)
        s.box(122, y - 17, 96, 34, lab, tone=tones[i], bold=True, size=10.5, dash=i == 2, sw=2 if hi else 1.2)
    for j, ((sc, strat), y) in enumerate(zip(w["tr_scope"], ys)):
        src_y = ysrc[j // 2]
        hi = j == 2
        tone = "blue" if j < 2 else "purple"
        _elbow(s, 218, src_y, 236, y, color="purple" if hi else "muted", sw=2 if hi else 1.3)
        s.box(236, y - 22, 146, 44, strat, title=sc, tone=tone, size=9.5, title_size=10.5, sw=2 if hi else 1.2)
        s.arrow(382, y, 398, y, color="purple" if hi else "muted", sw=2 if hi else 1.3)
        t, d = w["tr_leaves"][j]
        s.box(400, y - 27, 228, 54, d, title=t, tone="white", size=9.5, title_size=11, align="start", pad=12, sw=2.2 if hi else 1.2)
        if hi:
            s.rect(400, y - 27, 228, 54, fill="none", stroke="purple", rx=7, sw=2.2)
    t, d = w["tr_mid"]
    s.arrow(218, ysrc[2], 234, ysrc[2], color="red", sw=1.3, dash=True)
    s.box(236, ysrc[2] - 22, 392, 44, d, title=t, tone="red", size=9.5, title_size=10.5, align="start", pad=10)
    return s.render()


def ex_gaps(L):
    """Case: the two levers as gaps from the average café; McCafé's lever is its cost, Starbucks' its price, the mid-market chain has none."""
    w = W[L]
    s = Svg(640, 292, w["gp_desc"])
    s.text(20, 18, w["gp_t"], size=11, bold=True, anchor="start")
    z, k = 272, 130
    data = [(-0.20, -0.40, 0.60, "blue", "cost"), (1.00, 0.70, 0.70, "purple", "price"), (0.00, 0.20, 0.20, "red", None)]
    y0, rs = 50, 74
    s.line(z, y0 - 6, z, y0 + 3 * rs - 14, color="fg", sw=1.2)
    for v in (-0.50, 0.50, 1.00):
        x = z + v * k
        s.line(x, y0 - 6, x, y0 + 3 * rs - 14, color="light", sw=1, dash="3 3")
    for v in (-0.50, 0.00, 0.50, 1.00):
        s.text(z + v * k, y0 + 3 * rs - 2, money(L, v, sign=True) if v else "0", size=9.5, color="muted")
    s.text(z, y0 + 3 * rs + 14, w["gp_zero"] + " (" + money(L, 2.50) + " / " + money(L, 2.10) + ")", size=9.5, color="muted")
    s.text(566, 28, w["gp_mh"], size=10.5, bold=True)
    s.text(566, 42, w["gp_f"], size=9, color="muted")
    for i, ((name, lever), (dp, dc, m, tone, lv)) in enumerate(zip(w["gp_rows"], data)):
        y = y0 + i * rs
        s.text(20, y + 16, name, size=11, bold=True, anchor="start")
        s.pill(20, y + 26, lever, tone=tone, size=9.5, h=17)
        for j, (v, kind, c) in enumerate([(dp, "price", "purple"), (dc, "cost", "blue")]):
            by = y + 4 + j * 24
            strong = lv == kind
            if abs(v) > 0.001:
                x1, x2 = sorted((z, z + v * k))
                s.rect(x1, by, x2 - x1, 18, fill=c if strong else c + "_s", stroke=c, rx=2, opacity=0.85 if strong else None)
            else:
                s.line(z, by, z, by + 18, color=c, sw=3)
            lab = w["gp_price"] if kind == "price" else w["gp_cost"]
            txt = (money(L, v, sign=True) if abs(v) > 0.001 else money(L, 0)) + "  " + lab
            if v < 0:
                s.text(z + v * k - 5, by + 13, txt, size=9.5, anchor="end", color=c, bold=strong)
            else:
                s.text(z + max(v, 0) * k + 6, by + 13, txt, size=9.5, anchor="start", color=c, bold=strong)
        d = m - 0.40
        c = "green" if d > 0 else "red"
        s.text(566, y + 24, money(L, m), size=15, bold=True, color=c)
        s.text(566, y + 40, w["gp_m"] % (money(L, d, sign=True), money(L, 0.40)), size=9.5, color=c, bold=True)
    return s.render()


def ex_sight(L):
    """Case: uniqueness drivers in sight (the extra cost per cup), cost drivers out of sight, split by the buyer's line of sight."""
    w = W[L]
    s = Svg(640, 322, w["si_desc"])
    s.text(320, 16, w["si_t"], size=11, bold=True)
    s.text(20, 38, w["si_up"], size=10.5, bold=True, color="purple", anchor="start")
    for i, ((t, d), v) in enumerate(zip(w["si_spend"], (0.20, 0.50, 0.40))):
        s.box(20 + i * 152, 46, 144, 66, d, title=money(L, v, sign=True) + " " + t, tone="purple", size=9.5, title_size=11)
    s.box(476, 46, 144, 66, w["si_sum"][1] % money(L, 1.20), title=w["si_sum"][0] % money(L, 1.10), tone="solid_orange", size=9.5, title_size=12)
    s.path("M10,136 C60,128 110,144 160,136 C210,128 260,144 310,136 C360,128 410,144 460,136 C510,128 560,144 630,136 L630,292 L10,292 Z",
           color="blue_s", fill="blue_s", sw=0)
    s.line(14, 126, 626, 126, color="muted", sw=1.2, dash="6 4")
    s.text(626, 121, w["si_line"], size=9.5, color="muted", anchor="end", italic=True)
    s.text(20, 160, w["si_down"], size=10.5, bold=True, color="blue", anchor="start")
    for i, (t, d) in enumerate(w["si_save"]):
        x = 20 + i * 152
        s.rect(x, 170, 144, 72, fill="white", stroke="blue", rx=7)
        s.box(x, 170, 144, 72, d, title=t, tone="none", size=9.5, title_size=10.5)
    s.text(320, 272, w["si_rule"], size=11, bold=True, color="fg")
    return s.render()


def ex_pressure(L):
    """Case: the five forces against Starbucks' premium; loyalty stops entrants, suppliers and buyers, rivals and substitutes get through."""
    w = W[L]
    s = Svg(640, 338, w["pf_desc"])
    cx, cy = 320, 165
    ring = (cx - 98, cy - 46, 196, 92)
    core = (cx - 82, cy - 27, 164, 54)
    s.rect(*ring, fill="purple_s", stroke="purple", rx=22, sw=1.6, dash="6 4", opacity=0.35)
    s.text(ring[0] + 14, ring[1] + 13, w["pf_shield"], size=9.5, bold=True, italic=True, color="purple", anchor="start")
    t, d = w["pf_core"]
    s.box(*core, d % money(L, 1.20), title=t, tone="purple", size=10, title_size=10.5)
    boxes = [(10, 6, 200, 72), (220, 6, 200, 72), (430, 6, 200, 72), (10, 246, 222, 72), (408, 246, 222, 72)]
    order = [1, 0, 2, 3, 4]          # suppliers left, entrants centre, buyers right on top; rivals and substitutes below
    for (name, fact, v), k in zip(w["pf_forces"], order):
        x, y, bw, bh = boxes[k]
        held = v == "g"
        s.box(x, y, bw, bh, fact, title=name + ": " + (w["pf_held"] if held else w["pf_thru"]), tone="green" if held else "red",
              size=9.5, title_size=10.5)
        tx = {0: cx - 70, 1: cx, 2: cx + 70, 3: cx - 50, 4: cx + 50}[k]
        if held:
            sx, sy = x + bw / 2 + (tx - cx) * 0.6, y + bh
            ex, ey = tx, ring[1] - 4
            s.line(sx, sy, ex, ey, color="green", sw=2)
            ux, uy = ex - sx, ey - sy
            n = math.hypot(ux, uy) or 1
            ux, uy = ux / n, uy / n
            s.line(ex - uy * 10, ey + ux * 10, ex + uy * 10, ey - ux * 10, color="green", sw=3.2)
        else:
            sx, sy = x + bw / 2, y
            s.arrow(sx, sy, tx, core[1] + core[3] + 2, color="red", sw=2.4)
    s.legend(222, 333, w["pf_leg"], size=9.5)
    return s.render()


def _edge_box(x, y, bw, bh, tx, ty):
    """Point on the border of the box (x, y, bw, bh) on the way from its centre to (tx, ty)."""
    cx, cy = x + bw / 2, y + bh / 2
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    t = min((bw / 2) / abs(dx) if dx else 1e9, (bh / 2) / abs(dy) if dy else 1e9)
    return cx + dx * t, cy + dy * t


def ex_dumbbell(L):
    """Case: each coffee player's price index against its perceived value index; the gap and its direction give the route."""
    w = W[L]
    s = Svg(640, 286, w["db_desc"])
    s.text(20, 18, w["db_t"], size=11, bold=True, anchor="start")
    s.circle(28, 36, 5, tone="white", stroke="fg", sw=1.6)
    s.text(38, 40, w["db_price"], size=9.5, color="muted", anchor="start")
    s.circle(100, 36, 5, tone="solid_dark")
    s.text(110, 40, w["db_value"], size=9.5, color="muted", anchor="start")
    lo, hi, X0, X1 = 70, 210, 206, 460
    px = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    top, rs = 62, 50
    bot = top + 4 * rs - 14
    s.line(px(100), top - 10, px(100), bot, color="fg", sw=1, dash="5 3")
    for v in (70, 100, 140, 180, 210):
        s.line(px(v), bot, px(v), bot + 4, color="muted")
        s.text(px(v), bot + 16, str(v), size=9.5, color="muted")
    s.text(px(100), bot + 30, w["db_avg"], size=9.5, color="muted")
    s.line(X0, bot, X1, bot, color="muted")
    for i, (n, name, p, v, route, read) in enumerate(w["db_rows"]):
        y = top + i * rs + 12
        tone = _tone_of(n)
        _dot(s, 30, y, 11, tone, str(n), 10.5)
        s.text(48, y + 4, name, size=10.5, bold=True, anchor="start")
        s.line(X0, y, X1, y, color="light", sw=1)
        c = "green" if v > p else "red"
        sg = 1 if v > p else -1
        if abs(px(v) - px(p)) >= 30:
            s.arrow(px(p) + 6 * sg, y, px(v) - 7 * sg, y, color=c, sw=2.4)
        elif abs(px(v) - px(p)) > 13:
            s.line(px(p) + 6 * sg, y, px(v) - 6 * sg, y, color=c, sw=2.4)
        s.circle(px(p), y, 5.5, tone="white", stroke="fg", sw=1.6)
        s.circle(px(v), y, 5.5, tone="solid_dark")
        s.text(px(p), y + 17, str(p), size=9, color="muted")
        s.text(px(v), y - 10, str(v), size=9, bold=True, color=c)
        s.text(476, y - 2, route, size=10.5, bold=True, color=tone, anchor="start")
        s.text(476, y + 12, read, size=9.5, color="fg", anchor="start")
    return s.render()


def ex_divergence(L):
    """Case: the strategy canvas read as gaps; Luckin falls furthest below Starbucks where Starbucks scores highest."""
    w = W[L]
    s = Svg(640, 314, w["dv_desc"])
    s.text(20, 18, w["dv_t"], size=11, bold=True, anchor="start")
    acol = {"reduce": "orange", "reducir": "orange", "eliminate": "red", "eliminar": "red", "raise": "green", "incrementar": "green",
            "create": "blue", "crear": "blue", "keep": "grey", "mantener": "grey"}
    z, k, y0, rh = 404, 32, 52, 30
    s.text(208, y0 - 10, w["dv_sb"], size=9.5, bold=True, color="muted")
    s.line(z, y0 - 8, z, y0 + 8 * rh, color="fg", sw=1.2)
    for i, (f, sb, lk, a) in enumerate(w["dv_rows"]):
        y = y0 + i * rh
        s.text(170, y + 14, f, size=10, anchor="end", bold=True)
        s.rect(180, y + 5, 60, 14, fill="light", stroke="light", rx=2)
        s.rect(180, y + 5, sb * 12, 14, fill="muted", stroke="muted", rx=2, opacity=0.6)
        s.text(244, y + 15, num(L, sb, 1 if sb % 1 else 0), size=9, color="muted", anchor="start")
        d = lk - sb
        c = acol[a]
        x1, x2 = sorted((z, z + d * k))
        if c == "grey":
            s.rect(x1, y + 3, max(x2 - x1, 2), 18, fill="grey", stroke="muted", rx=2)
        else:
            s.rect(x1, y + 3, x2 - x1, 18, fill=c + "_s", stroke=c, rx=2)
        vt = num(L, d, 1 if d % 1 else 0)
        vt = ("+" + vt) if d > 0 else vt
        if d <= -2:
            s.text(x1 + 5, y + 16, vt, size=9.5, bold=True, color=c, anchor="start")
        elif d < 0:
            s.text(x1 - 5, y + 16, vt, size=9.5, bold=True, color=c if c != "grey" else "muted", anchor="end")
        else:
            s.text(x2 + 5, y + 16, vt, size=9.5, bold=True, color=c, anchor="start")
        s.pill(630, y + 3, a, tone=c if c != "grey" else "grey", size=9, h=17, anchor="end")
    s.text(z - 8, y0 + 8 * rh + 16, "← " + w["dv_less"], size=9.5, bold=True, color="red", anchor="end")
    s.text(z + 8, y0 + 8 * rh + 16, w["dv_more"] + " →", size=9.5, bold=True, color="green", anchor="start")
    return s.render()


def ex_bridge(L):
    """Case: ERRC as a horizontal bridge of cost per cup from Starbucks' café to Luckin's app; then price and margin."""
    w = W[L]
    s = Svg(640, 314, w["br_desc"])
    s.text(20, 18, w["br_t"], size=11, bold=True, anchor="start")
    x0, k, y0, rh = 150, 72, 34, 44
    spans = [(0, 2.80), (2.30, 2.80), (2.00, 2.30), (2.00, 2.10), (0, 2.10)]
    shown = [2.80, -0.50, -0.30, 0.10, 2.10]
    ends = [2.80, 2.30, 2.00, 2.10]          # the running cost after each row, joined to the next row by a dotted line
    for i, ((lab, d, kind, c), (a, b), v) in enumerate(zip(w["br_rows"], spans, shown)):
        y = y0 + i * rh
        s.text(20, y + 22, lab, size=10.5, bold=True, color=c if kind == "d" else "fg", anchor="start")
        xa, xb = x0 + a * k, x0 + b * k
        if kind == "tot":
            s.rect(xa, y + 8, xb - xa, 22, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(xb - 6, y + 23, money(L, v), size=10.5, bold=True, color="white", anchor="end")
        else:
            s.rect(xa, y + 8, xb - xa, 22, fill=c + "_s", stroke=c, rx=2)
            s.text(xa - 5 if v < 0 else xb + 5, y + 23, money(L, v, sign=True), size=10, bold=True, color=c, anchor="end" if v < 0 else "start")
        if i < len(ends):
            lx = x0 + ends[i] * k
            s.line(lx, y + 30, lx, y + rh + 8, color="muted", sw=1, dash="2 2")
        for j, ln in enumerate(wrap(d, 252, 9.5)[:2]):
            s.text(372, y + 15 + j * 12, ln, size=9.5, color="fg", anchor="start")
    s.line(x0, y0 + 2, x0, y0 + 5 * rh - 4, color="muted")
    s.box(20, 258, 610, 46, w["br_box"] % (money(L, 2.60), money(L, 3.50), money(L, 0.50), money(L, 0.70)), tone="blue", size=10, pad=12)
    return s.render()


def ex_timeline(L):
    """Case: Starbucks' moves from 1971 to 2017 as a timeline grouped by stage, with the move that fitted each stage."""
    w = W[L]
    rows = w["tl_rows"]
    s = Svg(640, 322, w["tl_desc"])
    s.text(20, 16, w["tl_t"], size=11, bold=True, anchor="start")
    s.text(536, 16, w["tl_fit"], size=10.5, bold=True, color="muted")
    y0, rh = 28, 36
    s.line(146, y0 + rh / 2, 146, y0 + (len(rows) - 0.5) * rh, color="line", sw=2)
    for st, (name, tone, fit) in enumerate(w["tl_stages"]):
        idx = [i for i, r in enumerate(rows) if r[0] == st]
        ya, yb = y0 + idx[0] * rh + 3, y0 + (idx[-1] + 1) * rh - 3
        s.box(14, ya, 116, yb - ya, name, tone=tone, bold=True, size=10.5)
        s.box(446, ya, 182, yb - ya, fit, tone=tone, size=9.5)
    for i, (st, yr, txt) in enumerate(rows):
        y = y0 + i * rh + rh / 2
        tone = w["tl_stages"][st][1]
        s.circle(146, y, 5.5, tone="solid_" + tone if tone != "purple" else "solid_blue")
        s.text(160, y + 4, yr, size=10.5, bold=True, color=tone, anchor="start")
        s.box(232, y - 15, 204, 30, txt, tone="none", size=9.5, align="start", pad=0)
    return s.render()


def ex_fork(L):
    """Case: Teavana split in two; the mall stores fail both tests of the decline matrix and are closed, the tea brand fits and is kept."""
    w = W[L]
    s = Svg(640, 290, w["fk_desc"])
    t, d = w["fk_root"]
    s.box(12, 104, 118, 78, d, title=t, tone="grey", size=9.5, title_size=12)
    for (name, tests, (rt, rd, rtone)), yc in ((w["fk_a"], 70), (w["fk_b"], 214)):
        _elbow(s, 130, 143, 146, yc, color="muted", sw=1.4)
        s.box(146, yc - 28, 112, 56, name, tone="white", bold=True, size=10.5)
        for j, (tt, td, tone) in enumerate(tests):
            ty = yc - 58 + j * 60
            s.box(282, ty, 172, 54, td, title=tt, tone=tone, size=9.5, title_size=10, align="start", pad=8)
            _elbow(s, 258, yc, 282, ty + 27, color="muted", sw=1.2)
            _elbow(s, 454, ty + 27, 478, yc, color="muted", sw=1.2)
        s.box(478, yc - 32, 150, 64, rd, title=rt, tone=rtone, size=9.5, title_size=12)
    s.text(320, 284, w["fk_note"], size=10.5, bold=True, color="fg")
    return s.render()


# ====================================================================== tool slides
# One slide per tool of the final-exam study sheet (build/tools_sheet.py), in the one tool-slide style: no title, subtitle or footer
# inside the drawing (the slide header, the acronym line and the how-to page carry them), 20/16 px margins, 12 bold headings in the
# block's tone, 10.5 body, 10 muted secondary, one box style, colours with one meaning each. Words live in W[L]["T_<tool>"].
from svg import text_width, matrix_axes, axes_room, AX_FOOT

TONE_S = {"blue": "blue_s", "orange": "orange_s", "green": "green_s", "red": "red_s", "purple": "purple_s", "grey": "grey"}
WRAP = 0.92   # the width estimate runs a little short of the rendered text, so wrapped lines use 92% of the room
HS, BS, SS, AS, PAD = 12, 10.5, 10, 10, 10   # the tool-slide style: heading, body, secondary and axis sizes, box padding


def _wr(text, width, size, bold=False):
    return wrap(text, width * WRAP, size, bold) if text else []


def _lines(s, x, y, text, width, size, lh=None, anchor="start", max_lines=None, **kw):
    """Wrapped text from baseline y; returns the baseline of the last line. Raises past max_lines."""
    ls = _wr(text, width, size, kw.get("bold", False))
    if max_lines and len(ls) > max_lines:
        raise ValueError("text needs %d lines, room for %d: %s" % (len(ls), max_lines, text))
    lh = lh or size * 1.3
    for i, ln in enumerate(ls):
        s.text(x, y + i * lh, ln, size=size, anchor=anchor, **kw)
    return y + (len(ls) - 1) * lh


def _bx(s, x, y, w, h, tone, solid=False):
    """The one box style: rx 7, soft fill with a 1.2 stroke in the tone; solid only for the slide's result."""
    if solid:
        s.rect(x, y, w, h, fill=tone, stroke=tone, rx=7, sw=1.2)
    elif tone == "grey":
        s.rect(x, y, w, h, fill="grey", stroke="line", rx=7, sw=1.2)
    else:
        s.rect(x, y, w, h, fill=TONE_S[tone], stroke=tone, rx=7, sw=1.2)


def _block_h(w, head, body=None, sec=None, pad=PAD):
    """Height a block needs: a heading, then body text, then secondary text."""
    tw = w - 2 * pad
    y = pad + 11 + 15 * (len(_wr(head, tw, HS, True)) - 1)
    if body:
        y += 17 + 13.5 * (len(_wr(body, tw, BS)) - 1)
    if sec:
        y += 15 + 12.5 * (len(_wr(sec, tw, SS)) - 1)
    return y + 4 + pad - 1


def _block(s, x, y, w, h, tone, head, body=None, sec=None, pad=PAD, solid=False, anchor="start", valign="top", ex=None, ex_bold=False):
    """A box with a 12 bold heading in its tone, 10.5 body text and 10 muted secondary text. Raises if the text overflows.
    ex: a worked example that takes the place of the body and secondary text while the slide's example shows (bold for a name)."""
    need = _block_h(w, head, body, sec, pad)
    if ex:
        need = max(need, _block_h(w, head, None, None, pad) + 17 + 13.5 * (len(_wr(ex, w - 2 * pad, BS, ex_bold)) - 1))
    h = need if h is None else h
    if need > h + 0.5:
        raise ValueError("block overflows (%d > %d): %s" % (need, h, head))
    _bx(s, x, y, w, h, tone, solid)
    hc, bc, sc = ("#ffffff",) * 3 if solid else ("fg" if tone == "grey" else tone, "fg", "muted")
    tx = x + pad if anchor == "start" else x + w / 2
    yy = y + pad + 11 + ((h - need) / 2 if valign == "middle" else 0)
    yy = _lines(s, tx, yy, head, w - 2 * pad, HS, lh=15, anchor=anchor, bold=True, color=hc)
    if ex:
        s.group("tex")
        _lines(s, tx, yy + 17, ex, w - 2 * pad, BS, lh=13.5, anchor=anchor, color="#ffffff" if solid else "fg", bold=ex_bold)
        s.end().group("tpl off")
    if body:
        yy = _lines(s, tx, yy + 17, body, w - 2 * pad, BS, lh=13.5, anchor=anchor, color=bc)
    if sec:
        _lines(s, tx, yy + 15, sec, w - 2 * pad, SS, lh=12.5, anchor=anchor, color=sc)
    if ex:
        s.end()
    return h


def _ring(s, x, y, r, tone, label):
    """A numbered marker: white disc, tone ring, tone numeral."""
    s.circle(x, y, r, fill="white", stroke=tone, sw=1.4)
    s.text(x, y + 0.5, label, size=11, bold=True, color=tone, valign="middle")

W["en"].update(
    T_gen=dict(
        cols=[("Lower cost", "orange"), ("Uniqueness", "blue")],
        rows=[("Broad scope", "whole market"), ("Narrow scope", "one segment")],
        cells=[[("Cost leadership", "lowest cost in the industry", None), ("Differentiation", "a premium for something unique",
                                                                            "e.g. prestige, brand, technology, service")],
               [("Cost focus", "lowest cost in one segment", None), ("Differentiation focus", "uniqueness for one niche", None)]],
        stuck="stuck in the middle",
        bt="Margin = price − cost", bars=["Average", "Cost\nleader", "Differen-\ntiator", "Stuck in\nthe middle"],
        notes=[None, "cost ↓", "price ↑", "thin\nmargin"], leg=["unit cost", "margin", "average cost"],
        desc="Description: two sources of advantage, lower cost or uniqueness, by two scopes, the whole market or one segment: cost "
             "leadership, differentiation, cost focus and differentiation focus, with stuck in the middle at the centre. Margin bars: the cost "
             "leader lowers its unit cost, the differentiator raises its price, and a firm stuck in the middle keeps a thin margin."),
    T_bow=dict(
        labels={1: "No frills", 2: "Low\nprice", 3: "Hybrid", 4: "Differentiation", 5: "Focused\ndifferentiation", 6: "Price up,\nsame value",
                7: "Price up,\nless value", 8: "Less value, same price"},
        y="Perceived added value", x="Price (100 = market average)", yt=("high", "low"), xt=("low", "high"),
        cards=[("Price (1–2)", "needs the lowest cost", "orange"),
               ("Hybrid (3)", "needs low cost and uniqueness at once", "green"),
               ("Differentiation (4–5)", "needs value buyers can see; route 5 serves one segment at a premium", "blue"),
               ("Failure (6–8)", "buyers leave unless rivals follow or there is a monopoly", "red")],
        desc="Description: price on the horizontal axis and perceived added value on the vertical one, both indices with the market average "
             "at 100. Eight routes leave the average: 1 and 2 price, 3 hybrid, 4 and 5 differentiation, 6 to 8 failure."),
)

W["es"].update(
    T_gen=dict(
        cols=[("Coste más bajo", "orange"), ("Singularidad", "blue")],
        rows=[("Ámbito amplio", "todo el mercado"), ("Ámbito reducido", "un segmento")],
        cells=[[("Liderazgo en costes", "el menor coste del sector", None), ("Diferenciación", "un sobreprecio por algo único",
                                                                          "p. ej. prestigio, marca, tecnología, servicio")],
               [("Enfoque en costes", "el menor coste en un segmento", None), ("Enfoque en diferenciación", "singularidad para un nicho", None)]],
        stuck="a mitad de camino",
        bt="Margen = precio − coste", bars=["Media", "Líder en\ncostes", "Diferen-\nciador", "A mitad\nde camino"],
        notes=[None, "coste ↓", "precio ↑", "margen\nfino"], leg=["coste unitario", "margen", "coste medio"],
        desc="Descripción: dos fuentes de ventaja, coste más bajo o singularidad, por dos ámbitos, todo el mercado o un segmento: liderazgo en "
             "costes, diferenciación, enfoque en costes y enfoque en diferenciación, con la posición a mitad de camino en el centro. Barras de "
             "margen: el líder en costes baja su coste unitario, el diferenciador sube su precio y quien queda a mitad de camino tiene un "
             "margen fino."),
    T_bow=dict(
        labels={1: "Sin adornos", 2: "Precio\nbajo", 3: "Híbrida", 4: "Diferenciación", 5: "Diferenciación\nfocalizada", 6: "Más precio,\nmismo valor",
                7: "Más precio,\nmenos valor", 8: "Menos valor, mismo precio"},
        y="Valor añadido percibido", x="Precio (100 = media del mercado)", yt=("alto", "bajo"), xt=("bajo", "alto"),
        cards=[("Precio (1–2)", "exige el menor coste", "orange"),
               ("Híbrida (3)", "exige coste bajo y singularidad a la vez", "green"),
               ("Diferenciación (4–5)", "exige un valor que el cliente vea; la ruta 5 sirve a un segmento con sobreprecio", "blue"),
               ("Fracaso (6–8)", "el cliente se va, salvo que los rivales sigan o haya monopolio", "red")],
        desc="Descripción: precio en el eje horizontal y valor añadido percibido en el vertical, los dos como índices con la media del mercado "
             "en 100. Ocho rutas salen de la media: 1 y 2 precio, 3 híbrida, 4 y 5 diferenciación, 6 a 8 fracaso."),
)


# ------------------------------------------------------------------ Costes o diferenciación
def tool_generic(L):
    """Tool slide: source of advantage × scope, stuck in the middle at the centre, and margin bars showing what each choice does to
    price and unit cost."""
    t = W[L]["T_gen"]
    RX, RWD = 20, 92
    CX, CW = (120, 272), 144
    TY, TH = 16, 24
    # the example: the coffee market's four players in their cells and the mid-market chains stuck in the middle
    leaves, mid = [n for n, _ in W[L]["tr_leaves"]], W[L]["tr_mid"][0].split(":")[0]
    ex = [[leaves[0], leaves[2]], [leaves[1], leaves[3]]]
    rh = max(_block_h(CW, *c) for row in t["cells"] for c in row)
    RY = (TY + TH + 8, TY + TH + 8 + rh + 18)
    bot = RY[1] + rh
    s = Svg(640, bot + 16, t["desc"])
    s.src = TEX_SRC[L]["generic"]
    for (head, tone), x in zip(t["cols"], CX):
        _bx(s, x, TY, CW, TH, tone)
        s.text(x + CW / 2, TY + 16.5, head, size=HS, bold=True, color=tone)
    for (head, sec), y in zip(t["rows"], RY):
        _block(s, RX, y, RWD, rh, "grey", head, sec=sec, valign="middle")
    for r in range(2):
        for c in range(2):
            head, body, sec = t["cells"][r][c]
            _block(s, CX[c], RY[r], CW, rh, t["cols"][c][1], head, body, sec, ex=ex[r][c], ex_bold=True)
    sw = text_width(t["stuck"], HS, True) / WRAP + 20
    sx, sy = (CX[0] + CW + CX[1]) / 2 - sw / 2, RY[0] + rh + 9 - 12
    _bx(s, sx, sy, sw, 24, "red")
    s.text(sx + sw / 2, sy + 16.5, t["stuck"], size=HS, bold=True, color="red")
    s.group("tex").tag(sx - 12.5, sy + 12, mid, tone="red", dot="right")
    s.end()
    # margin bars: one unit against the average rival
    PX0 = 444
    s.text(532, 28, t["bt"], size=HS, bold=True)
    base, k = bot - 30, 34
    data = [(2.5, 2.1, "muted"), (2.35, 1.6, "orange"), (3.6, 2.75, "blue"), (2.5, 2.35, "red")]
    for i, ((p, c, tone), lab, note) in enumerate(zip(data, t["bars"], t["notes"])):
        bx = PX0 + i * 46
        s.rect(bx, base - c * k, 32, c * k, fill="orange_s", stroke="orange", rx=2, sw=1.2)
        s.rect(bx, base - p * k, 32, (p - c) * k, fill="green_s", stroke="green", rx=2, sw=1.2)
        s.text(bx + 16, base + 14, lab, size=SS, color=tone, bold=i > 0)
        if note:
            s.text(bx + 16, base - p * k - 6 - 12.5 * note.count("\n"), note, size=SS, bold=True, color=tone, lh=1.25)
    s.line(PX0 - 6, base - 2.1 * k, 620, base - 2.1 * k, color="muted", sw=1.2, dash=True)
    s.line(PX0 - 6, base, 620, base, color="muted", sw=1.2)
    for i, lab in enumerate(t["leg"]):
        lx, ly = PX0, 48 + 15 * i
        if i == 2:
            s.line(lx, ly - 4, lx + 12, ly - 4, color="muted", sw=1.2, dash=True)
        else:
            s.rect(lx, ly - 9, 12, 10, fill=("orange_s", "green_s")[i], stroke=("orange", "green")[i], rx=2, sw=1.2)
        s.text(lx + 17, ly, lab, size=SS, color="muted", anchor="start")
    if 48 + 15 * 2 + 6 > base - 2.5 * k - 18:
        raise ValueError("generic-strategy legend runs into the bars")
    return s.render()


# ------------------------------------------------------------------ Reloj de Bowman
BOW_TONE = {1: "orange", 2: "orange", 3: "green", 4: "blue", 5: "blue", 6: "red", 7: "red", 8: "red"}


def tool_bowman(L):
    """Tool slide: eight routes from the market average on price × perceived value, shaded by family, and what each family needs."""
    t = W[L]["T_bow"]
    GX, GY, GW, GH = 20 + axes_room(*t["yt"], "100"), 16, 352, 268
    # the clock (Daniel): one circle round the market average, eight equal arrows out to the numbered routes on it, names outside
    cx, cy, R, RC = GX + 172, GY + GH / 2, 84, 102     # R: the numbered routes, inside the circle; RC: the circle
    s = Svg(640, GY + GH + AX_FOOT, t["desc"])
    s.src = TEX_SRC[L]["bowman"]
    firm = {n: name for n, name, *_ in W[L]["db_rows"]}    # the example: the coffee players on the route their price and value take
    s.path("M%.1f,%.1f A%d,%d 0 1 1 %.1f,%.1f A%d,%d 0 1 1 %.1f,%.1f" % (cx - RC, cy, RC, RC, cx + RC, cy, RC, RC, cx - RC, cy), color="line", sw=1.6)
    matrix_axes(s, GX, GY, GX + GW, GY + GH, t["y"], t["x"], t["yt"][1], t["yt"][0], t["xt"][0], t["xt"][1], ycut=(cy, "100"), xcut=(cx, "100"))
    s.circle(cx, cy, 4, tone="solid_dark")
    for n, ang, _, pos in ROUTES:
        tone = BOW_TONE[n]
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        x, y = cx + R * ca, cy - R * sa
        lx, ly = cx + RC * ca, cy - RC * sa      # the name hangs off the circle, beyond the number
        s.arrow(cx + 7 * ca, cy - 7 * sa, cx + (R - 14) * ca, cy - (R - 14) * sa, color=tone, sw=2)
        _ring(s, x, y, 11, tone, str(n))
        for layer, lab, c in (("tpl off" if n in firm else "tpl", t["labels"][n], tone), ("tex", firm.get(n), "fg")):
            if not lab:
                continue
            k = 0
            if layer == "tex":      # a long name on two lines, grown away from the ring
                lab = "\n".join(wrap(lab, 90, BS, True))
                k = 6.25 * lab.count("\n")
            s.group(layer)
            if pos == "top":
                s.text(lx, ly - 12 - k, lab, size=BS, anchor="middle", valign="middle", bold=True, color=c)
            elif pos == "bottom":
                s.text(lx, ly + 14 + k, lab, size=BS, anchor="middle", valign="middle", bold=True, color=c)
            else:
                s.text(lx + (7 if pos == "start" else -7), ly, lab, size=BS, anchor=pos, valign="middle", bold=True, color=c)
            s.end()
    X, Wd = 440, 180
    y = GY
    for head, body, tone in t["cards"]:
        y += _block(s, X, y, Wd, None, tone, head, body) + 8
    if y - 8 > GY + GH + 39:
        raise ValueError("Bowman cards overflow")
    return s.render()


# "See example": the one source line under each tool slide whose example this unit carries
TEX_SRC = dict(en=dict(generic="Example: the coffee market, Starbucks (unit 6)", bowman="Example: the coffee market, Starbucks (unit 6)"),
               es=dict(generic="Ejemplo: el mercado del café, Starbucks (unidad 6)", bowman="Ejemplo: el mercado del café, Starbucks (unidad 6)"))
