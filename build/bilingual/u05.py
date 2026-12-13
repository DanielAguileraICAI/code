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
        dv_x="Visits per day", dv_y="DOL", dv_be="break-even 400", dv_pt="%d: DOL %d", dv_t="The store: €3.50 a visit, €511k fixed",
        dv_h=["Visits a day", "EBIT (€)", "DOL"], dv_rows=[(420, "25,550", "21"), (450, "63,875", "9"), (500, "127,750", "5"), (600, "255,500", "3"),
                                                        (800, "511,000", "2")],
        dv_box="DOL = visits / (visits − 400): fragile just above break-even, calm far above it. Always say at which volume you computed it.",
        dv_desc="Description: the store's DOL against its visits a day: 21 at 420, 9 at 450, 5 at 500, 3 at 600 and 2 at 800; it explodes near "
                "the break-even of 400.",
        # ---------------------------------------------------------------- NPV
        nf_leg=["cash flow", "value today", "cumulative cash"], nf_year="year %d", nf_inv="investment", nf_disc="÷ (1 + r) each year",
        nf_pay="payback", nf_t2="NPV against the discount rate", nf_npv="NPV at the\ncost of capital", nf_irr="IRR: NPV = 0",
        nf_x="Discount rate", nf_y="NPV", nf_f=[("NPV = Σ CF", ""), ("t", "sub"), (" ÷ (1 + r)", ""), ("t", "sup"), (" − I", ""), ("0", "sub")],
        nf_desc="Description: left, an investment followed by five yearly cash flows, each shown next to its smaller value today, and cumulative "
                "cash crossing zero at the payback; right, NPV falling as the discount rate rises, positive at the cost of capital and zero at the IRR.",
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
        # ---------------------------------------------------------------- case slides that do not repeat the framework's layout
        rc_t="Change from year 1 to year 2 (illustrative)", rc_cols=["change"],
        rc_g=["Revenue side: a market problem", "Cost side: an operations problem"],
        rc_rows=[("Customers", "2.0m → 2.0m", "no change"), ("Visits per customer", "30 → 27 a year", "the leaf that moved"),
                 ("Average ticket", "€4.80 → €5.00", "price rises"), ("= Revenue", "€288m → €270m", "0.90 × 1.04 = 0.94"),
                 ("Variable costs", "€90m → €81m", "fell with the visits"), ("Fixed costs", "€170m → €170m", "no change"),
                 ("Profit", "€28.0m → €19.0m", "−€9.0m")],
        rc_foot="No cost rose and no customer left: the drop sits on the revenue side, in the visits",
        rc_desc="Description: Starbucks' profit drivers in an illustrative market, change from year 1 to year 2: customers unchanged, visits per "
                "customer minus 10 percent, average ticket plus 4 percent, revenue minus 6 percent; variable costs fell 10 percent with the visits, "
                "fixed costs did not move; profit fell 32 percent, from 28.0 to 19.0 million euros.",
        sf_t="One day at the new store (illustrative)",
        sf_sub="€5.00 a visit: €1.50 of variable cost, €3.50 of contribution; €511k of fixed costs a year = €1,400 a day",
        sf_a="visits 1 to 400: 400 × €3.50 = €1,400, the day's fixed costs", sf_b="401 to 500\n+€350 a day",
        sf_mos="margin of safety: 100 ÷ 500 = 20%", sf_be="break-even: €511k ÷ €3.50 = 146,000 visits a year = 400 a day",
        sf_days=[("A slow day: 380 visits", "380 × €3.50 − €1,400 = **−€70**"), ("Break-even: 400 visits", "400 × €3.50 − €1,400 = **€0**"),
                 ("Expected: 500 visits", "**+€350** a day = **€127,750** a year")],
        sf_foot="The store can lose one visit in five before it loses money",
        sf_desc="Description: one day at an illustrative new Starbucks store as a strip of 500 visits: the first 400 visits, at 3.50 euros of "
                "contribution each, pay the 1,400 euros of daily fixed costs; the last 100 earn 350 euros a day, a margin of safety of 20 percent. "
                "A day of 380 visits loses 70 euros.",
        ss_t="The new store's EBIT if its visits move (€ thousand a year)",
        ss_x=["400 a day", "450", "500", "550", "600"], ss_base="today",
        ss_foot="Each 10% of visits moves EBIT 50%; at −20% it is gone",
        ss_c=("Contribution", "182,500 visits × €3.50 = €638,750"), ss_e=("EBIT", "€638,750 − €511,000 = €127,750"),
        ss_d=("DOL = 5", "1% of visits = 5% of EBIT"),
        ss_desc="Description: EBIT of the illustrative store at 400, 450, 500, 550 and 600 visits a day: 0, 63.9, 127.8, 191.6 and 255.5 thousand "
                "euros, minus 100, minus 50, base, plus 50 and plus 100 percent; contribution of 638,750 euros over EBIT of 127,750 gives a DOL of 5.",
        lr_t="Starbucks' profit from one site if visits move ±20% (€ thousand a year)", lr_mid="500 a day: €127.75k either way",
        lr_rows=[("Own store", "€3.50 a visit, €511k fixed", "DOL 5: swings ±100%"), ("Licensed", "€0.70 a visit, no fixed costs", "DOL 1: swings ±20%")],
        lr_lo="−20%%: %s", lr_hi="+20%%: %s",
        lr_box="48% of Starbucks' 40,199 stores were licensed at the end of fiscal 2024: the partner carries the store's fixed costs.",
        lr_desc="Description: Starbucks' profit from one illustrative site when visits move 20 percent either way: as its own store, from 0 to 255.5 "
                "thousand euros; licensed at 0.70 euros a visit, from 102.2 to 153.3 thousand; both earn 127,750 euros at 500 visits a day.",
        nw_t="The roasting line, from cash to NPV (€m, at 10%)",
        nw_lab=["cash in,\nyears 1–5", "cost of\nwaiting", "worth\ntoday", "invest-\nment", "NPV"],
        nw_rows=[("Cash in", "3 + 3.5 + 4 + 4 + 4 = **€18.5m**"), ("The cost of waiting", "year 1 is worth 91% today, year 5 **62%**"),
                 ("Worth today", "2.73 + 2.89 + 3.01 + 2.73 + 2.48 = **13.84**"), ("NPV", "13.84 − 10 = **+€3.84m**: invest"),
                 ("Payback", "cumulative −7, −3.5, +0.5: **2.9 years**")],
        nw_foot="€8.5m more cash than it costs, but €3.84m of value today",
        nw_desc="Description: a bridge from the cash an illustrative 10 million euro roasting line brings to its NPV: 18.5 million of cash in years 1 "
                "to 5, minus 4.66 million for waiting at 10 percent, gives 13.84 million today; minus the 10 million investment leaves an NPV of 3.84 million.",
        ru_t="The roasting line: how much can go wrong before NPV turns negative?",
        ru_rate=dict(name="Discount rate", sub="NPV at each rate", lg="cost of capital 10%: NPV €3.84m", lc="IRR 23.3%: NPV €0",
                     band="13 points of room", bad="NPV < 0"),
        ru_cash=dict(name="Cash flows", sub="share of the forecast", lg="forecast: NPV €3.84m", lc="72%: NPV €0",
                     band="28% of room", bad="NPV < 0"),
        ru_l1="Find the IRR: NPV is +0.78 at 20% and −0.36 at 25%, so 20% + 5% × 0.78 ÷ 1.14 = 23.4% (exact 23.3%).",
        ru_l2="At a riskier 14% the NPV is still €2.47m: the decision holds.",
        ru_desc="Description: two rulers for the illustrative roasting line. The discount rate can rise from the 10 percent cost of capital to the "
                "23.3 percent IRR before NPV reaches zero, 13 points of room; the cash flows can fall to 72 percent of the forecast, 28 percent of room.",
        md_t="One new Rewards member over an average life of 20 months (1 ÷ 5%)",
        md_sub="3 visits a month × 20 months = 60 visits × €5.00 = €300 spent (illustrative)",
        md_segs=[("product cost €90", 90), ("stars\n€30", 30), ("CAC €60", 60), ("value created €120", 120)],
        md_ltv="LTV = €3.00 of margin × 60 visits = €180", md_lost="never margin: €1.50 of cost + €0.50 of stars a visit",
        md_tiles=[("LTV ÷ CAC", "180 ÷ 60 = **3.0**"), ("CAC payback", "60 ÷ €9 a month = **6.7 months**"),
                  ("Average life", "1 ÷ 5% a month = **20 months**")],
        md_foot="Each new member returns three times what winning them cost: right on the bar of 3",
        md_foot2="An LTV built on revenue would say €300 and hide the €120 that never becomes margin",
        md_desc="Description: one illustrative Starbucks Rewards member spends 300 euros over an average life of 20 months: 90 euros of product cost, "
                "30 of stars, 60 of acquisition cost and 120 of value created; the LTV is 180 euros, three times the 60 euro CAC, paid back in 6.7 months.",
        dl_t="Where each dollar of Starbucks' sales went, fiscal 2024 (as reported)",
        dl_segs=["product and distribution 31¢", "store operating expenses 42¢", "other 8¢", "D&A 4¢", "int., tax 5¢", "net 10¢"],
        dl_nest=[("gross margin 69%", 31), ("EBITDA margin 19%", 81), ("operating margin 15.0%", 85), ("net margin 10.4%", 90)],
        dl_foot="The biggest step is the stores: 42 cents of each dollar, mostly staff and occupancy",
        dl_foot2="Revenue $36.18bn; operating income $5.41bn; EBITDA $6.92bn (operating income + D&A); net income $3.76bn.",
        dl_desc="Description: each dollar of Starbucks' fiscal 2024 revenue split into product and distribution costs 31 cents, store operating "
                "expenses 42, other operating costs 8, depreciation and amortisation 4, interest and tax 5 and net income 10; below, the margins as "
                "what is left: gross 69 percent, EBITDA 19, operating 15.0 and net 10.4.",
        bs_t="Starbucks' balance sheet, end of fiscal 2024 ($bn, as reported)",
        bs_assets="assets\n31.3", bs_liab="liabilities\n38.8", bs_eq="equity\n−7.4", bs_x=["what it owns", "how it is financed"],
        bs_roe=("ROE = net income ÷ equity", "3.76 ÷ −7.45 = **−50%**: a sign flipped by the balance sheet, not a loss"),
        bs_roa=("ROA = net income ÷ assets", "3.76 ÷ 31.34 = **12.0%** = 10.4% net margin × 1.15 asset turnover"),
        bs_why="Liabilities exceed assets because buybacks and dividends, partly paid with debt, exceeded the profits the company kept.",
        bs_desc="Description: Starbucks' balance sheet at the end of fiscal 2024: assets of 31.3 billion dollars, liabilities of 38.8 billion and "
                "equity of minus 7.4 billion; ROE, 3.76 over minus 7.45, is minus 50 percent and meaningless; ROA, 3.76 over 31.34, is 12.0 percent.",
        ol_t="One roasting line rated at 10,000 tonnes a year (illustrative)",
        ol_big="7,344 t", ol_big2="of good coffee: OEE 73.4%", ol_big3="= 90% availability", ol_big4="× 85% performance", ol_big5="× 96% quality",
        ol_head="2,656 tonnes lost a year, by cause",
        ol_cols=[("slow running", "slow roasts,\nshort stops"), ("stops", "breakdowns,\nchangeovers"), ("defects", "batches off\nprofile")],
        ol_back=("656 t", "→ 80% OEE"),
        ol_foot="Recovering half the slow-running loss reaches 80% OEE: +656 t (+9%) without the €10m line",
        ol_foot2="Lost: 10% of 10,000 t to stops, then 15% of the 9,000 t left to slow running, then 4% of 7,650 t to defects.",
        ol_desc="Description: an illustrative roasting line rated at 10,000 tonnes a year roasts 7,344 tonnes of good coffee, an OEE of 73.4 percent; "
                "the 2,656 tonnes lost are 1,350 to slow running, 1,000 to stops and 306 to defects; recovering 656 tonnes of the slow-running loss "
                "reaches 80 percent.",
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
        dv_x="Visitas al día", dv_y="GAO", dv_be="punto muerto 400", dv_pt="%d: GAO %d", dv_t="La tienda: 3,50 € por visita, 511.000 € fijos",
        dv_h=["Visitas al día", "EBIT (€)", "GAO"], dv_rows=[(420, "25.550", "21"), (450, "63.875", "9"), (500, "127.750", "5"), (600, "255.500", "3"),
                                                         (800, "511.000", "2")],
        dv_box="GAO = visitas / (visitas − 400): frágil justo por encima del punto muerto, tranquilo muy por encima. Di siempre con qué volumen se calculó.",
        dv_desc="Descripción: el GAO de la tienda frente a sus visitas al día: 21 con 420, 9 con 450, 5 con 500, 3 con 600 y 2 con 800; se dispara "
                "cerca del punto muerto de 400.",
        nf_leg=["flujo de caja", "valor hoy", "caja acumulada"], nf_year="año %d", nf_inv="inversión", nf_disc="÷ (1 + r) cada año",
        nf_pay="recuperación", nf_t2="VAN frente a la tasa de descuento", nf_npv="VAN al coste\nde capital", nf_irr="TIR: VAN = 0",
        nf_x="Tasa de descuento", nf_y="VAN", nf_f=[("VAN = Σ FC", ""), ("t", "sub"), (" ÷ (1 + r)", ""), ("t", "sup"), (" − I", ""), ("0", "sub")],
        nf_desc="Descripción: a la izquierda, una inversión seguida de cinco flujos de caja anuales, cada uno junto a su valor hoy, más pequeño, y la "
                "caja acumulada que cruza el cero en el plazo de recuperación; a la derecha, el VAN baja al subir la tasa de descuento, es positivo al "
                "coste de capital y cero en la TIR.",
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
        # ---------------------------------------------------------------- diapositivas del caso que no repiten el dibujo del marco
        rc_t="Variación del año 1 al año 2 (ilustrativo)", rc_cols=["variación"],
        rc_g=["Lado de los ingresos: un problema de mercado", "Lado de los costes: un problema de operaciones"],
        rc_rows=[("Clientes", "2,0 M → 2,0 M", "sin cambios"), ("Visitas por cliente", "30 → 27 al año", "la hoja que se movió"),
                 ("Ticket medio", "4,80 € → 5,00 €", "subidas de precio"), ("= Ingresos", "288 M€ → 270 M€", "0,90 × 1,04 = 0,94"),
                 ("Costes variables", "90 M€ → 81 M€", "bajaron con las visitas"), ("Costes fijos", "170 M€ → 170 M€", "sin cambios"),
                 ("Beneficio", "28,0 M€ → 19,0 M€", "−9,0 M€")],
        rc_foot="Ningún coste subió y ningún cliente se fue: la caída está en los ingresos, en las visitas",
        rc_desc="Descripción: los factores del beneficio de Starbucks en un mercado ilustrativo, variación del año 1 al año 2: clientes sin cambios, "
                "visitas por cliente menos 10 por ciento, ticket medio más 4 por ciento, ingresos menos 6 por ciento; los costes variables bajaron un "
                "10 por ciento con las visitas y los fijos no se movieron; el beneficio cayó un 32 por ciento, de 28,0 a 19,0 millones de euros.",
        sf_t="Un día en la tienda nueva (ilustrativo)",
        sf_sub="5,00 € por visita: 1,50 € de coste variable, 3,50 € de contribución; 511.000 € de fijos al año = 1.400 € al día",
        sf_a="visitas 1 a 400: 400 × 3,50 € = 1.400 €, los costes fijos del día", sf_b="401 a 500\n+350 € al día",
        sf_mos="margen de seguridad: 100 ÷ 500 = 20%", sf_be="punto muerto: 511.000 € ÷ 3,50 € = 146.000 visitas al año = 400 al día",
        sf_days=[("Un día flojo: 380 visitas", "380 × 3,50 € − 1.400 € = **−70 €**"), ("Punto muerto: 400 visitas", "400 × 3,50 € − 1.400 € = **0 €**"),
                 ("Lo previsto: 500 visitas", "**+350 €** al día = **127.750 €** al año")],
        sf_foot="La tienda puede perder una visita de cada cinco antes de perder dinero",
        sf_desc="Descripción: un día en una tienda nueva ilustrativa de Starbucks como una franja de 500 visitas: las 400 primeras, con 3,50 euros de "
                "contribución cada una, pagan los 1.400 euros de costes fijos del día; las 100 últimas ganan 350 euros al día, un margen de seguridad "
                "del 20 por ciento. Un día de 380 visitas pierde 70 euros.",
        ss_t="EBIT de la tienda nueva si se mueven sus visitas (miles de € al año)",
        ss_x=["400 al día", "450", "500", "550", "600"], ss_base="hoy",
        ss_foot="Cada 10% de visitas mueve el EBIT un 50%; con −20% desaparece",
        ss_c=("Contribución", "182.500 visitas × 3,50 € = 638.750 €"), ss_e=("EBIT", "638.750 € − 511.000 € = 127.750 €"),
        ss_d=("GAO = 5", "1% de visitas = 5% de EBIT"),
        ss_desc="Descripción: EBIT de la tienda ilustrativa con 400, 450, 500, 550 y 600 visitas al día: 0; 63,9; 127,8; 191,6 y 255,5 miles de "
                "euros, menos 100, menos 50, base, más 50 y más 100 por ciento; una contribución de 638.750 euros sobre un EBIT de 127.750 da un GAO de 5.",
        lr_t="Beneficio de Starbucks en un local si las visitas se mueven ±20% (miles de € al año)", lr_mid="500 al día: 127,75 mil € en los dos",
        lr_rows=[("Tienda propia", "3,50 € por visita, 511.000 € fijos", "GAO 5: oscila ±100%"), ("Con licencia", "0,70 € por visita, sin fijos", "GAO 1: oscila ±20%")],
        lr_lo="−20%%: %s", lr_hi="+20%%: %s",
        lr_box="El 48% de las 40.199 tiendas de Starbucks eran con licencia al cierre del ejercicio 2024: el socio asume los costes fijos de la tienda.",
        lr_desc="Descripción: el beneficio de Starbucks en un local ilustrativo cuando las visitas se mueven un 20 por ciento arriba o abajo: como "
                "tienda propia, de 0 a 255,5 miles de euros; con licencia a 0,70 euros por visita, de 102,2 a 153,3 miles; los dos ganan 127.750 euros "
                "con 500 visitas al día.",
        nw_t="La línea de tueste, de la caja al VAN (M€, al 10%)",
        nw_lab=["caja,\naños 1–5", "coste de\nesperar", "vale\nhoy", "inver-\nsión", "VAN"],
        nw_rows=[("Caja que entra", "3 + 3,5 + 4 + 4 + 4 = **18,5 M€**"), ("El coste de esperar", "el año 1 vale hoy un 91%, el año 5 un **62%**"),
                 ("Vale hoy", "2,73 + 2,89 + 3,01 + 2,73 + 2,48 = **13,84**"), ("VAN", "13,84 − 10 = **+3,84 M€**: invertir"),
                 ("Plazo de recuperación", "acumulado −7; −3,5; +0,5: **2,9 años**")],
        nw_foot="8,5 M€ de caja más de lo que cuesta, pero 3,84 M€ de valor hoy",
        nw_desc="Descripción: un puente desde la caja que aporta una línea de tueste ilustrativa de 10 millones de euros hasta su VAN: 18,5 millones "
                "de caja en los años 1 a 5, menos 4,66 millones por esperar al 10 por ciento, dan 13,84 millones hoy; menos la inversión de 10 millones "
                "queda un VAN de 3,84 millones.",
        ru_t="La línea de tueste: ¿cuánto puede ir mal antes de que el VAN sea negativo?",
        ru_rate=dict(name="Tasa de descuento", sub="VAN a cada tasa", lg="coste de capital 10%: VAN 3,84 M€", lc="TIR 23,3%: VAN 0 €",
                     band="13 puntos de margen", bad="VAN < 0"),
        ru_cash=dict(name="Flujos de caja", sub="parte de la previsión", lg="previsión: VAN 3,84 M€", lc="72%: VAN 0 €",
                     band="28% de margen", bad="VAN < 0"),
        ru_l1="Encontrar la TIR: el VAN es +0,78 al 20% y −0,36 al 25%, así que 20% + 5% × 0,78 ÷ 1,14 = 23,4% (exacta 23,3%).",
        ru_l2="Con un 14% más arriesgado el VAN sigue siendo 2,47 M€: la decisión aguanta.",
        ru_desc="Descripción: dos reglas para la línea de tueste ilustrativa. La tasa de descuento puede subir del 10 por ciento del coste de capital "
                "al 23,3 por ciento de la TIR antes de que el VAN llegue a cero, 13 puntos de margen; los flujos pueden caer hasta el 72 por ciento de "
                "la previsión, un 28 por ciento de margen.",
        md_t="Un socio nuevo de Rewards durante una vida media de 20 meses (1 ÷ 5%)",
        md_sub="3 visitas al mes × 20 meses = 60 visitas × 5,00 € = 300 € gastados (ilustrativo)",
        md_segs=[("coste de producto 90 €", 90), ("estrellas\n30 €", 30), ("CAC 60 €", 60), ("valor creado 120 €", 120)],
        md_ltv="LTV = 3,00 € de margen × 60 visitas = 180 €", md_lost="nunca es margen: 1,50 € de coste + 0,50 € de estrellas por visita",
        md_tiles=[("LTV ÷ CAC", "180 ÷ 60 = **3,0**"), ("Recuperación del CAC", "60 ÷ 9 € al mes = **6,7 meses**"),
                  ("Vida media", "1 ÷ 5% al mes = **20 meses**")],
        md_foot="Cada socio nuevo devuelve tres veces lo que costó captarlo: justo en el listón de 3",
        md_foot2="Un LTV hecho con ingresos diría 300 € y escondería los 120 € que nunca son margen",
        md_desc="Descripción: un socio ilustrativo de Starbucks Rewards gasta 300 euros en una vida media de 20 meses: 90 euros de coste de producto, "
                "30 de estrellas, 60 de coste de captación y 120 de valor creado; el LTV es de 180 euros, tres veces el CAC de 60, recuperado en 6,7 meses.",
        dl_t="Adónde fue cada dólar de ventas de Starbucks, ejercicio 2024 (publicado)",
        dl_segs=["producto y distribución 31 cts.", "gastos de las tiendas 42 cts.", "otros 8", "amort. 4", "int., imp. 5", "neto 10"],
        dl_nest=[("margen bruto 69%", 31), ("margen EBITDA 19%", 81), ("margen de explotación 15,0%", 85), ("margen neto 10,4%", 90)],
        dl_foot="El escalón mayor son las tiendas: 42 céntimos de cada dólar, sobre todo plantilla y locales",
        dl_foot2="Ingresos 36,18 mil M$; resultado de explotación 5,41; EBITDA 6,92 (explotación + amort.); beneficio neto 3,76.",
        dl_desc="Descripción: cada dólar de ingresos de Starbucks del ejercicio 2024 dividido en coste de producto y distribución 31 céntimos, gastos "
                "de las tiendas 42, otros gastos de explotación 8, amortizaciones 4, intereses e impuestos 5 y beneficio neto 10; debajo, los márgenes "
                "como lo que queda: bruto 69 por ciento, EBITDA 19, de explotación 15,0 y neto 10,4.",
        bs_t="Balance de Starbucks, cierre del ejercicio 2024 (miles de M$, publicado)",
        bs_assets="activos\n31,3", bs_liab="pasivos\n38,8", bs_eq="fondos propios\n−7,4", bs_x=["lo que tiene", "cómo se financia"],
        bs_roe=("ROE = beneficio neto ÷ fondos propios", "3,76 ÷ −7,45 = **−50%**: un signo que cambia el balance, no una pérdida"),
        bs_roa=("ROA = beneficio neto ÷ activos", "3,76 ÷ 31,34 = **12,0%** = 10,4% de margen neto × 1,15 de rotación de activos"),
        bs_why="Los pasivos superan a los activos porque las recompras y los dividendos, pagados en parte con deuda, superaron el beneficio retenido.",
        bs_desc="Descripción: el balance de Starbucks al cierre del ejercicio 2024: activos de 31,3 mil millones de dólares, pasivos de 38,8 mil "
                "millones y fondos propios de menos 7,4 mil millones; el ROE, 3,76 entre menos 7,45, es menos 50 por ciento y no significa nada; el "
                "ROA, 3,76 entre 31,34, es 12,0 por ciento.",
        ol_t="Una línea de tueste de 10.000 toneladas nominales al año (ilustrativo)",
        ol_big="7.344 t", ol_big2="de café bueno: OEE 73,4%", ol_big3="= 90% disponibilidad", ol_big4="× 85% rendimiento", ol_big5="× 96% calidad",
        ol_head="2.656 toneladas perdidas al año, por causa",
        ol_cols=[("marcha lenta", "tuestes lentos,\nmicroparadas"), ("paradas", "averías, cambios\nde formato"), ("defectos", "lotes fuera\nde perfil")],
        ol_back=("656 t", "→ OEE 80%"),
        ol_foot="Recuperar la mitad de la pérdida por marcha lenta lleva al 80%: +656 t (+9%) sin la línea de 10 M€",
        ol_foot2="Se pierde un 10% de 10.000 t en paradas, un 15% de las 9.000 t restantes en marcha lenta y un 4% de 7.650 t en defectos.",
        ol_desc="Descripción: una línea de tueste ilustrativa de 10.000 toneladas nominales al año tuesta 7.344 toneladas de café bueno, un OEE del "
                "73,4 por ciento; las 2.656 toneladas perdidas son 1.350 por marcha lenta, 1.000 por paradas y 306 por defectos; recuperar 656 "
                "toneladas de la marcha lenta lleva al 80 por ciento.",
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


def ex_rev_costs(L):
    """Case: the first split of the tree as a change on the year, driver by driver: the drop sits on the revenue side, in the visits."""
    w = W[L]
    s = Svg(640, 318, w["rc_desc"])
    s.text(20, 20, w["rc_t"], size=11, bold=True, anchor="start")
    Z, K = 476, 3.8
    s.text(Z, 36, w["rc_cols"][0], size=10, color="muted", bold=True)
    rows = [("h", w["rc_g"][0], None, None, "blue"),
            ("r", w["rc_rows"][0], 0, "grey", None), ("r", w["rc_rows"][1], -10, "red", None), ("r", w["rc_rows"][2], 4.17, "green", None),
            ("t", w["rc_rows"][3], -6.25, "red", None),
            ("h", w["rc_g"][1], None, None, "muted"),
            ("r", w["rc_rows"][4], -10, "muted", None), ("r", w["rc_rows"][5], 0, "grey", None),
            ("p", w["rc_rows"][6], -32.1, "red", None)]
    y = 44
    for kind, item, v, c, hc in rows:
        if kind == "h":
            y += 0 if y < 50 else 12
            s.text(20, y + 4, item, size=10.5, bold=True, color=hc, anchor="start")
            y += 20
            continue
        lab, vals, note = item
        if kind == "p":
            y += 6
            s.rect(14, y - 2, 612, 28, fill="orange_s", stroke="orange", rx=4)
        elif kind == "t":
            s.line(20, y - 2, 620, y - 2, color="line", sw=1)
        s.text(20, y + 15, lab, size=10.5, bold=True, anchor="start", color="orange" if kind == "p" else "fg")
        s.text(190, y + 15, vals, size=10.5, anchor="start", color="muted")
        if v:
            x2 = Z + v * K
            s.rect(min(Z, x2), y + 4, abs(v * K), 16, fill=c, stroke=c, rx=2, opacity=0.85)
        pc = ("+" if v > 0 else "") + ("%d%%" % round(v) if v else "0%")
        pc = pc.replace("-", "−")
        if v < 0:
            s.text(Z + v * K - 5, y + 16, pc, size=10.5, bold=True, anchor="end", color=c if c != "muted" else "fg")
        else:
            s.text(Z + max(v * K, 0) + 5, y + 16, pc, size=10.5, bold=True, anchor="start", color=c if c == "green" else "muted")
        nx = Z + (max(v * K, 0) + 40 if v >= 0 else 10)
        s.text(max(nx, Z + 10) if v < 0 else nx, y + 16, note, size=10, anchor="start",
               color={"red": "red", "green": "green"}.get(c, "muted"), bold=kind in ("p", "t"))
        y += 26
    s.line(Z, 42, Z, y - 2, color="fg", sw=1)
    s.text(320, 308, w["rc_foot"], size=10.5, bold=True, color="orange")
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


def ex_store_day(L):
    """Case: one day at the new store as a strip of 500 visits: the first 400 pay the fixed costs, the last 100 are the margin of safety."""
    w = W[L]
    s = Svg(640, 286, w["sf_desc"])
    s.text(20, 20, w["sf_t"], size=11, bold=True, anchor="start")
    s.text(20, 38, w["sf_sub"], size=10, color="muted", anchor="start")
    X0, X1, Y, H = 30, 610, 84, 46
    vx = lambda v: X0 + v * (X1 - X0) / 500
    s.rect(vx(0), Y, vx(400) - vx(0), H, fill="blue_s", stroke="blue", rx=4)
    s.text((vx(0) + vx(400)) / 2, Y + H / 2, w["sf_a"], size=10.5, bold=True, color="blue", valign="middle")
    s.rect(vx(400), Y, vx(500) - vx(400), H, fill="green", stroke="green", rx=4, opacity=0.85)
    s.text((vx(400) + vx(500)) / 2, Y + H / 2, w["sf_b"], size=10.5, bold=True, color="white", valign="middle")
    s.line(vx(400), Y - 10, vx(500), Y - 10, color="green", sw=1.4)
    for x in (vx(400), vx(500)):
        s.line(x, Y - 14, x, Y - 6, color="green", sw=1.4)
    s.text(vx(500), Y - 18, w["sf_mos"], size=10.5, bold=True, color="green", anchor="end")
    s.line(X0, Y + H + 8, X1, Y + H + 8, color="muted")
    for v in range(0, 501, 100):
        s.line(vx(v), Y + H + 4, vx(v), Y + H + 12, color="muted")
        s.text(vx(v), Y + H + 25, nf(L, v), size=10, color="muted")
    s.line(vx(400), Y - 4, vx(400), Y + H + 12, color="fg", sw=1.2, dash="3 3")
    s.text(vx(400) + 4, Y + H + 44, w["sf_be"], size=10.5, bold=True, anchor="end")
    for i, ((t, b), tone) in enumerate(zip(w["sf_days"], ("red", "grey", "green"))):
        s.box(20 + i * 204, 196, 192, 54, b, title=t, tone=tone, size=10.5, title_size=11)
    s.text(320, 276, w["sf_foot"], size=10.5, bold=True, color="green")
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


def ex_store_sens(L):
    """Case: the store's EBIT when visits move ±10% and ±20%: each 10% of visits moves EBIT 50%, and −20% wipes it out."""
    w = W[L]
    s = Svg(640, 296, w["ss_desc"])
    s.text(20, 20, w["ss_t"], size=11, bold=True, anchor="start")
    base, k = 214, 0.56
    vals = [(-20, 0.0), (-10, 63.875), (0, 127.75), (10, 191.625), (20, 255.5)]
    for i, (p, e) in enumerate(vals):
        cx = 62 + i * 88
        c = "blue" if p == 0 else ("red" if p < 0 else "green")
        if e:
            s.rect(cx - 27, base - e * k, 54, e * k, fill=c, stroke=c, rx=2, opacity=0.85)
        else:
            s.line(cx - 27, base, cx + 27, base, color="red", sw=3)
        s.text(cx, base - e * k - 6, nf(L, e, 1), size=10.5, bold=True, color="fg")
        s.text(cx, base + 15, w["ss_x"][i], size=10, color="muted")
        chg = "%+d%%" % (p * 5) if p else w["ss_base"]
        s.text(cx, base + 31, chg.replace("-", "−"), size=10.5, bold=True, color=c)
    s.line(24, base, 450, base, color="muted")
    s.text(237, 276, w["ss_foot"], size=10.5, bold=True, color="blue")
    RX = 478
    s.box(RX, 40, 152, 46, w["ss_c"][1], title=w["ss_c"][0], tone="green", size=10.5, title_size=11)
    s.text(RX + 76, 104, "÷", size=15, bold=True)
    s.box(RX, 112, 152, 46, w["ss_e"][1], title=w["ss_e"][0], tone="blue", size=10.5, title_size=11)
    s.text(RX + 76, 176, "=", size=15, bold=True)
    s.box(RX, 184, 152, 56, w["ss_d"][1], title=w["ss_d"][0], tone="solid_blue", size=10.5, title_size=12.5)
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


def ex_lic_range(L):
    """Case: Starbucks' profit from one site when visits move ±20%, as a range: own store €0 to €255.5k, licensed €102.2k to €153.3k."""
    w = W[L]
    s = Svg(640, 262, w["lr_desc"])
    s.text(20, 20, w["lr_t"], size=11, bold=True, anchor="start")
    X0, X1 = 196, 614
    vx = lambda v: X0 + v * (X1 - X0) / 280
    mid = vx(127.75)
    s.line(mid, 50, mid, 172, color="fg", sw=1.2, dash="3 3")
    s.text(mid, 44, w["lr_mid"], size=10, bold=True)
    for i, ((name, sub, dol), (lo, hi), c) in enumerate(zip(w["lr_rows"], ((0, 255.5), (102.2, 153.3)), ("blue", "orange"))):
        y = 66 + i * 56
        s.text(20, y + 12, name, size=11, bold=True, color=c, anchor="start")
        s.text(20, y + 27, sub, size=10, color="muted", anchor="start")
        s.text(20, y + 42, dol, size=10, bold=True, color=c, anchor="start")
        s.rect(vx(lo), y + 6, vx(hi) - vx(lo), 24, fill=c + "_s", stroke=c, rx=4, sw=1.6)
        s.circle(mid, y + 18, 5, tone="solid_dark")
        s.text(vx(lo), y + 44, w["lr_lo"] % (nf(L, lo, 1) if lo else "0"), size=10, color="red", bold=True,
               anchor="start" if lo == 0 else "end")
        s.text(vx(hi), y + 44, w["lr_hi"] % nf(L, hi, 1), size=10, color="green", bold=True,
               anchor="end" if hi > 200 else "start")
    s.line(X0, 180, X1, 180, color="muted")
    for v in range(0, 251, 50):
        s.line(vx(v), 176, vx(v), 184, color="muted")
        s.text(vx(v), 196, nf(L, v), size=10, color="muted")
    s.box(20, 208, 610, 44, w["lr_box"], tone="grey", size=10.5)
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


def ex_npv_bridge(L):
    """Case: from the cash the roasting line brings to its NPV, as a bridge: €18.5m of cash, minus the cost of waiting, minus the €10m."""
    w = W[L]
    s = Svg(640, 282, w["nw_desc"])
    s.text(20, 20, w["nw_t"], size=11, bold=True, anchor="start")
    base, k, step, bw, x0 = 214, 8.6, 66, 46, 30
    items = [(18.5, "tot", "blue"), (-4.66, "d", "red"), (13.84, "tot", "blue"), (-10.0, "d", "red"), (3.84, "tot", "green")]
    level = 0
    for i, ((v, kind, c), lab) in enumerate(zip(items, w["nw_lab"])):
        x = x0 + i * step
        a, b = (0, v) if kind == "tot" else (level, level + v)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        s.rect(x, top, bw, bot - top, fill=c, stroke=c, rx=2, opacity=0.85 if kind == "tot" else 0.35)
        s.text(x + bw / 2, top - 5, nf(L, v, 2, kind != "tot"), size=10.5, bold=True, color="fg" if kind == "tot" else c)
        s.text(x + bw / 2, base + 14, lab, size=9.5, color="muted")
        if i < len(items) - 1:
            s.line(x + bw, base - level * k, x + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(x0 - 6, base, x0 + 4 * step + bw + 6, base, color="muted")
    rows(s, 372, 28, 258, w["nw_rows"], rh=42, tone="blue", size=10.5)
    s.text(320, 272, w["nw_foot"], size=10.5, bold=True, color="green")
    return s.render()


def ex_irr_rulers(L):
    """Case: the roasting line's room for error on two rulers: the rate can rise from 10% to the 23.3% IRR, the cash can fall 28%."""
    w = W[L]
    s = Svg(640, 272, w["ru_desc"])
    s.text(20, 20, w["ru_t"], size=11, bold=True, anchor="start")
    X0, X1 = 160, 610

    def ruler(y, lo, hi, ticks, fmt, ok, bad, name, sub, good, cut, lg, lc, band, low_bad):
        vx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
        s.text(20, y + 4, name, size=11, bold=True, anchor="start")
        s.text(20, y + 20, sub, size=10, color="muted", anchor="start")
        a, b = sorted((vx(good), vx(cut)))
        s.rect(a, y - 8, b - a, 16, fill="green_s", stroke="green", rx=3)
        s.text((a + b) / 2, y + 4, band, size=10, bold=True, color="green")
        if low_bad:
            s.rect(X0, y - 8, vx(cut) - X0, 16, fill="red_s", stroke="red", rx=3)
            s.text((X0 + vx(cut)) / 2, y + 4, bad, size=10, bold=True, color="red")
        else:
            s.rect(vx(cut), y - 8, X1 - vx(cut), 16, fill="red_s", stroke="red", rx=3)
            s.text((vx(cut) + X1) / 2, y + 4, bad, size=10, bold=True, color="red")
        for t in ticks:
            s.line(vx(t), y + 10, vx(t), y + 15, color="muted")
            s.text(vx(t), y + 27, fmt(t), size=10, color="muted")
        s.circle(vx(good), y, 5.5, tone="solid_green")
        s.circle(vx(cut), y, 5.5, tone="solid_red")
        s.text(vx(good), y - 16, lg, size=10, bold=True, color="green", anchor="end" if vx(good) > vx(cut) else "middle")
        s.text(vx(cut), y - 16, lc, size=10, bold=True, color="red", anchor="start" if vx(good) > vx(cut) else "middle")
        return vx

    pct = lambda t: ("%d%%" % t)
    r = w["ru_rate"]
    ruler(78, 0, 30, range(0, 31, 5), pct, None, r["bad"], r["name"], r["sub"], 10, 23.3, r["lg"], r["lc"], r["band"], False)
    c = w["ru_cash"]
    ruler(160, 50, 110, range(50, 111, 10), pct, None, c["bad"], c["name"], c["sub"], 100, 72.25, c["lg"], c["lc"], c["band"], True)
    s.line(20, 206, 620, 206, color="light", sw=1)
    s.text(20, 228, w["ru_l1"], size=10.5, anchor="start")
    s.text(20, 250, w["ru_l2"], size=10.5, anchor="start")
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


def ex_member(L):
    """Case: one Rewards member over an average life, as a bar of what they spend: product cost, stars, CAC and the value left."""
    w = W[L]
    s = Svg(640, 284, w["md_desc"])
    s.text(20, 20, w["md_t"], size=11, bold=True, anchor="start")
    s.text(20, 38, w["md_sub"], size=10, color="muted", anchor="start")
    X0, Y, H, K = 20, 82, 42, 2.0
    x = X0
    for (lab, v), (f, st, tc) in zip(w["md_segs"], (("red_s", "red", "red"), ("orange_s", "orange", "orange"), ("red", "red", "white"), ("green", "green", "white"))):
        s.rect(x, Y, v * K, H, fill=f, stroke=st, rx=3, opacity=0.85 if tc == "white" else None)
        s.text(x + v * K / 2, Y + H / 2, lab, size=10.5, bold=True, color=tc, valign="middle")
        x += v * K
    a, b = X0 + 120 * K, X0 + 300 * K
    s.line(a, Y - 10, b, Y - 10, color="green", sw=1.4)
    for xx in (a, b):
        s.line(xx, Y - 14, xx, Y - 6, color="green", sw=1.4)
    s.text((a + b) / 2, Y - 18, w["md_ltv"], size=10.5, bold=True, color="green")
    a, b = X0, X0 + 120 * K
    s.line(a, Y + H + 10, b, Y + H + 10, color="red", sw=1.4)
    for xx in (a, b):
        s.line(xx, Y + H + 6, xx, Y + H + 14, color="red", sw=1.4)
    s.text(a, Y + H + 28, w["md_lost"], size=10, bold=True, color="red", anchor="start")
    for i, ((t, bdy), tone) in enumerate(zip(w["md_tiles"], ("green", "blue", "blue"))):
        s.box(20 + i * 204, 166, 192, 54, bdy, title=t, tone=tone, size=10.5, title_size=11)
    s.text(320, 248, w["md_foot"], size=10.5, bold=True, color="green")
    s.text(320, 270, w["md_foot2"], size=10, color="muted")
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


def ex_dollar(L):
    """Case, reported figures: where each dollar of Starbucks' fiscal 2024 sales went, and the margins as what is left at each step."""
    w = W[L]
    s = Svg(640, 282, w["dl_desc"])
    s.text(20, 20, w["dl_t"], size=11, bold=True, anchor="start")
    X0, Y, H, K = 20, 36, 48, 6.0
    segs = [(31, "red_s", "red", "red"), (42, "red", "red", "white"), (8, "red_s", "red", "red"), (4, "red_s", "red", "red"),
            (5, "red_s", "red", "red"), (10, "green", "green", "white")]
    x = X0
    for i, ((v, f, st, tc), lab) in enumerate(zip(segs, w["dl_segs"])):
        s.rect(x, Y, v * K, H, fill=f, stroke=st, rx=2, opacity=0.85 if tc == "white" else None)
        if i in (0, 1, 5):
            s.text(x + v * K / 2, Y + H / 2, lab, size=10.5 if i != 5 else 10, bold=True, color=tc, valign="middle")
        else:
            s.text(x + v * K / 2, Y + H + 14 + (12 if i == 3 else 0), lab, size=9.5, bold=True, color="red")
        x += v * K
    for j, ((lab, start), c) in enumerate(zip(w["dl_nest"], ("blue", "blue", "blue", "green"))):
        y = 124 + j * 26
        xs = X0 + start * K
        s.rect(xs, y, X0 + 100 * K - xs, 18, fill=c + "_s", stroke=c, rx=3)
        s.text(xs - 6, y + 13, lab, size=10.5, bold=True, color=c, anchor="end")
        s.line(xs, Y + H + (0 if j == 0 else 30), xs, y, color=c, sw=0.8, dash="2 2")
    s.text(20, 246, w["dl_foot"], size=10.5, bold=True, color="red", anchor="start")
    s.text(20, 266, w["dl_foot2"], size=10, color="muted", anchor="start")
    return s.render()


def ex_balance(L):
    """Case, reported figures: Starbucks' balance sheet at the end of fiscal 2024; liabilities exceed assets, so ROE is meaningless and ROA reads."""
    w = W[L]
    s = Svg(640, 286, w["bs_desc"])
    s.text(20, 20, w["bs_t"], size=11, bold=True, anchor="start")
    Z, k = 214, 4.3
    s.rect(50, Z - 31.34 * k, 96, 31.34 * k, fill="blue", stroke="blue", rx=2, opacity=0.85)
    s.text(98, Z - 31.34 * k / 2, w["bs_assets"], size=10.5, bold=True, color="white", valign="middle")
    s.rect(186, Z - 38.79 * k, 96, 38.79 * k, fill="orange_s", stroke="orange", rx=2)
    s.text(234, Z - 38.79 * k / 2, w["bs_liab"], size=10.5, bold=True, color="orange", valign="middle")
    s.rect(186, Z, 96, 7.45 * k, fill="red", stroke="red", rx=2, opacity=0.85)
    s.text(234, Z + 7.45 * k / 2, w["bs_eq"], size=10, bold=True, color="white", valign="middle", lh=1.1)
    s.line(30, Z, 300, Z, color="fg", sw=1.2)
    s.line(146, Z - 31.34 * k, 186, Z - 31.34 * k, color="muted", sw=1, dash="3 3")
    s.text(98, Z + 18, w["bs_x"][0], size=10, color="muted")
    s.text(234, Z + 52, w["bs_x"][1], size=10, color="muted")
    s.box(330, 34, 300, 70, w["bs_roe"][1], title=w["bs_roe"][0], tone="red", size=10.5, title_size=11.5)
    s.box(330, 114, 300, 70, w["bs_roa"][1], title=w["bs_roa"][0], tone="green", size=10.5, title_size=11.5)
    s.box(330, 194, 300, 58, w["bs_why"], tone="grey", size=10)
    return s.render()


def ex_oee_losses(L):
    """Case: the roasting line's lost tonnes ranked by cause; recovering half the slow-running loss reaches 80% OEE."""
    w = W[L]
    s = Svg(640, 290, w["ol_desc"])
    s.text(20, 20, w["ol_t"], size=11, bold=True, anchor="start")
    s.box(20, 40, 176, 150, "", tone="green")
    s.text(108, 82, w["ol_big"], size=24, bold=True, color="green")
    s.text(108, 110, w["ol_big2"], size=10.5, bold=True, color="green")
    s.text(108, 132, w["ol_big3"], size=10, color="muted")
    s.text(108, 150, w["ol_big4"], size=10, color="muted")
    s.text(108, 168, w["ol_big5"], size=10, color="muted")
    base, k = 196, 0.104
    s.text(470, 44, w["ol_head"], size=10.5, bold=True, color="red")
    for i, ((lab, why), v) in enumerate(zip(w["ol_cols"], (1350, 1000, 306))):
        cx = 290 + i * 128
        s.rect(cx - 36, base - v * k, 72, v * k, fill="red_s", stroke="red", rx=2)
        s.text(cx, base - v * k - 6, nf(L, v) + " t", size=10.5, bold=True, color="red")
        s.text(cx, base + 15, lab, size=10.5, bold=True)
        s.text(cx, base + 29, why, size=9.5, color="muted")
        if i == 0:
            s.rect(cx - 36, base - 656 * k, 72, 656 * k, fill="green", stroke="green", rx=2, opacity=0.85)
            s.text(cx, base - 656 * k / 2, w["ol_back"][0] + "\n" + w["ol_back"][1], size=10, bold=True, color="white", valign="middle")
    s.line(224, base, 620, base, color="muted")
    s.text(320, 262, w["ol_foot"], size=10.5, bold=True, color="green")
    s.text(320, 280, w["ol_foot2"], size=10, color="muted")
    return s.render()
