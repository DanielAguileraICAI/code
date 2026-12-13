"""Unit 9, international strategy: the framework figures and the Amazon case figures, in English (L="en") or Spanish (L="es").
Case facts are public and rounded; the rupee amounts, per-order figures, margins and the offshoring index are illustrative.
Shared numbers: rupee about 61 per dollar (2014) and 84 (2024); Amazon's 2023 sales by segment 61% North America, 23% International,
16% AWS; income per head 2023 about $82k (US), $12.6k (China), $2.5k (India)."""
from svg import Svg, C, TONES, text_width, wrap
from bilingual.common import rows


def th(L, v):
    """Thousands separator: 16,000 in English, 16.000 in Spanish."""
    t = "{:,}".format(int(round(v)))
    return t.replace(",", ".") if L == "es" else t


def dec(L, v, d=2):
    t = "%.*f" % (d, abs(v))
    return ("−" if v < 0 else "") + (t.replace(".", ",") if L == "es" else t)


def usd(L, bn, sign=False):
    """A dollar amount given in billions: $1.64bn / $120m in English, 1.640 M$ / 120 M$ in Spanish."""
    a = abs(bn)
    if L == "es":
        t = th(L, a * 1000) + " M$"
    elif a < 1:
        t = "$%dm" % round(a * 1000)
    else:
        t = "$" + ("%.2f" % a).rstrip("0").rstrip(".") + "bn"
    return ("−" if bn < 0 else ("+" if sign and bn > 0 else "")) + t


def inr(L, v, sign=False):
    """Rupees: ₹105 in English, 105 ₹ in Spanish."""
    t = th(L, abs(v))
    t = t + " ₹" if L == "es" else "₹" + t
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t


W = {"en": {}, "es": {}}

# ====================================================================== 9.1 motives and risks
W["en"].update(
    mf_why="Why go abroad", mf_risk="What can go wrong, and the fix",
    mf_mot=[("Grow beyond home", "a saturated home market; fixed costs spread over more units"),
            ("Optimise location", "each activity where performance, cost or risk is best"),
            ("Spread risk", "less dependence on one economy and one currency"),
            ("Learn", "reverse innovation: ideas designed abroad come home"),
            ("The rivals' clock", "enter before a rival takes the market, or follow customers")],
    mf_rsk=[("Political", "unrest, arbitrary rules, expropriation → diversify, local partners and coalitions"),
            ("Economic", "piracy and counterfeits → protect intellectual property, control the channel"),
            ("Currency", "sales in a falling currency → costs in that currency, forward hedges"),
            ("Management", "culture, language, income, channels → local managers with real decision rights")],
    mf_dec="Go where the motives are large and the risks can be managed",
    mf_push="motives push, risks hold back",
    mf_fx="**Currency:** value at home = local sales ÷ exchange rate; spend in the currency you earn",
    mf_off="**Offshoring:** true cost = quote abroad + transport, coordination, stock, IP, wage inflation",
    mf_desc="Description: left, five motives to go abroad in green boxes; right, four families of risk in red boxes, each with its fix; both "
            "feed the decision in the centre; at the bottom, the two calculations: currency translation and the true cost of offshoring.",
    # case: motives
    em_h1="Motive", em_h2="Amazon in India: the evidence, with its number",
    em_rows=[("Growth beyond home", "about **1.4 billion** people and hundreds of millions of new internet users, with online shopping still "
                                    "a small slice of retail"),
             ("Spread fixed costs", "the same technology platform, catalogue software and AWS cloud serve **one more** very large market"),
             ("Optimise location", "software development centres in Bangalore and Hyderabad, where Amazon opened its **largest building** "
                                   "worldwide in 2019"),
             ("The rivals' clock", "Walmart paid **$16bn** for 77% of Flipkart, the local leader, in 2018: waiting meant leaving India to a rival"),
             ("The commitment", "Bezos pledged $2bn in 2014 and $3bn more in 2016: **$5bn** to build Amazon India")],
    em_so="Growth, scale and a rival's clock justify the bet. Spreading risk is missing on purpose: India adds risk to Amazon, "
          "it does not spread it (N of ADDING, 9.5.1).",
    em_desc="Description: five rows, each a motive with Amazon's evidence for India: 1.4 billion people, one platform serving one more market, "
            "engineering centres in Bangalore and Hyderabad, Walmart paying 16 billion dollars for Flipkart in 2018, and the 5 billion dollars "
            "Amazon pledged; a conclusion box below.",
    # case: risks
    er_h=["Risk", "What happened to Amazon", "The fix"],
    er_rows=[("Political", "India, February 2019: new rules bar marketplaces from selling goods of sellers they part-own; Amazon pulls "
                           "products and cuts its stakes in its largest sellers",
              "a marketplace of independent Indian sellers; coalitions with small traders and local shops"),
             ("Economic", "fakes sold by third-party sellers erode trust in a marketplace, a known problem of online retail in China",
              "Brand Registry (2017) and seller checks; genuine imported goods as its selling point in China"),
             ("Currency", "the rupee fell from about ₹61 to about ₹84 per dollar between 2014 and 2024",
              "costs in rupees (staff, delivery, sellers): a natural hedge; worked on the next slide"),
             ("Management", "China was run much like the US store, with key decisions taken in Seattle",
              "India: a local team with room to adapt payments, languages and delivery")],
    er_desc="Description: four rows, one per family of risk; for each, what happened to Amazon in India or China and the fix: the 2019 Indian "
            "rules, fakes on marketplaces, the fall of the rupee from about 61 to 84 per dollar, and decisions taken in Seattle.",
    # case: currency
    ec_t="Amazon India's sales: ₹100bn a year (illustrative), in dollars",
    ec_y1="2014", ec_y2="2024", ec_rate="₹%d per $", ec_same="same customers,\nsame rupees",
    ec_r=[("Sales in dollars", "100 / 61 = **$1.64bn** → 100 / 84 = **$1.19bn**"),
          ("Costs in rupees (₹90bn)", "90 / 84 = $1.07bn: profit **+$120m**"),
          ("Costs fixed in dollars ($1.48bn)", "1.19 − 1.48 = **−$290m**: a loss"),
          ("So", "spend in the currency you earn: a **natural hedge**")],
    ec_desc="Description: two bars of the same 100 billion rupees of yearly sales in dollars, 1.64 billion at 61 rupees per dollar in 2014 and "
            "1.19 billion at 84 in 2024, minus 27 percent; right, the profit with costs in rupees and with costs fixed in dollars.",
    # case: offshoring
    eo_cols=["Seattle\nhour", "Quote in\nIndia", "Coordination,\ntravel", "Time zones,\nslower reply", "Attrition,\ntraining",
             "IP and\nsecurity", "Wage rises\n(2 years)", "True\ncost"],
    eo_vis="Visible saving: 100 → 40 = 60%.", eo_real="Real saving after hidden costs: 100 → 70 = 30%.",
    eo_desc="Description: a waterfall for one engineering hour, index Seattle = 100: the quote in India is 40, then coordination and travel "
            "plus 8, time zones plus 6, attrition and training plus 6, IP and security plus 3, wage rises plus 7, true cost 70.",
)

# ====================================================================== 9.2 the matrix
W["en"].update(
    mx_x="Pressure for local adaptation", mx_y="Pressure for cost reduction", lo="Low", hi="High",
    mx_cells={"tl": ("Global standardisation", "one standard product, scale and the cheapest locations; decided at the centre", "blue"),
              "tr": ("Transnational", "each activity where it works best, some central, some local; learning flows both ways", "green"),
              "bl": ("International", "the parent's product and know-how taken abroad with little change, run from headquarters", "orange"),
              "br": ("Multidomestic", "each country adapts products, prices and channels and decides for itself", "purple")},
    mx_cost_t="Cost pressure is high when", mx_cost="the product is close to a commodity; rivals have low-cost plants; buyers compare on "
                                                     "price; tariffs or transport weigh",
    mx_loc_t="Adaptation pressure is high when", mx_loc="tastes and needs differ; standards, infrastructure and channels differ; "
                                                        "host governments ask for local content",
    mx_desc="Description: the internationalisation matrix, pressure for cost reduction against pressure for local adaptation: global "
            "standardisation top left, transnational top right, international bottom left, multidomestic bottom right; right, what raises each pressure.",
    # case: placing China and India
    cm_cn="China", cm_in="India",
    cm_cn_t="Amazon China, 2004–19", cm_cn_s="answered as international", cm_in_s="answered as transnational",
    cm_box=[("China: both pressures high", "Cost: free listings on Taobao, price wars. Adaptation: chat with sellers, payment held until "
                                            "delivery, shopping as entertainment. **Answer:** a US-style store run from Seattle. **Result:** "
                                            "share under 1%, marketplace closed in 2019.", "red"),
            ("India: both pressures high", "Cost: price-sensitive buyers, Flipkart's discounts. Adaptation: cash on delivery, many languages, "
                                           "a law that allows only a marketplace. **Answer:** global platform, local store. **Result:** "
                                           "one of the two leaders.", "green")],
    cm_desc="Description: the matrix with China and India both placed in the transnational quadrant; a red arrow shows that Amazon answered "
            "China from the international quadrant, a green mark that it answered India as a transnational; right, the evidence for each country.",
    # case: industry reading
    ci_a="A. Supply structure: global", ci_a_items=["a few giant platforms: Amazon, Alibaba, JD.com, Walmart with Flipkart",
                                                   "software, data and logistics have large scale economies",
                                                   "the same technology can serve any country"],
    ci_b="B. Market accessibility: local", ci_b_items=["rules on foreign ownership, data and payments differ by country",
                                                      "habits differ: cash on delivery, chat with sellers, languages",
                                                      "a delivery network must be built in each country"],
    ci_scale_l="Multidomestic industry", ci_scale_r="Global industry",
    ci_ex_l="food, law firms", ci_ex_r="aircraft, chips",
    ci_mid="online retail", ci_mid_s="platform global, store local → transnational",
    ci_desc="Description: two panels; A, the supply structure of online retail is global, a few giant platforms with scale economies; B, market "
            "accessibility is local, with different rules, habits and delivery; below, a scale from multidomestic to global with online retail in between.",
    # case: the split
    cs_h=["Activity (value chain)", "Standardise globally", "Adapt locally", "Amazon India"],
    cs_rows=[("Technology platform", 0.06, "the same catalogue, search and site software"),
             ("Fulfilment systems", 0.14, "Amazon's warehouse software and standards"),
             ("Brand and guarantee", 0.22, "the A-to-z Guarantee; Prime from 2016 at an Indian price"),
             ("Business model", 0.72, "by law a marketplace of Indian sellers, no own stock"),
             ("Delivery network", 0.82, "own delivery plus local shops as pick-up points (2015)"),
             ("Language", 0.88, "Hindi from 2018, four more Indian languages in 2020"),
             ("Payments", 0.94, "cash on delivery; Amazon Pay over UPI")],
    cs_so="Transnational is not the middle on every row: it is both ends at once, chosen activity by activity.",
    cs_desc="Description: seven value-chain activities of Amazon India with a dot between standardise globally and adapt locally: technology "
            "platform, fulfilment systems and brand standardised; business model, delivery network, language and payments adapted, with the evidence for each.",
)

# ====================================================================== 9.3 entry modes
W["en"].update(
    en_steps=[("Export", "sell from home, directly or through agents", "little control, little at risk"),
              ("Licence or franchise", "a local firm uses the brand or know-how for a fee", "fast, cheap; control only by contract"),
              ("Alliance or joint venture", "a partner brings local knowledge, permits, network", "shared cost, risk and control"),
              ("Own subsidiary", "greenfield (built) or acquisition (bought)", "full control, the most at risk")],
    en_y="Ownership and control", en_x="Investment and risk",
    en_crit_t="Compare the modes on", en_crit=["control", "commitment", "speed", "local know-how", "risk"], en_crit_plus="+ investment and payback",
    en_desc="Description: four entry modes as a rising staircase, export, licence or franchise, alliance or joint venture and own subsidiary, "
            "each with what it gives and what it costs; ownership and control rise upwards, investment and risk to the right; below, the criteria to compare them.",
    # case: ladder applied
    ea_moves=["cross-border sales of imported goods to Chinese shoppers, kept after 2019",
              "a store on Alibaba's Tmall (2015), a contract with a rival platform; it does not license its own store",
              "India: a joint venture with Catamaran Ventures owned Cloudtail, for years its largest seller (ended 2022)",
              "built: Amazon.in (2013)\nbought: Joyo.com, China (2004), Souq.com, Gulf (2017)"],
    ea_note="One rung per country, not one for the firm: Amazon bought where speed and local know-how mattered, built where the law "
            "shaped the model, and does not license its own store.",
    ea_desc="Description: the entry-mode staircase filled with Amazon's moves: cross-border sales to China, a store on Tmall, a joint venture in "
            "India that owned its largest seller, Amazon.in built from scratch, and Joyo.com and Souq.com bought.",
    # case: compare
    eb_cols=["Control", "Commitment", "Speed", "Know-how", "Risk"], eb_verdict="Verdict",
    eb_lv={"h": "High", "m": "Medium", "l": "Low"},
    eb_rows=[("China, 2004", "bought Joyo.com", "hmhhm", "red", "fast, but run with the US model: right mode, wrong strategy (9.2.1)"),
             ("India, 2013", "built Amazon.in", "hhlmh", "green", "the law set the model; slow, but control kept: a leader"),
             ("Gulf, 2017", "bought Souq.com", "hhhhm", "green", "speed and local know-how; Amazon.ae (2019), then Saudi Arabia and Egypt")],
    eb_note="Control, commitment and risk rise together; speed and local know-how decide between modes with similar control.",
    eb_desc="Description: Amazon's three entries rated high, medium or low on control, commitment, speed, local know-how and risk, with a verdict: "
            "China bought but run with the US model, India built under the law, the Gulf bought and extended.",
    # case: payback
    ep_t="Cumulative profit on India's $5bn at $10bn of sales a year (illustrative)",
    ep_years="years after the investment", ep_inv="investment pledged: $5bn",
    ep_l5="5% margin: +$0.5bn a year", ep_l2="2% margin: +$0.2bn a year", ep_pb="payback: 10 years",
    ep_r=[("Investment pledged", "$2bn (2014) + $3bn (2016) = **$5bn**"), ("To pay back in 10 years", "5 / 10 = **$0.5bn** of profit a year"),
          ("At a 5% margin", "0.5 / 0.05 = **$10bn** of sales a year"), ("At a 2% margin", "0.5 / 0.02 = **$25bn**: two and a half times"),
          ("So", "judge the mode on **payback**, not on sales")],
    ep_desc="Description: cumulative profit over ten years after investing 5 billion dollars, with 10 billion dollars of yearly sales: at a 5 percent "
            "margin it reaches zero in year 10, at 2 percent it is still minus 3 billion; right, the payback calculation.",
)

# ====================================================================== 9.4 CAGE
W["en"].update(
    cg_rows=[("C", "Cultural", "different languages, religions, social norms; weak ties and little trust",
              "language content (media), national identity (food), trust-driven purchases"),
             ("A", "Administrative", "no shared trade bloc, currency or legal system; hostile or weak institutions",
              "what states see as strategic: energy, telecoms, data and platforms"),
             ("G", "Geographic", "remoteness, no common border, weak transport links, size, time zones",
              "low value per kilo, fragile or perishable goods, services delivered on site"),
             ("E", "Economic", "different incomes, cost and quality of resources, infrastructure",
              "income-driven demand; but cost arbitrage seeks this distance")],
    cg_h=["Distance", "Grows with", "Hurts most"],
    cg_pair="Always for a pair: from the home country to the host",
    cg_desc="Description: the four CAGE distances as rows, cultural, administrative, geographic and economic; for each, what makes it grow and "
            "the industries it hurts most; at the top, the reminder that distance is measured for a pair of countries.",
    # case: scoring the pairs
    cc_cols=["US → India", "US → China"], cc_lv={"h": "High", "m": "Medium", "l": "Low"},
    cc_rows=[("C", "Cultural", [("h", "22 official languages; little trust in paying online"), ("h", "another language; shopping by chatting and browsing")]),
             ("A", "Administrative", [("h", "foreign firms may run only a marketplace; rules tightened 2019"),
                                      ("h", "internet rules, local champions, US–China tensions")]),
             ("G", "Geographic", [("m", "12½ to 13½ hours' time gap with Seattle; vast, weak roads, vague addresses"),
                                  ("m", "far from Seattle, but goods made locally")]),
             ("E", "Economic", [("h", "income per head about 1/30 of the US; few credit cards"),
                                ("m", "income about 1/6 of the US; rivals' mobile pay and delivery")])],
    cc_bite="For online retail the rules (A) and shopping habits (C) bite hardest; E decides price and payment.",
    cc_desc="Description: CAGE scores from the US to India and to China, coloured low, medium or high with evidence: India high on cultural, "
            "administrative and economic distance and medium on geographic; China high on cultural and administrative, medium on the others.",
    # case: economic distance worked
    ce_t="Income per head, 2023 (approx., $ thousand)",
    ce_bars=[("US", 82, "blue"), ("China", 12.6, "purple"), ("India", 2.5, "orange")],
    ce_r=[("Income per head a day", "US 82,000 / 365 = **$225**; India **$6.85**"), ("A $20 purchase", "US **0.09** days of income; India **2.9**"),
          ("Ratio", "about **33 times** heavier in India"), ("So", "adapt **basket, price and payment**")],
    ce_desc="Description: bars of income per head in 2023, about 82 thousand dollars in the US, 12.6 in China and 2.5 in India; right, the same "
            "20-dollar purchase is 0.09 days of income in the US and 2.9 days in India, about 33 times heavier.",
    # case: closing each distance
    cf_h=["Distance", "In India", "What Amazon changed"],
    cf_rows=[("C", "Cultural", "many languages; first-time online buyers who distrust paying in advance",
              "a Hindi site (2018) and four more Indian languages (2020); assisted-shopping points"),
             ("A", "Administrative", "foreign firms may run only a marketplace; rules tightened in 2019",
              "a marketplace of Indian sellers; stakes in sellers cut to comply"),
             ("G", "Geographic", "a vast country, weak roads, incomplete addresses, small towns",
              "its own delivery network, plus local shops as delivery and pick-up points"),
             ("E", "Economic", "low incomes, few credit cards, small baskets",
              "cash on delivery, Amazon Pay over UPI, cheaper ranges")],
    cf_desc="Description: the four CAGE distances in India and what Amazon changed to close each: languages for culture, a marketplace for "
            "the rules, its own delivery network and local shops for geography, cash on delivery and UPI for economics.",
)

# ====================================================================== 9.5 ADDING
W["en"].update(
    ad_eq=[("Value =", None), ("Volume", "blue"), ("× (", None), ("WTP", "green"), ("−", None), ("Cost", "orange"), (")", None),
           ("± risk", "red"), ("+ knowledge", "purple")],
    ad_h=["Letter", "Moves", "The test that proves it"],
    ad_rows=[("A", "Adding volume", "Volume", "blue", "each extra unit earns a positive margin"),
             ("D", "Decreasing costs", "Cost", "orange", "the cost per unit falls: scale, scope, location"),
             ("D", "Differentiating", "WTP", "green", "a premium or share gain (brand, local fit)"),
             ("I", "Improving industry attractiveness", "Margin", "fg", "less rivalry, more bargaining power"),
             ("N", "Normalising risk", "Risk", "red", "profits less volatile across countries"),
             ("G", "Generating knowledge", "Future", "purple", "ideas learned abroad used elsewhere")],
    ad_desc="Description: the value equation, value equals volume times willingness to pay minus cost, plus or minus risk and knowledge; below, "
            "the six ADDING letters, the term each one moves and the test that proves it.",
    # case: scorecard
    as_h=["Letter", "Amazon India", "Amazon China (to 2019)"], as_lab=["volume", "cost", "WTP", "industry", "risk", "learning"],
    as_rows=[("A", "blue", 4, "hundreds of millions of new buyers on the same platform", 1, "share under 1%"),
             ("D", "orange", 2, "platform shared; delivery and cash built from scratch", 1, "no scale against Alibaba and JD.com"),
             ("D", "green", 4, "trust: genuine goods, reliable delivery, Prime", 2, "genuine imported goods: the part that survived"),
             ("I", "fg", 2, "a fight with Flipkart and Reliance; heavy discounts", 1, "two giants set prices and terms"),
             ("N", "red", 2, "adds regulatory risk; a small part of group sales", 1, "adds risk"),
             ("G", "purple", 4, "lessons on cash, languages, cheap delivery; engineers", 2, "Chinese sellers on its stores abroad")],
    as_desc="Description: the ADDING scorecard from 1 to 5 for Amazon India and Amazon China up to 2019, with evidence: India strong on adding "
            "volume, differentiating and knowledge, weak on industry and risk; China weak on almost every letter.",
    # case: per order
    ao_t="One order on an Indian marketplace (illustrative ₹)",
    ao_today="today: ₹500 basket,\ncash on delivery", ao_after="₹700 basket, prepaid,\ndenser routes",
    ao_rev="revenue", ao_cost="cost",
    ao_r=[("Today", "105 − 115 = **−₹10** an order"), ("10 million orders a month", "10m × −10 = **−₹100m**: volume adds loss"),
          ("Bigger basket (₹700)", "15% × 700 + 30 = **₹135** of revenue"), ("Prepaid, denser routes", "70 + 15 + 10 = **₹95** of cost"),
          ("So", "**+₹40** an order: value comes from the margin")],
    ao_desc="Description: revenue and cost per order: today 105 against 115 rupees, minus 10; with a 700-rupee basket, prepaid payment and denser "
            "routes, 135 against 95, plus 40; right, the calculation.",
    # case: China activity by activity
    ak_h=["Amazon in China", "ADDING reading", "2019 decision"],
    ak_rows=[("Domestic marketplace", "A: share under 1%. I: two giants set prices. No D on cost.", "closed", "red"),
             ("Imported goods sold across the border", "D: genuine foreign goods that Chinese shoppers trust", "kept", "green"),
             ("Chinese sellers on its stores abroad", "A: volume and choice for its other marketplaces", "kept", "green"),
             ("AWS cloud", "A separate business with its own customers", "kept", "green")],
    ak_so="ADDING can be run per activity: closing the one that destroyed value kept the ones that created it.",
    ak_desc="Description: four Amazon activities in China with their ADDING reading and the 2019 decision: domestic marketplace closed; imported "
            "goods sold across the border, Chinese sellers on its stores abroad and AWS kept.",
)

# ====================================================================== 9.6 regional, RATs and CATs
W["en"].update(
    rg_rings=["Home\ncountry", "Home region", "Other regions"],
    rg_note="Most large firms make most of their sales in their home region; truly global firms are rare.",
    rg_bloc="trade blocs shrink distance inside a region",
    rg_rats="RATs: what the firm takes abroad", rg_cats="CATs: what the firm gets abroad",
    rg_r=["Relevant?", "Appropriable?", "Transferable?"], rg_c=["Complementary?", "Appropriable?", "Transferable?"],
    rg_fail=[("fails relevant", "adapt it, or stay away"), ("fails appropriable", "protect it by ownership or contract"),
             ("fails transferable", "rebuild it locally, and budget for it")],
    rg_desc="Description: left, three circles of distance, home country, home region and other regions, with most sales in the home region; "
            "right, the RATs test for what a firm takes abroad and the CATs test for what it gets abroad, and what to do when a test fails.",
    # case: regional first
    rr_t="Amazon's net sales by segment, 2023 (rounded)",
    rr_seg=[("North America", 61, "blue"), ("International", 23, "orange"), ("AWS", 16, "purple")],
    rr_tl="Entering markets: rich and close first", rr_rich="rich, close on income and rules", rr_em="emerging, far on every distance",
    rr_ev=[("1998", "UK, Germany", "b"), ("2000", "France, Japan", "b"), ("2004", "China (Joyo.com)", "o"), ("2010–11", "Italy, Spain", "b"),
           ("2013", "India", "o"), ("2017", "Gulf (Souq.com)", "o"), ("2020–21", "Saudi Arabia, Egypt", "o")],
    rr_desc="Description: left, Amazon's 2023 net sales by segment, about 61 percent North America, 23 International and 16 AWS; right, a timeline "
            "of market entries: the UK and Germany 1998, France and Japan 2000, China 2004, Italy and Spain 2010 to 2011, India 2013, the Gulf 2017, "
            "Saudi Arabia and Egypt 2020 to 2021.",
    # case: RATs
    rt_h="RATs: what Amazon takes abroad", rt_cols=["Relevant?", "Appropriable?", "Transferable?"], rt_act="Action",
    rt_mk={"yes": "yes", "part": "partly", "no": "no"},
    rt_rows=[("Technology platform", "catalogue, search, site software", ["yes", "yes", "yes"], "use it as it is in every country", "blue"),
             ("Fulfilment know-how", "the systems travel; warehouses do not", ["yes", "yes", "part"], "rebuild the network locally", "orange"),
             ("Trust and Prime", "genuine goods, on time, A-to-z", ["yes", "yes", "yes"], "keep it; price Prime locally", "blue"),
             ("The US store and payments", "a clean catalogue, paid by card", ["no", "yes", "yes"], "adapt: India did, China did not", "red")],
    rt_desc="Description: the RATs test for four Amazon capabilities: technology platform passes all three; fulfilment know-how is only partly "
            "transferable; trust and Prime pass; the US store design and card payments fail relevant in India and China.",
    # case: CATs
    ct_h="CATs: what Amazon got abroad", ct_cols=["Complementary?", "Appropriable?", "Transferable?"], ct_out="Outcome",
    ct_rows=[("Souq.com, bought 2017", "customers, sellers, Arabic site, local delivery", ["yes", "yes", "yes"],
              "became Amazon.ae (2019); model taken to Saudi Arabia and Egypt", "green"),
             ("Indian joint venture", "Cloudtail: a big seller holding stock", ["yes", "no", "no"],
              "control shared and capped by the 2019 rules; ended in 2022", "red"),
             ("Store on Tmall, 2015", "Alibaba's shoppers and traffic", ["yes", "no", "no"],
              "customers and data stay with Alibaba: a sales channel only", "red")],
    ct_desc="Description: the CATs test for three things Amazon obtained abroad: Souq.com passes all three tests; the Indian joint venture and the "
            "Tmall store are complementary but fail appropriable and transferable.",
)


# ====================================================================== Spanish
W["es"].update(
    # ---- 9.1
    mf_why="Por qué salir fuera", mf_risk="Qué puede salir mal, y la solución",
    mf_mot=[("Crecer fuera de casa", "mercado nacional saturado; costes fijos repartidos en más unidades"),
            ("Optimizar la ubicación", "cada actividad donde mejor funciona: desempeño, coste, riesgo"),
            ("Repartir el riesgo", "menos dependencia de una sola economía y una sola moneda"),
            ("Aprender", "innovación inversa: ideas diseñadas fuera vuelven a casa"),
            ("El reloj de los rivales", "entrar antes que un rival, o seguir a los clientes")],
    mf_rsk=[("Político", "disturbios, reglas arbitrarias, expropiación → diversificar, socios locales y coaliciones"),
            ("Económico", "piratería y falsificaciones → proteger la propiedad intelectual, controlar el canal"),
            ("De divisa", "ventas en una moneda que cae → costes en esa moneda, coberturas a plazo"),
            ("De gestión", "cultura, idioma, renta, canales → directivos locales con poder real de decisión")],
    mf_dec="Ir donde los motivos son grandes y los riesgos, gestionables",
    mf_push="los motivos empujan, los riesgos frenan",
    mf_fx="**Divisa:** valor en casa = ventas locales ÷ tipo de cambio; gastar en la moneda en que se ingresa",
    mf_off="**Deslocalización:** coste real = oferta exterior + transporte, coordinación, stock, PI, subida salarial",
    mf_desc="Descripción: a la izquierda, cinco motivos para salir fuera en recuadros verdes; a la derecha, cuatro familias de riesgo en rojo, "
            "cada una con su solución; ambos alimentan la decisión del centro; abajo, los dos cálculos: la conversión de divisa y el coste real "
            "de deslocalizar.",
    em_h1="Motivo", em_h2="Amazon en la India: la evidencia, con su cifra",
    em_rows=[("Crecer fuera de casa", "unos **1.400 millones** de habitantes y cientos de millones de nuevos internautas; la compra online, "
                                      "aún una parte pequeña del comercio"),
             ("Repartir costes fijos", "la misma plataforma tecnológica, el software de catálogo y la nube AWS sirven a **un mercado más**, "
                                       "y muy grande"),
             ("Optimizar la ubicación", "centros de desarrollo de software en Bangalore y Hyderabad, donde Amazon abrió en 2019 su **mayor "
                                        "edificio** del mundo"),
             ("El reloj de los rivales", "Walmart pagó **16.000 M$** por el 77% de Flipkart, el líder local, en 2018: esperar era dejar "
                                         "la India a un rival"),
             ("El compromiso", "Bezos comprometió 2.000 M$ en 2014 y 3.000 M$ más en 2016: **5.000 M$** para construir "
                               "Amazon India")],
    em_so="El crecimiento, la escala y el reloj de un rival justifican la apuesta. Falta a propósito repartir el riesgo: la India añade "
          "riesgo a Amazon, no lo reparte (la N de ADDING, 9.5.1).",
    em_desc="Descripción: cinco filas, cada una un motivo con la evidencia de Amazon en la India: 1.400 millones de habitantes, una plataforma "
            "que sirve a un mercado más, centros de ingeniería en Bangalore y Hyderabad, los 16.000 millones de dólares que pagó Walmart por "
            "Flipkart en 2018 y los 5.000 millones comprometidos por Amazon; debajo, una conclusión.",
    er_h=["Riesgo", "Qué le pasó a Amazon", "La solución"],
    er_rows=[("Político", "India, febrero de 2019: nuevas normas impiden vender productos de vendedores participados por el marketplace; "
                          "Amazon retira productos y reduce su participación en sus mayores vendedores",
              "marketplace de vendedores indios independientes; alianzas con pequeños comercios"),
             ("Económico", "las falsificaciones de vendedores externos minan la confianza en un marketplace, un problema conocido del "
                           "comercio online en China",
              "Brand Registry (2017) y control de vendedores; en China, importados auténticos como argumento"),
             ("De divisa", "la rupia pasó de unas 61 a unas 84 por dólar entre 2014 y 2024",
              "costes en rupias (plantilla, reparto, vendedores): cobertura natural; ver la siguiente"),
             ("De gestión", "China se gestionó casi como la tienda de EE. UU., con las decisiones clave tomadas en Seattle",
              "India: un equipo local con margen para adaptar pagos, idiomas y reparto")],
    er_desc="Descripción: cuatro filas, una por familia de riesgo; en cada una, qué le pasó a Amazon en la India o en China y la solución: "
            "las normas indias de 2019, las falsificaciones en los marketplaces, la caída de la rupia de unas 61 a 84 por dólar y las "
            "decisiones tomadas en Seattle.",
    ec_t="Ventas de Amazon India: 100.000 M₹ al año (ilustrativo), en dólares",
    ec_y1="2014", ec_y2="2024", ec_rate="%d ₹ por $", ec_same="mismos clientes,\nmismas rupias",
    ec_r=[("Ventas en dólares", "100.000 / 61 = **1.640 M$** → 100.000 / 84 = **1.190 M$**"),
          ("Costes en rupias (90.000 M₹)", "90.000 / 84 = 1.070 M$: beneficio **+120 M$**"),
          ("Costes fijados en dólares (1.480 M$)", "1.190 − 1.480 = **−290 M$**: pérdidas"),
          ("Por tanto", "gastar en la moneda en que se ingresa: **cobertura natural**")],
    ec_desc="Descripción: dos barras con las mismas ventas anuales de 100.000 millones de rupias en dólares: 1.640 millones a 61 rupias por "
            "dólar en 2014 y 1.190 millones a 84 en 2024, un 27 por ciento menos; a la derecha, el beneficio con costes en rupias y con costes "
            "fijados en dólares.",
    eo_cols=["Hora en\nSeattle", "Oferta en\nla India", "Coordinación,\nviajes", "Husos\nhorarios", "Rotación,\nformación",
             "PI y\nseguridad", "Subida de\nsalarios\n(2 años)", "Coste\nreal"],
    eo_vis="Ahorro visible: 100 → 40 = 60%.", eo_real="Ahorro real tras los costes ocultos: 100 → 70 = 30%.",
    eo_desc="Descripción: una cascada para una hora de ingeniería, índice Seattle = 100: la oferta en la India es 40; después coordinación y "
            "viajes más 8, husos horarios más 6, rotación y formación más 6, propiedad intelectual y seguridad más 3, subida de salarios más 7; "
            "coste real 70.",
    # ---- 9.2
    mx_x="Presión por adaptación local", mx_y="Presión por reducir costes", lo="Baja", hi="Alta",
    mx_cells={"tl": ("Estandarización global", "un producto estándar, escala y las localizaciones más baratas; se decide en el centro", "blue"),
              "tr": ("Transnacional", "cada actividad donde mejor funciona, unas centrales y otras locales; el aprendizaje fluye en los dos "
                                      "sentidos", "green"),
              "bl": ("Internacional", "el producto y el saber hacer de la matriz llevados fuera con pocos cambios, dirigidos desde la sede",
                     "orange"),
              "br": ("Multidoméstica", "cada país adapta productos, precios y canales y decide por sí mismo", "purple")},
    mx_cost_t="La presión por costes es alta cuando", mx_cost="el producto se acerca a una commodity; los rivales tienen plantas de bajo "
                                                          "coste; los clientes comparan precios; pesan aranceles o transporte",
    mx_loc_t="La presión por adaptación es alta cuando", mx_loc="difieren gustos y necesidades; difieren normas, infraestructuras y "
                                                               "canales; los gobiernos exigen contenido local",
    mx_desc="Descripción: la matriz de internacionalización, presión por reducir costes frente a presión por adaptación local: "
            "estandarización global arriba a la izquierda, transnacional arriba a la derecha, internacional abajo a la izquierda y "
            "multidoméstica abajo a la derecha; a la derecha, qué eleva cada presión.",
    cm_cn="China", cm_in="India",
    cm_cn_t="Amazon China, 2004–19", cm_cn_s="respuesta: internacional", cm_in_s="respuesta: transnacional",
    cm_box=[("China: las dos presiones altas", "Coste: publicar gratis en Taobao, guerras de precios. Adaptación: chat con los vendedores, "
                                               "pago retenido hasta la entrega, la compra como entretenimiento. **Respuesta:** una tienda "
                                               "al estilo de EE. UU. dirigida desde Seattle. **Resultado:** cuota inferior al 1%, "
                                               "marketplace cerrado en 2019.", "red"),
            ("India: las dos presiones altas", "Coste: clientes sensibles al precio, descuentos de Flipkart. Adaptación: pago contra "
                                               "reembolso, muchos idiomas, una ley que solo permite un marketplace. **Respuesta:** "
                                               "plataforma global, tienda local. **Resultado:** uno de los dos líderes.", "green")],
    cm_desc="Descripción: la matriz con China y la India situadas en el cuadrante transnacional; una flecha roja muestra que Amazon respondió "
            "a China desde el cuadrante internacional y una marca verde que respondió a la India como transnacional; a la derecha, la "
            "evidencia de cada país.",
    ci_a="A. Estructura de la oferta: global", ci_a_items=["unas pocas plataformas gigantes: Amazon, Alibaba, JD.com, Walmart con Flipkart",
                                                        "el software, los datos y la logística tienen grandes economías de escala",
                                                        "la misma tecnología sirve a cualquier país"],
    ci_b="B. Accesibilidad de los mercados: local", ci_b_items=["las normas sobre propiedad extranjera, datos y pagos cambian de un país a otro",
                                                             "los hábitos cambian: pago contra reembolso, chat con vendedores, idiomas",
                                                             "la red de reparto hay que construirla en cada país"],
    ci_scale_l="Industria multidoméstica", ci_scale_r="Industria global",
    ci_ex_l="alimentación, abogados", ci_ex_r="aviones, chips",
    ci_mid="comercio online", ci_mid_s="plataforma global, tienda local → transnacional",
    ci_desc="Descripción: dos paneles; A, la estructura de la oferta del comercio online es global, con pocas plataformas gigantes y economías "
            "de escala; B, la accesibilidad de los mercados es local, con normas, hábitos y reparto distintos; debajo, una escala de "
            "multidoméstica a global con el comercio online en medio.",
    cs_h=["Actividad (cadena de valor)", "Estandarizar global", "Adaptar local", "Amazon India"],
    cs_rows=[("Plataforma tecnológica", 0.06, "el mismo software de catálogo, búsqueda y web"),
             ("Sistemas logísticos", 0.14, "el software y los estándares de almacén de Amazon"),
             ("Marca y garantía", 0.22, "la garantía de la A a la Z; Prime desde 2016 a precio indio"),
             ("Modelo de negocio", 0.72, "por ley, un marketplace de vendedores indios, sin stock propio"),
             ("Red de reparto", 0.82, "reparto propio y tiendas de barrio como puntos de recogida (2015)"),
             ("Idioma", 0.88, "hindi desde 2018 y otros cuatro idiomas indios en 2020"),
             ("Pagos", 0.94, "pago contra reembolso; Amazon Pay sobre UPI")],
    cs_so="Transnacional no es el medio en cada fila: son ambos extremos, elegidos actividad a actividad.",
    cs_desc="Descripción: siete actividades de la cadena de valor de Amazon India con un punto entre estandarizar global y adaptar local: "
            "plataforma tecnológica, sistemas logísticos y marca estandarizados; modelo de negocio, red de reparto, idioma y pagos adaptados, "
            "con la evidencia de cada uno.",
    # ---- 9.3
    en_steps=[("Exportación", "vender desde casa, directamente o con agentes", "poco control, poco en riesgo"),
              ("Licencia o franquicia", "un socio local paga por usar la marca o el método", "rápida, barata, control por contrato"),
              ("Alianza o empresa mixta", "un socio aporta conocimiento local, permisos y red", "coste, riesgo y control compartidos"),
              ("Filial propia", "desde cero (greenfield) o por adquisición", "control total, lo máximo en riesgo")],
    en_y="Propiedad y control", en_x="Inversión y riesgo",
    en_crit_t="Comparar los modos en", en_crit=["control", "compromiso", "ritmo", "saber local", "riesgo"],
    en_crit_plus="+ inversión y plazo de recuperación",
    en_desc="Descripción: los cuatro modos de entrada como una escalera ascendente, exportación, licencia o franquicia, alianza o empresa "
            "mixta y filial propia, cada uno con lo que aporta y lo que cuesta; la propiedad y el control suben hacia arriba, la inversión y "
            "el riesgo hacia la derecha; arriba, los criterios para compararlos.",
    ea_moves=["ventas transfronterizas de productos importados a compradores chinos, mantenidas tras 2019",
              "una tienda en Tmall, de Alibaba (2015): un contrato con una plataforma rival; no licencia su tienda",
              "India: empresa mixta con Catamaran Ventures, dueña de Cloudtail, su mayor vendedor durante años (fin en 2022)",
              "creada: Amazon.in (2013)\ncompradas: Joyo.com, China (2004), Souq.com, Golfo (2017)"],
    ea_note="Un peldaño por país, no uno para toda la empresa: Amazon compró donde importaban la rapidez y el conocimiento local, "
            "construyó donde la ley marcaba el modelo y no licencia su propia tienda.",
    ea_desc="Descripción: la escalera de modos de entrada con los movimientos de Amazon: ventas transfronterizas a China, una tienda en "
            "Tmall, una empresa mixta en la India dueña de su mayor vendedor, Amazon.in creada desde cero y Joyo.com y Souq.com compradas.",
    eb_cols=["Control", "Compromiso", "Ritmo", "Saber local", "Riesgo"], eb_verdict="Veredicto",
    eb_lv={"h": "Alto", "m": "Medio", "l": "Bajo"},
    eb_rows=[("China, 2004", "compró Joyo.com", "hmhhm", "red", "rápida, pero gestionada con el modelo de EE. UU.: buen modo, mala estrategia (9.2.1)"),
             ("India, 2013", "creó Amazon.in", "hhlmh", "green", "la ley fijó el modelo; lenta, pero con control: un líder"),
             ("Golfo, 2017", "compró Souq.com", "hhhhm", "green", "ritmo y saber local; Amazon.ae (2019), después Arabia Saudí y Egipto")],
    eb_note="Control, compromiso y riesgo suben juntos; el ritmo y el saber local deciden entre modos con un control parecido.",
    eb_desc="Descripción: las tres entradas de Amazon valoradas alto, medio o bajo en control, compromiso, ritmo, saber local y riesgo, con "
            "un veredicto: China comprada pero gestionada con el modelo de EE. UU., la India creada bajo la ley, el Golfo comprado y ampliado.",
    ep_t="Beneficio acumulado sobre los 5.000 M$ de la India con 10.000 M$ de ventas al año (ilustrativo)",
    ep_years="años tras la inversión", ep_inv="inversión: 5.000 M$",
    ep_l5="margen del 5%: +500 M$ al año", ep_l2="margen del 2%: +200 M$ al año", ep_pb="recuperación: 10 años",
    ep_r=[("Inversión comprometida", "2.000 (2014) + 3.000 (2016) = **5.000 M$**"),
          ("Recuperarla en 10 años", "5.000 / 10 = **500 M$** de beneficio al año"),
          ("Con un margen del 5%", "500 / 0,05 = **10.000 M$** de ventas al año"),
          ("Con un margen del 2%", "500 / 0,02 = **25.000 M$**: dos veces y media"),
          ("Por tanto", "juzgar el modo por su **plazo de recuperación**")],
    ep_desc="Descripción: beneficio acumulado durante diez años tras invertir 5.000 millones de dólares, con 10.000 millones de ventas al "
            "año: con un margen del 5 por ciento llega a cero en el año 10; con el 2 por ciento sigue en menos 3.000 millones; a la derecha, "
            "el cálculo del plazo de recuperación.",
    # ---- 9.4
    cg_rows=[("C", "Cultural", "idiomas, religiones y normas sociales distintos; pocos lazos y poca confianza",
              "contenido lingüístico (medios), identidad nacional (alimentación), compras que dependen de la confianza"),
             ("A", "Administrativa", "sin bloque comercial, moneda ni sistema jurídico comunes; instituciones hostiles o débiles",
              "lo que los Estados ven como estratégico: energía, telecomunicaciones, datos y plataformas"),
             ("G", "Geográfica", "lejanía, sin frontera común, malas conexiones de transporte, tamaño, husos horarios",
              "poco valor por kilo, productos frágiles o perecederos, servicios prestados in situ"),
             ("E", "Económica", "rentas, coste y calidad de los recursos, infraestructuras distintos",
              "demanda que depende de la renta; pero el arbitraje de costes busca esta distancia")],
    cg_h=["Distancia", "Crece con", "Más perjudica a"],
    cg_pair="Siempre para un par: del país de origen al de destino",
    cg_desc="Descripción: las cuatro distancias de CAGE en filas, cultural, administrativa, geográfica y económica; en cada una, qué la "
            "hace crecer y las industrias a las que más perjudica; arriba, el recordatorio de que la distancia se mide para un par de países.",
    cc_cols=["EE. UU. → India", "EE. UU. → China"], cc_lv={"h": "Alta", "m": "Media", "l": "Baja"},
    cc_rows=[("C", "Cultural", [("h", "22 lenguas oficiales; poca confianza en pagar online"), ("h", "otro idioma; se compra chateando y navegando")]),
             ("A", "Administrativa", [("h", "las empresas extranjeras solo pueden operar un marketplace; normas endurecidas en 2019"),
                                      ("h", "normas de internet, campeones locales, tensiones EE. UU.–China")]),
             ("G", "Geográfica", [("m", "12,5 a 13,5 h de diferencia horaria con Seattle; país enorme, malas carreteras, direcciones imprecisas"),
                                  ("m", "lejos de Seattle, pero los productos se fabrican allí")]),
             ("E", "Económica", [("h", "renta por habitante de 1/30 de la de EE. UU.; pocas tarjetas de crédito"),
                                 ("m", "renta de 1/6 de la de EE. UU.; pago móvil y reparto de los rivales")])],
    cc_bite="En el comercio online pesan más las normas (A) y los hábitos (C); E decide precio y pago.",
    cc_desc="Descripción: puntuación CAGE de EE. UU. a la India y a China, coloreada baja, media o alta con evidencia: la India alta en "
            "distancia cultural, administrativa y económica y media en la geográfica; China alta en la cultural y la administrativa y media "
            "en las demás.",
    ce_t="Renta por habitante, 2023 (aprox., miles de $)",
    ce_bars=[("EE. UU.", 82, "blue"), ("China", 12.6, "purple"), ("India", 2.5, "orange")],
    ce_r=[("Renta por habitante al día", "EE. UU. 82.000 / 365 = **225 $**; India **6,85 $**"),
          ("Una compra de 20 $", "EE. UU. **0,09** días de renta; India **2,9**"),
          ("Proporción", "unas **33 veces** más pesada en la India"), ("Por tanto", "adaptar **cesta, precio y forma de pago**")],
    ce_desc="Descripción: barras de renta por habitante en 2023, unos 82.000 dólares en EE. UU., 12.600 en China y 2.500 en la India; a la "
            "derecha, la misma compra de 20 dólares supone 0,09 días de renta en EE. UU. y 2,9 días en la India, unas 33 veces más.",
    cf_h=["Distancia", "En la India", "Qué cambió Amazon"],
    cf_rows=[("C", "Cultural", "muchos idiomas; compradores primerizos que desconfían de pagar por adelantado",
              "una web en hindi (2018) y otros cuatro idiomas indios (2020); puntos de compra asistida"),
             ("A", "Administrativa", "las empresas extranjeras solo pueden operar un marketplace; normas endurecidas en 2019",
              "un marketplace de vendedores indios; participaciones en vendedores reducidas para cumplir"),
             ("G", "Geográfica", "un país enorme, malas carreteras, direcciones incompletas, pueblos pequeños",
              "su propia red de reparto y tiendas de barrio como puntos de entrega y recogida"),
             ("E", "Económica", "rentas bajas, pocas tarjetas de crédito, cestas pequeñas",
              "pago contra reembolso, Amazon Pay sobre UPI, gamas más baratas")],
    cf_desc="Descripción: las cuatro distancias CAGE en la India y lo que cambió Amazon para acortar cada una: idiomas para la cultural, un "
            "marketplace para las normas, su propia red de reparto y tiendas de barrio para la geográfica, pago contra reembolso y UPI para "
            "la económica.",
    # ---- 9.5
    ad_eq=[("Valor =", None), ("Volumen", "blue"), ("× (", None), ("DAP", "green"), ("−", None), ("Coste", "orange"), (")", None),
           ("± riesgo", "red"), ("+ conocimiento", "purple")],
    ad_h=["Letra", "Mueve", "La prueba que la demuestra"],
    ad_rows=[("A", "Aumentar el volumen", "Volumen", "blue", "cada unidad extra deja un margen positivo"),
             ("D", "Disminuir costes", "Coste", "orange", "baja el coste por unidad (escala, ubicación)"),
             ("D", "Diferenciar", "DAP", "green", "sobreprecio o más cuota (marca, ajuste local)"),
             ("I", "Mejorar el atractivo de la industria", "Margen", "fg", "menos rivalidad, más poder de negociación"),
             ("N", "Normalizar el riesgo", "Riesgo", "red", "beneficios menos volátiles entre países"),
             ("G", "Generar conocimiento", "Futuro", "purple", "lo aprendido fuera se usa en otros países")],
    ad_desc="Descripción: la ecuación del valor, valor igual a volumen por disposición a pagar menos coste, más o menos riesgo y "
            "conocimiento; debajo, las seis letras de ADDING, el término que mueve cada una y la prueba que la demuestra.",
    as_h=["Letra", "Amazon India", "Amazon China (hasta 2019)"],
    as_lab=["volumen", "coste", "DAP", "industria", "riesgo", "aprendizaje"],
    as_rows=[("A", "blue", 4, "cientos de millones de nuevos compradores", 1, "cuota inferior al 1%"),
             ("D", "orange", 2, "plataforma compartida; reparto y cobro desde cero", 1, "sin escala frente a Alibaba y JD.com"),
             ("D", "green", 4, "confianza: auténticos, entrega fiable, Prime", 2, "importados auténticos: la parte que sobrevivió"),
             ("I", "fg", 2, "pelea con Flipkart y Reliance; descuentos", 1, "dos gigantes fijan precios y condiciones"),
             ("N", "red", 2, "añade riesgo regulatorio; poco peso en el grupo", 1, "añade riesgo"),
             ("G", "purple", 4, "lecciones de efectivo, idiomas y reparto barato", 2, "vendedores chinos en sus tiendas de fuera")],
    as_desc="Descripción: la ficha ADDING de 1 a 5 para Amazon India y para Amazon China hasta 2019, con evidencia: la India fuerte en "
            "aumentar el volumen, diferenciar y conocimiento, débil en industria y riesgo; China débil en casi todas las letras.",
    ao_t="Un pedido en un marketplace indio (₹, ilustrativo)",
    ao_today="hoy: cesta de 500 ₹,\ncontra reembolso", ao_after="cesta de 700 ₹, prepago,\nrutas más densas",
    ao_rev="ingreso", ao_cost="coste",
    ao_r=[("Hoy", "105 − 115 = **−10 ₹** por pedido"), ("10 millones de pedidos al mes", "10 M × −10 = **−100 M₹**: más pérdidas"),
          ("Cesta mayor (700 ₹)", "15% × 700 + 30 = **135 ₹** de ingreso"), ("Prepago, rutas más densas", "70 + 15 + 10 = **95 ₹** de coste"),
          ("Por tanto", "**+40 ₹** por pedido: el valor sale del margen")],
    ao_desc="Descripción: ingreso y coste por pedido: hoy 105 frente a 115 rupias, menos 10; con una cesta de 700 rupias, prepago y rutas "
            "más densas, 135 frente a 95, más 40; a la derecha, el cálculo.",
    ak_h=["Amazon en China", "Lectura ADDING", "Decisión de 2019"],
    ak_rows=[("Marketplace nacional", "A: cuota inferior al 1%. I: dos gigantes fijan los precios. Sin D en coste.", "cerrado", "red"),
             ("Importados vendidos desde el extranjero", "D: productos extranjeros auténticos en los que confían los compradores chinos",
              "mantenido", "green"),
             ("Vendedores chinos en sus tiendas de fuera", "A: volumen y surtido para sus otros marketplaces", "mantenido", "green"),
             ("Nube AWS", "Un negocio aparte con sus propios clientes", "mantenido", "green")],
    ak_so="ADDING por actividad: cerró la que destruía valor y mantuvo las que lo creaban.",
    ak_desc="Descripción: cuatro actividades de Amazon en China con su lectura ADDING y la decisión de 2019: marketplace nacional cerrado; "
            "importados vendidos desde el extranjero, vendedores chinos en sus tiendas de fuera y AWS mantenidos.",
    # ---- 9.6
    rg_rings=["País de\norigen", "Región de origen", "Otras regiones"],
    rg_note="La mayoría de las grandes empresas vende sobre todo en su región de origen; las de verdad globales son pocas.",
    rg_bloc="los bloques comerciales acercan la región",
    rg_rats="RATs: lo que la empresa lleva fuera", rg_cats="CATs: lo que la empresa obtiene fuera",
    rg_r=["¿Relevante?", "¿Apropiable?", "¿Transferible?"], rg_c=["¿Complementario?", "¿Apropiable?", "¿Transferible?"],
    rg_fail=[("no es relevante", "adaptarlo o no entrar"), ("no es apropiable", "protegerlo con propiedad o contrato"),
             ("no es transferible", "reconstruirlo allí y presupuestarlo")],
    rg_desc="Descripción: a la izquierda, tres círculos de distancia, país de origen, región de origen y otras regiones, con la mayoría de "
            "las ventas en la región de origen; a la derecha, el test RATs para lo que la empresa lleva fuera y el test CATs para lo que obtiene "
            "fuera, y qué hacer cuando falla uno.",
    rr_t="Ventas de Amazon por segmento, 2023",
    rr_seg=[("Norteamérica", 61, "blue"), ("Internacional", 23, "orange"), ("AWS", 16, "purple")],
    rr_tl="Entradas: ricos y cercanos primero", rr_rich="ricos, cercanos en renta y normas", rr_em="emergentes, lejanos en todas las distancias",
    rr_ev=[("1998", "Reino Unido, Alemania", "b"), ("2000", "Francia, Japón", "b"), ("2004", "China (Joyo.com)", "o"),
           ("2010–11", "Italia, España", "b"), ("2013", "India", "o"), ("2017", "Golfo (Souq.com)", "o"), ("2020–21", "Arabia Saudí, Egipto", "o")],
    rr_desc="Descripción: a la izquierda, las ventas netas de Amazon en 2023 por segmento, en torno al 61 por ciento Norteamérica, 23 "
            "Internacional y 16 AWS; a la derecha, la cronología de entradas: Reino Unido y Alemania en 1998, Francia y Japón en 2000, China en "
            "2004, Italia y España en 2010 y 2011, la India en 2013, el Golfo en 2017, Arabia Saudí y Egipto en 2020 y 2021.",
    rt_h="RATs: lo que lleva fuera", rt_cols=["¿Relevante?", "¿Apropiable?", "¿Transferible?"], rt_act="Acción",
    rt_mk={"yes": "sí", "part": "en parte", "no": "no"},
    rt_rows=[("Plataforma tecnológica", "catálogo, búsqueda, software de la web", ["yes", "yes", "yes"], "usarla tal cual en todos los países", "blue"),
             ("Saber hacer logístico", "viajan los sistemas, no los almacenes", ["yes", "yes", "part"], "reconstruir la red en cada país", "orange"),
             ("Confianza y Prime", "auténtico, a tiempo, garantía A a Z", ["yes", "yes", "yes"], "mantenerla; dar a Prime un precio local", "blue"),
             ("La tienda de EE. UU. y sus pagos", "catálogo limpio, pago con tarjeta", ["no", "yes", "yes"], "adaptar: la India lo hizo, China no", "red")],
    rt_desc="Descripción: el test RATs para cuatro capacidades de Amazon: la plataforma tecnológica supera los tres; el saber hacer logístico "
            "solo es transferible en parte; la confianza y Prime lo superan; el diseño de la tienda de EE. UU. y el pago con tarjeta no son "
            "relevantes en la India ni en China.",
    ct_h="CATs: lo obtenido fuera", ct_cols=["¿Complementario?", "¿Apropiable?", "¿Transferible?"], ct_out="Resultado",
    ct_rows=[("Souq.com, comprada en 2017", "clientes, vendedores, web en árabe, reparto local", ["yes", "yes", "yes"],
              "pasó a ser Amazon.ae (2019); modelo llevado a Arabia Saudí y Egipto", "green"),
             ("Empresa mixta en la India", "Cloudtail: un gran vendedor con stock", ["yes", "no", "no"],
              "control compartido y limitado por las normas de 2019; terminó en 2022", "red"),
             ("Tienda en Tmall, 2015", "los compradores y el tráfico de Alibaba", ["yes", "no", "no"],
              "clientes y datos se quedan en Alibaba: solo un canal de venta", "red")],
    ct_desc="Descripción: el test CATs para tres cosas que Amazon obtuvo fuera: Souq.com supera los tres; la empresa mixta india y la tienda "
            "en Tmall son complementarias, pero no son apropiables ni transferibles.",
)


# ====================================================================== drawing helpers
def _box(s, x, y, w, h, text="", tone="grey", size=12, bold=False, title=None, title_size=None, align="middle", pad=8, **kw):
    """s.box with the text wrapped 10% narrower: the browser's fallback font runs wider than text_width() estimates."""
    lines = lambda t, sz, b: "\n".join(wrap(t, (w - 2 * pad) * 0.9, sz, b)) if t else t
    return s.box(x, y, w, h, lines(text, size, bold), tone=tone, size=size, bold=bold,
                 title=lines(title, title_size or size, True), title_size=title_size, align=align, pad=pad, **kw)


def _quad(s, w, x, y, gw, gh, text=True, size=9.8):
    """The internationalisation matrix: four quadrants, axes and ticks. Returns the cell geometry."""
    gap = 4
    cw, ch = (gw - gap) / 2, (gh - gap) / 2
    pos = {"tl": (x, y), "tr": (x + cw + gap, y), "bl": (x, y + ch + gap), "br": (x + cw + gap, y + ch + gap)}
    for k, (cx, cy) in pos.items():
        t, txt, tone = w["mx_cells"][k]
        if text:
            _box(s, cx, cy, cw, ch, txt, tone=tone, title=t, size=size, title_size=size + 1)
        else:
            f, st, _ = TONES[tone]
            s.rect(cx, cy, cw, ch, fill=f, stroke=st, rx=7)
            s.text(cx + 8, cy + 16, t, size=10, bold=True, color=tone, anchor="start")
    s.text(x + cw / 2, y + gh + 15, w["lo"], size=10, color="muted")
    s.text(x + cw + gap + cw / 2, y + gh + 15, w["hi"], size=10, color="muted")
    s.text(x - 8, y + ch / 2, w["hi"], size=10, color="muted", anchor="end", valign="middle")
    s.text(x - 8, y + ch + gap + ch / 2, w["lo"], size=10, color="muted", anchor="end", valign="middle")
    s.arrow(x, y + gh + 26, x + gw, y + gh + 26, color="muted", sw=1.2)
    s.text(x + gw / 2, y + gh + 41, w["mx_x"], size=10.5, bold=True)
    s.arrow(x - 44, y + gh, x - 44, y, color="muted", sw=1.2)
    s.vtext(x - 52, y + gh / 2, w["mx_y"], size=10.5)
    return pos, cw, ch


def _stairs(s, w, texts, x0=54, y0=246, dx=136, dy=66, bw=170, bh=60, tones=None, size=9.5):
    """The entry-mode staircase: four rising boxes; texts[i] goes under each title."""
    out = []
    for i, (t, *_rest) in enumerate(w["en_steps"]):
        x, y = x0 + i * dx, y0 - i * dy
        tone = tones[i] if tones else "blue"
        _box(s, x, y, bw, bh, texts[i], tone=tone, title=t, size=size, title_size=10.5)
        out.append((x, y))
    return out


def _yes(s, x, y, m, w, key="rt_mk"):
    tone = {"yes": "green", "no": "red", "part": "orange"}[m]
    s.pill(x, y, w[key][m], tone=tone, size=10, anchor="middle")


# ====================================================================== 9.1 figures
def fig_motives_frame(L):
    """The framework: motives on the left, risks with their fix on the right, the two calculations below."""
    w = W[L]
    s = Svg(640, 336, w["mf_desc"])
    s.text(107, 16, w["mf_why"], size=11.5, bold=True, color="green")
    s.text(533, 16, w["mf_risk"], size=11.5, bold=True, color="red")
    for i, (t, d) in enumerate(w["mf_mot"]):
        y = 26 + i * 50
        _box(s, 14, y, 186, 45, d, tone="green", title=t, size=9.5, title_size=10.5, align="start")
        s.line(200, y + 22, 214, y + 22, color="green", sw=1.4)
    for i, (t, d) in enumerate(w["mf_rsk"]):
        y = 26 + i * 62
        _box(s, 440, y, 186, 57, d, tone="red", title=t, size=9.5, title_size=10.5, align="start")
        s.line(426, y + 28, 440, y + 28, color="red", sw=1.4)
    s.line(214, 48, 214, 248, color="green", sw=1.4)
    s.line(426, 54, 426, 240, color="red", sw=1.4)
    _box(s, 246, 110, 148, 74, w["mf_dec"], tone="solid_blue", size=10.5, bold=True)
    s.arrow(214, 147, 245, 147, color="green", sw=1.6)
    s.arrow(426, 147, 395, 147, color="red", sw=1.6)
    s.text(320, 204, w["mf_push"], size=10, color="muted", italic=True)
    s.line(14, 278, 626, 278, color="light")
    _box(s, 14, 284, 300, 48, w["mf_fx"], tone="grey", size=10, align="start", pad=10)
    _box(s, 326, 284, 300, 48, w["mf_off"], tone="grey", size=10, align="start", pad=10)
    return s.render()


def ex_motives(L):
    """Case: Amazon's motives for India, each with its evidence and number."""
    w = W[L]
    s = Svg(640, 322, w["em_desc"])
    s.text(14, 18, w["em_h1"], size=10.5, bold=True, color="green", anchor="start")
    s.text(170, 18, w["em_h2"], size=10.5, bold=True, color="muted", anchor="start")
    for i, (m, ev) in enumerate(w["em_rows"]):
        y = 28 + i * 48
        _box(s, 14, y, 148, 44, m, tone="green", bold=True, size=10.5)
        _box(s, 170, y, 456, 44, ev, tone="white", size=10, align="start", pad=14)
    _box(s, 14, 270, 612, 46, w["em_so"], tone="blue", size=10.5, align="start", pad=12)
    return s.render()


def ex_risks(L):
    """Case: the four families of risk, what each did to Amazon, and the fix."""
    w = W[L]
    s = Svg(640, 314, w["er_desc"])
    for x, t, c in [(14, w["er_h"][0], "red"), (128, w["er_h"][1], "muted"), (440, w["er_h"][2], "green")]:
        s.text(x, 18, t, size=10.5, bold=True, color=c, anchor="start")
    for i, (r, what, fix) in enumerate(w["er_rows"]):
        y = 28 + i * 71
        _box(s, 14, y, 106, 64, r, tone="solid_red", bold=True, size=10.5)
        _box(s, 128, y, 304, 64, what, tone="white", size=9.8, align="start", pad=13)
        _box(s, 440, y, 186, 64, fix, tone="green", size=9.8, align="start", pad=13)
    return s.render()


def ex_currency(L):
    """Case: the same rupee sales translated at about 61 and 84 rupees per dollar; costs in rupees against costs in dollars."""
    w = W[L]
    s = Svg(640, 300, w["ec_desc"])
    s.text(20, 18, w["ec_t"], size=11, bold=True, anchor="start")
    base, k = 236, 100
    v1, v2 = 100 / 61, 100 / 84
    for i, (lab, rate, v, tone) in enumerate([(w["ec_y1"], 61, v1, "blue"), (w["ec_y2"], 84, v2, "orange")]):
        x = 40 + i * 110
        s.rect(x, base - v * k, 58, v * k, fill=C[tone], stroke=C[tone], rx=2, opacity=0.85)
        s.text(x + 29, base - v * k - 6, usd(L, round(v, 2)), size=11, bold=True)
        s.text(x + 29, base + 15, lab, size=10.5, bold=True)
        s.text(x + 29, base + 29, w["ec_rate"] % rate, size=10, color="muted")
    s.line(24, base, 300, base, color="muted")
    s.arrow(102, base - v1 * k + 4, 146, base - v2 * k - 2, color="red", sw=1.5, curve=-14)
    s.text(128, base - v1 * k - 2, "−27%", size=12, bold=True, color="red")
    s.text(214, base - 70, w["ec_same"], size=9.5, color="muted", anchor="start", italic=True)
    rows(s, 316, 30, 312, w["ec_r"], rh=50, size=10)
    return s.render()


def ex_offshore(L):
    """Case: offshoring an engineering hour to India, a waterfall from the quote to the true cost (index, Seattle = 100)."""
    w = W[L]
    s = Svg(640, 286, w["eo_desc"])
    base, sc, slot, x0, bw = 232, 1.75, 75, 26, 50
    y = lambda v: base - v * sc
    vals = [(0, 100, C["muted"], "100"), (0, 40, C["blue"], "40"), (40, 48, C["red"], "+8"), (48, 54, C["red"], "+6"),
            (54, 60, C["red"], "+6"), (60, 63, C["red"], "+3"), (63, 70, C["red"], "+7"), (0, 70, C["orange"], "70")]
    for i, (lo, hi, c, val) in enumerate(vals):
        x = x0 + i * slot
        s.rect(x, y(hi), bw, (hi - lo) * sc, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + bw / 2, y(hi) - 6, val, size=11, bold=True, color="red" if val.startswith("+") else "fg")
        if 1 <= i <= 6:
            s.line(x + bw, y(hi), x + slot, y(hi), color="muted", dash="3 2")
        for j, ln in enumerate(w["eo_cols"][i].split("\n")):
            s.text(x + bw / 2, base + 15 + j * 12, ln, size=9.5, color="muted")
    s.line(x0 - 6, base, x0 + 7 * slot + bw + 6, base, color="muted")
    s.text(176, 24, w["eo_vis"], size=11, color="blue", bold=True, anchor="start")
    s.text(176, 40, w["eo_real"], size=11, color="orange", bold=True, anchor="start")
    return s.render()


# ====================================================================== 9.2 figures
def fig_matrix_frame(L):
    """The framework: cost pressure × local adaptation, four strategies, and what raises each pressure."""
    w = W[L]
    s = Svg(640, 318, w["mx_desc"])
    _quad(s, w, 96, 12, 330, 250)
    _box(s, 444, 12, 182, 122, w["mx_cost"], tone="blue", title=w["mx_cost_t"], size=10, align="start", pad=10)
    _box(s, 444, 140, 182, 122, w["mx_loc"], tone="orange", title=w["mx_loc_t"], size=10, align="start", pad=10)
    return s.render()


def ex_matrix(L):
    """Case: China and India placed on the matrix, and the strategy Amazon followed in each."""
    w = W[L]
    s = Svg(640, 318, w["cm_desc"])
    pos, cw, ch = _quad(s, w, 84, 12, 272, 250, text=False)
    tx, ty = pos["tr"]
    bx, by = pos["bl"]
    cn, ind = (tx + cw * 0.28, ty + ch * 0.38), (tx + cw * 0.74, ty + ch * 0.6)
    s.circle(cn[0], cn[1], 7, tone="solid_red")
    s.text(cn[0] + 11, cn[1] + 4, w["cm_cn"], size=10.5, bold=True, color="red", anchor="start")
    s.circle(ind[0], ind[1], 7, tone="solid_green")
    s.text(ind[0] - 11, ind[1] + 4, w["cm_in"], size=10.5, bold=True, color="green", anchor="end")
    s.text(tx + cw - 6, ind[1] + 24, w["cm_in_s"], size=9, color="green", anchor="end")
    px, py = bx + cw / 2, by + ch * 0.62
    s.pill(px, py - 10, w["cm_cn_t"], tone="red", size=9.5, anchor="middle")
    s.text(px, py + 22, w["cm_cn_s"], size=9, color="red")
    s.arrow(px + 30, py - 12, cn[0] - 6, cn[1] + 8, color="red", sw=1.4, dash="4 3", curve=-20)
    for i, (t, txt, tone) in enumerate(w["cm_box"]):
        _box(s, 372, 12 + i * 128, 254, 122, txt, tone=tone, title=t, size=9.5, title_size=10.5, align="start", pad=10)
    return s.render()


def ex_industry(L):
    """Case: is online retail a global or a multidomestic industry? Supply structure against market accessibility."""
    w = W[L]
    s = Svg(640, 300, w["ci_desc"])
    for x, t, items, tone in [(14, w["ci_a"], w["ci_a_items"], "blue"), (326, w["ci_b"], w["ci_b_items"], "orange")]:
        f, st, _ = TONES[tone]
        s.rect(x, 12, 300, 160, fill=f, stroke=st, rx=7)
        s.text(x + 12, 34, t, size=11, bold=True, color=tone, anchor="start")
        for j, it in enumerate(items):
            s.circle(x + 18, 60 + j * 38, 3.5, tone="solid_" + tone)
            _box(s, x + 26, 46 + j * 38, 262, 30, it, tone="none", size=10, align="start", pad=10)
    y = 218
    s.line(80, y, 560, y, color="muted", sw=2)
    for xx in (80, 560):
        s.line(xx, y - 6, xx, y + 6, color="muted", sw=2)
    s.text(80, y + 22, w["ci_scale_l"], size=10.5, bold=True, color="orange")
    s.text(80, y + 36, w["ci_ex_l"], size=9.5, color="muted")
    s.text(560, y + 22, w["ci_scale_r"], size=10.5, bold=True, color="blue")
    s.text(560, y + 36, w["ci_ex_r"], size=9.5, color="muted")
    s.circle(320, y, 8, tone="solid_green")
    s.text(320, y + 26, w["ci_mid"], size=11, bold=True, color="green")
    s.text(320, y + 42, w["ci_mid_s"], size=10, bold=True, color="green")
    s.arrow(164, 174, 308, y - 9, color="blue", sw=1.2, dash="3 3")
    s.arrow(476, 174, 332, y - 9, color="orange", sw=1.2, dash="3 3")
    return s.render()


def ex_split(L):
    """Case: Amazon India's transnational split, activity by activity."""
    w = W[L]
    s = Svg(640, 300, w["cs_desc"])
    TX0, TX1 = 176, 384
    h = w["cs_h"]
    s.text(14, 20, h[0], size=10.5, anchor="start", bold=True, color="muted")
    s.text(TX0, 20, h[1], size=10.5, anchor="start", bold=True, color="blue")
    s.text(TX1, 20, h[2], size=10.5, anchor="end", bold=True, color="orange")
    s.text(400, 20, h[3], size=10.5, anchor="start", bold=True, color="muted")
    for i, (act, p, ev) in enumerate(w["cs_rows"]):
        y = 30 + i * 34
        s.rect(10, y, 620, 30, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(18, y + 15, act, size=10.5, anchor="start", bold=True, valign="middle")
        s.line(TX0, y + 15, TX1, y + 15, color="line", sw=1.4)
        for xx in (TX0, TX1):
            s.line(xx, y + 10, xx, y + 20, color="line", sw=1.2)
        cx = TX0 + p * (TX1 - TX0)
        s.circle(cx, y + 15, 6.5, fill=C["blue"] if p < 0.4 else C["orange"], stroke="#ffffff", sw=1.5)
        _box(s, 396, y, 230, 30, ev, tone="none", size=9.5, align="start", pad=4)
    s.text(320, 288, w["cs_so"], size=10.5, color="green", bold=True)
    return s.render()


# ====================================================================== 9.3 figures
def fig_entry_frame(L):
    """The framework: the entry-mode ladder, with what each rung gives and costs, and the criteria to compare them."""
    w = W[L]
    s = Svg(640, 338, w["en_desc"])
    texts = ["%s; **%s**" % (a, b) for _, a, b in w["en_steps"]]
    _stairs(s, w, texts, tones=["grey", "blue", "purple", "green"], y0=248, bh=64, dy=67)
    s.arrow(36, 312, 36, 30, color="muted", sw=1.2)
    s.vtext(24, 170, w["en_y"], size=10.5)
    s.arrow(54, 318, 630, 318, color="muted", sw=1.2)
    s.text(342, 334, w["en_x"], size=10.5, bold=True)
    s.text(60, 18, w["en_crit_t"], size=10.5, bold=True, anchor="start", color="muted")
    x = 60
    for c in w["en_crit"]:
        x += s.pill(x, 26, c, tone="white", size=10) + 6
    s.text(60, 66, w["en_crit_plus"], size=10.5, bold=True, color="orange", anchor="start")
    return s.render()


def ex_entry_ladder(L):
    """Case: the same staircase filled with Amazon's moves."""
    w = W[L]
    s = Svg(640, 338, w["ea_desc"])
    _stairs(s, w, w["ea_moves"], tones=["grey", "blue", "purple", "green"], bh=68, y0=242, dy=70)
    _box(s, 54, 14, 330, 66, w["ea_note"], tone="white", size=10, align="start", pad=10)
    s.arrow(36, 312, 36, 24, color="muted", sw=1.2)
    s.vtext(24, 170, w["en_y"], size=10.5)
    s.arrow(54, 318, 630, 318, color="muted", sw=1.2)
    s.text(342, 334, w["en_x"], size=10.5, bold=True)
    return s.render()


def ex_entry_compare(L):
    """Case: Amazon's three entries rated on the criteria, with a verdict for each."""
    w = W[L]
    s = Svg(640, 250, w["eb_desc"])
    x0, cw, gap = 146, 62, 4
    for k, c in enumerate(w["eb_cols"]):
        s.text(x0 + k * (cw + gap) + cw / 2, 22, c, size=10, bold=True, color="muted")
    s.text(556, 22, w["eb_verdict"], size=10, bold=True, color="muted")
    tone_of = {"h": "solid_blue", "m": "blue", "l": "white"}
    for i, (c, m, rates, vt, verdict) in enumerate(w["eb_rows"]):
        y = 32 + i * 66
        _box(s, 14, y, 126, 60, m, tone="grey", title=c, size=10, title_size=11.5)
        for k, r in enumerate(rates):
            _box(s, x0 + k * (cw + gap), y, cw, 60, w["eb_lv"][r], tone=tone_of[r], size=10.5, bold=r == "h")
        _box(s, 478, y, 152, 60, verdict, tone=vt, size=9.5, align="start", pad=11)
    s.text(14, 240, w["eb_note"], size=9.5, anchor="start", color="muted", italic=True)
    return s.render()


def ex_payback(L):
    """Case: India's $5bn pledge, cumulative profit at 5% and 2% margins on $10bn of yearly sales (illustrative)."""
    w = W[L]
    s = Svg(640, 290, w["ep_desc"])
    s.text(14, 16, w["ep_t"], size=11, bold=True, anchor="start")
    X0, X1 = 64, 330
    per = (X1 - X0) / 10
    Y = lambda v: 140 - v * 20
    s.line(X0, 34, X0, 246, color="muted", sw=1.2)
    s.line(X0, Y(0), X1, Y(0), color="muted", sw=1.2)
    for v in (5, 0, -5):
        s.line(X0 - 4, Y(v), X0, Y(v), color="muted")
        s.text(X0 - 7, Y(v), usd(L, v, sign=True) if v else "0", size=9.5, anchor="end", valign="middle", color="muted")
    for k in range(0, 11, 2):
        s.text(X0 + k * per, 260, str(k), size=10, color="muted")
    s.text((X0 + X1) / 2, 276, w["ep_years"], size=10, color="muted")
    s.line(X0, Y(-5), X1, Y(0), color="green", sw=2.4)
    s.line(X0, Y(-5), X1, Y(-3), color="red", sw=2.4)
    s.circle(X0, Y(-5), 4.5, tone="solid_dark")
    s.text(X0 + 112, Y(-5) - 2, w["ep_inv"], size=10, anchor="start", bold=True)
    s.circle(X1, Y(0), 5, tone="solid_green")
    s.text(X1 - 4, Y(0) - 10, w["ep_pb"], size=10, anchor="end", bold=True, color="green")
    s.line(X0 + 10, 48, X0 + 30, 48, color="green", sw=2.4)
    s.text(X0 + 36, 52, w["ep_l5"], size=10, anchor="start", color="green", bold=True)
    s.line(X0 + 10, 66, X0 + 30, 66, color="red", sw=2.4)
    s.text(X0 + 36, 70, w["ep_l2"], size=10, anchor="start", color="red", bold=True)
    rows(s, 350, 26, 280, w["ep_r"], rh=50, size=10)
    return s.render()


# ====================================================================== 9.4 figures
def _letter(s, x, y, h, l, name, tone="solid_blue"):
    _box(s, x, y, 96, h, name, tone=tone, title=l, size=10, title_size=16)


def fig_cage_frame(L):
    """The framework: the four CAGE distances, what makes each grow and which industries each hurts."""
    w = W[L]
    s = Svg(640, 318, w["cg_desc"])
    s.pill(320, 6, w["cg_pair"], tone="blue", size=10.5, anchor="middle")
    for x, t in [(14, w["cg_h"][0]), (118, w["cg_h"][1]), (382, w["cg_h"][2])]:
        s.text(x, 48, t, size=10.5, bold=True, color="muted", anchor="start")
    for i, (l, name, grows, hurts) in enumerate(w["cg_rows"]):
        y = 56 + i * 64
        _letter(s, 14, y, 58, l, name)
        _box(s, 118, y, 256, 58, grows, tone="white", size=10, align="start", pad=13)
        _box(s, 382, y, 244, 58, hurts, tone="orange", size=10, align="start", pad=13)
    return s.render()


def ex_cage_grid(L):
    """Case: CAGE scores from the US to India and to China, with evidence."""
    w = W[L]
    s = Svg(640, 322, w["cc_desc"])
    cx = [118, 374]
    for x, c in zip(cx, w["cc_cols"]):
        s.text(x + 126, 18, c, size=11, bold=True)
    tone = {"l": "green", "m": "orange", "h": "red"}
    for i, (l, name, cells) in enumerate(w["cc_rows"]):
        y = 28 + i * 64
        _letter(s, 14, y, 58, l, name)
        for x, (lv, ev) in zip(cx, cells):
            _box(s, x, y, 252, 58, ev, tone=tone[lv], title=w["cc_lv"][lv], size=10, title_size=10.5, align="start", pad=14)
    _box(s, 14, 288, 612, 30, w["cc_bite"], tone="blue", size=10.5, bold=True)
    return s.render()


def ex_cage_econ(L):
    """Case: economic distance in a number; income per head and the weight of the same purchase."""
    w = W[L]
    s = Svg(640, 250, w["ce_desc"])
    s.text(14, 18, w["ce_t"], size=11, bold=True, anchor="start")
    for i, (lab, v, tone) in enumerate(w["ce_bars"]):
        y = 40 + i * 56
        s.text(14, y + 14, lab, size=11, bold=True, anchor="start", valign="middle")
        bw = v * 3.1
        f, st, _ = TONES[tone]
        s.rect(74, y, max(bw, 2), 28, fill=st, stroke=st, rx=3, opacity=0.85)
        s.text(74 + bw + 8, y + 14, dec(L, v, 1 if v < 20 else 0), size=11, bold=True, anchor="start", valign="middle")
    rows(s, 350, 26, 280, w["ce_r"], rh=52, size=10)
    return s.render()


def ex_cage_fix(L):
    """Case: what Amazon changed in India to close each distance."""
    w = W[L]
    s = Svg(640, 300, w["cf_desc"])
    for x, t in [(14, w["cf_h"][0]), (118, w["cf_h"][1]), (382, w["cf_h"][2])]:
        s.text(x, 18, t, size=10.5, bold=True, color="muted", anchor="start")
    for i, (l, name, india, fix) in enumerate(w["cf_rows"]):
        y = 28 + i * 66
        _letter(s, 14, y, 60, l, name)
        _box(s, 118, y, 256, 60, india, tone="white", size=10, align="start", pad=13)
        s.arrow(376, y + 30, 381, y + 30, color="green", sw=1.4)
        _box(s, 384, y, 242, 60, fix, tone="green", size=10, align="start", pad=13)
    return s.render()


# ====================================================================== 9.5 figures
def _equation(s, w, x, y):
    wid = lambda t, c: text_width(t, 12, True) + 18 if c else text_width(t, 13, True) + 8
    x = (640 - sum(wid(t, c) + 6 for t, c in w["ad_eq"]) + 6) / 2
    for t, c in w["ad_eq"]:
        if c:
            ww = text_width(t, 12, True) + 18
            s.rect(x, y, ww, 26, fill=C[c], stroke=C[c], rx=13)
            s.text(x + ww / 2, y + 17.5, t, size=12, color="#ffffff", bold=True)
        else:
            ww = text_width(t, 13, True) + 8
            s.text(x + ww / 2, y + 17.5, t, size=13, bold=True)
        x += ww + 6


def fig_adding_frame(L):
    """The framework: the value equation and the six ADDING letters, the term each moves and its test."""
    w = W[L]
    s = Svg(640, 326, w["ad_desc"])
    _equation(s, w, 96, 8)
    for x, t in [(14, w["ad_h"][0]), (288, w["ad_h"][1]), (366, w["ad_h"][2])]:
        s.text(x, 56, t, size=10.5, bold=True, color="muted", anchor="start")
    for i, (l, name, mv, c, test) in enumerate(w["ad_rows"]):
        y = 64 + i * 43
        s.rect(10, y, 620, 38, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(26, y + 26, l, size=18, bold=True, color=c)
        s.text(46, y + 23, name, size=10.5, anchor="start", bold=True)
        s.pill(288, y + 9, mv, tone="white", size=10, h=20)
        s.text(366, y + 23, test, size=10, anchor="start")
    return s.render()


def ex_adding_score(L):
    """Case: the ADDING scorecard for Amazon India and Amazon China (to 2019), scores 1 to 5 with evidence."""
    w = W[L]
    s = Svg(640, 304, w["as_desc"])
    hx = [14, 60, 366]
    for x, h in zip(hx, w["as_h"]):
        s.text(x, 18, h, size=10.5, anchor="start", bold=True, color="muted")
    for i, (l, c, a, at, b, bt) in enumerate(w["as_rows"]):
        y = 26 + i * 46
        s.rect(10, y, 620, 42, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(28, y + 22, l, size=16, bold=True, color=c)
        s.text(28, y + 36, w["as_lab"][i], size=8, color="muted")
        for x0, sc, txt in [(60, a, at), (366, b, bt)]:
            for k in range(5):
                s.circle(x0 + 6 + k * 13, y + 12, 4.5, fill=C[c] if k < sc else "white", stroke=C[c], sw=1.2)
            s.text(x0, y + 33, txt, size=9.5, anchor="start")
    return s.render()


def ex_adding_order(L):
    """Case: one order on an Indian marketplace, revenue against cost today and after three levers (illustrative rupees)."""
    w = W[L]
    s = Svg(640, 296, w["ao_desc"])
    s.text(14, 16, w["ao_t"], size=11, bold=True, anchor="start")
    base, k = 226, 1.25
    for i, (lab, rev, cost) in enumerate([(w["ao_today"], 105, 115), (w["ao_after"], 135, 95)]):
        x = 40 + i * 150
        s.rect(x, base - rev * k, 44, rev * k, fill=C["blue"], stroke=C["blue"], rx=2, opacity=0.85)
        s.rect(x + 50, base - cost * k, 44, cost * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.85)
        s.text(x + 22, base - rev * k - 6, inr(L, rev), size=10.5, bold=True, color="blue")
        s.text(x + 72, base - cost * k - 6, inr(L, cost), size=10.5, bold=True, color="orange")
        m = rev - cost
        s.text(x + 47, base + 16, inr(L, m, sign=True), size=12, bold=True, color="green" if m > 0 else "red")
        s.text(x + 47, base + 32, lab, size=9.5, color="muted")
    s.line(26, base, 330, base, color="muted")
    s.legend(40, 40, [("solid_blue", w["ao_rev"]), ("solid_orange", w["ao_cost"])], size=10)
    rows(s, 346, 26, 284, w["ao_r"], rh=52, size=10)
    return s.render()


def ex_adding_china(L):
    """Case: ADDING run per activity; what Amazon closed and kept in China in 2019."""
    w = W[L]
    s = Svg(640, 270, w["ak_desc"])
    for x, t in [(14, w["ak_h"][0]), (210, w["ak_h"][1]), (536, w["ak_h"][2])]:
        s.text(x, 18, t, size=10.5, bold=True, color="muted", anchor="start")
    for i, (act, rd, dec_, tone) in enumerate(w["ak_rows"]):
        y = 28 + i * 52
        _box(s, 14, y, 188, 46, act, tone="grey", bold=True, size=10.5, align="start", pad=10)
        _box(s, 210, y, 318, 46, rd, tone="white", size=10, align="start", pad=10)
        _box(s, 536, y, 90, 46, dec_, tone="solid_" + tone, bold=True, size=11)
    s.text(320, 254, w["ak_so"], size=10.5, color="green", bold=True)
    return s.render()


# ====================================================================== 9.6 figures
def fig_regional_frame(L):
    """The framework: rings of distance with most sales at home, and the RATs and CATs tests with what to do when one fails."""
    w = W[L]
    s = Svg(640, 320, w["rg_desc"])
    cx, cy = 132, 126
    for r, tone in [(112, "grey"), (74, "blue_s"), (36, "blue")]:
        s.circle(cx, cy, r, fill=tone, stroke="line" if tone == "grey" else "blue")
    s.text(cx, cy - 2, w["rg_rings"][0], size=10, bold=True, color="white", valign="middle")
    s.text(cx, cy - 52, w["rg_rings"][1], size=10, bold=True, color="blue")
    s.text(cx, cy - 92, w["rg_rings"][2], size=10, bold=True, color="muted")
    for x, y in [(104, 160), (150, 166), (176, 112), (90, 100), (132, 182), (168, 146)]:
        s.circle(x, y, 3.5, tone="solid_blue")
    s.circle(50, 76, 3.5, tone="solid_blue")
    s.text(cx, 256, w["rg_bloc"], size=9.5, color="blue", italic=True)
    _box(s, 14, 266, 236, 48, w["rg_note"], tone="blue", size=9.8, align="start", pad=10)
    for j, (title, crit, tone) in enumerate([(w["rg_rats"], w["rg_r"], "green"), (w["rg_cats"], w["rg_c"], "purple")]):
        y = 12 + j * 92
        f, st, _ = TONES[tone]
        s.rect(266, y, 360, 84, fill=f, stroke=st, rx=7)
        s.text(278, y + 20, title, size=11, bold=True, color=tone, anchor="start")
        x = 278
        for k, c in enumerate(crit):
            if k:
                s.text(x + 5, y + 57, "+", size=12, bold=True, color="muted")
                x += 14
            x += s.pill(x, y + 40, c, tone="white", size=10, h=24) + 2
    for k, (t, d) in enumerate(w["rg_fail"]):
        y = 200 + k * 40
        s.pill(266, y, t, tone="red", size=10, h=22)
        s.text(404, y + 15, "→ " + d, size=10, anchor="start")
    return s.render()


def ex_regional(L):
    """Case: Amazon's sales by segment (2023) and the order in which it entered markets."""
    w = W[L]
    s = Svg(640, 306, w["rr_desc"])
    s.text(14, 18, w["rr_t"], size=11, bold=True, anchor="start")
    y = 36
    for lab, v, tone in w["rr_seg"]:
        h = v * 2.5
        f, st, _ = TONES[tone]
        s.rect(40, y, 70, h, fill=st, stroke="#ffffff", rx=0, opacity=0.85)
        s.text(75, y + h / 2, "%d%%" % v, size=12 if v > 20 else 10.5, bold=True, color="white", valign="middle")
        s.text(120, y + h / 2, lab, size=10.5, bold=True, color=tone, anchor="start", valign="middle")
        y += h
    s.text(330, 18, w["rr_tl"], size=11, bold=True, anchor="start")
    s.legend(330, 38, [("blue", w["rr_rich"])], size=9.5)
    s.legend(330, 54, [("orange", w["rr_em"])], size=9.5)
    for i, (yr, mk, kind) in enumerate(w["rr_ev"]):
        yy = 64 + i * 33
        tone = "blue" if kind == "b" else "orange"
        if i < len(w["rr_ev"]) - 1:
            s.line(352, yy + 14, 352, yy + 47, color="line", sw=2)
        s.circle(352, yy + 14, 6, tone="solid_" + tone)
        s.text(366, yy + 18, yr, size=10.5, bold=True, anchor="start")
        _box(s, 430, yy + 1, 196, 26, mk, tone=tone, size=10, align="start", pad=8)
    return s.render()


def _tests(s, w, title, cols, last, rows_, key_last):
    s.rect(10, 8, 620, 28, fill=C["blue"], stroke=C["blue"], rx=5)
    s.text(18, 27, title, size=11, color="#ffffff", bold=True, anchor="start")
    cx, cw = [206, 290, 374], 82
    for x, c in zip(cx, cols):
        s.text(x + cw / 2, 27, c, size=9.5 if text_width(c, 9.5, True) * 1.1 < cw - 4 else 8.5, color="#ffffff", bold=True)
    s.text(546, 27, last, size=10, color="#ffffff", bold=True)
    for i, (cap, sub, marks, action, tone) in enumerate(rows_):
        y = 44 + i * 58
        _box(s, 14, y, 190, 50, sub, tone="none", title=cap, size=9.5, title_size=10.5, align="start", pad=4)
        for x, m in zip(cx, marks):
            _yes(s, x + cw / 2, y + 14, m, w)
        _box(s, 462, y, 168, 50, action, tone=tone, size=9.5, align="start", pad=11)
        s.line(14, y + 54, 630, y + 54, color="light")


def ex_rats(L):
    """Case: the RATs test for four Amazon capabilities."""
    w = W[L]
    s = Svg(640, 280, w["rt_desc"])
    _tests(s, w, w["rt_h"], w["rt_cols"], w["rt_act"], w["rt_rows"], "rt_act")
    return s.render()


def ex_cats(L):
    """Case: the CATs test for three things Amazon obtained abroad."""
    w = W[L]
    s = Svg(640, 222, w["ct_desc"])
    _tests(s, w, w["ct_h"], w["ct_cols"], w["ct_out"], w["ct_rows"], "ct_out")
    return s.render()
