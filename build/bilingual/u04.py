"""Unit 4, internal analysis: the framework figures and the Inditex case figures, in English (L="en") or Spanish (L="es").
Inditex facts are public; every number on the case slides is illustrative unless stated: 2015 brand sales are approximate, and rivals,
growth rates, scores and euros per garment are invented so that each point of the theory shows. Shared numbers: a mid-market chain
sells 60% of its stock at full price, Inditex 85% (the rest at 40% off), on the value-chain margin slide and the benchmarking slides."""
import math
from svg import Svg, C, wrap, text_width, matrix_axes, axes_room, AX_FOOT, AX_BELOW
from bilingual.common import money, num, pct, rows

FP_CHAIN, FP_IDX, OFF = 0.60, 0.85, 0.40          # share sold at full price; markdown on the rest
LIST = 30.0                                         # list price of one garment (illustrative €)
VC = [("in", 4.0, 4.0), ("ops", 5.0, 6.5), ("out", 1.0, 1.5), ("ms", 9.0, 8.2), ("sup", 2.0, 2.0)]   # € per garment: chain, Inditex
BR15 = [  # brand key, 2015 sales €bn (approximate), market growth % and largest rival €bn (illustrative, chosen to match the course exercise)
    ("zara", 13.6, 5, 6.8), ("bershka", 1.9, 12, 1.3), ("strad", 1.3, 2, 1.0), ("md", 1.5, 11, 3.0),
    ("oysho", 0.5, 14, 1.4), ("zh", 0.7, 13, 2.8), ("pb", 1.4, 4, 2.0), ("ut", 0.1, 3, 1.0)]
GE10 = [  # brand key, competitive position, industry attractiveness (illustrative scores after the course's 2010 exercise)
    ("zara", 4.5, 3.95), ("bershka", 3.4, 3.5), ("strad", 2.6, 3.45), ("zh", 3.0, 3.05), ("pb", 3.4, 2.7),
    ("md", 2.65, 2.6), ("oysho", 3.0, 1.9), ("ut", 1.8, 1.7)]
GE_ZARA = {"a": [("size", 0.25, 5), ("growth", 0.20, 4), ("margins", 0.20, 4), ("rivalry", 0.15, 2), ("barriers", 0.20, 4)],
           "p": [("share", 0.30, 4), ("brand", 0.25, 5), ("speed", 0.25, 5), ("stores", 0.20, 4)]}
GE_PB = {"a": [("size", 0.25, 4), ("growth", 0.20, 2), ("margins", 0.20, 3), ("rivalry", 0.15, 2), ("barriers", 0.20, 2)],
         "p": [("share", 0.30, 2), ("brand", 0.25, 4), ("speed", 0.25, 4), ("stores", 0.20, 4)]}
ADL = [  # key, stage column (0 embryonic .. 3 ageing), position row (0 dominant .. 4 marginal)
    ("zara", 2, 0), ("oysho_s", 1, 2), ("zh", 2, 2), ("pre", 0, 3), ("ut", 2, 4)]
ZONES = [[1, 1, 1, 1], [1, 1, 1, 2], [1, 1, 2, 2], [2, 2, 2, 3], [2, 3, 3, 3]]
ZT = {1: "green", 2: "orange", 3: "red"}

W = {
    "en": dict(
        bn="Zara", bershka="Bershka", strad="Stradivarius", md="Massimo Dutti", oysho="Oysho", zh="Zara Home", pb="Pull&Bear", ut="Uterqüe",
        zara="Zara", oysho_s="Oysho\nsportswear", pre="Zara\nPre-Owned",
        # ---- SWOT framework
        sw_corner=("Cross-SWOT", "each cell uses its row (inside) to answer its column (outside)"),
        sw_heads=[("Opportunities (O)", "outside trends that could raise demand or margin: from PESTEL and the five forces"),
                  ("Threats (T)", "outside trends that could cut demand or margin: from the same sources")],
        sw_sides=[("Strengths (S)", "inside: what the firm does better than rivals, with evidence from the value chain, VRIO, the numbers"),
                  ("Weaknesses (W)", "inside: what it does worse than rivals, with the same kind of evidence")],
        sw_cells=[("SO: offensive", "use a strength to seize an opportunity: expand, launch, enter a segment"),
                  ("ST: defensive", "use a strength to blunt a threat: differentiate, lock customers in, defend share"),
                  ("WO: reorientation", "fix a weakness so the firm can seize an opportunity: ally, acquire, train"),
                  ("WT: survival", "limit the damage where a weakness meets a threat: cut exposure, restructure, exit")],
        sw_foot="Rows: what the firm controls. Columns: what it does not. Cells: options, not yet decisions.",
        sw_desc="Description: the cross-SWOT as a framework: strengths and weaknesses as rows, opportunities and threats as columns, and in each "
                "cell the posture the crossing gives: offensive, defensive, reorientation and survival.",
        # ---- SWOT items (case)
        si_in="inside", si_out="outside",
        si_boxes=[("Strengths", "• new designs in stores in weeks; most rivals plan the season months ahead\n• much of the range made in or near "
                   "Spain, in small batches\n• stores restocked twice a week; stores and online run as one\n• net cash: growth paid for without debt"),
                  ("Weaknesses", "• Zara brings in about 70% of group sales\n• making near Spain costs more per garment than buying in Asia\n"
                   "• a fast-fashion image at odds with sustainability"),
                  ("Opportunities", "• online and omnichannel shopping keep growing\n• resale, repair and second-hand clothing\n"
                   "• EU rules that will reward a traceable supply chain"),
                  ("Threats", "• ultra-fast online rivals such as Shein\n• EU rules on textile waste and product design\n"
                   "• swings in cotton and freight costs; geopolitics (it left Russia in 2022)")],
        si_desc="Description: Inditex's SWOT in four boxes. Strengths: speed from design to store, production near Spain, twice-weekly restocking, "
                "net cash. Weaknesses: dependence on Zara, dearer labour, a fast-fashion image. Opportunities: online, resale, traceability rules. "
                "Threats: ultra-fast online rivals, EU textile rules, cost swings and geopolitics.",
        # ---- SWOT crossings (case): a map of moves, each option linked to the inside fact it uses and the trend it answers
        sx_h=("Inside: Inditex", "Four options", "Outside: trends"),
        sx_in=[("S: a fast, controlled chain", "design to store in weeks, made near Spain, restocked twice a week", "blue"),
               ("W: dependence on Zara", "about 70% of group sales", "orange"),
               ("W: a fast-fashion image", "at odds with sustainability", "orange")],
        sx_out=[("O: online and resale grow", "omnichannel shopping, second-hand and repair", "green"),
                ("T: ultra-fast online rivals", "Shein and others copy designs at lower prices", "red"),
                ("T: EU textile-waste rules", "duties on design, waste and recycling", "red")],
        sx_opts=[("SO offensive", "scale online and resale (Zara Pre-Owned) with little stock risk", 0, 0, "green"),
                 ("ST defensive", "answer ultra-fast rivals with speed, quality and a traceable chain", 0, 1, "blue"),
                 ("WO reorientation", "grow the other brands online and abroad to depend less on Zara", 1, 0, "orange"),
                 ("WT survival", "cut waste and raise recycled fibres before EU rules bite", 2, 2, "red")],
        sx_foot="SO and ST rest on one strength; WO and WT work on the weaknesses. Options drawn from facts, not the group's plan.",
        sx_desc="Description: a map of Inditex's four options. On the left, one strength and two weaknesses; on the right, one opportunity and "
                "two threats; in the middle, four options, each joined to the inside fact it uses and the trend it answers: SO and ST both use "
                "the fast chain, WO answers online growth by depending less on Zara, WT answers EU textile rules by working on the image.",
        # ---- value chain
        vc_sup="Support activities", vc_prim="Primary activities", vc_margin=("Margin", "value − cost"),
        vf_sup=[("Firm infrastructure", "planning, finance, legal, management and its systems"),
                ("Human resource management", "hiring, training, pay and incentives for every activity"),
                ("Technology development", "R&D, product and process design, IT"),
                ("Procurement", "how, where and from whom every input is bought")],
        vf_prim=[("Inbound logistics", "receive, store and move the inputs"), ("Operations", "turn the inputs into the product"),
                 ("Outbound logistics", "store, ship and deliver to buyers"), ("Marketing and sales", "price, promote, sell through channels"),
                 ("Service", "install, repair, handle returns")],
        vf_link="a link: how one activity is run changes the cost or the value of another",
        vf_desc="Description: Porter's value chain as a framework: four support activities as bands across the top, five primary activities as "
                "chevrons flowing to the margin, and a dashed link between marketing and operations.",
        # ---- value chain, activity by activity (case): a typical chain against Inditex, and how far each activity differs
        vx_cols=("Activity", "A typical mid-market chain", "Inditex", "Differs"),
        vx_rows=[("Firm infrastructure", "season planning at head office", "Arteixo; IT links every store", 1),
                 ("HR management", "central buyers fix the range early", "store managers decide what to order", 3),
                 ("Technology", "range designed a year ahead", "in-house design; RFID, one stock", 2),
                 ("Procurement", "large orders from Asia, far ahead", "fabric bought centrally; makers nearby", 3),
                 ("Inbound logistics", "bulk shipments by sea", "fabric to own and nearby workshops", 1),
                 ("Operations", "large batches, far away", "small batches, much of it near Spain", 3),
                 ("Outbound logistics", "a few big deliveries a season", "hubs in Spain; restock twice a week", 3),
                 ("Marketing and sales", "heavy advertising; seasonal sales", "prime-street stores; little advertising", 2),
                 ("Service", "returns in store", "returns anywhere; feedback to design", 1)],
        vx_foot="Highlighted: the four activities where Inditex's speed is built. The typical chain is illustrative.",
        vx_desc="Description: the nine activities of the value chain, each compared between a typical mid-market chain that sources in Asia and "
                "Inditex, with a mark of how much they differ: human resources, procurement, operations and outbound logistics differ most; "
                "technology and marketing somewhat; infrastructure, inbound logistics and service little.",
        # ---- value chain margin (case)
        vm_t="€ per garment with a €30 list price (illustrative)", vm_chain="mid-market chain (Asia)", vm_idx="Inditex",
        vm_gap="Inditex − chain",
        vm_rows={"in": "Inbound (fabric, trims)", "ops": "Operations (making)", "out": "Outbound logistics", "ms": "Marketing and sales",
                 "sup": "Support activities", "mk": "Markdowns (revenue lost)", "mg": "Margin"},
        vm_r=[("Chain: 60% sold at full price", "30 × (0.60 + 0.40 × 0.6) = **€25.20**"),
              ("Inditex: 85% sold at full price", "30 × (0.85 + 0.15 × 0.6) = **€28.20**"),
              ("Inditex's extra cost", "+1.50 + 0.50 − 0.80 = **+€1.20** a garment"),
              ("Margin", "€4.20 against **€6.00**: +€1.80"),
              ("So", "dearer operations buy **full-price sales**")],
        vm_desc="Description: cost per garment by activity for a mid-market chain sourcing in Asia and for Inditex, with a 30-euro list price: "
                "Inditex spends 1.50 more on operations and 0.50 more on outbound logistics, 0.80 less on marketing; it loses 1.80 to markdowns "
                "against 4.80 and earns a margin of 6.00 against 4.20.",
        # ---- value chain links (case)
        vl_boxes=[("Stores", "managers see what sells and order twice a week"),
                  ("Design teams, Arteixo", "turn the sales data into new designs"),
                  ("Factories near Spain", "make small batches and top up what sells"),
                  ("Logistics centres, Spain", "sort and ship to every store and online")],
        vl_arrows=["sales data", "designs,\nsmall orders", "finished\ngarments", "twice a\nweek"],
        vl_mid="the loop runs\nin weeks",
        vl_res=("What the loop buys", "Only part of the season is bought in advance; the rest is made once sales show what works, so fewer "
                "garments end up marked down. Each box alone can be copied; the loop cannot."),
        vl_trad="A traditional chain, for contrast:",
        vl_flow=["season planned months ahead", "large batches far away", "shipped by sea", "what did not sell is marked down"],
        vl_desc="Description: Inditex's loop: stores send sales data to the design teams in Arteixo, designs go to factories near Spain in small "
                "batches, garments go through logistics centres in Spain and back to the stores twice a week; below, a traditional chain that "
                "plans the season months ahead, makes far away, ships by sea and marks down what did not sell.",
        # ---- VRIO framework
        vr_res="Resource or capability", vr_out="Outcome if “no”", vr_mean="What it means", vr_yes="yes", vr_no="no",
        vr_q=[("Valuable?", "cuts cost or raises what buyers pay"), ("Rare?", "few rivals have it or can get it"),
              ("Hard to imitate?", "costly to copy, with no substitute"), ("Organised?", "structure, systems, incentives use it")],
        vr_o=["Competitive disadvantage", "Competitive parity", "Temporary advantage", "Unused advantage"],
        vr_m=["a cost with no benefit: fix it or drop it", "needed to compete, not enough to win", "a head start until rivals copy it",
              "value the firm owns but fails to capture"],
        vr_all="yes to all four",
        vr_sus=("Sustained competitive advantage", "it lasts while its sources of inimitability hold: physical uniqueness, path dependence, "
                "causal ambiguity, social complexity"),
        vr_desc="Description: the VRIO ladder as a framework: four questions in order (valuable, rare, hard to imitate, organised); each no leads "
                "to an outcome and its meaning; four yeses give a sustained competitive advantage.",
        # ---- VRIO resources (case)
        rc_tan=("Tangible resources", "logistics centres in Spain, own and nearby factories, stores on prime streets, RFID, net cash"),
        rc_int=("Intangible resources", "designers and commercial teams in Arteixo, store managers' know-how, the brands, trust with suppliers"),
        rc_cap=("Capability: quick response", "combining them to put a new design in the stores within weeks and restock twice a week"),
        rc_comb="combine", rc_del="What it delivers",
        rc_out=["more sold at full price", "less stock bought on a guess", "fresh stock that brings customers back often"],
        rc_desc="Description: Inditex's tangible and intangible resources combine into one capability, quick response, which delivers more sales "
                "at full price, less stock risk and frequent customer visits.",
        # ---- VRIO table (case)
        vt_res="Resource (Inditex)", vt_out="Outcome",
        vt_rows=[("Prime stores, RFID, online store", "every large chain has them", "Competitive parity"),
                 ("A hit garment design", "rivals copy it within weeks", "Temporary advantage"),
                 ("The Zara brand", "built over decades through its stores, with little advertising", "Sustained advantage"),
                 ("The quick-response system", "design, nearby production, hubs and stores run as one", "Sustained advantage")],
        vt_foot="Stop at the first ✕: what rivals can buy gives parity; what took decades to build lasts.",
        vt_desc="Description: VRIO table for four Inditex resources: prime stores, RFID and the online store give parity; a hit design a temporary "
                "advantage; the Zara brand and the quick-response system a sustained advantage.",
        # ---- inimitability (case)
        im_l="Each piece can be copied", im_pieces=["suppliers near Spain", "logistics centres", "RFID and sales data", "stores on prime streets",
                                                     "in-house design teams"],
        im_mid=("The combination", "all the pieces run together, every week, for decades"),
        im_r="The whole cannot",
        im_src=[("Path dependence", "built step by step since the 1970s: own workshops, then a supplier network and hubs"),
                ("Causal ambiguity", "rivals cannot tell which piece makes it work; copying one piece only adds cost"),
                ("Social complexity", "trust and routines between designers, suppliers and store managers"),
                ("Organised (the O)", "store managers decide orders; designers sit next to the commercial teams")],
        im_desc="Description: on the left, the pieces of Inditex's model, each of which a rival could copy; in the middle, their combination; on "
                "the right, why the whole is hard to imitate: path dependence, causal ambiguity, social complexity, and an organisation built to use it.",
        # ---- benchmarking framework
        bf_steps=["1. Choose the process and its KPI", "2. Find the best", "3. Measure the gap in €", "4. Understand how they do it",
                  "5. Adapt and track"],
        bf_loop="repeat: the best keeps moving",
        bf_kpi_lead="For example:", bf_kpi_ex=["lead time", "cost per unit", "% sold at full price"],
        bf_kpi_rule="Pick it because it moves the margin, not because its data is easy to get.",
        bf_refs=[("Functional:", "the best at that function, in any industry; often the biggest leaps"),   # outer band to inner
                 ("Competitive:", "the best direct rival, from the same strategic group"),
                 ("Internal:", "the best unit, plant or country of the group; data at hand")],
        bf_data_t="Data on a firm outside the group:", bf_data=["buy the data", "swap in an alliance", "merger", "hire people who know the firm"],
        bf_gap=["best's KPI\n− ours", "volume it\napplies to", "€ per unit\nof KPI", "gap in €\na year"],
        bf_gap_note="In euros the gap says whether it is worth closing and which to close first.",
        bf_learn=(("What shows", "the result and a few loose practices"), "why?", ("What produces it", "a system of processes, people and routines")),
        bf_adapt=[("Copy only what shows: it adds cost and the gap stays open", "red"),
                  ("Adapt the system to your own chain, resources and customers, with a target, a date and an owner", "green")],
        bf_desc="Description: benchmarking in five steps from top to bottom, each with its detail on the right: the KPI to choose; the three kinds "
                "of reference, from your own group out to any industry, and how to get data from outside the group; the gap in euros as the "
                "product of three factors; what shows against the system that produces it; and adapting rather than copying. An arrow runs back "
                "from step 5 to step 1 because the best keeps moving.",
        # ---- benchmarking KPIs (case)
        bk_t="A mid-market chain against Inditex (illustrative figures)",
        bk_ref=("Reference chosen", "Inditex: the best of the chain's strategic group (competitive)"),
        bk_ref2=("Also useful", "the chain's own best store (internal); a logistics leader from another industry (functional)"),
        bk_kpis=[("Design-to-store lead time (weeks; lower is better)", 20, 3, "17 weeks slower"),
                 ("Sales at full price (%)", 60, 85, "−25 points"),
                 ("Stock turns a year", 3, 5, "2 turns fewer"),
                 ("Online share of sales (%)", 8, 25, "−17 points")],
        bk_leg=("the chain", "Inditex"),
        bk_desc="Description: a mid-market fashion chain against Inditex on four KPIs: lead time 20 weeks against 3, full-price sales 60% against "
                "85%, stock turns 3 against 5, online share 8% against 25%.",
        # ---- benchmarking value (case)
        bv_list="list value €600m",
        bv_sc=[("the chain today", "60% full price"), ("its target", "70% full price"), ("Inditex's level", "85% full price")],
        bv_leg=("sold at full price", "sold at 40% off"),
        bv_formula=("Revenue = list value × (full-price share + rest × 0.6)", "600 × (0.60 + 0.40 × 0.6) = **504**\n600 × (0.70 + 0.30 × 0.6) = "
                    "**528**\n600 × (0.85 + 0.15 × 0.6) = **564**"),
        bv_worth=("What the gap is worth", "to Inditex's level: 564 − 504 = **€60m** a year. Target 70% by 2028: 528 − 504 = **€24m** = 600 × 0.10 × 0.40"),
        bv_desc="Description: stacked bars of revenue from 600 million euros of list value: 504 million at 60% full price, 528 at 70% and 564 at "
                "Inditex's 85%; the gap is worth 60 million a year and the 70% target 24 million.",
        # ---- benchmarking learn (case)
        bl_rows=[("The chain", ["20 weeks from design to store", "most of the season bought before it starts", "more wrong bets on what sells",
                                "60% sold at full price"]),
                 ("Inditex", ["about 3 weeks", "part bought early, the rest as sales come in", "fewer wrong bets", "85% sold at full price"])],
        bl_t="Step 4: how the best achieves it",
        bl_adapt=("Step 5: adapt, do not copy", "move the fastest-changing part of the range to suppliers near the market and cut its lead time "
                  "to 8 weeks; target 70% at full price by 2028 (+€24m a year), tracked in the Balanced Scorecard."),
        bl_desc="Description: two cause-and-effect chains: the chain's 20-week lead time leads to most stock bought early, more wrong bets and 60% "
                "at full price; Inditex's 3 weeks lead to fewer wrong bets and 85%; below, the adapted target for the chain.",
        # ---- BCG framework
        bf_star=("Star", "high growth, high share\ncash: about balanced\ninvest to keep the lead"),
        bf_qm=("Question mark", "high growth, low share\ncash: consumes a lot\nback a few, drop the rest"),
        bf_cow=("Cash cow", "low growth, high share\ncash: a large surplus\nhold, keep costs low"),
        bf_dog=("Dog", "low growth, low share\ncash: little either way\nharvest, refocus or sell"),
        bf_cash="cash", bf_x="Relative market share (log scale): high ← 1 → low", bf_y="Market growth (% a year)",
        bf_hi="high", bf_lo="low", bf_cut="≈10%",
        bf_place=("Placing a business", "relative share = our sales ÷ the largest rival's (÷ the second if we lead); growth = the market's, "
                  "not ours; circle area = our sales"),
        bf_why=("Why the axes mean cash", "high share → lower cost through the experience curve → cash generated; fast growth → capacity and "
                "stock to keep up → cash needed"),
        bcgf_desc="Description: the BCG matrix as a framework: market growth on the vertical axis with a cut-off near 10%, relative share on a "
                  "log scale with a cut-off at 1; stars, question marks, cash cows and dogs with their cash profile, and arrows of cash from "
                  "the cash cow to the star and the question mark.",
        # ---- BCG calculation (case)
        bc_cols=["Brand", "Sales\n€bn", "Share of\ngroup", "Market\ngrowth", "Largest\nrival €bn", "Relative\nshare", "Box"],
        bc_box={"star": "Star", "qm": "Question mark", "cow": "Cash cow", "dog": "Dog"},
        bc_foot="Cut-offs: growth 10%, relative share 1. Sales are approximate 2015 figures; they, the rivals and the growth rates are illustrative, set to match the course exercise.",
        bc_desc="Description: table placing Inditex's eight brands of 2015 on the BCG: Zara relative share 2.0 and growth 5% (cash cow), Bershka 1.5 "
                "and 12% (star), Stradivarius 1.3 and 2% (cash cow), Massimo Dutti, Oysho and Zara Home below 1 in markets growing over 10% "
                "(question marks), Pull&Bear and Uterqüe below 1 in slow markets (dogs).",
        # ---- BCG cash (case): how much of the group each box is, and where the cows' cash goes
        bs_t="Share of Inditex's 2015 sales, by BCG box (sales approximate)",
        bs_rows=[("cow", "Cash cows", ["zara", "strad"], "generate the cash"),
                 ("star", "Star", ["bershka"], "about balanced: hold the lead"),
                 ("qm", "Question marks", ["md", "zh", "oysho"], "consume cash: back a few"),
                 ("dog", "Dogs", ["pb", "ut"], "little either way: decide one by one")],
        bs_cash="cash", bs_unit="(sales, €bn)",
        bs_note=("Read it", "the cows are more than five times the question marks: there is cash for all of them, so the choice is where it "
                 "earns most."),
        bs_desc="Description: four horizontal bars with the share of Inditex's 2015 sales in each BCG box: cash cows 71% (Zara 65%, Stradivarius "
                "6%), star 9% (Bershka), question marks 13% (Massimo Dutti, Zara Home, Oysho), dogs 7% (Pull&Bear, Uterqüe under 1%); dashed "
                "arrows of cash run from the cows to the star and the question marks.",
        # ---- BCG dogs (case)
        bd_cols=[("Uterqüe", ["sales €0.1bn, under 1% of the group", "relative share 0.10", "market growth 3%"],
                  [("Harvest", "minimum investment, take the cash"), ("Refocus", "a profitable niche"), ("Fold or sell", "move it into another brand")],
                  2, "Inditex folded it into Massimo Dutti, an upmarket brand with similar customers: its sales stayed, its separate costs went."),
                 ("Pull&Bear", ["sales €1.4bn, 7% of the group", "relative share 0.70", "market growth 4%"],
                  [("Check the margin", "share is not profit"), ("Check GE", "size, margins, brand"), ("Then decide", "fix, hold or harvest")],
                  -1, "A dog by the two BCG numbers, but large and with its own customers: the matrix flags it, it does not decide. Inditex kept it.")],
        bd_opts="Options for a dog", bd_opts2="Before acting", bd_desc="Description: the two dogs of the 2015 exercise: Uterqüe, tiny in a slow market, with the three options for a "
                "dog and the one Inditex chose, folding it into Massimo Dutti; Pull&Bear, a dog by the numbers but large, where the margin and "
                "the GE view must be checked first.",
        # ---- GE framework
        gf_rows=["High", "Medium", "Low"], gf_cols=["Strong", "Medium", "Weak"],
        gf_x="Competitive position (internal)", gf_y="Industry attractiveness (external)",
        gf_leg=[("green", "invest and grow"), ("orange", "selective"), ("red", "harvest or divest")],
        gf_a=("Attractiveness factors", "market size and growth, margins, rivalry, entry barriers, risk (five forces)"),
        gf_p=("Position factors", "relative share, brand, quality, cost position, distribution (value chain, VRIO)"),
        gf_s=("Each axis is a weighted score", "Σ weight × score (1 to 5), weights adding up to 1; low below 2.33, high above 3.67"),
        gf_desc="Description: the McKinsey/GE matrix as a framework: nine cells coloured in three zones, attractiveness on the vertical axis and "
                "position on the horizontal one, with the factors and the weighted score that build each axis.",
        # ---- GE Zara score (case)
        gs_a="Attractiveness", gs_p="Position", gs_bands_a=["low", "medium", "high"], gs_bands_p=["weak", "medium", "strong"],
        gs_f={"size": "size", "growth": "growth", "margins": "margins", "rivalry": "rivalry", "barriers": "barriers",
              "share": "rel. share", "brand": "brand", "speed": "speed", "stores": "stores"},
        gs_verdict=("GE verdict", "high attractiveness (3.95) × strong position (4.50): the top-left cell, invest and grow. "
                    "Rivalry is the weak factor: fierce, scored 2."),
        gs_bcg=("Compare BCG", "a cash cow there, because its market grows slowly; GE adds size, margins and barriers, so Zara "
                "still earns investment."),
        gs_desc="Description: two stacked bars on a 1 to 5 scale: Zara's industry attractiveness adds up to 3.95 (high) and its competitive "
                "position to 4.50 (strong), which puts it in the invest-and-grow cell.",
        # ---- GE zones (case): the brands sorted into the three zones, each with its two scores
        gz_zones=[("Invest and grow", "a growth budget", "green"), ("Selective", "money only for a clear purpose", "orange"),
                  ("Harvest or divest", "take the cash, or rethink and exit", "red")],
        gz_notes=["the only brand in the top-left corner", "", "Uterqüe was later folded into Massimo Dutti"],
        gz_foot="A = industry attractiveness, P = competitive position: weighted scores from 1 to 5 (illustrative, after the course's 2010 exercise).",
        gz_desc="Description: Inditex's brands sorted into the three GE zones with their two scores: invest and grow, Zara alone; selective, "
                "Bershka, Stradivarius, Zara Home, Pull&Bear and Massimo Dutti; harvest or divest, Oysho and Uterqüe.",
        # ---- GE vs BCG (case)
        gv_bcg="BCG: growth and share only", gv_q=["star", "question", "cow", "dog"], gv_ge="GE: weighted factors",
        gv_bcg_v="dog: harvest", gv_ge_v="centre: invest selectively",
        gv_axes_b=("share", "growth"), gv_axes_g=("position", "attractiveness"),
        gv_rows=[("Attractiveness 2.70", "size 4, growth 2, margins 3, rivalry 2, barriers 2"),
                 ("Position 3.40", "relative share 2, brand 4, speed 4, stores 4"),
                 ("Why they differ", "GE counts the large market, the brand and the group's shared platform; BCG sees only 0.70 and 4%")],
        gv_desc="Description: Pull&Bear on two matrices: on the BCG, relative share 0.70 and market growth 4%, a dog to harvest; on the GE, "
                "attractiveness 2.70 and position 3.40, the centre cell, invest selectively.",
        # ---- ADL framework
        af_rows=["Dominant", "Strong", "Favourable", "Weak", "Marginal"],
        af_cols=["Embryonic", "Growth", "Maturity", "Ageing"],
        af_x="Industry maturity (life-cycle stage)", af_y="Competitive position",
        af_ir="industry risk rises", af_cr="competitive risk rises",
        af_z=[("Zone I: natural development", "invest to grow with the market, or hold the lead and generate cash", "green"),
              ("Zone II: selective development", "improve the position, find a niche or prove the business before investing more", "orange"),
              ("Zone III: withdrawal", "harvest the cash, sell or close", "red")],
        af_desc="Description: the Arthur D. Little matrix as a framework: four stages of industry maturity against five competitive positions, "
                "cells coloured in three zones, arrows showing industry risk rising towards young industries and competitive risk rising towards "
                "weak positions, and the strategy of each zone.",
        # ---- ADL zones (case): in mature industries the position alone splits the businesses into zones; younger ones for contrast
        ad_lt="Mature industries: the position sets the zone",
        ad_mature=[(0, "Zara", "mainstream fashion", "Zone I: hold the lead, fund the group"),
                   (2, "Zara Home", "home goods", "Zone II: a niche or online, selectively"),
                   (4, "Uterqüe", "accessories", "Zone III: withdrawn into Massimo Dutti")],
        ad_rt="Younger industries",
        ad_other=[("Oysho sportswear", "growth × favourable", "Zone I: invest to grow with the market", "green"),
                  ("Zara Pre-Owned", "embryonic × weak", "Zone II: a test with a deadline", "orange")],
        ad_note="Oysho and Zara Home are both favourable: the growing market lifts Oysho to zone I.",
        ad_desc="Description: on the left, a ladder of five competitive positions in mature industries: Zara, dominant, in zone I; Zara Home, "
                "favourable, in zone II; Uterqüe, marginal, in zone III. On the right, two businesses in younger industries: Oysho's sportswear, "
                "growth and favourable, zone I; Zara Pre-Owned, embryonic and weak, zone II.",
        # ---- ADL life cycle (case)
        al_stages=["Embryonic", "Growth", "Maturity", "Ageing"], al_sales="industry sales",
        al_cards=[("Zara Pre-Owned", "embryonic × weak: both risks high. Zone II: a test with a deadline", "orange"),
                  ("Oysho (sportswear)", "growth × favourable. Zone I: invest to grow with the market", "green"),
                  ("Zara", "maturity × dominant: both risks low. Zone I: hold and fund the rest", "green"),
                  ("Zara Home", "maturity × favourable. Zone II: grow selectively, a niche or online", "orange"),
                  ("Uterqüe", "maturity × marginal: high competitive risk. Zone III: withdraw", "red")],
        al_desc="Description: the industry life cycle with five Inditex businesses: Zara Pre-Owned in the embryonic stage, Oysho's sportswear in "
                "growth, Zara, Zara Home and Uterqüe in maturity; cards give each one's position, risk and zone.",
    ),
    "es": dict(
        bn="Zara", bershka="Bershka", strad="Stradivarius", md="Massimo Dutti", oysho="Oysho", zh="Zara Home", pb="Pull&Bear", ut="Uterqüe",
        zara="Zara", oysho_s="Oysho\ndeporte", pre="Zara\nPre-Owned",
        sw_corner=("DAFO cruzado", "cada celda usa su fila (lo interno) para responder a su columna (lo externo)"),
        sw_heads=[("Oportunidades (O)", "tendencias externas que pueden subir la demanda o el margen: PESTEL y cinco fuerzas"),
                  ("Amenazas (A)", "tendencias externas que pueden bajar la demanda o el margen: mismas fuentes")],
        sw_sides=[("Fortalezas (F)", "dentro: lo que la empresa hace mejor que sus rivales, con evidencia de la cadena de valor, el VRIO, las cifras"),
                  ("Debilidades (D)", "dentro: lo que hace peor que sus rivales, con el mismo tipo de evidencia")],
        sw_cells=[("FO: ofensiva", "usar una fortaleza para aprovechar una oportunidad: expandirse, lanzar, entrar en un segmento"),
                  ("FA: defensiva", "usar una fortaleza para frenar una amenaza: diferenciarse, fidelizar, defender la cuota"),
                  ("DO: reorientación", "corregir una debilidad para poder aprovechar una oportunidad: aliarse, adquirir, formar"),
                  ("DA: supervivencia", "limitar el daño donde una debilidad se cruza con una amenaza: reducir la exposición, salir")],
        sw_foot="Filas: lo que la empresa controla. Columnas: lo que no controla. Celdas: opciones, aún no decisiones.",
        sw_desc="Descripción: el DAFO cruzado como marco: fortalezas y debilidades en las filas, oportunidades y amenazas en las columnas y, en "
                "cada celda, la postura que da el cruce: ofensiva, defensiva, de reorientación y de supervivencia.",
        si_in="dentro", si_out="fuera",
        si_boxes=[("Fortalezas", "• diseños nuevos en tienda en semanas; los rivales planifican la temporada meses antes\n• buena "
                   "parte de la colección hecha en España o cerca, en lotes pequeños\n• tiendas repuestas dos veces por semana; tienda y online, "
                   "un solo stock\n• caja neta: crece sin deuda"),
                  ("Debilidades", "• Zara aporta cerca del 70% de las ventas del grupo\n• fabricar cerca de España cuesta más por prenda que "
                   "comprar en Asia\n• una imagen de moda rápida reñida con la sostenibilidad"),
                  ("Oportunidades", "• la compra online y omnicanal sigue creciendo\n• reventa, reparación y ropa de segunda mano\n"
                   "• normas de la UE que premiarán una cadena de suministro trazable"),
                  ("Amenazas", "• rivales online ultrarrápidos como Shein\n• normas de la UE sobre residuos textiles y diseño de producto\n"
                   "• vaivenes del coste del algodón y del transporte; geopolítica (salió de Rusia en 2022)")],
        si_desc="Descripción: el DAFO de Inditex en cuatro casillas. Fortalezas: rapidez del diseño a la tienda, producción cerca de España, "
                "reposición dos veces por semana, caja neta. Debilidades: dependencia de Zara, mano de obra más cara, imagen de moda rápida. "
                "Oportunidades: online, reventa, normas de trazabilidad. Amenazas: rivales online ultrarrápidos, normas textiles de la UE, "
                "vaivenes de costes y geopolítica.",
        sx_h=("Dentro: Inditex", "Cuatro opciones", "Fuera: tendencias"),
        sx_in=[("F: una cadena rápida y controlada", "diseño a tienda en semanas, hecha cerca de España, repuesta dos veces por semana", "blue"),
               ("D: dependencia de Zara", "cerca del 70% de las ventas del grupo", "orange"),
               ("D: imagen de moda rápida", "reñida con la sostenibilidad", "orange")],
        sx_out=[("O: crecen online y reventa", "compra omnicanal, segunda mano y reparación", "green"),
                ("A: rivales online ultrarrápidos", "Shein y otros copian diseños a precios más bajos", "red"),
                ("A: normas textiles de la UE", "deberes de diseño, residuos y reciclaje", "red")],
        sx_opts=[("FO ofensiva", "crecer en online y reventa (Zara Pre-Owned) con poco riesgo de stock", 0, 0, "green"),
                 ("FA defensiva", "responder a los ultrarrápidos con rapidez, calidad y una cadena trazable", 0, 1, "blue"),
                 ("DO reorientación", "hacer crecer las demás marcas online y fuera para depender menos de Zara", 1, 0, "orange"),
                 ("DA supervivencia", "reducir residuos y subir las fibras recicladas antes de que apriete la UE", 2, 2, "red")],
        sx_foot="FO y FA se apoyan en una fortaleza; DO y DA trabajan las debilidades. Opciones sacadas de hechos, no el plan del grupo.",
        sx_desc="Descripción: un mapa de las cuatro opciones de Inditex. A la izquierda, una fortaleza y dos debilidades; a la derecha, una "
                "oportunidad y dos amenazas; en el centro, cuatro opciones, cada una unida al hecho interno que usa y a la tendencia a la que "
                "responde: FO y FA usan la cadena rápida, DO responde al crecimiento online dependiendo menos de Zara, DA responde a las normas "
                "textiles de la UE trabajando la imagen.",
        vc_sup="Actividades de apoyo", vc_prim="Actividades primarias", vc_margin=("Margen", "valor − coste"),
        vf_sup=[("Infraestructura de la empresa", "planificación, finanzas, jurídico, dirección y sus sistemas"),
                ("Gestión de recursos humanos", "selección, formación, retribución e incentivos en cada actividad"),
                ("Desarrollo tecnológico", "I+D, diseño de producto y de proceso, TI"),
                ("Aprovisionamiento", "cómo, dónde y a quién se compra cada insumo")],
        vf_prim=[("Logística interna", "recibir, almacenar y mover los insumos"), ("Operaciones", "convertir los insumos en el producto"),
                 ("Logística externa", "almacenar, enviar y entregar al cliente"), ("Marketing y ventas", "fijar precio, promocionar, vender por canales"),
                 ("Servicio", "instalar, reparar, gestionar devoluciones")],
        vf_link="una interrelación: cómo se gestiona una actividad cambia el coste o el valor de otra",
        vf_desc="Descripción: la cadena de valor de Porter como marco: cuatro actividades de apoyo en bandas arriba, cinco actividades primarias en "
                "flechas que llevan al margen y una interrelación discontinua entre marketing y operaciones.",
        vx_cols=("Actividad", "Una cadena media típica", "Inditex", "Difiere"),
        vx_rows=[("Infraestructura", "planificación por temporadas en la sede", "Arteixo; TI que une las tiendas", 1),
                 ("Recursos humanos", "compradores centrales fijan la colección", "los encargados deciden qué pedir", 3),
                 ("Tecnología", "colección diseñada un año antes", "diseño propio; RFID, un solo stock", 2),
                 ("Aprovisionamiento", "grandes pedidos a Asia, con antelación", "tejido en central; fabricantes cerca", 3),
                 ("Logística interna", "envíos masivos por barco", "tejido a talleres propios y cercanos", 1),
                 ("Operaciones", "lotes grandes, lejos", "lotes pequeños, buena parte cerca", 3),
                 ("Logística externa", "pocas entregas grandes por temporada", "reposición dos veces por semana", 3),
                 ("Marketing y ventas", "mucha publicidad; rebajas de temporada", "tiendas en buenas calles; poca publicidad", 2),
                 ("Servicio", "devoluciones en tienda", "devoluciones en todo canal; datos a diseño", 1)],
        vx_foot="Resaltadas: las cuatro actividades donde se construye la rapidez de Inditex. La cadena típica es ilustrativa.",
        vx_desc="Descripción: las nueve actividades de la cadena de valor, comparadas entre una cadena media típica que compra en Asia e Inditex, "
                "con una marca de cuánto difieren: recursos humanos, aprovisionamiento, operaciones y logística externa difieren mucho; tecnología "
                "y marketing, algo; infraestructura, logística interna y servicio, poco.",
        vm_t="€ por prenda con un precio de catálogo de 30 € (ilustrativo)", vm_chain="cadena media (Asia)", vm_idx="Inditex",
        vm_gap="Inditex − cadena",
        vm_rows={"in": "Log. interna (tejido)", "ops": "Operaciones (confección)", "out": "Logística externa", "ms": "Marketing y ventas",
                 "sup": "Actividades de apoyo", "mk": "Rebajas (ingreso perdido)", "mg": "Margen"},
        vm_r=[("Cadena: 60% a precio completo", "30 × (0,60 + 0,40 × 0,6) = **25,20 €**"),
              ("Inditex: 85% a precio completo", "30 × (0,85 + 0,15 × 0,6) = **28,20 €**"),
              ("Coste extra de Inditex", "+1,50 + 0,50 − 0,80 = **+1,20 €** por prenda"),
              ("Margen", "4,20 € frente a **6,00 €**: +1,80 €"),
              ("Por tanto", "operaciones caras compran **precio completo**")],
        vm_desc="Descripción: coste por prenda por actividad de una cadena media que compra en Asia y de Inditex, con un precio de catálogo de 30 "
                "euros: Inditex gasta 1,50 más en operaciones y 0,50 más en logística externa, 0,80 menos en marketing; pierde 1,80 en rebajas "
                "frente a 4,80 y gana un margen de 6,00 frente a 4,20.",
        vl_boxes=[("Tiendas", "los encargados ven qué se vende y piden dos veces por semana"),
                  ("Diseño, Arteixo", "convierte los datos de venta en diseños nuevos"),
                  ("Fábricas cerca de España", "hacen lotes pequeños y reponen lo que se vende"),
                  ("Centros logísticos, España", "clasifican y envían a cada tienda y al online")],
        vl_arrows=["datos de venta", "diseños,\npedidos cortos", "prendas\nterminadas", "dos veces\npor semana"],
        vl_mid="el ciclo dura\nsemanas",
        vl_res=("Lo que compra el ciclo", "Solo una parte de la temporada se compra por adelantado; el resto se fabrica cuando las ventas muestran "
                "qué funciona, así que menos prendas acaban rebajadas. Cada caja por separado se puede copiar; el ciclo no."),
        vl_trad="Una cadena tradicional, para comparar:",
        vl_flow=["temporada planificada con meses de antelación", "lotes grandes lejos", "envío por barco", "lo que no se vende, rebajado"],
        vl_desc="Descripción: el ciclo de Inditex: las tiendas envían datos de venta a diseño en Arteixo, los diseños van a fábricas cercanas en "
                "lotes pequeños, las prendas pasan por los centros logísticos de España y vuelven a las tiendas dos veces por semana; abajo, una "
                "cadena tradicional que planifica con meses de antelación, fabrica lejos, envía por barco y rebaja lo que no vende.",
        vr_res="Recurso o capacidad", vr_out="Resultado si «no»", vr_mean="Qué significa", vr_yes="sí", vr_no="no",
        vr_q=[("¿Valioso?", "baja el coste o sube lo que se paga"), ("¿Raro?", "pocos rivales lo tienen"),
              ("¿Difícil de imitar?", "costoso de copiar, sin sustituto"), ("¿Organización?", "estructura, sistemas, incentivos")],
        vr_o=["Desventaja competitiva", "Paridad competitiva", "Ventaja temporal", "Ventaja no explotada"],
        vr_m=["un coste sin beneficio: corregirlo o dejarlo", "necesario para competir, no basta para ganar", "una salida adelantada hasta que copien",
              "valor que la empresa tiene y no captura"],
        vr_all="sí a las cuatro",
        vr_sus=("Ventaja competitiva sostenible", "dura mientras se mantienen sus fuentes de inimitabilidad: singularidad física, "
                "dependencia de la trayectoria, ambigüedad causal, complejidad social"),
        vr_desc="Descripción: la escalera VRIO como marco: cuatro preguntas en orden (valioso, raro, difícil de imitar, organización); cada no lleva "
                "a un resultado y a su significado; cuatro síes dan una ventaja competitiva sostenible.",
        rc_tan=("Recursos tangibles", "centros logísticos en España, fábricas propias y cercanas, tiendas en calles principales, RFID, caja neta"),
        rc_int=("Recursos intangibles", "diseñadores y equipos comerciales en Arteixo, saber hacer de los encargados, las marcas, confianza con proveedores"),
        rc_cap=("Capacidad: respuesta rápida", "combinarlos para llevar un diseño nuevo a las tiendas en semanas y reponer dos veces por semana"),
        rc_comb="combinar", rc_del="Lo que consigue",
        rc_out=["más ventas a precio completo", "menos stock comprado a ciegas", "género nuevo que hace volver al cliente a menudo"],
        rc_desc="Descripción: los recursos tangibles e intangibles de Inditex se combinan en una capacidad, la respuesta rápida, que da más ventas "
                "a precio completo, menos riesgo de stock y visitas frecuentes del cliente.",
        vt_res="Recurso (Inditex)", vt_out="Resultado",
        vt_rows=[("Tiendas en calles principales, RFID, tienda online", "todas las grandes cadenas los tienen", "Paridad competitiva"),
                 ("Un diseño de éxito", "los rivales lo copian en semanas", "Ventaja temporal"),
                 ("La marca Zara", "construida durante décadas con sus tiendas, con poca publicidad", "Ventaja sostenible"),
                 ("El sistema de respuesta rápida", "diseño, producción cercana, centros y tiendas funcionan como uno", "Ventaja sostenible")],
        vt_foot="Se para en la primera ✕: lo que los rivales pueden comprar da paridad; lo que costó décadas construir dura.",
        vt_desc="Descripción: tabla VRIO de cuatro recursos de Inditex: las tiendas en calles principales, el RFID y la tienda online dan paridad; "
                "un diseño de éxito, una ventaja temporal; la marca Zara y el sistema de respuesta rápida, una ventaja sostenible.",
        im_l="Cada pieza se puede copiar", im_pieces=["proveedores cerca de España", "centros logísticos", "RFID y datos de venta",
                                                       "tiendas en calles principales", "diseñadores propios"],
        im_mid=("La combinación", "todas las piezas funcionando juntas, cada semana, durante décadas"),
        im_r="El conjunto no",
        im_src=[("Dependencia de la trayectoria", "construida paso a paso desde los años setenta: talleres, luego proveedores y centros"),
                ("Ambigüedad causal", "los rivales no saben qué pieza hace que funcione; copiar una sola solo añade coste"),
                ("Complejidad social", "confianza y rutinas entre diseñadores, proveedores y encargados de tienda"),
                ("Organización (la O)", "los encargados deciden los pedidos; diseño trabaja junto a los equipos comerciales")],
        im_desc="Descripción: a la izquierda, las piezas del modelo de Inditex, cada una de las cuales un rival podría copiar; en el centro, su "
                "combinación; a la derecha, por qué el conjunto es difícil de imitar: dependencia de la trayectoria, ambigüedad causal, complejidad "
                "social y una organización hecha para usarlo.",
        bf_steps=["1. Elegir el proceso y su KPI", "2. Encontrar al mejor", "3. Medir la brecha en €", "4. Entender cómo lo consigue",
                  "5. Adaptar y seguir"],
        bf_loop="repetir: el mejor sigue avanzando",
        bf_kpi_lead="Por ejemplo:", bf_kpi_ex=["plazo de entrega", "coste por unidad", "% vendido sin rebaja"],
        bf_kpi_rule="Se elige porque mueve el margen, no porque sea fácil conseguir sus datos.",
        bf_refs=[("Funcional:", "el mejor en esa función, de cualquier sector; los mayores saltos"),   # banda exterior a interior
                 ("Competitivo:", "el mejor rival directo, del mismo grupo estratégico"),
                 ("Interno:", "la mejor unidad, planta o país del grupo; datos a mano")],
        bf_data_t="Datos de una empresa de fuera del grupo:", bf_data=["pagarlos", "alianza con intercambio", "fusión", "contratar a quien la conozca"],
        bf_gap=["KPI del mejor\n− el nuestro", "volumen al\nque se aplica", "€ por unidad\nde KPI", "brecha en €\nal año"],
        bf_gap_note="En euros, la brecha dice si merece la pena cerrarla y cuál cerrar primero.",
        bf_learn=(("Lo que se ve", "el resultado y alguna práctica suelta"), "¿por qué?", ("Lo que lo produce", "un sistema de procesos, personas y rutinas")),
        bf_adapt=[("Copiar solo lo que se ve: añade coste y la brecha sigue abierta", "red"),
                  ("Adaptar el sistema a la propia cadena, recursos y clientes, con objetivo, fecha y responsable", "green")],
        bf_desc="Descripción: el benchmarking en cinco pasos de arriba abajo, cada uno con su detalle a la derecha: el KPI que se elige; los tres "
                "tipos de referencia, del propio grupo a cualquier sector, y cómo conseguir datos de fuera del grupo; la brecha en euros como "
                "producto de tres factores; lo que se ve frente al sistema que lo produce; y adaptar en lugar de copiar. Una flecha vuelve del "
                "paso 5 al 1 porque el mejor sigue avanzando.",
        bk_t="Una cadena de gama media frente a Inditex (cifras ilustrativas)",
        bk_ref=("Referencia elegida", "Inditex: el mejor del grupo estratégico de la cadena (competitivo)"),
        bk_ref2=("También útil", "la mejor tienda de la propia cadena (interno); un líder logístico de otro sector (funcional)"),
        bk_kpis=[("Plazo del diseño a la tienda (semanas; mejor más bajo)", 20, 3, "17 semanas más"),
                 ("Ventas a precio completo (%)", 60, 85, "−25 puntos"),
                 ("Rotaciones de stock al año", 3, 5, "2 rotaciones menos"),
                 ("Peso del online en las ventas (%)", 8, 25, "−17 puntos")],
        bk_leg=("la cadena", "Inditex"),
        bk_desc="Descripción: una cadena de moda de gama media frente a Inditex en cuatro KPI: plazo de 20 semanas frente a 3, ventas a precio "
                "completo del 60% frente al 85%, 3 rotaciones de stock frente a 5, peso del online del 8% frente al 25%.",
        bv_list="valor de catálogo 600 M€",
        bv_sc=[("la cadena hoy", "60% a precio completo"), ("su objetivo", "70% a precio completo"), ("nivel de Inditex", "85% a precio completo")],
        bv_leg=("vendido a precio completo", "vendido con un 40% de descuento"),
        bv_formula=("Ingresos = valor de catálogo × (cuota a precio completo + resto × 0,6)", "600 × (0,60 + 0,40 × 0,6) = **504**\n600 × "
                    "(0,70 + 0,30 × 0,6) = **528**\n600 × (0,85 + 0,15 × 0,6) = **564**"),
        bv_worth=("Lo que vale la brecha", "hasta el nivel de Inditex: 564 − 504 = **60 M€** al año. Objetivo del 70% en 2028: 528 − 504 = "
                  "**24 M€** = 600 × 0,10 × 0,40"),
        bv_desc="Descripción: barras apiladas de ingresos sobre 600 millones de euros de valor de catálogo: 504 millones con un 60% a precio "
                "completo, 528 con un 70% y 564 con el 85% de Inditex; la brecha vale 60 millones al año y el objetivo del 70%, 24 millones.",
        bl_rows=[("La cadena", ["20 semanas del diseño a la tienda", "casi toda la temporada comprada antes de empezar", "más apuestas fallidas",
                                "60% vendido a precio completo"]),
                 ("Inditex", ["unas 3 semanas", "una parte comprada antes, el resto según se vende", "menos apuestas fallidas", "85% vendido a precio completo"])],
        bl_t="Paso 4: cómo lo consigue el mejor",
        bl_adapt=("Paso 5: adaptar, no copiar", "llevar la parte de la colección que más cambia a proveedores cercanos al mercado y bajar su plazo "
                  "a 8 semanas; objetivo del 70% a precio completo en 2028 (+24 M€ al año), seguido en el cuadro de mando integral."),
        bl_desc="Descripción: dos cadenas de causa y efecto: el plazo de 20 semanas de la cadena lleva a comprar casi todo antes, más apuestas "
                "fallidas y un 60% a precio completo; las 3 semanas de Inditex llevan a menos apuestas fallidas y un 85%; abajo, el objetivo "
                "adaptado de la cadena.",
        bf_star=("Estrella", "crecimiento alto, cuota alta\ncaja: más o menos equilibrada\ninvertir para seguir liderando"),
        bf_qm=("Dilema", "crecimiento alto, cuota baja\ncaja: consume mucha\napoyar a pocos, dejar el resto"),
        bf_cow=("Vaca lechera", "crecimiento bajo, cuota alta\ncaja: un gran excedente\nmantener, contener costes"),
        bf_dog=("Perro", "crecimiento bajo, cuota baja\ncaja: poca en ningún sentido\ncosechar, reenfocar o vender"),
        bf_cash="caja", bf_x="Cuota relativa de mercado (escala log.): alta ← 1 → baja", bf_y="Crecimiento del mercado (% anual)",
        bf_hi="alto", bf_lo="bajo", bf_cut="≈10%",
        bf_place=("Situar un negocio", "cuota relativa = ventas propias ÷ las del mayor rival (÷ las del segundo si lideramos); crecimiento = "
                  "el del mercado, no el nuestro; área del círculo = ventas propias"),
        bf_why=("Por qué los ejes son caja", "cuota alta → coste más bajo por la curva de experiencia → caja generada; crecimiento rápido → "
                "capacidad y stock para seguir el ritmo → caja necesaria"),
        bcgf_desc="Descripción: la matriz BCG como marco: crecimiento del mercado en el eje vertical con un corte cerca del 10%, cuota relativa en "
                  "escala logarítmica con un corte en 1; estrellas, dilemas, vacas lecheras y perros con su perfil de caja y flechas de caja de la "
                  "vaca lechera a la estrella y al dilema.",
        bc_cols=["Marca", "Ventas\nmil M€", "Peso en\nel grupo", "Crecim.\nmercado", "Mayor rival\nmil M€", "Cuota\nrelativa", "Casilla"],
        bc_box={"star": "Estrella", "qm": "Dilema", "cow": "Vaca lechera", "dog": "Perro"},
        bc_foot="Cortes: crecimiento del 10%, cuota relativa de 1. Ventas aproximadas de 2015; ellas, los rivales y los crecimientos son "
                "ilustrativos, fijados para reproducir el ejercicio del curso.",
        bc_desc="Descripción: tabla que sitúa las ocho marcas de Inditex de 2015 en la BCG: Zara cuota relativa 2,0 y crecimiento del 5% (vaca "
                "lechera), Bershka 1,5 y 12% (estrella), Stradivarius 1,3 y 2% (vaca lechera), Massimo Dutti, Oysho y Zara Home por debajo de 1 "
                "en mercados que crecen más del 10% (dilemas), Pull&Bear y Uterqüe por debajo de 1 en mercados lentos (perros).",
        bs_t="Peso de cada casilla BCG en las ventas de Inditex de 2015 (ventas aproximadas)",
        bs_rows=[("cow", "Vacas lecheras", ["zara", "strad"], "generan la caja"),
                 ("star", "Estrella", ["bershka"], "equilibrada: mantener el liderazgo"),
                 ("qm", "Dilemas", ["md", "zh", "oysho"], "consumen caja: apoyar a pocos"),
                 ("dog", "Perros", ["pb", "ut"], "poca caja: decidir uno a uno")],
        bs_cash="caja", bs_unit="(ventas, mil M€)",
        bs_note=("Lectura", "las vacas pesan más de cinco veces lo que los dilemas: hay caja para todos, así que la decisión es dónde rinde más."),
        bs_desc="Descripción: cuatro barras horizontales con el peso de cada casilla BCG en las ventas de Inditex de 2015: vacas lecheras 71% "
                "(Zara 65%, Stradivarius 6%), estrella 9% (Bershka), dilemas 13% (Massimo Dutti, Zara Home, Oysho), perros 7% (Pull&Bear, "
                "Uterqüe menos del 1%); flechas discontinuas de caja van de las vacas a la estrella y a los dilemas.",
        bd_cols=[("Uterqüe", ["ventas de 0,1 mil M€, menos del 1% del grupo", "cuota relativa 0,10", "crecimiento del mercado 3%"],
                  [("Cosechar", "inversión mínima, recoger la caja"), ("Reenfocar", "un nicho rentable"), ("Integrar o vender", "llevarla a otra marca")],
                  2, "Inditex la integró en Massimo Dutti, una marca de gama alta con clientes parecidos: sus ventas siguieron, sus costes propios no."),
                 ("Pull&Bear", ["ventas de 1,4 mil M€, 7% del grupo", "cuota relativa 0,70", "crecimiento del mercado 4%"],
                  [("Mirar el margen", "cuota no es beneficio"), ("Mirar la GE", "tamaño, márgenes, marca"), ("Después decidir", "corregir, mantener o cosechar")],
                  -1, "Perro según los dos datos de la BCG, pero grande y con clientes propios: la matriz lo señala, no lo decide. Inditex la mantuvo.")],
        bd_opts="Opciones para un perro", bd_opts2="Antes de decidir", bd_desc="Descripción: los dos perros del ejercicio de 2015: Uterqüe, muy pequeña en un mercado lento, con las "
                "tres opciones para un perro y la que eligió Inditex, integrarla en Massimo Dutti; Pull&Bear, perro según las cifras pero grande, "
                "donde antes hay que mirar el margen y la GE.",
        gf_rows=["Alto", "Medio", "Bajo"], gf_cols=["Fuerte", "Media", "Débil"],
        gf_x="Posición competitiva (interna)", gf_y="Atractivo de la industria (externo)",
        gf_leg=[("green", "invertir y crecer"), ("orange", "selectiva"), ("red", "cosechar o desinvertir")],
        gf_a=("Factores de atractivo", "tamaño y crecimiento del mercado, márgenes, rivalidad, barreras de entrada, riesgo (cinco fuerzas)"),
        gf_p=("Factores de posición", "cuota relativa, marca, calidad, posición en costes, distribución (cadena de valor, VRIO)"),
        gf_s=("Cada eje es una puntuación ponderada", "Σ peso × nota (de 1 a 5), con pesos que suman 1; bajo por debajo de 2,33, alto por encima de 3,67"),
        gf_desc="Descripción: la matriz McKinsey/GE como marco: nueve celdas coloreadas en tres zonas, el atractivo en el eje vertical y la "
                "posición en el horizontal, con los factores y la puntuación ponderada que construyen cada eje.",
        gs_a="Atractivo", gs_p="Posición", gs_bands_a=["bajo", "medio", "alto"], gs_bands_p=["débil", "media", "fuerte"],
        gs_f={"size": "tamaño", "growth": "crecim.", "margins": "márgenes", "rivalry": "rivalidad", "barriers": "barreras",
              "share": "cuota rel.", "brand": "marca", "speed": "rapidez", "stores": "tiendas"},
        gs_verdict=("Veredicto GE", "atractivo alto (3,95) × posición fuerte (4,50): la celda superior izquierda, invertir y crecer. "
                    "La rivalidad es el factor débil: intensa, nota 2."),
        gs_bcg=("Comparar con la BCG", "allí es vaca lechera porque su mercado crece despacio; la GE añade tamaño, márgenes y "
                "barreras, así que Zara sigue mereciendo inversión."),
        gs_desc="Descripción: dos barras apiladas en una escala de 1 a 5: el atractivo de la industria de Zara suma 3,95 (alto) y su posición "
                "competitiva 4,50 (fuerte), lo que la sitúa en la celda de invertir y crecer.",
        gz_zones=[("Invertir y crecer", "un presupuesto para crecer", "green"), ("Selectiva", "dinero solo con un fin claro", "orange"),
                  ("Cosechar o desinvertir", "recoger la caja, o replantear y salir", "red")],
        gz_notes=["la única marca en la esquina superior izquierda", "", "Uterqüe acabó integrada en Massimo Dutti"],
        gz_foot="A = atractivo de la industria, P = posición competitiva: puntuaciones ponderadas de 1 a 5 (ilustrativas, según el ejercicio del curso de 2010).",
        gz_desc="Descripción: las marcas de Inditex repartidas en las tres zonas de la GE con sus dos puntuaciones: invertir y crecer, Zara sola; "
                "selectiva, Bershka, Stradivarius, Zara Home, Pull&Bear y Massimo Dutti; cosechar o desinvertir, Oysho y Uterqüe.",
        gv_bcg="BCG: solo crecimiento y cuota", gv_q=["estrella", "dilema", "vaca", "perro"], gv_ge="GE: factores ponderados",
        gv_bcg_v="perro: cosechar", gv_ge_v="centro: invertir de forma selectiva",
        gv_axes_b=("cuota", "crecimiento"), gv_axes_g=("posición", "atractivo"),
        gv_rows=[("Atractivo 2,70", "tamaño 4, crecimiento 2, márgenes 3, rivalidad 2, barreras 2"),
                 ("Posición 3,40", "cuota relativa 2, marca 4, rapidez 4, tiendas 4"),
                 ("Por qué difieren", "la GE cuenta el mercado grande, la marca y la plataforma común del grupo; la BCG solo ve 0,70 y 4%")],
        gv_desc="Descripción: Pull&Bear en dos matrices: en la BCG, cuota relativa 0,70 y crecimiento del mercado del 4%, un perro que cosechar; "
                "en la GE, atractivo 2,70 y posición 3,40, la celda central, invertir de forma selectiva.",
        af_rows=["Dominante", "Fuerte", "Favorable", "Débil", "Marginal"],
        af_cols=["Nuevo", "Crecimiento", "Madurez", "Declive"],
        af_x="Madurez del sector (etapa del ciclo de vida)", af_y="Posición competitiva",
        af_ir="sube el riesgo sectorial", af_cr="sube el riesgo competitivo",
        af_z=[("Zona I: desarrollo natural", "invertir para crecer con el mercado, o mantener el liderazgo y generar caja", "green"),
              ("Zona II: desarrollo selectivo", "mejorar la posición, buscar un nicho o demostrar el negocio antes de invertir más", "orange"),
              ("Zona III: retirada", "cosechar la caja, vender o cerrar", "red")],
        af_desc="Descripción: la matriz de Arthur D. Little como marco: cuatro etapas de madurez del sector frente a cinco posiciones competitivas, "
                "celdas coloreadas en tres zonas, flechas que muestran el riesgo sectorial que sube hacia los sectores nuevos y el riesgo "
                "competitivo que sube hacia las posiciones débiles, y la estrategia de cada zona.",
        ad_lt="Sectores maduros: la posición decide la zona",
        ad_mature=[(0, "Zara", "moda generalista", "Zona I: mantener el liderazgo, financiar el grupo"),
                   (2, "Zara Home", "hogar", "Zona II: un nicho u online, de forma selectiva"),
                   (4, "Uterqüe", "complementos", "Zona III: retirada, integrada en Massimo Dutti")],
        ad_rt="Sectores más jóvenes",
        ad_other=[("Oysho en deporte", "crecimiento × favorable", "Zona I: invertir para crecer con el mercado", "green"),
                  ("Zara Pre-Owned", "nuevo × débil", "Zona II: una prueba con plazo", "orange")],
        ad_note="Oysho y Zara Home son ambas favorables: el mercado que crece sube a Oysho a la zona I.",
        ad_desc="Descripción: a la izquierda, una escalera de cinco posiciones competitivas en sectores maduros: Zara, dominante, en la zona I; "
                "Zara Home, favorable, en la zona II; Uterqüe, marginal, en la zona III. A la derecha, dos negocios de sectores más jóvenes: Oysho "
                "en deporte, crecimiento y favorable, zona I; Zara Pre-Owned, nuevo y débil, zona II.",
        al_stages=["Nuevo", "Crecimiento", "Madurez", "Declive"], al_sales="ventas del sector",
        al_cards=[("Zara Pre-Owned", "nuevo × débil: los dos riesgos altos. Zona II: una prueba con plazo", "orange"),
                  ("Oysho (deporte)", "crecimiento × favorable. Zona I: invertir para crecer con el mercado", "green"),
                  ("Zara", "madurez × dominante: los dos riesgos bajos. Zona I: mantener y financiar el resto", "green"),
                  ("Zara Home", "madurez × favorable. Zona II: crecer de forma selectiva, un nicho u online", "orange"),
                  ("Uterqüe", "madurez × marginal: riesgo competitivo alto. Zona III: retirada", "red")],
        al_desc="Descripción: el ciclo de vida del sector con cinco negocios de Inditex: Zara Pre-Owned en la etapa nueva, Oysho en deporte en "
                "crecimiento, Zara, Zara Home y Uterqüe en madurez; las tarjetas dan la posición, el riesgo y la zona de cada uno.",
    ),
}


def _bn(L, v):
    """A € bn figure without the unit: 13.6 / 13,6."""
    return num(L, v, 1)


# ------------------------------------------------------------------ 4.1 SWOT
def _cross(s, corner, heads, sides, cells, foot, top=8, hh=72, rh=104):
    L0, LW = 10, 170
    c1, c2, CW = 188, 414, 216
    r1 = top + hh + 8
    r2 = r1 + rh + 6
    s.box(L0, top, LW, hh, corner[1], tone="none", title=corner[0], size=10, title_size=12)
    s.box(c1, top, CW, hh, heads[0][1], tone="green", title=heads[0][0], size=10, title_size=11)
    s.box(c2, top, CW, hh, heads[1][1], tone="red", title=heads[1][0], size=10, title_size=11)
    s.box(L0, r1, LW, rh, sides[0][1], tone="blue", title=sides[0][0], size=10, title_size=11)
    s.box(L0, r2, LW, rh, sides[1][1], tone="orange", title=sides[1][0], size=10, title_size=11)
    for (x, y), (t, b), c in zip([(c1, r1), (c2, r1), (c1, r2), (c2, r2)], cells, ["green", "blue", "orange", "red"]):
        s.rect(x, y, CW, rh, fill="white", stroke=c, sw=1.4)
        s.rect(x, y, 6, rh, fill=c, stroke=c, rx=3)
        s.box(x + 6, y, CW - 6, rh, b, tone="none", title=t, size=10.5, title_size=11, color="fg")
    s.text(320, r2 + rh + 18, foot, size=10, color="muted", italic=True)


def fig_swot_frame(L):
    """The framework: the cross-SWOT with no company, where each box comes from and the four postures."""
    w = W[L]
    s = Svg(640, 330, w["sw_desc"])
    _cross(s, w["sw_corner"], w["sw_heads"], w["sw_sides"], w["sw_cells"], w["sw_foot"])
    return s.render()


def ex_swot_items(L):
    """Case: Inditex's SWOT, one public fact per item."""
    w = W[L]
    s = Svg(640, 306, w["si_desc"])
    c1, c2, CW = 34, 336, 296
    r1, r2, RH = 6, 156, 142
    tones = ["blue", "orange", "green", "red"]
    for (x, y), (t, b), tone in zip([(c1, r1), (c2, r1), (c1, r2), (c2, r2)], w["si_boxes"], tones):
        s.box(x, y, CW, RH, b, tone=tone, title=t, size=10.5, title_size=11.5, align="start", valign="top", pad=14)
    s.vtext(16, r1 + RH / 2, w["si_in"], size=10.5, color="muted")
    s.vtext(16, r2 + RH / 2, w["si_out"], size=10.5, color="muted")
    return s.render()


def ex_swot_cross(L):
    """Case: a map of Inditex's four options, each joined to the inside fact it uses (left) and the trend it answers (right)."""
    w = W[L]
    s = Svg(640, 322, w["sx_desc"])
    LX, SW, RX, MX, MW = 10, 170, 460, 224, 192
    sy, sh = [30, 124, 218], 76
    my, mh = [30, 98, 166, 234], 60
    for x, t in ((LX + SW / 2, w["sx_h"][0]), (MX + MW / 2, w["sx_h"][1]), (RX + SW / 2, w["sx_h"][2])):
        s.text(x, 17, t, size=11, bold=True, color="muted")
    for side, X, stripe in (("sx_in", LX, LX), ("sx_out", RX, RX + SW - 6)):
        for (t, b, tone), y in zip(w[side], sy):
            s.rect(X, y, SW, sh, fill="white", stroke=tone, sw=1.3)
            s.rect(stripe, y, 6, sh, fill=tone, stroke=tone, rx=3)
            s.box(X + (6 if X == LX else 0), y, SW - 6, sh, b, title=t, tone="none", size=10, title_size=10.5, pad=8)
    for k, ((t, b, i, o, tone), y) in enumerate(zip(w["sx_opts"], my)):
        c = y + mh / 2
        a = sy[i] + sh / 2 + ((k - 0.5) * 12 if i == 0 else 0)
        z = sy[o] + sh / 2 + ((k - 1) * 12 if o == 0 else 0)
        s.path("M%d,%.1f C%d,%.1f %d,%.1f %d,%.1f" % (LX + SW + 1, a, LX + SW + 26, a, MX - 26, c, MX - 3, c), color=tone, sw=1.8, head="end")
        s.path("M%d,%.1f C%d,%.1f %d,%.1f %d,%.1f" % (MX + MW + 1, c, MX + MW + 26, c, RX - 26, z, RX - 3, z), color=tone, sw=1.8, head="end")
        s.box(MX, y, MW, mh, b, title=t, tone=tone, size=10, title_size=10.5, pad=8)
    s.text(320, 314, w["sx_foot"], size=10, color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ 4.2 value chain
def _chain(s, w, sup, prim, link, X0=10, X1=540, top=6):
    s.text(X0, top + 12, w["vc_sup"], size=11, bold=True, color="blue", anchor="start")
    for i, (t, note) in enumerate(sup):
        y = top + 20 + i * 34
        s.rect(X0, y, X1 - X0, 30, fill="blue_s", stroke="blue", rx=4)
        s.text(X0 + 8, y + 19, t, size=10.5, bold=True, anchor="start")
        if text_width(note, 10) > X1 - X0 - 200:
            raise ValueError("support note too wide: " + note)
        s.text(X0 + 192, y + 19, note, size=10, anchor="start")
    py, ph = top + 178, 112
    s.text(X0, py - 7, w["vc_prim"], size=11, bold=True, color="orange", anchor="start")
    cw = (X1 - X0) / 5
    for i, (t, note) in enumerate(prim):
        x = X0 + i * cw
        notch = 0 if i == 0 else 10
        pts = [(x, py), (x + cw - 2, py), (x + cw + 8, py + ph / 2), (x + cw - 2, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        if i == 4:
            pts = [(x, py), (x + cw, py), (x + cw, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        s.polygon(pts, fill="orange_s", stroke="orange", sw=1.2)
        tx = x + cw / 2 + 3
        yy = py + 18
        for ln in wrap(t, cw - 26, 10.5, True):
            s.text(tx, yy, ln, size=10.5, bold=True)
            yy += 13
        yy += 4
        for ln in wrap(note, cw - 30, 9.5):
            s.text(tx, yy, ln, size=9.5)
            yy += 12
    top_m = top + 20
    s.polygon([(546, top_m), (590, top_m), (632, (top_m + py + ph) / 2), (590, py + ph), (546, py + ph)], fill="green_s", stroke="green", sw=1.4)
    my = (top_m + py + ph) / 2
    s.text(584, my - 4, w["vc_margin"][0], size=12, bold=True, color="green")
    s.text(584, my + 12, w["vc_margin"][1], size=9.5, color="green")
    mx = X0 + 3 * cw + cw / 2 + 3
    ox = X0 + 1 * cw + cw / 2 + 3
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (mx, py + ph + 1, mx, py + ph + 14, ox, py + ph + 14, ox, py + ph + 1),
           color="blue", sw=1.5, dash="5 3", head="end")
    s.text((mx + ox) / 2, py + ph + 32, link, size=10.5, color="blue", bold=True)


def fig_vc_frame(L):
    """The framework: Porter's value chain with what each activity covers, the margin and a link."""
    w = W[L]
    s = Svg(640, 334, w["vf_desc"])
    _chain(s, w, w["vf_sup"], w["vf_prim"], w["vf_link"])
    return s.render()


def ex_vc_chain(L):
    """Case: the nine activities side by side, a typical chain against Inditex, with how far each one differs."""
    w = W[L]
    s = Svg(640, 334, w["vx_desc"])
    XA, XC, XI, XD, RH = 10, 150, 362, 604, 27
    cw = [(XC, XI - XC - 10), (XI, XD - XI - 30)]
    for x, t, a in ((XA, w["vx_cols"][0], "start"), (XC, w["vx_cols"][1], "start"), (XI, w["vx_cols"][2], "start"), (XD, w["vx_cols"][3], "middle")):
        s.text(x, 16, t, size=10.5, bold=True, color="blue" if t == w["vx_cols"][2] else "muted", anchor=a)
    s.line(XA, 23, 630, 23, color="line")
    y = 26
    for gi, (gname, tone, rws) in enumerate(((w["vc_sup"], "blue", w["vx_rows"][:4]), (w["vc_prim"], "orange", w["vx_rows"][4:]))):
        s.text(XA, y + 13, gname, size=10.5, bold=True, color=tone, anchor="start")
        y += 19
        for act, chain, idx, d in rws:
            if d == 3:
                s.rect(XA - 4, y, 628, RH - 3, fill="green_s", stroke="green_s", rx=4)
            s.rect(XA, y + 4, 4, RH - 11, fill=tone, stroke=tone, rx=1)
            s.text(XA + 10, y + 16, act, size=10, bold=True, anchor="start")
            for (x, mw), t, c in zip(cw, (chain, idx), ("muted", "fg")):
                if text_width(t, 10, c == "fg") > mw:
                    raise ValueError("value-chain cell too wide: " + t)
                s.text(x, y + 16, t, size=10, color=c, bold=c == "fg", anchor="start")
            for k in range(3):
                s.circle(XD - 13 + 13 * k, y + 12, 4.5, tone="solid_green" if k < d else "white")
            y += RH
        y += 4
    s.text(XA, y + 12, w["vx_foot"], size=10, color="muted", italic=True, anchor="start")
    return s.render()


def ex_vc_margin(L):
    """Case: cost per garment by activity, a chain sourcing in Asia against Inditex, with markdowns and margin."""
    w = W[L]
    s = Svg(640, 300, w["vm_desc"])
    s.text(10, 16, w["vm_t"], size=11, bold=True, anchor="start")
    s.legend(14, 36, [("orange", w["vm_chain"]), ("blue", w["vm_idx"])], size=10)
    s.text(352, 36, w["vm_gap"], size=9.5, bold=True, color="muted", anchor="end")
    rev_c, rev_i = LIST * (FP_CHAIN + (1 - FP_CHAIN) * (1 - OFF)), LIST * (FP_IDX + (1 - FP_IDX) * (1 - OFF))
    cost_c, cost_i = sum(a for _, a, _ in VC), sum(b for _, _, b in VC)
    data = VC + [("mk", LIST - rev_c, LIST - rev_i), ("mg", rev_c - cost_c, rev_i - cost_i)]
    X, k, y0, rh = 150, 14, 50, 33
    for i, (key, a, b) in enumerate(data):
        y = y0 + i * rh + (8 if i >= 5 else 0)
        lc = {"mk": "red", "mg": "green"}.get(key, "fg")
        s.text(X - 8, y + 15, w["vm_rows"][key], size=10, bold=True, anchor="end", color=lc)
        for j, (v, c) in enumerate([(a, "orange"), (b, "blue")]):
            yy = y + 2 + j * 13
            s.rect(X, yy, k * v, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + k * v + 5, yy + 9.5, num(L, v), size=9.5, bold=True, anchor="start")
        g = b - a
        good = g < 0 if key not in ("mg",) else g > 0
        s.text(352, y + 16, "0" if abs(g) < 1e-9 else money(L, g, sign=True), size=10.5, bold=True,
               color="muted" if abs(g) < 1e-9 else ("green" if good else "red"), anchor="end")
    s.line(14, y0 + 5 * rh + 1, 352, y0 + 5 * rh + 1, color="line", sw=1)
    s.line(X, y0 - 4, X, y0 + 7 * rh + 4, color="muted", sw=1.2)
    rows(s, 372, 26, 262, w["vm_r"], rh=52, size=10)
    return s.render()


def ex_vc_links(L):
    """Case: the loop that links Inditex's stores, design, nearby factories and logistics centres; a traditional chain for contrast."""
    w = W[L]
    s = Svg(640, 318, w["vl_desc"])
    bw, bh = 160, 66
    pos = [(14, 16), (272, 16), (272, 156), (14, 156)]
    tones = ["blue", "purple", "orange", "green"]
    for (x, y), (t, b), tone in zip(pos, w["vl_boxes"], tones):
        s.box(x, y, bw, bh, b, title=t, tone=tone, size=10, title_size=11, pad=10)
    a = w["vl_arrows"]
    s.arrow(176, 49, 270, 49, color="fg", sw=1.5)
    s.text(223, 42, a[0], size=9.5, color="fg")
    s.arrow(352, 84, 352, 154, color="fg", sw=1.5)
    s.text(358, 119, a[1], size=9.5, color="fg", anchor="start", valign="middle")
    s.arrow(270, 189, 176, 189, color="fg", sw=1.5)
    s.text(223, 206, a[2], size=9.5, color="fg", valign="middle")
    s.arrow(94, 154, 94, 84, color="fg", sw=1.5)
    s.text(88, 119, a[3], size=9.5, color="fg", anchor="end", bold=True, valign="middle")
    s.text(223, 119, w["vl_mid"], size=11, bold=True, color="blue", valign="middle")
    s.box(452, 16, 178, 206, w["vl_res"][1], title=w["vl_res"][0], tone="green", size=10, title_size=11, align="start", pad=10)
    s.text(14, 250, w["vl_trad"], size=10.5, bold=True, color="muted", anchor="start")
    s.flow(w["vl_flow"], 14, 260, 616, 46, gap=22, tones=["grey"] * 4, size=10)
    return s.render()


# ------------------------------------------------------------------ 4.3 VRIO
def fig_vrio_frame(L):
    """The framework: the VRIO ladder, generic, with outcomes and what they mean."""
    w = W[L]
    s = Svg(640, 338, w["vr_desc"])
    QX, QW, OX, OW, EX, EW = 20, 196, 262, 178, 454, 176
    s.box(QX, 4, QW, 26, w["vr_res"], tone="grey", size=11.5, bold=True)
    s.text(OX + OW / 2, 23, w["vr_out"], size=11, color="muted", bold=True)
    s.text(EX + EW / 2, 23, w["vr_mean"], size=11, color="muted", bold=True)
    outs_t = ["red", "grey", "orange", "purple"]
    prev = 30
    for i in range(4):
        y = 48 + i * 58
        s.arrow(QX + QW / 2, prev + 2, QX + QW / 2, y - 2, color="green", sw=1.4)
        if i:
            s.text(QX + QW / 2 + 6, y - 6, w["vr_yes"], size=10, color="green", bold=True, anchor="start")
        q, d = w["vr_q"][i]
        s.box(QX, y, QW, 38, d, title=q, tone="blue", size=10, title_size=11, pad=6)
        s.arrow(QX + QW + 1, y + 19, OX - 1, y + 19, color="red", sw=1.4)
        s.text((QX + QW + OX) / 2, y + 13, w["vr_no"], size=10, color="red", bold=True)
        s.box(OX, y, OW, 38, w["vr_o"][i], tone=outs_t[i], size=10.5, bold=True)
        s.line(OX + OW + 1, y + 19, EX - 1, y + 19, color="line", sw=1.1)
        s.box(EX, y, EW, 38, w["vr_m"][i], tone="white", size=10, pad=8)
        prev = y + 38
    s.arrow(QX + QW / 2, prev + 2, QX + QW / 2, 280, color="green", sw=1.4)
    s.text(QX + QW / 2 + 6, 278, w["vr_all"], size=10, color="green", bold=True, anchor="start")
    s.box(QX, 282, 610, 52, w["vr_sus"][1], title=w["vr_sus"][0], tone="green", size=10.5, title_size=11.5, pad=14)
    return s.render()


def ex_vrio_resources(L):
    """Case: Inditex's tangible and intangible resources combine into one capability, quick response, and what it delivers."""
    w = W[L]
    s = Svg(640, 262, w["rc_desc"])
    s.box(10, 16, 200, 106, w["rc_tan"][1], title=w["rc_tan"][0], tone="grey", size=10, title_size=11)
    s.box(10, 140, 200, 106, w["rc_int"][1], title=w["rc_int"][0], tone="grey", size=10, title_size=11)
    s.box(262, 66, 156, 130, w["rc_cap"][1], title=w["rc_cap"][0], tone="solid_blue", size=10.5, title_size=11.5)
    s.arrow(211, 69, 261, 100, color="blue", sw=1.4)
    s.arrow(211, 193, 261, 162, color="blue", sw=1.4)
    s.text(232, 135, w["rc_comb"], size=10, color="blue", bold=True)
    s.text(530, 14, w["rc_del"], size=11, bold=True, color="green")
    for i, t in enumerate(w["rc_out"]):
        y = 26 + i * 76
        s.box(450, y, 180, 62, t, tone="green", size=10.5, bold=True)
        s.path("M419,131 L432,131 L432,%d L449,%d" % (y + 31, y + 31), color="green", sw=1.2, head="end")
    return s.render()


def ex_vrio_table(L):
    """Case: the VRIO ladder run on four Inditex resources."""
    w = W[L]
    s = Svg(640, 304, w["vt_desc"])
    marks = [["y", "n", "", ""], ["y", "y", "n", ""], ["y", "y", "y", "y"], ["y", "y", "y", "y"]]
    tones = ["grey", "orange", "green", "green"]
    cols = [("V", 265), ("R", 312), ("I", 359), ("O", 406)]
    s.text(10, 22, w["vt_res"], size=10.5, bold=True, color="muted", anchor="start")
    for t, x in cols:
        s.text(x, 22, t, size=12, bold=True, color="blue")
    s.text(535, 22, w["vt_out"], size=10.5, bold=True, color="muted")
    for i, ((r, d, out), mk, tone) in enumerate(zip(w["vt_rows"], marks, tones)):
        y = 32 + i * 62
        s.box(10, y, 232, 54, d, title=r, tone="white", size=10, title_size=10.5, align="start")
        for (t, x), m in zip(cols, mk):
            if m == "y":
                s.circle(x, y + 27, 11, tone="solid_green", text="✓", size=11, bold=True)
            elif m == "n":
                s.circle(x, y + 27, 11, tone="solid_red", text="✕", size=11, bold=True)
            else:
                s.text(x, y + 31, "–", size=12, color="line")
        s.box(440, y + 7, 190, 40, out, tone=tone, size=10.5, bold=True)
    s.text(320, 292, w["vt_foot"], size=10.5, color="fg")
    return s.render()


def ex_vrio_inimit(L):
    """Case: each piece of Inditex's model can be copied; the combination cannot, for four reasons."""
    w = W[L]
    s = Svg(640, 290, w["im_desc"])
    s.text(100, 16, w["im_l"], size=11, bold=True, color="muted")
    for i, t in enumerate(w["im_pieces"]):
        s.box(10, 26 + i * 50, 180, 40, t, tone="grey", size=10.5)
    s.path("M194,46 L206,46 L206,226 L194,226", color="blue", sw=1.4)
    s.arrow(206, 136, 236, 136, color="blue", sw=1.4)
    s.box(238, 84, 150, 104, w["im_mid"][1], title=w["im_mid"][0], tone="solid_blue", size=10.5, title_size=11.5)
    s.text(520, 16, w["im_r"], size=11, bold=True, color="green")
    for i, (t, b) in enumerate(w["im_src"]):
        y = 26 + i * 64
        tone = "blue" if i == 3 else "green"
        s.box(414, y, 216, 60, b, title=t, tone=tone, size=9.5, title_size=10.5, pad=8)
        s.path("M389,136 L401,136 L401,%d L413,%d" % (y + 28, y + 28), color="green" if i < 3 else "blue", sw=1.2, head="end")
    return s.render()


# ------------------------------------------------------------------ 4.4 benchmarking
def fig_bm_frame(L):
    """The framework as five rows, top to bottom. Each row is a step (blue tab on the left) fused to the panel that explains it:
    1 example KPIs and the rule for picking one; 2 the three kinds of reference as nested scopes (own group inside the industry inside
    any industry) and how to get data from outside the group; 3 the gap in € as a product of three factors; 4 what shows against the
    system that produces it; 5 copy (no) against adapt (yes). Steps flow down; one arrow runs from step 5's edge back to step 1's."""
    from svg import esc
    w = W[L]
    s = Svg(640, 100, w["bf_desc"])
    LX, SX, SW, PX, PX1, CX0, CX1, GAP = 34, 44, 128, 166, 620, 184, 608, 20   # loop line, step tab, panel, panel content
    CW, BODY, SEC, HEAD, CH, PAD = CX1 - CX0, 10.5, 10, 12, 19, 11

    def fits(text, width, size, bold=False):
        if text_width(text, size, bold) > width * WRAP:
            raise ValueError("benchmarking figure: text too wide: " + text)

    def chips(items, y, tone, lead=None):
        """Pills in a row from the panel's left, after a muted lead-in if given; wraps at its right edge. Returns the bottom."""
        cx, cy = CX0, y
        if lead:
            s.text(cx, cy + CH / 2, lead, size=SEC, color="muted", anchor="start", valign="middle")
            cx += text_width(lead, SEC) / WRAP + 6
        for text in items:
            wd = text_width(text, BODY) + 16
            if cx > CX0 and cx + wd > CX1:
                cx, cy = CX0, cy + CH + 6
            s.rect(cx, cy, wd, CH, fill=TONE_S[tone], stroke=tone if tone != "grey" else "line", rx=CH / 2, sw=1.2)
            s.text(cx + wd / 2, cy + CH / 2, text, size=BODY, valign="middle")
            cx += wd + 6
        return cy + CH

    def row_kpi(y):
        b = chips(w["bf_kpi_ex"], y, "blue", lead=w["bf_kpi_lead"])
        return _lines(s, CX0, b + 17, w["bf_kpi_rule"], CW, BODY, max_lines=1) + 4

    def row_refs(y):
        LH, IH, M, IN = 21, 23, 6, 11            # band label height, inner box height, bottom margin, inset per level
        hs = [2 * LH + IH + 2 * M, LH + IH + M, IH]
        for i, ((name, desc), hh, fill) in enumerate(zip(w["bf_refs"], hs, ["#ffffff", C["blue_s"], "#d5e0fa"])):
            x, yy, ww = CX0 + i * IN, y + i * LH, CW - 2 * i * IN
            s.rect(x, yy, ww, hh, fill=fill, stroke="blue", rx=7, sw=1.2)
            fits(name + " " + desc, ww - 18, BODY)
            s.raw('<text x="%s" y="%s" font-size="%s" fill="%s"><tspan font-weight="700" fill="%s">%s</tspan> %s</text>' % (
                x + 9, yy + (15 if i < 2 else IH / 2 + 4), BODY, C["fg"], C["blue"], esc(name), esc(desc)))
        s.text(CX0, y + hs[0] + 19, w["bf_data_t"], size=SEC, color="muted", anchor="start")
        return chips(w["bf_data"], y + hs[0] + 25, "grey")

    def row_gap(y):
        OP = 20
        need = [max(text_width(ln, BODY, i == 3) for ln in t.split("\n")) / WRAP + 22 for i, t in enumerate(w["bf_gap"])]
        bws = [n * (CW - 3 * OP) / sum(need) for n in need]
        ls = [wrap(t, (bw - 14) * WRAP, BODY, i == 3) for i, (t, bw) in enumerate(zip(w["bf_gap"], bws))]
        bh = max(len(l) for l in ls) * 13 + 16
        x = CX0
        for i, (l, bw) in enumerate(zip(ls, bws)):
            s.rect(x, y, bw, bh, fill="orange" if i == 3 else "orange_s", stroke="orange", rx=7, sw=1.2)
            s.text(x + bw / 2, y + bh / 2, "\n".join(l), size=BODY, bold=i == 3, color="#ffffff" if i == 3 else "fg",
                   valign="middle", lh=13 / BODY)
            if i < 3:
                s.text(x + bw + OP / 2, y + bh / 2, "×" if i < 2 else "=", size=14, bold=True, color="muted", valign="middle")
            x += bw + OP
        return _lines(s, CX0, y + bh + 17, w["bf_gap_note"], CW, BODY, max_lines=1) + 4

    def row_learn(y):
        (t1, b1), why, (t2, b2) = w["bf_learn"]
        AW = 76
        bw = (CW - AW) / 2
        n = max(len(wrap(b, (bw - 20) * WRAP, BODY)) for b in (b1, b2))
        bh = 46 + (n - 1) * 13
        for x, t, b, tone in ((CX0, t1, b1, "grey"), (CX0 + bw + AW, t2, b2, "blue")):
            fits(t, bw - 20, HEAD, True)
            s.rect(x, y, bw, bh, fill=TONE_S[tone], stroke=tone if tone != "grey" else "line", rx=7, sw=1.2)
            s.text(x + 10, y + 18, t, size=HEAD, bold=True, color=tone if tone != "grey" else "fg", anchor="start")
            _lines(s, x + 10, y + 34, b, bw - 20, BODY, lh=13)
        s.arrow(CX0 + bw + 4, y + bh / 2, CX0 + bw + AW - 4, y + bh / 2, color="muted", sw=1.4)
        fits(why, AW - 8, SEC)
        s.text(CX0 + bw + AW / 2, y + bh / 2 - 7, why, size=SEC, color="muted")
        return y + bh

    def row_adapt(y):
        for text, tone in w["bf_adapt"]:
            s.icon("cross" if tone == "red" else "check", CX0 + 9, y + 9, size=18, color=tone)
            last = _lines(s, CX0 + 26, y + 13, text, CW - 26, BODY, lh=13, max_lines=2)
            y = last + 13
        return last + 4

    y, mids = 16, []
    for i, (title, draw) in enumerate(zip(w["bf_steps"], (row_kpi, row_refs, row_gap, row_learn, row_adapt))):
        i0 = len(s.els)
        bottom = draw(y + PAD)
        tl = wrap(title, (SW - 20) * WRAP, HEAD, True)
        h = max(bottom + PAD - y, len(tl) * 15 + 22)
        if h > bottom + PAD - y:                                                  # a taller tab: centre the panel's content on it
            s.els[i0:] = ['<g transform="translate(0 %s)">' % round((h - bottom - PAD + y) / 2, 1)] + s.els[i0:] + ["</g>"]
        s.rect(PX, y, PX1 - PX, h, fill="grey", stroke="line", rx=7, sw=1.2)      # the panel, fused under the step's tab
        s.rect(SX, y, SW, h, fill="blue_s", stroke="blue", rx=7, sw=1.2)
        s.els[i0:i0] = s.els[-2:]
        del s.els[-2:]
        s.text(SX + 10, y + h / 2, "\n".join(tl), size=HEAD, bold=True, color="blue", anchor="start", valign="middle", lh=15 / HEAD)
        mids.append(y + h / 2)
        if i < 4:
            s.arrow(SX + SW / 2, y + h + 4, SX + SW / 2, y + h + GAP - 4, color="muted", sw=1.4)
        y += h + GAP
    m1, m5, r = mids[0], mids[-1], 7
    s.path("M%s,%s H%s Q%s,%s %s,%s V%s Q%s,%s %s,%s H%s" % (SX - 4, m5, LX + r, LX, m5, LX, m5 - r, m1 + r, LX, m1, LX + r, m1, SX - 4),
           color="muted", sw=1.4, head="end")
    fits(w["bf_loop"], m5 - m1 - 30, SEC)
    s.vtext(LX - 5, (m1 + m5) / 2, w["bf_loop"], size=SEC, color="muted", bold=False)
    s.h = y - GAP + 16
    return s.render()


def ex_bm_kpis(L):
    """Case: a mid-market chain measures four KPIs against Inditex."""
    w = W[L]
    s = Svg(640, 270, w["bk_desc"])
    s.box(10, 16, 196, 104, w["bk_ref"][1], title=w["bk_ref"][0], tone="blue", size=10.5, title_size=11)
    s.box(10, 134, 196, 104, w["bk_ref2"][1], title=w["bk_ref2"][0], tone="grey", size=10, title_size=11)
    X = 226
    s.text(X, 16, w["bk_t"], size=11, bold=True, anchor="start")
    for i, (lab, us, best, gap) in enumerate(w["bk_kpis"]):
        y = 28 + i * 52
        s.text(X, y + 9, lab, size=10.5, bold=True, anchor="start")
        m = max(us, best)
        for j, (v, c) in enumerate([(us, "orange"), (best, "blue")]):
            bw = 250 * v / m
            yy = y + 16 + j * 14
            s.rect(X, yy, bw, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + bw + 5, yy + 9.5, "%g" % v, size=10, anchor="start", bold=True)
        s.text(630, y + 34, gap, size=10.5, color="red", bold=True, anchor="end")
    s.legend(X, 252, [("orange", w["bk_leg"][0]), ("blue", w["bk_leg"][1])], size=10)
    return s.render()


def ex_bm_value(L):
    """Case: revenue from €600m of list value at 60%, 70% and Inditex's 85% sold at full price."""
    w = W[L]
    s = Svg(640, 330, w["bv_desc"])
    base, k, bw = 276, 0.42, 84
    top = base - 600 * k
    s.line(30, top, 274, top, color="muted", sw=1.2, dash="5 3")
    s.text(30, top - 6, w["bv_list"], size=10, color="muted", anchor="start", italic=True)
    gains = [None, 24, 60]
    for i, ((t, sub), fp, gain) in enumerate(zip(w["bv_sc"], [0.60, 0.70, 0.85], gains)):
        x = 50 + i * 120
        full, mark = 600 * fp, 600 * (1 - fp) * (1 - OFF)
        s.rect(x, base - full * k, bw, full * k, fill="blue", stroke="blue", rx=2, opacity=0.85)
        s.rect(x, base - (full + mark) * k, bw, mark * k, fill="orange", stroke="orange", rx=2, opacity=0.85)
        s.text(x + bw / 2, base - full * k / 2, num(L, full, 0), size=10.5, bold=True, color="#ffffff", valign="middle")
        if mark * k > 14:
            s.text(x + bw / 2, base - full * k - mark * k / 2, num(L, mark, 0), size=10.5, bold=True, color="#ffffff", valign="middle")
        else:
            s.text(x + bw + 4, base - full * k - mark * k / 2 + 4, num(L, mark, 0), size=10, bold=True, color="orange", anchor="start")
        tot = full + mark
        lab = ("%s M€" % num(L, tot, 0)) if L == "es" else "€%dm" % round(tot)
        if gain:
            lab += " (+%d)" % gain
        s.text(x + bw / 2, base - tot * k - 6, lab, size=10.5, bold=True, color="green" if gain else "fg")
        s.text(x + bw / 2, base + 14, t, size=10.5, bold=True)
        s.text(x + bw / 2, base + 27, sub, size=10, color="muted")
    s.line(30, base, 400, base, color="muted")
    s.legend(30, 322, [("blue", w["bv_leg"][0]), ("orange", w["bv_leg"][1])], size=10)
    s.box(424, 30, 206, 132, w["bv_formula"][1], title=w["bv_formula"][0], tone="white", size=10.5, title_size=10.5, pad=12)
    s.box(424, 176, 206, 124, w["bv_worth"][1], title=w["bv_worth"][0], tone="orange", size=10.5, title_size=11, align="start", pad=12)
    return s.render()


def ex_bm_learn(L):
    """Case: the mechanism behind the gap (lead time) for the chain and for Inditex, and the adapted target."""
    w = W[L]
    s = Svg(640, 286, w["bl_desc"])
    s.text(10, 16, w["bl_t"], size=11, bold=True, anchor="start")
    for i, ((lab, items), tone) in enumerate(zip(w["bl_rows"], ["orange", "blue"])):
        y = 30 + i * 84
        s.text(10, y + 34, lab, size=11, bold=True, color=tone, anchor="start")
        s.flow(items, 92, y, 538, 64, gap=20, tones=[tone] * 4, size=10, color=tone)
    s.box(10, 202, 620, 76, w["bl_adapt"][1], title=w["bl_adapt"][0], tone="green", size=10.5, title_size=11, pad=18)
    return s.render()


# ------------------------------------------------------------------ 4.5 BCG
def fig_bcg_frame(L):
    """The framework: the BCG grid with its axes, cut-offs, cash profile and strategy per box, and the cash flows."""
    w = W[L]
    s = Svg(640, 320, w["bcgf_desc"])
    X0, Y0, CW, CH = 70, 20, 170, 124
    quads = [(X0, Y0, "blue_s", w["bf_star"], "blue", "top"), (X0 + CW, Y0, "orange_s", w["bf_qm"], "orange", "top"),
             (X0, Y0 + CH, "green_s", w["bf_cow"], "green", "bot"), (X0 + CW, Y0 + CH, "red_s", w["bf_dog"], "red", "bot")]
    for x, y, f, (t, b), c, where in quads:
        s.rect(x, y, CW, CH, fill=f, stroke="white", rx=0, sw=2)
        ty = y + 18 if where == "top" else y + CH - 62
        s.text(x + CW / 2, ty, t, size=11.5, bold=True, color=c)
        s.text(x + CW / 2, ty + 16, b, size=10, color="fg")
    s.line(X0 + CW, Y0, X0 + CW, Y0 + 2 * CH, color="muted", sw=1.2, dash="5 3")
    s.line(X0, Y0 + CH, X0 + 2 * CW, Y0 + CH, color="muted", sw=1.2, dash="5 3")
    s.line(X0, Y0 + 2 * CH, X0 + 2 * CW, Y0 + 2 * CH, color="muted")
    s.line(X0, Y0, X0, Y0 + 2 * CH, color="muted")
    s.text(X0 - 6, Y0 + 14, w["bf_hi"], size=10, color="muted", anchor="end")
    s.text(X0 - 6, Y0 + CH + 4, w["bf_cut"], size=10, color="muted", anchor="end", bold=True)
    s.text(X0 - 6, Y0 + 2 * CH, w["bf_lo"], size=10, color="muted", anchor="end")
    s.text(X0 + CW, Y0 + 2 * CH + 14, "1", size=10, color="muted", bold=True)
    s.text(X0 + CW, Y0 + 2 * CH + 30, w["bf_x"], size=10.5, bold=True)
    s.vtext(20, Y0 + CH, w["bf_y"], size=10.5)
    # cash: from the cow up into the star and across into the question mark
    s.arrow(X0 + 120, Y0 + CH + 54, X0 + 120, Y0 + CH - 50, color="green", sw=2, dash="5 3")
    s.arrow(X0 + CW - 30, Y0 + CH + 30, X0 + CW + 50, Y0 + CH - 50, color="green", sw=2, dash="5 3")
    s.text(X0 + 112, Y0 + CH + 26, w["bf_cash"], size=10.5, color="green", bold=True, anchor="end")
    RX = 430
    s.box(RX, 20, 200, 132, w["bf_place"][1], title=w["bf_place"][0], tone="white", size=10, title_size=11, align="start", pad=12)
    s.box(RX, 164, 200, 110, w["bf_why"][1], title=w["bf_why"][0], tone="grey", size=10, title_size=11, align="start", pad=12)
    return s.render()


def _bcg_box(g, rs):
    return ("star" if rs > 1 else "qm") if g > 10 else ("cow" if rs > 1 else "dog")


def ex_bcg_calc(L):
    """Case: the calculation that places each Inditex brand on the BCG (course exercise, 2015; illustrative)."""
    w = W[L]
    s = Svg(640, 300, w["bc_desc"])
    tot = sum(x[1] for x in BR15)
    xs = [(10, "start"), (172, "middle"), (232, "middle"), (296, "middle"), (366, "middle"), (436, "middle"), (488, "start")]
    for (x, a), t in zip(xs, w["bc_cols"]):
        s.text(x, 16, t, size=10, bold=True, color="muted", anchor=a)
    s.line(10, 36, 630, 36, color="line")
    tones = {"star": "blue", "qm": "orange", "cow": "green", "dog": "red"}
    for i, (key, sales, g, rival) in enumerate(BR15):
        y = 56 + i * 25
        rs = sales / rival
        box = _bcg_box(g, rs)
        s.text(10, y, w[key], size=10.5, bold=True, anchor="start")
        s.text(172, y, _bn(L, sales), size=10.5)
        sh = 100 * sales / tot
        s.text(232, y, pct(L, sh) if sh >= 1 else "<1%", size=10.5, color="muted")
        s.text(296, y, "%d%%" % g, size=10.5, bold=g > 10)
        s.text(366, y, _bn(L, rival), size=10.5)
        s.text(436, y, num(L, rs, 2), size=10.5, bold=True)
        s.pill(488, y - 13, w["bc_box"][box], tone=tones[box], size=10)
    s.line(10, 56 + 8 * 25 - 12, 630, 56 + 8 * 25 - 12, color="line")
    s.box(10, 252, 620, 40, w["bc_foot"], tone="none", size=10, color="muted")
    return s.render()


def ex_bcg_plot(L):
    """Case: how much of Inditex's 2015 sales each BCG box holds, brand by brand, and where the cows' cash goes."""
    w = W[L]
    s = Svg(640, 330, w["bs_desc"])
    sales = {k: v for k, v, _, _ in BR15}
    tot = sum(sales.values())
    tones = {"star": "blue", "qm": "orange", "cow": "green", "dog": "red"}
    X, k, y0, gap = 150, 4.2, 30, 62
    s.text(10, 16, w["bs_t"], size=11, bold=True, anchor="start")
    ends = []
    for i, (box, name, keys, cash) in enumerate(w["bs_rows"]):
        y, tone = y0 + i * gap, tones[box]
        s.text(10, y + 17, name, size=11, bold=True, color=tone, anchor="start")
        x = X
        for j, key in enumerate(keys):
            v = 100 * sales[key] / tot
            s.rect(x, y + 4, k * v, 22, fill=tone, stroke="white", rx=2, sw=1, opacity=1 if j == 0 else 0.6)
            x += k * v
        p = 100 * sum(sales[key] for key in keys) / tot
        s.text(x + 6, y + 20, pct(L, p), size=12, bold=True, color=tone, anchor="start")
        parts = " + ".join("%s %s" % (w[key], _bn(L, sales[key])) for key in keys)
        s.text(X, y + 42, "%s %s" % (parts, w["bs_unit"]), size=10, color="muted", anchor="start")
        s.pill(630, y + 6, cash, tone=tone, size=10, anchor="end", bold=False)
        ends.append((x, y + 15))
    # the cows' cash goes down to the star and to the chosen question marks
    cx, cy = 420, y0 + 27
    for i in (1, 2):
        ex, ey = ends[i]
        s.path("M%d,%d C%d,%d %d,%.1f %.1f,%.1f" % (cx, cy, cx, ey, ex + 90, ey, ex + 46, ey), color="green", sw=1.8, dash="5 3", head="end")
    s.text(cx + 8, y0 + 64, w["bs_cash"], size=10.5, color="green", bold=True, anchor="start")
    s.box(10, 280, 620, 42, "**%s:** %s" % w["bs_note"], tone="grey", size=10.5, pad=12)
    return s.render()


def ex_bcg_dog(L):
    """Case: the two dogs of the exercise, Uterqüe and Pull&Bear, and two different decisions."""
    w = W[L]
    s = Svg(640, 320, w["bd_desc"])
    for c, (name, facts, opts, chosen, verdict) in enumerate(w["bd_cols"]):
        x = 10 + c * 318
        s.text(x + 151, 16, name, size=12, bold=True, color="red")
        for i, f in enumerate(facts):
            s.pill(x, 26 + i * 24, f, tone="red" if i else "grey", size=9.5, bold=False)
        s.text(x, 112, w["bd_opts"] if chosen >= 0 else w["bd_opts2"], size=10, bold=True, color="muted", anchor="start")
        bw, step = (96, 102) if chosen >= 0 else (88, 107)
        for i, (t, b) in enumerate(opts):
            ox = x + i * step
            hl = i == chosen
            s.box(ox, 120, bw, 72, b, title=t, tone="solid_green" if hl else ("blue" if chosen < 0 else "white"), size=9.5, title_size=10.5)
            if chosen < 0 and i < 2:
                s.arrow(ox + bw + 2, 156, ox + step - 2, 156, color="blue", sw=1.2)
        s.box(x, 206, 302, 104, verdict, tone="green" if chosen >= 0 else "orange", size=10.5)
    s.line(320, 10, 320, 312, color="line", sw=1)
    return s.render()


# ------------------------------------------------------------------ 4.6 GE
ZT_GE = {0: "green", 1: "green", 2: "orange", 3: "red", 4: "red"}


def _ge_grid(s, w, X0, Y0, CWD, CHT, labels=True):
    for r in range(3):
        for c in range(3):
            s.rect(X0 + c * CWD, Y0 + r * CHT, CWD, CHT, fill=ZT_GE[r + c] + "_s", stroke="white", rx=0, sw=2)
    if labels:
        for i, t in enumerate(w["gf_rows"]):
            s.text(X0 - 6, Y0 + i * CHT + CHT / 2 + 4, t, size=10.5, color="muted", anchor="end")
        for i, t in enumerate(w["gf_cols"]):
            s.text(X0 + i * CWD + CWD / 2, Y0 + 3 * CHT + 15, t, size=10.5, color="muted")
        s.text(X0 + 1.5 * CWD, Y0 + 3 * CHT + 33, w["gf_x"], size=10.5, bold=True)
        s.vtext(X0 - 60, Y0 + 1.5 * CHT, w["gf_y"], size=10.5)


def fig_ge_frame(L):
    """The framework: the nine-cell GE grid in three zones and how each axis is scored."""
    w = W[L]
    s = Svg(640, 334, w["gf_desc"])
    X0, Y0, CWD, CHT = 90, 14, 96, 84
    _ge_grid(s, w, X0, Y0, CWD, CHT)
    s.legend(X0 - 70, 328, w["gf_leg"], size=10)
    RX = 404
    s.box(RX, 14, 226, 84, w["gf_a"][1], title=w["gf_a"][0], tone="blue", size=10, title_size=11, align="start", pad=12)
    s.box(RX, 108, 226, 84, w["gf_p"][1], title=w["gf_p"][0], tone="orange", size=10, title_size=11, align="start", pad=12)
    s.box(RX, 202, 226, 94, w["gf_s"][1], title=w["gf_s"][0], tone="white", size=10, title_size=11, align="start", pad=12)
    return s.render()


def _score_bars(s, L, w, data, X=150, k=90, y0=34, gap=96, cuts=(7 / 3, 11 / 3)):
    out = []
    for key, name, tone, bands, y in [("a", w["gs_a"], "blue", w["gs_bands_a"], y0), ("p", w["gs_p"], "orange", w["gs_bands_p"], y0 + gap)]:
        for b, (lo, hi) in zip(bands, [(0, cuts[0]), cuts, (cuts[1], 5)]):
            s.text(X + k * (lo + hi) / 2, y - 6, b, size=10, color="muted")
        s.rect(X, y, k * 5, 26, fill="grey", stroke="light", rx=3)
        for cut in cuts:
            s.line(X + k * cut, y - 4, X + k * cut, y + 30, color="muted", sw=1.1, dash="3 3")
        s.text(X - 10, y + 17, name, size=11, bold=True, color=tone, anchor="end")
        x, tot = X, 0
        for i, (f, wt, sc) in enumerate(data[key]):
            v = wt * sc
            s.rect(x, y + 3, k * v, 20, fill=C[tone] if i % 2 == 0 else C[tone + "_s"], stroke=C[tone], rx=2, sw=1)
            s.text(x + k * v / 2, y + 13, num(L, v), size=9.5, bold=True, color="#ffffff" if i % 2 == 0 else C["fg"], valign="middle")
            x += k * v
            tot += v
        s.text(x + 6, y + 17, "= " + num(L, tot), size=11, bold=True, color=tone, anchor="start")
        line = " + ".join("%s %s × %s" % (w["gs_f"][f], num(L, wt), num(L, sc, 0)) for f, wt, sc in data[key])
        s.text(10, y + 46, line, size=10, anchor="start", color="muted")
        out.append(tot)
    return out


def ex_ge_score(L):
    """Case: Zara's two weighted scores, factor by factor (illustrative)."""
    w = W[L]
    s = Svg(640, 310, w["gs_desc"])
    _score_bars(s, L, w, GE_ZARA)
    s.box(10, 206, 306, 96, w["gs_verdict"][1], title=w["gs_verdict"][0], tone="green", size=10.5, title_size=11)
    s.box(326, 206, 304, 96, w["gs_bcg"][1], title=w["gs_bcg"][0], tone="blue", size=10.5, title_size=11)
    return s.render()


def ex_ge_plot(L):
    """Case: Inditex's brands sorted into the three GE zones (course's 2010 exercise), each with its two weighted scores."""
    w = W[L]
    s = Svg(640, 300, w["gz_desc"])
    cols = {1: [], 2: [], 3: []}
    for key, p, a in GE10:
        r = 3 if a > 11 / 3 else (2 if a > 7 / 3 else 1)
        c = 3 if p > 11 / 3 else (2 if p > 7 / 3 else 1)
        cols[{0: 1, 1: 1, 2: 2, 3: 3, 4: 3}[(3 - r) + (3 - c)]].append((key, p, a))
    CW, G = 200, 10
    for z in (1, 2, 3):
        x = 10 + (z - 1) * (CW + G)
        t, b, tone = w["gz_zones"][z - 1]
        s.box(x, 8, CW, 50, b, title=t, tone="solid_" + tone, size=10, title_size=12, pad=8)
        y = 68
        for key, p, a in cols[z]:
            s.rect(x, y, CW, 30, fill=tone + "_s", stroke=tone, rx=6, sw=1.1)
            s.text(x + 10, y + 19, w[key], size=10.5, bold=True, anchor="start")
            s.text(x + CW - 10, y + 19, "A %s   P %s" % (num(L, a), num(L, p)), size=10, color="muted", anchor="end")
            y += 36
        if w["gz_notes"][z - 1]:
            s.box(x, y + 2, CW, 40, w["gz_notes"][z - 1], tone="none", size=10, color="muted", pad=6)
        if z < 3:
            s.line(x + CW + G / 2, 66, x + CW + G / 2, 248, color="light", sw=1)
    s.box(10, 256, 620, 40, w["gz_foot"], tone="none", size=10, color="muted", pad=30)
    return s.render()


def ex_ge_vs_bcg(L):
    """Case: Pull&Bear on the BCG (a dog) and on the GE (the selective centre)."""
    w = W[L]
    s = Svg(640, 300, w["gv_desc"])
    # left: mini BCG
    X0, Y0, S = 64, 30, 70
    s.text(X0 + S, 16, w["gv_bcg"], size=11, bold=True)
    for (c, r), f, q, qc in zip([(0, 0), (1, 0), (0, 1), (1, 1)], ["blue_s", "orange_s", "green_s", "red_s"], w["gv_q"],
                                ["blue", "orange", "green", "red"]):
        s.rect(X0 + c * S, Y0 + r * S, S, S, fill=f, stroke="white", rx=0, sw=2)
        s.text(X0 + c * S + S / 2, Y0 + r * S + 14, q, size=9.5, color=qc, bold=True)
    px, py = X0 + S + 26, Y0 + S + 48
    s.circle(px, py, 9, tone="solid_red")
    s.text(px, py - 14, w["pb"], size=10, bold=True)
    s.text(X0 + S, Y0 + 2 * S + 14, w["gv_axes_b"][0] + " " + num(L, 0.70), size=10, color="muted")
    s.vtext(X0 - 10, Y0 + S, w["gv_axes_b"][1] + " 4%", size=10, color="muted", bold=False)
    s.pill(X0 + S, Y0 + 2 * S + 24, w["gv_bcg_v"], tone="red", size=10, anchor="middle")
    # middle: mini GE
    GX, GY, CW_, CH_ = 280, 32, 48, 43
    s.text(GX + 1.5 * CW_, 16, w["gv_ge"], size=11, bold=True)
    for r in range(3):
        for c in range(3):
            s.rect(GX + c * CW_, GY + r * CH_, CW_, CH_, fill=ZT_GE[r + c] + "_s", stroke="white", rx=0, sw=2)
    p, a = 3.4, 2.7
    qx, qy = GX + (5 - p) / 4 * 3 * CW_, GY + (5 - a) / 4 * 3 * CH_
    s.circle(qx, qy, 9, tone="solid_orange")
    s.text(GX + 1.5 * CW_, GY + CH_ + 13, w["pb"], size=9, bold=True)
    s.text(GX + 1.5 * CW_, GY + 3 * CH_ + 14, w["gv_axes_g"][0], size=10, color="muted")
    s.vtext(GX - 10, GY + 1.5 * CH_, w["gv_axes_g"][1], size=10, color="muted", bold=False)
    s.pill(GX + 1.5 * CW_, GY + 3 * CH_ + 24, w["gv_ge_v"], tone="orange", size=10, anchor="middle")
    s.arrow(212, 96, 254, 96, color="muted", sw=1.4, dash="4 3")
    s.box(452, 18, 178, 170, w["gv_rows"][2][1], title=w["gv_rows"][2][0], tone="blue", size=10.5, title_size=11, align="start", pad=12)
    rows(s, 10, 214, 620, w["gv_rows"][:2], rh=42, tone="orange", size=10.5)
    return s.render()


# ------------------------------------------------------------------ 4.7 ADL
def _adl_grid(s, w, X0, Y0, CW, CH, labels=True):
    for r in range(5):
        for c in range(4):
            s.rect(X0 + c * CW, Y0 + r * CH, CW, CH, fill=ZT[ZONES[r][c]] + "_s", stroke="white", rx=0, sw=2)
    if labels:
        for i, t in enumerate(w["af_rows"]):
            s.text(X0 - 6, Y0 + i * CH + CH / 2 + 4, t, size=10.5, anchor="end")
        for i, t in enumerate(w["af_cols"]):
            s.text(X0 + i * CW + CW / 2, Y0 + 5 * CH + 15, t, size=10.5)
        s.text(X0 + 2 * CW, Y0 + 5 * CH + 33, w["af_x"], size=10.5, bold=True)
        s.vtext(X0 - 84, Y0 + 2.5 * CH, w["af_y"], size=10.5)


def fig_adl_frame(L):
    """The framework: industry maturity × competitive position, the three zones and the two risks."""
    w = W[L]
    s = Svg(640, 334, w["af_desc"])
    X0, Y0, CW, CH = 120, 34, 76, 48
    _adl_grid(s, w, X0, Y0, CW, CH)
    s.arrow(X0 + 4 * CW, 22, X0, 22, color="muted", sw=1.4)
    s.text(X0 + 2 * CW, 14, w["af_ir"], size=10, color="muted", bold=True)
    s.arrow(X0 + 4 * CW + 12, Y0, X0 + 4 * CW + 12, Y0 + 5 * CH, color="muted", sw=1.4)
    s.vtext(X0 + 4 * CW + 24, Y0 + 2.5 * CH, w["af_cr"], size=10, color="muted")
    s.text(X0 + 0.5 * CW, Y0 + 0.5 * CH + 5, "I", size=14, bold=True, color="green")
    s.text(X0 + 2.5 * CW, Y0 + 3 * CH + CH / 2 + 5, "II", size=14, bold=True, color="orange")
    s.text(X0 + 3.5 * CW, Y0 + 4 * CH + CH / 2 + 5, "III", size=14, bold=True, color="red")
    RX, RW = 456, 174
    for i, (t, b, c) in enumerate(w["af_z"]):
        s.box(RX, 34 + i * 82, RW, 74, b, title=t, tone=c, size=10, title_size=10.5)
    return s.render()


def ex_adl_plot(L):
    """Case: in mature industries the position alone puts Zara, Zara Home and Uterqüe in zones I, II and III; two younger
    industries on the right show that the stage moves the zone too."""
    w = W[L]
    s = Svg(640, 320, w["ad_desc"])
    Y0, RH = 30, 56
    s.text(10, 17, w["ad_lt"], size=11, bold=True, anchor="start")
    for r, lev in enumerate(w["af_rows"]):
        y, tone = Y0 + r * RH, ZT[ZONES[r][2]]
        s.box(10, y + 4, 96, RH - 8, lev, tone=tone, size=10.5, bold=True)
        s.line(108, y + RH / 2, 404, y + RH / 2, color="light", sw=1, dash="3 3")
    for r, name, ind, zone in w["ad_mature"]:
        y, tone = Y0 + r * RH, ZT[ZONES[r][2]]
        s.box(122, y + 4, 118, RH - 8, ind, title=name, tone="white", size=10, title_size=11, pad=6)
        s.arrow(242, y + RH / 2, 256, y + RH / 2, color=tone, sw=1.6)
        s.box(258, y + 4, 148, RH - 8, zone, tone="solid_" + tone, size=10, bold=True, pad=8)
    s.line(418, 10, 418, 312, color="line", sw=1)
    s.text(430, 17, w["ad_rt"], size=11, bold=True, anchor="start")
    for i, (name, cell, zone, tone) in enumerate(w["ad_other"]):
        y = Y0 + 4 + i * 96
        s.box(430, y, 200, 86, "%s\n**%s**" % (cell, zone), title=name, tone=tone, size=10, title_size=11, pad=10)
    s.box(430, 230, 200, 74, w["ad_note"], tone="grey", size=10, pad=10)
    return s.render()


def _lc_y(x):
    return 196 - 140 * math.exp(-((x - 380) / 150) ** 2)


def ex_adl_life(L):
    """Case: the same businesses on the industry life cycle, with position, risk and zone on cards."""
    w = W[L]
    s = Svg(640, 320, w["al_desc"])
    for x in (175, 320, 465):
        s.line(x, 20, x, 204, color="line", dash="4 3")
    for x, t in zip((102, 247, 392, 537), w["al_stages"]):
        s.text(x, 220, t, size=10.5, bold=True, color="muted")
    s.path("M" + " L".join("%.1f,%.1f" % (x, _lc_y(x)) for x in range(30, 612, 6)), color="blue", sw=2.2)
    s.text(560, 201, w["al_sales"], size=10, color="blue", italic=True)
    dots = [(100, "1", "orange"), (250, "2", "green"), (372, "3", "green"), (410, "4", "orange"), (448, "5", "red")]
    for x, n, tone in dots:
        s.circle(x, _lc_y(x), 10, tone="solid_" + tone, text=n, size=10, bold=True)
    for i, ((t, b, tone), (x, n, _)) in enumerate(zip(w["al_cards"], dots)):
        bx = 10 + i * 125
        s.box(bx, 232, 119, 82, b, title="%s. %s" % (n, t), tone=tone, size=9.5, title_size=10, align="start", valign="top", pad=6)
    return s.render()


# ====================================================================== tool slides
# One slide per tool of the final-exam study sheet (build/tools_sheet.py), in the one tool-slide style: no title, subtitle or footer
# inside the drawing (the slide header, the acronym line and the how-to page carry them), 20/16 px margins, 12 bold headings in the
# block's tone, 10.5 body, 10 muted secondary, one box style, colours with one meaning each. Words live in W[L]["T_<tool>"].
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


def _block(s, x, y, w, h, tone, head, body=None, sec=None, pad=PAD, solid=False, anchor="start", valign="top", ex=None):
    """A box with a 12 bold heading in its tone, 10.5 body text and 10 muted secondary text. Raises if the text overflows.
    ex: a worked example that takes the place of the body and secondary text while the slide's example shows."""
    need = _block_h(w, head, body, sec, pad)
    if ex:
        need = max(need, _block_h(w, head, ex, None, pad))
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
        _lines(s, tx, yy + 17, ex, w - 2 * pad, BS, lh=13.5, anchor=anchor, color="#ffffff" if solid else "fg")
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
    T_swot=dict(
        out="Outside the firm: the environment", inn="Inside the firm",
        cols=[("Opportunities", "trends in its favour", "green"), ("Threats", "trends against it", "red")],
        rows=[("Strengths", "what it does better than rivals", "green"), ("Weaknesses", "what it does worse than rivals", "red")],
        cells=[("Offensive (SO)", "use a strength to seize an opportunity", "green"),
               ("Defensive (ST)", "use a strength to blunt a threat", "orange"),
               ("Reorientation (WO)", "fix a weakness to seize an opportunity", "orange"),
               ("Survival (WT)", "limit the harm where a weakness meets a threat", "red")],
        desc="Description: a cross-matrix. Columns, outside the firm: opportunities and threats. Rows, inside it: strengths and weaknesses. "
             "Each crossing is a kind of option: offensive (SO), defensive (ST), reorientation (WO) and survival (WT)."),
    T_vc=dict(
        sup_h="Support activities", prim_h="Primary activities",
        sup=[("Firm infrastructure", "planning, finance, legal, management systems"), ("Human resource management", "hiring, training, pay"),
             ("Technology development", "R&D, product and process design, IT"), ("Procurement", "buying every input")],
        prim=[("Inbound logistics", "receive, store, move inputs"), ("Operations", "turn inputs into the product"),
              ("Outbound logistics", "store, ship, deliver"), ("Marketing and sales", "price, promote, sell"), ("Service", "install, repair, returns")],
        margin=("Margin", "what buyers pay minus the cost of all nine"),
        link="link: one activity changes another's cost or value",
        desc="Description: four support activities run across the top, five primary activities run left to right, and the margin closes the "
             "chain: what buyers pay minus the cost of all nine. A link joins marketing and sales to operations."),
    T_vrio=dict(
        res=[("Tangible resources", "plants, stores, cash", "blue"), ("Intangible resources", "brand, know-how, relationships", "blue"),
             ("Capability", "combines resources into a result: launching fast, running cheaply", "purple")],
        feed="test each one", yes="yes", no="no",
        q=[("Valuable?", "cuts cost or raises what buyers pay"), ("Rare?", "few rivals have it"),
           ("Inimitable?", "hard to imitate, with no substitute"), ("Organised?", "exploited by the organisation")],
        out=[("Competitive disadvantage", "a cost with no benefit", "red"), ("Competitive parity", "needed to compete, not to win", "blue"),
             ("Temporary advantage", "until rivals copy it", "orange"), ("Unexploited advantage", "value the firm fails to capture", "purple")],
        sus=("Sustained advantage", "protected by physical uniqueness, path dependence, causal ambiguity or social complexity"),
        desc="Description: tangible resources, intangible resources and the capability that combines them are tested one at a time: "
             "valuable, rare, inimitable, organised. The first no gives the outcome: competitive disadvantage, parity, temporary advantage or "
             "unexploited advantage. Four yeses give a sustained advantage, protected by physical uniqueness, path dependence, causal "
             "ambiguity or social complexity."),
    T_bcg=dict(
        quads=[("Star", "invest to keep the lead", "green", "star"), ("Question mark", "back a few, drop or sell the rest", "orange", "question"),
               ("Cash cow", "hold the position", "blue", "cow"), ("Dog", "harvest, refocus or sell", "red", "dog")],
        src="Example: Inditex brands, 2015 (unit 4)", cash="cash", y="Market growth (% a year)", x="Relative market share (log scale)", yt=("high", "low"), xt=("high", "low"),
        desc="Description: market growth on the vertical axis, cut near 10% a year; relative market share on the horizontal axis, high on the "
             "left, cut at 1. Star: invest to keep the lead. Question mark: back a few, drop or sell the rest. Cash cow: hold the position. "
             "Dog: harvest, refocus or sell. Cash runs from the cash cow to the star and the question mark."),
    T_ge=dict(
        src="Example: Inditex brands, course exercise (unit 4)", y="Industry attractiveness", x="Competitive position", yt=("high", "low"), xt=("high", "low"),
        zones=[(0, 0, "Invest and grow", "green"), (1, 1, "Selective", "orange"), (2, 2, "Harvest or divest", "red")],
        fa=("Attractiveness factors", "size, growth, margins, rivalry, barriers, risk"),
        fp=("Position factors", "relative share, brand, quality, cost, distribution, technology"),
        sc="Weight × score", ex=[("size", 0.3, 4), ("growth", 0.2, 3), ("margins", 0.2, 4), ("rivalry", 0.3, 2)], total="total",
        bands=["low", "medium", "high"],
        desc="Description: industry attractiveness on the vertical axis and competitive position on the horizontal axis, high on the left. "
             "Nine cells in three zones: invest and grow, selective, harvest or divest. On the right, the factors of each axis and an example "
             "of weight times score on one axis: 3.2 out of 5, the medium third."),
    T_adl=dict(
        src="Example: Inditex businesses (unit 4)", y="Competitive position", x="Industry maturity", yt=("high", "low"), xt=("low", "high"), curve="industry sales",
        stages=["Embryonic", "Growth", "Maturity", "Ageing"],
        pos=[("Dominant", "sets the rules"), ("Strong", "own strategy"), ("Favourable", "strong in niches"), ("Weak", "unstable results"),
             ("Marginal", "barely viable")],
        ir="industry risk rises", cr="competitive risk rises",
        zones=[("I", "Natural development", "invest and grow with the market", "green"),
               ("II", "Selective development", "prove it by a deadline, or find a niche", "orange"),
               ("III", "Withdrawal", "harvest, sell or close", "red")],
        desc="Description: industry maturity on the horizontal axis, in four stages under the industry's sales curve; competitive position on "
             "the vertical axis, from dominant to marginal. The cells form three zones: natural development, selective development and "
             "withdrawal. Industry risk rises towards young industries and competitive risk towards weak positions."),
)

W["es"].update(
    T_swot=dict(
        out="Fuera de la empresa: el entorno", inn="Dentro de la empresa",
        cols=[("Oportunidades", "tendencias a su favor", "green"), ("Amenazas", "tendencias en su contra", "red")],
        rows=[("Fortalezas", "lo que hace mejor que sus rivales", "green"), ("Debilidades", "lo que hace peor que sus rivales", "red")],
        cells=[("Ofensiva (FO)", "usar una fortaleza para aprovechar una oportunidad", "green"),
               ("Defensiva (FA)", "usar una fortaleza para frenar una amenaza", "orange"),
               ("Reorientación (DO)", "corregir una debilidad para aprovechar una oportunidad", "orange"),
               ("Supervivencia (DA)", "limitar el daño donde una debilidad se cruza con una amenaza", "red")],
        desc="Descripción: una matriz cruzada. Columnas, fuera de la empresa: oportunidades y amenazas. Filas, dentro: fortalezas y "
             "debilidades. Cada cruce es un tipo de opción: ofensiva (FO), defensiva (FA), de reorientación (DO) y de supervivencia (DA)."),
    T_vc=dict(
        sup_h="Actividades de apoyo", prim_h="Actividades primarias",
        sup=[("Infraestructura de la empresa", "planificación, finanzas, jurídico, sistemas de gestión"),
             ("Gestión de recursos humanos", "selección, formación, retribución"),
             ("Desarrollo tecnológico", "I+D, diseño de producto y de proceso, TI"), ("Aprovisionamiento", "comprar cada insumo")],
        prim=[("Logística interna", "recibir, almacenar, mover insumos"), ("Operaciones", "convertir insumos en producto"),
              ("Logística externa", "almacenar, enviar, entregar"), ("Marketing y ventas", "fijar precio, promocionar, vender"),
              ("Servicio", "instalar, reparar, devoluciones")],
        margin=("Margen", "lo que paga el comprador menos el coste de las nueve"),
        link="interrelación: una actividad cambia el coste o el valor de otra",
        desc="Descripción: cuatro actividades de apoyo cruzan la parte de arriba, cinco actividades primarias van de izquierda a derecha y el "
             "margen cierra la cadena: lo que paga el comprador menos el coste de las nueve. Una interrelación une marketing y ventas con "
             "operaciones."),
    T_vrio=dict(
        res=[("Recursos tangibles", "plantas, tiendas, caja", "blue"), ("Recursos intangibles", "marca, saber hacer, relaciones", "blue"),
             ("Capacidad", "combina recursos para dar un resultado: lanzar rápido, operar barato", "purple")],
        feed="probar cada uno", yes="sí", no="no",
        q=[("¿Valioso?", "baja el coste o sube lo que se paga"), ("¿Raro?", "pocos rivales lo tienen"),
           ("¿Inimitable?", "difícil de imitar y sin sustituto"), ("¿Organizada?", "lo aprovecha la organización")],
        out=[("Desventaja competitiva", "un coste sin beneficio", "red"), ("Paridad competitiva", "necesaria para competir, no para ganar", "blue"),
             ("Ventaja temporal", "hasta que la copien", "orange"), ("Ventaja sin explotar", "valor que la empresa no captura", "purple")],
        sus=("Ventaja sostenible", "protegida por singularidad física, trayectoria, ambigüedad causal o complejidad social"),
        desc="Descripción: los recursos tangibles, los intangibles y la capacidad que los combina se prueban uno a uno: valioso, raro, "
             "inimitable, organización. El primer no da el resultado: desventaja competitiva, paridad, ventaja temporal o ventaja sin explotar. "
             "Cuatro síes dan una ventaja sostenible, protegida por singularidad física, trayectoria, ambigüedad causal o complejidad social."),
    T_bcg=dict(
        quads=[("Estrella", "invertir para seguir liderando", "green", "star"), ("Dilema", "apoyar a pocos, dejar o vender el resto", "orange", "question"),
               ("Vaca lechera", "mantener la posición", "blue", "cow"), ("Perro", "cosechar, reenfocar o vender", "red", "dog")],
        src="Ejemplo: marcas de Inditex, 2015 (unidad 4)", cash="caja", y="Crecimiento del mercado (% anual)", x="Cuota relativa de mercado (escala log.)", yt=("alto", "bajo"), xt=("alta", "baja"),
        desc="Descripción: crecimiento del mercado en el eje vertical, con el corte cerca del 10% anual; cuota relativa de mercado en el "
             "horizontal, alta a la izquierda, con el corte en 1. Estrella: invertir para seguir liderando. Dilema: apoyar a pocos, dejar o "
             "vender el resto. Vaca lechera: mantener la posición. Perro: cosechar, reenfocar o vender. La caja va de la vaca lechera a la "
             "estrella y al dilema."),
    T_ge=dict(
        src="Ejemplo: marcas de Inditex, ejercicio del curso (unidad 4)", y="Atractivo de la industria", x="Posición competitiva", yt=("alto", "bajo"), xt=("alta", "baja"),
        zones=[(0, 0, "Invertir y crecer", "green"), (1, 1, "Selectiva", "orange"), (2, 2, "Cosechar o desinvertir", "red")],
        fa=("Factores del atractivo", "tamaño, crecimiento, márgenes, rivalidad, barreras, riesgo"),
        fp=("Factores de la posición", "cuota relativa, marca, calidad, costes, distribución, tecnología"),
        sc="Peso × nota", ex=[("tamaño", 0.3, 4), ("crecimiento", 0.2, 3), ("márgenes", 0.2, 4), ("rivalidad", 0.3, 2)], total="total",
        bands=["bajo", "medio", "alto"],
        desc="Descripción: atractivo de la industria en el eje vertical y posición competitiva en el horizontal, alta a la izquierda. Nueve "
             "celdas en tres zonas: invertir y crecer, selectiva, cosechar o desinvertir. A la derecha, los factores de cada eje y un ejemplo "
             "de peso por nota en un eje: 3,2 sobre 5, el tercio medio."),
    T_adl=dict(
        src="Ejemplo: negocios de Inditex (unidad 4)", y="Posición competitiva", x="Madurez del sector", yt=("alta", "baja"), xt=("baja", "alta"), curve="ventas del sector",
        stages=["Nuevo", "Crecimiento", "Madurez", "Declive"],
        pos=[("Dominante", "marca las reglas"), ("Fuerte", "estrategia propia"), ("Favorable", "fuerte en nichos"), ("Débil", "con altibajos"),
             ("Marginal", "apenas viable")],
        ir="sube el riesgo sectorial", cr="sube el riesgo competitivo",
        zones=[("I", "Desarrollo natural", "invertir y crecer con el mercado", "green"),
               ("II", "Desarrollo selectivo", "probar con un plazo o buscar un nicho", "orange"),
               ("III", "Retirada", "cosechar, vender o cerrar", "red")],
        desc="Descripción: madurez del sector en el eje horizontal, en cuatro etapas bajo la curva de ventas del sector; posición competitiva "
             "en el vertical, de dominante a marginal. Las celdas forman tres zonas: desarrollo natural, desarrollo selectivo y retirada. El "
             "riesgo sectorial sube hacia los sectores nuevos y el competitivo hacia las posiciones débiles."),
)


# ------------------------------------------------------------------ DAFO / SWOT
def tool_swot(L):
    """Tool slide: inside rows × outside columns; each crossing names a kind of option."""
    t = W[L]["T_swot"]
    CX, CW = (178, 404), 216
    CY, CH = 44, 52
    w = W[L]    # the example: Inditex's facts in the rows and columns, its four options in the crossings
    after = lambda h: h.split(": ", 1)[1]
    ex_cols, ex_rows = [after(w["sx_out"][0][0]), after(w["sx_out"][1][0])], [after(w["sx_in"][0][0]), after(w["sx_in"][1][0])]
    RH = max([70] + [_block_h(CW, c[0], o[1]) for c, o in zip(t["cells"], w["sx_opts"])])
    RY = (104, 104 + RH + 8)
    s = Svg(640, RY[1] + RH + 16, t["desc"])
    s.src = TEX_SRC[L]["swot"]
    _bx(s, CX[0], 16, 620 - CX[0], 22, "grey")
    s.text((CX[0] + 620) / 2, 31, t["out"], size=SS, color="muted", bold=True)
    _bx(s, 20, RY[0], 22, RY[1] + RH - RY[0], "grey")
    s.vtext(35, (RY[0] + RY[1] + RH) / 2, t["inn"], size=SS, color="muted")
    for j, (head, body, tone) in enumerate(t["cols"]):
        _block(s, CX[j], CY, CW, CH, tone, head, body, ex=ex_cols[j])
    for i, (head, body, tone) in enumerate(t["rows"]):
        _block(s, 48, RY[i], CX[0] - 8 - 48, RH, tone, head, body, ex=ex_rows[i])
    for (i, j), (head, body, tone), opt in zip([(0, 0), (0, 1), (1, 0), (1, 1)], t["cells"], w["sx_opts"]):
        _block(s, CX[j], RY[i], CW, RH, tone, head, body, ex=opt[1])
    return s.render()


# ------------------------------------------------------------------ Cadena de valor / value chain
def tool_value_chain(L):
    """Tool slide: four support activities across the top, five primary activities left to right, the margin, and one link."""
    t = W[L]["T_vc"]
    X0, X1, MX = 20, 532, 540
    s = Svg(640, 314, t["desc"])
    s.src = TEX_SRC[L]["vc"]
    exs = [r[2] for r in W[L]["vx_rows"]]    # the example: how Inditex runs each of the nine activities
    s.text(X0, 28, t["sup_h"], size=HS, bold=True, color="purple", anchor="start")
    for i, (name, note) in enumerate(t["sup"]):
        y = 36 + i * 28
        _bx(s, X0, y, X1 - X0, 24, "purple")
        if text_width(name, HS, True) > 200 * WRAP or max(text_width(note, SS), text_width(exs[i], SS)) > (X1 - X0 - 222) * WRAP:
            raise ValueError("support activity too wide: " + name)
        s.text(X0 + 10, y + 16.5, name, size=HS, bold=True, color="purple", anchor="start")
        s.group("tpl off").text(X0 + 214, y + 16, note, size=SS, color="muted", anchor="start")
        s.end().group("tex").text(X0 + 214, y + 16, exs[i], size=SS, anchor="start")
        s.end()
    py, ph = 174, 90
    s.text(X0, py - 8, t["prim_h"], size=HS, bold=True, color="blue", anchor="start")
    cw = (X1 - X0) / 5
    for i, (name, note) in enumerate(t["prim"]):
        x = X0 + i * cw
        notch = 0 if i == 0 else 10
        if i < 4:
            pts = [(x, py), (x + cw - 2, py), (x + cw + 8, py + ph / 2), (x + cw - 2, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        else:
            pts = [(x, py), (x + cw, py), (x + cw, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        s.polygon(pts, fill="blue_s", stroke="blue", sw=1.2)
        tx = x + cw / 2 + 4
        nt, nn = len(_wr(name, cw - 28, HS, True)), len(_wr(note, cw - 28, SS))
        y0 = py + ph / 2 - (15 * (nt - 1) + 16 + 12.5 * (nn - 1)) / 2 + 4
        s.group("tpl off")      # name and note, centred; the example re-centres the name over its own text
        last = _lines(s, tx, y0, name, cw - 28, HS, lh=15, anchor="middle", bold=True, color="blue")
        last = _lines(s, tx, last + 16, note, cw - 28, SS, lh=12.5, anchor="middle", color="muted")
        s.end().group("tex")
        ne = len(_wr(exs[4 + i], cw - 22, SS))
        ye = py + ph / 2 - (15 * (nt - 1) + 16 + 12.5 * (ne - 1)) / 2 + 4
        lastx = _lines(s, tx, ye, name, cw - 28, HS, lh=15, anchor="middle", bold=True, color="blue")
        lastx = _lines(s, tx, lastx + 16, exs[4 + i], cw - 22, SS, lh=12.5, anchor="middle")
        s.end()
        if min(y0, ye) - 10 < py + 4 or max(last, lastx) > py + ph - 6:
            raise ValueError("primary activity text overflows: " + name)
    top, bot = 36, py + ph
    s.polygon([(MX, top), (MX + 40, top), (620, (top + bot) / 2), (MX + 40, bot), (MX, bot)], fill="green", stroke="green", sw=1.2)
    nb = len(_wr(t["margin"][1], 62, SS))
    y0 = (top + bot) / 2 - (16 + 12.5 * (nb - 1)) / 2 + 4
    s.text(MX + 8, y0, t["margin"][0], size=HS, bold=True, color="#ffffff", anchor="start")
    _lines(s, MX + 8, y0 + 16, t["margin"][1], 62, SS, lh=12.5, color="#ffffff")
    mx, ox = X0 + 3.5 * cw + 4, X0 + 1.5 * cw + 4
    s.group("tpl")
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (mx, bot + 4, mx, bot + 16, ox, bot + 16, ox, bot + 5),
           color="muted", sw=1.4, head="end")
    s.text((mx + ox) / 2, bot + 32, t["link"], size=SS, color="muted", bold=True)
    s.end()
    return s.render()


# ------------------------------------------------------------------ VRIO (with the resources and capabilities it tests)
def tool_vrio(L):
    """Tool slide: resources and the capability that combines them, tested one at a time on four questions; the first no gives the
    outcome, four yeses a sustained advantage."""
    t = W[L]["T_vrio"]
    # what is tested
    RW, RG = 190, 15
    rh = max(_block_h(RW, h, b) for h, b, _ in t["res"])
    QW, QG, QP = 104, 24, 9
    XS = [20 + k * (QW + QG) for k in range(4)]
    FX = XS[3] + QW + QG
    FW = 620 - FX
    RAIL = 16 + rh + 12
    QY = RAIL + 34
    qh = max(_block_h(QW, h, b, pad=QP) for h, b in t["q"])
    OY = QY + qh + 32
    # the example: Inditex's resources in the three boxes, and each one at the outcome where its test stops
    vt = [r[0] for r in W[L]["vt_rows"]]
    join = lambda xs: "; ".join([xs[0]] + [x[0].lower() + x[1:] for x in xs[1:]])
    ex_res = [vt[0], join([vt[2], vt[1]]), vt[3]]
    ex_out = {o[0]: join([r[0] for r in W[L]["vt_rows"] if r[2] == o[0]]) for o in t["out"] + [t["sus"]]
              if any(r[2] == o[0] for r in W[L]["vt_rows"])}
    rh = max([rh] + [_block_h(RW, h, e) for (h, _, _), e in zip(t["res"], ex_res)])
    RAIL = 16 + rh + 12
    QY = RAIL + 34
    OY = QY + qh + 32
    oh = max([_block_h(QW, h, b, pad=QP) for h, b, _ in t["out"]] + [_block_h(QW, h, ex_out[h], pad=QP) for h, _, _ in t["out"] if h in ex_out])
    s = Svg(640, OY + oh + 16, t["desc"])
    s.src = TEX_SRC[L]["vrio"]
    for k, (head, body, tone) in enumerate(t["res"]):
        x = 20 + k * (RW + RG)
        _block(s, x, 16, RW, rh, tone, head, body, ex=ex_res[k])
        s.line(x + RW / 2, 16 + rh + 4, x + RW / 2, RAIL, color="muted", sw=1.4)
    s.line(70, RAIL, 20 + 2 * (RW + RG) + RW / 2, RAIL, color="muted", sw=1.4)
    s.arrow(70, RAIL, 70, QY - 4, color="muted", sw=1.4)
    s.text(78, RAIL + 20, t["feed"], size=SS, color="muted", bold=True, anchor="start")
    for i, (head, body) in enumerate(t["q"]):
        x = XS[i]
        _block(s, x, QY, QW, qh, "blue", head, body, pad=QP)
        nx = XS[i + 1] if i < 3 else FX
        s.arrow(x + QW + 4, QY + qh / 2, nx - 4, QY + qh / 2, color="green", sw=1.4)
        s.text(x + QW + QG / 2, QY + qh / 2 - 6, t["yes"], size=SS, bold=True, color="green")
        s.arrow(x + QW / 2, QY + qh + 4, x + QW / 2, OY - 4, color="red", sw=1.4)
        s.text(x + QW / 2 + 6, (QY + qh + OY) / 2 + 4, t["no"], size=SS, bold=True, color="red", anchor="start")
        head2, body2, tone2 = t["out"][i]
        _block(s, x, OY, QW, oh, tone2, head2, body2, pad=QP, ex=ex_out.get(head2))
    # the result: a solid card running down to the outcome row, with what protects it
    _block(s, FX, QY, FW, OY + oh - QY, "green", t["sus"][0], sec=t["sus"][1], pad=8, solid=True, ex=ex_out.get(t["sus"][0]))
    return s.render()


# ------------------------------------------------------------------ Matriz BCG
def tool_bcg(L):
    """Tool slide: star, question mark, cash cow and dog by market growth and relative share; cash runs from the cash cow to the
    star and the question mark."""
    t = W[L]["T_bcg"]
    GX, G = 20 + axes_room(*t["yt"], "≈10%"), 16
    GW = 620 - GX
    CWD = (GW - G) / 2
    GY, CHT, RG = 16, 76, 40
    cols, rws = [GX, GX + CWD + G], [GY, GY + CHT + RG]
    gh = 2 * CHT + RG
    s = Svg(640, GY + gh + AX_FOOT, t["desc"])
    for k, (name, body, tone, icon) in enumerate(t["quads"]):
        x, y = cols[k % 2], rws[k // 2]
        _bx(s, x, y, CWD, CHT, tone)
        s.icon(icon, x + 22, y + 22, size=22, color=tone)
        s.text(x + 42, y + 27, name, size=HS, bold=True, color=tone, anchor="start")
        s.group("tpl off")
        _lines(s, x + 12, y + 50, body, CWD - 24, BS, lh=13.5, max_lines=1)
        s.end()
    # the example, in place of each box's advice: Inditex's brands by their 2015 share and growth, the dot's size by sales
    s.group("tex", t["src"])
    big = max(v for _, v, _, _ in BR15)
    for k, box in enumerate(("star", "qm", "cow", "dog")):
        x, y = cols[k % 2], rws[k // 2]
        brands = sorted((b for b in BR15 if _bcg_box(b[2], b[1] / b[3]) == box), key=lambda b: -b[1])
        s.tag_row(x + 12, y + 50, [(W[L][key], t["quads"][k][2], 3 + 4 * math.sqrt(v / big)) for key, v, g, rv in brands])
    s.end()
    s.group("tpl")
    cow_top, top_bot = rws[1], rws[0] + CHT
    s.arrow(GX + 80, cow_top - 4, GX + 80, top_bot + 4, color="muted", sw=1.4)
    s.text(GX + 88, (cow_top + top_bot) / 2 + 4, t["cash"], size=SS, color="muted", bold=True, anchor="start")
    x1, x2 = GX + CWD - 50, cols[1] + 80
    s.arrow(x1, cow_top - 4, x2, top_bot + 4, color="muted", sw=1.4)
    s.text((x1 + x2) / 2 - 8, (cow_top + top_bot) / 2 - 5, t["cash"], size=SS, color="muted", bold=True, anchor="end")
    s.end()
    matrix_axes(s, GX, GY, GX + GW, GY + gh, t["y"], t["x"], t["yt"][1], t["yt"][0], t["xt"][1], t["xt"][0], xrev=True,
                ycut=(GY + CHT + RG / 2, "≈10%"), xcut=(GX + CWD + G / 2, "1"))
    return s.render()


# ------------------------------------------------------------------ Matriz McKinsey
def tool_ge(L):
    """Tool slide: the McKinsey matrix: nine cells in three zones, the factors behind each axis, and one axis scored."""
    t = W[L]["T_ge"]
    GX, GY, CWD, CHT = 20 + axes_room(*t["yt"]), 16, 96, 80
    RX, RW = 380, 240
    ha, hp = _block_h(RW, *t["fa"]), _block_h(RW, *t["fp"])
    yc = 16 + ha + 8 + hp + 8
    hc = 21 + 19 + 14 * len(t["ex"]) + 22 + 12 + 26 + 8
    base = max(GY + 3 * CHT + AX_BELOW + 3, yc + hc)
    s = Svg(640, base + 16, t["desc"])
    for r in range(3):
        for c in range(3):
            s.rect(GX + c * CWD, GY + r * CHT, CWD, CHT, fill=ZT_GE[r + c] + "_s", stroke="white", rx=0, sw=2)
    s.group("tpl off")
    for r, c, name, tone in t["zones"]:
        x, y = GX + c * CWD, GY + r * CHT
        nl = len(_wr(name, CWD - 16, HS, True))
        _lines(s, x + CWD / 2, y + CHT / 2 - 7.5 * (nl - 1) + 4, name, CWD - 16, HS, lh=15, anchor="middle", bold=True, color=tone)
    s.end()
    s.group("tex", t["src"])
    for key, p, a in GE10:
        zt = ZT_GE[min(4, int((5 - a) / 4 * 3) + int((5 - p) / 4 * 3))]
        s.tag(GX + (5 - p) / 4 * 3 * CWD, GY + (5 - a) / 4 * 3 * CHT, W[L][key], tone=zt, dot="right" if key == "pb" else "left")
    s.end()
    matrix_axes(s, GX, GY, GX + 3 * CWD, GY + 3 * CHT, t["y"], t["x"], t["yt"][1], t["yt"][0], t["xt"][1], t["xt"][0], xrev=True)
    _block(s, RX, 16, RW, ha, "blue", *t["fa"])
    _block(s, RX, 16 + ha + 8, RW, hp, "blue", *t["fp"])
    _bx(s, RX, yc, RW, hc, "blue")
    s.text(RX + PAD, yc + 21, t["sc"], size=HS, bold=True, color="blue", anchor="start")
    yy, tot = yc + 40, 0
    for f, wt, sc in t["ex"]:
        tot += wt * sc
        s.text(RX + PAD, yy, f, size=BS, anchor="start")
        s.text(RX + RW - PAD, yy, "%s × %s = %s" % (num(L, wt, 1), num(L, sc, 0), num(L, wt * sc, 1)), size=BS, anchor="end")
        yy += 14
    s.line(RX + PAD, yy - 7, RX + RW - PAD, yy - 7, color="line")
    s.text(RX + PAD, yy + 8, t["total"], size=BS, bold=True, anchor="start")
    s.text(RX + RW - PAD, yy + 8, num(L, tot, 1), size=BS, bold=True, anchor="end")
    yy += 22
    sx0, sx1 = RX + PAD + 12, RX + RW - PAD - 12
    px = lambda v: sx0 + (v - 1) / 4 * (sx1 - sx0)
    for (lo, hi), tone, lab in zip(((1, 7 / 3), (7 / 3, 11 / 3), (11 / 3, 5)), ("red", "orange", "green"), t["bands"]):
        s.rect(px(lo), yy, px(hi) - px(lo), 10, fill=tone + "_s", stroke=tone, rx=0, sw=1.2)
        s.text((px(lo) + px(hi)) / 2, yy + 26, lab, size=SS, color=tone, bold=True)
    s.text(sx0 - 4, yy + 9, "1", size=SS, color="muted", anchor="end")
    s.text(sx1 + 4, yy + 9, "5", size=SS, color="muted", anchor="start")
    s.polygon([(px(tot), yy + 11), (px(tot) - 4, yy + 17), (px(tot) + 4, yy + 17)], fill="fg", stroke="fg", sw=1)
    s.line(px(tot), yy - 3, px(tot), yy + 11, color="fg", sw=1.6)
    if yy + 26 + 8 > yc + hc:
        raise ValueError("McKinsey scoring block overflows")
    return s.render()


# ------------------------------------------------------------------ Matriz ADL
def tool_adl(L):
    """Tool slide: the ADL matrix: the life-cycle stages over the columns, five positions as rows, three zones, and the two risks."""
    t = W[L]["T_adl"]
    GX, CWD, GY, CHT = 196, 64, 104, 40
    AXX = 20 + axes_room(*t["yt"]) - 8    # the y axis line, left of the position boxes
    PX = AXX + 8
    PW = GX - 6 - PX
    GW, GH = 4 * CWD, 5 * CHT
    ZX = 490
    s = Svg(640, GY + GH + AX_FOOT, t["desc"])
    # industry risk, over the stages
    s.text(GX + GW / 2, 27, t["ir"], size=SS, color="orange", bold=True)
    s.arrow(GX + GW, 34, GX, 34, color="orange", sw=1.4)
    BY, BH = 42, 40
    _bx(s, GX, BY, GW, BH, "grey")
    for c in range(1, 4):
        s.line(GX + c * CWD, BY + 4, GX + c * CWD, BY + BH - 4, color="line", dash="3 3")
    base, amp, mu, sd = BY + BH - 5, BH - 13, GX + 2.4 * CWD, 0.95 * CWD
    s.path("M" + " L".join("%.1f,%.1f" % (x, base - amp * math.exp(-((x - mu) / sd) ** 2)) for x in range(GX + 4, GX + GW - 3, 4)),
           color="blue", sw=1.6)
    s.text(GX + 7, BY + 13, t["curve"], size=SS, color="muted", anchor="start")
    for c, st in enumerate(t["stages"]):
        s.text(GX + c * CWD + CWD / 2, GY - 8, st, size=SS, bold=True, color="muted")
    for r in range(5):
        for c in range(4):
            s.rect(GX + c * CWD, GY + r * CHT, CWD, CHT, fill=ZT[ZONES[r][c]] + "_s", stroke="white", rx=0, sw=2)
    s.group("tpl off")
    for numr, (r, c) in (("I", (1, 1)), ("II", (3, 1)), ("III", (4, 2))):
        _ring(s, GX + c * CWD + CWD / 2, GY + r * CHT + CHT / 2, 12, ZT[ZONES[r][c]], numr)
    s.end()
    s.group("tex", t["src"])
    for key, c, r in ADL:
        s.tag(GX + c * CWD + 12, GY + r * CHT + CHT / 2, W[L][key], tone=ZT[ZONES[r][c]])
    s.end()
    for r, (name, d) in enumerate(t["pos"]):
        y = GY + r * CHT + 2
        _bx(s, PX, y, PW, CHT - 4, "grey")
        s.text(PX + 8, y + 15, name, size=HS, bold=True, anchor="start")
        if text_width(d, SS) > (PW - 16) * WRAP:
            raise ValueError("ADL position text too wide: " + d)
        s.text(PX + 8, y + 29, d, size=SS, color="muted", anchor="start")
    s.arrow(GX + GW + 12, GY, GX + GW + 12, GY + GH, color="orange", sw=1.4)
    s.vtext(GX + GW + 29, GY + GH / 2, t["cr"], size=SS, color="orange")
    matrix_axes(s, GX, GY, GX + GW, GY + GH, t["y"], t["x"], t["yt"][1], t["yt"][0], t["xt"][0], t["xt"][1], ax=AXX)
    zy = BY
    for numr, name, body, tone in t["zones"]:
        nt = len(_wr(name, 620 - ZX - 46, HS, True))
        nb = len(_wr(body, 620 - ZX - 20, BS))
        by = max(21 + 15 * (nt - 1) + 17, 44)
        zh = by + 13.5 * (nb - 1) + 4 + 9
        _bx(s, ZX, zy, 620 - ZX, zh, tone)
        _ring(s, ZX + 19, zy + 18, 10, tone, numr)
        _lines(s, ZX + 36, zy + 22, name, 620 - ZX - 46, HS, lh=15, bold=True, color=tone)
        _lines(s, ZX + PAD, zy + by, body, 620 - ZX - 20, BS, lh=13.5)
        zy += zh + 8
    if zy - 8 > GY + GH:
        raise ValueError("ADL zone cards overflow")
    return s.render()


# "See example": the one source line under each tool slide whose example is not in its own T_ dict
TEX_SRC = dict(en=dict(swot="Example: Inditex (unit 4)", vc="Example: Inditex (unit 4)", vrio="Example: Inditex (unit 4)"),
               es=dict(swot="Ejemplo: Inditex (unidad 4)", vc="Ejemplo: Inditex (unidad 4)", vrio="Ejemplo: Inditex (unidad 4)"))
