"""Unit 5, the numbers: the framework figures (no company, no case figures) and the Starbucks case figures, in English (L="en")
or Spanish (L="es"). Every number was recomputed with a script.
Illustrative euro figures shared by the drawings: one visit brings a €5.00 ticket and €1.50 of variable cost (contribution €3.50, 70%).
Profit tree: 2.0m customers, 30 → 27 visits a year, ticket €4.80 → €5.00, fixed costs €170m (profit €28.0m → €19.0m).
New store: €511k of fixed costs a year, break-even 400 visits a day, 500 expected (€127,750 of profit, DOL 5).
Licensed store: €0.70 a visit to Starbucks, no fixed costs. Roasting line: −10, 3, 3.5, 4, 4, 4 (€m) at 10%.
Rewards member: 3 visits a month at €3.00 of margin each, 5% lapse a month, CAC €60.
Reported figures (in dollars): fiscal 2019 and 2020 revenue and operating income; fiscal 2024 P&L and balance sheet."""
from svg import Svg, C, text_width
from bilingual.common import rows

CF = [-10, 3, 3.5, 4, 4, 4]


def npv(r, cf=CF):
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))


def nf(L, v, dec=0, sign=False):
    """1,234.5 in English, 1.234,5 in Spanish; a typographic minus."""
    t = "{:,.{d}f}".format(abs(v), d=dec)
    if L == "es":
        t = t.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t


W = {
    "en": dict(
        # ---------------------------------------------------------------- profit tree
        pt_hl="The tree: each node splits into the next", pt_hr="Levers on each leaf",
        pt_nodes=[("Profit", "= revenue − costs"), ("Revenue", "= customers × frequency × ticket"), ("Costs", "= variable + fixed")],
        pt_leaves=[("Customers", "how many buy"), ("Frequency", "how often each one buys"), ("Average ticket", "how much per purchase"),
                   ("Variable costs", "per unit: rise with volume"), ("Fixed costs", "per period: rent, staff")],
        pt_right=["new segments, channels, more stores, conversion", "loyalty scheme, habit, subscription, seasonal products",
                  "price, up-selling, cross-selling, bundles, premium", "purchasing, waste, packaging, card fees",
                  "rent, staffing to traffic, shared services"],
        pt_foot="Compare each node with last year, the plan or a rival; follow the branch that moved; price its lever",
        pt_desc="Description: the profit tree. Profit splits into revenue and costs; revenue into customers, frequency and average ticket; costs "
                "into variable and fixed. On the right, the levers that act on each leaf.",
        ct_hl="Year 1 → year 2 (illustrative €)", ct_hr="Effect on profit",
        ct_nodes=[("Profit", "€28.0m → €19.0m\n= revenue − costs"), ("Revenue", "€288m → €270m\n= customers × visits × ticket"),
                  ("Costs", "€260m → €251m\n= variable + fixed")],
        ct_leaves=[("Customers", "2.0m → 2.0m"), ("Visits per customer", "30 → 27 a year (−10%)"), ("Average ticket", "€4.80 → €5.00 (+4%)"),
                   ("Variable costs", "€1.50 a visit: €90m → €81m"), ("Fixed costs", "stores, staff, overheads: €170m")],
        ct_right=["no change", "−6m visits × €3.30 of contribution = **−€19.8m**", "54m visits × €0.20 more = **+€10.8m**",
                  "the €9m saved is already inside the visits effect", "no change"],
        ct_foot="−€19.8m + €10.8m = −€9.0m: the higher ticket offset only half of what the lost visits cost",
        ct_desc="Description: Starbucks' profit tree, illustrative euros, year 1 to year 2. Profit falls from 28.0 to 19.0 million; customers and "
                "fixed costs do not move; visits per customer fall from 30 to 27 a year, costing 19.8 million; the ticket rises from 4.80 to 5.00 "
                "euros, adding 10.8 million.",
        br_unit="€ million", br_cols=["Year 1", "Year 2", "change"],
        br_rows=[("Visits (million)", "2.0m customers × 30, then × 27"), ("Revenue", "visits × €4.80, then × €5.00"),
                 ("Variable costs", "visits × €1.50"), ("Fixed costs", "stores, staff, overheads"), ("Profit", "revenue − variable − fixed")],
        br_l1="Visits: −6m × €3.30 of contribution (€4.80 − €1.50) = −€19.8m",
        br_l2="Ticket: +€0.20 × 54m visits = +€10.8m; together −€9.0m",
        br_t="Profit bridge (€m)", br_items=["Year 1", "visits", "ticket", "Year 2"],
        br_desc="Description: the profit worked line by line in millions of euros for both years, and a bridge from 28.0 to 19.0: minus 19.8 "
                "for the lost visits, plus 10.8 for the higher ticket.",
        lv_t="Each lever priced: € million of profit a year, at year-2 figures",
        lv_rows=[("+1 visit per customer a year", "2.0m customers × €3.50 of contribution"), ("+€0.10 on the ticket", "54m visits × €0.10, if no visit is lost"),
                 ("+50,000 customers", "50,000 × 27 visits × €3.50"), ("−2% of fixed costs", "2% × €170m"),
                 ("−€0.05 of variable cost a visit", "54m visits × €0.05")],
        lv_drop="the drop: €9.0m",
        lv_foot="The leaf that moved is the biggest lever: one visit back a year recovers 78% of the drop",
        lv_desc="Description: five levers priced in millions of euros of profit a year: one more visit per customer 7.0, ten cents more on the "
                "ticket 5.4 if no visit is lost, 50,000 more customers 4.7, two percent less fixed cost 3.4, five cents less variable cost a "
                "visit 2.7; the drop to recover is 9.0.",
        # ---------------------------------------------------------------- break-even
        bf_rev="Revenue", bf_tc="Total cost", bf_fc="Fixed costs", bf_loss="loss", bf_profit="profit", bf_be="Break-even",
        bf_be2="Q* = F ÷ (p − v)", bf_exp="expected", bf_mos="margin of safety", bf_x="Volume (units, visits, rooms…)", bf_y="€ a year",
        bf_boxes=[("Contribution", "price − variable cost per unit"), ("Break-even volume", "fixed costs ÷ unit contribution"),
                  ("Break-even revenue", "fixed costs ÷ contribution ratio (contribution ÷ price)"),
                  ("Margin of safety", "(expected − break-even) ÷ expected, which equals 1 ÷ DOL")],
        bf_desc="Description: a break-even chart without figures. Revenue starts at zero, total cost starts at the fixed costs; they cross at the "
                "break-even volume, with a loss to the left and a profit to the right; the gap to the expected volume is the margin of safety.",
        bc_rev="Revenue: €5.00 a visit", bc_tc="Total cost", bc_fc="Fixed €511k", bc_loss="loss", bc_be=("Break-even", "400 a day; €730k"),
        bc_prof="€127,750", bc_mos="margin of safety 20%", bc_x="Visits per day", bc_y="€ thousand a year",
        bc_boxes=[("Contribution", "€5.00 − €1.50 = **€3.50** a visit (70% of the ticket)"),
                  ("Break-even volume", "€511k / €3.50 = 146,000 visits a year = **400 a day**"),
                  ("Break-even revenue", "€511k / 0.70 = **€730k** a year"),
                  ("Expected: 500 visits a day", "(182,500 − 146,000) × €3.50 = **€127,750** of profit; margin of safety (500 − 400) / 500 = **20%**")],
        bc_desc="Description: break-even chart for a new Starbucks store, illustrative euros: fixed costs of 511 thousand a year, revenue and "
                "total cost crossing at 400 visits a day (730 thousand euros), and 127,750 euros of profit at the expected 500 visits a day.",
        dc_t="One visit: what is left to cover the fixed costs", dc_bars=["Today\n€5.00", "−10%\n€4.50"], dc_var="var. €1.50",
        dc_con="contribution %s", dc_t2="Visits a day needed", dc_groups=["Break-even", "Keep €127,750"], dc_leg=["at €5.00", "at €4.50"],
        dc_rows=[("New contribution", "€4.50 − €1.50 = **€3.00** (was €3.50)"), ("New break-even", "€511k / €3.00 = 170,333 = **467 a day**"),
                 ("Profit to defend", "at 500 a day: **€127,750** a year"), ("Visits to keep it", "500 × 3.50 / 3.00 = **583 a day**"),
                 ("The rule", "3.50 / 3.00 − 1 = **+17%** visits to stand still")],
        dc_foot="A 10% discount needs 17% more visits just to keep the same profit",
        dc_desc="Description: the store with a 10 percent discount: contribution falls from 3.50 to 3.00 euros a visit, break-even rises from 400 "
                "to 467 visits a day, and keeping the same profit needs 583 visits a day instead of 500.",
        # ---------------------------------------------------------------- operating leverage
        df_t1="Two cost structures, same sales and EBIT", df_a=("Fixed-heavy", "high DOL"), df_b=("Variable-heavy", "low DOL"),
        df_seg=["variable", "fixed", "EBIT"], df_t2="DOL = contribution ÷ EBIT = %ΔEBIT ÷ %Δsales", df_la="high DOL: steep line",
        df_lb="low DOL: gentle line", df_x="Change in sales", df_fall="← fall", df_rise="rise →", df_y="EBIT", df_now="today",
        df_zero="EBIT = 0 after a fall\nof 1 ÷ DOL",
        df_desc="Description: left, two firms with the same sales and EBIT, one with mostly fixed costs and one with mostly variable costs; right, "
                "EBIT as sales change: the fixed-heavy firm has the steeper line and reaches zero EBIT after a smaller fall in sales.",
        fy_t="Starbucks, fiscal 2019 → 2020 (fiscal 2019 = 100)", fy_g=["Revenue", "Operating income"],
        fy_v=[("$26.5bn", "$23.5bn"), ("$4.08bn", "$1.56bn")], fy_leg="grey bars: fiscal 2019; coloured bars: fiscal 2020",
        fy_rows=[("Revenue", "$26.5bn → $23.5bn: **−11.3%**"), ("Operating income", "$4.08bn → $1.56bn: **−61.7%**"),
                 ("Operating margin", "15.4% → **6.6%** of revenue"), ("Implied DOL", "61.7% / 11.3% = **5.5**"),
                 ("So", "each 1% of sales lost cost **5.5%** of profit")],
        fy_foot="Comparable transactions −22%, average ticket +10%: the traffic fell, the store costs stayed",
        fy_desc="Description: Starbucks' reported figures. Revenue fell from 26.5 to 23.5 billion dollars between fiscal 2019 and 2020, 11.3 percent; "
                "operating income fell from 4.08 to 1.56 billion, 61.7 percent; the implied degree of operating leverage is about 5.5.",
        sd_t="The store's P&L (€ thousand a year)",
        sd_bars=[("500 a day\nsales 913", ["variable 274", "fixed 511", "EBIT 128"]), ("450 a day (−10%)\nsales 821", ["variable 246", "fixed 511", "EBIT 64"])],
        sd_rows=[("Contribution", "182,500 visits × €3.50 = **€638,750**"), ("EBIT", "€638,750 − €511,000 = **€127,750**"),
                 ("DOL", "638,750 / 127,750 = **5.0**"), ("Visits −10%", "EBIT moves 5 × −10% = **−50%**: €63,875"),
                 ("Cushion", "EBIT = 0 after a fall of 1 / 5 = **20%**")],
        sd_box="= the store's margin of safety (5.2.1): DOL = 1 / margin of safety",
        sd_desc="Description: the store's P&L at 500 visits a day, sales 913, variable 274, fixed 511, EBIT 128 thousand euros, and after a 10 percent "
                "fall in visits, EBIT 64: a DOL of 5 halves the profit.",
        dv_x="Visits per day", dv_y="DOL", dv_be="break-even 400", dv_pt="%d: DOL %d", dv_t="The store: €3.50 a visit, €511k fixed",
        dv_h=["Visits a day", "EBIT (€)", "DOL"], dv_rows=[(420, "25,550", "21"), (450, "63,875", "9"), (500, "127,750", "5"), (600, "255,500", "3"),
                                                        (800, "511,000", "2")],
        dv_box="DOL = visits / (visits − 400): fragile just above break-even, calm far above it. Always say at which volume you computed it.",
        dv_desc="Description: the store's DOL against its visits a day: 21 at 420, 9 at 450, 5 at 500, 3 at 600 and 2 at 800; it explodes near "
                "the break-even of 400.",
        ls_own="own store: €3.50 a visit, €511k fixed", ls_lic="licensed: €0.70 a visit, no fixed costs", ls_x="Visits per day",
        ls_y="profit (€ thousand a year)", ls_cross="same profit: €127,750", ls_be="break-even 400",
        ls_rows=[("Own store", "break-even **400 a day**; DOL 5 at 500"), ("Licensed store", "€0.70 × 182,500 = **€127,750**; DOL **1**"),
                 ("Visits −10%", "own **−50%**, licensed **−10%**"), ("Visits +20%", "own **+100%**, licensed **+20%**")],
        ls_box="48% of Starbucks' 40,199 stores were licensed at the end of fiscal 2024: the partner carries the store's fixed costs.",
        ls_desc="Description: Starbucks' profit from one site against visits a day: its own store loses money below 400 visits and earns 3.50 euros "
                "a visit above; a licensed store earns 0.70 euros a visit with no fixed costs; both earn 127,750 euros at 500 visits a day.",
        # ---------------------------------------------------------------- NPV
        nf_leg=["cash flow", "value today", "cumulative cash"], nf_year="year %d", nf_inv="investment", nf_disc="÷ (1 + r) each year",
        nf_pay="payback", nf_t2="NPV against the discount rate", nf_npv="NPV at the\ncost of capital", nf_irr="IRR: NPV = 0",
        nf_x="Discount rate", nf_y="NPV", nf_f=[("NPV = Σ CF", ""), ("t", "sub"), (" ÷ (1 + r)", ""), ("t", "sup"), (" − I", ""), ("0", "sub")],
        nf_desc="Description: left, an investment followed by five yearly cash flows, each shown next to its smaller value today, and cumulative "
                "cash crossing zero at the payback; right, NPV falling as the discount rate rises, positive at the cost of capital and zero at the IRR.",
        nv_leg=["cash flow (€m)", "value today at 10%", "cumulative"], nv_year="year %d", nv_today="today:", nv_cum="cumulative +8.5",
        nv_pay="payback\n2.9 years",
        nv_rows=[("Discount factors at 10%", "0.909, 0.826, 0.751, 0.683, 0.621"), ("Values today", "2.73 + 2.89 + 3.01 + 2.73 + 2.48 = **13.84**"),
                 ("NPV", "13.84 − 10 = **+€3.84m**: it creates value"), ("Payback", "−7, −3.5, +0.5: 2 + 3.5 / 4 = **2.9 years**")],
        nv_box="So: invest. The line repays its €10m during year 3 and adds €3.84m of value at 10%.",
        nv_desc="Description: cash flows of a 10 million euro roasting line, 3, 3.5 and then 4 million a year, their value today at 10 percent, "
                "cumulative cash crossing zero at 2.9 years, and the NPV of 3.84 million.",
        ir_t="NPV of the roasting line at each discount rate (€m)", ir_x="Discount rate", ir_p10="€3.84m at 10%", ir_p14="€2.47m at 14%",
        ir_irr="IRR 23.3%",
        ir_rows=[("Try higher rates", "NPV at 20% = **+0.78**; at 25% = **−0.36**"), ("Interpolate", "20% + 5% × 0.78 / 1.14 = **23.4%**"),
                 ("Exact IRR", "**23.3%** > 10% cost of capital: **accept**"), ("A riskier rate", "at 14% NPV is still **€2.47m**"),
                 ("Cushion", "cash can fall 3.84 / 13.84 = **28%**")],
        ir_desc="Description: NPV of the roasting line against the discount rate: 3.84 million at 10 percent, 2.47 at 14, 0.78 at 20 and minus 0.36 "
                "at 25 percent; it crosses zero at the IRR of 23.3 percent.",
        pb_leg=["A: discount campaign, 3 + 3", "B: faster service, 1 + 2 + 3 + 3 + 3"], pb_y="cumulative cash (€m)", pb_year="year %d",
        pb_a="A: payback 1.7 years", pb_b="B: payback 2.7 years",
        pb_rows=[("Payback", "A: 1 + 2 / 3 = **1.7**; B: 2 + 2 / 3 = **2.7 years**"), ("NPV of A at 10%", "2.73 + 2.48 − 5 = **€0.2m**"),
                 ("NPV of B at 10%", "0.91 + 1.65 + 2.25 + 2.05 + 1.86 − 5 = **€3.7m**"), ("Decision", "choose **B**: about 18 times the value of A")],
        pb_npv="NPV €%sm",
        pb_desc="Description: cumulative cash of two 5 million euro options: A, a discount campaign, pays back in 1.7 years with an NPV of 0.2 "
                "million; B, equipment for faster service, pays back in 2.7 years with an NPV of 3.7 million.",
        # ---------------------------------------------------------------- unit economics
        uf_t="A cohort of new customers over time", uf_y="Customers still active", uf_x="Months since joining",
        uf_churn="each month a share,\nthe churn, leaves", uf_area="area under the curve = average life", uf_area2="= 1 ÷ churn",
        uf_m=("Monthly margin", "price − variable cost − rewards"), uf_l=("Average life", "1 ÷ monthly churn"),
        uf_ltv=("Lifetime value (LTV)", "monthly margin ÷ monthly churn"), uf_cac="CAC", uf_ltvb="LTV", uf_ratio="LTV ÷ CAC above 3",
        uf_pay="CAC payback = CAC ÷ monthly margin, within a year",
        uf_box="CAC = acquisition spend ÷ new customers, welcome discounts and free products included",
        uf_desc="Description: left, a cohort of new customers shrinking each month by the churn rate, with the area under the curve equal to the "
                "average life, 1 divided by churn; right, monthly margin times life gives the lifetime value, set against the acquisition cost.",
        rw_t="Cohort of 1,000 new Rewards members, 5% lapse a month", rw_y="Members still active", rw_x="Months since joining",
        rw_p12="540 left after a year", rw_p24="292 after\ntwo years", rw_area="area under the curve = average life", rw_area2="= 1 / 5% = 20 months",
        rw_m=("Monthly margin", "3 visits × €3.00 = **€9**"), rw_l=("Average life", "1 / 5% = **20 months**"),
        rw_ltv=("Lifetime value (LTV)", "€9 × 20 = **€180**"), rw_ratio="LTV / CAC = 180 / 60 = **3.0**",
        rw_pay="CAC paid back in 60 / 9 = **6.7 months**",
        rw_box="€3.00 a visit = €5.00 ticket − €1.50 of variable cost − €0.50 of free drinks and stars",
        rw_desc="Description: a cohort of 1,000 new Starbucks Rewards members, illustrative, losing 5 percent a month: 540 left after a year, 292 after "
                "two; a margin of 9 euros a month for 20 months gives an LTV of 180 euros against a CAC of 60.",
        ul_top="Base: 3 visits × €3.00 = €9 of margin a month; 5% lapse a month; CAC €60", ul_head="LTV / CAC", ul_bar="bar: 3",
        ul_rows=[("Base", "LTV = 9 / 0.05 = €180; 180 / 60"), ("Cut churn from 5% to 4%", "LTV = 9 / 0.04 = €225; 225 / 60"),
                 ("Raise the price 10% (€5.50)", "margin 3 × €3.50 = €10.50; LTV €210; 210 / 60"), ("Cut CAC to €50", "LTV stays €180; 180 / 50"),
                 ("Growth bought with discounts", "CAC €100, churn 7%: LTV €129; 129 / 100")],
        ul_foot="One point less churn beats a 10% price rise and a 17% cheaper CAC",
        ul_desc="Description: LTV to CAC of a Rewards member under four changes: base 3.0, churn down to 4 percent 3.75, price up 10 percent 3.5, CAC "
                "down to 50 euros 3.6, and growth bought with discounts 1.3.",
        # ---------------------------------------------------------------- KPIs
        kf_t1="The margin ladder (P&L)",
        kf_lab=["Revenue", "Cost of\ngoods", "Gross\nprofit", "Opex", "EBITDA", "D&A", "EBIT", "Interest\n+ tax", "Net\nincome"],
        kf_note="each blue subtotal ÷ revenue = a margin", kf_t2="DuPont: what drives the return", kf_roe=("ROE", "net income ÷ equity"),
        kf_f=[("Net margin", "net income ÷ revenue"), ("Asset turnover", "revenue ÷ assets"), ("Leverage", "assets ÷ equity")],
        kf_roa="ROA = net margin × asset turnover", kf_t3="OEE = availability × performance × quality",
        kf_oee=["planned time", "× availability", "× performance", "× quality = OEE"],
        kf_desc="Description: left, the P&L as a waterfall from revenue to net income, each subtotal over revenue being a margin; right top, DuPont: "
                "ROE equals net margin times asset turnover times leverage; right bottom, OEE as planned time shrinking with availability, performance "
                "and quality.",
        sp_t="Starbucks' P&L, fiscal 2024 ($bn, as reported)",
        sp_lab=["Revenue", "Product and\ndistribution", "After\nproduct\ncosts", "Store\noperating", "G&A and\nother, net", "EBITDA", "D&A",
                "Operating\nincome", "Interest\nand tax", "Net\nincome"],
        sp_margin="margin", sp_box="EBITDA of $6.9bn against $2.8bn of capital expenditure: EBITDA leaves out the cash that stores and roasting plants absorb.",
        sp_desc="Description: Starbucks' fiscal 2024 P&L in billions of dollars: revenue 36.2, product and distribution costs 11.2, store operating "
                "expenses 15.3, other costs 2.8, EBITDA 6.9 (19 percent), depreciation 1.5, operating income 5.4 (15.0 percent), interest and tax "
                "1.6, net income 3.8 (10.4 percent).",
        du_t="DuPont, Starbucks fiscal 2024 ($bn, as reported)", du_roe=("ROE", "3.76 / −7.45 = −50%: meaningless"),
        du_f=[("Net margin", "10.4%", "3.76 / 36.18"), ("Asset turnover", "1.15×", "36.18 / 31.34"), ("Leverage", "−4.2×", "31.34 / −7.45")],
        du_roa="ROA = 10.4% × 1.15 = **12.0%**\n3.76 / 31.34",
        du_b1="Equity is −$7.45bn: buybacks and dividends, partly paid with debt, exceeded the profits the company kept.",
        du_b2="With negative equity ROE flips sign and says nothing about the business: read ROA, margin × turnover.",
        du_desc="Description: DuPont with Starbucks' fiscal 2024 figures: net margin 10.4 percent times asset turnover 1.15 gives an ROA of 12.0 "
                "percent; equity is negative, minus 7.45 billion dollars, so leverage is minus 4.2 and ROE, minus 50 percent, is meaningless.",
        oe_t="One roasting line: where the planned time goes (illustrative)",
        oe_rows=[("Planned time", "100%", ""), ("Running", "× 90% availability", "breakdowns, changeovers"),
                 ("At rated speed", "× 85% performance", "slow roasts, short stops"), ("Good coffee", "73.4% = OEE", "batches off profile")],
        oe_pts="−%s pts",
        oe_l1="OEE = 0.90 × 0.85 × 0.96 = 73.4%: a line rated at 10,000 tonnes a year roasts 7,344 tonnes of good coffee.",
        oe_l2="At 80% OEE it would roast 8,000 tonnes (+656, +9%) without the €10m line.",
        oe_desc="Description: OEE of one roasting line: 90 percent availability, 85 percent performance and 96 percent quality leave 73.4 percent of "
                "the planned time as good coffee.",
    ),
    "es": dict(
        pt_hl="Cada nodo se divide en el siguiente", pt_hr="Palancas de cada hoja",
        pt_nodes=[("Beneficio", "= ingresos − costes"), ("Ingresos", "= clientes × frecuencia × ticket"), ("Costes", "= variables + fijos")],
        pt_leaves=[("Clientes", "cuántos compran"), ("Frecuencia", "cada cuánto compra cada uno"), ("Ticket medio", "cuánto gasta en cada compra"),
                   ("Costes variables", "por unidad: suben con el volumen"), ("Costes fijos", "por periodo: alquiler, plantilla")],
        pt_right=["nuevos segmentos, canales, más tiendas, conversión", "fidelización, hábito, suscripción, productos de temporada",
                  "precio, venta adicional, venta cruzada, packs, premium", "compras, mermas, envases, comisiones de tarjeta",
                  "alquiler, plantilla ajustada al tráfico, servicios compartidos"],
        pt_foot="Compara cada nodo con el año anterior, el plan o un rival; sigue la rama que se movió; ponle precio a su palanca",
        pt_desc="Descripción: el árbol de rentabilidad. El beneficio se divide en ingresos y costes; los ingresos en clientes, frecuencia y ticket "
                "medio; los costes en variables y fijos. A la derecha, las palancas que actúan sobre cada hoja.",
        ct_hl="Año 1 → año 2 (€, ilustrativo)", ct_hr="Efecto en el beneficio",
        ct_nodes=[("Beneficio", "28,0 M€ → 19,0 M€\n= ingresos − costes"), ("Ingresos", "288 M€ → 270 M€\n= clientes × visitas × ticket"),
                  ("Costes", "260 M€ → 251 M€\n= variables + fijos")],
        ct_leaves=[("Clientes", "2,0 M → 2,0 M"), ("Visitas por cliente", "30 → 27 al año (−10%)"), ("Ticket medio", "4,80 € → 5,00 € (+4%)"),
                   ("Costes variables", "1,50 € por visita: 90 → 81 M€"), ("Costes fijos", "tiendas, plantilla, estructura: 170 M€")],
        ct_right=["sin cambios", "−6 M visitas × 3,30 € de contribución = **−19,8 M€**", "54 M visitas × 0,20 € más = **+10,8 M€**",
                  "los 9 M€ ahorrados ya están dentro del efecto visitas", "sin cambios"],
        ct_foot="−19,8 M€ + 10,8 M€ = −9,0 M€: el ticket más alto solo compensó la mitad de lo que costaron las visitas perdidas",
        ct_desc="Descripción: el árbol de rentabilidad de Starbucks, euros ilustrativos, del año 1 al año 2. El beneficio baja de 28,0 a 19,0 millones; "
                "clientes y costes fijos no se mueven; las visitas por cliente bajan de 30 a 27 al año, lo que cuesta 19,8 millones; el ticket sube de "
                "4,80 a 5,00 euros, lo que suma 10,8 millones.",
        br_unit="millones de €", br_cols=["Año 1", "Año 2", "variación"],
        br_rows=[("Visitas (millones)", "2,0 M de clientes × 30, después × 27"), ("Ingresos", "visitas × 4,80 €, después × 5,00 €"),
                 ("Costes variables", "visitas × 1,50 €"), ("Costes fijos", "tiendas, plantilla, estructura"), ("Beneficio", "ingresos − variables − fijos")],
        br_l1="Visitas: −6 M × 3,30 € de contribución (4,80 € − 1,50 €) = −19,8 M€",
        br_l2="Ticket: +0,20 € × 54 M visitas = +10,8 M€; en total −9,0 M€",
        br_t="Puente del beneficio (M€)", br_items=["Año 1", "visitas", "ticket", "Año 2"],
        br_desc="Descripción: el beneficio línea a línea en millones de euros para los dos años, y un puente de 28,0 a 19,0: menos 19,8 por las "
                "visitas perdidas, más 10,8 por el ticket más alto.",
        lv_t="Cada palanca con su precio: millones de € de beneficio al año, con las cifras del año 2",
        lv_rows=[("+1 visita por cliente al año", "2,0 M de clientes × 3,50 € de contribución"), ("+0,10 € en el ticket", "54 M visitas × 0,10 €, si no se pierde ninguna visita"),
                 ("+50.000 clientes", "50.000 × 27 visitas × 3,50 €"), ("−2% de costes fijos", "2% × 170 M€"),
                 ("−0,05 € de coste variable por visita", "54 M visitas × 0,05 €")],
        lv_drop="la caída: 9,0 M€",
        lv_foot="La hoja que se movió es la mayor palanca: recuperar una visita al año devuelve el 78% de la caída",
        lv_desc="Descripción: cinco palancas valoradas en millones de euros de beneficio al año: una visita más por cliente 7,0, diez céntimos más de "
                "ticket 5,4 si no se pierde ninguna visita, 50.000 clientes más 4,7, un dos por ciento menos de costes fijos 3,4, cinco céntimos menos "
                "de coste variable por visita 2,7; la caída que hay que recuperar es de 9,0.",
        bf_rev="Ingresos", bf_tc="Coste total", bf_fc="Costes fijos", bf_loss="pérdida", bf_profit="beneficio", bf_be="Punto muerto",
        bf_be2="Q* = F ÷ (p − v)", bf_exp="previsto", bf_mos="margen de seguridad", bf_x="Volumen (unidades, visitas, habitaciones…)", bf_y="€ al año",
        bf_boxes=[("Contribución", "precio − coste variable por unidad"), ("Punto muerto en volumen", "costes fijos ÷ contribución unitaria"),
                  ("Punto muerto en ingresos", "costes fijos ÷ ratio de contribución (contribución ÷ precio)"),
                  ("Margen de seguridad", "(previsto − punto muerto) ÷ previsto, que es igual a 1 ÷ GAO")],
        bf_desc="Descripción: un gráfico de punto muerto sin cifras. Los ingresos empiezan en cero y el coste total en los costes fijos; se cruzan en el "
                "volumen de punto muerto, con pérdida a la izquierda y beneficio a la derecha; la distancia hasta el volumen previsto es el margen de seguridad.",
        bc_rev="Ingresos: 5,00 € por visita", bc_tc="Coste total", bc_fc="Fijos 511.000 €", bc_loss="pérdida", bc_be=("Punto muerto", "400 al día; 730.000 €"),
        bc_prof="127.750 €", bc_mos="margen de seguridad 20%", bc_x="Visitas al día", bc_y="miles de € al año",
        bc_boxes=[("Contribución", "5,00 € − 1,50 € = **3,50 €** por visita (70% del ticket)"),
                  ("Punto muerto en volumen", "511.000 € / 3,50 € = 146.000 visitas al año = **400 al día**"),
                  ("Punto muerto en ingresos", "511.000 € / 0,70 = **730.000 €** al año"),
                  ("Previsto: 500 visitas al día", "(182.500 − 146.000) × 3,50 € = **127.750 €** de beneficio; margen de seguridad (500 − 400) / 500 = **20%**")],
        bc_desc="Descripción: gráfico del punto muerto de una tienda nueva de Starbucks, euros ilustrativos: costes fijos de 511.000 euros al año, "
                "ingresos y coste total que se cruzan en 400 visitas al día (730.000 euros) y 127.750 euros de beneficio con las 500 visitas diarias previstas.",
        dc_t="Una visita: lo que queda para cubrir los costes fijos", dc_bars=["Hoy\n5,00 €", "−10%\n4,50 €"], dc_var="var. 1,50 €",
        dc_con="contribución %s", dc_t2="Visitas al día necesarias", dc_groups=["Punto muerto", "Mantener 127.750 €"], dc_leg=["a 5,00 €", "a 4,50 €"],
        dc_rows=[("Nueva contribución", "4,50 € − 1,50 € = **3,00 €** (antes 3,50 €)"), ("Nuevo punto muerto", "511.000 / 3,00 = 170.333 = **467 al día**"),
                 ("Beneficio que defender", "con 500 al día: **127.750 €** al año"), ("Visitas para mantenerlo", "500 × 3,50 / 3,00 = **583 al día**"),
                 ("La regla para quedarse igual", "3,50 / 3,00 − 1 = **+17%** de visitas")],
        dc_foot="Un descuento del 10% exige un 17% más de visitas solo para mantener el mismo beneficio",
        dc_desc="Descripción: la tienda con un descuento del 10 por ciento: la contribución baja de 3,50 a 3,00 euros por visita, el punto muerto sube "
                "de 400 a 467 visitas al día y mantener el mismo beneficio exige 583 visitas al día en lugar de 500.",
        df_t1="Dos estructuras de costes, mismas ventas y EBIT", df_a=("Muchos fijos", "GAO alto"), df_b=("Muchos variables", "GAO bajo"),
        df_seg=["variables", "fijos", "EBIT"], df_t2="GAO = contribución ÷ EBIT = %ΔEBIT ÷ %Δventas", df_la="GAO alto: empinada",
        df_lb="GAO bajo: suave", df_x="Variación de las ventas", df_fall="← caída", df_rise="subida →", df_y="EBIT", df_now="hoy",
        df_zero="EBIT = 0 tras una caída\nde 1 ÷ GAO",
        df_desc="Descripción: a la izquierda, dos empresas con las mismas ventas y el mismo EBIT, una con costes sobre todo fijos y otra sobre todo "
                "variables; a la derecha, el EBIT cuando cambian las ventas: la empresa con más fijos tiene la recta más inclinada y llega a EBIT cero "
                "con una caída de ventas menor.",
        fy_t="Starbucks, ejercicio 2019 → 2020 (ejercicio 2019 = 100)", fy_g=["Ingresos", "Resultado de explotación"],
        fy_v=[("26,5 mil M$", "23,5 mil M$"), ("4,08 mil M$", "1,56 mil M$")], fy_leg="barras grises: ejercicio 2019; en color: ejercicio 2020",
        fy_rows=[("Ingresos", "26,5 → 23,5 mil M$: **−11,3%**"), ("Resultado de explotación", "4,08 → 1,56 mil M$: **−61,7%**"),
                 ("Margen de explotación", "15,4% → **6,6%** de los ingresos"), ("GAO implícito", "61,7% / 11,3% = **5,5**"),
                 ("Por tanto", "cada 1% de ventas costó un **5,5%** del beneficio")],
        fy_foot="Transacciones comparables −22%, ticket medio +10%: el tráfico cayó y los costes de las tiendas se quedaron",
        fy_desc="Descripción: cifras publicadas de Starbucks. Los ingresos bajaron de 26,5 a 23,5 mil millones de dólares entre los ejercicios 2019 y "
                "2020, un 11,3 por ciento; el resultado de explotación bajó de 4,08 a 1,56 mil millones, un 61,7 por ciento; el GAO implícito es de "
                "en torno a 5,5.",
        sd_t="Cuenta de resultados de la tienda (miles de € al año)",
        sd_bars=[("500 al día\nventas 913", ["variables 274", "fijos 511", "EBIT 128"]), ("450 al día (−10%)\nventas 821", ["variables 246", "fijos 511", "EBIT 64"])],
        sd_rows=[("Contribución", "182.500 visitas × 3,50 € = **638.750 €**"), ("EBIT", "638.750 € − 511.000 € = **127.750 €**"),
                 ("GAO", "638.750 / 127.750 = **5,0**"), ("Visitas −10%", "el EBIT varía 5 × −10% = **−50%**: 63.875 €"),
                 ("Colchón", "EBIT = 0 tras una caída de 1 / 5 = **20%**")],
        sd_box="= margen de seguridad (5.2.1): GAO = 1 / margen de seguridad",
        sd_desc="Descripción: la cuenta de resultados de la tienda con 500 visitas al día, ventas 913, variables 274, fijos 511 y EBIT 128 miles de "
                "euros, y tras una caída de las visitas del 10 por ciento, EBIT 64: un GAO de 5 reduce el beneficio a la mitad.",
        dv_x="Visitas al día", dv_y="GAO", dv_be="punto muerto 400", dv_pt="%d: GAO %d", dv_t="La tienda: 3,50 € por visita, 511.000 € fijos",
        dv_h=["Visitas al día", "EBIT (€)", "GAO"], dv_rows=[(420, "25.550", "21"), (450, "63.875", "9"), (500, "127.750", "5"), (600, "255.500", "3"),
                                                         (800, "511.000", "2")],
        dv_box="GAO = visitas / (visitas − 400): frágil justo por encima del punto muerto, tranquilo muy por encima. Di siempre con qué volumen se calculó.",
        dv_desc="Descripción: el GAO de la tienda frente a sus visitas al día: 21 con 420, 9 con 450, 5 con 500, 3 con 600 y 2 con 800; se dispara "
                "cerca del punto muerto de 400.",
        ls_own="tienda propia: 3,50 € por visita, 511.000 € fijos", ls_lic="con licencia: 0,70 € por visita, sin fijos", ls_x="Visitas al día",
        ls_y="beneficio (miles de € al año)", ls_cross="mismo beneficio: 127.750 €", ls_be="punto muerto 400",
        ls_rows=[("Tienda propia", "punto muerto **400 al día**; GAO 5 con 500"), ("Tienda con licencia", "0,70 € × 182.500 = **127.750 €**; GAO **1**"),
                 ("Visitas −10%", "propia **−50%**, con licencia **−10%**"), ("Visitas +20%", "propia **+100%**, con licencia **+20%**")],
        ls_box="El 48% de las 40.199 tiendas de Starbucks eran con licencia al cierre del ejercicio 2024: el socio asume los costes fijos de la tienda.",
        ls_desc="Descripción: el beneficio de Starbucks en un local frente a las visitas al día: la tienda propia pierde dinero por debajo de 400 "
                "visitas y gana 3,50 euros por visita por encima; una tienda con licencia gana 0,70 euros por visita sin costes fijos; las dos ganan "
                "127.750 euros con 500 visitas al día.",
        nf_leg=["flujo de caja", "valor hoy", "caja acumulada"], nf_year="año %d", nf_inv="inversión", nf_disc="÷ (1 + r) cada año",
        nf_pay="recuperación", nf_t2="VAN frente a la tasa de descuento", nf_npv="VAN al coste\nde capital", nf_irr="TIR: VAN = 0",
        nf_x="Tasa de descuento", nf_y="VAN", nf_f=[("VAN = Σ FC", ""), ("t", "sub"), (" ÷ (1 + r)", ""), ("t", "sup"), (" − I", ""), ("0", "sub")],
        nf_desc="Descripción: a la izquierda, una inversión seguida de cinco flujos de caja anuales, cada uno junto a su valor hoy, más pequeño, y la "
                "caja acumulada que cruza el cero en el plazo de recuperación; a la derecha, el VAN baja al subir la tasa de descuento, es positivo al "
                "coste de capital y cero en la TIR.",
        nv_leg=["flujo de caja (M€)", "valor hoy al 10%", "acumulado"], nv_year="año %d", nv_today="hoy:", nv_cum="acumulado +8,5",
        nv_pay="recuperación\n2,9 años",
        nv_rows=[("Factores de descuento al 10%", "0,909; 0,826; 0,751; 0,683; 0,621"), ("Valores hoy", "2,73 + 2,89 + 3,01 + 2,73 + 2,48 = **13,84**"),
                 ("VAN", "13,84 − 10 = **+3,84 M€**: crea valor"), ("Recuperación", "−7; −3,5; +0,5: 2 + 3,5 / 4 = **2,9 años**")],
        nv_box="Por tanto: invertir. La línea devuelve sus 10 M€ durante el año 3 y añade 3,84 M€ de valor al 10%.",
        nv_desc="Descripción: flujos de caja de una línea de tueste de 10 millones de euros, 3, 3,5 y después 4 millones al año, su valor hoy al 10 por "
                "ciento, la caja acumulada que cruza el cero a los 2,9 años y el VAN de 3,84 millones.",
        ir_t="VAN de la línea de tueste a cada tasa de descuento (M€)", ir_x="Tasa de descuento", ir_p10="3,84 M€ al 10%", ir_p14="2,47 M€ al 14%",
        ir_irr="TIR 23,3%",
        ir_rows=[("Probar tasas más altas", "VAN al 20% = **+0,78**; al 25% = **−0,36**"), ("Interpolar", "20% + 5% × 0,78 / 1,14 = **23,4%**"),
                 ("TIR exacta", "**23,3%** > 10% de coste de capital: **aceptar**"), ("Una tasa más arriesgada", "al 14% el VAN sigue en **2,47 M€**"),
                 ("Colchón", "la caja puede caer 3,84 / 13,84 = **28%**")],
        ir_desc="Descripción: VAN de la línea de tueste frente a la tasa de descuento: 3,84 millones al 10 por ciento, 2,47 al 14, 0,78 al 20 y menos "
                "0,36 al 25 por ciento; cruza el cero en la TIR del 23,3 por ciento.",
        pb_leg=["A: campaña de descuentos, 3 + 3", "B: servicio más rápido, 1 + 2 + 3 + 3 + 3"], pb_y="caja acumulada (M€)", pb_year="año %d",
        pb_a="A: recuperación 1,7 años", pb_b="B: recuperación 2,7 años",
        pb_rows=[("Plazo de recuperación", "A: 1 + 2 / 3 = **1,7**; B: 2 + 2 / 3 = **2,7 años**"), ("VAN de A al 10%", "2,73 + 2,48 − 5 = **0,2 M€**"),
                 ("VAN de B al 10%", "0,91 + 1,65 + 2,25 + 2,05 + 1,86 − 5 = **3,7 M€**"), ("Decisión", "elegir **B**: unas 18 veces el valor de A")],
        pb_npv="VAN %s M€",
        pb_desc="Descripción: caja acumulada de dos opciones de 5 millones de euros: A, una campaña de descuentos, se recupera en 1,7 años con un VAN "
                "de 0,2 millones; B, equipos para un servicio más rápido, se recupera en 2,7 años con un VAN de 3,7 millones.",
        uf_t="Una cohorte de clientes nuevos a lo largo del tiempo", uf_y="Clientes que siguen activos", uf_x="Meses desde el alta",
        uf_churn="cada mes se va una parte,\nla tasa de abandono", uf_area="área bajo la curva = vida media", uf_area2="= 1 ÷ abandono",
        uf_m=("Margen mensual", "precio − coste variable − recompensas"), uf_l=("Vida media", "1 ÷ abandono mensual"),
        uf_ltv=("Valor del cliente (LTV)", "margen mensual ÷ abandono mensual"), uf_cac="CAC", uf_ltvb="LTV", uf_ratio="LTV ÷ CAC por encima de 3",
        uf_pay="Recuperación del CAC = CAC ÷ margen mensual, en menos de un año",
        uf_box="CAC = gasto de captación ÷ clientes nuevos, con los descuentos de bienvenida y los productos gratis",
        uf_desc="Descripción: a la izquierda, una cohorte de clientes nuevos que se reduce cada mes según la tasa de abandono, con el área bajo la curva "
                "igual a la vida media, 1 dividido por el abandono; a la derecha, margen mensual por vida da el valor del cliente, que se compara con el "
                "coste de captarlo.",
        rw_t="Cohorte de 1.000 socios: un 5% deja de estar activo al mes", rw_y="Socios que siguen activos", rw_x="Meses desde el alta",
        rw_p12="quedan 540 al cabo de un año", rw_p24="292 al cabo\nde dos años", rw_area="área bajo la curva = vida media", rw_area2="= 1 / 5% = 20 meses",
        rw_m=("Margen mensual", "3 × 3,00 € = **9 €**"), rw_l=("Vida media", "1 / 5% = **20 meses**"),
        rw_ltv=("Valor del cliente (LTV)", "9 € × 20 = **180 €**"), rw_ratio="LTV / CAC = 180 / 60 = **3,0**",
        rw_pay="CAC recuperado en 60 / 9 = **6,7 meses**",
        rw_box="3,00 € por visita = 5,00 € de ticket − 1,50 € de coste variable − 0,50 € de bebidas gratis y estrellas",
        rw_desc="Descripción: una cohorte de 1.000 socios nuevos de Starbucks Rewards, ilustrativa, que pierde un 5 por ciento al mes: quedan 540 al cabo de "
                "un año y 292 al cabo de dos; un margen de 9 euros al mes durante 20 meses da un LTV de 180 euros frente a un CAC de 60.",
        ul_top="Base: 3 visitas × 3,00 € = 9 € de margen al mes; un 5% deja de estar activo cada mes; CAC 60 €", ul_head="LTV / CAC", ul_bar="listón: 3",
        ul_rows=[("Base", "LTV = 9 / 0,05 = 180 €; 180 / 60"), ("Bajar el abandono del 5% al 4%", "LTV = 9 / 0,04 = 225 €; 225 / 60"),
                 ("Subir el precio un 10% (5,50 €)", "margen 3 × 3,50 € = 10,50 €; LTV 210 €; 210 / 60"), ("Bajar el CAC a 50 €", "el LTV se queda en 180 €; 180 / 50"),
                 ("Crecimiento comprado con descuentos", "CAC 100 €, abandono 7%: LTV 129 €; 129 / 100")],
        ul_foot="Un punto menos de abandono supera a una subida de precio del 10% y a un CAC un 17% más barato",
        ul_desc="Descripción: LTV / CAC de un socio de Rewards con cuatro cambios: base 3,0; abandono al 4 por ciento 3,75; precio un 10 por ciento más "
                "alto 3,5; CAC de 50 euros 3,6; y crecimiento comprado con descuentos 1,3.",
        kf_t1="La escalera de márgenes (cuenta de resultados)",
        kf_lab=["Ingresos", "Coste\nventas", "Margen\nbruto", "Gastos\nexplot.", "EBITDA", "Amort.", "EBIT", "Interés\n+ imp.", "Benef.\nneto"],
        kf_note="cada subtotal azul ÷ ingresos = un margen", kf_t2="DuPont: qué mueve la rentabilidad", kf_roe=("ROE", "beneficio neto ÷ fondos propios"),
        kf_f=[("Margen neto", "beneficio neto ÷ ingresos"), ("Rotación de activos", "ingresos ÷ activos"), ("Apalanca-\nmiento", "activos ÷ fondos propios")],
        kf_roa="ROA = margen neto × rotación de activos", kf_t3="OEE = disponibilidad × rendimiento × calidad",
        kf_oee=["tiempo planificado", "× disponibilidad", "× rendimiento", "× calidad = OEE"],
        kf_desc="Descripción: a la izquierda, la cuenta de resultados en cascada de los ingresos al beneficio neto, donde cada subtotal sobre los ingresos "
                "es un margen; arriba a la derecha, DuPont: el ROE es margen neto por rotación de activos por apalancamiento; abajo a la derecha, el OEE "
                "como el tiempo planificado que se reduce con la disponibilidad, el rendimiento y la calidad.",
        sp_t="Cuenta de resultados de Starbucks, ejercicio 2024 (miles de M$, publicada)",
        sp_lab=["Ingresos", "Producto y\ndistribución", "Tras el\ncoste de\nproducto", "Gastos de\ntienda", "Generales\ny otros,\nnetos", "EBITDA",
                "Amortiz.", "Resultado\nde explot.", "Intereses\ne impuestos", "Beneficio\nneto"],
        sp_margin="margen", sp_box="EBITDA de 6,9 mil M$ frente a 2,8 mil M$ de inversión (capex): el EBITDA deja fuera la caja que absorben las tiendas y las plantas de tueste.",
        sp_desc="Descripción: la cuenta de resultados de Starbucks del ejercicio 2024 en miles de millones de dólares: ingresos 36,2; coste de producto y "
                "distribución 11,2; gastos de tienda 15,3; otros costes 2,8; EBITDA 6,9 (19 por ciento); amortizaciones 1,5; resultado de explotación 5,4 "
                "(15,0 por ciento); intereses e impuestos 1,6; beneficio neto 3,8 (10,4 por ciento).",
        du_t="DuPont, Starbucks ejercicio 2024 (miles de M$, publicado)", du_roe=("ROE", "3,76 / −7,45 = −50%: no significa nada"),
        du_f=[("Margen neto", "10,4%", "3,76 / 36,18"), ("Rotación de activos", "1,15×", "36,18 / 31,34"), ("Apalanca-\nmiento", "−4,2×", "31,34 / −7,45")],
        du_roa="ROA = 10,4% × 1,15 = **12,0%**\n3,76 / 31,34",
        du_b1="Los fondos propios son −7,45 mil M$: las recompras y los dividendos, pagados en parte con deuda, superaron el beneficio que la empresa retuvo.",
        du_b2="Con fondos propios negativos el ROE cambia de signo y no dice nada del negocio: hay que leer el ROA, margen × rotación.",
        du_desc="Descripción: DuPont con las cifras de Starbucks del ejercicio 2024: un margen neto del 10,4 por ciento por una rotación de activos de 1,15 "
                "da un ROA del 12,0 por ciento; los fondos propios son negativos, menos 7,45 mil millones de dólares, así que el apalancamiento es menos "
                "4,2 y el ROE, menos 50 por ciento, no significa nada.",
        oe_t="Una línea de tueste: adónde va el tiempo planificado (ilustrativo)",
        oe_rows=[("Tiempo planificado", "100%", ""), ("En marcha", "× 90% disponibilidad", "averías, cambios de formato"),
                 ("A velocidad nominal", "× 85% rendimiento", "tuestes lentos, microparadas"), ("Café bueno", "73,4% = OEE", "lotes fuera de perfil")],
        oe_pts="−%s ptos",
        oe_l1="OEE = 0,90 × 0,85 × 0,96 = 73,4%: una línea de 10.000 toneladas nominales al año tuesta 7.344 toneladas de café bueno.",
        oe_l2="Con un OEE del 80% tostaría 8.000 toneladas (+656, +9%) sin la línea de 10 M€.",
        oe_desc="Descripción: OEE de una línea de tueste: un 90 por ciento de disponibilidad, un 85 por ciento de rendimiento y un 96 por ciento de calidad "
                "dejan un 73,4 por ciento del tiempo planificado como café bueno.",
    ),
}


# ------------------------------------------------------------------ helpers
def _formula(s, x, y, parts, size=11, color="fg", bold=True, anchor="start"):
    """A formula with sub- and superscripts in one text element: parts = [(text, "" | "sub" | "sup")]; the browser sets the widths."""
    from svg import esc, col
    out, cur = [], 0
    for t, k in parts:
        dy = {"": 0, "sub": 3, "sup": -6}[k]
        fs = ' font-size="%.1f"' % (size * 0.72) if k else ""
        out.append('<tspan dy="%d"%s>%s</tspan>' % (dy - cur, fs, esc(t)))
        cur = dy
    s.raw('<text x="%.1f" y="%.1f" text-anchor="%s" font-size="%s" fill="%s"%s xml:space="preserve">%s</text>' % (
        x, y, anchor, size, col(color), ' font-weight="600"' if bold else "", "".join(out)))


def _tree(s, nodes, leaves, right, hl, hr, foot, hot=None):
    """The profit tree layout shared by the framework and the case: nodes = profit, revenue, costs; five leaves; a text per leaf on the right."""
    hot = hot or {}
    s.text(387, 16, hl, size=11, color="muted", bold=True)
    s.text(559, 16, hr, size=11, color="muted", bold=True)
    (pt, ptx), (rt, rtx), (ct, ctx) = nodes
    s.box(10, 147, 116, 60, ptx, title=pt, tone="orange", size=10.5, title_size=12)
    s.box(148, 71, 140, 66, rtx, title=rt, tone="blue", size=10, title_size=11.5)
    s.box(148, 221, 140, 58, ctx, title=ct, tone="grey", size=10, title_size=11.5)
    for i, (mid, (t, b), r) in enumerate(zip((54, 104, 154, 224, 276), leaves, right)):
        tone = hot.get(i, "white")
        s.box(312, mid - 22, 150, 44, b, title=t, tone=tone, size=10, title_size=10.5)
        col = {"red": C["red"], "green": C["green"]}.get(tone, C["muted"])
        s.arrow(463, mid, 485, mid, color=col if tone != "white" else "muted", sw=1.3)
        s.box(486, mid - 22, 146, 44, r, tone="none", size=10, align="start", pad=2, color=col)
    s.line(126, 177, 137, 177, color="muted")
    s.line(137, 104, 137, 250, color="muted")
    s.line(137, 104, 148, 104, color="muted")
    s.line(137, 250, 148, 250, color="muted")
    s.line(288, 104, 300, 104, color="muted")
    s.line(300, 54, 300, 154, color="muted")
    for m in (54, 104, 154):
        s.line(300, m, 312, m, color="muted")
    s.line(288, 250, 300, 250, color="muted")
    s.line(300, 224, 300, 276, color="muted")
    for m in (224, 276):
        s.line(300, m, 312, m, color="muted")
    s.text(320, 322, foot, size=10.5, color="orange", bold=True)
    if text_width(foot, 10.5, True) > 630:
        raise ValueError("footer too wide: " + foot)


def _bridge(s, L, x, base, k, items, step=48, bw=34, size=10, dec=1):
    """Waterfall: items = (label, value, 'tot' | 'delta'). Totals in blue, rises green, falls red."""
    level = 0
    for i, (lab, v, kind) in enumerate(items):
        bx = x + i * step
        if kind == "tot":
            a, b, c, txt = 0, v, "blue", nf(L, v, dec)
        else:
            a, b, c, txt = level, level + v, ("green" if v > 0 else "red"), nf(L, v, dec, True)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        s.rect(bx, top, bw, max(bot - top, 1), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, top - 5, txt, size=size, bold=True, color="fg" if kind == "tot" else c)
        s.text(bx + bw / 2, base + 14, lab, size=size - 0.5, color="muted")
        if i < len(items) - 1:
            s.line(bx + bw, base - level * k, bx + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(x - 6, base, x + (len(items) - 1) * step + bw + 6, base, color="muted")


# ------------------------------------------------------------------ 5.1 profit tree
def fig_tree_frame(L):
    """The framework: the profit tree and the levers of each leaf, no figures."""
    w = W[L]
    s = Svg(640, 334, w["pt_desc"])
    _tree(s, w["pt_nodes"], w["pt_leaves"], w["pt_right"], w["pt_hl"], w["pt_hr"], w["pt_foot"])
    return s.render()


def ex_tree(L):
    """Case: Starbucks' tree with illustrative figures; visits fell, the ticket rose."""
    w = W[L]
    s = Svg(640, 334, w["ct_desc"])
    _tree(s, w["ct_nodes"], w["ct_leaves"], w["ct_right"], w["ct_hl"], w["ct_hr"], w["ct_foot"], hot={1: "red", 2: "green"})
    return s.render()


def ex_bridge(L):
    """Case: profit line by line for both years, and a bridge that prices each leaf."""
    w = W[L]
    s = Svg(640, 268, w["br_desc"])
    cols = [(276, w["br_cols"][0]), (342, w["br_cols"][1]), (410, w["br_cols"][2])]
    s.text(20, 26, w["br_unit"], size=10.5, color="muted", bold=True, anchor="start")
    for x, t in cols:
        s.text(x, 26, t, size=10.5, color="muted", bold=True, anchor="end")
    vals = [(60.0, 54.0), (288.0, 270.0), (-90.0, -81.0), (-170.0, -170.0), (28.0, 19.0)]
    for i, ((lab, f), (a, b)) in enumerate(zip(w["br_rows"], vals)):
        y0 = 34 + i * 34
        last = i == len(vals) - 1
        if last:
            s.rect(14, y0 + 1, 404, 32, fill="orange_s", stroke="orange", rx=4)
        elif i:
            s.line(14, y0, 418, y0, color="light", sw=1)
        s.text(20, y0 + 15, lab, size=10.5, bold=True, anchor="start", color="orange" if last else "fg")
        s.text(20, y0 + 28, f, size=9.5, color="muted", anchor="start")
        d = round(b - a, 1)
        for (x, _), v in zip(cols, (a, b, d)):
            chg = x == 410
            s.text(x, y0 + 21, nf(L, v, 1, chg) if v else "0", size=10.5, anchor="end", bold=last or chg,
                   color=("red" if v < 0 else "green") if chg and v else "fg")
    s.text(20, 222, w["br_l1"], size=10.5, bold=True, color="red", anchor="start")
    s.text(20, 242, w["br_l2"], size=10.5, bold=True, color="green", anchor="start")
    s.text(540, 26, w["br_t"], size=10.5, color="muted", bold=True)
    it = w["br_items"]
    _bridge(s, L, 452, 220, 150 / 28.0, [(it[0], 28.0, "tot"), (it[1], -19.8, "delta"), (it[2], 10.8, "delta"), (it[3], 19.0, "tot")])
    return s.render()


def ex_levers(L):
    """Case: each lever priced in euros of profit, against the drop."""
    w = W[L]
    s = Svg(640, 262, w["lv_desc"])
    s.text(20, 20, w["lv_t"], size=11, bold=True, anchor="start")
    X, K = 360, 27
    vals = [(7.0, "green"), (5.4, "orange"), (4.725, "blue"), (3.4, "blue"), (2.7, "blue")]
    for i, ((lab, f), (v, c)) in enumerate(zip(w["lv_rows"], vals)):
        y = 40 + i * 38
        if i:
            s.line(14, y - 4, 626, y - 4, color="light", sw=1)
        s.text(20, y + 12, lab, size=10.5, bold=True, anchor="start", color=c if c != "blue" else "fg")
        s.text(20, y + 27, f, size=10, anchor="start", color="muted")
        s.rect(X, y + 6, v * K, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(X + v * K + 5, y + 20, nf(L, v, 1), size=10.5, bold=True, anchor="start")
    dx = X + 9.0 * K
    s.line(dx, 32, dx, 228, color="red", sw=1.2, dash="4 3")
    s.text(dx - 4, 34, w["lv_drop"], size=10, bold=True, color="red", anchor="end")
    s.text(320, 250, w["lv_foot"], size=10.5, bold=True, color="green")
    return s.render()


# ------------------------------------------------------------------ 5.2 break-even
def fig_be_frame(L):
    """The framework: the break-even chart and its four formulas, no figures."""
    w = W[L]
    s = Svg(640, 330, w["bf_desc"])
    X0, X1, Y0, Y1 = 60, 400, 268, 36
    qx = lambda q: X0 + q * (X1 - X0) / 100
    vy = lambda v: Y0 - v * (Y0 - Y1) / 100
    rev = lambda q: 0.95 * q
    tc = lambda q: 40 + 0.25 * q
    be = 40 / 0.70
    ex = 80
    s.polygon([(qx(0), vy(0)), (qx(0), vy(40)), (qx(be), vy(rev(be)))], fill="red_s", stroke="none", sw=0)
    s.polygon([(qx(be), vy(rev(be))), (qx(100), vy(rev(100))), (qx(100), vy(tc(100)))], fill="green_s", stroke="none", sw=0)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.text(X0 - 6, Y0 + 4, "0", size=10, color="muted", anchor="end")
    s.text(X1, Y0 + 52, w["bf_x"], size=10.5, bold=True, anchor="end")
    s.vtext(24, (Y0 + Y1) / 2, w["bf_y"], size=10.5)
    s.line(qx(0), vy(40), qx(100), vy(40), color="blue", sw=1.4, dash="6 4")
    s.line(qx(0), vy(tc(0)), qx(100), vy(tc(100)), color="red", sw=2)
    s.line(qx(0), vy(0), qx(100), vy(rev(100)), color="green", sw=2)
    s.text(X1 - 4, vy(rev(100)) - 8, w["bf_rev"], size=10.5, color="green", bold=True, anchor="end")
    s.text(X1 - 4, vy(tc(100)) + 26, w["bf_tc"], size=10.5, color="red", bold=True, anchor="end")
    s.text(X1 - 4, vy(40) + 16, w["bf_fc"], size=10.5, color="blue", bold=True, anchor="end")
    s.text(qx(18), vy(31) + 4, w["bf_loss"], size=10.5, color="red", bold=True)
    bx, by_ = qx(be), vy(rev(be))
    s.circle(bx, by_, 5, tone="solid_dark")
    s.text(bx - 10, by_ - 26, w["bf_be"], size=10.5, bold=True, anchor="end")
    s.text(bx - 10, by_ - 12, w["bf_be2"], size=10.5, anchor="end")
    exx = qx(ex)
    s.line(exx, Y0, exx, vy(rev(ex)), color="fg", sw=1, dash="3 3")
    s.arrow(exx, vy(tc(ex)) - 1, exx, vy(rev(ex)) + 1, color="green", head="both", sw=1.6)
    s.text(exx + 6, (vy(tc(ex)) + vy(rev(ex))) / 2 + 4, w["bf_profit"], size=10.5, color="green", bold=True, anchor="start")
    s.text(exx, Y0 + 14, w["bf_exp"], size=10, color="muted")
    s.text(bx, Y0 + 14, "Q*", size=10, color="muted", bold=True)
    s.arrow(bx, Y0 + 20, exx, Y0 + 20, color="fg", head="both", sw=1.2)
    s.text((bx + exx) / 2, Y0 + 34, w["bf_mos"], size=10, bold=True)
    RX, RW = 430, 200
    y = 30
    for (t, b), h in zip(w["bf_boxes"], (50, 50, 66, 66)):
        s.box(RX, y, RW, h, b, title=t, tone="blue", size=10.5, title_size=11)
        y += h + 10
    return s.render()


def ex_be_chart(L):
    """Case: the new store's break-even chart and calculation."""
    w = W[L]
    s = Svg(640, 330, w["bc_desc"])
    X0, X1, Y0, Y1 = 70, 410, 270, 36
    qx = lambda q: X0 + q * (X1 - X0) / 800
    vy = lambda v: Y0 - v * (Y0 - Y1) / 1500
    rev = lambda q: q * 365 * 5.0 / 1000
    tc = lambda q: 511 + q * 365 * 1.5 / 1000
    s.polygon([(qx(0), vy(0)), (qx(0), vy(511)), (qx(400), vy(rev(400)))], fill="red_s", stroke="none", sw=0)
    s.polygon([(qx(400), vy(rev(400))), (qx(800), vy(rev(800))), (qx(800), vy(tc(800)))], fill="green_s", stroke="none", sw=0)
    for v in (500, 1000, 1500):
        s.line(X0, vy(v), X1, vy(v), color="light", sw=1)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for q in (0, 200, 400, 600, 800):
        s.text(qx(q), Y0 + 14, "%d" % q, size=10, color="muted")
    for v in (0, 500, 1000, 1500):
        s.text(X0 - 6, vy(v) + 4, nf(L, v), size=10, color="muted", anchor="end")
    s.text(X1, Y0 + 50, w["bc_x"], size=10.5, bold=True, anchor="end")
    s.vtext(22, (Y0 + Y1) / 2, w["bc_y"], size=10.5)
    s.line(qx(0), vy(511), qx(800), vy(511), color="blue", sw=1.4, dash="6 4")
    s.line(qx(0), vy(tc(0)), qx(800), vy(tc(800)), color="red", sw=2)
    s.line(qx(0), vy(0), qx(800), vy(rev(800)), color="green", sw=2)
    s.text(qx(560) - 6, vy(rev(560)) - 10, w["bc_rev"], size=10.5, color="green", bold=True, anchor="end")
    s.text(X1 - 4, vy(tc(800)) - 8, w["bc_tc"], size=10.5, color="red", bold=True, anchor="end")
    s.text(X1 - 4, vy(511) + 16, w["bc_fc"], size=10.5, color="blue", bold=True, anchor="end")
    s.text(qx(130), vy(400) + 4, w["bc_loss"], size=10.5, color="red", bold=True)
    bx, by_ = qx(400), vy(rev(400))
    s.circle(bx, by_, 5, tone="solid_dark")
    s.text(bx - 10, by_ - 26, w["bc_be"][0], size=10.5, bold=True, anchor="end")
    s.text(bx - 10, by_ - 13, w["bc_be"][1], size=10.5, anchor="end")
    ex = qx(500)
    s.line(ex, Y0, ex, vy(rev(500)), color="fg", sw=1, dash="3 3")
    s.arrow(ex, vy(tc(500)) - 1, ex, vy(rev(500)) + 1, color="green", head="both", sw=1.6)
    s.text(ex + 6, vy(tc(500)) + 15, w["bc_prof"], size=10.5, color="green", bold=True, anchor="start")
    s.arrow(bx, Y0 + 22, ex, Y0 + 22, color="fg", head="both", sw=1.2)
    s.text(ex + 6, Y0 + 26, w["bc_mos"], size=10, bold=True, anchor="start")
    RX, RW = 432, 198
    y = 28
    for (t, b), h, tone in zip(w["bc_boxes"], (50, 64, 50, 82), ("blue", "blue", "blue", "green")):
        s.box(RX, y, RW, h, b, title=t, tone=tone, size=10.5, title_size=11)
        y += h + 9
    return s.render()


def ex_discount(L):
    """Case: a 10% discount at the store lowers the contribution and lifts every volume target by 17%."""
    w = W[L]
    s = Svg(640, 292, w["dc_desc"])
    s.text(20, 20, w["dc_t"], size=11, bold=True, anchor="start")
    K, X = 52, 92
    for i, (lab, p) in enumerate(zip(w["dc_bars"], (5.00, 4.50))):
        y = 30 + i * 34
        s.text(20, y + 13, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(X, y, 1.5 * K, 26, fill="red_s", stroke="red", rx=3)
        s.text(X + 1.5 * K / 2, y + 17, w["dc_var"], size=10, bold=True, color="red")
        cw = (p - 1.5) * K
        s.rect(X + 1.5 * K, y, cw, 26, fill="green", stroke="green", rx=3, opacity=0.85)
        s.text(X + 1.5 * K + cw / 2, y + 17, w["dc_con"] % (nf(L, p - 1.5, 2) + " €" if L == "es" else "€" + nf(L, p - 1.5, 2)),
               size=10, bold=True, color="white")
    s.text(20, 120, w["dc_t2"], size=11, bold=True, anchor="start")
    k = 0.36
    for g, (lab, a, b) in enumerate(zip(w["dc_groups"], (400, 500), (467, 583))):
        y = 130 + g * 46
        s.text(20, y + 17, lab, size=10.5, bold=True, anchor="start", valign="middle")
        for j, v in enumerate((a, b)):
            yy = y + j * 18
            s.rect(X + 36, yy, v * k, 15, fill=C["light"] if j == 0 else C["orange"], stroke=C["line"] if j == 0 else C["orange"], rx=2,
                   opacity=None if j == 0 else 0.85)
            s.text(X + 36 + v * k + 5, yy + 12, "%d" % v, size=10, bold=True, anchor="start", color="fg" if j == 0 else "orange")
    s.legend(X + 36, 236, [("grey", w["dc_leg"][0]), ("solid_orange", w["dc_leg"][1])], size=10)
    rows(s, 372, 28, 258, w["dc_rows"], rh=40, tone="orange")
    s.text(320, 280, w["dc_foot"], size=10.5, bold=True, color="orange")
    return s.render()


# ------------------------------------------------------------------ 5.3 operating leverage
def fig_dol_frame(L):
    """The framework: two cost structures with the same sales and EBIT, and how hard their EBIT swings. No figures."""
    w = W[L]
    s = Svg(640, 322, w["df_desc"])
    s.text(145, 18, w["df_t1"], size=11.5, bold=True)
    base = 244
    for x, (name, dl), vc, fc, tone in [(50, w["df_a"], 30, 60, "blue"), (170, w["df_b"], 70, 20, "orange")]:
        y = base
        for v, lab, f, st in [(vc, w["df_seg"][0], "orange_s", "orange"), (fc, w["df_seg"][1], "blue_s", "blue"), (10, w["df_seg"][2], "green", "green")]:
            h = v * 2
            s.rect(x, y - h, 70, h, fill=f, stroke=st, rx=0, sw=1.2)
            s.text(x + 35, y - h / 2 + 4, lab, size=10, bold=True, color="white" if f == "green" else "fg")
            y -= h
        s.text(x + 35, base + 16, name, size=10.5, color="muted")
        s.text(x + 35, base + 32, dl, size=10.5, bold=True, color=tone)
    X0, X1, Y0, Y1 = 320, 620, 262, 60
    sx = lambda p: X0 + (p + 20) / 40 * (X1 - X0)
    ey = lambda e: Y0 - (e + 6) / 32 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 18, w["df_t2"], size=11.5, bold=True)
    for x, c, t in [(X0 + 8, "blue", w["df_la"]), (X0 + 165, "orange", w["df_lb"])]:
        s.line(x, 38, x + 22, 38, color=c, sw=2.4)
        s.text(x + 28, 42, t, size=10.5, color=c, bold=True, anchor="start")
    s.line(X0, ey(0), X1, ey(0), color="muted", sw=1, dash="4 3")
    s.text(X0 - 6, ey(0) + 4, "0", size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.line(sx(0), Y1, sx(0), Y0, color="light", sw=1)
    s.text(sx(0), Y0 + 14, "0", size=10, color="muted")
    s.text(X0 + 4, Y0 + 14, w["df_fall"], size=10, color="muted", anchor="start")
    s.text(X1 - 4, Y0 + 14, w["df_rise"], size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, Y0 + 32, w["df_x"], size=10.5, bold=True)
    s.vtext(296, (Y0 + Y1) / 2, w["df_y"], size=10.5)
    ea = lambda p: 10 + 0.7 * p
    eb = lambda p: 10 + 0.3 * p
    s.line(sx(-20), ey(ea(-20)), sx(20), ey(ea(20)), color="blue", sw=2.2)
    s.line(sx(-20), ey(eb(-20)), sx(20), ey(eb(20)), color="orange", sw=2.2)
    s.circle(sx(0), ey(10), 4.5, tone="solid_dark")
    s.text(sx(0) + 8, ey(10) + 18, w["df_now"], size=10, bold=True, anchor="start")
    zx = sx(-100 / 7)
    s.circle(zx, ey(0), 4.5, tone="solid_red")
    s.text(zx + 8, ey(0) + 18, w["df_zero"], size=10, color="red", bold=True, anchor="start")
    return s.render()


def ex_fy2020(L):
    """Case, reported figures: fiscal 2019 → 2020, revenue −11.3%, operating income −61.7%."""
    w = W[L]
    s = Svg(640, 292, w["fy_desc"])
    s.text(172, 20, w["fy_t"], size=11, bold=True)
    base, k = 236, 1.8
    for gx, g, (a, b), (va, vb), c in [(100, w["fy_g"][0], (100, 88.7), w["fy_v"][0], "blue"), (250, w["fy_g"][1], (100, 38.3), w["fy_v"][1], "red")]:
        for j, (v, lab) in enumerate(((a, va), (b, vb))):
            x = gx - 52 + j * 60
            f = C["light"] if j == 0 else C[c]
            s.rect(x, base - v * k, 42, v * k, fill=f, stroke=C["line"] if j == 0 else C[c], rx=2, opacity=None if j == 0 else 0.85)
            s.text(x + 21, base - v * k - 6, lab, size=10, bold=True, color="fg" if j == 0 else c)
            s.text(x + 21, base - v * k / 2 + 4, nf(L, v, 1 if j else 0), size=10, bold=True, color="muted" if j == 0 else "white")
        s.text(gx, base + 16, g, size=10.5, bold=True)
    s.line(30, base, 320, base, color="muted")
    s.text(175, 266, w["fy_leg"], size=10, color="muted")
    rows(s, 352, 28, 278, w["fy_rows"], rh=44, tone="red")
    s.text(320, 286, w["fy_foot"], size=10, color="muted", bold=True)
    return s.render()


def ex_store_dol(L):
    """Case: the new store's P&L at 500 and 450 visits a day; DOL 5."""
    w = W[L]
    s = Svg(640, 284, w["sd_desc"])
    s.text(160, 20, w["sd_t"], size=11, bold=True)
    base, k = 232, 0.2
    data = [(46, (273.75, 511, 127.75)), (196, (246.375, 511, 63.875))]
    for (x, vals), (lab, segs) in zip(data, w["sd_bars"]):
        y = base
        for v, t, (f, st) in zip(vals, segs, (("orange_s", "orange"), ("blue_s", "blue"), ("green", "green"))):
            h = v * k
            s.rect(x, y - h, 62, h, fill=f, stroke=st, rx=0, opacity=0.85 if f == "green" else None)
            s.text(x + 70, y - h / 2 + 4, t, size=10, bold=True, anchor="start", color="green" if f == "green" else "fg")
            y -= h
        s.text(x + 31, base + 14, lab, size=10, color="muted")
    rows(s, 350, 26, 280, w["sd_rows"], rh=40, tone="blue")
    s.box(350, 230, 280, 44, w["sd_box"], tone="green", size=10.5, pad=14)
    return s.render()


def ex_dol_curve(L):
    """Case: the store's DOL against its traffic, DOL = visits / (visits − 400)."""
    w = W[L]
    s = Svg(640, 284, w["dv_desc"])
    X0, X1, Y0, Y1 = 60, 340, 240, 40
    sx = lambda q: X0 + (q - 350) / 450 * (X1 - X0)
    dy = lambda d: Y0 - d / 24 * (Y0 - Y1)
    dol = lambda q: q / (q - 400)
    for d in (0, 6, 12, 18, 24):
        s.line(X0, dy(d), X1, dy(d), color="light" if d else "muted", sw=1)
        s.text(X0 - 6, dy(d) + 4, "%d" % d, size=10, color="muted", anchor="end")
    s.line(X0, Y1, X0, Y0, color="muted")
    for q in (400, 500, 600, 700, 800):
        s.text(sx(q), Y0 + 14, "%d" % q, size=10, color="muted")
    s.text((X0 + X1) / 2, 276, w["dv_x"], size=10.5, bold=True)
    s.vtext(24, (Y0 + Y1) / 2, w["dv_y"], size=10.5)
    s.line(sx(400), Y1, sx(400), Y0, color="red", sw=1.2, dash="4 3")
    s.text(sx(400) + 5, Y0 - 6, w["dv_be"], size=10, color="red", bold=True, anchor="start")
    pts = [(sx(q / 10), dy(dol(q / 10))) for q in range(4175, 8001, 25)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    for q, dx, ddy, anc in [(420, 8, 4, "start"), (450, 8, 2, "start"), (500, 8, -8, "start"), (600, 4, 16, "start"), (800, -4, -12, "end")]:
        x, y = sx(q), dy(dol(q))
        s.circle(x, y, 4, tone="solid_blue")
        s.text(x + dx, y + ddy, w["dv_pt"] % (q, round(dol(q))), size=10, bold=True, anchor=anc, color="blue")
    s.text(362, 22, w["dv_t"], size=10.5, bold=True, anchor="start")
    hx = [(440, w["dv_h"][0]), (530, w["dv_h"][1]), (604, w["dv_h"][2])]
    for x, t in hx:
        s.text(x, 46, t, size=10, color="muted", bold=True, anchor="end")
    for i, (q, e, d) in enumerate(w["dv_rows"]):
        y = 68 + i * 22
        if q == 500:
            s.rect(362, y - 15, 252, 21, fill="blue_s", stroke="blue", rx=4)
        for (x, _), v in zip(hx, ("%d" % q, e, d)):
            s.text(x, y, v, size=10.5, anchor="end", bold=x == 604)
    s.box(362, 186, 252, 62, w["dv_box"], tone="grey", size=10)
    return s.render()


def ex_licensed(L):
    """Case: own store against licensed store, profit against visits a day; same profit at 500, DOL 5 against 1."""
    w = W[L]
    s = Svg(640, 300, w["ls_desc"])
    X0, X1, Y0, Y1 = 60, 330, 250, 64
    qx = lambda q: X0 + q / 800 * (X1 - X0)
    py = lambda v: Y0 - (v + 550) / 1100 * (Y0 - Y1)
    s.line(X0, 20, X0 + 22, 20, color="blue", sw=2.4)
    s.text(X0 + 28, 24, w["ls_own"], size=10, color="blue", bold=True, anchor="start")
    s.line(X0, 38, X0 + 22, 38, color="orange", sw=2.4)
    s.text(X0 + 28, 42, w["ls_lic"], size=10, color="orange", bold=True, anchor="start")
    for v in (-500, 0, 500):
        s.line(X0, py(v), X1, py(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(X0 - 6, py(v) + 4, nf(L, v, 0, True) if v else "0", size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for q in (0, 200, 400, 600, 800):
        s.text(qx(q), Y0 + 14, "%d" % q, size=10, color="muted")
    s.text((X0 + X1) / 2, Y0 + 32, w["ls_x"], size=10.5, bold=True)
    s.vtext(18, (Y0 + Y1) / 2, w["ls_y"], size=10.5)
    s.line(qx(0), py(-511), qx(800), py(511), color="blue", sw=2.2)
    s.line(qx(0), py(0), qx(800), py(204.4), color="orange", sw=2.2)
    s.circle(qx(400), py(0), 4.5, tone="solid_dark")
    s.text(qx(400) + 6, py(0) + 16, w["ls_be"], size=10, bold=True, anchor="start")
    s.circle(qx(500), py(127.75), 4.5, tone="solid_green")
    s.text(qx(500) - 8, py(127.75) - 10, w["ls_cross"], size=10, bold=True, color="green", anchor="end")
    rows(s, 356, 26, 274, w["ls_rows"], rh=42, tone="blue")
    s.box(356, 200, 274, 56, w["ls_box"], tone="grey", size=10)
    return s.render()


# ------------------------------------------------------------------ 5.4 payback, NPV, IRR
def fig_npv_frame(L):
    """The framework: cash flows, their value today, cumulative cash and payback; NPV against the rate and the IRR. No figures."""
    w = W[L]
    s = Svg(640, 320, w["nf_desc"])
    Z, K = 150, 10
    cy = lambda v: Z - v * K
    xs = [70 + i * 50 for i in range(6)]
    s.line(48, Z, 352, Z, color="muted")
    for i, c in enumerate(CF):
        pv = c / 1.1 ** i
        x = xs[i]
        if i == 0:
            s.rect(x - 12, Z, 24, -c * K, fill="red", stroke="red", rx=2, opacity=0.85)
            s.text(x, Z - c * K + 14, w["nf_inv"], size=10, bold=True, color="red")
        else:
            s.rect(x - 19, cy(c), 18, c * K, fill="blue", stroke="blue", rx=2, opacity=0.85)
            s.rect(x + 1, cy(pv), 18, pv * K, fill="blue_s", stroke="blue", rx=2, dash="3 2")
        s.text(x, Z + 128, w["nf_year"] % i, size=10, color="muted")
    cum, pts = 0, []
    for i, c in enumerate(CF):
        cum += c
        pts.append((xs[i] + 25, cy(cum)))
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="white", sw=6)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="orange", sw=2)
    for x, y in pts:
        s.circle(x, y, 3.2, tone="solid_orange")
    pbx = xs[2] + 25 + 0.875 * 50
    s.circle(pbx, Z, 4.5, tone="solid_dark")
    s.arrow(pbx + 36, Z + 40, pbx + 5, Z + 5, color="fg", sw=1.2)
    s.text(pbx + 38, Z + 54, w["nf_pay"], size=10.5, bold=True, anchor="start")
    s.text(xs[1] + 50, cy(5.2), w["nf_disc"], size=10, bold=True, color="blue")
    s.legend(56, 22, [("solid_blue", w["nf_leg"][0]), ("blue", w["nf_leg"][1]), ("orange", w["nf_leg"][2])], size=10)
    _formula(s, 200, 304, w["nf_f"], size=12, anchor="middle")
    X0, X1, Y0, Y1 = 412, 622, 270, 50
    rx = lambda r: X0 + r / 0.30 * (X1 - X0)
    ny = lambda v: Y0 - (v + 3) / 12 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 22, w["nf_t2"], size=11.5, bold=True)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.line(X0, ny(0), X1, ny(0), color="muted", dash="4 3")
    s.text(X0 - 6, ny(0) + 4, "0", size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, Y0 + 18, w["nf_x"], size=10.5, bold=True)
    s.vtext(396, (Y0 + Y1) / 2, w["nf_y"], size=10.5)
    p = [(rx(k / 100), ny(npv(k / 100))) for k in range(0, 31)]
    s.path("M" + " L".join("%.1f,%.1f" % q for q in p), color="blue", sw=2.2)
    p10 = (rx(0.10), ny(npv(0.10)))
    s.circle(p10[0], p10[1], 4.5, tone="solid_green")
    s.line(p10[0], p10[1] + 5, p10[0], ny(0), color="green", sw=1, dash="3 3")
    s.text(p10[0] + 8, p10[1] - 14, w["nf_npv"], size=10.5, color="green", bold=True, anchor="start")
    irr = 0.2332
    s.circle(rx(irr), ny(0), 4.5, tone="solid_red")
    s.text(rx(irr) - 4, ny(0) + 22, w["nf_irr"], size=10.5, color="red", bold=True, anchor="end")
    return s.render()


def ex_npv_flows(L):
    """Case: the €10m roasting line, cash flows, value today, cumulative cash, NPV and payback."""
    w = W[L]
    s = Svg(640, 300, w["nv_desc"])
    Z, K = 152, 10.5
    cy = lambda v: Z - v * K
    xs = [64 + i * 50 for i in range(6)]
    s.line(44, Z, 344, Z, color="muted")
    for v in (-10, -5, 5, 10):
        if v != -10:  # the bar itself is labelled −10; the tick would collide with "year 0"
            s.text(38, cy(v) + 4, nf(L, v), size=10, color="muted", anchor="end")
    s.text(38, Z + 4, "0", size=10, color="muted", anchor="end")
    s.text(38, 297, w["nv_today"], size=9.5, color="blue", anchor="end")
    for i, c in enumerate(CF):
        pv = c / 1.1 ** i
        x = xs[i]
        if i == 0:
            s.rect(x - 12, Z, 24, -c * K, fill="red", stroke="red", rx=2, opacity=0.85)
            s.text(x, Z + 16, "−10", size=10, bold=True, color="white")
        else:
            s.rect(x - 19, cy(c), 18, c * K, fill="blue", stroke="blue", rx=2, opacity=0.85)
            s.rect(x + 1, cy(pv), 18, pv * K, fill="blue_s", stroke="blue", rx=2, dash="3 2")
            s.text(x - 10, cy(c) + 12, nf(L, c, 1), size=9, bold=True, color="white")
        s.text(x, 282, w["nv_year"] % i, size=10, color="muted")
        s.text(x, 297, "−10" if i == 0 else nf(L, pv, 2), size=9.5, color="blue")
    cum, pts = 0, []
    for i, c in enumerate(CF):
        cum += c
        pts.append((xs[i] + 25, cy(cum)))
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="white", sw=6)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="orange", sw=2)
    for x, y in pts:
        s.circle(x, y, 3.2, tone="solid_orange")
    s.text(pts[5][0] - 8, pts[5][1] - 4, w["nv_cum"], size=10, color="orange", bold=True, anchor="end")
    pbx = xs[2] + 25 + 0.875 * 50
    s.circle(pbx, Z, 4.5, tone="solid_dark")
    s.arrow(pbx + 36, Z + 46, pbx + 5, Z + 5, color="fg", sw=1.2)
    s.text(pbx + 38, Z + 56, w["nv_pay"], size=10.5, bold=True, anchor="start")
    s.legend(48, 22, [("solid_blue", w["nv_leg"][0]), ("blue", w["nv_leg"][1]), ("orange", w["nv_leg"][2])], size=10)
    rows(s, 364, 30, 266, w["nv_rows"], rh=44, tone="blue", size=10.5)
    s.box(364, 214, 266, 50, w["nv_box"], tone="green", size=10.5)
    return s.render()


def ex_irr(L):
    """Case: NPV of the roasting line against the discount rate; IRR 23.3%."""
    w = W[L]
    s = Svg(640, 290, w["ir_desc"])
    X0, X1, Y0, Y1 = 56, 336, 236, 40
    rx = lambda r: X0 + r / 0.30 * (X1 - X0)
    ny = lambda v: Y0 - (v + 2) / 11 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 20, w["ir_t"], size=11, bold=True)
    for v in (0, 3, 6, 9):
        s.line(X0, ny(v), X1, ny(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(X0 - 6, ny(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for r in (0, 10, 20, 30):
        s.text(rx(r / 100), Y0 + 14, "%d%%" % r, size=10, color="muted")
    s.text((X0 + X1) / 2, Y0 + 32, w["ir_x"], size=10.5, bold=True)
    p = [(rx(k / 200), ny(npv(k / 200))) for k in range(0, 61)]
    s.path("M" + " L".join("%.1f,%.1f" % q for q in p), color="blue", sw=2.2)
    s.line(rx(0.20), ny(npv(0.20)), rx(0.25), ny(npv(0.25)), color="red", sw=1, dash="3 3")
    for r, tone in [(0.10, "solid_green"), (0.14, "solid_blue"), (0.20, "solid_dark"), (0.25, "solid_dark")]:
        s.circle(rx(r), ny(npv(r)), 4, tone=tone)
    s.text(rx(0.10) + 8, ny(npv(0.10)) - 8, w["ir_p10"], size=10.5, color="green", bold=True, anchor="start")
    s.text(rx(0.14) + 8, ny(npv(0.14)) - 6, w["ir_p14"], size=10, color="blue", bold=True, anchor="start")
    irr = 0.2332
    s.circle(rx(irr), ny(0), 4.5, tone="solid_red")
    s.text(rx(irr) - 6, ny(0) + 20, w["ir_irr"], size=10.5, color="red", bold=True, anchor="end")
    rows(s, 360, 24, 270, w["ir_rows"], rh=50, tone="green", size=10.5)
    return s.render()


def ex_payback(L):
    """Case: two €5m options to win back traffic; the faster payback creates the least value."""
    w = W[L]
    s = Svg(640, 272, w["pb_desc"])
    xs = [64 + t * 52 for t in range(6)]
    cy = lambda v: 150 - v * 12
    A, B = [-5, -2, 1], [-5, -4, -2, 1, 4, 7]
    for v in (-5, 0, 5):
        s.line(48, cy(v), 330, cy(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(42, cy(v) + 4, nf(L, v, 0, True) if v else "0", size=10, color="muted", anchor="end")
    s.vtext(18, 150, w["pb_y"], size=10.5)
    for t, x in enumerate(xs):
        s.text(x, 240, w["pb_year"] % t, size=10, color="muted")
    for vals, c in [(B, "blue"), (A, "orange")]:
        pts = [(xs[t], cy(v)) for t, v in enumerate(vals)]
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color=c, sw=2.2)
        for x, y in pts:
            s.circle(x, y, 3.2, tone="solid_" + c)
    pa, pb = xs[1] + 52 * 2 / 3, xs[2] + 52 * 2 / 3
    s.circle(pa, cy(0), 4.5, tone="solid_dark")
    s.circle(pb, cy(0), 4.5, tone="solid_dark")
    s.text(pa - 6, cy(0) - 18, w["pb_a"], size=10, bold=True, color="orange", anchor="end")
    s.text(pb + 8, cy(0) + 20, w["pb_b"], size=10, bold=True, color="blue", anchor="start")
    s.text(xs[5] - 8, cy(7) - 2, "+7", size=10, bold=True, color="blue", anchor="end")
    s.text(xs[2], cy(1) - 9, "+1", size=10, bold=True, color="orange")
    s.legend(56, 20, [("solid_orange", w["pb_leg"][0])], size=10)
    s.legend(56, 38, [("solid_blue", w["pb_leg"][1])], size=10)
    rows(s, 356, 24, 274, w["pb_rows"], rh=40, tone="blue", size=10)
    for i, (lab, v, c) in enumerate([("A", 0.21, "orange"), ("B", 3.73, "blue")]):
        y = 200 + i * 26
        s.text(370, y + 13, lab, size=10.5, bold=True, anchor="end", color=c)
        s.rect(378, y, max(v * 44, 2), 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(378 + v * 44 + 5, y + 13, w["pb_npv"] % nf(L, v, 1), size=10, bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ 5.5 unit economics
def _cohort(s, X0, X1, Y0, Y1, numbers):
    tx = lambda t: X0 + t * (X1 - X0) / 36
    ny = lambda n: Y0 - n * (Y0 - Y1) / 1000
    pts = [(tx(t), ny(1000 * 0.95 ** t)) for t in range(37)]
    s.polygon(pts + [(tx(36), Y0), (tx(0), Y0)], fill="blue_s", stroke="none", sw=0)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    return tx, ny


def fig_ue_frame(L):
    """The framework: a cohort decaying with churn, life = 1 / churn, LTV = margin / churn against CAC. No figures."""
    w = W[L]
    s = Svg(640, 318, w["uf_desc"])
    X0, X1, Y0, Y1 = 50, 330, 262, 60
    tx, ny = _cohort(s, X0, X1, Y0, Y1, False)
    s.text((X0 + X1) / 2, 30, w["uf_t"], size=11, bold=True)
    s.text((X0 + X1) / 2, Y0 + 18, w["uf_x"], size=10.5, bold=True)
    s.vtext(22, (Y0 + Y1) / 2, w["uf_y"], size=10.5)
    s.arrow(tx(6) + 30, ny(1000 * 0.95 ** 6) - 34, tx(6) + 4, ny(1000 * 0.95 ** 6) - 4, color="red", sw=1.4)
    s.text(tx(6) + 32, ny(1000 * 0.95 ** 6) - 50, w["uf_churn"], size=10, bold=True, color="red", anchor="start")
    s.text(62, 222, w["uf_area"], size=10, color="blue", bold=True, anchor="start")
    s.text(62, 237, w["uf_area2"], size=10, color="blue", bold=True, anchor="start")
    s.box(366, 22, 128, 54, w["uf_m"][1], title=w["uf_m"][0], tone="blue", size=10, title_size=11)
    s.box(504, 22, 126, 54, w["uf_l"][1], title=w["uf_l"][0], tone="blue", size=10, title_size=11)
    s.arrow(430, 77, 430, 99, color="blue", sw=1.4)
    s.arrow(567, 77, 567, 99, color="blue", sw=1.4)
    s.text(499, 93, "×", size=13, bold=True, color="blue")
    s.box(400, 100, 196, 48, w["uf_ltv"][1], title=w["uf_ltv"][0], tone="green", size=10.5, title_size=11)
    for i, (lab, v, c) in enumerate([(w["uf_cac"], 60, "red"), (w["uf_ltvb"], 180, "green")]):
        y = 162 + i * 26
        s.text(400, y + 13, lab, size=10.5, bold=True, anchor="end")
        s.rect(406, y, v, 18, fill=c, stroke=c, rx=3, opacity=0.85)
    s.text(406 + 180 + 6, 188 + 13, "> 3×", size=10.5, bold=True, color="green", anchor="start")
    s.text(366, 230, w["uf_ratio"], size=10.5, bold=True, anchor="start")
    s.box(366, 240, 264, 70, w["uf_pay"] + ". " + w["uf_box"] + ".", tone="grey", size=10)
    return s.render()


def ex_rewards(L):
    """Case: a cohort of 1,000 new Rewards members and the LTV / CAC of one member."""
    w = W[L]
    s = Svg(640, 316, w["rw_desc"])
    X0, X1, Y0, Y1 = 60, 330, 270, 60
    tx, ny = _cohort(s, X0, X1, Y0, Y1, True)
    for t in (0, 12, 24, 36):
        s.text(tx(t), Y0 + 14, "%d" % t, size=10, color="muted")
    for n in (0, 500, 1000):
        s.text(X0 - 6, ny(n) + 4, nf(L, n), size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 302, w["rw_x"], size=10.5, bold=True)
    s.vtext(20, 165, w["rw_y"], size=10.5)
    s.text((X0 + X1) / 2 + 10, 30, w["rw_t"], size=10.5 if L == "es" else 11, bold=True)
    for t, lab, dy in [(12, w["rw_p12"], -10), (24, w["rw_p24"], -22)]:
        x, y = tx(t), ny(1000 * 0.95 ** t)
        s.circle(x, y, 3.5, tone="solid_blue")
        s.text(x + 5, y + dy, lab, size=10, bold=True, anchor="start")
    s.text(72, 236, w["rw_area"], size=10, color="blue", bold=True, anchor="start")
    s.text(72, 251, w["rw_area2"], size=10, color="blue", bold=True, anchor="start")
    s.box(372, 22, 124, 48, w["rw_m"][1], title=w["rw_m"][0], tone="blue", size=10.5, title_size=11)
    s.box(506, 22, 124, 48, w["rw_l"][1], title=w["rw_l"][0], tone="blue", size=10.5, title_size=11)
    s.arrow(434, 71, 434, 93, color="blue", sw=1.4)
    s.arrow(568, 71, 568, 93, color="blue", sw=1.4)
    s.text(501, 87, "×", size=13, bold=True, color="blue")
    s.box(410, 94, 182, 44, w["rw_ltv"][1], title=w["rw_ltv"][0], tone="green", size=10.5, title_size=11)
    for i, (lab, v, c) in enumerate([("CAC", 60, "red"), ("LTV", 180, "green")]):
        y = 152 + i * 26
        s.text(410, y + 13, lab, size=10.5, bold=True, anchor="end")
        s.rect(416, y, v, 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(416 + v + 5, y + 13, (nf(L, v) + " €") if L == "es" else "€%d" % v, size=10.5, bold=True, anchor="start")
    s.text(372, 220, w["rw_ratio"], size=10.5, anchor="start")
    s.text(372, 238, w["rw_pay"], size=10.5, anchor="start")
    s.box(372, 250, 258, 48, w["rw_box"], tone="grey", size=10)
    return s.render()


def ex_ue_levers(L):
    """Case: LTV / CAC of a Rewards member with one input changed at a time."""
    w = W[L]
    s = Svg(640, 300, w["ul_desc"])
    s.text(20, 22, w["ul_top"], size=10.5, bold=True, anchor="start")
    X, K = 388, 55
    s.text(X, 44, w["ul_head"], size=10, color="muted", bold=True, anchor="start")
    vals = [(3.0, "blue", "3.0"), (3.75, "green", "3.75"), (3.5, "green", "3.5"), (3.6, "green", "3.6"), (9 / 0.07 / 100, "red", "1.3")]
    for i, ((lab, f), (v, c, vt)) in enumerate(zip(w["ul_rows"], vals)):
        y = 54 + i * 44
        if i:
            s.line(14, y - 4, 626, y - 4, color="light", sw=1)
        s.text(20, y + 14, lab, size=10.5, bold=True, anchor="start", color=c)
        s.text(20, y + 30, f, size=10.5, anchor="start")
        s.rect(X, y + 8, v * K, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(X + v * K + 5, y + 22, vt.replace(".", ",") if L == "es" else vt, size=10.5, bold=True, anchor="start")
    tx = X + 3 * K
    s.line(tx, 50, tx, 272, color="fg", sw=1, dash="4 3")
    s.text(tx, 44, w["ul_bar"], size=10, bold=True)
    s.text(320, 290, w["ul_foot"], size=10.5, bold=True, color="green")
    return s.render()


# ------------------------------------------------------------------ 5.6 KPIs
def fig_kpi_frame(L):
    """The framework: the margin ladder, DuPont and OEE, no figures."""
    w = W[L]
    s = Svg(640, 324, w["kf_desc"])
    s.text(178, 18, w["kf_t1"], size=11.5, bold=True)
    steps = [(100, "tot"), (-40, "neg"), (60, "tot"), (-38, "neg"), (22, "tot"), (-6, "neg"), (16, "tot"), (-6, "neg"), (10, "tot")]
    base, k, X0, step, bw = 236, 1.8, 22, 36, 26
    level = 0
    for i, ((v, kind), lab) in enumerate(zip(steps, w["kf_lab"])):
        x = X0 + i * step
        if kind == "tot":
            a, b = 0, v
        else:
            a, b = level, level + v
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        f, st = ("blue", "blue") if kind == "tot" else ("red_s", "red")
        s.rect(x, top, bw, bot - top, fill=f, stroke=st, rx=2, opacity=0.85 if kind == "tot" else None)
        s.text(x + bw / 2, base + 13, lab, size=9, color="muted")
        if i < len(steps) - 1:
            s.line(x + bw, base - level * k, x + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(X0 - 4, base, X0 + 8 * step + bw + 4, base, color="muted")
    s.text(178, 290, w["kf_note"], size=10.5, bold=True, color="green")
    s.text(500, 18, w["kf_t2"], size=11.5, bold=True)
    s.box(420, 28, 160, 40, w["kf_roe"][1], title=w["kf_roe"][0], tone="solid_blue", size=10, title_size=11.5)
    for j, (t, b) in enumerate(w["kf_f"]):
        x = 356 + j * 92
        s.line(500, 68, x + 41, 92, color="muted")
        s.box(x, 92, 82, 62, b, title=t, tone="blue", size=9.5, title_size=10, pad=4)
        if j:
            s.text(x - 5, 127, "×", size=13, bold=True)
    s.box(356, 162, 266, 24, w["kf_roa"], tone="green", size=9.5, pad=3)
    s.text(500, 214, w["kf_t3"], size=11, bold=True)
    BW = 270
    for i, (keep, t) in enumerate(zip((1.0, 0.86, 0.72, 0.64), w["kf_oee"])):
        y = 224 + i * 24
        if i == 0:
            s.rect(360, y, BW, 19, fill="light", stroke="line", rx=3)
            s.text(368, y + 14, t, size=10, bold=True, anchor="start")
            continue
        c = "green" if i == 3 else "blue"
        s.rect(360, y, BW * keep, 19, fill=c, stroke=c, rx=3, opacity=0.85)
        s.rect(360 + BW * keep, y, BW * (1 - keep), 19, fill="red_s", stroke="red", rx=0, dash="3 2")
        s.text(368, y + 14, t, size=10, bold=True, color="white", anchor="start")
    return s.render()


def ex_sbux_pl(L):
    """Case, reported figures: Starbucks' fiscal 2024 P&L as a waterfall, with the margins."""
    w = W[L]
    s = Svg(640, 300, w["sp_desc"])
    s.text(20, 20, w["sp_t"], size=11.5, bold=True, anchor="start")
    items = [(36.18, "tot", "36.2"), (-11.18, "neg", "−11.2"), (25.00, "tot", "25.0"), (-15.29, "neg", "−15.3"), (-2.79, "neg", "−2.8"),
             (6.92, "tot", "6.9"), (-1.51, "neg", "−1.5"), (5.41, "tot", "5.4"), (-1.65, "neg", "−1.6"), (3.76, "tot", "3.8")]
    margins = {2: "69%", 5: "19%", 7: "15.0%", 9: "10.4%"}
    base, k, X0, step, bw = 226, 5.0, 26, 60, 40
    level = 0
    for i, ((v, kind, txt), lab) in enumerate(zip(items, w["sp_lab"])):
        x = X0 + i * step
        a, b = (0, v) if kind == "tot" else (level, level + v)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        f, st = ("blue", "blue") if kind == "tot" else ("red_s", "red")
        s.rect(x, top, bw, bot - top, fill=f, stroke=st, rx=2, opacity=0.85 if kind == "tot" else None)
        s.text(x + bw / 2, top - 5, txt.replace(".", ",") if L == "es" else txt, size=10, bold=True, color="fg" if kind == "tot" else "red")
        s.text(x + bw / 2, base + 13, lab, size=9, color="muted")
        if i == 3:
            s.text(x + bw / 2, (top + bot) / 2 + 4, "42%", size=10, bold=True, color="red")
        if i < len(items) - 1:
            s.line(x + bw, base - level * k, x + step, base - level * k, color="muted", sw=1, dash="2 2")
        if i in margins:
            m = margins[i]
            s.text(x + bw / 2, 290, m.replace(".", ",") if L == "es" else m, size=10.5, bold=True, color="green")
    s.line(X0 - 4, base, X0 + 9 * step + bw + 4, base, color="muted")
    s.text(X0 + bw / 2, 290, w["sp_margin"], size=10, color="green", italic=True)
    s.box(300, 34, 330, 54, w["sp_box"], tone="grey", size=10)
    return s.render()


def ex_sbux_dupont(L):
    """Case, reported figures: DuPont for Starbucks fiscal 2024; negative equity makes ROE meaningless, ROA is 12%."""
    w = W[L]
    s = Svg(640, 244, w["du_desc"])
    s.text(200, 18, w["du_t"], size=11.5, bold=True)
    s.box(90, 28, 220, 46, w["du_roe"][1], title=w["du_roe"][0], tone="red", size=10, title_size=12)
    for j, (t, v, f) in enumerate(w["du_f"]):
        x = 20 + j * 126
        s.line(200, 74, x + 56, 104, color="muted")
        s.box(x, 104, 112, 66, v + "\n" + f, title=t, tone="red" if j == 2 else "blue", size=11, title_size=10, pad=4, bold=True)
        if j:
            s.text(x - 7, 142, "×", size=13, bold=True)
    s.box(20, 184, 238, 46, w["du_roa"], tone="green", size=10.5)
    s.box(396, 40, 234, 82, w["du_b1"], tone="grey", size=10, pad=14)
    s.box(396, 134, 234, 82, w["du_b2"], tone="green", size=10, pad=14)
    return s.render()


def ex_oee(L):
    """Case: OEE of one roasting line, 73.4%; reaching 80% adds 9% of output without the new line."""
    w = W[L]
    s = Svg(640, 240, w["oe_desc"])
    s.text(320, 18, w["oe_t"], size=11.5, bold=True)
    BX, BW = 168, 300
    data = [(1.0, 0, "grey"), (0.90, 0.10, "blue"), (0.765, 0.135, "blue"), (0.7344, 0.0306, "green")]
    for i, ((lab, inside, why), (keep, loss, c)) in enumerate(zip(w["oe_rows"], data)):
        y = 32 + i * 40
        s.text(BX - 8, y + 19, lab, size=10.5, bold=True, anchor="end")
        if c == "grey":
            s.rect(BX, y, BW, 28, fill="light", stroke="line", rx=3)
            s.text(BX + BW / 2, y + 18, inside, size=10.5, bold=True)
            continue
        s.rect(BX, y, BW * keep, 28, fill=c, stroke=c, rx=3, opacity=0.85)
        s.rect(BX + BW * keep, y, BW * loss, 28, fill="red_s", stroke="red", rx=0, dash="3 2")
        s.text(BX + 10, y + 18, inside, size=10.5, bold=True, color="white", anchor="start")
        pts = ("%.1f" % (loss * 100)).replace(".0", "")
        s.text(BX + BW + 10, y + 12, w["oe_pts"] % (pts.replace(".", ",") if L == "es" else pts), size=10, bold=True, color="red", anchor="start")
        s.text(BX + BW + 10, y + 25, why, size=10, color="muted", anchor="start")
    s.text(320, 206, w["oe_l1"], size=10.5)
    s.text(320, 226, w["oe_l2"], size=10.5, bold=True, color="green")
    return s.render()
