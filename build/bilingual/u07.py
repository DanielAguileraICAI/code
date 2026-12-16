"""Unit 7, corporate strategy: the framework figures and the Disney case figures, in English (L="en") or Spanish (L="es").
Deal values and dates are public figures, rounded. The growth-gap index is illustrative.
The three calculation slides (hinges, PagoYa, harvest) belong to worked examples 1, 3 and 6 and keep their fictional firms."""
from svg import Svg as _Svg, C


class Svg(_Svg):
    """svg.Svg with a little more side padding in wrapped boxes: the wrap estimate runs short for these long labels."""
    def box(self, x, y, w, h, text="", *a, pad=8, **k):
        return super().box(x, y, w, h, text, *a, pad=pad + max(1, round(w * 0.025)), **k)
from bilingual.common import money, num, pct, rows


def th(L, v):
    """Whole number with thousands: 50,000 in English, 50.000 in Spanish."""
    t = "{:,}".format(int(round(v)))
    return t.replace(",", ".") if L == "es" else t


def usd(L, bn):
    """A dollar amount given in billions: $71.3bn / $660m in English, 71.300 M$ / 660 M$ in Spanish."""
    if L == "es":
        return th(L, bn * 1000) + "\u00a0M$"
    if bn < 1:
        return "$%dm" % round(bn * 1000)
    return "$" + ("%.1f" % bn).rstrip("0").rstrip(".") + "bn"


class _Fmt:
    """fmt object for Svg.hbars (it calls fmt.format(v))."""
    def __init__(self, L, d=1):
        self.L, self.d = L, d

    def format(self, v):
        return num(self.L, v, self.d)


W = {
    "en": dict(
        # ---------------------------------------------------------------- 7.1 Ansoff
        af_t="Ansoff's product–market matrix",
        af_cells=[["sell more of today's products to today's customers", "new products for the customers the firm already serves"],
                  ["today's products for new segments, uses or countries", "new products for new markets, related or not"]],
        af_titles=[["1. Market penetration", "2. Product development"], ["3. Market development", "4. Diversification"]],
        af_x=["Existing products", "New products"], af_y=["Existing\nmarkets", "New\nmarkets"],
        af_risk="risk and new capabilities rise from cell 1 to cell 4",
        gg_t="The growth gap", gg_s="what the three expansion cells leave uncovered",
        gg_labs=["today", "1", "2", "3", "gap", "target"],
        gg_f="gap = target − today − (1 + 2 + 3)", gg_r="→ diversify, acquire or lower the target",
        af_desc="Description: left, Ansoff's matrix, existing or new products by existing or new markets, with risk rising from market "
                "penetration to diversification; right, the growth gap: today's size plus what each expansion cell adds falls short of the target.",
        at_t="Disney's moves on a timeline, one lane per cell",
        at_lanes=[("1. Market penetration", "same product, same market", "green"), ("2. Product development", "new product, same customers", "blue"),
                  ("3. Market development", "same product, new market", "blue"), ("4. Diversification", "new product, new market", "orange")],
        at_ev=[(0, 1971, "hotels inside\nthe resort", "c"), (0, 2021, "Genie+\npaid queue-skip", "c"),
               (1, 1994, "Broadway\nshows", "c"), (1, 2019, "Disney+", "c"),
               (2, 1983, "Tokyo", "c"), (2, 1992, "Paris", "c"), (2, 2005, "Hong Kong", "c"), (2, 2016, "Shanghai", "c"),
               (3, 1996, "ABC and ESPN", "l"), (3, 1998, "Disney Cruise Line", "r")],
        at_desc="Description: a timeline from 1965 to 2025 with one lane per Ansoff cell: penetration, hotels inside Walt Disney World in 1971 "
                "and Genie+ in 2021; product development, Broadway shows from 1994 and Disney+ in 2019; market development, parks in Tokyo 1983, "
                "Paris 1992, Hong Kong 2005 and Shanghai 2016; diversification, ABC and ESPN in 1996 and Disney Cruise Line in 1998.",
        ar_t="What each move reused, and what Disney had to learn",
        ar_cols=[("1. Penetration", "Genie+, paid queue-skipping (2021)", "the same parks, guests, app and characters",
                  "a price for skipping the queue", "guests' goodwill if prices feel too high", "green"),
                 ("2. Product development", "Disney+ (2019)", "characters, films and the families who know them",
                  "streaming technology (bought: BAMTech), billing, a monthly fee", "years of losses: first profit only in 2024", "blue"),
                 ("3. Market development", "Disneyland Paris (1992)", "the park formula and the characters",
                  "European guests and weather, French labour rules, outside shareholders", "Paris lost money in its first years", "blue"),
                 ("4. Diversification", "Disney Cruise Line (1998)", "the characters and the service style",
                  "ships, sea operations and ports: a new industry with large fixed costs", "a large investment outside Disney's know-how", "orange")],
        ar_reused="Reused", ar_new="New", ar_risk="Risk",
        ar_arrow="the share of new capabilities, and the risk, rise from cell 1 to cell 4",
        ar_desc="Description: four columns, one Disney move per Ansoff cell, Genie+, Disney+, Disneyland Paris and Disney Cruise Line; in each, a "
                "green box of what the move reused and an orange box of what was new, which grows from left to right, and the risk it carried.",
        gp_t="Disney's growth gap (illustrative index, today = 100)",
        gp_rows=["Target", "Its own cells", "With Fox (2019)"],
        gp_seg=["today 100", "parks", "Disney+", "abroad"], gp_gap="gap 8", gp_fox="Fox",
        gp_r=[("The gap", "130 − 122 = **8** that its own cells cannot cover", "red"),
              ("The filler (real)", "**21st Century Fox**, 2019, about %s: films, series, Hulu, Star India", "orange"),
              ("Then judge it", "on its return, not on the revenue it adds", "blue")],
        gp_desc="Description: three bars on an illustrative index: the target of 130; what Disney's own cells reach, 100 today plus 6 from the "
                "parks, 10 from Disney+ and 6 from new countries, 122, leaving a gap of 8; and the same bar with 21st Century Fox, bought in 2019, "
                "closing the gap.",
        # ---------------------------------------------------------------- 7.2 vertical integration
        if_t1="Along the value system", if_chain=["Suppliers", "The firm", "Distributors", "Customers"],
        if_back="backward", if_fwd="forward",
        if_ct=("Transaction costs (Ct): using the market", "search, negotiation, contracts, monitoring, enforcement; investments specific to one partner invite hold-up"),
        if_ca=("Administration costs (Cadm): doing it inside", "coordination and overheads, weaker incentives without market pressure, capital tied up"),
        if_drv="Ct rises with **asset specificity, uncertainty and frequency**",
        if_t2="Make or buy: the lower bar wins",
        if_A=("A. Standard input", "many suppliers"), if_B=("B. Specific input", "few suppliers"),
        if_buy="Buy", if_make="Make", if_price="market\nprice", if_own="own\ncost",
        if_vA="Ct < Cadm: buy", if_vB="Ct > Cadm: make",
        if_desc="Description: left, suppliers, the firm, distributors and customers in a row, with backward integration towards the suppliers and "
                "forward integration towards the customers, and what transaction and administration costs include; right, two make-or-buy "
                "comparisons: a standard input is cheaper to buy, a specific input is cheaper to make once its transaction costs are added.",
        hg_t1="50,000 hinges a year (€k)", hg_buy="Buy", hg_make="Make",
        hg_bsegs=["price 2.00 × 50k = 100", "search, monitoring 30", "late deliveries 20"], hg_btot="150: €3.00 each",
        hg_msegs=["machines 60", "materials, labour 55", "coordination 15"], hg_mtot="130: €2.60 each",
        hg_save="Make: saves 150 − 130 = **€20k** (13%)",
        hg_t2="Cost by volume: where the lines cross", hg_q="hinges a year", hg_lb="Buy = 50 + 2.00 × q", hg_lm="Make = 75 + 1.10 × q",
        hg_cross="27,800", hg_bc="buy is cheaper", hg_mc="make is cheaper", hg_30="At 30,000: buy 110, make 108, almost equal",
        hg_desc="Description: make or buy 50,000 hinges: buying costs 100 plus 30 of transaction costs plus 20 of late deliveries, 150 in total; "
                "making costs 60 of machines, 55 of materials and labour and 15 of coordination, 130. Right: the cost lines by volume cross at about 27,800 hinges.",
        ic_t="Disney's value system: what it owns, licenses or leaves to the market",
        ic_sup_h="Content suppliers", ic_out_h="Ways to the public",
        ic_sup=[("Pixar", "a contract 1991–2006, then bought"), ("Marvel", "bought in 2009"), ("Lucasfilm", "bought in 2012")],
        ic_mid=("Disney studios", "films, series and characters"),
        ic_out=[("Cinemas", "independent chains", "dashed"), ("TV: ABC and ESPN", "bought in 1996", "solid_blue"),
                ("Netflix", "licence for new films, to 2019", "purple"), ("Disney+", "its own service, 2019", "solid_blue"),
                ("Parks and cruises", "owned and run by Disney", "solid_blue"), ("Toys and products", "licensed to makers (Hasbro, Mattel)", "purple")],
        ic_back="backward: it bought its suppliers", ic_fwd="forward: it took over the way to the viewer",
        ic_leg=["in-house", "contract or licence", "market"],
        ic_desc="Description: Disney's value system: content suppliers Pixar, Marvel and Lucasfilm, bought; Disney's studios in the middle; and the "
                "ways to the public: cinemas left to the market, ABC and ESPN bought, Netflix licensed until 2019 and then Disney+, parks and "
                "cruises owned, toys licensed to makers.",
        dr_t="Three drivers of transaction costs: Pixar's films against toy making",
        dr_cols=("Pixar's films (a supplier until 2006)", "Toy making (licensees)"),
        dr_rows=[("Asset specificity", ("a unique team and films no other studio could supply", "high"), ("many factories can make a licensed toy", "low")),
                 ("Uncertainty", ("each film a gamble; the 2004 talks to renew broke down", "high"), ("sales per product are easy to measure and price", "low")),
                 ("Frequency", ("a new film almost every year, under one contract", "high"), ("new ranges every season, many makers bidding", "low")),
                 ("Administration cost", ("a different creative culture: Disney kept Pixar's campus, name and leaders", "medium"),
                  ("factories, stock and retail risk Disney does not need", "high"))],
        dr_v=("Ct > Cadm: buy the supplier (2006, about %s in shares)", "Ct < Cadm: license it (the doll licence moved from Mattel to Hasbro in 2016)"),
        dr_desc="Description: Pixar's films and toy making compared on the three drivers of transaction costs and on administration cost: Pixar is "
                "high on specificity, uncertainty and frequency, so Disney bought it in 2006; toy making is low on all three, so Disney licenses it.",
        fw_h=(("Use the market", "license new films to Netflix (until 2019)"), ("Do it inside", "Disney+, its own service (2019)")),
        fw_gain_t="What Disney gets",
        fw_gain=("licence fees, with no technology or marketing to pay for", "the viewer, the data and the price; every brand in one app"),
        fw_cost_t=("Transaction costs (Ct)", "Administration costs (Cadm)"),
        fw_cost=("Netflix owns the viewer and the data; its bargaining power grows at each renewal; a rival grows on Disney's films",
                 "technology bought (BAMTech, 2016–17), content and marketing spending, losses until 2024"),
        fw_v="Disney judged the market's hidden costs higher: the relationship with the viewer is specific to its brands and a source of competitive advantage.",
        fw_desc="Description: two columns, licensing new films to Netflix against Disney's own service Disney+, each with what Disney gets and "
                "what it costs: transaction costs for the market route, administration costs for the in-house route.",
        # ---------------------------------------------------------------- 7.3 diversification
        df_rel_t="Related: horizontal links", df_unrel_t="Unrelated: vertical links",
        df_pool=("Shared resource", "a brand, characters, a technology, a channel or a competence"),
        df_biz=["Business A", "Business B", "Business C"],
        df_scope=("Economies of scope", "one resource or activity serves several businesses at a lower total cost"),
        df_power=("Market power", "joint bargaining, cross-subsidies, vertical integration"),
        df_office="Corporate office", df_ubiz=["Business X", "Business Y", "Business Z"],
        df_roles=[("Parenting", "central functions and management know-how"), ("Restructuring", "of the assets, capital and management it buys"),
                  ("Portfolio", "moves cash from cows to stars and question marks")],
        df_test="**The test for both: 1 + 1 > 2.** Is the industry attractive (five forces)? Does entry cost less than the value it creates? "
                "Is the business better off inside the group?",
        df_desc="Description: left, related diversification: one shared resource linked sideways to three businesses, giving economies of scope "
                "and market power; right, unrelated diversification: a corporate office linked down to three businesses, adding value through "
                "parenting, restructuring and portfolio management; bottom, the 1 + 1 > 2 test and its three checks.",
        fz_t="One film, six businesses: Frozen's path through Disney",
        fz_lanes=["Films", "Consumer products", "Television (ABC)", "Parks", "Stage", "Disney+"],
        fz_ev=[(0, 2013, "Frozen: about $1.3bn at the box office"), (0, 2019, "Frozen II"),
               (1, 2014, "Elsa dolls sell out in the shops"), (2, 2014, "Elsa and Anna join Once Upon a Time"),
               (3, 2016, "the Frozen Ever After ride opens at Epcot"), (4, 2018, "a Frozen musical on Broadway"),
               (5, 2020, "Frozen II on Disney+")],
        fz_scope="**Economies of scope**: the film creates the character once; every other business reuses it at a small extra cost, "
                 "and each one advertises the rest.",
        fz_desc="Description: one lane per Disney business, 2013 to 2020: the film Frozen in 2013, Elsa dolls and a Once Upon a Time storyline "
                "on ABC in 2014, the Frozen Ever After ride at Epcot in 2016, a Broadway musical in 2018, Frozen II in 2019 and on Disney+ in "
                "2020; a dashed line follows the character from business to business.",
        mv_t="Porter's three tests applied to Marvel (2009)",
        mv_tests=[("1. Attractiveness", "Is the industry worth being in? Franchise films with famous characters, and few owners of such "
                   "libraries: Marvel's held more than 5,000.", "pass", "green"),
                  ("2. Cost of entry", "Does entry cost less than it creates? About $4bn in cash and shares, a premium over Marvel's "
                   "market price.", "watch: the price", "orange"),
                  ("3. Better-off", "Is it worth more inside Disney? Disney's distribution, parks, products and later Disney+ use each "
                   "character many times.", "pass", "green")],
        mv_ev="**Evidence that it was better off inside:** Avengers: Endgame (2019) took about $2.8bn at the box office; Avengers Campus "
              "opened in Disney's California park (2021); Marvel series on Disney+ from 2021.",
        mv_n1="Tests 2 and 3 together are the M&A value rule: the premium must stay below the synergies.",
        mv_n2="Diversifying because the group has spare cash, or for prestige, fails test 3.",
        mv_desc="Description: Porter's three tests on Disney's purchase of Marvel in 2009: attractiveness passes, cost of entry is the test to "
                "watch because of the price, better-off passes; below, the evidence from films, parks and Disney+.",
        pf_x="Relative market share", pf_y="Market growth", pf_hi="high", pf_lo="low",
        pf_q=["Stars", "Question marks", "Cash cows", "Dogs"],
        pf_c=["Parks", "TV", "Disney+"], pf_cash="cash", pf_aim="aim", pf_note="positions read from the case, not market data",
        pf_rt="The centre's cash decisions",
        pf_items=[("Parks, Experiences and Products", "the main source of profit and still growing: about $60bn of investment planned over ten years (2023)", "green"),
                  ("Traditional TV channels", "viewers leave for streaming: run for cash; Iger said in 2023 they may not be core", "grey"),
                  ("Disney+ and streaming", "lost money every year until 2024, funded by the rest to build share", "orange"),
                  ("The test for the centre", "it adds value only if it moves cash better than investors would", "blue")],
        pf_desc="Description: Disney's businesses on a BCG matrix: the parks a cash cow, the traditional TV channels a cash cow sliding towards the "
                "dogs, Disney+ a question mark; arrows show cash moving from the parks and TV to streaming. Right, the centre's decisions on each.",
        # ---------------------------------------------------------------- 7.4 build, ally or buy
        mf_heads=[("Build", "internal development", "blue"), ("Ally", "alliances and joint ventures", "purple"), ("Buy", "mergers and acquisitions", "orange")],
        mf_rows=[("Speed", [("slow: years to build capabilities", "red"), ("medium: uses the partner's assets", "orange"), ("fast: in business on day one", "green")]),
                 ("Control", [("full", "green"), ("shared: needs trust", "orange"), ("full above 50% of the shares", "green")]),
                 ("Cost and capital", [("spread over time, no premium", "green"), ("shared with the partner", "green"), ("price plus a premium, often > 30%", "red")]),
                 ("Integration risk", [("none: one culture", "green"), ("partner conflicts, know-how leaks", "orange"), ("culture clash; most deals destroy value", "red")]),
                 ("Reversibility", [("low: sunk investment", "orange"), ("high: unwind the agreement", "green"), ("low: costly to sell again", "red")])],
        mf_leg=["strength", "it depends", "weakness"],
        mf_desc="Description: building, allying and buying compared on speed, control, cost and capital, integration risk and reversibility, with "
                "green, orange and red ratings.",
        pg_t="PagoYa (fictional fintech) enters Mexico: €m, 10% discount rate, profits as perpetuities",
        pg_heads=["Build", "Joint venture 50/50", "Buy a local fintech"],
        pg_rows=[("Pay today", ["€25m", "€10m", "€70m"]),
                 ("Profit to PagoYa", ["€8m a year from year 4", "half of €12m = €6m a year from year 2", "€10m a year from year 1"]),
                 ("Value when profits start", ["8 / 0.10 = 80 at year 3", "6 / 0.10 = 60 at year 1", "10 / 0.10 = 100 today"]),
                 ("Discounted to today", ["80 / 1.1³ = 60.1", "60 / 1.1 = 54.5", "100"])],
        pg_npv="NPV", pg_res=["60.1 − 25 = **€35.1m**", "54.5 − 10 = **€44.5m**", "100 − 70 = **€30.0m**"],
        pg_v="**Joint venture**: the most value, fast and reversible, and the bank brings licences and customers. Agree an option to buy the "
             "partner's half later.",
        pg_desc="Description: PagoYa entering Mexico: build costs 25 for 8 a year from year 4, NPV 35.1; a 50/50 joint venture costs 10 for 6 a "
                "year from year 2, NPV 44.5; buying costs 70 for 10 a year from year 1, NPV 30.0. Discount rate 10%.",
        mt_t="What each Disney choice gave up, and what decided it",
        mt_h=("What it gave up", "What decided it"),
        mt_rows=[(("Build", "Walt Disney World, Florida (1971)", "blue"), ("Speed", "years: land bought in the 1960s, opened in 1971"),
                  ("Control", "Disney designs and runs it all, hotels included")),
                 (("Ally", "Shanghai Disneyland (2016)", "purple"), ("Control", "shared: Disney owns 43%, its partner the rest"),
                  ("Cost and capital", "a state-owned partner put up most of the capital and opened the way in China")),
                 (("Buy", "Marvel (2009)", "orange"), ("Cost and capital", "about $4bn, a premium included"),
                  ("Speed", "more than 5,000 characters on day one"))],
        mt_v="No method won on every criterion: each choice gave one up to win the one the case needed.",
        mt_desc="Description: three Disney choices, each between what it gave up and what decided it: building Walt Disney World gave up speed "
                "for control; allying for Shanghai Disneyland gave up control for the partner's capital and access; buying Marvel paid a premium "
                "for speed.",
        pk_events=[("US parks (1955, 1971)", "built in-house"), ("Tokyo 1983", "licence: a Japanese firm owns it and pays royalties"),
                   ("Paris 1992", "opened with outside shareholders"), ("Hong Kong 2005", "joint venture with the Hong Kong government"),
                   ("Shanghai 2016", "joint venture with a Shanghai state group"), ("Paris 2017", "Disney buys out the others: wholly owned")],
        pk_leg=["build", "ally (licence, JV)", "buy", "listed company"],
        pk_desc="Description: timeline of Disney's parks and how each was entered: the US parks built in-house; Tokyo 1983 by licence; Paris 1992 "
                "with outside shareholders, wholly owned from 2017; Hong Kong 2005 and Shanghai 2016 as joint ventures.",
        da_t="The seven types of alliance, and Disney's use of each", da_v="more shared assets and commitment", da_none="no well-known Disney example",
        da_rows=[("Long-term contract", "one activity, for years", "Pixar made the films, Disney financed and distributed them (1991–2006): "
                  "its output without owning it", "blue"),
                 ("Franchise", "the whole format, for fees", "", "blue"),
                 ("Licence", "one asset, for a royalty", "Tokyo Disneyland (1983), owned and run by Oriental Land; toys made by licensees: "
                  "royalties with no capital at risk", "blue"),
                 ("Subcontracting", "part of the product, to your design", "cruise ships built to Disney's design in Italian and German "
                  "shipyards: skills it lacks", "blue"),
                 ("Spin-off", "employees set up a supplier", "", "green"),
                 ("Consortium", "one large project, together", "", "purple"),
                 ("Joint venture / UTE", "a jointly owned company", "Hong Kong (2005), Shanghai (2016), A+E Networks with Hearst, Hulu with "
                  "rival studios: large investments shared", "purple")],
        da_desc="Description: the seven types of alliance from looser to tighter, each with a short definition and Disney's use of it: a long-term "
                "contract with Pixar, licences for Tokyo Disneyland and toys, subcontracted cruise ships, and joint ventures in Hong Kong, Shanghai, "
                "A+E Networks and Hulu; franchise, spin-off and consortium have no well-known Disney example.",
        # ---------------------------------------------------------------- 7.5 M&A
        maf_t="Is the deal worth the price?",
        maf_labs=["Target\nstandalone", "+ cost\nsynergies", "+ revenue\nsynergies", "−\nintegration", "= value to\nthe buyer", "price\npaid"],
        maf_prem="premium", maf_gap="value\ndestroyed",
        maf_boxes=[("Net synergies", "PV(cost) + PV(revenue) − integration costs", "blue"), ("The rule", "value is created only if premium < net synergies", "green"),
                   ("Maximum premium", "net synergies ÷ standalone value", "orange"), ("Timing", "premium paid on day one; synergies later and uncertain", "red")],
        maf_ctl="Control by stake", maf_segs=["minority", "majority", "absolute"],
        maf_desc="Description: the synergy bridge without figures: the target's standalone value plus cost and revenue synergies minus integration "
                 "costs gives its value to the buyer, against a price equal to the standalone value plus a premium; right, the rules that follow; "
                 "bottom, control by stake: minority below 50%, majority from 50 to 80%, absolute above 80%.",
        px_t="Pixar: the price on day one, the synergies for years after",
        px_paid=("Paid on day one (2006)", "about %s in Disney shares"),
        px_integ=("Integration kept light", "Pixar kept its campus, its name and its leaders"),
        px_ev=[(2006, "2006: talent", "Catmull and Lasseter also take over Disney Animation", "blue", "up"),
               (2013, "2013: the talent pays", "Frozen, from the revived Disney Animation: about $1.3bn", "blue", "up"),
               (2012, "2012: parks", "Cars Land opens in Disney's California park", "green", "down"),
               (2018, "2018: parks", "Toy Story Land opens in Florida", "green", "down")],
        px_v="**Verdict**: the synergies kept coming long after the shares were paid; the deal is cited as worth more than its price.",
        px_desc="Description: a timeline from 2006 to 2018: Disney paid about 7.4 billion dollars in shares for Pixar in 2006 and kept the "
                "integration light; Catmull and Lasseter took over Disney Animation in 2006, which made Frozen in 2013; Cars Land opened in "
                "California in 2012 and Toy Story Land in Florida in 2018.",
        fx_t="The bidding for 21st Century Fox ($bn)",
        fx_bids=[("Disney\nDec 2017", 52.4, "shares"), ("Comcast\nJun 2018", 65.0, "cash"), ("Disney\nJun 2018", 71.3, "cash and shares")],
        fx_note="Comcast withdrew in July 2018",
        fx_r=[("The bidding war", "71.3 − 52.4 = **+$18.9bn** (+36%)"), ("Cost synergies announced", "about **$2bn a year** by 2021"),
              ("Worth, at an illustrative 10%", "2 / 0.10 = **about $20bn**"), ("So", "the extra price alone ≈ **all of them**"),
              ("Before closing", "Fox Corporation was split off (2019)")],
        fx_desc="Description: the offers for 21st Century Fox: Disney 52.4 billion dollars in shares in December 2017, Comcast 65 billion in cash "
                "in June 2018, Disney 71.3 billion in cash and shares; the extra 18.9 billion compared with about 2 billion a year of cost synergies.",
        fr_syn_h="Synergies Disney expected (+)", fr_risk_h="Risks the checklist flags (−)",
        fr_syn=[("Cost", "about $2bn a year from combining two studios, their overheads and their distribution"),
                ("Growth", "Fox's films and series for Disney+, a majority of Hulu, Star India and its Hotstar service"),
                ("Other", "X-Men, Avatar and The Simpsons under one roof with Disney's brands")],
        fr_risks=[("Financial", "price up 36% in the bidding war; debt to pay the cash part"),
                  ("Legal", "US competition rules: sell Fox's 22 regional sports networks (to Sinclair, about %s)"),
                  ("Competitors", "Comcast's rival bid set the price Disney had to pay"),
                  ("Operational", "merge two studios' release plans, staff and systems"),
                  ("Culture", "job cuts; two management teams to merge"),
                  ("Technology", "run Hulu's and Hotstar's platforms alongside Disney+")],
        fr_base="**Standalone value first**: what Fox's film studio, TV channels, Hulu stake and Star India were worth on their own; the synergies "
                "go on top and the risks come off.",
        fr_desc="Description: the M&A checklist filled with the Fox deal: cost, growth and other synergies on the left; financial, legal, "
                "competitor, operational, culture and technology risks on the right; the standalone value below.",
        hu_t="Disney's stake in Hulu (%)", hu_bands=["minority", "majority", "absolute"],
        hu_ev=[("2009", "about 30%: one owner among rival studios"),
               ("2019", "60% with Fox's stake, 67% after AT&T's exit; Comcast hands over control"),
               ("2023", "100%: Disney buys Comcast's third, about %s")],
        hu_note="Each threshold changes what Disney decides alone: above 50% it runs Hulu and consolidates it; at 100% it needs no partner.",
        hu_desc="Description: a step chart of Disney's stake in Hulu from 2009 to 2023 against the minority, majority and absolute bands: about "
                "30 percent from 2009, 60 and then 67 percent in 2019, 100 percent in 2023 after buying Comcast's third.",
        # ---------------------------------------------------------------- 7.6 restructuring
        rf_h=["1. Diagnose", "2. Fix it inside", "3. Or exit at the highest value"],
        rf_trig=("Triggers", "losses, or no synergies with the rest of the group"),
        rf_fix=("Usually fixable inside", "inefficient management, growth beyond capacity, a wrong competitive strategy, high costs"),
        rf_struct=("Usually structural", "new rivals took the advantage; a lasting fall in demand"),
        rf_fixes=[("Assets", "sell unproductive assets, cut the cost base"), ("Capital", "change the debt–equity mix"),
                  ("Management", "new team, structure and reporting lines")],
        rf_ifnot="if not",
        rf_exits=[("Sale", "the best offer: IPO, trade sale, buyout", 1.0, "green"), ("Harvest", "PV of the cash while the unit shrinks", 0.82, "orange"),
                  ("Liquidation", "the assets, sold one by one", 0.62, "grey")],
        rf_rule="Compare the three values and take the highest; exit early, before buyers see the decline.",
        rf_check="Before exiting, check what the unit gives the rest of the group: shared customers, capacity or brand leave with it.",
        rf_desc="Description: left, the triggers and the causes, those usually fixable inside and those usually structural; middle, the three "
                "internal fixes: assets, capital and management; right, the three exits, sale, harvest and liquidation, compared by value.",
        hv_t1="Harvest: cash by year and its present value (€m)", hv_yr=["Year 1", "Year 2", "Year 3"], hv_assets="assets 2",
        hv_pv=["7.27", "4.96", "4.51"], hv_f=["÷ 1.1", "÷ 1.1²", "÷ 1.1³"], hv_sum="PV = 7.27 + 4.96 + 4.51 = **€16.7m**",
        hv_def="harvest = stop investing, price to sell, take the cash, close",
        hv_t2="Compare the options (€m)", hv_bars=["Sale to a rival", "Harvest", "Liquidation"],
        hv_sell="**Sell**: 18 > 16.7 > 12, but only €1.3m ahead of harvesting: a small error in the estimates changes the answer.",
        hv_keep="Keeping it is no option: it needs **€5m a year** of investment and earns no operating profit.",
        hv_n=["Check the cause first: if it is bad management, a fix inside", "may be worth more than any exit."],
        hv_desc="Description: a division with no profit: harvesting yields 8, 6 and 4 plus 2 from the assets over three years, a present value of "
                "16.7 at 10%; a rival offers 18; liquidating today brings 12. Sell.",
        dg_h=("Cause (the course's name) and the case", "Remedy Disney chose"),
        dg_rows=[("Growth beyond capacity", "streaming spending ran ahead of revenue: losses every year from 2019",
                  "Assets and cost: less content spending, higher prices; first streaming profit in 2024", "blue"),
                 ("Inefficient management", "the 2020 structure took budgets and accountability away from the creative leaders",
                  "Management: three segments (2023), the creative leaders control their budgets again", "blue"),
                 ("High costs", "overheads built for a larger, faster-growing group",
                  "Assets: about 7,000 jobs cut and a %s savings target (2023)", "blue"),
                 ("Structural fall in demand", "cord-cutting: fewer homes pay for TV channels",
                  "Harvest: run the channels for cash; in 2023 Iger said they may not be core", "red"),
                 ("New rivals took the advantage", "Star India lost the IPL streaming rights to a Reliance-backed rival (2022)",
                  "Partial exit: merged into a Reliance-led joint venture (2024); Disney keeps about 37%", "red")],
        dg_fix="Fix\ninside", dg_exit="Exit",
        dg_desc="Description: five problems Disney faced after 2020, each named with the course's cause, growth beyond capacity, inefficient "
                "management, high costs, a structural fall in demand and new rivals, and matched with the remedy Disney chose: the first three "
                "fixed inside, the last two by harvest or exit.",
        mg_bt="2020: content and distribution split", mg_at="2023: three segments", mg_ceo="Chief executive",
        mg_bc=["Studios", "General entertain-\nment", "Sports"],
        mg_dist=("DMED: distribution", "decides where the content goes, its budget and its price"),
        mg_parks="Parks, Experiences and Products",
        mg_seg=[("Disney Entertainment", "films, TV and Disney+: makes and distributes"), ("ESPN", "sports on TV and ESPN+"),
                ("Parks, Experiences and Products", "unchanged")],
        mg_r=[("Team", "Iger back as chief executive (November 2022)"), ("Structure", "creative leaders control budgets and distribution again"),
              ("Cost", "about 7,000 jobs cut; a %s savings target")],
        mg_desc="Description: Disney's structure in 2020, three content groups feeding one distribution unit, DMED, that controlled budgets, beside "
                "the parks; and in 2023, three segments, Disney Entertainment, ESPN and Parks, Experiences and Products, each making and "
                "distributing its own content; below, the team, structure and cost changes.",
        ex_t="Disney's exits, by type",
        ex_cols=[("Sale", "someone values the unit more than Disney does", "green",
                  [("Miramax", "sold in 2010, about {660}"), ("Fox's regional sports networks", "sold to Sinclair in 2019, about {10.6}: required by US regulators"),
                   ("Star India", "merged into a Reliance-led joint venture (2024): a partial sale")]),
                 ("Harvest", "cash left, but no buyer at a good price", "orange",
                  [("Traditional TV channels", "less new investment; the cash is taken while viewers move to streaming")]),
                 ("Liquidation or closure", "neither a buyer nor cash to harvest", "grey",
                  [("Blue Sky Studios", "the animation studio that came with Fox (Ice Age), closed in 2021")])],
        ex_rule="Pick the exit worth the most: sell when someone values the unit more, harvest while it still yields cash, close when it yields neither.",
        ex_desc="Description: Disney's exits by type: sales of Miramax in 2010 and of Fox's regional sports networks in 2019, and Star India merged "
                "into a joint venture in 2024; the traditional TV channels harvested; Blue Sky Studios closed in 2021.",
    ),
    "es": dict(
        # ---------------------------------------------------------------- 7.1 Ansoff
        af_t="Matriz producto-mercado de Ansoff",
        af_cells=[["vender más de los productos actuales a los clientes actuales", "productos nuevos para los clientes que la empresa ya atiende"],
                  ["los productos actuales para nuevos segmentos, usos o países", "productos nuevos para mercados nuevos, relacionados o no"]],
        af_titles=[["1. Penetración en el mercado", "2. Desarrollo de productos"], ["3. Desarrollo de mercados", "4. Diversificación"]],
        af_x=["Productos existentes", "Productos nuevos"], af_y=["Mercados\nexistentes", "Mercados\nnuevos"],
        af_risk="el riesgo y las capacidades nuevas crecen de la celda 1 a la 4",
        gg_t="La brecha de crecimiento", gg_s="lo que dejan sin cubrir las tres celdas de expansión",
        gg_labs=["hoy", "1", "2", "3", "brecha", "meta"],
        gg_f="brecha = meta − hoy − (1 + 2 + 3)", gg_r="→ diversificar, comprar o bajar la meta",
        af_desc="Descripción: a la izquierda, la matriz de Ansoff, productos existentes o nuevos por mercados existentes o nuevos, con el riesgo "
                "creciendo de la penetración a la diversificación; a la derecha, la brecha de crecimiento: el tamaño actual más lo que aporta cada "
                "celda de expansión se queda por debajo de la meta.",
        at_t="Los movimientos de Disney en el tiempo, una franja por celda",
        at_lanes=[("1. Penetración en el mercado", "mismo producto y mercado", "green"), ("2. Desarrollo de productos", "producto nuevo, mismo cliente", "blue"),
                  ("3. Desarrollo de mercados", "mismo producto, mercado nuevo", "blue"), ("4. Diversificación", "producto y mercado nuevos", "orange")],
        at_ev=[(0, 1971, "hoteles dentro\ndel complejo", "c"), (0, 2021, "Genie+\ncola de pago", "c"),
               (1, 1994, "musicales\nen Broadway", "c"), (1, 2019, "Disney+", "c"),
               (2, 1983, "Tokio", "c"), (2, 1992, "París", "c"), (2, 2005, "Hong Kong", "c"), (2, 2016, "Shanghái", "c"),
               (3, 1996, "ABC y ESPN", "l"), (3, 1998, "Disney Cruise Line", "r")],
        at_desc="Descripción: una cronología de 1965 a 2025 con una franja por celda de Ansoff: penetración, hoteles dentro de Walt Disney World "
                "en 1971 y Genie+ en 2021; desarrollo de productos, musicales en Broadway desde 1994 y Disney+ en 2019; desarrollo de mercados, "
                "parques en Tokio 1983, París 1992, Hong Kong 2005 y Shanghái 2016; diversificación, ABC y ESPN en 1996 y Disney Cruise Line en 1998.",
        ar_t="Lo que reutilizó cada movimiento y lo que Disney tuvo que aprender",
        ar_cols=[("1. Penetración", "Genie+, pagar por saltarse la cola (2021)", "los mismos parques, visitantes, app y personajes",
                  "un precio por saltarse la cola", "la buena voluntad del visitante si el precio parece excesivo", "green"),
                 ("2. Desarrollo de productos", "Disney+ (2019)", "personajes, películas y las familias que los conocen",
                  "tecnología de streaming (comprada: BAMTech), cobro, una cuota mensual", "años de pérdidas: primer beneficio en 2024", "blue"),
                 ("3. Desarrollo de mercados", "Disneyland París (1992)", "la fórmula del parque y los personajes",
                  "visitantes y clima europeos, normas laborales francesas, accionistas externos", "París perdió dinero en sus primeros años", "blue"),
                 ("4. Diversificación", "Disney Cruise Line (1998)", "los personajes y el estilo de servicio",
                  "barcos, operaciones en el mar y puertos: un sector nuevo con grandes costes fijos", "una gran inversión fuera de lo que Disney sabía hacer", "orange")],
        ar_reused="Reutiliza", ar_new="Nuevo", ar_risk="Riesgo",
        ar_arrow="la parte de capacidades nuevas, y el riesgo, crecen de la celda 1 a la 4",
        ar_desc="Descripción: cuatro columnas, un movimiento de Disney por celda de Ansoff, Genie+, Disney+, Disneyland París y Disney Cruise Line; "
                "en cada una, un recuadro verde con lo que reutilizó y uno naranja con lo nuevo, que crece de izquierda a derecha, y el riesgo que conllevó.",
        gp_t="La brecha de crecimiento de Disney (índice ilustrativo, hoy = 100)",
        gp_rows=["Meta", "Sus propias celdas", "Con Fox (2019)"],
        gp_seg=["hoy 100", "parques", "Disney+", "exterior"], gp_gap="brecha 8", gp_fox="Fox",
        gp_r=[("La brecha", "130 − 122 = **8** que sus celdas no cubren", "red"),
              ("El relleno (real)", "**21st Century Fox**, 2019, unos %s: cine, series, Hulu, Star India", "orange"),
              ("Después, juzgarlo", "por su rentabilidad, no por los ingresos que añade", "blue")],
        gp_desc="Descripción: tres barras sobre un índice ilustrativo: la meta de 130; lo que alcanzan las celdas propias de Disney, 100 hoy más 6 "
                "de los parques, 10 de Disney+ y 6 de los países nuevos, 122, con una brecha de 8; y la misma barra con 21st Century Fox, comprada "
                "en 2019, que cierra la brecha.",
        # ---------------------------------------------------------------- 7.2 integración vertical
        if_t1="A lo largo del sistema de valor", if_chain=["Proveedores", "La empresa", "Distribuidores", "Clientes"],
        if_back="hacia atrás", if_fwd="hacia delante",
        if_ct=("Costes de transacción (Ct): usar el mercado", "búsqueda, negociación, contratos, supervisión, ejecución; las inversiones específicas de un socio invitan al hold-up"),
        if_ca=("Costes de administración (Cadm): hacerlo dentro", "coordinación y estructura, incentivos más débiles sin la presión del mercado, capital inmovilizado"),
        if_drv="Ct sube con la **especificidad de los activos, la incertidumbre y la frecuencia**",
        if_t2="Fabricar o comprar: gana la barra más baja",
        if_A=("A. Insumo estándar", "muchos proveedores"), if_B=("B. Insumo específico", "pocos proveedores"),
        if_buy="Comprar", if_make="Fabricar", if_price="precio\nmercado", if_own="coste\npropio",
        if_vA="Ct < Cadm: comprar", if_vB="Ct > Cadm: fabricar",
        if_desc="Descripción: a la izquierda, proveedores, la empresa, distribuidores y clientes en fila, con la integración hacia atrás hacia los "
                "proveedores y hacia delante hacia los clientes, y lo que incluyen los costes de transacción y de administración; a la derecha, dos "
                "comparaciones de fabricar o comprar: un insumo estándar sale más barato comprado y uno específico, fabricado, una vez sumados sus costes de transacción.",
        hg_t1="50.000 bisagras al año (miles de €)", hg_buy="Comprar", hg_make="Fabricar",
        hg_bsegs=["2,00 € × 50.000 = 100", "búsqueda, control 30", "entregas tardías 20"], hg_btot="150: 3,00 € cada una",
        hg_msegs=["máquinas 60", "material, personal 55", "coordinación 15"], hg_mtot="130: 2,60 € cada una",
        hg_save="Fabricar ahorra 150 − 130 = **20.000 €** (13%)",
        hg_t2="Coste según volumen: dónde se cruzan", hg_q="bisagras al año", hg_lb="Comprar = 50 + 2,00 × q", hg_lm="Fabricar = 75 + 1,10 × q",
        hg_cross="27.800", hg_bc="comprar es más barato", hg_mc="fabricar es más barato", hg_30="Con 30.000: comprar 110, fabricar 108, casi igual",
        hg_desc="Descripción: fabricar o comprar 50.000 bisagras: comprar cuesta 100 más 30 de costes de transacción más 20 de entregas tardías, 150 en "
                "total; fabricar cuesta 60 de máquinas, 55 de materiales y mano de obra y 15 de coordinación, 130. Derecha: las rectas de coste según "
                "el volumen se cruzan en unas 27.800 bisagras.",
        ic_t="El sistema de valor de Disney: qué posee, qué licencia y qué deja al mercado",
        ic_sup_h="Proveedores de contenido", ic_out_h="Caminos hasta el público",
        ic_sup=[("Pixar", "contrato 1991–2006, después comprada"), ("Marvel", "comprada en 2009"), ("Lucasfilm", "comprada en 2012")],
        ic_mid=("Estudios Disney", "películas, series y personajes"),
        ic_out=[("Cines", "cadenas independientes", "dashed"), ("TV: ABC y ESPN", "compradas en 1996", "solid_blue"),
                ("Netflix", "licencia de estrenos, hasta 2019", "purple"), ("Disney+", "servicio propio, 2019", "solid_blue"),
                ("Parques y cruceros", "propios y gestionados por Disney", "solid_blue"), ("Juguetes y productos", "licencias a fabricantes (Hasbro, Mattel)", "purple")],
        ic_back="hacia atrás: compró proveedores", ic_fwd="hacia delante: asumió el camino hasta el espectador",
        ic_leg=["propio", "contrato o licencia", "mercado"],
        ic_desc="Descripción: el sistema de valor de Disney: los proveedores de contenido Pixar, Marvel y Lucasfilm, comprados; los estudios de Disney "
                "en el centro; y los caminos hasta el público: los cines, en manos del mercado; ABC y ESPN, compradas; Netflix, con licencia hasta "
                "2019 y después Disney+; parques y cruceros, propios; juguetes, con licencia a fabricantes.",
        dr_t="Qué eleva los costes de transacción: Pixar frente a los juguetes",
        dr_cols=("Películas de Pixar (proveedor hasta 2006)", "Juguetes (licenciatarios)"),
        dr_rows=[("Especificidad de los activos", ("un equipo y unas películas únicos, que ningún otro estudio podía dar", "alta"),
                  ("muchas fábricas pueden hacer un juguete con licencia", "baja")),
                 ("Incertidumbre", ("cada película, una apuesta; en 2004 fracasó la renovación", "alta"),
                  ("las ventas de cada producto se miden y se cobran con facilidad", "baja")),
                 ("Frecuencia", ("casi una película al año, con un mismo contrato", "alta"), ("colecciones cada temporada, muchos fabricantes pujando", "baja")),
                 ("Coste de administración", ("otra cultura creativa: Disney mantuvo el campus, el nombre y los líderes de Pixar", "media"),
                  ("fábricas, existencias y riesgo comercial que Disney no necesita", "alto"))],
        dr_v=("Ct > Cadm: comprar al proveedor (2006, unos %s en acciones)", "Ct < Cadm: licenciar (la licencia de muñecas pasó de Mattel a Hasbro en 2016)"),
        dr_desc="Descripción: las películas de Pixar y los juguetes comparados en los tres factores que elevan los costes de transacción y en el coste "
                "de administración: Pixar puntúa alto en especificidad, incertidumbre y frecuencia, y Disney la compró en 2006; los juguetes puntúan "
                "bajo en los tres, y Disney los licencia.",
        fw_h=(("Usar el mercado", "licenciar los estrenos a Netflix (hasta 2019)"), ("Hacerlo dentro", "Disney+, su propio servicio (2019)")),
        fw_gain_t="Lo que obtiene Disney",
        fw_gain=("cánones de licencia, sin pagar tecnología ni marketing", "el espectador, los datos y el precio; todas sus marcas en una app"),
        fw_cost_t=("Costes de transacción (Ct)", "Costes de administración (Cadm)"),
        fw_cost=("Netflix se queda con el espectador y los datos; su poder de negociación crece en cada renovación; un rival crece con las películas de Disney",
                 "tecnología comprada (BAMTech, 2016–17), gasto en contenidos y marketing, pérdidas hasta 2024"),
        fw_v="Disney juzgó más altos los costes ocultos del mercado: la relación con el espectador es específica de sus marcas y una fuente de ventaja competitiva.",
        fw_desc="Descripción: dos columnas, licenciar los estrenos a Netflix frente al servicio propio Disney+, cada una con lo que obtiene Disney y lo "
                "que le cuesta: costes de transacción por la vía del mercado, costes de administración por la vía interna.",
        # ---------------------------------------------------------------- 7.3 diversificación
        df_rel_t="Relacionada: vínculos horizontales", df_unrel_t="No relacionada: vínculos verticales",
        df_pool=("Recurso compartido", "una marca, unos personajes, una tecnología, un canal o una competencia"),
        df_biz=["Negocio A", "Negocio B", "Negocio C"],
        df_scope=("Economías de alcance", "un recurso o actividad sirve a varios negocios con un coste total menor"),
        df_power=("Poder de mercado", "negociación conjunta, subvenciones cruzadas, integración vertical"),
        df_office="Oficina corporativa", df_ubiz=["Negocio X", "Negocio Y", "Negocio Z"],
        df_roles=[("Parenting", "funciones centrales y experiencia en gestión"), ("Reestruc-\nturación", "de los activos, el capital y la gestión de lo que compra"),
                  ("Cartera", "lleva caja de las vacas lecheras a estrellas y dilemas")],
        df_test="**La prueba para ambas: 1 + 1 > 2.** ¿Es atractivo el sector (cinco fuerzas)? ¿Cuesta entrar menos que el valor que se crea? "
                "¿Está el negocio mejor dentro del grupo?",
        df_desc="Descripción: a la izquierda, la diversificación relacionada: un recurso compartido unido de lado a tres negocios, que da economías de "
                "alcance y poder de mercado; a la derecha, la no relacionada: una oficina corporativa unida hacia abajo a tres negocios, que aporta "
                "valor con el parenting, la reestructuración y la gestión de la cartera; abajo, la prueba 1 + 1 > 2 y sus tres comprobaciones.",
        fz_t="Una película, seis negocios: el recorrido de Frozen por Disney",
        fz_lanes=["Cine", "Productos de consumo", "Televisión (ABC)", "Parques", "Musicales", "Disney+"],
        fz_ev=[(0, 2013, "Frozen: unos 1.300\u00a0M$ en taquilla"), (0, 2019, "Frozen II"),
               (1, 2014, "las muñecas de Elsa se agotan en las tiendas"), (2, 2014, "Elsa y Anna llegan a Érase una vez"),
               (3, 2016, "abre la atracción Frozen Ever After en Epcot"), (4, 2018, "un musical de Frozen en Broadway"),
               (5, 2020, "Frozen II en Disney+")],
        fz_scope="**Economías de alcance**: la película crea el personaje una vez; los demás negocios lo reutilizan con poco coste extra, "
                 "y cada uno hace publicidad del resto.",
        fz_desc="Descripción: una franja por negocio de Disney, de 2013 a 2020: la película Frozen en 2013, las muñecas de Elsa y una trama en la "
                "serie Érase una vez de ABC en 2014, la atracción Frozen Ever After en Epcot en 2016, un musical en Broadway en 2018, Frozen II en "
                "2019 y en Disney+ en 2020; una línea discontinua sigue al personaje de negocio en negocio.",
        mv_t="Las tres pruebas de Porter aplicadas a Marvel (2009)",
        mv_tests=[("1. Atractivo", "¿Merece la pena estar en el sector? Sagas de cine con personajes famosos y pocos dueños de bibliotecas "
                   "así: la de Marvel tenía más de 5.000.", "superada", "green"),
                  ("2. Coste de entrada", "¿Cuesta entrar menos de lo que crea? Unos 4.000\u00a0M$ en efectivo y acciones, con prima sobre el "
                   "precio de mercado de Marvel.", "vigilar: el precio", "orange"),
                  ("3. Estar mejor", "¿Vale más dentro de Disney? La distribución, los parques, los productos y después Disney+ usan cada "
                   "personaje muchas veces.", "superada", "green")],
        mv_ev="**Pruebas de que está mejor dentro:** Vengadores: Endgame (2019) recaudó unos 2.800\u00a0M$ en taquilla; Avengers Campus abrió en "
              "el parque de Disney en California (2021); series de Marvel en Disney+ desde 2021.",
        mv_n1="Las pruebas 2 y 3 juntas son la regla del valor de las fusiones: la prima debe quedar por debajo de las sinergias.",
        mv_n2="Diversificar porque sobra caja, o por prestigio, no supera la prueba 3.",
        mv_desc="Descripción: las tres pruebas de Porter sobre la compra de Marvel por Disney en 2009: el atractivo se supera, el coste de entrada "
                "es la prueba que vigilar por el precio y la de estar mejor se supera; debajo, las pruebas del cine, los parques y Disney+.",
        pf_x="Cuota de mercado relativa", pf_y="Crecimiento del mercado", pf_hi="alta", pf_lo="baja",
        pf_q=["Estrellas", "Dilemas", "Vacas lecheras", "Perros"],
        pf_c=["Parques", "TV", "Disney+"], pf_cash="caja", pf_aim="meta", pf_note="posiciones leídas del caso, no datos de mercado",
        pf_rt="Las decisiones de caja del centro",
        pf_items=[("Parques, experiencias y productos", "la principal fuente de beneficio, y aún crece: unos 60.000\u00a0M$ de inversión previstos en diez años (2023)", "green"),
                  ("Canales de televisión tradicionales", "el espectador se va al streaming: se gestionan para dar caja; Iger dijo en 2023 que quizá no son centrales", "grey"),
                  ("Disney+ y el streaming", "perdió dinero cada año hasta 2024, financiado por el resto para ganar cuota", "orange"),
                  ("La prueba para el centro", "solo aporta valor si mueve la caja mejor de lo que lo haría el inversor", "blue")],
        pf_desc="Descripción: los negocios de Disney en una matriz BCG: los parques, una vaca lechera; los canales de televisión tradicionales, una "
                "vaca lechera que se desliza hacia los perros; Disney+, un dilema; las flechas muestran la caja que va de los parques y la televisión "
                "al streaming. A la derecha, las decisiones del centro sobre cada uno.",
        # ---------------------------------------------------------------- 7.4 crear, aliarse o comprar
        mf_heads=[("Crear", "desarrollo interno", "blue"), ("Aliarse", "alianzas y empresas mixtas", "purple"), ("Comprar", "fusiones y adquisiciones", "orange")],
        mf_rows=[("Velocidad", [("lenta: años para crear capacidades", "red"), ("media: usa los activos del socio", "orange"), ("rápida: en el negocio desde el primer día", "green")]),
                 ("Control", [("total", "green"), ("compartido: exige confianza", "orange"), ("total por encima del 50% de las acciones", "green")]),
                 ("Coste y capital", [("repartido en el tiempo, sin prima", "green"), ("compartido con el socio", "green"), ("precio más una prima, a menudo > 30%", "red")]),
                 ("Riesgo de integración", [("ninguno: una sola cultura", "green"), ("conflictos con el socio, fuga de know-how", "orange"), ("choque cultural; la mayoría destruye valor", "red")]),
                 ("Reversibilidad", [("baja: inversión hundida", "orange"), ("alta: se deshace el acuerdo", "green"), ("baja: cuesta volver a vender", "red")])],
        mf_leg=["fortaleza", "depende", "debilidad"],
        mf_desc="Descripción: crear, aliarse y comprar comparados en velocidad, control, coste y capital, riesgo de integración y reversibilidad, con "
                "valoraciones en verde, naranja y rojo.",
        pg_t="PagoYa (fintech ficticia) entra en México: M€, descuento al 10%, beneficios perpetuos",
        pg_heads=["Crear", "Empresa mixta 50/50", "Comprar una fintech local"],
        pg_rows=[("Pago hoy", ["25\u00a0M€", "10\u00a0M€", "70\u00a0M€"]),
                 ("Beneficio para PagoYa", ["8\u00a0M€ al año desde el año 4", "la mitad de 12\u00a0M€ = 6\u00a0M€ al año desde el año 2", "10\u00a0M€ al año desde el año 1"]),
                 ("Valor al empezar los beneficios", ["8 / 0,10 = 80 en el año 3", "6 / 0,10 = 60 en el año 1", "10 / 0,10 = 100 hoy"]),
                 ("Descontado a hoy", ["80 / 1,1³ = 60,1", "60 / 1,1 = 54,5", "100"])],
        pg_npv="VAN", pg_res=["60,1 − 25 = **35,1\u00a0M€**", "54,5 − 10 = **44,5\u00a0M€**", "100 − 70 = **30,0\u00a0M€**"],
        pg_v="**Empresa mixta**: el mayor valor, rápida y reversible, y el banco aporta licencias y clientes. Pactar una opción de compra sobre la "
             "mitad del socio para más adelante.",
        pg_desc="Descripción: PagoYa entra en México: crear cuesta 25 por 8 al año desde el año 4, VAN 35,1; una empresa mixta 50/50 cuesta 10 por 6 "
                "al año desde el año 2, VAN 44,5; comprar cuesta 70 por 10 al año desde el año 1, VAN 30,0. Tasa de descuento del 10%.",
        mt_t="Lo que cedió cada elección de Disney y lo que la decidió",
        mt_h=("Lo que cedió", "Lo que la decidió"),
        mt_rows=[(("Crear", "Walt Disney World, Florida (1971)", "blue"), ("Velocidad", "años: terrenos comprados en los sesenta, abrió en 1971"),
                  ("Control", "Disney lo diseña y gestiona todo, hoteles incluidos")),
                 (("Aliarse", "Shanghai Disneyland (2016)", "purple"), ("Control", "compartido: Disney tiene el 43%, su socio el resto"),
                  ("Coste y capital", "un socio estatal puso la mayor parte del capital y le abrió el camino en China")),
                 (("Comprar", "Marvel (2009)", "orange"), ("Coste y capital", "unos 4.000\u00a0M$, prima incluida"),
                  ("Velocidad", "más de 5.000 personajes desde el primer día"))],
        mt_v="Ningún método ganó en todos los criterios: cada elección cedió uno para ganar el que el caso necesitaba.",
        mt_desc="Descripción: tres elecciones de Disney, cada una entre lo que cedió y lo que la decidió: crear Walt Disney World cedió velocidad "
                "a cambio de control; aliarse para Shanghai Disneyland cedió control a cambio del capital y el acceso del socio; comprar Marvel "
                "pagó una prima a cambio de velocidad.",
        pk_events=[("Parques de EE. UU. (1955, 1971)", "construidos por Disney"), ("Tokio 1983", "licencia: una empresa japonesa es la dueña y paga royalties"),
                   ("París 1992", "abrió con accionistas externos"), ("Hong Kong 2005", "empresa mixta con el Gobierno de Hong Kong"),
                   ("Shanghái 2016", "empresa mixta con un grupo estatal de Shanghái"), ("París 2017", "Disney compra al resto: 100% propio")],
        pk_leg=["crear", "aliarse (licencia, empresa mixta)", "comprar", "sociedad cotizada"],
        pk_desc="Descripción: cronología de los parques de Disney y de cómo entró en cada uno: los de EE. UU., construidos por la propia empresa; Tokio "
                "1983 por licencia; París 1992 con accionistas externos, 100% propio desde 2017; Hong Kong 2005 y Shanghái 2016 como empresas mixtas.",
        da_t="Los siete tipos de alianza y el uso que hace Disney de cada uno", da_v="más activos compartidos y más compromiso",
        da_none="sin un ejemplo conocido de Disney",
        da_rows=[("Contrato a largo plazo", "una actividad, durante años", "Pixar hacía las películas y Disney las financiaba y distribuía "
                  "(1991–2006): su producción sin poseerla", "blue"),
                 ("Franquicia", "todo el formato, por un canon", "", "blue"),
                 ("Licencia", "un activo, por un royalty", "Tokyo Disneyland (1983), propiedad de Oriental Land, que lo gestiona; juguetes de "
                  "licenciatarios: royalties sin arriesgar capital", "blue"),
                 ("Subcontratación", "parte del producto, con tu diseño", "cruceros construidos con diseño de Disney en astilleros italianos y "
                  "alemanes: capacidades que no tiene", "blue"),
                 ("Spin-off", "empleados que crean un proveedor", "", "green"),
                 ("Consorcio", "un gran proyecto, entre varios", "", "purple"),
                 ("Empresa mixta / UTE", "una empresa de los socios", "Hong Kong (2005), Shanghái (2016), A+E Networks con Hearst, Hulu con "
                  "estudios rivales: grandes inversiones compartidas", "purple")],
        da_desc="Descripción: los siete tipos de alianza de más laxa a más estrecha, cada uno con una definición breve y el uso que hace Disney: un "
                "contrato a largo plazo con Pixar, licencias para Tokyo Disneyland y los juguetes, cruceros subcontratados y empresas mixtas en Hong "
                "Kong, Shanghái, A+E Networks y Hulu; franquicia, spin-off y consorcio no tienen un ejemplo conocido de Disney.",
        # ---------------------------------------------------------------- 7.5 fusiones y adquisiciones
        maf_t="¿Vale la operación lo que cuesta?",
        maf_labs=["Valor inde-\npendiente", "+ sinergias\nde costes", "+ sinergias\nde ingresos", "−\nintegración", "= valor para\nel comprador", "precio\npagado"],
        maf_prem="prima", maf_gap="valor\ndestruido",
        maf_boxes=[("Sinergias netas", "VA(costes) + VA(ingresos) − costes de integración", "blue"), ("La regla", "solo se crea valor si prima < sinergias netas", "green"),
                   ("Prima máxima", "sinergias netas ÷ valor independiente", "orange"), ("Calendario", "la prima se paga hoy; las sinergias, tarde e inciertas", "red")],
        maf_ctl="Control según participación", maf_segs=["minoritario", "mayoritario", "absoluto"],
        maf_desc="Descripción: el puente de sinergias sin cifras: el valor independiente de la empresa objetivo más las sinergias de costes y de "
                 "ingresos menos los costes de integración da su valor para el comprador, frente a un precio igual al valor independiente más una "
                 "prima; a la derecha, las reglas que se derivan; abajo, el control según la participación: minoritario por debajo del 50%, "
                 "mayoritario del 50 al 80%, absoluto por encima del 80%.",
        px_t="Pixar: el precio, el primer día; las sinergias, durante años",
        px_paid=("Pagado el primer día (2006)", "unos %s en acciones de Disney"),
        px_integ=("Integración ligera", "Pixar mantuvo su campus, su nombre y sus líderes"),
        px_ev=[(2006, "2006: talento", "Catmull y Lasseter dirigen también Disney Animation", "blue", "up"),
               (2013, "2013: el talento rinde", "Frozen, de la Disney Animation renovada: unos 1.300\u00a0M$", "blue", "up"),
               (2012, "2012: parques", "abre Cars Land en el parque de Disney en California", "green", "down"),
               (2018, "2018: parques", "abre Toy Story Land en Florida", "green", "down")],
        px_v="**Veredicto**: las sinergias siguieron llegando mucho después de pagar las acciones; la operación se cita como una compra que valió más que su precio.",
        px_desc="Descripción: una cronología de 2006 a 2018: Disney pagó unos 7.400 millones de dólares en acciones por Pixar en 2006 y mantuvo "
                "una integración ligera; Catmull y Lasseter dirigieron también Disney Animation desde 2006, que hizo Frozen en 2013; Cars Land "
                "abrió en California en 2012 y Toy Story Land en Florida en 2018.",
        fx_t="La puja por 21st Century Fox (M$)",
        fx_bids=[("Disney\ndic. 2017", 52.4, "acciones"), ("Comcast\njun. 2018", 65.0, "efectivo"), ("Disney\njun. 2018", 71.3, "efectivo y acciones")],
        fx_note="Comcast se retiró en julio de 2018",
        fx_r=[("La guerra de pujas", "71.300 − 52.400 = **+18.900\u00a0M$** (+36%)"), ("Sinergias de costes anunciadas", "unos **2.000\u00a0M$ al año** hasta 2021"),
              ("Su valor, a un 10% ilustrativo", "2.000 / 0,10 = **unos 20.000\u00a0M$**"), ("Por tanto", "el sobreprecio ≈ **todas ellas**"),
              ("Antes del cierre", "se segregó Fox Corporation (2019)")],
        fx_desc="Descripción: las ofertas por 21st Century Fox: Disney, 52.400 millones de dólares en acciones en diciembre de 2017; Comcast, 65.000 "
                "millones en efectivo en junio de 2018; Disney, 71.300 millones en efectivo y acciones; los 18.900 millones de más frente a unos "
                "2.000 millones al año de sinergias de costes.",
        fr_syn_h="Sinergias que esperaba Disney (+)", fr_risk_h="Riesgos que señala la lista (−)",
        fr_syn=[("Costes", "unos 2.000\u00a0M$ al año al unir dos estudios, sus estructuras y su distribución"),
                ("Crecimiento", "películas y series de Fox para Disney+, la mayoría de Hulu, Star India y su servicio Hotstar"),
                ("Otras", "X-Men, Avatar y Los Simpson bajo el mismo techo que las marcas de Disney")],
        fr_risks=[("Financieros", "precio un 36% más alto por la puja; deuda para pagar la parte en efectivo"),
                  ("Legales", "competencia en EE. UU.: vender las 22 cadenas deportivas regionales de Fox (a Sinclair, unos %s)"),
                  ("Competidores", "la oferta rival de Comcast fijó el precio que Disney tuvo que pagar"),
                  ("Operativos", "unir los planes de estreno, las plantillas y los sistemas de dos estudios"),
                  ("Cultura", "despidos; dos equipos directivos que unir"),
                  ("Tecnológicos", "llevar las plataformas de Hulu y Hotstar junto a Disney+")],
        fr_base="**Primero, el valor independiente**: lo que valían por sí solos el estudio de cine de Fox, sus canales, su parte de Hulu y Star "
                "India; las sinergias se suman encima y los riesgos se restan.",
        fr_desc="Descripción: la lista de comprobación aplicada a la compra de Fox: sinergias de costes, de crecimiento y otras a la izquierda; "
                "riesgos financieros, legales, de competidores, operativos, culturales y tecnológicos a la derecha; el valor independiente debajo.",
        hu_t="La participación de Disney en Hulu (%)", hu_bands=["minoritario", "mayoritario", "absoluto"],
        hu_ev=[("2009", "en torno al 30%: un dueño más, junto a estudios rivales"),
               ("2019", "60% con la parte de Fox, 67% tras la salida de AT&T; Comcast le cede el control"),
               ("2023", "100%: Disney compra el tercio de Comcast, unos %s")],
        hu_note="Cada umbral cambia lo que Disney decide sola: por encima del 50% gestiona Hulu y lo consolida; con el 100% ya no necesita socio.",
        hu_desc="Descripción: un gráfico escalonado de la participación de Disney en Hulu de 2009 a 2023 frente a las franjas de control "
                "minoritario, mayoritario y absoluto: en torno al 30% desde 2009, 60% y después 67% en 2019, 100% en 2023, tras comprar el tercio de Comcast.",
        # ---------------------------------------------------------------- 7.6 reestructuración
        rf_h=["1. Diagnosticar", "2. Arreglarlo por dentro", "3. O salir por el mayor valor"],
        rf_trig=("Detonantes", "pérdidas, o ninguna sinergia con el resto del grupo"),
        rf_fix=("Suelen arreglarse dentro", "dirección poco eficiente, exceso de crecimiento, estrategia competitiva inadecuada, altos costes"),
        rf_struct=("Suelen ser estructurales", "nuevos competidores con la ventaja; una caída duradera de la demanda"),
        rf_fixes=[("Activos", "vender los improductivos, recortar la base de costes"), ("Capital", "cambiar el mix de deuda y fondos propios"),
                  ("Gestión", "nuevo equipo, estructura y líneas de reporte")],
        rf_ifnot="si no",
        rf_exits=[("Venta", "la mejor oferta: OPV, venta o MBO", 1.0, "green"), ("Cosecha", "VA de la caja mientras la unidad encoge", 0.82, "orange"),
                  ("Liquidación", "los activos, vendidos uno a uno", 0.62, "grey")],
        rf_rule="Comparar los tres valores y quedarse con el mayor; salir pronto, antes de que el comprador vea el declive.",
        rf_check="Antes de salir, comprueba qué aporta la unidad al resto del grupo: los clientes, la capacidad o la marca compartidos se van con ella.",
        rf_desc="Descripción: a la izquierda, los detonantes y las causas, las que suelen arreglarse dentro y las que suelen ser estructurales; en el "
                "centro, los tres arreglos internos: activos, capital y gestión; a la derecha, las tres salidas, venta, cosecha y liquidación, comparadas por su valor.",
        hv_t1="Cosecha: caja por año y su valor actual (M€)", hv_yr=["Año 1", "Año 2", "Año 3"], hv_assets="activos 2",
        hv_pv=["7,27", "4,96", "4,51"], hv_f=["÷ 1,1", "÷ 1,1²", "÷ 1,1³"], hv_sum="VA = 7,27 + 4,96 + 4,51 = **16,7\u00a0M€**",
        hv_def="cosecha = no invertir, precios agresivos, sacar la caja, cerrar",
        hv_t2="Comparar las opciones (M€)", hv_bars=["Venta a un rival", "Cosecha", "Liquidación"],
        hv_sell="**Vender**: 18 > 16,7 > 12, pero solo 1,3\u00a0M€ por encima de la cosecha: un pequeño error en las estimaciones cambia la respuesta.",
        hv_keep="Mantenerla no es una opción: necesita **5\u00a0M€ al año** de inversión y no da beneficio operativo.",
        hv_n=["Antes, revisar la causa: si es mala gestión, arreglarla", "por dentro puede valer más que cualquier salida."],
        hv_desc="Descripción: una división sin beneficio: cosecharla da 8, 6 y 4 más 2 de los activos en tres años, un valor actual de 16,7 al 10%; "
                "un rival ofrece 18; liquidar hoy da 12. Vender.",
        dg_h=("Causa (nombre del curso) y el caso", "Remedio que eligió Disney"),
        dg_rows=[("Exceso de crecimiento", "el gasto en streaming iba por delante de los ingresos: pérdidas cada año desde 2019",
                  "Activos y costes: menos gasto en contenidos, precios más altos; primer beneficio en streaming en 2024", "blue"),
                 ("Dirección poco eficiente", "la estructura de 2020 quitó presupuesto y responsabilidad a los líderes creativos",
                  "Gestión: tres segmentos (2023); los líderes creativos vuelven a controlar su presupuesto", "blue"),
                 ("Altos costes", "una estructura pensada para un grupo mayor y que crecía más deprisa",
                  "Activos: unos 7.000 despidos y un objetivo de ahorro de %s (2023)", "blue"),
                 ("Caída estructural de la demanda", "menos hogares pagan por canales de televisión",
                  "Cosecha: gestionar los canales para dar caja; en 2023 Iger dijo que quizá no son centrales", "red"),
                 ("Nuevos competidores", "Star India perdió los derechos de streaming de la IPL frente a un rival respaldado por Reliance (2022)",
                  "Salida parcial: fusión en una empresa mixta liderada por Reliance (2024); Disney conserva un 37%", "red")],
        dg_fix="Arreglar\ndentro", dg_exit="Salir",
        dg_desc="Descripción: cinco problemas de Disney después de 2020, cada uno con la causa del curso, exceso de crecimiento, dirección poco "
                "eficiente, altos costes, caída estructural de la demanda y nuevos competidores, y el remedio que eligió Disney: los tres primeros "
                "se arreglaron dentro y los dos últimos con cosecha o salida.",
        mg_bt="2020: contenido y distribución separados", mg_at="2023: tres segmentos", mg_ceo="Consejero delegado",
        mg_bc=["Estudios", "Entreteni-\nmiento general", "Deportes"],
        mg_dist=("DMED: distribución", "decide adónde va el contenido, su presupuesto y su precio"),
        mg_parks="Parques, experiencias y productos",
        mg_seg=[("Disney Entertainment", "cine, TV y Disney+: crea y distribuye"), ("ESPN", "deporte en TV y ESPN+"),
                ("Parques, experiencias y productos", "sin cambios")],
        mg_r=[("Equipo", "Iger vuelve como consejero delegado (noviembre de 2022)"), ("Estructura", "los líderes creativos vuelven a controlar presupuesto y distribución"),
              ("Coste", "unos 7.000 despidos; objetivo de ahorro de %s")],
        mg_desc="Descripción: la estructura de Disney en 2020, tres grupos de contenido que alimentaban una unidad de distribución, DMED, que controlaba "
                "los presupuestos, junto a los parques; y en 2023, tres segmentos, Disney Entertainment, ESPN y Parques, experiencias y productos, cada "
                "uno creando y distribuyendo su contenido; debajo, los cambios de equipo, estructura y coste.",
        ex_t="Las salidas de Disney, por tipo",
        ex_cols=[("Venta", "alguien valora la unidad más que Disney", "green",
                  [("Miramax", "vendida en 2010, unos {660}"), ("Cadenas deportivas de Fox", "vendidas a Sinclair en 2019, unos {10.6}: lo exigieron los reguladores"),
                   ("Star India", "fusionada en una empresa mixta liderada por Reliance (2024): una venta parcial")]),
                 ("Cosecha", "queda caja, pero no hay comprador a buen precio", "orange",
                  [("Canales de televisión tradicionales", "menos inversión nueva; se saca la caja mientras el espectador se va al streaming")]),
                 ("Liquidación o cierre", "ni comprador ni caja que cosechar", "grey",
                  [("Blue Sky Studios", "el estudio de animación que llegó con Fox (Ice Age), cerrado en 2021")])],
        ex_rule="Elige la salida que más vale: vender si alguien valora más la unidad, cosechar mientras aún dé caja, cerrar si no da ninguna de las dos.",
        ex_desc="Descripción: las salidas de Disney por tipo: las ventas de Miramax en 2010 y de las cadenas deportivas regionales de Fox en 2019, y "
                "Star India fusionada en una empresa mixta en 2024; los canales de televisión tradicionales, en cosecha; Blue Sky Studios, cerrado en 2021.",
    ),
}


def _usd_fill(L, s):
    """Replace {660} / {10.6} style placeholders (billions if < 100, millions otherwise) with formatted dollars."""
    import re
    def rep(m):
        v = float(m.group(1))
        return usd(L, v / 1000 if v >= 100 else v)
    return re.sub(r"\{([0-9.]+)\}", rep, s)


# ====================================================================== 7.1 Ansoff
def fig_ansoff_frame(L):
    """The framework alone: Ansoff's matrix and the growth gap, schematic."""
    w = W[L]
    s = Svg(640, 300, w["af_desc"])
    s.text(235, 18, w["af_t"], size=11.5, bold=True)
    # new markets on top, new products on the right: both grow away from the corner, so diversification is top right
    s.matrix(110, 32, 250, 200, 2, 2, w["af_cells"][::-1], titles=w["af_titles"][::-1], tones=[["blue", "orange"], ["green", "blue"]],
             size=10, xticks=w["af_x"], yticks=w["af_y"][::-1])
    s.arrow(112, 266, 358, 266, color="orange", sw=1.3)
    s.text(235, 284, w["af_risk"], size=10, color="orange", italic=True)
    s.text(515, 18, w["gg_t"], size=11.5, bold=True)
    s.text(515, 33, w["gg_s"], size=9.5, color="muted")
    base, k = 232, 1.0
    data = [(0, 100, "line"), (100, 14, "green"), (114, 11, "blue"), (125, 12, "blue"), (137, 13, "red"), (0, 150, "fg")]
    for i, (start, v, tone) in enumerate(data):
        bx = 402 + i * 37
        top = base - (start + v) * k
        s.rect(bx, top, 27, v * k, fill=C[tone], stroke=C[tone], rx=2, opacity=0.5 if tone == "red" else 0.85, dash="3 2" if tone == "red" else False)
        s.text(bx + 13.5, base + 14, w["gg_labs"][i], size=10, bold=tone == "red", color="red" if tone == "red" else ("fg" if i in (0, 5) else tone))
        if i < len(data) - 1:
            s.line(bx + 27, top, bx + 37, top, color="muted", dash="2 2")
    s.line(396, base, 630, base, color="muted")
    s.text(515, 266, w["gg_f"], size=10, color="fg")
    s.text(515, 284, w["gg_r"], size=10, color="red", bold=True)
    return s.render()


def ex_ansoff_timeline(L):
    """Case: Disney's moves on a timeline, one lane per Ansoff cell (not the matrix again)."""
    w = W[L]
    s = Svg(640, 290, w["at_desc"])
    s.text(320, 16, w["at_t"], size=11.5, bold=True)
    top, lh, x0, x1 = 28, 58, 164, 632

    def px(yr):
        return 176 + (yr - 1965) * 7.3
    for i, (t, d, tone) in enumerate(w["at_lanes"]):
        y = top + i * lh
        s.rect(x0, y + 3, x1 - x0, lh - 6, fill=C[tone + "_s"], stroke=C[tone + "_s"], rx=5)
        s.box(8, y + 3, 150, lh - 6, d, title=t, tone=tone, size=9, title_size=10, pad=5)
    for yr in range(1970, 2030, 10):
        s.line(px(yr), top, px(yr), top + 4 * lh, color="line", sw=0.8, dash="2 3")
        s.text(px(yr), top + 4 * lh + 14, str(yr), size=9.5, color="muted")
    for lane, yr, name, a in w["at_ev"]:
        tone = w["at_lanes"][lane][2]
        x, y = px(yr), top + lane * lh
        anchor, tx = {"c": ("middle", x), "l": ("end", x + 5), "r": ("start", x - 5)}[a]
        s.text(tx, y + 16, str(yr), size=10, bold=True, color=tone, anchor=anchor)
        s.circle(x, y + 24, 4.5, tone="solid_" + tone)
        s.text(tx, y + 39, name, size=9, color="fg", anchor=anchor, lh=1.2)
    return s.render()


def ex_ansoff_risk(L):
    """Case: one Disney move per cell; what it reused against what it had to learn."""
    w = W[L]
    s = Svg(640, 334, w["ar_desc"])
    s.text(320, 18, w["ar_t"], size=11.5, bold=True)
    news = [42, 66, 90, 112]
    for i, (h, move, reused, new, risk, tone) in enumerate(w["ar_cols"]):
        x = 20 + i * 152
        s.box(x, 28, 144, 48, move, title=h, tone="solid_" + tone, size=9.5, title_size=10.5)
        nh = news[i]
        rh = 160 - 6 - nh
        s.box(x, 84, 144, rh, reused, title=w["ar_reused"], tone="green", size=9.5, title_size=10)
        s.box(x, 84 + rh + 6, 144, nh, new, title=w["ar_new"], tone="orange", size=9.5, title_size=10)
        s.box(x, 252, 144, 54, risk, title=w["ar_risk"], tone="red", size=9.5, title_size=10)
    s.text(320, 320, w["ar_arrow"], size=10, color="orange", italic=True)
    s.arrow(20, 326, 620, 326, color="orange", sw=1.3)
    return s.render()


def ex_ansoff_gap(L):
    """Case: Disney's growth gap (illustrative index) as three bars against the target, and the deal that closed it."""
    w = W[L]
    s = Svg(640, 290, w["gp_desc"])
    s.text(320, 16, w["gp_t"], size=11.5, bold=True)
    X0, v0, k = 140, 90, 10.4          # the axis starts at 90 (broken): small steps stay readable

    def px(v):
        return X0 + (v - v0) * k
    for v in (100, 122, 130):
        s.line(px(v), 28, px(v), 186, color="line", sw=0.8, dash="3 3")
        s.text(px(v), 198, str(v), size=9.5, color="muted", bold=v == 130)
    ys, hh = (32, 84, 146), (26, 30, 30)
    for y, h, t in zip(ys, hh, w["gp_rows"]):
        s.text(X0 - 10, y + h / 2 + 4, t, size=10.5, bold=True, anchor="end")
    s.rect(X0, ys[0], px(130) - X0, hh[0], fill=C["fg"], stroke=C["fg"], rx=3)
    s.text(px(130) + 8, ys[0] + 17, "130", size=11, bold=True, anchor="start")
    segs = [(90, 100, "line", ""), (100, 106, "green", "+6"), (106, 116, "blue", "+10"), (116, 122, "blue", "+6")]
    for row, y in ((1, ys[1]), (2, ys[2])):
        for (a, b, tone, num), lab in zip(segs, w["gp_seg"]):
            colr = C[tone]
            s.rect(px(a), y, px(b) - px(a), 30, fill=colr, stroke="#ffffff", rx=2, sw=1.5, opacity=0.9 if row == 1 else 0.35)
            if row == 1:
                if num:
                    s.text((px(a) + px(b)) / 2, y + 19, num, size=10.5, bold=True, color="#ffffff")
                    s.text((px(a) + px(b)) / 2, y + 44, lab, size=9.5, color="muted")
                else:
                    s.text((px(a) + px(b)) / 2, y + 19, lab, size=10, bold=True)
        s.line(X0 + 6, y - 3, X0 + 2, y + 33, color="#ffffff", sw=3)
    s.rect(px(122), ys[1], px(130) - px(122), 30, fill=C["red_s"], stroke=C["red"], rx=2, dash="4 3")
    s.text((px(122) + px(130)) / 2, ys[1] + 19, w["gp_gap"], size=10, bold=True, color="red")
    s.rect(px(122), ys[2], px(130) - px(122), 30, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.95)
    s.text((px(122) + px(130)) / 2, ys[2] + 19, w["gp_fox"], size=10.5, bold=True, color="#ffffff")
    s.line(X0 + 6, ys[0] - 3, X0 + 2, ys[0] + 29, color="#ffffff", sw=3)
    for i, (t, d, tone) in enumerate(w["gp_r"]):
        s.box(14 + i * 206, 214, 200, 68, d % usd(L, 71) if "%s" in d else d, title=t, tone=tone, size=9.5, title_size=10.5, pad=8)
    return s.render()


# ====================================================================== 7.2 vertical integration
def fig_integ_frame(L):
    """The framework alone: the firm's boundary along the value system, and Ct against Cadm."""
    w = W[L]
    s = Svg(640, 312, w["if_desc"])
    s.text(193, 16, w["if_t1"], size=11.5, bold=True)
    xs = [20, 116, 212, 308]
    for i, (x, t) in enumerate(zip(xs, w["if_chain"])):
        s.box(x, 30, 74, 30, t, tone="solid_blue" if i == 1 else "grey", size=10, bold=i == 1, pad=3)
        if i:
            s.arrow(x - 20, 45, x - 2, 45, color="muted", sw=1.2)
    s.arrow(146, 62, 64, 62, color="orange", sw=1.5, curve=-16)
    s.text(105, 92, w["if_back"], size=10, bold=True, color="orange")
    s.arrow(160, 62, 338, 62, color="green", sw=1.5, curve=22)
    s.text(249, 98, w["if_fwd"], size=10, bold=True, color="green")
    s.box(20, 110, 346, 68, w["if_ct"][1], title=w["if_ct"][0], tone="orange", size=10, title_size=10.5)
    s.box(20, 186, 346, 62, w["if_ca"][1], title=w["if_ca"][0], tone="purple", size=10, title_size=10.5)
    s.box(20, 256, 346, 40, w["if_drv"], tone="grey", size=10)
    s.text(511, 16, w["if_t2"], size=11.5, bold=True)
    base, k = 236, 1.0
    for x0, (t1, t2), ct, verdict in [(400, w["if_A"], 14, w["if_vA"]), (518, w["if_B"], 52, w["if_vB"])]:
        s.text(x0 + 47, 38, t1, size=10, bold=True)
        s.text(x0 + 47, 52, t2, size=9.5, color="muted")
        s.rect(x0, base - 120 * k, 44, 120 * k, fill="light", stroke="line", rx=2)
        s.text(x0 + 22, base - 60 * k, w["if_price"], size=9, color="muted", valign="middle")
        s.rect(x0, base - (120 + ct) * k, 44, ct * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
        s.text(x0 + 22, base - (120 + ct / 2) * k, "Ct", size=9.5, color="white", bold=True, valign="middle")
        mx = x0 + 50
        s.rect(mx, base - 126 * k, 44, 126 * k, fill="grey", stroke="line", rx=2)
        s.text(mx + 22, base - 63 * k, w["if_own"], size=9, color="muted", valign="middle")
        s.rect(mx, base - 148 * k, 44, 22 * k, fill=C["purple"], stroke=C["purple"], rx=2, opacity=0.9)
        s.text(mx + 22, base - 137 * k, "Cadm", size=9.5, color="white", bold=True, valign="middle")
        s.text(x0 + 22, base + 14, w["if_buy"], size=10, bold=True)
        s.text(mx + 22, base + 14, w["if_make"], size=10, bold=True)
        s.box(x0 - 6, 262, 112, 26, verdict, tone="green", size=9.5, bold=True, pad=4)
    s.line(394, base, 630, base, color="muted")
    return s.render()


def calc_hinges(L):
    """Worked example 1 (fictional furniture maker): make or buy 50,000 hinges, and the break-even volume."""
    w = W[L]
    s = Svg(640, 322, w["hg_desc"])
    s.text(160, 18, w["hg_t1"], size=11.5, bold=True)
    base, k = 262, 1.2
    stacks = [(30, w["hg_buy"], list(zip(w["hg_bsegs"], [100, 30, 20], [C["line"], C["orange"], C["orange"]], ["fg", "#ffffff", "#ffffff"])), w["hg_btot"]),
              (170, w["hg_make"], list(zip(w["hg_msegs"], [60, 55, 15], [C["light"], C["line"], C["purple"]], ["fg", "fg", "#ffffff"])), w["hg_mtot"])]
    for x, lab, segs, tot in stacks:
        y = base
        for t, v, c, tc in segs:
            s.rect(x, y - v * k, 118, v * k, fill=c, stroke="#ffffff", rx=2, sw=1.5, opacity=0.9 if tc == "#ffffff" else None)
            s.text(x + 59, y - v * k / 2 + 3.5, t, size=9.5, color=tc, bold=tc == "#ffffff")
            y -= v * k
        s.text(x + 59, y - 6, tot, size=10.5, bold=True)
        s.text(x + 59, base + 15, lab, size=11, bold=True)
    s.line(24, base, 294, base, color="muted")
    s.box(30, 286, 264, 28, w["hg_save"], tone="green", size=10.5)
    X0, X1, Y0 = 356, 608, 262
    s.text(482, 18, w["hg_t2"], size=11.5, bold=True)

    def px(q):
        return X0 + (X1 - X0) * q / 60

    def py(v):
        return Y0 - v * 1.1
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y0, X0, py(180), color="muted")
    for q in (0, 20, 40, 60):
        s.text(px(q), Y0 + 14, th(L, q * 1000) if L == "es" else "%dk" % q, size=9.5, color="muted")
    for v in (50, 100, 150):
        s.text(X0 - 5, py(v) + 3, str(v), size=9.5, color="muted", anchor="end")
        s.line(X0, py(v), X1, py(v), color="light", sw=0.8)
    s.text(482, Y0 + 30, w["hg_q"], size=10, color="muted")
    s.line(px(0), py(50), px(60), py(170), color="orange", sw=2)
    s.line(px(0), py(75), px(60), py(141), color="purple", sw=2)
    s.text(px(60) - 4, py(170) - 8, w["hg_lb"], size=10, color="orange", bold=True, anchor="end")
    s.text(px(60) - 4, 158, w["hg_lm"], size=10, color="purple", bold=True, anchor="end")
    qx = 25 / 0.9
    s.line(px(qx), py(50 + 2 * qx), px(qx), Y0, color="muted", dash="3 2")
    s.circle(px(qx), py(50 + 2 * qx), 4, tone="solid_dark")
    s.text(px(qx) - 8, py(50 + 2 * qx) - 10, w["hg_cross"], size=10, bold=True, anchor="end")
    s.text(px(13), Y0 - 10, w["hg_bc"], size=9.5, color="orange", italic=True)
    s.text(px(46), Y0 - 10, w["hg_mc"], size=9.5, color="purple", italic=True)
    s.circle(px(50), py(150), 3.5, tone="solid_orange")
    s.circle(px(50), py(130), 3.5, tone="purple", fill=C["purple"])
    s.text(482, 306, w["hg_30"], size=10, color="fg")
    return s.render()


def ex_integ_chain(L):
    """Case: Disney's value system, what is owned, licensed or left to the market."""
    w = W[L]
    s = Svg(640, 308, w["ic_desc"])
    s.text(320, 18, w["ic_t"], size=11.5, bold=True)
    s.text(95, 42, w["ic_sup_h"], size=10, bold=True, color="muted")
    for i, (t, d) in enumerate(w["ic_sup"]):
        y = 52 + i * 56
        s.box(20, y, 150, 46, d, title=t, tone="solid_blue", size=9.5, title_size=10.5)
        s.arrow(171, y + 23, 211, 128, color="orange", sw=1.3)
    s.box(212, 98, 118, 60, w["ic_mid"][1], title=w["ic_mid"][0], tone="solid_dark", size=9.5, title_size=11)
    s.text(14, 236, w["ic_back"], size=10, bold=True, color="orange", anchor="start")
    s.text(499, 42, w["ic_out_h"], size=10, bold=True, color="muted")
    ys = [52, 94, 136, 186, 228]
    hs = [36, 36, 44, 36, 36]
    out = w["ic_out"]
    for j, y in enumerate(ys):
        if j == 2:
            for (t, d, tone), x, bw in zip(out[2:4], (372, 510), (118, 116)):
                s.box(x, y, bw, 44, d, title=t, tone=tone, size=9.5, title_size=10.5, pad=5)
            s.arrow(492, y + 22, 508, y + 22, color="muted", sw=1.2)
            s.arrow(331, 128, 371, y + 22, color="green", sw=1.2)
            continue
        t, d, tone = out[j if j < 2 else j + 1]
        s.box(372, y, 254, hs[j], d, title=t, tone=tone, size=9.5, title_size=10.5, pad=5)
        s.arrow(331, 128, 371, y + hs[j] / 2, color="green" if tone != "dashed" else "muted", sw=1.2)
    s.text(499, 280, w["ic_fwd"], size=10, bold=True, color="green")
    s.legend(20, 300, [("solid_blue", w["ic_leg"][0]), ("purple", w["ic_leg"][1]), ("dashed", w["ic_leg"][2])], size=10)
    return s.render()


def ex_integ_drivers(L):
    """Case: Pixar's films and toy making on the three drivers of transaction costs."""
    w = W[L]
    s = Svg(640, 330, w["dr_desc"])
    s.text(320, 18, w["dr_t"], size=11.5, bold=True)
    cols = [146, 390]
    for x, t, tone in zip(cols, w["dr_cols"], ("solid_blue", "purple")):
        s.box(x, 28, 236, 30, t, tone=tone, size=10.5, bold=True)
    for i, (lab, a, b) in enumerate(w["dr_rows"]):
        y = 66 + i * 54
        s.box(20, y, 118, 48, lab, tone="grey", size=10, bold=True, pad=5)
        for x, (t, lvl), j in zip(cols, (a, b), (0, 1)):
            bad = (i < 3 and j == 0) or (i == 3 and j == 1)
            s.rect(x, y, 236, 48, fill="white", stroke="line", rx=7)
            s.box(x, y, 168, 48, t, tone="none", size=9.5, align="start", pad=8)
            s.pill(x + 230, y + 15, lvl, tone="red" if bad else "green", size=9.5, anchor="end", h=18, pad=7)
    for x, t in zip(cols, w["dr_v"]):
        s.box(x, 284, 236, 40, t % usd(L, 7.4) if "%s" in t else t, tone="green", size=9.5, bold=True, pad=6)
    return s.render()


def ex_integ_forward(L):
    """Case: forward integration, licensing new films to Netflix against Disney+."""
    w = W[L]
    s = Svg(640, 292, w["fw_desc"])
    for k, (x, (t, d), tone, ctone) in enumerate([(20, w["fw_h"][0], "purple", "orange"), (328, w["fw_h"][1], "solid_blue", "purple")]):
        s.box(x, 8, 292, 44, d, title=t, tone=tone, size=10, title_size=11.5)
        s.box(x, 60, 292, 58, w["fw_gain"][k], title=w["fw_gain_t"], tone="green", size=10, title_size=10.5)
        s.box(x, 126, 292, 84, w["fw_cost"][k], title=w["fw_cost_t"][k], tone=ctone, size=10, title_size=10.5)
    s.box(20, 222, 600, 58, w["fw_v"], tone="grey", size=10.5, bold=False)
    return s.render()


# ====================================================================== 7.3 diversification
def fig_div_frame(L):
    """The framework alone: related (horizontal links) against unrelated (vertical links), and the test."""
    w = W[L]
    s = Svg(640, 332, w["df_desc"])
    s.text(165, 16, w["df_rel_t"], size=11.5, bold=True, color="blue")
    s.box(14, 30, 120, 132, w["df_pool"][1], title=w["df_pool"][0], tone="solid_blue", size=10, title_size=11)
    for i, t in enumerate(w["df_biz"]):
        y = 36 + i * 44
        s.box(186, y, 130, 32, t, tone="blue", size=10.5)
        s.arrow(135, y + 16, 185, y + 16, color="blue", sw=1.2, head="both")
    s.box(14, 176, 148, 88, w["df_scope"][1], title=w["df_scope"][0], tone="green", size=10, title_size=10.5)
    s.box(168, 176, 148, 88, w["df_power"][1], title=w["df_power"][0], tone="green", size=10, title_size=10.5)
    s.text(483, 16, w["df_unrel_t"], size=11.5, bold=True, color="purple")
    s.box(420, 28, 126, 32, w["df_office"], tone="solid_dark", size=10.5, bold=True)
    for i, t in enumerate(w["df_ubiz"]):
        x = 340 + i * 97
        s.box(x, 96, 89, 32, t, tone="grey", size=10)
        s.arrow(445 + i * 38, 61, x + 44.5, 95, color="purple", sw=1.2)
    for i, (t, d) in enumerate(w["df_roles"]):
        s.box(340 + i * 97, 140, 89, 124, d, title=t, tone="purple", size=9.5, title_size=10.5, pad=6)
    s.box(14, 276, 612, 46, w["df_test"], tone="grey", size=10.5)
    return s.render()


def ex_div_related(L):
    """Case: one film, Frozen, travelling through six Disney businesses year by year (economies of scope)."""
    w = W[L]
    s = Svg(640, 300, w["fz_desc"])
    s.text(320, 16, w["fz_t"], size=11.5, bold=True)
    top, lh = 42, 34

    def px(yr):
        return 160 + (yr - 2013) * 50

    def mid(i):
        return top + i * lh + lh / 2
    for i, t in enumerate(w["fz_lanes"]):
        if i % 2 == 0:
            s.rect(8, top + i * lh, 624, lh, fill="grey", stroke="grey", rx=4)
        s.text(16, mid(i) + 4, t, size=10, bold=True, anchor="start")
    for yr in range(2013, 2021):
        s.line(px(yr), top, px(yr), top + 6 * lh, color="light", sw=0.8, dash="2 3")
        s.text(px(yr), 35, str(yr), size=9.5, color="muted", bold=yr == 2013)
    path = [(0, 2013), (1, 2014), (2, 2014), (3, 2016), (4, 2018), (5, 2020)]
    d = "M%.1f,%.1f" % (px(2013), mid(0))
    for lane, yr in path[1:]:
        d += " V%.1f H%.1f" % (mid(lane), px(yr))
    s.path(d, color="blue", sw=1.4, dash="4 3")
    for lane, yr, t in w["fz_ev"]:
        x = px(yr)
        first = (lane, yr) == (0, 2013)
        s.circle(x, mid(lane), 6.5 if first else 5, tone="solid_blue")
        s.text(x + 10, mid(lane) + 3.5, t, size=10, anchor="start", bold=first)
    s.box(8, 254, 624, 40, w["fz_scope"], tone="green", size=10, pad=14)
    return s.render()


def ex_div_tests(L):
    """Case: Porter's three tests on the Marvel acquisition."""
    w = W[L]
    s = Svg(640, 290, w["mv_desc"])
    s.text(320, 18, w["mv_t"], size=11.5, bold=True)
    for i, (t, d, verdict, tone) in enumerate(w["mv_tests"]):
        x = 20 + i * 206
        s.box(x, 30, 188, 134, d, title=t, tone="blue", size=10, title_size=11, align="start", valign="top")
        s.pill(x + 94, 138, verdict, tone=tone, size=10, anchor="middle")
        s.arrow(x + 94, 165, x + 94, 181, color="muted", sw=1.3)
    s.box(20, 182, 600, 56, w["mv_ev"], tone="green", size=10.5)
    s.text(20, 260, w["mv_n1"], size=10, color="muted", anchor="start")
    s.text(20, 278, w["mv_n2"], size=10, color="muted", anchor="start")
    return s.render()


def ex_div_portfolio(L):
    """Case: Disney's businesses on a BCG matrix and the cash the centre moves."""
    w = W[L]
    s = Svg(640, 300, w["pf_desc"])
    X0, Y0, Wd, H = 78, 26, 296, 218
    mx, my = X0 + Wd / 2, Y0 + H / 2
    for a, b, c, d in [(X0, Y0, X0 + Wd, Y0), (X0, Y0 + H, X0 + Wd, Y0 + H), (X0, Y0, X0, Y0 + H), (X0 + Wd, Y0, X0 + Wd, Y0 + H)]:
        s.line(a, b, c, d, color="line")
    s.line(mx, Y0, mx, Y0 + H, color="line", dash="4 3")
    s.line(X0, my, X0 + Wd, my, color="line", dash="4 3")
    q = w["pf_q"]
    s.text(X0 + 8, Y0 + 16, q[0], size=10.5, bold=True, color="muted", anchor="start")
    s.text(X0 + Wd - 8, Y0 + 16, q[1], size=10.5, bold=True, color="muted", anchor="end")
    s.text(X0 + 8, Y0 + H - 8, q[2], size=10.5, bold=True, color="muted", anchor="start")
    s.text(X0 + Wd - 8, Y0 + H - 8, q[3], size=10.5, bold=True, color="muted", anchor="end")
    s.text(X0 + Wd / 4, Y0 + H + 15, w["pf_hi"], size=10, color="muted")
    s.text(X0 + 3 * Wd / 4, Y0 + H + 15, w["pf_lo"], size=10, color="muted")
    s.text(mx, Y0 + H + 31, w["pf_x"], size=11, bold=True)
    s.vtext(X0 - 14, Y0 + H / 4, w["pf_hi"], size=10, color="muted", bold=False)
    s.vtext(X0 - 14, Y0 + 3 * H / 4, w["pf_lo"], size=10, color="muted", bold=False)
    s.vtext(X0 - 32, my, w["pf_y"], size=11)
    P, T, D = (140, 182, 30), (208, 214, 18), (296, 80, 24)
    s.circle(P[0], P[1], P[2], tone="solid_green", text=w["pf_c"][0], size=10.5, bold=True)
    s.circle(T[0], T[1], T[2], tone="grey", text=w["pf_c"][1], size=10, bold=True)
    s.circle(D[0], D[1], D[2], tone="orange", text=w["pf_c"][2], size=9.5, bold=True)
    s.arrow(T[0] + T[2] + 2, T[1] + 2, 268, 226, color="muted", sw=1.2, dash=True)
    s.arrow(D[0] - D[2] - 2, D[1], 210, 80, color="orange", sw=1.2, dash=True)
    s.text(232, 72, w["pf_aim"], size=9.5, color="orange", bold=True)
    s.arrow(P[0] + 18, P[1] - 24, D[0] - 18, D[1] + 17, color="green", sw=1.8)
    s.arrow(T[0] + 10, T[1] - 15, D[0] - 4, D[1] + D[2] + 1, color="green", sw=1.4)
    s.text(196, 132, w["pf_cash"], size=10, bold=True, color="green", anchor="end")
    s.text(X0 + 4, 292, w["pf_note"], size=9.5, color="muted", anchor="start", italic=True)
    rx, rw = 404, 224
    s.text(rx, 22, w["pf_rt"], size=11, bold=True, anchor="start")
    for i, (t, d, tone) in enumerate(w["pf_items"]):
        s.box(rx, 32 + i * 64, rw, 58, d, title=t, tone=tone, size=9.5, title_size=10, align="start", pad=7)
    return s.render()


# ====================================================================== 7.4 build, ally or buy
def _criteria_table(s, heads, rows_, xs, cw, top, rh, step, label_w=118, hsize=9.5, csize=9.5):
    for (t, d, tone), x in zip(heads, xs):
        s.box(x, top, cw, 48, d, title=t, tone=tone, size=hsize, title_size=12)
    for i, (lab, cells) in enumerate(rows_):
        y = top + 56 + i * step
        s.box(14, y, label_w, rh, lab, tone="grey", bold=True, size=10.5)
        for x, (t, tone) in zip(xs, cells):
            s.box(x, y, cw, rh, t, tone=tone, size=csize, pad=6)


def fig_modes_frame(L):
    """The framework alone: build, ally or buy rated on five criteria."""
    w = W[L]
    s = Svg(640, 292, w["mf_desc"])
    _criteria_table(s, w["mf_heads"], w["mf_rows"], [142, 304, 466], 158, 6, 36, 42, csize=10)
    s.legend(142, 284, [("green", w["mf_leg"][0]), ("orange", w["mf_leg"][1]), ("red", w["mf_leg"][2])], size=10)
    return s.render()


def calc_pagoya(L):
    """Worked example 3 (fictional fintech): build, ally or buy valued with NPV."""
    w = W[L]
    s = Svg(640, 320, w["pg_desc"])
    s.text(20, 18, w["pg_t"], size=11.5, bold=True, anchor="start")
    xs = [150, 310, 470]
    for t, tone, x in zip(w["pg_heads"], ("solid_blue", "purple", "solid_orange"), xs):
        s.box(x, 30, 154, 28, t, tone=tone, size=11, bold=True)
    for i, (lab, cells) in enumerate(w["pg_rows"]):
        y = 64 + i * 41
        s.box(20, y, 124, 36, lab, tone="grey", size=10, bold=True)
        for x, t in zip(xs, cells):
            s.box(x, y, 154, 36, t, tone="white", size=10)
    y = 64 + 4 * 41
    s.box(20, y, 124, 36, w["pg_npv"], tone="grey", size=11, bold=True)
    for x, t, tone in zip(xs, w["pg_res"], ["grey", "green", "grey"]):
        s.box(x, y, 154, 36, t, tone=tone, size=10.5)
    s.box(20, 272, 604, 42, w["pg_v"], tone="green", size=10, align="start", pad=30)
    return s.render()


def ex_modes_tradeoff(L):
    """Case: three Disney choices, each set between the criterion it gave up and the one that decided it (not the criteria table)."""
    w = W[L]
    s = Svg(640, 296, w["mt_desc"])
    s.text(320, 16, w["mt_t"], size=11.5, bold=True)
    s.text(122, 40, w["mt_h"][0], size=10.5, bold=True, color="red")
    s.text(518, 40, w["mt_h"][1], size=10.5, bold=True, color="green")
    for i, ((m, mv, tone), (gc, gt), (wc, wt)) in enumerate(w["mt_rows"]):
        y = 50 + i * 76
        s.box(14, y, 216, 66, gt, title=gc, tone="red", size=9.5, title_size=10.5, pad=8)
        s.box(252, y + 6, 136, 54, mv, title=m, tone=tone, size=9.5, title_size=12, pad=6)
        s.box(410, y, 216, 66, wt, title=wc, tone="green", size=9.5, title_size=10.5, pad=8)
        s.arrow(250, y + 33, 233, y + 33, color="red", sw=1.4)
        s.arrow(390, y + 33, 407, y + 33, color="green", sw=1.4)
    s.text(320, 288, w["mt_v"], size=10, color="muted", italic=True)
    return s.render()


def ex_modes_parks(L):
    """Case: Disney's parks and the method used to enter each market."""
    w = W[L]
    s = Svg(640, 270, w["pk_desc"])
    Y = 136

    def px(yr):
        return 40 + (yr - 1950) * 8.1
    s.line(px(1950), Y, px(2020), Y, color="muted", sw=1.4)
    for yr in (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=9.5, color="muted")
    meta = [(1955, 96, "up", "solid_blue"), (1983, 296, "down", "purple"), (1992, 360, "up", "grey"), (2005, 440, "down", "purple"),
            (2016, 556, "up", "purple"), (2017, 572, "down", "orange")]
    dot = {"solid_blue": C["blue"], "purple": C["purple"], "grey": C["muted"], "orange": C["orange"]}
    for (yr, cx, side, tone), (t, d) in zip(meta, w["pk_events"]):
        x, bw, bh = px(yr), 122, 62
        bx = min(max(cx - bw / 2, 8), 632 - bw)
        by = 30 if side == "up" else 176
        y_axis, y_box = (Y - 5, by + bh + 1) if side == "up" else (Y + 5, by - 1)
        if bx + 6 < x < bx + bw - 6:
            s.line(x, y_axis, x, y_box, color="muted", dash="2 2")
        else:
            y_mid = (y_axis + y_box) / 2
            s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (x, y_axis, x, y_mid, bx + bw / 2, y_mid, bx + bw / 2, y_box),
                   color="muted", dash="2 2")
        s.circle(x, Y, 4, tone="grey", fill=dot[tone], stroke=dot[tone])
        s.box(bx, by, bw, bh, d, title=t, tone=tone, size=9.5, title_size=10.5)
    lg = w["pk_leg"]
    s.legend(14, 262, [("solid_blue", lg[0]), ("purple", lg[1]), ("orange", lg[2]), ("grey", lg[3])], size=10)
    return s.render()


def ex_modes_alliances(L):
    """Case: the seven alliance types, from looser to tighter, with Disney's use of each."""
    w = W[L]
    s = Svg(640, 336, w["da_desc"])
    s.text(330, 16, w["da_t"], size=11.5, bold=True)
    s.arrow(22, 28, 22, 328, color="purple", sw=1.4)
    s.vtext(11, 178, w["da_v"], size=10, color="purple")
    for i, (t, d, ex, tone) in enumerate(w["da_rows"]):
        y = 28 + i * 43
        s.circle(42, y + 19, 10, tone="solid_" + tone if tone != "purple" else "purple", text=str(i + 1), size=10, bold=True)
        s.box(58, y, 178, 38, d, title=t, tone=tone, size=9, title_size=10.5, pad=3)
        if ex:
            s.box(242, y, 384, 38, ex, tone="white", size=9.5, align="start", pad=7)
        else:
            s.box(242, y, 384, 38, w["da_none"], tone="dashed", size=9.5, color="muted")
    return s.render()


# ====================================================================== 7.5 M&A
def fig_ma_frame(L):
    """The framework alone: the synergy bridge, its rules and control by stake, without figures."""
    w = W[L]
    s = Svg(640, 318, w["maf_desc"])
    s.text(200, 16, w["maf_t"], size=11.5, bold=True)
    base = 222
    bars = [(0, 120, "line"), (120, 30, "green"), (150, 18, "green"), (156, 12, "red"), (0, 156, "blue")]
    for i, (start, v, tone) in enumerate(bars):
        bx = 20 + i * 60
        top = base - 168 if tone == "red" else base - (start + v)
        s.rect(bx, top, 42, v, fill=C[tone], stroke=C[tone], rx=2, opacity=0.85)
        s.text(bx + 21, base + 13, w["maf_labs"][i], size=9, color="muted")
        if i < 4:
            lvl = base - (start + v) if tone != "red" else base - 156
            s.line(bx + 42, lvl, bx + 60, lvl, color="muted", dash="2 2")
    px = 20 + 5 * 60
    s.rect(px, base - 120, 42, 120, fill=C["line"], stroke=C["line"], rx=2)
    s.rect(px, base - 172, 42, 52, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
    s.text(px + 21, base - 146, w["maf_prem"], size=9, color="white", bold=True, valign="middle")
    s.text(px + 21, base + 13, w["maf_labs"][5], size=9, color="muted")
    s.line(20 + 4 * 60 + 42, base - 156, px + 42, base - 156, color="red", dash="3 2")
    s.line(px + 48, base - 172, px + 48, base - 156, color="red", sw=2)
    s.text(px + 54, base - 168, w["maf_gap"], size=9.5, color="red", bold=True, anchor="start")
    s.line(14, base, 366, base, color="muted")
    for i, (t, d, tone) in enumerate(w["maf_boxes"]):
        s.box(448, 26 + i * 56, 180, 50, d, title=t, tone=tone, size=9.5, title_size=10.5, pad=6)
    s.text(20, 282, w["maf_ctl"], size=10.5, bold=True, anchor="start")
    x0, wd = 190, 436
    for (a, b), t, tone in zip([(0, 50), (50, 80), (80, 100)], w["maf_segs"], ["grey", "blue", "solid_blue"]):
        s.box(x0 + wd * a / 100, 266, wd * (b - a) / 100, 24, t, tone=tone, size=10, bold=True, rx=3)
    for v in (0, 50, 80, 100):
        s.text(x0 + wd * v / 100, 306, "%d%%" % v, size=10, color="muted")
    return s.render()


def ex_ma_pixar(L):
    """Case: Pixar (2006) on a timeline: the price paid on day one, the synergies arriving for years after (not the bridge again)."""
    w = W[L]
    s = Svg(640, 300, w["px_desc"])
    s.text(320, 16, w["px_t"], size=11.5, bold=True)
    t, d = w["px_paid"]
    s.box(14, 32, 152, 84, d % usd(L, 7.4), title=t, tone="solid_orange", size=10, title_size=10.5, pad=8)
    t, d = w["px_integ"]
    s.box(14, 126, 152, 84, d, title=t, tone="grey", size=9.5, title_size=10.5, pad=8)
    Y = 138

    def px(yr):
        return 192 + (yr - 2006) * 35
    s.line(182, Y, 628, Y, color="muted", sw=1.4)
    for yr in range(2006, 2019):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=8.5, color="muted")
    up = {2006: (180, 168), 2013: (372, 168)}
    down = {2012: (322, 158), 2018: (488, 140)}
    for yr, t, d, tone, side in w["px_ev"]:
        x = px(yr)
        s.circle(x, Y, 5, tone="solid_" + tone)
        if side == "up":
            bx, bw = up[yr]
            s.box(bx, 32, bw, 70, d, title=t, tone=tone, size=9.5, title_size=10.5, pad=7)
            s.line(x, 103, x, Y - 6, color=tone, dash="2 2")
        else:
            bx, bw = down[yr]
            s.box(bx, 176, bw, 62, d, title=t, tone=tone, size=9.5, title_size=10.5, pad=7)
            s.line(x, Y + 20, x, 175, color=tone, dash="2 2")
    s.box(14, 252, 612, 40, w["px_v"], tone="green", size=10, pad=14)
    return s.render()


def ex_ma_fox_price(L):
    """Case: the bidding war for 21st Century Fox, against the cost synergies Disney announced."""
    w = W[L]
    s = Svg(640, 290, w["fx_desc"])
    s.text(170, 18, w["fx_t"], size=11, bold=True)
    base, k = 214, 2.2
    for i, (lab, v, pay) in enumerate(w["fx_bids"]):
        x = 36 + i * 96
        tone = "orange" if i == 1 else "blue"
        s.rect(x, base - v * k, 60, v * k, fill=C[tone], stroke=C[tone], rx=2, opacity=0.85 if i != 0 else 0.55)
        s.text(x + 30, base - v * k - 6, th(L, v * 1000) if L == "es" else ("%.1f" % v).replace(".0", ""), size=11, bold=True)
        s.text(x + 30, base + 14, lab, size=10, bold=True)
        s.text(x + 30, base + 42, pay, size=9.5, color="muted")
    s.line(24, base, 320, base, color="muted")
    s.line(96, base - 52.4 * k, 294, base - 52.4 * k, color="red", dash="3 2")
    s.line(296, base - 52.4 * k, 296, base - 71.3 * k, color="red", sw=2)
    s.text(300, base - 62 * k + 4, "+36%", size=9.5, bold=True, color="red", anchor="start")
    s.text(170, 280, w["fx_note"], size=10, color="muted", italic=True)
    rows(s, 340, 28, 290, w["fx_r"], rh=46, tone="orange", size=10.5)
    return s.render()


def ex_ma_fox_risks(L):
    """Case: the M&A checklist filled with the Fox deal."""
    w = W[L]
    s = Svg(640, 334, w["fr_desc"])
    s.box(14, 8, 252, 30, w["fr_syn_h"], tone="solid_green", bold=True, size=11)
    for i, (t, d) in enumerate(w["fr_syn"]):
        s.box(14, 46 + i * 78, 252, 72, d, title=t, tone="green", size=10, title_size=10.5)
    s.box(278, 8, 348, 30, w["fr_risk_h"], tone="solid_red", bold=True, size=11)
    for i, (t, d) in enumerate(w["fr_risks"]):
        d = d.replace("%s", usd(L, 10.6))
        s.box(278 + (i % 2) * 178, 46 + (i // 2) * 78, 170, 72, d, title=t, tone="red", size=9.5, title_size=10.5, pad=6)
    s.box(14, 282, 612, 44, w["fr_base"], tone="grey", size=10.5)
    return s.render()


def ex_ma_hulu(L):
    """Case: Disney's stake in Hulu over time, a step line across the minority, majority and absolute bands (not the strip again)."""
    w = W[L]
    s = Svg(640, 300, w["hu_desc"])
    s.text(20, 18, w["hu_t"], size=11.5, bold=True, anchor="start")
    X0, X1 = 64, 612

    def px(yr):
        return X0 + (yr - 2008) * (X1 - X0) / 16

    def py(v):
        return 232 - 1.8 * v
    for (a, b), t, fill, op, tc in zip([(0, 50), (50, 80), (80, 100)], w["hu_bands"], ["grey", "blue_s", "blue"], [None, None, 0.16],
                                       ["muted", "blue", "blue"]):
        s.rect(X0, py(b), X1 - X0, py(a) - py(b), fill=fill, stroke="#ffffff", rx=0, sw=0.5, opacity=op)
        s.text(X0 + 8, py(b) + 14, t, size=10, bold=True, color=tc, anchor="start")
    for v in (0, 50, 80, 100):
        s.text(X0 - 6, py(v) + 3.5, "%d%%" % v, size=9.5, color="muted", anchor="end")
    for yr in range(2009, 2024, 2):
        s.text(px(yr), 247, str(yr), size=9.5, color="muted")
    s.line(X0, py(0), X1, py(0), color="muted")
    a, b, c = 2019.2, 2019.33, 2023.85
    s.path("M%.1f,%.1f H%.1f V%.1f H%.1f V%.1f H%.1f V%.1f H%.1f" % (px(2009), py(30), px(a), py(60), px(b), py(67), px(c), py(100), X1),
           color="orange", sw=2.6)
    for yr, v in ((2009, 30), (a, 60), (b, 67), (c, 100)):
        s.circle(px(yr), py(v), 4, tone="solid_orange")
    (y1, t1), (y2, t2), (y3, t3) = w["hu_ev"]
    s.box(84, 188, 336, 26, "**%s**: %s" % (y1, t1), tone="white", size=9.5, pad=6, align="start")
    s.line(px(2009), py(30) + 4, px(2009), 187, color="orange", dash="2 2")
    s.box(140, 92, 292, 44, "**%s**: %s" % (y2, t2), tone="white", size=9.5, pad=7, align="start")
    s.line(433, 120, px(a) - 4, py(60) - 2, color="orange", dash="2 2")
    t3 = "**%s**: %s" % (y3, t3.replace("%s", usd(L, 8.6)))
    s.box(236, 57, 352, 26, t3, tone="white", size=9.5, pad=6, align="start")
    s.line(589, 66, px(c) - 5, py(100) + 3, color="orange", dash="2 2")
    s.box(20, 258, 600, 36, w["hu_note"], tone="grey", size=10)
    return s.render()


# ====================================================================== 7.6 restructuring
def fig_restr_frame(L):
    """The framework alone: diagnose, fix inside, or exit at the highest value."""
    w = W[L]
    s = Svg(640, 318, w["rf_desc"])
    h1, h2, h3 = w["rf_h"]
    s.text(105, 16, h1, size=11.5, bold=True)
    s.box(20, 26, 170, 50, w["rf_trig"][1], title=w["rf_trig"][0], tone="red", size=9.5, title_size=10.5)
    s.box(20, 84, 170, 92, w["rf_fix"][1], title=w["rf_fix"][0], tone="blue", size=9.5, title_size=10.5)
    s.box(20, 184, 170, 64, w["rf_struct"][1], title=w["rf_struct"][0], tone="red", size=9.5, title_size=10.5)
    s.text(301, 16, h2, size=11.5, bold=True, color="blue")
    for i, (t, d) in enumerate(w["rf_fixes"]):
        s.box(216, 26 + i * 68, 170, 60, d, title=t, tone="blue", size=9.5, title_size=10.5)
    s.arrow(191, 130, 215, 130, color="blue", sw=1.3)
    s.arrow(387, 122, 415, 122, color="red", sw=1.3)
    s.text(401, 114, w["rf_ifnot"], size=9.5, color="red", bold=True)
    s.arrow(191, 236, 421, 236, color="red", sw=1.3, dash=True)
    s.text(518, 16, h3, size=11.5, bold=True, color="red")
    for i, (t, sub, frac, tone) in enumerate(w["rf_exits"]):
        y = 30 + i * 46
        s.text(422, y + 10, t, size=10.5, bold=True, anchor="start")
        col = C["line"] if tone == "grey" else C[tone]
        s.rect(422, y + 15, 202 * frac, 12, fill=col, stroke=col, rx=3, opacity=0.9)
        s.text(422, y + 40, sub, size=9.5, color="muted", anchor="start")
    s.box(422, 178, 202, 72, w["rf_rule"], tone="green", size=10)
    s.box(20, 264, 604, 44, w["rf_check"], tone="grey", size=10.5)
    return s.render()


def calc_harvest(L):
    """Worked example 6 (fictional division): sale, harvest or liquidation compared by value."""
    w = W[L]
    s = Svg(640, 300, w["hv_desc"])
    s.text(170, 18, w["hv_t1"], size=11.5, bold=True)
    base, k = 150, 11
    for i, (yr, cash, assets, f, pv) in enumerate(zip(w["hv_yr"], (8, 6, 4), (0, 0, 2), w["hv_f"], w["hv_pv"])):
        x = 50 + i * 96
        s.rect(x, base - cash * k, 56, cash * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.85)
        if assets:
            s.rect(x, base - (cash + assets) * k, 56, assets * k, fill=C["line"], stroke=C["line"], rx=2)
            s.text(x + 28, base - (cash + assets / 2) * k + 4, w["hv_assets"], size=9.5, color="fg")
        s.text(x + 28, base - (cash + assets) * k - 6, ("%d + %d" % (cash, assets)) if assets else str(cash), size=11, bold=True)
        s.text(x + 28, base + 15, yr, size=10.5, color="muted")
        s.text(x + 28, base + 34, f, size=10.5, color="fg")
        s.box(x - 4, base + 42, 64, 26, pv, tone="orange", size=11, bold=True)
    s.line(36, base, 306, base, color="muted")
    s.box(36, 232, 270, 50, w["hv_sum"], tone="orange", size=11)
    s.text(36, 296, w["hv_def"], size=9.5, color="muted", anchor="start")
    rx = 340
    s.text(rx + 144, 18, w["hv_t2"], size=11.5, bold=True)
    s.hbars(rx, 34, 288, list(zip(w["hv_bars"], (18.0, 16.7, 12.0), ("green", "orange", "grey"))), bar_h=22, gap=10, label_w=104,
            fmt=_Fmt(L), size=10.5)
    s.box(rx, 136, 288, 56, w["hv_sell"], tone="green", size=10, align="start", pad=11)
    s.box(rx, 200, 288, 56, w["hv_keep"], tone="red", size=10, align="start", pad=11)
    s.text(rx, 280, w["hv_n"][0], size=9.5, color="muted", anchor="start")
    s.text(rx, 293, w["hv_n"][1], size=9.5, color="muted", anchor="start")
    return s.render()


def ex_restr_diag(L):
    """Case: Disney's problems after 2020, named with the course's causes, and the remedy chosen for each."""
    w = W[L]
    s = Svg(640, 330, w["dg_desc"])
    s.text(14, 22, w["dg_h"][0], size=10.5, bold=True, color="muted", anchor="start")
    s.text(306, 22, w["dg_h"][1], size=10.5, bold=True, color="muted", anchor="start")
    for i, (cause, fact, remedy, tone) in enumerate(w["dg_rows"]):
        y = 32 + i * 59
        s.box(14, y, 262, 54, fact, title=cause, tone="grey", size=9.5, title_size=10, align="start", pad=12)
        s.arrow(277, y + 27, 301, y + 27, color=tone, sw=1.4)
        s.box(302, y, 262, 54, remedy.replace("%s", usd(L, 5.5)), tone=tone, size=9.5, align="start", pad=12)
    s.line(574, 34, 574, 32 + 2 * 59 + 52, color="blue", sw=2)
    s.text(580, 32 + 59 + 24, w["dg_fix"], size=10.5, bold=True, color="blue", anchor="start", valign="middle")
    s.line(574, 32 + 3 * 59 + 2, 574, 32 + 4 * 59 + 52, color="red", sw=2)
    s.text(580, 32 + 3 * 59 + 56, w["dg_exit"], size=10.5, bold=True, color="red", anchor="start", valign="middle")
    return s.render()


def ex_restr_mgmt(L):
    """Case: Disney's structure in 2020 and after the 2023 reorganisation."""
    w = W[L]
    s = Svg(640, 314, w["mg_desc"])
    s.text(160, 16, w["mg_bt"], size=11, bold=True)
    s.text(480, 16, w["mg_at"], size=11, bold=True, color="blue")
    s.line(320, 8, 320, 228, color="light", sw=1)
    for cx in (160, 480):
        s.box(cx - 70, 26, 140, 26, w["mg_ceo"], tone="solid_dark", size=10, bold=True, pad=3)
    for i, t in enumerate(w["mg_bc"]):
        x = 14 + i * 98
        s.box(x, 74, 92, 40, t, tone="blue", size=9.5, pad=4)
        s.line(160, 53, x + 46, 73, color="muted")
        s.arrow(x + 46, 115, x + 46, 129, color="muted", sw=1.2)
    s.box(14, 130, 288, 50, w["mg_dist"][1], title=w["mg_dist"][0], tone="orange", size=9.5, title_size=10.5)
    s.box(14, 188, 288, 30, w["mg_parks"], tone="grey", size=10)
    for i, (t, d) in enumerate(w["mg_seg"]):
        x = 338 + i * 98
        s.box(x, 74, 92, 144, d, title=t, tone="solid_blue" if i < 2 else "grey", size=9.5, title_size=10, pad=5)
        s.line(480, 53, x + 46, 73, color="muted")
    for i, (t, d) in enumerate(w["mg_r"]):
        d = d % usd(L, 5.5) if "%s" in d else d
        s.box(14 + i * 206, 238, 200, 66, d, title=t, tone="green", size=9.5, title_size=10.5, pad=6)
    return s.render()


def ex_restr_exits(L):
    """Case: Disney's exits placed in the course's three forms."""
    w = W[L]
    s = Svg(640, 324, w["ex_desc"])
    s.text(320, 16, w["ex_t"], size=11.5, bold=True)
    for i, (t, when, tone, items) in enumerate(w["ex_cols"]):
        x = 14 + i * 206
        s.box(x, 26, 200, 46, when, title=t, tone="solid_" + tone if tone != "grey" else "grey", size=9.5, title_size=11)
        hh = 60 if len(items) > 1 else 92
        for j, (it, d) in enumerate(items):
            s.box(x, 80 + j * (hh + 6), 200, hh, _usd_fill(L, d), title=it, tone=tone, size=9.5, title_size=10, pad=6)
    s.box(14, 278, 612, 40, w["ex_rule"], tone="grey", size=10.5)
    return s.render()


# ====================================================================== tool slides (Herramientas): one figure per sheet item
# tl_<key> = (tool name, one-line subtitle: what the tool does). Each tool_<key>(L) is the slide figure, no company.
# Unified tool style: margins 20/16, headings 12 bold in the block's tone, body 10.5, secondary 10 muted, boxes rx 7 with a
# 1.2 stroke, muted arrows; no title, subtitle or reading line inside the svg (the slide and its how-to carry them).
W["en"].update(
    tl_ansoff=("Ansoff matrix", "Crosses existing or new products with existing or new markets to name four directions of growth, "
                                "from expansion to diversification."),
    tl_integration=("Vertical integration", "Decides how much of the product's whole chain, from inputs to the final customer, the firm "
                                            "should run itself, by weighing the cost of the market against the cost of doing it inside."),
    tl_diversification=("Diversification", "Adds businesses that are worth more together, through links between them (related) or "
                                           "through what the corporate parent adds (unrelated)."),
    ta_src="Example: The Walt Disney Company (unit 7)", ta_x="Product", ta_y="Market", ta_ticks=["existing", "new"], ta_risk="risk",
    ta_cells=[("1. Market penetration", "more share, more use per customer", 1, "green"),
              ("2. Product development", "new or improved products", 2, "blue"),
              ("3. Market development", "new segments, channels or countries", 2, "blue"),
              ("4. Diversification", "related to today's business or not", 3, "orange")],
    ta_bar=["today", "gap"], ta_target="target", ta_exp="expansion",
    ta_f="growth gap = target − today − (1 + 2 + 3)",
    ta_desc="Description: the Ansoff matrix, existing or new product across, existing or new market up: 1, market penetration, lowest "
            "risk; 2, product development, and 3, market development, middle risk; 4, diversification, highest risk. Below, the growth "
            "gap: today plus what cells 1, 2 and 3 add (expansion) falls short of the target; an arrow from cell 4, top right, points at the gap.",
    ti_chain_t="Value system", ti_chain=["Suppliers", "The firm", "Distributors", "Customers"],
    ti_back="backward", ti_fwd="forward",
    ti_cost_t="Full cost of each option",
    ti_buy=["market price", "transaction costs"], ti_make=["own cost", "administration costs"],
    ti_zones=["buy from the market", "in-between form", "integrate: make inside"],
    ti_str_t="Strategic side", ti_str=["protects a source of advantage", "only ties up capital"],
    ti_desc="Description: the value system, suppliers, the firm, distributors and customers, with backward integration towards the "
            "suppliers and forward integration towards the distributors. Below, the full cost of each option: market price plus "
            "transaction costs stands on 'buy from the market', own cost plus administration costs on 'integrate: make inside', with the "
            "in-between form between them; here buying costs more, so integrating wins. Right, the strategic side: owning the activity "
            "either protects a source of advantage or only ties up capital.",
    td_rel=("Related", "synergy from a shared resource"), td_unrel=("Unrelated", "no operating links"),
    td_scope=("Economies of scope", "one resource, several businesses"),
    td_power=("Market power", "joint bargaining"),
    td_links=["brand", "channel"], td_biz=["A", "B", "C"], td_ubiz=["X", "Y", "Z"],
    td_centre="Corporate parent", td_roles=["central functions", "restructuring", "allocating cash"],
    td_test_t="The three tests (1 + 1 > 2)",
    td_test=["an attractive industry", "an entry cost below the value created", "a business better off inside"],
    td_desc="Description: left, related diversification: businesses A, B and C linked side by side by a shared brand and channel, the "
            "synergy being economies of scope and market power. Right, unrelated diversification: businesses X, Y and Z with no operating "
            "links, joined only from above by the corporate parent through central functions, restructuring and allocating cash. Both "
            "lead to the three tests: an attractive industry, an entry cost below the value created, a business better off inside.",
)
W["es"].update(
    tl_ansoff=("Matriz de Ansoff", "Cruza productos y mercados, actuales o nuevos, para nombrar cuatro direcciones de crecimiento, "
                                   "de la expansión a la diversificación."),
    tl_integration=("Integración vertical", "Decide qué parte de la cadena completa del producto, de los insumos al cliente final, "
                                            "lleva la propia empresa, pesando lo que cuesta usar el mercado frente a hacerlo dentro."),
    tl_diversification=("Diversificación", "Añade negocios que valen más juntos, por los vínculos entre ellos (relacionada) o por lo "
                                           "que aporta el centro corporativo (no relacionada)."),
    ta_src="Ejemplo: The Walt Disney Company (unidad 7)", ta_x="Producto", ta_y="Mercado", ta_ticks=["existente", "nuevo"], ta_risk="riesgo",
    ta_cells=[("1. Penetración en el mercado", "más cuota, más uso por cliente", 1, "green"),
              ("2. Desarrollo de productos", "productos nuevos o mejorados", 2, "blue"),
              ("3. Desarrollo de mercados", "segmentos, canales o países nuevos", 2, "blue"),
              ("4. Diversificación", "relacionada o no con el negocio actual", 3, "orange")],
    ta_bar=["hoy", "brecha"], ta_target="objetivo", ta_exp="expansión",
    ta_f="brecha de crecimiento = objetivo − hoy − (1 + 2 + 3)",
    ta_desc="Descripción: la matriz de Ansoff, producto existente o nuevo en horizontal y mercado existente o nuevo hacia arriba: 1, "
            "penetración en el mercado, el menor riesgo; 2, desarrollo de productos, y 3, desarrollo de mercados, riesgo medio; 4, "
            "diversificación, el mayor riesgo. Debajo, la brecha de crecimiento: hoy más lo que aportan las celdas 1, 2 y 3 (expansión) "
            "no llega al objetivo; una flecha de la celda 4, arriba a la derecha, apunta a la brecha.",
    ti_chain_t="Sistema de valor", ti_chain=["Proveedores", "La empresa", "Distribuidores", "Clientes"],
    ti_back="hacia atrás", ti_fwd="hacia delante",
    ti_cost_t="Coste completo de cada opción",
    ti_buy=["precio de mercado", "costes de transacción"], ti_make=["coste propio", "costes de administración"],
    ti_zones=["comprar en el mercado", "fórmula intermedia", "integrar: hacer dentro"],
    ti_str_t="Parte estratégica", ti_str=["protege una fuente de ventaja", "o solo inmoviliza capital"],
    ti_desc="Descripción: el sistema de valor, proveedores, la empresa, distribuidores y clientes, con la integración hacia atrás hacia "
            "los proveedores y hacia delante hacia los distribuidores. Debajo, el coste completo de cada opción: precio de mercado más "
            "costes de transacción sobre «comprar en el mercado», coste propio más costes de administración sobre «integrar: hacer "
            "dentro», y la fórmula intermedia entre ambas; aquí comprar cuesta más, así que gana integrar. A la derecha, la parte "
            "estratégica: poseer la actividad protege una fuente de ventaja o solo inmoviliza capital.",
    td_rel=("Relacionada", "sinergia de un recurso compartido"), td_unrel=("No relacionada", "sin vínculos operativos"),
    td_scope=("Economías de alcance", "un recurso, varios negocios"),
    td_power=("Poder de mercado", "negociación conjunta"),
    td_links=["marca", "canal"], td_biz=["A", "B", "C"], td_ubiz=["X", "Y", "Z"],
    td_centre="Centro corporativo", td_roles=["funciones centrales", "reestructuración", "repartir la caja"],
    td_test_t="Las tres pruebas (1 + 1 > 2)",
    td_test=["sector atractivo", "coste de entrada menor que el valor creado", "un negocio que esté mejor dentro"],
    td_desc="Descripción: a la izquierda, la diversificación relacionada: los negocios A, B y C unidos entre sí por una marca y un canal "
            "compartidos; la sinergia son economías de alcance y poder de mercado. A la derecha, la no relacionada: los negocios X, Y y Z "
            "sin vínculos operativos, unidos solo desde arriba por el centro corporativo mediante funciones centrales, reestructuración y "
            "repartir la caja. Ambas llevan a las tres pruebas: sector atractivo, coste de entrada menor que el valor creado y un negocio "
            "que esté mejor dentro.",
)

# the unified tool style
_TS = dict(head=12, body=10.5, sec=10, rx=7, sw=1.2, arrow=1.4)
MATRIX = (16, 200, 6)                    # y, height, gap of the tool matrix; its x leaves room for the shared axes (svg.matrix_axes)


def _para(s, x, y, text, width, size=10.5, color="fg", anchor="start", bold=False, lh=1.25):
    """Wrapped text from baseline y (wrap a little narrow: the browser font runs wider than the estimate). Returns the next baseline."""
    from svg import wrap
    lines = wrap(text, width * 0.92, size, bold)
    s.text(x, y, "\n".join(lines), size=size, color=color, anchor=anchor, bold=bold, lh=lh)
    return y + len(lines) * size * lh


def _tbox(s, x, y, w, h, tone):
    """A tool-style box: rx 7, tinted fill, 1.2 stroke in the tone."""
    if tone == "grey":
        s.rect(x, y, w, h, fill="grey", stroke="line", rx=_TS["rx"], sw=_TS["sw"])
    else:
        s.rect(x, y, w, h, fill=tone + "_s", stroke=tone, rx=_TS["rx"], sw=_TS["sw"])


def tool_ansoff(L):
    """Tool slide: the four cells with their risk, and under them the growth gap that the three expansion cells leave for cell 4."""
    from svg import matrix_axes, axes_room, AX_FOOT
    w = W[L]
    Y0, MH, g = MATRIX
    X0 = 20 + axes_room(*w["ta_ticks"])
    cw, ch = (620 - X0 - g) / 2, (MH - g) / 2
    by, bh = Y0 + MH + AX_FOOT - 4, 26    # the growth gap, under the axes
    s = Svg(640, by + bh + 42 + 3 + 16, w["ta_desc"])
    s.src = w["ta_src"]
    # market runs up (existing, then new), product across: both arrows point to "new", so new/new (4) is top right
    lo, hi = w["ta_ticks"]
    matrix_axes(s, X0, Y0, 620, Y0 + MH, w["ta_y"], w["ta_x"], lo, hi, lo, hi)
    pos = [(X0, Y0 + ch + g), (X0 + cw + g, Y0 + ch + g), (X0, Y0), (X0 + cw + g, Y0)]
    for k, ((x, y), (t, d, risk, tone)) in enumerate(zip(pos, w["ta_cells"])):
        _tbox(s, x, y, cw, ch, tone)
        s.text(x + 14, y + 26, t, size=_TS["head"], bold=True, color=tone, anchor="start")
        s.group("tpl off")
        _para(s, x + 14, y + 47, d, cw - 28)
        # the example: Disney's moves in this cell, with their year
        s.end().group("tex")
        last = s.tag_rows(x + 14, y + 44, [("%s, %d" % (n.replace("\n", " "), yr), tone) for lane, yr, n, _ in w["at_ev"] if lane == k], cw - 28)
        s.end()
        if last > y + ch - 28:
            raise ValueError("Ansoff example overflows its cell: " + t)
        for i in range(3):
            cx = x + cw - 18 - (2 - i) * 12
            s.circle(cx, y + ch - 16, 4.2, tone=tone if i >= risk else "white", fill=C[tone] if i < risk else None, sw=1.2,
                     stroke=C[tone])
        s.text(x + cw - 50, y + ch - 12.5, w["ta_risk"], size=10, color="muted", anchor="end")
    # the growth gap
    segs = [(X0, 284, "grey", w["ta_bar"][0]), (284, 344, "green", "1"), (344, 398, "blue", "2"), (398, 448, "blue", "3"),
            (448, 620, "orange", w["ta_bar"][1])]
    for a, b, tone, lab in segs:
        if tone == "orange":
            s.rect(a, by, b - a, bh, fill="orange_s", stroke="orange", rx=3, sw=1.2, dash="4 3")
        elif tone == "grey":
            s.rect(a, by, b - a, bh, fill="grey", stroke="line", rx=3, sw=1.2)
        else:
            s.rect(a, by, b - a, bh, fill=tone + "_s", stroke=tone, rx=3, sw=1.2)
        s.text((a + b) / 2, by + bh / 2, lab, size=_TS["body"], color=tone if tone != "grey" else "fg", bold=tone != "grey",
               valign="middle")
    s.text(620, by - 8, w["ta_target"], size=10, color="muted", anchor="end")
    # cell 4 (top right) to the gap: out of its right side, down the margin, into the gap's right end
    s.path("M621,%s H632 V%s H621" % (Y0 + ch / 2, by + bh / 2), color="muted", sw=_TS["arrow"], head="end")
    s.path("M284,%s V%s H448 V%s" % (by + bh + 4, by + bh + 9, by + bh + 4), color="muted", sw=1.2)
    s.text(366, by + bh + 22, w["ta_exp"], size=10, color="muted")
    s.text(X0 + 258, by + bh + 42, w["ta_f"], size=_TS["body"], color="fg")
    return s.render()


def tool_integration(L):
    """Tool slide: the value system with the two directions; the full cost of buying against making, standing on the three outcomes;
    and the strategic side."""
    from svg import wrap
    w = W[L]
    s = Svg(640, 306, w["ti_desc"])
    s.text(20, 28, w["ti_chain_t"], size=_TS["head"], bold=True, color="blue", anchor="start")
    bw, gap, cy0, chh = 120, 40, 40, 36
    xs = [20 + i * (bw + gap) for i in range(4)]
    for i, (x, t) in enumerate(zip(xs, w["ti_chain"])):
        if i == 1:
            s.rect(x, cy0, bw, chh, fill="blue", stroke="blue", rx=_TS["rx"], sw=_TS["sw"])
            s.text(x + bw / 2, cy0 + chh / 2, t, size=_TS["body"], bold=True, color="#ffffff", valign="middle")
        else:
            _tbox(s, x, cy0, bw, chh, "grey")
            s.text(x + bw / 2, cy0 + chh / 2, t, size=_TS["body"], valign="middle")
        if i:
            s.arrow(x - gap + 4, cy0 + chh / 2, x - 4, cy0 + chh / 2, color="muted", sw=_TS["arrow"])
    fb = cy0 + chh + 4
    s.arrow(xs[1] + 30, fb, xs[0] + bw / 2, fb, color="muted", sw=_TS["arrow"], curve=-28)
    s.arrow(xs[1] + bw - 30, fb, xs[2] + bw / 2, fb, color="muted", sw=_TS["arrow"], curve=28)
    s.text((xs[1] + 30 + xs[0] + bw / 2) / 2, fb + 30, w["ti_back"], size=_TS["body"], bold=True)
    s.text((xs[1] + bw - 30 + xs[2] + bw / 2) / 2, fb + 30, w["ti_fwd"], size=_TS["body"], bold=True)
    # the full cost of each option, standing on the outcome it leads to
    hy = 152
    s.text(20, hy, w["ti_cost_t"], size=_TS["head"], bold=True, color="blue", anchor="start")
    zy, zh = 256, 34
    zones = [(20, 144, "grey"), (148, 272, "grey"), (276, 400, "green")]
    for (a, b, tone), t in zip(zones, w["ti_zones"]):
        _tbox(s, a, zy, b - a, zh, tone)
        n = len(wrap(t, (b - a - 12) * 0.92, _TS["body"]))
        _para(s, (a + b) / 2, zy + zh / 2 + 4 - (n - 1) * 6.5, t, b - a - 12, anchor="middle", lh=1.2,
              color="green" if tone == "green" else "fg", bold=tone == "green")
    base, sw_ = zy - 6, 92
    tops = []
    for cx, labs, (v1, v2) in ((82, w["ti_buy"], (40, 44)), (338, w["ti_make"], (40, 30))):
        x = cx - sw_ / 2
        s.rect(x, base - v1, sw_, v1, fill="grey", stroke="line", rx=3, sw=1.2)
        s.rect(x, base - v1 - v2, sw_, v2, fill="orange_s", stroke="orange", rx=3, sw=1.2)
        for lab, mid in ((labs[0], base - v1 / 2), (labs[1], base - v1 - v2 / 2)):
            n = len(wrap(lab, (sw_ - 8) * 0.92, _TS["body"]))
            _para(s, cx, mid + 4 - (n - 1) * 6.5, lab, sw_ - 8, anchor="middle", lh=1.2)
        tops.append(base - v1 - v2)
    # the make level carried across: buying costs more here
    s.line(82 + sw_ / 2 + 4, tops[1], 338 - sw_ / 2 - 4, tops[1], color="muted", sw=1.2, dash="4 3")
    # the strategic side
    sx = 436
    s.text(sx, hy, w["ti_str_t"], size=_TS["head"], bold=True, color="blue", anchor="start")
    for k, (ic, tone, t) in enumerate((("check", "green", w["ti_str"][0]), ("cross", "red", w["ti_str"][1]))):
        y = hy + 34 + k * 44
        s.icon(ic, sx + 9, y - 4, size=18, color=tone)
        _para(s, sx + 26, y, t, 620 - sx - 26, lh=1.2)
    return s.render()


def tool_diversification(L):
    """Tool slide: related (businesses linked side by side, synergy from scope and market power) against unrelated (no operating
    links, the corporate parent above), both leading to the three tests."""
    w = W[L]
    s = Svg(640, 308, w["td_desc"])
    from svg import text_width
    for x, (t, d), tone in ((20, w["td_rel"], "blue"), (340, w["td_unrel"], "purple")):
        s.text(x, 28, t, size=_TS["head"], bold=True, color=tone, anchor="start")
        s.text(x + text_width(t, 12, True) * 1.06 + 8, 28, d, size=10, color="muted", anchor="start")
    top, bot, cy, r = 40, 118, 164, 22
    bxs = [60, 170, 280]
    for (t, d), x in ((w["td_scope"], 20), (w["td_power"], 174)):
        _tbox(s, x, top, 146, bot - top, "green")
        yy = _para(s, x + 73, top + 24, t, 136, size=_TS["head"], bold=True, color="green", anchor="middle")
        _para(s, x + 73, yy + 2, d, 136, size=10, color="muted", anchor="middle")
    for k, lab in enumerate(w["td_links"]):
        x1, x2 = bxs[k] + r + 4, bxs[k + 1] - r - 4
        s.line(x1, cy, x2, cy, color="blue", sw=4)
        s.text((x1 + x2) / 2, cy + 18, lab, size=10, color="muted")
        s.arrow((x1 + x2) / 2, bot + 4, (x1 + x2) / 2, cy - 7, color="muted", sw=_TS["arrow"])
    for x, t in zip(bxs, w["td_biz"]):
        s.circle(x, cy, r, tone="blue", text=t, size=12, bold=True, sw=1.2)
    cx0, cw0 = 340, 280
    _tbox(s, cx0, top, cw0, bot - top, "purple")
    s.text(cx0 + cw0 / 2, top + 22, w["td_centre"], size=_TS["head"], bold=True, color="purple")
    uxs = [387, 480, 573]
    for x, t in zip(uxs, w["td_roles"]):
        _para(s, x, top + 46, t, 88, anchor="middle", lh=1.15)
    for x, t in zip(uxs, w["td_ubiz"]):
        s.arrow(x, bot + 4, x, cy - r - 4, color="muted", sw=_TS["arrow"])
        s.circle(x, cy, r, tone="purple", text=t, size=12, bold=True, sw=1.2)
    for k in range(2):
        x1, x2 = uxs[k] + r + 4, uxs[k + 1] - r - 4
        s.line(x1, cy, x2, cy, color="line", sw=1.2, dash="3 3")
        m = (x1 + x2) / 2
        s.line(m - 4, cy - 4, m + 4, cy + 4, color="red", sw=1.6)
        s.line(m + 4, cy - 4, m - 4, cy + 4, color="red", sw=1.6)
    ty, th_ = 218, 74
    _tbox(s, 20, ty, 600, th_, "blue")
    for x in (bxs[1], uxs[1]):
        s.arrow(x, cy + r + 4, x, ty - 4, color="muted", sw=_TS["arrow"])
    s.text(34, ty + 22, w["td_test_t"], size=_TS["head"], bold=True, color="blue", anchor="start")
    for k, t in enumerate(w["td_test"]):
        x = 34 + k * 196
        s.icon("check", x + 9, ty + 46, size=18, color="green")
        _para(s, x + 24, ty + 50, t, 166, lh=1.2)
    return s.render()
